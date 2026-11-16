# math_minus: outline (second math story, kit, number template)

- **Title:** vi `{name} chúc đom đóm ngủ ngon` · en `{name} Says Good Night to the Fireflies`
- **Theme:** subtraction · **Section:** `math` · **Curriculum step 6:** Trừ / Taking away (`docs/math.md`), here **within 9** instead of within 5 (parent decision, Kit note 7)
- **Hero:** girl (`tool/image_refs/girl.png`). Text never gives a gender: "bé" / "the little one".
- **Moral:** vi: Có mấy bạn, bay đi mấy bạn, mình đếm những bạn còn ở lại là biết còn bao nhiêu. · en: When some fly away, we count the ones still here to find how many are left.
- **Cast:** the hero, Lulu, and up to nine little **đom đóm / fireflies** (all the same; they live in the big bush in the garden). They are the counted objects, not a talking character: they hop on their numbers, glow, and fly home behind the bush.
- **Not repeated:** no story uses fireflies, a porch, a garden or a bush (checked all `story.json` and outlines). Not used (AVOID list): sheep, fence, door, counting sheep in bed, the arrival beat (no wait spots, no `arrive` cue), the "thêm … nữa" question wording, blocks, ball, teddy, toy box, balloons, candy, cups, clock, flowers; nothing is eaten; the counted objects do not fall asleep in the ending (they go home; the ending is Lulu glowing by the bed "like a little firefly").
- **Numbers (new every play):** `a` **3–9** fireflies; `b` = 1 flies home (the first take-away stays small and always the same size, so the first question is only "one fewer") → `c = a − b` (**2–8**) left (c1 answer); `d` **1–c** more fly home → `e = c − d` (**0–7**) left (c2 answer). **e = 0 is allowed** (parent decision, Kit note 7): every firefly has flown home to sleep, the garden is empty, the right card is 0. Never above 9. One continuous group: nothing arrives, the second question starts from the first answer.
- **Near misses:** c1 = **the starting number `a`** (counting the one that already flew home: the typical take-away slip); c2 = **one off** (`near:e`, never negative, never above 9: e = 0 → 1; e = 1 → 0 or 2). Cards swap sides at random.

## Choices

### c1: a fireflies, b fly home
Question: vi `{name} ơi, có {a} bạn đom đóm, {b} bạn bay về nhà rồi. Còn lại mấy bạn đom đóm nhỉ?` · en `{name}, there were {a} fireflies, and {b} flew home. How many fireflies are left?`
- **Right answer (kind, `answer: "c"`)**: label vi `Còn {n} bạn` · en `{n} left`. a1: the c fireflies still here hop on "một … c", the hero and Lulu clap.
- **Near miss (learn, `answer: "a"`)**: same labels (card = the starting number). b1: "Mình cùng đếm lại nhé!" Lulu: the ones who flew home are not here anymore; she points, each firefly still here hops on its number. Lulu: vi **"{a} bạn, bay về {b} bạn, còn lại {c} bạn đom đóm."** · en **"{a} fireflies, {b} flew home, and {c} are left."** → rewind offer to c1, then a1.

### c2: c fireflies, d more fly home (may leave 0)
Question: vi `{name} ơi, có {c} bạn đom đóm, {d} bạn bay về nhà rồi. Còn lại mấy bạn đom đóm nhỉ?` · en `{name}, there were {c} fireflies, and {d} flew home. How many fireflies are left?` (fits e = 0: the child looks at an empty glade and the answer is 0.)
- **Right answer (kind, `answer: "e"`)**: label vi `Số {n}` · en `{n} left` ("Số không" / "zero left"; vi not `Còn {n} bạn`, because "Còn không bạn" sounds like the question "are there any left?"). d1: "Vậy là còn lại {e}." then the e fireflies hop on "một … e" (nothing when e = 0), the hero and Lulu clap.
- **Near miss (learn, `answer: "near:e"`)**: same labels. e1: "Mình cùng đếm lại nhé, thật chậm thôi." The hero looks closely, Lulu counts the ones still here (each hops on its number; none when e = 0). Lulu: vi **"{c} bạn, bay về {d} bạn, còn lại {e}."** · en **"{c} fireflies, {d} flew home, and {e} left."** (e = 0: "… còn lại không." / "… and zero left.") → rewind offer to c2, then d1.

Never "sai" / "wrong"; the right-answer scenes celebrate the counting ("{c} bạn đom đóm vẫn còn đây! Một, hai, ba!"), so they also fit after a near miss when the child skips the rewind.

