# Build notes — news-image-20261203

## Story selection (verified 3 Dec 2026, before drawing)

All seven facts on the image were checked against reporting published
on 3 December 2026, not against a single briefing:

- **Kyiv strikes + Rubio "metastasize"** — CNN (German embassy and
  opera hit, 20+ killed), Reuters (at least 19, Kharkiv bus station
  6 killed), AFP (at least 24 across Ukraine, 10 in Kyiv), The Times
  (Rubio's exact "metastasizing" warning at the NATO meeting).
- **Nepal 5,366** — BBC / AFP / Reuters: Nepal declared 3,915 missing
  dead on 3 Dec, taking the toll to 5,366 (Aug 26 glacial flood,
  Langtang Lirung; 623 foreign nationals). Note: the toll more than
  tripled from 1,451 — the image says "taking the toll to 5,366"
  and claims no multiplier.
- **Kim–Xi** — Wikipedia / CNN / CSIS / Le Monde: state visit 1–3 Dec,
  first by a North Korean leader since Kim Il-sung in 1982 (44 years),
  21-gun salute, tea at Zhongnanhai, Tianjin tour on 3 Dec, visit
  concluded 3 Dec.
- **November +2.05°C** — Copernicus via AP / CNN / Carbon Brief:
  first month ever above 2°C (2.05°C), smashing the Dec 2023 record
  by 0.27°C.
- **Nvidia chips** — Reuters / Engadget: Huang admitted under oath
  some Nvidia chips were diverted to China; his public Senate
  testimony is 3 Dec; Lutnick to testify Dec 17.
- **Epstein bill** — CNN / Senate: Senate passed it unanimously (2 Dec,
  unanimous consent), House 419–4 (1 Dec); now on Trump's desk, White
  House will not say if he will sign. The image frames it as the
  3 Dec status ("now on Trump's desk"), not as a 3 Dec vote.
- **NATO split / Kharkiv 6 / Tianjin** — AP (Rutte: "no consensus" on
  shooting down missiles), Reuters (Kharkiv bus station), KCNA via
  Wikipedia (Tianjin tour, final day).

Stories deliberately left out: Mitchell Marsh's back-to-back T20
centuries (the 105 was 2 Dec, not 3 Dec) and the India delimitation
bill (unverified timing) — the image carries no date-risky story.

## Rendering iterations (poster.html → entry.png, headless Chrome)

- **v1** — full layout worked, but the hero skyline was hidden behind
  the text shade, the smoke read as cartoon clouds, the fires were
  invisible, and two grid titles wrapped.
- **v2** — smoke became rising columns, fires moved to rooftops, grid
  titles shrank to 21px. Epstein's title still wrapped; the left fire
  hid behind the red tag.
- **v3** — Epstein title shortened to "EPSTEIN BILL", smoke shortened
  and thinned, fires enlarged. Left fire still hidden behind the tag.
- **v4 (final)** — left fire moved onto the domed opera house, clear
  of the tag. Both fires visible, smoke reads as smoke, all titles on
  one line, all text legible at 300px wide.
- **v5** — the user asked "masa iya world news isi berita cuman
  segitu?" Fair: v4 carried 9 items. Added a sixth panel (INDIA:
  Rajya Sabha 177–65, verified by The Hindu BusinessLine / TBS /
  AsiaToday) and a "THE DAY IN BRIEF" band with 8 more verified
  one-liners (NATO split, Kharkiv 6, Kim Tianjin, Houthi debris
  Riyadh via Al Jazeera, Mauritania boat 100+ feared dead, Gaza storm
  20,000 shelters, Ressa at the ICC, Gambia marbles). Hero shrank
  412→360px, cells 180→150px. Total: 15 story items. PNG 218,221
  bytes.

## Entry program

`main.py` copies `entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Run twice locally: identical bytes
both times (sha256 checked). PNG 218,221 bytes, 1024×1024 — inside
the 1 MiB / 1024×1024 gate.
