"""Thursday 3 December 2026 — The World on One Page.

The entry is the rendered poster for news-image-20261203: one
1024x1024 PNG that sums up 3 December 2026 in 29 dated stories.
It is drawn by poster.html in this repository (flat vector art
and real text, rendered with a headless browser) and copied here
to the output directory. No network, no randomness, no timestamps,
so two runs write identical bytes. The file is 312,662 bytes,
under the 1 MiB cap.

The poster itself: a masthead naming the day, a six-number strip,
three big features with full drawn scenes and WHY IT MATTERS
lines (Kyiv mall strike, November past 2C, India 850-seat bill),
ten more story cards each with a full-width drawn scene, a world
map pinning stories 1-13, a 16-story brief, a date check and a
legend. Every fact was checked against reporting published on
3 December 2026 before it was drawn.
"""

import os as _os
from pathlib import Path as _Path

_NAME = "entry.png"
_LIMIT = 1024 * 1024


def _copy() -> int:
    folder = _Path(__file__).resolve().parent
    source = folder / _NAME
    blob = source.read_bytes()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(blob) > _LIMIT:
        raise SystemExit("entry.png exceeds the 1 MiB cap")
    target_dir = _Path(_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / _NAME
    target.write_bytes(blob)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(_copy())
