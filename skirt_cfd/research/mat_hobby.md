# Skirt materials on small hovercraft: what hobby builders use (2026-12-05)

Scope: bag/pillow skirts on small craft (Science Olympiad, school leaf-blower builds, RC, classroom
kits). For each material: what is reported about friction, durability, flutter, sealing, attachment
and thickness. Every number has a URL; anything from memory is marked **unverified**.

**Access limits on this pass.** scioly.org (wiki and forums) sits behind an Anubis bot wall, so
fetches failed and only search-engine snippets were readable. RC Groups redirects to a paywall
(tollbit). The Pasco manual PDF, the Science Buddies page and Walmart returned 403. Ripstop by the
Roll returned 429. The web-search budget for the session ran out before fabric datasheets (Elmendorf
tear, dart, modulus) could be pulled. Those gaps are listed in section 5.

## 1. Numbers first

Areal mass for films uses LDPE density 0.92 g/cm3 (**unverified**, textbook value): g/m2 = 0.92 x um.
1 mil = 25.4 um. 1 oz/yd2 = 33.9 g/m2.

| Material | Thickness / weight used | g/m2 | Who uses it | Source |
|---|---|---|---|---|
| Contractor / heavy trash bag, LLDPE | 3 mil (76 um) | ~70 | Our workshop, Make RC craft, Flite Test (Peter Sripol), Hackaday 3D-printed craft | rules_track.md section 3; Uline S-12949C: "3 mil", "LLDPE", 36 x 58 in, 15 bags/carton, ~$21-22 https://www.uline.com/Product/Detail/S-12949C/Trash-Liners-Bags/Uline-Contractors-Bags-44-55-Gallon-3-Mil-Clear |
| Thin bin bag | not given (thin, under 3 mil) | under 70 | 3D-printed RC hovercraft manual | search snippet of https://www.scribd.com/document/684906617/3D-Printed-Hovercraft-Manual: "35-120gsm ripstop nylon doesn't work well as it is either too heavy or too porous. Thin bin/trash bags work best and are much easier/cheaper to make." (snippet only; full text not readable) |
| Poly sheeting | 5 mil (127 um) | ~117 | UNL robotics-course hovercraft (wall skirt) | https://cse.unl.edu/~carrick/courses/2011/436/lab1/lab1.pdf, per search summary: "5mil plastic sheeting", the author "found through experimentation that this type and thickness worked well for that size hovercraft" (PDF text itself was compressed and not readable) |
| Poly sheeting | 6 mil (152 um) | ~140 | Person-carrying leaf-blower / shop-vac hovercraft, 4 ft disc | J. Flaten, MN Space Grant: "6 mil plastic sheeting 10' x 25' (enough for ten!) $24" https://dept.aem.umn.edu/~./faculty/flate001/Space_Week_docs_NE_MS_March_2018/Additional%20hovercraft%20comments.doc |
| Ripstop nylon (kite / parachute) | "35-120gsm" range rejected by one maker; 1.1 oz = 37 g/m2 | 35-120 | NC State student 3D-printed craft; Make intern RC craft; RCU posters | Hackaday: "Nylon is great here because it has a low friction coefficient and is nonporous to keep the air in." https://hackaday.com/2017/11/06/3d-printed-hovercraft-takes-to-the-air ; Make: "made out of ripstop nylon, mostly used for kites", "secured using velcro" https://makezine.com/article/science/energy/interns-corner-my-rc-hovercraft |
| Neoprene-coated nylon | ~4 oz/yd2 | 180 | RC finger skirt (RCU "carbonmaverick") | https://www.rcuniverse.com/forum/unusual-r-c-245/3552014-hover-craft-skirt-material.html ("180 gm/sq m", "a little bit heavier that ripstop"; another poster: "a little on the non-supple side") |
| PU-coated nylon weave | 436 g/m2 (full-size craft) | 436 | UK Hovercraft Cruising Club member | https://hoverclub.org.uk/index.php?topic=7218.0 ("1 square metre weighs 436 grams"; "PU is good and the weight is good") |
| Light vs heavier finger-skirt cloth | "about 4/6oz" vs "about 6/8oz" | ~140-200 vs ~200-270 | same thread | same URL: the heavier one gave "poorer performance"; "no stiffer than a comfortable denim" |
| Neoprene-coated nylon, commercial | 16 oz (0.5 kg/m2 class) | ~540 | small commercial builder | search snippet of https://www.instructables.com/Custom-Hovercraft-Skirt: "16-ounce ... neoprene-coated nylon for years, but this is too expensive and heavy" (snippet only) |
| Tyvek | not given | ~42 (1443R, **unverified**) | Science Olympiad competitor, 2017 | https://matthewtran.dev/2017/05/hovercraft-2017/ ("hover height to about 15mm", "increasing friction with the ground", "I was actually looking for ripstop nylon, but I bought the wrong material") |
| Pasco ME-9838 classroom kit | nylon, thickness not published | ? | classroom rider kit, 1.2 m board | Pasco: "rugged nylon skirt" https://www.pasco.com/product/ME-9838 ; Flaten (same .doc): "the material used for the skirt (combined with only 6 holes to let air out) seems to have more friction with the floor than my home-built models" |
| Bicycle inner tube | 12-16 in tube, ~2 psi | heavy | RC | RCU thread above: "not as flexable as other skirt materials, so this craft does not handle rough terrain well" |

