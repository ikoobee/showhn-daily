# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-25**

1. **[Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti](https://mackgrenfell.com/berlin-wall)** — 264 points · 92 comments · by mektrik · [discuss](https://news.ycombinator.com/item?id=51035998)
2. **[Show HN: BUSE – Block Devices in Userspace](https://github.com/guilt/buse)** — 77 points · 37 comments · by vkaku · [discuss](https://news.ycombinator.com/item?id=51037202)
3. **[Show HN: Str – fast, Z3-verified x86-64 string library in a custom SIMD DSL](https://github.com/pg83/str)** — 16 points · 5 comments · by pg83 · [discuss](https://news.ycombinator.com/item?id=51036624)
4. **[Show HN: A 1.15 MB prompt injection model in TypeScript that runs in 0.15ms](https://github.com/anthod0/fast-prompt-guard)** — 14 points · 3 comments · by ocherry6622 · [discuss](https://news.ycombinator.com/item?id=51039292)
5. **[Show HN: Building an over-ambitious handheld virtual pet for my toddler](https://joshhummel.com/blog/mfvp/)** — 9 points · 1 comments · by jlh752 · [discuss](https://news.ycombinator.com/item?id=51036342)
6. **[Show HN: Kestrel.gg – Race to solve crosswords or solve co-op with friends](https://kestrel.gg/)** — 8 points · 0 comments · by epanastasi · [discuss](https://news.ycombinator.com/item?id=51041004)
7. **[Show HN: IGN featured our trailer [video]](https://www.youtube.com/watch?v=HmhwPYU-k7U)** — 6 points · 1 comments · by hollowlimb · [discuss](https://news.ycombinator.com/item?id=51041963)
8. **[Show HN: Make Your Own Keystrokes](https://onekeystroke.com/sound-lab)** — 6 points · 1 comments · by s-xyz · [discuss](https://news.ycombinator.com/item?id=51037410)
9. **[Show HN: Oncebitten – helps agents learn from errors and corrections](https://github.com/bcmyguest/oncebitten)** — 5 points · 3 comments · by bcmyguest · [discuss](https://news.ycombinator.com/item?id=51039128)
10. **[Show HN: Scat, Forever](https://scat.greg.technology/)** — 5 points · 2 comments · by gregsadetsky · [discuss](https://news.ycombinator.com/item?id=51046862)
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
