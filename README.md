# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2026-12-30**

1. **[Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model](https://kantiai.com/)** — 227 points · 79 comments · by saretup · [discuss](https://news.ycombinator.com/item?id=51104266)
2. **[Show HN: Windows 3.1 ported to WebAssembly, no emulator or VM](https://john-leitch.github.io/win31.html)** — 182 points · 87 comments · by JohnLeitch · [discuss](https://news.ycombinator.com/item?id=51104864)
3. **[Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX](https://github.com/colombo-77/trapman)** — 115 points · 18 comments · by champike · [discuss](https://news.ycombinator.com/item?id=51102137)
4. **[Show HN: Running Qwen4-35B-A3B without quantization on a 4GB laptop GPU](https://github.com/AmaLS367/AmaFloat)** — 23 points · 11 comments · by Ama12 · [discuss](https://news.ycombinator.com/item?id=51102408)
5. **[Show HN: Night Photography Planner](https://starposure.com/)** — 21 points · 3 comments · by brianhama · [discuss](https://news.ycombinator.com/item?id=51102057)
6. **[Show HN: A word folding puzzle featuring a daily fox cartoon](https://foxmot.com/)** — 17 points · 5 comments · by pell · [discuss](https://news.ycombinator.com/item?id=51103957)
7. **[Show HN: VG – A heterogeneous parallel language for CPUs and GPUs](https://github.com/Kaiyao-Ge/vg-api)** — 15 points · 0 comments · by virtualkyrie · [discuss](https://news.ycombinator.com/item?id=51113247)
8. **[Show HN: CeDesk– MIT-licensed, self-hosted alternative to Freshdesk and Intercom](https://github.com/Cevanos/CeDesk)** — 13 points · 25 comments · by amoldwalunj · [discuss](https://news.ycombinator.com/item?id=51102981)
9. **[Show HN: Live California utility outage scoreboard and 24h storm replay](https://utilityscoreboard.com/)** — 10 points · 3 comments · by IntToDouble · [discuss](https://news.ycombinator.com/item?id=51111203)
10. **[Show HN: Proofsheet – open-source agentic video editing](https://proofsheet.cc/)** — 7 points · 0 comments · by qiqing · [discuss](https://news.ycombinator.com/item?id=51109091)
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
