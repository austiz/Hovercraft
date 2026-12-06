# Rules and track constraints on the skirt and hover gap

Sources read for this note (2026-12-05):

- **R** = `reference/Science_Olympiad_Div_B_Rules_2027_Hovercraft.pdf` (4 pages, B31 to B34),
  text extracted with pypdf 6.19. Page numbers below are PDF pages (p1 = B31 ... p4 = B34).
- **W** = `reference/Hover Racer Workshop.html`, the repo's source workshop. It is **not** an
  official or coaching source; it was written for the foam-board + RS-550 propeller build.
  Treat its numbers as a starting recipe.
- **Web** = search results, cited by URL. scioly.org (wiki and forums) sits behind an Anubis bot
  wall and soinc.org FAQ pages returned HTTP 403, so the scioly.org and soinc.org FAQ items below
  come from **search-engine snippets only**, not from reading the pages. They are marked "(snippet)".

---

## 1. Rules that constrain the skirt and gap (2027 Div B, verbatim extracts)

| Rule (page) | Verbatim (short) | Consequence for the skirt / gap |
|---|---|---|
| 3a (p1) | "The vehicle must fit into a 40.0 cm x 40.0 cm x 40.0 cm box when levitated in the ready-to-run configuration." | Box is checked **while floating**, so the puffed skirt counts. Deck 330 x 320 mm leaves at most **35 mm per side (X) and 40 mm per side (Y)** of skirt bulge beyond the deck outline, less anything else that sticks out (dowel, cradles). Height: dowel top + hover height + bag depth must stay <= 400 mm. |
| 3a (p1) | "Vehicles must not modify or damage the track." | No adhesive skirt residue, nothing that scuffs the surface. |
| 3c (p1) | "The vehicle must levitate on a cushion of air as it moves down the track. Participants may be asked to demonstrate levitation by pushing the vehicle slightly down. If it then rises, it is levitating." | The push-down test needs a **positive heave stiffness**: pushing down must raise cushion pressure (bag gets squashed, gap closes) and the craft must spring back. A skirt that only rises when unloaded fails. |
| 3c (p1) | "Contact of vehicle components with the track surface or inside edge of the track's side rails is permitted. Vehicle components cannot contact the top or outside edge of the side rails." | Skirt-floor contact is **legal** (no penalty), so the only cost of contact is friction. The skirt may rub the **inside** of the rails but must never ride over them. |
| 3d (p1) | "All thrust and lift on the vehicle must be achieved with air pressure." | No wheels/rollers carrying weight; the skirt + air must carry all 2.73 kg. |
| 3e (p1) | "...1/4" or larger wooden dowel vertically attached within 3.0 cm of its front edge such that the top end is at least 20.0 cm above the track's surface when levitated." ... "the dowel ... will be the first part of the vehicle to break a laser timing beam" | Dowel height is measured **when levitated**, so a lower hover height eats dowel margin. Nothing may be in front of the dowel at beam height (15 to 19 cm, rule 6e); a forward skirt bulge is far below the beam, so it is not affected. |
| 3f-i (p1) | "All propellers/impellers, including those under the vehicle, must have shielding that prevents a 3/8" dowel from touching them." | A skirt opening under the blower port must not give a 9.5 mm dowel a path to the impeller (the port guard covers this; a skirt that is cut away under the port would expose it). |
| 3f-ii (p1) | "Lithium and lead batteries are prohibited." ... "the expected voltage across any two points does not exceed 12.0V, as calculated by their individual labels." | Fan supply is capped at 10 NiMH cells (12.0 V label). Skirt flow/pressure can't be bought with voltage. |
| 2a (p1) | "Each team must impound only one vehicle, any spare parts, and any papers/notes" ... "No additional papers/notes may be brought into the competition area after impound." | A **spare skirt and tape can be impounded as spare parts**. The hole-tuning chart must be impounded too. |
| 2b (p1) | "Tools are items that do not travel with the hovercraft on its competition runs." | Scissors / hole punch / tape for on-site skirt tuning are tools (not impounded). |
| 4b (p2) | "Teams may modify the vehicle to bring it into compliance during their testing period." | Skirt repair/tuning is allowed inside the 8 min. |
| 4e (p2) | "Teams have a competition time of 8 minutes ..." "Practice runs are not allowed." | No on-track skirt tuning runs; the skirt must be right on the first run. |
| 4f (p2) | "teams may dry-sweep the track, but may not wet it or apply any substance. Teams may take measurements of the track and the surface it is on, but may not request changes to the track's position or leveling." | Dust is removable; the floor slope and joints are not. Skirt must tolerate unknown slope and roughness. |
| 4g (p2) | ES-provided nickels "approximately between 5 g and 1 kg" (5d, p3); "nor will they be allowed to use any adhesive or tape to affix the rolls or nickels" | Loaded mass varies by up to ~1 kg **per run, team's choice**: the skirt must float both light (~1.7 kg) and full (2.73 kg). Full MS (20 pts) needs R = 4.5, N = 20 -> 4(4.5) + 0.1(20) = 20, i.e. **all** nickels. |
| 4h (p2) | "An incomplete run occurs if a vehicle fails to move for 3 seconds before crossing the finish line or the dowel fails to cross the finish line within (2 x TT) seconds." | Skirt friction that stalls the craft for 3 s ends the run. |
| 4i (p2) | "If the vehicle's dowel does not cross the starting line within 3 seconds of launching, it does not count as a run" | Breakaway from rest must be quick: the dowel (<= 3 cm behind the front edge) must move ~3 cm + standoff in 3 s from zero speed, so static skirt friction at launch matters. |
| 4j (p2) | "If any part of the vehicle ... fall off during a run, the team incurs one construction penalty" | A wear pad or tape patch that peels off = x0.8 penalty (7j). |
| 4l (p2) | "place their vehicle, including the nickel load, on the track fully behind the start line" ... "The Event Supervisor will provide and hold a wood block against the front of the vehicle" ... "The team then activates their vehicle's motor(s) and removes their hands" | The skirt **inflates against the block**, then the block is pulled. Inflation must finish and the craft must sit level before "3, 2, 1, launch". |
| 4m (p2) | "Timing starts when the vehicle's dowel crosses the start line and stops when the dowel crosses the finish line." | |
| 4n (p2) | "the team must not touch their vehicle or interfere with its run" | No mid-run nudges for a dragging skirt. |
| 4d (p2) | "The Target Time will be between 6.0-18.0 seconds" | Mean speed over 1.85 m: **10.3 to 30.8 cm/s**. Thrust is tiny, so drag must be near zero. |
| 7d-iii, 7f-v (p4) | ramp: DS "multiplied by 0.5"; "Mass Score for a run using the ramp = 0" | The ramp is not an option, so the skirt must start from rest on the flat. |

