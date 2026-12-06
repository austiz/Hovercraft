# Skirt sheet material: rules check and scoring model

Date 2026-12-05. Scope: the taped pillow skirt (48 × 47 cm sheet, no centre tie, holes on a
r ≈ 100 mm ring, printed wear pad). Inputs: `rules_track.md`, the 2027 rules PDF,
`first_principles.md`, `aircaster_pillow.md`, `hole_law_fit.md`, `film_impinge.md`, plus web
sources listed at the end. **The web search budget ran out during this work**, so some numbers
are estimates. Tags: **[C]** = cited (URL in §5), **[D]** = derived here from cited inputs,
**[E]** = estimate, **[U]** = from memory, unverified.

## 1. Rules: is any skirt, pad or tape material limited?

**No.** The 2027 Div B Hovercraft rules (`reference/Science_Olympiad_Div_B_Rules_2027_Hovercraft.pdf`,
text-searched for material / tape / adhesive / substance / skirt / damage; `rules_track.md`
agrees: "skirt" has zero hits) put no limit on skirt, pad or tape materials. Only these rules
touch the choice:

| Rule | Text (quoted or close paraphrase) | Effect on the material |
|---|---|---|
| 3a | "Vehicles must not modify or damage the track." Must fit the 40 cm box while levitated | No sheet that sheds coating, plasticizer or tape residue on the track [U risk]. Strain adds slack (§3.2) |
| 3b | Limits electrical components only (no lasers etc.) | None |
| 3c | Contact with the track permitted; push-down test | Rubbing contact is legal, so friction is a physics question only |
| 3f-ii | "Lithium and lead batteries are prohibited" | Not a sheet rule |
| 3g | Questions per the Building Policy on soinc.org | Be ready to say what the skirt is |
| 2a / 4b | Spare parts impounded; repairs allowed to comply | Impound a spare cut skirt + the tape roll |
| 4f | Track dry-swept; teams "may not wet it or apply any substance" | Do not put talc, silicone spray or wax on the skirt face that touches the floor: it can transfer and be read as applying a substance [U interpretation] |
| 4g | No "adhesive or tape to affix the rolls or nickels" | Tape is fine for the skirt, not for nickels |
| 4j / 7j | A part falling off = construction penalty (×0.8) | A tape joint or hole patch that peels mid-run costs 20 % |

## 2. Property model (equations, then weights)

Operating point from the repo models: membrane tension T ≈ 60–115 N/m (use 100); meridian
length L ≈ 246 mm; rim strip around a hole a ≈ 5–10 mm; pad-clearing budget
δ_max ≈ 5–25 Pa (`first_principles.md` eq. 10); thrust margin for pad drag ≈ 0.025 N.

### 2.1 Areal mass m (g/m²): pad clearing and flutter — weight 15

The sheet's own weight per area w_f = m·g is subtracted directly from the pad-clearing budget
(`first_principles.md` eq. 10):

    δ_max = 4T·h_h/(r_h² − r_p²) − w_f − 2·w_p·r_p²·ln(r_h/r_p)/(r_h² − r_p²)

Membrane flutter frequency of the rim strip is f ≈ (1/2a)·√(T/m); a lighter sheet buzzes
higher and with less energy. "Reducing skirt mass is effective" against skirt bounce
(Chung 1997 [U]). Bag mass (about 0.2 m² × m ≈ 4–40 g) is negligible against the 1.7–2.73 kg
craft, so **heave bounce of the whole craft does not depend on the sheet**; only the local
hole-rim dynamics do.
Score S_m = 10 − 4·w_f[Pa] (0 at 2.5 Pa, which is half of the worst-case δ_max).

### 2.2 Extensibility (E·t): footprint, slack, rule 3a — weight 15

Strain ε = T/(E·t). Extra meridian length ΔL = ε·L adds slack, lowers the bag, widens the
footprint and eats the rule 3a margin (35 mm per side across, 40 mm fore-aft). Creep under
sustained stress σ = T/t matters for thin PE. AeroGo says a compliant torus uses less air, but
that compliance comes from shape and slack, not from strain. Crowley US3513934 rejects rubber
as "too elastically stretchable" and prefers thin PVC film.
Score S_e = 10 − 2·ε[%], minus creep penalties.

### 2.3 Floor friction μ — weight 15

