# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-27**

1. **[Show HN: Touch screens for Home Assistant – esphome / lvgl](https://github.com/MaxGramser/homeassistant_espscreen)** — 242 points · 65 comments · by tuct · [discuss](https://news.ycombinator.com/item?id=51059526)
2. **[Show HN: An ESP32 Car Gauge](https://github.com/zhengnanli/round-gauge)** — 60 points · 22 comments · by subtlemuffins · [discuss](https://news.ycombinator.com/item?id=51069573)
3. **[Show HN: Last Page](https://last-page-game.vercel.app)** — 33 points · 20 comments · by Obi- · [discuss](https://news.ycombinator.com/item?id=51061284)
4. **[Show HN: WholeChip – Swift Metal 4.1 FP8 training (2.1–2.4× MLX) & M6 probes](https://github.com/RavenscarAI/WholeChip)** — 20 points · 5 comments · by barnabycarter · [discuss](https://news.ycombinator.com/item?id=51066633)
5. **[Show HN: NYC Overworld – a 1:1 free-roam Manhattan in the browser](https://nycoverworld.volkopat.me)** — 18 points · 7 comments · by volkopat2 · [discuss](https://news.ycombinator.com/item?id=51065080)
6. **[Show HN: LabStock – a marketplace for used and surplus lab equipment](https://www.labstock.shop/)** — 8 points · 1 comments · by jaskirat16 · [discuss](https://news.ycombinator.com/item?id=51070096)
7. **[Show HN: Lodge – Open-source alternative to Palantir Foundry](https://github.com/lodge-data/lodge)** — 7 points · 2 comments · by 047mark · [discuss](https://news.ycombinator.com/item?id=51061624)
8. **[Show HN: Monitoring My Happiness](https://vanhunteradams.com/Math/Journal/Journal.html)** — 7 points · 1 comments · by vha3 · [discuss](https://news.ycombinator.com/item?id=51065996)
9. **[Show HN: Hammer Time – De-stress by breaking glassware](https://muv.io/hammer)** — 6 points · 5 comments · by fivesigma · [discuss](https://news.ycombinator.com/item?id=51060530)
10. **[Show HN: Hacker News with the missing slop button](https://sloppy.news)** — 6 points · 0 comments · by remywang · [discuss](https://news.ycombinator.com/item?id=51071355)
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
