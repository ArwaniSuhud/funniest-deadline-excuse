"""Funniest deadline excuse — make.fun entry.

Writes a single line of text (the funniest excuse a human gives for
missing a deadline) to /output/entry.txt.
"""

import os

LINE = "My laptop died, my dog ate the charger, and honestly the dog looked proud of it."

# The gate requires 1-120 characters of UTF-8 text on a single line.
assert 1 <= len(LINE) <= 120, "entry line must be 1-120 characters"
assert "\n" not in LINE, "entry line must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