Pad and footprint drag = μ·F_c must stay under about 0.025 N, so F_c < 0.025/μ
(0.125 N at μ 0.2; 0.05 N at μ 0.5) [D]. The model's heavy-contact case (F_c = 1.4–26 N) fails
for any real μ. In the light-touch regime μ is a direct ×2–×5 lever.
Score S_f ≈ 10 × 0.15/μ, capped at 10.

### 2.4 Durability over about 20 runs — weight 15

The failure is tear propagation from a cut hole edge or a floor nick, then abrasion of the
footprint. Ranked by Elmendorf tear (propagation) with puncture/abrasion notes. Score 0–10,
on a log scale of tear grams.

### 2.5 Tapeability — weight 15

The sheet wraps up the deck's lip wall and tape goes round it. So the tape's adhesive lands on
the sheet's **floor-facing face**, and the slippery face you want toward the floor is the one
that has to take the tape. Bond scales with surface energy γ: 3M treats γ < 36 mN/m as
low-surface-energy (hard to bond). Values: silicone 24, PE 31, PVC 39, nylon 43, PET 43 mN/m
[C]. Score by γ, with practical notes.

### 2.6 Air permeability — weight 8

A porous sheet leaks bag air. For Tyvek (Gurley 22 s/100 cc → about 7×10⁻³ m/s at 1.22 kPa)
[C → D]: at a bag pressure of 0.5–1 kPa that is about 2.9–5.8×10⁻³ m/s × about 0.2 m² of exposed
bag = 0.6–1.2 L/s. That equals an orifice of about 29–49 mm², or 3–5 % of the 905 mm² of
holes [D]. Under the footprint, porous-bearing lift gives a gap h = (3μ·w·R²/p)^(1/3) ≈ 14 µm [D],
which is too small to count on. Score 10 if 0 CFM, otherwise lower.

### 2.7 Bending stiffness D = E·t³/(12(1−ν²)) — weight 7

A rim strip loaded by hole-rim suction (p_min ≈ −0.7 to −0.8·Δp at h ≈ 1–3 mm,
`hole_law_fit.md`) has a stiffness of 8T/a² (tension) + 384D/a⁴ (clamped plate). The ratio is
β = 48D/(T·a²). Tension deflection is p·a²/(8T) ≈ 0.01–0.05 mm at 400 Pa (a = 5–10 mm) [D],
against h = 1–3 mm. So **bending does not stop suction-closing**: stand-off h (pad thickness)
decides it. Bending matters for crease memory: a stiff, crinkly sheet keeps folds that become
leak channels and pinholes [U]. Bending length √(D/T) ≈ 0.3 mm for 3-mil LDPE [D].
Score: drape and crease behaviour.

### 2.8 Static charge — weight 5

Cling pressure p = σ²/(2ε₀). At the air-breakdown limit σ ≈ 26.5 µC/m² that is about 40 Pa,
the same size as δ_max [D]. Real rub-charging on a gym floor is unknown [U], but it can be a few
pascals: enough to hold a footprint down and pick up dust. PE, PVC and silicone sit at the
negative end of the triboelectric series, polyurethane and nylon at the positive end
(+40 and +30 nC/J) [C]. Tyvek 1056D is antistatic-treated [C].

### 2.9 Smoothness — weight 5

Film roughness is nanometres (PET 38 nm [C]). Woven fabric has weave texture, which makes
micro-channels under the footprint [E]. Second-order in this skirt.

## 3. Candidate data

### 3.1 Inputs

