# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-29**

1. **[Show HN: Stem Fission, a new music source separation model](https://github.com/facebookresearch/stem-fission)** — 111 points · 34 comments · by Reubend · [discuss](https://news.ycombinator.com/item?id=51094636)
2. **[Show HN: Learn to crew and skipper a yacht - theory and 3D simulated exercises](https://yacht-simulator.up.railway.app)** — 67 points · 14 comments · by Tomasmillar · [discuss](https://news.ycombinator.com/item?id=51093827)
3. **[Show HN: Temp Transfer – Private File Sharing with AES-256-GCM Encryption](https://temp-transfer.com/)** — 20 points · 0 comments · by ShadowUnknown · [discuss](https://news.ycombinator.com/item?id=51087979)
4. **[Show HN: Kalino – A 10 MB open-source alternative to OpenAI Skydive](https://github.com/anycua/kalino)** — 18 points · 2 comments · by unikcc · [discuss](https://news.ycombinator.com/item?id=51093831)
5. **[Show HN: Domegle – A decentralized, open-source Omegle alternative](https://news.ycombinator.com/item?id=51095001)** — 11 points · 11 comments · by json_bourne_ · [discuss](https://news.ycombinator.com/item?id=51095001)
6. **[Show HN: Poldrix – Self-hosted open-source data platform (AGPL-3.0)](https://github.com/poldrix-org/poldrix)** — 11 points · 0 comments · by poldrix-org · [discuss](https://news.ycombinator.com/item?id=51085264)
7. **[Show HN: Uncraq: Put Humpty Dumpty back together with AI in the browser](https://omalled.com/projects/apps/uncraq/)** — 9 points · 2 comments · by omalled · [discuss](https://news.ycombinator.com/item?id=51096951)
8. **[Show HN: Chorus Review – multimodal review to solve the code review bottleneck](https://buildwithchorus.com/review)** — 9 points · 1 comments · by arielr · [discuss](https://news.ycombinator.com/item?id=51098368)
9. **[Show HN: Open Marketing Agency – Autonomous SEO, Social, UGC, Launches on Hermes](https://github.com/useoma/openmarketing.agency)** — 8 points · 1 comments · by surajbeston · [discuss](https://news.ycombinator.com/item?id=51099731)
10. **[Show HN: Vim.ttf, Vim in a font, because why not](https://skorokithakis.github.io/vim.ttf/)** — 8 points · 0 comments · by stavros · [discuss](https://news.ycombinator.com/item?id=51086892)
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
