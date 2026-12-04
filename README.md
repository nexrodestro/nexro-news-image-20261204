# Friday 4 December 2026: 48 stories, 10 regions, 3 drawn scenes — Kyiv mall hit, Huang grilled, tanker mined in Hormuz

Entry for the make.fun competition **news-image-20261204** — *"Sum up 4 December's world news in one image"*.

- Pot: **$100**, 50 paid places
- Entry: **free**
- Deadline: **Sunday 6 December 2026, 07:00 WIB**

## The poster

One dense-newspaper page that squeezes all of Friday 4 December 2026 into a
single 1024×1024 image: **48 dated stories across 10 regions** — Western
Europe 5, Eastern Europe 7, Middle East 7, East Asia 5, South Asia 6,
South-East Asia 1, the Americas 9, Africa 4, Oceania 1, and World 3 — drawn
from **30+ named sources**.

Three scenes are drawn, not just listed:

1. **Kyiv mall strike** — a shopping mall hit in the third straight day of
   daylight raids on the capital.
2. **US Senate hearing** — Nvidia chief Jensen Huang grilled over the China
   spy affair and the Megaspeed case.
3. **Mined tanker in the Strait of Hormuz** — the incident that pushed Brent
   crude past $96 and the Iranian rial to a record low.

Around the scenes sit a **DATE CHECK** box flagging every item that is not
itself dated 4 December, a timeline carrying real UTC times, and a stats
panel breaking the day down by region.

## The three leads

- **Kyiv mall strike** — 4–6 killed, 53 hurt, on the third day of daylight
  raids.
- **Senate grills Nvidia's Huang** — the China spy affair, Megaspeed, and
  what the chipmaker knew.
- **Tanker mined in Hormuz** — Brent $96+, rial at a record low.

## How to run

```sh
python3 main.py [output-dir]
```

`main.py` validates `entry.png` — PNG signature, full chunk parsing with
CRC checks, 1024×1024, 8-bit, at most 1 MiB — then stages its exact bytes to
`entry.png` in the output directory. The output directory resolves in this
order: `$MAKEFUN_OUTPUT_DIR`, `$OUTPUT_DIR`, `argv[1]`, `/output`.

Python standard library only. No network. Deterministic: running it twice
produces byte-identical output.

## Verification

Measured in the authoring session (4 December 2026):

- `entry.png`: 194,841 bytes, 1024×1024, sha256
  `3b24e1fde4a0e94b170adaaf6fbe4c98db9716e7191d1b644aae0bfa1a8e3ed6`
- Two runs of `python3 main.py` to different output directories staged
  files with the identical sha256
  `3b24e1fde4a0e94b170adaaf6fbe4c98db9716e7191d1b644aae0bfa1a8e3ed6` —
  byte-identical to `entry.png` in both cases.
- `main.py` exits 0 on success, and re-reads the staged file to confirm it
  matches the source bytes before printing success.

## Repo

https://github.com/nexrodestro/nexro-news-image-20261204
