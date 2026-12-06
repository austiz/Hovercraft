# Film and impinging-hole fluid mechanics for the pillow skirt

Research note, 2026-12-05. Scope: the two flow restrictions in the taped 3-mil PE pillow skirt.
(A) a 24 mm hole in the bag floor blowing at the floor from a small stand-off. (B) a thin film
between the bag and the floor running out to the edge. (C) the regime numbers for our case.
Air at 20 °C: rho = 1.204 kg/m3, mu = 1.825e-5 Pa s, nu = 1.516e-5 m2/s.

Tags: **[src]** means a cited source says it. **[derived]** means it was worked out here from
cited equations (scripts below). **[unverified]** means it is from memory and was not checked
against a source in this session.

Scratch scripts (not repo files): `regime.py`, `jh.py` in the session scratchpad. They do the
arithmetic in the tables below and are easy to re-type.

---

## 0. Summary for the modeller

1. **Hem/edge gap Re is set by flow per metre, not by the gap.** Re_h = u_mean·h/nu = q/nu with
   q = Q/L_perim. For 5–15 L/s over 1.2–1.4 m, **Re_h = 240–830** (Re_Dh = 470–1650). That is
   below the plane-channel transition (Re_h ≈ 1000–1400) [src 6], and an accelerating or
   short gap is more stable still. **Laminar.** [derived]
2. **Neither "orifice with Cd 0.6" nor "pure Poiseuille" is right on its own.** Viscous loss
   along a film of length L equals one dynamic head when **L = Re_h·h/24** (2–60 mm here). Any
   film longer than a few mm adds viscous loss of the same size as the exit loss. Use the
   combined law (eq. B4). [derived]
3. **Cd 0.6 is the sharp-edged slot value.** The 2-D Kirchhoff slot gives
   Cc = pi/(pi+2) = 0.611 [src 3, 4]. That is the right number for a thin vertical hem ending at
   the floor. A rounded, smoothly converging membrane edge has **no vena contracta**, so
   C ≈ 0.85–0.95 before film losses [derived]. A long flat footprint film brings the effective
   Cd down to 0.25–0.6 (table C3).
4. **The holes need a big local stand-off.** If a 24 mm hole passes 2.5–5 L/s at
   ≤ 300–400 Pa, the curtain pi·d·h needs **h ≈ 2–6 mm** (h/d ≈ 0.1–0.25). A 0.5–1 mm film
   around the hole would need 4–30 kPa. So the membrane must stand clear of the floor around
   each hole (a local blister), or the hole is throttled. [derived from src 1]
5. **A sub-atmospheric ring is possible around each hole.** That is the Bernoulli-gripper
   effect, and it is strongest when the stand-off is small (eq. B2/B3). What sinks the membrane
   is **film pressure below bag pressure**, not below atmospheric: the 76 µm film carries almost
   no bending load, and tension only carries T·kappa. [derived]

---

## A. Hole in a thin sheet discharging toward a wall (curtain restriction)

### A1. Geometry and limits
Hole area A_h = pi d²/4. Curtain area A_c = pi d h. They are equal at **h/d = 1/4** [src 1,
geometric]. For h/d well below 0.25 the curtain controls the flow. For h/d above about 0.5 the
hole acts as a free orifice and the wall barely matters.

### A2. Effective area: series ("harmonic") law, checked against 1919 NACA data
```
1/A_eff² = 1/(C_o·A_h)² + 1/(C_c·pi·d·h)²          Q = A_eff·sqrt(2·Δp/rho)       (A1)
```
**Check [derived from src 1].** NACA Report 24 (1919), Table 2: a pair of 1.75 in poppet valves
in continuous air flow. The coefficient of efflux is based on the curtain area **pi·D·h**:

| lift h (in) | h/D | Cd on pi·D·h (measured) | eq. A1 with C_c = 0.887, C_o = 1.0 |
|---|---|---|---|
| 0.05 | 0.029 | 0.887 | 0.887 (fit point) |
| 0.20 | 0.114 | 0.818 | 0.823 |
| 0.40 | 0.229 | ~0.65 (scan partly illegible) | 0.69 |
| 0.50 | 0.286 | 0.608 | 0.625 |
| 0.75 | 0.429 | 0.489 | 0.489 (fit point) |

