VERDICT: FIX

## check_story.py
```
math_minus: 0 errors, 0 warnings
```

## FIX
- b1 (vi): b is always 1 (`"b": [1, 1]`), and s3 shows exactly one firefly flying home. But the line says it in the plural ("Các bạn"), so a child hears "several went home" while only one is gone. That muddles the exact slip this near miss is meant to fix. Cue `không còn` stays → "Bạn bay về nhà rồi thì không còn ở đây nữa."
- b1 (en): same problem: "The ones who flew home aren't here anymore." is plural, but one flew home. Cue `anymore` stays → "The one who flew home isn't here anymore."

## Checks passed
- **Name rule** (checked every node by hand, both languages): s1, c1, c2 start with `{name}`; a1 and end finish with it. Each line has it once, and no label has it. The hero has no gender anywhere.
- **Arithmetic:** a 3–9, b = 1, c = a − 1 (2–8), d 1…c, e = c − d (0–7). Nothing goes above 9. c1: the kind answer is c, the learn answer is a = c + 1 (never equal, never 0). c2: the kind answer is e, the learn answer is near:e (e = 0 → 1, never negative, max 8). The `counted` values match the outline graph (s3 leave b, n1 leave d, d2 leave e). Home has 8 spots, enough for the largest group that leaves (d = c = 8).
- **Zero, e = 0, n1 on:**
  - n1, c2 and d2 don't depend on e.
  - e1 vi: "… Lulu đếm những bạn còn ở lại. Lulu nói: "Bốn bạn, bay về bốn bạn, còn lại không."" reads whole.
  - e1 en: "… and zero left." reads whole.
  - d1 vi: "Vậy là còn lại không. Bé vỗ tay, …" reads whole.
  - d1 en: "So that's zero left! The little one claps, …" reads whole.
  - `{count:e}` is always its own sentence, so when e = 0 the pieces left (". ", "! Bé …") have no letters and are skipped cleanly.
  - No cue points at a firefly part from c2 on. d2's `leave e` does nothing at 0, and its line ("về nhà ngủ hết rồi" / "All the fireflies are snug at home now") is still true.
- **e ≥ 1:**
  - vi reads "còn lại một / ba", and en reads "one left / three left".
  - d1 with e = 1 gives "Vậy là còn lại một. Một! Bé vỗ tay" / "So that's one left! One! …", which is fine.
- **English number agreement, 0–9:**
  - Only a (≥ 3) and c (≥ 2) come before "fireflies" or "are": s2, c1, c2, b1, a1, e1.
  - b, d and e only appear as "{b} flew home", "Time for {d} of them", "{e} left" and "that's {e} left", which work for any number.
  - The label `{n} left` works for 0–9.
- **Math pattern:** the learn paths (b1, e1) count again without "sai" or "wrong" and offer the rewind (b1 → c1, e1 → c2). They then join a1 / d1, which celebrate the count and fit both paths. There is one topic (taking away).
- **Graph, images, ambients, poses:** these match the outline (12 nodes, `stars` on the porch, `zzz` + origin [0.25, 0.5] in end). Cue words appear in their lines, and no two cues share a word.
- **Safety and tone:** calm night-garden goodbye. The hero sits on a low porch edge (no climbing) with Lulu, under a lit window. Nothing scary.

## NOTES (optional, not blocking)
- **d1 / e1 vi, "còn lại không":** heard out loud, a final "không" can sound like the question particle ("còn lại không?" = "any left?"). The "Vậy là…" / Lulu's lesson framing plus a falling tone should make it a statement. When the parent records, check that num_0 ("không") placed after "còn lại" comes out flat, not rising. If it still sounds like a question, a zero-safe alternative for both lines is "… còn lại số {e}." ("còn lại số không" / "còn lại số ba"). It also matches c2's labels `Số {n}`.
- **num_0 clip:** `assets/audio/ui/vi/num_0.m4a` and `assets/audio/ui/en/num_0.m4a` don't exist yet (needed for e = 0 and for the "Số không" / "zero left" card).
- **end (vi)** shortens the outline's "Lulu tỏa ánh sáng dịu dàng bên giường" to "Lulu tỏa sáng bên giường", which loses the soft "dịu dàng" that en keeps ("glows softly"). Optional: "Lulu tỏa sáng dịu dàng bên giường, như một bạn đom đóm nhỏ." (cue `tỏa sáng` unchanged).
- **d2 (en):** "Time for bed for us too." is a little clunky. Optional: "Time for us to go to bed too."
- **e1 when e = 0:** "Lulu counts the ones still here" is followed by no counting. The empty glade carries it and the lesson line follows at once, so this is acceptable. Listen once at e = 0 to confirm the gap isn't odd.
- **b1 length:** with c = 8 (count to eight plus the lesson sentence), b1 runs about 15 s, above the ~10 s guide. It's the teaching scene, so it's fine. Check it at a = 9.
- **c1 labels:** both are `Còn {n} bạn`, so they start the same. That is the standard math pattern (the number makes the difference), not a defect.
