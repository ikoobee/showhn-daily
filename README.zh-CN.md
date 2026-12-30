# showhn-daily

> Show HN 每日精选 —— 独立开发者视角的 Hacker News 日报，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**本 README 就是日报本体**：每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。条目为 HN 原文标题（英文），故数据区保留原文。

## 今日精选

<!-- digest:start -->
**2026-12-30**

1. **[Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model](https://kantiai.com/)** — 227 points · 79 comments · by saretup · [discuss](https://news.ycombinator.com/item?id=51104266)
2. **[Show HN: Windows 3.1 ported to WebAssembly, no emulator or VM](https://john-leitch.github.io/win31.html)** — 182 points · 87 comments · by JohnLeitch · [discuss](https://news.ycombinator.com/item?id=51104864)
3. **[Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX](https://github.com/colombo-77/trapman)** — 115 points · 18 comments · by champike · [discuss](https://news.ycombinator.com/item?id=51102137)
4. **[Show HN: Running Qwen4-35B-A3B without quantization on a 4GB laptop GPU](https://github.com/AmaLS367/AmaFloat)** — 23 points · 11 comments · by Ama12 · [discuss](https://news.ycombinator.com/item?id=51102408)
5. **[Show HN: Night Photography Planner](https://starposure.com/)** — 21 points · 3 comments · by brianhama · [discuss](https://news.ycombinator.com/item?id=51102057)
6. **[Show HN: A word folding puzzle featuring a daily fox cartoon](https://foxmot.com/)** — 17 points · 5 comments · by pell · [discuss](https://news.ycombinator.com/item?id=51103957)
7. **[Show HN: VG – A heterogeneous parallel language for CPUs and GPUs](https://github.com/Kaiyao-Ge/vg-api)** — 15 points · 0 comments · by virtualkyrie · [discuss](https://news.ycombinator.com/item?id=51113247)
8. **[Show HN: CeDesk– MIT-licensed, self-hosted alternative to Freshdesk and Intercom](https://github.com/Cevanos/CeDesk)** — 13 points · 25 comments · by amoldwalunj · [discuss](https://news.ycombinator.com/item?id=51102981)
9. **[Show HN: Live California utility outage scoreboard and 24h storm replay](https://utilityscoreboard.com/)** — 10 points · 3 comments · by IntToDouble · [discuss](https://news.ycombinator.com/item?id=51111203)
10. **[Show HN: Proofsheet – open-source agentic video editing](https://proofsheet.cc/)** — 7 points · 0 comments · by qiqing · [discuss](https://news.ycombinator.com/item?id=51109091)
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
