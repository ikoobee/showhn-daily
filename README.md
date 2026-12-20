# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-20**

1. **[Show HN: ESP-DECT, a DECT base station on a $5 ESP32-S3, no DECT chip](https://github.com/gianklug/esp-dect)** — 54 points · 10 comments · by coderion · [discuss](https://news.ycombinator.com/item?id=50972864)
2. **[Show HN: A live map of what your agents are doing](https://github.com/ktataa/patchbay)** — 26 points · 8 comments · by bazzouka · [discuss](https://news.ycombinator.com/item?id=50964416)
3. **[Show HN: Infinite Christmas Tree Zoom](https://antoinemopa.github.io/tree-2026/?m=eyJ0IjoiTWVycnkgQ2hyaXN0bWFzIEhOISIsImIiOiIifQ)** — 14 points · 8 comments · by antoineMoPa · [discuss](https://news.ycombinator.com/item?id=50970661)
4. **[Show HN: Voxel Car Game (WebGL)](https://nergal.se)** — 11 points · 11 comments · by nergal · [discuss](https://news.ycombinator.com/item?id=50963595)
5. **[Show HN: Color Matching Game – How accurately can you mix colors by eye?](https://colormatchinggame.app/)** — 7 points · 4 comments · by zhifenzhu · [discuss](https://news.ycombinator.com/item?id=50972852)
6. **[Show HN: Lambda VPN – A Mac VPN Using AWS Lambda or Google Runner](https://github.com/jonclegg/lambda-vpn)** — 6 points · 4 comments · by thefourthchime · [discuss](https://news.ycombinator.com/item?id=50970920)
7. **[Show HN: Your Website Through a Buyer's Eyes](https://arcglass.io/review/)** — 5 points · 1 comments · by alladi-arcglass · [discuss](https://news.ycombinator.com/item?id=50967275)
8. **[Show HN: Hyper-Palace 4D – Real-time 4D walkthrough in one HTML file](https://github.com/jeboldman-rgb/hyper-palace-4d)** — 5 points · 0 comments · by Jeboldman · [discuss](https://news.ycombinator.com/item?id=50970312)
9. **[Show HN: Generate clip-art word posters from 2005](https://postermaker2000.com/)** — 5 points · 0 comments · by Jean-Philipe · [discuss](https://news.ycombinator.com/item?id=50968596)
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
