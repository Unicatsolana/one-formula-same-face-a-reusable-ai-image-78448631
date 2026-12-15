# Candidates

Criteria, in order: face consistency (lockable features repeated verbatim,
checkable at a glance), style/light lock, reusability (slots a stranger can
fill without breaking the lock), density per character.

## A. Mira Voss, editorial photo
Lock: 34, oval face, sharp cheekbones, left eye amber, right eye grey-blue,
scar splitting right brow, copper bob, shaved left temple, single brass hoop
in left ear. Style: 85mm f/2.8, soft diffused light from camera-left, muted
teal/copper palette, fine grain. Slots: action/place, outfit, gaze.
Strength: five binary checks (eye sides, scar side, hair length, shaved
temple, hoop count) survive any scene. Weakness: photoreal faces drift more
than illustrated ones, so the checklist has to carry real weight.

## B. Ren, cel anime
Lock: 19, messy black hair, one white forelock streak, mole under left eye,
round glasses, chipped front tooth. Style: flat cel shading, thick outline,
pastel palette. Strength: anime faces hold shape well across prompts.
Weakness: glasses and mole are small at thumbnail size; "messy black hair,
glasses" matches half of all anime prompts, so the lock reads generic and
the swap test fails.

## C. Old keeper, oil painting
Lock: 71, bald crown, white forked beard, missing left earlobe, deep
forehead crease. Style: impasto oil, candlelight from the right, umber and
ochre. Strength: beard shape is a strong silhouette. Weakness: painterly
rendering hides small features, candlelight only fits indoor scenes, and
reusability dies the moment a user wants daylight.

## D. Neon courier, cyberpunk render
Lock: pink undercut, chrome jaw plate, violet iris implants. Style: neon
rim light, rain, cyan/magenta. Strength: chrome plate is unmistakable.
Weakness: neon scenes recolor skin and hair every time, so palette creep is
built into the style itself; the checklist would fight the formula.

## Pairwise
- A vs B: A wins. B's features vanish at small size and match generic anime
  prompts; A's heterochromia plus scar side can be verified in one look.
- A vs C: A wins. C's candlelight lock breaks outdoors; A's diffused
  camera-left light works in a tram, a market, and a cabin.
- A vs D: A wins. D's style causes the palette drift the checklist exists
  to catch; A's muted palette makes drift visible instead.
- B vs C: B wins on reusability (any scene), loses to A on distinctiveness.
- B vs D: B wins; D's chrome plate is strong but its light recolors the face.
- C vs D: C wins on palette control, loses on scene range.

Winner: A. Refinements carried into the final: anchor phrase repeated
verbatim in all three scenes, mirror-flip check (scar side catches flipped
generations), seed rule (change a digit, never the lock words), slot-conflict
rule (drop the hat, never edit the lock).
