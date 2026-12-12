# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**中文**：Show HN 每日精选，独立开发者视角的 HN 日报——每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。

## Today

<!-- digest:start -->
**2026-12-13**

1. **[Show HN: Building a Peer to Peer "Internet"](https://github.com/plainprince/pwb)** — 113 points · 65 comments · by plainprince · [discuss](https://news.ycombinator.com/item?id=50864434)
2. **[Show HN: AI Era: an open timeline of artificial intelligence since 1700](https://eraofai.org/)** — 88 points · 32 comments · by baursha · [discuss](https://news.ycombinator.com/item?id=50861666)
3. **[Show HN: Egron, an open-source macOS firewall in the spirit of Little Snitch](https://github.com/Azzurriii/egron)** — 28 points · 10 comments · by azzurriii · [discuss](https://news.ycombinator.com/item?id=50865651)
4. **[Show HN: RDUI – Reaction Diffusion Sandbox (WebGPU)](https://rdui.app)** — 21 points · 3 comments · by danwills · [discuss](https://news.ycombinator.com/item?id=50862399)
5. **[Show HN: Turning an old iPad into an always-on wall dashboard](https://hzqtc.github.io/2026/11/turn-an-old-ipad-into-a-wall-dashboard-with-glance.html)** — 19 points · 9 comments · by hzqtc · [discuss](https://news.ycombinator.com/item?id=50863119)
6. **[Show HN: Local agent memory that learns from agent trajectories, in Rust](https://github.com/A79-ai/ampup-memory)** — 12 points · 7 comments · by irodov_rg · [discuss](https://news.ycombinator.com/item?id=50856791)
7. **[Show HN: No Slop UI](https://no-slop-ui.dev/)** — 10 points · 8 comments · by LeoStehlik · [discuss](https://news.ycombinator.com/item?id=50865101)
8. **[Show HN: GPT-6.3 Astra and Gemini made GEB videos and playgrounds](https://www.signalandnoise.email/projects/geb-astra/)** — 10 points · 8 comments · by synthiacipher · [discuss](https://news.ycombinator.com/item?id=50862998)
9. **[Show HN: Box2D v3 fluids via liquidfun in WASM SIMD and workers](https://birchlabs.co.uk/mizuha-cosmos/)** — 8 points · 3 comments · by Birch-san · [discuss](https://news.ycombinator.com/item?id=50859513)
10. **[Show HN: Brevier –  a reading browser on Rust (no webview, no CSS, no JS)](https://brevier.bizibah.com/)** — 5 points · 2 comments · by gurov · [discuss](https://news.ycombinator.com/item?id=50864792)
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
