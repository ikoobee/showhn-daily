# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-17**

1. **[Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/)** — 267 points · 59 comments · by pmandelstein · [discuss](https://news.ycombinator.com/item?id=50927560)
2. **[Show HN: I made a Gmail extension that finds out the person behind an email](https://chromewebstore.google.com/detail/mailaccess-who-sent-this/jpjfljhokpccffgajgnmlakkcgmllcmd)** — 105 points · 6 comments · by coding-maniac · [discuss](https://news.ycombinator.com/item?id=50919111)
3. **[Show HN: A relief map you can pour water on](https://tactile.earth/cloudburst/)** — 81 points · 13 comments · by andyszy · [discuss](https://news.ycombinator.com/item?id=50924255)
4. **[Show HN: WikiTV – Watch any Wikipedia article as a live-generated TV show](https://television.wiki/)** — 17 points · 17 comments · by albtaiuti · [discuss](https://news.ycombinator.com/item?id=50916764)
5. **[Show HN: Arden, open-source, local-first personal agent for Mac](https://github.com/arden-hq/arden)** — 12 points · 1 comments · by pos1mortem · [discuss](https://news.ycombinator.com/item?id=50927116)
6. **[Show HN: Media Search – Offline semantic search for Android (EmbeddingGemma 2)](https://github.com/sohamw03/media-search)** — 11 points · 1 comments · by sohamw03 · [discuss](https://news.ycombinator.com/item?id=50923482)
7. **[Show HN: Pocket Models – Nostalgic Open-World AI Model Catching Game](https://pocketmodels.riskgaming.com/welcome)** — 7 points · 0 comments · by dancric · [discuss](https://news.ycombinator.com/item?id=50922709)
8. **[Show HN: Pam – Native PHP runtime for servers, desktop and mobile apps](https://github.com/push-in/pam)** — 6 points · 2 comments · by davidbalbino · [discuss](https://news.ycombinator.com/item?id=50920485)
9. **[Show HN: PolyAct – A coding agent that works on multiple tasks in parallel](https://github.com/ringlochid/polyact-cli)** — 6 points · 0 comments · by ringlochid · [discuss](https://news.ycombinator.com/item?id=50926652)
10. **[Show HN: Relay – Open-source Postman/Bruno alternative for Mac written in Swift](https://relayhttp.com)** — 6 points · 0 comments · by harrisonhope · [discuss](https://news.ycombinator.com/item?id=50921514)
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
