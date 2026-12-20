# P2S poop chute

A purge-waste ("poop") chute that free-hangs off the back-left of a Bambu Lab P2S. A **spout insert** clicks into the printer's rear purge opening, and the **chute** hangs on the insert's two knobs, with a half-ring around the back-left foot so it can't swing. Poops fall through the hood, down the slide and into the bin.

Open `previews.html` for the 3D previews (works offline by double-click).

## Parts

| Part | Version | Status | Files |
|---|---|---|---|
| Spout insert | v13 | v12 fit; v13 adds gripping side tabs and hanging knobs | `cad/spout_insert.scad`, `stl/spout_insert.stl`, `preview/spout_insert_3d.html` |
| Chute | v13 | Hangs on the insert's knobs; not yet test-hung | `cad/chute.scad`, `stl/chute.stl`, `preview/chute_3d.html` |

Earlier versions (chute v1 to v5 concept previews, spout test fits v5 to v12) are in `archive/`.

**About the .scad files:** v13 of both parts was modelled with a mesh script that wasn't kept, so each .scad currently wraps the as-printed mesh in `cad/mesh/` and lists the numbers it was built from. Those numbers feed the preview tables but don't move the geometry yet. The next design change should rebuild the part parametrically in its .scad (then `fit_adjust` takes effect).

## Measurements (mm)

Frame: x along the printer's back from its left side, y = 0 at the back wall (negative is under the printer), z = 0 on the desk.

| Value | mm | Source |
|---|---|---|
| Opening width | 48.72 | measured |
| Opening height | 94.05 | measured (re-measured; first reading 94.55) |
| Left side to opening's left wall | 106.6 | measured |
| Printer underside to opening bottom | 154.25 | measured |
| Top wall depth, mouth to catch edge | 36.0 | measured |
| Flat floor at the mouth, then ~60° ramp up | 2.0 | measured (approx.) |
| Foot height, desk to underside (compressed) | 12.0 | **EST** (1) |
| Back-left foot diameter | 30.0 | **EST** (2) |
| Foot centre, in from back and left | 25.0 | **EST** (3) |
| Back corner starts to curve, from left | 20.0 | **EST** (4) |

## Print settings

Bambu Lab P2S, 0.4 mm nozzle. **PETG** for the parts you keep: warm air comes out of the purge opening and has softened PLA chutes. PLA is fine for fit tests. 0.2 mm layers, 3 walls, 15 to 20% infill.

- Spout insert: on its side, left flange edge down (as in the STL) so the knobs print strong. A little painted support under the side tab nearest the bed and under the catch.
- Chute: standing as it sits on the desk. Support under the slide if bridges sag.

## Rebuild

```
python3 tools/build_spout_insert.py   # cad/spout_insert.scad -> stl/ + preview/ (needs openscad)
python3 tools/build_chute.py          # cad/chute.scad -> stl/ + preview/
python3 tools/build_index.py          # previews.html + previews_stamp.js (add a "changes" line in tools/previews.json first)
```

New design version: commit, bump `VERSION` in the build script, edit the .scad, build. `tools/archive.py` moves the old preview, STL and .scad to `archive/<part>_<old version>/`.
