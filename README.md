# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2027-01-02**

1. **[Show HN: OoOpsie – Out-of-order pipeline simulator and interactive explorer](https://ooopsie.dev/)** — 235 points · 103 comments · by mattgodbolt · [discuss](https://news.ycombinator.com/item?id=51146566)
2. **[Show HN: Plan all 12 months on one screen like a wall calendar, no scrolling](https://github.com/ianchitdas/Cadence)** — 114 points · 34 comments · by anchit555 · [discuss](https://news.ycombinator.com/item?id=51145206)
3. **[Show HN: Big Dill – Pickleball in the browser](https://playbigdill.com/)** — 50 points · 18 comments · by zhengmingw · [discuss](https://news.ycombinator.com/item?id=51148106)
4. **[Show HN: Math Skill Trees](https://mathy.game/skill-trees)** — 38 points · 5 comments · by gmays · [discuss](https://news.ycombinator.com/item?id=51152027)
5. **[Show HN: I built a local-first typesetting studio, Manicule](https://vnymay.github.io/Manicule/)** — 33 points · 15 comments · by VNyMay · [discuss](https://news.ycombinator.com/item?id=51145721)
6. **[Show HN: Yonder – Fast, real-time code sync over SSH for remote dev boxes](https://github.com/calebj0seph/yonder)** — 28 points · 3 comments · by calebj0seph · [discuss](https://news.ycombinator.com/item?id=51148930)
7. **[Show HN: mi1gba – Run Monkey Island 1 on a GBA](https://github.com/iamjackg/mi1gba)** — 27 points · 2 comments · by iamjackg · [discuss](https://news.ycombinator.com/item?id=51148773)
8. **[Show HN: I typeset 27,000 books to make a new literature archive](https://whimsy.fm/archive)** — 21 points · 20 comments · by michaelbenko · [discuss](https://news.ycombinator.com/item?id=51147606)
9. **[Show HN: Explore New York City in Lego](https://brandonbarker.me/brick-nyc/)** — 9 points · 10 comments · by ProjectBarks · [discuss](https://news.ycombinator.com/item?id=51151198)
10. **[Show HN: Porthog – See what's running on your localhost ports](https://github.com/sutharjay1/porthog)** — 9 points · 5 comments · by sutharjay1 · [discuss](https://news.ycombinator.com/item?id=51145950)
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
