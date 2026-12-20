#!/usr/bin/env python3
"""One-off for the move to the project-kit layout (Dec 2026): give each archived spout-insert STL
(v5-v12 had STLs but no preview) a preview page in its archive folder, and set every archived file's
date to when that version was first made, so previews.html lists the archive in design order.
Safe to rerun."""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_build import ROOT, read_stl, bounds, overall_dims, render

# version: (first made, local time on J's PC, what it was)
SPOUT = {
    'v5':  ('2026-12-07 01:35', 'Spout test fit (was p2s_chute_v5_spout_testfit.stl): spout plus a stub of chute wall; side plates and roof go 8 mm into the opening, floor on the 2 mm flat and 60&deg; ramp.'),
    'v6':  ('2026-12-07 01:40', 'Spout test fit (was p2s_chute_v6_spout_testfit.stl): roof reaches the top wall, 1.8 mm roof tongue with a small click bump.'),
    'v7':  ('2026-12-07 01:52', 'Spout test fit (was p2s_chute_v7_spout_testfit.stl): 5 mm catch on a thinner 1.5 mm tongue; stray brace sliver and the floor outside the printer removed.'),
    'v8':  ('2026-12-07 01:57', 'Insert only, for a quick print: a flange sticks out 5 mm past the opening on every side and sits on the back wall.'),
    'v9':  ('2026-12-07 03:06', 'No ramp piece, just a 1.8 mm notch on the 2 mm flat; bottom raised 1 mm; catch 1 mm closer to the flange.'),
    'v10': ('2026-12-07 13:54', 'Side plates rise at 80&deg; to clear the ramp; bottom lip back down on the flat.'),
    'v11': ('2026-12-07 15:54', 'Rebuilt for the re-measured 94.05 mm opening; catch at 36 mm, 0.2 mm short so the tongue pulls tight.'),
    'v12': ('2026-12-07 17:57', 'Side walls cut to two 20 mm tabs; top and bottom tabs narrowed to 28 mm to clear the rounded corners. This one fit.'),
}
DATES = {  # archive folders that already had a preview
    'chute_v1': '2026-12-06 23:31', 'chute_v2': '2026-12-06 23:47', 'chute_v3': '2026-12-06 23:59',
    'chute_v4': '2026-12-07 01:04', 'chute_v5': '2026-12-07 01:35',
}


def stamp(folder, when):
    t = datetime.datetime.strptime(when, '%Y-%m-%d %H:%M').timestamp()
    for f in os.listdir(folder):
        os.utime(os.path.join(folder, f), (t, t))


for v, (when, what) in SPOUT.items():
    d = os.path.join(ROOT, 'archive', f'spout_insert_{v}')
    tri = read_stl(os.path.join(d, f'spout_insert_{v}.stl'))
    lo, hi = bounds(tri)
    about = (f'    <p class="note"><b>Archived.</b> {what}</p>\n'
             f'    <p class="note">About <b>{hi[0]-lo[0]:.0f} &times; {hi[1]-lo[1]:.0f} &times; {hi[2]-lo[2]:.0f} mm</b>, shown as it was printed. '
             'Made before the project-kit layout, so there is no .scad for it.</p>')
    render(os.path.join(d, f'spout_insert_{v}_3d.html'), tri, v, title=f'Spout insert {v} preview (archived)',
           search=f'Archived 3D preview of P2S poop chute spout insert {v}.', parts_meta=('insert', f'Spout insert {v}', '#7cb342'),
           dims=overall_dims(lo, hi), labels=[], about=about, notes='', printing=f'    <p class="note"><code>spout_insert_{v}.stl</code> in this folder.</p>')
    stamp(d, when)
for name, when in DATES.items():
    stamp(os.path.join(ROOT, 'archive', name), when)
print('archive previews and dates done')
