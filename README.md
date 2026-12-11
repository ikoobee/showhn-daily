# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**中文**：Show HN 每日精选，独立开发者视角的 HN 日报——每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。

## Today

<!-- digest:start -->
**2026-12-11**

1. **[Show HN: Cekura – Benchmarking emotional intelligence in voice AI](https://news.ycombinator.com/item?id=50840628)** — 77 points · 41 comments · by atarus · [discuss](https://news.ycombinator.com/item?id=50840628)
2. **[Show HN: Underlay, Arch Linux full screen on a Mac without dual booting](https://seg6.space/underlay/)** — 71 points · 37 comments · by seg6 · [discuss](https://news.ycombinator.com/item?id=50848651)
3. **[Show HN: Muscle.fyi – a 3D atlas of muscles and the exercises that work them](https://muscle.fyi/)** — 47 points · 13 comments · by kontsedal · [discuss](https://news.ycombinator.com/item?id=50837739)
4. **[Show HN: pistograph - Design and 3D print a pyramid relief](https://pistograph.com)** — 13 points · 10 comments · by TraustiThor · [discuss](https://news.ycombinator.com/item?id=50843268)
5. **[Show HN: Merrai – A General Interface for AI with Interoperable Context](https://merrai.co/)** — 10 points · 10 comments · by majmal · [discuss](https://news.ycombinator.com/item?id=50842487)
6. **[Show HN: I built a desktop app for creating and exporting color systems](https://colorschemer.com/app)** — 9 points · 3 comments · by maxsavin · [discuss](https://news.ycombinator.com/item?id=50846278)
7. **[Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/)** — 8 points · 4 comments · by simedw · [discuss](https://news.ycombinator.com/item?id=50838363)
8. **[Show HN: Fennec – Open-source, self-hostable home for any coding agent](https://runfennec.com/)** — 7 points · 3 comments · by Edward40 · [discuss](https://news.ycombinator.com/item?id=50840570)
9. **[Show HN: Krewbot – Open-source Muse alternative that runs on your Mac](https://github.com/krewbot-organization/LocalMuse)** — 6 points · 4 comments · by personalaimustb · [discuss](https://news.ycombinator.com/item?id=50847033)
10. **[Show HN: Fenshot, a chess PDF reader where every diagram becomes a board](https://fenshot.com/read/)** — 6 points · 1 comments · by scoriiu · [discuss](https://news.ycombinator.com/item?id=50837604)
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
