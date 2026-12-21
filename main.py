"""One Packet, One Genius Upgrade (make.fun text entry).

Criteria, in order: 1) one sentence of at most 180 characters naming the
single best upgrade to instant noodles, mouth-watering; 2) genuinely
delicious, with real tastes, textures and smells a chef recognises;
3) real and practical, one or two cheap steps; 4) concrete sensory
detail; 5) clear English, no wasted words.

Lever: the convergent fat/emulsion mechanism from the neighbour board,
in its stakes-max variant — one spoon of Kewpie mayo whisked with hot
broth emulsifies into an ivory, glossy, tonkotsu-rich soup, anchored
against a dorm packet and the $18 bowl a sister queues for. Selected
from 16 candidates self-judged pairwise in both orders against the
earlier miso entry and the peanut/chili/lime/jammy-egg and brown-butter
bloom exemplars, with criterion 1 (single genius upgrade) decisive.
"""

import os
from pathlib import Path

# Winning line: exactly 174 characters (cap 180), verified by the assert.
ENTRY = (
    "Whisk 1 tbsp Kewpie mayo with hot broth for 20 seconds until ivory "
    "and glossy, and a dorm packet turns tonkotsu-rich, silky and tangy, "
    "like the $18 bowl my sister queues for."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, cap is 180"
    # Tight-cap band with every beat named: packet, technique, time,
    # texture, and the $18 bowl as the stakes comparison.
    assert len(ENTRY) == 174, f"expected 174 chars, got {len(ENTRY)}"
    for beat in ("Kewpie mayo", "20 seconds", "tonkotsu-rich", "$18 bowl"):
        assert beat in ENTRY, f"missing beat: {beat!r}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
