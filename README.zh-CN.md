# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-31**

1. **[Show HN: Strict – Peer-to-peer Mac screen sharing powered by Tailscale](https://strict.ai/blog/peer-to-peer-mac-screen-sharing)** — 63 points · 28 comments · by jjeremycai · [discuss](https://news.ycombinator.com/item?id=51122864)
2. **[Show HN: Much Faster Rust Compiles](https://github.com/eisbaw/rustc-brr)** — 24 points · 13 comments · by eisbaw · [discuss](https://news.ycombinator.com/item?id=51121230)
3. **[Show HN: Hack is now optimized for iPhone Duo, plus toggle to block AI posts](https://news.ycombinator.com/item?id=51121498)** — 18 points · 3 comments · by busymom0 · [discuss](https://news.ycombinator.com/item?id=51121498)
4. **[Show HN: I indexed 200k UI components so Claude stops building its own](https://github.com/mishafyi/OpenDesign-MCP)** — 18 points · 2 comments · by mishazero · [discuss](https://news.ycombinator.com/item?id=51123786)
5. **[Show HN: Agnet Native Software Factory](https://github.com/rpgeeganage/useless_os)** — 14 points · 0 comments · by poc-projects · [discuss](https://news.ycombinator.com/item?id=51123734)
6. **[Show HN: A colorful QR-like code w/ 10x text capacity and high distortion resist](https://github.com/minimaxir/qoolr)** — 11 points · 5 comments · by minimaxir · [discuss](https://news.ycombinator.com/item?id=51126393)
7. **[Show HN: 16MB speech recognition in web assembly](https://chuanqisun.github.io/warp-stt/)** — 10 points · 4 comments · by low_tech_punk · [discuss](https://news.ycombinator.com/item?id=51127639)
8. **[Show HN: Software Factory as Agent via OS](https://news.ycombinator.com/item?id=51123482)** — 10 points · 0 comments · by marked-down · [discuss](https://news.ycombinator.com/item?id=51123482)
9. **[Show HN: Git Orbit – Your GitHub activity as a pixel-art planet](https://mowhry.github.io/git-orbit/)** — 9 points · 6 comments · by jskb · [discuss](https://news.ycombinator.com/item?id=51120331)
10. **[Show HN: Nodra](https://playnodra.com/)** — 7 points · 2 comments · by a2ra-ms · [discuss](https://news.ycombinator.com/item?id=51124471)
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
