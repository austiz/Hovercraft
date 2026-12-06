# Pillow skirt materials: ranked picks (final, 2026-12-05)

**Scope.** The best material for each of four jobs on the taped pillow skirt (no centre tie):
the sheet, the wear pad, the tape and hole patches, and the floor face. This replaces the draft
after three skeptic reviews (physics, evidence, practical/rules). It combines `mat_hobby.md`,
`mat_industrial.md`, `mat_properties.md`, `mat_pad_tape.md`, `mat_scoring.md`, `buy_pad_tape.md`,
`first_principles.md` (FP), `aircaster_pillow.md` (AP), `hole_law_fit.md`, `film_impinge.md`
and `rules_track.md`.

**No new web searches.** The session's web-search budget was used up before this step (a
search attempted while writing this file was refused). Every URL below is one a researcher or
skeptic read, or a search snippet where marked. Three pages returned 403 to the skeptics (3M
9472LE, 3M 5421 PDF, Zoro), so their numbers stay **unverified**. Numbers worked out here are
**[calc]**. Anything from memory is **unverified**.

## Bottom line

**The material does not decide whether this skirt floats. Geometry does.** At 12.2 V the
model puts 1.4–26 N of the craft on the pad (FP §7 table). The bag-to-centre pressure loss is
68–1011 Pa, against a lift-off budget δ_max of only 5–25 Pa (FP eq. 10). No sheet, pad face or
tape closes that gap. Hole position, hole size and how far the holes stand off the floor have
to close it, and the pillow-optimisation sims will set those. Materials matter in two ways
only:
1. **Once it floats,** the parts that still brush the floor should have the lowest-friction
   face.
2. **Nothing may tear, creep or peel off.** Rule 4j: anything that falls off costs ×0.8.

| Job | Pick | Confidence |
|---|---|---|
| Sheet | Clear 3 mil virgin LLDPE contractor bag, a known grade (Uline S-12949C) | **High** |
| Pad face | UHMW-PE tape on the pad, trimmed to the pad outline | **Medium** (helps only after geometry stops the pad sitting) |
| Pad body | Keep the printed 0.48 mm PLA disc for now; 3/16 in foam board + UHMW is the candidate if the sims want stand-off | **Low**: a sim output |
| Hole patches | PE greenhouse repair tape on the **bag (inside) face**; floor face left as bare film | **Medium** |
| Pad-to-film bond | Greenhouse tape (or Tuck) ring over the pad edge onto the film | **Medium-low** (needs the peel and set-down tests) |
| Lip wrap | PE-rated acrylic sheathing tape: blue Tuck Tape 21908, or DuPont Tyvek tape bought locally | **Medium-high** |
| Floor face | Nothing applied to the sheet; UHMW only on the pad; PTFE as the A/B | **High** for "nothing on the sheet", **medium** for UHMW over PTFE |

---

## 1. Operating numbers

| Quantity | Value | Source |
|---|---|---|
| Thrust margin | 0.025 N | task brief. FP §7(e) instead quotes thrust ~0.3–0.5 N (unverified); either way it is far below the contact drag below |
| Load allowed on the floor, N = 0.025/μ | μ 0.1 → 25 gf; 0.2 → 12.7 gf; 0.3 → 8.5 gf; 0.6 → 4.2 gf | [calc] |
| Model pad contact force at 12.2 V | 1.4 N (orifice bound) to 26 N (curtain laws) | FP §7 table |
| Drag from that at μ 0.1 (UHMW) | 0.14–2.6 N, which is 6–100× the margin | [calc] |
| Bag pressure, footprint pressure | 690–1050 Pa | FP §5 table |
| Lift-off budget δ_max (eq. 10) | 4.7–26.7 Pa at T 60–100 N/m and hole stand-off h_h 0.2–0.4 mm; 58 Pa at h_h 1 mm | FP §7 |
| Actual loss δ = p_b − p_c | 68 Pa (orifice only, 6 L/s) to 784–1011 Pa (curtain laws) | FP §7 table |
| Sheet tension T | 25–126 N/m (`mat_industrial.md` §1.1); one model uses 8 N/m (AP) | see open question 4 |
| Seal gap at the hole ring | 0.17–0.45 mm | FP §5 table |
| Weight terms in eq. 10 (r_p 70 mm, r_h 100 mm) | PLA pad 9.2 g → 4.0 Pa; 3 mil sheet 70 g/m² → 0.69 Pa | [calc] from FP eq. 10 |

