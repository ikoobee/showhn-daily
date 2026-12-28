# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-28**

1. **[Show HN: OpenSurgery – practice surgery in your browser](https://www.opensurgery.com)** — 19 points · 17 comments · by samaralihussain · [discuss](https://news.ycombinator.com/item?id=51072218)
2. **[Show HN: Multiplayer ADE for Teams Alignment](https://chord.xerus.ai)** — 13 points · 3 comments · by raghav0610 · [discuss](https://news.ycombinator.com/item?id=51081274)
3. **[Show HN: An open 3D model of London you can walk, drive and fly around](https://open-3d-london.maxharrison.me)** — 9 points · 0 comments · by maxharrison · [discuss](https://news.ycombinator.com/item?id=51073855)
4. **[Show HN: Broland – Planetary simulation engine in the browser](https://github.com/adamveld12/broland)** — 7 points · 3 comments · by adamveld12 · [discuss](https://news.ycombinator.com/item?id=51081184)
5. **[Show HN: IconModel – Programmable vector icons (11.5k concepts, 25 operators)](https://icon.cooking/demo)** — 6 points · 1 comments · by alxzw · [discuss](https://news.ycombinator.com/item?id=51073744)
6. **[Show HN: FitCheck – estimate which local AI models your GPU can run](https://redlinecortex.itch.io/fitcheck)** — 6 points · 1 comments · by redlinecortex · [discuss](https://news.ycombinator.com/item?id=51073077)
7. **[Show HN:Turn your Claude Code and Codex logs into a 3D planet, in the browser](https://onemilliontoken.com)** — 6 points · 0 comments · by apherio · [discuss](https://news.ycombinator.com/item?id=51077548)
8. **[Show HN: A font that styles Markdown as you type](https://krzyzanowskim.com/notosans-markdown/)** — 6 points · 0 comments · by krzyzanowskim · [discuss](https://news.ycombinator.com/item?id=51077485)
9. **[Show HN: A fun chess game I made for my kid](https://chess-in-the-park.crisp-rain-5916.chatgpt.site)** — 5 points · 3 comments · by coziestSoup · [discuss](https://news.ycombinator.com/item?id=51073713)
10. **[Show HN: Hourglass – Step into 60 living historical eras](https://enterhourglass.com/)** — 5 points · 2 comments · by jfletcher64 · [discuss](https://news.ycombinator.com/item?id=51074360)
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
