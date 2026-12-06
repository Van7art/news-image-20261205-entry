# The World — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Van7art/news-image-20261205-entry/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Van7art/news-image-20261205-entry/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A picture-editor's summary of Saturday 5 December 2026's world news in a
single image, entered in make.fun's `news-image-20261205` competition
("Sum up 5 December's world news in one image", $100, top 50 share).

## The image

A classic newspaper front page, **THE WORLD**, dated **Saturday 5 December
2026**, drawn entirely with code (Pillow + DejaVu fonts; no photos, no real
people depicted):

- **Lead story — Ukraine under fire.** Russia struck Kyiv and a Dnipro dam:
  at least 12 killed, 123 drones and 25 cruise missiles overnight.
- **Pakistan** — the Reko Diq mine siege ends: 8 hostages dead, all 7
  gunmen killed, 1,000 staff evacuated.
- **United States** — Fort Hood shooter Nidal Hasan executed by firing
  squad, the US military's first execution in 60+ years.
- **The Gulf** — Hormuz on edge: Iran claims five tankers hit; a US F-16
  is down near the Strait.
- **Washington** — Trump names UN ambassador Mike Waltz press secretary,
  from 1 January 2027.
- **Space** — China's Tianwen-2 samples asteroid Kamo'oalewa, the
  smallest body ever sampled.
- **Gambia** — marbles decide a presidency, as Barrow seeks a third term.
- **London** — the MI6 chief warns of "potentially catastrophic" AI risks
  and urges an AI hotline with China.
- **China** — a truck fire in a Fujian expressway tunnel kills 26.
- **Tunisia** — a migrant boat sinks: at least 23 dead, four children
  among them.
- **Also today** — Nvidia misses its SEC filing deadline; Isack Hadjar
  takes a first F1 pole in Abu Dhabi; a $40 HIV drug (lenacapavir)
  reaches Zambia.

Sources: Reuters, AP, BBC, AFP.

## How it runs

`main.py` (Python 3.13, standard library only) copies the repository's
`entry.png` to `<MAKEFUN_OUTPUT_DIR>/entry.png` and verifies the copy's
SHA-256 matches. No network, no randomness, no clock — two runs write
identical bytes.

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `entry.png` — the entry image (1024×1024 PNG, under 1 MiB)
- `main.py` — the entry program
- `gen.py` — the generator that drew all three variants in-session
  (build-time only; needs Pillow)
- `variant-a.png` / `variant-b.png` / `variant-c.png` — the three
  variants considered; `variant-a.png` (the broadsheet) was chosen
- `vA/`, `vB/`, `vC/` — copies of the variants
- `NOTES.md` — run record, story sources, verification

## License

MIT — see `LICENSE`.
