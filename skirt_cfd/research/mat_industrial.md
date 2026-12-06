# Skirt material: what industry uses, and what carries over to a 1 kPa, 2.7 kg pillow

Written 2026-12-05. Scope: air-caster / air-bearing diaphragms, full-size ACV skirt fabrics, then the
scaling argument and the light films/fabrics that copy the useful properties.

Tags: **[cited]** = read on the page given (quote or number from it). **[snippet]** = search-engine
summary only, page could not be opened (403/429/503). **[derived]** = my arithmetic from cited numbers
(script: scratchpad `matcalc.py`, formulas given inline). **[unverified]** = from memory, not checked.

Research limits: the session's web-search budget ran out part-way. Not found / not readable: AeroGo or
Hovair diaphragm **thickness**, Rolair and Solving diaphragm materials, Valeron cross-laminated film
numbers, Tyvek thickness/modulus, PU-coated 70D ripstop tear data, and **any measured friction
coefficient of PE film or coated fabric on wood, vinyl or sealed gym floors**. These are flagged below.

---

## 1. Numbers first

### 1.1 Our operating point (from the task brief and [derived])

| Quantity | Value | Basis |
|---|---|---|
| Bag pressure p | 500-1050 Pa | task brief |
| Free-sheet radius of curvature R | 0.05-0.12 m (assumed range) | geometry, 65 mm free sheet per side |
| Membrane tension T = p R | **25-126 N/m** (p 500: 25/40/60; p 700: 35/56/84; p 1050: 52/84/126 for R 0.05/0.08/0.12) | [derived] |
| Thrust margin | 0.025 N | task brief |
| Floor contact load that eats the whole margin, N = 0.025/mu | mu 0.04: 64 gf; 0.1: 25 gf; **0.2: 12.7 gf**; 0.25: 10 gf; 0.6: 4.2 gf; 0.85: 3.0 gf | [derived] |
| Contact distance per run | ~2.3 m (1.85 m timed + up to 0.45 m run-up) | rules_track.md rule 6d |

### 1.2 Industrial reference points

| Item | Value | Source |
|---|---|---|
| Air-caster film gap | "0.08 to 0.13 mm" (.003-.005 in) | [cited] AeroGo ACP2023 https://www.aerogo.com/wp-content/uploads/2023/04/ACP2023-Air-Caster-Principle-spec-sheet-elec.pdf |
| Air-caster supply | 25 psi standard (172 kPa), 50 psi heavy | [cited in aircaster_pillow.md] AeroGo FAQ https://www.aerogo.com/about/faqs/ |
| Air-caster towing friction | 0.005 x load (0.001 on perfect floor) | [cited in aircaster_pillow.md] same FAQ |
| SR.N6 cushion | depresses water by ~765 Pa (~78 mm H2O) | [cited] https://en.wikipedia.org/wiki/Hovercraft |
| LCAC | 26.8 m x 14 m, 185 t full load -> mean footprint pressure **~4.8 kPa** (upper-bound area, so cushion p is at least this) | dims [cited] https://en.wikipedia.org/wiki/Landing_Craft_Air_Cushion ; pressure [derived] 185000 x 9.81 / (26.8 x 14) |
| ACV skirt base-fabric weights studied | **300-1275 g/m2** (base fabric alone, before rubber) | [snippet] TRID abstract https://trid.trb.org/View/45818 |
| Neoteric light hovercraft old skirt | 16 oz neoprene-coated nylon (= 542 g/m2 if oz/yd2) "too expensive and heavy" | [cited] Trelleborg https://www.trelleborg.com/en/engineered-coated-fabrics/about-us/coated-material-stories/skirting-the-issue ; g/m2 [derived] |
| Hobby bag skirts (Universal/Sevtec) | 18 oz vinyl-coated nylon, both sides (= 610 g/m2) | [snippet, 2006 newsgroup post] https://groups.google.com/g/alt.rec.hovercraft/c/hDxWVkB8i2c |
| CSM-coated polyamide skirt fabric | 0.3 mm single-side: 250 +/- 60 g/m2, tear >= 2 daN; 1.3 mm loop-skirt: 1420 +/- 120 g/m2 | [snippet] Orca/Pennel & Flipo https://directindustry.com/prod/orca-pennel-flipo/product-102195-2698141.html |

