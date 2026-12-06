// tools/skirt_template.js: writes skirt_hole_template.pdf, an actual-size
// paper template for cutting the skirt holes (ENGINEERING_CHECK.md 9.3 step 7).
//
//   node tools/skirt_template.js
//
// Page 1 is the blower deck's OLD two-hole skirt, superseded on 2026-12-05 by
// the tied centre (six Ø28 holes round the screwed-on skirt_pad: skirt_cut_template.pdf,
// tools/skirt_cut_template.js).  Page 2 is the
// propeller deck (the backup): six holes, still current.  The centre of each page is cut
// out to the wear pad's size, so the template drops round the pad and
// centres itself on the bag.  US Letter, printed at actual size; a 100 mm
// bar and the 200 mm between the top and bottom holes check the scale both ways.
//
// No library: the PDF is written by hand (vector lines, the two built-in
// Helvetica fonts), so nothing needs installing.

const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
const OUT = path.join(ROOT, "skirt_hole_template.pdf");

// The pad size comes from the .scad, so the cut-out can't drift from the printed pad.
const scad = fs.readFileSync(path.join(ROOT, "hovercraft_parts.scad"), "utf8");
const padMatch = scad.match(/^WEAR_PAD_D\s*=\s*([\d.]+)\s*;/m);
if (!padMatch) throw new Error("WEAR_PAD_D not found in hovercraft_parts.scad");
const WEAR_PAD_D = Number(padMatch[1]);

// ------- knobs (mm)
const PAD_CLR   = 0.5;   // per side: the cut-out slips round the printed pad (its first layer spreads ~0.2-0.3)
const HOLE_R    = 100;   // hole centres from the bag's centre: "a ring just outside the pad, centres ~10 cm" (9.3 step 7)
const PATCH_MAX = 50;    // the tape patch the steps ask for is 4-5 cm square; it must not reach the pad's taped edge
const PAD_EDGE_CLR = 2;  // ...by at least this much
const TICK      = 5;     // centre ticks outside each hole, so the centre can be found again after the paper is cut:
                         // one pointing in to the centre and one each side, never outward (that runs off the page)
const PAGE_W    = 215.9; // US Letter
const PAGE_H    = 279.4;
const MARGIN    = 6.35;  // the widest common printer margin (1/4 in): everything drawn stays inside it
const LEAD      = 1.45;  // line spacing, as a multiple of the font size

const PAGES = [
  {
    // Superseded 2026-12-05: the race skirt is the tied centre (6 x Ø28 on r 95 round the screwed-on
    // skirt_pad, skirt_cfd/SKIRT_SPEC.md), cut from skirt_cut_template.pdf.  Kept so page 2 stays page 2 and the old skirt can be redone.
    title: "Blower: OLD 2-hole skirt (superseded)",
    holes: 2, d: 24, later: [26, 28], start: 90,   // the old layout: two holes, open toward 28 in steps
    extra: ["SUPERSEDED: the race skirt is the tied centre:",
            "6 x Ø28 round skirt_pad, skirt_cut_template.pdf."],
  },
  {
    title: "Propeller deck (backup)",
    holes: 6, d: 25, later: [], start: 90,          // 9.3 step 7: six ~25 for the propeller deck
    extra: ["Start at Ø25 and go bigger only if the float",
            "test says so."],
  },
];

// ------- geometry and checks
const MM_PER_PT = 25.4 / 72;
const HALF_W = PAGE_W / 2 - MARGIN;
const HALF_H = PAGE_H / 2 - MARGIN;
const padR = WEAR_PAD_D / 2 + PAD_CLR;

function holeCentres(p) {
  return Array.from({ length: p.holes }, (_, i) => {
    const a = (p.start + (i * 360) / p.holes) * Math.PI / 180;
    return [HOLE_R * Math.cos(a), HOLE_R * Math.sin(a)];
  });
}
function outerR(p) { return Math.max(p.d, ...p.later) / 2; }
// The three ticks round a hole at (x, y): [x0, y0, x1, y1] each.
function ticks(p, x, y) {
  const ro = outerR(p), ux = x / HOLE_R, uy = y / HOLE_R;
  return [[-ux, -uy], [-uy, ux], [uy, -ux]].map(([dx, dy]) =>
    [x + dx * (ro + 1), y + dy * (ro + 1), x + dx * (ro + TICK), y + dy * (ro + TICK)]);
}

