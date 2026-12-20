// ============================================================
//  P2S poop chute: CHUTE  (v13)
//  One piece: slide, side walls, hood around the spout insert, two hook plates that hang on the
//  insert's knobs, and a 4 mm half-ring that wraps the left side of the back-left foot.
//
//  Frame (mm): x = along the printer's back from its LEFT side, y = 0 at the back wall
//  (negative = under the printer), z = 0 on the desk.
//
//  v13 was modelled in a mesh script that wasn't kept, so this file wraps the mesh exactly as
//  it was printed (cad/mesh/chute_v13.stl). The numbers below are what that mesh was built
//  from; they drive the preview's dimension table. Editing them does not move the geometry
//  until the part is rebuilt parametrically here.
// ============================================================

// ---------- Printer (measured by J) ----------
opening_w          = 48.72;   // measured: rear purge opening, inside width
opening_h          = 94.05;   // measured (re-measured; first reading 94.55)
opening_x          = 106.6;   // measured: printer's left side to the opening's left wall
opening_above_body = 154.25;  // measured: printer underside to the opening's bottom edge
top_wall_depth     = 36.0;    // measured: flat top wall, mouth to the catch edge
mouth_flat         = 2.0;     // measured (approx.): flat floor before the internal ramp

// ---------- Printer (still estimated) ----------
foot_h             = 12.0;    // EST 1: desk to printer underside, feet compressed
foot_d             = 30.0;    // EST 2: back-left foot diameter
foot_inset         = 25.0;    // EST 3: foot centre, in from the back and from the left side
corner_curve       = 20.0;    // EST 4: where the back-left corner starts to curve, from the left side

// ---------- Chute (chosen) ----------
foot_ring_h        = 4.0;     // chosen: half-ring height
fit_adjust         = 0.0;     // + looser, - tighter. Not applied yet: the v13 mesh is fixed.

opening_z = foot_h + opening_above_body;   // worked out: desk to the opening's bottom edge
echo(str("ECHO opening_z=", opening_z));

import("mesh/chute_v13.stl", convexity = 10);