**Correction to the draft:** the draft called pad mass "the bigger lever". The arithmetic was
right, but both weight terms (0.7–4 Pa) are rounding errors next to a δ of 68–1011 Pa. The
stand-off term 4T·h_h/(r_h² − r_p²) is the one that moves (58 Pa at h_h 1 mm, T 80 N/m). So pad
bodies are ranked by the stand-off they give per gram, and mass breaks ties only.

---

## 2. Property table: shortlisted candidates

### 2.1 Sheets

| Property | 3 mil LLDPE bag (pick) | 1.1 oz Silpoly PU4000 | 4–6 mil LDPE sheeting | HDPE film (rejected, for scale) |
|---|---|---|---|---|
| Thickness | 76 µm | 0.06 mm [RBTR] | 102–152 µm | n/a |
| Areal mass | 70 g/m² [calc: 76 µm × 0.92 g/cm³; density unverified] | 50 g/m² finished [RBTR] | 93–140 g/m² [calc] | n/a |
| Stiffness | 2 % secant 194/233 MPa MD/TD [Dow 2045] → E·t ≈ 16 kN/m [calc] | tensile 24.9/20.7 lbf/in [RBTR] | similar resin, ×1.3–2 thickness (unverified) | n/a |
| Strain at T = 25–126 N/m | 0.16–0.8 % → 0.1–0.5 mm on 65 mm of free sheet [calc] | not measured | lower [calc] | n/a |
| Elongation at break | 570/870 % [ExxonMobil 1018] | n/a | n/a | n/a |
| Elmendorf tear | 1018 at 1 mil: **90 g MD / 450 g TD**; Dowlex 2045 at 2 mil: 900/1200 g | 6.0/4.6 lbf (27/20 N), D1424, ripstop grid 3 × 3 mm [RBTR] | scales with gauge (unverified) | HD 5001 at 0.5 mil: 7/40 g |
| Tear per mil vs HDPE | 1018 ≈ 6× in both directions; 2045 ≈ 7–32× [calc] | n/a | n/a | 1× |
| Air permeability | airtight film | 0 CFM [RBTR] | airtight | airtight |
| Floor-face μ | unknown, 0.2–0.6 (see §6 item 1) | PU face 0.3–0.5 (unverified) | as LLDPE | n/a |
| Tape takes on it | poorly: PE 31.6 dyn/cm [Accudyne]; 3M calls < 36 "very difficult" (snippet) | PU face yes; silicone face no | as LLDPE | as PE |
| Triboelectric | PE −90 vs wood +7 [uiowa AlphaLab table] | n/a | as PE | as PE |
| Price, US | Uline S-12949C: $22 / carton of 15 bags ($21 at 3+), 36 × 58 in, 0 % recycled, in stock | not read | ~$1–3 per sheet (unverified) | n/a |

Sources:
- Uline S-12949C: https://www.uline.com/Product/Detail/S-12949C/Trash-Liners-Bags/Uline-Contractors-Bags-44-55-Gallon-3-Mil-Clear. "3 Mil", "LLDPE", "0 % recycled", clear, 15 bags, $22 / $21 (checked by two skeptics).
- Dowlex 2045: https://www.dow.com/en-us/pdp.dowlex-2045-polyethylene-resin.24764z.html. 2 % secant 194/233 MPa; Elmendorf 900/1200 g at 2.0 mil; "Slip: No".
- ExxonMobil LL 1018: https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000000546/0/en. Elmendorf 90 g MD / 450 g TD at 1 mil (D1922); elongation 570/870 %. Only variant 1018.74 carries 1700 ppm slip; the others list no slip.
- ExxonMobil HD 5001: https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000104576/0/en. Elmendorf 7/40 g at 0.5 mil.
- RBTR Silpoly PU4000: https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silpoly_PU4000.pdf. Every figure in the column, plus "Silicone coated one side, PU4000 other side" and abrasion > 8,000 revolutions.
- Surface energy: https://www.accudynetest.com/polytable_03_print.html?sortby=cst (PE 31.6 dyn/cm).
- Triboelectric series: https://instructional-resources.physics.uiowa.edu/node/5006.
- 5 mil classroom skirt: https://cse.unl.edu/~carrick/courses/2011/436/lab1/lab1.pdf (search summary). 6 mil on a person-carrying craft: https://dept.aem.umn.edu/~./faculty/flate001/Space_Week_docs_NE_MS_March_2018/Additional%20hovercraft%20comments.doc.

**Tear corrections from the draft.** The draft's "370–1200 g" and "10–100× HDPE" were
misquoted. Per mil, LLDPE is about 6–32× HDPE. MD tear in 1018-type film is only 90 g, so a nick
running along the bag's machine direction is the weak case. The bench test nicks both ways.

