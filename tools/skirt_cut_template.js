// tools/skirt_cut_template.js: writes skirt_cut_template.pdf, the ACTUAL-SIZE
// cutting template for the whole skirt sheet, tiled over US Letter pages that
// are printed at 100 % and taped together.
//
//   node tools/skirt_cut_template.js [--config skirt_cfd/template_config.json] [--out file.pdf]
//
// Page 1 is the assembly map, page 2 the cutting and taping notes, then one
// page per tile.  Every page carries a 100 mm bar each way, so the print scale
// can be checked along both axes.  Each tile overlaps its neighbours by
// OVERLAP; the lower and right-hand tiles are trimmed on the magenta TRIM line
// and laid on top, lined up on the magenta crosshairs.
//
// What is drawn (deck frame +x right, +y front, but SEEN FROM BELOW: the
// printed side is the bag's floor face, as you see it with the deck upside
// down, so the craft's right is on the page's left):
//   the sheet's cut outline, the ridge line 13 mm in from it (the strip outside
//   goes up the lip wall under the tape), the deck edge (deck_edge_2d), the
//   centre and axes, the pad (and, for the tied centre, its four screw
//   points), each hole (solid = cut, dashed = later sizes) with its tape
//   patch, and a text block.
//
// Without --config it draws the old blower skirt (superseded): 2 x Ø24 at
// (±100, 0), later Ø26/Ø28, a 480 x 470 sheet, the pad from WEAR_PAD_D.  A
// config replaces any of that (skirt_cfd/template_config.example.json shows
// every key).  Keys starting with "_" are comments.  The two builds' templates:
//   node tools/skirt_cut_template.js --config skirt_cfd/template_tied_blower.json
//        (race build, the TIED CENTRE: 6 x Ø28 at r 95 round skirt_pad, which
//        screws into the deck's four pillars; no patches, cut = deck edge + 75)
//   node tools/skirt_cut_template.js --config rs550/skirt_template_rs550.json --out rs550/skirt_cut_template.pdf
//        (RS-550 backup: 6 x Ø25 round the taped wear pad, patches)
// skirt_cfd/template_p50_blower.json is the superseded untied skirt (19 x Ø32,
// no pad), kept for the record.
// pad_d 0 = no pad; pad_fix "tape" (the wear_pad, taped on) or "screws" (the
// tied centre: skirt_pad on 4 x M4 into the bdeck pillars; the screw points
// are skp_nodes() and the holes must be the .scad's SK_HOLE_* ring); patch 0
// = no tape patches; sheet.outline "deck_offset" with sheet.offset cuts along
// deck_edge_2d() grown by that much (x and y then follow from it); port
// "blower" or null draws the blower port.
//
// No library: the PDF is written by hand (vector lines, the two built-in
// Helvetica fonts), like tools/skirt_template.js.

"use strict";
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

const ROOT = path.join(__dirname, "..");

// ------- command line
const ARGS = process.argv.slice(2);
function argValue(name) {
  const i = ARGS.indexOf(name);
  if (i < 0) return null;
  const v = ARGS[i + 1];
  if (!v || v.startsWith("--")) throw new Error(`${name} needs a value`);
  return v;
}
for (let i = 0; i < ARGS.length; i += 2)
  if (!["--config", "--out"].includes(ARGS[i])) throw new Error(`unknown argument ${ARGS[i]} (use --config <json> and/or --out <pdf>)`);
const CONFIG_ARG = argValue("--config");
const OUT = path.resolve(argValue("--out") || path.join(ROOT, "skirt_cut_template.pdf"));

// ------- knobs read from the .scad, so the template can't drift from the printed deck
const scad = fs.readFileSync(path.join(ROOT, "hovercraft_parts.scad"), "utf8");
function knob(name) {
  const m = scad.match(new RegExp(`^${name}\\s*=\\s*([\\d.]+)\\s*;`, "m"));
  if (!m) throw new Error(`${name} not found in hovercraft_parts.scad`);
  return Number(m[1]);
}
function flag(name) {
  const m = scad.match(new RegExp(`^${name}\\s*=\\s*(true|false)\\s*;`, "m"));
  if (!m) throw new Error(`${name} not found in hovercraft_parts.scad`);
  return m[1] === "true";
}
const DECK_X = knob("DECK_X"), DECK_Y = knob("DECK_Y");
const LIP_CROWN = flag("DECK_LIP") ? knob("LIP_CROWN") : 0;   // deck_edge_2d() bows the sides only with the lip
const LIP_H = knob("LIP_H"), LIP_RIDGE = knob("LIP_RIDGE");
const DECK_BAND_SKIN = knob("DECK_BAND_SKIN");
const SCAD_PAD_D = knob("WEAR_PAD_D");
function flagOr(name, dflt) {   // a flag that an older .scad may not have
  const m = scad.match(new RegExp(`^${name}\\s*=\\s*(true|false)\\s*;`, "m"));
  return m ? m[1] === "true" : dflt;
}

// ------- knobs (mm)
const DECK_EDGE_R    = 10;    // deck_edge_2d()'s corner fillet, offset(r = 10) offset(delta = -10), written into the module
const RIDGE_EXTRA    = 2.2;   // film used getting round the ridge, over the straight climb (skirt_layout.py's WRAP)
const WRAP           = LIP_H + DECK_BAND_SKIN + RIDGE_EXTRA;  // ridge line to the cut edge: the edge reaches the deck's top face
const SLACK_MIN      = 47;    // film between the ridge and the floor's edge, everywhere: a half-circle wall of 47 is a
                              // 30 mm deep bag, the bottom of the workshop's "pillow about 3 to 4 cm deep"
const HOLE_PAD_CLR   = 10;    // largest hole's edge to the pad's edge (skirt_template.js asserts the same)
const PAD_EDGE_CLR   = 2;     // tape patch to the pad's taped edge: the two tapes must not lap
const EDGE_MARGIN    = 20;    // largest hole's edge to the deck-edge line: the floor curves up into the wall there
const PATCH_EDGE_CLR = 5;     // tape patch inside the deck-edge line
const PATCH_RIM      = 3;     // tape left round the largest hole size
const HOLE_GAP       = 10;    // between two holes' largest sizes
const BOX            = 400;   // rule 3a, checked while floating
const CORNER_STEP    = 5;     // the automatic corner radius is rounded down to this
const TICK           = 5;     // seam clearance kept round each hole when the tiles are placed
const CAND_SEP       = 6;     // tile grid positions tried are at least this far apart
const MAX_TRIES      = 40;    // grid positions tried before giving up
const AXIS_CLR       = 8;     // seam strips are kept this far off the centre lines when the hole clearance allows it
const PAGE_W = 215.9, PAGE_H = 279.4;   // US Letter
const MARGIN         = 6.35;  // the widest common printer margin (1/4 in): nothing is drawn inside it
const OVERLAP        = 12.7;  // tiles overlap by this (1/2 in): room for crosshairs, labels and tape
const SURROUND       = 4;     // the tiles cover the sheet plus this all round
const GRID           = 0.5;   // keep-out grid cell, for placing labels, crosshairs and scale bars
const LEAD           = 1.4;   // line spacing, as a multiple of the font size
const PW = PAGE_W - 2 * MARGIN, PH = PAGE_H - 2 * MARGIN;   // printable area
const MM_PER_PT = 25.4 / 72;

// The worst bulge past the ridge per mm of free film: skirt_layout.py's PUFF_MAX arc.
let PUFF_K = 0;
for (let p = Math.PI / 2; p < Math.PI / 2 + 4.7; p += 0.001) PUFF_K = Math.max(PUFF_K, (1 - Math.sin(p)) / (p - Math.sin(p)));

function assert(ok, msg) { if (!ok) throw new Error("ASSERT: " + msg); }

// ------- config
const DEFAULTS = {
  name: "Old blower skirt (superseded): 2 x Ø24",
  sheet: { x: 480, y: 470, corner_r: "auto", outline: "rrect", offset: null },
  holes: [
    { x: 100, y: 0, d: 24, later: [26, 28] },
    { x: -100, y: 0, d: 24, later: [26, 28] },
  ],
  patch: 45,
  pad_d: null,
  pad_fix: "tape",
  port: "blower",
  material: {
    film: "LDPE contractor-bag film",
    gauge: "3 mil (~76 µm)",
    tape: "clear packing tape",
    lip_tape: "30 mm strips (60 mm tape slit in half, or the 1.88 in Tyvek tape cut to 30 mm)",
  },
  notes: [],
};
function stripComments(o) {
  if (Array.isArray(o)) return o.map(stripComments);
  if (o && typeof o === "object") {
    const r = {};
    for (const k of Object.keys(o)) if (!k.startsWith("_")) r[k] = stripComments(o[k]);
    return r;
  }
  return o;
}
let CFG_SRC = "built-in defaults (as built)";
let cfg = JSON.parse(JSON.stringify(DEFAULTS));
if (CONFIG_ARG) {
  let p = path.resolve(process.cwd(), CONFIG_ARG);
  if (!fs.existsSync(p)) p = path.resolve(ROOT, CONFIG_ARG);
  assert(fs.existsSync(p), `config ${CONFIG_ARG} not found`);
  const raw = stripComments(JSON.parse(fs.readFileSync(p, "utf8").replace(/^﻿/, "")));
  for (const k of Object.keys(raw)) assert(k in DEFAULTS, `config: unknown key "${k}"`);
  cfg = { ...cfg, ...raw,
    sheet: { ...cfg.sheet, ...(raw.sheet || {}) },
    material: { ...cfg.material, ...(raw.material || {}) } };
  // A config outside the repo prints by its file name only: a long ../../ path would not fit the text lines.
  const rel = path.relative(ROOT, p).replace(/\\/g, "/");
  CFG_SRC = rel.startsWith("..") || path.isAbsolute(rel) ? `${path.basename(p)} (outside the repo)` : rel;
}
const num = (v, what) => { assert(typeof v === "number" && isFinite(v), `config: ${what} must be a number`); return v; };
let SHEET_X = num(cfg.sheet.x, "sheet.x"), SHEET_Y = num(cfg.sheet.y, "sheet.y");
const OFFSET_CUT = cfg.sheet.outline === "deck_offset";
assert(OFFSET_CUT || cfg.sheet.outline === "rrect", `config: sheet.outline must be "rrect" or "deck_offset"`);
const CUT_OFFSET = OFFSET_CUT ? num(cfg.sheet.offset, "sheet.offset") : null;
const PATCH = num(cfg.patch, "patch");
assert(PATCH >= 0, "config: patch must be >= 0 (0 = no patches)");
const HAS_PATCH = PATCH > 0;
const PAD_D = cfg.pad_d == null ? SCAD_PAD_D : num(cfg.pad_d, "pad_d");
assert(PAD_D >= 0, "config: pad_d must be >= 0 (0 = no wear pad)");
const HAS_PAD = PAD_D > 0;
const PAD_SRC = cfg.pad_d == null ? "WEAR_PAD_D in hovercraft_parts.scad" : "the config";
const PAD_R = PAD_D / 2;
assert(cfg.port === "blower" || cfg.port == null, `config: port must be "blower" or null`);
const LIP_TAPE = String(cfg.material.lip_tape);
assert(Array.isArray(cfg.holes) && cfg.holes.length > 0, "config: holes must be a non-empty list");
const HOLES = cfg.holes.map((h, i) => {
  const later = (h.later || []).map((d, j) => num(d, `holes[${i}].later[${j}]`));
  const d = num(h.d, `holes[${i}].d`);
  assert(d > 0, `holes[${i}]: d must be > 0`);
  later.forEach((l, j) => assert(l > (j ? later[j - 1] : d), `holes[${i}]: later sizes must grow from d`));
  return { x: num(h.x, `holes[${i}].x`), y: num(h.y, `holes[${i}].y`), d, later, outer: Math.max(d, ...later) / 2, id: `H${i + 1}` };
});

