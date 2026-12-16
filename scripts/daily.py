#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""daily.py — showhn-daily 日报生成器（纯标准库，无人值守）

拉取过去 24 小时内 ≥ MIN_POINTS 分的 Show HN（Algolia Hacker News API，免凭证），
按热度取 Top N：更新 README 的 digest 标记区、追加月度归档 daily/YYYY-MM.md，
并用北京时间钉死的作者日期提交（防 runner 延迟导致绿格子落错天）。

失败降级链：拉取重试 3 次（10/20/30s）→ 仍败则不提交退出 →
看门狗：近 3 天归档全无条目时自动开 issue 报警（人只处理 issue，不做例行维护）。

用法：
  python3 scripts/daily.py                # 拉取 + 渲染 + 本地 commit（不 push）
  python3 scripts/daily.py --dry-run      # 拉取 + 打印渲染结果，不写不提交
  python3 scripts/daily.py --date 2026-12-10  # 指定日期（测试/补跑）
  push 由 .github/workflows/daily.yml 的 workflow 步骤执行（git 纪律：脚本不推送）。
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Windows 控制台默认 GBK，输出含非 ASCII 标题会炸；runner 是 UTF-8 无影响（幂等）
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BEIJING = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
DAILY_DIR = ROOT / "daily"
API = "https://hn.algolia.com/api/v1/search"
WINDOW_HOURS = 24      # 拉取窗口：过去 N 小时
MIN_POINTS = 5         # 入选门槛
TOP_N = 10             # 每日条数上限（不足则照实少列）
MARK_START = "<!-- digest:start -->"
MARK_END = "<!-- digest:end -->"


def fetch():
    """返回按热度排序的 Top N hits；连续 3 次失败返回 None（触发降级链）。"""
    params = {
        "tags": "show_hn",
        "numericFilters": f"created_at_i>{int(time.time()) - WINDOW_HOURS * 3600},points>={MIN_POINTS}",
        "hitsPerPage": 30,
    }
    url = API + "?" + urllib.parse.urlencode(params)
    last_err = None
    for attempt in range(1, 4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "showhn-daily/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.load(resp)
            hits = [h for h in data.get("hits", []) if h.get("title")]
            hits.sort(key=lambda h: (h.get("points") or 0, h.get("num_comments") or 0), reverse=True)
            return hits[:TOP_N]
        except Exception as err:  # 网络栈任何异常都进入重试
            last_err = err
            print(f"[warn] 第 {attempt} 次拉取失败: {err}", file=sys.stderr)
            time.sleep(10 * attempt)
    print(f"[FATAL] 连续 3 次拉取失败: {last_err}", file=sys.stderr)
    return None


def item_line(i, hit):
    title = hit["title"]
    points = hit.get("points") or 0
    comments = hit.get("num_comments") or 0
    author = hit.get("author") or ""
    link = hit.get("url") or f"https://news.ycombinator.com/item?id={hit['objectID']}"
    hn = f"https://news.ycombinator.com/item?id={hit['objectID']}"
    return (f"{i}. **[{title}]({link})** — {points} points · {comments} comments · "
            f"by {author} · [discuss]({hn})")


def render_items(hits):
    if not hits:
        return "_过去 24 小时没有达到门槛的 Show HN——今天休息。_"
    return "\n".join(item_line(i, h) for i, h in enumerate(hits, 1))


def current_section(readme_text):
    if MARK_START not in readme_text or MARK_END not in readme_text:
        sys.exit("[FATAL] README 缺少 digest 标记区")
    return readme_text.split(MARK_START, 1)[1].split(MARK_END, 1)[0]


def splice(readme_text, digest):
    head = readme_text.split(MARK_START, 1)[0]
    tail = readme_text.split(MARK_END, 1)[1]
    return head + digest + tail


def archive_path(date_str):
    return DAILY_DIR / f"{date_str[:7]}.md"


def has_entry(date_str):
    """date 当天的条目是否已存在于归档（幂等与看门狗共用）。"""
    prev_month = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m")
    for month in {date_str[:7], prev_month}:
        f = DAILY_DIR / f"{month}.md"
        if f.exists() and f"## {date_str}" in f.read_text(encoding="utf-8"):
            return True
    return False


def append_archive(date_str, digest):
    month_file = archive_path(date_str)
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    new_file = not month_file.exists()
    with month_file.open("a", encoding="utf-8") as f:
        if new_file:
            f.write(f"# Show HN digest archive {date_str[:7]}\n\n")
        f.write(f"## {date_str}\n\n{digest}\n\n")


def watchdog(date_str):
    """连续 3 天无归档条目 → 开 issue 叫人（唯一需要人的场景）。"""
    days = [(datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=k)).strftime("%Y-%m-%d")
            for k in (1, 2, 3)]
    if any(has_entry(d) for d in days):
        return  # 近期仍有记录，属正常单日失败
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GH_TOKEN", "")
    if not (repo and token):
        print("[watchdog] 连续 3 天无日报，但无 GH_TOKEN 环境，跳过开 issue", file=sys.stderr)
        return
    subprocess.run(
        ["gh", "issue", "create", "--repo", repo,
         "--title", f"[watchdog] No digest generated for 3 consecutive days (as of {date_str})",
         "--body", "Automated watchdog: the daily/ archive has no entries for the last 3 days. "
                   "Check the Actions run logs and hn.algolia.com reachability. "
                   "This issue was auto-created by the failure path; close it after triage."],
        check=False,
    )


def commit(date_str):
    changed = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()
    if not changed:
        print("[skip] 无变更可提交")
        return
    env = dict(os.environ)
    stamp = datetime.now(BEIJING).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    env["GIT_AUTHOR_DATE"] = stamp
    env["GIT_COMMITTER_DATE"] = stamp
    subprocess.run(["git", "add", "README.md", "README.zh-CN.md", "daily/"], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "commit", "-m", f"daily: Show HN digest {date_str}"],
        cwd=ROOT, check=True, env=env,
    )
    print(f"[ok] 已提交 daily: Show HN digest {date_str}（push 由 workflow/人工执行）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=datetime.now(BEIJING).strftime("%Y-%m-%d"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    hits = fetch()
    if hits is None:
        watchdog(args.date)
        sys.exit("[FATAL] 今日放弃生成（灰一天无伤大雅，看门狗已检查是否需要报警）")

    digest = f"**{args.date}**\n\n{render_items(hits)}"

    if args.dry_run:
        print(digest)
        print(f"\n[dry] 本次入选 {len(hits)} 条（门槛 ≥{MIN_POINTS} 分，窗口 {WINDOW_HOURS}h）")
        return

    readme_text = README.read_text(encoding="utf-8")
    if has_entry(args.date):
        print(f"[skip] {args.date} 已生成过（幂等保护）")
        return

    README.write_text(splice(readme_text, f"{MARK_START}\n{digest}\n{MARK_END}"), encoding="utf-8")
    if README_ZH.exists():
        zh_text = README_ZH.read_text(encoding="utf-8")
        if MARK_START in zh_text and MARK_END in zh_text:
            README_ZH.write_text(splice(zh_text, f"{MARK_START}\n{digest}\n{MARK_END}"), encoding="utf-8")
        else:
            print(f"[warn] {README_ZH.name} 缺少 digest 标记区，跳过该文件", file=sys.stderr)
    append_archive(args.date, digest)
    print(f"[ok] README（中英）与归档已更新：{args.date}，入选 {len(hits)} 条")
    commit(args.date)


if __name__ == "__main__":
    main()
