#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza -- make.fun entry (program/v1).

Writes one pitch text (gate: 1-600 UTF-8 characters) to /output/entry.txt.
Stdlib only, fully deterministic: no clock, no environment, no randomness.
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza that eats like Friday night and works like a gym meal. "
    "The base: 250 g fat-free Greek yogurt kneaded with 250 g self-raising flour, "
    "rolled thin, baked 8 minutes at 220C. "
    "Sauce: 120 g passata, garlic, oregano. "
    "Then the protein stack: 150 g shredded chicken breast, 100 g low-fat mozzarella, "
    "50 g turkey pepperoni and one egg cracked in the middle. "
    "About 135 g of protein in the whole kilo -- 34 g a slice -- "
    "with a crust that actually crunches. "
    "Rocket and chilli honey on top. 25 minutes, one tray, one home oven. "
    "Bake it tonight: it tastes like a treat and counts like a plan."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
