# Skirt sheet materials: property table

Taped pillow (bag) skirt: ~48 × 47 cm sheet, bag pressure 500–1050 Pa, 2 × 24 mm exit holes,
140 mm PLA wear pad, craft 1.7–2.73 kg. Current sheet: 3-mil LDPE contractor bag (~70 g/m²).
Researched 2026-12-05. **Every number has a source row ID ([S#], list at the bottom).**
"calc" = computed here from the cited thickness and density. "unverified" = from memory or a
search snippet I could not open; check before relying on it.

Limits of this pass: the WebSearch budget ran out partway through. Several datasheets
returned 403 (Curbell films guide, 3M 5481 TDS, Covestro PT1700S, 3M surface-energy page,
makeitfrom PVC-P, the Kyushu wood-friction PDF). **No measured kinetic COF for any film
against wood, vinyl tile or a sealed gym floor was found.** Measure it (incline test, below).
PEVA, Mylar tear and prices also have no datasheet values here.

## The big table

Film properties are given MD/TD (machine/transverse). Fabric properties are given warp/weft.
Modulus is the 1–2 % secant (D882) unless noted. Tear is Elmendorf (D1922, g) for films and
D1424 (lbf) for fabrics. A 1 lbf tear ≈ 454 g. The two tests differ, so compare tears only
within a class.

| # | Material | Thickness | g/m² | Modulus E (MPa) | E·t (kN/m, calc) | Elong. at break % | Tensile | Tear | Dart / puncture | Air perm. | COF (what vs what) | Surface energy (dyn/cm) | Tribo charge (AlphaLab, unitless) | Cost / where (unverified) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LDPE 1 mil | 25 µm | 23 (calc, ρ 0.92 [S1]) | 210/250 [S1] | 5.8 | 260/640 [S1] (1.5 mil) | 29/24 MPa [S1] | 420/130 g at 1.5 mil [S1]; 500/280 g [S2] | dart 100 g, puncture 52 N / 1.7 J at 1.5 mil [S1] | ~0 (solid film) | film-film 0.60–0.75 with no slip additive; 0.10–0.23 with erucamide [S12]; PE-steel 0.2 [S10] | 31.6 [S13] | −90 (LDPE/HDPE/PP) [S15] | drop cloth / painter's film, ~$5–15 a roll |
| 2 | LDPE 2 mil | 51 µm | 47 (calc) | 181/207 (Dow 690) [S2] | 10 | 420/670 [S2] | 24.8/23 MPa [S2] | 500/280 g [S2] | dart 150 g [S2] | ~0 | as #1 | 31.6 | −90 | drop cloth |
| 3 | **LDPE 3 mil (current)** | 76 µm | **70** (calc) | ~210/250 [S1] | 17 | ~260–670 [S1,S2] | ~24–29 MPa | scales up from #1–2; ~3 mil not tabulated | – | ~0 | as #1 | 31.6 | −90 | contractor bag, ~$0.5–1 each |
| 4 | LDPE 4 mil | 102 µm | 93 (calc) | ~200 | 21 | as above | as above | – | – | ~0 | as #1 | 31.6 | −90 | 4-mil drop cloth / vapour barrier |
| 5 | LDPE 6 mil | 152 µm | 140 (calc) | ~200 | 31 | as above | as above | – | – | ~0 | as #1 | 31.6 | −90 | 6-mil sheeting |
| 6 | LLDPE (trash-bag resin) 1 mil | 25 µm | 23 (calc, ρ 0.918 [S3]) | 190/230 [S3]; 205/232 Dowlex 2045G [S4] | 5.2 | **570/870** [S3] | 50/36 MPa [S3] | 90/450 g [S3]; 370/630 g [S4] | dart 90 g, puncture 40 N / 2.9 J [S3]; dart 220 g [S4] | ~0 | film-film 0.6+ unslipped [S12]; the 1018.74 bag grade carries 1700 ppm slip [S3] | ~31 (PE) [S13] | −90 | trash bags; "applications: trash bags" [S3] |
| 7 | HDPE 0.5–1 mil | 12.7 µm | 12 (calc, ρ 0.950 [S5]) | **1100** [S5] | 14 | 330/430 [S5] | 90/70 MPa [S5] | **7/40 g** [S5] (splits) | dart 280 g [S5] | ~0 | PE-steel 0.2 [S10] | ~31 | −90 | grocery sacks, thin "crinkly" trash bags [S5] |
| 8 | PET / Mylar 0.5–2 mil (48–142 ga) | 12–36 µm | 17 / 32 / 50 (calc, ρ 1.39–1.40 [S6,S7]) | **~4900/5100** (710/740 kpsi) [S6]; 3600–4100 for 50–125 µm Mylar A [S8, snippet] | 60–180 | **116/91** [S6]; 160/100 [S7] | 200/234 MPa (29/34 kpsi) [S6] | not found; PET tear-propagation known to be low (unverified) | – | ~0 | film-film dynamic **0.4** (D1894) [S7] | **39** [S13] | −40 [S15] | Mylar/PET sheet from TAP Plastics or craft "space blanket" (unverified) |
| 9 | PVC flexible (tablecloth, shower curtain) | 0.1–1 mm (4–40 mil) [S9] | ~127 at 4 mil (calc, ρ ~1.25 unverified) | 100 % modulus ~10–20 MPa (unverified); tensile 3100/3000 psi = 21 MPa [S9] | ~1–2 (unverified) | 200/220 [S9]; 180–280 generic [S11, snippet] | 21 MPa [S9] | D1004 385 lb/in [S9] | – | ~0 | not found | 37.9 [S13]; 41.5 [S14] | flexible vinyl −75 [S15] | dollar-store vinyl tablecloth, ~$1–5 (unverified) |
| 10 | PEVA (shower curtain) | ~0.1–0.15 mm (unverified) | ~100–150 (unverified) | not found | – | not found | – | – | – | ~0 | not found | EVA ~ PE/PVAc range, ~31–35 [S13, by family] | EVA −55 [S15] | dollar-store shower liner, ~$2–5 (unverified) |
| 11 | TPU film (aromatic polyether, Dureflex PT1700S) | 25 µm and up | 31 (calc, SG 1.23) | **100 % modulus 8.3 MPa**, 300 % modulus 19 MPa [S16, snippet] | **~0.2** | **525** [S16] | 45.9 MPa [S16] | D1004 425 pli (74.4 kN/m) [S16] | – | ~0 | not found (rubbery: high, unverified) | not found | solid PU +40 [S15] | industrial roll goods; not a hardware-store item |
| 12a | Ripstop nylon, uncoated (1.0 oz MONOLITE) | – | 35 [S17] | – | – | – | 22.3/24.8 lbf/in [S17] | 1.6/3.0 lbf [S17] | – | **1024.5 CFM** [S17]: a sieve | nylon-nylon 0.15–0.25 [S10] | nylon 6: 43.9 [S13] | nylon +30 [S15] | RBTR (Ripstop by the Roll) |
| 12b | **Silnylon 1.1 oz** (silicone both sides) | 0.06 mm | **41** (34 base) [S18] | – | – | – | 18.9/16.2 lbf/in [S18] | **13.4/10.1 lbf** [S18] | – | **0 CFM**, HH ~2000 mm (~400 mm after 10 washes) [S18] | silicone face: not found (slippery, unverified) | silicone ~20–24 (unverified): tape won't stick | nylon core +30; silicone face not listed | RBTR, ~$10–15/yd, 147 cm wide (price unverified) |
| 12c | PU-coated nylon (HyperD PU4000 1.6 oz) | – | 70 finished [S19, snippet] | – | – | – | – | – | – | 0 CFM (PU coat, unverified) | – | PU face: better than PE (unverified) | +30 to +40 | RBTR |
| 13 | **Silpoly PU4000 1.1 oz** (polyester; silicone one side, PU the other) | 0.06 mm [S20] | **50** finished (37 base) [S20] | – | – | – | 24.9/20.7 lbf/in [S20] | 6.0/4.6 lbf [S20] | – | **0 CFM**, HH ~4000 mm (~500 mm after 10 washes) [S20] | – | PU side tapeable (unverified); silicone side not | PET-like −40 [S15] | RBTR (price unverified) |
| 14 | Tyvek 1056D / 1443R | 6.3 / 6.1 mil (160 / 155 µm) | 54 / 43 [S21, S22] | – | – | **15/29** [S21] | 24.2/27.9 lb/in [S21] | Elmendorf 1.14/1.06 lb (~500 g) [S21] | – | **Gurley 21 s** [S21]: porous by design | – | corona + antistat treated [S21] | log resistivity ≤ 9.8 Ω/sq (antistat) [S21] | envelopes, house wrap, art supply |
| 15 | Polyolefin shrink film (cross-linked LLDPE, 45–100 ga) | 11–25 µm | ~14 at 60 ga (calc) | ~380 (55 kpsi) [S23] | ~6 | 110–120 [S23] | 103 MPa (15 kpsi) [S23] | **8–15 g/ply** [S23] | impact 8–15 in-lb [S23] | ~0 | film-film kinetic 0.30 [S23] | ~31 | −90 | shrinks 70 % at 260 °F [S23]: hair-dryer hazard |
| 16 | PTFE film / skived tape (floor face only) | 2.0 mil backing, 3.7 mil with adhesive (3M 5481, snippet) [S24] | ~110 film (calc, ρ 2.2 [S25]) | 500 [S25] | – | 140–335 (conflicting revisions) [S24] | – | – | – | ~0 | **0.05–0.10 vs polished steel** [S25]; PTFE-PTFE 0.04 [S10] | **19.4** [S13] | **−190** (most negative) [S15] | 3M 5480/5481 tape, ~$20–40 a roll (unverified) |

Floor reference values (for the "vs floor" column that has no film data):
oak-on-oak kinetic 0.48 along the grain, 0.32 across [S26]; wood-wood 0.25–0.5 [S10].
A CDC/Clemson study measured shoe friction on VCT but has no film values [S27].

## Notes

### 1. How modulus acts on the bag and on the hole rims

- Membrane tension T ≈ p·R. At p = 1000 Pa and a bag radius R = 0.1–0.2 m, T ≈ 100–200 N/m.
- Strain ≈ T / (E·t), using E·t from the table:
  - LDPE 3 mil (17 kN/m): ~0.6–1.2 %
  - PET 1 mil (~115 kN/m): ~0.1–0.2 %
  - silnylon: also ~1 % (fabric; from the tensile and elongation figures, unverified)
  - TPU 1 mil (0.2 kN/m): 50–100 %, so the bag grows and the footprint walks off the
    design and rule 3a's 40 cm box. Crowley US3513934 prefers thin PVC to stretchy rubber
    for exactly this reason (see `first_principles.md`).
- **Footprint.** An inextensible membrane gives footprint ≈ W / p. Any sheet with E·t ≥ ~5 kN/m
  is effectively inextensible here (≤ 4 % strain), and that covers every candidate except
  TPU. **Modulus doesn't change lift.**
- **Hole rims: blister and suction-closing.** These depend on bending stiffness D = E·t³/12,
  not on E·t. A rim lifts or closes when the Bernoulli suction across a 1–3 mm gap
  (≈ ½ρv², ~100–600 Pa at 13–32 m/s) times a ~10 mm rim width overcomes D/L² (all
  calc):
  - LDPE 76 µm: D ≈ 7.7 × 10⁻⁶ N·m
  - PET 23 µm: D ≈ 5 × 10⁻⁶ N·m (about the same as LDPE 3 mil; it gains on E, loses on t³)
  - PET 50 µm (2 mil): D ≈ 5 × 10⁻⁵ N·m, ~7× stiffer than LDPE 3 mil
  - silnylon: much floppier than its tensile numbers suggest (woven; unverified)
  - TPU: D ≈ 0

  So **yes, a stiffer sheet blisters less and closes less, but only via thickness³**. A 2-mil
  PET or a 6-mil LDPE (D ≈ 6 × 10⁻⁵, 2× the mass) both give a ~7× stiffer rim. The cheaper
  route to the same thing is a local stiffener: a 2-mil PET or tape ring round each 24 mm hole.
  That leaves the bag compliant and the rims stiff.
- Stiff, crinkly sheets (PET, HDPE, Tyvek) also hold creases. A crease at the footprint edge
  is a leak path that a soft LDPE sheet would have pressed flat. This is reasoning, not
  measured.

### 2. Tear and puncture (a part falling off costs ×0.8 under rule 4j; the spare skirt can be impounded under rule 2a)

- LDPE and LLDPE: Elmendorf 90–630 g at 1–1.5 mil [S1–S4], and a cut hole doesn't run.
  LLDPE elongates 570–870 % [S3], which is why trash bags use it.
- HDPE (7/40 g [S5]) and shrink film (8–15 g [S23]) split from any nick. Reject them.
- PET's tear initiation is high but propagation is low (unverified). A cut 24 mm hole without a
  tape ring is a split waiting to happen.
- Silnylon (13.4/10.1 lbf [S18]) and Silpoly (6.0/4.6 lbf [S20]) are ripstop: a nick stops at
  the next 3 mm grid line [S20].

### 3. Tape adhesion (the skirt is taped to the 10 mm lip wall)

- 3M classes anything under ~36 dyn/cm as low-surface-energy, "very difficult to bond" [S28,
  snippet]. PE is 31.6 [S13], so the current tape joint is already the weak point.
- PET (39), PVC (38–41.5) and nylon (43.9) [S13, S14] take ordinary tape far better.
- Silicone-coated faces (silnylon both sides, Silpoly one side) take almost no tape
  (unverified, common gear-making knowledge). They need a sewn or seam-sealed hem, or the
  tape must land on the PU face. On Silpoly PU4000 that means the PU side faces the lip wall.
- PTFE (19.4) needs silicone-adhesive tape (3M 5481 is silicone-adhesive [S24]) or etching
  [S25].

### 4. Static (the gym floor, the dust, and the PLA)

- AlphaLab series [S15]: LDPE/HDPE/PP −90, rigid PVC −100, flexible vinyl −75, EVA −55,
  PET −40, wood +7, nylon +30, PU +40, Teflon −190.
- A PE bag sliding on a wood floor (+7) charges strongly negative and pulls dust and lint onto
  the footprint (reasoning). PTFE is the worst for this; PET and nylon are milder.
- Tyvek 1056D is antistat-treated [S21] but porous (Gurley 21 s), so it is ruled out anyway.

### 5. Friction: what is known and what to measure

- Film-on-film: unslipped LDPE 0.60–0.75; slipped LDPE 0.10–0.23 [S12]; PET 0.4 [S7];
  shrink film 0.30 [S23]; PTFE-PTFE 0.04 [S10].
- Against steel: PE 0.2 [S10], nylon 0.4 [S10], PTFE 0.05–0.10 [S25].
- **Against wood, vinyl or a sealed hardwood floor: no source found.** Every film-on-floor
  value would be a guess.
- With a 0.025 N thrust margin, measure it.
  - Test: tape each sheet to a 100 g block, tilt a board of the actual floor type until the
    block slides steadily, and take μ = tan θ.
  - Do it with the PLA pad face too: the pad, not the sheet, carries most contact.
- Trash bags often carry slip additive (erucamide, 1700 ppm in a bag grade [S3]), which
  blooms to the surface over >100 h [S12]. An old bag may be slicker than a new one
  (reasoning from [S12]).

### 6. Rejected, and why (numbers)

- Uncoated ripstop: 1024.5 CFM [S17]. It can't hold pressure.
- Tyvek: Gurley 21 s porous [S21], 15–29 % elongation [S21], stiff, and holds creases.
- HDPE and shrink film: tear 7–40 g [S5, S23]. Shrink film also shrinks 70 % at 260 °F [S23].
- TPU: 8.3 MPa 100 % modulus [S16], so the bag grows 50–100 % at race pressure (calc).
- PVC tablecloth or shower curtain: ~127 g/m² at 4 mil (calc), nearly 2× the current mass.
  Chung (1997) says a light sheet helps heave stability (see `first_principles.md`).
  Plasticiser also makes it tacky on floors (unverified).
- PEVA: no datasheet found (unverified on every count).

### 7. Ranking (mass, airtight, tear, tape, friction known?)

| Rank | Pick | g/m² | Why | Watch |
|---|---|---|---|---|
| 1 | **Keep 3-mil LDPE/LLDPE (contractor bag or drop cloth)**; add a tape or 2-mil PET ring at each hole | 70 (calc) | proven by the workshop and the forum ("3 mil contractor bags", "garbage bag stretched"; `rules_track.md`); tear 90–630 g [S1–S4]; 1 % strain at bag tension (calc); cheap enough to impound a spare | tape adhesion (31.6 dyn [S13]) → wipe with alcohol, use a high-tack tape and overlap ≥ 15 mm; static −90 [S15] |
| 2 | **Silpoly PU4000 1.1 oz** (or silnylon 1.1 oz) | 50 (41) [S20, S18] | 30–40 % lighter than 3-mil LDPE; 0 CFM [S20, S18]; ripstop tear 4.6–13 lbf; abrasion > 8,000–10,000 rev [S20, S18]; Silpoly has a PU side to tape to | silicone face won't tape: needs a hem, or the PU side to the wall; no floor COF data; ~$10–15/yd (unverified) |
| 3 | **PET (Mylar) 1–2 mil** | 32–50 (calc) | lightest airtight film; E·t ≈ 115–250 kN/m (calc) so it doesn't stretch; 39 dyn → tape sticks [S13]; COF 0.4 film-film [S7]; −40 static [S15] | low tear propagation (unverified) → reinforce holes; creases; only 91–160 % elongation [S6, S7] |
| add-on | PTFE skived tape on the wear pad or the sheet's floor face | +~110 g/m² over the patch (calc) | μ 0.05–0.10 vs steel [S25], 0.04 PTFE-PTFE [S10] | −190 static [S15]; silicone-adhesive tape needed; no floor-COF data |

## Sources

| ID | URL | What it gave |
|---|---|---|
| S1 | https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000105161/0/en | ExxonMobil LD 2023.BW (LD 105) LDPE, 1.5 mil film, no slip/antiblock: ρ 0.923; 29/24 MPa; 260/640 %; 1 % secant 210/250 MPa; dart 100 g; Elmendorf 420/130 g; puncture 52 N / 1.7 J |
| S2 | https://www.dow.com/en-us/pdp.dow-ldpe-690-health-polymer.122950z.html | Dow LDPE 690: 2 % secant 181/207 MPa; 24.8/23 MPa; 420/670 %; Elmendorf 500/280 g; dart 150 g; ρ 0.92; not slip-modified (gauge not stated, likely 2 mil, unverified). Dow 310E: secant 175/185, Elmendorf 350/260 g |
| S3 | https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000000546/0/en | ExxonMobil C4LL 1018 (ex-LL 1001) LLDPE, 1.0 mil: ρ 0.918; 50/36 MPa; 570/870 %; 1 % secant 190/230 MPa; dart 90 g; Elmendorf 90/450 g; puncture 40 N / 2.9 J; applications include trash bags; the .74 grade has 1700 ppm slip |
| S4 | https://www.dow.com/en-us/pdp.dowlex-2045g-polyethylene-resin.7650z.html | Dowlex 2045G LLDPE: secant 205/232 MPa; Elmendorf 370/630 g; dart 220 g |
| S5 | https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000104576/0/en | ExxonMobil HD 5001 HDPE, 0.5 mil: ρ 0.950; 90/70 MPa; 330/430 %; 1 % secant 1100 MPa; dart 280 g; Elmendorf 7/40 g; grocery sacks and trash bags |
| S6 | https://people.physics.carleton.ca/~msd/tpc_archival_reports/results_2004/docs/mylar.pdf | DuPont Mylar bulletin (92 ga): modulus 710/740 kpsi; tensile 29/34 kpsi; elongation 116/91 %; ρ 1.39; creep 0.2 % after 1000 h at 3 kpsi. TAP's sheet repeats these: https://www.tapplastics.com/image/pdf/Tech_Data-_Mylars.pdf |
| S7 | https://polymerfilms.com/wp-content/uploads/2023/09/Mylar-S-Datasheet.pdf | Mylar S: dynamic COF 0.4 (D1894 film-film); ρ 1.40; 160/100 %; 29/37 kpsi; surface resistivity 10¹⁵ Ω/sq; yield 48 ga 42,200 in²/lb, 92 ga 21,800, 142 ga 14,000 |
| S8 | https://media.easycomposites.co.uk/datasheets/Mylar_A_50_to_125mic.pdf (search snippet) | Mylar A 50–125 µm modulus 3.6–4.1 GPa |
| S9 | https://www.curbellplastics.com/wp-content/uploads/2022/11/Curbell-Plastics-Flexible-Vinyl-Film-Data-Sheet.pdf | Flexible PVC film 0.004–0.040": tensile 3100/3000 psi; elongation 200/220 %; tear D1004 385 lb/in; heat shrink −6/+2 % |
| S10 | https://engineeringtoolbox.com/friction-coefficients-d_778.html | PTFE-PTFE 0.04; PTFE-steel 0.05–0.2; PE-steel 0.2; nylon-nylon 0.15–0.25; nylon-steel 0.4; wood-wood 0.25–0.5; polystyrene-polystyrene 0.5 |
| S11 | azom.com plasticised-PVC page (search snippet; URL not opened) | plasticised PVC 14–16 MPa, 180–280 % (unverified) |
| S12 | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8865809 and similar slip-additive patents (snippets) | unslipped LDPE film-film COF 0.60–0.75; 500–1000 ppm erucamide → 0.10–0.18 after > 100 h; 600 ppm blown LDPE 0.23 |
| S13 | https://www.accudynetest.com/polytable_03_print.html?sortby=cst | critical surface tension, dyn/cm: PTFE 19.4, PE 31.6, PP 30.5, PS 34, PVAc 35.3, PVC 37.9, PET 39, nylon 6,6 42.2, nylon 6 43.9 |
| S14 | https://cgi.surface-tension.de/solid-surface-energy.htm | PVC 41.5; PTFE ~20 |
| S15 | https://instructional-resources.physics.uiowa.edu/node/5006 (AlphaLab triboelectric series) | PU foam +60, solid PU +40, nylon +30, wood +7, cotton +5, PET −40, EVA −55, flexible vinyl −75, LDPE/HDPE/PP −90, UHMWPE −95, rigid PVC −100, Teflon −190 |
| S16 | https://solutions.covestro.com/en/products/dureflex/dureflex-pt1700s_000000000000803422 (search snippet; page 403) | Dureflex PT1700S TPU: UTS 45.9 MPa; 525 %; 100 % modulus 8.3 MPa; 300 % modulus 19 MPa; tear D1004 425 pli; Shore 80A; SG 1.23; 1 mil available |
| S17 | https://cdn.shopify.com/s/files/1/0261/6507/files/RBTR_Data_Sheet_-_1.0_oz_MONOLITE_Ripstop_Nylon.pdf | uncoated 20D nylon 6 ripstop: 35 g/m²; tear 1.6/3.0 lbf; tensile 22.3/24.8 lbf/in; air permeability 1024.5 CFM |
| S18 | https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silnylon.pdf | 1.1 oz silnylon: 34 g/m² base, 41 finished; 20D; 0.06 mm; silicone both sides; tear D1424 13.4/10.1 lbf; tensile 18.9/16.2 lbf/in; 0 CFM; HH ~2000 mm (~400 after 10 washes); abrasion > 10,000 rev; 147 cm wide |
| S19 | https://cdn.shopify.com/s/files/1/0261/6507/files/1.6_oz_HyperD_PU4000.pdf (search snippet; the PDF body did not decode) | HyperD PU4000 1.6 oz nylon: finished ~70 g/m² |
| S20 | https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silpoly_PU4000.pdf | 1.1 oz Silpoly PU4000: 100 % polyester 20D; 37 g/m² base, 50 finished; 0.06 mm; silicone one side, PU4000 the other; tear D1424 6.0/4.6 lbf; tensile 24.9/20.7 lbf/in; 0 CFM; HH ~4000 mm (~500 after 10 washes); seam 21.2/30.3 lbf; abrasion > 8,000 rev; 3 × 3 mm grid; 147 cm wide |
| S21 | https://polymerfilms.com/wp-content/uploads/2023/07/DuPont_Tyvek_1056D-Datasheet.pdf | Tyvek 1056D: 1.60 oz/yd² (~54 g/m²); 6.3 mil; tensile 24.2/27.9 lb/in; elongation 15/29 %; Elmendorf 1.14/1.06 lb; Gurley 21 s; corona + antistat, log resistivity ≤ 9.8; Parker smoothness 4.0 µm |
| S22 | https://water-protection.dupont.com/tyvek-graphics-na-product-selector (snippet) | Tyvek 1443R: 1.27 oz/yd² (~43 g/m²), 6.1 mil, soft structure |
| S23 | https://zoro.com/static/cms/enhanced_pdf/Sealer Sales Inc_SpecsheetxxPOFxxIRxxShrinkxxFilmxx066698.pdf | Sealer Sales IR cross-linked POF shrink film 45/60/75/100 ga: tensile 15,000 psi; 110–120 %; modulus 55,000 psi; Elmendorf 8/10/13/15 g/ply; film-film kinetic COF 0.30; impact 8–15 in-lb; shrink 70 % at 260 °F |
| S24 | https://multimedia.3m.com/mws/media/120500O/ and https://3m.com/3M/en_US/p/d/b40070599 (snippets; TDS 403) | 3M 5481 skived PTFE tape: 2.0 mil backing, 3.7 mil total, silicone adhesive; elongation 140–335 % (revisions disagree); a 0.17 value, possibly COF (unverified) |
| S25 | https://en.wikipedia.org/wiki/Polytetrafluoroethylene | PTFE COF 0.05–0.10 (vs polished steel); ρ ~2200 kg/m³; Young's modulus 0.5 GPa; surface treatment / corona needed for adhesion |
| S26 | https://us.misumi-ec.com/blog/coefficient-of-friction/ | oak-oak kinetic 0.48 parallel, 0.32 across grain |
| S27 | https://stacks.cdc.gov/view/cdc/91321 | shoe-on-VCT friction study: no film values |
| S28 | https://www.3m.com/3M/en_US/bonding-and-assembly-us/resources/science-of-adhesion/categorizing-surface-energy/ (snippet; page 403) | below ~36 dyn/cm = low surface energy, "very difficult to bond" |

Not found and marked unverified above: PEVA properties; film-on-wood, film-on-vinyl and
film-on-sealed-floor COF; Mylar Elmendorf tear; flexible-PVC modulus and density; silicone
surface energy; tape peel on PE; all prices.
