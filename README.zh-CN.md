# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-17**

1. **[Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/)** — 267 points · 59 comments · by pmandelstein · [discuss](https://news.ycombinator.com/item?id=50927560)
2. **[Show HN: I made a Gmail extension that finds out the person behind an email](https://chromewebstore.google.com/detail/mailaccess-who-sent-this/jpjfljhokpccffgajgnmlakkcgmllcmd)** — 105 points · 6 comments · by coding-maniac · [discuss](https://news.ycombinator.com/item?id=50919111)
3. **[Show HN: A relief map you can pour water on](https://tactile.earth/cloudburst/)** — 81 points · 13 comments · by andyszy · [discuss](https://news.ycombinator.com/item?id=50924255)
4. **[Show HN: WikiTV – Watch any Wikipedia article as a live-generated TV show](https://television.wiki/)** — 17 points · 17 comments · by albtaiuti · [discuss](https://news.ycombinator.com/item?id=50916764)
5. **[Show HN: Arden, open-source, local-first personal agent for Mac](https://github.com/arden-hq/arden)** — 12 points · 1 comments · by pos1mortem · [discuss](https://news.ycombinator.com/item?id=50927116)
6. **[Show HN: Media Search – Offline semantic search for Android (EmbeddingGemma 2)](https://github.com/sohamw03/media-search)** — 11 points · 1 comments · by sohamw03 · [discuss](https://news.ycombinator.com/item?id=50923482)
7. **[Show HN: Pocket Models – Nostalgic Open-World AI Model Catching Game](https://pocketmodels.riskgaming.com/welcome)** — 7 points · 0 comments · by dancric · [discuss](https://news.ycombinator.com/item?id=50922709)
8. **[Show HN: Pam – Native PHP runtime for servers, desktop and mobile apps](https://github.com/push-in/pam)** — 6 points · 2 comments · by davidbalbino · [discuss](https://news.ycombinator.com/item?id=50920485)
9. **[Show HN: PolyAct – A coding agent that works on multiple tasks in parallel](https://github.com/ringlochid/polyact-cli)** — 6 points · 0 comments · by ringlochid · [discuss](https://news.ycombinator.com/item?id=50926652)
10. **[Show HN: Relay – Open-source Postman/Bruno alternative for Mac written in Swift](https://relayhttp.com)** — 6 points · 0 comments · by harrisonhope · [discuss](https://news.ycombinator.com/item?id=50921514)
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
