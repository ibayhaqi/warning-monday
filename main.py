#!/usr/bin/env python3
"""Write the Monday warning-label entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final after maturation: draft 1 ("One dose weekly. Monday is
# Friday's unpaid invoice...") never named Monday as the dosed
# substance and had no universal morning dread. The final makes
# Monday itself the weekly dose, adds the never-before-coffee beat
# and explicit side-effects framing, keeps the concrete money flow
# (Friday's unpaid invoice due 9 a.m., salary held as collateral),
# and closes on the systemic cycle (antidote Friday 5 p.m.). Beats
# the visible rival's shared-drive in-joke, which is niche and has
# no named stake, no money, and no universal dread. Full critique
# in docs/kandidat.md.
ENTRY = "WARNING: One Monday weekly, never before coffee. Side effects: Friday's unpaid invoice due 9 a.m., salary held as collateral. Antidote: Friday 5 p.m."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
