# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-23**

1. **[Show HN: Native macOS Immich App](https://semblense.ricobeck.de)** — 89 points · 25 comments · by ricobecks · [discuss](https://news.ycombinator.com/item?id=51008514)
2. **[Show HN: Endless focus music mixed with voices from Apollo 11 Mission Control](https://apollo.rokas.dev/)** — 71 points · 35 comments · by prototo3 · [discuss](https://news.ycombinator.com/item?id=51006898)
3. **[Show HN: Paraph – Self-hosted Google Docs-style collaboration for Markdown](https://github.com/mr-karan/paraph)** — 61 points · 12 comments · by mr-karan · [discuss](https://news.ycombinator.com/item?id=51010129)
4. **[Show HN: Walk through Apple's first office](https://www.designshippers.com/apple/#walk)** — 55 points · 7 comments · by krm01 · [discuss](https://news.ycombinator.com/item?id=51010356)
5. **[Show HN: Hyvector – a modern SVG editor, released at the worst possible time](https://news.ycombinator.com/item?id=51003559)** — 46 points · 15 comments · by jansan · [discuss](https://news.ycombinator.com/item?id=51003559)
6. **[Show HN: Lone Lisp, a Freestanding Lisp for Linux](https://github.com/lone-lang/lone)** — 44 points · 12 comments · by matheusmoreira · [discuss](https://news.ycombinator.com/item?id=51011417)
7. **[Show HN: Self-hosted web scraping engine that bypasses any captcha and challenge](https://github.com/germondai/trawl)** — 27 points · 13 comments · by germondai · [discuss](https://news.ycombinator.com/item?id=51013633)
8. **[Show HN: Counting tree rotations without rotating the tree](https://enesunal.github.io/19states/)** — 23 points · 1 comments · by enesunal · [discuss](https://news.ycombinator.com/item?id=51009572)
9. **[Show HN: Kitbash-UI, UI component library for your software dev factories](https://github.com/plattegruber/kitbash-ui)** — 21 points · 3 comments · by pgruber · [discuss](https://news.ycombinator.com/item?id=51017713)
10. **[Show HN: A benchmark for Libc string/memory functions](https://github.com/ClickHouse/libcBench)** — 21 points · 0 comments · by zX41ZdbW · [discuss](https://news.ycombinator.com/item?id=51007158)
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
