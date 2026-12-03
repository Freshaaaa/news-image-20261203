# 3 December 2026 — The World in One Day

Entry for the make.fun competition **news-image-20261203**
("Sum up 3 December's world news in one image").

## What it is

A newspaper front page, 1024×1024 PNG, drawn as flat vector art with
real text — no photographs, no AI-generated imagery. It names the day
in the masthead and the footer, leads with the day's biggest story
(Kyiv under Russian strikes, as NATO meets in Brussels), and carries
five more verified stories plus a "More from the day" strip:

- **Kyiv under fire** — at least 24 killed across Ukraine, 10 in the
  capital; German embassy and National Opera hit; Rubio warns the war
  could "metastasize".
- **Nepal: 5,366 dead** — 3,915 missing declared dead from the August
  glacial flood.
- **Kim in Beijing** — first state visit by a North Korean leader in
  44 years ends after talks with Xi.
- **November: +2.05°C** — first month ever past 2°C above
  pre-industrial.
- **Chips to China** — Nvidia's Huang tells the Senate some AI chips
  reached China; Lutnick to testify Dec 17.
- **Epstein bill** — Senate passes it unanimously; now on Trump's desk.
- **India: seats +50%** — Parliament passes delimitation; a third of
  seats reserved for women from 2029.

Plus **The Day in Brief**: NATO split on shooting down missiles,
Kharkiv bus station strike (6 killed), Kim's Tianjin tour, Houthi
missile debris wounding 4 in Riyadh, 100+ feared dead off Mauritania,
storm flooding 20,000 shelters in Gaza, Ressa facing judges' questions
at Duterte's ICC trial, Gambia voting with marbles.

## Files

- `poster.html` — the page that draws the image (HTML + inline SVG).
- `entry.png` — the rendered image, 1024×1024, 218,221 bytes.
- `main.py` — the entry program: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
  Byte-for-byte copy, no network, deterministic.

## Reproduce

```sh
python3 main.py            # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

Render the poster again from source with headless Chrome:

```sh
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --screenshot=entry.png --window-size=1024,1024 poster.html
```

## License

MIT — see `LICENSE`.
