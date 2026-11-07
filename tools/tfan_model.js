// Thrust-fan model: what a 92 x 38 case fan standing on the deck does for
// the run time, and how the inlet shutter cards (tfan_cards) throttle it.
//
//   node tools/tfan_model.js [--v 12] [--pmax 250] [--qmax 118] [--m 2.73]
//
//   --v     volts at the fan: it has its own 12 V pack, so ~12 (use 10.4 if it
//           ever shares the lift motor's pack; ENGINEERING_CHECK 5.3)
//   --pmax  fan shut-off pressure at 12 V, Pa (Wathai 92x38 5800 rpm: not
//           published; comparable 92x38 server fans ~250)
//   --qmax  free-air flow at 12 V, CFM (listing: 118)
//   --m     craft mass, kg (ENGINEERING_CHECK 5.1 + the fan)
//
// Fan line: straight from (0, pmax) to (qmax, 0), scaled by V (flow) and
// V^2 (pressure).  A card hanging in front of the inlet leaves a window of
// height h open at the bottom of the TF_WIN_D circle; it is an orifice
// (Cd 0.62) the fan has to pull its whole flow through.  The jet leaves the
// outlet (annulus between the frame opening and the hub) at Q / A_out, so
// thrust = rho * Q^2 / A_out.  Run time from rest over 1.85 m: t = sqrt(2 s m / F);
// the race start (skirt front on the line, dowel 19.6 mm behind it, timing from
// the dowel: ENGINEERING_CHECK 5.5) makes the timed run RUNIN x that, at every TT.
// Everything here is an estimate to pick the first card set from; the
// track calibration replaces it.
const args = Object.fromEntries(process.argv.slice(2).join(" ").split("--").filter(Boolean)
    .map(s => { const [k, v] = s.trim().split(/\s+/); return [k, v === undefined ? true : Number(v)]; }));
const V = args.v ?? 12, PMAX12 = args.pmax ?? 250, QMAX12 = args.qmax ?? 118, M = args.m ?? 2.73;
const RHO = 1.2, CD = 0.62, S = 1.85, DOWEL_BACK = 0.025;
const RUNIN = Math.sqrt(1 + DOWEL_BACK / S) - Math.sqrt(DOWEL_BACK / S);   // ~0.89 (ruler 2.5 cm line-to-dowel, ENGINEERING_CHECK 5.5)
const WIN_D = 88, OPEN_D = 86, HUB_D = 38;         // TF_WIN_D, TF_OPEN_D, TF_HUB_D in the SCAD
const BARS_OPEN = 0.8;                              // slotted guard window: 6.5 slots, 1.6 bars

const pmax = PMAX12 * (V / 12) ** 2;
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

const qOpen = flow(area(WIN_D)), fOpen = thrust(qOpen);
console.log(`fan at ${V} V: shut-off ${pmax.toFixed(0)} Pa, free air ${(qmax * 1000).toFixed(1)} L/s, ` +
            `jet area ${(aOut * 1e4).toFixed(1)} cm^2; open window, no card: ${(qOpen * 1000).toFixed(1)} L/s, ` +
            `${fOpen.toFixed(2)} N -> ${time(fOpen).toFixed(1)} s standing, ${(RUNIN * time(fOpen)).toFixed(1)} s timed from the race start (needs 6-18 s)`);
console.log(`(the fan alone in free air would make ${thrust(qmax).toFixed(2)} N; the guard window is always in front of it, so that is not reachable on the craft)`);
console.log("card h (mm)  window cm^2  flow L/s  thrust N  standing s  timed s");
for (const h of [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70, 88]) {
    const a = area(h);
    const q = flow(a), f = thrust(q);
    console.log(`${String(h).padStart(10)}  ${(a / 100).toFixed(1).padStart(11)}  ${(q * 1000).toFixed(1).padStart(8)}  ${f.toFixed(3).padStart(8)}  ${(f > 0 ? time(f).toFixed(1) : "-").padStart(10)}  ${(f > 0 ? (RUNIN * time(f)).toFixed(1) : "-").padStart(7)}`);
}