**Not in the 2027 Div B rules:** any rule on skirt **material**, skirt **construction**, hole
count/size, skirt-floor contact pressure, or air exits. The only air rules are 3c (levitate,
push-down test), 3d (all lift and thrust by air pressure) and 3f-i (impeller shielding).
Searched the extracted text for "skirt": **zero hits** (the word does not appear in the 2027 B rules).

## 2. The track (rule 6, p3)

| Item | Verbatim / value | Skirt relevance |
|---|---|---|
| Width | "a 45.0 ± 0.5 cm wide" | Between rails: 44.5 to 45.5 cm. A 40 cm-wide craft has **22.5 to 27.5 mm per side** to the rails; a craft at the box limit can drift into a rail (contact allowed by 3c, but friction). |
| Length | "at least 240 cm long" | |
| Surface | "on a non-carpeted smooth floor or other firm smooth base surface, such as a countertop" | Unknown in advance: tile with grout joints, sealed concrete, vinyl, laminate, plywood, countertop. |
| Rails | "rails each with a height at least 30.0 mm (standard 2x4 framing studs or steel framing studs recommended)" | A 2x4 is 38 x 89 mm, so rails are 30 to ~90 mm tall. Skirt bulge below that height can rub the inside face. |
| Rails fixed | "Each rail must be securely affixed to the floor, base, or each other." | |
| Base quality | 6c: "should provide as level a surface as possible. Small imperfections in the track's base surface, though, do not disqualify the track ... the point of a hovercraft is to traverse uneven terrain." | **Joints, small steps and slope are expected and legal.** The gap must clear them. No number is given for allowed unevenness. |
| Surface info | 6c: "Tournaments are encouraged to make available ahead of time information about the type of surface" | Ask the tournament for its surface. |
| Timed length | 6d: "fixed at 185.0 ± 0.5 cm. A start line must be marked that is at least 45.0 cm from the end of the track." | 45 cm of run-up behind the start line at most is guaranteed (more if the track is longer). |
| End | 6d: "a cushioned barrier at least 5.0 cm past it must block the channel" | |
| Timing | 6e: "beams at a height of 17.0 ± 2.0 cm" (photogates), else 3 timers, lasers recommended | Dowel must reach >= 20 cm when levitated (3e). |
| Start block | 6a: "a wood block to hold the vehicle at the start line" | |
| Ramp (optional, not used) | 6f: "height of the ramp is 5.0 ± 0.5 cm and the length of the ramp's surface is 41.0 ± 0.5 cm" ... "exits the ramp must be 4.0 ± 0.5 cm behind the start line" ... "a drop-off from the ramp surface to the track surface of no more than 4.0 mm" | Only relevant if ever used: a 4 mm step is 5 to 7x the lumped model's 0.57 to 0.80 mm hem gap. |
| Multiple tracks | 6g: "Multiple tracks may be used" | Two runs may be on different surfaces. |

