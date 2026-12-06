# Wear pad and attachment materials (pad_tape)

Scope: the disc under the bag centre (now 140 mm x 0.48 mm PLA, `WEAR_PAD_D`/`WEAR_PAD_T`), the
tape that holds it on, and the tape patches the air holes are cut through. The skirt design stays
as it is (taped pillow, no centre tie). Written 2026-12-05. Every number has a source; anything
without a source is marked **unverified**. The session's web-search budget ran out before
Nashua 360, 3M 8086 and LDPE film strength could be looked up; those are marked.

## 1. The friction budget: why the pad material matters less than the pad load

Thrust margin ~0.025 N (task brief). A touching pad costs `F = mu * N`, so the most load the
floor can carry before the craft stalls is `N_max = 0.025 / mu`:

| Face on the floor | kinetic mu used | N_max | as grams on the floor |
|---|---|---|---|
| PTFE | 0.10 | 0.25 N | 25 g |
| UHMW-PE | 0.07-0.12 | 0.21-0.36 N | 21-36 g |
| HDPE (milk jug) | 0.20-0.28 | 0.09-0.13 N | 9-13 g |
| acetal | 0.18-0.25 | 0.10-0.14 N | 10-14 g |
| nylon | 0.25-0.35 | 0.07-0.10 N | 7-10 g |
| PLA (now) | 0.35-0.55 | 0.045-0.07 N | 5-7 g |
| LDPE (the bag film itself) | 0.60 | 0.04 N | 4 g |

(mu sources in section 2.) Out of 1.7-2.73 kg, even the best face lets only ~1 % of the
weight touch. So **no material makes a loaded pad work; the pad has to be a light-touch
backstop.** The material decides whether a brush (a bump, a seam, pitching at the start)
costs 5 g or 25 g of drag. PTFE/UHMW are ~4-5x better than the current PLA and ~6x better than
the bare LDPE film.

## 2. Pad face materials: friction numbers

Floor-specific data (wood gym floor, vinyl) is scarce. What was found:

| Material | kinetic mu | Counterface / method | Source |
|---|---|---|---|
| PTFE | 0.10 | ASTM D3702, 2.77 kg/cm^2, 253 mm/s (counterface not stated) | Fox, "Polymer Tribology", LUBE Magazine 135, Oct 2016, table 1: https://www.toxicdocs.org/d/38EqNRxZqNR58VrL3wk4GjY3 |
| PTFE | 0.12-0.15 dynamic | supplier table | Interstate Plastics (search snippet; page 403 on fetch): https://www.interstateplastics.com/Friction-Resistance-Material-Sample-Pack-Accessories-EAFRICTIONRESISTANCE.php |
| PTFE | 0.04-0.10 ("like wet ice") | furniture-glide vendor claim, no method | https://furnica.com/blogs/guides/felt-vs-teflon-furniture-glides-flooring-guide (search snippet) |
| PTFE on PTFE / on steel | 0.04 / 0.05-0.2 | handbook | https://engineeringtoolbox.com/friction-coefficients-d_778.html |
| UHMW-PE | 0.12 (0.13 oil-filled) | ASTM D3702 as above | Fox 2016 (above) |
| UHMW-PE | 0.07 dynamic | supplier table | Interstate Plastics (above, snippet) |
| UHMW tape | "low coefficient of friction ... exceeded only by PTFE", "superior abrasion resistance" vs PTFE; no number | 3M 5421/5423 data sheet | https://multimedia.3m.com/mws/media/96282O/3m-tm-uhmw-polyethylene-5421-and-5423-tape.pdf (snippet; PDF 403) |
| HDPE | **0.20** (static 0.31) | HDPE pallet runners on a **hardwood** trailer floor | Strauss et al., SAE 2002-01-3104: https://saemobilus.sae.org/content/2002-01-3104 |
| LLDPE | **0.24** (static 0.29) | same hardwood floor | same |
| HDPE | 0.28 | ASTM D3702 | Fox 2016 |
| PE on PE / on steel | 0.2 | handbook | engineeringtoolbox (above) |
| LDPE | 0.60 | ASTM D3702 | Fox 2016 |
| PP homopolymer (corrugated plastic) | 0.26 | ASTM D3702 | Fox 2016 |
| acetal homo / co | 0.20 / 0.18 | ASTM D3702 | Fox 2016 |
| acetal | 0.25 | supplier | Interstate (snippet) |
| nylon 66 / cast nylon 6 | 0.25 / 0.26 | ASTM D3702 | Fox 2016 |
| nylon | 0.35 | supplier | Interstate (snippet) |
| PLA | 0.35-0.55; 0.492 natural; 0.54 at 0.5 m/s, 0.7 MPa; 3D-printed has **higher** mu than moulded, and lower along the print direction | pin-on-disc studies | search summary of https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-9831d5af-dbdf-4366-a266-3c1eb437480f/c/Kujawa_Tribol_23v54n2_p045_054.pdf and https://reference-global.com/article/10.2478/msp-2025-0039 (not read in full) |
| "plastic tape" on PVC (≈ vinyl floor) | **0.229** dry, 0.212 wet | inclined-plane, PVC gutter | arXiv 1902.03573, table 1 (read from the PDF): https://arxiv.org/pdf/1902.03573 |
| wood on PVC | 0.296 dry | same | same |
| felt | no number found | - | furniture guides call it "low friction" only (https://www.bobvila.com/articles/best-furniture-sliders) - **unverified** |
| silicone-coated (release) paper | no number found | - | **unverified** |
| polyurethane-finished maple gym floor | no plastic-on-gym-floor number found | - | **unverified**; treat the hardwood (SAE) and PVC (arXiv) rows as the best proxies |

Notes:
- The tables disagree by up to 2x (UHMW 0.07 vs 0.12), and the order PTFE ≈ UHMW < acetal ≈ HDPE ≈ PP
  < nylon < PLA < LDPE is the robust result.
- PTFE vs UHMW: same friction within the data spread; UHMW wins on abrasion (3M, above). PTFE film
  wears and cold-flows on grit (**unverified**, general knowledge).
- Felt is fibrous, picks up grit and hair, and is thick and heavy (**unverified**). Release paper softens
  if the floor is damp (**unverified**). Neither is recommended.

## 3. Pad build options: thickness and mass

Area of a 140 mm disc = 153.9 cm^2.

| Build | Thickness | Mass (calc) | Floor face mu | Comment |
|---|---|---|---|---|
| PLA disc (now) | 0.48 mm | 9.2 g (PLA 1.24 g/cm^3, **unverified** density) | 0.35-0.55 | rough printed face, worst plastic here |
| PLA disc + UHMW tape face (3M 5421: 5 mil UHMW backing, 6.7 mil total, rubber adhesive) | 0.48 + 0.17 mm | 9.2 + ~2.6 g | 0.07-0.12 | 3M 5421 thickness: https://3m.com/3M/en_US/p/d/b40069119 (snippet). **Recommended** |
| PLA disc + PTFE tape face (3M 5490: 2 mil PTFE, 3.7 mil total, 27 oz/in = 3.0 N/cm to steel) | 0.48 + 0.09 mm | 9.2 + ~2.5 g | ~0.10 | https://multimedia.3m.com/mws/media/120497O/ptfe-extruded-film-tape-5490-5491.pdf (snippet). Good, less abrasion-tolerant |
| HDPE milk-jug disc | ~0.4-0.6 mm (**unverified**) | ~6-8 g (**unverified**) | 0.20-0.28 | free; but HDPE is itself low-surface-energy, so taping the pad on is as hard as taping the bag |
| 3-6 mm foam board + UHMW face | 3-6 mm | ~8-20 g (**unverified**, foam-board density not found) | 0.07-0.12 | stiff: holds the hole ring off the floor (see the hole sims); its paper face takes tape well (**unverified**) |
| acetal / nylon sheet | 0.25-0.5 mm | 5-11 g (densities 1.41/1.14, **unverified**) | 0.18-0.35 | no gain over UHMW tape on PLA, costs more |
| Corrugated PP | 2-4 mm | **unverified** | 0.26 | flutes give a ribbed face; LSE like PE |

UHMW-face choices by adhesive (3M 2016 one-pager, snippet: https://multimedia.3m.com/mws/media/1289838O/3m-uhmw-pe-5423-tool-2016.pdf):
5421 rubber, 6.7 mil; 5423 rubber, ~0.30 mm (12 mil), "highest adhesion to steel"; 5425 acrylic, 5.1 mil,
positioned "for bonding to low-surface-energy plastics", mid adhesion.

Prices (search snippets, Dec 2026): 3M 5421 1" x 18 yd $123.99 Zoro
(https://www.zoro.com/3m-uhmw-film-tape-5421/i/G923354904/), $119.95 Global Industrial (sold 9/case)
(https://www.globalindustrial.com/p/5421-uhmw-film-tape-1-x-18-yd-67-mil-transparent-9-rollscase), Uline S-10316
(https://www.uline.com/Product/Detail/S-10316/3M-Single-Coated-Tape/3M-5421-UHMW-Film-Tape-1-x-18-yds).
**Cheaper:** CS Hyde UHMW 10 mil rubber adhesive 1" x 5 yd, $18.99 Zoro
(https://zoro.com/cs-hyde-tape-blk-uhmw-rubber-adh-10-mil-1x5-yd-19-10r-blk-1-5/i/G3420039); CS Hyde also sells
5 mil and 2" widths (same Zoro listings). PTFE film (no adhesive) 0.005" x 12" CS Hyde $7.27/ft
(https://cshyde.com/compare/films/ptfe-skived-film); 12" x 25 ft roll $105.99 Zoro
(https://www.zoro.com/zoro-select-white-ptfe-film-stock-25-ft-l-x-12-w-x-0005-thick-g15-5f-12x25/i/G8438053/).
Bare PTFE film can't be taped on reliably (PTFE 18.5-19 dynes/cm, below), so buy it adhesive-backed or use tape.

## 4. Sticking to PE: the numbers

Surface energy: PE ~30-31 dynes/cm, PTFE 18.5-19; 3M calls anything below 36 dynes/cm "very difficult
to bond" (https://www.3m.com/3M/en_US/bonding-and-assembly-us/resources/science-of-adhesion/categorizing-surface-energy/;
https://www.machinedesign.com/archive/special-techniques-and-adhesives-needed-bond-low-surface-energy-plastics).
Standard acrylics "generally do not bond well to LSE plastics"; rubber adhesives wet LSE better but have
"poor resistance to temperature, weather" (Avery Dennison LSE page, snippet:
https://tapes.averydennison.com/na/en/home/explore-tapes/technologies/lse-bonding.html).
PLA surface energy: not found, **unverified**.

Conversion: 1 oz/in = 0.109 N/cm.

| Tape | Adhesive / backing / thickness | Peel on **PE** | Peel on steel | Other | Source |
|---|---|---|---|---|---|
| DuPont Tyvek Tape | permanent acrylic / BOPP / 3.0 mil | **16 oz/in (1.75 N/cm) at once, 20 oz/in (2.2 N/cm) after 72 h** | 40 oz/in (4.4 N/cm) | tensile 27 lb/in, elongation 125 %, -40 to 220 F | DuPont bulletin 43-D100797 (read from PDF): https://www.buildsite.com/pdf/duponttyvek/Tyvek-Tape-Technical-Notes-2911908.pdf |
| Tuck Tape 21908 (blue sheathing tape) | solvent acrylic / UV PP / 4.1 mil | substrate not stated: 60 oz/in (6.6 N/cm) | - | tensile 30 lb/in, elongation 160 %; "outstanding adhesion on polyethylene"; only CCMC-evaluated tape for PE vapour barrier (#14018-R, #11955-R); press firmly, clean dry, 30 mm each side of a seam; adhesion rises with warmth | Intertape sheet (read from PDF): https://fr.itape.com/wp-content/uploads/2023/05/21908-SheathingTape_SS.pdf ; https://www.itape.com/wp-content/uploads/2025/08/instructions/tuck-tape-sheathing-tape-installation-instructions.pdf |
| 3M Polyethylene Tape 480 | acrylic / PE / 5.1 mil | substrate not stated: 2.4 N/cm (22 oz/in) | - | 520 % elongation, 21 N/cm tensile; "splicing and repairing polyethylene sheeting"; apply 16-27 C | 3M TDS Aug 2024 (read from PDF): https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/480_-_Data_Sheet.pdf |
| 3M VHB LSE-110WF | modified acrylic foam, double-sided, 1.1 mm | PP 42 N/cm (90 deg, 72 h) | 44 N/cm | bonds PP/TPO "without primer"; LSE-060WF is 0.6 mm, 30 N/cm steel | snippets of https://www.3m.com/3M/en_US/p/d/b5005036160/ and https://www.3m.co.uk/3M/en_GB/p/d/b5005036159 |
| 3M 9471LE / 9472FL (300LSE transfer adhesive) | acrylic LSE, 50 / 130 um | PP 7.5 N/cm (15 min) -> 8.1 N/cm (72 h) / PP 14.9 N/cm (72 h) | - | 9472LE: 130 um 300LSE, "very high initial adhesion", bond grows with time | snippets of https://www.3m.com/3M/en_XW/p/d/b40071705/ and the 9471LE sheet on mouser.com |
| tesa double-sided LSE (example) | - | PE 5.5 N/cm initial | 9 N/cm | PE ≈ 60 % of steel | search summary of tesa LSE pages: https://www.tesa.com/en/industry/lp/lse-mounting-solutions |
| Gorilla Tape | natural + synthetic rubber / PE-coated cloth / 0.43 mm | no PE number; maker claims it sticks to PE and PP | 85 oz/in (9.3 N/cm) | tensile 50 lb/in, **elongation 21 %** (stiff), 66 C continuous | TDS 6-10-15 (read from PDF): https://usplastic.com/catalog/files/specsheets/Gorillatape.pdf ; claim: https://gorillatough.com/product/ultimate-gorilla-tape |
| Scotch Heavy Duty 3850 (packing) | hot-melt rubber / BOPP / 3.1 mil | not found | not found | "40x stronger [shear holding, ASTM D3654B] than acrylic tapes" | Office Depot listing + Zoro-hosted Scotch sheet (snippets): https://www.officedepot.com/a/products/153363792/Scotch-Heavy-Duty-Shipping-Packing-Tape/ |
| generic duct tape | rubber / cloth | not found | - | - | **unverified** |
| UHMW tapes 5421/5423 (rubber), 5425 (acrylic, "for LSE plastics") | see section 3 | not found | not given | - | 3M one-pager (snippet, above) |
| Nashua 360, 3M 8086, Patco/tesa 4646 greenhouse tapes | 6 mil UV PE + acrylic is the usual greenhouse build | not found | - | user reports mixed ("came off shortly after"); "best applied to clean polythene in warm conditions" | snippets: https://www.tesa.com/en-us/industry/tesa-4646.html , https://www.groworganic.com/products/clear-poly-repair-tape-4-x-48-roll ; Nashua 360 / 3M 8086: **not found, unverified** |

What the numbers say:
- Ordinary acrylic tapes hold PE at **~40-60 % of their steel value** (Tyvek 16/40, tesa 5.5/9). LSE
  adhesives (VHB LSE, 300LSE) hold PP at **~95 %** of steel (42/44 N/cm).
- Bond grows with dwell: Tyvek on PE +25 % at 72 h; 9471LE on PP +8 %. **Tape the skirt at least a day
  (ideally 72 h) before impound** and press hard.
- The bag film limits a strong bond anyway: 3-mil LDPE at an assumed 10-25 MPa breaks at ~8-19 N/cm
  (**unverified** film strength, search budget ran out). An LSE bond (8-42 N/cm) is as strong as the film;
  a packing/duct tape on PE (~2-5 N/cm by the ratios above) peels first.

### Peel and creep at the hole patches and pad edge (estimate)

Membrane tension T ≈ p * r: at p = 500-1050 Pa and a sheet radius of curvature of ~0.1 m (assumed),
T ≈ 50-105 N/m = **0.5-1.05 N/cm**. A patch carries this mostly in **lap shear** (tape and film side by
side), which is far stronger than peel. Peel only happens where an edge lifts: at a cut hole edge, or
where the pad corner levers the film when it touches. With ~1.75-2.2 N/cm on PE (Tyvek) the margin is
only ~2x against the full tension, so:
- **Round every patch corner** and keep the hole **≥ 10 mm inside the patch edge** (**unverified** rule of
  thumb) so tension reaches the tape edge in shear, not peel.
- **Creep:** rubber/hot-melt tapes are strong in shear holding at room temperature (3850 claim above) but
  soften with heat (Avery: poor temperature resistance); acrylics creep less once set and are UV and
  age stable (Tyvek, Tuck, 3M 480 all acrylic). Run time is seconds and the gym is ~20 C, so creep only
  matters over days in a hot car or impound box (**unverified** judgement). Store the skirt flat and cool.

## 5. Should the floor face and the hole patches get a low-friction layer?

**Yes, on the floor face around the holes.** Reasons:
1. That ring is exactly where the sheet is closest to the floor (the hole sims put holes inside the
   footprint, 1-3 mm off the floor), and the bare LDPE there is the worst slider in the table (mu 0.60,
   Fox 2016) - 5-8x worse than UHMW/PTFE.
2. A UHMW tape patch can be **the** hole patch (replace the packing tape): one layer reinforces the cut,
   slides, and stiffens the hole rim against suck-down. Bending stiffness scales with E*t^3; a 10 mil UHMW
   patch over 3 mil LDPE is roughly 10-30x stiffer locally (**unverified**: UHMW and LDPE moduli not looked up).
3. Cost in mass: a 50 mm square patch of 0.17 mm UHMW tape is ~0.4 g (**unverified** density 0.94-1.0).

Caution: no PE peel number was found for any UHMW tape. Test before trusting: stick 2" x 2" squares of
5421 (rubber) and 5425 (acrylic, the LSE one) on a scrap of the same contractor bag, wait 72 h, peel by hand
and flex. If they lift, put the UHMW over a Tuck Tape / Tyvek Tape patch instead (both acrylic PE-rated;
their BOPP/PP backing is itself LSE, so that interface needs the same test).

## 6. Attaching the pad (rule 4j: falling off = x0.8)

Order of reliability (no source tested pad attachment; this is reasoning from the data above):
1. **Full-face double-sided LSE bond** (300LSE transfer tape 9472LE, 130 um, ~2 g, or VHB LSE-060WF,
   0.6 mm, heavier) between the pad and the film, plus
2. **a perimeter ring of PE-rated acrylic tape** (Tuck Tape 21908 or Tyvek Tape) lapped half on the pad's
   back edge, half on the film, so the pad edge is captured and can only come off by peeling the film itself.
   Keep the floor face clear of tape seams (a seam step is what catches).
3. Today's duct tape over the pad face: works, but puts rubber-adhesive cloth (unknown mu, 0.43 mm step
   for Gorilla) on the sliding face. Gorilla's 21 % elongation (vs 125-160 % Tyvek/Tuck, 520 % 3M 480)
   means it fights the film's stretch at the pad edge.
- A mechanical clamp (thin inner disc inside the bag, outer pad clamped through the film by pins) cannot
  peel at all, but needs new printed parts and film holes; mention only, not recommended without the user.

Prep for any of them: clean the PE with isopropyl alcohol, dry, apply above 16 C, rub down hard, dwell
24-72 h (3M 480 TDS application range; Tuck instructions; dwell gains above). Impound a spare pad and the
tape as spare parts (rules_track.md, rule 2a).

## 7. Top 3 picks

1. **UHMW-PE tape on the floor face of the existing PLA disc** (3M 5421/5425 or CS Hyde 10 mil, $19 per
   1" x 5 yd). mu 0.07-0.12 vs PLA 0.35-0.55: a light touch costs ~4x less drag; better abrasion than PTFE;
   +~2.6 g. PTFE tape (3M 5490, mu ~0.10) is the equal alternative.
2. **UHMW tape as the hole patches, on the floor face** (2" squares, rounded corners). Covers the
   near-floor LDPE (mu 0.60) right where the sims put the sheet closest to the floor, reinforces the hole and
   stiffens it against suck-down. Needs the 72 h peel test on the bag film first.
3. **Pad attachment: 300LSE/VHB-LSE full-face bond + Tuck Tape (or Tyvek Tape) perimeter ring.** LSE
   adhesive holds PP at 95 % of steel (42/44 N/cm) vs ~40-60 % for ordinary acrylics on PE; Tyvek Tape on
   PE is a sourced 1.75-2.2 N/cm; Tuck is the only CCMC-evaluated tape for PE film. Use it, not
   packing/duct tape, for every tape-to-bag joint, with 24-72 h dwell.
