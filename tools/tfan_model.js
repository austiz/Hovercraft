// Thrust-fan model: what a 92 x 38 case fan standing on the deck does for
// the run time, and how the ten swiss-cheese inlet cards (1 to 10:
// tfan_cards, tfan_cards_b, tfan_cards_c) throttle it.
//
//   node tools/tfan_model.js [--v 12] [--pmax 250] [--qmax 118] [--m 2.73] [--outopen 0.8]
//       [--shrink 0]   printed holes come out this much smaller than drawn, mm
//       [--pick 10] [--slow 18] [--fast 6]
//                      print n hole sizes whose timed runs are evenly spaced
//                      from --slow to --fast seconds (or to the fastest the
//                      biggest hole can do), as a TF_CARD_SET line
//       [--fit 1:17.9,4:14.1,7:10.2,10:6.6,none:5.9]
//                      AFTER TESTING: the times you measured (card:seconds,
//                      "none" = no card).  Fits the fan's shut-off pressure
//                      and the holes' shrink to them, then prints the
//                      TF_CARD_SET that spaces the ten cards evenly on YOUR
//                      craft.  Use the real mass (--m) and at least three
//                      cards, a slow, a middle and a fast one
//       [--shutter]    also print the old shutter cards' table (superseded)
//
//   --v     volts at the fan: it has its own 12 V pack, so ~12 (use 10.4 if it
//           ever shares the lift motor's pack; ENGINEERING_CHECK 5.3)
//   --pmax  fan shut-off pressure at 12 V, Pa (Wathai 92x38 5800 rpm: not
//           published; comparable 92x38 server fans ~250)
//   --qmax  free-air flow at 12 V, CFM (listing: 118)
//   --m     craft mass, kg (ENGINEERING_CHECK 5.1 + the fan)
//   --outopen  how much of the blade annulus the outlet's finger guard leaves
//           open (0.8 = 6.5 mm slots between 1.6 mm bars; 1 = no guard)
//
// Fan line: straight from (0, pmax) to (qmax, 0), scaled by V (flow) and
// V^2 (pressure).  A swiss-cheese card stands in front of the inlet: N round
// holes of diameter d over the blade annulus (the same N on every card, on
// the honeycomb lattice of the SCAD's tf_ch_pts()), together an orifice
// (Cd 0.62) the fan has to pull its whole flow through.  The edge rows of
// holes run up to TF_CH_OVER over the hub or past the guard's window; only
// the part of a hole between the two counts here.
// The card lies on tfan_guard's front plate, a honeycomb on the same
// lattice, so each hole looks into its own cell and the guard hides none of
// it; with NO card the inlet is that honeycomb alone.  (The old shutter
// cards left a window of height h open on one side of the TF_WIN_D circle:
// --shutter.)  The jet leaves the
// outlet (annulus between the frame opening and the hub) at Q / A_out, so
// thrust = rho * Q^2 / A_out.  Run time from rest over 1.85 m: t = sqrt(2 s m / F);
// the race start (skirt front on the line, dowel 19.6 mm behind it, timing from
// the dowel: ENGINEERING_CHECK 5.5) makes the timed run RUNIN x that, at every TT.
// Everything here is an estimate to pick the first card set from; the
// track calibration replaces it.
const args = Object.fromEntries(process.argv.slice(2).join(" ").split("--").filter(Boolean)
    .map(s => { const [k, v] = s.trim().split(/\s+/); return [k, v === undefined ? true : Number(v)]; }));