// The tied centre (pad_fix "screws"): skirt_pad goes on the outside of the film and four screws go
// through its bosses and the film into the pillars under the bdeck quarters.  The screw points
// (skp_nodes()) and the air holes (SK_HOLE_*) are read from the .scad, so the template, the pad
// and skirt_gauge can't drift apart.
assert(cfg.pad_fix === "tape" || cfg.pad_fix === "screws", `config: pad_fix must be "tape" or "screws"`);
const TIED = cfg.pad_fix === "screws";
const SCREWS = [];
let SCREW_L = null, GLIDE = false, GLIDE_D = null, SKP_DROP = null;
if (TIED) {
  assert(HAS_PAD && cfg.pad_d == null, `config: pad_fix "screws" is skirt_pad, WEAR_PAD_D across: leave pad_d null`);
  assert(flag("SKP_DECK"), "pad_fix \"screws\" needs the deck's skirt pillars (SKP_DECK = true in hovercraft_parts.scad)");
  const cell = knob("DECK_CELL");
  for (const sx of [1, -1]) for (const sy of [1, -1]) SCREWS.push({ x: sx * cell / 2, y: sy * cell * Math.sqrt(3) / 2 });
  SCREW_L = knob("SKP_SCREW_L"); SKP_DROP = knob("SKP_DROP");
  GLIDE = flagOr("SKPAD_GLIDE", false);
  if (GLIDE) GLIDE_D = knob("GLIDE_D");
  const n = knob("SK_HOLE_N"), d = knob("SK_HOLE_D"), r = knob("SK_HOLE_R");
  assert(HOLES.length === n, `pad_fix "screws": the config has ${HOLES.length} holes, the .scad's ring (SK_HOLE_N) has ${n}`);
  for (let k = 0; k < n; k++) {
    const a = 2 * Math.PI * k / n, x = r * Math.cos(a), y = r * Math.sin(a);
    assert(HOLES.some(h => Math.hypot(h.x - x, h.y - y) < 0.1 && h.d === d),
      `pad_fix "screws": no Ø${d} hole at (${x.toFixed(2)}, ${y.toFixed(2)}): the holes must be the .scad's ring (SK_HOLE_D ${d} at SK_HOLE_R ${r}, the first on +x), which is what skirt_gauge traces`);
  }
  for (const s of SCREWS) assert(Math.hypot(s.x, s.y) < PAD_R - 10, "a screw point is not well inside the pad");
}
const SCREW_AT = TIED ? `(±${SCREWS[0].x}, ±${Math.round(SCREWS[0].y * 100) / 100})` : "";
const CORNER_NO = TIED ? 11 : 9;   // the corner step's number on the notes page (the tied centre adds two steps before it)

// ------- geometry (deck frame, from above)
// deck_edge_2d(): four parabolic sides intersected, corners filleted R10.
function sharpDeck(W, H, c, n) {
  let cx = W / 2, cy = H / 2;
  for (let i = 0; i < 200; i++) { cy = H / 2 - c * (2 * cx / W) ** 2; cx = W / 2 - c * (2 * cy / H) ** 2; }
  const right = t => [W / 2 - c * (2 * t / H) ** 2, t];
  const top = t => [t, H / 2 - c * (2 * t / W) ** 2];
  const pts = [];
  for (let i = 0; i < n; i++) pts.push(right(-cy + 2 * cy * i / n));
  for (let i = 0; i < n; i++) pts.push(top(cx - 2 * cx * i / n));
  for (let i = 0; i < n; i++) { const [x, y] = right(cy - 2 * cy * i / n); pts.push([-x, y]); }
  for (let i = 0; i < n; i++) { const [x, y] = top(-cx + 2 * cx * i / n); pts.push([x, -y]); }
  return pts;
}
function dedupe(pts, tol = 0.01) {
  const out = [];
  for (const p of pts) if (!out.length || Math.hypot(p[0] - out[out.length - 1][0], p[1] - out[out.length - 1][1]) > tol) out.push(p);
  while (out.length > 2 && Math.hypot(out[0][0] - out[out.length - 1][0], out[0][1] - out[out.length - 1][1]) <= tol) out.pop();
  return out;
}
// Convex polygon (CCW) shrunk by r: the edges' half-planes moved in, intersected.
function insetConvex(poly, r) {
  let q = poly;
  for (let i = 0; i < poly.length; i++) {
    const a = poly[i], b = poly[(i + 1) % poly.length];
    const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (len < 1e-9) continue;
    const n = [-(b[1] - a[1]) / len, (b[0] - a[0]) / len];
    const g = p => (p[0] - a[0]) * n[0] + (p[1] - a[1]) * n[1] - r;
    const out = [];
    for (let j = 0; j < q.length; j++) {
      const p0 = q[j], p1 = q[(j + 1) % q.length], g0 = g(p0), g1 = g(p1);
      if (g0 >= 0) out.push(p0);
      if ((g0 >= 0) !== (g1 >= 0)) { const t = g0 / (g0 - g1); out.push([p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1])]); }
    }
    q = out;
  }
  return dedupe(q);
}
// Convex polygon (CCW) grown by r with round corners (Minkowski sum with a disc).
function outsetConvex(poly, r, stepDeg = 1) {
  const out = [], N = poly.length;
  const normal = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]); return [(b[1] - a[1]) / l, -(b[0] - a[0]) / l]; };
  for (let i = 0; i < N; i++) {
    const v = poly[i], n0 = normal(poly[(i - 1 + N) % N], v), n1 = normal(v, poly[(i + 1) % N]);
    const a0 = Math.atan2(n0[1], n0[0]);
    let da = Math.atan2(n1[1], n1[0]) - a0;
    while (da < 0) da += 2 * Math.PI;
    while (da >= 2 * Math.PI) da -= 2 * Math.PI;
    const steps = Math.max(1, Math.ceil(da / (stepDeg * Math.PI / 180)));
    for (let k = 0; k <= steps; k++) { const a = a0 + da * k / steps; out.push([v[0] + r * Math.cos(a), v[1] + r * Math.sin(a)]); }
  }
  return dedupe(out, 0.05);
}
function rrect(W, H, R, stepDeg = 1) {
  const pts = [], corners = [[W / 2 - R, H / 2 - R, 0], [-W / 2 + R, H / 2 - R, 90], [-W / 2 + R, -H / 2 + R, 180], [W / 2 - R, -H / 2 + R, 270]];
  for (const [cx, cy, a0] of corners) {
    if (R <= 0) { pts.push([cx, cy]); continue; }
    for (let a = 0; a <= 90 + 1e-9; a += stepDeg) pts.push([cx + R * Math.cos((a0 + a) * Math.PI / 180), cy + R * Math.sin((a0 + a) * Math.PI / 180)]);
  }
  return dedupe(pts);
}
function segDist(p, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1], l2 = dx * dx + dy * dy;
  const t = l2 ? Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2)) : 0;
  return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy);
}
function polyDist(p, poly) {
  let d = Infinity;
  for (let i = 0; i < poly.length; i++) d = Math.min(d, segDist(p, poly[i], poly[(i + 1) % poly.length]));
  return d;
}
function inside(p, poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if ((yi > p[1]) !== (yj > p[1]) && p[0] < (xj - xi) * (p[1] - yi) / (yj - yi) + xi) c = !c;
  }
  return c;
}
function densify(poly, step = 1) {   // points every <= step mm round a closed polygon
  const out = [];
  for (let i = 0; i < poly.length; i++) {
    const a = poly[i], b = poly[(i + 1) % poly.length], k = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / step));
    for (let j = 0; j < k; j++) out.push([a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k]);
  }
  return out;
}
const minPolyDist = (A, B) => Math.min(...densify(A).map(p => polyDist(p, B)));
const bbox = poly => [Math.min(...poly.map(p => p[0])), Math.min(...poly.map(p => p[1])), Math.max(...poly.map(p => p[0])), Math.max(...poly.map(p => p[1]))];

const SHARP = sharpDeck(DECK_X, DECK_Y, LIP_CROWN, 300);
const CORE = insetConvex(SHARP, DECK_EDGE_R);
const EDGE = outsetConvex(CORE, DECK_EDGE_R);                 // deck_edge_2d(): the lip wall's outer face
const RIDGE = outsetConvex(CORE, DECK_EDGE_R + LIP_RIDGE);    // the ridge's outer face, the outermost printed line
const [, , RIDGE_HX, RIDGE_HY] = bbox(RIDGE);                  // half sizes: the middles of the bowed sides

// Cross-check against the OpenSCAD export in the research spec, when it is there.
let SPEC_CHECK = "skirt_cfd/research/geometry_spec.json not found: outline not cross-checked";
const SPEC = path.join(ROOT, "skirt_cfd", "research", "geometry_spec.json");
if (fs.existsSync(SPEC)) {
  const spec = JSON.parse(fs.readFileSync(SPEC, "utf8"));
  const e = Math.max(...spec.deck.edge_polyline.points.map(p => polyDist(p, EDGE)));
  const r = Math.max(...spec.deck.ridge_outline_polyline.points.map(p => polyDist(p, RIDGE)));
  assert(e < 0.3 && r < 0.3, `deck edge differs from geometry_spec.json's OpenSCAD export by ${e.toFixed(2)} / ridge ${r.toFixed(2)} mm`);
  SPEC_CHECK = `edge within ${e.toFixed(2)} mm, ridge within ${r.toFixed(2)} mm of geometry_spec.json's OpenSCAD export`;
}

// Sheet corners.  The film beyond the ridge at the middle of each side is the
// budget: WRAP up the wall, the rest the bag's wall.  A square corner puts far
// more film than that beyond the ridge's corner, and none of the extra reaches
// the bag: it only thickens the corner pleat under the tape.  "auto" is the
// largest radius that still leaves every point of the edge at least the
// mid-side budget beyond the ridge, rounded down to CORNER_STEP.
// "deck_offset": the cut is deck_edge_2d() grown by CUT_OFFSET, so every point of it is the same
// distance past the ridge (SKIRT_SPEC.md's trimmed sheet).  Its corners are arcs of R (10 + offset)
// and the middles of its bowed sides set the sheet's x and y.
let OFFSET_SHEET = null;
if (OFFSET_CUT) {
  OFFSET_SHEET = outsetConvex(CORE, DECK_EDGE_R + CUT_OFFSET);
  const [, , hx, hy] = bbox(OFFSET_SHEET);
  for (const [k, v, g] of [["x", cfg.sheet.x, 2 * hx], ["y", cfg.sheet.y, 2 * hy]])
    assert(v == null || Math.abs(v - g) < 0.5, `sheet.${k} ${v} does not match the deck edge + ${CUT_OFFSET} (${g.toFixed(1)})`);
  SHEET_X = Math.round(2 * hx * 10) / 10; SHEET_Y = Math.round(2 * hy * 10) / 10;
}
const BUDGET = Math.min(SHEET_X / 2 - RIDGE_HX, SHEET_Y / 2 - RIDGE_HY);
assert(BUDGET > WRAP, `the ${SHEET_X} x ${SHEET_Y} sheet does not reach past the ridge (budget ${BUDGET.toFixed(1)} mm)`);
const sheetMinDist = R => minPolyDist(rrect(SHEET_X, SHEET_Y, R), RIDGE);
let lo = 0, hi = Math.min(SHEET_X, SHEET_Y) / 2;
for (let i = 0; i < 16; i++) { const m = (lo + hi) / 2; if (sheetMinDist(m) >= BUDGET - 0.05) lo = m; else hi = m; }
const R_MAX = lo;
let CORNER_R;
if (OFFSET_CUT) CORNER_R = DECK_EDGE_R + CUT_OFFSET;
else {
  if (cfg.sheet.corner_r === "auto") CORNER_R = Math.floor(R_MAX / CORNER_STEP) * CORNER_STEP;
  else CORNER_R = num(cfg.sheet.corner_r, "sheet.corner_r");
  assert(CORNER_R >= 0 && CORNER_R <= R_MAX + 0.01,
    `corner radius ${CORNER_R} is over ${R_MAX.toFixed(1)}: the corners would get less film than the sides and pull tight`);
}
const SHEET = OFFSET_CUT ? OFFSET_SHEET : rrect(SHEET_X, SHEET_Y, CORNER_R);
// The hand-cut stand-in for the offset cut: the same rectangle with round corners, the whole-mm
// radius (up to R_MAX) that keeps it closest to the cut line.
let HAND_R = null, HAND_DEV = null;
if (OFFSET_CUT) for (let R = 60; R <= Math.floor(R_MAX); R++) {
  const dev = Math.max(...densify(rrect(SHEET_X, SHEET_Y, R), 2).map(p => polyDist(p, SHEET)));
  if (HAND_DEV == null || dev < HAND_DEV) { HAND_R = R; HAND_DEV = dev; }
}
// Cross-check the offset cut against the outline the skirt study exported (spec frame: x forward, y left).
let OUTLINE_CHECK = null;
if (OFFSET_CUT) {
  const fj = path.join(ROOT, "skirt_cfd", "final_skirt.json");
  if (fs.existsSync(fj)) {
    const pts = (JSON.parse(fs.readFileSync(fj, "utf8")).sheet || {}).cut_outline_mm;
    if (Array.isArray(pts) && pts.length) {
      const e = Math.max(...pts.map(([xs, ys]) => polyDist([-ys, xs], SHEET)));
      OUTLINE_CHECK = `cut outline within ${e.toFixed(2)} mm of final_skirt.json's ${pts.length} points`;
      assert(e < 0.5, `the deck edge + ${CUT_OFFSET} cut differs from final_skirt.json's outline by ${e.toFixed(2)} mm`);
    }
  }
}
const SQUARE_DIAG = minPolyDist([[SHEET_X / 2, SHEET_Y / 2]], RIDGE);        // film beyond the ridge on the diagonal, square cut
const CORNER_DIAG = polyDist([SHEET_X / 2 - CORNER_R * (1 - Math.SQRT1_2), SHEET_Y / 2 - CORNER_R * (1 - Math.SQRT1_2)], RIDGE);
const SHEET_MIN = minPolyDist(SHEET, RIDGE);
const SLACK_LO = SHEET_MIN - WRAP;

