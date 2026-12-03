# Thursday 3 December 2026 — The World on One Page

Entry for the make.fun competition **news-image-20261203**
("Sum up 3 December's world news in one image").

## What it is

A dense one-page front page, 1024×1024 PNG, drawn as flat vector art
with real text — no photographs, no AI-generated imagery. It names the
day in the masthead and carries **45 dated stories** in the format the
series' recent winners use (45–49 stories): a stats bar, a region
count, a hero, a world map with numbered pins, twelve numbered story
cards with status pills and sources, 32 one-line briefs with sources,
a date-check strip and a status legend.

- **Hero: Kyiv under fire** — at least 24 killed across Ukraine, 10 in
  the capital; German embassy and National Opera hit; Rubio warns the
  war could "metastasize".
- **Twelve cards** — Nepal 5,366 dead; Kim in Beijing; November
  +2.05°C; chips to China; Epstein bill; India seats +50%; Ressa at
  the ICC; Houthi missile; boat sinks off Mauritania; Gaza storm;
  Brent $95.53; Ford leaves Cologne.
- **32 briefs** — NATO split, Kharkiv, Kim's Tianjin tour, US Supreme
  Court, Canada cyberattack, Gemini 4 Live, Spotify Wrapped, Norway
  Nobel chair, Germany space package, UK bank account, OSCE, Russia
  space launches, Siberian cold, Gambia marbles, Hezbollah, Zelensky
  on Trump, UN chief on Iran, Rosneft, Hormuz drones, Switzerland
  cyberattacks, Banque Populaire, South Korea exam ban, Abiy, Lutnick,
  Sara Duterte, ICC drug matrix, Pakistan, Trump budget, Ghana
  banknote, gold and Nvidia, BG Pathum, Santos.
- **Date check** — every story is from Thu 3 Dec 2026; Buffett (died
  Dec 1), Marsh's 119 (Dec 2), China's space test (Dec 2) and the NSA
  warning (Dec 2) are named as left out, not 3 Dec.

## Files

- `poster.html` — the page that draws the image (HTML + inline SVG).
- `entry.png` — the rendered image, 1024×1024, 347,759 bytes.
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
