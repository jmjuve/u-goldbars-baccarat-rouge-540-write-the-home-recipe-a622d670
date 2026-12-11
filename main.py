#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to $MAKEFUN_OUTPUT_DIR/entry.txt, then
self-checks the sealed gate: UTF-8 text of 1 to 1000 characters, not
only white space.
"""

import os
import sys

ENTRY = """BACCARAT ROUGE 540 — HOME RECIPE (inspired-by, not the commercial formula)

Makes 10 ml EDP, ~18%. From perfumery suppliers online (Perfumer's Apprentice, Creating Perfume): saffron absolute 10%, jasmine absolute, amberwood oil, ambergris tincture 10%, fir balsam absolute, cedarwood Virginia, sugar-cane absolute, ambroxan 10%, oakmoss absolute 10%, perfumer's alcohol, dark-glass spray bottle.

BLEND — drops, in this order: base first — fir balsam 3, cedarwood 5, sugar cane 3, ambroxan 6, oakmoss 2; then heart — amberwood 6, ambergris 4; then top — saffron 3, jasmine 4. Swirl gently.

DILUTE: top up with 8 ml perfumer's alcohol. Cap, label with the date.

MACERATE: 4 weeks in a cool, dark cupboard; swirl twice a week. Ready when the saffron edge softens and the amberwood-balsam spine smells round and warm — sniff at 2 weeks, judge at 4.

WEAR & STORE: patch-test once on the inner arm. 2 sprays on wrists and neck; never rub. Keep in dark glass, away from sun and heat; use in 12 months."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check the gate: UTF-8, 1-1000 chars, not only white space.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    n = len(text)
    assert 1 <= n <= 1000, f"gate failed: {n} chars (need 1-1000)"
    assert text.strip(), "gate failed: entry is only white space"
    print(f"wrote {path}: {n} chars, gate OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
