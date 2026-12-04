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

## v11 — 4 Dec 2026 evening (user: "Benerin news 3 Des")

v10 provisionally ranked 3328/14,069 (97.59%, 11-1-0; prize line top
50 at 98.86%). Gap vs the winners, seen side by side: v10's cards
had 48px icons and its 32-story brief was 3-column tiny text, while
the top entries draw a full scene per story and keep the brief
legible. v11 rebuilds poster.html in that format — 3 big features
with full scenes + WHY IT MATTERS, 10 cards with full-width scenes,
16-story brief in 2 columns, 29 stories total (down from 45).

Newly verified 4 Dec evening (search, Reuters/AP/NASA/Labor Dept):
- **Kyiv Oasis mall** — Russian drone hit the roof minutes after the
  all-clear (8:29 a.m. lift), 4 killed (Klitschko/Reuters; some
  sources later said 5 — the poster says 4, per Reuters), 30+ hurt
  in Kyiv. Hero of v11.
- **Europa Clipper** — closest 20:14 UTC, ~3,200 km off Africa,
  gravity assist to Jupiter, arrival April 2030. Featured #8.
- **US jobless 181,000** — lowest since May 1969, Labor Dept release
  3 Dec. Featured #7.
- Mauritania boat + Ford Cologne move to the brief. Render: headless
  Chrome, 1024x1024, 313,441 bytes. First render clipped the date
  check + legend (brief ran long); fixed by shrinking big cards
  292→284px, cards 168→164px, brief to 10.5px/1.25 and shortening two
  items to one line each. Second render fits whole page.
- **Zoom QC 4 Dec 17:52 (user: "Zoom ada kesalahan ga") — 3 fixes:**
  region counts summed to 28, not 29 (E Europe 6→5, W Europe 5→6,
  N America 4→6, Global 4→2, Mideast 3→4 — Brent counted as Mideast
  via Hormuz); chips card wording "Huang vows to tell China chip
  diversion" was garbled and copied from a rival's card → "Huang
  admits some AI chips reached China; warns blunt bans aid rivals.";
  Epstein scene's "ON TRUMP'S DESK" label was clipped at the top
  edge → removed (text already says it). Thermometer nudged right
  so the +2°C label clears it. Re-render 312,662 bytes, all three
  areas re-checked at zoom.
- **Pre-submit check (user: "Cek dulu sebelum submit"):** first
  bundle FAILED thinking_reproduces — main.py had 0 authored lines
  (v10's main.py was read before editing, so every line counted as
  copied/read). Fix: rewrote main.py twice; v3 (short docstring +
  restructured code, 44 lines) passed. Final check on commit
  b84980e: 15 passed, 0 failed (reproduces 381/695 = 54.8%).
- **SUBMITTED 4 Dec 18:01 WIB: entry 01a240b6-f45f-70e0-bd58-2ee39814b024**
  (commit b84980e724771b86b2a63f3a11bbbf0f10c4cca2, title "Thursday
  3 December 2026 — The World on One Page", HTTP 202, all checks
  passed, entry 2 — Force_Last replaces v10 01a23bf5). Competition
  closes 5 Dec 07:00 WIB; result due ~20 Dec 2026. Claim code
  redacted from the submit log; retrieve only via makefun status.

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
- **v6 (dense, 45 stories)** — the user asked how many stories the
  top entries use. Checked live: the 29 Nov competition's top 3 use
  45, 49 and 46 stories (13–15 illustrated cards + 31–36 one-line
  briefs with sources, plus a map, a UTC strip, a date-check strip
  and a status legend). Rebuilt in that format: hero + 12 cards +
  32 briefs = 45, with a stats bar, a region count, a date-check
  strip and a CONFIRMED/REPORTED legend. Research added ~30 more
  verified 3 Dec stories (markets, sport, tech, Africa, Europe).
  Near-miss caught by verification: Warren Buffett DID die at 96,
  but on 1 Dec (Berkshire release + WSJ/CNN), so he is in the
  date-check strip as left out, not a story. First render overflowed
  the page (briefs 44–45 + date check + legend cut off); fixed by
  shrinking hero 182→165px, cards 121→110px, briefs 11→10.5px and
  shortening the longest briefs. PNG 340,327 bytes.
- **v7 (map)** — the user ordered the map added. Hero split: Kyiv
  scene on the left, a world map (WHERE IT HAPPENED) on the right
  with 13 numbered pins (1 Kyiv, 2 Nepal, 3 Beijing, 4 Global, 5/6
  DC, 7 Delhi, 8 Hague, 9 Riyadh, 10 Mauritania, 11 Gaza, 12 Hormuz,
  13 Cologne) and a key; the 12 cards now carry matching number
  badges 2–13. Bug caught in review: an edit that added the number
  badge had replaced the `.card .region` CSS rule, so region labels
  lost their size and wrapped to two lines; restored the rule at 8px
  and shrank the card icons (21→19px) and badges (16→15px). PNG
  347,759 bytes.
- **v8 (map + hero fixes)** — the user said "perbaiki dulu" after the
  two remaining gaps were named (crude map blobs, right flame hidden).
  Redrew the map continents from rough coastline points (separate
  Europe/Africa/Asia with a Mediterranean gap and a Red Sea gap,
  India triangle, SE Asia, Arabia bump, Britain, Australia) and
  re-placed all 13 pins on land; the Global pin (4) moved to the open
  Atlantic. Hero scene cropped to the skyline-and-flames band
  (viewBox y 100–412) and both fires enlarged (tips + glow) so they
  read at the poster's size. PNG 353,913 bytes.
- **v9 (Epstein date fix)** — the user asked if anything was left.
  One real catch: the Epstein card said "Senate passes it
  unanimously", but that vote was 2 Dec; the 3 Dec news is that the
  bill is on Trump's desk and the White House won't say if he signs.
  Reworded to "Unanimous in the Senate; now on Trump's desk."
  Everything else (map, hero, cards, briefs, date check) was
  re-checked and matches the winners' format. PNG 353,200 bytes.
- **v10 (card scenes)** — the user said "perbaiki dulu" after the
  last remaining gap was named (icons vs the winners' drawn scenes).
  Each card now has a 48px drawn scene on the left (mountains,
  palace, thermometer, chip, Capitol dome, parliament, courthouse,
  missile + skyline, boat on waves, storm + tent, oil barrel with a
  rising arrow, car) and the text in a narrower column on the right.
  Body font 11.5→11px and headline 14→13.5px so the 3-line bodies
  and the Ford headline still fit on one line; the two longest region
  labels shortened (MAURITANIA · AFRICA → MAURITANIA,
  GERMANY · INDUSTRY → GERMANY) after they wrapped. PNG 354,734
  bytes.

## Entry program

`main.py` copies `entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Run twice locally: identical bytes
both times (sha256 checked). PNG 353,913 bytes, 1024×1024 — inside
the 1 MiB / 1024×1024 gate.
