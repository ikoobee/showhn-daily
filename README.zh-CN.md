# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2027-01-02**

1. **[Show HN: OoOpsie – Out-of-order pipeline simulator and interactive explorer](https://ooopsie.dev/)** — 235 points · 103 comments · by mattgodbolt · [discuss](https://news.ycombinator.com/item?id=51146566)
2. **[Show HN: Plan all 12 months on one screen like a wall calendar, no scrolling](https://github.com/ianchitdas/Cadence)** — 114 points · 34 comments · by anchit555 · [discuss](https://news.ycombinator.com/item?id=51145206)
3. **[Show HN: Big Dill – Pickleball in the browser](https://playbigdill.com/)** — 50 points · 18 comments · by zhengmingw · [discuss](https://news.ycombinator.com/item?id=51148106)
4. **[Show HN: Math Skill Trees](https://mathy.game/skill-trees)** — 38 points · 5 comments · by gmays · [discuss](https://news.ycombinator.com/item?id=51152027)
5. **[Show HN: I built a local-first typesetting studio, Manicule](https://vnymay.github.io/Manicule/)** — 33 points · 15 comments · by VNyMay · [discuss](https://news.ycombinator.com/item?id=51145721)
6. **[Show HN: Yonder – Fast, real-time code sync over SSH for remote dev boxes](https://github.com/calebj0seph/yonder)** — 28 points · 3 comments · by calebj0seph · [discuss](https://news.ycombinator.com/item?id=51148930)
7. **[Show HN: mi1gba – Run Monkey Island 1 on a GBA](https://github.com/iamjackg/mi1gba)** — 27 points · 2 comments · by iamjackg · [discuss](https://news.ycombinator.com/item?id=51148773)
8. **[Show HN: I typeset 27,000 books to make a new literature archive](https://whimsy.fm/archive)** — 21 points · 20 comments · by michaelbenko · [discuss](https://news.ycombinator.com/item?id=51147606)
9. **[Show HN: Explore New York City in Lego](https://brandonbarker.me/brick-nyc/)** — 9 points · 10 comments · by ProjectBarks · [discuss](https://news.ycombinator.com/item?id=51151198)
10. **[Show HN: Porthog – See what's running on your localhost ports](https://github.com/sutharjay1/porthog)** — 9 points · 5 comments · by sutharjay1 · [discuss](https://news.ycombinator.com/item?id=51145950)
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