### 1.3 Candidate light materials (all numbers per source; blanks = not found)

| Material | Areal mass | Thickness | Stiffness / strength | Tear | Air leak | Floor-face mu | Price (US) |
|---|---|---|---|---|---|---|---|
| **LLDPE film 3 mil (current)**, e.g. Uline S-12949C clear, "LLDPE", 0% recycled | **70 g/m2** [derived 76 um x 0.92 g/cm3] | 76 um | 2% secant modulus 194 MD / 233 TD MPa (DOWLEX 2045, 2 mil) -> Et ~16 kN/m [derived] | Elmendorf 900 MD / 1200 TD g at 2 mil (DOWLEX 2045) -> ~1350/1800 g (13/18 N) at 3 mil if linear in gauge [derived] | impermeable | PE on PE / PE on steel ~0.2 (one value, static/kinetic not split) [cited] https://www.engineeringtoolbox.com/friction-coefficients-d_778.html | 15 bags 36 x 58 in, $21-22 -> ~$1.40-1.47 per bag (2.7 m2 of film) [cited] https://www.uline.com/Product/Detail/S-12949C/Trash-Liners-Bags/Uline-Contractors-Bags-44-55-Gallon-3-Mil-Clear |
| LLDPE film 2 mil (lighter variant) | 47 g/m2 [derived] | 51 um | Et ~11 kN/m [derived] | 900/1200 g [cited, DOWLEX 2045 at 2.0 mil] https://www.dow.com/en-us/pdp.dowlex-2045-polyethylene-resin.24764z.html | impermeable | ~0.2 (as above) | not looked up |
| **Tyvek HomeWrap** (flash-spun HDPE) | **1.8 oz/yd2 = 61 g/m2** | not given | breaking strength 30/30 lb/in (5.25 kN/m) ASTM D882 | trapezoid tear 8/6 lb (36/27 N) ASTM D1117 | < 0.004 cfm/ft2 at 1.57 psf (0.020 L/s/m2 at 75 Pa); Gurley 1200 s/100 cc | HDPE surface, assume ~0.2 [unverified] | sold in 9-10 ft rolls (price not looked up) |
| | all Tyvek numbers [cited] DuPont HomeWrap info sheet https://res.cloudinary.com/amerhart/image/upload/Documents/Product/Tyvek%20HomeWrap%20Information%20Sheet | | | | | | |
| **1.1 oz Silpoly PU4000** (20D polyester ripstop, silicone one side, PU other) | **50 g/m2** finished (37 base) | 0.06 mm | tensile 24.9/20.7 lbf/in (4.4/3.6 kN/m) ASTM D5034 | 6.0/4.6 lbf (27/20 N) ASTM D1424 (Elmendorf) | 0 cfm (ASTM D737); hydrostatic head ~4000 mm (~39 kPa) | not found | Ripstop by the Roll (price not read) |
| | all Silpoly numbers [cited] https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silpoly_PU4000.pdf | | | | | | |
| 1.1 oz Silnylon (20D nylon, silicone both sides) | 41 g/m2 finished | 0.06 mm | 18.9/16.2 lbf/in (3.3/2.8 kN/m) | 13.4/10.1 lbf (60/45 N) ASTM D1424 | 0 cfm; HH ~2000 mm | not found | Ripstop by the Roll |
| | all Silnylon numbers [cited] https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silnylon.pdf | | | | | | |
| 1.9 oz (70D) PU-coated ripstop nylon | "~2.5 oz/yd2 with PU coating" (~85 g/m2 [derived]) | | | 21.9/18.0 N "ASTM 2261" (Ottertex listing) [snippet]; 115/75 lb (Rocky Woods, no method, implausible for this weight) [snippet] | PU, airtight | not found | RBTR, Walmart, fabricwholesaledirect [snippet] https://ripstopbytheroll.com/products/1-9-oz-pu-coated-ripstop-nylon |
| Rubber / neoprene sheet | heavy (density 1.2-1.4 g/cm3 [unverified]) | | elastic: AeroGo-type compliance | | | rubber on dry concrete 0.6-0.85; on dry asphalt kinetic 0.5-0.8 [cited] engineeringtoolbox (above) | |
| PTFE (reference for a friction face) | | | | | | PTFE on PTFE 0.04 static and kinetic; PTFE on steel 0.05-0.2 [cited] engineeringtoolbox | |
| Nylon (reference) | | | | | | nylon on nylon 0.15-0.25; nylon on steel 0.4 [cited] engineeringtoolbox | |

