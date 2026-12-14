# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**中文**：Show HN 每日精选，独立开发者视角的 HN 日报——每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。

## Today

<!-- digest:start -->
**2026-12-15**

1. **[Show HN: Clackety – Mechanical keyboard sounds for the web](https://clackety.hunvreus.workers.dev/)** — 42 points · 16 comments · by hunvreus · [discuss](https://news.ycombinator.com/item?id=50888820)
2. **[Show HN: Just Dashboard – a self-hosted control panel for a single Linux server](https://github.com/JustDashboard/Just-Dashboard)** — 32 points · 11 comments · by Wayy10 · [discuss](https://news.ycombinator.com/item?id=50885345)
3. **[Show HN: TabRetake – Re-record app demos from JSON using Playwright and FFmpeg](https://github.com/gnawbit/tabretake)** — 21 points · 1 comments · by gnawbit · [discuss](https://news.ycombinator.com/item?id=50890206)
4. **[Show HN: A robot that physically operate an iPhone](https://github.com/physiclaw/PhysiClaw)** — 19 points · 10 comments · by qiaoqian · [discuss](https://news.ycombinator.com/item?id=50884028)
5. **[Show HN: An open-source linter for SKILL.md where every rule quotes the docs](https://github.com/skillland-io/skill-validator)** — 18 points · 2 comments · by elv1s42 · [discuss](https://news.ycombinator.com/item?id=50889337)
6. **[Show HN: Pomar – Small, fast compiling, system programming language](https://bbodi.github.io/pomarlang/)** — 16 points · 23 comments · by bbodi · [discuss](https://news.ycombinator.com/item?id=50891170)
7. **[Show HN: P3dK – a 3D-printing workbench that runs in the browser](https://p3dk.com/)** — 11 points · 1 comments · by jonhinman · [discuss](https://news.ycombinator.com/item?id=50890802)
8. **[Show HN: DevBeacon – See which AI coding agents need you, from the Mac notch](https://www.mjanssen.nl/devbeacon/)** — 10 points · 0 comments · by marc0janssen · [discuss](https://news.ycombinator.com/item?id=50891117)
9. **[Show HN: I built a multiplayer RTS game using GPT-Astra 6.3](https://www.rtsonline.io/)** — 8 points · 7 comments · by nickandbro · [discuss](https://news.ycombinator.com/item?id=50890645)
10. **[Show HN: Metro – octilinear transit map layout](https://dawnofthe.dad/metro)** — 7 points · 1 comments · by userundefined · [discuss](https://news.ycombinator.com/item?id=50884001)
<!-- digest:end -->

> Rules: Show HN posts from the last 24 hours above a points threshold, Top 10 by score, fewer if fewer qualify.
> Data source: [Algolia Hacker News API](https://hn.algolia.com/api) — keyless public API, no approval queue, no vendor lock-in.

## What is this

- No install, no config — this README **is** the daily digest
- The whole pipeline is [`scripts/daily.py`](scripts/daily.py), a single pure-stdlib Python script: fetch → render → archive → commit, unattended
- Full monthly history in [daily/](daily/)

## Why this one

| | showhn-daily | Typical HN digests |
|---|---|---|
| Angle | Show HN = makers showing their own work — indie-maker perspective by nature | General tech news |
| Maintenance | Zero human effort: open code, transparent pipeline, auto watchdog on failure | Human curation or black-box services |
| Form | Git repo + full history + RSS | Email/webpage, history hard to reach |

## Follow

- **Watch** this repo (Watch → Custom → Releases)
- **RSS**: add `https://github.com/ikoobee/showhn-daily/commits/main.atom` to your reader

## Contributing

- Want different filters (points threshold / item count / window)? They are four constants at the top of `scripts/daily.py` — open an issue or PR
- Want to reuse the "keyless public API + scheduled GitHub Actions commits" pattern? One file, MIT, take it

## License

MIT
