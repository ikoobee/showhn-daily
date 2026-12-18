# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-18**

1. **[Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like decode speed](https://github.com/FedNazar/KittenRed)** — 66 points · 20 comments · by FedNazar · [discuss](https://news.ycombinator.com/item?id=50944081)
2. **[Show HN: My DeepSeek Harness Plugins: Kanban, Handoff, Sidecar, YAML Workflows](https://lukstei.com/dsh-plugins/)** — 63 points · 9 comments · by weidlingc · [discuss](https://news.ycombinator.com/item?id=50943885)
3. **[Show HN: 99% compatible MIT-licensed cleanroom implementation of Apple IIe ROM](https://openii.gs/)** — 55 points · 18 comments · by justanother · [discuss](https://news.ycombinator.com/item?id=50936289)
4. **[Show HN: Whiteboard (YC W26) – code review for the 10k-line PR](https://whiteboard.build/)** — 49 points · 19 comments · by sidharthkmenon · [discuss](https://news.ycombinator.com/item?id=50941287)
5. **[Show HN: We built an ML engineer agent that topped OpenAI's MLE-bench](https://www.impulselabs.ai/)** — 29 points · 3 comments · by ecballer17 · [discuss](https://news.ycombinator.com/item?id=50936869)
6. **[Show HN: Gta4-reversed – Clean-room C++20 runtime reimplementation of GTA IV](https://github.com/master4824/gta4-reversed)** — 14 points · 3 comments · by master48 · [discuss](https://news.ycombinator.com/item?id=50939675)
7. **[Show HN: Dotplane, SQL editor with built-in data analysis](https://dotplane.ai/app)** — 11 points · 6 comments · by recp · [discuss](https://news.ycombinator.com/item?id=50944071)
8. **[Show HN: We ported our full desktop email client to terminal, because why not?](https://mattermail.app/terminal)** — 10 points · 4 comments · by leonaves · [discuss](https://news.ycombinator.com/item?id=50941198)
9. **[Show HN: I read 42,793 Steam demo pages; over 1 in 5 disclose generative AI](https://github.com/inoion/Stream-Next-Fest)** — 9 points · 2 comments · by inoion · [discuss](https://news.ycombinator.com/item?id=50933884)
10. **[Show HN: Evatype: English Fonts Derived from Neon Genesis Evangelion](https://evatype.dev/)** — 7 points · 6 comments · by acheong08 · [discuss](https://news.ycombinator.com/item?id=50937635)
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
