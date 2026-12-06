# Flexible-membrane air cushions: air casters, pillow/bag skirts, membrane bearings

Literature review for the skirt optimisation of the blower build (2026-12-05).
The craft: 2.73 kg (W = 26.8 N), Delta BFB1212GH blowing down through a 61 x 29 mm port at the
deck centre, 330 x 320 mm deck (bowed sides, plan area about 0.1124 m^2, hem perimeter about 1.38 m),
48 x 47 cm sheet of 76 um PE taped round the lip (about 65 mm of free sheet per side), 140 mm x
0.48 mm PLA wear pad at the centre of the floor face, 2 x Ø24 holes at r = 100 mm on the fore-aft
axis. The current lumped model (`tools/cushion_sim.py`, ENGINEERING_CHECK §5.2/§8.7) gives cushion
p_c ≈ 238 Pa, bag p_b ≈ 410–570 Pa, Q ≈ 9.5–13 L/s and a hem gap of 0.57–0.80 mm.

Labelling. **[cited]** means the URL says it; the quote or number follows. **[derived]** is my own
physics, not from literature. **[unverified]** is from memory, and no source was read this session.

---

## 1. How a flexible membrane carries the load

### 1.1 Air caster (torus + plenum), the reference case

- [cited] AeroGo, *Air Caster Principle* (https://www.aerogo.com/wp-content/uploads/2023/04/ACP2023-Air-Caster-Principle-spec-sheet-elec.pdf):
  - Air fills the circular diaphragm (torus) and the centre plenum chamber.
  - "When the pressure within the air caster unit is sufficient to offset the load's weight, air
    slowly and evenly escapes between the flexible torus bag and the floor."
  - The film is ".003 to .005 inches (.08 to .13mm)".
  - Landing pads carry the load when the air is off.
- [cited] Dan Ports, MIT 21M.735 Tech Note "Air Casters", 2004 (https://ocw.mit.edu/courses/21m-735-technical-design-scenery-mechanisms-and-special-effects-spring-2004/03bdf72aff1b28e77fb5d0ca3725c646_drkp_tn8.pdf):
  - The torus bladder seals and the plenum inside it is pressurised.
  - Use at least 3–4 casters, with the load evenly spread, "otherwise, the air may escape from the plenum".
  - A 12 in caster carries about 2,000 lb; a 10,000 lb caster uses about 75 CFM at about 25 psi.
- [cited] Hovair B-type tech sheet (https://www.hovair.com/wp-content/uploads/2025/10/b-bearing-tech-specs-low-profile-2019.pdf):
  - LP12-B: 2,200 lb (997 kg), 12 in (305 mm) diameter, 2.0 in (50.8 mm) high with the air on, 6/12 scfm at half/full load, 45 cm^2 load pad.
  - LP15-B: 4,400 lb, 381 mm, 8/16 scfm.
  - LP21-B: 7,100 lb, 533 mm, 10/20 scfm.
  - The photo shows a perforated inner edge on the torus, feeding the plenum.
- [cited] US4313513, Terry, "Self regulating air bearing" (https://patents.google.com/patent/US4313513):
  - Ports on the torus's inner periphery feed the plenum.
  - Over-pressurising the plenum leaves the bearing without "sufficient flexibility and give to absorb the slight irregularities".
  - Stress wrinkles cause wear.

Load balance [derived, standard statics]:

    W = p_c * A_plenum + p_land * A_land            (1)

The plenum is enclosed by the torus's contact land, and p_land falls from p_b to 0 across the land.
Numbers derived from the Hovair LP12-B sheet:

- The mean pressure over the full 305 mm diameter is W/A = 9.79 kN / 0.0730 m^2 = 134 kPa.
- Flow per unit load is 0.58 (L/s)/kN (free air).
- Flow per unit perimeter is about 5.9e-3 m^2/s.

Consistent with AeroGo's 0.08–0.13 mm film.

**How the footprint adapts:** add load and the land flattens and widens, and the gap closes. Flow
falls, so the caster's internal pressure rises toward the supply pressure until (1) balances again.
The membrane is the valve.

### 1.2 Membrane equilibrium (Laplace)

[derived, standard membrane statics; valid for a thin sheet with no bending stiffness, a small
slope at the floor and quasi-static flow]

    Δp = T * κ          (κ = curvature, 1/R in a 2-D section)            (2)

- **Side wall.** A free arc between the lip and the floor contact has R = T/(p_b − p_outside).
  - With 65 mm of free sheet a semicircular wall gives R ≈ 21 mm, a height of about 41 mm and an outward bulge of about 21 mm.
  - At p_b = 250–500 Pa, T = p_b * R ≈ 5–10 N/m. Film stress = T/76 um ≈ 0.07–0.14 MPa, far below the yield of PE (about 10 MPa).
  - Rule 3a check: 330 + 2 x 21 = 372 mm < 400 mm.
- **Floor face.** If a region at p_c < p_b sits under it, (2) needs κ = (p_b − p_c)/T.
  - At 170–330 Pa and T = 5–10 N/m that is R = 15–60 mm. The face cannot stay flat over 300 mm.
  - A flat span L with sag h holds only Δp ≈ 8 T h / L^2: about 0.4 Pa for h = 1 mm, L = 0.3 m, T = 5 N/m.
- **Consequence.** With no tie and no rigid pad, any flat part of the floor face rests on a film
  whose pressure is about p_b, not p_c. Film pressure equals bag pressure.

### 1.3 Pillow (no tie): footprint = W / p_b

[derived] With the floor face on a film at about p_b:

    A_fp ≈ W / p_b                                   (3)

- At p_b = 410–570 Pa this gives A_fp = 0.047–0.065 m^2 (about 217–255 mm square), far smaller than the deck's 0.112 m^2.
- The rest of the underside is side wall curving up to the lip.
- The "cushion at p_c over the deck area" assumed by the lumped model does not exist in pure pillow mode.

**Self-regulation in a pillow** [derived]:

- Holes inside the footprint are throttled, because the film must stay near p_b. The flow drops, p_b rises toward fan shut-off (1020 Pa at 12 V, about 860 Pa at 11 V) and A_fp shrinks (3).
- This continues until the holes sit at the footprint's edge, where they can vent. Example: a footprint of about 200 x 195 mm needs p_b ≈ 690 Pa.
- Away from the holes the film is fed only by leakage, so its pressure falls below p_b and the sheet touches. This predicts **drag, especially at the sides**, since the two holes are fore-aft only.

Experience from leaf-blower hovercraft matches this:

- [cited] bizarrelabs leaf-blower hovercraft (http://bizarrelabs.com/hover.htm, reproduced in the Univ. of Iowa demo sheet https://instructional-resources.physics.uiowa.edu/sites/instructional-resources.physics.uiowa.edu/files/field/demos/documents/2b20.80%20-%20Hovercraft.pdf):
  - The centre of the plastic is bolted to the board through a coffee-can lid: "This will give a billowing doughnut effect... the hovercraft won't work well without this 'doughnut effect'."
  - "If the board is leaning, the hovercraft may experience too much friction."

### 1.4 Donut (centre tie): footprint = annular land + plenum at p_c

[derived] A tie holds the centre up, so a plenum at p_c can exist under it: the air-caster
topology of §1.1. In this mode the repo's orifice and curtain model applies.

    Q = Cd_h * A_holes * sqrt(2 (p_b − p_c)/ρ)          (holes, Cd_h ≈ 0.62)         (4)
    Q = Cd_g * P_land * h * sqrt(2 p_c/ρ)                (exit gap under the land)  (5)

- (5) is valid while the reduced Reynolds number Re* = (q/ν)(h/L_land) > ~1, so inertia dominates the gap flow.
- For this craft q = Q/P ≈ 7.6e-3 m^2/s, giving q/ν ≈ 500, h ≈ 0.6 mm, L_land ≈ 2 mm and Re* ≈ 50. The orifice form is right.

Viscous cross-check [derived, lubrication scaling for a tensioned membrane land; valid only for Re* < 1]:

    H ≈ (12 μ q)^(2/5) * T^(1/5) * p_b^(−3/5),   L_land ≈ sqrt(T H / p_b)          (6)

This gives H ≈ 0.18 mm at q = 7.6e-3 m^2/s, T = 8 N/m and p_b = 500 Pa. So the real gap lies
between 0.2 mm (viscous bound) and 0.8 mm (inviscid bound): **0.2–0.8 mm**.

Related theory: Blok & van Rossum's tape (foil) bearing gives h = 0.643 R (6 μ U / T)^(2/3) [unverified].

---

## 2. Air-caster design rules

| Item | Industrial practice | Source | Meaning here |
|---|---|---|---|
| Film gap | 0.08–0.13 mm | AeroGo ACP [cited] | Ours is 0.2–0.8 mm (§1.4). Much lower stiffness per area |
| Supply pressure | 25 psi standard, 50 psi heavy, Gapmaster 15 psi | AeroGo FAQ https://www.aerogo.com/about/faqs/ [cited] | Ours is about 500 Pa (0.07 psi) |
| Lift height | 0.5–3.5 in | AeroGo FAQ [cited] | Our wall is about 41 mm [derived] |
| Flow | 28,000 lb system up to 110 scfm at 25 psig on smooth sealed concrete | AeroGo FAQ [cited] | — |
| Flow per load | about 0.58 (L/s)/kN (LP12-B, full load) | Hovair sheet [cited, derived ratio] | Ours is about 390 (L/s)/kN: 700x more flow per newton at 1/300 of the pressure |
| Friction | towing force = 0.005 x load (0.001 on a perfect floor), "four to six pounds of force for each 1,000 pounds" | AeroGo FAQ [cited] | 0.027–0.13 N for us, while our thrust margin is about 0.025 N. **Any sheet contact loses the race** |
| Torus compliance | Neoprene "more compliant & better able to navigate over small irregularities", "lowest relative air consumption... because of its high compliance torus"; urethane "Slightly higher air consumption due to stiffer/stronger torus face", "Less forgiving of low-load/low pressure conditions" | AeroGo Selection Guide https://aerogo.com/pdf/Aero-Caster_Selection_Guide_ACG2011.pdf [cited] | Thin, slack PE is the compliant end. Good |
| Floor flatness | conform to concave/convex variation of about 1/4 of lift height across the effective diameter; blend steps to 1:20; overlays about 3x caster width; smoothness "perhaps the single most important factor"; porous floors rob air | AeroGo white paper https://aerogo.com/wp-content/uploads/2020/03/Aero-Casters-can-work-perfectly-on-imperfect-floors.pdf [cited] | With about 40 mm wall height, about 10 mm of waviness across the footprint is tolerable [derived from the 1/4 rule]. Tile grout or carpet edges need the 1:20 rule |
| Plenum vs torus | the torus inflates first, then the plenum; an over-pressurised plenum makes the bearing stiff and hoppy | US4313513 [cited] | Holes feed the plenum from the inner flank of the torus |
| Aperture area | "substantially less than the area encompassed by the outer periphery" | US3513934A https://patents.google.com/patent/US3513934A/en [cited] | Ours is 0.8% of the plan area |
| Load distribution | uneven load lets "the air... escape from the plenum"; unequal hose lengths make one side float higher | Ports MIT note [cited] | Centre of mass on the pad and tie centre (the `BAL` line) |
| Failure modes | floor gaps or traps make the load "stop abruptly"; porous floor; torus wear; stress wrinkles | Ports [cited], AeroGo [cited], US4313513 [cited] | Smooth gym floor, no tape seams across the floor face, a wrinkle-free floor face |

Industrial plenum-to-torus ratio: no source read gives a number. The Hovair LP12-B's 45 cm^2 load
pad inside a 730 cm^2 outline is a ratio of about 0.06 for the rigid pad only [cited numbers,
derived ratio].

---

## 3. Stability: pillow vs donut vs cells; bounce, flutter, plough-in

- [cited] Chung, J., PhD thesis, UTIAS 1997, *Theoretical Investigation of Heave Dynamics of an Air Cushion Vehicle Bag and Finger Skirt* (https://www.collectionscanada.ca/obj/s4/f2/dsk2/ftp03/NQ27622.pdf):
  - Abstract: bag and cushion are lumped pneumatic capacitances with quasi-steady flows. The system shows period doubling and chaos.
  - Changing skirt geometry cannot radically change the heave response, but **reducing skirt mass is effective**.
  - Bag and cushion capacitance contribute to heave instability.
  - Unsteady fan effects add phase shift near the skirt resonance.
  - From a search snippet of the same document:
    - "instability leading to skirt bounce is governed mainly by the pressure ratio between the bag and cushion".
    - "increasing this ratio improved the skirt-cushion system stability and could suppress skirt bounce", e.g. by reducing the bag orifice area.
    - "stable operation of a fan requires that the slope of the characteristic at an operating point... be negative".
  - §1.4 (p. 12): "As the skirt contacts the surface, it has a valving or shut-off effect... skirt modulation of the flow escaping from the cushion is highly nonlinear."
- [cited] Hovercraft Society, ACV/SES drag (https://www.thehovercraftsociety.org.uk/acv-ses-drag/, search snippet): loop (bag) to cushion pressure ratio 1.1 at light weight, 1.3 at heavy.
- [cited, anecdotal] alt.rec.hovercraft, "Bag skirt pressure" (https://groups.google.com/g/alt.rec.hovercraft/c/nOeCY02Q-RI): bag about 15% above cushion at minimum hover, 60% at full power; the bag must be above the cushion to keep its shape.
- [cited] US3513934A, Crowley (Boeing), 1970:
  - Prior membrane bearings showed "cyclic increase and decrease of pressure... caused pistoning" and "Side to side rocking and flutter attended by noisy screeching". Restraining lines and webs were unsatisfactory.
  - Fixes:
    - Small **bypass holes** beside the main apertures "resist any residual tendency" to flutter.
    - **Oblong or elliptical apertures** help prevent resonance.
    - **Mixed aperture sizes** tolerate load-centre shifts.
  - Thin PVC is preferred; rubber is "too elastically stretchable".
- [cited] US4313513: the prior art's "tendency to hop leading to instability".
- [cited] Calonius, Kiviluoma, Kuosmanen, IFK 2012, Aalto (http://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Authors_files/6.8_Calonius.pdf):
  - Membrane air-cushion bearing Solving ML 8, Ø200 mm, contact diameter about 18 cm.
  - The membrane forms "a ring-shape having a tear-like cross-section".
  - The membrane "lacks stiffness" but tolerates several mm of base-distance change.
  - Load ripple is about 50 N, against about 1 kN for a porous bearing.
  - Flow is clipped in steps, attributed to discrete membrane shape configurations.
- [cited, titles only] Segmented and multi-cell skirts for plough-in and roll: US5560443 (segmented skirt reduces plowing), US3968852 (a one-piece bag skirt needs a larger bag-cushion pressure difference; it bulges and collapses at a wave). Low relevance on a flat floor.

Comparing the three forms [derived from the above]:

| Form | Load path | Pitch/roll stiffness | Risk |
|---|---|---|---|
| Pillow (no tie) | film at p_b on A_fp = W/p_b | low. The footprint walks toward the low side | contact away from the holes (drag); leaning causes friction (bizarrelabs) |
| Donut (centre tie) | plenum at p_c + land | higher. Each side of the land self-throttles (§4) | tie cords too short collapse the plenum; uneven ties tilt the craft |
| Multi-cell | separate plenums | highest | more holes and seams; not needed on a flat floor |

**How hole sizing damps bounce** [derived from Chung + eq. 4]:

- Smaller total hole area raises the drop across the holes, p_b − p_c, and so raises p_b/p_c. Chung reports this suppresses bounce.
- The cost is less flow, so a lower gap.
- The current design runs p_b/p_c ≈ 410–570 / 238 = **1.7–2.4**. That is on the stable side of the 1.1–1.3 full-scale practice, so there is room to *open* the holes before bounce is expected.
- Chung's fan criterion: on the straight-line fan curve the slope dp/dQ = −1020/28.5 Pa/(L/s) is negative everywhere, so it is satisfied.
- The 76 um sheet is very light (about 0.07 kg/m^2), which Chung's mass finding favours.

---

## 4. A hole in a membrane near the floor as a self-regulating valve

- [cited] US3513934A (Crowley 1970) is the only source found that states it. An aperture whose rim
  is "in elastic hoop tension" gives a "self-regulating valving action". "the rim portion flexes
  toward the opposing body as the gap distance separating them increases locally", "flexing
  slavishly in sensitive response to changes in pressure difference". No equations.
- [cited, not read] The quantitative theory is Russian membrane-bearing work cited by Calonius 2012:
  - Dvorianinov, Sibgatullin, Slezkin 1977, "Motion of a viscous gas in a layer with an elastic boundary", J. Appl. Math. Mech. 41(2) 289–297.
  - Sibgatullin, Slezkin, Sorokin 1978, "On the stability of an aerostatic bearing with an elastic skirt", JAMM 42(5) 947–957.
  - Dvorianinov et al. 1981 on the friction of an aerostatic carrier with an elastic diaphragm, JAMM 45(6) 809–813.
  - These three were not read.
- [derived; the nozzle-flapper / poppet "curtain area" result, see Merritt, *Hydraulic Control Systems*, 1967, unverified] A hole of diameter d whose rim stands a height h off the floor has an effective area

      A_eff = min( π d^2 / 4 ,  π d h )                                  (7)

  - The floor throttles the hole when h < h* = d/4: h* is 6 mm for Ø24, 4.3 mm for Ø17, 3.5 mm for Ø14.
  - Below h*, Q ∝ h. A side that sinks chokes its own holes, its pressure rises toward p_b, and it is pushed back up. That is the restoring stiffness.
  - Above h*, the hole is fully open and gives no regulation.
  - **Smaller holes regulate closer to the floor and need less standoff.**
- [derived] The tent the pad leaves beside itself: a pad of thickness t holds the sheet off the floor over a width

      w ≈ sqrt( 2 t T / (p_b − p_c) )                                     (8)

  - Valid for small slope and a uniform Δp across the sheet.
  - At T = 8 N/m and Δp = 170 Pa: w ≈ 22 mm for a 5 mm foam-board pad (the workshop's "milk jug or foam board" pad), but **w ≈ 7 mm for the 0.48 mm PLA pad**.
  - Holes 30 mm outside the PLA pad's edge are therefore not held off the floor by it. In pillow mode they sit at the footprint edge (§1.3). In donut mode the tie, not the pad, holds them up.
- [derived] Pad bending: the 0.48 mm PLA disc has a bending stiffness D ≈ 0.036 N·m and deflects about 1 mm per 100 Pa over its 70 mm radius. Under these pressures it acts as a membrane, not a rigid pad.

---

## 5. Recommendations for this craft (testable)

Every item is a skirt-only change; nothing printed changes. Run them in this order and change one
thing at a time.

**R1. Measure before changing.**
- Measure p_b with a water manometer through a taped-in straw (100 Pa = 10.2 mm of water).
- Find the footprint: lightly dust the floor with talc, hover the craft and look at the marks, or slide paper strips under the edge.
- Prediction (eq. 3): pillow mode gives A_fp ≈ W/p_b ≈ 0.04–0.065 m^2, with contact marks between and beside the holes.
- If p_b is above about 650 Pa and the footprint is about 200 mm across, the craft is in pillow mode and R2 applies.

**R2. Add a centre tie (donut mode).**
- Source: bizarrelabs "doughnut effect"; the air-caster torus + plenum topology (AeroGo, Hovair, Ports).
- The port is at the centre, so use 2–4 cords or tape tabs from the pad, at r ≈ 45–60 mm (outside the 61 x 29 port), up to the deck underside.
- Length: the pad face sits 5–10 mm above the floor when hovering, about 30–35 mm below the deck underside for the about 41 mm wall of §1.2 [derived]. Use adjustable cords (knots or tape) and shorten until the talc test shows only an annular land.
- Equal cord lengths. Uneven ties tilt the craft, like the unequal hoses in Ports.
- Prediction: p_b falls toward 300–450 Pa, the gap is 0.2–0.8 mm (eqs. 5–6), and towing force falls toward 0.005 W ≈ 0.13 N or below.

**R3. Spread the holes round the ring and keep the total area.**
- The current 2 x Ø24 = 905 mm^2 (0.8% of the plan area; bizarrelabs' 5–6 x 1.5 in on a 3.5–4 ft board is about 0.5–0.8% [cited numbers, derived ratio]) feeds only fore-aft.
- Same area options: **4 x Ø17 (908 mm^2) at 90° spacing** or **6 x Ø14 (924 mm^2) at 60°**, at the same r = 100 mm. That is the inner flank of the torus, as on Hovair's perforated torus and the ports in US4313513.
- Effects: the sides get fed, the bag/cushion ratio stays 1.7–2.4 (Chung: stable), and the hole drop and the lumped model are unchanged.
- Smaller holes self-regulate within h* = d/4 = 3.5–4.3 mm (eq. 7).
- Escalation: if the craft still drags, open toward the procedure's Ø28 equivalent. 2 x Ø28 = 1232 mm^2 ≈ 4 x Ø20 (1257) ≈ 6 x Ø16 (1206). Stop if bounce or flutter appears (ratio approaching 1.3).

**R4. Make the pad stiffer or thicker if staying in pillow mode.**
- A 5 mm foam-board or corrugated-plastic disc (the workshop's material) gives a tent of about 22 mm instead of about 7 mm (eq. 8).
- In pillow mode the holes should then sit within about w of the pad edge, at r ≈ 75–90 mm rather than 100.
- In donut mode (R2) keep the thin PLA pad. It only protects against wear.

**R5. Anti-flutter detail (Crowley).**
- If the sheet screeches or flutters: add 2–4 small bypass holes (Ø4–6) beside the main ones, and/or cut oblong holes (e.g. 14 x 20 mm, the same area as Ø17).
- Mixed sizes (two slightly larger at the rear, where the packs and the thrust fan sit) tolerate centre-of-mass offset.

**R6. Even slack and no wrinkles on the floor face.**
- Keep the same 65 mm of free sheet per side. Uneven slack moves the footprint, and per AeroGo/Terry wrinkles cause wear and leaks.
- No tape seams cross the floor face except the hole patches. Chamfer the patch edges.

**R7. The floor matters more than the skirt.**
- AeroGo: smoothness is "perhaps the single most important factor". Blend steps 1:20. Porous floors rob air.
- Test on the competition-like floor. A grout line or rug edge stalls the craft, since the friction of 0.001–0.005 W is comparable to or larger than the thrust margin.

**Sources not obtained:** Yun & Bliault, *Theory and Design of Air Cushion Craft* (2000) [unverified];
DTIC ACLS reports by Lit S. Han (AFFDL-TR-71-4) and Bell (AD0728647), NASA CR-111803 and TN D-7295
(titles only, 403 or too large); CAA Paper 97008 (skimmed: tuck-under and roll, low relevance).
