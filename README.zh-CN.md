# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-26**

1. **[Show HN: Open-source Pixel Art games harness](https://pixelart.studio/)** — 87 points · 55 comments · by legocoder · [discuss](https://news.ycombinator.com/item?id=51048456)
2. **[Show HN: Rejigged - New Designs from Technic sets you already own](https://rejigged.app/)** — 79 points · 22 comments · by watersb1323 · [discuss](https://news.ycombinator.com/item?id=51051252)
3. **[Show HN: Rogue – Edit open-weight language models without using a refusal vector](https://github.com/italianconcerto/roguelm)** — 78 points · 10 comments · by johnnysilicio · [discuss](https://news.ycombinator.com/item?id=51051890)
4. **[Show HN: Kiri – macOS text editor with SSH, GB files, and live Markdown preview](https://github.com/ErikHellman/kiri/)** — 59 points · 51 comments · by ehellman · [discuss](https://news.ycombinator.com/item?id=51051509)
5. **[Show HN: Microsprite – Pixel art editor with Godot/Phaser export and MCP](https://microsprite.com/)** — 49 points · 13 comments · by mighil · [discuss](https://news.ycombinator.com/item?id=51051388)
6. **[Show HN: Swift Native – iOS and Android apps in Swift with hot reload](https://github.com/cl3m/swift-native)** — 42 points · 13 comments · by cl3m · [discuss](https://news.ycombinator.com/item?id=51049676)
7. **[Show HN: "Full Weights" DeepSeek v4.1 Flash, 2x M5 Ultra 256GB, Tensor Parallel](https://github.com/cr0sh/leo-public)** — 35 points · 8 comments · by namjh · [discuss](https://news.ycombinator.com/item?id=51050915)
8. **[Show HN: Zr – Ruby compiler written in Ruby](https://github.com/ryanseys/zr)** — 18 points · 3 comments · by ryanseys · [discuss](https://news.ycombinator.com/item?id=51054032)
9. **[Show HN: Pinterest for Sideprojects](https://hacklab.so)** — 16 points · 4 comments · by mattbratos · [discuss](https://news.ycombinator.com/item?id=51050450)
10. **[Show HN: I built a browser from scratch in blood](https://github.com/context-dot-dev/blood-browser)** — 10 points · 2 comments · by TheYahiaBakour · [discuss](https://news.ycombinator.com/item?id=51055207)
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
