# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-21**

1. **[Show HN: A web browser for going down rabbit holes](https://news.ycombinator.com/item?id=50975131)** — 458 points · 197 comments · by johndamaia · [discuss](https://news.ycombinator.com/item?id=50975131)
2. **[Show HN: Open list of 51 direct cancellation links and refund dispute scripts](https://github.com/hitxueliang/cancel-without-pain)** — 148 points · 14 comments · by JiachengMiao25 · [discuss](https://news.ycombinator.com/item?id=50977377)
3. **[Show HN: Vespin – a Slack style workspace for coding agents](https://vespin.dev/)** — 12 points · 16 comments · by dean_stratakos · [discuss](https://news.ycombinator.com/item?id=50978303)
4. **[Show HN: A City Builder Game](https://tiberava.online/)** — 8 points · 2 comments · by gptwizard · [discuss](https://news.ycombinator.com/item?id=50977137)
5. **[Show HN: Motionscript – open-source motion graphics for humans and AI agents](https://motionscript.dev)** — 6 points · 5 comments · by kevinoliveira · [discuss](https://news.ycombinator.com/item?id=50980645)
6. **[Show HN: Sourcing All Marian McPartland Piano Jazz Episodes](https://pianojazz.nyc)** — 6 points · 2 comments · by seedlessmike · [discuss](https://news.ycombinator.com/item?id=50979748)
7. **[Show HN: I built a narrative game about running a thrift shop in early 2000s](https://store.steampowered.com/app/2961120/Shop_Crush/)** — 6 points · 2 comments · by hollowlimb · [discuss](https://news.ycombinator.com/item?id=50975399)
8. **[Show HN: I designed a nonogram-crossword hybrid to improve my kid's handwriting](https://nounogram.com/)** — 6 points · 0 comments · by kristjan · [discuss](https://news.ycombinator.com/item?id=50980259)
9. **[Show HN: Kanon – the Oberon for algorithmic composition of symbolic music](https://news.ycombinator.com/item?id=50976084)** — 6 points · 0 comments · by Rochus · [discuss](https://news.ycombinator.com/item?id=50976084)
10. **[Show HN: A low-cost Frame.io replacement, pay-by-use (and the Future of SaaS)](https://news.ycombinator.com/item?id=50983673)** — 5 points · 4 comments · by somid3 · [discuss](https://news.ycombinator.com/item?id=50983673)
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