So eq. A1 with constant coefficients tracks the measured Cd(h/D) within about 3 % for
h/D = 0.03–0.43. The port in that test was a pipe (C_o ≈ 1). For a **hole cut in a 76 µm
film**, use the thin-plate orifice value **C_o = 0.61** at Re_d ~ 10^4 [src 4: 0.611 typical
sharp-edged orifice]. For a **film hole the low-Re end tops out near 0.7–0.75 around
Re_d ≈ 10^2–10^3** [unverified, Johansen 1930 / Lichtarowicz 1965 trend]. Our holes run at
Re_d = V·d/nu ≈ 20 m/s × 0.024 / 1.5e-5 ≈ 3×10^4, so **0.61**.

**Choosing C_c:**
- **Lip with a flat land** (the membrane around the hole is parallel to the floor, like a poppet
  seat or a flapper face): **C_c ≈ 0.85–0.89** at h/d < 0.1 [src 1]. The jet separates off the
  lip, then reattaches on the land and recovers some pressure (Moller 1963 separation bubble
  [src 7]).
- **Knife edge with free space downstream:** C_c → 0.61. This is the free-streamline 90° turn
  past a sharp edge, the same family as the sluice gate (Cc 0.598–0.611 [src 5]) and the 2-D slot
  (0.611 [src 3]).
- Flapper-nozzle servo-valve practice uses C_df ≈ 0.6–0.62 on pi·d·x for x < d/4 [src 9;
  0.62 seen in a textbook table quoted by a search summary, original not opened → treat as
  **[unverified]**]. The MDPI 2025 flapper study reports Cd < 1, rising with gap [src 8,
  abstract only].
- **For our hole use C_c = 0.85 (lower bound 0.61).** The bag floor around the hole is the land.

**Validity:** turbulent orifice regime Re_d > ~10^4 (ours ≈ 3×10^4); h/d 0.02–0.5; incompressible.
At h/d < ~0.03 the land's viscous loss starts to count (B4 takes over).

### A3. Numbers for the 24 mm hole [derived, regime.py]
Δp across hole + curtain, using eq. A1:

| Q per hole | h = 0.5 mm | 1 | 2 | 4 | 6 (h/d .25) | 12 | 24 |
|---|---|---|---|---|---|---|---|
| 2.5 L/s, C_c .85 | 3.7 kPa | 965 | 278 | 107 | 75 | 56 | 51 Pa |
| 5 L/s, C_c .85 | 14.9 kPa | 3.9 kPa | 1114 | 427 | 299 | 223 | 204 Pa |
| 5 L/s, C_c .61 | 28.7 kPa | 7.3 kPa | 1976 | 642 | 395 | 247 | 210 Pa |

Read-off: with 5 L/s per hole and 200–400 Pa available, **h_local ≥ 4–6 mm**. A 0.5–1 mm
stand-off would choke the hole (the blower stalls at ~1020 Pa). In a pillow the membrane around
each hole therefore has to form a blister several mm high, or the holes are throttled. This
stand-off is not the same thing as the edge gap.

### A4. Wall pressure under the hole
- **h/d ≤ ~0.45–0.6, "jet-deflection region":** stagnation pressure on the wall rises steeply
  as the spacing shrinks [src 10, 11, abstracts]. In the limit h/d → 0 the space under the hole
  is a plenum at about the upstream (bag) pressure minus the hole loss. The pressure falls
  almost entirely across the lip/curtain. [derived]
- **h/d ≈ 1 (free orifice jet impinging):** the wall pressure peaks at the jet dynamic pressure
  ½·rho·V_j² (V_j = Q/(C_o·A_h)) and drops to about half at r ≈ 0.4–0.5 d. A Gaussian
  p_w/p_0 = exp(−ln2·(r/r_½)²) is the usual fit, but only beyond the potential core (H/d ≳ 5) do
  the Beltaos–Rajaratnam constants apply [unverified]. For h/d ≤ 1 just take
  p_w ≈ p_0 for r < d/2·C_o^½ and a linear drop to the curtain [unverified, engineering approx.].
- The pressure just outside the lip (in the film) can be **below** the downstream film
  pressure. See B2/B3.

---

## B. Radial / edge outflow in a thin gap

