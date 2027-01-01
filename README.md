# showhn-daily

> Daily Hacker News digest — the best Show HN posts for indie makers, auto-updated every day via GitHub Actions.

![daily workflow](https://github.com/ikoobee/showhn-daily/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- digest:start -->
**2027-01-01**

1. **[Show HN: PhotoBomb3D – Print any image and fold it into a 3D cube](https://henrygetz.github.io/PhotoBomb3D/)** — 31 points · 1 comments · by photofold3d · [discuss](https://news.ycombinator.com/item?id=51143447)
2. **[Show HN: Convert raster images to editable SVGs in the browser – VectorRabbit](https://off-by-some.github.io/VectorRabbit/)** — 15 points · 1 comments · by off-by-some · [discuss](https://news.ycombinator.com/item?id=51141609)
3. **[Show HN: AdaShape 0.4 – a 3D modeler that tries to be uncomplicated](https://www.adashape.com)** — 11 points · 3 comments · by fsloth · [discuss](https://news.ycombinator.com/item?id=51130642)
4. **[Show HN: Voxel Viewer – Inspect 3D prints and sliced G-code as voxels in browser](https://stephenwil.github.io/voxel-viewer/?demo=gcode)** — 7 points · 1 comments · by stephenwil · [discuss](https://news.ycombinator.com/item?id=51141279)
5. **[Show HN: A ~1400 ELO chess engine in pure CSS. No JavaScript/WASM](https://github.com/mitchazj/pure-css-chess)** — 5 points · 5 comments · by mitchellazj · [discuss](https://news.ycombinator.com/item?id=51143334)
6. **[Show HN: Opus 5.6 My GitHub page is now an open-world game](https://news.ycombinator.com/item?id=51139658)** — 5 points · 5 comments · by k3ntaki · [discuss](https://news.ycombinator.com/item?id=51139658)
7. **[Show HN: Science Signals – AI finds the 5 most important science papers daily](https://sciencesignals.com/)** — 5 points · 5 comments · by MWB73 · [discuss](https://news.ycombinator.com/item?id=51135653)
8. **[Show HN: Have fun, cause trouble, be a duck](https://richardberwick.com/fun/)** — 5 points · 1 comments · by ricberw · [discuss](https://news.ycombinator.com/item?id=51139044)
9. **[Show HN: Creating lean proofs for more minor theories with public agents](https://github.com/rubberduckmaths/octonary-cubic)** — 5 points · 0 comments · by AnotherGoodName · [discuss](https://news.ycombinator.com/item?id=51141439)
10. **[Show HN: Pixelbear – mini apps on a Divoom MiniToo](https://pixelbear-97350c.pages.nakarmamana.ch/)** — 5 points · 0 comments · by alfanick · [discuss](https://news.ycombinator.com/item?id=51137708)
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
