# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-27**

1. **[Show HN: Touch screens for Home Assistant – esphome / lvgl](https://github.com/MaxGramser/homeassistant_espscreen)** — 242 points · 65 comments · by tuct · [discuss](https://news.ycombinator.com/item?id=51059526)
2. **[Show HN: An ESP32 Car Gauge](https://github.com/zhengnanli/round-gauge)** — 60 points · 22 comments · by subtlemuffins · [discuss](https://news.ycombinator.com/item?id=51069573)
3. **[Show HN: Last Page](https://last-page-game.vercel.app)** — 33 points · 20 comments · by Obi- · [discuss](https://news.ycombinator.com/item?id=51061284)
4. **[Show HN: WholeChip – Swift Metal 4.1 FP8 training (2.1–2.4× MLX) & M6 probes](https://github.com/RavenscarAI/WholeChip)** — 20 points · 5 comments · by barnabycarter · [discuss](https://news.ycombinator.com/item?id=51066633)
5. **[Show HN: NYC Overworld – a 1:1 free-roam Manhattan in the browser](https://nycoverworld.volkopat.me)** — 18 points · 7 comments · by volkopat2 · [discuss](https://news.ycombinator.com/item?id=51065080)
6. **[Show HN: LabStock – a marketplace for used and surplus lab equipment](https://www.labstock.shop/)** — 8 points · 1 comments · by jaskirat16 · [discuss](https://news.ycombinator.com/item?id=51070096)
7. **[Show HN: Lodge – Open-source alternative to Palantir Foundry](https://github.com/lodge-data/lodge)** — 7 points · 2 comments · by 047mark · [discuss](https://news.ycombinator.com/item?id=51061624)
8. **[Show HN: Monitoring My Happiness](https://vanhunteradams.com/Math/Journal/Journal.html)** — 7 points · 1 comments · by vha3 · [discuss](https://news.ycombinator.com/item?id=51065996)
9. **[Show HN: Hammer Time – De-stress by breaking glassware](https://muv.io/hammer)** — 6 points · 5 comments · by fivesigma · [discuss](https://news.ycombinator.com/item?id=51060530)
10. **[Show HN: Hacker News with the missing slop button](https://sloppy.news)** — 6 points · 0 comments · by remywang · [discuss](https://news.ycombinator.com/item?id=51071355)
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