### 2.2 Pad faces and bodies

| Candidate | Thickness | Mass on a 140 mm disc [calc] | μ (source, setup) | Adhesive | Notes |
|---|---|---|---|---|---|
| Bare PLA (now) | 0.48 mm | 9.2 g (PLA 1.24 g/cm³, unverified) | 0.35–0.55 (pin-on-disc, search summary, `mat_pad_tape.md` §2) | n/a | printed, exists |
| UHMW tape face (WOD SPT7A 3 in, or CS Hyde 10 mil) | +0.18–0.25 mm | +2.6–3.7 g | 0.12 (Fox 2016, ASTM D3702 vs steel at 2.77 kg/cm², 253 mm/s); 0.07 (Interstate, snippet, unverified) | WOD: acrylic (listing title, `buy_pad_tape.md` 1a); 3M 5421: rubber (`buy_pad_tape.md` 1g) | 3M: friction "exceeded only by PTFE" (snippet, unverified, PDF 403) |
| Skived PTFE tape 3 mil (B01E659IFW) | +0.08 mm | +1 g (unverified) | 0.10 (Fox 2016); 0.05–0.10 vs steel (Wikipedia) | silicone: sticks to PLA or paper, poorly to LDPE (`buy_pad_tape.md` §2) | wears faster (unverified); −190 triboelectric vs UHMW −95 |
| HDPE 1/32 in disc | 0.8 mm | ~12 g (`buy_pad_tape.md`) | 0.28 (Fox 2016) | n/a | no advantage over PLA + UHMW |
| 3/16 in foam board + UHMW face | ~5 mm | ~6 g board (at ~400 g/m², **unverified, weigh one**) + 2.6–3.7 g tape | 0.07–0.12 face | acrylic on paper face | paper face may scuff and soak up moisture (unverified) |

Sources:
- Fox 2016, *LUBE Magazine*: https://www.toxicdocs.org/d/38EqNRxZqNR58VrL3wk4GjY3. PTFE 0.10, UHMW 0.12, HDPE 0.28, LDPE 0.60 on the ASTM D3702 thrust washer. **Caveat (skeptic 2):** that is steel under ~27 N/cm²; a pad brushing a floor at a few grams is a different regime. The ranking probably carries over, the absolute values may not.
- PTFE: https://en.wikipedia.org/wiki/Polytetrafluoroethylene.
- 3M 5421/5423: https://multimedia.3m.com/mws/media/96282O/3m-tm-uhmw-polyethylene-5421-and-5423-tape.pdf (snippet only; 403).
- CS Hyde UHMW 10 mil, 1 in × 5 yd, $18.99: https://zoro.com/cs-hyde-tape-blk-uhmw-rubber-adh-10-mil-1x5-yd-19-10r-blk-1-5/i/G3420039 (price from the researcher; 403 to the skeptic, unverified). The listing's URL says "rubber adh".

**Tent width under the pad,** w ≈ √(2tT/Δp) (AP eq. 8). The draft used Δp 170 Pa from the lumped
model. In pillow mode the film near the pad sees Δp of about 700–1000 Pa (FP §5, §7), so w is
about 2.2× smaller. At Δp 850 Pa [calc]:

| Pad | T = 8 N/m | 25 | 50 | 100 |
|---|---|---|---|---|
| PLA 0.48 mm | 3 mm | 5 mm | 8 mm | 11 mm |
| PLA + UHMW 0.7 mm | 4 mm | 6 mm | 9 mm | 13 mm |
| Foam board 5 mm | 10 mm | 17 mm | 24 mm | 34 mm |

The holes sit 30 mm outside the pad edge (r_h 100 mm, r_p 70 mm). The foam board's tent reaches
them only at T ≳ 76 N/m [calc]. So foam board helps only together with holes moved in to
r ≈ 75–90 mm (AP R4), which is a geometry change for the sims to test, not a material pick.

### 2.3 Tapes