### B1. Viscous (lubrication) limit
Radial source flow between parallel plates, gap H, constant, laminar:
```
p(r) − p(R) = (6·mu·Q / (pi·H³))·ln(R/r)                                           (B1)
```
[src 2, eq. 17]. For a 2-D film (edge region, perimeter radius ≫ length) the same law is
Δp = 12·mu·q·L/h³ with q = Q/L_perim.

### B2. With inertia: first-order "Bernoulli correction" (Armengol et al. 2008)
```
p(r) = p(R) + (6·mu·Q/(pi·H³))·ln(R/r) − (27·rho·Q²/(140·pi²·H²))·(1/r² − 1/R²)    (B2)
```
[src 2, eq. 19]. The inertial term is ½·rho·α·(v̄(r)² − v̄(R)²) with v̄ = Q/(2·pi·r·H) and the
**kinetic-energy factor of the parabolic profile α = 54/35 = 1.543** (2.0 for a round pipe)
[src 2, eq. 20]. The momentum factor of the same profile is 6/5 [unverified, standard].
- **Validation [src 2]:** water, 20 cm discs, H = 0.25 and 0.5 mm, Q = 2–5 L/min, 1 cm inlet;
  STAR-CCM+ 2-D axisymmetric CFD plus experiment. Good agreement even where the inertial
  pressure gradient reaches 0.8× the viscous one. The local error is 17 % of the inertial part.
- **Their Re:** Re = rho·v̄·H/mu = rho·Q/(2·pi·r·mu). Max 1300 at the inlet in their tests;
  they took 2000 as critical [src 2, eq. 21].
- **Ratio of gradients [derived from B2]:**
  (dp/dr)_inertial / (dp/dr)_viscous = (9/70)·Re_h·(H/r) = (9/70)·Re*. Here
  **Re* = Re_h·H/r** is the "reduced Reynolds number" of bearing theory. Inertia matters once
  Re* ≳ 1; the bearing literature argues the exact threshold [src 12].
- **Validity:** laminar, attached, inertial term ≲ viscous term. Beyond that, use B3.

### B3. When the film goes sub-ambient (Bernoulli gripper)
**From B2 [derived]:** p(r) < p(R) near the inlet r₁ ≪ R when
```
Re*(r₁) = Re_h(r₁)·H/r₁ > (140/9)·ln(R/r₁) ≈ 15.6·ln(R/r₁)                          (B3)
```
For r₁ = 12 mm (our hole radius) and R = 80 mm the threshold is Re* > 30. **Our hole holds
Re* = 90–13 000** (table A3), far past it and far past B2's range of validity. So the region
next to the hole lip is inertia-dominated: a radial diffuser. The ideal (inviscid, attached)
limit is p(r₁) = p(R) − ½·rho·(v̄₁² − v̄_R²). The real recovery is lower, because the inlet
flow separates into an annular bubble. Moller (1963) found that the bubble's minimum pressure
coefficient and its reattachment length depend only on gap/inlet-diameter, not on Re or disc
size [src 7]. B2 evaluated anyway gives −60 Pa (5 L/s, 4 mm) to −13 kPa (5 L/s, 0.5 mm). The
large values are outside B2's validity: they only show which way it goes. **Bernoulli
grippers exploit exactly this:** a central jet feeding a radial gap pulls the plate in
[src 13, 14].

**For the membrane:** the film just outside each hole lip can sit below the downstream film
pressure, and even below atmospheric. Either way it is far below bag pressure, so the
membrane right around the hole is pulled toward the floor. This is the stand-off problem of
A3 in another form. It argues for **(a)** a stiff or rounded hole edge (the PLA wear-pad or
tape patch) holding the land parallel and a few mm up, or **(b)** more, smaller holes, which
lowers Q per hole and therefore Re*.

### B4. Combined edge-film law (use this instead of a bare Cd) [derived]
2-D film, gap h, length L_f (the narrow part of the footprint), entry and exit at the ends:
```
Δp = ½·rho·(q/h)²·[K_in + α_e·(1 − η_r)] + 12·mu·q·L_f/h³                          (B4)
Cd_eff ≡ q/(h·sqrt(2Δp/rho)) = [K_in + α_e(1−η_r) + 24·L_f/(Re_h·h)]^(−1/2)
```
- **Exit, sharp edge or flat end:** the flow leaves a parallel channel with straight
  streamlines, so there is no vena contracta at an exit and the exit pressure is ambient. The
  loss is the exit kinetic energy: α_e = 1 for a flat profile up to 54/35 for a developed
  parabolic one [src 2]. Recovery η_r = 0.
