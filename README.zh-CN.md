# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-29**

1. **[Show HN: Stem Fission, a new music source separation model](https://github.com/facebookresearch/stem-fission)** — 111 points · 34 comments · by Reubend · [discuss](https://news.ycombinator.com/item?id=51094636)
2. **[Show HN: Learn to crew and skipper a yacht - theory and 3D simulated exercises](https://yacht-simulator.up.railway.app)** — 67 points · 14 comments · by Tomasmillar · [discuss](https://news.ycombinator.com/item?id=51093827)
3. **[Show HN: Temp Transfer – Private File Sharing with AES-256-GCM Encryption](https://temp-transfer.com/)** — 20 points · 0 comments · by ShadowUnknown · [discuss](https://news.ycombinator.com/item?id=51087979)
4. **[Show HN: Kalino – A 10 MB open-source alternative to OpenAI Skydive](https://github.com/anycua/kalino)** — 18 points · 2 comments · by unikcc · [discuss](https://news.ycombinator.com/item?id=51093831)
5. **[Show HN: Domegle – A decentralized, open-source Omegle alternative](https://news.ycombinator.com/item?id=51095001)** — 11 points · 11 comments · by json_bourne_ · [discuss](https://news.ycombinator.com/item?id=51095001)
6. **[Show HN: Poldrix – Self-hosted open-source data platform (AGPL-3.0)](https://github.com/poldrix-org/poldrix)** — 11 points · 0 comments · by poldrix-org · [discuss](https://news.ycombinator.com/item?id=51085264)
7. **[Show HN: Uncraq: Put Humpty Dumpty back together with AI in the browser](https://omalled.com/projects/apps/uncraq/)** — 9 points · 2 comments · by omalled · [discuss](https://news.ycombinator.com/item?id=51096951)
8. **[Show HN: Chorus Review – multimodal review to solve the code review bottleneck](https://buildwithchorus.com/review)** — 9 points · 1 comments · by arielr · [discuss](https://news.ycombinator.com/item?id=51098368)
9. **[Show HN: Open Marketing Agency – Autonomous SEO, Social, UGC, Launches on Hermes](https://github.com/useoma/openmarketing.agency)** — 8 points · 1 comments · by surajbeston · [discuss](https://news.ycombinator.com/item?id=51099731)
10. **[Show HN: Vim.ttf, Vim in a font, because why not](https://skorokithakis.github.io/vim.ttf/)** — 8 points · 0 comments · by stavros · [discuss](https://news.ycombinator.com/item?id=51086892)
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
