# Taped pillow skirt: first-principles physics

Independent derivation (no use of `tools/cushion_sim.py` or `ENGINEERING_CHECK.md`).
Companion script: `first_principles_model.py` (same folder). Run
`python first_principles_model.py --sealed-only` (~10 s) or without the flag for the full
branch scan (~10 min). Date 2026-12-05.

**Setup.**
- Deck: 330 × 320 mm with sides bowed out by 5 mm. Equivalent circle of the same area:
  R_a = √(A/π) = 181.4 mm.
- Sheet: 48 × 47 cm, taped 1 cm in. The free meridian length from the centre to the lip is
  L ≈ R_a + 65 mm = 246.4 mm.
- Film: LDPE, 76 µm, 920 kg/m³, so w_f = 0.69 Pa.
- Pad: PLA, 140 mm across × 0.48 mm, so w_p = 5.84 Pa.
- Holes: 2 × 24 mm at r_h = 100 mm.
- Weight: W = 26.8 N.
- Fan: p_b = 1020 (V/12)² (1 − Q/(28.5 L/s · V/12)) − kQ², with k = 8 Pa/(13 L/s)², p ∝ V² and Q ∝ V.

## 1. Where the film is flat, and its pressure

The film is thin (bending stiffness negligible) and almost inextensible:
E t ≈ 180 MPa × 76 µm = 13.7 kN/m, against tensions of 60–115 N/m, so the strain is under 1 %.

**Normal balance** along the meridian (arc length s, slope φ, meridional tension T_m, hoop tension T_h):

    T_m dφ/ds = p_above − p_below + w_f cos φ − T_h sin φ / r          (1)
    d(r T_m)/ds = T_h cos φ                                          (2)

The hoop tension follows tension-field theory. Hoop shortening g = (s − r)/s past
g_sw = T(1 − ν²)/(E t) wrinkles the film and T_h → 0 (ref [5]). In the flattened region
s − r ≈ 0, so T_h ≈ T_m = T and the film is isotropic.

