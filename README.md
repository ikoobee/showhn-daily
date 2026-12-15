# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**中文**：Show HN 每日精选，独立开发者视角的 HN 日报——每天上午（北京时间）自动更新，无需安装、无需订阅邮箱。

## Today

<!-- digest:start -->
**2026-12-16**

1. **[Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda)** — 39 points · 5 comments · by cleett · [discuss](https://news.ycombinator.com/item?id=50906026)
2. **[Show HN: Dedalus Machines – Putting the E back in EC2](https://news.ycombinator.com/item?id=50905886)** — 30 points · 9 comments · by windsor · [discuss](https://news.ycombinator.com/item?id=50905886)
3. **[Show HN: DeskDive – 16 MB Rust open-source alternative to OpenAI Skydive](https://github.com/lymvista/DeskDive)** — 15 points · 1 comments · by lymvistan · [discuss](https://news.ycombinator.com/item?id=50905062)
4. **[Show HN: Inflation Town – how money,supply and policy drive inflation](https://noisehuntlab.com/lab/inflation-town/)** — 10 points · 0 comments · by pankajti · [discuss](https://news.ycombinator.com/item?id=50898976)
5. **[Show HN: Pzip – efficient, searchable compression for network packets](https://github.com/DelftThreatIntelligenceLab/pzip)** — 7 points · 1 comments · by djood · [discuss](https://news.ycombinator.com/item?id=50903193)
6. **[Show HN: Gremlins – Go mutation testing that a coding agent can run end to end](https://gremlins.dev/0.9/usage/agents/)** — 7 points · 0 comments · by k3rn31 · [discuss](https://news.ycombinator.com/item?id=50900859)
7. **[Show HN: CV Maker – a local-first job search app that works with Claude (MCP)](https://github.com/Tibab222/cvMaker)** — 6 points · 0 comments · by Tibab · [discuss](https://news.ycombinator.com/item?id=50905802)
8. **[Show HN: CADground – open-source 3D agent harness for real world scans](https://github.com/flatlogic/cadground)** — 6 points · 0 comments · by PhilipDaineko · [discuss](https://news.ycombinator.com/item?id=50903628)
9. **[Show HN: Renference – fast inferrence of Qwen4-35B on R9700](https://radicle.dpc.pw/nodes/radicle.dpc.pw/rad:z2L45WkPes8KgaUZxLP1x27buvydm)** — 6 points · 0 comments · by dpc_01234 · [discuss](https://news.ycombinator.com/item?id=50897834)
10. **[Show HN: Ocelot – Compiled programming language for modelling programs with FSP](https://github.com/ocelotlang/ocelot)** — 5 points · 0 comments · by tiggerlicious · [discuss](https://news.ycombinator.com/item?id=50910147)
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
