# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-20**

1. **[Show HN: ESP-DECT, a DECT base station on a $5 ESP32-S3, no DECT chip](https://github.com/gianklug/esp-dect)** — 54 points · 10 comments · by coderion · [discuss](https://news.ycombinator.com/item?id=50972864)
2. **[Show HN: A live map of what your agents are doing](https://github.com/ktataa/patchbay)** — 26 points · 8 comments · by bazzouka · [discuss](https://news.ycombinator.com/item?id=50964416)
3. **[Show HN: Infinite Christmas Tree Zoom](https://antoinemopa.github.io/tree-2026/?m=eyJ0IjoiTWVycnkgQ2hyaXN0bWFzIEhOISIsImIiOiIifQ)** — 14 points · 8 comments · by antoineMoPa · [discuss](https://news.ycombinator.com/item?id=50970661)
4. **[Show HN: Voxel Car Game (WebGL)](https://nergal.se)** — 11 points · 11 comments · by nergal · [discuss](https://news.ycombinator.com/item?id=50963595)
5. **[Show HN: Color Matching Game – How accurately can you mix colors by eye?](https://colormatchinggame.app/)** — 7 points · 4 comments · by zhifenzhu · [discuss](https://news.ycombinator.com/item?id=50972852)
6. **[Show HN: Lambda VPN – A Mac VPN Using AWS Lambda or Google Runner](https://github.com/jonclegg/lambda-vpn)** — 6 points · 4 comments · by thefourthchime · [discuss](https://news.ycombinator.com/item?id=50970920)
7. **[Show HN: Your Website Through a Buyer's Eyes](https://arcglass.io/review/)** — 5 points · 1 comments · by alladi-arcglass · [discuss](https://news.ycombinator.com/item?id=50967275)
8. **[Show HN: Hyper-Palace 4D – Real-time 4D walkthrough in one HTML file](https://github.com/jeboldman-rgb/hyper-palace-4d)** — 5 points · 0 comments · by Jeboldman · [discuss](https://news.ycombinator.com/item?id=50970312)
9. **[Show HN: Generate clip-art word posters from 2005](https://postermaker2000.com/)** — 5 points · 0 comments · by Jean-Philipe · [discuss](https://news.ycombinator.com/item?id=50968596)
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