| Material | Areal mass g/m² | E·t kN/m | Tear (Elmendorf) | μ on floor | γ mN/m | Permeability | Notes |
|---|---|---|---|---|---|---|---|
| LDPE 3 mil (baseline, contractor bag) | 70.3 [D: 0.923 × 76 µm, Dow 310E C] | 13.7 [D: 2 % secant 175–185 MPa C] | 350 MD / 260 TD g at datasheet gauge [C]; about 500–750 g at 3 mil [E] | 0.2 (PE–PE proxy) [C] | 31 [C] | 0 | Bags may carry slip additive that blooms (ASTM D1894 note) [C] |
| LDPE 1–2 mil (scored at 1.5) | 23–47 [D] | 4.6–9.1 [D] | about 180–380 g [E] | 0.2 [C proxy] | 31 | 0 | σ = 2.6–3.9 MPa against 11 MPa yield [C]: creep [U] |
| LDPE 4–6 mil (scored at 5) | 94–141 [D] | 18–27 [D] | about 700–1000 g [E] | 0.2 | 31 | 0 | Heavier and stiffer folds |
| HDPE 0.7 mil | 17.1 [D: 0.960 × 17.8 µm, HD 6001 C] | 23.1 [D: 1 % secant 1300 MPa C] | 9 MD / 20 TD g at 0.5 mil [C]; 7/40 g (HD 5201) [C] | 0.2 [C proxy] | 31 | 0 | Splits along MD; crinkly |
| BoPET 1 mil | 35.3 [D: 1.39 [C] × 25.4 µm] | 89–127 [D: 3.5–5.0 GPa C] | about 10–20 g [U] | 0.4–0.6 [U] | 43 [C] | 0 | Roughness 38 nm [C]; nick → tear runs [U] |
| PVC flexible 4–8 mil (scored at 6) | 127–254 [E: SG 1.25–1.3 U] | 2–8 [E: initial modulus 20–50 MPa U] | Graves 385 lbf/in [C] | 0.5–1 (tacky) [U] | 39 [C] | 0 | Tensile 3100 psi, 200 % [C]; plasticizer can soften tape adhesive and mark floors [U] |
| TPU 3 mil (polyether) | 88–91 [E: SG 1.15–1.2 U] | 1.5–2.3 [E: initial modulus 20–30 MPa U; 100 % modulus 10.3 MPa C] | Graves 50–96 kN/m [C] | about 1 (grabby) [U] | about 38–40 [U] | 0 | 450–550 % elongation [C] |
| Silnylon 1.1 oz (sil both sides) | 41 [C] | about 8–20 warp, bias lower [E] | 13.4 / 10.1 lbF = 6.1 / 4.6 kg [C] | about 0.15–0.2, "slippery" [C qualitative, number E] | 24 [C] | 0 CFM [C] | Ordinary tape fails; needs silicone-adhesive patches or silicone sealant [C] |
| PU/sil ripstop 1.6 oz (HyperD PU4000) | 70 [C] | about 20–40 [E: tensile 43.2 lbF/in C] | 10.3 / 7.1 lbF = 4.7 / 3.2 kg [C] | sil face about 0.15–0.2 [E]; PU face 0.3–0.5 [U] | sil 24 / PU about 40 [U] | 0 CFM [C] | 0.10 mm thick |
| Tyvek 1056D | 55 [C] (1443R soft about 43 [U]) | 30–47 [D: 26.98 lbf/in at 10–16 % C] | 1.91 / 1.62 lbf = 866 / 735 g [C] | about 0.2–0.3 [U] | treated HDPE, "corona treated" [C] | Gurley 22 s (1073B) [C] → 0.6–1.2 L/s [D] | Antistatic [C]; papery, crinkles |

### 3.2 Derived per-material numbers (T = 100 N/m) [D]

| Material | w_f Pa | w_f / δ_max | ε % | ΔL per meridian mm | β (a = 5 mm) | f (a = 10 mm) Hz |
|---|---|---|---|---|---|---|
| LDPE 3 mil | 0.69 | 3–14 % | 0.73 | 1.8 | 0.15 | 1890 |
| LDPE 1.5 mil | 0.35 | 1–7 % | 1.45 (+creep) | 3.6 | 0.02 | 2670 |
| LDPE 5 mil | 1.15 | 5–23 % | 0.44 | 1.1 | 0.71 | 1460 |
| HDPE 0.7 mil | 0.17 | 1–3 % | 0.43 | 1.1 | 0.01 | 3820 |
| PET 1 mil | 0.35 | 1–7 % | 0.08–0.11 | 0.2–0.3 | 0.12 | 2660 |
| PVC 6 mil | 1.86 | 7–37 % | 1.3–3.3 (+creep) | 3.2–8.2 | 0.23 | 1150 |
| TPU 3 mil | 0.87 | 3–17 % | 4.4–6.7 | 10.7–16.4 | 0.02 | 1680 |
| Silnylon | 0.40 | 2–8 % | 0.5–1.25 (bias more) | 1.2–3.1 | about 0.02 | 2470 |
| PU ripstop | 0.69 | 3–14 % | 0.25–0.5 | 0.6–1.2 | about 0.06 | 1890 |
| Tyvek 1056D | 0.54 | 2–11 % | 0.21–0.33 | 0.5–0.8 | about 1.9 [E: D about 1e-4 N·m] | 2130 |

