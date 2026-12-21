# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-21**

1. **[Show HN: A web browser for going down rabbit holes](https://news.ycombinator.com/item?id=50975131)** — 458 points · 197 comments · by johndamaia · [discuss](https://news.ycombinator.com/item?id=50975131)
2. **[Show HN: Open list of 51 direct cancellation links and refund dispute scripts](https://github.com/hitxueliang/cancel-without-pain)** — 148 points · 14 comments · by JiachengMiao25 · [discuss](https://news.ycombinator.com/item?id=50977377)
3. **[Show HN: Vespin – a Slack style workspace for coding agents](https://vespin.dev/)** — 12 points · 16 comments · by dean_stratakos · [discuss](https://news.ycombinator.com/item?id=50978303)
4. **[Show HN: A City Builder Game](https://tiberava.online/)** — 8 points · 2 comments · by gptwizard · [discuss](https://news.ycombinator.com/item?id=50977137)
5. **[Show HN: Motionscript – open-source motion graphics for humans and AI agents](https://motionscript.dev)** — 6 points · 5 comments · by kevinoliveira · [discuss](https://news.ycombinator.com/item?id=50980645)
6. **[Show HN: Sourcing All Marian McPartland Piano Jazz Episodes](https://pianojazz.nyc)** — 6 points · 2 comments · by seedlessmike · [discuss](https://news.ycombinator.com/item?id=50979748)
7. **[Show HN: I built a narrative game about running a thrift shop in early 2000s](https://store.steampowered.com/app/2961120/Shop_Crush/)** — 6 points · 2 comments · by hollowlimb · [discuss](https://news.ycombinator.com/item?id=50975399)
8. **[Show HN: I designed a nonogram-crossword hybrid to improve my kid's handwriting](https://nounogram.com/)** — 6 points · 0 comments · by kristjan · [discuss](https://news.ycombinator.com/item?id=50980259)
9. **[Show HN: Kanon – the Oberon for algorithmic composition of symbolic music](https://news.ycombinator.com/item?id=50976084)** — 6 points · 0 comments · by Rochus · [discuss](https://news.ycombinator.com/item?id=50976084)
10. **[Show HN: A low-cost Frame.io replacement, pay-by-use (and the Future of SaaS)](https://news.ycombinator.com/item?id=50983673)** — 5 points · 4 comments · by somid3 · [discuss](https://news.ycombinator.com/item?id=50983673)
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
