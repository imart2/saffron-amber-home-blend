#!/usr/bin/env python3
"""Write a home fragrance recipe inspired by a saffron-amber perfume."""

import os

ENTRY = """Saffron-Amber, Mixed at Home

A home blend inspired by Baccarat Rouge 540's saffron-amber glow — not the commercial formula, just a kitchen-table homage in a 10 ml spray.

Into a clean glass vial add measured drops: saffron/amber fragrance oil 12, jasmine oil 6, cedarwood oil 5, fir balsam oil 3, and vanilla oil 4. Top up with perfumer's alcohol (95% ethanol) to 10 ml, roughly a 15% dilution. Never use methanol or rubbing alcohol with additives. Cap, shake gently, and label it with the date and ingredients.

Macerate 2–4 weeks in a cool, dark cupboard, shaking every few days; the sharp alcohol edge softens as the amber settles. Patch test first: one spray on the inner forearm, wait 24 hours, and stop if itching or redness appears. Keep away from eyes, broken skin, children, and open flame — it is flammable. Too sweet? Next batch, cut vanilla to 2 drops and add 2 more of cedarwood."""


def main() -> None:
    if len(ENTRY) > 1000:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is 1000")
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
