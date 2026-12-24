# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-24**

1. **[Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/)** — 428 points · 195 comments · by hubraumhugo · [discuss](https://news.ycombinator.com/item?id=51026332)
2. **[Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://github.com/erfanzar/inferrex)** — 318 points · 97 comments · by erfanzar · [discuss](https://news.ycombinator.com/item?id=51022963)
3. **[Show HN: Cubicles](https://karimmaassen.com/cubicles/)** — 52 points · 25 comments · by karimmaassen · [discuss](https://news.ycombinator.com/item?id=51021826)
4. **[Show HN: Jade – A local-first Markdown workspace for humans and AI agents](https://github.com/ianchitdas/Jade)** — 18 points · 7 comments · by anchit555 · [discuss](https://news.ycombinator.com/item?id=51022099)
5. **[Show HN: HN Wrapped 2026](https://hn-wrapped.kadoa.com)** — 16 points · 1 comments · by hubraumhugo · [discuss](https://news.ycombinator.com/item?id=51023598)
6. **[Show HN: Ski simulator in the Swiss Alps (real geo data)](https://games.appbrain.com/game/ski)** — 11 points · 9 comments · by uwemaurer · [discuss](https://news.ycombinator.com/item?id=51026102)
7. **[Show HN: I log AI outages, breaches, CVEs, capability, etc. from 170 sources](https://singularityrecord.com)** — 9 points · 2 comments · by thallaran · [discuss](https://news.ycombinator.com/item?id=51025861)
8. **[Show HN: Building is easy now. Knowing what to build isn't.Shipquest fixes that](https://shipquest.app/)** — 7 points · 3 comments · by Quise2003 · [discuss](https://news.ycombinator.com/item?id=51020646)
9. **[Show HN: Say Sans – see how English sounds](https://adam.am/saysans/)** — 6 points · 1 comments · by adammiribyan · [discuss](https://news.ycombinator.com/item?id=51028540)
10. **[Show HN: Pinnacle OS – An OS for phones, written from scratch in Rust](https://pinnacle-os.eu)** — 6 points · 1 comments · by jvanveen · [discuss](https://news.ycombinator.com/item?id=51022740)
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