- **Entry:** K_in ≈ 0 for a smoothly converging entry. For a sharp 90° entry with
  reattachment, K_in ≈ (1/Cc − 1)² ≈ 0.4 (Borda–Carnot with Cc 0.61) [unverified, standard
  sudden-contraction model]. Developing-flow excess loss: K(∞) ≈ 0.69 for parallel plates
  [unverified, Shah & London 1978; the search did not confirm the number]. Development length
  L_e ≈ 0.044·Re_h·h [unverified, Durst et al. 2005 form]. Here that is 2–60 mm, comparable to
  the film length, so the flow is *developing*. Use α_e ≈ 1.0–1.2 and K_in 0–0.7.
- **Rounded (curved-membrane) exit:** the gap diverges as h = h₀ + x²/(2R_e). Separation-free
  pure outflow in a diverging channel needs the half-angle below the Jeffery–Hamel limit. Solved
  here (jh.py) from the exact critical condition F'² = (2/3)F(a−F)(a+F+6) [src 15]: in the
  small-angle limit **Re_q·α_c → 9.4**, with Re_q = q/nu and α_c the half-angle in rad. Small
  α check: a = 3000 gives α_c = 3.36°, Re_c = 161. So the total opening angle at separation is
  **θ_s ≈ 18.8/Re_h rad**: 4.5° at Re_h 240, 1.5° at Re_h 720. On a membrane of edge radius
  R_e = 10–60 mm that is reached 0.3–5 mm past the throat. The gap has grown only 3–190 µm by
  then, so the ideal recovery is η_r ≤ 0.01–0.6 dynamic heads, usually < 0.2 (table C5).
  Treat the rounded exit as **α_e ≈ 1 with η_r ≈ 0.05–0.2**, i.e. close to "jet leaves at
  the throat". [derived; the asymmetric case (one flat wall) is not covered by Jeffery–Hamel
  and separates somewhat earlier on the curved side, unverified]
- **Converging rounded entry to a throat** (cylinder radius R_e over a plane, flow from the
  wide side): viscous loss = (9·pi/4)·mu·q·sqrt(2R_e)·h₀^(−5/2), i.e.
  **(9·pi/2)·sqrt(2R_e/h₀)/Re_h dynamic heads** (0.07–1.2 here) [derived from
  ∫dx/h³ = (3pi/16)·sqrt(2R_e)·h₀^(−5/2) over the half-line]. A rounded hem with no flat land
  therefore has **Cd ≈ 0.85–0.95** on its throat (table C5), not 0.6.

### B5. Turbulence and transition
- **Plane channel:** transition Re ≈ 1000 (unstable to finite disturbances) to ≈ 1350–1440
  (Patel & Head 1969; Davies & White), on mean velocity × full height. It can be pushed to
  8000 in very quiet rigs [src 6, via search summaries of the secondary literature; the
  original was not opened, so the definitions are only partly verified].
- **Radial outflow between discs:** Re_h = Q/(2·pi·r·nu) falls with r. The flow re-laminarises
  downstream, and the reverse-transition Re is "about the same as for two-dimensional channels
  and pipes" [src 7]. Turbulence decay is gradual, not abrupt [src 16]. Inlet separation drives
  self-sustained oscillation and local transition above a critical Re [src 17, 18]. The
  numerical Re_c values are not in the abstracts.
- **Ours [derived]:** at the hole lip (r = 12 mm), Re_h = 2200 (2.5 L/s), 4400 (5 L/s), 6600
  (7.5 L/s): transitional or turbulent. It drops below 1350 at r ≈ 19, 39, 58 mm. The edge film
  runs at Re_h 240–830: laminar.

---

## C. Regime for our numbers [derived, regime.py]

**C1. Re_h = q/nu (independent of h):**

| Q (L/s) | perim 1.2 m | 1.4 m |
|---|---|---|
| 5 | 275 | 236 |
| 10 | 550 | 471 |
| 15 | 825 | 707 |

