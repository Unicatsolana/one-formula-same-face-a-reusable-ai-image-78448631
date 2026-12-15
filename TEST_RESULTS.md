# Test results

Command: `python3 main.py /tmp/same-face-out`

Iterations, each retested after the edit:
1. First draft: FAIL, 1634 chars (limit 1000), exit 1, nothing written.
2. Edit 1, anchor phrase repeated verbatim in 3 scenes, labels cut: FAIL, 1176.
3. Edit 2, shorter anchor, reference-photo face-lock added, negative trimmed: FAIL, 1073.
4. Edit 3, title dropped, slot names shortened: PASS, 997 chars.
5. Edit 4, generic cheekbones swapped for explicit shaved-L-temple side in
   every scene plus oval face: PASS, 998 chars.

Final checks on the written `entry.txt`:
- 998 characters, limit 1000: pass
- Anchor phrase `amber/grey-blue eyes L/R, scarred R brow, copper bob,
  shaved L temple` appears 4 times (LOCK line + 3 scenes): pass
- Contains LOCK, STYLE, Negative, CHECK, and the named character: pass
- 7 lines: LOCK, STYLE, USE, 3 scenes, CHECK: pass