function assert(ok, msg) { if (!ok) throw new Error("ASSERT: " + msg); }

// Text is laid out in blocks: [x, top y, font size pt, bold?, lines].
function blocks(p) {
  const steps1 = [
    "1. Check the bar at the bottom is 100 mm and the",
    "    top and bottom crosses are 200 mm apart.",
    "2. Cut out the centre circle on its line, and each",
    "    solid hole circle.",
    "3. Deck upside down, skirt and wear pad on. Drop",
    "    the template round the pad, FRONT arrow at the",
    "    skirt's FRONT mark. Tape its corners down.",
  ];
  const steps2 = [
    "4. Dot each hole's centre through the template,",
    "    then lift it off.",
    "5. Stick a 4-5 cm square of clear packing tape",
    "    centred on each dot. Lay the template back and",
    "    trace the solid circles onto the tape.",
    "6. Cut on the line, through tape and bag together.",
    "    The tape stops a hole tearing into a rip.",
    ...p.extra,
  ];
  return [
    { x: -HALF_W, y: HALF_H - 4.5, size: 12, bold: true, lines: ["AEOLUS SKIRT HOLES"] },
    { x: -HALF_W, y: HALF_H - 10, size: 9, bold: true, lines: [p.title] },
    { x: -HALF_W, y: HALF_H - 15, size: 8, bold: false, lines: [
      `${p.holes} holes, Ø${p.d} mm, centres ${HOLE_R} mm from the centre`,
      "PRINT AT ACTUAL SIZE (100 %), NOT \"FIT TO PAGE\"" ] },
    { x: 22, y: HALF_H - 3, size: 7.5, bold: false, lines: steps1 },
    { x: 22, y: -76, size: 7.5, bold: false, lines: steps2 },
    { x: -HALF_W, y: -108, size: 6.5, bold: false, lines: [
      "Made by tools/skirt_template.js from WEAR_PAD_D = " + WEAR_PAD_D,
      "in hovercraft_parts.scad and ENGINEERING_CHECK.md 9.3",
      "step 7. Page 1: old blower skirt. Page 2: propeller deck." ] },
  ];
}
// Helvetica averages about half an em a character (bold capitals ~0.7): a safe-side width.
function blockRect(b) {
  const em = b.size * MM_PER_PT;
  const w = Math.max(...b.lines.map(l => l.length)) * em * (b.bold ? 0.7 : 0.52);
  const h = em * (1 + LEAD * (b.lines.length - 1));
  return { x0: b.x, x1: b.x + w, y0: b.y - h + em * 0.8 - em, y1: b.y + em * 0.8 };
}
function rectHitsCircle(r, cx, cy, rad) {
  const nx = Math.min(Math.max(cx, r.x0), r.x1), ny = Math.min(Math.max(cy, r.y0), r.y1);
  return Math.hypot(nx - cx, ny - cy) < rad;
}

const FRONT = { x0: 72, x1: HALF_W - 1, y: 0 };
const BAR = { x0: -50, x1: 50, y: -HALF_H + 7 };

