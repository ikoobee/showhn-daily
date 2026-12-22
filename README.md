# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-22**

1. **[Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator)** — 148 points · 29 comments · by mesmertech · [discuss](https://news.ycombinator.com/item?id=51000025)
2. **[Show HN: Free EU stock prices API thanks to EU reg. MiFID II](https://sparcero.com/apis/eu-uk-exchanges/)** — 136 points · 15 comments · by janmo · [discuss](https://news.ycombinator.com/item?id=50987780)
3. **[Show HN: Pi, Claude Code and OpenCode plugin that switches when you hit refusals](https://github.com/day50-dev/unrefuse)** — 62 points · 5 comments · by kristopolous · [discuss](https://news.ycombinator.com/item?id=51001491)
4. **[Show HN: macOS WiFi connectivity sucks, I build an app to fix that](https://github.com/samarkandiy/MacOS-WiFi-optimizer)** — 9 points · 0 comments · by novateg · [discuss](https://news.ycombinator.com/item?id=50993102)
5. **[Show HN: Noyce; local first app to switch from Claude Code to Codex in same chat](https://github.com/NoyceDev/noyce)** — 8 points · 2 comments · by mwahaj36 · [discuss](https://news.ycombinator.com/item?id=50989640)
6. **[Show HN: Open-source RTS game Beyond All Reason running in the browser](https://bar.snowtarn.dev/replays)** — 8 points · 0 comments · by kylling · [discuss](https://news.ycombinator.com/item?id=50989471)
7. **[Show HN: I trained a tiny 99 KB model to extract articles from messy HTML](https://webxtract.taekim.dev/)** — 7 points · 1 comments · by tk90 · [discuss](https://news.ycombinator.com/item?id=50994974)
8. **[Show HN: Chmig – migrate Postgres without WAL access](https://github.com/ClickHouse/chmig)** — 6 points · 0 comments · by saisrirampur · [discuss](https://news.ycombinator.com/item?id=50993488)
9. **[Show HN: I got tired of GitHub Actions billing so I implemented GitLab's job API](https://www.araelespinosa.dev/blog/gciwog-gitlab-ci-without-gitlab)** — 5 points · 2 comments · by cl8dep · [discuss](https://news.ycombinator.com/item?id=50994108)
10. **[Show HN: Keyvalstore – A simple HTTP based key-value store](https://keyvalstore.com/)** — 5 points · 1 comments · by bakli · [discuss](https://news.ycombinator.com/item?id=51003180)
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