| Tape | Construction | Adhesion | Where it goes | Source |
|---|---|---|---|---|
| Blue Tuck Tape 21908 (B07MCW1N5W, 2.4 in × 180 ft) | solvent acrylic on UV PP, 4.1 mil | 60 oz/in (6.6 N/cm), test surface not stated; "Outstanding adhesion on polyethylene"; elongation 160 %; 30 mm each side of a seam; "meant for permanent application only. It will leave adhesive residue if removed" | lip wrap | https://fr.itape.com/wp-content/uploads/2023/05/21908-SheathingTape_SS.pdf (Canadian CCMC sheet; US price not seen) |
| DuPont Tyvek tape (B000OZX35K, 1.88 in × 164 ft) | PP film, acrylic | 180° peel on PE 16 oz/in (1.75 N/cm) at once, 20 oz/in (2.19 N/cm) at 72 h; stainless 40 oz/in (D3330 headline) | lip wrap, local buy | https://www.buildsite.com/pdf/duponttyvek/Tyvek-Tape-Technical-Notes-2911908.pdf; Ace $24.99 (`buy_pad_tape.md` 5i) |
| tesa 4646 greenhouse repair tape, 4 in × 36 yd (B0CK7H2RZG) | PE, UV, adhesive for PE film | not read | hole patches, pad ring | `buy_pad_tape.md` 5a (spec sheet not read) |
| A&A greenhouse repair tape, 4 in × 108 ft (B07HJYZZ8X) | single-coated, 6 mil (snippet) | not read | fallback to tesa | `buy_pad_tape.md` 5b |
| 3M 9472LE (300LSE transfer) | 130 µm double-sided | 14.9 N/cm on PP at 72 h (snippet, **unverified**, page 403) | optional pad back | https://www.3m.com/3M/en_XW/p/d/b40071705/ |
| Packing tape (now) | acrylic on BOPP | acrylic holds PE at ~40–60 % of its steel value | to be replaced | `mat_pad_tape.md` §4 |

Joint load at the lip, in lap shear: 0.25–1.26 N/cm of sheet tension at T 25–126 N/m [calc].
Tuck and Tyvek both clear that, provided no edge lifts into peel.

---

## 3. Ranked picks with confidence

### 3.1 Sheet: virgin clear 3 mil LLDPE contractor bag (Uline S-12949C). Confidence: **high**

