"""News-image entry for make.fun competition news-image-20261203.

The entry is a single 1024x1024 PNG, "3 December 2026 — The World in
One Day": a newspaper front page summing up Thursday 3 December 2026.

Layout (top to bottom):
  * Masthead naming the day: THURSDAY 3 DECEMBER 2026.
  * Hero — KYIV UNDER FIRE: a night skyline of Kyiv under drone attack,
    smoke rising and fires on the rooftops. Russian strikes killed at
    least 24 people across Ukraine (10 in the capital); the German
    embassy and the National Opera were hit. NATO foreign ministers met
    in Brussels the same day and US Secretary of State Marco Rubio
    warned the war could "metastasize".
  * Six panels: NEPAL (3,915 missing declared dead from the August
    glacial flood, toll now 5,366); KIM IN BEIJING (first state visit
    by a North Korean leader in 44 years ends after talks with Xi);
    NOVEMBER +2.05C (first month ever past 2C above pre-industrial);
    CHIPS TO CHINA (Nvidia's Huang tells the Senate some AI chips
    reached China; Lutnick to testify Dec 17); EPSTEIN BILL (Senate
    passes it unanimously; now on Trump's desk); INDIA: SEATS +50%
    (Parliament passes delimitation; a third of seats reserved for
    women from 2029).
  * The Day in Brief — eight one-liners: NATO split on shooting down
    missiles over Ukraine; Kharkiv bus station strike kills 6; Kim
    tours Tianjin; Houthi missile debris wounds 4 in Riyadh; 100+
    feared dead as a migrant boat sinks off Mauritania; storm floods
    20,000 shelters in Gaza; Ressa faces judges' questions at
    Duterte's ICC trial; Gambia votes with marbles in Saturday's
    election.
  * Footer repeating the date.

Every fact on the image was checked against reporting published on
3 December 2026 (CNN, Reuters, BBC/AFP, Copernicus, CSIS) before it
was drawn; nothing on the page is invented or speculative.

The image itself is drawn by poster.html in this repository (flat
vector art + real text, no photographs, no generated imagery) and was
rendered to entry.png with a headless browser at exactly 1024x1024.
This program only copies those bytes to the output directory: no
network, no randomness, no timestamps — two runs write identical
bytes. The PNG is 218,221 bytes, under the 1 MiB cap.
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