PVC at 8 mil: w_f 2.5 Pa = 10–50 % of δ_max. TPU's 11–16 mm extra meridian is a third of the
3a margin per side.

## 4. Scores (0–10) and weighted totals

Weights: mass 15, extensibility 15, friction 15, durability 15, tape 15, permeability 8,
bending 7, static 5, smoothness 5 (sum 100). Total = Σ w·S / 10.

| Material | Mass | Ext | μ | Dur | Tape | Perm | Bend | Static | Smooth | **Total** | Lift-first* | Durability-first** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PU/sil ripstop 1.6 oz | 7.2 | 8 | 8.5 | 9 | 4 | 10 | 8 | 5 | 6 | **74** | 75 | 72 |
| LDPE 3 mil | 7.2 | 8.5 | 7.5 | 7 | 5 | 10 | 9 | 3 | 9 | **73** | 73 | 70 |
| LDPE 4–6 mil | 5.4 | 9 | 7.5 | 8.5 | 5 | 10 | 7 | 3 | 9 | **72** | 70 | 71 |
| Tyvek 1056D | 7.8 | 9.5 | 6 | 6 | 7 | 5 | 4 | 9 | 7 | **69** | 69 | 68 |
| Silnylon 1.1 oz | 8.4 | 7 | 8.5 | 8.5 | 1 | 10 | 8 | 4 | 6 | **69** | 72 | 64 |
| LDPE 1–2 mil | 8.6 | 6 | 7.5 | 5 | 5 | 10 | 9 | 3 | 9 | **68** | 71 | 64 |
| BoPET 1 mil | 8.6 | 9.5 | 4 | 2.5 | 9 | 10 | 5 | 3 | 10 | **68** | 67 | 66 |
| HDPE 0.7 mil | 9.3 | 9 | 7.5 | 1 | 5 | 10 | 6 | 3 | 9 | **66** | 70 | 58 |
| TPU 3 mil | 6.5 | 1 | 1.5 | 9 | 7 | 10 | 9 | 5 | 9 | **59** | 54 | 64 |
| PVC 4–8 mil | 2.5 | 5 | 2 | 7.5 | 6 | 10 | 8 | 3 | 9 | **54** | 47 | 57 |

\* mass and μ weights doubled to 30. \** durability and tape doubled to 30.
The friction and tape columns rest mostly on [E]/[U] inputs, so treat a gap of ±5 points as a tie.

**Reading:**
- The top three (PU/sil ripstop, LDPE 3 mil, LDPE 4–6 mil) sit within 2 points of each other
  under all three weightings. Material is not what decides lift; hole and pad geometry do.
- The bottom two lose on physics, not taste. PVC is 3–5× heavier with a tacky face. TPU
  stretches 4–7 % (11–16 mm of extra meridian) and grabs the floor.
- HDPE and BoPET lose on tear propagation: 9–20 g Elmendorf against hundreds for LDPE.
  BoPET also loses on μ [U].

**Picks:**
1. **Keep 3-mil LDPE.** It is light (0.69 Pa = 3–14 % of δ_max), stiff enough (0.73 %, 1.8 mm),
   tough, about $0.60 a bag [C], and easy to recut on site. Reinforce each hole with a
   tape ring.
2. **PU/sil-coated ripstop (about 1.6 oz, 70 g/m²)** if LDPE tears or scuffs before 20 runs.
   It has 4.7 kg tear and 0 CFM. Put the silicone face down. The joint on the lip wall then needs
   silicone-adhesive tape (Tenacious Tape Silnylon type) or a silicone-sealant bead, because
   ordinary tape will not hold silicone (γ 24) [C]. The alternative is PU face down
   (μ about 0.3–0.5 [U]).
3. **4–5 mil LDPE** as the tough film option: 8.5 durability for +0.46 Pa of w_f and stiffer folds.

## 5. Sources