for (const p of PAGES) {
  const cs = holeCentres(p), ro = outerR(p);
  assert(HOLE_R - ro - padR >= 10, `${p.title}: largest hole edge ${(HOLE_R - ro - padR).toFixed(1)} mm from the pad cut-out (want >= 10)`);
  assert(HOLE_R - PATCH_MAX / 2 >= WEAR_PAD_D / 2 + PAD_EDGE_CLR, `${p.title}: a ${PATCH_MAX} mm tape patch reaches the wear pad`);
  for (const [x, y] of cs) {
    assert(Math.abs(x) + ro <= HALF_W && Math.abs(y) + ro <= HALF_H, `${p.title}: hole at (${x.toFixed(1)}, ${y.toFixed(1)}) outside the printable area`);
    for (const [, , tx, ty] of ticks(p, x, y)) assert(Math.abs(tx) <= HALF_W && Math.abs(ty) <= HALF_H, `${p.title}: a tick of the hole at (${x.toFixed(1)}, ${y.toFixed(1)}) runs off the printable area`);
    assert(!rectHitsCircle({ x0: FRONT.x0, x1: FRONT.x1, y0: -3, y1: 6 }, x, y, ro + TICK), `${p.title}: FRONT arrow hits a hole`);
    assert(!rectHitsCircle({ x0: BAR.x0, x1: BAR.x1, y0: BAR.y - 5, y1: BAR.y + 4 }, x, y, ro + TICK), `${p.title}: scale bar hits a hole`);
  }
  for (let i = 0; i < cs.length; i++) for (let j = i + 1; j < cs.length; j++)
    assert(Math.hypot(cs[i][0] - cs[j][0], cs[i][1] - cs[j][1]) > 2 * (ro + TICK), `${p.title}: holes ${i} and ${j} overlap`);
  for (const b of blocks(p)) {
    const r = blockRect(b);
    assert(r.x0 >= -HALF_W - 0.01 && r.x1 <= HALF_W && r.y0 >= -HALF_H && r.y1 <= HALF_H, `${p.title}: text "${b.lines[0]}" outside the printable area`);
    assert(!rectHitsCircle(r, 0, 0, padR), `${p.title}: text "${b.lines[0]}" overlaps the pad cut-out`);
    for (const [x, y] of cs) assert(!rectHitsCircle(r, x, y, ro + TICK), `${p.title}: text "${b.lines[0]}" overlaps a hole`);
    assert(!(r.x1 > FRONT.x0 && r.y0 < 6 && r.y1 > -3), `${p.title}: text "${b.lines[0]}" overlaps the FRONT arrow`);
    assert(!(r.x1 > BAR.x0 && r.x0 < BAR.x1 && r.y0 < BAR.y + 4), `${p.title}: text "${b.lines[0]}" overlaps the scale bar`);
  }
}

// ------- PDF drawing (user units = mm, origin at the page centre, y up)
const f = n => (Math.round(n * 1000) / 1000).toString();
function pdfStr(s) { return "(" + s.replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)") + ")"; }

function circle(cx, cy, r) {
  const k = 0.5523 * r;
  return [
    `${f(cx + r)} ${f(cy)} m`,
    `${f(cx + r)} ${f(cy + k)} ${f(cx + k)} ${f(cy + r)} ${f(cx)} ${f(cy + r)} c`,
    `${f(cx - k)} ${f(cy + r)} ${f(cx - r)} ${f(cy + k)} ${f(cx - r)} ${f(cy)} c`,
    `${f(cx - r)} ${f(cy - k)} ${f(cx - k)} ${f(cy - r)} ${f(cx)} ${f(cy - r)} c`,
    `${f(cx + k)} ${f(cy - r)} ${f(cx + r)} ${f(cy - k)} ${f(cx + r)} ${f(cy)} c`,
    "S",
  ].join("\n");
}
const line = (x0, y0, x1, y1) => `${f(x0)} ${f(y0)} m ${f(x1)} ${f(y1)} l S`;
const pen = (w, grey, dash) => `${f(w)} w ${f(grey)} G ${dash ? `[${dash.map(f).join(" ")}] 0 d` : "[] 0 d"}`;
function text(x, y, size, bold, s) {
  return `BT /${bold ? "F2" : "F1"} ${f(size * MM_PER_PT)} Tf ${f(x)} ${f(y)} Td ${pdfStr(s)} Tj ET`;
}