**Missing and important:** no source found for any of these films/fabrics sliding on **wood, vinyl
tile or sealed gym floors**. The engineeringtoolbox table has no plastic-on-wood pair (wood on wood
0.25-0.5). The test method is ASTM D1894 (sled on plane) [snippet]. A 5-minute bench test (weighted
sled of each film on the actual floor, spring scale) is worth more than anything I could find online.

---

## 2. Air casters / air bearings: what they use and why

| Maker | Diaphragm | Why (their words) | Source |
|---|---|---|---|
| AeroGo, Standard "N" | "reinforced Neoprene face"; "used in over 80% of applications" | "more compliant & better able to navigate over small irregularities than stronger/stiffer models"; "lowest relative air consumption for a given size because of its high compliance torus design"; "perform to specification with virtually no wear"; "Best for low-load/low pressure applications" | [cited] AeroGo Selection Guide (text extracted) https://aerogo.com/pdf/Aero-Caster_Selection_Guide_ACG2011.pdf |
| AeroGo, Urethane "U" | "special wear-resistant Urethane face construction", "stiffer/stronger torus face" | "Superior resistance to severe abrasion"; "Less forgiving of low-load/low pressure conditions. Slightly higher air consumption due to stiffer/stronger torus face"; "10% of applications" | [cited] same |
| AeroGo, Gapmaster | not stated | "Specially designed to cross gaps and steps. Somewhat higher friction and lower load range"; "Ensures full torus bag inflation at low pressure" | [cited] same |
| AeroGo, all | landing pads | "Prior to inflation, the load is solidly supported on landing pads. The pads protect the air caster torus bag from being crushed when the load is at rest." | [cited] ACP2023 (above) |
| Airfloat (Barron) | "100% urethane diaphragm", "completely homogeneous material", "highly elastic" | "A fabric-reinforced diaphragm cannot stretch and will normally tear" if run without its film; fabric weave bumps can cause "a non-uniform air film thickness"; claims "lower drag forces and less air consumption than ... fabric-reinforced diaphragms" (competitor marketing) | [cited] https://www.barroneq.com/product/air-float-air-casters/ |
| Hovair A-type | "tough urethane fabric" on an aluminium backplate | heavier loads, lower air pressure, less air, "most economical and longest-wearing" | [snippet, page returned 503] https://www.hovair.com/?p=7494 |
| Hovair floor note | | vertical projections "could damage the fabric of an air bearing diaphragm" | [snippet] hovair.com |
| Aerofilm | A-type polyurethane membrane; neoprene variant; max 2 barg / 30 psi | abrasion resistance | [snippet, 403] https://www.directindustry.com/prod/aerofilm-systems/product-245889-2787016.html |
| Rolair, Solving | **not found** | | |
| Diaphragm thickness (any maker) | **not found** | | |

Why these choices make sense at *their* operating point (my reading, [derived] from the above):
- At 172 kPa and a 0.1 mm film, the diaphragm must **seal** against the floor and still let a
  uniform film form. Compliance (neoprene) lets the face follow floor waviness so the film stays
  even; this is exactly why AeroGo calls the compliant torus the lowest-air-use one.
- They do not touch the floor while running, so their face friction coefficient is irrelevant
  in service; landing pads take the load at rest. Wear only matters on rough floors (urethane).
- Tension in a 172 kPa torus of a few cm radius is kN/m: fabric reinforcement or thick
  urethane is needed for strength. None of this applies at 1 kPa.

## 3. Full-size ACV skirts: what they use and why