const V = args.v ?? 12, QMAX12 = args.qmax ?? 118, M = args.m ?? 2.73;
let PMAX12 = args.pmax ?? 250;                      // the fit changes it
let SHRINK = args.shrink ?? 0;                      // drawn hole - printed hole, mm (the fit changes it)
const fitArg = (() => { const i = process.argv.indexOf("--fit"); return i > 0 ? String(process.argv[i + 1]) : null; })();
const RHO = 1.2, CD = 0.62, S = 1.85, DOWEL_BACK = 0.025;
const RUNIN = Math.sqrt(1 + DOWEL_BACK / S) - Math.sqrt(DOWEL_BACK / S);   // ~0.89 (ruler 2.5 cm line-to-dowel, ENGINEERING_CHECK 5.5)
const WIN_D = 88, OPEN_D = 86, HUB_D = 38;         // TF_WIN_D, TF_OPEN_D, TF_HUB_D in the SCAD
const BARS_OPEN = args.outopen ?? 0.8;              // the OUTLET's slotted guard window: 6.5 slots, 1.6 bars
const CH_MAX = 6.5, CH_MIN = 2, CH_WEB = 1.2, CH_OVER = 2;      // TF_CH_MAX, _MIN, _WEB, _OVER
const BG_FIT = 0.3, TG_RIM = 1.2;                   // the guard plate's fit in its scallop, and its rim
const CARD_SET = [3.28, 3.42, 3.58, 3.78, 4.01, 4.28, 4.62, 5.05, 5.64, 6.5];   // TF_CARD_SET: card n is CARD_SET[n - 1]
const D_STEP = 0.01;                                // hole sizes are given to this, mm

// the cards' hole centres, as tf_ch_pts() in the SCAD: the honeycomb lattice
// (pitch CH_MAX + CH_WEB, one point on the fan's axis) over the blade annulus
// and CH_OVER past it.  Each entry is a centre's radius
const PITCH = CH_MAX + CH_WEB;
const R0 = HUB_D / 2 - CH_OVER + CH_MAX / 2, R1 = OPEN_D / 2 + CH_OVER - CH_MAX / 2;
function lattice() {
    const n = Math.ceil(R1 / PITCH) + 1, pts = [];
    for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) {
        const r = Math.hypot(PITCH * Math.cos(Math.PI / 6) * i, PITCH * (j + i / 2));
        if (r >= R0 && r <= R1) pts.push(r);
    }
    return pts;
}
const PTS = lattice(), HOLES = PTS.length;
// what the air can use: between the hub and the guard's honeycomb window
const COMB_D = Math.min(WIN_D - 2 * BG_FIT - 2 * TG_RIM, OPEN_D);
// the part of a d mm hole centred at radius r that lies between the two
// (counted on a fine grid: the edge rows are circles cut by a circle)
function holePart(r, d) {
    if (r - d / 2 >= HUB_D / 2 && r + d / 2 <= COMB_D / 2) return Math.PI * d * d / 4;
    const n = 80, h = d / n; let a = 0;
    for (let u = 0; u < n; u++) for (let v = 0; v < n; v++) {
        const x = -d / 2 + (u + 0.5) * h, y = -d / 2 + (v + 0.5) * h;
        if (x * x + y * y > d * d / 4) continue;
        const rr = Math.hypot(r + x, y);
        if (rr >= HUB_D / 2 && rr <= COMB_D / 2) a += h * h;
    }
    return a;
}
const areaCache = new Map();
const holeArea = d => {                             // mm^2
    const k = Math.round(d * 1000);
    if (!areaCache.has(k)) areaCache.set(k, d <= 0 ? 0 : PTS.reduce((s, r) => s + holePart(r, d), 0));
    return areaCache.get(k);
};
// no card: the guard's honeycomb over the blade annulus (cells CH_MAX across
// the flats, CH_WEB walls: (CH_MAX / PITCH)^2 of it is open)
const combArea = (CH_MAX / PITCH) ** 2 * Math.PI / 4 * (COMB_D ** 2 - HUB_D ** 2);

let pmax = PMAX12 * (V / 12) ** 2;
const qmax = QMAX12 * 0.000471947 * (V / 12);      // CFM -> m^3/s
const aOut = Math.PI / 4 * (OPEN_D ** 2 - HUB_D ** 2) * 1e-6 * BARS_OPEN;