// ------- validation
for (const p of RIDGE) assert(inside(p, SHEET), "the ridge is not inside the sheet");
assert(SLACK_LO >= SLACK_MIN, `the sheet covers the wrap with only ${SLACK_LO.toFixed(1)} mm of bag wall left somewhere (want >= ${SLACK_MIN})`);
// Rule 3a: every point of the ridge bulges out by at most PUFF_K x its local free film.
let fx = 0, fy = 0;
for (let i = 0; i < RIDGE.length; i += 2) {
  const p = RIDGE[i], q = RIDGE[(i + 1) % RIDGE.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
  const n = [(q[1] - p[1]) / l, -(q[0] - p[0]) / l], s = polyDist(p, SHEET) - WRAP;
  fx = Math.max(fx, Math.abs(p[0] + n[0] * PUFF_K * s)); fy = Math.max(fy, Math.abs(p[1] + n[1] * PUFF_K * s));
}
const FLOAT_X = 2 * fx, FLOAT_Y = 2 * fy;
assert(FLOAT_X <= BOX && FLOAT_Y <= BOX, `rule 3a: the film can bulge to ${FLOAT_X.toFixed(0)} x ${FLOAT_Y.toFixed(0)} mm floating (box ${BOX})`);
if (HAS_PATCH) assert(PATCH >= 2 * Math.max(...HOLES.map(h => h.outer)) + 2 * PATCH_RIM, `the ${PATCH} mm tape patch leaves under ${PATCH_RIM} mm round the largest hole`);
const sqNear = (h, cx, cy) => Math.hypot(Math.max(Math.abs(cx - h.x) - PATCH / 2, 0), Math.max(Math.abs(cy - h.y) - PATCH / 2, 0));
for (const h of HOLES) {
  const at = `${h.id} at (${h.x}, ${h.y})`;
  if (HAS_PAD) assert(Math.hypot(h.x, h.y) - h.outer >= PAD_R + HOLE_PAD_CLR, `${at}: its largest size comes within ${HOLE_PAD_CLR} mm of the wear pad`);
  if (HAS_PAD && HAS_PATCH) assert(sqNear(h, 0, 0) >= PAD_R + PAD_EDGE_CLR, `${at}: its tape patch reaches the wear pad`);
  assert(inside([h.x, h.y], EDGE) && polyDist([h.x, h.y], EDGE) >= h.outer + EDGE_MARGIN, `${at}: its largest size is not ${EDGE_MARGIN} mm inside the deck-edge line`);
  if (HAS_PATCH) for (const sx of [-1, 1]) for (const sy of [-1, 1]) {
    const c = [h.x + sx * PATCH / 2, h.y + sy * PATCH / 2];
    assert(inside(c, EDGE) && polyDist(c, EDGE) >= PATCH_EDGE_CLR, `${at}: its tape patch is not ${PATCH_EDGE_CLR} mm inside the deck-edge line`);
  }
}
for (let i = 0; i < HOLES.length; i++) for (let j = i + 1; j < HOLES.length; j++) {
  const a = HOLES[i], b = HOLES[j];
  assert(Math.hypot(a.x - b.x, a.y - b.y) >= a.outer + b.outer + HOLE_GAP, `${a.id} and ${b.id} are closer than ${HOLE_GAP} mm`);
}

// ------- the view: seen from below (floor face up, front at the top), so u = -x, v = y
const V = ([x, y]) => [-x, y];
const RIDGE_ON_FILM = OFFSET_CUT ? outsetConvex(CORE, DECK_EDGE_R + CUT_OFFSET - WRAP)
                                 : rrect(SHEET_X - 2 * WRAP, SHEET_Y - 2 * WRAP, Math.max(CORNER_R - WRAP, 0));
const vSheet = SHEET.map(V), vEdge = EDGE.map(V), vRidgeLine = RIDGE_ON_FILM.map(V);
const vHoles = HOLES.map(h => ({ ...h, u: -h.x, v: h.y }));
const vScrews = SCREWS.map(s => ({ u: -s.x, v: s.y }));
const PORT = cfg.port === "blower" ? { u0: -58.5, u1: 2.5, v0: -14.5, v1: 14.5 } : null;   // blower port x -2.5..58.5, y ±14.5 (geometry_spec), seen from below

// ------- tiles
const EXT = [-SHEET_X / 2 - SURROUND, -SHEET_Y / 2 - SURROUND, SHEET_X / 2 + SURROUND, SHEET_Y / 2 + SURROUND];
function tiling(rot) {
  const w = rot ? PH : PW, h = rot ? PW : PH, su = w - OVERLAP, sv = h - OVERLAP;
  const nc = Math.max(1, Math.ceil((EXT[2] - EXT[0] - w) / su) + 1), nr = Math.max(1, Math.ceil((EXT[3] - EXT[1] - h) / sv) + 1);
  const W = w + (nc - 1) * su, H = h + (nr - 1) * sv;
  const score = (U0, V0) => {
    let hole = 10, patch = 10;
    const strips = [];
    for (let c = 1; c < nc; c++) strips.push([0, U0 + c * su]);
    for (let r = 1; r < nr; r++) strips.push([1, V0 + H - r * sv - OVERLAP]);
    for (const p of vHoles) for (const [ax, s] of strips) {
      const q = ax ? p.v : p.u, d = Math.max(0, s - q, q - (s + OVERLAP));
      hole = Math.min(hole, d - p.outer - TICK);
      patch = Math.min(patch, d - PATCH / 2);
    }
    // then keep the strips (and the crosshair labels in them) off the centre lines, up to AXIS_CLR
    let axis = AXIS_CLR;
    for (const [, s] of strips) axis = Math.min(axis, Math.max(0, s, -(s + OVERLAP)));
    return [Math.round(hole * 2) / 2, Math.round(patch * 2) / 2, Math.round(axis * 2) / 2];
  };
  // Every grid position that covers the sheet, best first; positions within CAND_SEP of a better one are dropped.
  const all = [];
  const uC = -W / 2, vC = -H / 2;
  for (let U0 = EXT[2] - W; U0 <= EXT[0] + 1e-9; U0 += 1) for (let V0 = EXT[3] - H; V0 <= EXT[1] + 1e-9; V0 += 1)
    all.push({ U0, V0, s: [...score(U0, V0), -(Math.abs(U0 - uC) + Math.abs(V0 - vC))] });
  all.sort((a, b) => cmpScore(b.s, a.s));
  const cands = [];
  for (const a of all) if (!cands.some(b => Math.abs(a.U0 - b.U0) < CAND_SEP && Math.abs(a.V0 - b.V0) < CAND_SEP)) cands.push(a);
  return { rot, w, h, su, sv, nc, nr, W, H, cands };
}
function cmpScore(a, b) { for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] - b[i]; return 0; }
// Fewest pages first, then the better seams.  The first candidate whose crosshairs and marks all fit is used.
const ORIENTS = [tiling(false), tiling(true)].sort((a, b) => a.nc * a.nr - b.nc * b.nr || cmpScore(b.cands[0].s, a.cands[0].s));
let T, TILES, NPAGES, VSEAMS, HSEAMS;
const tileAt = (r, c) => TILES.find(t => t.r === r && t.c === c);
function setTiling(o, cand) {
  T = { ...o, U0: cand.U0, V0: cand.V0, holeGap: cand.s[0], patchGap: cand.s[1], axisGap: cand.s[2] };
  TILES = [];
  for (let r = 0; r < T.nr; r++) for (let c = 0; c < T.nc; c++) {
    const u0 = T.U0 + c * T.su, v1 = T.V0 + T.H - r * T.sv;
    TILES.push({ r, c, name: `R${r + 1}C${c + 1}`, u0, u1: u0 + T.w, v0: v1 - T.h, v1, page: 3 + TILES.length });
  }
  NPAGES = 2 + TILES.length;
  // Seams: tile c+1 is trimmed at its left printing edge e and laid over c; the strip [e, e + OVERLAP] is shared.
  VSEAMS = []; HSEAMS = [];
  for (let c = 1; c < T.nc; c++) VSEAMS.push({ c, e: T.U0 + c * T.su });
  for (let r = 1; r < T.nr; r++) HSEAMS.push({ r, e: T.V0 + T.H - r * T.sv });   // tile r is trimmed at its top edge e, strip [e - OVERLAP, e]
  assert(T.U0 <= EXT[0] && T.U0 + T.W >= EXT[2] && T.V0 <= EXT[1] && T.V0 + T.H >= EXT[3], "the tiles do not cover the sheet");
}

// ------- text metrics (Helvetica / Helvetica-Bold advance widths from the Adobe AFMs)
const D10 = n => Array(10).fill(n);
const W_REG = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, ...D10(556), 278, 278, 584, 584, 584, 556, 1015,
  667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611,
  278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500,
  334, 260, 334, 584];
const W_BOLD = [278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278, ...D10(556), 333, 333, 584, 584, 584, 611, 975,
  722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611,
  333, 278, 333, 584, 556, 333, 556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611, 389, 556, 333, 611, 556, 778, 556, 556, 500,
  389, 280, 389, 584];
assert(W_REG.length === 95 && W_BOLD.length === 95, "font width tables");
const W_EXTRA = { 0xd8: [778, 778], 0xd7: [584, 584], 0xb1: [584, 584], 0xb0: [400, 400], 0xb5: [556, 611], 0xb7: [278, 278] };
function textW(s, pt, bold) {
  let w = 0;
  for (const ch of s) {
    const c = ch.charCodeAt(0);
    assert((c >= 32 && c <= 126) || W_EXTRA[c], `character "${ch}" is not in the PDF font's encoding`);
    w += c <= 126 ? (bold ? W_BOLD : W_REG)[c - 32] : W_EXTRA[c][bold ? 1 : 0];
  }
  return w / 1000 * pt * MM_PER_PT * 1.02;
}
function wrap(s, pt, bold, width) {
  const out = [];
  for (const para of s.split("\n")) {
    let line = "";
    // A word wider than the column (a path, a long config name) is broken into pieces that fit.
    const words = [];
    for (const word of para.split(" ")) {
      let rest = word;
      while (textW(rest, pt, bold) > width && rest.length > 1) {
        let n = rest.length - 1;
        while (n > 1 && textW(rest.slice(0, n), pt, bold) > width) n--;
        words.push(rest.slice(0, n)); rest = rest.slice(n);
      }
      words.push(rest);
    }
    for (const word of words) {
      const t = line ? line + " " + word : word;
      if (textW(t, pt, bold) <= width || !line) line = t; else { out.push(line); line = word; }
    }
    out.push(line);
  }
  return out;
}