| Fact | Source |
|---|---|
| LCAC skirt: "nylon base cloth and an elastomer coating ... proprietary neoprene or natural rubber formulation, depending on the component" (AEF, a Navy supplier) | [snippet, 403] https://www.environmental-expert.com/products/hovercraft-skirts-fabric-704035 |
| Trelleborg skirt fabric: "a polyamide fabric coated on two sides with neoprene", made to "cushion the weight of a hovercraft against seawater, ice and sand", "high abrasion resistance" | [cited] https://marinefabricatormag.com/?p=1559 |
| Neoteric: skirts "wore out too quickly" on ice, sand, concrete; packcloth lacked durability, "neoprene-type material is required"; 16 oz neoprene-coated nylon "too expensive and heavy"; wanted abrasion resistance yet "light enough" and air-retentive | [cited] Trelleborg story (above) |
| Lab study of rubberised nylon skirt fabrics (300-1275 g/m2): wet soaking cut tear resistance, more for heavier fabrics; "lighter fabrics have greater life than heavier fabrics" when stressed relative to breaking load | [snippet] https://trid.trb.org/View/45818 |
| Musthane: skirts "from rubber coated fabrics" for "strong resistance to abrasion, pressure" over water, swamp, ice, earth | [cited] https://www.musthane.com/?p=3680 |
| Hobby: neoprene-coated nylon tougher than vinyl but hard to glue (sewn seams); a Sevtec-imitation vinyl skirt wore out fast | [snippet] alt.rec.hovercraft (above) |
| Canadian patent 2528986 (skirt material): base fabric ~5-11 oz/yd2 plus mostly natural-rubber outer compound (often with SBR/polybutadiene) | [snippet, 429] https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/2528986/summary.html |

Why (my reading): ACV cushion pressure is the **same order as ours** (0.77 kPa SR.N6, ~4.8 kPa LCAC
mean) but the skirt radius is metres, so T = pR is kN/m to tens of kN/m; the craft runs at tens of
knots over water spray, sand and ice for hundreds of hours, and the skirt "flagellates" (flaps at
high speed, Neoteric's test rig is named for it). Skirt **life** sets the material: abrasion- and
flex-resistant rubber over a woven nylon carrier, the rubber also seals. Even there, lighter lasts
longer per unit strength (TRID), and lighter skirts help heave stability (Chung 1997, per first_principles.md).

## 4. Scaling argument: which properties matter for us

### 4.1 Strength: irrelevant (any film has a large margin)
- T = 25-126 N/m [derived]. 3 mil LLDPE: stress 0.66-1.58 MPa; Tyvek breaks at 5250 N/m (>40x);
  silpoly 3600-4400 N/m (>28x); silnylon 2800-3300 N/m (>22x) [derived from cited].
- LLDPE yield is roughly 8-12 MPa [unverified], so ~6x margin on yield at the worst case.
- Conclusion: we do **not** need reinforcement, coated woven fabric or rubber for strength.
  The industrial reasons for heavy fabric (kN/m tension, flagellation, hundreds of hours) are absent.

### 4.2 Extensibility: want Et >> T (keep the bag shape fixed across 9.9-12.2 V and 1.7-2.73 kg)
- Strain = T/(E t). 3 mil LLDPE (Et ~16 kN/m): **0.31-0.75 %**; 2 mil: 0.47-1.12 % [derived].
  Over a 65 mm free sheet that is 0.2-0.5 mm, small next to the cushion geometry.
- Rubber is the opposite: AeroGo wants elastic compliance because the film is 0.1 mm; Crowley
  US3513934 rejects rubber as "too elastically stretchable" for low-pressure bags (per
  aircaster_pillow.md). A rubber sheet of E ~2-5 MPa [unverified] at 0.8 mm would strain ~3-8 % and
  change with pressure: footprint (~W/p) would wander with pack voltage.
- Creep: the newsgroup/forum note "garbage bag ... stretched" (rules_track.md) is thin LDPE at 3-4x
  our stress. LLDPE creep over a 1-3 min run at <=1.6 MPa should be small [unverified]. Woven
  fabrics have a low initial modulus from yarn crimp [unverified], so a light ripstop is not
  automatically stiffer than LLDPE at 100 N/m. Tyvek is a bonded nonwoven and is stiff in-plane
  [unverified number].
- What industry calls "compliance" (good) is **out-of-plane**: slack that drapes over floor bumps.
  At 1 kPa every candidate film is compliant out-of-plane; slack, not modulus, sets it.

### 4.3 Bending stiffness at the hole rims: no film matters; only a rigid ring does
- Bending length l = sqrt(B/T), B = E t^3/12. 3 mil LLDPE: B = 7.7e-6 N m -> **l = 0.25-0.39 mm**;
  2 mil: 0.14-0.22 mm [derived]. Any film, tape patch or 60 um fabric is a pure membrane at the
  scale of a 24 mm hole; it cannot hold a hole rim open against the 1-3 mm suction zone.
- For l to reach the hole radius (12 mm) you need B = T r^2: a **PLA ring 0.29-0.39 mm thick**
  (E 3.5 GPa [unverified]) does it. The existing **0.48 mm PLA pad** gives l = 16-25 mm [derived].
  So: a hole that must not be sucked shut should go **through a printed rigid part** (the pad,
  or a thin printed washer under the tape patch), not through film. This is geometry, not
  material choice.

### 4.4 Areal mass: a weak lever among films, a strong one against rubber
- Static: m g / p = 0.06-0.10 % for 41-70 g/m2 films, 0.8 % for 542 g/m2 and 2 % for 1420 g/m2
  at 700 Pa [derived]. Negligible either way.
- Dynamic (heave / flutter, Chung 1997 "reducing skirt mass is effective"): membrane wave speed
  c = sqrt(T/m). With the air's added mass (~0.038 kg/m2 both sides for a 0.1 m wavelength,
  rho lambda/2pi per side [unverified formula, potential flow]), 41 g/m2 -> 251-389 Hz,
  70 g/m2 -> 215-333 Hz, 542 g/m2 -> 93-144 Hz (lambda = 0.1 m, T 50-120 N/m) [derived].
  Going from 70 to 41-50 g/m2 raises frequencies only ~10-17 % because the air mass is a third
  to half of the total. Going to rubber-coated fabric would lower them ~2.3x and add inertia that
  feeds the bag-bounce.

