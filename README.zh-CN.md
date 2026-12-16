# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-16**

1. **[Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda)** — 39 points · 5 comments · by cleett · [discuss](https://news.ycombinator.com/item?id=50906026)
2. **[Show HN: Dedalus Machines – Putting the E back in EC2](https://news.ycombinator.com/item?id=50905886)** — 30 points · 9 comments · by windsor · [discuss](https://news.ycombinator.com/item?id=50905886)
3. **[Show HN: DeskDive – 16 MB Rust open-source alternative to OpenAI Skydive](https://github.com/lymvista/DeskDive)** — 15 points · 1 comments · by lymvistan · [discuss](https://news.ycombinator.com/item?id=50905062)
4. **[Show HN: Inflation Town – how money,supply and policy drive inflation](https://noisehuntlab.com/lab/inflation-town/)** — 10 points · 0 comments · by pankajti · [discuss](https://news.ycombinator.com/item?id=50898976)
5. **[Show HN: Pzip – efficient, searchable compression for network packets](https://github.com/DelftThreatIntelligenceLab/pzip)** — 7 points · 1 comments · by djood · [discuss](https://news.ycombinator.com/item?id=50903193)
6. **[Show HN: Gremlins – Go mutation testing that a coding agent can run end to end](https://gremlins.dev/0.9/usage/agents/)** — 7 points · 0 comments · by k3rn31 · [discuss](https://news.ycombinator.com/item?id=50900859)
7. **[Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://github.com/Tibab222/cvMaker)** — 6 points · 0 comments · by Tibab · [discuss](https://news.ycombinator.com/item?id=50905802)
8. **[Show HN: CADground – open-source 3D agent harness for real world scans](https://github.com/flatlogic/cadground)** — 6 points · 0 comments · by PhilipDaineko · [discuss](https://news.ycombinator.com/item?id=50903628)
9. **[Show HN: Renference – fast inferrence of Qwen4-35B on R9700](https://radicle.dpc.pw/nodes/radicle.dpc.pw/rad:z2L45WkPes8KgaUZxLP1x27buvydm)** — 6 points · 0 comments · by dpc_01234 · [discuss](https://news.ycombinator.com/item?id=50897834)
10. **[Show HN: Ocelot – Compiled programming language for modelling programs with FSP](https://github.com/ocelotlang/ocelot)** — 5 points · 0 comments · by tiggerlicious · [discuss](https://news.ycombinator.com/item?id=50910147)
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