| # | URL | What it gave |
|---|---|---|
| 1 | reference/Science_Olympiad_Div_B_Rules_2027_Hovercraft.pdf; skirt_cfd/research/rules_track.md | Rules 2a, 3a–3g, 4b, 4f, 4g, 4j, 7j |
| 2 | https://dow.com/es-es/pdp.dow-ldpe-310e-low-density-polyethylene-resin.118873z.html | LDPE density 0.923; 2 % secant 175/185 MPa; Elmendorf 350/260 g; dart 170 g; yield 11 MPa; elongation 390/570 % |
| 3 | https://www.exxonmobilchemical.com/en/chemicals/webapi/dps/v1/datasheets/150000100750/0/en | HDPE HD 6001: density 0.960; 1 % secant 1300 MPa; Elmendorf 9/20 g at 0.5 mil; dart 290 g |
| 4 | https://www.fpcusa.com/content/uploads/participants-database/e927nd.pdf (search snippet) | HDPE Elmendorf 16/130 g/mil |
| 5 | https://mylar.com/wp-content/uploads/2025/08/mylar_a-1.pdf | PET modulus 507 kpsi (3.5 GPa); 92 ga yield 21,500 in²/lb |
| 6 | https://www.tapplastics.com/uploads/pdf/Tech_Data-_Mylar-2018.pdf | PET modulus 710/740 kpsi; density 1.39; roughness 38 nm; resistivity 1e19 Ω·cm |
| 7 | https://www.curbellplastics.com/wp-content/uploads/2022/11/Curbell-Plastics-Flexible-Vinyl-Film-Data-Sheet.pdf | Flexible PVC: tensile 3100/3000 psi; elongation 200/220 %; tear 385 lbf/in |
| 8 | Covestro Platilon datasheets (search snippets only; site returned 403) | TPU tensile 58–70 MPa; 450–550 %; 100 % modulus 7.6–10.3 MPa; tear 50–96 kN/m |
| 9 | https://cdn.shopify.com/s/files/1/0261/6507/files/1.1_oz_Silnylon.pdf | Silnylon 41 g/m²; tear 13.4/10.1 lbF; 0 CFM; HH about 2000 mm |
| 10 | https://cdn.shopify.com/s/files/1/0261/6507/files/1.6_oz_HyperD_PU4000.pdf | PU/sil ripstop 70 g/m²; tear 10.3/7.1 lbF; tensile 43.2/31.6 lbF/in; 0 CFM |
| 11 | https://cdn.shopify.com/s/files/1/1808/2747/files/2019-C_I_Tyvek_1056D_Datasheet.pdf | Tyvek 1056D 55 g/m²; 175 µm; tensile 26.98/25.85 lbf; elongation 10–20 %; Elmendorf 1.91/1.62 lbf; antistatic, corona treated |
| 12 | https://www.spectrumplastics.com/media/eiilgqy3/1073b_rev-4.pdf | Tyvek 1073B Gurley 22 s/100 cc |
| 13 | https://engineeringtoolbox.com/friction-coefficients-d_778.html | μ: PE–PE 0.2, nylon–nylon 0.15–0.25, rubber 1.16 (no film-on-gym-floor data) |
| 14 | https://multimedia.3m.com/mws/media/755526O/innovations-in-bonding-to-low-surface-energy-white-paper.pdf ; https://www.3m.com/3M/en_US/bonding-and-assembly-us/resources/science-of-adhesion/categorizing-surface-energy/ | Surface energies; < 36 mN/m = LSE |
| 15 | https://www.rei.com/product/171315/gear-aid-tenacious-tape-silnylon-patches ; https://backpackinglight.com/forums/topic/tape-for-silnylon/ ; https://backpackinglight.com/forums/topic/10241/ | Silnylon needs silicone tape or sealant; "slippery" |
| 16 | AlphaLab triboelectric table (via search snippet) | PU +40, nylon +30, PTFE −190 nC/J |
| 17 | https://www.homedepot.com/p/Husky-42-Gal-Contractor-Bags-50-Count-HK42WC050B/202973825 ; https://www.usplastic.com/catalog/item.aspx?itemid=40083 | 3 mil bags $29.97 / 50; polyester film about $79–87 / 100 ft |
| 18 | AeroGo air caster literature and Crowley US3513934 (see `aircaster_pillow.md`) | Compliant torus uses less air; rubber "too elastically stretchable", thin PVC preferred |

Not found (search budget exhausted): μ of any film on gym wood or vinyl; PET Elmendorf and μ;
flexible PVC and TPU initial modulus and density; prices for 1-mil LDPE, PET, PVC, TPU,
silnylon and Tyvek.