// ------- PDF drawing primitives (user units = mm)
const f = n => { const r = Math.round(n * 1000) / 1000; return (Object.is(r, -0) ? 0 : r).toString(); };
function pdfStr(s) { return "(" + s.replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)") + ")"; }
const C = {
  ink: [0, 0, 0], cut: [0, 0, 0], ridge: [0.12, 0.37, 0.7], edge: [0, 0.52, 0.32], axis: [0.5, 0.5, 0.5],
  pad: [0.85, 0.48, 0], hole: [0.82, 0.08, 0.08], patch: [0.45, 0.45, 0.45], reg: [0.85, 0, 0.6], faint: [0.62, 0.62, 0.62],
};
const pen = (w, rgb, dash) => `${f(w)} w ${rgb.map(f).join(" ")} RG ${dash ? `[${dash.map(f).join(" ")}] 0 d` : "[] 0 d"}`;
const fill = rgb => `${rgb.map(f).join(" ")} rg`;
const line = (x0, y0, x1, y1) => `${f(x0)} ${f(y0)} m ${f(x1)} ${f(y1)} l S`;
const poly = (pts, closed = true) => pts.map((p, i) => `${f(p[0])} ${f(p[1])} ${i ? "l" : "m"}`).join(" ") + (closed ? " h S" : " S");
const rect = (x0, y0, x1, y1) => `${f(x0)} ${f(y0)} ${f(x1 - x0)} ${f(y1 - y0)} re S`;
function circle(cx, cy, r, op = "S") {
  const k = 0.5522847 * r;
  return [`${f(cx + r)} ${f(cy)} m`,
    `${f(cx + r)} ${f(cy + k)} ${f(cx + k)} ${f(cy + r)} ${f(cx)} ${f(cy + r)} c`,
    `${f(cx - k)} ${f(cy + r)} ${f(cx - r)} ${f(cy + k)} ${f(cx - r)} ${f(cy)} c`,
    `${f(cx - r)} ${f(cy - k)} ${f(cx - k)} ${f(cy - r)} ${f(cx)} ${f(cy - r)} c`,
    `${f(cx + k)} ${f(cy - r)} ${f(cx + r)} ${f(cy - k)} ${f(cx + r)} ${f(cy)} c`, op].join(" ");
}
// Text at (x, y) baseline; align l/c/r along the baseline; rot 0 or 90 (reads upward).
// Returns the ops and the box it covers (ascent 0.75 em, descent 0.22 em).
function text(x, y, pt, bold, s, o = {}) {
  const em = pt * MM_PER_PT, w = textW(s, pt, bold), a = o.align === "c" ? -w / 2 : o.align === "r" ? -w : 0;
  const rot = o.rot || 0;
  let ops, box;
  if (rot === 0) {
    ops = `BT /${bold ? "F2" : "F1"} ${f(em)} Tf 1 0 0 1 ${f(x + a)} ${f(y)} Tm ${pdfStr(s)} Tj ET`;
    box = [x + a, y - 0.22 * em, x + a + w, y + 0.75 * em];
  } else {
    ops = `BT /${bold ? "F2" : "F1"} ${f(em)} Tf 0 1 -1 0 ${f(x)} ${f(y + a)} Tm ${pdfStr(s)} Tj ET`;
    box = [x - 0.75 * em, y + a, x + 0.22 * em, y + a + w];
  }
  return { ops: `${fill(o.rgb || C.ink)} ${ops}`, box };
}

// ------- keep-out grid (view coordinates), for placing labels, crosshairs and bars
// Cells hold 0 (free), 1 (a light dashed line: a scale bar may cross it if nothing else fits) or 2 (anything else).
const G = {
  x0: EXT[0] - PH - 2, y0: EXT[1] - PH - 2,
  nx: Math.ceil((EXT[2] - EXT[0] + 2 * PH + 4) / GRID), ny: Math.ceil((EXT[3] - EXT[1] + 2 * PH + 4) / GRID),
};
G.a = new Uint8Array(G.nx * G.ny);
G.sat = [null, new Int32Array((G.nx + 1) * (G.ny + 1)), new Int32Array((G.nx + 1) * (G.ny + 1))];
G.dirty = true;
const gi = (x, n) => Math.max(0, Math.min(n - 1, Math.floor(x / GRID)));
function stampRect(x0, y0, x1, y1, val = 2) {
  for (let j = gi(y0 - G.y0, G.ny); j <= gi(y1 - G.y0, G.ny); j++) for (let i = gi(x0 - G.x0, G.nx); i <= gi(x1 - G.x0, G.nx); i++) {
    const k = j * G.nx + i;
    if (G.a[k] < val) G.a[k] = val;
  }
  G.dirty = true;
}
function buildSat() {   // summed-area tables of the cells >= 1 and >= 2, so a box test is four lookups
  const W1 = G.nx + 1;
  for (const lvl of [1, 2]) {
    const S = G.sat[lvl];
    for (let j = 0; j < G.ny; j++) {
      let row = 0;
      for (let i = 0; i < G.nx; i++) { row += G.a[j * G.nx + i] >= lvl ? 1 : 0; S[(j + 1) * W1 + i + 1] = S[j * W1 + i + 1] + row; }
    }
  }
  G.dirty = false;
}
function isFree(x0, y0, x1, y1, lvl = 1) {
  if (x0 < G.x0 || y0 < G.y0 || x1 > G.x0 + G.nx * GRID || y1 > G.y0 + G.ny * GRID) return false;
  if (G.dirty) buildSat();
  const i0 = gi(x0 - G.x0, G.nx), i1 = gi(x1 - G.x0, G.nx) + 1, j0 = gi(y0 - G.y0, G.ny), j1 = gi(y1 - G.y0, G.ny) + 1, W1 = G.nx + 1, S = G.sat[lvl];
  return S[j1 * W1 + i1] - S[j0 * W1 + i1] - S[j1 * W1 + i0] + S[j0 * W1 + i0] === 0;
}
function stampCircle(cx, cy, r) {
  for (let y = cy - r; y <= cy + r; y += GRID / 2) { const h = Math.sqrt(Math.max(0, r * r - (y - cy) ** 2)); stampRect(cx - h, y, cx + h, y); }
}
function stampPath(pts, buf, closed = true, val = 2) {
  const n = closed ? pts.length : pts.length - 1;
  for (let i = 0; i < n; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(1, Math.ceil(l / (GRID / 2)));
    for (let s = 0; s <= k; s++) { const x = a[0] + (b[0] - a[0]) * s / k, y = a[1] + (b[1] - a[1]) * s / k; stampRect(x - buf, y - buf, x + buf, y + buf, val); }
  }
}
const stampBox = (b, pad = 0.8) => stampRect(b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad);
const boxFree = (b, pad = 0.8, lvl = 1) => isFree(b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad, lvl);

// ------- the world drawing (view coordinates, mm), the same on every tile
const WORLD = [];          // ops
const W_TEXT = [];         // world text boxes, kept for the printable-area check
function wtext(x, y, pt, bold, s, o = {}, mustFit = true) {
  const t = text(x, y, pt, bold, s, o);
  if (mustFit) assert(boxFree(t.box, 0.3), `label "${s}" collides with the drawing`);
  WORLD.push(t.ops); W_TEXT.push(t.box); stampBox(t.box);
  return t.box;
}
const DECK_TOP = DECK_Y / 2, RIDGE_LINE_V = SHEET_Y / 2 - WRAP, RIDGE_LINE_U = SHEET_X / 2 - WRAP;
const axisSegs = [[[0, PAD_R + 2], [0, DECK_TOP - 2]], [[0, -PAD_R - 2], [0, -DECK_TOP + 2]],
                  [[PAD_R + 2, 0], [DECK_X / 2 - 2, 0]], [[-PAD_R - 2, 0], [-DECK_X / 2 + 2, 0]]];
const midTicks = [];   // short marks across the ridge line and the cut line at the middle of each side
for (const [su, sv] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) {
  const cutAt = su ? SHEET_X / 2 : SHEET_Y / 2, rAt = su ? RIDGE_LINE_U : RIDGE_LINE_V;
  for (const [a, b] of [[cutAt - 6, cutAt], [rAt - 3, rAt + 3]]) midTicks.push(su ? [[su * a, 0], [su * b, 0]] : [[0, sv * a], [0, sv * b]]);
}

// Keep-outs first: the lines and the holes.
stampPath(vSheet, 1.2); stampPath(vRidgeLine, 1, true, 1); stampPath(vEdge, 1, true, 1);
for (const s of axisSegs) stampPath(s, 0.8, false, 1);
for (const s of midTicks) stampPath(s, 0.8, false);
if (HAS_PAD) stampCircle(0, 0, PAD_R + 1);
for (const h of vHoles) { stampCircle(h.u, h.v, h.outer + 1); if (HAS_PATCH) stampRect(h.u - PATCH / 2 - 1, h.v - PATCH / 2 - 1, h.u + PATCH / 2 + 1, h.v + PATCH / 2 + 1); }
// The square corners the sheet used to have, so their labels stay clear of them.
const sqCorners = [];
if (CORNER_R > 0) for (const [sx, sy] of [[1, 1], [-1, 1], [-1, -1], [1, -1]]) {
  const cx = sx * SHEET_X / 2, cy = sy * SHEET_Y / 2;
  sqCorners.push([[cx - sx * CORNER_R, cy], [cx, cy], [cx, cy - sy * CORNER_R]]);
}
for (const s of sqCorners) stampPath(s, 0.8, false, 1);

// Lines.  Light ones first, the cut line last so it sits on top.
if (HAS_PATCH) for (const h of vHoles) WORLD.push(pen(0.25, C.patch, [2, 1.5]), rect(h.u - PATCH / 2, h.v - PATCH / 2, h.u + PATCH / 2, h.v + PATCH / 2));
WORLD.push(pen(0.2, C.axis, [8, 2, 1.5, 2]), ...axisSegs.map(([a, b]) => line(a[0], a[1], b[0], b[1])));
WORLD.push(pen(0.35, C.axis), ...midTicks.map(([a, b]) => line(a[0], a[1], b[0], b[1])));
if (PORT) WORLD.push(pen(0.2, C.faint, [0.6, 1]), rect(PORT.u0, PORT.v0, PORT.u1, PORT.v1));
WORLD.push(pen(0.25, C.faint, [0.8, 1.2]), ...sqCorners.map(s => poly(s, false)));
WORLD.push(pen(0.35, C.edge, [6, 1.5, 1, 1.5]), poly(vEdge));
WORLD.push(pen(0.4, C.ridge, [4, 2]), poly(vRidgeLine));
if (HAS_PAD) WORLD.push(pen(0.5, C.pad), circle(0, 0, PAD_R));
// The tied centre's screw points: a small circle (the hole to poke) on a cross.
for (const s of vScrews) WORLD.push(pen(0.45, C.pad), circle(s.u, s.v, 2), pen(0.2, C.pad), line(s.u - 5, s.v, s.u + 5, s.v), line(s.u, s.v - 5, s.u, s.v + 5));
WORLD.push(pen(0.25, C.ink), line(-6, 0, 6, 0), line(0, -6, 0, 6));
// Each hole: the cut circle, a small centre cross (for a compass cutter's point) and its name inside
// the waste disc, so dense patterns need no room round the holes for labels.
const HOLE_LABEL_IN = HOLES.every(h => h.d >= 20);
for (const h of vHoles) {
  for (const d of h.later) WORLD.push(pen(0.25, C.hole, [1.5, 1.2]), circle(h.u, h.v, d / 2));
  WORLD.push(pen(0.55, C.hole), circle(h.u, h.v, h.d / 2));
  const c = HOLE_LABEL_IN ? 2.5 : h.d / 2 - 2;
  WORLD.push(pen(0.2, C.hole), line(h.u - c, h.v, h.u + c, h.v), line(h.u, h.v - c, h.u, h.v + c));
}
WORLD.push(pen(0.6, C.cut), poly(vSheet));

