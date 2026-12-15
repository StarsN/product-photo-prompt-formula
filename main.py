#!/usr/bin/env python3
"""The Product Photo Prompt Formula — swap-the-brackets studio template.

One reusable AI image prompt: every photographic decision is a locked
slot, so a seller changes only the bracketed words and keeps the studio
look identical across a whole catalogue. Template + filled example
together stay under the bounty's 120-word limit.
"""
import os

ENTRY = (
    "Swap only the brackets; keep everything else word-for-word:\n"
    "Studio e-commerce photo of [PRODUCT: material, colour, size], centred, "
    "filling 70% of frame, on [BACKGROUND: seamless matte colour/surface], "
    "[ANGLE: 45° three-quarter / straight-on / top-down], [LENS: 85mm, f/8, "
    "tack-sharp label], [LIGHT: large softbox upper-left, white bounce card "
    "right, soft contact shadow], [STYLE: clean premium catalogue, true "
    "colour, no props/hands/text/watermark], square crop, headroom for "
    "listing text.\n"
    "Example: Studio e-commerce photo of a 250ml amber glass candle jar, "
    "matte black lid, centred, filling 70% of frame, on seamless "
    "warm-cream backdrop over pale oak, 45° three-quarter angle, 85mm f/8 "
    "tack-sharp label, large softbox upper-left, white bounce right, soft "
    "contact shadow, clean premium catalogue, true amber colour, no "
    "props/hands/text, square crop."
)

# Bounty limit: template + example, all under 120 words.
assert len(ENTRY.split()) < 120, len(ENTRY.split())
for slot in ("PRODUCT", "BACKGROUND", "ANGLE", "LENS", "LIGHT", "STYLE"):
    assert f"[{slot}:" in ENTRY, slot
assert "Example:" in ENTRY  # one filled example, per the brief


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