**C2. Per gap (L_perim 1.38 m):**

| Q | h (mm) | ū (m/s) | ½ρū² (Pa) | viscous (Pa/mm) | L_eq = Re_h·h/24 (mm) |
|---|---|---|---|---|---|
| 5 | 0.2 / 0.5 / 1 / 2 | 18 / 7.2 / 3.6 / 1.8 | 198 / 32 / 7.9 / 2.0 | 99 / 6.3 / 0.8 / 0.1 | 2.0 / 5.0 / 10 / 20 |
| 10 | 0.2 / 0.5 / 1 / 2 | 36 / 14 / 7.2 / 3.6 | 790 / 126 / 32 / 7.9 | 198 / 13 / 1.6 / 0.2 | 4.0 / 10 / 20 / 40 |
| 15 | 0.2 / 0.5 / 1 / 2 | 54 / 22 / 11 / 5.4 | 1778 / 285 / 71 / 18 | 298 / 19 / 2.4 / 0.3 | 6.0 / 15 / 30 / 60 |

Reading it: if the narrow film is **shorter than L_eq**, the edge acts like an orifice (B4
with only K and α terms). If it is **longer**, it acts like Poiseuille flow (h ∝ (q·L/Δp)^⅓).
For a pillow footprint film of 10–100 mm and h ≈ 0.3–1 mm, **both terms count: use B4.**

**C3. Gap from B4 (K_in + α_e = 1.5) vs film length L_f:**

| Δp | Q | L_f = 0 | 5 mm | 15 | 30 | 60 | 100 |
|---|---|---|---|---|---|---|---|
| 240 Pa | 5 | 0.22 mm (Cd .82) | 0.32 (.57) | 0.41 (.44) | 0.50 (.36) | 0.61 (.30) | 0.72 (.25) |
| 240 Pa | 10 | 0.44 (.82) | 0.51 (.71) | 0.60 (.60) | 0.69 (.52) | 0.82 (.44) | 0.95 (.38) |
| 240 Pa | 15 | 0.67 (.82) | 0.72 (.76) | 0.79 (.68) | 0.88 (.62) | 1.02 (.54) | 1.14 (.48) |
| 500 Pa | 10 | 0.31 (.82) | 0.37 (.68) | 0.45 (.56) | 0.53 (.48) | 0.63 (.40) | 0.73 (.35) |

The current lumped model (Cd 0.6, no viscous term) at 240 Pa gives 0.30 / 0.60 / 0.91 mm for
5 / 10 / 15 L/s. It **matches B4 only when L_f ≈ 10–20 mm.** For a longer footprint film the
gap is larger at low Q (viscous flow, h ∝ Q^⅓, so the gap is **less sensitive to Q**: a stiffer
and more even float). For a short rounded edge it is smaller (Cd 0.82–0.95).

**C4. Rounded exit (table C5 of regime.py, selected):**
R_e = 30 mm, h₀ = 0.7 mm: Re_h 240 → converging viscous 0.55 dyn heads, JH separation 2.4 mm
past the throat, ideal recovery ≤ 0.22, **Cd ≈ 0.87**. Re_h 720 → 0.18, 0.8 mm, ≤ 0.03,
**Cd ≈ 0.93**.

**Which simple formula is valid for 0.2–2 mm, 5–15 L/s, 1.2–1.4 m:**
- Laminar everywhere along the edge (Re_h < 850).
- **Not** pure orifice and **not** pure Poiseuille. Use **B4** with α_e ≈ 1.0–1.2,
  K_in ≈ 0–0.4, η_r ≈ 0–0.2, and the real narrow-film length L_f.
- Near each hole: inertia-dominated (Re* ≫ 30), transitional or turbulent within
  ~20–60 mm of the lip. Use **A1** (C_o 0.61, C_c 0.85) for the hole + curtain and treat
  the near-lip film as a lossy radial diffuser (B3). The local film pressure there can fall
  below the bag's, and below atmospheric.

---