**Zero-safe wording (n1 on):** `{e}` is read from `num_0` = "không" / "zero". In Vietnamese "còn lại {e}" ends the phrase without a noun ("còn lại không" = "zero left", the way a teacher says "bốn trừ bốn còn không"), always inside a statement ("Vậy là…", Lulu's lesson), never "còn lại {e} bạn" ("không bạn" sounds like a negation). `{count:e}` stands alone as its own short sentence between two full sentences, so when e = 0 it is skipped (no sound, no hops, token and its "!" dropped from the shown text) and the line still reads whole. No cue on a firefly part from c2 on (none may be on screen).

**English number agreement** (`docs/math.md`): `a` (≥ 3) and `c` (≥ 2) may stand before "fireflies" / "are"; `b`, `d` and `e` can be 1 (e also 0), so they never stand before a noun or verb that agrees: "{b} flew home", "time for {d} of them to fly home", "{e} left". Labels `{n} left` fit every number including zero. Vietnamese needs no agreement ("bạn" is the same for one or many; avoid "các bạn" right before `{e}`).

Numbers are read from the shared clips `audio/ui/<lang>/num_0` … `num_9` (`num_0` is new; `{count:9}` = "một, hai, … chín").

## Node graph

| id | type | next / options | offer_rewind_to | ambient | room | counted |
|---|---|---|---|---|---|---|
| s1 | scene | s2 | | stars | porch | field a |
| s2 | scene | s3 | | stars | porch | field a |
| s3 | scene | c1 | | stars | porch | field a, **leave b** |
| c1 | choice | right (c) → a1 (kind), near (a) → b1 (learn) | | stars | porch | field c |
| b1 | scene | a1 | c1 | stars | porch | field c |
| a1 | scene | n1 | | stars | porch | field c |
| n1 | scene | c2 | | stars | porch | field c, **leave d** |
| c2 | choice | right (e) → d1 (kind), near (near:e) → e1 (learn) | | stars | porch | field e (may be 0) |
| e1 | scene | d1 | c2 | stars | porch | field e (may be 0) |
| d1 | scene | d2 | | stars | porch | field e (may be 0) |
| d2 | scene | end | | stars | porch | field e, **leave e** (no-op when e = 0) |
| end | ending (sticker `images/sticker.webp`) | | | zzz, `ambient_origin` at the sleeping head (take it from the hero's `asleep` placement, about [0.25, 0.50]) | night (bedroom) | none (no fireflies staged) |

12 nodes. Paths: right-right = 10 nodes, near miss both times = 12. Stickers: up to 2 (right answer picked first).

`leave` is a **new math feature** (see Kit note 1a): the last `leave` fireflies on the field fly one by one to the `home` spots behind the bush on the `leave` cue word, the mirror of `arrive`. Answers of 0 are a second small feature (Kit note 1b).

Ambient: `stars` in every porch scene (night garden). Not `sparkles` in s1 even though Lulu flies in: sparkles flying over the garden would look like extra fireflies while the child is about to count. `stars` twinkle only in the top 45% of the picture, so every firefly spot sits below that band (spots below). The ending `zzz`.

Continuity:
- The hero sits on the front edge of the porch at `porch_edge` from s1 to d2 (front view, legs hanging down, no walking, no gliding). She goes inside between d2 and end (two rooms; said in d2: "Mình cũng đi ngủ thôi").
- Lulu flies in from the sky in s1 (`sky` → `air_porch`) and stays at `air_porch` until d2 (both paths start every node with her there). In end she is at `air_bed` in the bedroom.
- Fireflies: s1 opens with `a` fireflies already out at `glade_1`…`glade_a` (nothing appears inside a scene). In s3 the last one in counting order (`b` = 1) flies to `home_1` behind the bush; from c1 on `c` stay at `glade_1`…`glade_c`. In n1 the last `d` of them fly home (all of them when d = c); from c2 on `e` stay at `glade_1`…`glade_e` (none when e = 0: the glade is empty). In d2 the last `e` fly home: the garden is empty and calm at the end of d2.
- At each question every firefly on screen is a counted firefly: the ones that flew home are fully hidden behind the bush, so "how many are left?" = every firefly the child can see (none = 0).
- The fireflies that leave are always the **last in counting order** (highest numbers first: the right end of the bottom row, then the right end of the top row), so the ones still here keep their spots 1…c and the next node's `counted` shows exactly the same picture. Because higher numbers always leave first, a leaving firefly's path to the bush (straight right along its row) only crosses spots that are already empty.

## Spots (same camera in every porch scene)

Approximate pivots on the 1600×1200 canvas (x, y from 0 to 1); confirm on a `--guides` still of the new porch room.

**Glade = two rows, counted like reading a book:** top row `glade_1`…`glade_5` left to right, then the bottom row `glade_6`…`glade_9` left to right, each bottom firefly sitting in the gap between two top ones (staggered, so no two overlap and each row reads as a clear line). With a small number (3–5) only the top row is used, one neat line; from 6 on the second row fills. **Firefly size: 0.07 of the picture height** (≈ 84 px on 1200; a bit smaller than the hero's head, Kit note 11). Spacing 0.09 across (≈ 144 px, about 1.7 firefly widths), rows 0.14 apart: no overlaps, each easy to tap and count on a phone.

| spot | where | about |
|---|---|---|
| `porch_edge` | front edge of the wooden porch deck (left part), the hero sits on it facing the viewer, feet dangling over the lawn | feet ≈ [0.20, 0.86], seat ≈ [0.20, 0.74] |
| `sky` | in the night sky above the garden (Lulu's start in s1) | [0.62, 0.14] |
| `air_porch` | in the air above the porch, right of the hero's head (Lulu's counting spot) | [0.34, 0.36] |
| `glade_1` … `glade_5` (top row) | in the air over the lawn between the porch and the bush, left to right; below the stars band (firefly top edge ≈ 0.485 > 0.45) | [0.38, 0.52] / [0.47, 0.52] / [0.56, 0.52] / [0.65, 0.52] / [0.74, 0.52] |
| `glade_6` … `glade_9` (bottom row) | same glade, lower, left to right, each between two top-row spots | [0.425, 0.66] / [0.515, 0.66] / [0.605, 0.66] / [0.695, 0.66] |
| `home_1` … `home_8` | inside the bush's outline, all fully behind `bush_front` (where the leaving fireflies end up; hidden spots may overlap each other) | [0.85, 0.52] / [0.91, 0.52] / [0.85, 0.60] / [0.91, 0.60] / [0.85, 0.68] / [0.91, 0.68] / [0.88, 0.48] / [0.88, 0.74] |
| `on_bed` (bedroom) | on the bed, lying, head by the pillow | head ≈ [0.25, 0.50] |
| `air_bed` (bedroom) | in the air beside the bed, by the pillow | [0.36, 0.42] |

`math.field` = `glade_1`…`glade_9`; `math.home` (new) = `home_1`…`home_8` (at most 8 leave at once: n1 with d = c = 8; d2 at most 7; s3 one); no `math.wait`. A firefly leaving the top row slides right into the upper home spots, one leaving the bottom row into the lower ones (`home_k` given in leave order; staging may map row → spots if a straight path looks better).

Keep the bottom-right corner (Gemini watermark) clear: the bush stands above it, the corner is plain grass.

Draw order (back to front), the same in every porch scene: room → hero → firefly9 → firefly8 → … → firefly1 → **`{"cover": "bush_front"}`** (the bush redrawn from the room, so a firefly sliding into it disappears behind its leaves) → Lulu.

Counting order = top row left to right (`firefly1` at `glade_1`, nearest the hero), then bottom row left to right (`firefly6` … `firefly9`, `firefly9` nearest the bush). The hero's point and Lulu's counting follow the same order, so a 3-year-old sees "this line, then that line".

## Scenes

Hero outfit: the shared mint-green pajamas with tiny white stars, barefoot. Parts: `hero`, `lulu`, `firefly1` … `firefly9` (one shared sprite), cover `bush_front`; in end `hero`, `blanket`, `lulu`. Cues are suggestions for the writer; counts use `{count:c}` (each firefly hops on its own number, no cue needed). Two cues never share a word. Cues on a single firefly use only parts sure to be on screen (firefly1 and firefly2 up to n1, c ≥ 2; **none from c2 on**, e may be 0).

### s1 — `s1_porch` — stars (counted: field a)
- **Lời kể (vi):** {name} ngồi ở hiên nhà, đung đưa đôi chân. Trời tối rồi, trăng đã lên. Vù! Lulu bay tới, cười thật tươi: "Nhìn kìa, các bạn đom đóm đang thắp đèn đấy!"
- **Narration (en):** {name} sits on the porch, swinging both feet. It's dark now, and the moon is up. Whoosh! Lulu glides down with a big smile, "Look, the fireflies are lighting their little lamps!"
- **Layout:** porch room; hero `bed_awake` at `porch_edge`; Lulu `float` at `sky`; firefly1…a at `glade_1`…; bush cover.
- **Moves:** `Vù` → lulu move to `air_porch`; `cười` → lulu pose `talk`; `Nhìn kìa` → lulu pose `point`; `thắp đèn` → firefly1 pulse · en `Whoosh`, `smile`, `Look`, `lamps`.

### s2 — `s2_count` — stars (counted: field a)
- **Lời kể (vi):** Lulu khẽ nói: "Mình cùng đếm nhé!" Bé chỉ tay đếm theo từng bạn: {count:a}! Có {a} bạn đom đóm.
- **Narration (en):** Lulu says softly, "Let's count them!" The little one points to each one: {count:a}! {a} fireflies.
- **Layout:** s1's end: hero `bed_awake`, Lulu `point` at `air_porch` (node `poses`), firefly1…a at their glade spots.
- **Moves:** `khẽ nói` → lulu pose `talk`; `chỉ tay` → hero pose `bed_point` · en `softly`, `points`. (Each firefly hops on its number in `{count:a}`.)

### s3 — `s3_fly_home` — stars (counted: field a, leave b)
- **Lời kể (vi):** Nhà của đom đóm ở trong bụi cây kia. Nhấp nháy, nhấp nháy! {b} bạn chúc ngủ ngon, rồi bay về nhà. Bé vẫy tay: "Tạm biệt!"
- **Narration (en):** The fireflies live in the big bush. Blink, blink! Time for {b} of them to fly home. The little one waves, "Bye-bye!"
- **Layout:** hero `bed_point` at `porch_edge`, Lulu `float` at `air_porch`, firefly1…a at their glade spots.
- **Moves:** `bụi cây` → lulu pose `point` (toward the bush, right); `Nhấp nháy` → firefly1 pulse (all still here); `bay về nhà` → **firefly `leave`** (the last b in counting order slide into the bush); `vẫy tay` → hero pose `bed_wave` · en `bush`, `Blink`, `fly home`, `waves`.

### c1 — reuses `s3_fly_home` (end state) — stars (counted: field c)
- **Câu hỏi (vi):** {name} ơi, có {a} bạn đom đóm, {b} bạn bay về nhà rồi. Còn lại mấy bạn đom đóm nhỉ?
- **Question (en):** {name}, there were {a} fireflies, and {b} flew home. How many fireflies are left?
- **Layout:** s3's end: hero `bed_think` (node `poses`), Lulu `talk` at `air_porch`, firefly1…c at their glade spots, nobody else in the air.
- **Moves (optional):** `bay về nhà` → lulu pose `point` (at the bush) · en `flew home`.
- Options: `right` (kind, `answer: "c"`) and `near` (learn, `answer: "a"`), labels vi `Còn {n} bạn` · en `{n} left`; cards drawn by the app from `math.icon` (no `icon_*` pictures).

### b1 — `b1_count` — stars (counted: field c; offer_rewind_to c1, next a1)
- **Lời kể (vi):** Mình cùng đếm lại nhé! Các bạn bay về nhà rồi thì không còn ở đây nữa. Lulu chỉ vào từng bạn còn ở lại: {count:c}! Lulu cười: "{a} bạn, bay về {b} bạn, còn lại {c} bạn đom đóm."
- **Narration (en):** Let's count again together! The ones who flew home aren't here anymore. Lulu points to each one still here: {count:c}! Lulu smiles, "{a} fireflies, {b} flew home, and {c} are left."
- **Layout:** as c1: hero `bed_think` at `porch_edge`, Lulu `float` at `air_porch`, firefly1…c at their glade spots.
- **Moves:** `đếm lại` → hero pose `bed_point`; `không còn` → lulu pose `talk`; `chỉ` → lulu pose `point`; `cười` → lulu pose `talk` · en `count again`, `anymore`, `points`, `smiles`.
- The near miss's "consequence" is only this count: the bush (where the one that left is hidden) and the fireflies still here are both on screen, so the child sees why the starting number is too many.

### a1 — `a1_left` — stars (counted: field c)
- **Lời kể (vi):** {c} bạn đom đóm vẫn còn đây! {count:c}! Bé vỗ tay, Lulu cũng vỗ tay. Các bạn đom đóm bay vòng vòng, nhấp nháy chào {name}.
- **Narration (en):** {c} fireflies, still here! {count:c}! The little one claps, and Lulu claps too. The fireflies twirl and blink hello to {name}.
- **Layout (same start on both paths):** hero `bed_think` at `porch_edge`, Lulu `float` at `air_porch`, firefly1…c at their glade spots.
- **Moves:** `vỗ tay` → hero pose `bed_clap`; `cũng` → lulu pose `clap`; `vòng vòng` → firefly1 wiggle; `nhấp nháy` → firefly2 pulse · en `claps`, `too`, `twirl`, `blink`. (c ≥ 2, so firefly1 and firefly2 are always on screen.)

### n1 — `n1_more_home` — stars (counted: field c, leave d)
- **Lời kể (vi):** Trăng lên cao hơn rồi. Lulu khẽ nói: "Đom đóm cũng phải đi ngủ." Nhấp nháy, nhấp nháy! {d} bạn nữa bay về nhà. Bé vẫy tay: "Ngủ ngon nhé!"
- **Narration (en):** The moon climbs higher. Lulu says softly, "Fireflies need their sleep too." Blink, blink! Time for {d} of them to fly home. The little one waves, "Good night!"
- **Layout:** hero `bed_awake` at `porch_edge`, Lulu `float` at `air_porch`, firefly1…c at their glade spots.
- **Moves:** `khẽ nói` → lulu pose `whisper`; `Nhấp nháy` → firefly1 pulse (before anyone leaves, c ≥ 2); `bay về nhà` → **firefly `leave`** (the last d; all c when d = c, up to 8); `vẫy tay` → hero pose `bed_wave` · en `softly`, `Blink`, `fly home`, `waves`.
- Zero check: d ≥ 1 always; "{d} bạn nữa bay về nhà" / "Time for {d} of them to fly home" also fit d = c (everyone goes). Unchanged. Up to 8 leave here: the stagger must shrink so they are all home before the node ends (Kit note 1a).

### c2 — reuses `n1_more_home` (end state) — stars (counted: field e, may be 0)
- **Câu hỏi (vi):** {name} ơi, có {c} bạn đom đóm, {d} bạn bay về nhà rồi. Còn lại mấy bạn đom đóm nhỉ?
- **Question (en):** {name}, there were {c} fireflies, and {d} flew home. How many fireflies are left?
- **Layout:** n1's end: hero `bed_think` (node `poses`), Lulu `talk` at `air_porch`, firefly1…e at their glade spots (an empty glade when e = 0).
- **Moves (optional):** `bay về nhà` → lulu pose `point` · en `flew home`.
- Options: `right` (kind, `answer: "e"`), `near` (learn, `answer: "near:e"`), labels vi `Số {n}` · en `{n} left`; app-drawn cards (0 = empty card with the digit 0 only).

### e1 — `e1_count` — stars (counted: field e, may be 0; offer_rewind_to c2, next d1)
- **Lời kể (vi):** Mình cùng đếm lại nhé, thật chậm thôi. Bé nhìn thật kỹ, Lulu đếm những bạn còn ở lại. {count:e}! Lulu nói: "{c} bạn, bay về {d} bạn, còn lại {e}."
- **Narration (en):** Let's count again together, nice and slow. The little one looks closely, and Lulu counts the ones still here. {count:e}! Lulu says, "{c} fireflies, {d} flew home, and {e} left."
- With e = 0 it plays as: "… Lulu đếm những bạn còn ở lại. Lulu nói: "Bốn bạn, bay về bốn bạn, còn lại không."" · "… Lulu counts the ones still here. Lulu says, "Four fireflies, four flew home, and zero left."" (the empty glade is the count).
- **Layout:** as c2: hero `bed_think`, Lulu `float` at `air_porch`, firefly1…e at their glade spots.
- **Moves:** `nhìn thật kỹ` → hero pose `bed_point`; `đếm những` → lulu pose `point`; `nói` → lulu pose `talk` · en `looks closely`, `counts the`, `says`.

### d1 — `d1_left` — stars (counted: field e, may be 0)
- **Lời kể (vi):** Vậy là còn lại {e}. {count:e}! Bé vỗ tay, Lulu cũng vỗ tay. Vườn đêm thật yên, cửa sổ sáng thật ấm.
- **Narration (en):** So that's {e} left! {count:e}! The little one claps, and Lulu claps too. The garden is calm, and the window glows warm.
- With e = 0: "Vậy là còn lại không. Bé vỗ tay…" · "So that's zero left! The little one claps…".
- **Layout (same start on both paths):** hero `bed_think`, Lulu `float` at `air_porch`, firefly1…e at their glade spots.
- **Moves:** `vỗ tay` → hero pose `bed_clap`; `cũng` → lulu pose `clap`; `yên` → lulu pose `glow` · en `claps`, `too`, `calm`. No firefly cue (e may be 0); the fireflies that are there hop on `{count:e}`.

### d2 — `d2_goodnight` — stars (counted: field e, leave e)
- **Lời kể (vi):** Oáp! Bé ngáp một cái thật dài. Lulu thì thầm: "Đom đóm về nhà ngủ hết rồi. Mình cũng đi ngủ thôi." Bé vẫy tay chúc khu vườn ngủ ngon.
- **Narration (en):** Yaaawn! The little one gives a big, long yawn. Lulu whispers, "All the fireflies are snug at home now. Time for bed for us too." The little one waves good night to the garden.
- **Layout:** hero `bed_clap` at `porch_edge`, Lulu `float` at `air_porch`, firefly1…e at their glade spots.
- **Moves:** `Oáp` → hero pose `bed_yawn`; `thì thầm` → lulu pose `whisper`; `Đom đóm` → **firefly `leave`** (all e, highest number first, up to 7, so they are behind the bush by "hết rồi"; no-op when e = 0, the line is already true); `vẫy tay` → hero pose `bed_wave` · en `Yaaawn`, `whispers`, `All the fireflies`, `waves`. The garden ends empty and quiet: only the moon, the stars and the bush.

### end — `end_asleep` — zzz (bedroom, no counted)
- **Lời kể (vi):** Bé nằm xuống, chăn ấm ôm lấy bé. Lulu tỏa ánh sáng dịu dàng bên giường, như một bạn đom đóm nhỏ. Lulu thì thầm: "Ngủ ngon nhé, {name}."
- **Narration (en):** The little one snuggles under the warm blanket. Lulu glows softly by the bed, like a little firefly. Lulu whispers, "Good night, {name}."
- **Layout:** night room (tidy_toys bedroom); hero `asleep` at `on_bed`, blanket lump over the body; Lulu `float` at `air_bed`. No firefly parts in this room.
- **Ambient:** `zzz`, `ambient_origin` at the hero's head (≈ [0.25, 0.50]).
- **Moves:** `ánh sáng` → lulu pose `glow`; `thì thầm` → lulu pose `whisper` · en `glows`, `whispers`.

## Setting

Two rooms (Kit note 2):

**`porch` (NEW Gemini room, every scene but end).** A cozy back porch and small garden at night, empty, seen straight from the front at the same camera height and distance as the tidy_toys bedroom (attach `kit/room.png` for style, light and scale only, like `tell_truth`'s bath room):
- **Left (about the left 32%):** a low light-wood porch deck, raised about a small child's knee height above the lawn, its plain front edge facing the viewer (where the hero sits, legs hanging over it); behind it the house wall in warm peach with one window glowing warm yellow (curtains, nobody inside) and a small warm lamp on the wall up high, left of the window. No door, no steps people would use, no chairs, no pots.
- **Middle (about x 0.33–0.78):** an open soft dark-green lawn in the lower part of the picture and lots of open dark air above it (the firefly glade, two rows from about y 0.48 to 0.70): nothing standing in it.
- **Right (about x 0.78–0.99):** **one big round leafy bush** on the lawn (`bush`): dense deep-green leaves, rounded like a big cushion, about a quarter of the picture wide and tall enough that its top is at about y 0.38 (well above the top glade row); no flowers, no berries, no faces, no glow. Its base sits on the lawn at about y 0.80; below it, the bottom-right corner is plain grass.
- **Back:** a few soft dark tree shapes far away, and a deep blue night sky with a crescent moon (upper right, above the bush) and a few small stars.
- **Must not have:** any firefly, glowing dot or speck of light in the garden (the app adds every firefly; a drawn one would be counted by the child, and would break the "zero left" picture), no fence, no flowers, no text.
- The story needs: an open glade of air from the porch edge to the bush, below the top 45%, wide and tall enough for two rows of fireflies (five above, four below); the bush's outline clear enough to redraw as the cover `bush_front`, and big enough to hide eight; a clear bottom-right corner.

**`night` (copy of `tidy_toys/kit/room.png`, end only).** The shared cozy kid bedroom at night (bed with white pillow and lavender blanket on the left wall, window with the crescent moon, small lamp, rug, door). No new art.

Recurring props (sizes compared with the hero's head):
- **Firefly (`firefly`):** a tiny friendly soft-3D firefly: a small round body in warm dark amber-brown, two little round see-through wings on its back, two short antennae with round tips, big dot eyes and a tiny smile, and a big round tail bulb glowing soft lemon yellow; the light stays on its own tail (no halo, no rays: a halo can't be cut; the app's idle `glow` makes it pulse). Seen three-quarter, facing the viewer and turned a little LEFT (toward the hero), wings up as if hovering. On stage **0.07 of the picture height** (a bit smaller than the hero's head), never below 0.06, so nine fit apart in two rows and each is still easy to count on a phone. All nine are the very same sprite. One state.
- **Bush (`bush_front`):** part of the porch room, redrawn as a cover; its top well above the top glade row, big enough that eight fireflies at `home_1`–`home_8` vanish completely behind it (each home spot at least half a firefly inside the outline).
- **Blanket lump (`blanket_lump`):** from `tidy_toys/kit/props.png`, over the hero's body in end.

## Choice icons (drawn by the app, no Gemini, no `icon_*` files)

All four options: the app draws `math.icon` (the transparent `firefly` sprite layer) N times under the digit (`CountIcon`), cards shuffled; N = 0 draws only the digit 0 on an empty card. **Up to 9 icons on one card** (c1's near card when a = 9, c1's right card up to 8, c2's cards up to 8): `CountIcon` must lay them out in rows (e.g. 5 + 4, like the glade, or 3 × 3) with each firefly still clearly separate at the card's size; check the 9-icon card on a phone (Kit note 1c).

| choice | option | kind | answer | card |
|---|---|---|---|---|
| c1 | right | kind | `c` (2–8) | c fireflies + digit |
| c1 | near | learn | `a` (3–9, the starting number) | a fireflies + digit |
| c2 | right | kind | `e` (0–7) | e fireflies + digit (0: digit only) |
| c2 | near | learn | `near:e` (one more or one less, 0–8, never negative: 0 → 1; 1 → 0 or 2) | n fireflies + digit (0: digit only) |

## Cover and sticker (normal Gemini pictures)

- **Cover (`cover.webp`, 800×600):** the night porch and garden (as the porch room), crescent moon. The girl sits on the edge of the porch, legs hanging down, smiling and pointing at **one** little firefly hovering in the air over the lawn, its tail glowing soft yellow; Lulu floats nearby, glowing softly; the big round bush on the right. Only one firefly (the cover never shows a count), no other glowing dots; no digits, no text. Hero, Lulu and the firefly do not touch. Attach the porch room and the firefly sheet.
- **Sticker (`sticker.webp`, 600×600):** one little firefly resting on a big green leaf, its tail glowing soft lemon yellow, a small yellow star just above it; round sticker with a white border. No hero, no numbers, no text.

## Pose and prop lists

**Hero poses (7).** All porch figures are the `hero_j` front view (math_plus): sitting on an invisible seat facing the viewer, knees bent, lower legs hanging down, bare feet dangling; here the seat is the porch edge.
1. `bed_awake` — copied, `math_plus` hero_j: both hands on the knees, eyes wide, small happy smile (s1, s2, n1)
2. `bed_point` — copied, hero_j: one arm stretched forward and down, pointing, mouth open as if counting (s2, s3, b1, e1)
3. `bed_think` — copied, hero_j: finger on the chin, gentle thinking smile (c1, b1, a1, c2, e1, d1)
4. `bed_clap` — copied, hero_j: clapping in front of the chest, eyes closed, big smile (a1, d1, d2 start)
5. `bed_wave` — **new, sheet hero_k**: same front-view sitting, one hand waving high toward the right, a soft happy smile, the other hand on the knee (s3, n1, d2)
6. `bed_yawn` — **new, hero_k**: same front-view sitting, a huge sleepy yawn, mouth wide open, eyes squeezed shut, one fist rubbing an eye, the other hand on the knee (d2)
7. `asleep` — copied, `tidy_toys` hero_b: lies on one side, head to the LEFT, eyes closed (end)

New sheet `hero_k`: 2 figures (2 columns), attaches `kit/hero_j.png` (same girl, same size, same front view). Useful later for any "sitting on the bed edge" story.

**Lulu poses (6), all from `tidy_toys` lulu_a (copy, no new sheet):** `float`, `talk` (s1, s2, b1, e1, choices), `point` (s1, s3, b1, e1, c1/c2), `clap` (a1, d1), `whisper` (n1, d2, end), `glow` (d1, end).

**Props (2 sprites + 1 room cover):**
- `firefly` — **new sheet `props_firefly`** (3 columns): `firefly` plus identical spares `firefly_2`, `firefly_3` (staging uses the cleanest; also `math.icon`). Used by parts `firefly1`–`firefly9`, one state, idle `glow`.
- `blanket_lump` — copied from `tidy_toys/kit/props.png` (end).
- `bush_front` — not a sprite: a `covers` polygon of the porch room.

Gemini work for this story: porch room, hero_k (2 figures), props_firefly (3 identical figures), cover, sticker = **5 images**. Bedroom, hero_j, hero_b, Lulu and the blanket are copies.

## Kit notes (for the parent to approve)

1. **New app features needed (main session builds them before staging and cues; the outline and script don't depend on how):**
   - **1a. `leave` (the mirror of `arrive`).** Nothing in the app can take away a number of objects that changes every play (a fixed `move` cue names one fixed part). Proposed, small and shaped like `arrive`:
     - `math.home`: spots where leaving objects go (here `home_1`–`home_8`, behind the bush).
     - Node `"counted": {"field": "a", "leave": "b"}`: objects 1…a stand on their field spots as usual.
     - Cue `{"word": "bay về nhà", "part": "firefly", "action": "leave"}`: objects a, a−1, … a−b+1 (highest number first) slide one after another to `home_1`, `home_2`…; they end behind the bush cover. The next node's `counted` (field c) simply shows 1…c. `leave` = 0 (d2 when e = 0) is a valid no-op: the cue does nothing.
     - Stagger: with up to 8 leaving, the per-object delay shrinks so the whole group is home in about 2.5 s (e.g. `min(arriveStagger, 2.5 s / n)`), well before the node's narration ends.
     - Parser + `check_story.py` (kept in sync): `leave` ≤ `field`, `leave` ≤ number of `home` spots, a `leave` cue only on a node with `counted.leave`. `docs/math.md` gets the new key (curriculum step 6 already says "the leaving one moves behind something drawn later").
   - **1b. Answers of 0 (story opt-in `"math": {"zero": true, …}`, so other math stories keep "never 0").**
     - Audio: new shared clips `assets/audio/ui/vi/num_0.m4a` ("không") and `assets/audio/ui/en/num_0.m4a` ("zero"); `{e}` with 0 is shown as "không" / "zero" (capitalised at a sentence start).
     - `{count:0}`: no audio, no hops; the shown text drops the token and the "!" right after it. The line's other pieces play as usual (they are separate clips already, so nothing is re-recorded). `gen_audio.py --list` / `split_numbers.py` keep printing non-zero example numbers for the one-go recordings.
     - `near:x` never negative: `near:0` → 1; with `zero` on, `near:1` may be 0 or 2.
     - `CountIcon(0)`: an empty card with only the digit 0 (no sprite).
     - A choice / scene `counted.field` may be 0 (empty glade).
     - Parser (`math.dart`), `tool/story_text.py` and `check_story.py` (kept in sync, + the Dart test): with `zero` on, vars and answers may be 0 (answers 0…field spots), combinations tried include e = 0; without it the old 1… ranges stay.
     - `docs/math.md`: the "never 0" rules (options line and Writing rules) become "never 0 unless the story sets `math.zero` (take-away down to 'all gone'); then `{count:x}` stands as its own sentence, vi says 'còn lại {x}' without a noun, no cue on a counted part that may be gone".
   - **1c. Up to 9 objects.** The checker already allows vars 1…10 and answers up to the number of field spots (9 here); what changes: `CountIcon` lays out up to 9 icons in rows (5 + 4 or 3 × 3) and stays readable on a phone card; `{count:9}` and `num_0`…`num_9` clips (all but `num_0` exist); `docs/math.md`'s "differences ≤ 5" / "within 5" becomes a default a story may raise (this one: within 9, parent decision). Stage/`layers.json` size: nine firefly parts share one sprite layer, so the asset budget barely grows.
2. **Second room: a new porch/garden room**, because fireflies need a garden and a bush to fly home into; the bedroom (copy of `tidy_toys/kit/room.png`) is used only for the ending. The hero goes inside between d2 and end (said in d2: "Mình cũng đi ngủ thôi").
3. **Fireflies are already out when s1 starts** (nothing appears inside a scene); s1's line says they are lighting their lamps, so the eye goes to them.
4. **Flying home = a slide behind the bush.** No arc or fade: each leaving firefly slides straight right along its row into a `home_k` inside the bush outline; the bush is a room cover drawn after the fireflies (`{"cover": "bush_front"}`), so it disappears behind the leaves. Highest numbers leave first, so the ones still here never move, nobody slides across a firefly that stays, and the next node shows the same picture.
5. **Hero sits on the porch edge the whole time** with the math_plus front-view sitting figures (hero_j) reused as-is; only `bed_wave` and `bed_yawn` are new (one small sheet). No walking or gliding.
6. **Ambient stays `stars`** in s1 too (no `sparkles` when Lulu arrives): sparkles would look like extra fireflies. The stars band covers only the top 45% of the picture, so every glade spot is at y ≥ 0.52 (firefly top edge ≈ 0.485); Lulu's `air_porch` may sit in the band (she is big and white, not a firefly).
7. **Numbers: up to 9, zero allowed (parent decisions 2026-11-16, override `docs/math.md`'s "within 5" and "never 0" for this story):** `a` 3–9, `b` = 1 (first take-away stays small), `c = a − 1` (2–8), `d` 1–c, `e = c − d` (0–7). "Có thể lên đến 9 con thay vì 5 con." "Các bạn đom đóm có thể về 0, tức là các bạn đều đã về nhà ngủ": when d = c every firefly flies home in n1, c2 still asks "còn lại mấy bạn?" over an empty glade and the right card is 0 (near miss 1). Lines from n1 on are written to read for e = 0 and e ≥ 1 in both languages (see "Zero-safe wording"); c2's vi labels are `Số {n}`; firefly cues stop after n1; d2's `leave e` is a no-op at 0. c1 stays as before (b = 1, never 0 there). Chance of e = 0 is 1 in c. If second take-aways of up to 8 feel too hard, use `a` 3–6 (capping `d` instead would make e = 0 impossible for big c).
8. **Near miss c1 = the starting number** (`"answer": "a"`, already supported: answers are any expression), the typical take-away slip; c2 = one off (`near:e`, 0 → 1). In q1 they are the same number (b = 1); b1's wording ("the ones who flew home aren't here anymore") speaks to that slip.
9. **The ending is not "the counted objects fall asleep"** (math_plus): the fireflies go home in d2 and are not in the ending; the closing image is Lulu glowing by the bed like a little firefly, the hero asleep. The end node has no `counted` and no firefly parts.
10. **No AI picture shows a count.** Every counted firefly is its own part; the porch room has no glowing dots; cover and sticker show one firefly; digits only on the app-drawn cards. **No SVG overlays** needed.
11. **Firefly size vs. space:** nine fireflies at 0.07 of the picture height in two staggered rows (5 + 4, spacing 0.09 across, 0.14 between rows) between the porch edge and the bush, below the stars band; the bush (bigger than in the 5-firefly plan: about a quarter of the picture wide, top ≈ y 0.38) must hide eight at `home_1`–`home_8`. If they crowd, shrink toward 0.06 (never smaller) before moving the bush or the porch.