**Under the film near the floor**, p_above = p_b (bag) and p_below = p_f (film pressure). With
the gap h(r) and |h'| ≪ 1:

    (1/r)(r T h')' = p_b − p_f(r) + w_f          (3)

With T ~ 100 N/m, a small net load needs only a tiny curvature. In numbers:
**1 Pa of net load over a disc r = 0.12 m bends the film by only Δh = q r²/(4T) ≈ 0.04 mm.**

So wherever the film is within a millimetre of the floor and pressurised from below,
**p_f = p_b to within a few Pa**. The film is a pressure sensor at the Pa level. The net load
q = p_b − p_f + w_f ≥ 0 everywhere except at jet stagnation points. Then (r h')' ≥ 0, so h
never decreases outward. **The minimum gap is at the centre (the pad), not at the hem.**

The flat region is the footprint: a disc out to r_f ≈ √(W/πp_b), with a gap under ~0.5 mm.
Outside it the film peels up within ~10 mm (r(h = 1 mm) − r_f ≈ 6–9 mm in the model) into a
torus bulge whose top is about 95 mm above the floor.

## 2. What carries the weight

Take a vertical force balance on the deck plus the bag. The air above the film pushes down
on the deck with p_b over its area, and the film pulls the lip.

Exact balance on the film plus the payload:

    W = ∫ p_f dA  (under the footprint) + F_contact          (4)

Because p_f ≈ p_b inside and p_f → 0 a few mm outside:

    A_footprint ≈ (W − F_contact) / p_b         (tyre / balloon law)      (5)

| V | p_b (shut-off, Pa) | √(W/πp_b) | model contact radius at rest |
|---|---|---|---|
| 12.2 | 1054 | 90.0 mm | 89.8 mm |
| 11.0 | 857 | 99.8 mm | 99.6 mm |
| 9.9 | 694 | 110.9 mm | 110.6 mm |

Validity: it holds for any membrane with T·κ ≪ p_b, and here T/R_c ≈ 100/0.09 ≈ 1.1 kPa
applies only in the bulge, not in the flat. The full axisymmetric solve reproduces (5) to
0.3 %.

The **lumped model's "cushion = W / A_deck"** (238 Pa over 0.1124 m²) is not a state the film
can be in. A film at 238 Pa under a 1000 Pa bag would need a curvature of
(p_b − p_c)/T ≈ 8 m⁻¹ over the whole footprint. That is a bowl Δh = q r²/(4T) ≈ 27 mm deep
at r = 0.12 m, and the pad and film would hit the floor long before that.

## 3. Holes relative to the footprint, and the valve question

r_f ≈ 90–111 mm over the battery's range, while the holes span r = 88–112 mm. So **the hole
ring sits exactly on the footprint edge.** That is not a coincidence of this design: any
hole ring you place ends up near the footprint edge, because the footprint is set by p_b and
not by the holes.

**Is it a self-regulating valve?** Partly, in the nozzle-flapper sense:

- The film around each hole is the valve seat. If the inner region loses pressure, more of the
  film presses down (5), r_f grows and covers more of each hole, so the hole closes.
- That is a **positive** feedback on contact (less flow → bigger patch → less flow), not a
  restoring one.
- The axisymmetric model with smeared holes finds that the inner region (r < r_h) is fed only
  through the curtain A_c = N π d h_h. At h_h ≈ 0.2–0.45 mm that curtain is 30–70 mm² against
  905 mm² of hole. The curtain, not the hole, sets the loss.

**Two discrete holes versus a ring.** Use the Green's function of the Reynolds operator in a
uniform gap. The centre pressure from N point sources on r_h equals the ring-source value, so
the centre is not a dead end. But each hole edge sits higher by a spreading term:

    Δp_spread = 6 μ (Q/N) ln(R_s/a) / (π h³),   R_s = 2π r_h / (4N) = 79 mm, a = 12 mm   (6)

At h = 0.2 mm this is ~ 40 Pa per L/s. It is included in the "full" hole law.

## 4. What sets the leakage gap and the flow

The leak path is the film/floor gap just outside the hole ring, **not the hem**. Its length
is the peel-up zone, ℓ ~ √(R_c h) ≈ √(0.09 × 0.3e-3) ≈ 5 mm. In the lubrication limit:

    Q = (π r h³ / 6μ) (−dp/dr)            (Reynolds, Re_h·h/ℓ ≪ 1)         (7)
    h ~ (12 μ q R_c^½ / p_b)^(2/5)          (elastohydrodynamic-type seal scaling; constant unverified)

Here q = Q/(2π r_h). In the inertial limit:

    h ≈ Q / (C_d 2π r_h √(2 p_c/ρ))        (orifice at the seal)             (8)

The film then **chooses** h so that the hole curtain loss plus the seal loss equals p_b − 0.
The fan line closes the loop. Measured from the model at 12.2 V:

| quantity | value | comment |
|---|---|---|
| Re_h = ρQ/(2π r_h μ) | 90–630 | 0.9–6 L/s |
| reduced Re = Re_h·h/ℓ | 3–40 | **lubrication alone is marginal** |
| U in the seal gap | 4–47 m/s | |
| U through the hole curtain | 16–196 m/s | 196 m/s is unphysical → orifice-only law is wrong at sub-mm gaps |
| inertial estimate (8), 6 L/s, 766 Pa | h ≈ 0.43 mm | |

## 5. Verdict on the lumped model

The lumped model: "cushion = W/A_fixed; bag = cushion + hole orifice drop; hem gap from
Bernoulli". It predicts a hem gap of 0.57–0.80 mm.

**It is wrong in kind, not just in degree:**

| | lumped | first principles |
|---|---|---|
| loaded area | 0.1124 m² (deck) | 0.026–0.032 m² (W/p_b), r ≈ 90–111 mm |
| footprint pressure | 238 Pa | ≈ p_b, 690–1050 Pa (×3–4.4) |
| where the seal is | hem, perimeter 1.38 m | hole ring / footprint edge, perimeter ≈ 0.63 m (circle) to 0.72 m (square-ish) |
| seal gap | 0.57–0.80 mm | 0.17–0.45 mm at the ring, rising to 1 mm 6–9 mm further out |
| flow | ~ 12 L/s (Cd 0.62 × 1.38 m × 0.7 mm × 20 m/s) | 0.9–2.8 L/s (curtain and full laws); ≤ 6–7 L/s even with ideal holes |
| centre | floating on 238 Pa | **on the floor**, unless the hole loss is < δ_max (§7) |

Error factors:
- Gap value: ×1.5–4 too large, and at the wrong place (the 1.38 m hem has ~0 Pa under it).
- Flow: ×2–14 too large.
- "Floats": a qualitative error. The pad carries 1.4 N with ideal holes, 21–26 N with the
  curtain loss included, and the whole craft at 11 V and below.

## 6. What restores pitch and roll

The footprint is a constant-pressure (≈ p_b) area. Tilt the deck by α: the lip on the low side
drops by R_a α, the bulge there flattens, and r_f moves out on that side; the high side does
the reverse. Using the plane-strain circular-arc bulge (r_f + R_c θ = L, R_a − r_f = R_c sin θ,
H = R_c(1 − cos θ)):

    M = p_b π r_f² · R_a |dr_f/dH| · α,    GM_ring = R_a |dr_f/dH|          (9)

| V / state | dr_f/dH | GM above lip plane |
|---|---|---|
| 12.2, ring law | −2.07 | 376 mm |
| 12.2, full law | −2.11 | 382 mm |

The centre of mass sits about 4–6 cm above the lip (unverified from the mass budget). **Pitch
and roll are stable with a large margin.** The restoring moment comes from the footprint
sliding, not from cushion pressure differences. Air-flow effects are second order.

**Deck height.** H_a ≈ 89–98 mm (lip bottom above the floor) and the bulge maximum is at
r ≈ 184 mm against R_a = 181.4 mm. The workshop says the pillow is "about 3 to 4 cm deep"
(ref [12]). **Measure the floating deck height: it is the cheapest test of this model.** A
much lower deck means the sheet excess is smaller than 65 mm, or the film stretches.

## 7. Failure modes

**(a) Centre sitting / pad drag (the dominant one).** The inner region can float with the pad
clear only if

    δ = p_b − p_c < δ_max = 4 T h_h/(r_h² − r_p²) − w_f − 2 w_p r_p² ln(r_h/r_p)/(r_h² − r_p²)   (10)

| T (N/m) | h_h 0.2 mm | 0.4 mm | 1.0 mm |
|---|---|---|---|
| 60 | 4.7 Pa | 14.1 Pa | |
| 80 | 7.9 Pa | 20.4 Pa | 58.1 Pa |
| 100 | | 26.7 Pa | |

The orifice-only loss through 2 × 24 mm (905 mm², Cd 0.62) is 17 / 69 / 154 Pa at
3 / 6 / 9 L/s. **That already exceeds δ_max, so the pad and centre touch the floor.** The
curtain loss makes it far worse.

Model results at 12.2 V:

| hole law | Q (L/s) | p_b | p_c | F_c | drag ×μ 0.3 (unverified μ) |
|---|---|---|---|---|---|
| orifice (bound) | 6.0 | 834 | 766 | 1.4 N | 0.42 N |
| ring curtain | 2.80 | 952 | 168 | 21.3 N | 6.4 N |
| curtain (2 holes) | 1.23 | 1009 | 21 | 26.1 N | 7.8 N |
| full (curtain + spreading) | 0.88 | 1022 | 11 | 26.4 N | 7.9 N |

At 11.0 and 9.9 V, no open-hole state exists in 1-D. The at-rest contact patch (99.6 and
110.6 mm) already reaches or covers the hole ring (88–112 mm), so the floor closes the holes.
The craft stays sitting, and only the outer crescent of each hole vents outward. Also at
9.9 V, the shut-off pressure of 694 Pa is below W/(π r_h²) = 853 Pa, so the fan cannot
pressurise a 100 mm disc to lift even with perfect holes.

**(b) Hole sealed by the film.** This is (a) seen from the hole. The film around each hole is
the valve seat, and the seat closes as the battery sags. The patch radius grows as
V^(−1) (r_f ∝ p_b^(−½) ∝ 1/V).

**(c) Suction by radial-flow inertia.** In the radial outflow U ∝ 1/(r h). Where h grows
faster than 1/r, the flow decelerates and recovers pressure (Bernoulli). Where the gap
pinches, p can dip below ambient (the classic "radial-flow paradox", refs [8], [9]). The
reduced Re of 3–40 is in the range where this matters. In the model, η = 1 (full averaged
inertia, 1.2ρU² term) is a sensitivity switch. With η = 0 the film pressure never went below
−0 Pa. A sub-ambient ring would pull the film down and make (a) worse. **CFD should
settle this.**

**(d) Flutter.** With a gap of ~0.2 mm and a curtain velocity of 20–90 m/s, the nozzle-flapper
geometry is the textbook self-excited valve (unverified as applied here). Expect buzzing at
the holes. Its frequency is set by the film's tension wave speed √(T/m) = √(100/0.07) ≈ 38 m/s
over ~10–20 mm, so ~1–4 kHz (estimate).

**(e) Drag.** Pad friction is μF_c, at 0.4–8 N against the thrust fan's ~0.3–0.5 N
(unverified). Any contact force above ~1–2 N means the craft will not move.

## 8. What would make the pillow float (physics, not a design choice)

- **More, larger holes on a ring at the footprint edge.** This raises the curtain area
  N π d h. 8 × 30 mm gives 5× the curtain of 2 × 24 mm. It still has to beat δ_max ≈ 10–25 Pa.
- **Move the hole ring outward**, r_h > r_f, at the cost of p_c ≈ W/(π r_h²) needing to fit
  under p_b. At 9.9 V that needs r_h ≥ 111 mm. Results of the r_h sweep are in §10.
- **A centre tie (donut, as in an air caster, refs [1], [2]).** The deck becomes the plenum's
  upper wall, so p_c < p_b is allowed without the film touching. This is the standard industrial
  answer, and it changes the skirt's topology.

## 9. The model (`first_principles_model.py`)

**Unknowns:** x = [ln Q, ln δ, ln T_f, ξ]. ξ > 0 is the floating centre gap in mm.
−1 ≤ ξ < 0 is the pad in contact carrying fraction −ξ. ξ < −1 means the film is on the floor
to r_c.

**Shooting in arc length from the pad rim** with eqs (1)–(2), with tension-field wrinkling
(E = 180 MPa, ν = 0.45). The zones are:
- r < r_h: p = p_c (inner region, viscous loss negligible);
- the gap past r_h: the Reynolds equation (7), plus η × the inertial term;
- the bulge (z > 15 mm or φ > 1.2 rad): p_out = 0.

**Residuals:**
- r(L) = R_a;
- p(exit) = 0;
- weight;
- δ = hole-law loss.

**Hole laws:**
- orifice (ρ/2 (Q/(Cd A_h))², a lumped-style bound);
- ring (+ curtain 2π r_h h);
- curtain (+ N π d h);
- full (+ spreading (6)).

**Solve:** scan Q along the skirt branch (3 × 3 at fixed Q), then brentq on δ − hole_dp.
`sealed_state` solves the Q → 0 rest state with the contact allowed past the holes. Converged
residuals are 1e-7 to 1e-9 (branch) and 1e-10 (sealed).

**Why parts of the coupled solve do not converge, stated exactly:**
- At 11.0 and 9.9 V the open-hole branch (contact r_c < r_h − 2 mm) cannot carry W. Eq. (5)
  needs r_c ≥ 99.6 mm, so the least-squares solve hits the r_c bound. The only branch point
  found (11 V, Q = 1.31 L/s, p_c 808, F_c 0.07 N, h_ring 0.126 mm) needs a hole loss of 6.2 Pa.
  The curtain alone gives ~165 Pa there, so there is no root.
- The physical state is the sealed one from §7a. Above Q ≈ 5–7 L/s at 12.2 V the skirt
  branch ends: no equilibrium with p_exit = 0. That is the most flow this skirt can pass.

## 10. Hole-ring radius sweep at 11 V

See the appended table (filled in from `sweep_rh.txt` when the run finishes).

SWEEP_PLACEHOLDER

## 11. What a CFD/FSI run must settle (ranked)

1. **3-D flow at a hole that straddles the footprint edge.** It is half-covered at every
   voltage. Does the outer crescent vent everything outward, or does a local blister feed the
   centre? This decides "floats" against "sits", and the smeared-ring model cannot answer it.
2. **Curtain loss and the local blister height** around each 24 mm hole (the film lifts
   locally; 1-D assumes the azimuthal mean gap).
3. **Whether p_c stays within δ_max ≈ 5–25 Pa of p_b**, i.e. whether the pad clears.
4. **Inertial pressure recovery or suction in the seal** (reduced Re 3–40), and any
   sub-ambient ring.
5. **Square planform.** The corners have longer meridians, so plane strain on the sides
   against corner wrinkling changes r_f and GM.
6. **Flutter** at the hole edges.
7. Contact friction of the pad and film on the race floor (μ unverified).

## Sources

1. AeroGo, *Air Caster Principle* spec sheet: the torus bag is film 0.003–0.005 in
   (0.08–0.13 mm); the bag seals against the floor and air fills the centre cavity.
   https://www.aerogo.com/wp-content/uploads/2023/04/ACP2023-Air-Caster-Principle-spec-sheet-elec.pdf
2. Wikipedia, *Air caster*: the torus airbag seals with the ground and forces air into the
   centre; it lifts on a thin film. https://en.wikipedia.org/wiki/Air_caster
3. MIT OCW 21M.735, air caster technical note: the plenum is kept above ambient, and the load
   equals the pressure × the footprint area.
   https://ocw.mit.edu/courses/21m-735-technical-design-scenery-mechanisms-and-special-effects-spring-2004/03bdf72aff1b28e77fb5d0ca3725c646_drkp_tn8.pdf
4. Foil bearing: Blok & van Rossum (1953), *Lubrication Engineering* 9(6):316–320. A NASA
   report defines the foil-bearing number 6μU/T and the gap scaling with it.
   https://ntrs.nasa.gov/api/citations/19720024845/downloads/19720024845.pdf (the 0.643
   coefficient is unverified).
5. Tension-field theory, wrinkled membranes: hoop stress relaxes to ~0 by wrinkling and
   radial stress goes as 1/r. https://arxiv.org/pdf/1508.06146 (also Steigmann and
   Mansfield on tension-field membranes: unverified details).