## D. Fits to code
```python
rho, mu = 1.204, 1.825e-5
# A: hole + curtain (h_loc = local stand-off at the hole lip)
def dp_hole(Qh, d, h_loc, Co=0.61, Cc=0.85):
    Ah = pi*d*d/4; Aeff = (1/(Co*Ah)**2 + 1/(Cc*pi*d*h_loc)**2)**-0.5
    return 0.5*rho*(Qh/Aeff)**2
# B: edge film (q = Q/perimeter, Lf = narrow-film length, h = film gap)
def dp_film(q, h, Lf, Kin=0.3, alpha=1.1, eta=0.1):
    return 0.5*rho*(q/h)**2*(Kin + alpha*(1-eta)) + 12*mu*q*Lf/h**3
# B': radial film from a hole, laminar, attached, valid while (9/70)*Re_h*H/r <~ 1
def p_radial(r, R, Q, H):
    return 6*mu*Q/(pi*H**3)*log(R/r) - 27*rho*Q**2/(140*pi**2*H**2)*(1/r**2 - 1/R**2)
# Regime flags: Re_h = q/nu (edge) or Q/(2 pi r nu) (radial); laminar if < ~1350 (channel)
# Jeffery-Hamel separation in a diverging gap: full angle > 18.8/Re_h rad
```

---

## Sources
1. NACA Report No. 24, *Air Flow Through Poppet Valves*, Clarke Thomson Research, 1919
   (prepared 1918). Table 2: coefficient of efflux on valve area pi·D·h vs lift for a pair of
   1.75 in valves; values 0.887 / 0.818 / ~0.65 / 0.608 / 0.489 at 0.05 / 0.20 / 0.40 / 0.50 /
   0.75 in, read from the PDF text here. Also quotes Lucke 1917: lifting a poppet valve more than
   D/4 is "of no consequence".
   https://ntrs.nasa.gov/api/citations/19930091052/downloads/19930091052.pdf
2. Armengol, Calbó, Pujol, Roura, "Bernoulli correction to viscous losses: radial flow between
   two parallel discs", Am. J. Phys. 76(8) 730–737 (2008), arXiv:0809.1309. Eq. 17 (viscous),
   18–19 (inertial term 27ρQ²/(140π²H²)(1/r²−1/R²)), 20 (α = 54/35 plane, 2 pipe), 21
   (Re = ρQ/(2πrμ)); CFD and water experiment, H 0.25–0.5 mm. https://arxiv.org/pdf/0809.1309
3. Fitzpatrick, UT Austin fluid mechanics notes (free-streamline 2-D jet from a slot: b/d =
   pi/(pi+2) = 0.61), and arXiv:1806.06281 (C_c = pi/(pi+2) ≈ 0.611), arXiv:2202.06579 (same ratio
   for a planar jet). Quoted via a search summary; the UT page itself failed TLS here.
   https://farside.ph.utexas.edu/teaching/336L/Fluid/node89.html , https://arxiv.org/pdf/1806.06281
4. Wikipedia, "Vena contracta" (0.611 typical for a sharp-edged orifice), via a search summary.
   https://en.wikipedia.org/wiki/Vena_contracta
5. Sluice-gate contraction coefficient 0.598–0.611, 0.61 recommended (Henderson); von Mises 1917
   potential-flow derivation; Belaud, Cassan & Baume 2009. https://ponce.sdsu.edu/onlinechannel13equation.html ,
   https://hal.inrae.fr/hal-02596118
6. Channel-flow transition: Patel & Head 1969, Re_c ≈ 1350 (channel), 2000 (pipe), finite-
   amplitude instability from ~1000; Davies & White 1440; Nishioka quiet channel to 8000. Via
   secondary sources: Dou, arXiv physics/0607004 and nlin/0501049; MSU thesis.
   https://arxiv.org/pdf/physics/0607004
7. Moller, P. S., "Radial flow without swirl between parallel discs", Aeronautical Quarterly
   14(2) 163–186 (1963). Abstract: integral-momentum laminar and turbulent p(r) agree with
   experiment; reverse-transition Re ≈ that of 2-D channels and pipes; the inlet separation
   bubble's minimum Cp and reattachment length depend only on gap (for a given inlet), not Re.
   https://www.cambridge.org/core/journals/aeronautical-quarterly/article/radial-flow-without-swirl-between-parallel-discs/EBE631613123115B7850A7B0CDCFEABE
