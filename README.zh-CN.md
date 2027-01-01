# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2027-01-01**

1. **[Show HN: PhotoBomb3D – Print any image and fold it into a 3D cube](https://henrygetz.github.io/PhotoBomb3D/)** — 31 points · 1 comments · by photofold3d · [discuss](https://news.ycombinator.com/item?id=51143447)
2. **[Show HN: Convert raster images to editable SVGs in the browser – VectorRabbit](https://off-by-some.github.io/VectorRabbit/)** — 15 points · 1 comments · by off-by-some · [discuss](https://news.ycombinator.com/item?id=51141609)
3. **[Show HN: AdaShape 0.4 – a 3D modeler that tries to be uncomplicated](https://www.adashape.com)** — 11 points · 3 comments · by fsloth · [discuss](https://news.ycombinator.com/item?id=51130642)
4. **[Show HN: Voxel Viewer – Inspect 3D prints and sliced G-code as voxels in browser](https://stephenwil.github.io/voxel-viewer/?demo=gcode)** — 7 points · 1 comments · by stephenwil · [discuss](https://news.ycombinator.com/item?id=51141279)
5. **[Show HN: A ~1400 ELO chess engine in pure CSS. No JavaScript/WASM](https://github.com/mitchazj/pure-css-chess)** — 5 points · 5 comments · by mitchellazj · [discuss](https://news.ycombinator.com/item?id=51143334)
6. **[Show HN: Opus 5.6 My GitHub page is now an open-world game](https://news.ycombinator.com/item?id=51139658)** — 5 points · 5 comments · by k3ntaki · [discuss](https://news.ycombinator.com/item?id=51139658)
7. **[Show HN: Science Signals – AI finds the 5 most important science papers daily](https://sciencesignals.com/)** — 5 points · 5 comments · by MWB73 · [discuss](https://news.ycombinator.com/item?id=51135653)
8. **[Show HN: Have fun, cause trouble, be a duck](https://richardberwick.com/fun/)** — 5 points · 1 comments · by ricberw · [discuss](https://news.ycombinator.com/item?id=51139044)
9. **[Show HN: Creating lean proofs for more minor theories with public agents](https://github.com/rubberduckmaths/octonary-cubic)** — 5 points · 0 comments · by AnotherGoodName · [discuss](https://news.ycombinator.com/item?id=51141439)
10. **[Show HN: Pixelbear – mini apps on a Divoom MiniToo](https://pixelbear-97350c.pages.nakarmamana.ch/)** — 5 points · 0 comments · by alfanick · [discuss](https://news.ycombinator.com/item?id=51137708)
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
