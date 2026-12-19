# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-19**

1. **[Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp)** — 283 points · 86 comments · by V3sr · [discuss](https://news.ycombinator.com/item?id=50956530)
2. **[Show HN: Fredrin.com – The Multiplayer Software Factory](https://www.fredrin.com)** — 47 points · 35 comments · by jaequery · [discuss](https://news.ycombinator.com/item?id=50948678)
3. **[Show HN: Femto – Pico CSS rewritten as vanilla CSS](https://femto.style)** — 18 points · 1 comments · by xd1936 · [discuss](https://news.ycombinator.com/item?id=50953660)
4. **[Show HN: Interactive map of who's funding whom in AI boom. Rabbit hole goes deep](https://valuationvertigo.com)** — 14 points · 3 comments · by oron · [discuss](https://news.ycombinator.com/item?id=50949528)
5. **[Show HN: WiseTom, a personal tutor that helps you learn and remember anything](https://wisetom.com/practice/)** — 13 points · 6 comments · by learningcadence · [discuss](https://news.ycombinator.com/item?id=50948957)
6. **[Show HN: Assert – A new way to review software](https://news.ycombinator.com/item?id=50957838)** — 10 points · 11 comments · by devinplumb · [discuss](https://news.ycombinator.com/item?id=50957838)
7. **[Show HN: I built a calendar where to-do list is part of the event](https://apps.apple.com/ph/app/daily-planner-zesfy/id6479947874)** — 8 points · 7 comments · by whyinside · [discuss](https://news.ycombinator.com/item?id=50951007)
8. **[Show HN: OCR Arena, the fastest way to benchmark OCR](https://www.ocrarena.ai)** — 7 points · 2 comments · by vdub · [discuss](https://news.ycombinator.com/item?id=50955089)
9. **[Show HN: Formal Verification for TypeScript](https://news.ycombinator.com/item?id=50954111)** — 7 points · 1 comments · by aidenyb · [discuss](https://news.ycombinator.com/item?id=50954111)
10. **[Show HN: Which way should your coffee lid hole point?](https://suvakov.github.io/vibes/CoffeeCupNavigation/index.html)** — 7 points · 1 comments · by msuvakov · [discuss](https://news.ycombinator.com/item?id=50952125)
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