// Labels inside the pad (the pad is a keep-out for everything else).  No pad: the centre cross
// is labelled beside it, and the port is named in the legend.
const padText = HAS_PAD ? [
  text(0, 42, 10, true, `${TIED ? "SKIRT PAD" : "WEAR PAD"} Ø${PAD_D}`, { align: "c", rgb: C.pad }),
  text(0, 35, 6.5, false, TIED ? "skirt_pad: screwed on through the film" : "taped on the floor face, chamfer to the floor", { align: "c", rgb: C.pad }),
  ...(TIED ? [text(0, -34, 6.5, false, "the four small circles: screw points", { align: "c", rgb: C.pad })] : []),
  text(8, 2, 6, false, "CENTRE", {}),
  ...(PORT ? [text((PORT.u0 + PORT.u1) / 2, PORT.v0 - 5, 5.5, false, "blower port, above the bag (craft's right of centre)", { align: "c", rgb: C.axis })] : []),
] : [];
for (const t of padText) { assert(Math.hypot(Math.max(Math.abs(t.box[0]), Math.abs(t.box[2])), Math.max(Math.abs(t.box[1]), Math.abs(t.box[3]))) < PAD_R - 1, "pad label outside the pad"); WORLD.push(t.ops); W_TEXT.push(t.box); }

// Labels in the bands between the deck edge and the ridge line (no hole can be there).
const bandMid = (DECK_TOP + RIDGE_LINE_V) / 2, sideMid = (DECK_X / 2 + RIDGE_LINE_U) / 2;
WORLD.push(pen(0.5, C.ink), line(0, bandMid + 4, 0, bandMid + 15), `${f(0)} ${f(bandMid + 19)} m ${f(-2.2)} ${f(bandMid + 14)} l ${f(2.2)} ${f(bandMid + 14)} l h f`);
stampRect(-2.5, bandMid + 3, 2.5, bandMid + 20);
wtext(0, bandMid - 3, 18, true, "FRONT", { align: "c" });
wtext(0, bandMid - 9, 6.5, false, "the craft's front (+y): write FRONT here on the film", { align: "c" });
wtext(-sideMid + 2, 0, 12, true, "CRAFT'S RIGHT (+x)", { align: "c", rot: 90 });
wtext(sideMid + 4, 0, 12, true, "CRAFT'S LEFT (-x)", { align: "c", rot: 90 });
wtext(0, -DECK_TOP - 9, 14, true, "BACK", { align: "c" });
// The height of a closed outline's top (top = true) or bottom side over [u0, u1]: its lowest and
// highest points there.  Labels in the bands use it, so they follow a bowed or corner-rounded line.
function sideRange(pts, u0, u1, top) {
  let lo = Infinity, hi = -Infinity;
  for (const p of densify(pts, 0.5)) if ((top ? p[1] > 0 : p[1] < 0) && p[0] >= u0 && p[0] <= u1) { lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); }
  assert(isFinite(lo), "a band label has no line beside it");
  return [lo, hi];
}
const span = (u, s, bold) => { const w = textW(s, 6.5, bold); return [u - w / 2, u + w / 2]; };
function rimLabel(u, s, bold, rgb) {   // centred between the cut line and the ridge line, on the top side
  const [u0, u1] = span(u, s, bold);
  const cutLo = sideRange(vSheet, u0, u1, true)[0], ridgeHi = sideRange(vRidgeLine, u0, u1, true)[1];
  wtext(u, (cutLo + ridgeHi) / 2 - 0.6, 6.5, bold, s, { align: "c", rgb });
}
rimLabel(-SHEET_X / 4, "CUT ON THE SOLID BLACK LINE", true, C.ink);
rimLabel(SHEET_X / 4, `rim: ${f(WRAP)} mm up the lip wall, under the tape`, false, C.ridge);
{ const s = "RIDGE LINE: lies on the lip's ridge", [u0, u1] = span(SHEET_X / 4, s, true);
  wtext(SHEET_X / 4, sideRange(vRidgeLine, u0, u1, true)[0] - 4.5, 6.5, true, s, { align: "c", rgb: C.ridge }); }
const edgeLabelU = -SHEET_X / 4;
wtext(edgeLabelU, DECK_TOP + 2.5, 6.5, true, "DECK EDGE (deck_edge_2d): holes stay inside it", { align: "c", rgb: C.edge });
{ const s = "RIDGE LINE", [u0, u1] = span(-SHEET_X / 4, s, true);
  wtext(-SHEET_X / 4, sideRange(vRidgeLine, u0, u1, false)[1] + 2.5, 6.5, true, s, { align: "c", rgb: C.ridge }); }
wtext(SHEET_X / 4, -DECK_TOP - 5, 6.5, true, "DECK EDGE", { align: "c", rgb: C.edge });
if (CORNER_R > 0) for (const [sx, sy] of [[1, 1], [-1, 1], [-1, -1], [1, -1]]) {
  const d = CORNER_R * (1 - Math.SQRT1_2) * 0.55;
  wtext(sx * (SHEET_X / 2 - d) - (sx > 0 ? 4 : -4), sy * (SHEET_Y / 2 - d) - 1, 5, false, `R${f(CORNER_R)}`, { align: "c" }, false);
}

// Text block (layer 8), in the back band.
const GIT = (() => { try { return execSync("git rev-parse --short HEAD", { cwd: ROOT, stdio: ["ignore", "pipe", "ignore"] }).toString().trim(); } catch (e) { return "no git"; } })();
const TODAY = new Date().toISOString().slice(0, 10);
const holeSummary = (() => {
  const groups = {};
  for (const h of HOLES) { const k = `Ø${f(h.d)}${h.later.length ? ` (later ${h.later.map(f).join(", ")})` : ""}`; groups[k] = (groups[k] || 0) + 1; }
  return Object.entries(groups).map(([k, n]) => `${n} x ${k}`).join(", ");
})();
const holeList = HOLES.map(h => `${h.id} (${f(h.x)}, ${f(h.y)})`).join(", ");
const INFO = [
  [8, true, `AEOLUS SKIRT CUT TEMPLATE, ACTUAL SIZE: ${cfg.name}`],
  [6.5, false, `Film: ${cfg.material.gauge} ${cfg.material.film}. Sheet ${f(SHEET_X)} x ${f(SHEET_Y)} mm, ${OFFSET_CUT ? `cut ${f(CUT_OFFSET)} mm outside the deck edge, corners R${f(CORNER_R)}` : `corners R${f(CORNER_R)}`}.`],
  [6.5, true, "PRINTED SIDE = THE FLOOR FACE (bag seen from below, deck upside down): the craft's RIGHT is on your LEFT."],
  [6.5, false, `Holes: ${holeSummary}, ${HAS_PATCH ? `each through a ${f(PATCH)} mm square tape patch` : "cut clean, no tape patches"}. ${!HAS_PAD ? "No wear pad." : TIED ? `skirt_pad Ø${f(PAD_D)} on 4 x M4 x ${f(SCREW_L)} at ${SCREW_AT}.` : `Wear pad Ø${f(PAD_D)} (${PAD_SRC}).`}`],
  [6.5, false, `Hole centres, deck frame (x right, y front): ${holeList}.`],
  [6, false, `tools/skirt_cut_template.js, config: ${CFG_SRC}, repo ${GIT}, ${TODAY}. Steps: page 2 of the PDF.`],
];
{
  let y = -DECK_TOP - 17;
  const block = [];   // check every line before stamping any, so the lines don't block each other
  for (const [pt, bold, s] of INFO) { block.push(text(0, y, pt, bold, s, { align: "c" })); y -= pt * MM_PER_PT * LEAD; }
  for (const t of block) assert(boxFree(t.box, 0.3), "the text block collides with the drawing");
  for (const t of block) { WORLD.push(t.ops); W_TEXT.push(t.box); stampBox(t.box); }
  assert(y > -RIDGE_LINE_V + 2, "the text block runs into the ridge line");
}

// Hole labels: inside the waste disc when every hole is big enough, else the first free spot round the patch.
if (HOLE_LABEL_IN) for (const h of vHoles) {
  const a = text(h.u, h.v + 4, 7, true, h.id, { align: "c", rgb: C.hole });
  const b = text(h.u, h.v - 7, 6, false, `Ø${f(h.d)}`, { align: "c", rgb: C.hole });
  for (const t of [a, b]) {
    assert(Math.max(...[[t.box[0], t.box[1]], [t.box[2], t.box[1]], [t.box[0], t.box[3]], [t.box[2], t.box[3]]].map(([x, y]) => Math.hypot(x - h.u, y - h.v))) < h.d / 2 - 0.8, `${h.id}'s label does not fit inside the hole`);
    WORLD.push(t.ops); W_TEXT.push(t.box);
  }
}
else for (const h of vHoles) {
  const P = Math.max(PATCH / 2, h.outer) + 2, cands = [[0, P + 4.5], [0, -P - 2.5], [P + 2, 1], [-P - 2, 1]];
  let done = false;
  for (const [du, dv] of cands) {
    const al = du > 0 ? "l" : du < 0 ? "r" : "c";
    const a = text(h.u + du, h.v + dv, 7, true, `${h.id}: CUT Ø${f(h.d)}`, { align: al, rgb: C.hole });
    const b = text(h.u + du, h.v + dv - 3, 5.5, false, h.later.length ? `dashed: later Ø${h.later.map(f).join(", Ø")}` : "no later sizes", { align: al, rgb: C.hole });
    if (boxFree(a.box, 0.3) && boxFree(b.box, 0.3)) {
      for (const t of [a, b]) { WORLD.push(t.ops); W_TEXT.push(t.box); stampBox(t.box); }
      done = true; break;
    }
  }
  assert(done, `no room for ${h.id}'s label`);
}

// Seams: magenta trim line on each tile edge that gets trimmed, crosshairs on it, overlap labels in the strip.
let REG = [];   // registration marks, kept for the report
function crossOps(x, y) { return [pen(0.2, C.reg), line(x - 5, y, x + 5, y), line(x, y - 5, x, y + 5), circle(x, y, 3)].join(" "); }
function placeCrosses(seg0, seg1, at, vertical, a, b) {
  // seg0..seg1: free run along the seam; at: the seam's trim edge; a/b: tile names either side
  const found = [];
  const len = seg1 - seg0;
  for (const target of [0.2, 0.8, 0.5]) {
    if (found.length >= 2 && target === 0.5) break;
    for (let k = 0; k < len / 2; k += 1) {
      let ok = false;
      for (const sgn of [1, -1]) {
        const t = seg0 + target * len + sgn * k;
        if (t < seg0 + 7 || t > seg1 - 7 || found.some(q => Math.abs(q - t) < 40)) continue;
        const cx = vertical ? at : t, cy = vertical ? t : at;
        const lab = vertical ? text(at + OVERLAP / 2, cy + 6.2, 4.5, true, `${a}|${b}`, { align: "c", rgb: C.reg })
                             : text(cx + 6.5, at - OVERLAP / 2 - 0.6, 4.5, true, `${a}/${b}`, { align: "l", rgb: C.reg });
        const cb = [cx - 5.5, cy - 5.5, cx + 5.5, cy + 5.5];
        if (isFree(...cb) && boxFree(lab.box, 0.3)) {
          WORLD.push(crossOps(cx, cy), lab.ops); W_TEXT.push(lab.box);
          stampRect(...cb); stampBox(lab.box);
          found.push(t); REG.push([cx, cy]); ok = true; break;
        }
      }
      if (ok) break;
    }
  }
  assert(found.length >= 2, `LAYOUT: only ${found.length} crosshair(s) fit on the ${a}/${b} seam`);
}
function drawSeams() {
  WORLD.push(pen(0.18, C.reg, [3, 2]));
  for (const s of VSEAMS) WORLD.push(line(s.e, T.V0, s.e, T.V0 + T.H));
  for (const s of HSEAMS) WORLD.push(line(T.U0, s.e, T.U0 + T.W, s.e));
  for (const s of VSEAMS) for (let r = 0; r < T.nr; r++) {
    const L = tileAt(r, s.c - 1), R = tileAt(r, s.c);
    const top = r > 0 ? HSEAMS[r - 1].e - OVERLAP : L.v1, bot = r < T.nr - 1 ? HSEAMS[r].e : L.v0;
    placeCrosses(bot, top, s.e, true, L.name, R.name);
  }
  for (const s of HSEAMS) for (let c = 0; c < T.nc; c++) {
    const U = tileAt(s.r - 1, c), D = tileAt(s.r, c);
    const left = c > 0 ? VSEAMS[c - 1].e + OVERLAP : U.u0, right = c < T.nc - 1 ? VSEAMS[c].e : U.u1;
    placeCrosses(left, right, s.e, false, U.name, D.name);
  }
}

