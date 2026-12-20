#!/usr/bin/env python3
"""Rebuild stl/chute.stl and preview/chute_3d.html from cad/chute.scad.

Usage: python3 tools/build_chute.py      (needs openscad on PATH)
New design version: commit, bump VERSION, edit the .scad, build (archive.py moves the old one out).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import archive_previous
from kit_build import build, overall_dims

VERSION = 'v13'
CHANGE = ('The old spout is gone: a hood with side walls and a roof surrounds the spout insert, two hook plates '
          'hang on its knobs, and the foot ring became a 4 mm half-ring so the chute can slide on.')


def page(V, lo, hi):
    fx = fy = V['foot_inset']; fd, fh, cc = V['foot_d'], V['foot_h'], V['corner_curve']
    ox, ow, oz, oh = V['opening_x'], V['opening_w'], V['foot_h'] + V['opening_above_body'], V['opening_h']
    dims = overall_dims(lo, hi) + [
        dict(name='Foot height (desk to printer underside)', short='foot height', v=fh, src='EST', est=1,
             a=[fx, -fy, 0], b=[fx, -fy, fh], at=[fx - 22, -fy - 12, fh / 2 + 4]),
        dict(name='Foot diameter', short='foot', v=fd, src='EST', est=2,
             a=[fx - fd / 2, -fy, fh + 2], b=[fx + fd / 2, -fy, fh + 2], at=[fx, -fy, fh + 8]),
        dict(name='Foot centre, in from back and left', short='foot centre', v=fx, src='EST', est=3,
             a=[0, -fy, 1], b=[fx, -fy, 1], at=[fx / 2, -fy - 16, -3]),
        dict(name='Back corner starts to curve', short='corner', v=cc, src='EST', est=4,
             a=[0, 0, 60], b=[cc, 0, 60], ext=[[[0, 0, 0], [0, 0, 64]]], at=[cc / 2, 0, 66]),
        dict(name='Opening from the left side', short='to opening', v=ox, src='measured',
             a=[0, 0, oz], b=[ox, 0, oz], ext=[[[0, 0, 0], [0, 0, oz + 4]]]),
        dict(name='Opening width', short='opening w', v=ow, src='measured', a=[ox, 0, oz], b=[ox + ow, 0, oz], at=[ox + ow / 2, 0, oz - 6]),
        dict(name='Opening height', short='opening h', v=oh, src='measured', a=[ox + ow, 0, oz], b=[ox + ow, 0, oz + oh],
             at=[ox + ow + 14, 0, oz + oh / 2]),
        dict(name='Printer underside to opening bottom', short='underside to opening', v=V['opening_above_body'], src='measured',
             a=[ox - 6, 0, fh], b=[ox - 6, 0, oz], at=[ox - 22, 0, (fh + oz) / 2]),
        dict(name='Desk to opening bottom', v=oz, src='worked out (EST 1 + measured)'),
        dict(name='Top wall depth (to the catch)', v=V['top_wall_depth'], src='measured'),
        dict(name='Flat floor at the mouth', v=V['mouth_flat'], src='measured'),
        dict(name='Foot half-ring height', v=V['foot_ring_h'], src='chosen'),
    ]
    labels = [dict(t='<b>Foot half-ring</b>', p=[12, -40, 6]), dict(t='<b>Hood</b> (around the insert)', p=[(ox + ow / 2), 30, hi[2] + 6]),
              dict(t='<b>Slide</b>', p=[60, 40, 90]), dict(t='<b>Base</b>', p=[150, 40, 8])]
    views = [dict(label='Foot ring', c=[20, -25, 4], th=-0.9, ph=0.9, r=140),
             dict(label='Hood (from behind)', c=[ox + ow / 2, 30, 200], th=3.1416, ph=0.25, r=260)]
    about = (f'    <p class="note">The chute that hangs off the back-left of the P2S. Purge poops leave the rear opening, fall through the '
             f'<b>hood</b> onto the <b>slide</b> and into the bin. It hangs from the spout insert\'s two knobs on <b>L-shaped hook slots</b>, '
             f'and a <b>4 mm half-ring</b> wraps the left side of the back-left foot so it can\'t swing. About '
             f'<b>{hi[0]-lo[0]:.0f} &times; {hi[1]-lo[1]:.0f} &times; {hi[2]-lo[2]:.0f} mm</b>, one piece, fits the P2S bed.</p>\n'
             f'    <p class="note"><b>{VERSION}:</b> {CHANGE}</p>\n'
             '    <p class="note"><b>Putting it on:</b> hold the chute about 5 mm up and 12 mm to the left, slide it right so the knobs run '
             'along the slots, then let it drop about 5 mm into the hook pockets.</p>')
    notes = (f'    <div class="q est"><b>1 Foot height.</b> Set to <b>{fh:g}</b>. With calipers, measure from the desk to the printer\'s underside right next to a foot, with the printer standing on it. It sets where the opening is (desk to opening = foot height + 154.25), and hung on the knobs the base now floats about 1.5 mm above the desk.</div>\n'
             f'    <div class="q est"><b>2 Foot diameter.</b> Set to <b>{fd:g}</b>. Measure across the back-left foot.</div>\n'
             f'    <div class="q est"><b>3 Foot position.</b> Set to <b>{fx:g}</b> in from both the back and the left side, to the foot\'s centre.</div>\n'
             f'    <div class="q est"><b>4 Corner curve.</b> Set to <b>{cc:g}</b> from the left side. The walls end where the back-left corner starts to curve.</div>\n'
             '    <div class="q">Source: <code>cad/chute.scad</code> wraps the v13 mesh as printed (the script that made it wasn\'t kept), so the numbers above document it but don\'t move it yet. Next design change: rebuild it parametrically.</div>')
    printing = ('    <ul class="note">\n'
                '      <li><code>stl/chute.stl</code>, Bambu P2S, 0.4 mm nozzle.</li>\n'
                '      <li><b>PETG</b> for the real one: hot air comes out of the purge opening and has softened PLA chutes. PLA is fine for a test fit.</li>\n'
                '      <li>Stand it as it sits on the desk: base, foot ring and web flat on the plate. Support under the slide if your bridges sag.</li>\n'
                '      <li>0.2 mm layers, 3 walls, 15&ndash;20% infill.</li>\n'
                '    </ul>')
    return dict(title=f'Chute {VERSION} preview', search='3D preview of the P2S poop chute body: slide, hood, hook plates and foot half-ring, with measurements, estimates and print settings.',
                parts_meta=('chute', f'Chute {VERSION}', '#8a8f96'), dims=dims, labels=labels, about=about, notes=notes,
                printing=printing, views=views)


if __name__ == '__main__':
    archive_previous('chute', VERSION)
    build('chute', VERSION, 'P2S poop chute: chute ' + VERSION, page)