// open area of the window below a chord h above its bottom (circular segment)
function segment(h, d) {
    const r = d / 2; if (h <= 0) return 0; if (h >= d) return Math.PI * r * r;
    const c = r - h; return r * r * Math.acos(c / r) - c * Math.sqrt(r * r - c * c);
}
// flow where the fan line meets the orifice curve: pmax (1 - Q/qmax) = 0.5 rho (Q / (Cd A))^2
function flow(aMm2) {
    if (aMm2 <= 0) return 0;
    const k = 0.5 * RHO / (CD * aMm2 * 1e-6) ** 2;   // Pa per (m^3/s)^2
    const b = pmax / qmax;
    return (-b + Math.sqrt(b * b + 4 * k * pmax)) / (2 * k);
}
const thrust = q => RHO * q * q / aOut;
const time = f => Math.sqrt(2 * S * M / f);
// window area left open below a card of height h (the hub blocks its middle)
const area = h => segment(h, WIN_D) * BARS_OPEN - Math.max(0, segment(h - (WIN_D - HUB_D) / 2, HUB_D)) * BARS_OPEN;

const qOpen = flow(combArea), fOpen = thrust(qOpen);
console.log(`fan at ${V} V: shut-off ${pmax.toFixed(0)} Pa, free air ${(qmax * 1000).toFixed(1)} L/s, ` +
            `jet area ${(aOut * 1e4).toFixed(1)} cm^2; no card, the guard's honeycomb alone (${(combArea / 100).toFixed(1)} cm^2): ${(qOpen * 1000).toFixed(1)} L/s, ` +
            `${fOpen.toFixed(2)} N -> ${time(fOpen).toFixed(1)} s standing, ${(RUNIN * time(fOpen)).toFixed(1)} s timed from the race start (needs 6-18 s)`);
console.log(`(the fan alone in free air would make ${thrust(qmax).toFixed(2)} N; the guard is always in front of it, so that is not reachable on the craft)`);
const row = (name, a) => {
    const q = flow(a), f = thrust(q);
    return `${name.padStart(10)}  ${(a / 100).toFixed(1).padStart(11)}  ${(q * 1000).toFixed(1).padStart(8)}  ${f.toFixed(3).padStart(8)}  ${(f > 0 ? time(f).toFixed(1) : "-").padStart(10)}  ${(f > 0 ? (RUNIN * time(f)).toFixed(1) : "-").padStart(7)}`;
};
// timed run with a card drawn with d mm holes (they print SHRINK smaller); d = null is no card
const timed = d => RUNIN * time(thrust(flow(d === null ? combArea : holeArea(d - SHRINK))));

// n drawn hole sizes whose timed runs are evenly spaced from `slow` seconds
// down to `fast` (or to what the biggest hole can do, if that is slower)
function pick(n, slow, fast) {
    const tMin = timed(CH_MAX), tMax = timed(CH_MIN);
    const t0 = Math.min(slow, tMax), t1 = Math.max(fast, tMin), out = [];
    for (let i = 0; i < n; i++) {
        const target = t0 + (t1 - t0) * i / (n - 1);
        let lo = CH_MIN, hi = CH_MAX;
        for (let k = 0; k < 50; k++) { const m = (lo + hi) / 2; if (timed(m) > target) lo = m; else hi = m; }
        out.push(Math.min(CH_MAX, Math.round(hi / D_STEP) * D_STEP));
    }
    return { set: out.map(d => +d.toFixed(2)), t0, t1, clippedSlow: slow > tMax, clippedFast: fast < tMin };
}
function printPick(n, slow, fast) {
    const r = pick(n, slow, fast);
    console.log(`\n${n} cards with even steps in timed run, ${r.t0.toFixed(1)} s down to ${r.t1.toFixed(1)} s (${((r.t0 - r.t1) / (n - 1)).toFixed(2)} s a card):`);
    console.log("  card   " + r.set.map((_, i) => String(i + 1).padStart(5)).join(""));
    console.log("  holes  " + r.set.map(d => d.toFixed(2).padStart(5)).join("") + "  mm");
    console.log("  timed  " + r.set.map(d => timed(d).toFixed(1).padStart(5)).join("") + "  s");
    if (r.clippedFast) console.log(`  (a ${fast} s run is faster than the biggest hole, ${CH_MAX} mm, can do: card ${n} is that hole; no card gives ${timed(null).toFixed(1)} s)`);
    if (r.clippedSlow) console.log(`  (a ${slow} s run needs holes under ${CH_MIN} mm: card 1 is ${CH_MIN} mm)`);
    console.log(`  TF_CARD_SET = [${r.set.join(", ")}];`);
}