Derived: the rules give no surface-roughness or step limit, but they explicitly expect "small
imperfections". A grout joint (typically 1.5 to 6 mm wide, 0.5 to 2 mm deep, unverified) or tile
lippage (often 0.5 to 1.5 mm, unverified) is the same order as the modelled 0.6 to 0.8 mm hem gap.

## 3. Workshop W: skirt steps and tuning table

Source: `reference/Hover Racer Workshop.html`, step 2 "Make the skirt" (written for a 36 x 34 cm
foam-board deck and an RS-550 propeller; the as-built deck is 33 x 32 cm with a blower).

**2a Cut the plastic.** "Cut the thick plastic into a rectangle 46 cm × 44 cm, which is 10 cm bigger
than the deck each way. The extra plastic lets the skirt puff into a pillow about 3 to 4 cm deep.
Too tight and it can't inflate; too baggy and it wobbles and bulges out of the rule box."
Material: "Thick trash bags (3 mil)" / "contractor bags".

**2b Tape it on.** "Tape the sheet around the bottom 1 cm in from the edge, leaving it baggy like a
loose pillowcase." Reason: "the puffed skirt bulges out past the deck. Taping inboard keeps it inside
40 cm." Clear packing tape first, middles toward corners, smooth every wrinkle ("a wrinkle under the
tape is a tiny tunnel that leaks air"), one flat pleat per corner, then "a second lap of duct tape on
top". (As built differs: the sheet wraps up the 10 mm lip wall instead of taping 1 cm inboard.)

**2c Wear pad and air holes.** "Cut a 14 cm circle from a milk jug or foam board and duct-tape it to
the outside center of the bag ... It takes the rubbing when you set it down, and it keeps the air
holes just off the floor so they never get squished shut." Holes: "cut six 2.5 cm holes (about the
size of a quarter) through the tape, in an even ring about 3 cm out from the pad's edge."
"Start with this size and only make them bigger if the float test says to."

