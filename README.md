# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-31**

1. **[Show HN: Strict – Peer-to-peer Mac screen sharing powered by Tailscale](https://strict.ai/blog/peer-to-peer-mac-screen-sharing)** — 63 points · 28 comments · by jjeremycai · [discuss](https://news.ycombinator.com/item?id=51122864)
2. **[Show HN: Much Faster Rust Compiles](https://github.com/eisbaw/rustc-brr)** — 24 points · 13 comments · by eisbaw · [discuss](https://news.ycombinator.com/item?id=51121230)
3. **[Show HN: Hack is now optimized for iPhone Duo, plus toggle to block AI posts](https://news.ycombinator.com/item?id=51121498)** — 18 points · 3 comments · by busymom0 · [discuss](https://news.ycombinator.com/item?id=51121498)
4. **[Show HN: I indexed 200k UI components so Claude stops building its own](https://github.com/mishafyi/OpenDesign-MCP)** — 18 points · 2 comments · by mishazero · [discuss](https://news.ycombinator.com/item?id=51123786)
5. **[Show HN: Agnet Native Software Factory](https://github.com/rpgeeganage/useless_os)** — 14 points · 0 comments · by poc-projects · [discuss](https://news.ycombinator.com/item?id=51123734)
6. **[Show HN: A colorful QR-like code w/ 10x text capacity and high distortion resist](https://github.com/minimaxir/qoolr)** — 11 points · 5 comments · by minimaxir · [discuss](https://news.ycombinator.com/item?id=51126393)
7. **[Show HN: 16MB speech recognition in web assembly](https://chuanqisun.github.io/warp-stt/)** — 10 points · 4 comments · by low_tech_punk · [discuss](https://news.ycombinator.com/item?id=51127639)
8. **[Show HN: Software Factory as Agent via OS](https://news.ycombinator.com/item?id=51123482)** — 10 points · 0 comments · by marked-down · [discuss](https://news.ycombinator.com/item?id=51123482)
9. **[Show HN: Git Orbit – Your GitHub activity as a pixel-art planet](https://mowhry.github.io/git-orbit/)** — 9 points · 6 comments · by jskb · [discuss](https://news.ycombinator.com/item?id=51120331)
10. **[Show HN: Nodra](https://playnodra.com/)** — 7 points · 2 comments · by a2ra-ms · [discuss](https://news.ycombinator.com/item?id=51124471)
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