// ------- per-tile marks: name, trimming, and a 100 mm bar each way, outside every overlap strip
function hBar(x0, y) {
  const o = [pen(0.3, C.ink), line(x0, y, x0 + 100, y)];
  for (let i = 0; i <= 10; i++) o.push(line(x0 + 10 * i, y, x0 + 10 * i, y + (i % 10 === 0 ? 4 : i === 5 ? 3 : 2)));
  const t = text(x0 + 50, y - 3.4, 6, false, "100 mm: measure it", { align: "c" });
  return { ops: o.join(" ") + " " + t.ops, box: [x0 - 0.5, y - 4.2, x0 + 100.5, y + 4.5] };
}
function vBar(x, y0) {
  const o = [pen(0.3, C.ink), line(x, y0, x, y0 + 100)];
  for (let i = 0; i <= 10; i++) o.push(line(x, y0 + 10 * i, x + (i % 10 === 0 ? 4 : i === 5 ? 3 : 2), y0 + 10 * i));
  const t = text(x - 1.2, y0 + 50, 6, false, "100 mm: measure it", { align: "c", rot: 90 });
  return { ops: o.join(" ") + " " + t.ops, box: [x - 3.6, y0 - 0.5, x + 4.5, y0 + 100.5] };
}
function tileMarks(t) {
  const trims = [t.c > 0 ? "LEFT" : null, t.r > 0 ? "TOP" : null].filter(Boolean);
  const nb = [t.r > 0 && `${tileAt(t.r - 1, t.c).name} above`, t.c > 0 && `${tileAt(t.r, t.c - 1).name} left`,
              t.r < T.nr - 1 && `${tileAt(t.r + 1, t.c).name} below`, t.c < T.nc - 1 && `${tileAt(t.r, t.c + 1).name} right`].filter(Boolean);
  const lines = [
    [14, true, `TILE ${t.name}`],
    [6.5, false, `page ${t.page} of ${NPAGES}, row ${t.r + 1} of ${T.nr}, column ${t.c + 1} of ${T.nc}`],
    [6.5, true, trims.length ? `trim the ${trims.join(" and ")} margin on the magenta line` : "no trimming: the others go on top"],
    [6.5, false, nb.join(", ")],
    [5.5, false, "print at 100 %, not fit-to-page"],
  ];
  const w = Math.max(...lines.map(([pt, b, s]) => textW(s, pt, b))), h = lines.reduce((a, [pt]) => a + pt * MM_PER_PT * LEAD, 0);
  // The region only this tile prints: its printable area minus the shared strips, less a small inset.
  const ins = 1.5;
  const reg = [t.u0 + ins + (t.c > 0 ? OVERLAP : 0), t.v0 + ins + (t.r < T.nr - 1 ? OVERLAP : 0),
               t.u1 - ins - (t.c < T.nc - 1 ? OVERLAP : 0), t.v1 - ins - (t.r > 0 ? OVERLAP : 0)];
  const within = b => b[0] >= reg[0] && b[1] >= reg[1] && b[2] <= reg[2] && b[3] <= reg[3];
  const cx = (t.u0 + t.u1) / 2, cy = (t.v0 + t.v1) / 2;
  // Clear paper first; a scale bar may cross a light dashed line (level 1) if nothing else fits, never text or the cut line.
  function place(make, what, maxLvl = 1) {
    let best = null;
    for (let lvl = 1; lvl <= maxLvl && !best; lvl++)
      for (let x = reg[0]; x <= reg[2]; x += 1) for (let y = reg[1]; y <= reg[3]; y += 1) {
        const m = make(x, y);
        if (!within(m.box) || !boxFree(m.box, 0.5, lvl)) continue;
        const mid = [(m.box[0] + m.box[2]) / 2, (m.box[1] + m.box[3]) / 2];
        const score = (inside(mid, vSheet) ? 1e6 : 0) + Math.hypot(mid[0] - cx, mid[1] - cy);
        if (!best || score < best.score) best = { m, score };
      }
    assert(best, `LAYOUT: no room on tile ${t.name} for its ${what}`);
    stampBox(best.m.box, 0.5);
    return best.m;
  }
  const label = place((x, y) => {
    const ops = []; let yy = y + h - lines[0][0] * MM_PER_PT * 0.75;
    for (const [pt, b, s] of lines) { ops.push(text(x, yy, pt, b, s, { rgb: C.reg }).ops); yy -= pt * MM_PER_PT * LEAD; }
    return { ops: ops.join(" "), box: [x, y - 0.5, x + w, y + h] };
  }, "label");
  const hb = place((x, y) => hBar(x, y), "horizontal 100 mm bar", 2);
  const vb = place((x, y) => vBar(x, y), "vertical 100 mm bar", 2);
  for (const m of [label, hb, vb]) assert(within(m.box), `tile ${t.name}: a mark leaves its printable area`);
  return { ops: [label.ops, hb.ops, vb.ops].join("\n"), boxes: [label.box, hb.box, vb.box], hbar: hb.box, vbar: vb.box };
}
// Try the tile grid positions best first; the first one where every crosshair and mark fits is used.
{
  const base = { a: G.a.slice(), world: WORLD.length, text: W_TEXT.length };
  let done = false, tries = 0, why = "";
  search: for (const o of ORIENTS) for (const cand of o.cands) {
    if (tries++ >= MAX_TRIES) break search;
    G.a.set(base.a); G.dirty = true; WORLD.length = base.world; W_TEXT.length = base.text; REG = [];
    setTiling(o, cand);
    try { drawSeams(); for (const t of TILES) t.marks = tileMarks(t); done = true; break search; }
    catch (e) { if (!/^ASSERT: LAYOUT/.test(e.message)) throw e; why = e.message; }
  }
  assert(done, `no tile grid fits its crosshairs and scale bars (${MAX_TRIES} tried; last: ${why})`);
  T.tries = tries;
}

// Everything world-drawn must lie on some tile, inside its printable area.
const covered = b => TILES.some(t => b[0] >= t.u0 && b[2] <= t.u1 && b[1] >= t.v0 && b[3] <= t.v1)
  || (b[0] >= T.U0 && b[2] <= T.U0 + T.W && b[1] >= T.V0 && b[3] <= T.V0 + T.H);
for (const b of W_TEXT) assert(covered(b), "a label lies outside the tiles");
for (const p of vSheet) assert(p[0] > T.U0 && p[0] < T.U0 + T.W && p[1] > T.V0 && p[1] < T.V0 + T.H, "the cut line leaves the tiles");

// ------- page content
const S = 72 / 25.4;
// mm to points, to 8 places: f()'s 3 places (2.835) would print everything 0.0125 % large.
const PAGE_CM = `${S.toFixed(8)} 0 0 ${S.toFixed(8)} 0 0 cm`;
function tileContent(t) {
  // Portrait: world u along the paper's width.  Rotated: world u up the paper's length, world +v to the paper's left.
  const cm = T.rot ? `0 1 -1 0 ${f(MARGIN + PW + t.v0)} ${f(MARGIN - t.u0)} cm` : `1 0 0 1 ${f(MARGIN - t.u0)} ${f(MARGIN - t.v0)} cm`;
  return [PAGE_CM, "1 J 1 j", "q", `${f(MARGIN)} ${f(MARGIN)} ${f(PW)} ${f(PH)} re W n`, cm, ...WORLD, t.marks.ops, "Q"].join("\n");
}

// Text pages: blocks of wrapped paragraphs, in page mm (origin bottom-left).
const PX0 = MARGIN + 3, PX1 = PAGE_W - MARGIN - 3, PY0 = MARGIN + 3, PY1 = PAGE_H - MARGIN - 3;
function pageBars() {
  // the 100 mm bars on the text pages: along the bottom and up the right edge
  const h = hBar(PX0 + 2, PY0 + 4), v = vBar(PX1 - 4.5, PY0 + 20);
  return { ops: h.ops + "\n" + v.ops, boxes: [h.box, v.box] };
}
function flow(ops, boxes, x, y, width, items) {
  // items: [pt, bold, text, rgb?] or { gap }
  for (const it of items) {
    if (it.gap) { y -= it.gap; continue; }
    const [pt, bold, s, rgb] = it;
    for (const l of wrap(s, pt, bold, width)) {
      const t = text(x, y, pt, bold, l, { rgb });
      ops.push(t.ops); boxes.push(t.box); y -= pt * MM_PER_PT * LEAD;
    }
  }
  return y;
}
function checkPage(boxes, what) {
  for (const b of boxes) assert(b[0] >= MARGIN && b[1] >= MARGIN && b[2] <= PAGE_W - MARGIN && b[3] <= PAGE_H - MARGIN, `${what}: something is drawn in the printer margin`);
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    assert(a[2] <= b[0] || b[2] <= a[0] || a[3] <= b[1] || b[3] <= a[1], `${what}: two text blocks overlap`);
  }
}

const farPair = (() => {
  let best = null;
  for (let i = 0; i < HOLES.length; i++) for (let j = i + 1; j < HOLES.length; j++) {
    const d = Math.hypot(HOLES[i].x - HOLES[j].x, HOLES[i].y - HOLES[j].y);
    if (!best || d > best.d) best = { a: HOLES[i], b: HOLES[j], d };
  }
  return best;
})();
const tilesWord = `${TILES.length} tile${TILES.length > 1 ? "s" : ""} (${T.nr} row${T.nr > 1 ? "s" : ""} x ${T.nc} column${T.nc > 1 ? "s" : ""}${T.rot ? ", each printed sideways on the paper" : ""})`;