console.log(`\nswiss-cheese cards: ${HOLES} holes on the guard's honeycomb lattice (pitch ${PITCH}, centres r ${Math.min(...PTS).toFixed(1)} to ${Math.max(...PTS).toFixed(1)}), ` +
            `${CH_MIN} to ${CH_MAX} mm; cards are numbered 1 (slowest) to ${CARD_SET.length} (fastest)` + (SHRINK ? `; holes print ${SHRINK} mm small` : ""));
console.log("      card  holes cm^2  flow L/s  thrust N  standing s  timed s");
CARD_SET.forEach((d, i) => console.log(row(`${i + 1} (${d.toFixed(2)})`, holeArea(d - SHRINK))));
console.log(`  step between cards: ${CARD_SET.slice(1).map((d, i) => (timed(CARD_SET[i]) - timed(d)).toFixed(1)).join(", ")} s`);

if (fitArg) {
    // measured timed runs -> the fan's shut-off pressure and the holes' shrink
    const meas = fitArg.split(",").map(x => x.split(":")).map(([k, t]) => ({ k, n: k === "none" ? null : Number(k), t: Number(t) }));
    for (const m of meas)
        if (!(m.t > 0) || (m.n !== null && !(m.n >= 1 && m.n <= CARD_SET.length)))
            { console.error(`--fit: cannot read "${m.k}:${m.t}" (card 1 to ${CARD_SET.length} or none, then seconds)`); process.exit(1); }
    const cards = meas.filter(m => m.n !== null).length;
    const shrinks = cards >= 2 ? Array.from({ length: 51 }, (_, i) => -0.2 + 0.02 * i) : [SHRINK];
    let best = { err: Infinity };
    for (const sh of shrinks) {
        if (meas.some(m => m.n !== null && CARD_SET[m.n - 1] - sh <= 0.5)) continue;
        SHRINK = sh;
        for (let j = 0; j <= 120; j++) {
            PMAX12 = 40 * Math.pow(1000 / 40, j / 120); pmax = PMAX12 * (V / 12) ** 2;
            const err = meas.reduce((s, m) => s + Math.log(timed(m.n === null ? null : CARD_SET[m.n - 1]) / m.t) ** 2, 0);
            if (err < best.err) best = { err, sh, p: PMAX12 };
        }
    }
    SHRINK = best.sh; PMAX12 = best.p; pmax = PMAX12 * (V / 12) ** 2;
    console.log(`\nfit to ${meas.length} measured runs (m = ${M} kg, ${V} V): shut-off ${PMAX12.toFixed(0)} Pa, holes ${SHRINK >= 0 ? SHRINK.toFixed(2) + " mm smaller" : (-SHRINK).toFixed(2) + " mm bigger"} than drawn; ` +
                `off by ${(100 * Math.sqrt(best.err / meas.length)).toFixed(1)} % rms.  (These two only shape the curve through your times; they are not measurements of the fan.)`);
    console.log("      card  measured s  fitted s");
    for (const m of meas) console.log(`${m.k.padStart(10)}  ${m.t.toFixed(1).padStart(10)}  ${timed(m.n === null ? null : CARD_SET[m.n - 1]).toFixed(1).padStart(8)}`);
    if (cards < 3) console.log("  (fewer than three cards: the curve is only pinned at one end; time a slow, a middle and a fast card)");
    console.log(`  with the cards as they are now: ${CARD_SET.map(d => timed(d).toFixed(1)).join(", ")} s; no card ${timed(null).toFixed(1)} s`);
    printPick(args.pick > 1 ? args.pick : CARD_SET.length, args.slow ?? 18, args.fast ?? 6);
    console.log("  Put that line in hovercraft_parts.scad (and CARD_SET here), re-export the three card plates and reprint.");
} else if (args.pick) {
    printPick(args.pick === true ? CARD_SET.length : args.pick, args.slow ?? 18, args.fast ?? 6);
}

if (args.shutter) {
    console.log("\nold shutter cards (superseded 2026-12-05): a window h mm high left open on one side");
    console.log("card h (mm)  window cm^2  flow L/s  thrust N  standing s  timed s");
    for (const h of [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70, 88]) console.log(row(String(h), area(h)));
}