8. MDPI Micromachines 16(10) 1148 (2025), cylindrical flapper–nozzle: Cd < 1 from the
   gap-flow stage, rising with gap (search abstract only, page 403).
   https://www.mdpi.com/2072-666X/16/10/1148
9. Flapper-nozzle curtain area = periphery × gap (patent US4577652). Nozzle-baffle C_df = 0.62
   in a textbook table (search summary; Merritt 1967 commonly cited) **[unverified]**.
   https://patents.google.com/patent/US4577652
10. Submerged/air impinging jets: "jet deflection region" H/d ≤ 0.6, where stagnation pressure
    rises sharply as the spacing falls (ASTFE TFESC abstract).
    https://dl.astfe.org/conferences/tfesc,1d645970211a63c7,62fee3134e7b88fd.html
11. Youngstown State study, H/d 0.09–1.0: deflection region H/d ≤ 0.45, inertia-dominant
    0.45–1.0 (search summary). Oxford ORA: back-pressure of the stagnation zone grows below
    H/d 1. https://ora.ox.ac.uk/objects/uuid:7ff00d28-5ea0-4e5a-8f00-ab0a11a19e2e
12. MDPI Lubricants 13(5) 198 (2025): Brand: inertia matters once the reduced Re nears 1;
    Gargiulo: correction < 0.3 % there (disputed). https://mdpi.com/2075-4442/13/5/198 . KU
    Leuven: entrance effects near the feed holes dominate aerostatic bearings; pressure recovery
    and head loss both occur in radial diverging flow. https://lirias.kuleuven.be/retrieve/141506
13. Bernoulli grippers: radial-gap pressure distribution and lift force, attraction falling with
    radius (Shi & Li 2016; Li & Kagawa, J. Eng. Mech. 2014, 140:04014066; Machines 2023 RANS-SST/γ).
    https://doaj.org/article/33d93bcd06c14ec2aa316218c43dceff ,
    https://transport.vgtu.lt/index.php/Transport/article/download/14622/10476
14. Swirl-flow non-contact handler: pressure positive at the smallest gap, minimum at
    δ/H = 0.027. https://soar-ir.repo.nii.ac.jp/record/12389/files/Performance_Non-contact_Handling_Device_using_Swirling_Flow.pdf
15. Wikipedia, "Jeffery–Hamel flow": Re = Q/ν; divergent pure outflow exists only below a
    critical condition; α_c = sqrt(3/2)·∫₀^a dF/sqrt(F(a−F)(F+a+6)). The small-angle limit
    Re·α → 9.4 was computed here (jh.py). https://en.wikipedia.org/wiki/Jeffery%E2%80%93Hamel_flow
16. Tabatabai & Pollard, "Turbulence in radial flow between parallel disks at medium and low
    Reynolds numbers", JFM 185 483–502 (1987): gradual turbulence decay toward a laminar-type
    profile. https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/turbulence-in-radial-flow-between-parallel-disks-at-medium-and-low-reynolds-numbers/3BB1D0B2E225C2B3773FFE8AA548C837
17. Mochizuki & Yang, "Self-sustained radial oscillating flows between parallel disks", JFM 154
    377–397 (1985): three regimes over Re 1.5–50 (their Re definition not in the abstract).
    https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/selfsustained-radial-oscillating-flows-between-parallel-disks/BE0CAA36A27AF9DAAFD2159B4D4E317C
18. Jackson & Symmons (1966): measured inertia effects in disc flow larger than predicted
    (search summary). https://www.doi.org/10.1007/BF00411546
19. Air casters (membrane air bearings, the closest industrial cousin of a pillow skirt): load
    lifted "less than a millimeter"; needs smooth, non-porous floors, and cracks kill the lift.
    Vendor film figure 0.003–0.005 in (0.08–0.13 mm) **[unverified vendor number via search]**.
    https://en.wikipedia.org/wiki/Air_caster

**Not verified, flagged above:** C_df 0.62 (Merritt); K(∞) ≈ 0.69 and L_e ≈ 0.044·Re·h for
parallel-plate entry; momentum factor 6/5; low-Re orifice Cd peak 0.7–0.75; the Gaussian
impingement fit; Jeffery–Hamel applied to an asymmetric (one flat wall) gap; the Borda–Carnot
K_in for a sharp film entry.
