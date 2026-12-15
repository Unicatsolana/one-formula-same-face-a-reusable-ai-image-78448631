#!/usr/bin/env python3
"""Write the reusable same-face image formula to entry.txt (max 1000 chars)."""
import os
import sys

FORMULA = """LOCK (verbatim first): Mira Voss, 34, oval face, amber/grey-blue eyes L/R, scarred R brow, copper bob, shaved L temple, 1 brass hoop.
STYLE (verbatim last): 85mm f/2.8, soft light camera-left, muted teal/copper, fine grain.
USE: LOCK+[scene]+[outfit]+[gaze]+STYLE, same reference, face-lock on. Fix seed, vary last digit. Negative: other woman, swapped eyes, moved scar, long hair, neon. Slot fights LOCK (hat, sunglasses)? Drop it.
1. amber/grey-blue eyes L/R, scarred R brow, copper bob, shaved L temple; rainy tram, yellow coat, laughing at camera +STYLE
2. amber/grey-blue eyes L/R, scarred R brow, copper bob, shaved L temple; night market, denim, tasting broth, gaze down +STYLE
3. amber/grey-blue eyes L/R, scarred R brow, copper bob, shaved L temple; dawn cabin, flannel, chopping wood, gaze past camera +STYLE
CHECK (fail: new seed digit only): scar her right (mirror catch), eyes unswapped, bob at jaw, L temple shaved, 1 hoop; shadows right; teal+copper, no neon creep; no plastic skin.
"""


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    count = len(FORMULA)
    if count > 1000:
        print(f"FAIL: formula is {count} chars, limit is 1000")
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"wrote {path} ({count} chars, limit 1000)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
