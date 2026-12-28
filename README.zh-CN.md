# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-28**

1. **[Show HN: OpenSurgery – practice surgery in your browser](https://www.opensurgery.com)** — 19 points · 17 comments · by samaralihussain · [discuss](https://news.ycombinator.com/item?id=51072218)
2. **[Show HN: Multiplayer ADE for Teams Alignment](https://chord.xerus.ai)** — 13 points · 3 comments · by raghav0610 · [discuss](https://news.ycombinator.com/item?id=51081274)
3. **[Show HN: An open 3D model of London you can walk, drive and fly around](https://open-3d-london.maxharrison.me)** — 9 points · 0 comments · by maxharrison · [discuss](https://news.ycombinator.com/item?id=51073855)
4. **[Show HN: Broland – Planetary simulation engine in the browser](https://github.com/adamveld12/broland)** — 7 points · 3 comments · by adamveld12 · [discuss](https://news.ycombinator.com/item?id=51081184)
5. **[Show HN: IconModel – Programmable vector icons (11.5k concepts, 25 operators)](https://icon.cooking/demo)** — 6 points · 1 comments · by alxzw · [discuss](https://news.ycombinator.com/item?id=51073744)
6. **[Show HN: FitCheck – estimate which local AI models your GPU can run](https://redlinecortex.itch.io/fitcheck)** — 6 points · 1 comments · by redlinecortex · [discuss](https://news.ycombinator.com/item?id=51073077)
7. **[Show HN:Turn your Claude Code and Codex logs into a 3D planet, in the browser](https://onemilliontoken.com)** — 6 points · 0 comments · by apherio · [discuss](https://news.ycombinator.com/item?id=51077548)
8. **[Show HN: A font that styles Markdown as you type](https://krzyzanowskim.com/notosans-markdown/)** — 6 points · 0 comments · by krzyzanowskim · [discuss](https://news.ycombinator.com/item?id=51077485)
9. **[Show HN: A fun chess game I made for my kid](https://chess-in-the-park.crisp-rain-5916.chatgpt.site)** — 5 points · 3 comments · by coziestSoup · [discuss](https://news.ycombinator.com/item?id=51073713)
10. **[Show HN: Hourglass – Step into 60 living historical eras](https://enterhourglass.com/)** — 5 points · 2 comments · by jfletcher64 · [discuss](https://news.ycombinator.com/item?id=51074360)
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
