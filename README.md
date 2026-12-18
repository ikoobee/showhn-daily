# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-18**

1. **[Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like decode speed](https://github.com/FedNazar/KittenRed)** — 66 points · 20 comments · by FedNazar · [discuss](https://news.ycombinator.com/item?id=50944081)
2. **[Show HN: My DeepSeek Harness Plugins: Kanban, Handoff, Sidecar, YAML Workflows](https://lukstei.com/dsh-plugins/)** — 63 points · 9 comments · by weidlingc · [discuss](https://news.ycombinator.com/item?id=50943885)
3. **[Show HN: 99% compatible MIT-licensed cleanroom implementation of Apple IIe ROM](https://openii.gs/)** — 55 points · 18 comments · by justanother · [discuss](https://news.ycombinator.com/item?id=50936289)
4. **[Show HN: Whiteboard (YC W26) – code review for the 10k-line PR](https://whiteboard.build/)** — 49 points · 19 comments · by sidharthkmenon · [discuss](https://news.ycombinator.com/item?id=50941287)
5. **[Show HN: We built an ML engineer agent that topped OpenAI's MLE-bench](https://www.impulselabs.ai/)** — 29 points · 3 comments · by ecballer17 · [discuss](https://news.ycombinator.com/item?id=50936869)
6. **[Show HN: Gta4-reversed – Clean-room C++20 runtime reimplementation of GTA IV](https://github.com/master4824/gta4-reversed)** — 14 points · 3 comments · by master48 · [discuss](https://news.ycombinator.com/item?id=50939675)
7. **[Show HN: Dotplane, SQL editor with built-in data analysis](https://dotplane.ai/app)** — 11 points · 6 comments · by recp · [discuss](https://news.ycombinator.com/item?id=50944071)
8. **[Show HN: We ported our full desktop email client to terminal, because why not?](https://mattermail.app/terminal)** — 10 points · 4 comments · by leonaves · [discuss](https://news.ycombinator.com/item?id=50941198)
9. **[Show HN: I read 42,793 Steam demo pages; over 1 in 5 disclose generative AI](https://github.com/inoion/Stream-Next-Fest)** — 9 points · 2 comments · by inoion · [discuss](https://news.ycombinator.com/item?id=50933884)
10. **[Show HN: Evatype: English Fonts Derived from Neon Genesis Evangelion](https://evatype.dev/)** — 7 points · 6 comments · by acheong08 · [discuss](https://news.ycombinator.com/item?id=50937635)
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
