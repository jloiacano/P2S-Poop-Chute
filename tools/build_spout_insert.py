#!/usr/bin/env python3
"""Rebuild stl/spout_insert.stl and preview/spout_insert_3d.html from cad/spout_insert.scad.

Usage: python3 tools/build_spout_insert.py      (needs openscad on PATH)
New design version: commit, bump VERSION, edit the .scad, build (archive.py moves the old one out).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import archive_previous
from kit_build import build, overall_dims

VERSION = 'v13'
CHANGE = ('v12 as it fit, plus 40 mm side tabs (were 20) that flare out 0.8 mm to grip the walls, and two '
          'hanging knobs two-thirds of the way up the face for the chute\'s hooks.')


def page(V, lo, hi):
    dims = overall_dims(lo, hi) + [
        dict(name='Opening width', v=V['opening_w'], src='measured'),
        dict(name='Opening height', v=V['opening_h'], src='measured'),
        dict(name='Top wall depth (to the catch)', v=V['top_wall_depth'], src='measured'),
        dict(name='Flat floor at the mouth', v=V['mouth_flat'], src='measured'),
        dict(name='Side clearance (each side)', v=V['side_clear'], src='chosen'),
        dict(name='Flange lap onto the back wall', v=V['flange_lap'], src='chosen'),
        dict(name='Side tab height', v=V['side_tab_h'], src='chosen'),
        dict(name='Side tab thickness', v=V['side_tab_t'], src='chosen'),
        dict(name='Side tab flare', v=V['side_tab_flare'], src='chosen'),
        dict(name='Tab depth into the opening', v=V['tab_depth'], src='chosen'),
        dict(name='Top and bottom tab width', v=V['top_bot_tab_w'], src='chosen'),
        dict(name='Catch height', v=V['catch_h'], src='chosen'),
        dict(name='Knob diameter', v=V['knob_d'], src='chosen'),
        dict(name='Knob cap diameter', v=V['knob_cap_d'], src='chosen'),
    ]
    about = ('    <p class="note">The piece that plugs into the P2S rear purge opening and carries the chute. The <b>flange</b> sits on the back '
             'wall, the <b>top tab</b> clicks its 5 mm catch over the end of the 36 mm top wall, the <b>bottom lip</b> sits on the 2 mm flat, '
             'and the <b>side tabs</b> grip the side walls. Nothing reaches into the opening\'s rounded corners. The two <b>knobs</b> on the '
             f'face take the chute\'s weight. Shown as printed, on its side. About <b>{hi[0]-lo[0]:.0f} &times; {hi[1]-lo[1]:.0f} &times; {hi[2]-lo[2]:.0f} mm</b>.</p>\n'
             f'    <p class="note"><b>{VERSION}:</b> {CHANGE}</p>\n'
             '    <p class="note"><b>Taking it out:</b> press the top tongue\'s tip down, then slide it out. A pull alone won\'t release it.</p>')
    notes = ('    <div class="q">All the opening sizes are J\'s measurements; v12 with these numbers fit. No estimates on this part.</div>\n'
             '    <div class="q">Source: <code>cad/spout_insert.scad</code> wraps the v13 mesh as printed (the script that made it wasn\'t kept), so the numbers above document it but don\'t move it yet. Next design change: rebuild it parametrically.</div>')
    printing = ('    <ul class="note">\n'
                '      <li><code>stl/spout_insert.stl</code>, Bambu P2S, 0.4 mm nozzle. About 7.7 cm&sup3;.</li>\n'
                '      <li><b>On its side</b> (left flange edge down, as in the file) so the knobs print strong.</li>\n'
                '      <li>Paint a little support under the side tab nearest the bed and under the catch.</li>\n'
                '      <li><b>PETG</b> for daily use (warm air from the opening); PLA is fine for a fit test.</li>\n'
                '    </ul>')
    return dict(title=f'Spout insert {VERSION} preview', search='3D preview of the P2S poop chute spout insert that plugs into the rear purge opening, with measurements and print settings.',
                parts_meta=('insert', f'Spout insert {VERSION}', '#7cb342'), dims=dims, labels=[], about=about, notes=notes,
                printing=printing)


if __name__ == '__main__':
    archive_previous('spout_insert', VERSION)
    build('spout_insert', VERSION, 'P2S poop chute: spout insert ' + VERSION, page)