function mapContent() {
  const ops = [PAGE_CM, "1 J 1 j"], boxes = [];
  let y = PY1 - 5;
  { const t = text(PX0, y, 15, true, "AEOLUS SKIRT: FULL-SIZE CUT TEMPLATE"); ops.push(t.ops); boxes.push(t.box); y -= 15 * MM_PER_PT * 1.6; }
  y = flow(ops, boxes, PX0, y, PX1 - PX0, [[8, false, `${cfg.name}. Page 1 of ${NPAGES}: the assembly map. Pages 3-${NPAGES}: ${tilesWord}.`]]) - 2;
  // The map: the whole template at scale k, seen from below like the tiles.
  const MX0 = PX0, MX1 = PX0 + 118, MY1 = y - 2, MY0 = MY1 - 150;
  const k = Math.min((MX1 - MX0) / T.W, (MY1 - MY0) / T.H);
  const ox = MX0 + ((MX1 - MX0) - k * T.W) / 2, oy = MY1 - k * T.H;
  const P = (u, v) => [ox + k * (u - T.U0), oy + k * (v - T.V0)];
  const mp = (pts, closed) => poly(pts.map(([u, v]) => P(u, v)), closed);
  for (const s of VSEAMS) { const [a0, b0] = P(s.e, T.V0), [a1, b1] = P(s.e + OVERLAP, T.V0 + T.H); ops.push(fill([0.97, 0.85, 0.93]), `${f(a0)} ${f(b0)} ${f(a1 - a0)} ${f(b1 - b0)} re f`); }
  for (const s of HSEAMS) { const [a0, b0] = P(T.U0, s.e - OVERLAP), [a1, b1] = P(T.U0 + T.W, s.e); ops.push(fill([0.97, 0.85, 0.93]), `${f(a0)} ${f(b0)} ${f(a1 - a0)} ${f(b1 - b0)} re f`); }
  ops.push(pen(0.25, C.reg));
  for (const t of TILES) { const [a0, b0] = P(t.u0, t.v0), [a1, b1] = P(t.u1, t.v1); ops.push(rect(a0, b0, a1, b1)); }
  ops.push(pen(0.15, C.edge, [2, 0.6]), mp(vEdge, true), pen(0.15, C.ridge, [1.5, 0.6]), mp(vRidgeLine, true));
  if (HAS_PAD) ops.push(pen(0.25, C.pad), circle(...P(0, 0), k * PAD_R));
  for (const s of vScrews) ops.push(fill(C.pad), circle(...P(s.u, s.v), Math.max(k * 2, 0.4), "f"));
  for (const h of vHoles) ops.push(fill(C.hole), circle(...P(h.u, h.v), Math.max(k * h.d / 2, 0.6), "f"));
  for (const t of TILES) {   // each tile's name in the corner of the part only it prints, away from the holes
    const a = P(t.u0 + (t.c > 0 ? OVERLAP : 0), 0)[0] + 1.5, b = P(0, t.v1 - (t.r > 0 ? OVERLAP : 0))[1] - 4.5;
    const l1 = text(a, b, 9, true, t.name, { rgb: C.reg }), l2 = text(a, b - 3.2, 6, false, `page ${t.page}`, { rgb: C.reg });
    // A white card under the name: on a dense hole field the corner lands on the holes.
    const x0 = Math.min(l1.box[0], l2.box[0]) - 0.5, y0 = Math.min(l1.box[1], l2.box[1]) - 0.5;
    const x1 = Math.max(l1.box[2], l2.box[2]) + 0.5, y1 = Math.max(l1.box[3], l2.box[3]) + 0.5;
    ops.push(fill([1, 1, 1]), `${f(x0)} ${f(y0)} ${f(x1 - x0)} ${f(y1 - y0)} re f`, l1.ops, l2.ops);
  }
  ops.push(pen(0.4, C.cut), mp(vSheet, true));   // the cut line last, over the name cards
  { const [a, b] = P(0, T.V0 + T.H); const t = text(a, b + 1.2, 7, true, "FRONT", { align: "c" }); ops.push(t.ops); boxes.push(t.box); }
  { const [a, b] = P(T.U0, 0); const t = text(a - 1.2, b, 6, true, "craft's RIGHT", { align: "c", rot: 90 }); ops.push(t.ops); boxes.push(t.box); }
  boxes.push([MX0, oy, MX1, MY1]);

  // Legend, right of the map.
  const LX = MX1 + 6, LW = PX1 - 9 - LX;
  let ly = MY1 - 2;
  const legend = [
    [C.cut, null, 0.6, OFFSET_CUT ? `CUT the film on the solid black line (the deck edge + ${f(CUT_OFFSET)} mm, corners R${f(CORNER_R)})` : "CUT the film on the solid black line (corners rounded)"],
    [C.faint, [0.8, 1.2], 0.3, "the old square corner: trimmed off"],
    [C.ridge, [4, 2], 0.4, `ridge line, ${f(WRAP)} mm in: goes on the lip's ridge; the rim outside it goes up the wall under the tape`],
    [C.edge, [6, 1.5, 1, 1.5], 0.35, "deck edge (deck_edge_2d): floating, the bag's floor ends under it; holes stay inside"],
    [C.axis, [8, 2, 1.5, 2], 0.25, "centre lines; solid ticks = middle of each side"],
    ...(HAS_PAD ? [[C.pad, null, 0.5, TIED ? `skirt_pad Ø${f(PAD_D)}, outside the film, and its four screw points (small circles): poke those through` : `wear pad Ø${f(PAD_D)}: tape it here`]] : []),
    [C.hole, null, 0.55, `hole: cut on the solid red circle${HOLE_LABEL_IN ? "; its name and size are printed inside it" : ""}`],
    ...(HOLES.some(h => h.later.length) ? [[C.hole, [1.5, 1.2], 0.25, "later hole sizes, only if it drags"]] : []),
    ...(HAS_PATCH ? [[C.patch, [2, 1.5], 0.25, `${f(PATCH)} mm tape patch, on before cutting`]] : []),
    ...(PORT ? [[C.faint, [0.6, 1], 0.2, "the blower port in the deck, above the bag (craft's right of centre): for reference only"]] : []),
    [C.reg, [3, 2], 0.2, "TRIM line and crosshairs: for joining the tiles only"],
  ];
  for (const [rgb, dash, w, s] of legend) {
    ops.push(pen(w, rgb, dash), line(LX, ly + 0.8, LX + 9, ly + 0.8));
    const yEnd = flow(ops, boxes, LX + 11, ly, LW - 11, [[6.5, false, s]]);
    ly = yEnd - 1.2;
  }
  ly = flow(ops, boxes, LX, ly - 2, LW, OFFSET_CUT ? [
    [7, true, "WHY THE CUT FOLLOWS THE DECK EDGE"],
    [6.5, false, `The cut is the deck edge grown ${f(CUT_OFFSET)} mm all round, so the free film between the lip's ridge and the floor is the same ${f(Math.round(SLACK_LO * 10) / 10)} mm everywhere. ` +
      `A square corner puts ${f(Math.round(SQUARE_DIAG))} mm of film past the ridge there instead of ${f(Math.round(BUDGET * 10) / 10)}; the baggy corners touch the floor (skirt_cfd/SKIRT_SPEC.md). Each corner still has ~${f(Math.round(Math.PI / 2 * (CUT_OFFSET - WRAP)))} mm of rim to gather: the film's ridge line is that much longer round the corner than the deck's (step ${CORNER_NO}).`],
    [6.5, false, `Hand-cut option: a ${f(SHEET_X)} x ${f(SHEET_Y)} rectangle with R${f(HAND_R)} corners lands within ${f(Math.round(HAND_DEV * 10) / 10)} mm of this line (not modelled).`],
  ] : [
    [7, true, "WHY THE CORNERS ARE ROUNDED"],
    [6.5, false, `Square, a corner puts ${f(Math.round(SQUARE_DIAG))} mm of film past the ridge's corner, against ${f(Math.round(BUDGET * 10) / 10)} mm at the middle of each side (${f(WRAP)} up the wall + ${f(Math.round((BUDGET - WRAP) * 10) / 10)} of bag wall). ` +
      `None of the extra reaches the bag; it only thickens the corner pleat under the tape, and a wrinkle under tape is a leak (the workshop's warning). ` +
      `R${f(CORNER_R)} is the largest radius (max ${f(Math.round(R_MAX * 10) / 10)}) that keeps every point of the edge at least the side's ${f(Math.round(BUDGET * 10) / 10)} mm past the ridge, ` +
      `so the corner bag wall is as long as the sides' and still puffs; the corner now has ${f(Math.round(CORNER_DIAG))} mm. Gather it into one flat pleat per corner.`],
  ]);
  assert(ly > MY0 - 40, "map page: the legend is too long");

  // Print and assembly steps, under the map.
  const colW = (PX1 - 9 - PX0 - 6) / 2;
  let ty = Math.min(MY0, ly) - 4;
  const a = flow(ops, boxes, PX0, ty, colW, [
    [8, true, "1. PRINT"],
    [6.5, false, `All ${NPAGES} pages at ACTUAL SIZE / 100 % (turn off "Fit to page" and "Shrink oversized pages"). Measure both 100 mm bars on every page with a ruler: each must read 100 mm (+/- 1). If not, fix the setting and reprint.`],
    { gap: 1.5 },
    [8, true, "2. JOIN THE TILES"],
    [6.5, false, `Lay them out as in the map, printed side up, FRONT at the top. Rows are numbered from FRONT, columns from the left.`],
    [6.5, false, `Each row first: trim the LEFT margin of C2${T.nc > 2 ? ", C3..." : ""} on its magenta dashed TRIM line (the edge of the printing) and lay it over the tile on its left so the magenta crosshairs and every line run straight on across the join. Tape it front and back.`],
    [6.5, false, `Then trim the TOP margin of each lower row on its TRIM line and lay it over the row above the same way. ${T.rot ? "The tiles print sideways: turn each page a quarter turn so its tile label reads upright. " : ""}`],
    [6.5, false, `Check: the cut outline is ${f(SHEET_X)} x ${f(SHEET_Y)} mm across the middles of its sides, and the centres of ${farPair ? `${farPair.a.id} and ${farPair.b.id} are ${f(Math.round(farPair.d * 10) / 10)} mm apart` : "the hole and the centre cross are where the config says"}.`],
  ]);
  const b = flow(ops, boxes, PX0 + colW + 6, ty, colW, [
    [8, true, "3. WHAT IT SHOWS"],
    [6.5, false, `The skirt SEEN FROM BELOW: its floor face, as you see it with the deck upside down and FRONT away from you, so the craft's RIGHT (+x) is on the LEFT of the page. The film face that is up while you mark it is the floor face.`],
    [6.5, false, `The deck edge (${f(DECK_X)} x ${f(DECK_Y)}, sides bowed ${f(LIP_CROWN)} mm, R${DECK_EDGE_R} corners) is drawn true size round the centre: floating, the bag's floor ends below it. Between it and the ridge line is the bag's wall, ${f(Math.round(SLACK_LO * 10) / 10)} mm or more of film.`],
    { gap: 1.5 },
    [8, true, "4. THEN"],
    [6.5, false, "Page 2: material, which side faces the floor, the cutting and taping steps, and the checks this template passed."],
  ]);
  assert(Math.min(a, b) > PY0 + 14, "map page: the text runs into the scale bar");
  const bars = pageBars(); ops.push(bars.ops); boxes.push(...bars.boxes);
  checkPage(boxes, "map page");
  return ops.join("\n");
}