6. Dow LDPE 310E: 2 % secant modulus 175 MPa MD / 185 MPa TD (ASTM D882).
   https://dow.com/es-es/pdp.dow-ldpe-310e-low-density-polyethylene-resin.118873z.html
7. Goodfellow LDPE film: tensile modulus 0.1–0.3 GPa. https://www.goodfellow.com/uk/ldpe-film-group
8. Armengol et al., radial flow between discs: a Bernoulli (inertial) correction to the
   viscous loss, and sub-ambient pressure. https://arxiv.org/pdf/0809.1309
9. Moller, *Radial flow without swirl between parallel discs*, Aeronautical Quarterly: an inlet
   separation bubble, with pressure below the viscous prediction.
   https://www.cambridge.org/core/journals/aeronautical-quarterly/article/radial-flow-without-swirl-between-parallel-discs/EBE631613123115B7850A7B0CDCFEABE
10. Jackson & Symmons (1966), radial-flow inertia: measured inertia effects are larger than
    predicted (unverified detail, cited via [8]).
11. Unverified, from memory: μ (PLA on a gym floor) ≈ 0.3; ν(LDPE) ≈ 0.45; flutter estimate;
    centre-of-mass height.
12. `reference/Hover Racer Workshop.html` (repo): untied pillow, sheet 10 cm larger than the
    deck, "about 3 to 4 cm deep", a milk-jug wear pad that "keeps the air holes just off the
    floor".
