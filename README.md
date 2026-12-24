# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-24**

1. **[Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/)** — 428 points · 195 comments · by hubraumhugo · [discuss](https://news.ycombinator.com/item?id=51026332)
2. **[Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://github.com/erfanzar/inferrex)** — 318 points · 97 comments · by erfanzar · [discuss](https://news.ycombinator.com/item?id=51022963)
3. **[Show HN: Cubicles](https://karimmaassen.com/cubicles/)** — 52 points · 25 comments · by karimmaassen · [discuss](https://news.ycombinator.com/item?id=51021826)
4. **[Show HN: Jade – A local-first Markdown workspace for humans and AI agents](https://github.com/ianchitdas/Jade)** — 18 points · 7 comments · by anchit555 · [discuss](https://news.ycombinator.com/item?id=51022099)
5. **[Show HN: HN Wrapped 2026](https://hn-wrapped.kadoa.com)** — 16 points · 1 comments · by hubraumhugo · [discuss](https://news.ycombinator.com/item?id=51023598)
6. **[Show HN: Ski simulator in the Swiss Alps (real geo data)](https://games.appbrain.com/game/ski)** — 11 points · 9 comments · by uwemaurer · [discuss](https://news.ycombinator.com/item?id=51026102)
7. **[Show HN: I log AI outages, breaches, CVEs, capability, etc. from 170 sources](https://singularityrecord.com)** — 9 points · 2 comments · by thallaran · [discuss](https://news.ycombinator.com/item?id=51025861)
8. **[Show HN: Building is easy now. Knowing what to build isn't.Shipquest fixes that](https://shipquest.app/)** — 7 points · 3 comments · by Quise2003 · [discuss](https://news.ycombinator.com/item?id=51020646)
9. **[Show HN: Say Sans – see how English sounds](https://adam.am/saysans/)** — 6 points · 1 comments · by adammiribyan · [discuss](https://news.ycombinator.com/item?id=51028540)
10. **[Show HN: Pinnacle OS – An OS for phones, written from scratch in Rust](https://pinnacle-os.eu)** — 6 points · 1 comments · by jvanveen · [discuss](https://news.ycombinator.com/item?id=51022740)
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
