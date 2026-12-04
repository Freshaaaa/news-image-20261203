"""News-image entry for make.fun competition news-image-20261203.

The entry is a single 1024x1024 PNG, "Thursday 3 December 2026 — The
World on One Page": a front page summing up Thursday 3 December
2026 in 29 dated stories, in the format the series' winners use.

Layout (top to bottom):
  * Masthead naming the day, a red subline of the top headlines, a
    six-number stats bar (4 killed in the Kyiv mall, +2.05C November,
    550-850 India seats, 181,000 US jobless, 5,366 Nepal toll,
    3,200 km Clipper flyby) and a region count (E. Europe 6,
    W. Europe 5, N. America 4, Global 4, Mideast 3, S. Asia 2,
    E. Asia 2, Africa 1, Space 1 = 29).
  * Three big features, each with a full drawn scene and a WHY IT
    MATTERS line: Kyiv mall drone strike (4 killed), November
    +2.05C, India 850-seat bill.
  * Ten more numbered story cards (4-13), each with a full-width
    drawn scene, a region label, a status pill (CONFIRMED / REPORTED
    / OFFICIAL) and its outlet: Nepal (5,366 dead), Kim in Beijing,
    chips to China, US jobless since 1969, Europa Clipper flyby,
    Epstein bill, Ressa at the ICC, Houthi missile, Gaza storm,
    Brent $95.53.
  * A world map (WHERE IT HAPPENED) pins stories 1-13 to their
    places, beside 16 more dated stories, each with its source,
    numbered 14-29 in two columns: NATO split, Kharkiv bus station,
    Kim's Tianjin tour, US Supreme Court, Canada cyberattack,
    Gemini 4 Live, Spotify Wrapped, Norway Nobel chair, Germany
    space package, OSCE, Russia space launches, Siberian cold,
    Hezbollah, Zelensky on Trump, Mauritania boat, Ford Cologne.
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
bytes. The PNG is 313,441 bytes, under the 1 MiB cap.

v11 (4 Dec 2026, evening — user: "Benerin news 3 Des"): v10 ranked
3328/14,069 provisionally (97.59%, 11-1-0; prize line top 50 at
98.86%). The fix is presentation, not facts: v10's 12 cards had 48px
icons and its 32-story brief was 3-column tiny text, while the
winners' entries draw a full scene per story and keep the brief
legible. v11 rebuilds poster.html in that format: 3 big features
(Kyiv mall, November 2C, India 850) with full drawn scenes and WHY
IT MATTERS lines, 10 more cards each with a full-width drawn scene,
a map, and a 16-story brief in 2 columns at readable size. Total 29
dated stories (13 featured + 16 brief), down from 45 — detail for
its own sake does not count, and the 32-item list hurt legibility.
Three stories are new to the featured set, all verified 4 Dec
evening: the Kyiv Oasis mall drone strike (Reuters/AP — 4 killed,
roof hit minutes after the all-clear), NASA Europa Clipper's Earth
flyby (NASA — closest 20:14 UTC, ~3,200 km off Africa, Jupiter
arrival April 2030), and US jobless claims 181,000, lowest since May
1969 (Labor Department, released 3 Dec). Mauritania boat (100+ dead)
and Ford Cologne move from featured to the brief; the brief keeps
only the most consequential 16 of v10's 32. All other facts are v10's
verified set, unchanged.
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
