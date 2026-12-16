#!/usr/bin/env python3
"""Write the inspired-by Mahogany Teakwood candle recipe to entry.txt."""

import os
from pathlib import Path

LINES = (
    "Mahogany Teakwood - Kitchen Pour (196 g)",
    "An original inspired-by blend built only from the public notes, not the",
    "brand's proprietary formula. For one 220 ml glass jar, 70 mm across:",
    "180 g soy-coconut wax and a 16.2 g fragrance load (9% of the wax) -",
    "rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender",
    "2.2 g: deep woods first, lavender as a cool lift on top. Wick: one",
    "pre-tabbed ECO-10 cotton wick, 15 cm, about 1 g, stuck dead centre.",
    "1. Melt the wax in a double boiler to 75C, never over direct heat.",
    "2. Off the heat at 65C, stir in the fragrance slowly for 2 minutes.",
    "3. Pour slowly at 57C, centre the wick with chopsticks, and leave the",
    "jar undisturbed for 24 hours. Cure 10 days before the first burn so",
    "the woods and lavender settle into one scent.",
    "Safety: trim the wick to 5 mm before each burn, and never leave a",
    "lit candle unattended.",
)


def entry_text() -> str:
    return "\n".join(LINES) + "\n"


def main() -> None:
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        entry_text(), encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