- **Why:**
  - Light: 70 g/m². Chung 1997: "reducing skirt mass is effective" for heave (FP).
  - Tear-tough, with 570/870 % elongation.
  - Airtight and compliant. AeroGo's selection guide: "lowest relative air consumption … high compliance torus"; urethane is "Less forgiving of low-load/low pressure… Slightly higher air consumption" (https://aerogo.com/pdf/Aero-Caster_Selection_Guide_ACG2011.pdf). Caveat: AeroGo's neoprene is "reinforced", so this supports compliance, not lightness as such.
  - Nearly inextensible at these tensions (≤ 0.8 %), so the floating size inside the 40 cm box (rule 3a) stays predictable.
  - The standard small-craft skirt (`mat_hobby.md` §2.1). Make: "Transparent bags are easier to work with" (https://makezine.com/projects/diy-r-c-hovercraft-from-cardboard-and-trash-bags).
- **Why a named product:** the resin and slip additive set the floor μ. Uline states LLDPE and 0 % recycled. Husky ($29.97 for 50, https://www.homedepot.com/p/Husky-42-Gal-Contractor-Bags-50-Count-HK42WC050B/202973825) states neither. The difference is about $0.85 a bag.
- **Amount:** one bag opens to ~2.7 m² (`mat_industrial.md` §1.3), which is 6–9 sheets of 480 × 470 mm [calc]. One carton covers the race skirt, the spares and every test. Freight on a $22 order may erase the price gap (unverified). Local fallback: any clear 3 mil bag whose box says LLDPE.
- **Known weaknesses:** tape bonds poorly (§3.3 deals with it); it charges against wood (§3.4); floor μ unknown, 0.2–0.6 (§6 item 1).
- **Why not "high" on μ:** the slip content of the Uline bag is unknown. Erucamide slip moves film-on-film μ from 0.60–0.75 down to 0.10–0.23 (patent snippets, `mat_properties.md` S12). The tilt-board test settles it.

### 3.2 Pad face: UHMW-PE tape on the pad, trimmed to its outline. Confidence: **medium**

- **What:** WOD SPT7A 3 in (B0DHLPQHJ2) on the **PLA** pad. Its adhesive is acrylic, which is fine on PLA but is the same weak-on-PE acrylic rejected for the film (skeptic 3). Use two strips with a tight butt seam running fore-aft. Trim flush with the disc or wrap it onto the pad's back; **do not lap it onto the film.** Fallbacks: CS Hyde 10 mil, or genuine 3M 5421 3 in (B000SPO4DG, rubber adhesive).
- **Gain:** μ 0.07–0.12 against PLA's 0.35–0.55, about 4× less drag for the same contact load.
- **Why only medium:** at the modelled 1.4–26 N contact, even μ 0.1 gives 0.14–2.6 N, 6–100× the margin [calc]. The face is necessary but cannot rescue a sitting pad. It pays off only after the sims' geometry lifts the pad. The seam and the 0.18–0.25 mm step are new floor-face features (AP R6, and AeroGo's warning that steps and wrinkles leak). Keep them inside the pad outline.

### 3.3 Pad body: printed 0.48 mm PLA disc for now; foam board only if the sims ask. Confidence: **low** (a sim output)

- If the optimisation picks holes **inside or at the pad edge**, or a hole ring at r ≈ 75–90 mm with a stand-off of ≥ 2 mm, the candidate is a **3/16 in foam-board disc with a UHMW face**. It gives ~10× the PLA's thickness for about the same mass (unverified until weighed). The SciOly wiki: "many Science Olympiad hovercrafts use a flat piece of wood or foam core at the bottom of a bag skirt" (snippet, https://scioly.org/wiki/Hovercraft).
- If the sims say a thin pad is fine, keep the printed PLA disc plus the UHMW face. Nothing printed changes.
- **Do not just thicken the PLA disc.** At 2 mm it weighs 41 g, and the penalty (18 Pa) is a large part of the 5–25 Pa budget [calc]. A thick printed pad would need ribs or a hollow core, a `.scad` change that needs the user's decision.
- Feed the sims these four pads: 0.5 mm / 9 g, 0.7 mm / 12 g, 2.2 mm / 41 g, and 5 mm / ~10 g (weigh it).

### 3.4 Hole patches: PE greenhouse repair tape on the bag (inside) face. Confidence: **medium**

**Change from the draft:** the draft put UHMW squares on the floor face. Skeptic 1 refuted
that, and skeptic 3 refuted the adhesive.
- A 50 mm patch around a hole on r 100 mm covers r ≈ 75–125 mm, the whole seal land at the footprint edge (FP §3).
- Its 0.18–0.25 mm step equals the 0.17–0.45 mm seal gap there. The patch edge, not the film, would then set the leak gap and the contact.
- WOD's acrylic holds PE poorly (the same objection that ruled out packing tape).

The fix:
- Stick a **tesa 4646** (fallback A&A 6 mil) patch, 50 mm with rounded corners, to the **inside** face before the skirt is taped on. Cut the hole through both layers.
- The patch is PE tape made for PE film, so it bonds like to like.
- On the inside, bag pressure (0.7–1 kPa) presses the patch onto the film instead of peeling it [reasoning, untested].
- The floor face stays bare, smooth film.
- The patch is a tear-stop only. Stiffness does not stop suck-down: the bending length √(D/T) is 0.25–3.7 mm for every candidate [calc], far below the 12 mm hole radius. Suck-down is a stand-off problem (FP §7b, `film_impinge.md` item 5).

### 3.5 Pad-to-film bond: greenhouse tape ring over the pad edge. Confidence: **medium-low**

- **Primary:** a ring of tesa 4646 (or Tuck 21908), lapped half on the pad's floor face rim and half on the film, with rounded corners. This is the draft's fallback, promoted by skeptic 3: 9472LE could not be sourced (403), and laminating a 140 mm transfer-tape disc without bubbles is hard (unverified).
- **Optional extra:** a double-sided LSE tape between the pad's back and the film, if one is bought. 9472LE is the named grade, with 14.9 N/cm on PP (unverified).
- **Trade-off:** the ring's outer edge is a floor-face step just outside the pad. The pad itself is already the tallest step, so this edge sits in its shadow, but the talc-footprint test must confirm the ring edge does not mark. Rule 4j makes losing the pad the costlier failure (×0.8), so security wins over the step.
- Keep duct tape off the floor face. Flaten: "it produces a lot of friction" (.doc above).

### 3.6 Lip wrap: blue Tuck Tape 21908, or Tyvek tape. Confidence: **medium-high**

- Run the tape over the ridge so its top edge lands on PLA. The sheet is then held mechanically, not only by the PE bond.
- Tuck 21908 is the PE-rated grade. It leaves residue on removal (datasheet), so a mid-competition skirt swap means scraping the lip, then a bond with no dwell time.
- Tyvek tape (Ace, $24.99) is the locally buyable US fallback, at 1.75–2.2 N/cm on PE.
- **Prep for every joint to PE:**
  - Wipe with isopropyl alcohol. This also removes slip bloom, if the bag has any (only the 1018.74 grade states slip; the Uline additives are unknown).
  - Apply above 16 °C and rub down hard (3M 480 TDS, https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/480_-_Data_Sheet.pdf).
  - Tape the race skirt ≥ 24 h, ideally 72 h, before impound. Tyvek tape on PE gains 25 % by 72 h.
- **Spare strategy (rules 2a, 4b, 4e):**
  - Rehearse a timed swap.
  - If it takes more than ~4 min of the 8, impound a **repair kit** instead of relying on a full swap: pre-cut tesa patches, a sheet scrap and tape rolls. Impound the spare skirt too, already taped up for 72 h on its own.

### 3.7 Floor face: nothing on the sheet; UHMW on the pad; PTFE as the A/B. Confidence: **high / medium**

- No full-sheet coating. A 10 mil UHMW face over ~0.2 m² adds ~48 g, about 3× the sheet's own weight, and stiffens the drape [calc].
- No liquids or powders on the craft at competition. Rule 4f: teams "may not wet it or apply any substance", and talc, silicone or wax could transfer to the track. Use talc only for bench footprint tests, then wipe it off.
- PTFE (B01E659IFW) goes on the pad only (silicone adhesive) as the A/B against UHMW.
  - The friction data is a tie: Fox has PTFE 0.10 against UHMW 0.12; Interstate has UHMW 0.07 against PTFE 0.12–0.15 (snippet).
  - UHMW wins on wear (3M, unverified), static (−95 vs −190) and adhesive choice.
- **Static, upgraded from a dust note.**
  - Cling adds normal load. The upper bound is ε₀E²/2 ≈ 40 Pa at air breakdown [calc; E = 3 MV/m, unverified]. That is the size of δ_max, and 1 Pa over 0.03 m² is already about the friction margin.
  - There is no legal treatment on the track. Dry-sweep it (4f allows that) and wipe the pad.
  - Bench test T1b measures how much cling actually matters.

---

## 4. Rejected, and the reason

| Material / idea | Reason | Source |
|---|---|---|
| HDPE film, shrink film | tear 7/40 g at 0.5 mil and 8–15 g/ply: they split from a nick | HD 5001 above; https://zoro.com/static/cms/enhanced_pdf/Sealer%20Sales%20Inc_SpecsheetxxPOFxxIRxxShrinkxxFilmxx066698.pdf |
| Thin kitchen bags | "the garbage bag stretched" | scioly.org snippet, `rules_track.md` §4 |
| Recycled-content or unbranded black bags | unknown resin, gels, slip | unverified concern, `mat_industrial.md` §6 |
| PET / Mylar | film-on-film μ 0.4; creases into leak paths; notched tear low (unverified) | https://polymerfilms.com/wp-content/uploads/2023/09/Mylar-S-Datasheet.pdf |
| TPU | 100 % modulus 8.3 MPa → 4–7 % stretch, adding 11–16 mm of slack per side, a third of the 3a box margin | `mat_scoring.md` §3.2 |
| PVC tablecloth or shower curtain | ~127–254 g/m² [calc]; plasticiser tack (unverified) | `mat_scoring.md` |
| Silnylon | silicone both faces (24 mN/m): tape won't hold | `mat_scoring.md` src 14/15 |
| Silpoly PU4000 (demoted from pick 2) | the tape must go on the floor face, so the PU face points down with μ 0.3–0.5 (unverified). Re-scored with `mat_scoring`'s own S_f = 1.5/μ, the total is 66–69 vs 3 mil LDPE's 73 [calc]. Woven texture gives "a non-uniform air film thickness" (https://www.barroneq.com/product/air-float-air-casters/). Cut holes fray unless heat-cut, and a hot knife needs supervision (unverified). Price not read. A second bag is the cheaper spare | RBTR above; skeptic 3 |
| Uncoated ripstop | 1024.5 CFM: a sieve | https://cdn.shopify.com/s/files/1/0261/6507/files/RBTR_Data_Sheet_-_1.0_oz_MONOLITE_Ripstop_Nylon.pdf |
| Tyvek as the sheet | HomeWrap is an air barrier (< 0.004 cfm/ft² at 75 Pa), but 1056D/1073B are porous (Gurley 21–22 s); it creases; one SciOly user saw "increasing friction with the ground" | https://res.cloudinary.com/amerhart/image/upload/Documents/Product/Tyvek%20HomeWrap%20Information%20Sheet; https://polymerfilms.com/wp-content/uploads/2023/07/DuPont_Tyvek_1056D-Datasheet.pdf; https://matthewtran.dev/2017/05/hovercraft-2017/ |
| Rubber, neoprene, heavy coated fabric | generic rubber μ 0.6–1.16 (rubber on concrete or rubber; the table has no neoprene entry); 180–540 g/m²; heavier cloth gave "poorer performance" | https://www.engineeringtoolbox.com/friction-coefficients-d_778.html; https://hoverclub.org.uk/index.php?topic=7218.0 |
| UHMW hole patches on the floor face | step equals the seal gap at the hole ring; acrylic on PE | skeptics 1 and 3, §3.4 |
| UHMW laps from the pad onto the film | floor-face step; acrylic on PE | skeptics 1 and 3 |
| Stiff rings or patches against suck-down | bending length 0.25–3.7 mm ≪ 12 mm hole radius; suck-down is a stand-off problem | [calc]; FP §7b; `mat_scoring.md` §2.7 |
| A thick PLA pad | 2 mm = 41 g, 18 Pa of the 5–25 Pa budget | [calc] |
| Packing tape (now) for patches | acrylic holds PE at ~40–60 % of its steel value | `mat_pad_tape.md` §4 |
| Duct tape on the floor face | "it produces a lot of friction"; Gorilla Tape breaks at 21 % stretch | Flaten .doc; https://usplastic.com/catalog/files/specsheets/Gorillatape.pdf |
| 3M 9472LE as the primary pad bond | sourcing unconfirmed (403), hard to laminate bubble-free | skeptic 3 |
| Talc, silicone spray, wax, dryer sheets at competition | rule 4f: "may not ... apply any substance" | `rules_track.md` §1 |

---

## 5. Open questions, and what settles each

1. **Floor μ of the film, UHMW, PTFE and PLA on the real floors.** The only floor proxy, LLDPE at 0.29/0.24 on hardwood (SAE 2002-01-3104, https://saemobilus.sae.org/content/2002-01-3104), is for loaded pallets on a trailer floor, which makes it weak. Settled by **T1**. Until then, plan on μ 0.3 for film and 0.12 for UHMW.
2. **Does the pad sit?** Settled by the **pillow-optimisation sims** (holes, ring radius, pad thickness) and by **T8**. No material choice changes this.
3. **Hole stand-off needed against suck-down and flutter.** Suck-down happens at 1–3 mm gaps (`hole_law_fit.md`); the curtain needs h ≈ 2–6 mm (`film_impinge.md` item 4). Settled by the **sims**, then the foam-board vs PLA pick (§3.3).
4. **Sheet tension: 8 or 25–126 N/m?** This swings the tent width 3.5×. The sims solve the sheet shape directly. The cheapest field check is the floating deck height (FP §6 predicts lip bottom 89–98 mm above the floor) in **T8**. The material picks don't depend on T: every candidate is ≥ 20× stronger than needed (`mat_industrial.md` §4.1).
5. **Peel of tesa 4646, A&A, Tuck and Tyvek tape on this bag, at 1 h and 72 h.** Settled by **T4**.
6. **Foam-board areal mass and set-down durability.** Settled by **T5**.
7. **How much static cling adds.** Settled by **T1b**.
8. **Whether a skirt swap fits the 8 minutes.** Settled by **T7**.
9. **Prices not seen:** WOD SPT7A, tesa 4646, Tuck 21908 (US), PTFE tape, Silpoly, foam board. Check at checkout.

---

## 6. Contradictions between the reports, resolved

1. **PE friction 0.2 or 0.6?** The handbook gives PE/PE 0.2. Fox gives bulk LDPE 0.60, steel on a thrust washer. Film-on-film is 0.60–0.75 with no slip additive and 0.10–0.23 with erucamide. → Unknown within 0.2–0.6 for an unknown bag on an unknown floor. T1 decides.
2. **Silpoly first or second?** Its 74-point score assumed the silicone face down. Taping puts the PU face down → 66–69 [calc]. → Rejected as a pick (§4).
3. **Tyvek airtight or porous?** Both, depending on the grade. → Not used.
4. **Do stiff rings stop suck-down?** No (bending length ≪ hole radius). → Stand-off decides it. Patches are tear-stops only.
5. **$0.60 or $1.45 a bag?** → Pay for the stated grade.
6. **LLDPE tear figures.** → Corrected in §2.1: 90/450 g at 1 mil (1018), 900/1200 g at 2 mil (2045); 6–32× HDPE per mil.
7. **Hole patch tape: packing, tesa or UHMW?** → tesa 4646 on the inside face (§3.4).
8. **T 8 or 25–126 N/m?** → Left to the sims; the material picks don't depend on it.
9. **UHMW vs PTFE friction.** → A tie; UHMW picked on wear, static and adhesive.
10. **Pad mass the bigger lever?** (draft vs skeptic 1) → No: δ is 68–1011 Pa against weight terms of 0.7–4 Pa. Mass is a tie-breaker (§1).

---

## 7. Bench A/B test plan

Run every test on the actual Uline bag and the actual practice floor(s): gym plank offcut,
vinyl tile, or the floor itself. Five reps per configuration. Record the mean and the range, and
keep a change only if its mean beats the run-to-run range.

| # | Test | Method | Pass / output | Cost, time |
|---|---|---|---|---|
| T1 | Tilt-board μ | Tape the sample flat under a 100 g block. Tilt a board faced with the floor until the block keeps sliding after a tap. μ_k = tan θ (5.7° → 0.10, 11.3° → 0.20, 16.7° → 0.30, 31° → 0.60), read on a phone inclinometer. Samples: current bag, Uline film, bare PLA, PLA + WOD UHMW, PLA + PTFE, Silpoly PU face (only if on hand) | μ per pair → feeds the sims and the drag budget | ~$0, 1 h |
| T1b | Static cling | Rub the film on the floor 10 strokes, then repeat T1 at once and after 5 min | Δμ from cling; if large, the dry-sweep and wipe routine matters | 15 min |
| T2 | Stretch / creep | 25 mm strip, 306 g hanging (120 N/m), 200 mm gauge. Read at 10 s and 3 min | Expect ~1.5 mm (0.75 %). Reject the bag if > 4 mm or still growing | 10 min |
| T3 | Tear from a nick | 24 mm hole with a 2 mm nick, pulled by hand across it. Do it once with the nick along MD and once along TD; also with a tesa inside patch | The film necks and does not run; the patched hole does not run in either direction | 15 min |
| T4 | Peel | 25 mm strips on IPA-wiped bag scraps: Tuck 21908, Tyvek tape, tesa 4646, A&A, packing tape (control); WOD UHMW and PTFE on PLA. 3M 5421 on film only if bought. Peel 90° with a luggage scale at 1 h and at 72 h | N/cm, and whether the tape or the film lets go. Pass > 1.3 N/cm (the 1.26 N/cm worst-case joint load [calc]) at 72 h, with no edge creep | ~$40 of tape, 3 days |
| T5 | Pad weigh and durability | Weigh the PLA disc, PLA + UHMW, and a 140 mm foam-board disc + UHMW on a 0.1 g scale. 20 set-downs on the floor from craft height, scuffing the edge on a doorway threshold | Masses for the sims. Pass: no crushed edge, no lifted tape | 30 min |
| T6 | System soak | Full skirt on the craft, fresh pack (~1 kPa bag pressure), 10 min running, then 20 set-downs and launches | No edge lifted > 1 mm; pad and patches all on (rule 4j) | 30 min |
| T7 | Swap / repair rehearsal | Timed: (a) full skirt swap including scraping Tuck residue; (b) patching a cut hole with the kit | If (a) > 4 min, rely on the repair kit + the 72 h-taped spare | 30 min |
| T8 | On-craft float and drag | At 2.73 kg, on a fresh pack (12.2 V) and a tired one (~10 V): (1) floating deck height (FP §6 predicts 89–98 mm); (2) push-down test (3c); (3) launch to a 3 cm dowel move (rule 4i allows 3 s); (4) talc footprint: do the pad, ring edge or hole rims mark?; (5) timed 1.85 m run on one fixed shutter card. Configs A = now (PLA pad, packing-tape patches), B = PLA + UHMW face, C = B + tesa inside patches + tesa pad ring, D = foam-board pad (only if the sims call for it) | A config is kept only if its mean run time beats the scatter. Footprint marks show where contact really is, which is a check on the sims | 2 h |

---

## 8. Shopping list

| Item | Pick | Price seen | Source |
|---|---|---|---|
| Sheet | Uline S-12949C 3 mil clear LLDPE, one carton of 15 | $22 | Uline link above |
| Pad face | WOD SPT7A UHMW 3 in × 10 ft (B0DHLPQHJ2); fallback CS Hyde 10 mil or 3M 5421 3 in (B000SPO4DG) | not seen / $18.99 (unverified) / not seen | `buy_pad_tape.md` |
| Hole patches + pad ring | tesa 4646 4 in (B0CK7H2RZG); fallback A&A 6 mil 4 in (B07HJYZZ8X) | not seen | `buy_pad_tape.md` 5a, 5b |
| Lip wrap | blue Tuck Tape 21908 (B07MCW1N5W), or Tyvek tape locally | not seen / $24.99 at Ace | `buy_pad_tape.md` 5i |
| A/B | skived PTFE 3 mil 2 in (B01E659IFW) | not seen | `buy_pad_tape.md` |
| Only if the sims want stand-off | 3/16 in foam board, any craft brand (weigh before use) | unverified | none |
| Bench | phone inclinometer app, luggage scale, 0.1 g scale, talc, IPA | on hand | none |

Dropped from the draft's basket: Silpoly (a second bag is the spare) and 3M 9472LE (optional
only).