function pageContent(p) {
  const out = [];
  const s = 72 / 25.4;
  out.push(`${f(s)} 0 0 ${f(s)} ${f(PAGE_W / 2 * s)} ${f(PAGE_H / 2 * s)} cm`, "1 J 1 j", "0 g");

  // Pad cut-out.
  out.push(pen(0.35, 0), circle(0, 0, padR));
  out.push(pen(0.15, 0.5), line(-8, 0, 8, 0), line(0, -8, 0, 8));
  out.push(text(-11, 22, 11, true, "CUT OUT"));
  out.push(text(-27, 15, 8, false, `the ${WEAR_PAD_D / 10} cm wear pad drops in here`));
  out.push(text(-15, -20, 7, false, "centre of the bag"));

  // Holes: solid = cut now, dashed = later sizes, ticks to re-find the centre.
  for (const [x, y] of holeCentres(p)) {
    for (const d of p.later) out.push(pen(0.2, 0.45, [1.5, 1.2]), circle(x, y, d / 2));
    out.push(pen(0.4, 0), circle(x, y, p.d / 2));
    out.push(pen(0.15, 0.4), line(x - p.d / 2 + 2, y, x + p.d / 2 - 2, y), line(x, y - p.d / 2 + 2, x, y + p.d / 2 - 2));
    out.push(pen(0.25, 0), ...ticks(p, x, y).map(t => line(...t)));
  }

  // FRONT arrow.
  out.push(pen(0.5, 0), line(FRONT.x0, 0, FRONT.x1 - 3, 0));
  out.push(`${f(FRONT.x1)} 0 m ${f(FRONT.x1 - 4)} 1.8 l ${f(FRONT.x1 - 4)} -1.8 l h f`);
  out.push(text(FRONT.x0 + 1, 2.2, 9, true, "FRONT"));

  // 100 mm scale bar, ticks every 10.
  out.push(pen(0.3, 0), line(BAR.x0, BAR.y, BAR.x1, BAR.y));
  for (let x = BAR.x0; x <= BAR.x1 + 0.01; x += 10) out.push(line(x, BAR.y, x, BAR.y + ((x === BAR.x0 || x >= BAR.x1 - 0.01) ? 4 : 2)));
  out.push(text(-17, BAR.y - 4.2, 7, false, "100 mm: check with a ruler"));

  for (const b of blocks(p)) b.lines.forEach((l, i) => out.push(text(b.x, b.y - i * b.size * MM_PER_PT * LEAD, b.size, b.bold, l)));
  return out.join("\n");
}

// ------- PDF file
const objs = [];
const add = body => { objs.push(body); return objs.length; };
const catalogId = add(null), pagesId = add(null);
const f1 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>");
const f2 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>");
const pageIds = [];
for (const p of PAGES) {
  const content = Buffer.from(pageContent(p), "latin1");
  const cId = add(`<< /Length ${content.length} >>\nstream\n${content.toString("latin1")}\nendstream`);
  pageIds.push(add(`<< /Type /Page /Parent ${pagesId} 0 R /MediaBox [0 0 ${f(PAGE_W * 72 / 25.4)} ${f(PAGE_H * 72 / 25.4)}] ` +
    `/Resources << /Font << /F1 ${f1} 0 R /F2 ${f2} 0 R >> >> /Contents ${cId} 0 R >>`));
}
objs[catalogId - 1] = `<< /Type /Catalog /Pages ${pagesId} 0 R /ViewerPreferences << /PrintScaling /None >> >>`;
objs[pagesId - 1] = `<< /Type /Pages /Kids [${pageIds.map(i => `${i} 0 R`).join(" ")}] /Count ${pageIds.length} >>`;

let pdf = "%PDF-1.4\n%\xe2\xe3\xcf\xd3\n";
const offsets = [];
objs.forEach((body, i) => { offsets.push(Buffer.byteLength(pdf, "latin1")); pdf += `${i + 1} 0 obj\n${body}\nendobj\n`; });
const xref = Buffer.byteLength(pdf, "latin1");
pdf += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + offsets.map(o => String(o).padStart(10, "0") + " 00000 n \n").join("");
pdf += `trailer\n<< /Size ${objs.length + 1} /Root ${catalogId} 0 R >>\nstartxref\n${xref}\n%%EOF\n`;
fs.writeFileSync(OUT, Buffer.from(pdf, "latin1"));

for (const p of PAGES)
  console.log(`${p.title}: ${p.holes} x Ø${p.d}${p.later.length ? ` (later ${p.later.join(", ")})` : ""} on R${HOLE_R}, pad cut-out Ø${2 * padR}, hole edge ${(HOLE_R - outerR(p) - padR).toFixed(1)} mm clear of the pad`);
console.log("wrote " + path.relative(ROOT, OUT));