### 4.5 Wear: irrelevant over our life, but puncture/notch tear is not
- Contact distance is a few metres per run; silnylon is rated >10,000 Martindale revolutions
  (ASTM D4966) [cited, RBTR sheet]. Abrasion (the ACV driver) will not wear out any candidate in a season.
- What fails a small bag: a **notch at a hole or tape edge growing into a rip** (workshop table:
  "A hole tears into a rip"). That is tear propagation: Elmendorf / D1424. LLDPE 3 mil ~13-18 N
  [derived], silnylon 45-60 N, silpoly 20-27 N, Tyvek trapezoid 27-36 N (different test).
  Polyester (PET/Mylar) film is notorious for low notched tear [unverified]: avoid.
- Puncture from grit at set-down: the pad takes it (same role as AeroGo landing pads).

### 4.6 Friction of the floor face: the one material property that maps straight to race time
- Allowed accidental contact load is ~12.7 gf at mu 0.2 but only 3-4 gf at rubber's 0.6-0.85
  [derived]. Rubber/neoprene faces (industry's favourite) are the **worst** choice for us.
- PE (film, Tyvek) ~0.2 and nylon 0.15-0.25 are similar; PTFE 0.04-0.2 is the best common surface
  [cited table]. Silicone and PU coatings: no number found; rubbery coatings tend to grip [unverified].
- Texture: Barron says weave bumps make the film "non-uniform"; at our 0.2-0.8 mm hem gap a 60 um
  ripstop texture (1 x 1 mm or 3 x 3 mm grid) is 8-30 % of the gap [derived]. A smooth film face is
  preferable where the sheet nears the floor.

### 4.7 Tape adhesion: the practical constraint that kills some fabrics
- PE (film, Tyvek) is a low-surface-energy plastic; acrylic packing tape holds poorly [unverified;
  matches the brief's note]. Silicone faces (silnylon both sides, silpoly one side) reject almost
  all pressure-sensitive tapes [unverified]: the sheet is taped round the lip with its **floor face
  outward**, so the floor face must also be the tape face. Silnylon is therefore out; silpoly only
  works PU-face-out.
- Rule 4j: a peeling pad or patch costs x0.8 (rules_track.md). Whatever the film, the tape lap must
  be tested at full pressure for a few minutes.

## 5. Which light materials copy the good industrial properties

| Industrial property we want | Why it carries over | Light material that has it |
|---|---|---|
| Out-of-plane compliance (AeroGo N: lowest air use, follows small irregularities) | floor has "small imperfections" (rule 6c) | any thin film with slack; LLDPE drapes best [unverified ranking] |
| Homogeneous smooth face (Barron: weave bumps -> non-uniform film) | 0.2-0.8 mm gap | LLDPE film; Tyvek is smooth-ish nonwoven [unverified]; ripstop is not |
| Airtight | bag must hold 0.5-1 kPa | LLDPE, silpoly (0 cfm), Tyvek (0.27 L/s/m2 at 1 kPa if linear -> ~0.07 L/s for 0.25 m2 vs 5-15 L/s supply, negligible [derived]) |
| Inextensible in-plane (ACV fabric carrier; Crowley's thin PVC) | footprint ~W/p must not drift with voltage/load | 3 mil LLDPE adequate (0.3-0.75 % strain); Tyvek and polyester ripstop likely stiffer [unverified] |
| Light (TRID: lighter lasts longer; Chung: lighter = steadier heave) | heave/bounce | silnylon 41, silpoly 50, LLDPE 2 mil 47, Tyvek 61, LLDPE 3 mil 70 g/m2 |
| Landing pad carries load at rest (AeroGo) | protects bag at set-down/launch | the PLA wear pad (keep), ideally with a low-mu face |
| NOT wanted: abrasion-resistant rubber face, fabric reinforcement, heavy coating | they buy life at kN/m tension and high speed; for us they add mass and friction | - |

## 6. Ranking

1. **Virgin 3 mil LLDPE (keep, but specify it).** 70 g/m2, Et ~16 kN/m (<=0.75 % strain), Elmendorf
   ~13-18 N, smooth, airtight, mu ~0.2, ~$1.45 a bag (Uline S-12949C, LLDPE, 0 % recycled). It is
   the small-scale analogue of AeroGo's compliant torus. Avoid recycled-content or "trash bag"
   film of unknown resin [unverified concern: gels and lower tear].
2. **1.1 oz Silpoly PU4000, PU face out (test candidate).** 50 g/m2 (-29 %), 0 cfm, hydrostatic
   head ~39 kPa, tensile 3.6-4.4 kN/m, D1424 tear 20-27 N, ripstop grid stops a hole-rim rip; polyester
   creeps less than nylon [unverified]. Risks: woven texture on the floor face, unknown mu of the PU
   face, tape on PU untested.
3. **Tyvek HomeWrap (test candidate).** 61 g/m2, 5.25 kN/m break, trapezoid tear 27-36 N, air barrier
   (<0.004 cfm/ft2 at 75 Pa), HDPE face (mu ~ PE). The "stiffer urethane" end of the analogy: likely
   less stretch, but stiffer/papery, so it creases and may conform worse and use more air (AeroGo's
   urethane trade-off) [unverified for Tyvek]. Same low-surface-energy tape problem as PE.

Not recommended: neoprene/natural-rubber/urethane sheet or coated heavy fabric (mass, stretch, mu
0.6-0.85); 1.9 oz PU-coated nylon (~85 g/m2, heavier than what we have, PU face friction unknown);
silnylon (tape will not hold on silicone); PET/Mylar (notch tear); thin kitchen bags (creep).

Design implication independent of material (from 4.3 and 4.6): put the air holes through the rigid
PLA pad or a printed rim washer, and give the pad, the only part that is meant to touch, the
lowest-mu face available (PTFE film tape, mu 0.04-0.2 vs PE ~0.2) [PTFE tape availability/adhesion
unverified].

## 7. Open items worth a bench test (cheap, decisive)
- mu of LLDPE, Tyvek, silpoly-PU, PTFE tape on the actual floor and on plywood, ASTM D1894-style sled.
- Tape lap on each film at 1 kPa for 10 min (rule 4j).
- Strain of a 3 mil LLDPE strip under 120 N/m (e.g. 25 mm strip, 3 N) over 3 min.