Hole-area comparison (computed):

| Recipe | Holes | Total hole area | Ring radius |
|---|---|---|---|
| W (RS-550 prop) | 6 x dia 25 mm | 2,945 mm² | ~100 mm (pad radius 70 + 30) |
| As built (blower) | 2 x dia 24 mm, fore-aft | 905 mm² | 100 mm |
| As built opened per procedure | 2 x dia 28 mm | 1,232 mm² | 100 mm |

**2d First float test (tuning table, verbatim):**

| If it does this… | Try this |
|---|---|
| Leans or tips to one side | The holes or the weight aren't even. Re-space the holes, or move the battery holders until it sits flat. |
| Bounces and jiggles like a basketball | The holes are too small and the bag is over-puffed. Make each hole a little bigger. |
| Barely lifts, drags on the floor | The holes are too big or the craft is too heavy. Make a new skirt with smaller holes, or take weight off. |
| Plastic gets sucked up toward the fan | Install the guard under the deck hole (Step 3). |
| A hole tears into a rip | Patch it with tape, and next time cut every hole through a tape patch. |

Plus: "You can always make a hole bigger. You can never make it smaller." "It must still float well
fully loaded." Step 8a drift test: zero plate, full load, float mid-track; "If it slowly creeps one
way, something is out of balance: the batteries, the trays, or an uneven skirt." Floor check: turn
the craft round; if it drifts toward the same end of the room, the floor is tilted.
Inspection list: "fits in a 40 × 40 × 40 cm box, measured while it's floating, so the puffed-up skirt
counts too"; "It floats, and pops back up when pushed down."

## 4. What other teams and coaches do (web)

Limited: scioly.org pages could not be opened (bot wall), so all scioly.org items are search snippets.

| Source | What it says | Notes |
|---|---|---|
| https://scioly.org/wiki/Hovercraft (snippet) | Skirt is "the hardest part to perfect" and the largest factor in performance; "teams that built on plywood track surfaces at some state events struggled with friction". | Surface matters; plywood tracks occur. |
| same (snippet) | Bag skirt: "a fully enclosed air cushion that may have small holes" to reduce friction, but "generally one of the most high friction skirt designs". | Matches our pillow. |
| same (snippet) | "many Science Olympiad hovercrafts use a flat piece of wood or foam core at the bottom of a bag skirt to reduce friction." | Same idea as our 140 mm PLA wear pad; the wiki's version is a flat base, size not given. |
| same (snippet) | Wall skirt: "only a wall around the pocket of air", "more prone to air leakage if constructed improperly", "difficult to construct"; described as the most common design among top teams. | |
| same (snippet) | Construction limit "fit into a 40cm x 40cm x 40cm cube (including an inflated skirt)". | Older-season wording; 2027 3a says "when levitated". |
| https://scioly.org/forums/viewtopic.php?t=10867&start=160 (snippet, thread ~2017) | "We are having good results with a 'wall' skirt. Which is basically a bag skirt with one largish square hole in bottom of bag." Another poster: a "large rectangle centered on the bottom of the skirt so the air escapes evenly". | One big central exit instead of small holes: air goes straight into the cushion under the whole craft. Anecdotal, old. |
| same (snippet) | "i used a garbage bag and it didn't work because the garbage bag stretched." | Thin film creeps; 3 mil contractor film is the usual answer. |
| https://www.sciolygatech.org/VirtualWorkshop24Materials/pdfs/Hovercraft%20(Div.%20B_C)%20Workshop.pdf (Georgia Tech 2025-26 workshop, snippet; direct fetch returned only an HTML shell) | Suggests starting with a bag skirt; wall skirts "are sensitive to floor types" and it is harder "to tell if they are truly levitating or not". | Push-down test (3c) is easier to pass with a bag. |
| https://www.soinc.org/text-mentions-continuous-contact-inflated-skirt-allowed-does-not-state-inflated-skirt-mandated-or (official FAQ, snippet; page 403) | Q: text allows "continuous contact of the inflated skirt" but does not mandate an inflated skirt. Snippet in another search: "No, an inflated skirt is not required"; the skirt counts as "inflated" if the vehicle is levitating. | Older season (pre-2027 wording); 2027 3c now permits contact of any "vehicle components" with the track surface. |
| https://www.soinc.org/can-student-slightly-lift-vehicle-during-initial-inflation-skirting-so-long-vehicle-remains (official FAQ title only) | Q: may a student slightly lift the vehicle while the skirt inflates? Answer not visible. | Relevant to start procedure 4l; unresolved. |
| https://www.soinc.org/are-we-allowed-start-our-hovercraft-against-side-track-long-we-show-levitation-and-arent-using-wall (official FAQ, snippet) | Vehicle must be held in place solely by the ES block; free-spinning corner wheels against the wall(s) are "in concept" allowed. | Rail contact is tolerated; wheels may not carry weight (3d). |
| https://www.sciencebuddies.org/science-fair-projects/project_ideas/Aero_p036.shtml (snippet; person-carrying leaf-blower hovercraft, not SciOly) | "Position the holes within a few inches of the plastic disk. If they are too far from the center, they may be blocked by the ground"; "If the plastic between the holes is too narrow, it will tear"; reinforce with duct tape. | Supports holes close to the pad and tape-reinforced holes. |
| https://www.njscienceolympiad.org/events/b/clarifications/ (fetched) | Div B clarifications: "None Yet". | No 2027 hovercraft clarifications found there. |

