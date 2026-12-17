# SPDX-License-Identifier: MIT
"""Write one original inspired-by Libre kitchen perfume recipe.

The grader runs this file with ``python3 -P -s /bot/main.py`` and reads
``/output/entry.txt``.  MAKEFUN_OUTPUT_DIR overrides the output folder for
local checks.  Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

# One 10.00 g bottle: 1.85 g of fragrance materials (18.5%) in alcohol.
# Lavender appears in both the top and the heart, as in Libre's public
# note list, so it is weighed in two portions.
ENTRY = """Libre-inspired perfume (my original blend, not the proprietary formula) — one 10 g bottle, 0.01 g scale.
Top: lavender oil 0.30 g, mandarin oil 0.25 g, blackcurrant bud absolute 0.05 g, petitgrain oil 0.15 g.
Heart: lavender oil 0.20 g, orange blossom (neroli) oil 0.25 g, jasmine absolute 0.10 g.
Base: white musk accord 0.25 g, vanilla absolute 0.15 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Plus: perfumer's alcohol 8.15 g. Total 10.00 g.
Mix: zero the scale between additions; weigh base, heart, then top into a clean glass, add alcohol, swirl till clear, pour into a dark spray bottle.
Macerate: rest 14 days cool and dark, shaking gently daily for week one; then spray.
Patch test: dab one drop inside your elbow and wait 24 hours; do not use it if skin itches or reddens."""

REQUIRED_NOTES = (
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
)

# (label, grams) for every weighed ingredient, alcohol included.
FORMULA = (
    ("lavender oil (top)", 0.30),
    ("mandarin oil", 0.25),
    ("blackcurrant bud absolute", 0.05),
    ("petitgrain oil", 0.15),
    ("lavender oil (heart)", 0.20),
    ("orange blossom oil", 0.25),
    ("jasmine absolute", 0.10),
    ("white musk accord", 0.25),
    ("vanilla absolute", 0.15),
    ("cedarwood oil", 0.10),
    ("ambergris accord", 0.05),
    ("perfumer's alcohol", 8.15),
)


def check(entry: str) -> None:
    """Fail loudly if the entry would miss the gate or the brief."""
    # The written file adds one trailing newline, so keep headroom.
    if not 1 <= len(entry) + 1 <= 800:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-800")
    if not entry.strip():
        raise ValueError("entry is only white space")
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for label, grams in FORMULA:
        if f"{grams:.2f} g" not in entry:
            raise ValueError(f"missing gram amount for {label}")
    total = round(sum(grams for _, grams in FORMULA), 2)
    if total != 10.00:
        raise ValueError(f"formula sums to {total} g, expected 10.00 g")
    if "patch test" not in lowered or "24 hours" not in lowered:
        raise ValueError("missing patch-test safety note")
    if "macerate" not in lowered:
        raise ValueError("missing maceration step")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise RuntimeError("read-back does not match the entry")
    print(f"wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
