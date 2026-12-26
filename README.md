# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-26**

1. **[Show HN: Open-source Pixel Art games harness](https://pixelart.studio/)** — 87 points · 55 comments · by legocoder · [discuss](https://news.ycombinator.com/item?id=51048456)
2. **[Show HN: Rejigged - New Designs from Technic sets you already own](https://rejigged.app/)** — 79 points · 22 comments · by watersb1323 · [discuss](https://news.ycombinator.com/item?id=51051252)
3. **[Show HN: Rogue – Edit open-weight language models without using a refusal vector](https://github.com/italianconcerto/roguelm)** — 78 points · 10 comments · by johnnysilicio · [discuss](https://news.ycombinator.com/item?id=51051890)
4. **[Show HN: Kiri – macOS text editor with SSH, GB files, and live Markdown preview](https://github.com/ErikHellman/kiri/)** — 59 points · 51 comments · by ehellman · [discuss](https://news.ycombinator.com/item?id=51051509)
5. **[Show HN: Microsprite – Pixel art editor with Godot/Phaser export and MCP](https://microsprite.com/)** — 49 points · 13 comments · by mighil · [discuss](https://news.ycombinator.com/item?id=51051388)
6. **[Show HN: Swift Native – iOS and Android apps in Swift with hot reload](https://github.com/cl3m/swift-native)** — 42 points · 13 comments · by cl3m · [discuss](https://news.ycombinator.com/item?id=51049676)
7. **[Show HN: "Full Weights" DeepSeek v4.1 Flash, 2x M5 Ultra 256GB, Tensor Parallel](https://github.com/cr0sh/leo-public)** — 35 points · 8 comments · by namjh · [discuss](https://news.ycombinator.com/item?id=51050915)
8. **[Show HN: Zr – Ruby compiler written in Ruby](https://github.com/ryanseys/zr)** — 18 points · 3 comments · by ryanseys · [discuss](https://news.ycombinator.com/item?id=51054032)
9. **[Show HN: Pinterest for Sideprojects](https://hacklab.so)** — 16 points · 4 comments · by mattbratos · [discuss](https://news.ycombinator.com/item?id=51050450)
10. **[Show HN: I built a browser from scratch in blood](https://github.com/context-dot-dev/blood-browser)** — 10 points · 2 comments · by TheYahiaBakour · [discuss](https://news.ycombinator.com/item?id=51055207)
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
