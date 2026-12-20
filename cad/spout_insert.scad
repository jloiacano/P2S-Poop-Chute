// ============================================================
//  P2S poop chute: SPOUT INSERT  (v13)
//  Plugs into the P2S rear purge opening and carries the chute. v12's fit (top tab with the
//  flexing tongue and 5 mm catch, 1.8 mm bottom lip on the flat, 2.5 mm flange on the back wall,
//  corners left clear of the opening's rounded corners) plus 40 mm side tabs that flare out
//  0.8 mm to grip, and two hanging knobs (6 mm, 9 mm caps) two-thirds of the way up the face.
//
//  Placed as printed: on its side, left flange edge down.
//
//  v13 was modelled in a mesh script that wasn't kept, so this file wraps the mesh exactly as
//  it was printed (cad/mesh/spout_insert_v13.stl). The numbers below are what that mesh was
//  built from; they drive the preview's dimension table. Editing them does not move the
//  geometry until the part is rebuilt parametrically here.
// ============================================================

// ---------- Opening (measured by J) ----------
opening_w       = 48.72;   // measured
opening_h       = 94.05;   // measured (re-measured; first reading 94.55)
top_wall_depth  = 36.0;    // measured: mouth to the catch edge
mouth_flat      = 2.0;     // measured (approx.)

// ---------- Insert (chosen) ----------
side_clear      = 0.5;     // chosen: per side
flange_lap      = 2.5;     // chosen: flange overlap onto the back wall
side_tab_h      = 40.0;    // chosen
side_tab_t      = 1.6;     // chosen
side_tab_flare  = 0.8;     // chosen: outward flare over the tab depth (about 0.3 mm grip each side)
tab_depth       = 8.0;     // chosen
top_bot_tab_w   = 28.0;    // chosen: clears the rounded corners by about 10 mm
catch_h         = 5.0;     // chosen
knob_d          = 6.0;     // chosen
knob_cap_d      = 9.0;     // chosen
fit_adjust      = 0.0;     // + looser, - tighter. Not applied yet: the v13 mesh is fixed.

import("mesh/spout_insert_v13.stl", convexity = 10);
