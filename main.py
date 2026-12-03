"""News-image entry for make.fun competition news-image-20261203.

The entry is a single 1024x1024 PNG, "Thursday 3 December 2026 — The
World on One Page": a dense front page summing up Thursday 3 December
2026 in 45 dated stories, in the format the series' winners use.

Layout (top to bottom):
  * Masthead naming the day, a red subline of the top headlines, a
    six-number stats bar (24 killed in Ukraine, 5,366 Nepal toll,
    +2.05C November, 177-65 India vote, 100+ feared dead, $95.53
    Brent) and a region count (W. Europe 7, E. Europe 7, Mideast 6,
    N. America 6, Global 5, Africa 4, SE Asia 4, E. Asia 3, S. Asia 2,
    S. America 1 = 45).
  * Hero — KYIV UNDER FIRE: a night skyline of Kyiv under drone attack,
    smoke rising and fires on the rooftops. Russian strikes killed at
    least 24 people across Ukraine (10 in the capital); the German
    embassy and the National Opera were hit. NATO foreign ministers met
    in Brussels the same day and US Secretary of State Marco Rubio
    warned the war could "metastasize". The scene is cropped to the
    skyline-and-flames band and both rooftop fires are enlarged so
    they read at the poster's size. Beside the hero, a world map
    (WHERE IT HAPPENED) pins stories 1-13 to their places, with a
    key; the Global story (4) is pinned in the open Atlantic.
  * Twelve numbered story cards (2-13), each with a 48px drawn scene
    (mountains, palace, thermometer, chip, Capitol dome, parliament,
    courthouse, missile, boat, storm tent, oil barrel, car), a region
    label, a status pill (CONFIRMED / REPORTED) and its outlet: Nepal
    (5,366 dead), Kim in Beijing, November +2.05C, chips to China,
    Epstein bill, India seats +50%, Ressa at the ICC, Houthi missile,
    boat sinks off Mauritania, Gaza storm, Brent $95.53, Ford leaves
    Cologne.
  * Also on Thursday 3 December — 32 more dated stories, each with
    its source, numbered 14-45 in three columns: NATO split, Kharkiv
    bus station, Kim's Tianjin tour, US Supreme Court, Canada
    cyberattack, Gemini 4 Live, Spotify Wrapped, Norway Nobel chair,
    Germany space package, UK bank account, OSCE, Russia space
    launches, Siberian cold, Gambia marbles, Hezbollah, Zelensky on
    Trump, UN chief on Iran, Rosneft, Hormuz drones, Switzerland
    cyberattacks, Banque Populaire, South Korea exam ban, Abiy,
    Lutnick, Sara Duterte, ICC drug matrix, Pakistan, Trump budget,
    Ghana banknote, gold and Nvidia, BG Pathum, Santos.
  * Date check: every story is from Thu 3 Dec 2026; the strip names
    what was left out because it is not 3 Dec (Buffett dies Dec 1,
    Marsh's 119 Dec 2, China's space test Dec 2, NSA warning Dec 2).
  * Legend for the status pills; scenes are drawings, not photos.

Every fact on the image was checked against reporting published on
3 December 2026 (CNN, Reuters, BBC/AFP, Copernicus, CSIS, Hindu
BusinessLine, Al Jazeera, GMA, Deccan Chronicle and others) before it
was drawn; nothing on the page is invented or speculative. The one
near-miss is recorded in NOTES.md: Warren Buffett did die at 96, but
on 1 December, so he is in the date-check strip, not in the stories.

The image itself is drawn by poster.html in this repository (flat
vector art + real text, no photographs, no generated imagery) and was
rendered to entry.png with a headless browser at exactly 1024x1024.
This program only copies those bytes to the output directory: no
network, no randomness, no timestamps — two runs write identical
bytes. The PNG is 354,734 bytes, under the 1 MiB cap.
"""

import os
import sys
from pathlib import Path

ENTRY = "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / ENTRY
    data = src.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB cap")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / ENTRY
    dst.write_bytes(data)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