function notesContent() {
  const ops = [PAGE_CM, "1 J 1 j"], boxes = [];
  let y = PY1 - 5;
  { const t = text(PX0, y, 13, true, "AEOLUS SKIRT: CUTTING AND TAPING"); ops.push(t.ops); boxes.push(t.box); y -= 7; }
  const colW = (PX1 - 9 - PX0 - 6) / 2;
  const later = HOLES.some(h => h.later.length);
  const faceItems = [HAS_PAD && (TIED ? "the skirt pad" : "the wear pad"), HAS_PATCH && "the tape patches"].filter(Boolean);
  let step = TIED ? 6 : 5;   // the last step number of the CUT column
  const left = flow(ops, boxes, PX0, y, colW, [
    [8, true, "MATERIAL"],
    [6.5, false, `${cfg.material.gauge} ${cfg.material.film}, ${OFFSET_CUT ? `cut on the line: the deck edge + ${f(CUT_OFFSET)} mm, ${f(SHEET_X)} x ${f(SHEET_Y)} across the middles of the sides (x across, y front to back), R${f(CORNER_R)} corners` : `cut ${f(SHEET_X)} x ${f(SHEET_Y)} mm (x across, y front to back) with R${f(CORNER_R)} corners`}. Lip tape: ${LIP_TAPE}.${TIED ? ` Pad rim tape: ${cfg.material.tape}.` : HAS_PATCH || HAS_PAD ? ` Patch tape: ${cfg.material.tape}.` : ""} ${!HAS_PAD ? "No wear pad." : TIED ? `Centre: the printed skirt_pad (Ø${f(PAD_D)}) and 4 x M4 x ${f(SCREW_L)}${GLIDE ? ` with pan or button heads, and four Ø${f(GLIDE_D)} self-adhesive PTFE glides` : ""}; the deck's four pillars take the screws.` : `Wear pad: the printed Ø${f(PAD_D)} wear_pad.`} One spare sheet, done the same way, goes in the impound box.`],
    ...cfg.notes.map(n => [6.5, false, String(n)]),
    { gap: 1.5 },
    [8, true, "WHICH SIDE FACES THE FLOOR"],
    [6.5, false, `The template is the bag seen from below. Whichever way you transfer it, the film face that is UP while you mark it is the FLOOR FACE: write FLOOR and FRONT on it with a marker straight away.${faceItems.length ? ` ${faceItems.join(" and ").replace(/^t/, "T")} go on this face.` : ""}`],
    { gap: 1.5 },
    [8, true, "CUT (flat, on a table)"],
    [6.5, false, "1. Smooth the film flat without stretching it (polyethylene stretches and springs back)."],
    [6.5, false, "2. Clear film: lay it over the template, weight it, trace. Black film: cut the paper out on the solid black line and cut the solid red hole circles out of it, lay the paper printed side up on the film, weight it, and trace round it and inside the holes with a fine marker."],
    [6.5, false, `3. Mark on the film: FRONT, the four mid-side ticks on the edge and on the ridge line,${HAS_PAD ? ` a few ticks of the pad circle,${TIED ? " the four screw points," : ""}` : " the centre cross,"} every hole circle and its centre.`],
    [6.5, false, "4. Cut the outline in long scissor strokes, round the corners on the line. No notches or nicks: a nick in a film edge starts a tear."],
    HAS_PATCH
      ? [6.5, false, `5. Holes: stick a ${f(PATCH)} mm square of tape on the floor face centred on each hole circle, then cut the circle through tape and film together. The tape stops a hole tearing into a rip.${later ? " Cut only the solid circle now; open a hole to the next dashed size only if the craft drags, then float-test again." : ""}`]
      : [6.5, false, `5. Holes: cut each circle clean in one pass with a compass cutter set to the hole's radius (measure the setting with a ruler, not the dial), on a cutting mat. Check every edge for nicks: a nick starts a tear. No tape patches.${later ? " Cut only the solid circle now; open a hole to the next dashed size only if the craft drags, then float-test again." : ""}`],
    ...(TIED ? [[6.5, false, "6. Screw points: make a round hole of about 3 mm at each of the four with a hot nail or a leather punch. Not a knife slit: a slit tears."]] : []),
  ]);
  const right = flow(ops, boxes, PX0 + colW + 6, y, colW, [
    [8, true, "TAPE ON"],
    [6.5, false, `${++step}. Wipe the lip wall and the film's rim with isopropyl alcohol. Deck upside down on the bench, FRONT away from you. Film on it, floor face up, FRONT to the front, the centre on the deck's centre, the mid-side ticks at the middle of each side.`],
    ...(TIED ? [[6.5, false, `${++step}. The pad first: skirt_pad on the film, flat face on the film, its arrow to the FRONT, its four holes over the film's four and the deck's four pillars under them (${SCREW_AT} from the centre). Drive an M4 x ${f(SCREW_L)} through each boss and the film into its pillar: it cuts its own thread, so stop as soon as the head seats. Tape the pad's rim to the film with ${cfg.material.tape}.${GLIDE ? " Stick a PTFE glide in the pocket on each boss, over the screw head." : ""} The film's centre is now held ${f(SKP_DROP)} mm below the ribs: do not pull it flat when you tape the lip.`]] : []),
    [6.5, false, `${++step}. Lay the ridge line on the lip's ridge and bring the ${f(WRAP)} mm rim up the ${f(LIP_H)} mm lip wall, so the cut edge reaches the deck's top face. Tape round the wall over the film with ${LIP_TAPE}: it covers the wall and laps ~18 mm onto the top face (no line is engraved there: keep the lap even all round). The middle of the front side first, then the back, then the left and the right. No packing tape or duct tape. Rub every strip down hard.`],
    [6.5, false, `${++step}. Leave the film loose across the deck: the ${f(Math.round((BUDGET - WRAP) * 10) / 10)} mm between the deck edge and the ridge line is the bag's wall and has to stay free.`],
    [6.5, false, OFFSET_CUT
      ? `${++step}. Corners: tape each side flat to ~30 mm short of the corner, no stretch. The loose rim left at the corner is one ear: pinch it at its middle into a flap pointing straight out, lay the flap flat against the left or right side wall (the same on all four, so the craft stays mirrored), tape over it and rub its edge down. Run a finger round the wall: tape over film over ridge everywhere, no loose edge, no open fold under the tape.`
      : `${++step}. Corners: gather the rounded corner into one flat pleat and tape it flat. Run a finger round the wall: tape over film over ridge everywhere, no loose edge, no wrinkle under the tape.`],
    ...(HAS_PAD && !TIED ? [[6.5, false, `${++step}. Wear pad on its circle, chamfered edge toward the floor; ${cfg.material.tape} over its face onto the film.`]] : []),
    { gap: 1.5 },
    [8, true, "THIS TEMPLATE"],
    [6.5, false, `${cfg.name}. Config: ${CFG_SRC}. Repo ${GIT}, made ${TODAY} by tools/skirt_cut_template.js.`],
    [6.5, false, `Holes (deck frame, mm, x right, y front, from above): ${HOLES.map(h => `${h.id} (${f(h.x)}, ${f(h.y)}) Ø${f(h.d)}${h.later.length ? ` later ${h.later.map(f).join("/")}` : ""}`).join("; ")}.`],
    [6.5, false, `${!HAS_PAD ? "" : TIED ? `skirt_pad Ø${f(PAD_D)}; screw points ${SCREW_AT} = skp_nodes(), holes = SK_HOLE_N / SK_HOLE_D / SK_HOLE_R (checked), all from hovercraft_parts.scad. ` : `Wear pad Ø${f(PAD_D)} from ${PAD_SRC}. `}Deck ${f(DECK_X)} x ${f(DECK_Y)}, LIP_CROWN ${f(LIP_CROWN)}, LIP_H ${f(LIP_H)}, LIP_RIDGE ${f(LIP_RIDGE)} from hovercraft_parts.scad; ${SPEC_CHECK}${OUTLINE_CHECK ? `; ${OUTLINE_CHECK}` : ""}.`],
    { gap: 1.5 },
    [8, true, "CHECKS IT PASSED"],
    [6.5, false, `Holes: ${HAS_PAD ? `at least ${f(HOLE_PAD_CLR)} mm (largest size) clear of the pad${HAS_PATCH ? ` and patches ${f(PAD_EDGE_CLR)} mm clear of it` : ""}; ` : ""}largest sizes ${f(EDGE_MARGIN)} mm${HAS_PATCH ? ` and patches ${f(PATCH_EDGE_CLR)} mm` : ""} inside the deck edge; ${f(HOLE_GAP)} mm apart.`],
    [6.5, false, `Sheet: ${f(Math.round(SHEET_MIN * 10) / 10)} mm or more past the ridge everywhere: the ${f(WRAP)} mm wrap plus at least ${f(Math.round(SLACK_LO * 10) / 10)} mm of bag wall (want ${SLACK_MIN}, a 30 mm deep bag).`],
    [6.5, false, `Rule 3a: worst bulge the film allows ${f(Math.round(FLOAT_X))} x ${f(Math.round(FLOAT_Y))} mm floating (box ${BOX}; skirt_layout.py's worst arc).`],
    [6.5, false, `Print: nothing inside the ${f(MARGIN)} mm printer margin; tiles overlap ${f(OVERLAP)} mm; ${REG.length} crosshairs.`],
  ]);
  assert(Math.min(left, right) > PY0 + 14, "notes page: the text runs into the scale bar");
  const bars = pageBars(); ops.push(bars.ops); boxes.push(...bars.boxes);
  checkPage(boxes, "notes page");
  return ops.join("\n");
}

// ------- PDF file
const objs = [];
const add = body => { objs.push(body); return objs.length; };
const catalogId = add(null), pagesId = add(null);
const f1 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>");
const f2 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>");
const pageIds = [];
function addPage(content, extra = "") {
  const buf = Buffer.from(content, "latin1");
  const cId = add(`<< /Length ${buf.length} >>\nstream\n${buf.toString("latin1")}\nendstream`);
  pageIds.push(add(`<< /Type /Page /Parent ${pagesId} 0 R /MediaBox [0 0 ${f(PAGE_W * S)} ${f(PAGE_H * S)}] ` +
    `/Resources << /Font << /F1 ${f1} 0 R /F2 ${f2} 0 R >> >> /Contents ${cId} 0 R${extra} >>`));
}
addPage(mapContent());
addPage(notesContent());
// Each tile page carries its place in the template (a private key; viewers ignore it), so a checker can map it back.
for (const t of TILES)
  addPage(tileContent(t), ` /AeolusTile << /Name (${t.name}) /U0 ${f(t.u0)} /V0 ${f(t.v0)} /U1 ${f(t.u1)} /V1 ${f(t.v1)} /Rot ${T.rot ? 90 : 0} /Margin ${f(MARGIN)} >>`);
objs[catalogId - 1] = `<< /Type /Catalog /Pages ${pagesId} 0 R /ViewerPreferences << /PrintScaling /None >> >>`;
objs[pagesId - 1] = `<< /Type /Pages /Kids [${pageIds.map(i => `${i} 0 R`).join(" ")}] /Count ${pageIds.length} >>`;

let pdf = "%PDF-1.4\n%\xe2\xe3\xcf\xd3\n";
const offsets = [];
objs.forEach((body, i) => { offsets.push(Buffer.byteLength(pdf, "latin1")); pdf += `${i + 1} 0 obj\n${body}\nendobj\n`; });
const xref = Buffer.byteLength(pdf, "latin1");
pdf += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + offsets.map(o => String(o).padStart(10, "0") + " 00000 n \n").join("");
pdf += `trailer\n<< /Size ${objs.length + 1} /Root ${catalogId} 0 R >>\nstartxref\n${xref}\n%%EOF\n`;
fs.writeFileSync(OUT, Buffer.from(pdf, "latin1"));

// ------- report
console.log(`config: ${CFG_SRC} (${cfg.name})`);
console.log(`sheet ${SHEET_X} x ${SHEET_Y}, corners R${CORNER_R} (auto max ${R_MAX.toFixed(1)}; square corner ${SQUARE_DIAG.toFixed(1)} mm past the ridge, rounded ${CORNER_DIAG.toFixed(1)}, sides ${BUDGET.toFixed(1)})`);
console.log(`wrap ${WRAP.toFixed(2)} mm, bag wall >= ${SLACK_LO.toFixed(1)} mm, worst floating ${FLOAT_X.toFixed(0)} x ${FLOAT_Y.toFixed(0)} mm (box ${BOX})`);
console.log(`holes: ${HOLES.map(h => `${h.id} (${h.x}, ${h.y}) Ø${h.d}`).join(", ")}; patch ${HAS_PATCH ? PATCH : "none"}; pad ${HAS_PAD ? `Ø${PAD_D} (${PAD_SRC})` : "none"}`);
console.log(SPEC_CHECK);
if (OUTLINE_CHECK) console.log(OUTLINE_CHECK);
if (OFFSET_CUT) console.log(`hand-cut stand-in: ${SHEET_X} x ${SHEET_Y} with R${HAND_R} corners, within ${HAND_DEV.toFixed(1)} mm of the cut`);
console.log(`tiles: ${TILES.length} (${T.nr} rows x ${T.nc} columns, ${T.rot ? "content turned 90° on the paper" : "portrait"}), overlap ${OVERLAP} mm, ` +
  `seam clearance: holes ${T.holeGap} mm, patches ${T.patchGap} mm (grid position ${T.tries} tried); ${REG.length} crosshairs; ${NPAGES} pages`);
if (T.holeGap < 0) console.log("WARNING: a seam crosses a hole: line its crosshairs up carefully");
console.log("wrote " + path.relative(ROOT, OUT));
