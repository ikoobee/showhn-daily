# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-22**

1. **[Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator)** — 148 points · 29 comments · by mesmertech · [discuss](https://news.ycombinator.com/item?id=51000025)
2. **[Show HN: Free EU stock prices API thanks to EU reg. MiFID II](https://sparcero.com/apis/eu-uk-exchanges/)** — 136 points · 15 comments · by janmo · [discuss](https://news.ycombinator.com/item?id=50987780)
3. **[Show HN: Pi, Claude Code and OpenCode plugin that switches when you hit refusals](https://github.com/day50-dev/unrefuse)** — 62 points · 5 comments · by kristopolous · [discuss](https://news.ycombinator.com/item?id=51001491)
4. **[Show HN: macOS WiFi connectivity sucks, I build an app to fix that](https://github.com/samarkandiy/MacOS-WiFi-optimizer)** — 9 points · 0 comments · by novateg · [discuss](https://news.ycombinator.com/item?id=50993102)
5. **[Show HN: Noyce; local first app to switch from Claude Code to Codex in same chat](https://github.com/NoyceDev/noyce)** — 8 points · 2 comments · by mwahaj36 · [discuss](https://news.ycombinator.com/item?id=50989640)
6. **[Show HN: Open-source RTS game Beyond All Reason running in the browser](https://bar.snowtarn.dev/replays)** — 8 points · 0 comments · by kylling · [discuss](https://news.ycombinator.com/item?id=50989471)
7. **[Show HN: I trained a tiny 99 KB model to extract articles from messy HTML](https://webxtract.taekim.dev/)** — 7 points · 1 comments · by tk90 · [discuss](https://news.ycombinator.com/item?id=50994974)
8. **[Show HN: Chmig – migrate Postgres without WAL access](https://github.com/ClickHouse/chmig)** — 6 points · 0 comments · by saisrirampur · [discuss](https://news.ycombinator.com/item?id=50993488)
9. **[Show HN: I got tired of GitHub Actions billing so I implemented GitLab's job API](https://www.araelespinosa.dev/blog/gciwog-gitlab-ci-without-gitlab)** — 5 points · 2 comments · by cl8dep · [discuss](https://news.ycombinator.com/item?id=50994108)
10. **[Show HN: Keyvalstore – A simple HTTP based key-value store](https://keyvalstore.com/)** — 5 points · 1 comments · by bakli · [discuss](https://news.ycombinator.com/item?id=51003180)
<!-- digest:end -->

> 规则：过去 24 小时内、达到分数门槛的 Show HN，按热度取 Top 10，不足则照实少列。
> 数据源：[Algolia Hacker News API](https://hn.algolia.com/api)——免凭证公开接口，无审批、无密钥、无供应商锁定。

## 这是什么

- 不用安装、不用配置——打开这个页面就是今天的日报
- 全部代码是 [`scripts/daily.py`](scripts/daily.py) 一个纯 Python 标准库脚本：拉取 → 渲染 → 归档 → 提交，无人值守
- 完整月度历史归档在 [daily/](daily/) 目录，长期可回看

## 为什么是这一份

| | showhn-daily | 常见 HN 日报 |
|---|---|---|
| 视角 | Show HN = 开发者自荐自己的作品，天然是独立开发者视角 | 泛技术新闻 |
| 维护 | 零人工：代码开源、流程透明、失败自动报警（连续 3 天无日报自动开 issue） | 多为人工筛选或黑盒服务 |
| 形态 | GitHub 仓库 + 完整历史归档 + RSS | 邮件/网页，历史难回看 |

## 订阅

- **Watch 本仓库**（右上角 Watch → Custom → Releases）
- **RSS**：把 `https://github.com/ikoobee/showhn-daily/commits/main.atom` 加进你的 RSS 阅读器

## 参与贡献

- 想调整筛选规则（分数门槛/条数/时间窗口）？改动集中在 [`scripts/daily.py`](scripts/daily.py) 顶部的四个常量，直接开 issue 或 PR
- 想复用「免 key 公开 API + GitHub Actions 每日自动提交」模式？代码就一个文件，MIT 随便抄

## License

MIT