Summary of common practice (from the sources above): 3 mil contractor/trash-bag film; a flat rigid
base (wood / foam core / milk-jug disc) at the bag's centre; air out either through a ring of small
tape-reinforced holes close to the base or through one large central opening ("wall" skirt, reported
as low-friction but floor-sensitive); start small and enlarge holes; reinforce holes with tape.
**No source found** for: centre tie (donut) use in SciOly crafts, numeric hover gaps, or hole sizes
by top teams.

## 5. Constraints that matter for skirt optimisation (checklist)

1. **Box while levitated (3a)**: bulge <= 35 mm per side across, <= 40 mm per side fore-aft (deck
   330 x 320), minus other overhangs; total height incl. dowel <= 400 mm.
2. **Must pass push-down test (3c)**: positive heave stiffness required.
3. **Contact is legal but costly (3c, 4h, 4i)**: TT 6 to 18 s (10 to 31 cm/s), stall 3 s = incomplete,
   start line within 3 s of launch from rest; thrust ~0.025 N, so any rub is fatal to timing.
4. **Unknown surface with "small imperfections" (6a, 6c, 6g)**: smooth non-carpet floor or
   countertop, possibly plywood or tile with joints, possibly a different track per run; no leveling
   requests (4f). Gap must clear ~1 mm features (unverified magnitudes).
5. **Rails 45.0 ± 0.5 cm apart, >= 30 mm high (6a)**: 22.5 to 27.5 mm per side for a 40 cm craft;
   skirt may touch inside rail faces, never their tops.
6. **Load varies 5 g to ~1 kg by team choice (4g, 5d)**: skirt must float at ~1.7 and 2.73 kg; full
   mass score needs all nickels.
7. **12.0 V by label, no lithium (3f-ii)**: blower power fixed; pack current is the limit.
8. **Lift by air only (3d); impeller shielded from a 3/8" dowel incl. underneath (3f-i)**.
9. **Start (4l, 4m)**: inflate against the ES block, hands off, then launch; skirt must settle level
   within the countdown.
10. **Nothing falls off (4j)**: wear pad and patches must stay on (x0.8 penalty otherwise).
11. **No skirt material or construction rule exists in 2027 Div B**; spare skirts can be impounded (2a)
    and repaired in the 8 min (4b), but there are no practice runs (4e).