Dry sliding friction (generic, solid on solid, Engineering ToolBox
https://www.engineeringtoolbox.com/friction-coefficients-d_778.html):
polyethylene/polyethylene 0.2, polyethylene/steel 0.2, nylon/nylon 0.15-0.25, nylon/steel 0.4,
PTFE/steel 0.05-0.2, rubber/rubber 1.16, rubber/concrete 0.6-0.85, wood/wood 0.25-0.5.
No source found for film on varnished wood, vinyl tile or a sealed gym floor (gap). ASTM D1894 is
the film COF test (200 g sled); slip additives make PE film values vary
(https://store.astm.org/d1894-11.html, per search summary).

Duct tape on the floor: "try to avoid having any duct tape in contact with the floor while the
hovercraft is on - it produces a lot of friction" (Flaten .doc above).

## 2. Material by material

### 2.1 Trash / contractor bag film (LDPE or LLDPE), 1.5-3 mil

The default for small craft. Used by: Make "DIY R/C hovercraft from cardboard and trash bags"
("Heavy duty plastic trash bag", "Transparent bags are easier to work with", two sheets layered,
double-sided tape, ~1 cm and ~3 cm holes; craft "able to survive multiple crashes at speeds up to
25mph") https://makezine.com/projects/diy-r-c-hovercraft-from-cardboard-and-trash-bags ;
Peter Sripol / Flite Test ("Skirt: Hefty Extra Strong Garbage Bag 30Gal", "1" thick Painter's tape
to attach the skirt") https://flitetest.com/articles/peter-s-hovercraft-with-plans ; Hackaday
3D-printed craft ("constructed from a garbage bag", held by a printed clamp ring)
https://hackaday.com/2019/03/07/a-garbage-bag-skirt-is-fit-for-a-hovercraft ; RCU ("for small craft
... trash bags ... it seems to work just fine"; "Rubber doesn't adapt to terrain that well, and is a
bit heavy") https://www.rcuniverse.com/forum/unusual-r-c-245/3552014-hover-craft-skirt-material.html .

- Friction: PE/PE and PE/steel 0.2 (ToolBox), the lowest of the common hobby options short of PTFE.
- Durability: the weak point. Design World on an RCLifeOn bag skirt: "too thin and potentially
  susceptible to rips" https://www.designworldonline.com/creating-a-hovercraft-from-a-plastic-bag-and-3d-printer/ .
  But Hackaday 2022: after a crash "the trash bag air skirt stayed intact"
  https://hackaday.com/2022/12/05/trash-bag-and-foam-board-hovercraft-doesnt-fail-to-succeed-or-fail .
  A builder on rough ground: "the skirt gets holes quickly" on "rough concrete and gravel", suggests
  "sail material or even just heavier plastic bags" (search snippet; page not opened).
- Flutter: none reported specifically. Light film is the stability-friendly choice (Chung 1997,
  already in first_principles.md).
- Sealing: film is airtight; leaks come from tape wrinkles (our workshop) and pin holes.
- Attachment: tape (painter's tape fell off: Flite Test foam craft, "I had some problems with the
  blue painters tape falling off", "would probably use packing tape, or duct tape"
  https://flitetest.com/articles/foam-test-hovercraft ), double-sided tape (Make), printed clamp ring
  (Hackaday 2019). Flaten: duct tape "really doesn't stick well enough to bare wood", sticks to
  melamine; he uses "at least a whole roll (60 yards)" per big craft.
- Cost: ~$1.40 a bag (Uline, $21-22 for 15).

### 2.2 Heavier poly sheeting, 4-6 mil

School and person-carrying craft: 5 mil (UNL lab), 6 mil (Flaten). Chosen for durability on big,
heavy craft. Flaten's failure spots: plastic chewed at the board edge (he wraps an inner tube or
tape under it), and "The plastic sheeting can rip off around the edge of the plastic lid, so I tend
to reinforce the sheeting over a larger area than will be covered by the plastic lid."
Science Buddies expert: thicker skirt mainly buys durability (search summary of
https://www.sciencebuddies.org/science-fair-projects/ask-an-expert/viewtopic.php?p=36022 ).
Cost: 1.7-2x the areal mass of 3 mil (117-140 vs 70 g/m2), stiffer in bending (scales with t^3,
**unverified** plate theory).

### 2.3 Ripstop nylon (uncoated, PU-coated, silicone-coated "silnylon")

The usual "upgrade" in RC and in generic SciOly how-to pages. ParkingDay guide (not official, low
authority): "Ripstop nylon is ideal for the skirt due to its durability and resistance to tearing."
"Trash bags can be a cheap alternative for initial testing, but they are not suitable for
competition." https://parkingday.org/how-to-build-a-hovercraft-for-science-olympiad/

- Friction: Hackaday/NC State claims "low friction coefficient"; ToolBox nylon/steel 0.4 vs PE/steel
  0.2, so nylon is not lower than PE film. Pasco's nylon skirt felt draggier than home-built poly
  skirts (Flaten), though he blames the 6 holes too.
- Porosity: uncoated ripstop leaks. RCU: "You can put a rubber coating to keep the air from seeping
  through it"; one builder smeared "plain 100% silicone" in with a trowel, silicone side in; another:
  "look for some kind of Silicon Spray". The 3D-printed manual: "either too heavy or too porous".
- Silnylon: slippery (3F UL Gear: "will become more slippery and difficult to work with on a normal
  sewing machine"; silnylon "cannot be sealed by applying adhesive strips at the factory"
  https://3fulgear.com/2021/10/24/tent-fabric-silnylon-vs-pu-nylon-vs-polyester/ ). Hammock Forums:
  "If you take an abrasive dish pad you can rub the coating right off your silnylon"
  https://www.hammockforums.net/forum/showthread.php/97899-Understanding-nylon-coatings . Tape does
  not hold on silicone (**unverified**, common experience): bad fit for a taped skirt.
- PU nylon: coated one side ("PU is a coating on one side only"), "has a history of delamination",
  "will still flake with enough abrasion" (same Hammock Forums thread); PU at 1500 mm "tends to have
  a lifespan of only 2 years" (3F UL Gear). Tape sticks to the PU face better than to silicone
  (**unverified**).
- Attachment: sewing (kite fabric "easy to use and sew", RCU), velcro (Make intern), silicone plus
  O-rings (circuitdigest: "built from ripstop nylon, supported by foam and sealed tightly using
  silicone and O-Rings" https://circuitdigest.com/news/diy-hovercraft-showcases-multi-surface-mobility ).
  Heavy coated fabric is hard to bond: hot glue "seemed to work the best (but still not good enough)";
  super glue, Gorilla Glue, magnets failed https://hackaday.io/project/1769/log/4635 .
- Typical weights: 1.1 oz (~37 g/m2) to 1.9 oz (~64 g/m2) PU ripstop (**unverified**, retail
  listings not readable this pass). Price ~$8-15/yd at 60 in wide (**unverified**).
- Flutter: Make intern: "At first the skirt was droopy and the air distribution was not good".

### 2.4 Coated fabrics: neoprene, TPU, rubber (finger skirts, full-size)

Hackaday commenter: racing and recreational hovercraft use "TPU-coated nylon" and "there's
definitely no need to go to Kevlar reinforced materials"; "the pressure of the skirt on the ground
is basically your hovercrafts ground pressure" (2022 article above). Industry: skirts are "fabrics
coated with rubber" (Musthane https://www.musthane.com/?p=3680 , per search summary). At 180-540
g/m2 these are 2.5-8x our film's mass and stiffer; Gaz on the UK forum saw "poorer performance" when
going heavier. Not a fit for a 2-3 kg craft with 0.025 N of thrust margin.

### 2.5 Tyvek

One SciOly competitor (2017, Matthew Tran) used it by mistake: 15 mm hover height, but "increasing
friction with the ground". Tyvek is a spun-bonded fibre sheet, slightly air-permeable
(**unverified**). Not recommended.

### 2.6 Classroom kits

Pasco ME-9838: nylon skirt clamped into a groove of a rubber bumper by wires and a Gripple ("To
prevent leaks make sure the wires are cinched up very tight"), centre attached with washers
https://www.manualsdir.com/manuals/340850/pasco-me-9838-hovercraft.html?page=9 . Pitsco: no skirt
spec found (search returned nothing).

## 3. What Science Olympiad sources say (snippets only, site blocked)

- scioly.org wiki Hovercraft (search snippets): bag skirt "a completely contained cushion of air,
  possibly with many small holes poked in it to decrease friction", one of the most common designs,
  friction is its main weakness; "Many Science Olympiad hovercrafts use a flat piece of wood or foam
  core at the bottom of a bag skirt to reduce friction"; the skirt is "the largest determining factor"
  and needs "testing, testing, and more testing". https://scioly.org/wiki/Hovercraft
- scioly.org forum (2010-era): "a bag skirt with one largish square hole in bottom of bag" worked
  well; hole placement takes tuning. https://scioly.org/forums/viewtopic.php?t=10867&start=160
- No scioly source found that names a material with a thickness. The 2027 B rules say nothing on
  skirt material (rules_track.md).

## 4. Pros / cons summary for this craft (330 x 320 deck, taped, pad under centre)

| Material | Friction | Durability | Flutter / stability | Seal | Taping | Mass |
|---|---|---|---|---|---|---|
| 3 mil LLDPE contractor bag (current) | 0.2 class (best common) | tears and punctures; patch under holes | lightest, best per Chung | airtight | weak on PE; packing tape OK, painter's tape fails | 70 g/m2 |
| 4-6 mil poly | same 0.2 | better | heavier, stiffer | airtight | same | 93-140 |
| PU ripstop 1.1-1.9 oz | 0.4 on steel (higher) | rip-stop, abrasion OK; PU flakes | similar mass, limp fabric | coated face only | PU face takes tape (unverified) | 37-64+ |
| Silnylon | slippery | coating rubs off | light | good | tape won't hold (unverified) | ~45 (unverified) |
| Uncoated ripstop / kite | 0.15-0.4 | good | light | porous | sew | 35-120 |
| Tyvek | reported higher drag | good | light | slightly porous (unverified) | OK | ~42 (unverified) |
| Neoprene / TPU / PU heavy cloth | rubber up to 1.16 | best | heavy, stiff | airtight | glue/sew | 180-540 |

## 5. Gaps (search budget ran out)

- No measured COF of PE film or nylon on varnished maple, vinyl tile or sealed concrete.
- No Elmendorf tear / dart / puncture numbers for a specific 3 mil contractor bag (the Staples
  "480 gram (ASTM D1922)" snippet belonged to a different liner and is not used).
- No readable gsm/price for PU or silicone ripstop listings this pass.
- scioly.org wiki/forum text, RC Groups threads and the Pasco/Science Buddies pages were not readable.
