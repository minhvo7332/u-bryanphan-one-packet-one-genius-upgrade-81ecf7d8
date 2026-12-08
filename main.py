#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry (program/v1).

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl:
a spoonful of black-garlic oil (mayu). Deterministic: no input, no network,
no randomness — the same line every run.
"""

import os

LINE = (
    "Swirl a spoonful of black-garlic oil \u2014 mayu \u2014 into the broth "
    "and in 30 seconds it goes ink-dark, smoky and bittersweet, "
    "like a ramen shop that simmers bones all night."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
