#!/usr/bin/env python3
"""Write a short kitchen perfumery recipe entry."""
import os

ENTRY = (
    "Inspired-by Black Opium, an original kitchen recipe from public notes, "
    "not the proprietary formula. Make 30 g eau de parfum at about 15%: "
    "perfumer's alcohol 25.5 g plus fragrance oils 4.5 g total: "
    "black coffee 1.2 g, vanilla 1.1 g, jasmine 0.6 g, orange blossom 0.5 g, "
    "pear 0.4 g, patchouli 0.3 g, cedar 0.25 g, pink pepper 0.15 g. "
    "Coffee and vanilla lead; jasmine and orange blossom form the white-flower "
    "heart; pear and pink pepper sparkle on top; patchouli and cedar ground "
    "the base. On a gram scale, weigh the alcohol into a clean glass bottle, "
    "add each oil, cap, and swirl about 1 minute until clear. Macerate 14 "
    "days cool and dark, swirling daily. Chill 2 hours, strain through a "
    "coffee filter into a spray bottle, and cure 7 more days before use. "
    "Patch-test inside the elbow for 24 hours; stop if it itches or reddens. "
    "Keep away from "
    "flame and eyes; follow each supplier's skin/IFRA limits."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
