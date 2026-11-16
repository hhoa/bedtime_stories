import json, math, sys
P = dict(
  hero_at=[0.22, 0.76], hero_scale=0.5,
  lulu_air=[0.30, 0.32], lulu_sky=[0.55, 0.14], lulu_scale=0.30,
  firefly_scale=0.2,
  field=[[0.42,0.45],[0.485,0.45],[0.55,0.45],[0.615,0.45],[0.68,0.45],[0.4525,0.59],[0.5175,0.59],[0.5825,0.59],[0.6475,0.59]],
  home=[[0.83,0.40],[0.89,0.38],[0.94,0.43],[0.81,0.48],[0.87,0.46],[0.93,0.50],[0.84,0.56],[0.90,0.57]],
  bush=(0.865,0.465,0.125,0.175),
)
if len(sys.argv) > 1: P.update(json.loads(sys.argv[1]))
cx, cy, rx, ry = P['bush']
bush = [[round(min(1.0, cx + rx*math.cos(t)),4), round(cy + ry*math.sin(t),4)] for t in [2*math.pi*i/32 for i in range(32)]]
hero_poses = {f'bed_{p}': f'hero_l/side_{p}' for p in ['awake','point','think','clap','wave','yawn']}
lulu_poses = {p: f'lulu_a/{p}' for p in ['float','talk','glow','point','clap','whisper']}
def porch(hero_pose, lulu_at):
    parts = [{"kind": "hero", "sprite": hero_poses[hero_pose], "at": P['hero_at'], "poses": hero_poses}]
    for k in range(9, 0, -1):
        parts.append({"kind": f"firefly{k}", "sprite": "props_firefly/firefly_3", "at": P['field'][k-1], "idle": "glow"})
    parts.append({"cover": "bush_front"})
    parts.append({"kind": "lulu", "sprite": "lulu_a/float", "at": lulu_at, "poses": lulu_poses})
    return {"room": "porch", "parts": parts}
scenes = {
  "s1_porch": porch('bed_awake', P['lulu_sky']),
  "s2_count": porch('bed_awake', P['lulu_air']),
  "s3_fly_home": porch('bed_point', P['lulu_air']),
  "b1_count": porch('bed_think', P['lulu_air']),
  "a1_left": porch('bed_think', P['lulu_air']),
  "n1_more_home": porch('bed_awake', P['lulu_air']),
  "e1_count": porch('bed_think', P['lulu_air']),
  "d1_left": porch('bed_think', P['lulu_air']),
  "d2_goodnight": porch('bed_clap', P['lulu_air']),
  "end_asleep": {"room": "night", "parts": [
    {"kind": "hero", "sprite": "hero_b/asleep", "at": [0.29, 0.575], "idle": "breathe", "tap": None},
    {"kind": "blanket", "sprite": "props/blanket_lump", "at": [0.425, 0.61], "scale": 1.3, "tap": None},
    {"kind": "lulu", "sprite": "lulu_a/float", "at": [0.40, 0.27], "scale": 1.13, "poses": lulu_poses}]},
}
spec = {
  "_note": "Porch = kit/room_porch.png (2400x1792, 4:3, no crop): house wall + window x 0-0.22, deck top y 0.57-0.73, its front edge x 0-0.2 at y ~0.73 (front face to y ~0.86), deck side runs diagonally to x 0.4 / y 0.58; lawn horizon y ~0.52; far trees x 0.22-0.43 (y 0.28-0.52); bush ellipse ~ centre [0.865, 0.465], x 0.73-1.0, y 0.28-0.66; moon [0.85, 0.13]; stars only top 0.2. Hero hero_l (3/4 view turned right, sitting, like the cover) on the deck's SIDE edge (parent 2026-11-16); pose names stay bed_* in story.json. Fireflies (props_firefly, centre anchor) at math.field: top row 1-5, bottom row 6-9 between them; drawn 9..1 then bush_front cover then Lulu; leaving ones slide to math.home inside the bush. Night = tidy_toys room.png with tell_truth's crop; end like tell_truth's end_asleep. Generator: docs/stories/math_minus/mk_stage.py (run from the repo root).",
  "rooms": {
    "porch": {"file": "kit/room_porch.png"},
    "night": {"file": "kit/room_night.png", "crop": [0.05, 0.0, 0.7942, 1.0], "erase_specks": [[0.0, 0.1, 0.2, 0.45]]},
  },
  "tint": 0.0,
  "sheets": {
    "hero_l": {"scale": P['hero_scale']},
    "hero_b": {"scale": 0.61},
    "lulu_a": {"scale": P['lulu_scale'], "anchor": "center"},
    "props": {"scale": 0.72},
    "props_firefly": {"scale": P['firefly_scale'], "anchor": "center"},
  },
  "covers": {"bush_front": bush},
  "scenes": scenes,
}
json.dump(spec, open('docs/stories/math_minus/stage.json', 'w'), indent=2, ensure_ascii=False)
s = json.load(open('assets/stories/math_minus/story.json'))
half = round(464*P['firefly_scale']/1200/2, 4)
s['math']['field'] = [[x, round(y+half,4)] for x,y in P['field']]; s['math']['home'] = [[x, round(y+half,4)] for x,y in P['home']]
s['math']['icon'] = 'images/layers/kit_props_firefly_firefly_3.webp'
# Keep one cue / spot per line (tool/cue_times.py reads cue objects line by line).
marks = {}
def mark(o):
    k = f'@@{len(marks)}@@'
    marks[k] = json.dumps(o, ensure_ascii=False)
    return k
for n in s['nodes']:
    for lang, cs in (n.get('cues') or {}).items():
        n['cues'][lang] = [mark(c) for c in cs]
    for key in ('ambient_origin',):
        if key in n: n[key] = mark(n[key])
if 'math' in s:
    for key in ('field', 'home', 'wait'):
        if key in s['math']:
            s['math'][key] = [mark(x) for x in s['math'][key]]
    for k, v in s['math'].get('vars', {}).items():
        if isinstance(v, list): s['math']['vars'][k] = mark(v)
out = json.dumps(s, ensure_ascii=False, indent=2)
for k, v in marks.items():
    out = out.replace(f'"{k}"', v)
open('assets/stories/math_minus/story.json', 'w').write(out + '\n')

print('ok')
