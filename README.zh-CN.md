# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-25**

1. **[Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti](https://mackgrenfell.com/berlin-wall)** — 264 points · 92 comments · by mektrik · [discuss](https://news.ycombinator.com/item?id=51035998)
2. **[Show HN: BUSE – Block Devices in Userspace](https://github.com/guilt/buse)** — 77 points · 37 comments · by vkaku · [discuss](https://news.ycombinator.com/item?id=51037202)
3. **[Show HN: Str – fast, Z3-verified x86-64 string library in a custom SIMD DSL](https://github.com/pg83/str)** — 16 points · 5 comments · by pg83 · [discuss](https://news.ycombinator.com/item?id=51036624)
4. **[Show HN: A 1.15 MB prompt injection model in TypeScript that runs in 0.15ms](https://github.com/anthod0/fast-prompt-guard)** — 14 points · 3 comments · by ocherry6622 · [discuss](https://news.ycombinator.com/item?id=51039292)
5. **[Show HN: Building an over-ambitious handheld virtual pet for my toddler](https://joshhummel.com/blog/mfvp/)** — 9 points · 1 comments · by jlh752 · [discuss](https://news.ycombinator.com/item?id=51036342)
6. **[Show HN: Kestrel.gg – Race to solve crosswords or solve co-op with friends](https://kestrel.gg/)** — 8 points · 0 comments · by epanastasi · [discuss](https://news.ycombinator.com/item?id=51041004)
7. **[Show HN: IGN featured our trailer [video]](https://www.youtube.com/watch?v=HmhwPYU-k7U)** — 6 points · 1 comments · by hollowlimb · [discuss](https://news.ycombinator.com/item?id=51041963)
8. **[Show HN: Make Your Own Keystrokes](https://onekeystroke.com/sound-lab)** — 6 points · 1 comments · by s-xyz · [discuss](https://news.ycombinator.com/item?id=51037410)
9. **[Show HN: Oncebitten – helps agents learn from errors and corrections](https://github.com/bcmyguest/oncebitten)** — 5 points · 3 comments · by bcmyguest · [discuss](https://news.ycombinator.com/item?id=51039128)
10. **[Show HN: Scat, Forever](https://scat.greg.technology/)** — 5 points · 2 comments · by gregsadetsky · [discuss](https://news.ycombinator.com/item?id=51046862)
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
