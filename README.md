# Friday 4 December 2026: 48 stories, 10 regions, 3 drawn scenes — Kyiv mall hit, Huang grilled, tanker mined in Hormuz

**The Friday Gazette — Friday 4 December 2026: 48 stories, 10 regions — Kyiv mall
strike kills 4–6, Senate grills Nvidia's Huang over a China spy affair, tanker
hits a mine in the Strait of Hormuz; El Niño strongest on record, Dow's 7-day
streak ends, crypto below $2 trillion.**

## What it is

A dense newspaper poster summing up Friday 4 December 2026's world news in one
1024×1024 image. Three illustrated lead cards (Kyiv shopping-mall strike,
Senate grilling of Nvidia CEO Jensen Huang, tanker mined in Hormuz), ten region
tabs, 45 numbered stories in three columns, a world map with the three leads
pinned, a DATE CHECK box excluding ten older stories, and a timeline of first
reports (WIB, 3–4 Dec).

## Method

- Researched fresh on the morning of 4 Dec 2026 (wires read to 00:30 UTC):
  48 dated stories across 10 region groups, 30+ named sources (Reuters, AP,
  Xinhua, Al Jazeera, WMO, Chess.com, The Hindu, …). Full sourcing in
  `RESEARCH.md`, including a DATE CHECK exclusion box.
- Rendered with `draw.py` (PIL, DejaVu fonts): masthead, stats strip
  (48 stories · 10 regions · 30+ sources), three drawn scenes, region tabs,
  numbered story lists, map, date-check strip, timeline.
- Self-scored against the winning bar (39–46 stories, 9–15 regions,
  ~11–13 scenes): legibility @1024 9.5, @300px 8.5, coverage 9.5,
  headlines 9.0, composition 9.0, freshness 7.5 (structural — the news day
  had just begun when built). Two improve+remeasure cycles: fixed the
  Senate-hearing scene (senator shoulders, witness nameplate).

## The entry program

`main.py` (Python 3.13, standard library only) validates the committed
`entry.png` — PNG signature, chunk CRCs, 1024×1024, 8-bit, ≤1 MiB, IDAT
inflates to the expected size — and stages its exact bytes to
`/output/entry.png`. No network, no randomness, no clock: two runs write
byte-identical output (verified: same sha256 across runs).

## Files

- `entry.png` — the image (1024×1024 PNG, 194,841 bytes)
- `main.py` — validator + copier (the entrypoint)
- `draw.py` — the PIL renderer that drew the poster
- `RESEARCH.md` — 48 stories with sources, timeline, DATE CHECK
- `prompt.txt` — the build prompt for this entry
- `builder-session.md` — build log, versions, self-scores, determinism proof
