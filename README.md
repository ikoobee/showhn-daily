# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-19**

1. **[Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp)** — 283 points · 86 comments · by V3sr · [discuss](https://news.ycombinator.com/item?id=50956530)
2. **[Show HN: Fredrin.com – The Multiplayer Software Factory](https://www.fredrin.com)** — 47 points · 35 comments · by jaequery · [discuss](https://news.ycombinator.com/item?id=50948678)
3. **[Show HN: Femto – Pico CSS rewritten as vanilla CSS](https://femto.style)** — 18 points · 1 comments · by xd1936 · [discuss](https://news.ycombinator.com/item?id=50953660)
4. **[Show HN: Interactive map of who's funding whom in AI boom. Rabbit hole goes deep](https://valuationvertigo.com)** — 14 points · 3 comments · by oron · [discuss](https://news.ycombinator.com/item?id=50949528)
5. **[Show HN: WiseTom, a personal tutor that helps you learn and remember anything](https://wisetom.com/practice/)** — 13 points · 6 comments · by learningcadence · [discuss](https://news.ycombinator.com/item?id=50948957)
6. **[Show HN: Assert – A new way to review software](https://news.ycombinator.com/item?id=50957838)** — 10 points · 11 comments · by devinplumb · [discuss](https://news.ycombinator.com/item?id=50957838)
7. **[Show HN: I built a calendar where to-do list is part of the event](https://apps.apple.com/ph/app/daily-planner-zesfy/id6479947874)** — 8 points · 7 comments · by whyinside · [discuss](https://news.ycombinator.com/item?id=50951007)
8. **[Show HN: OCR Arena, the fastest way to benchmark OCR](https://www.ocrarena.ai)** — 7 points · 2 comments · by vdub · [discuss](https://news.ycombinator.com/item?id=50955089)
9. **[Show HN: Formal Verification for TypeScript](https://news.ycombinator.com/item?id=50954111)** — 7 points · 1 comments · by aidenyb · [discuss](https://news.ycombinator.com/item?id=50954111)
10. **[Show HN: Which way should your coffee lid hole point?](https://suvakov.github.io/vibes/CoffeeCupNavigation/index.html)** — 7 points · 1 comments · by msuvakov · [discuss](https://news.ycombinator.com/item?id=50952125)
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
