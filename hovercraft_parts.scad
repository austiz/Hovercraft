/* ============================================================================
   HOVER RACER — 3D PRINTABLE PARTS
   Science Olympiad Hovercraft B, 2027 rules
   Companion file to "reference/Hover Racer Workshop.html"

   Every printed part named in the workshop lives in this one file.  Pick a part
   with the PART variable below, press F5 to look at it, F6 to render, then
   File > Export > Export as STL.  (export_stl.ps1 next to this file does all of
   them in one go.)

   THE RACE BUILD (the latest design, 2026-12-05) lifts with the Delta
   BFB1212GH blower: bdeck_* quarters + blower_cradle_low, thrust from a
   Wathai fan in tfan_cradle_low (92 mm) or tfan120_cradle_low (120 mm: not
   decided yet, the deck takes both), one 12 V pack each.  Print
   bdeck_fit_test first.  The RS-550 + propeller (deck_* quarters +
   fan_duct + fan_cage) is the BACKUP lift fan, redrawn on 2026-12-05 so
   both craft can be built and raced against each other: its quarters now
   print top face down like the blower's, the duct is one screwed-on part,
   and the propeller's tip gap is 2.5 mm instead of 4.5.  Retired parts (the tall guarded cradles, the nozzle and
   its cards, the 120 adapter, the templates, the prop deck's fit test)
   still render, but export to archive\stl\.

   PART options
   ------------------------------------------------------------------------
     "assembly"     the whole craft, for checking fit.  Not printable.
                    Read the Console: it prints the rule checks.
     "mockup"       the same without the see-through skirt, for exporting
                    as one STL (stl\mockup_assembly.stl, the race build;
                    rs550\stl\mockup_assembly.stl, the RS-550 backup) to
                    look at in the slicer or any 3D viewer.  Do NOT print it.
     "fan_tube"     FOAM-BOARD DECK ONLY: the shroud that glues over the
                    12 cm hole.  The printed deck has it built in.
     "fan_duct"     BACKUP (prop deck) only: the propeller's shroud, one
                    piece: a 132 mm bore, 50 mm tall, 1.6 mm wall, with a
                    foot ring that sits flat on the skin round the deck's
                    guard and four ears on the diagonals for 4x M4 x 10 into
                    the deck's columns, and six lugs at the top with nut
                    pockets for the cage.  One piece means the bore is
                    round and seamless, so the propeller can run 2.5 mm
                    off the wall (TIP_CLR).  MEASURE YOUR PROPELLER across
                    the tips first: if it is over 128 mm, raise TIP_CLR and
                    re-export deck_*, fan_duct and fan_cage together.
                    Prints foot down, no supports.  Run clear tape round
                    the foot once it is screwed down (the joint is dry).
     "fan_cage"     BACKUP (prop deck) only: the top guard; the RS-550
                    bolts straight to its hub.  The backup build's STLs
                    (fan_cage, fan_cage_hs390, fan_duct, deck_*) and
                    pictures are in rs550\.
                    The ring on top is the duct's rounded inlet (bellmouth)
     "fan_cage_hs390"  the same cage with a hub for the HS390 motor instead
     "fan_guard"    FOAM-BOARD DECK ONLY: the guard that glues UNDER the
                    hole.  The printed deck has it built in.
     "nozzle"       ARCHIVED (archive\stl\, with its cards and the v1 set
                    in archive\stl\v1\).
                    The box over the 3 x 10 cm slot with the card guide
                    (NOZZLE_V = 2) or the press-fit socket (NOZZLE_V = 1).
                    "nozzle_v1" / "nozzle_v2" pick one explicitly.
                    SUPERSEDED by the thrust fan (tfan_*, below): the
                    bag-pressure jet did not push hard enough.  THRUST
                    picks which one "assembly" shows, and also whether the
                    deck quarters have the slot: only THRUST = "nozzle"
                    cuts it, so going back to the nozzle means re-exporting
                    and reprinting the back quarters.
     "plate"        ARCHIVED with the nozzle, as are the next three.
                    One speed card (or plate for v1)  (set PLATE_TIME)
     "plates"       a batch of them (set PLATE_BATCH)
     "plate_zero"   the no-hole card for the drift test
     "plate_test"   the three calibration cards: 15, 22 and 30 mm
     "nickel_tray"  two roll slots.  Print TWO of these.
     "tray_bar"     snap-on bridge over a tray's rolls.  Print TWO.
     "coin_bin"     2 x 20 loose nickels (the fifth roll, unwrapped)
     "bin_lid"      snap-on windowed lid for the coin bin
     "stick_stand"  socket for the 1/4" timing dowel
     "templates"    ARCHIVED: marking templates for the foam-board deck's
                    fan hole and nozzle slot
     "wear_pad"     the 14 cm foot that is duct-taped to the outside of the
                    bag under the fan (the workshop uses a milk jug).
                    BACKUP (RS-550) skirt only: the blower's tied centre
                    uses skirt_pad instead
     "skirt_pad"    the TIED skirt centre for the blower deck (the skirt as
                    a ring bag), instead of cords, buttons and rib anchors.
                    Each bdeck quarter has a pillar under it (SKP_DECK) that
                    ends 25 mm below the ribs (SKP_DROP); this pad goes on
                    the outside of the sheet: wear_pad's disc with a boss
                    under each of the four M4 x 10 that screw through it
                    and the sheet into the pillars.  Its holes mark where
                    the screws go.  Option, untested and off by default:
                    SKPAD_GLIDE = true gives each boss a 1 mm pocket for a
                    20 mm (3/4") self-adhesive PTFE furniture glide
     "skirt_posts"  only for a bdeck quarter printed WITHOUT its pillar
                    (before 2026-12-05): four press-on posts on one plate.
                    One presses onto the rib crossing where the pillar
                    would be and ends at the same height
     "skirt_gauge"  drops over the pad's centre peg and each boss in turn:
                    trace the six air holes through its ring (SK_HOLE_D,
                    SK_HOLE_R)
     "deck_fl" "deck_fr" "deck_bl" "deck_br"
                    BACKUP printed deck for the RS-550 + propeller, in four
                    quarters (front-left, front-right, back-left,
                    back-right) that replace the foam board — with the
                    bottom guard BUILT IN, flush with the top face, and
                    four M4 columns round it for fan_duct.  They print TOP
                    FACE DOWN like the blower's (DUCT_SPLIT, 2026-12-05):
                    ~11 mm tall, the skin solid on the bed, nothing
                    bridged, no duct seams to glue.  (DUCT_SPLIT = false
                    with TIP_CLR = 4.5 is the old deck with the 136 mm
                    duct built in, 61 mm tall, top face up.)  "deck" shows
                    all four put
                    together.  The top skin is FLAT (2026-11-07): no
                    pockets (DECK_SOCKETS is off).  It is its own MAP
                    (DECK_MARKS, 2026-12-05): engraved one layer deep are
                    an outline where each part goes with its name in or
                    beside it (lift fan, thrust fan, LIFT PACK, THRUST
                    PACK, the two switches, nickel trays, coin bin, stick
                    stand), each quarter's name (FL FR BL BR), FRONT and
                    an arrow, and a trim scale beside the front pack.
                    Nothing is marked in the outer ~18.5 mm, where the
                    skirt tape laps on; the tape's inner edge has no
                    line (TAPE_MARK is off: taken off 2026-12-05).
                    An outline runs just outside its part, so it still
                    shows with the part on.  The thrust fan's outline is
                    the TFAN cradle's (92 unless you change it).
                    The cradles and fan_duct sit flat on the skin and
                    screw down into columns under it; the fan_cage
                    bolts onto the duct.  The trays, bin and stand sit loose
                    on their outlines: the marks show where, they do not
                    hold anything (whatever does gets added ON TOP).
     "deck_fit_test" ARCHIVED (the backup prop deck's; the race deck's is
                    bdeck_fit_test).
                    One of fan_duct's screw columns with its piece of the
                    bore wall and guard, an outer key pair, the back edge
                    key pair (with the lip) and one thrust-fan screw
                    column, all top face down.  The keys and columns are
                    the blower deck's, so bdeck_fit_test already settles
                    DT_CLR for both decks.  (With DECK_SOCKETS on it adds
                    the tray and stand pockets; with DUCT_SPLIT off, the
                    old duct seam, top face up.)
     "bdeck_fl" "bdeck_fr" "bdeck_bl" "bdeck_br"
                    THE RACE DECK: the same printed deck for the BLOWER
                    instead of the propeller: a Delta BFB1212GH (120 x 120
                    x 32, 12 V, 3.30 A rated, 2.2-3.4 A against the skirt)
                    standing on its outlet edge in the middle of the
                    deck, so its 60 x 26.7 outlet blows straight down
                    through a guarded 61 x 29 port in the deck: no duct, no elbow,
                    the quarters are ~11 mm tall.  Only the fan differs;
                    the rest of the skin is the same.  "bdeck" shows all
                    four.  Setting FAN_TYPE to blower puts the blower in
                    "assembly" and "deck" too.
     "bdeck_fit_test"  PRINT THIS FIRST (~25 g, under an hour): the race
                    deck's blower port with its four cradle pilots, the
                    thrust-fan screw columns for both fans (92 and 120)
                    an outer key pair and
                    the back edge key pair (with the lip), all top face
                    down like the quarters.  The port coupon carries the
                    cradle's engraved outline and "BLOWER", the column
                    coupon a corner of the thrust fan's outline: check
                    they print clean and readable (DECK_MARKS).  Screw the real
                    blower_cradle_low onto the port coupon with 4x M4 x 10
                    and slide the blower in; drive an M4 x 10 into each
                    column; press the key pairs together and adjust
                    DT_CLR (per side) until they go in straight down by
                    hand and do not rock.  Then print the quarters.
     "blower_cradle_low"  THE RACE CRADLE (low profile): the open-topped
                    box the blower stands in, only the bottom third of it
                    (BLW_LOW_H): a base that sits flat on the deck over
                    the port and screws down with 4x M4 x 10 (the port
                    through it), cheeks and end walls 40 mm high, the front
                    cheek scalloped round the inlet.  The blower slides
                    straight down into it, 0.3 mm clear all round, and
                    sits on foam strips: no screws through it.  Prints
                    base down, no supports.  The inlet's finger guard is
                    its own part, blower_guard (a stock 120 mm wire
                    grille does NOT fit: the blower's lower hole and the
                    grille's rim sit inside the cheek).
     "blower_guard" THE BLOWER'S FINGER GUARD (3/8" dowel rule): a plate
                    of 6.5 mm slots over the inlet.  Its round lower end
                    drops into the cradle's scallop, a strap goes over
                    the blower's top edge and a barb hangs down its
                    back.  It goes on after the blower, straight down:
                    no screws.  Prints lying on its face, strap up, no
                    supports.  NEVER RUN THE BLOWER WITHOUT IT.
     "blower_cradle" ARCHIVED: the tall cradle, with the guard built in.
                    The open-topped box the blower stands in: a base
                    that sits flat on the deck over the port and screws
                    down with 4x M4 x 10 (the port through it),
                    a slotted guard window over the inlet, a plain back
                    cheek, windowed end walls.  The blower slides straight
                    down into it, 0.3 mm clear all round, and sits on foam
                    strips: no screws through it.  Prints base down, no
                    supports.  Same base, ears and screws as the low one.
     "tfan_cradle_low"  THE RACE THRUST CRADLE (low profile), 92 mm fan:
                    a Wathai 92 x 92 x 38 mm 12 V case fan (5800 rpm, 118
                    CFM) stands on its edge 15 mm forward of where the
                    nozzle stood (TF_FWD: clear of the skirt tape), inlet
                    to the front, blowing straight back.  Only the bottom
                    third of it (TF_LOW_H) slips in; both faces are wide
                    open.  The base sits flat on the skin and four M4 x 10
                    screw it down through its end flanges.  A swiss-cheese
                    card stands in the low guide on the inlet face and
                    covers the whole inlet.  The fan slides straight
                    down, 0.3 mm clear all round: no screws through it.
                    Prints base down, no supports.  Its finger guard is
                    tfan_guard.
     "tfan_guard"   THE THRUST FAN'S FINGER GUARD, both faces: two plates
                    joined by a strap, a U that drops over the fan's
                    top.  Each plate's round lower end sits in the
                    cradle's scallop.  The back plate has 6.5 mm slots;
                    the front one is a honeycomb, 6.5 mm across each
                    cell, that the card lies flat against with one of
                    its holes in front of each cell (before, air went
                    round the card).  On after the fan, before
                    the card, straight down: no screws.  Prints upside
                    down, strap on the bed, no supports.  NEVER RUN THE
                    FAN WITHOUT IT.
     "tfan120_guard"  the same for the 120 mm fan.
     "tfan_cradle"  ARCHIVED: the tall 92 cradle, guards built in.
                    THRUST FAN instead of the nozzle: a Wathai 92 x 92 x
                    38 mm 12 V case fan (5800 rpm, 118 CFM) stands on its
                    edge 15 mm forward of where the nozzle stood (TF_FWD:
                    clear of the skirt tape; 13.8 on the prop deck, where
                    the duct's foot stops it), inlet to the front,
                    blowing straight back.  The cradle's base sits flat
                    on the skin (the nozzle's slot is cut only for the
                    nozzle), and four M4 x 10 screw it down
                    through its end flanges: slotted guard windows on both
                    faces and the speed cards' guide channel on the inlet
                    face.  The fan slides straight down into it, 0.3 mm
                    clear all round: no screws through it.  Prints base
                    down, no supports.
     "tfan120_cradle_low" "tfan120_cradle"  the same two cradles (the
                    low one current, the tall one ARCHIVED) for the
                    BIG thrust fan, a Wathai 12038 (120 x 120 x 38 mm,
                    5300 rpm, 230 CFM).  Wider base (156 x 64) and its
                    own four screw positions (x +/- 70.15): the back deck
                    quarters have columns for BOTH fans (since
                    2026-12-05), so either cradle screws straight down.
                    Set TFAN = 120 to size tfan_card and "assembly" for
                    it, with its own layout (the rear pack turned
                    beside the wider base, the nickel trays 34.5 mm
                    forward to carry its weight, the switches 15 mm
                    forward: TRAY_Y, PACK_POS, PACK_TURN, SW_POS; the
                    deck's engraved outlines follow TFAN: a deck
                    engraved for the 92 still takes the 120, with the
                    trays, rear pack and switches off their outlines).
                    92 or 120 is not decided yet: the deck takes both.
     "tfan120_adapter"  ARCHIVED: only for back quarters printed BEFORE 2026-12-05
                    (92 columns only): a 7.2 mm plate that puts either 120
                    cradle on them, no reprint: 4x M4 x 10
                    through its counterbores into the deck's existing
                    columns, then the cradle on top with 4x M4 x 10 into
                    the plate.  8 screws in all.
     "tfan_card"    one SWISS-CHEESE throttle card (number TF_CARD_N): it
                    stands in the guide against tfan_guard's front plate,
                    covers the whole inlet and has 90 round holes over
                    the fan's blades.  Every card has the same holes in
                    the same places (one in front of each cell of the
                    guard's honeycomb); only their size changes.  The
                    cards are numbered 1 to 10: 1 has the smallest holes
                    and is the slowest, 10 the biggest and the fastest,
                    and each number up is the same step quicker (about
                    1.3 s in the model, ~18 s down to ~6 s).  The number
                    is big on the front face and small on top of the
                    head.
     "tfan_cards"   cards 1 to 4 on one plate
     "tfan_cards_b" cards 5 to 8
     "tfan_cards_c" cards 9 and 10
     "tfan_zero"    the card with no holes: shuts the inlet (drift test)
                    A rubber band holds the set in the impound box.

   Hardware to buy (none of it comes with the fans)
   ------------------------------------------------------------------------
     Lift fan: a Delta BFB1212GH blower (or BFB1212GH-6A21R), 4x M4 x 10
                               (the cradle's base into the deck), and
                               ~35 cm of 3 mm thick closed-cell foam tape
                               (window/door seal), 3 mm wide, under the
                               blower.  No screws through the blower.
                               ~40 cm of clear tape round the cradle
                               base foot (build step 4).
     Finger guards: printed (blower_guard, tfan_guard): nothing to buy.
                               A stock wire grille does not fit inside
                               the low cradles' cheeks.
     1x M3 x 8                 dowel set screw in the stick stand
     Printed deck: NO screws — the quarters lock with dovetails.  Thin
                               CA glue and clear packing tape for the
                               joints.
     Tape for the skirt: the sheet wraps up the deck's
                               10 mm lip wall and over its ridge, and tape
                               round the wall holds and seals it (DECK_LIP,
                               ENGINEERING_CHECK 9.1b).  60 mm (2.4") Tuck
                               Tape slit in half lengthwise: 30 mm runs
                               11.5 mm up the lip and laps 18.5 mm onto the
                               top face (no line is engraved there: keep
                               the lap even).  Full width would run under the
                               thrust fan's base.  Cut the skirt
                               plastic 48 x 47 cm.  (The alternative is the
                               shock-cord cap: 5 ft of 1/8" or 3/16" shock
                               cord + a cord lock in a 2 cm hem, which snaps
                               over the same lip.)
     4x M4 x 10                the tied skirt centre: through skirt_pad and
                               the sheet into the quarters' four pillars
                               (the same screw as the cradles')
     (spare) M4 x 16           for a pillar whose thread has worn after a
                               few skirt changes: the pilot is 20 mm deep
                               (SKP_PILOT), so the longer screw bites into
                               fresh plastic
     (option, untested) 4x PTFE furniture glide, 20 mm or 3/4" round,
                               self-adhesive, only with SKPAD_GLIDE = true
                               (then use pan or button heads: a socket head
                               stands 0.6 mm proud of the pocket floor).
                               25 mm (1") is too big (asserted)
     Thrust fan instead of the nozzle: the fan (Wathai 92 x 92 x 38 mm
                               12 V 4-wire) and 4x M4 x 10 (the cradle's
                               base into the deck).  No screws through
                               the fan.  The nozzle's own cards are not
                               needed.
     Batteries:  2x 12 V 2000 mAh NiMH packs, 10 x AA, bare leads (Tenergy
                               11606, approx. 255 g each, the one bought;
                               or the YUTSUJO 2-pack, Amazon B0D5MFVSRN,
                               labelled ELXJAR, 282 g each),
                               one per motor through its own switch, NEVER
                               in series (rule 3f-ii: 12.0 V max between
                               any two points, by label; lithium packs are
                               banned).  So a switch and a connector pair
                               each, and a 12 V NiMH charger with the same
                               connector on its lead.  The packs are rated
                               2 A continuous: fine for the 1.2 A thrust
                               fan and the blower's 2.2-3.4 A.  The backup
                               RS-550's 5-6 A works them hard (ENGINEERING_
                               CHECK 8.5).  A third pack is the spare.
                               No printed holder: duct or gaffer tape
                               (see PACK_POS).
     2x 20 mm round rocker switch   Joinfworld, ON-OFF, 12 V DC, pre-wired:
                               a red and a black 15 cm lead already on
                               its two tabs, so no spade crimps.  BOTH
                               leads are in the + line (pack red ->
                               switch -> motor red); the switch's black
                               lead is not a ground.
     2x 2-pin sealed connector pair   Nilight 50020R, 16 AWG, 10 cm
                               pigtails.  One pair at each pack, so a pack
                               unplugs for impound and charging.  Every
                               pack gets the same half, the one whose
                               metal contacts are recessed (a loose live
                               pack must not be able to short), and the
                               charger's lead gets the other half (its
                               Tamiya plug fits nothing here).  Join the
                               wires with solder and heat-shrink or a
                               lever connector: red to red, black to
                               black, except at the switch.
     Switches: no printed holder.  Each rocker lies on its side, taped
                               flat to the deck where its wires route
                               best (SW_POS is only the planning spot for
                               the BAL line; the mockup shows one way to
                               run the wires), rocker free to press and
                               in reach (rule 3f-iii).  Tape the wire
                               runs down too, clear of the fans' inlets.
     BACKUP lift fan (RS-550 + propeller on the deck_* quarters), only if
     you build it:
     4x M4 x 10                fan_duct's ears into the deck (the same
                               screw as the cradles')
     2x M3 x 6 socket head     motor to cage hub.  6 mm, NO LONGER.
     6x M3 x 10 + 6x M3 nut    cage to duct lugs (nuts drop into the lugs)
     ~45 cm of clear tape      round the duct's foot, half on the foot and
                               half on the deck
     HS390 instead: 2x M2.5 x 5 socket head (M2.6 x 5 if its holes are
                               M2.6, as on the Mabuchi 385), and a
                               2.3 mm collet prop adapter
     The MECCANIXITY 5030 props have a 6 mm bore and the adapter is 5 mm:
     use the 5 mm ring from the prop's bag, and glue it if it is loose.

   Print settings  (per-part table in PRINT_SETTINGS.md next to this file)
   ------------------------------------------------------------------------
     Material     PLA (SUNLU PLA+ 2.0).  Parts on the race craft are
                  about 409 g sliced (the bdeck quarters are the heavy
                  ones, 54-58 g each, then the two low cradles, 44 and
                  41 g; +14 g with the 120's cradle); PRINT_SETTINGS.md
                  has the whole race set (the backup prop deck's
                  quarters are 51-54 g each, fan_duct 55, fan_cage 58:
                  323 g in all).
     Layers       0.28 mm with a 0.20 first layer (FIRST_LAYER_H,
                  LAYER_H), 0.4 mm nozzle.  Layer tops fall at 0.2 + 0.28n.
                  Anything holding air has at least 3 layers (0.84): the
                  deck skin and band (solid on the bed: both decks
                  print top face down), the cradle bases.
     Walls        3, except fan_cage (4) and the templates and wear
                  pad (2)
     Infill       15%; fan_cage 40% (it carries the motor)
     Bridges      none in either deck's skin.  Only the legacy prop deck
                  (DUCT_SPLIT = false) bridges it, with the bridge
                  direction forced to 90, thick bridges and thin-wall
                  detection ($deckLegacy in slice_all.ps1).
     Supports     none for the v2 set.  Only nozzle v1 needs supports
                  (everywhere, or painted on the socket bore and box roof).
     Orientation  every part is already drawn the way it prints.  Do not
                  rotate anything except to fit the bed.

   Build order (the race build, blower deck: bdeck_* + blower_cradle_low)
   ------------------------------------------------------------------------
     0. Print bdeck_fit_test and blower_cradle_low first, and try them
        together (see "bdeck_fit_test" above).  Change DT_CLR if the keys
        need it, re-export, then print the four quarters.
     1. Hold each quarter up to a light.  The skin prints solid on the bed
        (top face down), so expect no pinholes; tape any you find.
     2. Right side up on a flat table: lower front-right onto front-left
        (the dovetails only go in straight down), the same for the back
        pair, then lower the front half onto the back half.  No screws.
     3. Wick thin CA into every dovetail outline and seam line from the
        top face, and along the seam ribs underneath.  Clear tape over the
        joints underneath.
     4. Set the cradle flat on the middle of the deck, its port over the
        deck's port and its ear holes over the pilots (the scalloped
        cheek faces the FRONT), and drive 4x M4 x 10 through its ears into the
        deck, snug, not tight (they self-tap PLA).  Then run clear tape
        all round the base's foot, half on the base and half on the deck:
        the base sits dry on the smooth skin, and that joint is the one
        place the duct air could get out sideways.
     5. Stick 3 mm foam tape (3 mm wide) on the base's top face, four
        strips: one along the foot of each cheek, end to end, beside the
        port; one across the end the port runs to, trimmed to 2 mm wide;
        one across, hard against the port's other end.  Press the corners
        together.  They make a closed ring round the port, clear of the
        opening, and carry the blower's whole bottom edge so it sits level.
     6. Slide the blower straight down into the cradle, outlet mouth down
        over the port, round inlet to the FRONT (the scallop): its outlet
        is at the corner without a mounting hole.  It is a slide fit, 0.3 mm
        all round, and its weight holds it on the foam.  No screws.  If it
        binds, measure the blower: the box is 120.6 x 32.6 inside.  The
        top two-thirds stand clear of the walls: wires out the top, with
        slack so they do not lift it.
     6b. Lower blower_guard over the blower: the slotted plate against
        the inlet, its round end into the cradle's scallop, the strap
        over the top edge, the barb down the back.  It lies there by its
        weight, as the blower does.  Push a 3/8" dowel at every slot: it
        must not go in.  The craft does not run without it.
     7. Blue wire (PWM) left open = full speed.  CHECK THIS ON THE BENCH:
        some 4-wire fans idle with PWM open (ENGINEERING_CHECK 8.7).
        Do NOT tie blue to the 12 V wire.
     Skirt: wrap the sheet up the lip wall and over its ridge, then run
     the 30 mm tape (half a 60 mm roll) round the wall from the ridge up
     and fold it over onto the top face: it laps about 18.5 mm on (no
     line is engraved there, so keep the lap even all round).  Tape the
     packs, bin and stand down after the skirt (the TAPE line in
     "assembly" says which of them sit on the lap).
     The sheet (skirt_cfd/SKIRT_SPEC.md, ENGINEERING_CHECK section 8.7):
     cut to the deck edge + 75 mm, no tape patches.  Cut it flat from
     skirt_cut_template.pdf (print at actual size, tile it): it marks
     the outline, the pad, its four screw points and the six air holes.
     Balance: everything is on the centreline or in a mirrored pair, and
     the two packs sit on a diagonal through the centre, so left-right
     balances whatever the parts weigh.  The "assembly" BAL line reads
     (0, 0) +/- 1 mm with the makers' weights (the G_ knobs).  If the
     loaded craft still floats nose- or tail-heavy, slide the FRONT pack
     along y: 10 mm moves the centre of mass 1 mm.  Load all 200 nickels
     (two rolls in each tray, 20 loose in each bin slot).  If it will
     not lift them, shed 20 at a time, 10 from EACH bin slot: that keeps
     left-right balanced but moves the centre of mass 4 mm back, more
     than the packs can take back (ENGINEERING_CHECK 5.5).
     (The untied P50 skirt, 19 x 32 mm holes and no pad, and the old two
     ~24 mm holes, page 1 of skirt_hole_template.pdf, are superseded.)
     Skirt, TIED CENTRE (the race skirt, chosen 2026-12-05; simulated,
     not bench-tested yet): the quarters' four pillars + skirt_pad +
     skirt_gauge and four more M4 x 10, no cords.  With the template
     the pad, screw points and holes are already marked; without it,
     fold the sheet to find the centre, lay skirt_pad there on
     the outside (flat face on the sheet, arrow to the front) and poke
     the four screw holes through the pad's.  Drop skirt_gauge over the
     centre peg and each boss or disc in turn and trace the six air
     holes; cut them.  Tape the pad's rim down.  Deck upside down: lay
     the sheet over it, the pad over the four pillars, arrow to the
     front, and drive an M4 x 10 through each boss and the sheet into
     its pillar (snug: it self-taps).  Then tape the sheet to the lip as
     above.  At rest the craft stands on the pad's four bosses (in
     flight the pad rides ~20 mm clear of the floor in the simulations;
     the skirt's corners touch first).  (Untested option: print the pad
     with SKPAD_GLIDE = true and press a PTFE furniture glide into each
     boss's pocket after screwing.)  (A
     quarter printed before the pillars: press one skirt_posts post onto
     the rib crossing there, 27.5 mm off the centre seam on the first
     rib row out, with a drop of CA, and screw into that.)

   Build order (BACKUP: prop deck, deck_* + fan_cage + RS-550)
   ------------------------------------------------------------------------
     0. MEASURE THE PROPELLER across its tips.  The duct is drawn for
        127 mm with 2.5 mm to spare all round; over 128, raise TIP_CLR
        and re-export deck_*, fan_duct and fan_cage before printing.
     1. Light-test each quarter's skin (it prints solid on the bed, so
        expect no pinholes; tape any you find).
     2. Join the quarters as in the blower build, and wick thin CA into
        every dovetail outline and seam line from the top face, and along
        the seam ribs underneath.  Clear tape over the joints underneath.
     3. Set fan_duct on the skin over the guard, its four ears over the
        pilots on the diagonals (it goes on any of four ways), and drive
        4x M4 x 10 through the ears, snug, not tight.  Run clear tape all
        round the foot, half on the foot and half on the deck: the foot
        sits dry on the skin.  The duct goes on BEFORE the cage: the
        cage's rim covers the ear screws.
     4. Bolt the motor to the fan_cage hub from UNDERNEATH with two M3 x 6
        screws.  The heads sit in counterbores, flush with the cage.
        Longer screws reach the windings inside the motor: 6 mm, no more.
     5. Push the adapter and propeller onto the shaft, under the cage.
     6. Drop an M3 nut into the pocket on top of each lug, lower the cage
        (with motor and prop) on, 6x M3 x 10 from above, through the six
        holes in the bellmouth ring (a 2.5 mm hex key, 15 mm+ shank).
        Spin the propeller by hand before the first power-up: it must
        not touch the wall anywhere.  If it does, loosen the six screws,
        shift the cage away from the rub (the holes give about 0.2 mm)
        and tighten again; if that is not enough the propeller is bigger
        than drawn: raise TIP_CLR and reprint (the quarters too, their
        columns follow the bore).
     The propeller hangs under the cage, so it can only go in from above
     with the cage off.  This order is not optional.
     (Foam-board deck instead: glue fan_tube over the hole and fan_guard
     under it, airtight all the way round both flanges, then 4-6.)
     Cut all six skirt holes for the propeller (skirt_hole_template.pdf,
     page 2, each through a patch of clear tape).

   Build order (thrust fan: tfan_cradle_low, or tfan120_cradle_low for
   the 120 mm fan)
   ------------------------------------------------------------------------
     1. Set the cradle flat on the back of the deck, its flange holes
        over the four pilots that fit it (there are two sets each side:
        the inner pair, x +/- 56, is the 92 mm fan's, the outer pair,
        x +/- 70, the 120's), inlet (the card guide's corners) to the
        FRONT, towards the lift fan, and drive 4x M4 x 10 through the
        base's end flanges into the deck's columns, snug, not tight (they
        self-tap PLA).  The skin there is solid: the slot is cut only for
        the nozzle.  Its back edge ends 5.8 mm short of the skirt tape's
        lap, so the skirt comes off without unscrewing it (4.6 mm on
        the backup prop deck, where the duct's foot holds it 1.2 mm
        further back).
     2. Slide the fan straight down into the cradle, AIRFLOW ARROW on its
        frame pointing BACK, wires out the top.  It is a slide fit, 0.3 mm
        all round, over its bottom third: no screws.  Its thrust pushes it
        forward onto the front cheek and its weight holds it down.
     2b. Lower tfan_guard over the fan: a slotted plate down each face,
        their round ends into the cradle's scallops, the strap on the
        fan's top (leads out past the strap's ends).  The craft does not
        run without it.
     3. Wire the fan to its OWN pack (the front-left one) through the
        left-hand switch, and the lift fan to the rear-right pack through
        the right-hand switch (rule 3f-iii: a switch per motor).  NEVER
        join the two packs in series: rule 3f-ii caps any two points at
        12.0 V by label.  Red +, black -, blue (PWM) left OPEN = full
        speed.  CHECK THIS ON THE BENCH first.  Do NOT tie blue to the
        12 V wire.  Yellow (tach) unused, tape it.
     4. Stand a card in the guide's corners, on the base, its big number
        facing the FRONT (the head hangs over the front).  "tfan_zero"
        shuts the inlet for the drift test; cards 1 to 10 let air in
        through 90 round holes, and a bigger number means bigger holes
        and a faster run, the same step for every number.  The fastest
        run of all is with NO card: the guard stays on.  There is no
        magic number for a fan: time the cards on the track and write the
        chart on a laminated card that goes to impound with the craft
        (rule 2a; ENGINEERING_CHECK section 8.8).  If the steps between
        your times are not even, give the times to the model:
            node tools/tfan_model.js --m 2.51 --fit 1:18.4,4:14.9,7:10.6,10:6.9
        It prints a new TF_CARD_SET line that spaces the ten cards evenly
        on YOUR craft: paste it in below, re-export and reprint.

   WHY THE MOTOR BOLTS STRAIGHT TO THE CAGE: an RS-550 shaft only sticks out
   7.5 to 12.5 mm.  Any plate between motor and cage lifts the propeller
   into the cage.  Measure PROP_DROP on your own motor before printing.

   SAFETY: cage and guard openings are GRID_OPEN mm wide.  The rules say a
   9.5 mm (3/8") dowel must not reach the blades, and the workshop says
   test with a pencil (~7 mm).  Do not raise GRID_OPEN above 7.

   RULE 3a: the craft must fit a 40 x 40 x 40 cm box WHILE FLOATING, skirt
   and all.  The workshop's 36 x 34 cm deck is too big once the skirt puffs
   out.  DECK_X / DECK_Y below are what to cut instead; cut the skirt
   plastic 10 cm bigger than the deck each way, as the workshop says.
   The fan hole is 13 cm, not 12 (see DECK_HOLE_D).  Print "templates" and
   trace them rather than measuring: they follow these numbers.

   The maths behind all of this is in ENGINEERING_CHECK.md next to this file.
============================================================================ */


// ---------------------------------------------------------------- what to show
PART = "assembly";
FAN_TYPE = "blower";  // "blower" (the race build, the default since
                      // 2026-12-05) or "prop" (the RS-550 backup): the fan
                      // "assembly", "mockup" and the other shared parts show.
                      // The bdeck_* parts, bdeck_fit_test and the blower
                      // cradles are always the blower, the prop deck's
                      // parts (deck_*, deck, deck_fit_test, the cages)
                      // always the prop, whatever this says
PROP_PARTS = ["deck_fl", "deck_fr", "deck_bl", "deck_br", "deck", "deck_fit_test", "fan_duct",
              "fan_cage", "fan_cage_hs390"];
BLOWER = PART == "bdeck_fl" || PART == "bdeck_fr" || PART == "bdeck_bl"
      || PART == "bdeck_br" || PART == "bdeck"    || PART == "bdeck_fit_test"
      || PART == "blower_cradle" || PART == "blower_cradle_low"
      || (FAN_TYPE == "blower" && len([for (p = PROP_PARTS) if (p == PART) p]) == 0);
CRADLE_LOW = true;    // the race build's cradles are the LOW-PROFILE ones
                      // (blower_cradle_low, tfan_cradle_low or
                      // tfan120_cradle_low; the default since 2026-12-05):
                      // "assembly", "mockup" and the G_ masses use them.
                      // false: the tall guarded cradles (archived)
TFAN = 92;            // the thrust fan's frame: 92 (Wathai 92 x 38, what the
                      // deck is printed for) or 120 (Wathai 12038, 120 x 38,
                      // 5300 rpm, 230 CFM).  It sizes the tfan_* parts,
                      // "assembly" and tfan_card.  Not the deck: since
                      // 2026-12-05 it has both fans' screw columns.
                      // The tfan120_* parts are always the 120
TF_BIG = TFAN == 120 || PART == "tfan120_cradle" || PART == "tfan120_cradle_low"
      || PART == "tfan120_adapter" || PART == "tfan120_guard";

PLATE_TIME  = 12;                       // for PART = "plate"
PLATE_BATCH = [6, 7, 8, 9, 10, 11];     // for PART = "plates"
MAGIC       = 242;                      // YOUR craft's magic number, step 8c
                                        // hole size (mm) = MAGIC / target time


// ---------------------------------------------------------------- quality
$fa  = 2;
$fs  = 0.5;
EPS  = 0.02;
// the slicer's layer grid (slice_all.ps1 sets the same two numbers for every
// part): a 0.20 first layer, then 0.28 layers, so layer tops fall at
// FIRST_LAYER_H + n * LAYER_H.  Anything that has to hold air over a
// bridge needs 3 layers (3 * LAYER_H = 0.84): the bridge itself is
// porous, the two layers over it close it.
FIRST_LAYER_H = 0.2;
LAYER_H       = 0.28;

// ---------------------------------------------------------------- hardware
M3_CLEAR = 3.4;     // M3 passes through (vertical printed hole)
M3_SNUG  = 3.3;     // M3 located by the hole
M3_TAP   = 2.6;     // M3 self-taps into PLA (vertical hole)
M3_TAP_H = 2.9;     // M3 self-tap, HORIZONTAL printed hole: prints 0.3-0.4
                    // small, lands at ~2.6 effective = normal tap fit
M3_HEAD_D= 6.5;     // counterbore for an M3 socket head (5.5 mm)
M3_HEAD_H= 3;
M4_CLEAR = 4.5;     // M4 passes through (vertical printed hole)
M4_TAP   = 3.4;     // M4 self-taps into PLA (vertical hole), as M3_TAP

// ---------------------------------------------------------------- the deck
// Foam board, 12 cm fan hole, 3 x 10 cm nozzle slot.
// +Y is the FRONT (the end that crosses the timing beams first).
DECK_X      = 330;    // 33 x 32 cm, NOT the workshop's 36 x 34: see RULE 3a
DECK_Y      = 320;
DECK_T      = 5;
SKIRT_OVER  = 30;     // how far the inflated skirt sticks out past the deck,
                      // each side.  Measure yours while it floats.
DECK_HOLE_D = 130;    // 13 cm, not the workshop's 12: the 127 mm propeller
                      // overhangs a 12 cm hole by 3.5 mm all round and its
                      // tips, which do most of the work, blow onto foam
SLOT_X      = 100;    // slot, left to right
SLOT_Y      = 30;     // slot, front to back
SLOT_BACK   = 42;     // slot centre, this far forward of the back edge
// The slot is cut only for the nozzle (THRUST = "nozzle").  The thrust fan's
// cradle sat over it with nothing but its weight holding it down, and the
// bag pushed up through it (~1 N of the cradle's ~3): so with the fan the
// pocket floor runs solid and the cradle's base screws into deck columns
// (tf_deck_bolts(): both fans' sets, TF_FWD forward of the slot's centre).
function deck_slot() = THRUST == "nozzle";

// ---------------------------------------------------------------- printed deck
// Optional replacement for the foam board: four quarters, each fits the P1S
// bed.  A thin skin (the deck's top face, printed on the bed) with a
// triangle grid of ribs underneath, like an aircraft panel.  See PART 11.
DECK_PRINTED = true;  // assembly preview: show the printed deck, not foam
DECK_SKIN   = 0.84;   // 3 layers.  Both decks print top face DOWN
                      // (DECK_TOP_DOWN): the skin is the first three layers,
                      // solid on the bed (0.2 + 2 x 0.28 = 0.76 printed).
                      // Only the legacy prop deck with the duct built in
                      // (DUCT_SPLIT = false) prints top face UP: there the
                      // skin is BRIDGED over the rib cells the way the
                      // pocket floors always were, a bridge plus two layers
                      // to close it (the SOCK_FLOOR rule).  Light-test that one.
DECK_TOP_DOWN = true; // the deck's quarters print top face DOWN, the
                      // skin on the bed: no bridges, so the skin is airtight
                      // by construction and the top face comes out bed-flat.
                      // The ribs, lip, port wall, columns and keys all rise
                      // from it; the guard (the blower port's plates, the
                      // prop bore's ring grid) moves to the top face so it
                      // starts on the bed too; the half-ribs, side-band
                      // ties and rib feet (scaffolding for a bridged skin and
                      // a rib-first bed) are left off.  false = top face up
DUCT_SPLIT  = true;   // the PROP deck's duct is its own part ("fan_duct"),
                      // screwed onto the skin with 4x M4 x 10 like the
                      // cradles (2026-12-05).  Until then it was built into
                      // the quarters, 50 mm above the top face, which is why
                      // they could not print top face down: bridged skin,
                      // four glued duct seams, 61 mm tall, ~80 g each.  Now
                      // the prop quarters are the blower's but for a round
                      // guarded bore and four columns, and the duct is one
                      // closed hoop.  false = the legacy built-in duct
                      // (top face up; set TIP_CLR = 4.5 to match old prints)
function deck_top_down() = DECK_TOP_DOWN && (BLOWER || DUCT_SPLIT);
DECK_RIB_H  = 10;     // grid ribs, below the skin, all the way to the lip
                      // bottom.  Top face down they rise from the skin; top
                      // face up (the legacy prop deck) they print from the
                      // bed up and carry the bridged skin
DECK_RIB_W  = 0.9;    // two lines (the classic wall generator prints it as
                      // two 0.42 outer lines and a thin gap fill)
DECK_RIB_FOOT = 0.4;  // extra width per side on the ribs' first two layers
                      // (prints 0.48 wider), a foot that keeps a 10 mm tall
                      // 0.9 mm wall on the bed
DECK_RIB_FOOT_H = FIRST_LAYER_H + LAYER_H; // those two layers
DECK_CELL   = 55;     // triangle side of the grid
DECK_HALF_RIB_W = 0.45; // half-ribs: one line (slice_all turns on detect_thin_wall
                      // for the decks; without it this prints as a collapsed,
                      // over-extruded double wall), along X through the middle of
                      // every cell (bed to skin, with feet).  The skin's
                      // longest bridge in a cell drops from ~46 to ~24 mm.
                      // Top-up prints only (not with DECK_TOP_DOWN)
DECK_BAND   = 40;     // band round the edge, outside the grid (the edge
                      // dovetail keys sit in it).  The skirt cap only needs the lip
DECK_BAND_RING = DECK_BAND / 2; // a DECK_RIB_W rib ring this far in from the
                      // edge, so the band's skin bridges ~19 mm, not ~39.
                      // 0 = none
DECK_BAND_TIES = true;// DECK_RIB_W ties along X across the two side bands, in
                      // line with the grid's X ribs and half-ribs (every
                      // 23.8 mm).  slice_all forces the bridge direction to
                      // 90 (lines along Y): over the grid they then span one
                      // X rib to the next, and these ties do the same in the
                      // side bands, where the lines would otherwise run the
                      // band's whole length (the slicer's auto angle left
                      // 100-154 mm free spans there).  Top-up prints only
DECK_BAND_SKIN = 0.84;// the band: 3 layers like the skin
DECK_SEAM_W = 1.6;    // seam ribs, one each side of every joint, glued
DECK_SEAM_H = 10;     // back to back; to the bed plane like the grid ribs.
                      // The dovetail keys (DT_*, fan section) hold them.
// ------- deck marks and labels
// Engraved on the top face: an outline where each part goes and its name
// in it (or beside it), so the deck is its own map (asked for 2026-12-05;
// the skin was bare from 2026-11-07 until then).  Cut like the skirt tape
// marks: one layer deep (tape_mark_d()) with a layer added under them, so
// the skin stays 3 layers.  The parts still sit ON the skin and nothing but
// the cradles' screws locates them: the marks only show where.  Only the
// decks that are laid out get them (deck_marks()): not the legacy prop deck
// with the duct built in.  Nothing is marked under the skirt tape's lap.
DECK_MARKS  = true;   // false: no outlines or labels
DECK_MARK_W = 1.0;    // an outline's width: the tape mark's (on the top-down
                      // print it is a gap in the first layer).  It runs
                      // just OUTSIDE the part's footprint, so it still
                      // shows with the part on
DECK_MARK_PAD = 1.2;  // the added layer under a mark, this far either side
DECK_LABEL_FONT = "Liberation Sans:style=Bold";  // bundled with OpenSCAD.
                      // Bold capitals: strokes 0.2 of the letter height, and
                      // a word is at most 1.01 heights long per letter
                      // ("BLOWER"; both measured)
DECK_LABEL_STROKE = 0.2;   // stroke width / letter height, that font
DECK_LABEL_ASPECT = 1.05;  // a word's length per letter / letter height: an
                      // upper bound, for the checks in "assembly"
DECK_LABEL_H   = 6;   // the labels' letter height: 1.2 mm strokes
DECK_LABEL_S   = 5;   // the small ones (bin, switches, stand, tape, trim):
                      // 1.0 mm strokes, the thinnest that match the
                      // outlines (asserted against DECK_MARK_W)
DECK_LABEL_BIG = 8;   // the quarters' names and "FRONT"
DECK_LABEL_GAP = 2;   // a label beside an outline stands this far off it,
                      // and every label this far off a joint (asserted)
DECK_ID_POS    = [78, 34];    // each quarter's name (FL, FR, BL, BR) at
                      // (+/-x, +/-y): between the lift fan and the tray
DECK_FRONT_POS = [95, 95];    // "FRONT" and its arrow: the front right
                      // quarter's empty corner (the front pack is on the left)
DECK_ARROW     = [18, 5];     // the arrow: its length, its head's half-width
DECK_TRIM_N    = 2;   // the trim scale beside the front pack (the one that
DECK_TRIM_STEP = 5;   // is slid to trim front-back, BAL line): ticks each
DECK_TRIM_L    = 3;   // way from its drawn spot, their pitch (10 mm of
                      // pack moves the centre of mass ~1 mm), their length
DECK_MARK_SHOW = false;  // PREVIEW ONLY: paint the marks black on the deck,
                      // so a picture shows them (tools/render_mockup.ps1's
                      // deck_marks views).  Never export with it on
function deck_marks() = DECK_MARKS && (BLOWER || DUCT_SPLIT);

// ---------------------------------------------------------------- deck sockets
// Every printed part presses into a pocket in the deck's top face (the fan
// guard into one underneath), so nothing is marked out or held by glue
// alone, and the parts cannot be put on crooked.  Pockets are cut to the
// parts as drawn in this file.  Print "deck_fit_test" first: it is three
// small coupons to press the real parts into before printing the quarters.
// Printing rule behind all of this (the prop deck, which prints top face
// UP; the blower deck prints top face down, where a pocket would open onto
// the bed and its floor bridge it, a short span): the
// pockets are ordinary top-surface recesses — their floors print over the
// pads' bridged undersides and come out solid.  The pads' UNDERSIDES are
// the bridges now (2.3 mm below the skin, spans up to ~33 mm inside the
// rib cells), which the P1S does without help.
// FLAT SKIN since 2026-11-07: DECK_SOCKETS = false.  No pockets are cut into
// the top face; the parts sit on the flat skin and anything that locates
// them gets ADDED on top of it.  The pockets stay in the file (true brings
// them back).  What still goes through the skin either way: the blower's
// port and the cradles' M4 pilots, down their columns.  The marks and
// labels (DECK_MARKS) are one layer deep and hold nothing.
DECK_SOCKETS = false;
SOCK_D      = 1.5;    // pocket depth: half the thinnest flange (nozzle, 2.4)
SOCK_FIT    = 0.2;    // per side.  The pocket walls now start on bridged
                      // layers instead of the bed: no elephant's foot, so
                      // fits run LOOSE, not tight.  Expect ~0.1 after the
                      // fit test.  Tight: 0.1.  Drop-in: 0.35.
SOCK_RIM    = 2.4;    // solid rim round each pocket, flush with the deck top
SOCK_FLOOR  = 0.84;   // pad thickness below the pockets: 3 layers of 0.28,
                      // the first of them a bridge (underside), two more
                      // over it to close.  Same rule as the main skin.
SOCK_LIP    = 1.35;   // lip round the nozzle slot that the frame bridges to.
                      // It makes the slot 96.7 x 26.7; the cards absorb that.
SOCK_PEG_D  = 11.2;   // pegs through the trays' 12 mm floor holes (print ~11.7)
// how far a part's base sits below the deck top: in its pocket, or on the
// smooth skin
function sock_d() = DECK_SOCKETS ? SOCK_D : 0;

// skirt tape line: a groove on the underside, one layer deep, where the
// first strip of tape goes (the workshop says 1 cm in from the edge).  It
// breaks where a socket pad or a dovetail key is in the way.  LEGACY: only
// drawn when DECK_LIP is off — on the top-face-up print the band's
// underside is a bridge and a 0.28 mm relief there comes out as mush; the
// lip wall is where the skirt's tape goes now (or the shock-cord cap).
DECK_TAPE_IN = 10;
DECK_TAPE_W  = 1.0;
DECK_TAPE_D  = LAYER_H;

// ------- skirt tape marks
// The skirt's tape goes round the lip wall from the ridge up and laps over
// the deck's top edge onto the top face.  TAPE_MARK can engrave a dashed
// line where that lap's inner edge goes (added and taken off again on
// 2026-12-05: the user did not want it on the deck, so it is off).  Like
// the deck marks it is one layer deep, with a layer added under it so the
// skin keeps its thickness; solid "L"s at the four corners, short dashes
// along the sides, none across a seam.
// Nothing that is screwed down may sit on the lap (asserted in "assembly";
// the taped-on packs, bin and stand are only reported, TAPE line).
SKIRT_TAPE_W = 30;    // the tape: 60 mm (2.4") Tuck Tape slit in half
                      // lengthwise.  Full width laps ~48 mm onto the top
                      // face and runs under the thrust fan's base
TAPE_MARK    = false; // true: engrave the line.  Off since 2026-12-05: the
                      // user had the dashed line (and its label) taken off the
                      // deck.  The outlines and labels still stop at the
                      // tape's lap, and the clearances below still hold
TAPE_MARK_W  = 1.0;   // line width: wider than the first layer's
                      // elephant-foot trim, so it survives on the
                      // top-down print (it is a gap in the first layer)
TAPE_MARK_DASH  = 10; // dash length along the sides ...
TAPE_MARK_PITCH = 40; // ... one every this far, centred between seams
TAPE_MARK_PAD   = 1.2;// the added layer under the line, this far either side
TAPE_CLR     = 2;     // the screwed-down cradles' bases stay this far inside
                      // the tape line (both decks, asserted)
TAPE_PROP_SHORT = 3;  // only the legacy prop deck (DUCT_SPLIT = false)
                      // can't give that: its duct key stops the thrust
                      // cradle 7.5 mm forward, not 15 (TF_FWD), so behind
                      // the cradle the tape stops at most this far short
                      // of the marks (asserted)
// the tape's path from the bottom of the ridge to the top face: up the
// ridge's face, the 45 degree chamfer, then the wall and the band's edge
function tape_wall_run() = LIP_RIDGE_H + LIP_RIDGE * sqrt(2)
                         + (DECK_BAND_SKIN + LIP_H - LIP_RIDGE_H - LIP_RIDGE);
function tape_lap()   = SKIRT_TAPE_W - tape_wall_run();   // onto the top face
// engraving depth: the first layer on a top-down deck, where the top face
// is on the bed; the top layer on a top-up one (the legacy prop deck)
function tape_mark_d(down) = down ? FIRST_LAYER_H : LAYER_H;
// the tape line's y at x along the back (or front) edge, for the clearance
// checks: the bowed side (deck_edge_2d) less the lap
function tape_line_y(x) = DECK_Y / 2 - LIP_CROWN * pow(2 * x / DECK_X, 2) - tape_lap();
function tape_line_x(y) = DECK_X / 2 - LIP_CROWN * pow(2 * y / DECK_Y, 2) - tape_lap();
// a footprint's clearance to the tape line (centre c, size s; negative: it
// sits on the lap), the tightest of its four corners against all four sides
function tape_box_clr(c, s) = let(xs = [c[0] - s[0] / 2, c[0] + s[0] / 2],
                                  ys = [c[1] - s[1] / 2, c[1] + s[1] / 2])
    min(concat([for (y = ys) tape_line_x(y) - xs[1]], [for (y = ys) tape_line_x(y) + xs[0]],
               [for (x = xs) tape_line_y(x) - ys[1]], [for (x = xs) tape_line_y(x) + ys[0]]));

// ---------------------------------------------------------------- wear pad
// The workshop's 14 cm milk-jug circle, printed: flat, 2 layers, edge
// chamfered so the tape lies over it and nothing catches on the track.
// ~10 g against ~5 g of milk jug; durable and slippery.
WEAR_PAD_D  = 140;
WEAR_PAD_T  = 0.48;   // 2 layers: it only has to stay flat and slide
WEAR_PAD_CH = 0.2;    // edge chamfer: the first layer, one step in (at
                      // 0.28 layers it slices as a ~0.1 mm step: harmless)

// ------------------------------------------------------ skirt centre posts
// The tied centre (the skirt as a ring bag) without cords, buttons or rib
// anchors: four posts hold the sheet's centre SKP_DROP below the ribs, one
// at the rib crossing nearest the centre in each quarter, and an M4 x 10
// through skirt_pad and the sheet screws into each one's end.  The posts
// are pillars on the quarters themselves (SKP_DECK, 2026-12-05); the
// press-on skirt_posts (a star slot over the three ribs that cross there)
// are for a quarter printed without one.  The pad's bosses are the washers
// and the craft's feet at rest, its holes mark where the screws go, and
// skirt_gauge traces the air holes off it.
SK_HOLE_N   = 6;      // air holes round the pad, the first one on +x ...
SK_HOLE_D   = 28;     // ... this size: in the 3-D skirt runs (skirt_cfd/stress)
                      // Ø25 left the corners dragging 0.45-0.8 N at every
                      // weight and pack voltage, Ø28 0.1-0.3 N.  If it still
                      // drags, open them to Ø30, the largest that stays 10 mm
                      // off the pad's edge (a hole only gets bigger)
SK_HOLE_R   = 95;     // ... on this radius
SKP_DROP    = 25;     // the sheet's inner face below the ribs' bottom edge:
                      // the tie length the skirt study ran
SKP_DECK    = true;   // the posts are part of the blower deck: a pillar under
                      // each quarter, its end SKP_DROP below the ribs, and the
                      // pad's M4 x 10 screw straight into it.  Nothing to
                      // press on or glue, and every screw is reached from
                      // outside the taped skirt.  (false, or a quarter printed
                      // before 2026-12-05: no pillar; press a skirt_posts
                      // post onto the rib crossing there instead, its foot
                      // ends at the same height)
SKP_PIL_D   = 12;     // a pillar: stiff enough to be knocked about (~100 N
                      // sideways at its end at three walls)
SKP_PIL_FOOT_D = 16;  // ... its end, flared at 45 degrees to the pad's boss
                      // (SKPAD_BOSS_D): the sheet is clamped face to face
SKP_SLOT_D  = 6;      // how far the ribs go into a post's head
SKP_SLOT_W  = 1.1;    // slot for a DECK_RIB_W rib: 0.1 per side, a push fit
                      // (too loose: a drop of CA.  Too tight: file the ribs' edge)
SKP_SLOT_IN = 0.6;    // lead-in chamfer at the slot's mouth, per side
SKP_HEAD_D  = 16;     // the head: six fingers round the crossing
SKP_NECK    = 2;      // solid under the slot
SKP_SHAFT_D = 10;     // as the deck's screw columns (BLW_COL_D), same pilot
SKP_FOOT_D  = 24;     // the foot, on the sheet's inner face
SKP_FOOT_T  = 2;
SKP_SCREW_L = 10;     // M4 x 10, as the cradles' (CR_SCREW_L)
SKP_PILOT   = 20;     // the pilot's depth, twice what that screw uses: the
                      // pad comes off at every skirt change, and a thread
                      // cut in PLA wears each time.  When one strips, an
                      // M4 x 16 (or x 20) bites into fresh plastic further
                      // up; nothing is reprinted
SKP_GAP     = 6;      // between the four posts on the plate
SKPAD_BOSS_D = 16;    // the boss under each screw
SKPAD_FLOOR  = 1.2;   // ... its floor, under the screw's head
SKPAD_HEAD_D = 9;     // ... its counterbore: an M4 pan or socket head (7-8 mm)
SKPAD_HEAD_H = 3.4;   // ... deep enough to bury the head (3-4 mm).  With
                      // SKPAD_GLIDE use PAN or BUTTON heads: a socket head
                      // (4 mm) stands 0.6 proud and lifts the glide
SKPAD_IDX_H  = 3;     // the centre peg and index discs the gauge drops over:
                      // shorter than the bosses, so they never touch the floor
SKPAD_PEG_D  = 6;     // centre peg
SKPAD_MARK_H = 0.4;   // the raised FRONT arrow
SKPAD_GLIDE  = false; // OPTIONAL, UNTESTED (user's call 2026-12-05): true
                      // gives each boss a pocket for a self-adhesive PTFE
                      // furniture glide (bosses Ø23 x 5.6, pad ~17 g; the
                      // stls are the plain pad).  The bosses are the craft's
                      // feet at rest, on the start line and when it touches
                      // down, so they should slide: PTFE ~0.04-0.10 (glide
                      // makers' figure, not measured) against ~0.25-0.35 for
                      // bare PLA, and the glide keeps the steel screw heads
                      // off the floor.  In flight the pad never touches
                      // (SKPAD_FLY_CLR).  false: plain SKPAD_BOSS_D bosses
GLIDE_D      = 20;    // the glide: 20 mm round (a 3/4" = 19.05 one seats too).
                      // A 25 mm (1") one makes the boss run into the pad's
                      // rim tape (asserted)
GLIDE_T      = 5;     // its thickness: MEASURE yours (5 = the only maker's
                      // spec found).  Only the flight-gap check uses it
GLIDE_SEAT   = 1;     // it sits this deep in a pocket in the boss's end, so
                      // a sideways shove can't peel it
GLIDE_FIT    = 0.3;   // per side in the pocket
GLIDE_RIM    = 1.2;   // the pocket's wall: three lines
SKPAD_TAPE_BAND = 3;  // the pad's rim kept clear of the bosses for its tape
SKPAD_FLY_CLR = 20.2; // the flat pad's least gap to the floor in flight in
                      // every tied blower run (skirt_cfd/stress/results,
                      // 2026-12-05: 20.2-24.4 mm, never in contact; the
                      // runs drew the pad flat, without bosses)
SKPAD_FLY_MIN = 5;    // what the bosses and glides must leave of that gap
SKG_T       = 1.2;    // the gauge: a flat paddle
SKG_RIM     = 3;      // plastic round each of its holes
SKG_FIT     = 0.3;    // per side, over the peg and a boss
SKG_PEN     = 0.5;    // a pen line lands this far inside the ring

// the rib crossings round the centre: one grid cell out, 60 degrees apart;
// the posts take the four that are off the seams (one in each quarter)
function skp_r() = DECK_CELL;
function skp_nodes() = [for (sx = [-1, 1], sy = [-1, 1])
                        [sx * DECK_CELL / 2, sy * DECK_CELL * sqrt(3) / 2]];
function skp_h() = SKP_DROP + SKP_SLOT_D;                // a post, foot to tip
// pillars on the quarters: only the blower deck, and only top face down
// (they rise from the skin; the other way up they would be under the bed)
function skp_deck() = SKP_DECK && BLOWER && deck_top_down();
function skp_end_z() = deck_bed_z() - SKP_DROP;          // a pillar's end = the sheet's inner face
function skpad_boss_h() = SKPAD_FLOOR + SKPAD_HEAD_H + (SKPAD_GLIDE ? GLIDE_SEAT : 0);
// a boss (and an index disc, so the gauge fits over either): wide enough
// for the glide's pocket and its wall
function skpad_boss_d() = SKPAD_GLIDE
    ? max(SKPAD_BOSS_D, GLIDE_D + 2 * (GLIDE_FIT + GLIDE_RIM)) : SKPAD_BOSS_D;
// how far the feet (glides, or bare bosses) reach below the flat pad the
// skirt study drew: what the pad's flight gap loses
function skpad_feet() = skpad_boss_h() + (SKPAD_GLIDE ? GLIDE_T - GLIDE_SEAT : 0) - WEAR_PAD_T;
function sk_hole_angles() = [for (k = [0 : SK_HOLE_N - 1]) k * 360 / SK_HOLE_N];
function sk_on_post(a) = min([for (p = skp_nodes()) norm(skp_r() * [cos(a), sin(a)] - p)]) < 0.01;

// ---------------------------------------------------------------- skirt lip
// A lip round the underside of the edge, like a bucket rim turned down,
// with a ridge at its bottom.  As built the skirt is TAPED: the sheet wraps
// up the wall and over the ridge, and tape round the wall holds and seals
// it, the ridge a hook under the tape.  Designed as a CAP: 1/8" or 3/16"
// shock cord in a taped hem round the plastic's edge, like a shower cap or
// a bowl cover, stretched over the lip so the cord snaps in above the ridge
// (on or off in ten seconds, nothing taped).  The lip is sized for the cap
// (LIP_H, LIP_CORD_D, SKIRT_HEM) and works for both, so nothing changes
// between them.  The lip also stiffens the edge.
DECK_LIP     = true;
LIP_CROWN    = 5;      // the printed deck's sides bow out: each side's middle
                       // is on DECK_X / DECK_Y, its ends (the corners) 5 mm
                       // in.  A cord round a STRAIGHT side presses on nothing
                       // (pressure = tension / radius), so only the ridge
                       // would hold it there; bowed, a 20 N cord presses
                       // ~7 N/m on every side, about the bag's whole pull.
                       // Rule 3a is unchanged: the middles set the size.
LIP_H        = 10;     // below the band's underside: 3/16" cord + plastic fit
LIP_T        = 1.35;   // 3 lines
LIP_RIDGE    = 1.6;    // ridge at the bottom, outward, past the deck edge
LIP_RIDGE_H  = 1.2;    // ridge height; above it, 45 degree steps back to the wall
LIP_CORD_D   = 4.8;    // hardware-store shock cord: 1/8" (3.2) or 3/16" (4.8),
                       // sold by the foot.  ~1.5 m, plus a cord lock
SKIRT_HEM    = 20;     // plastic folded over the cord to make the hem

// the print bed plane of the top-face-up (prop) quarters: the lip bottom.
// Rib feet, the lip, the duct wall and the guard grid all land on it.  The
// top-face-down (blower) quarters stand on z = 0, the top face, instead.
function deck_bed_z() = -(DECK_BAND_SKIN + LIP_H);

// where things sit on the deck: shared by the assembly preview and the
// engraved marks on the printed deck
TRAY_X      = 118;                        // nickel trays at (+/-TRAY_X, TRAY_Y)
TRAY_Y      = TF_BIG ? 34.5 : 3;          // ... the trays are the trim weight
                                          // that is set at design time: 856 g,
                                          // so 3 mm of them moves the centre of
                                          // mass 1 mm.  3 mm forward with the
                                          // 92 mm thrust fan (its guard and a
                                          // swiss-cheese card added 25 g at the
                                          // back on 2026-12-05).  The 120 is
                                          // 275 g heavier again: 34.5 mm, the
                                          // trays' front ends 2.9 mm behind the
                                          // front pack (the BAL line)
BIN_POS     = BLOWER || DUCT_SPLIT ? [0, 98] : [62, 94];
                                          // coin bin: ON THE CENTRELINE, between
                                          // the lift fan and the stand, the
                                          // same spot on both decks: 3.1 mm
                                          // behind the stand's base, 3.5 mm in
                                          // front of fan_duct's foot on the
                                          // prop deck, 53 mm in front of the
                                          // blower's inlet (which its 26 mm
                                          // height does not shade).  At the
                                          // front right (x = 62) its 40 nickels
                                          // put the centre of mass 4 mm right,
                                          // more than the packs could take
                                          // back (ENGINEERING_CHECK 5.5).
                                          // Only the legacy prop deck keeps
                                          // it there: its built-in duct has a
                                          // seam key on the centreline
BIN_CLR     = 2;                          // the bin stays this clear of the
                                          // stand, the duct's foot, the packs
                                          // and the blower cradle (asserted)
SW_POS      = [118, TF_BIG ? -62 : -77];  // taped switches: body centre x, back
                                          // edge y (+/-x, y); the body runs forward.
                                          // With the 120 mm fan they sit 15 mm
                                          // further forward, ahead of the
                                          // turned rear pack
SWITCHES    = 2;                          // one per motor (rule 3f-iii), mirrored
                                          // left/right; 1 = the right one only
// Batteries: two 12 V 2000 mAh NiMH packs, each a shrink-wrapped brick of
// 10 x AA with bare leads: Tenergy 11606, the one bought (Tenergy's page:
// max 73.5 x 53.5 x 30.5 mm, approx. 255 g, 2 A continuous).  The YUTSUJO
// 2-pack (Amazon B0D5MFVSRN, labelled ELXJAR) is the same thing at
// 72.90 x 51.50 x 29.30 mm and 281.8 g by its listing: it fits the same
// spots, and the heavier pair moves the centre of mass under 0.1 mm.
// One pack per motor,
// NEVER in series: rule 3f-ii caps any two points at 12.0 V by label.
// They lie flat, label up, TAPED to the deck at PACK_POS (on their engraved
// outlines, "LIFT PACK" and "THRUST PACK": DECK_MARKS): one at the rear
// right behind the switch, one at the front left, MIRRORED through the
// deck's centre in x so the pair cancels left-right whatever a pack weighs.
// Everything else is on the centreline or in a mirrored pair (trays,
// switches), so left-right balance does not depend on any weight below.
// Front-back the packs sit 2 mm further forward than back, which is what
// the thrust fan at the back needs against the bin and the stand at the
// front (the balance knobs below; ENGINEERING_CHECK 5.5).  They are still
// the trim weights: slide the front one along y.  No printed holder:
// two straps of duct or gaffer tape over each pack, across its 53.5 mm
// width near each end and 4 cm down onto the deck each side, clear of the
// label (rule 3f-ii, "easily viewable").  Straps over the top, not foam
// tape under it: the first build's foam-taped AA holders were a x0.8
// "fell off" (rule 4j) waiting to happen.  The straps peel off so the packs
// can be stored separately at impound (rule 2a); bring spare tape.
PACK_SIZE   = [73.5, 53.5];               // footprint: Tenergy's maximum
PACK_H      = 30.5;                       // two layers of AA
PACK_POS    = TF_BIG
            ? [[107, -100], [-105, 109.5]] // the 120 mm thrust fan's layout: the
                                          // rear pack TURNED (PACK_TURN), 2.25 mm
                                          // outboard of the 156 mm base
            : [[105, -107.5],             // rear right: 2.3 mm outboard of the
               [-105, 109.5]];            // thrust fan's base, its +y face
                                          // 3.7 mm short of the switch.
                                          // Front left: the same x, mirrored.
                                          // Both are just clear of the skirt
                                          // tape's lap (the TAPE line), so the
                                          // skirt comes off without them
PACK_TURN   = [TF_BIG, false];            // a pack lying with its LONG side
                                          // front to back.  Only the rear one
                                          // beside the 120 mm fan's wider base:
                                          // across, it would reach 10 mm onto
                                          // the skirt tape's lap
function pack_size(i) = PACK_TURN[i] ? [PACK_SIZE[1], PACK_SIZE[0]] : PACK_SIZE;

// ---------------------------------------------------------------- balance
// Grams, for the BAL line that assembly() prints: where the loaded craft's
// centre of mass sits.  It floats level only if that is near the cushion's
// centre (ENGINEERING_CHECK 5.5), and the taped packs are the only masses
// that move, so PACK_POS is chosen to make the BAL line read [0, 0].
// Since 2026-12-05 these are the makers' weights for the bought products
// and the sliced weights for the prints (PRINT_SETTINGS.md); what is still
// an estimate says so.  Weigh yours and correct them: only the front-back
// figure can move, left-right cancels by symmetry (see PACK_POS).
G_DECK      = 224;        // the four bdeck quarters and their keys, from
                          // the sliced set (top face down since 2026-11-07;
                          // both fans' screw columns and the four skirt
                          // pillars, + 6 g, and the layer under the
                          // engraved marks, + 2 g, since 2026-12-05;
                          // the prop deck's are 210, top face down
                          // too since its duct became fan_duct; both
                          // on centre, so only the total moves)
G_SKIRT     = 21;         // estimate: 3 mil film is ~70 g/m2, the cut sheet
                          // ~0.22 m2 (16 g), + ~5 g of lip tape.  Was 35
G_SKPAD    = (SKPAD_GLIDE ? 17 + 6 : 13) + 6;  // the tied centre (SKP_DECK,
                          // blower deck only): skirt_pad (sliced; 17 with
                          // the glide bosses + ~6 for four glides, an
                          // estimate) + its four M4 x 10, on centre
G_BGUARD    = 20;         // blower_guard, sliced (PLA+ 2.0)
G_TGUARD    = TF_BIG ? 33 : 20;   // tfan_guard / tfan120_guard, sliced
G_BLOWER    = 295 + (CRADLE_LOW ? 44 + G_BGUARD : 98) + 6 + 1;  // blower + its cradle
                          // (sliced) + the cradle's four M4 x 10 + its foam
                          // strips, at (0, BLW_Y).  295 g is
                          // Delta's sheet for the VH/SH/EH/GH family; the
                          // 230 g some listings quote is the lower-power
                          // L/M/H/HH family's sheet, a different fan
G_PROP_FAN  = 220 + 15 + 58 + 55 + 6 - 14; // backup: RS-550 + propeller +
                          // fan_cage + fan_duct + its four M4 x 10, on
                          // centre, less the 14 g the prop deck's quarters
                          // weigh under G_DECK's bdeck figure (sliced
                          // 2026-12-05 in PLA+: 210 vs 224).  With the
                          // duct built into the quarters it was
                          // 220 + 15 + 61 + 110
G_TFAN      = (TF_BIG ? 390 + (CRADLE_LOW ? 54 + G_TGUARD : 103) : 140 + (CRADLE_LOW ? 41 + G_TGUARD : 72)) + 22 + 6;
                          // fan + cradle (+ its guard: both sliced) + a card
                          // (a swiss-cheese one is 19-23 g) + the four base
                          // screws, on the pocket.  Wathai's listings: the
                          // 92 x 38 is 4.8 oz (136 g, US) or 140 g (UK), not
                          // the 190 assumed before; the 12038 is 390 g
G_NOZZLE    = 70;         // nozzle + a card (THRUST = "nozzle")
G_TRAY      = 26 + 402;   // tray + bar (sliced) + two rolls, each side (they
                          // cancel).  A roll is 40 nickels at 5.000 g (US
                          // Mint) + ~1 g of wrapper
G_BIN       = 19 + 200;   // bin + lid (sliced) and 40 loose nickels, at
                          // BIN_POS.  Exactly known, so it is the mass that
                          // balances the thrust fan
G_STAND     = 12 + 10;    // stand (sliced) + dowel (estimate)
G_SWITCH    = 20;         // each side: switch with its leads 12 (Joinfworld,
                          // 4.2 oz per 10), connector pair 4.5 (Nilight
                          // 50020R, 45.3 g per 10), ~3.5 of wire and tape
                          // (estimate)
G_PACK      = 255;        // each 12 V pack: Tenergy 11606, "approx. 9 oz /
                          // 255 g" on Tenergy's page
BAL_TARGET  = 1;          // centre of mass within this of the deck centre is
                          // on target (ENGINEERING_CHECK 5.5: each mm off
                          // tilts the cushion and steers the craft).  The
                          // race build is asserted to it
BAL_MAX     = 15;         // further off than this is a design error in any
                          // configuration (asserted): move PACK_POS

// ---------------------------------------------------------------- the fan
// Motor: RS-550, 12 V, can 35.8 mm, two M3 holes 25 mm apart on the shaft
// face, 3.17 mm shaft.  Propeller: 5030, 127 mm across, on a collet adapter.
PROP_D      = 127;
PROP_DROP   = 10;     // motor face to the TOP of the propeller hub with the
                      // adapter fitted.  MEASURE YOURS.  The blades clear
                      // the cage by PROP_DROP - HUB_T; keep that >= 3 mm.
PROP_HUB_T  = 7;      // preview only
MOTOR_CAN_D = 35.8;
MOTOR_BOLTS = 25;     // spacing of the motor's own two M3 holes
MOTOR_BOSS_D= 14.5;   // clears the ~13 mm centring boss after print shrink
MOTOR_LEN   = 57;     // can length, preview only

TIP_CLR     = 2.5;    // gap between the propeller's tips and the duct wall,
                      // each side.  The ring it leaves is where the air
                      // under the propeller leaks back up: at the old 4.5
                      // that ring was 1860 mm2, nearly two thirds of the six
                      // skirt holes together; at 2.5 it is 1020.  Not tighter: the
                      // cage's screw-hole slop, the motor's seat on the hub
                      // and the propeller's own run-out can add up to
                      // ~1.2 mm.  MEASURE YOUR PROPELLER across the tips: if
                      // it is over 128, raise this.  4.5 = the old 136 bore
TUBE_BORE   = PROP_D + 2 * TIP_CLR;   // 132
TUBE_WALL   = 2.4;    // the bore's wall under the skin (and the legacy
                      // built-in duct, four glued arcs)
TUBE_H      = 50;     // deck surface to the top rim
FLANGE_OD   = 164;    // foam-board fan_tube: 14 mm of gluing area round
                      // the bore.  Also the circle the packs keep clear of
FLANGE_T    = 3;
LUG_N       = 6;      // cage screws
LUG_D       = 12;
LUG_R       = TUBE_BORE / 2 + LUG_D / 2;  // 72: each lug just touches the bore
LUG_H       = 9;      // clearance hole depth
LUG_BASE    = 3;      // solid under that hole, down to the lug's cone
LUG_PHASE   = DUCT_SPLIT ? 0 : 15;
                      // fan_duct: lugs at 0, 60 ... 300 degrees, so each
                      // is 15 degrees (19 mm) from the nearest base screw
                      // on the diagonals and none stands at the back (270),
                      // where the thrust cradle comes closest.  Legacy
                      // built-in duct: 15, 75 ... 315, because it is split
                      // between the quarters along x = 0 and y = 0 and no
                      // lug may straddle a seam.  The cage (six-fold, so it
                      // only turns) and the foam fan_tube share this phase
TUBE_RIB_TOP= 2;      // legacy built-in duct: its seam keys stop this far
                      // below the rim (cage seat)
// the duct as its own part ("fan_duct", DUCT_SPLIT): one closed hoop, so it
// can be thinner than four glued arcs, on a narrow foot that sits flat on
// the smooth skin over the bore.  Four ears on the diagonals (off both
// seams, one in each quarter) take M4 x 10 into deck columns, as the
// cradles' bases do.  A shorter one (TUBE_H) does not touch the deck: a
// 55 g print.  A different bore does: the deck's bore, its four columns
// (FD_SCREW_R) and the cage all follow TUBE_BORE, so a change of TIP_CLR
// means new quarters, duct and cage together.
FD_WALL     = 1.6;    // shroud wall (4 lines)
FD_FOOT     = 4;      // foot ring, this far out past the wall: it lands on
                      // the deck's solid guard annulus, and the clear tape
                      // that seals the joint goes round it
FD_FOOT_T   = 3;      // ... this thick, ears too (0.2 + 10 layers)
FD_RIB      = 2.4;    // the fin from the foot up to each lug (it carries
                      // the lug's cone, so no overhang), and the legacy
                      // duct's.  They stay inside the foot at deck level
FD_EAR_D    = 12;     // the screw ears
FD_SCREW_R  = TUBE_BORE / 2 + FD_WALL + 4.8;  // their M4s: the head (7.6
                      // with room round it, TF_HEAD_D) 1 mm off the wall, so
                      // a hex key goes straight down beside it (asserted)
FD_SCREW_L  = 10;     // M4 x 10, self-tapped into the deck (as CR_SCREW_L)
FD_COL_D    = 10;     // deck columns under them, bed to skin (as BLW_COL_D)
function fd_foot_r() = TUBE_BORE / 2 + FD_WALL + FD_FOOT;    // the foot's outer edge
function fd_screws() = [for (a = [45 : 90 : 359]) FD_SCREW_R * [cos(a), sin(a)]];
// dovetail keys: no screws anywhere in the deck.  Every joint is a set of
// VERTICAL dovetails (a tail on one quarter, its socket on the other), so a
// quarter only goes together one way — lowered straight down onto its
// neighbour — and then cannot pull apart sideways.  Each key is a solid
// DT_BLOCK block straddling the joint, bed to skin (to the duct rim on the
// legacy built-in duct's four seams), cut by the tail's outline all the way
// through the skin.
DT_NECK     = 4;      // tail width at the joint line
DT_TIP      = 6;      // tail width at its tip (18 degree flare)
DT_DEPTH    = 3;      // how far the tail reaches across the joint
DT_CLR      = 0.05;   // per side, round the tail.  Vertical walls, so this
                      // is an XY fit: tune it on bdeck_fit_test's key pairs
                      // (slides down by hand, no wobble; CA wicks the gap).
                      // Fit test 2026-10-08 at 0.2: slid fine, slight XY
                      // wobble; at 0.15 still loose, so 0.05
DT_BLOCK    = [10, 10];             // key block: along the joint, across it
DT_DUCT_R   = 73;     // the inner keys' centre on all four joints: their
                      // blocks run from 68 out to 78, hard against the
                      // prop bore's wall (r 66 to 68.4).  A fixed number,
                      // not tied to TUBE_BORE: the blower deck has the same
                      // keys, and they must not move with the propeller's
                      // tip clearance
DT_EDGE_IN  = 9;      // edge keys: centre this far in from the deck's edge
                      // at the joint's end (where the side bows out by
                      // LIP_CROWN).  Their blocks end 4 mm in, clear of
                      // the lip's inside face, and stand under the band's
                      // skin.  They replace the jigsaw tabs.
// keys along each joint: [position, owning side].  Joint x = 0 (V) by y,
// joint y = 0 (H) by x.  Owners alternate so every quarter has tails and
// sockets.  +/-DT_DUCT_R are the inner keys, beside the bore (tall, to the
// rim, only on the legacy built-in duct).  The outer H keys sit in
// the tray pockets, between the pegs; the tray covers them.  The last ones
// are the edge keys: both ends of y = 0 and the back (nozzle) end of x = 0
// (the stand pocket holds the front end).  The blower deck has no duct
// (all its keys are deck depth) but the same keys: its cradle's pocket
// sits between the duct keys (the assembly checks that).
function dt_edge(L) = L / 2 + (DECK_LIP ? LIP_CROWN : 0) - DT_EDGE_IN;
DT_KEYS_V   = [[DT_DUCT_R, 1], [100, -1], [-DT_DUCT_R, -1], [-91, 1],
               [-dt_edge(DECK_Y), -1]];
DT_KEYS_H   = [[DT_DUCT_R, -1], [118, 1], [-DT_DUCT_R, 1], [-118, -1],
               [dt_edge(DECK_X), -1], [-dt_edge(DECK_X), 1]];
NUT_AF      = 5.8;    // M3 nut is 5.5 across flats, 2.4 thick
NUT_T       = 2.6;    // pocket 0.2 deeper than the nut, so the nut always
                      // drops below the cage seat.  That means tightening
                      // pulls the nut UP against the cage and the lug top
                      // carries no preload — so at assembly, bed each nut
                      // on a little epoxy (or wick CA round the flats after
                      // seating, threads kept clean) before the cage goes
                      // on.  Glue the nut, never the screw.

GRID_OPEN   = 6.5;    // every opening in every guard.  Never above 7.
GRID_BAR    = 2.4;    // spoke width.  Also the printed deck's seam bars:
                      // a spoke on each half-axis, 1.2 per quarter
GRID_RING   = 1.6;    // ring width (4 lines).  Thin rings are most of the
                      // open area: 67% open (spokes included) against 63%
GRID_CHAMF  = 0.4;    // 45 deg chamfer on the upstream (top) edge of every
                      // ring, so the air meets a point, not a flat.  Widens
                      // the slot only at the surface; the throat a probe
                      // has to pass stays GRID_OPEN
GRID_SPOKES = 8;      // spokes tying the rings together

CAGE_OD     = TUBE_BORE + 28;     // 160.  The rim: 14 mm round the bore, the
                      // lug holes at LUG_R, 2 mm of flat past the bellmouth
CAGE_T      = 4;      // rim and rings
CAGE_ZONE   = TUBE_BORE;  // rings live inside this circle.  Not wider:
                          // the rim sits on the duct wall, so a slot past
                          // the bore just blows into the wall
INLET_R     = 12;     // bellmouth on top of the cage rim: radius of the
                      // flare from the bore (r 66) out to r 78.  A sharp
                      // inlet chokes the blade tips; ~0.1 D of radius
                      // gets most of that back.  The prop is only 4 mm
                      // under the cage, so the flare has to be up here.
INLET_T     = 2;      // flare shell thickness (5 lines).  45 deg underside,
                      // open to the outside: no supports, little plastic
INLET_ACC_D = 7.5;    // driver/head access holes through the flare over
                      // the six lug screws (M3 head 5.5)
HUB_OD      = 44;     // solid middle the motor bolts to
HUB_T       = 6;      // 3 mm counterbore + 3 mm under the screw heads.
                      // If measured PROP_DROP <= 9 (blade under 3 mm from
                      // the cage): set 5 and use M3 x 5 motor screws — with
                      // 2 mm under the head an M3 x 6 would reach 4 mm into
                      // the motor, the Mabuchi winding-contact limit

GUARD_OD    = DECK_HOLE_D + 20;   // on the printed deck the solid annulus
                                  // out to r 75 is one body with the skin
                                  // and is what fan_duct's foot lands on
                                  // (asserted); on foam it is glue area
GUARD_T     = 3;
GUARD_ZONE  = DECK_HOLE_D + 4;    // the slots stop here, or at the bore if
                                  // that is smaller (guard_zone())
function guard_zone() = min(GUARD_ZONE, TUBE_BORE);
GUARD_NUB_H = 4;      // foam deck: little feet that stop the skirt sealing
                      // flat on it.  The printed deck has none: its guard
                      // prints on the bed, and the fan blows the bag
                      // plastic off it anyway
GUARD_HUB_D = 16;     // printed deck: solid disc where all four quarters
                      // meet, instead of four knife-edged slivers.  At least
                      // this: with the split duct the disc grows until the
                      // outermost slot ends ON the bore wall (guard_hub_d(),
                      // 18.6 at a 132 bore).  Left at 16 the slots stop
                      // 1.3 mm short and leave a ledge under the blade tips,
                      // where the air is; the 1.3 mm is better lost under
                      // the motor's hub, where there is none
function guard_hub_d() =
    !DUCT_SPLIT ? GUARD_HUB_D
    : let(p = GRID_OPEN + GRID_RING,
          n = floor((guard_zone() / 2 - GUARD_HUB_D / 2 - p) / p))
      guard_zone() - 2 * (n + 1) * p;
GUARD_NUB_A = 22.5;   // legacy built-in duct: its gussets' angles,
                      // 22.5 + 45k, off the seams

// ---------------------------------------------------------------- HS390 cage
// Optional second motor: HS390 (390 size, 12 V, 22 000 rpm, ~28 mm can,
// 2.3 mm shaft).  Its can covers the RS-550 screw holes, so it gets its own
// cage (PART 2b, "fan_cage_hs390"): same grid, same tube, different hub.
// Screw pattern is the Mabuchi 385 datasheet's.  MEASURE YOUR MOTOR.
MOTOR_TYPE  = "RS550";// assembly preview: "RS550" or "HS390"
HS_CAN_D    = 28.0;   // listings say 28; the Mabuchi 385 is 27.7
HS_LEN      = 38;     // can length, preview only
HS_BOLTS    = 16;     // its two tapped holes (M2.6 on the 385)
HS_BOSS_D   = 11.5;   // clears the ~10 mm centring boss.  The counterbores
                      // break into it a little: deliberate, so no knife edge
M25_SNUG    = 2.8;    // M2.5 located by the hole.  If your motor's screws
                      // turn out to be M2.6 (the Mabuchi 385 pattern), set
                      // 2.9: a vertical hole prints ~0.1-0.15 small and 2.8
                      // is an interference fit on an M2.6 major diameter
M25_HEAD_D  = 5;      // counterbore for an M2.5 socket head (4.5 mm)
M25_HEAD_H  = 3.5;    // leaves 2.5 mm under the head: M2.5 x 5 goes 2.5 mm in

// ---------------------------------------------------------------- blower
// Optional fan instead of the propeller: a Delta BFB1212GH centrifugal
// blower (120 x 120 x 32, 12 V, 3.30 A rated; 2, 3 or 4 wires by variant,
// only + and - are used: ENGINEERING_CHECK 8.7).  It makes ~4x the
// RS-550's pressure but half its flow, so its skirt is tied at the centre:
// six holes round skirt_pad (ENGINEERING_CHECK 8.7, skirt_cfd/SKIRT_SPEC.md).  It stands ON ITS OUTLET EDGE in the middle of
// the deck, inlet (the round face) towards the front, label towards the
// back, so its jet goes straight down through a port in the deck: no
// elbow, no bend loss.  blower_cradle (with the printed deck, PART 11) is
// an open-topped box round it: a base in a deck pocket with the port
// through it, a front cheek that is a slotted guard window over the
// inlet, a plain back cheek, and windowed end walls.  No screws: the
// blower slides down into the box and its weight holds it on a foam bed
// that seals the outlet (ENGINEERING_CHECK 8.7).  Its own three Ø4.3
// holes (105 mm square, every corner but the outlet's) are not used.  Numbers from Delta's BFB1212GH-A datasheet drawing ("BFB
// 120 x 120 x 32 MM SERIES", catalogue p. 138); the ones it does not
// dimension are scaled off it and say so.
BLW_SIZE    = 120;    // datasheet 120 ± 1 each way: a blower over
                      // 120 + 2 * BLW_CLR would not go in, so measure it
BLW_H       = 32;     // datasheet 32 ± 0.5
BLW_HAND    = 1;      // stand it on its outlet edge, LABEL towards you: +1
                      // if the corner WITHOUT a hole (the outlet's) is at
                      // the bottom right (+x), -1 if at the bottom left.
                      // The datasheet's view from the inlet side has it
                      // top left, the outlet on the left face: that is +1
BLW_INLET_D = 76;     // the round inlet: Ø76.0 ± 0.5 on Delta's
                      // specification sheet for the BFB1212GH-A (the
                      // older BFB drawing dimensions the inlet Ø74)
BLW_INLET_OFF = 5;    // the inlet's centre is this far off the housing's
                      // middle, along the outlet edge, AWAY from the
                      // outlet's corner (dimensioned: the impeller's centre
                      // line is 55.0 from the far end, so 5 mm off the
                      // 120's middle).  Centred the other way (the
                      // drawing's 60.0 to it)
// the outlet is NOT the whole bottom face: an opening in it, starting at
// the hole-less corner.  Datasheet: 60.0 ± 0.5 long, and across the
// thickness a 3.3 wall + 26.7 opening + 2.0 wall = 32.  The ports are
// drawn round the opening.
BLW_OUT_L   = 60;     // the opening, along the edge
BLW_OUT_W   = 26.7;   // the opening, across the thickness
BLW_OUT_SHIFT = 0.65; // ... whose centre is (3.3 - 2.0) / 2 off the
                      // blower's middle, towards one face.  The drawing
                      // does not say which (inlet or label), so the ports
                      // are centred and allow for it either way
BLW_OUT_END = 2;      // housing end (the hole-less corner) to the opening.
                      // Not dimensioned: scaled off the side view, where
                      // 2.0 + 60 + 3.0 to the impeller's centre line + the
                      // dimensioned 55.0 = 120
BLW_STEP    = 0.5;    // the DECK's port is this much bigger than the opening
                      // each way (and BLW_OUT_SHIFT more across it): a step
                      // down below the cradle, not a lip the jet hits
BLW_OUT_THICK = 0;    // which face the 3.3 mm wall is on: +1 the inlet's
                      // (front), -1 the label's, 0 not looked yet (the
                      // cradle's port is then centred).  Look at the outlet:
                      // the walls either side of it are visibly 3.3 and 2.0.
                      // Only the cradle's port follows it, so the deck's
                      // port (both ways) never needs a reprint
// The CRADLE's port is the opening itself at the base's top face, where
// the blower meets it, and flares to the deck's port at its bottom face:
// nothing the jet hits head on, only a step down.  The second cradle's port
// stopped 0.8 mm inside the opening all round (1.45 across): a flat lip
// across 13 % of the jet, ~10 Pa.  The first two cradles were drawn round a
// 74 mm mouth flush at the corner (74 is the older drawing's inlet) and
// their ports ran ~10 mm past the outlet's far end ("exhaust hole too large")
BLW_Y       = 0;      // blower centre (its thickness) on the deck's centre
                      // line: its mass over the cushion, the port and the
                      // cradle's pocket straddling both seams
BLW_WALL    = 1.6;    // cradle walls, and the port's wall in the deck (4 lines)
BLW_CLR     = 0.3;    // cradle inside to the blower, all round: its ends,
                      // its back AND its inlet face (the tfan_cradle's
                      // TF_CLR: the thrust fan slid straight in).  The
                      // first cradle left a 6.5 mm gap at the inlet and
                      // filled it with screw pads at the holes, flush with
                      // the face: the blower jammed on the pads going in,
                      // and was loose everywhere else
BLW_IN_T    = 7.8;    // the front cheek (the window plate).  7.8 = the
                      // first cradle's gap + wall less BLW_CLR, so the base,
                      // its ears and the deck's pocket stay where the bdeck
                      // quarters have them; a thinner plate would only save
                      // ~0.5 Pa in the window's slots
BLW_FOAM    = 3;      // closed-cell foam tape under the blower: four strips
                      // that make a closed ring round the port and carry
                      // its whole bottom edge, so it sits level
BLW_GASKET  = 2.25;   // blower bottom to the base's top: that foam drawn
                      // squeezed a quarter.  The blower's weight alone
                      // (~2 N net on ~7 cm² of strip, ~3 kPa) only does
                      // that to a very soft foam; a firm tape gives
                      // ~0.2 mm and the blower sits ~0.5 mm higher, which
                      // nothing else depends on.  The inlet window covers
                      // the inlet anywhere from BLW_FOAM / 2 to BLW_FOAM
                      // (asserted)
BLW_BAR     = 1.2;    // guard plates across the port, starting on the bed
                      // (the top of the port when the deck prints top face
                      // down, its bottom when top up): thin and
BLW_BAR_H   = 6;      // deep, edge on to the flow (17 % blocked), GRID_OPEN
                      // apart at most, the edge away from the bed chamfered
                      // GRID_CHAMF as the cage's rings.  Printed top face
                      // down that edge is downstream, so the jet meets the
                      // square edge: ~10 Pa at 13 L/s, not the ~4 Pa of a
                      // chamfer upstream (ENGINEERING_CHECK 8.7)
BLW_COL_D   = 10;     // deck columns under the base screws, bed to skin
BLW_GUARD_ZONE = BLW_INLET_D + 4; // the slotted window over the inlet (front
                      // cheek), centred on it: 2 mm round it, not the
                      // tfan's 1 (the inlet is Ø76.0 ± 0.5 and the blower
                      // has BLW_CLR of play each way)
                      // off the drawing.  It was 92, round a guessed Ø90
CR_BASE     = 3;      // the cradle's base: on the skin (SOCK_D of it in a
                      // pocket with DECK_SOCKETS)
CR_EAR      = 10;     // base screw ears, out from its front and back edges
                      // (the screw 5 mm off the cheek: room for a driver)
CR_EAR_W    = 12;     // ... and along them
CR_EAR_X    = 36;     // ear centres at +/-x, over the deck's columns
CR_SCREW_L  = 10;     // M4 x 10 base screws, self-tapped into the deck
CR_WIN      = 10;     // end walls: the frame left round their lightening
                      // windows.  At least BLW_CLR + BLW_IN_T + 1, so a
                      // window stops behind the inlet face (asserted)
BLW_LOW_H   = 40;     // blower_cradle_low: how much of the blower slips in,
                      // a third of BLW_SIZE.  Its centre of mass is 20 mm
                      // above the walls' top and its 120 mm edge sits on the
                      // foam, so it cannot tip out.  No guard: the front
                      // cheek is scalloped BLW_GUARD_ZONE round the inlet,
                      // open above, nothing in front of the inlet

// ---------------------------------------------------------------- the nozzle
NZ_WALL     = 2;
NZ_FLOOR    = 2.4;
NZ_FLANGE   = 10;     // gluing flange round the slot
NZ_IN_X     = 104;    // plenum inside, left to right
NZ_IN_Y     = 40;     // plenum inside, front to back
NZ_IN_Z     = 60;     // plenum inside height
SOCKET_ID   = 50;     // the speed plate socket
SOCKET_WALL = 3;
SOCKET_LEN  = 8;
SOCKET_Z    = 32;     // socket axis height above the deck.  Keep the socket
                      // top (SOCKET_Z + SOCKET_ID/2 + SOCKET_WALL) at least
                      // 1 mm below the roof, NZ_FLOOR + NZ_IN_Z.
SOCKET_SEAT = 5;      // how deep the press fit is
SOCKET_THRU = 48;     // flow hole behind the seat.  The flange is the stop,
                      // so this can be nearly the full socket: a smaller
                      // hole here throttles the fast plates.

// ---------------------------------------------------------------- v2: cards
NOZZLE_V    = 2;      // 2 = drop-in card guide (default), 1 = press-fit socket.
                      // Both are being compared on the track: v1 is printed
                      // and fits well; v2 should be more repeatable.  The
                      // export script writes the v1 set to archive\stl\v1\ as well.
CARD_T      = 2;      // card thickness (prints 1.88: 7 layers)
CARD_CLEAR  = 0.5;    // slot is this much wider than the card: it must DROP in
CARD_W      = 60;
CARD_HEAD_W = 74;     // the T head, wider than the guide so it is easy to grab
CARD_HEAD_H = 6;      // head height
CARD_HEAD_D = 8;      // head depth: wall face to its outer edge, covers the guide
GUIDE_T     = 2.4;    // the guide's outer plate
GUIDE_RAIL  = 3;      // its side rails
GUIDE_H     = 57;     // guide height above the floor (the roof is at 62.4)
EXIT_D      = 46;     // hole in the back wall and the outer plate.  The card's
                      // hole must stay inside it: cards up to 42 mm, which
                      // covers a 6 s card for any MAGIC up to 252.

// ---------------------------------------------------------------- thrust fan
// The thrust source instead of the nozzle: the nozzle's bag-pressure jet
// (F = 2 Cd A p, ~0.1 N at best, archive/NOZZLE.md 5.4) did not push the
// craft hard enough on the track.  So a Wathai 92 x 92 x 38 mm 12 V axial
// case fan (5800 rpm, 118 CFM, 1.2 A, dual ball bearing, 4 wires) stands on
// its edge over the nozzle slot, axis along Y, inlet to the FRONT, blowing
// straight back.  It runs at a full 12 V from its own pack; through the
// cradle's guard window it makes ~0.34 N, ~5.5 s for the 1.85 m track from
// a standing start (~4.9 s from the race start), so every target time needs
// it THROTTLED (tools/tfan_model.js).  An orifice at the OUTLET barely slows a
// fan (the jet just speeds up), so the throttle is at the INLET: a card
// stands in a guide over the inlet and lets the air in through a honeycomb
// of round holes (the swiss-cheese cards, below).  Smaller holes = less flow = less
// thrust (about flow squared) = slower.  There is no magic number for this:
// time each card on the track and keep the chart (ENGINEERING_CHECK 8.8).
// tfan_cradle is the printed part: a base that drops into the NOZZLE'S OWN
// pocket (with the fan the deck has no slot there, and four M4 x 10 screw
// the base down), an outlet plate and an inlet plate with slotted guard
// windows (the 3/8" dowel rule holds on both faces), end walls, and the
// card guide (nozzle v2's U channel) on the inlet plate.  No screws through
// the fan: it slides down into the box, TF_CLR all round, and its thrust
// pushes it forward onto the inlet plate.  Prints base down, no supports.
THRUST      = "fan";  // "fan" or "nozzle": what "assembly" shows, AND the
                      // printed deck: "fan" leaves the slot solid with both
                      // cradles' screw columns (eight), "nozzle" cuts the slot
                      // and its lip (re-export the back quarters).  The
                      // tfan_* and nozzle parts do not depend on it
// Each size knob is (the 120 mm fan's) : (the 92's), by TFAN.  The 120's
// frame, depth and hole pitch are the 12038 standard; its opening and hub
// are scaled off the listing photo: measure the fan before printing
TF_SIZE_92  = 92;     // the small fan's frame
TF_SIZE_120 = 120;    // the big fan's.  Decks printed since 2026-12-05 have
                      // screw columns for BOTH cradles (tf_deck_bolts()), so
                      // either fan screws straight down: no adapter
TF_SIZE     = TF_BIG ? TF_SIZE_120 : TF_SIZE_92; // the fan's frame, square
TF_D        = 38;     // its depth along the axis (both fans)
TF_HOLE_P   = TF_BIG ? 105 : 82.5;  // its four corner holes, on a square: preview only,
TF_HOLE_D   = 4.3;    // nothing goes through them
TF_OPEN_D   = TF_BIG ? 114 : 86;    // the frame's round opening (preview, and the jet area
TF_HUB_D    = TF_BIG ? 46 : 38;     // in the model); the rotor hub
TF_BASE_120 = [156, 64]; // the 120's base: the nozzle's flange is too narrow
                      // for it, so its own outline, the same depth, with
                      // the same ~15 mm screw flange past each end wall
TF_Y        = -5;     // fan centre (its depth) behind the slot's centre:
                      // well back on the base, so the card guide stays clear
                      // of the cage ring (asserted, echoed); the base has
                      // ~4.7 mm spare behind the box since the nut bosses went
TF_FWD      = 15;     // the cradle's base centre, this far FORWARD of the
                      // slot's centre (2026-12-05), so its back edge is
                      // clear of the skirt tape's lap (TAPE_CLR, asserted).
                      // The prop deck takes a little less (tf_fwd(), 13.8):
                      // the front of its base has to stay TF_DUCT_CLR off
                      // fan_duct's foot, which lies on the skin out to
                      // r 71.6 (no ear and no lug points back, and the lug
                      // fins lean in to the foot), and the card guide
                      // TF_CAGE_MIN off the cage ring.  The base's back
                      // edge still clears the lap by 4.6.  (The legacy
                      // built-in duct's back seam key reached y -78, held
                      // the cradle at 7.5 and left it 1.7 onto the lap:
                      // TAPE_PROP_SHORT.)  The nozzle, if used, still sits
                      // on the slot
TF_CAGE_MIN = 2;      // card guide to the prop's cage ring, at least
TF_DUCT_CLR = 0.5;    // base's front edge to the duct's foot (legacy: its
                      // back seam key), at least
TF_CLR      = 0.3;   // cradle inside to the frame, per side: the fan
                      // slid straight in and sat without play
TF_WALL     = 2;      // end walls (5 lines), with lightening windows; their
                      // front ends are the card guide rails (2.8 mm, asserted)
TF_OUT_T    = 3;      // outlet plate (back)
TF_IN_T     = 3;      // inlet plate (front), the card guide on it.  It was
                      // 6 for the sunk screw heads
TF_BASE     = 3.4;    // the base: on the skin (SOCK_D of it in a pocket with
                      // DECK_SOCKETS).  Its outline is the nozzle's flange.
                      // Prints 3.28 (0.2 + 11 layers); kept at 3.4 so the
                      // guide's top lands on the layer grid
TF_AD_T     = 7.2;    // tfan120_adapter: a plate between the 120's cradle
                      // and a deck printed for the 92.  7.2 = 0.2 + 25
                      // layers, and at least the 6.6 mm the cradle's
                      // M4 x 10 reach below its base (asserted): they
                      // self-tap into the plate and stop short of the deck
TF_AD_HEAD  = 4.4;    // ... its counterbores for the deck screws' heads
                      // (M4 socket head, 4.0 tall), which end up under
                      // the cradle's base.  TF_AD_T - TF_AD_HEAD is left
                      // under a head, so an M4 x 10 still goes 7.2 mm into
                      // the deck's column
TF_WIN_D    = TF_BIG ? 116 : 88;    // guard windows on both plates: GRID_OPEN slots in a
                      // circle this big, over the opening (2 mm of plate
                      // has to stay beside it, asserted)
TF_BAR      = 1.6;    // the bars between those slots (4 lines, 3 deep on
                      // each plate, and through the guide's outer plate)
TF_WIN_END  = 8;      // end walls: the frame left round their windows
TF_HEAD_D   = 7.6;    // M4 socket head (7.0) and room round it: a base
                      // screw's head has to clear the end walls
TF_BOLT_Y   = 22;     // base screws: two in each end of the base, outside
                      // the end walls, this far either side of its centre
TF_BASE_SCREW_L = 10; // M4 x 10 into the deck, self-tapped, as the blower
                      // cradle's base screws (CR_SCREW_L)
TF_COL_D    = 10;     // deck columns under them, bed to skin (as BLW_COL_D)
TF_LOW_H    = TF_BIG ? 40 : 31;     // tfan_cradle_low: how much of the fan slips in, a
                      // third of TF_SIZE.  No guards: both plates and the
                      // card guide are scalloped TF_WIN_D round the opening,
                      // open above, so only the frame's two bottom corners
                      // are held.  A card STANDS in what is left of the
                      // guide, on the base, and covers the whole inlet
TF_CARD_W   = TF_BIG ? 118 : 90;    // throttle cards: wider than the window (asserted);
                      // CARD_T thick, same T head as the speed cards
// SWISS-CHEESE CARDS (2026-12-05, the user's design).  Every card covers the
// whole inlet and has the SAME round holes over the blade annulus (between
// the hub and the opening's rim), on a honeycomb lattice centred on the
// fan's axis; only the holes' diameter changes from card to card.  Bigger
// holes = more air = more thrust = faster.  The air comes in evenly all
// round the fan, so every blade sees the same flow the whole way round (the
// old shutter cards shut the inlet from one side: each blade went from
// starved to fed once a turn).  The card lies on tfan_guard's front plate,
// which is a honeycomb on the SAME lattice: every hole looks into its own
// cell, so no bar of the guard ever covers part of a hole.  The cards are
// NUMBERED 1 to 10 (the user's call, 2026-12-05: "even scaling 1 through
// 10 to make timing and testing speed easy"): 1 is the slowest, 10 the
// fastest, and the hole sizes are chosen so that every number up takes the
// same time off the run
TF_CH_MAX   = GRID_OPEN; // the biggest hole any card can have: the guard's
                      // cell is GRID_OPEN across its flats, and a bigger
                      // hole would only look at the cell's walls.  (A card
                      // then stops the 3/8" dowel too, but the guard is
                      // what the rule relies on)
TF_CH_MIN   = 2;      // the smallest: below this a 0.4 nozzle's holes close up
TF_CH_WEB   = 1.2;    // plastic left between two biggest holes, and the
                      // guard's cell walls (3 lines)
TF_CH_OVER  = 2;      // a biggest hole may run this far over the hub's edge
                      // or past the opening's rim.  Holes kept wholly
                      // inside the annulus (60 of them) could not open
                      // enough of it: the fastest card took ~7.8 s in the
                      // model and nothing reached the 6 s target.  With
                      // the edge rows there are 90, and the fastest card
                      // makes ~6.1 s
TF_CARD_SET = [3.28, 3.42, 3.58, 3.78, 4.01, 4.28, 4.62, 5.05, 5.64, 6.5];
                      // the holes' diameter on cards 1, 2, ... 10, mm.
                      // From tools/tfan_model.js --pick 10: even 1.3 s
                      // steps in the model (12 V, own pack, 250 Pa
                      // shut-off), 18.0 s for card 1 down to 6.1 s for
                      // card 10, timed from the race start; with NO card
                      // (the guard alone) ~5.5 s.  The steps in hole size
                      // are NOT even: thrust goes with the open area and
                      // the run time with 1 / its root, so the slow cards
                      // differ by 0.15 mm and the fast ones by 0.9.  The
                      // fan's real pressure curve is unknown, so after the
                      // first track test run the model's --fit with the
                      // times you measured: it prints this line again,
                      // re-spaced for your craft.  tfan_model.js keeps a
                      // copy (CARD_SET): change both
TF_CARD_N   = 6;      // for PART = "tfan_card" and the assembly: which
                      // card, 1 to len(TF_CARD_SET) (0 = the zero card)
TF_CARD_PLATE = 4;    // cards on one plate: 2 x 2 fills the bed
TF_CARD_COLS  = 2;    // ... and columns on it.  (10 and 5 lay the whole set
                      // out for a picture: mockup/11_thrust_cards.png)
TF_CARD_NUM = 13;     // the number on a card's face, letter height: it sits
                      // on the solid middle, over the fan's hub (asserted to
                      // fit), and faces the front with the card in
TF_CARD_NUM_HEAD = 5; // ... and on top of the head, read from above
TF_CARD_BAR_GAP = 0.12; // a 6 and a 9 get a bar under them: the head is read
TF_CARD_BAR_T   = 0.16; // from either side of the craft, and each is the
                      // other upside down.  The bar's gap below the digit
                      // and its thickness, both x the letter height (0.8 mm
                      // on the head: two lines)

// ---------------------------------------------------------------- finger guards
// The low cradles hold only the bottom third of each fan, so the blower's
// inlet and both faces of the thrust fan were open to a finger (rule 3f-i:
// a 3/8" dowel must not reach a moving blade), and a stock wire grille does
// not fit inside the cheeks.  Since 2026-12-05 each fan gets a SADDLE: a
// plate of GRID_OPEN openings (slots, as the tall cradles' windows; a
// honeycomb where the card lies on it) whose round
// lower end drops into the cradle's scallop, hung from a strap over the
// fan's top.  It goes on after the fan, straight down, and comes off the
// same way: no screws, nothing through the fan, the cradles unchanged.  Its
// weight keeps it on, as the fans' keeps them in; the scallop holds it
// sideways and the fan itself front to back.
//   blower_guard: one plate over the inlet, a strap over the blower's top
//     edge and a barb down its back.  Prints plate down.
//   tfan_guard / tfan120_guard: a plate on each face joined by the strap,
//     a U over the fan.  The front plate fills the gap the low cradle left
//     between the fan and the card, so a card now lies flat against it
//     (before, air went round the card's top and sides).  Prints strap down.
BG_T        = 4;      // blower_guard's plate: the bars are BLW_BAR wide and
                      // this deep (the tall cradle's were 7.8: stiffer, but
                      // twice the plastic).  It sits against the blower, in
                      // the back half of the cheek's scallop
BG_FIT      = 0.3;    // a plate's round end in its scallop, per side (both guards)
BG_RIM      = 1.6;    // plate left round the blower guard's slots (4 lines):
                      // the slotted circle is then the inlet's 76 + 0.2
BG_STRAP_W  = 40;     // the strap over the blower's top, centred on the inlet
BG_STRAP_T  = 2.4;    // ... and both guards' strap thickness
BG_TOP_CLR  = 1;      // strap above the blower's top: the blower sits up to
                      // 0.75 mm high on a firm foam (BLW_GASKET)
BG_HOOK     = 4;      // the barb down the blower's back: a 45 degree wedge
                      // (it prints as an overhang no steeper than that)
TG_RIM      = 1.2;    // plate left round the thrust guard's slots (3 lines):
                      // the slotted circle is 1 mm inside the fan's opening
TG_STRAP_W  = TF_BIG ? 80 : 60;   // its strap: the fan's top corners stay
                      // clear for the leads
TG_TOP_CLR  = 0.5;    // strap above the fan's top
TG_STRAP_WIN = 8;     // the strap is a frame this wide round a window (weight)

// ---------------------------------------------------------------- speed plates
// The boss goes PLATE_BOSS_T - PLATE_FLANGE_T deep into the seat.  Air
// pressure pushes the plate OUT, so the fit is what seals it: a loose plate
// leaks round its flange and the drift-test "zero" plate is not zero.
// Print the plate_test set first and adjust PLATE_FIT until a plate pushes
// in firmly by hand and stays put when the fan runs.
PLATE_FIT      = 0.1;   // bigger number = looser.  A horizontal printed
                        // bore already comes out 0.2 to 0.4 mm small.
PLATE_OD       = SOCKET_ID - PLATE_FIT;
PLATE_BOSS_T   = 6;     // 2 mm flange + 4 mm in the seat
PLATE_LEAD     = 0.6;   // chamfer on the nose of the boss
PLATE_FLANGE_D = 60;
PLATE_FLANGE_T = 2;
PLATE_TAB_W    = 26;
PLATE_TAB_H    = 20;
PLATE_TAB_Y    = 36;
PLATE_TEXT_D   = 0.6;   // number is cut INTO the back face, readable from
                        // behind the craft once the plate is in

// ---------------------------------------------------------------- nickel trays
// A bank roll of nickels is 21.6 to 22.5 mm across and 80 to 85 mm long
// with its crimped ends.  Slots are cut oversize on purpose; test them with
// the real rolls from the bank.
ROLL_D      = 21;
SLOT_ROLL_W = 23;
SLOT_ROLL_L = 86;
TRAY_WALL   = 2.4;
TRAY_FLOOR  = 2;
TRAY_WALL_H = 14;     // the rules say nothing may fall off.  Keep 12 or more.
TRAY_LIGHTEN= true;   // holes in the floor save weight; lighter floats better

// ---------------------------------------------------------------- nickel retention
// Rough plywood tracks shake cargo loose.  Rule 4j: ANYTHING falling off is
// a x0.8 construction penalty, and fallen nickels stop scoring (7f.iv).
// Rule 4g bans tape/adhesive ON the nickels; rigid snap-on retainers are
// legal.  A 22.5 mm roll tops out 8.5 mm above the 14 mm tray walls and can
// pivot an end over the wall at ~9.5 degrees of tilt; a bar whose underside
// is at RET_UNDER caps the rise at ~3 mm.  The bin's loose-20 slots are cut
// to the coin stack (SLOT_LOOSE_L) and covered by a windowed lid; dimple recesses in the
// tray/bin outer walls give the snap legs a real detent (friction-only
// clips fail a shake test).
NICKEL_D     = 21.2;   // US nickel: 21.21 x 1.95 mm
NICKEL_T     = 1.95;
ROLL_D_MAX   = 22.5;   // fattest crimped bank roll seen
SLOT_LOOSE_L = 41;     // 20 x 1.95 = 39 mm of coins + 2 play (a 50 mm slot's
                       // 11 mm of slop let the on-edge coins fan and climb).
                       // BOTH bin slots since 2026-12-05: the half roll is
                       // unwrapped, so the bin is 45.8 mm deep and fits on
                       // the centreline of either deck (BIN_POS)
RET_UNDER    = TRAY_FLOOR + ROLL_D_MAX + 0.5;  // 25.0: bar & lid underside
RET_LEG_T    = 1.6;    // snap legs; 0.7 flex over ~17 mm = ~0.6% strain, PLA-safe
RET_LEG_FIT  = 0.15;   // leg inner face off the wall outer face
RET_NUB      = 0.85;   // nub stand-off; 0.7 engagement after RET_LEG_FIT
RET_NUB_H    = 4;      // nub: 45 deg lead-in below, 80 deg hold face above
RET_DIMPLE_D = 1.05;   // recess depth in the tray/bin outer walls
RET_DIMPLE_H = 4.1;    // shrink to 3.9 if a retainer rattles vertically
RET_SNAP_Z   = 8;      // nub/dimple centre height (deck pocket rim ends at 1.5)
BAR_W        = 10;     // tray bar width (= dimple width - 0.4: locates it in Y)
BAR_T        = 2.4;    // bridge plate
BAR_LEG_END  = 4;      // legs stop this far above the tray bottom
LID_T        = 1.2;
LID_RIM_T    = 1.6;    // rims that seat on the bin wall tops
LID_LEG_W    = 12;
LID_WIN_D    = 12;     // < NICKEL_D: a nickel cannot pass a window
LID_WIN_P    = 13;     // three windows over each slot, this far apart
LID_RIM_END  = 4.4;    // the side rims stop this short of the lid's ends

// ---------------------------------------------------------------- timing stick
// Rule 3e: the dowel must be within 3 cm of the craft's front edge, and the
// front edge is the SKIRT, not the deck.  So the tower hangs out past the
// deck edge by STAND_OVERHANG.
DOWEL_D     = 6.35;   // 1/4 inch.  Many "1/4 inch" dowels are really 6.0 to
                      // 6.3 mm: measure yours, or the stick will wobble.
DOWEL_FIT   = 0.5;    // loose on purpose: a vertical printed hole comes out
                      // 0.2 to 0.3 mm small, and a true 6.35 dowel must
                      // still drop in.  The set screw takes up the slack.
TOWER_D     = 16;
TOWER_H     = 38;
STAND_X     = 46;
STAND_Y     = 36;     // the part of the base that sits on the deck
STAND_T     = 3;
STAND_OVERHANG = 12;  // dowel axis this far past the deck's front edge
STAND_NECK  = 32;     // the arm is narrower than the base where it crosses
STAND_STOP  = 4;      // the deck edge: the pocket keeps a shoulder 4 deep x
                      // 7 wide each side of it, so the stand can't slide
                      // forward off the deck (it was held by glue alone).
                      // 32 clears the +-40 deg ribs where they cross.

// ---------------------------------------------------------------- switch
// Joinfworld 20 mm round rocker, ON-OFF, two tabs (bought 2026-11-29; the
// listing says 20 A at 12 V DC).  It is made to snap into a 20 mm hole, but
// there is no bracket: it lies on its side, taped to the deck, rocker
// facing outboard, tabs inboard, and the wire runs are taped too.  Each
// comes with a red and a black 15 cm lead whose insulated receptacles push
// onto the tabs.  Only the preview and the BAL line use these, and they are
// the type's usual sizes, not measured.
SW_D        = 20;             // the round body behind the bezel ...
SW_DEPTH    = 18;             // ... this deep, along its axis (across the deck)
SW_BEZEL_D  = 23;             // the bezel: lying down, the switch rests on its rim
SW_BEZEL_T  = 2;
SW_CAP_D    = 17;             // the rocker: a disc, SW_CAP_H thick, tipped
SW_CAP_H    = 3;              // SW_ROCK degrees about its middle (drawn ON)
SW_ROCK     = 10;
SW_MARK     = 1;              // its white "I" and "O": line width
SW_TAB      = [0.8, 4.8, 8];  // its two tabs: thickness, width, length ...
SW_TAB_P    = 8;              // ... and how far apart
SW_SLEEVE   = [6, 16];        // a lead's insulated receptacle: diameter, length

// ---------------------------------------------------------------- wiring
// Nilight 50020R (bought 2026-11-29): a sealed 2-pin plug and socket, each
// on 10 cm of red and black 16 AWG.  One pair per pack, between the pack's
// leads and everything else, so a pack unplugs for impound (rule 2a) and
// for charging.  Not printed and not screwed down: the wire runs are taped
// flat, clear of both fans' inlets.  Only the preview uses these (the race
// build's wire runs are drawn; the backup prop build shows the switches
// only).  Sizes scaled off the listing photo.
CONN_SIZE   = [46, 19, 15];   // the mated pair: length, width, height
CONN_SPLIT  = 0.55;           // the socket half's share of that length; the
CONN_STEP   = 1.5;            // plug half's body is this much slimmer all round
CONN_LATCH  = [7, 14, 2];     // the latch on top, over the join
CONN_PIN    = 6;              // its two wires, this far apart ...
CONN_SEAL   = [4.5, 1.5];     // ... each in a seal: diameter, how far it shows
WIRE_D      = 2.6;            // 16 AWG with its insulation
WIRE_STEPS  = 4;              // preview smoothness: pieces per waypoint
WIRE_GAP    = 0.4;            // drawn between two wires lying side by side ...
WIRE_OFF    = 1;              // ... and between a wire and a part's edge
SPLICE      = [5, 20];        // a join's sleeve (solder and heat-shrink, or
                              // a lever connector): diameter, length
PACK_LEAD_P = 8;              // a pack's two bare leads leave its inboard
                              // end this far apart, half way up
CONN_POS    = [[66, -42],     // each pack's connector, its centre, lying
               [-76.5, 56]];  // along y (as PACK_POS: the lift fan's, then
                              // the thrust fan's).  The lift one lies behind
                              // the right-hand end of the blower's cradle,
                              // the thrust one behind its pack; both leave
                              // a lane for two wires beside the tray



/* ==========================================================================
   SHARED HELPERS
   ========================================================================== */

function vsum(v, i = 0) = i >= len(v) ? 0 : v[i] + vsum(v, i + 1);

// Concentric ring openings, GRID_OPEN wide, tied together by spokes.  About
// 67% open, against 45% for a square mesh, and a 9.5 mm rod still cannot
// get through a 6.5 mm slot.  Returns the OPENINGS (what gets cut away):
// a t-thick cutter whose top edges are chamfered GRID_CHAMF into the rings.
function grid_ring_starts(zone_d, hub_d) =
    [for (r = [hub_d / 2 + GRID_RING : GRID_OPEN + GRID_RING : zone_d / 2 - 1]) r];

module ring_slot(r1, r2, t, c) {                 // one opening, chamfered on top
    rotate_extrude()
        polygon([[r1, -EPS], [r2, -EPS], [r2, t - c],
                 [r2 + c + EPS, t + EPS], [r1 - c - EPS, t + EPS], [r1, t - c]]);
}

module ring_grid_cut(zone_d, hub_d, t) {
    c = GRID_CHAMF;
    difference() {
        for (r = grid_ring_starts(zone_d, hub_d))
            ring_slot(r, min(r + GRID_OPEN, zone_d / 2), t, c);
        for (a = [0 : 360 / GRID_SPOKES : 359])
            rotate(a) translate([0, -GRID_BAR / 2, -1])
                cube([zone_d / 2 + 2, GRID_BAR, t + 2]);
    }
}

// A disc with ring openings between hub_d and zone_d.  Everything outside
// zone_d stays solid (that is the screw rim) and everything inside hub_d
// stays solid (that is where the motor bolts on).
module grid_plate(od, zone_d, t, hub_d = 0) {
    difference() {
        cylinder(d = od, h = t);
        ring_grid_cut(zone_d, hub_d, t);
    }
}

// The cage's bellmouth, as an (r, z) profile with z = 0 on the cage's top
// face: a quarter-circle INLET_R from the bore wall (vertical tangent at the
// throat) outward, INLET_T thick, with a 45 degree underside and a vertical
// foot onto the rim right over the duct wall.
function inlet_foot_h() = sqrt(2) * (INLET_R - INLET_T) - INLET_R + INLET_T;
module inlet_lip_2d() {
    r0 = TUBE_BORE / 2;
    union() {
        intersection() {
            translate([r0 + INLET_R, 0]) circle(r = INLET_R);
            translate([r0, 0]) square([INLET_R, INLET_R]);
            translate([r0 + INLET_R, 0]) rotate(135)
                translate([INLET_R - INLET_T, -2 * INLET_R]) square([INLET_R, 4 * INLET_R]);
        }
        intersection() {                        // foot, its inner face on the arc
            translate([r0 + INLET_R, 0]) circle(r = INLET_R);
            translate([r0, -EPS]) square([INLET_T, inlet_foot_h() + 2 * EPS]);
        }
    }
}

module bore(d, h, z = 0) {
    translate([0, 0, z - EPS]) cylinder(d = d, h = h + 2 * EPS);
}

// Rounded rectangle, corner at the origin unless centred.
module rrect(size, r = 3, center = false) {
    translate(center ? [-size[0] / 2, -size[1] / 2] : [0, 0])
        offset(r = r) offset(delta = -r) square(size);
}

module raised_text(txt, size, h = 0.8) {
    linear_extrude(h)
        text(txt, size = size, halign = "center", valign = "center");
}


/* ==========================================================================
   PART 1 — FAN TUBE  (FOAM-BOARD DECK ONLY)
   The printed deck has "fan_duct" (PART 1b) instead; print this one only
   for a foam deck.  Glues over the 13 cm hole.  Prints
   flange down, no supports.  Glue it with hot glue or silicone all the way
   round the flange: air that escapes here never reaches the skirt.
   ========================================================================== */
module fan_tube() {
    shroud_od = TUBE_BORE + 2 * TUBE_WALL;

    difference() {
        union() {
            // gluing flange
            linear_extrude(FLANGE_T, convexity = 4)
                difference() {
                    circle(d = FLANGE_OD);
                    circle(d = TUBE_BORE);
                }
            // shroud
            linear_extrude(TUBE_H, convexity = 4)
                difference() {
                    circle(d = shroud_od);
                    circle(d = TUBE_BORE);
                }
            // screw lugs for the cage.  Each one sits on a thin rib with a
            // 45 degree cone under it, so it prints without an overhang and
            // without the weight of a solid column.  LUG_PHASE keeps this
            // legacy tube bolt-compatible with the re-phased cage.
            for (i = [0 : LUG_N - 1])
                rotate(LUG_PHASE + i * 360 / LUG_N) {
                    translate([LUG_R, 0, TUBE_H - LUG_H - LUG_BASE])
                        cylinder(d = LUG_D, h = LUG_H + LUG_BASE);
                    translate([LUG_R, 0, TUBE_H - LUG_H - LUG_BASE - LUG_D / 2 + EPS])
                        cylinder(d1 = 0, d2 = LUG_D, h = LUG_D / 2);
                    translate([TUBE_BORE / 2 + TUBE_WALL - EPS, -FD_RIB / 2, FLANGE_T - EPS])
                        cube([LUG_R + LUG_D / 2 - TUBE_BORE / 2 - TUBE_WALL,
                              FD_RIB, TUBE_H - LUG_H - LUG_BASE - FLANGE_T + 2 * EPS]);
                }
            // gussets, flange to shroud
            for (a = [0 : 45 : 359])
                rotate(a)
                    translate([shroud_od / 2 - EPS, 0, FLANGE_T - EPS])
                        rotate([90, 0, 0])
                            linear_extrude(FD_RIB, center = true)
                                polygon([[0, 0], [10, 0], [0, 14]]);
        }
        // cage screw holes, with an M3 nut trap in the top of each lug.
        // The cage covers the nuts so they cannot fall out, and the threads
        // are steel: the cage comes off for every propeller change without
        // wearing anything.  (Self-tapped PLA strips after a few cycles.)
        for (i = [0 : LUG_N - 1])
            rotate(LUG_PHASE + i * 360 / LUG_N)
                translate([LUG_R, 0, 0]) {
                    bore(M3_CLEAR, LUG_H + EPS, TUBE_H - LUG_H);
                    translate([0, 0, TUBE_H - NUT_T])
                        cylinder(d = NUT_AF / cos(30), h = NUT_T + EPS, $fn = 6);
                }
    }
}


/* ==========================================================================
   PART 1b — FAN DUCT  (the printed prop deck's, DUCT_SPLIT)
   The duct the propeller turns in, as one closed hoop.  It sits flat on
   the deck's smooth skin, over the guarded bore, across all four quarters,
   and screws down with 4x M4 x 10 through its ears into the deck's
   columns, like the cradles.  The cage bolts onto its six lugs exactly as
   it did onto the built-in duct.  Screw it down BEFORE the cage goes on:
   the cage's rim covers the ear screws.  Seal the joint with clear tape
   round the foot (the thrust cradle's base then sits on that tape at the
   back).  Prints foot down, no supports, no brim.
   ========================================================================== */
module fan_duct() {
    r_in  = TUBE_BORE / 2;
    r_w   = r_in + FD_WALL;
    z_lug = TUBE_H - LUG_H - LUG_BASE;          // underside of the lug pads

    difference() {
        union() {
            // foot ring and the four screw ears, flat on the deck
            linear_extrude(FD_FOOT_T, convexity = 4)
                difference() {
                    union() {
                        circle(r = fd_foot_r());
                        for (p = fd_screws()) translate(p) circle(d = FD_EAR_D);
                    }
                    circle(r = r_in);
                }
            // shroud
            linear_extrude(TUBE_H, convexity = 4)
                difference() { circle(r = r_w); circle(r = r_in); }
            // screw lugs for the cage, as fan_tube's: a pad with a 45 degree
            // cone under it, on a fin.  The fin leans out from the foot's
            // edge to the lug's, so at deck level nothing reaches past the
            // foot (tape goes round it, and the thrust cradle comes close)
            for (i = [0 : LUG_N - 1])
                rotate(LUG_PHASE + i * 360 / LUG_N) {
                    translate([LUG_R, 0, z_lug])
                        cylinder(d = LUG_D, h = LUG_H + LUG_BASE);
                    translate([LUG_R, 0, z_lug - LUG_D / 2 + EPS])
                        cylinder(d1 = 0, d2 = LUG_D, h = LUG_D / 2);
                    rotate([90, 0, 0])
                        linear_extrude(FD_RIB, center = true)
                            polygon([[r_w - EPS, FD_FOOT_T - EPS], [fd_foot_r(), FD_FOOT_T - EPS],
                                     [LUG_R + LUG_D / 2, z_lug], [LUG_R + LUG_D / 2, z_lug + EPS],
                                     [r_w - EPS, z_lug + EPS]]);
                }
        }
        // base screws: M4 clearance through the ears
        for (p = fd_screws()) translate([p[0], p[1], 0]) bore(M4_CLEAR, FD_FOOT_T);
        // cage screw holes, with an M3 nut trap in the top of each lug (see
        // fan_tube: steel threads, so the cage comes off for every
        // propeller change without wearing anything)
        for (i = [0 : LUG_N - 1])
            rotate(LUG_PHASE + i * 360 / LUG_N)
                translate([LUG_R, 0, 0]) {
                    bore(M3_CLEAR, LUG_H + EPS, TUBE_H - LUG_H);
                    translate([0, 0, TUBE_H - NUT_T])
                        cylinder(d = NUT_AF / cos(30), h = NUT_T + EPS, $fn = 6);
                }
    }
}


/* ==========================================================================
   PART 2 — FAN CAGE
   The top guard, and the thing the motor bolts to.  Prints flat, hub up.
   4 walls, 40% infill: it carries a 200 g motor that shakes.
   The two motor screws go in from underneath into counterbores, so their
   heads sit flush with the cage and nothing hangs down toward the prop.

   PART 2b — "fan_cage_hs390": the same cage with a hub for the HS390
   (two M2.5 x 5 screws, 16 mm apart).  Print the one for the motor you fly;
   the tube, the lugs and everything else are shared.
   ========================================================================== */
// The arguments describe the motor face; the defaults are the RS-550.
// vent_a is the half-angle of the vent windows: wide enough to breathe,
// narrow enough to keep a wall beside the screw counterbores.
module fan_cage(bolts = MOTOR_BOLTS, boss_d = MOTOR_BOSS_D, can_d = MOTOR_CAN_D,
                screw_d = M3_SNUG, head_d = M3_HEAD_D, head_h = M3_HEAD_H,
                vent_a = 16) {
    difference() {
        union() {
            grid_plate(CAGE_OD, CAGE_ZONE, CAGE_T, HUB_OD);
            cylinder(d = HUB_OD, h = HUB_T);
            translate([0, 0, CAGE_T - EPS])                     // bellmouth
                rotate_extrude() inlet_lip_2d();
        }
        bore(boss_d, HUB_T);                                    // boss + shaft
        for (s = [-1, 1])                                       // motor screws
            translate([s * bolts / 2, 0, 0]) {
                bore(screw_d, HUB_T);
                bore(head_d, head_h);                           // head, underneath
            }
        // windows under the motor's face vents, so it can breathe.  They sit
        // inside the motor's own footprint (the can covers them) and are
        // GRID_OPEN wide radially, so the 9.5 mm rule holds even without it.
        for (a = [45 : 90 : 359])
            rotate(a)
                linear_extrude(HUB_T + 2 * EPS, center = true)
                    intersection() {
                        difference() {
                            circle(r = min(boss_d / 2 + 2 + GRID_OPEN, can_d / 2 - 1));
                            circle(r = boss_d / 2 + 2);
                        }
                        // RS-550: +/-16 degrees keeps 3 mm of wall beside
                        // the counterbores at +/-12.5 mm.  HS390: +/-12
                        // keeps ~2 mm beside the ones at +/-8 mm.
                        polygon([[0, 0], [30 * cos(-vent_a), 30 * sin(-vent_a)],
                                 [30, 0], [30 * cos(vent_a), 30 * sin(vent_a)]]);
                    }
        for (i = [0 : LUG_N - 1])                               // onto the tube
            rotate(LUG_PHASE + i * 360 / LUG_N)
                translate([LUG_R, 0, 0]) {
                    bore(M3_CLEAR, CAGE_T);
                    bore(INLET_ACC_D, INLET_R + 1, CAGE_T);     // through the flare
                }
    }
}


module fan_cage_hs390() {
    fan_cage(HS_BOLTS, HS_BOSS_D, HS_CAN_D, M25_SNUG, M25_HEAD_D, M25_HEAD_H,
             vent_a = 12);
}


/* ==========================================================================
   PART 3 — FAN GUARD  (the one teams forget — FOAM-BOARD DECK ONLY)
   The printed deck has this grid built into its four quarters (PART 11);
   print this one only for a foam deck.  Glues to the UNDERSIDE of the
   deck, over the 13 cm hole, inside the bag.  It stops the skirt plastic
   being sucked into the propeller.  Prints flat, nubs up; glue the nub
   side towards the skirt.
   ========================================================================== */
module fan_guard() {
    grid_plate(GUARD_OD, GUARD_ZONE, GUARD_T);
    for (a = [0 : 45 : 359])                    // feet that hold the bag off
        rotate(a) translate([GRID_RING / 2 + 7 * (GRID_OPEN + GRID_RING), 0, GUARD_T - EPS])
            cylinder(d = 5, h = GUARD_NUB_H);
}


/* ==========================================================================
   PART 4 — NOZZLE
   An airtight box over the 3 x 10 cm slot.  Air from the squashed skirt comes
   up through the slot, fills the box and leaves straight backwards through a
   hole in the back wall.  The speed card / plate sets the size of that hole.
   Print flange down.

   v2 (NOZZLE_V = 2, the default): a CARD GUIDE on the back wall.  The card
   drops in from the top and bag pressure pushes it flat against the guide's
   outer plate, so the pressure makes the seal and the fit does not matter.
   No supports.  Swap cards in two seconds.

   v1 (NOZZLE_V = 1): the workshop's press-fit socket.  The seal is the fit
   of the plate's boss in the seat, so every plate must feel the same going
   in.  Needs supports everywhere (the roof of the 50 mm seat).
   ========================================================================== */
function nz_out_x() = NZ_IN_X + 2 * NZ_WALL;
function nz_out_y() = NZ_IN_Y + 2 * NZ_WALL;
function nz_wall_y() = -nz_out_y() / 2;          // outer face of the back wall
function guide_d()   = CARD_T + CARD_CLEAR + GUIDE_T; // card guide, wall to outer face

// the box itself: flange, floor, walls, roof, deck slot.  Shared by v1 and v2.
module nz_box() {
    ox = nz_out_x();
    oy = nz_out_y();
    difference() {
        union() {
            linear_extrude(NZ_FLOOR)                                   // flange + floor
                rrect([ox + 2 * NZ_FLANGE, oy + 2 * NZ_FLANGE], 4, center = true);
            translate([0, 0, NZ_FLOOR])                                // walls
                linear_extrude(NZ_IN_Z + NZ_WALL, convexity = 4)
                    difference() {
                        rrect([ox, oy], 3, center = true);
                        rrect([NZ_IN_X, NZ_IN_Y], 2, center = true);
                    }
            translate([0, 0, NZ_FLOOR + NZ_IN_Z])                      // roof
                linear_extrude(NZ_WALL) rrect([ox, oy], 3, center = true);
        }
        translate([0, 0, -EPS])                                        // the deck slot
            linear_extrude(NZ_FLOOR + 2 * EPS)
                rrect([SLOT_X, SLOT_Y], 2, center = true);
    }
}

module nozzle_v2() {
    wall_y = nz_wall_y();
    slot   = CARD_T + CARD_CLEAR;
    gw     = CARD_W + 1 + 2 * GUIDE_RAIL;       // guide outer width
    gd     = guide_d();

    difference() {
        union() {
            nz_box();
            // the card guide: a U channel on the back wall, open at the top
            translate([-gw / 2, wall_y - gd, NZ_FLOOR - EPS])
                cube([gw, gd + EPS, GUIDE_H + EPS]);
        }
        // the slot the card drops into.  Its floor is the nozzle floor.
        translate([-(CARD_W + 1) / 2, wall_y - slot, NZ_FLOOR])
            cube([CARD_W + 1, slot + EPS, GUIDE_H + 1]);
        // exit hole through the back wall and the guide's outer plate.  A
        // round horizontal hole sags at the crown and a sag on the guide
        // plate pokes into the slot and jams the card, so the top of the
        // hole is a 45 degree roof with a short flat bridge instead.
        translate([0, wall_y + NZ_WALL + EPS, SOCKET_Z]) rotate([90, 0, 0])
            linear_extrude(NZ_WALL + gd + 2 * EPS, convexity = 2)
                union() {
                    circle(d = EXIT_D);
                    t = EXIT_D / 2 * sin(45);              // 45 degree tangent point
                    polygon([[-t, t], [t, t], [t - (EXIT_D / 2 + 1 - t), EXIT_D / 2 + 1],
                             [-(t - (EXIT_D / 2 + 1 - t)), EXIT_D / 2 + 1]]);
                }
    }
}

module nozzle_v1() {
    oy        = nz_out_y();
    socket_od = SOCKET_ID + 2 * SOCKET_WALL;
    face_y    = -(oy / 2 + SOCKET_LEN);     // outer face of the socket
    wall_y    = nz_wall_y();

    difference() {
        union() {
            nz_box();
            // socket, filled solid down to the flange so its outside has no
            // overhang at all (overlaps the wall by half its thickness)
            hull() {
                translate([0, wall_y + NZ_WALL / 2, SOCKET_Z]) rotate([90, 0, 0])
                    cylinder(d = socket_od, h = SOCKET_LEN + NZ_WALL / 2);
                translate([-socket_od / 2, face_y, 0])
                    cube([socket_od, SOCKET_LEN + NZ_WALL / 2, NZ_FLOOR]);
            }
        }
        // press fit seat for the speed plate
        translate([0, face_y - EPS, SOCKET_Z]) rotate([-90, 0, 0])
            cylinder(d = SOCKET_ID + 0.2, h = SOCKET_SEAT + EPS);
        // flow hole behind the seat
        translate([0, face_y + SOCKET_SEAT, SOCKET_Z]) rotate([-90, 0, 0])
            cylinder(d = SOCKET_THRU, h = SOCKET_LEN + NZ_WALL + 2 * EPS);
    }
}

module nozzle() { if (NOZZLE_V == 2) nozzle_v2(); else nozzle_v1(); }


/* ==========================================================================
   PART 4b — THRUST FAN CRADLE  (instead of the nozzle)
   Installed coordinates: origin at the slot's centre on the deck top, +y the
   front.  The fan stands on the base's top, centred on (0, TF_Y), inlet face
   to +y, so it blows backwards.  Drawn as installed = print orientation
   (base on the bed): the plates and walls rise straight off the base, and
   the window slots are short bridges.  No supports.
   ========================================================================== */
function tf_base()     = TF_BIG ? TF_BASE_120
                       : [nz_out_x() + 2 * NZ_FLANGE, nz_out_y() + 2 * NZ_FLANGE]; // the nozzle's flange: same pocket
function tf_y_fb()     = TF_Y - TF_D / 2;                   // the fan's back (outlet) face
function tf_y_ff()     = TF_Y + TF_D / 2;                   // ... and its inlet face
function tf_y_ob()     = tf_y_fb() - TF_CLR - TF_OUT_T;     // outlet plate, back face
function tf_y_if()     = tf_y_ff() + TF_CLR + TF_IN_T;      // inlet plate, front face
function tf_y_gf()     = tf_y_if() + guide_d();             // card guide, front face
function tf_zb()       = TF_BASE - sock_d();                 // base top = fan bottom
function tf_zc()       = tf_zb() + TF_SIZE / 2;             // fan axis
function tf_zt()       = tf_zb() + TF_SIZE;                 // cradle top = guide top = fan top
function tf_x_in()     = TF_SIZE / 2 + TF_CLR;              // end walls, inside
function tf_x_out()    = tf_x_in() + TF_WALL;
function tf_win_bot()  = tf_zc() - TF_WIN_D / 2 - tf_zb();  // window bottom above the base top
function tf_card_len()  = tf_zt() - tf_zb() - tf_win_bot(); // card body: covers the whole inlet
// the fan's axis above the card's bottom edge: the low cradle's card stands
// on the base, the tall one's hangs from the guide's top
function tf_card_axis() = CRADLE_LOW ? TF_SIZE / 2 : TF_SIZE / 2 - tf_win_bot();
// the honeycomb lattice the cards' holes and tfan_guard's cells share:
// points tf_ch_pitch() apart, one on the fan's axis, a line of them straight
// up through it (so a cell's flats are level and its top prints as a short
// bridge).  (x, z) from the axis
function tf_ch_pitch() = TF_CH_MAX + TF_CH_WEB;                 // centre to centre
function tf_ch_r0()    = TF_HUB_D / 2 - TF_CH_OVER + TF_CH_MAX / 2;   // a card's innermost hole centres, at least
function tf_ch_r1()    = TF_OPEN_D / 2 + TF_CH_OVER - TF_CH_MAX / 2;  // ... and outermost, at most
function tf_ch_lattice(rmax) = let(p = tf_ch_pitch(), n = ceil(rmax / p) + 1)
    [for (i = [-n : n], j = [-n : n]) let(q = [p * cos(30) * i, p * (j + i / 2)]) if (norm(q) <= rmax) q];
// a card's holes: the lattice points over the blade annulus, and those whose
// biggest hole runs no more than TF_CH_OVER off it
function tf_ch_pts()   = [for (q = tf_ch_lattice(tf_ch_r1())) if (norm(q) >= tf_ch_r0()) q];
function tf_ch_count() = len(tf_ch_pts());
function tf_ch_area(d) = tf_ch_count() * PI * d * d / 4;        // a card's holes, mm^2 (the edge rows count whole here; tfan_model.js counts what is over the annulus)
function tf_annulus()  = PI / 4 * (TF_OPEN_D * TF_OPEN_D - TF_HUB_D * TF_HUB_D); // the blade annulus, mm^2
function tf_card_d(n) = n == 0 ? 0 : TF_CARD_SET[n - 1];           // card n's hole diameter (card 0 has none)
function tf_rail()     = (2 * tf_x_out() - (TF_CARD_W + 1)) / 2; // guide rails: the end walls' front ends
// guide face to the cage ring, at x = 0, with the base on the slot's centre
function tf_cage_gap0() = -(slot_centre()[1] + tf_y_gf()) - CAGE_OD / 2;
// the deeper of the two bases (both 64 today), so the deck's columns do not
// depend on TFAN
function tf_base_d()   = max(nz_out_y() + 2 * NZ_FLANGE, TF_BASE_120[1]);
// base's front edge to the prop deck's outermost part standing on the skin
// ahead of it, base on the slot's centre: fan_duct's foot (its ears and
// lugs are off the back), or on the legacy built-in duct the outer face of
// its back seam key
function tf_duct_r()    = DUCT_SPLIT ? fd_foot_r() : DT_DUCT_R + DT_BLOCK[1] / 2;
function tf_duct_gap0() = -(slot_centre()[1] + tf_base_d() / 2) - tf_duct_r();
// how far forward of the slot's centre the base sits: TF_FWD, less on the
// prop deck if its duct or cage ring is in the way
function tf_fwd()      = BLOWER ? TF_FWD
                       : min(TF_FWD, tf_cage_gap0() - TF_CAGE_MIN, tf_duct_gap0() - TF_DUCT_CLR);
function tf_centre_y() = slot_centre()[1] + tf_fwd();       // the base's centre, deck y
function tf_cage_gap() = tf_cage_gap0() - tf_fwd();         // ... as placed
function tf_bolt_x()   = (tf_x_out() + tf_base()[0] / 2) / 2; // base screws: mid-way across the end flange
function tf_bolts()    = [for (sx = [-1, 1], sy = [-1, 1]) [sx * tf_bolt_x(), sy * TF_BOLT_Y]]; // (x, y) on the base
// both fans' base screws, whatever TFAN says (the same sum as tf_bolt_x(),
// on each base): the 92's on the nozzle's flange, the 120's on TF_BASE_120
function tf_bolt_x_92()  = (TF_SIZE_92 / 2 + TF_CLR + TF_WALL + nz_out_x() / 2 + NZ_FLANGE) / 2;
function tf_bolt_x_120() = (TF_SIZE_120 / 2 + TF_CLR + TF_WALL + TF_BASE_120[0] / 2) / 2;
// where the deck has columns and pilots: both sets, deck coordinates
function tf_deck_bolts() = [for (bx = [tf_bolt_x_92(), tf_bolt_x_120()], sx = [-1, 1], sy = [-1, 1])
                            [sx * bx, tf_centre_y() + sy * TF_BOLT_Y]];

// vertical GRID_OPEN slots between bars `bar` wide inside a circle d, one
// bar across the middle tying them.  Slots stand up, so each one's top is a
// GRID_OPEN bridge; the cage's ring grid stood on edge would be ~40 mm
// bridges.  Slots that would only be slivers at the circle's edge are left
// out.  (The blower cradle's inlet window is the same thing.)
module slot_window_2d(d, bar) {
    pitch = GRID_OPEN + bar;
    r = d / 2;
    n = ceil(r / pitch) + 1;
    difference() {
        intersection() {
            circle(r = r);
            for (k = [-n : n]) let(x0 = k * pitch + GRID_BAR / 2)
                if (x0 >= -r + 1 && x0 + GRID_OPEN <= r - 1)
                    translate([x0, -r - 1]) square([GRID_OPEN, 2 * r + 2]);
        }
        translate([-r - 1, -GRID_BAR / 2]) square([2 * r + 2, GRID_BAR]);
    }
}

// low: tfan_cradle_low.  The same base, screws and plan, but the box is
// only TF_LOW_H tall and both faces are open: a TF_WIN_D scallop through the
// plates and the guide instead of the slotted guard windows, and solid end
// walls (too low to need lightening)
module tfan_cradle_installed(low = false) {
    zb = -sock_d();                                     // pocket floor or deck top
    y0 = tf_y_ob();                                     // the box, back face
    y1 = tf_y_gf();                                     // ... and front face
    zt = low ? tf_zb() + TF_LOW_H : tf_zt();            // the box's top
    assert(!low || (TF_LOW_H > tf_win_bot() + 10 && TF_LOW_H < TF_SIZE / 2),
           "tfan_cradle_low: TF_LOW_H has to end between the opening's bottom and the fan's axis");
    difference() {
        union() {
            translate([0, 0, zb]) linear_extrude(TF_BASE, convexity = 4)
                rrect(tf_base(), 4, center = true);
            // the box: outlet plate, end walls, inlet plate with the guide's
            // outer plate on it; base top to the cradle's top, open above.
            // Nothing inside it: the fan slides straight down
            translate([0, 0, tf_zb() - EPS])
                linear_extrude(zt - tf_zb() + EPS, convexity = 6)
                    difference() {
                        translate([-tf_x_out(), y0]) square([2 * tf_x_out(), y1 - y0]);
                        translate([-tf_x_in(), tf_y_fb() - TF_CLR])
                            square([2 * tf_x_in(), TF_D + 2 * TF_CLR]);
                    }
        }
        // the four base screws, down through the end flanges
        for (p = tf_bolts()) translate([p[0], p[1], 0]) bore(M4_CLEAR, TF_BASE + 2, zb - 1);
        // the card slot: floor at the base top, open at the top
        translate([-(TF_CARD_W + 1) / 2, tf_y_if(), tf_zb()])
            cube([TF_CARD_W + 1, CARD_T + CARD_CLEAR, zt - tf_zb() + 1]);
        // guard windows: through the outlet plate; through the inlet plate
        // and the guide's outer plate (the card is all that hangs in front
        // of the fan)
        if (low)                                        // open scallops, front and back
            translate([0, y1 + 1, tf_zc()]) rotate([90, 0, 0]) cylinder(d = TF_WIN_D, h = y1 - y0 + 2);
        else {
            translate([0, y0 + TF_OUT_T + 1, tf_zc()]) rotate([90, 0, 0])
                linear_extrude(TF_OUT_T + 2, convexity = 8) slot_window_2d(TF_WIN_D, TF_BAR);
            translate([0, y1 + 1, tf_zc()]) rotate([90, 0, 0])
                linear_extrude(y1 - (tf_y_ff() + TF_CLR) + 2, convexity = 8) slot_window_2d(TF_WIN_D, TF_BAR);
        }
        // the end walls' lightening windows: a TF_WIN_END frame stays, and
        // the guide rails (inlet plate face to the front) stay solid
        // Their tops are a 45 degree gable, not a flat bridge (it prints
        // clean with no support and no sag)
        if (!low)
        let (w = tf_y_if() - y0 - 2 * TF_WIN_END, h = tf_zt() - tf_zb() - 2 * TF_WIN_END)
        for (s = [-1, 1])
            translate([s * (tf_x_in() + TF_WALL / 2) - TF_WALL, y0 + TF_WIN_END, tf_zb() + TF_WIN_END])
                rotate([90, 0, 90]) linear_extrude(2 * TF_WALL)
                    polygon([[0, 0], [w, 0], [w, h - w / 2], [w / 2, h], [0, h - w / 2]]);
    }
}

// print orientation: as installed, base on the bed
module tfan_cradle(low = false) { translate([0, 0, sock_d()]) tfan_cradle_installed(low); }

// tfan120_adapter: the 120's base outline, TF_AD_T thick.  It screws to the
// 92's four deck columns (counterbored: those heads are under the cradle),
// and the 120's cradle screws down onto it into four self-tap pilots.
// Only for back quarters printed BEFORE 2026-12-05 (92 columns only, base
// on the slot's centre): newer decks have the 120's columns as well.
// Prints as installed, flat on the bed, counterbores up: no supports
module tfan120_adapter() {
    assert(TF_BIG, "tfan120_adapter is for the 120 mm fan");
    assert(TF_AD_T >= TF_BASE_SCREW_L - TF_BASE, "the cradle's screws come out under the adapter, into the deck");
    assert(TF_BASE_SCREW_L - (TF_AD_T - TF_AD_HEAD) >= 6, "the adapter's screws reach under 6 mm into the deck");
    assert(TF_BASE_SCREW_L - (TF_AD_T - TF_AD_HEAD) < -deck_bed_z() - sock_d() - 1, "the adapter's screws poke out under the deck");
    assert(tf_bolt_x() - tf_bolt_x_92() >= M4_TAP / 2 + TF_HEAD_D / 2 + 3, "an adapter counterbore runs into a pilot");
    difference() {
        linear_extrude(TF_AD_T, convexity = 4) rrect(tf_base(), 4, center = true);
        for (sx = [-1, 1], sy = [-1, 1]) {
            translate([sx * tf_bolt_x_92(), sy * TF_BOLT_Y, -EPS]) cylinder(d = M4_CLEAR, h = TF_AD_T + 2 * EPS);
            translate([sx * tf_bolt_x_92(), sy * TF_BOLT_Y, TF_AD_T - TF_AD_HEAD]) cylinder(d = TF_HEAD_D, h = TF_AD_HEAD + EPS);
            translate([sx * tf_bolt_x(), sy * TF_BOLT_Y, -EPS]) cylinder(d = M4_TAP, h = TF_AD_T + 2 * EPS);
        }
    }
}

// ---- tfan_guard: the thrust fan's finger guard (low cradle).  Installed
// coordinates as the cradle's.  A plate on each face, in the plane of the
// cradle's own plate: its round lower end sits in the scallop, and from the
// fan's axis up it narrows to the strap that joins the two over the fan's
// top.  Slots as the tall cradle's windows (slot_window_2d)
// The BACK plate's window is the tall cradle's (slot_window_2d).  The FRONT
// plate's is a honeycomb, GRID_OPEN across the flats, on the cards' lattice
// (tf_ch_lattice): a card lies on this plate, and each of its holes looks
// into one cell.  (Slots there would put a bar across some holes and not
// others.)  The plate hangs BG_FIT low in its scallop, so the cells are
// drawn that much above its centre and end up on the fan's axis
module tf_guard_comb_2d(d) {
    intersection() {
        circle(d = d);
        translate([0, BG_FIT]) for (q = tf_ch_lattice(d / 2 + tf_ch_pitch()))
            translate(q) circle(d = TF_CH_MAX / cos(30), $fn = 6);   // a hexagon, flats level
    }
}
module tf_guard_plate_2d(front = false) {               // (x, z), origin on the fan's axis
    d  = TF_WIN_D - 2 * BG_FIT;
    zs = tf_zt() + TG_TOP_CLR + BG_STRAP_T - tf_zc();   // the strap's top
    difference() {
        hull() {
            circle(d = d);
            translate([-TG_STRAP_W / 2, zs - 1]) square([TG_STRAP_W, 1]);
        }
        if (front) tf_guard_comb_2d(d - 2 * TG_RIM); else slot_window_2d(d - 2 * TG_RIM, TF_BAR);
    }
}
module tfan_guard_installed() {
    zs = tf_zt() + TG_TOP_CLR;                          // the strap's underside
    assert(TF_WIN_D - 2 * BG_FIT - 2 * TG_RIM >= TF_OPEN_D - 2, "tfan_guard: its slotted circle is over 1 mm inside the fan's opening");
    assert(TF_WIN_D - 2 * BG_FIT >= TF_OPEN_D + 1, "tfan_guard: its plate does not cover the fan's opening");
    assert(TG_STRAP_W <= TF_SIZE - 2 * 12, "tfan_guard: the strap covers the fan's top corners, where the leads come out");
    // the back (outlet) plate and the front (inlet) one, each as thick as
    // the cradle's plate it stands in
    translate([0, tf_y_ob() + TF_OUT_T, tf_zc()]) rotate([90, 0, 0])
        linear_extrude(TF_OUT_T, convexity = 10) tf_guard_plate_2d();
    translate([0, tf_y_if(), tf_zc()]) rotate([90, 0, 0])
        linear_extrude(TF_IN_T, convexity = 10) tf_guard_plate_2d(front = true);
    // the strap: a frame over the fan's top
    translate([0, 0, zs]) linear_extrude(BG_STRAP_T, convexity = 4) difference() {
        translate([-TG_STRAP_W / 2, tf_y_ob()]) square([TG_STRAP_W, tf_y_if() - tf_y_ob()]);
        translate([-TG_STRAP_W / 2 + TG_STRAP_WIN, tf_y_ob() + TG_STRAP_WIN])
            square([TG_STRAP_W - 2 * TG_STRAP_WIN, tf_y_if() - tf_y_ob() - 2 * TG_STRAP_WIN]);
    }
}
// print orientation: upside down, the strap on the bed, both plates
// standing.  The slots stand up (their ends are GRID_OPEN bridges, as in
// the tall cradle) and each honeycomb cell's top is a 3.75 mm bridge;
// nothing overhangs: no supports
module tfan_guard() {
    translate([0, (tf_y_ob() + tf_y_if()) / 2, tf_zt() + TG_TOP_CLR + BG_STRAP_T]) rotate([180, 0, 0])
        tfan_guard_installed();
}

// the deck's side of the base screws (installed coordinates, deck top
// z = 0): a column from the bed to the skin under each, and a self-tap
// pilot down it through the skin, stopping 1 mm above the bed.  Both fans'
// sets (tf_deck_bolts()): the cradle in use covers its own four, and the
// other four are blind 3.4 mm holes in the skin, closed underneath
module tf_deck_cols() {
    zb = deck_bed_z();
    for (p = tf_deck_bolts())
        translate([p[0], p[1], zb]) cylinder(d = TF_COL_D, h = 0.01 - DECK_SKIN - zb);
}
module tf_deck_pilots() {
    for (p = tf_deck_bolts())
        translate([p[0], p[1], deck_bed_z() + 1]) cylinder(d = M4_TAP, h = -deck_bed_z() + 1);
}

// the fan itself, for the assembly preview: frame, opening, holes, hub.
// Origin at the bottom centre of its frame, axis along y
module tfan_body() {
    difference() {
        translate([-TF_SIZE / 2, -TF_D / 2, 0]) cube([TF_SIZE, TF_D, TF_SIZE]);
        translate([0, -TF_D / 2 - 1, TF_SIZE / 2]) rotate([-90, 0, 0])
            cylinder(d = TF_OPEN_D, h = TF_D + 2);
        for (sx = [-1, 1], sz = [-1, 1])
            translate([sx * TF_HOLE_P / 2, -TF_D / 2 - 1, TF_SIZE / 2 + sz * TF_HOLE_P / 2])
                rotate([-90, 0, 0]) cylinder(d = TF_HOLE_D, h = TF_D + 2);
    }
    translate([0, -TF_D / 2 + 4, TF_SIZE / 2]) rotate([-90, 0, 0]) cylinder(d = TF_HUB_D, h = TF_D - 8);
}

// a swiss-cheese throttle card: a plate that covers the whole inlet, with
// the speed cards' T head on top and d mm holes over the blade annulus, on
// the guard's honeycomb lattice (tf_ch_*: the same centres on every card).
// n is the card's number and d = TF_CARD_SET[n - 1]; card 0 has no holes: it
// shuts the inlet (the drift test).  Prints lying on its back, head sticking
// up, no supports.
// The NUMBER is on it twice, both the right way round on the print (the
// old cards' was a mirror image): big, cut PLATE_TEXT_D into the face that
// is UP on the bed, in the solid middle over the fan's hub (that face looks
// forward with the card in); and small in the top of the head, read from
// above with the head's overhang towards you
// a card's number, centred on the origin, with the bar under a 6 or a 9
function tf_num_bar(lab) = lab == "6" || lab == "9";
function tf_num_bar_h(lab, size) = tf_num_bar(lab) ? (TF_CARD_BAR_GAP + TF_CARD_BAR_T) * size : 0;  // what the bar adds below
module tf_card_num_2d(lab, size) {
    up = tf_num_bar_h(lab, size) / 2;                    // digit and bar are centred together
    translate([0, up]) text(lab, size = size, font = DECK_LABEL_FONT, halign = "center", valign = "center");
    if (tf_num_bar(lab))
        translate([-0.35 * size, up - size / 2 - tf_num_bar_h(lab, size)]) square([0.7 * size, TF_CARD_BAR_T * size]);
}
module tfan_card_holes_2d(d) {
    for (q = tf_ch_pts()) translate(q) circle(d = d);
}
module tfan_card(n = TF_CARD_N) {
    assert(n == floor(n) && n >= 0 && n <= len(TF_CARD_SET), str("There is no card ", n, ": cards are 1 to ", len(TF_CARD_SET), ", or 0"));
    assert(n < 2 || TF_CARD_SET[n - 1] > TF_CARD_SET[n - 2],
           str("TF_CARD_SET: card ", n, "'s holes are not bigger than card ", n - 1, "'s (a bigger number has to be faster)"));
    L   = tf_card_len();
    d   = tf_card_d(n);
    lab = str(n);
    hw  = TF_CARD_W + CARD_HEAD_W - CARD_W;              // the head overhangs as the speed cards' do
    num_r = norm([len(lab) * TF_CARD_NUM * DECK_LABEL_ASPECT, TF_CARD_NUM + tf_num_bar_h(lab, TF_CARD_NUM)]) / 2;   // the number's half diagonal, at most
    assert(TF_CARD_NUM_HEAD + tf_num_bar_h(lab, TF_CARD_NUM_HEAD) + 1 <= CARD_HEAD_D, "the head's number (and its bar) does not fit on the head");
    assert(TF_CH_MAX <= GRID_OPEN, "TF_CH_MAX above GRID_OPEN: a card would no longer stop the 3/8 inch dowel");
    assert(d == 0 || (d >= TF_CH_MIN && d <= TF_CH_MAX),
           str("Card ", lab, ": ", d, " mm holes; they have to be ", TF_CH_MIN, " to ", TF_CH_MAX, " mm (or 0)"));
    assert(tf_ch_count() >= 12, "no room for TF_CH_MAX holes between the hub and the rim");
    // the outer holes keep TF_CH_WEB of plastic to the card's sides and its
    // foot; at the top the head carries on above the body, so there they
    // only have to stay out of the head
    assert(max([for (q = tf_ch_pts()) abs(q[0])]) + TF_CH_MAX / 2 + TF_CH_WEB <= TF_CARD_W / 2
           && max([for (q = tf_ch_pts()) abs(q[1])]) + TF_CH_MAX / 2 + TF_CH_WEB <= tf_card_axis(),
           "the outer holes run within TF_CH_WEB of the card's edge");
    assert(max([for (q = tf_ch_pts()) abs(q[1])]) + TF_CH_MAX / 2 <= L - tf_card_axis(), "the top holes cut into the card's head");
    assert(num_r + 1 <= min([for (q = tf_ch_pts()) norm(q)]) - TF_CH_MAX / 2,
           str("Card ", lab, ": a ", TF_CARD_NUM, " mm number does not fit inside the inner ring of holes"));
    difference() {
        union() {
            linear_extrude(CARD_T) rrect([TF_CARD_W, L + EPS], 2);
            translate([(TF_CARD_W - hw) / 2, L, 0]) cube([hw, CARD_HEAD_H, CARD_HEAD_D]);
        }
        if (d > 0)
            translate([TF_CARD_W / 2, tf_card_axis(), -EPS]) linear_extrude(CARD_T + 2 * EPS, convexity = 10)
                tfan_card_holes_2d(d);
        // the number on the face (print: seen from above, so drawn as is)
        translate([TF_CARD_W / 2, tf_card_axis(), CARD_T - PLATE_TEXT_D]) linear_extrude(PLATE_TEXT_D + EPS)
            tf_card_num_2d(lab, TF_CARD_NUM);
        // ... and in the top of the head.  That face looks along +y: seen
        // from outside, +x runs to the LEFT, so the text is mirrored in x to
        // read the right way round
        translate([TF_CARD_W / 2, L + CARD_HEAD_H + EPS, CARD_HEAD_D / 2])
            rotate([90, 0, 0]) linear_extrude(PLATE_TEXT_D + EPS) mirror([1, 0, 0])
                tf_card_num_2d(lab, TF_CARD_NUM_HEAD);
    }
}

// a plate of them: two columns, two rows (four fill the bed).  Plate 0 is
// cards 1 to 4, plate 1 cards 5 to 8, plate 2 the rest
module tfan_cards(plate = 0) {
    hw = TF_CARD_W + CARD_HEAD_W - CARD_W;
    n0 = plate * TF_CARD_PLATE + 1;
    n1 = min(len(TF_CARD_SET), n0 + TF_CARD_PLATE - 1);
    assert(n1 >= n0, str("tfan_cards: plate ", plate, " is empty (", len(TF_CARD_SET), " cards, ", TF_CARD_PLATE, " a plate)"));
    assert(len(TF_CARD_SET) <= 3 * TF_CARD_PLATE, "TF_CARD_SET has more cards than the three plates (tfan_cards, _b, _c) hold");
    for (n = [n0 : n1]) let (i = n - n0)
        translate([(i % TF_CARD_COLS) * (hw + 6), -floor(i / TF_CARD_COLS) * (tf_card_len() + CARD_HEAD_H + 6), 0]) tfan_card(n);
}


/* ==========================================================================
   PART 5a — SPEED CARD  (for nozzle v2)
   A flat card with the hole in it and a T head on top.  The head is the
   datum: it sits on top of the guide, so every card hangs at the same height
   and the hole is always inside the 44 mm exit.  Pressure presses the card
   against the guide's outer plate; the head covers the mouth of the slot.
   Prints lying on its face, head sticking up, no supports.  The number is
   cut into the top of the head so it reads while the card is in.
   ========================================================================== */
module card(hole_d = 22, label = "12") {
    body_h = GUIDE_H - 0.5;                              // never bottoms out
    hole_y = body_h - (NZ_FLOOR + GUIDE_H - SOCKET_Z);   // hole on the exit axis
    size   = (len(label) > 2) ? 4 : 5;
    assert(hole_d <= EXIT_D - 4,
           str("Card ", label, " needs a ", hole_d,
               " mm hole, bigger than the exit.  Raise EXIT_D."));
    difference() {
        union() {
            linear_extrude(CARD_T) rrect([CARD_W, body_h + EPS], 2, center = false);
            translate([(CARD_W - CARD_HEAD_W) / 2, body_h, 0])      // the head
                cube([CARD_HEAD_W, CARD_HEAD_H, CARD_HEAD_D]);
        }
        if (hole_d > 0)
            translate([CARD_W / 2, hole_y, 0]) bore(hole_d, CARD_T);
        // the number, cut into the top face of the head
        translate([CARD_W / 2, body_h + CARD_HEAD_H + EPS, CARD_HEAD_D / 2])
            rotate([90, 0, 0])
                linear_extrude(PLATE_TEXT_D + EPS)
                    text(label, size = size, halign = "center", valign = "center");
    }
}


/* ==========================================================================
   PART 5 — SPEED PLATES
   Big hole = more air = faster.  Small hole = slower.
   The flange stops the plate going in too far and gives you something to pull
   on; the tab carries the number.  Prints flange down, number up, no supports.
   ========================================================================== */
// Tenths of a millimetre: a whole millimetre is 7% of the slow plates'
// hole, about 1.4 s at 18 s, and 17 s and 17.5 s would print the same.
function plate_hole(t) = round(10 * MAGIC / t) / 10;
function plate_label(t) = (t == floor(t)) ? str(floor(t)) : str(t);

module plate_flange_2d() {
    hull() {
        circle(d = PLATE_FLANGE_D);
        translate([0, PLATE_TAB_Y]) rrect([PLATE_TAB_W, PLATE_TAB_H], 4, center = true);
    }
}

module speed_plate(hole_d = 22, label = "12") {
    size = (len(label) > 2) ? 6 : 10;
    assert(hole_d <= SOCKET_THRU - 4,
           str("Plate ", label, " needs a ", hole_d,
               " mm hole, bigger than the nozzle lets through.  Raise SOCKET_THRU."));
    difference() {
        union() {
            linear_extrude(PLATE_FLANGE_T) plate_flange_2d();
            cylinder(d = PLATE_OD, h = PLATE_BOSS_T - PLATE_LEAD);
            translate([0, 0, PLATE_BOSS_T - PLATE_LEAD - EPS])            // lead-in
                cylinder(d1 = PLATE_OD, d2 = PLATE_OD - 2 * PLATE_LEAD,
                         h = PLATE_LEAD + EPS);
        }
        if (hole_d > 0) bore(hole_d, PLATE_BOSS_T);
        // the number, mirrored and cut into the bed face
        translate([0, PLATE_TAB_Y, -EPS])
            linear_extrude(PLATE_TEXT_D + EPS)
                mirror([1, 0])
                    text(label, size = size, halign = "center", valign = "center");
    }
}

// One orifice part of whichever kind the nozzle takes.
module orifice(hole_d, label) {
    if (NOZZLE_V == 2) card(hole_d, label); else speed_plate(hole_d, label);
}

// Lay a list of target times out on the bed (2 columns of cards or 3 of
// plates fit a 220 mm bed).
module orifice_set(times) {
    cols    = (NOZZLE_V == 2) ? 2 : 3;
    pitch_x = (NOZZLE_V == 2) ? CARD_HEAD_W + 6 : PLATE_FLANGE_D + 6;
    pitch_y = (NOZZLE_V == 2) ? GUIDE_H + CARD_HEAD_H + 6
                              : PLATE_FLANGE_D / 2 + PLATE_TAB_Y + PLATE_TAB_H / 2 + 6;
    for (i = [0 : len(times) - 1])
        translate([(i % cols) * pitch_x, -floor(i / cols) * pitch_y, 0])
            orifice(plate_hole(times[i]), plate_label(times[i]));
}

// Step 8b: time these three, then work out your magic number.
module orifice_test() {
    cols    = (NOZZLE_V == 2) ? 2 : 3;
    pitch_x = (NOZZLE_V == 2) ? CARD_HEAD_W + 6 : PLATE_FLANGE_D + 6;
    pitch_y = (NOZZLE_V == 2) ? GUIDE_H + CARD_HEAD_H + 6 : PLATE_FLANGE_D + PLATE_TAB_Y;
    for (i = [0 : 2])
        translate([(i % cols) * pitch_x, -floor(i / cols) * pitch_y, 0])
            orifice([15, 22, 30][i], str([15, 22, 30][i], "mm"));
}


/* ==========================================================================
   PART 7 — NICKEL TRAY   (print TWO; they are symmetrical)
   The rules forbid tape and glue on the nickels and forbid opening the rolls,
   so the walls — and the snap-on retainers below — hold the cargo on.
   ========================================================================== */
// the detent recesses in a tray's or bin's +/-X outer walls that the snap
// legs click into.  Friction-only clips fail a shake test; this is a real
// mechanical catch.  Square top edge = the hold face (a 1 mm internal
// ceiling prints fine); 45-degree chamfer below eases the click.  The
// recess width also locates the retainer in Y, +/-0.2.
module ret_dimples(ox, w = BAR_W + 0.4) {
    for (s = [-1, 1])
        translate([s * ox / 2, 0, RET_SNAP_Z])
            scale([s, 1, 1])                       // local +x points outward
                rotate([90, 0, 0])
                    linear_extrude(w, center = true, convexity = 2)
                        polygon([[ EPS,            RET_DIMPLE_H / 2],
                                 [-RET_DIMPLE_D,   RET_DIMPLE_H / 2],
                                 [-RET_DIMPLE_D,  -RET_DIMPLE_H / 2],
                                 [ EPS,           -RET_DIMPLE_H / 2 - RET_DIMPLE_D]]);
}

// one snap leg with its nub, as a 2D profile: x across the part, y = the
// INSTALLED height.  The caller extrudes it to width.  Leg tip: 45-degree
// lead-in on the inner edge (rides over the wall), 1.5 mm pry flare on the
// outer (thumbnail removal).  Nub: 45-degree lead-in below; the hold face
// above defaults near-square — vertical shake cannot cam it open, a
// deliberate pry can.  That default suits parts printed on their side
// (tray_bar).  A part printed legs-UP must pass hold = RET_NUB: its hold
// face becomes an underside, and anything steeper than 45 degrees there
// is a one-layer overhang that droops into spaghetti.  `t` thins the leg
// for parts whose snap flex runs across layer adhesion (bin_lid).
module ret_leg_2d(xi, z_tip, z_top, hold = 0.15, t = RET_LEG_T) {
    xo = xi + t;
    polygon([[xi + 0.6, z_tip], [xo + 1.5, z_tip], [xo, z_tip + 3],
             [xo, z_top], [xi, z_top], [xi, z_tip + 0.6]]);
    polygon([[xi + EPS,     RET_SNAP_Z - RET_NUB_H / 2],
             [xi - RET_NUB, RET_SNAP_Z - RET_NUB_H / 2 + RET_NUB],
             [xi - RET_NUB, RET_SNAP_Z + RET_NUB_H / 2 - hold],
             [xi + EPS,     RET_SNAP_Z + RET_NUB_H / 2]]);
}

module nickel_tray() {
    ox = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;
    oy = SLOT_ROLL_L + 2 * TRAY_WALL;
    h  = TRAY_FLOOR + TRAY_WALL_H;

    difference() {
        linear_extrude(h) rrect([ox, oy], 3, center = true);

        for (s = [-1, 1]) {
            // the roll slot
            translate([s * (SLOT_ROLL_W + TRAY_WALL) / 2, 0, TRAY_FLOOR])
                linear_extrude(TRAY_WALL_H + EPS)
                    rrect([SLOT_ROLL_W, SLOT_ROLL_L], 2, center = true);
            // floor holes: every gram off the craft is a gram the fan can lift
            if (TRAY_LIGHTEN)
                for (k = [-1, 0, 1])
                    translate([s * (SLOT_ROLL_W + TRAY_WALL) / 2, k * 26, 0])
                        bore(12, TRAY_FLOOR);
            // finger notches in the end walls, so you can lift a roll out
            for (e = [-1, 1])
                translate([s * (SLOT_ROLL_W + TRAY_WALL) / 2, e * oy / 2,
                           TRAY_FLOOR + TRAY_WALL_H])
                    rotate([90, 0, 0])
                        cylinder(d = 14, h = 2 * TRAY_WALL + 2 * EPS, center = true);
        }
        ret_dimples(ox);
    }
}


/* ==========================================================================
   PART 7b — TRAY BAR   (print TWO, one per tray, plus a spare)
   A 22.5 mm roll stands 8.5 mm proud of the 14 mm tray walls: pivoting
   about one end, the rising end clears the wall at ~9.5 degrees of tilt.
   This bar snaps across the tray at mid-span with its underside at
   RET_UNDER, capping the rise at ~3 mm — the roll cannot get out, and the
   end-wall finger notches stay clear (pop the bar, lift rolls as before).
   Drawn in PRINT orientation: lying on its side, layers through the legs,
   so snap flex loads the plastic in-plane, not across layer adhesion.
   ========================================================================== */
module tray_bar() {
    ox = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;      // the tray's outer width
    xi = ox / 2 + RET_LEG_FIT;                 // leg inner face
    xo = xi + RET_LEG_T;
    linear_extrude(BAR_W, convexity = 4) {
        translate([-xo, RET_UNDER]) square([2 * xo, BAR_T]);   // bridge plate
        for (s = [-1, 1]) scale([s, 1])
            ret_leg_2d(xi, BAR_LEG_END, RET_UNDER + EPS);
    }
}


/* ==========================================================================
   PART 8 — COIN BIN
   Two slots, each for 20 loose nickels standing on edge (the fifth roll,
   unwrapped).  Both are cut to the coin stack (SLOT_LOOSE_L): a 50 mm slot
   left 11 mm of slop for the coins to fan and climb in.  Until 2026-12-05
   one slot was 50 mm for a half roll still in its paper; at 45.8 mm deep
   the bin now fits between the stand and the lift fan on the centreline of
   BOTH decks, where its 40 nickels balance the thrust fan (BIN_POS).
   bin_lid below closes the top.
   ========================================================================== */
module coin_bin() {
    ox = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;
    oy = bin_size()[1];
    h  = TRAY_FLOOR + TRAY_WALL_H;
    labels = ["20", "20"];

    difference() {
        union() {
            linear_extrude(h) rrect([ox, oy], 3, center = true);
            for (i = [0, 1])
                translate([(i == 0 ? -1 : 1) * (SLOT_ROLL_W + TRAY_WALL) / 2,
                           -oy / 2 + EPS, h - 7])
                    rotate([90, 0, 0]) raised_text(labels[i], 6, 0.8);
        }
        for (s = [-1, 1])
            translate([s * (SLOT_ROLL_W + TRAY_WALL) / 2, 0, TRAY_FLOOR])
                linear_extrude(TRAY_WALL_H + EPS)
                    rrect([SLOT_ROLL_W, SLOT_LOOSE_L], 2, center = true);
        // floor bores like the trays': every gram off is lift margin.  A
        // 21.2 mm coin on edge spans a 10 mm hole with its contact points
        // 10 mm apart — stable.  The bin pocket floor is solid underneath.
        if (TRAY_LIGHTEN)
            for (s = [-1, 1], k = [-1, 1])
                translate([s * (SLOT_ROLL_W + TRAY_WALL) / 2, k * 12, 0])
                    bore(10, TRAY_FLOOR);
        ret_dimples(ox, LID_LEG_W + 0.4);
    }
}


/* ==========================================================================
   PART 8b — BIN LID   (print ONE, plus a spare)
   A snap-on windowed lid over both bin slots: coins stand on edge under a
   ceiling at RET_UNDER with ~1 mm of headroom, so nothing can flip, fan or
   jump.  The six 12 mm windows are smaller than a nickel, so the event
   supervisor counts the cargo through them — or pops the lid in two
   seconds.  Rims seat on the wall tops (no rock); the dimples hold it.
   bin_lid() is the PRINT orientation: plate on the bed, legs up (the
   fan_guard flip).  bin_lid_installed() is what the assembly shows.
   ========================================================================== */
module bin_lid_installed() {
    ox  = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;
    oy  = bin_size()[1];
    xi  = ox / 2 + RET_LEG_FIT;
    xo  = xi + RET_LEG_T;
    top = RET_UNDER + LID_T;
    wx  = (SLOT_ROLL_W + TRAY_WALL) / 2;        // slot centres, +/-12.7

    difference() {
        union() {
            // plate
            translate([0, 0, RET_UNDER])
                linear_extrude(LID_T) rrect([2 * xo, oy], 3, center = true);
            // side rims, centred over the 2.4 mm side walls
            for (s = [-1, 1])
                translate([s * (ox / 2 - TRAY_WALL / 2) - LID_RIM_T / 2,
                           -oy / 2 + LID_RIM_END, RET_UNDER - 9])
                    cube([LID_RIM_T, oy - 2 * LID_RIM_END, 9 + EPS]);
            // end tabs on the end-wall tops
            for (e = [-1, 1])
                translate([-6, e * (oy / 2 - TRAY_WALL / 2) - LID_RIM_T / 2,
                           RET_UNDER - 9])
                    cube([12, LID_RIM_T, 9 + EPS]);
            // snap legs.  Printed legs-up, so (a) the nub hold face is cut
            // at 45 degrees (hold = RET_NUB) — near-square would be an
            // unprintable one-layer overhang; the dimple ceiling still
            // stops it with ~0.2 mm free play — and (b) the legs are
            // thinned to 1.2 with a root gusset: their flex runs ACROSS
            // layer adhesion, unlike the on-side tray_bar, so this cuts
            // strain to ~0.44% and braces the sharp plate corner where
            // the bending moment peaks
            for (s = [-1, 1])
                scale([s, 1, 1]) rotate([90, 0, 0])
                    linear_extrude(LID_LEG_W, center = true, convexity = 4) {
                        ret_leg_2d(xi, 5.5, RET_UNDER + EPS, RET_NUB, 1.2);
                        polygon([[xi + EPS, RET_UNDER + EPS],
                                 [xi - 2,   RET_UNDER + EPS],
                                 [xi + EPS, RET_UNDER - 2]]);
                    }
        }
        // windows: none passes a nickel, all show the cargo
        // (no labels on the lid now that both slots hold 20: the bin's
        // front wall says so, and a label no longer fits beside the windows)
        for (s = [-1, 1], yy = [-LID_WIN_P, 0, LID_WIN_P])
            translate([s * wx, yy]) bore(LID_WIN_D, LID_T, RET_UNDER);
    }
}

module bin_lid() {
    // rotate, NOT mirror: a mirrored model prints the ENANTIOMER — a part
    // that can never be flipped back into the designed shape, with its
    // labels mirror-imaged however you turn it.  rotate([180,0,0]) negates
    // z just the same but is a rigid motion, and it lands the engraving on
    // the bed face already mirror-imaged, which the flip onto the bin undoes.
    translate([0, 0, RET_UNDER + LID_T]) rotate([180, 0, 0]) bin_lid_installed();
}


/* ==========================================================================
   PART 9 — TIMING STICK STAND
   The dowel has to stand dead straight at the very front of the craft, with
   nothing on the craft in front of it.  The base glues to the deck top,
   its wide plate 4 mm short of the deck edge (with DECK_SOCKETS it sits in
   a pocket whose shoulders stop it sliding forward); the narrower arm with the tower hangs out over the skirt.  All the bracing points backwards.  Prints base down, no supports.
   ========================================================================== */
// +Y is the front, same as the deck.  y = STAND_Y / 2 is the deck edge.
function stand_tower_y() = STAND_Y / 2 + STAND_OVERHANG;

// base outline: the full-width plate stops STAND_STOP short of the deck
// edge, and a STAND_NECK wide arm runs on out to the tower.  The pocket is
// this same outline, so the deck keeps a shoulder each side of the neck.
module stand_base_2d() {
    arm = STAND_OVERHANG + TOWER_D / 2;
    y0  = -STAND_Y / 2;
    y1  = STAND_Y / 2 - STAND_STOP;               // end of the wide plate
    translate([0, (y0 + y1) / 2]) rrect([STAND_X, y1 - y0], 4, center = true);
    translate([0, (y1 - 6 + STAND_Y / 2 + arm) / 2])
        rrect([STAND_NECK, STAND_Y / 2 + arm - (y1 - 6)], 4, center = true);
}

module stick_stand() {
    ty  = stand_tower_y();

    difference() {
        union() {
            linear_extrude(STAND_T) stand_base_2d();
            translate([0, ty, 0]) cylinder(d = TOWER_D, h = TOWER_H);
            // three ribs, all pointing backwards (-Y)
            for (a = [-40, 0, 40])
                translate([0, ty, STAND_T - EPS]) rotate([0, 0, a])
                    rotate([90, 0, 90])
                        linear_extrude(2.4, center = true)
                            polygon([[0, 0], [-24, 0], [0, TOWER_H - STAND_T - 4]]);
        }
        translate([0, ty, 0])
            bore(DOWEL_D + DOWEL_FIT, TOWER_H, 1.5);
        // M3 set screw from the back, self-tapped: "1/4 inch" dowels run
        // from 6.0 to 6.35 mm and the stick must not wobble 24 cm up.
        // M3_TAP_H, not M3_TAP: this hole is horizontal in the print and
        // comes out 0.3-0.4 small; at 2.6 it printed below the M3 minor
        // diameter and the screw reamed solid plastic (tower crack risk)
        translate([0, ty, TOWER_H - 8]) rotate([90, 0, 0])
            cylinder(d = M3_TAP_H, h = TOWER_D);
    }
}


/* ==========================================================================
   WEAR PAD
   Prints flat.  Duct-tape it to the outside centre of the bag, chamfered
   side towards the track, then cut the air holes round it with
   skirt_hole_template.pdf (two for the blower, six for the propeller).
   ========================================================================== */
module wear_pad() {
    cylinder(d1 = WEAR_PAD_D - 2 * WEAR_PAD_CH, d2 = WEAR_PAD_D, h = WEAR_PAD_CH + EPS);
    translate([0, 0, WEAR_PAD_CH]) cylinder(d = WEAR_PAD_D, h = WEAR_PAD_T - WEAR_PAD_CH);
}


/* ==========================================================================
   SKIRT CENTRE POSTS, PAD AND HOLE GAUGE  (the tied centre, blower deck)
   skirt_pad: flat face on the bed (it goes against the sheet), bosses up
   (towards the track).  skirt_gauge: flat.  Fold the cut sheet to find its
   centre, lay the pad there with the arrow to the front and poke the four
   holes.  Drop the gauge over the centre peg and each boss or disc in turn
   and trace the air holes.  Then screw the pad through the sheet into the
   quarters' four pillars (skp_deck_add) with M4 x 10 and tape the sheet to
   the lip (SKPAD_GLIDE, off: untested pockets for PTFE furniture glides).  skirt_posts (four posts, foot on the bed) only stand in for a
   pillar on a quarter printed without one.
   ========================================================================== */
// one post, standing on its foot; the slot's floor sits on the ribs' edge
module skirt_post() {
    h = skp_h();
    zs = h - SKP_SLOT_D;                                 // slot floor
    zh = zs - SKP_NECK;                                  // head starts
    flare = (SKP_HEAD_D - SKP_SHAFT_D) / 2;              // 45 degrees: no support
    w = SKP_SLOT_W;
    c = SKP_SLOT_IN;
    assert(SKP_SLOT_W > DECK_RIB_W, "skirt_post: the slot is narrower than a rib");
    assert(SKP_SLOT_D < DECK_RIB_H, "skirt_post: the slot is deeper than the ribs");
    assert(SKP_SCREW_L - SKPAD_FLOOR >= 6, "skirt_post: under 6 mm of thread in the post");
    assert(SKP_PILOT >= SKP_SCREW_L + 1 && SKP_PILOT + 1 < zh, "skirt_post: the pilot is short of the screw or reaches the slot");
    assert(BLOWER, "skirt_post: laid out on the blower deck's ribs only");
    // clear of the cradle's screw columns and of the port's wall
    assert(min([for (p = skp_nodes(), e = blw_ears()) norm(p - e)])
           >= (SKP_HEAD_D + BLW_COL_D) / 2 + 2, "skirt_post: a head meets a deck screw column");
    assert(min([for (p = skp_nodes()) abs(p[1] - BLW_Y)]) - SKP_HEAD_D / 2
           >= blw_pd() / 2 + BLW_WALL + 2, "skirt_post: a head meets the port's wall");
    difference() {
        union() {
            cylinder(d = SKP_FOOT_D, h = SKP_FOOT_T);
            cylinder(d = SKP_SHAFT_D, h = zh);
            translate([0, 0, zh - flare]) cylinder(d1 = SKP_SHAFT_D, d2 = SKP_HEAD_D, h = flare);
            translate([0, 0, zh]) cylinder(d = SKP_HEAD_D, h = h - zh);
        }
        // the star slot: the deck's three rib directions, mouth chamfered
        // (the profile is across the rib, extruded along it: +90 puts a = 0 on x)
        for (a = [0, 60, 120]) rotate(a + 90) translate([0, 0, zs]) rotate([90, 0, 0])
            linear_extrude(SKP_HEAD_D + 2, center = true)
                polygon([[-w / 2, 0], [w / 2, 0], [w / 2, SKP_SLOT_D - c],
                         [w / 2 + c, SKP_SLOT_D + EPS], [-w / 2 - c, SKP_SLOT_D + EPS],
                         [-w / 2, SKP_SLOT_D - c]]);
        // the pad's screw, self-tapped up through the foot
        translate([0, 0, -EPS]) cylinder(d = M4_TAP, h = SKP_PILOT + EPS);
    }
}

module skirt_posts() {
    s = SKP_FOOT_D + SKP_GAP;
    for (i = [0, 1], j = [0, 1]) translate([(i - 0.5) * s, (j - 0.5) * s]) skirt_post();
}

// the pad: wear_pad's disc with a boss over each post, a centre peg, and an
// index disc on every air hole's radius that has no boss
module skirt_pad() {
    bh = skpad_boss_h();
    bd = skpad_boss_d();
    assert(skp_r() + SKP_FOOT_D / 2 < WEAR_PAD_D / 2, "skirt_pad: a post's foot is off the pad");
    assert(SK_HOLE_R - SK_HOLE_D / 2 >= WEAR_PAD_D / 2 + 5, "skirt_pad: an air hole is under the pad's tape");
    assert(SKPAD_IDX_H < bh, "skirt_pad: the index discs would touch the floor before the bosses");
    assert(skp_r() + bd / 2 <= WEAR_PAD_D / 2 - SKPAD_TAPE_BAND,
           "skirt_pad: a boss runs into the rim tape (GLIDE_D too big?)");
    assert(skpad_feet() <= SKPAD_FLY_CLR - SKPAD_FLY_MIN,
           "skirt_pad: the feet eat the pad's flight gap (GLIDE_T, SKPAD_HEAD_H)");
    assert(!SKPAD_GLIDE || GLIDE_D >= SKPAD_HEAD_D + 2 * 3,
           "skirt_pad: under 3 mm of glide adhesive round the counterbore");
    assert(min([for (a = sk_hole_angles(), p = skp_nodes())
                sk_on_post(a) ? 1000 : norm(skp_r() * [cos(a), sin(a)] - p)]) >= bd + 1,
           "skirt_pad: an index disc meets a boss (SK_HOLE_N)");
    echo(str("SKPAD: feet ", skpad_feet(), " mm below the flat pad, flight gap left ",
             SKPAD_FLY_CLR - skpad_feet(), " mm of ", SKPAD_FLY_CLR,
             SKPAD_GLIDE ? str("; Ø", GLIDE_D, " glide in a ", GLIDE_SEAT, " mm pocket, boss Ø", bd) : ""));
    difference() {
        union() {
            cylinder(d = WEAR_PAD_D, h = WEAR_PAD_T);
            for (p = skp_nodes()) translate(p) cylinder(d = bd, h = bh);
            for (a = sk_hole_angles()) if (!sk_on_post(a))
                rotate(a) translate([skp_r(), 0]) cylinder(d = bd, h = SKPAD_IDX_H);
            cylinder(d = SKPAD_PEG_D, h = SKPAD_IDX_H);
            // FRONT: the arrow points at the craft's front (+y)
            translate([0, DECK_CELL / 2, 0]) linear_extrude(WEAR_PAD_T + SKPAD_MARK_H)
                polygon([[-5, -6], [5, -6], [0, 8]]);
        }
        for (p = skp_nodes()) translate(p) {
            translate([0, 0, -EPS]) cylinder(d = M4_CLEAR, h = bh + 2 * EPS);
            translate([0, 0, SKPAD_FLOOR]) cylinder(d = SKPAD_HEAD_D, h = bh);
            // the glide's pocket; the counterbore opens into its floor
            if (SKPAD_GLIDE) translate([0, 0, bh - GLIDE_SEAT])
                cylinder(d = GLIDE_D + 2 * GLIDE_FIT, h = GLIDE_SEAT + EPS);
        }
    }
}

// the gauge: over the centre peg and one boss or disc, its ring on the hole
module skirt_gauge() {
    ring = SK_HOLE_D - 2 * SKG_PEN;
    bd = skpad_boss_d();
    assert(SK_HOLE_R - ring / 2 >= skp_r() + bd / 2 + SKG_FIT + SKG_RIM,
           "skirt_gauge: the ring runs into the boss hole");
    assert(SKG_T < SKPAD_IDX_H, "skirt_gauge: thicker than the pegs it locates on");
    linear_extrude(SKG_T) difference() {
        hull() {
            circle(d = SKPAD_PEG_D + 2 * (SKG_FIT + SKG_RIM));
            translate([skp_r(), 0]) circle(d = bd + 2 * (SKG_FIT + SKG_RIM));
            translate([SK_HOLE_R, 0]) circle(d = ring + 2 * SKG_RIM);
        }
        circle(d = SKPAD_PEG_D + 2 * SKG_FIT);
        translate([skp_r(), 0]) circle(d = bd + 2 * SKG_FIT);
        translate([SK_HOLE_R, 0]) circle(d = ring);
    }
}


/* ==========================================================================
   BONUS — MARKING TEMPLATES
   Lay these on the foam board and trace round the inside.  Saves hunting for
   a bowl exactly 12 cm across.
   ========================================================================== */
module templates() {
    linear_extrude(2, convexity = 4) {
        difference() { circle(d = DECK_HOLE_D + 14); circle(d = DECK_HOLE_D); }
        // slot template below the ring, so the pair fits a 220 mm bed
        translate([0, -(DECK_HOLE_D / 2 + 7 + SLOT_Y / 2 + 7 + 6)])
            difference() {
                rrect([SLOT_X + 14, SLOT_Y + 14], 2, center = true);
                rrect([SLOT_X, SLOT_Y], 2, center = true);
            }
    }
}


/* ==========================================================================
   PART 11 — PRINTED DECK  (optional, replaces the foam board)
   Four quarters, each about 167 x 172 mm, so each one fits the P1S bed —
   with the bottom guard BUILT IN.  The prop deck's duct is fan_duct, one
   piece screwed down onto the skin (DUCT_SPLIT): fan, straight 132 mm
   duct, guard grid flush with the top face, bag.  The fan_cage bolts onto
   the duct and the fan cradles screw down, everything else sits on the
   skin.

   Modelled the way it sits on the craft: top face at z = 0, ribs hanging
   below.  Both decks' quarters print TOP FACE DOWN (DECK_TOP_DOWN,
   deck_top_down()): the skin is the first three layers, solid
   on the bed, so there is no bridge in it at all; the ribs, lip, port
   or bore wall, columns and keys rise from it, the blower port's guard
   plates and the prop deck's guard grid sit at the top face so they
   start on the bed too, and the lip's 45 degree
   chamfer and ridge print last.  Only the LEGACY prop deck
   (DUCT_SPLIT = false: the duct built in, rising to z = 50 above the
   top face) cannot: deck_quarter() prints it AS INSTALLED,
   raised so the lip bottom (deck_bed_z) is the bed: the lip's ridge is
   the adhesion foot, the full-depth ribs reach the bed, the skin bridges
   the rib cells (half-ribs, a band ring and the side-band ties keep
   every bridge under ~24 mm with the bridge direction forced to 90,
   $deckLegacy in slice_all; light-test it), and the guard grid is the
   first 3 mm on the bed, under the duct.  Nothing to snap out.  Slicer
   auto-support OFF.

   How the four pieces lock together:
   - Vertical dovetail keys (DT_*): eleven in all.  The four next to the
     bore are deck depth like the rest (on the legacy deck they run from
     the bed to just under the duct's rim, so they also hold the
     duct seams); four more are deck depth; three edge keys in the band
     (both ends of the side joint, the back end of the centre joint)
     keep the band in line, as the jigsaw tabs once did.  Each
     is a solid block straddling the joint with the tail's outline cut
     straight through it, skin included, so the quarters are put together
     by lowering one onto the other — nothing to reach underneath, no
     screws, no ribs in the way — and cannot then pull apart sideways.
   - Each piece also has a tall seam rib along its two inner edges, lip
     to lip; the ribs of neighbouring pieces sit back to back and are
     glued.
   - The fan_cage bolts across all four duct tops: it spans all 6 lugs
     and holds the top of the duct round.
   - The parts glued over the joints splice them: the nozzle flange the
     back joint, the stick stand the front joint, the nickel trays the
     side joints.
   - CA in the dovetails and on the rib pairs, a bead down each duct seam
     inside the bore, and clear packing tape along each joint underneath
     make it airtight.  The deck is the lid of the air cushion.

   Build order: see the file header, and rs550/ENGINEERING_CHECK.md §9.  Print
   deck_fit_test FIRST — the flip moves every fit from the tight first
   layer to the loose top surface, so SOCK_FIT gets tuned
   DOWN, and DT_CLR checked on the duct-seam pair, on coupons, before any
   2-hour quarter.
   ========================================================================== */
function tray_size()  = [2 * SLOT_ROLL_W + 3 * TRAY_WALL, SLOT_ROLL_L + 2 * TRAY_WALL];
function bin_size()   = [2 * SLOT_ROLL_W + 3 * TRAY_WALL, SLOT_LOOSE_L + 2 * TRAY_WALL];
function deck_fan_clear() = TUBE_BORE / 2;         // ribs run in to the bore edge,
                                                   // inside the duct wall
function slot_centre() = [0, -DECK_Y / 2 + SLOT_BACK];

// the printed deck's edge: DECK_X x DECK_Y, R10 corners, each side bowed
// out by LIP_CROWN (a parabola: the middle on the line, the ends in), so
// a skirt cap's hem cord would press on the lip all the way round (see
// LIP_CROWN; the taped skirt keeps the same edge).
// Everything that follows the edge — skin, band, rib zone, lip — uses this.
module deck_edge_2d() {
    c = DECK_LIP ? LIP_CROWN : 0;
    // the region under one bowed side of span L at y = H / 2
    module side(L, H) {
        n = 64;
        polygon(concat([for (i = [0 : n]) let(x = -L / 2 - 20 + i * (L + 40) / n)
                            [x, H / 2 - c * pow(2 * x / L, 2)]],
                       [[L, -H], [-L, -H]]));
    }
    if (c <= 0) rrect([DECK_X, DECK_Y], 10, center = true);
    else offset(r = 10) offset(delta = -10)
        intersection() {
            side(DECK_X, DECK_Y);
            mirror([0, 1]) side(DECK_X, DECK_Y);
            rotate(-90) side(DECK_Y, DECK_X);
            rotate(90)  side(DECK_Y, DECK_X);
        }
}

module deck_outline_2d() {
    difference() {
        deck_edge_2d();
        // the hole IS the duct bore: one straight TUBE_BORE from prop to bag.
        // (DECK_HOLE_D = 130 stays for the foam path and the templates.)
        // The blower deck has the cradle's port instead.
        if (BLOWER) blw_port_2d(); else circle(d = TUBE_BORE);
        // with sockets the slot is smaller by the lip (see sock_lip_2d).
        // Only for the nozzle: the thrust fan's pocket has a solid floor.
        if (deck_slot())
            translate(slot_centre())
                offset(delta = DECK_SOCKETS ? -(0.3 + SOCK_LIP) : 0)
                    rrect([SLOT_X, SLOT_Y], 2, center = true);
    }
}

// one dovetail tail on the joint line x = 0, reaching across towards -o * x
module dt_tail_2d(o) {
    polygon([[o * EPS, -DT_NECK / 2], [o * EPS, DT_NECK / 2],
             [-o * DT_DEPTH, DT_TIP / 2], [-o * DT_DEPTH, -DT_TIP / 2]]);
}

// side s of the joint x = 0 (axis "V") or y = 0 (axis "H"), dovetail
// tails included, their sockets cut.  Every layer of a quarter is
// clipped by this, so tails and sockets run straight up through the whole
// part and the quarters can only be put together by lowering them.
module deck_side_2d(axis, s) {
    keys = (axis == "V") ? DT_KEYS_V : DT_KEYS_H;
    // H is V turned 90 degrees: x -> y.  Positions along it map to -x.
    g = axis == "V" ? 1 : -1;
    rotate(axis == "V" ? 0 : 90)
        difference() {
            union() {
                translate([s > 0 ? 0 : -1000, -1000]) square([1000, 2000]);
                for (k = keys) if (k[1] == s) translate([0, g * k[0]]) dt_tail_2d(s);
            }
            for (k = keys) if (k[1] == -s)
                translate([0, g * k[0]]) offset(delta = DT_CLR) dt_tail_2d(-s);
        }
}

// the solid blocks the keys are cut in, straddling the joints: bed to the
// skin, or bed to just under the rim for the legacy built-in duct's keys
module dt_blocks() {
    zb = deck_bed_z();
    function top(k) = (!BLOWER && !DUCT_SPLIT && abs(k[0]) == DT_DUCT_R) ? TUBE_H - TUBE_RIB_TOP
                                                                         : 0.01 - DECK_SKIN;
    for (k = DT_KEYS_V)
        translate([0, k[0], zb])
            linear_extrude(top(k) - zb)
                square([DT_BLOCK[1], DT_BLOCK[0]], center = true);
    for (k = DT_KEYS_H)
        translate([k[0], 0, zb])
            linear_extrude(top(k) - zb)
                square([DT_BLOCK[0], DT_BLOCK[1]], center = true);
}

module deck_quarter_2d(sx, sy) {
    intersection() {
        deck_outline_2d();
        deck_side_2d("V", sx);
        deck_side_2d("H", sy);
    }
}

// where ribs are allowed: inside the edge band, outside the guard ring
module deck_rib_zone_2d() {
    difference() {
        offset(delta = -DECK_BAND) deck_edge_2d();
        if (BLOWER) offset(delta = BLW_WALL / 2) blw_port_2d(); else circle(r = deck_fan_clear());
        if (deck_slot()) translate(slot_centre()) rrect([SLOT_X, SLOT_Y], 2, center = true);
    }
}

// the side bands' ties: in line with the X ribs and half-ribs, from the lip
// wall into the rim, only in the two side strips outside the rib zone (the
// front and back bands already bridge edge to ring, ~19 mm).  That takes in
// the band's corners, outside the ring's corner, which would otherwise
// bridge ~36 mm from the last tie to the lip
module deck_band_ties_2d() {
    h = DECK_CELL * sqrt(3) / 2;
    n = ceil(DECK_Y / h);
    // the strips start inside the rim where it is furthest in: the sides
    // bow, so the edge is LIP_CROWN further in at the corners; 1 mm more so
    // every tie runs into the rim
    xs = DECK_X / 2 - (DECK_LIP ? LIP_CROWN : 0) - DECK_BAND - DECK_RIB_W - 1;
    intersection() {
        deck_outline_2d();
        difference() { deck_edge_2d(); offset(delta = -(DECK_BAND + DECK_RIB_W)) deck_edge_2d(); }
        difference() {
            square(1000, center = true);
            square([2 * xs, 1000], center = true);
        }
        union() for (k = [-2 * n : 2 * n])
            translate([-500, k * h / 2 - DECK_RIB_W / 2]) square([1000, DECK_RIB_W]);
    }
}

// where the seam ribs run: lip to lip (the band too), outside the guard ring
module deck_seam_zone_2d() {
    difference() {
        deck_edge_2d();
        if (BLOWER) offset(delta = BLW_WALL / 2) blw_port_2d(); else circle(r = deck_fan_clear());
        if (deck_slot()) translate(slot_centre()) rrect([SLOT_X, SLOT_Y], 2, center = true);
    }
}

// down: the quarter prints top face down (deck_top_down()), its skin on the
// bed: the half-ribs and side-band ties only carry a bridged skin, so they
// are left off
module deck_grid_2d(down = false) {
    h = DECK_CELL * sqrt(3) / 2;
    n = ceil(max(DECK_X, DECK_Y) / h);
    intersection() {
        deck_rib_zone_2d();
        union() {
            for (a = [0, 60, 120]) rotate(a)
                for (k = [-n : n]) translate([-500, k * h - DECK_RIB_W / 2]) square([1000, DECK_RIB_W]);
            // half-ribs, one line, through the middle of every cell along X
            if (!down)
                for (k = [-n : n]) translate([-500, (k + 0.5) * h - DECK_HALF_RIB_W / 2])
                    square([1000, DECK_HALF_RIB_W]);
            // rim round every edge of the rib zone, closing the cells
            difference() { deck_rib_zone_2d(); offset(delta = -DECK_RIB_W) deck_rib_zone_2d(); }
        }
    }
    // ties across the side bands, edge to rim (see DECK_BAND_TIES)
    if (DECK_BAND_TIES && !down) deck_band_ties_2d();
    // the band's rib ring (the edge keys sit outside it)
    if (DECK_BAND_RING > 0)
        intersection() {
            deck_outline_2d();
            difference() {
                offset(delta = -(DECK_BAND_RING - DECK_RIB_W / 2)) deck_edge_2d();
                offset(delta = -(DECK_BAND_RING + DECK_RIB_W / 2)) deck_edge_2d();
            }
        }
}

// ---- the deck marks (DECK_MARKS): plan view, deck coordinates, +y the front.
// Two helpers for the checks in "assembly": how far two boxes (centre,
// size) are apart, and how far inside the second the first one is
function box_gap(c1, s1, c2, s2) = max(abs(c1[0] - c2[0]) - (s1[0] + s2[0]) / 2,
                                       abs(c1[1] - c2[1]) - (s1[1] + s2[1]) / 2);
function box_inside(c1, s1, c2, s2) = min((s2[0] - s1[0]) / 2 - abs(c1[0] - c2[0]),
                                          (s2[1] - s1[1]) / 2 - abs(c1[1] - c2[1]));
// a taped switch's footprint, lying on its side: body and bezel
function sw_box()    = [SW_DEPTH + SW_BEZEL_T, SW_BEZEL_D];
function sw_box_c(s) = [s * SW_POS[0], SW_POS[1] + SW_BEZEL_D / 2];
function stand_c()   = [0, DECK_Y / 2 - STAND_Y / 2];
// the blower cradle's foot with its ears, and the deck's port with its wall
function blw_foot_box() = [[0, (blw_y0() + blw_y1()) / 2], [2 * blw_x_out(), blw_y1() - blw_y0() + 2 * CR_EAR]];
function blw_port_box() = [[(blw_xs()[0] + blw_xs()[1]) / 2, BLW_Y], [blw_pw() + 2 * BLW_WALL, blw_pd() + 2 * BLW_WALL]];
// the pack that is slid to trim front-back: the front one
function deck_trim_i()    = PACK_POS[1][1] > PACK_POS[0][1] ? 1 : 0;
function deck_trim_pack() = PACK_POS[deck_trim_i()];
// every rectangular footprint that gets an outline: [centre, size].  The
// pocketed parts only on the smooth skin (their pockets are the outlines
// otherwise)
function deck_mark_boxes() = concat(
    [for (i = [0 : len(PACK_POS) - 1]) [PACK_POS[i], pack_size(i)]],
    [for (s = sw_sides()) [sw_box_c(s), sw_box()]],
    DECK_SOCKETS ? [] : concat(
        [for (s = [-1, 1]) [[s * TRAY_X, TRAY_Y], tray_size()]],
        [[BIN_POS, bin_size()], [stand_c(), [STAND_X, STAND_Y]]],
        [THRUST == "fan" ? [[0, tf_centre_y()], tf_base()]
                         : [slot_centre(), [nz_out_x() + 2 * NZ_FLANGE, nz_out_y() + 2 * NZ_FLANGE]]]));
// every label: [text, letter height, anchor (x, y), halign].  One that would
// lie across a joint is split in two, a word each side: the bin and the
// thrust fan on x = 0, the trays on y = 0 (with either TRAY_Y).  The stand's two words stand
// either side of it (its halves are too narrow), the switches' inboard of
// them, over their leads
function deck_labels() = concat(
    // a pack's name: on one line, or a word above and a word below on a
    // turned pack (too narrow for the line)
    [for (i = [0 : len(PACK_POS) - 1], w = PACK_TURN[i] ? [1, -1] : [0])
        let(name = i == 0 ? "LIFT" : THRUST == "fan" ? "THRUST" : "")
        [w == 0 ? (name == "" ? "PACK" : str(name, " PACK")) : w > 0 && name != "" ? name : "PACK", DECK_LABEL_H,
         PACK_POS[i] + [0, w * DECK_LABEL_H], "center"]],
    [for (s = sw_sides())
        [SWITCHES != 2 ? "SWITCH" : s > 0 ? "LIFT SW" : "THRUST SW", DECK_LABEL_S,
         [s * (SW_POS[0] - sw_box()[0] / 2 - DECK_MARK_W - DECK_LABEL_GAP), sw_box_c(s)[1]], s > 0 ? "right" : "left"]],
    [for (sx = [-1, 1], sy = [-1, 1])
        [str(sy > 0 ? "F" : "B", sx > 0 ? "R" : "L"), DECK_LABEL_BIG, [sx * DECK_ID_POS[0], sy * DECK_ID_POS[1]], "center"]],
    [["FRONT", DECK_LABEL_BIG, DECK_FRONT_POS, "center"]],
    // (no "TAPE TO HERE" label: the user had it and the dashed tape line
    // taken off the day they went on, 2026-12-05; don't label TAPE_MARK)
    // the trim scale's name, after its long middle tick
    let(p = deck_trim_pack(), d = -sign(p[0]))
        [["TRIM", DECK_LABEL_S,
          [p[0] + d * (pack_size(deck_trim_i())[0] / 2 + DECK_MARK_W + 2 * DECK_TRIM_L + DECK_LABEL_GAP),
           p[1] - pack_size(deck_trim_i())[1] / 2 - DECK_MARK_W / 2], d > 0 ? "left" : "right"]],
    DECK_SOCKETS ? [] : concat(
        [for (s = [-1, 1])
            [s > 0 ? "NICKEL" : "TRAY", DECK_LABEL_H, [TRAY_X, TRAY_Y + s * tray_size()[1] / 4], "center"]],
        [for (s = [-1, 1])
            [s > 0 ? "NICKEL" : "TRAY", DECK_LABEL_H, [-TRAY_X, TRAY_Y + s * tray_size()[1] / 4], "center"]],
        [for (s = [-1, 1])
            [s < 0 ? "COIN" : "BIN", DECK_LABEL_S, BIN_POS + [s * bin_size()[0] / 4, 0], "center"]],
        [for (s = [-1, 1])
            [s < 0 ? "STICK" : "STAND", DECK_LABEL_S,
             [s * (STAND_X / 2 + DECK_MARK_W + DECK_LABEL_GAP),
              (DECK_Y / 2 - STAND_Y + tape_line_y(STAND_X)) / 2], s < 0 ? "right" : "left"]],
        THRUST != "fan" ? [] :
            [for (s = [-1, 1])
                [s < 0 ? "THRUST" : str("FAN ", TFAN), DECK_LABEL_H, [s * tf_base()[0] / 4, tf_centre_y()], "center"]],
        // in the cradle's foot, on the side away from the port and ahead of the y = 0 joint
        !BLOWER ? [] :
            [["BLOWER", DECK_LABEL_H,
              [blw_port_box()[0][0] > 0 ? (-blw_x_in() + blw_xs()[0] - BLW_WALL) / 2
                                        : (blw_x_in() + blw_xs()[1] + BLW_WALL) / 2,
               blw_y_in() / 2 + DECK_LABEL_GAP], "center"]]));
// a label's box for the checks: an upper bound on its width
function deck_label_s(l) = [len(l[0]) * l[1] * DECK_LABEL_ASPECT, l[1]];
function deck_label_c(l) = l[2] + [(l[3] == "left" ? 1 : l[3] == "right" ? -1 : 0) * deck_label_s(l)[0] / 2, 0];

// a DECK_MARK_W line round its children, outside them
module deck_mark_line_2d() {
    difference() { offset(delta = DECK_MARK_W) children(); children(); }
}
// a round-ended DECK_MARK_W stroke from a to b
module deck_mark_stroke(a, b) {
    hull() { translate(a) circle(d = DECK_MARK_W); translate(b) circle(d = DECK_MARK_W); }
}
// the arrow ahead of "FRONT": strokes only, like everything engraved (a
// filled shape would be a hole in the first layer for the second to sag into)
module deck_front_arrow_2d() {
    tail = DECK_FRONT_POS + [0, DECK_LABEL_BIG / 2 + DECK_LABEL_GAP];
    tip  = tail + [0, DECK_ARROW[0]];
    deck_mark_stroke(tail, tip);
    for (s = [-1, 1]) deck_mark_stroke(tip, tip + [s * DECK_ARROW[1], -DECK_ARROW[1]]);
}
// the trim scale: ticks off the front pack's inboard side, DECK_TRIM_STEP
// apart, the long one in line with the outline's back edge (the drawn spot)
module deck_trim_scale_2d() {
    p  = deck_trim_pack();
    d  = -sign(p[0]);                                     // inboard
    x0 = p[0] + d * (pack_size(deck_trim_i())[0] / 2 + DECK_MARK_W / 2); // in the outline's line
    y0 = p[1] - pack_size(deck_trim_i())[1] / 2 - DECK_MARK_W / 2;
    for (k = [-DECK_TRIM_N : DECK_TRIM_N]) let(l = DECK_MARK_W / 2 + (k == 0 ? 2 : 1) * DECK_TRIM_L)
        translate([d > 0 ? x0 : x0 - l, y0 + k * DECK_TRIM_STEP - DECK_MARK_W / 2]) square([l, DECK_MARK_W]);
}

module deck_marks_2d() {
    intersection() {
        offset(delta = -tape_lap()) deck_edge_2d();       // nothing under the skirt tape
        union() {
            for (b = deck_mark_boxes()) deck_mark_line_2d() translate(b[0]) square(b[1], center = true);
            // the lift fan: the blower cradle's foot, or fan_duct's foot ring and ears
            if (!DECK_SOCKETS) deck_mark_line_2d() {
                if (BLOWER) blw_foot_2d();
                else if (DUCT_SPLIT) {
                    circle(r = fd_foot_r());
                    for (p = fd_screws()) translate(p) circle(d = FD_EAR_D);
                }
            }
            for (l = deck_labels())
                translate(l[2]) text(l[0], size = l[1], font = DECK_LABEL_FONT, halign = l[3], valign = "center");
            deck_front_arrow_2d();
            deck_trim_scale_2d();
        }
    }
}

// the lip: wall at the edge, ridge at the bottom, stepped chamfer above
// the ridge so the ridge prints without support (it is on the print's top
// side, the overhang faces the bed).  Includes the ridge outside the edge,
// so it is clipped by half-planes, not by the deck outline.
module deck_lip() {
    z0 = -DECK_BAND_SKIN;                    // top of the lip
    z1 = z0 - LIP_H;                         // bottom
    module ring(out, in) {
        difference() {
            offset(delta = out) deck_edge_2d();
            offset(delta = in)  deck_edge_2d();
        }
    }
    translate([0, 0, z1]) linear_extrude(LIP_H, convexity = 4) ring(0, -LIP_T);         // wall
    translate([0, 0, z1]) linear_extrude(LIP_RIDGE_H + EPS, convexity = 4) ring(LIP_RIDGE, -LIP_T); // ridge
    steps = 4;
    for (k = [1 : steps])                                                            // chamfer
        translate([0, 0, z1 + LIP_RIDGE_H + (k - 1) * LIP_RIDGE / steps])
            linear_extrude(LIP_RIDGE / steps + EPS, convexity = 4)
                ring(LIP_RIDGE * (1 - k / steps), -LIP_T);
}

// the skirt tape marks (see SKIRT_TAPE_W): a TAPE_MARK_W line on the tape
// lap's inner edge, solid in the four corners (an "L" each, out to twice
// the lap from the corner) and dashed along the sides, the dashes centred
// between the seams so none is cut by a joint
module tape_mark_2d() {
    lap = tape_lap();
    cx = DECK_X / 2 - 2 * lap;                          // corner zones start
    cy = DECK_Y / 2 - 2 * lap;
    n = ceil(max(DECK_X, DECK_Y) / TAPE_MARK_PITCH);
    intersection() {
        difference() {
            offset(delta = -(lap - TAPE_MARK_W / 2)) deck_edge_2d();
            offset(delta = -(lap + TAPE_MARK_W / 2)) deck_edge_2d();
        }
        union() {
            for (sx = [-1, 1], sy = [-1, 1])            // corners
                translate([sx > 0 ? cx : -cx - DECK_X, sy > 0 ? cy : -cy - DECK_Y]) square([DECK_X, DECK_Y]);
            for (k = [-n : n - 1]) let(c = (k + 0.5) * TAPE_MARK_PITCH) {
                if (abs(c) + TAPE_MARK_DASH / 2 <= cx)  // front and back
                    translate([c - TAPE_MARK_DASH / 2, -DECK_Y]) square([TAPE_MARK_DASH, 2 * DECK_Y]);
                if (abs(c) + TAPE_MARK_DASH / 2 <= cy)  // the two sides
                    translate([-DECK_X, c - TAPE_MARK_DASH / 2]) square([2 * DECK_X, TAPE_MARK_DASH]);
            }
        }
    }
}

module deck_tape_line_2d() {
    difference() {
        offset(delta = -DECK_TAPE_IN) deck_edge_2d();
        offset(delta = -(DECK_TAPE_IN + DECK_TAPE_W)) deck_edge_2d();
        if (DECK_SOCKETS) offset(delta = SOCK_FIT + SOCK_RIM + 0.5) sock_flat_2d();  // not through a pocket floor
        for (k = DT_KEYS_H) translate([k[0], 0]) square([14, 14], center = true);  // not through a key
        for (k = DT_KEYS_V) translate([0, k[0]]) square([14, 14], center = true);
    }
}

// ---- sockets.  Footprints are the parts' own base outlines, in deck
// coordinates, taken from the same parameters the parts are drawn with.
module sock_tray_2d()    { for (s = [-1, 1]) translate([s * TRAY_X, TRAY_Y]) rrect(tray_size(), 3, center = true); }
module sock_bin_2d()     { translate(BIN_POS) rrect(bin_size(), 3, center = true); }
module sock_stand_2d() {                              // base plate, incl. the arm off the edge
    translate([0, DECK_Y / 2 - STAND_Y / 2]) stand_base_2d();
}
function sw_sides() = SWITCHES == 2 ? [-1, 1] : [1];  // which corners get a switch
module sock_nozzle_2d() {
    translate(slot_centre())
        rrect([nz_out_x() + 2 * NZ_FLANGE, nz_out_y() + 2 * NZ_FLANGE], 4, center = true);
}
module sock_flat_2d() { sock_tray_2d(); sock_bin_2d(); sock_stand_2d(); sock_nozzle_2d(); }

// the lip inside the nozzle's slot: 0.3 inside the nozzle's own slot edge so
// it never touches, SOCK_LIP wide, standing at deck-top height.  The frame
// pocket's floor bridges from the pocket wall to it.
module sock_lip_2d() {
    translate(slot_centre()) offset(delta = -0.3) rrect([SLOT_X, SLOT_Y], 2, center = true);
}

// pegs that stand up through the trays' floor holes, flush with the deck top
module sock_pegs() {
    if (TRAY_LIGHTEN)
        for (t = [-1, 1], s = [-1, 1], k = [-1, 0, 1])
            translate([t * TRAY_X + s * (SLOT_ROLL_W + TRAY_WALL) / 2, TRAY_Y + k * 26, -SOCK_D - EPS])
                cylinder(d = SOCK_PEG_D, h = SOCK_D + 2 * EPS);
}

// solid pads under every flat pocket: rim + floor, from the deck top down
module sock_pads() {
    translate([0, 0, -(SOCK_D + SOCK_FLOOR)])
        linear_extrude(SOCK_D + SOCK_FLOOR, convexity = 8)
            offset(delta = SOCK_FIT + SOCK_RIM) sock_flat_2d();
}

// everything that gets cut: the pockets, less the pegs.  (The fan ring and
// its pockets are gone: the duct and guard are part of the quarters now.)
module sock_cuts() {
    difference() {
        translate([0, 0, -SOCK_D]) linear_extrude(SOCK_D + 1, convexity = 8)
            difference() {
                offset(delta = SOCK_FIT) sock_flat_2d();
                if (deck_slot()) sock_lip_2d();
            }
        sock_pegs();
    }
}

// ---- the legacy built-in fan duct (DUCT_SPLIT = false).  Full rings,
// drawn in installed coordinates; deck_quarter_installed() clips them to
// its 90 degrees.  The shroud is the old fan_tube without the flange,
// running from the bed (where the guard grid is) up through the skin to
// the rim.  Nothing to snap out.

module duct_tube_full() {
    od = TUBE_BORE + 2 * TUBE_WALL;
    difference() {
        union() {
            // shroud, from the guard on the bed up through the skin
            translate([0, 0, deck_bed_z()])
                linear_extrude(TUBE_H - deck_bed_z(), convexity = 4)
                    difference() { circle(d = od); circle(d = TUBE_BORE); }
            // cage lugs: pad, cone, rib down to the deck (phased off the seams)
            for (i = [0 : LUG_N - 1]) rotate(LUG_PHASE + i * 360 / LUG_N) {
                translate([LUG_R, 0, TUBE_H - LUG_H - LUG_BASE])
                    cylinder(d = LUG_D, h = LUG_H + LUG_BASE);
                translate([LUG_R, 0, TUBE_H - LUG_H - LUG_BASE - LUG_D / 2 + EPS])
                    cylinder(d1 = 0, d2 = LUG_D, h = LUG_D / 2);
                translate([TUBE_BORE / 2 + TUBE_WALL - EPS, -FD_RIB / 2, -EPS])
                    cube([LUG_R + LUG_D / 2 - TUBE_BORE / 2 - TUBE_WALL, FD_RIB,
                          TUBE_H - LUG_H - LUG_BASE + 2 * EPS]);
            }
            // gussets tying the shroud to the skin, kept off the seams
            for (a = [GUARD_NUB_A : 45 : 359])
                rotate(a) translate([od / 2 - EPS, 0, -EPS]) rotate([90, 0, 0])
                    linear_extrude(FD_RIB, center = true)
                        polygon([[0, 0], [10, 0], [0, 14]]);
        }
        for (i = [0 : LUG_N - 1]) rotate(LUG_PHASE + i * 360 / LUG_N)
            translate([LUG_R, 0, 0]) {
                bore(M3_CLEAR, LUG_H + EPS, TUBE_H - LUG_H);
                translate([0, 0, TUBE_H - NUT_T])
                    cylinder(d = NUT_AF / cos(30), h = NUT_T + EPS, $fn = 6);
            }
    }
}

// the guard grid, on the bed: it prints as the quarter's first layers, so
// it needs no support.  down (the quarter prints top face down): at the
// TOP of the bore, flush with the top face, turned over so the slots'
// chamfer is on its lower (downstream) side, the print's top; its solid
// rim out to GUARD_OD is then the flat that fan_duct's foot lands on.
// up: at the bottom of the bore, under the shroud wall and the rib rim.
// GRID_SPOKES = 8 puts a spoke along each half-axis, so every quarter
// carries a 1.2 mm half-bar on each straight edge and the joined deck has
// full 2.4 mm bars across the seams.  No standoff nubs: the fan's flow
// blows the bag plastic off the grid.
module duct_guard_full(down = false) {
    translate([0, 0, down ? 0 : deck_bed_z()]) mirror([0, 0, down ? 1 : 0])
        difference() {
            cylinder(d = GUARD_OD, h = GUARD_T);
            ring_grid_cut(guard_zone(), guard_hub_d(), GUARD_T);
        }
}

// ---- the prop deck with the duct as its own part (DUCT_SPLIT): what the
// bore adds to a quarter.  As the blower's port: a TUBE_WALL wall round the
// bore from the bed to the skin (the ribs end on it), a column under each
// of fan_duct's four base screws, and the guard grid
module prop_deck_add(down = deck_top_down()) {
    zb = deck_bed_z();
    translate([0, 0, zb]) linear_extrude(0.01 - DECK_SKIN - zb, convexity = 4)
        difference() { circle(d = TUBE_BORE + 2 * TUBE_WALL); circle(d = TUBE_BORE); }
    for (p = fd_screws())
        translate([p[0], p[1], zb]) cylinder(d = FD_COL_D, h = 0.01 - DECK_SKIN - zb);
    duct_guard_full(down);
}
// ... and what it cuts: self-tap pilots down the columns, through the
// guard's rim, stopping 1 mm above the bed (closed underneath)
module prop_deck_cuts() {
    for (p = fd_screws())
        translate([p[0], p[1], deck_bed_z() + 1]) cylinder(d = M4_TAP, h = -deck_bed_z() + 1);
}

// ---- the blower (bdeck_* and blower_cradle).  Installed coordinates, deck
// top at z = 0.  The blower stands on its outlet edge, centred on
// (0, BLW_Y), BLW_SIZE tall, inlet face towards +y (the front), label
// towards -y.  Its 60 x 26.7 outlet (BLW_OUT_*) is on its bottom edge at the
// hole-less corner, so the jet goes straight down through a port in the
// cradle's base and the deck.  The base sits in a deck pocket, the blower
// on foam strips on the base (BLW_FOAM), nothing else holding it down.
function blw_b()      = BLW_SIZE / 2;
function blw_zb()     = CR_BASE - sock_d() + BLW_GASKET;   // blower bottom
function blw_zc()     = blw_zb() + blw_b();              // its centre height
function blw_zt()     = blw_zb() + BLW_SIZE;             // its top = cradle top
// the deck's port: the outlet's opening, s bigger each side (BLW_STEP).
// Across it (y) the opening may sit BLW_OUT_SHIFT either way: the port
// takes both
function blw_xs(s = BLW_STEP) = let(a = blw_b() - BLW_OUT_END + s,
                                    c = blw_b() - BLW_OUT_END - BLW_OUT_L - s)
                                BLW_HAND > 0 ? [c, a] : [-a, -c];
function blw_pw(s = BLW_STEP) = blw_xs(s)[1] - blw_xs(s)[0];    // port width (x)
function blw_pd(s = BLW_STEP) = BLW_OUT_W + 2 * s + 2 * sign(s) * BLW_OUT_SHIFT; // depth (y)
function blw_inlet_x() = -BLW_HAND * BLW_INLET_OFF;      // the inlet's centre
function blw_out_y()  = BLW_Y - BLW_OUT_THICK * BLW_OUT_SHIFT; // the opening's centre (y)
function blw_y_lab()  = BLW_Y - BLW_H / 2 - BLW_CLR;     // back cheek, inside
function blw_y_in()   = BLW_Y + BLW_H / 2 + BLW_CLR;     // front cheek, inside
function blw_x_in()   = blw_b() + BLW_CLR;               // end walls, inside
function blw_x_out()  = blw_x_in() + BLW_WALL;
function blw_y0()     = blw_y_lab() - BLW_WALL;          // base, back edge
function blw_y1()     = blw_y_in() + BLW_IN_T;           // base, front edge
// the base screws, (x, y): two ears on the front edge, two on the back
function blw_ears() = [for (sx = [-1, 1], sy = [-1, 1])
                       [sx * CR_EAR_X, sy > 0 ? blw_y1() + CR_EAR / 2 : blw_y0() - CR_EAR / 2]];
// the port's guard plates: the opening between its edge and the first
// plate on each side (the others are GRID_OPEN by construction)
function blw_plate_gap() = let(pitch = GRID_OPEN + BLW_BAR,
                               y0 = BLW_Y - blw_pd() / 2, y1 = BLW_Y + blw_pd() / 2,
                               k0 = ceil((y0 + BLW_BAR / 2) / pitch), k1 = floor((y1 - BLW_BAR / 2) / pitch))
                           max(k0 * pitch - (k0 == 0 ? GRID_BAR : BLW_BAR) / 2 - y0,
                               y1 - k1 * pitch - (k1 == 0 ? GRID_BAR : BLW_BAR) / 2);

// plan views: the port, and the base (ears included), which is what
// stands in the deck's pocket
module blw_port_2d(s = BLW_STEP) {
    translate([blw_xs(s)[0], BLW_Y - blw_pd(s) / 2]) square([blw_pw(s), blw_pd(s)]);
}
// the outlet's opening itself, where BLW_OUT_THICK puts it
module blw_opening_2d() {
    translate([blw_xs(0)[0], blw_out_y() - BLW_OUT_W / 2]) square([BLW_OUT_L, BLW_OUT_W]);
}
module blw_foot_2d() {
    translate([-blw_x_out(), blw_y0()]) square([2 * blw_x_out(), blw_y1() - blw_y0()]);
    for (p = blw_ears()) translate(p) square([CR_EAR_W, CR_EAR], center = true);
}
// the guard window over the inlet, in the front cheek's (x, z) plane,
// centred on the hole (place it at blw_inlet_x()): slot_window_2d (PART 4b) with the blower's numbers
module blw_window_2d() { slot_window_2d(BLW_GUARD_ZONE, BLW_BAR); }

// low: blower_cradle_low.  The same base, ears and port, but the box is only
// BLW_LOW_H up the blower, the front cheek has an open scallop round the
// inlet instead of the slotted guard window, and the end walls are solid
module blower_cradle_installed(low = false) {
    zb = -sock_d();                                     // pocket floor or deck top
    zt = low ? blw_zb() + BLW_LOW_H : blw_zt();
    assert(!low || (BLW_LOW_H > blw_b() - BLW_GUARD_ZONE / 2 + 10 && BLW_LOW_H < blw_b()),
           "blower_cradle_low: BLW_LOW_H has to end between the inlet's bottom and its centre");
    difference() {
        union() {
            translate([0, 0, zb]) linear_extrude(CR_BASE, convexity = 4) blw_foot_2d();
            // the box: both cheeks and the end walls, base top to the
            // blower's top.  Nothing inside it: the blower slides straight
            // down between flat cheeks
            translate([0, 0, zb + CR_BASE - EPS])
                linear_extrude(zt - zb - CR_BASE + EPS, convexity = 6)
                    difference() {
                        translate([-blw_x_out(), blw_y0()]) square([2 * blw_x_out(), blw_y1() - blw_y0()]);
                        translate([-blw_x_in(), blw_y_lab()]) square([2 * blw_x_in(), blw_y_in() - blw_y_lab()]);
                    }
        }
        // the port through the base, and the base screws
        hull() {                                        // the opening, flaring to the deck's port
            translate([0, 0, zb - 1]) linear_extrude(1 + EPS) blw_port_2d();
            translate([0, 0, zb + CR_BASE - EPS]) linear_extrude(EPS) blw_opening_2d();
        }
        translate([0, 0, zb + CR_BASE - 2 * EPS]) linear_extrude(1) blw_opening_2d();
        for (p = blw_ears()) translate([p[0], p[1], 0]) bore(M4_CLEAR, CR_BASE + 2, zb - 1);
        // the guard window
        translate([blw_inlet_x(), blw_y_in() + BLW_IN_T / 2, blw_zc()]) rotate([90, 0, 0])
            linear_extrude(BLW_IN_T + 2 * EPS, center = true, convexity = 8)
                if (low) circle(d = BLW_GUARD_ZONE); else blw_window_2d();
        // the end walls' lightening windows: a CR_WIN frame stays
        if (!low) for (s = [-1, 1])
            translate([s * (blw_x_in() + BLW_WALL / 2) - BLW_WALL, blw_y0() + CR_WIN, zb + CR_BASE + CR_WIN])
                cube([2 * BLW_WALL, blw_y1() - blw_y0() - 2 * CR_WIN, zt - zb - CR_BASE - 2 * CR_WIN]);
    }
}

// print orientation: as installed, base on the bed.  Cheeks and end walls
// rise straight off it; the slots are short bridges, the port's flare
// under 45: no supports.
module blower_cradle(low = false) {
    translate([0, -BLW_Y, sock_d()]) blower_cradle_installed(low);
}

// ---- blower_guard: the inlet's finger guard (low cradle).  Installed
// coordinates as the cradle's.  One plate against the inlet face: its round
// lower end sits in the front cheek's scallop (centred on the inlet), and
// from the inlet's centre up it narrows to a strap that goes over the
// blower's top edge and ends in a barb down its back
module blw_guard_plate_2d() {                           // (x, z), origin at the inlet's centre
    d  = BLW_GUARD_ZONE - 2 * BG_FIT;
    zs = blw_zt() + BG_TOP_CLR + BG_STRAP_T - blw_zc(); // the strap's top
    difference() {
        hull() {
            circle(d = d);
            translate([-BG_STRAP_W / 2, zs - 1]) square([BG_STRAP_W, 1]);
        }
        slot_window_2d(d - 2 * BG_RIM, BLW_BAR);
    }
}
module blower_guard_installed() {
    yf = blw_y_in() + BG_T;                             // the plate's front face
    yb = blw_y_lab();                                   // the back cheek's inside: BLW_CLR behind the blower
    zt = blw_zt() + BG_TOP_CLR;                         // the strap's underside
    assert(BG_T <= BLW_IN_T, "blower_guard: the plate is thicker than the cheek it sits in");
    assert(BLW_GUARD_ZONE - 2 * BG_FIT - 2 * BG_RIM >= BLW_INLET_D, "blower_guard: its slotted circle is smaller than the inlet");
    assert(BG_TOP_CLR >= BLW_FOAM - BLW_GASKET, "blower_guard: the strap sits on the blower when the foam is not squeezed");
    translate([blw_inlet_x(), yf, blw_zc()]) rotate([90, 0, 0])
        linear_extrude(BG_T, convexity = 10) blw_guard_plate_2d();
    // strap and barb, drawn in (y, z) and extruded along x
    translate([blw_inlet_x(), 0, 0]) rotate([90, 0, 90]) linear_extrude(BG_STRAP_W, center = true)
        polygon([[yf, zt + BG_STRAP_T], [yb - BG_HOOK - BG_STRAP_T, zt + BG_STRAP_T],
                 [yb - BG_HOOK - BG_STRAP_T, zt - BG_HOOK], [yb - BG_HOOK, zt - BG_HOOK],
                 [yb, zt], [yf, zt]]);
}
// print orientation: lying on its front face, the strap standing up from
// the plate's top edge.  The bars are lines on the bed; the barb's
// underside is a 45 degree slope: no supports
module blower_guard() {
    translate([-blw_inlet_x(), -blw_zc(), blw_y_in() + BG_T]) rotate([-90, 0, 0]) blower_guard_installed();
}

// what the blower adds to a quarter: pads under the cradle's pocket (as
// round the other pockets; DECK_SOCKETS only), a BLW_WALL wall round the port from the bed
// to the skin, columns under the base screws, and the guard plates across
// the port, starting on the bed.  The rib zone stops inside the port's wall.
module blw_deck_add(down = deck_top_down()) {
    zb = deck_bed_z();
    if (DECK_SOCKETS)
        translate([0, 0, -(SOCK_D + SOCK_FLOOR)])
            linear_extrude(SOCK_D + SOCK_FLOOR, convexity = 6)
                difference() { offset(delta = SOCK_FIT + SOCK_RIM) blw_foot_2d(); blw_port_2d(); }
    translate([0, 0, zb]) linear_extrude(0.01 - DECK_SKIN - zb, convexity = 4)
        difference() { offset(delta = BLW_WALL) blw_port_2d(); blw_port_2d(); }
    for (p = blw_ears())
        translate([p[0], p[1], zb]) cylinder(d = BLW_COL_D, h = 0.01 - DECK_SKIN - zb);
    blw_plates(down);
}

// the guard plates: along x, so only the x = 0 seam crosses them, GRID_OPEN
// apart, and GRID_BAR wide on y = 0 so each quarter keeps a half plate on
// that seam.  Top edges chamfered GRID_CHAMF (upstream; narrowing upwards,
// so it prints).  They run half way into the port's wall: one body with it.
// down (the deck prints top face down): at the TOP of the port, flush with
// the top face, so they start full width on the bed; the chamfer is then
// on their lower (downstream) edge, the print's top.  up: at the port's
// bottom, on the bed that way.  grow: a hair bigger all round, for cutting
// the port round them
module blw_plates(down = deck_top_down(), grow = 0) {
    pitch = GRID_OPEN + BLW_BAR;
    c = GRID_CHAMF;
    h = BLW_BAR_H + 2 * grow;
    translate([0, 0, down ? grow : deck_bed_z()]) mirror([0, 0, down ? 1 : 0]) intersection() {
        linear_extrude(h, convexity = 6) offset(delta = BLW_WALL / 2) blw_port_2d();
        for (k = [floor((BLW_Y - blw_pd() / 2) / pitch) : ceil((BLW_Y + blw_pd() / 2) / pitch)])
            let(w = (k == 0 ? GRID_BAR : BLW_BAR) + 2 * grow)
                translate([0, k * pitch, 0]) rotate([90, 0, 90])     // (y, z) profile along x
                    linear_extrude(1000, center = true)
                        polygon([[-w / 2, 0], [w / 2, 0], [w / 2, h - c],
                                 [w / 2 - c, h], [-w / 2 + c, h], [-w / 2, h - c]]);
    }
}

// what the blower cuts: the cradle's pocket (DECK_SOCKETS only), self-tap
// pilots down the columns, and the port through whatever else is there
// (the skin), round the guard plates
module blw_deck_cuts(down = deck_top_down()) {
    if (DECK_SOCKETS)
        translate([0, 0, -SOCK_D]) linear_extrude(SOCK_D + 1, convexity = 4)
            offset(delta = SOCK_FIT) blw_foot_2d();
    for (p = blw_ears())
        translate([p[0], p[1], deck_bed_z() + 1]) cylinder(d = M4_TAP, h = -deck_bed_z() + 1);
    if (down)
        difference() {
            translate([0, 0, deck_bed_z() - 1])
                linear_extrude(-deck_bed_z() + 2, convexity = 4) blw_port_2d();
            blw_plates(true, EPS);
        }
    else
        translate([0, 0, deck_bed_z() + BLW_BAR_H])
            linear_extrude(-deck_bed_z() - BLW_BAR_H + 1, convexity = 4) blw_port_2d();
}

// the tied skirt centre's pillars (SKP_DECK): one under each of
// skp_nodes(), where three ribs cross, from the skin to SKP_DROP below the
// ribs, flared to the pad's boss size at the end.  The end is the print's
// top (the quarters print top face down), so the flare is a 45 degree
// overhang and nothing needs support
module skp_deck_add() {
    ze = skp_end_z();
    fl = (SKP_PIL_FOOT_D - SKP_PIL_D) / 2;
    assert(SKP_PIL_FOOT_D >= SKP_PIL_D, "skirt pillar: the foot is thinner than the pillar");
    assert(SKP_SCREW_L - SKPAD_FLOOR >= 6, "skirt pillar: under 6 mm of thread in the pillar");
    assert(SKP_PILOT >= SKP_SCREW_L + 1 && SKP_PILOT < SKP_DROP, "skirt pillar: the pilot is short of the screw or runs up into the ribs");
    // clear of the cradle's screw columns, of the port's wall and of the joints
    assert(min([for (p = skp_nodes(), e = blw_ears()) norm(p - e)])
           >= (SKP_PIL_FOOT_D + BLW_COL_D) / 2 + 2, "skirt pillar: it meets a deck screw column");
    assert(min([for (p = skp_nodes()) abs(p[1] - BLW_Y)]) - SKP_PIL_FOOT_D / 2
           >= blw_pd() / 2 + BLW_WALL + 2, "skirt pillar: it meets the port's wall");
    assert(min([for (p = skp_nodes()) min(abs(p[0]), abs(p[1]))]) - SKP_PIL_FOOT_D / 2
           >= DT_DEPTH + 2, "skirt pillar: it reaches a joint's keys");
    for (p = skp_nodes()) translate([p[0], p[1], ze]) {
        cylinder(d = SKP_PIL_D, h = 0.01 - DECK_SKIN - ze);
        cylinder(d = SKP_PIL_FOOT_D, h = SKP_FOOT_T);
        translate([0, 0, SKP_FOOT_T - EPS]) cylinder(d1 = SKP_PIL_FOOT_D, d2 = SKP_PIL_D, h = fl + EPS);
    }
}

// ... and the pad screws' self-tap pilots up their ends
module skp_deck_cuts() {
    for (p = skp_nodes()) translate([p[0], p[1], skp_end_z() - EPS])
        cylinder(d = M4_TAP, h = SKP_PILOT + EPS);
}

// the two DECK_SEAM_W strips along this quarter's joints (2D, unclipped)
module deck_seam_strips_2d(sx, sy) {
    translate([sx > 0 ? 0 : -DECK_SEAM_W, sy > 0 ? 0 : -1000])
        square([DECK_SEAM_W, 1000]);
    translate([sx > 0 ? 0 : -1000, sy > 0 ? 0 : -DECK_SEAM_W])
        square([1000, DECK_SEAM_W]);
}

// the quarter as it sits on the craft (top face at z = 0)
// (everything is drawn whole, then clipped once by this quarter's side of
// both joints — tails, sockets and tabs included — so every layer agrees)
module deck_quarter_installed(sx, sy, down = deck_top_down()) {
    zr = -DECK_SKIN;                                    // underside of the skin
    difference() {
      intersection() {
        union() {
            // skin, thicker in the edge band
            translate([0, 0, -DECK_SKIN]) linear_extrude(DECK_SKIN) deck_quarter_2d(sx, sy);
            if (DECK_BAND_SKIN > DECK_SKIN)
                translate([0, 0, -DECK_BAND_SKIN]) linear_extrude(DECK_BAND_SKIN - DECK_SKIN + 0.01)
                    intersection() {
                        deck_quarter_2d(sx, sy);
                        difference() {
                            deck_edge_2d();
                            offset(delta = -DECK_BAND) deck_edge_2d();
                        }
                    }
            // the skirt lip (the ridge sticks out past the deck outline, so
            // it is only clipped by the joint sides below)
            if (DECK_LIP) deck_lip();
            // grid ribs
            translate([0, 0, zr - DECK_RIB_H]) linear_extrude(DECK_RIB_H + 0.01, convexity = 10)
                deck_grid_2d(down);
            // seam ribs along this quarter's two joints, glued back to back,
            // lip to lip: in the band too, so the seam skin's edge is never
            // an unsupported overhang
            translate([0, 0, zr - DECK_SEAM_H]) linear_extrude(DECK_SEAM_H + 0.01, convexity = 4)
                intersection() {
                    deck_seam_zone_2d();
                    deck_seam_strips_2d(sx, sy);
                }
            // rib feet: the walls' first two layers, DECK_RIB_FOOT wider each
            // side, so the 0.9 x 10 mm walls hold onto the bed (top-up only:
            // top down, the ribs grow out of the skin)
            if (!down)
            translate([0, 0, deck_bed_z()]) linear_extrude(DECK_RIB_FOOT_H, convexity = 10)
                offset(delta = DECK_RIB_FOOT)
                    union() {
                        deck_grid_2d();
                        intersection() { deck_seam_zone_2d(); deck_seam_strips_2d(sx, sy); }
                    }
            // the blower's pads, columns, port wall and guard plates; or the
            // prop bore's wall, columns and guard grid; or (legacy) the
            // built-in fan duct and the guard grid on the bed under it
            if (BLOWER) blw_deck_add(down);
            else if (DUCT_SPLIT) prop_deck_add(down);
            else { duct_tube_full(); duct_guard_full(); }
            // the dovetail key blocks
            dt_blocks();
            // a fourth layer either side of the tape groove, so its floor is 3
            // (legacy: only with the lip off — see DECK_TAPE_D)
            if (!DECK_LIP)
                translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D])
                    linear_extrude(DECK_TAPE_D + 0.01, convexity = 6)
                        intersection() {
                            offset(delta = 1.5) deck_tape_line_2d();
                            deck_quarter_2d(sx, sy);
                        }
            // a layer under the engraved marks, so they do not thin the skin
            if (deck_marks()) deck_mark_pad(sx, sy);
            // ... and under the skirt tape marks
            if (TAPE_MARK) tape_mark_pad(sx, sy);
            // socket pads, this quarter's share
            if (DECK_SOCKETS)
                intersection() {
                    sock_pads();
                    translate([0, 0, -20]) linear_extrude(40, convexity = 6) deck_quarter_2d(sx, sy);
                }
            // the thrust fan cradle's screw columns (none cross a joint)
            if (!deck_slot()) tf_deck_cols();
            // the tied skirt centre's pillar (one lands in each quarter)
            if (skp_deck()) skp_deck_add();
        }
        // this quarter's side of both joints, through the full height
        // (down to the skirt pillars' ends, when it has them)
        translate([0, 0, (skp_deck() ? skp_end_z() : deck_bed_z()) - 1])
            linear_extrude(TUBE_H - (skp_deck() ? skp_end_z() : deck_bed_z()) + 2, convexity = 10)
                intersection() { deck_side_2d("V", sx); deck_side_2d("H", sy); }
      }
        if (skp_deck()) skp_deck_cuts();
        if (DECK_SOCKETS) sock_cuts();
        if (!deck_slot()) tf_deck_pilots();
        if (BLOWER) blw_deck_cuts(down); else if (DUCT_SPLIT) prop_deck_cuts();
        // skirt tape line: a groove in the strip under the band (legacy, lip off)
        if (!DECK_LIP)
            translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D - EPS])
                linear_extrude(DECK_TAPE_D + EPS) deck_tape_line_2d();
        // engraved outlines and labels on the top face
        if (deck_marks()) deck_mark_cut(down);
        if (TAPE_MARK) tape_mark_cut(down);
    }
}

// the deck marks' two halves, like the tape marks' below: a layer added
// under the skin (clipped to one quarter, or none for the whole deck), and
// the marks cut into the top face
module deck_mark_pad(sx = 0, sy = 0) {
    translate([0, 0, -DECK_BAND_SKIN - LAYER_H])
        linear_extrude(LAYER_H + DECK_BAND_SKIN - DECK_SKIN + 0.01, convexity = 10)
            intersection() {
                offset(delta = DECK_MARK_PAD) deck_marks_2d();
                if (sx != 0) deck_quarter_2d(sx, sy); else deck_edge_2d();
            }
}
module deck_mark_cut(down) {
    translate([0, 0, -tape_mark_d(down)])
        linear_extrude(tape_mark_d(down) + 0.01, convexity = 10) deck_marks_2d();
}

// the skirt tape marks' two halves: a layer added under the band's skin
// (clipped to one quarter, or none for the whole deck), and the line cut
// into the top face
module tape_mark_pad(sx = 0, sy = 0) {
    translate([0, 0, -DECK_BAND_SKIN - LAYER_H])
        linear_extrude(LAYER_H + 0.01, convexity = 6)
            intersection() {
                offset(delta = TAPE_MARK_PAD) tape_mark_2d();
                if (sx != 0) deck_quarter_2d(sx, sy); else deck_edge_2d();
            }
}
module tape_mark_cut(down) {
    translate([0, 0, -tape_mark_d(down)]) linear_extrude(tape_mark_d(down) + 0.01, convexity = 6) tape_mark_2d();
}

// print orientation.  Both decks (deck_top_down()): TOP FACE DOWN, turned
// over about X, so the skin is the first three layers on the bed and
// everything else rises from it; the lip's 45 degree chamfer and ridge come
// last, at the top.  The legacy prop deck with the duct built in
// (DUCT_SPLIT = false): AS INSTALLED, top face up, raised so the lip bottom
// (deck_bed_z) is the bed plane.  The lip's ridge lands on the bed and is
// the part's adhesion foot; the duct rises 50 mm above the skin; the skin
// itself bridges the rib cells (light-test it — see PRINT_SETTINGS.md).
module deck_quarter(sx, sy) {
    if (deck_top_down())
        rotate([180, 0, 0]) translate([-sx * DECK_X / 4, -sy * DECK_Y / 4, 0])
            deck_quarter_installed(sx, sy, true);
    else
        translate([-sx * DECK_X / 4, -sy * DECK_Y / 4, DECK_BAND_SKIN + LIP_H])
            deck_quarter_installed(sx, sy, false);
}

// all four, installed (preview)
module deck_printed() {
    for (sx = [-1, 1], sy = [-1, 1]) deck_quarter_installed(sx, sy);
    // DECK_MARK_SHOW: the marks painted on, for a picture
    if (DECK_MARK_SHOW) color("Black") linear_extrude(LAYER_H) {
        if (deck_marks()) deck_marks_2d();
        if (TAPE_MARK) tape_mark_2d();
    }
}

// the deck in one piece, no seams or tabs: only for cutting coupons from
module deck_whole_installed(down = deck_top_down()) {
    difference() {
        union() {
            translate([0, 0, -DECK_SKIN]) linear_extrude(DECK_SKIN) deck_outline_2d();
            translate([0, 0, -DECK_BAND_SKIN]) linear_extrude(DECK_BAND_SKIN - DECK_SKIN + 0.01)
                intersection() {
                    deck_outline_2d();
                    difference() {
                        deck_edge_2d();
                        offset(delta = -DECK_BAND) deck_edge_2d();
                    }
                }
            translate([0, 0, -DECK_SKIN - DECK_RIB_H])
                linear_extrude(DECK_RIB_H + 0.01, convexity = 10) deck_grid_2d(down);
            if (BLOWER) blw_deck_add(down);
            else if (DUCT_SPLIT) prop_deck_add(down);
            else { duct_tube_full(); duct_guard_full(); }
            dt_blocks();
            if (DECK_SOCKETS) sock_pads();
            if (!deck_slot()) tf_deck_cols();
            if (DECK_LIP) deck_lip();
            if (!DECK_LIP)
                translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D])
                    linear_extrude(DECK_TAPE_D + 0.01, convexity = 6) offset(delta = 1.5) deck_tape_line_2d();
            if (deck_marks()) deck_mark_pad();
            if (TAPE_MARK) tape_mark_pad();
        }
        if (DECK_SOCKETS) sock_cuts();
        if (!deck_slot()) tf_deck_pilots();
        if (BLOWER) blw_deck_cuts(down); else if (DUCT_SPLIT) prop_deck_cuts();
        if (deck_marks()) deck_mark_cut(down);
        if (TAPE_MARK) tape_mark_cut(down);
        if (!DECK_LIP)
            translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D - EPS])
                linear_extrude(DECK_TAPE_D + EPS) deck_tape_line_2d();
    }
}

function tot_before(c, gap, i) = i == 0 ? 0 : tot_before(c, gap, i - 1) + c[i - 1][1][0] + gap;
// the thrust cradles' back-left screw columns, the 92's and the 120's (and
// the skirt tape mark behind them, if TAPE_MARK): [centre, size] of the coupon
function fit_tf_cols() = [[-(tf_bolt_x_92() + tf_bolt_x_120()) / 2, tf_centre_y() - TF_BOLT_Y - 6], [40, 44]];
// the blower port's coupon: the port with its guard plates and wall (it
// sits off centre, under the outlet's corner) and all four of the cradle's
// screw columns, FIT_BLW_MARGIN past whichever reaches further
FIT_BLW_MARGIN = 6;
function fit_blw_port() =
    let(ex = CR_EAR_X + CR_EAR_W / 2,
        x0 = min(-ex, blw_xs()[0] - BLW_WALL) - FIT_BLW_MARGIN,
        x1 = max(ex, blw_xs()[1] + BLW_WALL) + FIT_BLW_MARGIN,
        y0 = blw_y0() - CR_EAR - FIT_BLW_MARGIN,
        y1 = blw_y1() + CR_EAR + FIT_BLW_MARGIN)
    [[(x0 + x1) / 2, (y0 + y1) / 2], [x1 - x0, y1 - y0]];

// a throwaway riser under a fit coupon: a 0.84 plate for adhesion plus 1.2
// walls up to the skin's underside, following the coupon's edge and each
// pocket's edge (1 mm outside the cut, so parts still seat).  Only with
// DECK_TOP_DOWN off, when the coupons print as installed: without it, band
// pieces hang 10 mm in the air.  Top face down they stand on their skin.
module fit_riser(c0, s) {
    module zone() {
        difference() {
            square([s[0] - 0.2, s[1] - 0.2], center = true);
            translate([-c0[0], -c0[1]]) {
                offset(delta = SOCK_FIT + 1) sock_flat_2d();
                if (deck_slot()) translate(slot_centre()) offset(delta = 1)
                    rrect([SLOT_X, SLOT_Y], 2, center = true);
            }
        }
    }
    linear_extrude(0.84) zone();
    linear_extrude(DECK_BAND_SKIN + LIP_H - DECK_SKIN + 0.01, convexity = 10)
        difference() { zone(); offset(delta = -1.2) zone(); }
}

// place a fit piece cut at y0 (installed coordinates) with its centre line
// at (x, y): turned top face down with DECK_TOP_DOWN (the race deck's way
// up), else raised as installed
module fit_place(x, y, y0) {
    if (DECK_TOP_DOWN) translate([x, y, 0]) rotate([180, 0, 0]) translate([0, -y0, 0]) children();
    else translate([x, y - y0, DECK_BAND_SKIN + LIP_H]) children();
}

// coupons cut out of the socketed deck, laid side by side, printed the
// same way up as the race deck's quarters (top face down with
// DECK_TOP_DOWN: no riser then, the coupon stands on its own skin).  Press a tray and the nozzle into them and
// try the seam hardware before committing to four 2-hour prints; adjust
// SOCK_FIT (runs LOOSE now — tune DOWN, not up) and DT_CLR.
module deck_fit_test() {
    up  = DECK_BAND_SKIN + LIP_H;
    gap = 8;
    col = deck_slot()
        ? [[-50, -140],   [40, 32]]     // nozzle pocket corner: the slot lip, or
                                        // (thrust fan) the two back-left base
                                        // screw columns, the 92's and the
                                        // 120's: drive an M4 x 10 in
        : fit_tf_cols();
    c = DECK_SOCKETS
      ? [[[TRAY_X, 30],  [64, 40]],     // one end of a tray pocket, two pegs
         col,
         [[14, DECK_Y / 2 - 10], [32, 32]]]   // stick-stand pocket corner: its
                                        // shoulder (the forward stop), the
                                        // lip and ridge.  Glue nothing: drop
                                        // the stand in and push it forward.
      : DUCT_SPLIT
      ? [col, [fd_screws()[0], [26, 26]]]   // ... and one of fan_duct's screw
                                        // columns, with the bore's wall and
                                        // the guard's rim and bars beside it
      : [col];                          // smooth skin: no pockets to fit
    n   = len(c);
    tot = tot_before(c, gap, n) - gap;
    x   = [for (i = [0 : n - 1]) -tot / 2 + tot_before(c, gap, i) + c[i][1][0] / 2];
    for (i = [0 : n - 1]) {
        translate([x[i] - c[i][0][0], 0, 0]) fit_place(0, 0, c[i][0][1])
            intersection() {
                deck_whole_installed(DECK_TOP_DOWN);
                translate([c[i][0][0], c[i][0][1], 0])
                    cube([c[i][1][0], c[i][1][1], 40], center = true);
            }
        if (!DECK_TOP_DOWN) translate([x[i], 0]) fit_riser(c[i][0], c[i][1]);
    }
    // the duct seam (legacy built-in duct only): both halves of the y = 0
    // joint crossing the shroud at +X — lug with its nut trap, the
    // full-height dovetail key, butt faces and the guard's half-bars on the
    // bed.  The crop reaches DT_DEPTH + 1 past the joint so the tail (which
    // sticks across it) is kept; the halves sit DT_DEPTH + 3 apart so it
    // clears the socket.  Lower one half onto the other.  The tail should
    // slide all the way down by hand with no wobble: tune DT_CLR (tight: up
    // 0.05; wobbly: down 0.05).  Top face up, as those quarters print.
    dxp = tot / 2 + gap + 20;
    dsp = (DT_DEPTH + 3) / 2;
    if (!DUCT_SPLIT) for (s = [-1, 1])
        translate([dxp - 72, s * dsp, up])
            intersection() {
                deck_quarter_installed(1, s, false);
                translate([52, s > 0 ? -DT_DEPTH - 1 : -26, -12])
                    cube([40, 26 + DT_DEPTH + 1, 64]);
            }
    // an outer key (the V key at y = 100): deck depth only, 10 mm of
    // engagement, like every key on a split-duct deck.  Just the key blocks and the
    // seam ribs under them, so nothing overhangs; lower one onto the other.
    ky = DT_KEYS_V[1][0];
    for (s = [-1, 1])
        fit_place(s * dsp, 40, ky)
            intersection() {
                deck_quarter_installed(s, 1, DECK_TOP_DOWN);
                translate([s > 0 ? -DT_DEPTH - 1 : -6, ky - 6, -12])
                    cube([DT_DEPTH + 7, 12, 14]);
            }
    // and the back edge key (the last V key): band skin, the lip beside it
    // on the bed.  Same crop and offsets as the outer key, out past the lip
    ke = DT_KEYS_V[len(DT_KEYS_V) - 1][0];
    for (s = [-1, 1])
        fit_place(s * dsp, -47, ke)
            intersection() {
                deck_quarter_installed(s, -1, DECK_TOP_DOWN);
                translate([s > 0 ? -DT_DEPTH - 1 : -6, ke - DT_EDGE_IN - 4, -12])
                    cube([DT_DEPTH + 7, DT_EDGE_IN + 4 + 6, 14]);
            }
}

// the race deck's fit test (2026-12-05): coupons cut out of the BLOWER
// deck, all top face down like its quarters.  The blower port with its
// guard plates and all four cradle columns: screw the real
// blower_cradle_low onto it with 4x M4 x 10 and slide the blower in, which
// checks the port lines up, the pilots self-tap, the foam ring seals and
// the blower's slide fit, before four quarters are printed.  The thrust
// cradles' back-left columns (the 92's and the 120's: the fan size is
// still open).  An outer key pair and the back edge key
// pair: lower one half onto the other, tune DT_CLR as in deck_fit_test.
// No prop duct seam.
module bdeck_fit_test() {
    gap = 8;
    c   = [fit_blw_port(), fit_tf_cols()];
    n   = len(c);
    tot = tot_before(c, gap, n) - gap;
    x   = [for (i = [0 : n - 1]) -tot / 2 + tot_before(c, gap, i) + c[i][1][0] / 2];
    for (i = [0 : n - 1])
        translate([x[i] - c[i][0][0], 0, 0]) fit_place(0, 0, c[i][0][1])
            intersection() {
                deck_whole_installed(true);
                translate([c[i][0][0], c[i][0][1], 0])
                    cube([c[i][1][0], c[i][1][1], 40], center = true);
            }
    // the key pairs, side by side in a column right of the coupons
    dsp = (DT_DEPTH + 3) / 2;
    kx  = tot / 2 + gap + 6 + dsp;
    ky  = DT_KEYS_V[1][0];
    ke  = DT_KEYS_V[len(DT_KEYS_V) - 1][0];
    for (s = [-1, 1]) {
        fit_place(kx + s * dsp, 14, ky)
            intersection() {
                deck_quarter_installed(s, 1, true);
                translate([s > 0 ? -DT_DEPTH - 1 : -6, ky - 6, -12])
                    cube([DT_DEPTH + 7, 12, 14]);
            }
        fit_place(kx + s * dsp, -24, ke)
            intersection() {
                deck_quarter_installed(s, -1, true);
                translate([s > 0 ? -DT_DEPTH - 1 : -6, ke - DT_EDGE_IN - 4, -12])
                    cube([DT_DEPTH + 7, DT_EDGE_IN + 4 + 6, 14]);
            }
    }
}


/* ==========================================================================
   ASSEMBLY PREVIEW — not printable, just a fit check.
   Deck top sits at z = 0.  +Y is the front.
   ========================================================================== */
module deck_preview() {
    color("Cornsilk", 0.55)
    translate([0, 0, -DECK_T])
        linear_extrude(DECK_T, convexity = 4)
            difference() {
                rrect([DECK_X, DECK_Y], 10, center = true);
                circle(d = DECK_HOLE_D);
                if (deck_slot()) translate([0, -DECK_Y / 2 + SLOT_BACK])
                    rrect([SLOT_X, SLOT_Y], 2, center = true);
            }
}

// ---- switches and wiring: bought parts, drawn for the preview only
// (assembly and mockup).  Nothing here is printed, and the routes are a
// suggestion: tape the wires where they lie best.
// The middle of a switch's bezel, on its back face, with the switch lying on
// its side on the deck: s = +1 the right-hand one, -1 the left.  Its body is
// centred on SW_POS[0]
function sw_c(s) = [s * (SW_POS[0] + (SW_DEPTH - SW_BEZEL_T) / 2),
                    SW_POS[1] + SW_BEZEL_D / 2, SW_BEZEL_D / 2];
// where a lead leaves its receptacle: t = +1 the front tab's, -1 the back one's
function sw_lead(s, t) = sw_c(s) + [-s * (SW_DEPTH + SW_SLEEVE[1]), t * SW_TAB_P / 2, 0];
// a wire lane beside a tray, on its inboard side, clear of the tray bar's
// leg: k = 0 the one against it, k lanes further in for more
function wire_lane(s, k) = s * (TRAY_X - tray_size()[0] / 2 - RET_LEG_FIT - RET_LEG_T - WIRE_OFF - WIRE_D / 2
                                - k * (WIRE_D + WIRE_GAP));
// where pack i's leads leave its inboard end (t = +1 the front one), and
// where a wire enters its connector (e = +1 the front end, x = +/-1 the pin)
function pack_lead(i, t) = [PACK_POS[i][0] - sign(PACK_POS[i][0]) * pack_size(i)[0] / 2,
                            PACK_POS[i][1] + t * PACK_LEAD_P / 2, PACK_H / 2];
function conn_end(i, e, x) = [CONN_POS[i][0] + x * CONN_PIN / 2,
                              CONN_POS[i][1] + e * (CONN_SIZE[0] / 2 + CONN_SEAL[1]), CONN_SIZE[2] / 2];

// the switch, standing on its tabs: bezel back face at z = 0, rocker up
module rocker_switch() {
    color("#222222") {
        translate([0, 0, -SW_DEPTH]) cylinder(d = SW_D, h = SW_DEPTH + EPS);
        difference() {
            cylinder(d = SW_BEZEL_D, h = SW_BEZEL_T);
            translate([0, 0, SW_BEZEL_T / 2]) cylinder(d = SW_CAP_D + 2 * SW_MARK / 2, h = SW_BEZEL_T);
        }
    }
    // the rocker, its "I" half pressed in, with its two white marks
    translate([0, 0, SW_BEZEL_T / 2]) rotate([SW_ROCK, 0, 0]) {
        color("#3c3c3c") cylinder(d = SW_CAP_D, h = SW_CAP_H);
        color("White") translate([0, 0, SW_CAP_H - EPS]) linear_extrude(SW_MARK / 2) {
            translate([0, -SW_CAP_D / 4]) square([SW_MARK, SW_CAP_D / 4], center = true);
            translate([0, SW_CAP_D / 4]) difference() {
                circle(d = SW_CAP_D / 4);
                circle(d = SW_CAP_D / 4 - 2 * SW_MARK);
            }
        }
    }
    // tabs, and the leads' receptacles pushed onto them
    for (t = [-1, 1]) translate([0, t * SW_TAB_P / 2, -SW_DEPTH]) {
        color("Silver") translate([-SW_TAB[0] / 2, -SW_TAB[1] / 2, -SW_TAB[2]]) cube(SW_TAB);
        color("#555555") translate([0, 0, -SW_SLEEVE[1]])
            cylinder(d = SW_SLEEVE[0], h = SW_SLEEVE[1] - SW_TAB[2] / 4);
    }
}

// a mated connector pair lying along y on the deck, centred on the origin:
// the socket half at the back, the slimmer plug half at the front
module conn_pair() {
    l = CONN_SIZE[0];  w = CONN_SIZE[1];  h = CONN_SIZE[2];
    color("#1c1c1c") {
        translate([-w / 2, -l / 2, 0]) cube([w, l * CONN_SPLIT, h]);
        translate([-w / 2 + CONN_STEP, -l / 2 + l * CONN_SPLIT - EPS, CONN_STEP])
            cube([w - 2 * CONN_STEP, l * (1 - CONN_SPLIT), h - 2 * CONN_STEP]);
        translate([-CONN_LATCH[0] / 2, -l / 2 + l * CONN_SPLIT - CONN_LATCH[1] / 2, h - EPS])
            cube(CONN_LATCH);
    }
    color("Goldenrod") for (e = [-1, 1], x = [-1, 1])
        translate([x * CONN_PIN / 2, e * l / 2, h / 2]) rotate([90, 0, 0])
            cylinder(d = CONN_SEAL[0], h = 2 * CONN_SEAL[1], center = true);
}

// a wire through the waypoints p, as a smooth curve (Catmull-Rom) that is
// kept from dipping into the deck
function wire_cr(a, b, c, d, t) = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                         + (3 * b - a - 3 * c + d) * t * t * t);
function wire_pts(p) = let(n = len(p) - 1)
    [for (i = [0 : n - 1], k = [0 : WIRE_STEPS - 1])
         let(q = wire_cr(p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, n)], k / WIRE_STEPS))
             [q[0], q[1], max(q[2], WIRE_D / 2)],
     p[n]];
module wire(p, c) {
    q = wire_pts(p);
    color(c) for (i = [0 : len(q) - 2]) hull() {
        translate(q[i]) sphere(d = WIRE_D);
        translate(q[i + 1]) sphere(d = WIRE_D);
    }
}
// two leads joined end to end: a in colour ca up to the join, b in cb on from it
module wire_join(a, ca, b, cb) {
    wire(a, ca);
    wire(b, cb);
    j = b[0];  v = b[1] - a[len(a) - 2];
    color("#333333") translate(j) rotate([0, 0, atan2(v[1], v[0])]) rotate([0, 90 - asin(v[2] / norm(v)), 0])
        cylinder(d = SPLICE[0], h = SPLICE[1], center = true);
}

// the lift circuit, on the right: rear pack -> connector -> red through the
// right-hand switch -> blower, whose leads come out of its top.  The
// switch's own leads are a red and a black one, and BOTH are in the + line:
// its black one joins the blower's red
module wiring_lift() {
    r  = WIRE_D / 2;
    xo = wire_lane(1, 0);  xi = wire_lane(1, 2);        // the switch's two leads run forward beside the tray
    bx = blw_x_out() + r + WIRE_GAP;                    // the blower's leads come down its cradle's end wall
    xk = bx + SPLICE[0] / 2;                            // ... and the black one's join lies along that wall
    xp = tf_base()[0] / 2 + WIRE_OFF + r;               // the pack's leads pass the thrust cradle's base
    cs = function(x) conn_end(0, -1, x);
    cn = function(x) conn_end(0, 1, x);
    ys = SW_POS[1] + SW_BEZEL_D + 2 * r;                // the lanes start just ahead of the switch
    yk = cn(-1)[1] + 6 * r + SPLICE[1] / 2;             // the joins ahead of the connector
    yw = [yk + SPLICE[1] / 2 + 4 * r, blw_y1() - 3 * r];    // where the black and the red lead climb the wall
    up = function(y) [[bx + r, y, 3 * r], [bx, y, blw_zt() / 3], [bx, y, blw_zt() - 4 * r],
                      [bx - 2 * r, y, blw_zt() + r], [bx - 8 * r, y, blw_zt() + r]];
    translate(CONN_POS[0]) conn_pair();
    // the pack's leads into the connector's back end, red on the outboard pin
    for (x = [-1, 1]) let(p = pack_lead(0, x), lane = xp + (x + 1) / 2 * (WIRE_D + WIRE_GAP))
        wire([p, [lane + 2 * r, p[1] + 2 * r, p[2] / 2], [lane, p[1] + 10 * r, r], [lane, cs(x)[1] - 8 * r, r],
              cs(x) - [0, 3 * r, cs(x)[2] / 2], cs(x)], x > 0 ? "Red" : "#111111");
    // connector red: a hairpin round its front end and back to the switch's back tab
    wire_join([sw_lead(1, -1), sw_lead(1, -1) + [-3 * r, 2 * r, -SW_BEZEL_D / 4], [xi + 2 * r, sw_lead(1, 1)[1], r],
               [xi, ys, r], [xi, CONN_POS[0][1], r]], "Red",
              [[xi, CONN_POS[0][1], r], [xi, cn(1)[1] + 2 * r, r], [xi - 2 * r, cn(1)[1] + 6 * r, r],
               [cn(1)[0] + 3 * r, cn(1)[1] + 7 * r, r], [cn(1)[0], cn(1)[1] + 3 * r, cn(1)[2] / 2], cn(1)], "Red");
    // the switch's front tab forward along the tray, then across to the blower's red
    wire_join([sw_lead(1, 1), sw_lead(1, 1) + [-2 * r, 3 * r, -SW_BEZEL_D / 4], [xo, ys, r], [xo, yk, r]], "#111111",
              concat([[xo, yk, r], [xo, yk + SPLICE[1] / 2 + r, r], [xo - 3 * r, yw[1] - r, r], [bx + 6 * r, yw[1], r]],
                     up(yw[1])), "Red");
    // connector black forward to the blower's black
    wire_join([cn(-1), cn(-1) + [0, 2 * r, -r], [xk, cn(-1)[1] + 6 * r, r], [xk, yk, r]], "#111111",
              concat([[xk, yk, r], [xk, yk + SPLICE[1] / 2 + r, r]], up(yw[0])), "#111111");
}

// the thrust circuit, on the left: front pack -> connector -> red through
// the left-hand switch -> thrust fan, whose leads come off its top corner.
// (Its blue and yellow leads are left out: PWM open, tach unused.)
module wiring_thrust() {
    r  = WIRE_D / 2;
    xo = wire_lane(-1, 0);  xk = wire_lane(-1, 2);      // red and black run back beside the tray
    xb = -tf_base()[0] / 2 - WIRE_OFF - 3 * r;          // just outboard of the cradle's base
    yf = tf_centre_y() + tf_base()[1] / 2;              // the base's front edge
    ft = [-TF_SIZE / 2 + 3 * r, tf_centre_y() + TF_Y, tf_zt() + r];     // on the fan's top, at its corner
    cs = function(x) conn_end(1, -1, x);
    cn = function(x) conn_end(1, 1, x);
    ys = SW_POS[1] + SW_BEZEL_D + 2 * r;                // the lanes end just ahead of the switch
    // the fan's red lead: from its join beside the base up to the fan's top
    // (the black one runs beside it, 3 r further forward)
    fr = [[xb, yf - 12 * r, r], [xb + r, yf - 18 * r, 2 * r], [xb + 3 * r, yf - 24 * r, tf_zt() / 4],
          [-TF_SIZE / 2 - 8 * r, ft[1] + 2 * r, 3 * tf_zt() / 4], [-TF_SIZE / 2 - 4 * r, ft[1], tf_zt() + r], ft];
    translate(CONN_POS[1]) conn_pair();
    // the pack's leads into the connector's front end, red on the outboard pin
    for (x = [-1, 1]) let(p = pack_lead(1, x))
        wire([p, [p[0] + 4 * r, p[1] - r, p[2] / 2], [cn(x)[0], p[1] - 10 * r, r], [cn(x)[0], cn(x)[1] + 10 * r, r],
              cn(x) + [0, 3 * r, -r], cn(x)], x < 0 ? "Red" : "#111111");
    // connector red back along the tray to the switch's front tab
    wire_join([cs(-1), cs(-1) - [0, 2 * r, r], [cs(-1)[0] - 2 * r, cs(-1)[1] - 9 * r, r],
               [xo + r, cs(-1)[1] - 22 * r, r], [xo, ys + 5 * SPLICE[1] / 2, r]], "Red",
              [[xo, ys + 5 * SPLICE[1] / 2, r], [xo, ys, r], sw_lead(-1, 1) + [2 * r, 3 * r, -SW_BEZEL_D / 4],
               sw_lead(-1, 1)], "Red");
    // the switch's back tab round to the fan's red
    wire_join([sw_lead(-1, -1), sw_lead(-1, -1) + [3 * r, -r, -SW_BEZEL_D / 4],
               [(sw_lead(-1, -1)[0] + xb) / 2, yf - 5 * r, r], fr[0]], "#111111", fr, "Red");
    // connector black back down the next lane to the fan's black
    wire_join([cs(1), cs(1) - [0, 2 * r, r], [cs(1)[0] - r, cs(1)[1] - 9 * r, r], [xk, cs(1)[1] - 24 * r, r],
               [xk, ys + SPLICE[1], r]], "#111111",
              concat([[xk, ys + SPLICE[1], r], [xk, ys, r], [(xk + xb) / 2 + r, yf + 2 * r, r]],
                     [for (q = fr) q + [0, 3 * r, 0]]), "#111111");
}

module assembly(skirt = true) {
    drop     = DECK_PRINTED ? sock_d() : 0;   // parts sit in pockets, or on the skin
    face     = TUBE_H + HUB_T;              // motor face height (the duct sits
                                            // on the skin: no pocket drop)
    prop_top = face - PROP_DROP;
    dowel_y  = DECK_Y / 2 + STAND_OVERHANG;

    // ---- rule checks, printed to the Console
    ridge = (DECK_PRINTED && DECK_LIP) ? 2 * LIP_RIDGE : 0;
    echo(str("RULE 3a  craft with skirt: ", DECK_X + ridge + 2 * SKIRT_OVER, " x ",
             DECK_Y + ridge + 2 * SKIRT_OVER, " mm  (limit 400 x 400)",
             (max(DECK_X, DECK_Y) + ridge + 2 * SKIRT_OVER > 400) ? "  <<< TOO BIG" : "  ok"));
    echo(str("RULE 3e  dowel is ", SKIRT_OVER + ridge / 2 - STAND_OVERHANG,
             " mm behind the skirt's front edge  (limit 30)",
             (SKIRT_OVER + ridge / 2 - STAND_OVERHANG > 30) ? "  <<< TOO FAR BACK" : "  ok"));
    assert(LUG_R + INLET_ACC_D / 2 < TUBE_BORE / 2 + INLET_R + 1,
           "lug access hole runs off the bellmouth");
    assert(TUBE_BORE / 2 + INLET_R <= CAGE_OD / 2,
           "bellmouth wider than the cage rim");
    echo(str("FIT      propeller to cage underside: ", PROP_DROP - HUB_T,
             " mm", (PROP_DROP - HUB_T < 3) ? "  <<< TOO CLOSE, check PROP_DROP" : "  ok"));
    assert(GRID_OPEN + DT_CLR <= 7,
           "assembled guard opening over 7 mm at a seam (3/8\" dowel rule)");
    assert(DUCT_SPLIT || LUG_R * sin(LUG_PHASE) - LUG_D / 2 - DT_BLOCK[1] / 2 > 2,
           "a cage lug fouls a duct dovetail key — check LUG_PHASE");
    // fan_duct (always run: the part uses these numbers)
    assert(TIP_CLR >= 1.5, "under 1.5 mm between the propeller's tips and the duct: it will touch");
    assert(FD_SCREW_R - TF_HEAD_D / 2 >= TUBE_BORE / 2 + FD_WALL + 1 - EPS,
           "a duct base screw's head is under 1 mm off the shroud: raise FD_SCREW_R");
    assert(FD_SCREW_L - FD_FOOT_T >= 6, "the duct's base screws reach under 6 mm into the deck");
    assert(FD_SCREW_L - FD_FOOT_T < -deck_bed_z() - 1, "the duct's base screws poke out under the deck");
    assert(fd_foot_r() <= GUARD_OD / 2, "fan_duct's foot runs off the guard's solid rim");
    assert(FD_SCREW_R + FD_EAR_D / 2 <= FLANGE_OD / 2,
           "a duct ear sticks out past the circle the packs keep clear of");
    assert(FD_SCREW_R * sin(45) - FD_COL_D / 2 >= DT_BLOCK[1] / 2 + 2,
           "a duct screw column runs into a joint");
    for (p = fd_screws(), i = [0 : LUG_N - 1])
        assert(norm(p - LUG_R * [cos(LUG_PHASE + i * 360 / LUG_N), sin(LUG_PHASE + i * 360 / LUG_N)])
               >= LUG_D / 2 + TF_HEAD_D / 2 + 2 || !DUCT_SPLIT,
               "a cage lug stands over a duct base screw: check LUG_PHASE");
    assert(DECK_SKIN >= 3 * LAYER_H - EPS && DECK_BAND_SKIN >= 3 * LAYER_H - EPS
           && SOCK_FLOOR >= 3 * LAYER_H - EPS,
           "a skin over a bridge is under 3 layers: it will leak");
    assert(!DECK_TOP_DOWN || (FIRST_LAYER_H + 2 * LAYER_H <= min(DECK_SKIN, DECK_BAND_SKIN) + EPS),
           "the top-down skin is under 3 layers on the bed: it will leak");
    assert(abs((DECK_RIB_H - FIRST_LAYER_H) / LAYER_H - round((DECK_RIB_H - FIRST_LAYER_H) / LAYER_H)) < 0.01,
           "DECK_RIB_H is off the layer grid: the skin's bridge would start mid-layer");
    assert(DT_BLOCK[1] / 2 - DT_DEPTH - DT_CLR >= 1.6,
           "dovetail socket wall under 1.6 mm — widen DT_BLOCK");
    assert(DT_BLOCK[0] - DT_TIP - 2 * DT_CLR >= 3.2,
           "dovetail socket end walls under 1.6 mm — lengthen DT_BLOCK");
    assert(DT_DUCT_R - DT_TIP / 2 - DT_CLR > TUBE_BORE / 2 + 1,
           "duct dovetail breaks into the bore — raise DT_DUCT_R");
    echo(str("DUCT     bore ", TUBE_BORE, " (", TIP_CLR, " mm round the ", PROP_D, " propeller);  ",
             DUCT_SPLIT ? str("fan_duct, its own part: wall ", FD_WALL, ", foot to r ", fd_foot_r(),
                              ", 4x M4 x ", FD_SCREW_L, " at r ", FD_SCREW_R, " on the diagonals, ",
                              FD_SCREW_L - FD_FOOT_T, " mm into the deck; cage lugs at r ", LUG_R,
                              ", ", LUG_PHASE, " + 60k degrees")
                        : str("built into the quarters; lug edge to dovetail key: ",
                              LUG_R * sin(LUG_PHASE) - LUG_D / 2 - DT_BLOCK[1] / 2, " mm"),
             ";  quarter print height: ",
             (BLOWER || DUCT_SPLIT ? 0 : TUBE_H) + DECK_BAND_SKIN + LIP_H, " mm"));

    // ---- blower checks (always run: the bdeck parts use these numbers)
    nz_top   = THRUST == "fan" ? tf_centre_y() + tf_base()[1] / 2  // thrust fan base's front edge
             : slot_centre()[1] + nz_out_y() / 2 + NZ_FLANGE;   // ... or the nozzle pocket's
    pk       = [blw_y0() - CR_EAR - SOCK_FIT, blw_y1() + CR_EAR + SOCK_FIT]; // cradle pocket, y
    pkx      = blw_x_out() + SOCK_FIT;                           // ... and +/-x
    nz_gap   = pk[0] - (nz_top + SOCK_FIT);
    bin_gap  = (BIN_POS[1] - bin_size()[1] / 2 - SOCK_FIT) - pk[1];
    tray_gap = (TRAY_X - tray_size()[0] / 2 - SOCK_FIT) - pkx;
    assert(abs(BLW_CLR + BLW_IN_T - (GRID_OPEN + BLW_WALL)) < 0.01,
           "the cradle's base moved: printed bdeck pockets no longer take it");
    assert(blw_plate_gap() <= 7, "port guard: an edge opening is over 7 mm");
    // the cradle's port flares from the opening to the deck's port: the
    // opening inside the port wherever BLW_OUT_THICK puts it, and the flare
    // under 45 degrees (it overhangs as the base prints)
    let(dy = blw_pd() / 2 - BLW_OUT_W / 2 - abs(BLW_OUT_THICK) * BLW_OUT_SHIFT,
        fl = BLW_STEP + 2 * BLW_OUT_SHIFT)
        assert(dy >= 0 && BLW_STEP >= 0 && fl <= CR_BASE && abs(BLW_OUT_THICK) <= 1,
               "the cradle's port does not flare cleanly from the opening to the deck's port");
    assert(nz_gap >= SOCK_RIM && bin_gap >= SOCK_RIM && tray_gap >= SOCK_RIM,
           "the cradle's pocket runs into another pocket");
    assert(CR_SCREW_L - CR_BASE >= 6, "base screws reach under 6 mm into the deck");
    assert(CR_SCREW_L - CR_BASE < -deck_bed_z() - sock_d() - 1, "base screws poke out under the deck");
    // the blower sits wherever the foam lets it: the window has to cover
    // the inlet from half squeezed to not squeezed at all
    assert(BLW_GASKET >= BLW_FOAM / 2 && BLW_GASKET <= BLW_FOAM
           && BLW_GUARD_ZONE / 2 - BLW_INLET_D / 2 >= max(BLW_FOAM - BLW_GASKET, BLW_GASKET - BLW_FOAM / 2),
           "the inlet window misses the inlet at some foam height");
    assert(CR_WIN >= BLW_CLR + BLW_IN_T + 1, "an end-wall window runs past the inlet face");
    assert(blw_b() - BLW_INLET_OFF - BLW_GUARD_ZONE / 2 >= 3 && blw_zc() - BLW_GUARD_ZONE / 2 - (CR_BASE - sock_d()) >= 3,
           "the inlet window runs off the front cheek");
    assert(CR_EAR_X + CR_EAR_W / 2 <= blw_x_out(), "a base ear sticks out past the cradle's end");
    // no key block may land in the cradle's pocket: V keys (on x = 0, which
    // crosses it) by y, H keys (on y = 0) by x when y = 0 crosses it
    for (k = DT_KEYS_V)
        assert(k[0] - DT_BLOCK[0] / 2 > pk[1] || k[0] + DT_BLOCK[0] / 2 < pk[0],
               "a dovetail key lands in the blower cradle's pocket");
    for (k = DT_KEYS_H)
        assert(pk[0] > DT_BLOCK[1] / 2 || pk[1] < -DT_BLOCK[1] / 2 || abs(k[0]) - DT_BLOCK[0] / 2 > pkx,
               "a dovetail key lands in the blower cradle's pocket");
    echo(str("BLOWER   port ", blw_pw(), " x ", blw_pd(), " in the deck; in the cradle the ", BLW_OUT_L, " x ", BLW_OUT_W,
             " opening flaring to it, straight down; cradle inside ", 2 * blw_x_in(), " x ",
             blw_y_in() - blw_y_lab(),
             CRADLE_LOW ? str(", the front cheek a D", BLW_GUARD_ZONE, " scallop that blower_guard sits in (", GRID_OPEN,
                              " mm slots between ", BLW_BAR, " x ", BG_T, " bars over the inlet)")
                        : str(", window ", BLW_GUARD_ZONE),
             ";  deck port guard plates ", BLW_BAR,
             " x ", BLW_BAR_H, " chamfered ", GRID_CHAMF, " (edge opening ", blw_plate_gap(), ");  ",
             CRADLE_LOW ? "low cradle " : "cradle ", 2 * blw_x_out(), " x ", blw_y1() - blw_y0(), ", its top ",
             CRADLE_LOW ? blw_zb() + BLW_LOW_H : blw_zt(), " mm above the deck (the blower's top ", blw_zt(),
             ");  pocket to nozzle / bin / tray pockets ",
             nz_gap, " / ", bin_gap, " / ", tray_gap, " mm;  base screws into the deck ",
             CR_SCREW_L - CR_BASE, " mm;  blower on ", BLW_GASKET, " mm of foam, no screws"));

    // ---- thrust fan checks (always run: the tfan parts use these numbers)
    tf_b     = tf_base();
    tf_stack = [tf_y_ob(), tf_y_gf()];                         // the box, y
    assert(tf_stack[0] >= -tf_b[1] / 2 && tf_stack[1] <= tf_b[1] / 2,
           "the fan's cradle runs off its base: move TF_Y");
    assert(2 * tf_x_out() <= tf_b[0], "the cradle's end walls run off its base");
    assert(tf_rail() >= 2.4, "card guide rails under 2.4 mm: narrow TF_CARD_W");
    assert(TF_CARD_W >= TF_WIN_D + 1, "a throttle card is narrower than the inlet window");
    assert(TF_WIN_D / 2 + 2 <= tf_x_in() && tf_win_bot() >= 1
           && TF_SIZE - tf_win_bot() - TF_WIN_D >= 1, "a fan guard window runs off its plate");
    assert(BLOWER || tf_cage_gap() >= TF_CAGE_MIN, "the fan's card guide runs into the cage ring: lower TF_Y or TF_FWD");
    assert(tf_bolt_x_120() - tf_bolt_x_92() >= TF_COL_D + 2,
           "the deck's 92 and 120 screw columns run together");
    assert(abs(tf_bolt_x() - (TF_BIG ? tf_bolt_x_120() : tf_bolt_x_92())) < 0.01,
           "the cradle's base screws miss the deck's columns");
    // both cradles' bases clear of the skirt tape's lap, at their back
    // corners (the deck's back edge bows, so the corners are the tight spot)
    tf_tape = [for (b = [[nz_out_x() + 2 * NZ_FLANGE, nz_out_y() + 2 * NZ_FLANGE], TF_BASE_120])
               (tf_centre_y() - b[1] / 2) + tape_line_y(b[0] / 2)];
    assert(!(BLOWER || DUCT_SPLIT) || min(tf_tape) >= TAPE_CLR,
           "a thrust fan cradle's base sits on the skirt tape's lap: raise TF_FWD (on the prop deck the cage ring and the duct's foot hold it back)");
    assert(BLOWER || DUCT_SPLIT || min(tf_tape) >= -TAPE_PROP_SHORT,
           "on the legacy prop deck a thrust fan cradle's base sits over TAPE_PROP_SHORT onto the skirt tape's lap");
    assert(BLOWER || tf_duct_gap0() - tf_fwd() >= TF_DUCT_CLR,
           "the thrust cradle's base runs onto the duct's foot (legacy: its seam key): lower TF_FWD");
    assert(TF_BASE_SCREW_L - TF_BASE >= 6, "the fan cradle's base screws reach under 6 mm into the deck");
    assert(TF_BASE_SCREW_L - TF_BASE < -deck_bed_z() - sock_d() - 1, "the fan cradle's base screws poke out under the deck");
    assert(tf_bolt_x() - TF_HEAD_D / 2 >= tf_x_out() + 2, "a fan cradle base screw head runs into an end wall");
    assert(tf_bolt_x() + TF_COL_D / 2 <= tf_b[0] / 2 && TF_BOLT_Y + TF_COL_D / 2 <= tf_b[1] / 2,
           "a fan cradle base screw column runs off the base");
    echo(str("THRUST   ", THRUST == "fan" ? "fan, the deck's slot left solid" : "nozzle over the slot",
             ".  ", TFAN, " mm fan, ", CRADLE_LOW ? "low cradle " : "cradle ", 2 * tf_x_out(),
             " x ", tf_stack[1] - tf_stack[0], " on a ", tf_b[0], " x ", tf_b[1],
             " base; fan axis ", tf_zc(), " mm, cradle top ", CRADLE_LOW ? tf_zb() + TF_LOW_H : tf_zt(),
             " mm above the deck (the fan's top ", tf_zt(), ")",
             CRADLE_LOW ? str(", both faces D", TF_WIN_D, " scallops that tfan_guard's plates sit in (outlet: ", GRID_OPEN,
                              " mm slots between ", TF_BAR, " x ", TF_OUT_T, " bars; inlet: a honeycomb, ", GRID_OPEN,
                              " across the flats, ", TF_CH_WEB, " walls)") : "",
             "; the fan cradle's base centre ", tf_fwd(), " mm forward of the slot's",
             THRUST == "fan" ? "" : " (the nozzle stays on it)",
             BLOWER ? "" : str(" (card guide to the cage ring ", tf_cage_gap(), " mm, base to the duct's ",
                               DUCT_SPLIT ? "foot " : "key ", tf_duct_gap0() - tf_fwd(), " mm)"),
             "; fan slides in, no screws; base screws at x ", tf_bolt_x(),
             " (the deck has columns at x ", tf_bolt_x_92(), " and ", tf_bolt_x_120(), ", y ", tf_centre_y(), " +/- ", TF_BOLT_Y, ")",
             ", ", TF_BASE_SCREW_L - TF_BASE, " mm into the deck; swiss-cheese cards: ", tf_ch_count(), " holes on the guard's honeycomb lattice (pitch ",
             tf_ch_pitch(), ", centres r ", tf_ch_r0(), " to ", tf_ch_r1(), "), cards 1 to ", len(TF_CARD_SET), " d ", TF_CARD_SET,
             " mm = ", round(tf_ch_area(min(TF_CARD_SET)) / 10) / 10, " to ",
             round(tf_ch_area(max(TF_CARD_SET)) / 10) / 10, " cm2 of holes in front of the ",
             round(tf_annulus() / 10) / 10, " cm2 blade annulus"));

    // ---- battery packs: two 12 V bricks taped down, clear of the fan's
    // pocket, the stand and the deck edge (the taped switches go round them)
    for (i = [0 : len(PACK_POS) - 1]) let(p = PACK_POS[i], pk_s = pack_size(i) / 2) {
        assert(abs(p[0]) + pk_s[0] <= DECK_X / 2 - 2 && abs(p[1]) + pk_s[1] <= DECK_Y / 2 - 2,
               "a pack reaches the deck edge: move PACK_POS");
        assert(p[1] > 0 || abs(p[0]) - pk_s[0] >= tf_base()[0] / 2 + 2,
               "a pack runs into the nozzle pocket: move PACK_POS");
        assert(p[1] < 0 || abs(p[0]) - pk_s[0] >= STAND_X / 2 + 2,
               "a pack runs into the stick stand: move PACK_POS");
        assert(norm([abs(p[0]) - pk_s[0], abs(p[1]) - pk_s[1]]) >= FLANGE_OD / 2 + 1,
               "a pack's inner corner is under the cage ring: move PACK_POS");
        // ... and of the coin bin and the taped switches (a switch body
        // runs SW_BEZEL_D forward of SW_POS and inboard of its bezel)
        assert(abs(p[0] - BIN_POS[0]) - pk_s[0] - bin_size()[0] / 2 >= BIN_CLR
               || abs(p[1] - BIN_POS[1]) - pk_s[1] - bin_size()[1] / 2 >= BIN_CLR,
               "a pack runs into the coin bin: move PACK_POS or BIN_POS");
        for (s = sw_sides())
            assert(abs(p[0] - s * SW_POS[0]) >= pk_s[0] + SW_DEPTH + SW_SLEEVE[1]
                   || p[1] + pk_s[1] <= SW_POS[1] - 1 || p[1] - pk_s[1] >= SW_POS[1] + SW_BEZEL_D + 1,
                   "a pack runs into a taped switch: move PACK_POS or SW_POS");
    }
    // ---- coin bin: on the centreline between the lift fan and the stand.
    // The blower cradle's pocket is checked above (bin_gap); on the prop
    // deck the lift fan's edge is fan_duct's foot, and the bin's back
    // corners are what reach it
    bin_s     = bin_size() / 2;
    bin_stand = (DECK_Y / 2 - STAND_Y) - (BIN_POS[1] + bin_s[1]);
    bin_r     = norm([max(abs(BIN_POS[0]) - bin_s[0], 0), BIN_POS[1] - bin_s[1]]);
    bin_fan   = BLOWER ? bin_gap
              : DUCT_SPLIT ? bin_r - fd_foot_r()
              // legacy: the built-in duct's wall, and its seam key on x = 0
              : min(bin_r - (TUBE_BORE / 2 + TUBE_WALL),
                    max(abs(BIN_POS[0]) - bin_s[0] - DT_BLOCK[1] / 2,
                        BIN_POS[1] - bin_s[1] - tf_duct_r()));
    assert(abs(BIN_POS[0]) - bin_s[0] >= STAND_X / 2 + BIN_CLR || bin_stand >= BIN_CLR,
           "the coin bin runs into the stick stand: move BIN_POS");
    assert(bin_fan >= BIN_CLR, "the coin bin runs into the lift fan (its cradle, the duct's foot, or the legacy duct's wall or seam key): move BIN_POS");
    // ---- skirt tape: what sits on its lap.  The screwed cradles are
    // asserted above; the taped-down parts only reported (they can go on
    // over the skirt tape, but then come off with it)
    let(t = [THRUST == "fan" ? ["thrust base", tape_box_clr([0, tf_centre_y()], tf_base())]
                             : ["nozzle flange", tape_box_clr(slot_centre(), [nz_out_x() + 2 * NZ_FLANGE,
                                                                             nz_out_y() + 2 * NZ_FLANGE])],
             ["rear pack", tape_box_clr(PACK_POS[0], pack_size(0))],
             ["front pack", tape_box_clr(PACK_POS[1], pack_size(1))],
             ["bin", tape_box_clr(BIN_POS, bin_size())],
             ["trays", tape_box_clr([TRAY_X, TRAY_Y], tray_size())],
             ["stand", tape_box_clr([0, DECK_Y / 2 - STAND_Y / 2], [STAND_X, STAND_Y])]])
        echo(str("TAPE     ", SKIRT_TAPE_W, " mm tape: ", round(10 * tape_wall_run()) / 10, " mm up the lip, laps ",
                 round(10 * tape_lap()) / 10, " mm onto the top face", TAPE_MARK ? " (engraved marks there)" : "",
                 ".  Clear of the lap (mm, negative = on it): ",
                 [for (e = t) str(e[0], " ", round(10 * e[1]) / 10)]));
    // ---- deck marks: every label is whole on one quarter, inside the
    // tape's lap, clear of the other labels, and either inside the outline
    // it names or clear of every outline.  The boxes are upper bounds
    // (DECK_LABEL_ASPECT), so the real letters have more room than this
    if (deck_marks()) {
        mk_l  = deck_labels();
        mk_b  = deck_mark_boxes();
        mk_bc = [for (l = mk_l) deck_label_c(l)];
        mk_bs = [for (l = mk_l) deck_label_s(l)];
        mk_off = DECK_MARK_W + DECK_LABEL_GAP - EPS;       // off an outline's footprint
        assert(DECK_LABEL_S * DECK_LABEL_STROKE >= DECK_MARK_W - EPS,
               "the small labels' strokes are thinner than the outlines: raise DECK_LABEL_S");
        for (i = [0 : len(mk_l) - 1]) let(c = mk_bc[i], s = mk_bs[i], name = mk_l[i][0]) {
            assert(abs(c[0]) - s[0] / 2 >= DECK_LABEL_GAP && abs(c[1]) - s[1] / 2 >= DECK_LABEL_GAP,
                   str("the deck label ", name, " lies across a joint between the quarters"));
            assert(tape_line_y(abs(c[0]) + s[0] / 2) >= abs(c[1]) + s[1] / 2
                   && tape_line_x(abs(c[1]) + s[1] / 2) >= abs(c[0]) + s[0] / 2,
                   str("the deck label ", name, " runs under the skirt tape"));
            for (b = mk_b)
                assert(box_inside(c, s, b[0], b[1]) >= 0 || box_gap(c, s, b[0], b[1]) >= mk_off,
                       str("the deck label ", name, " runs into an outline: move it or the part"));
            if (i > 0) for (j = [0 : i - 1])
                assert(box_gap(c, s, mk_bc[j], mk_bs[j]) >= DECK_LABEL_GAP,
                       str("the deck labels ", name, " and ", mk_l[j][0], " run into each other"));
            // the lift fan's outline: the blower cradle's foot (the label
            // in it keeps off the port), or fan_duct's foot ring
            if (!DECK_SOCKETS && BLOWER)
                assert(name == "BLOWER"
                       ? box_inside(c, s, [0, BLW_Y], [2 * blw_x_in(), 2 * (blw_y_in() - BLW_Y)]) >= 0
                         && box_gap(c, s, blw_port_box()[0], blw_port_box()[1]) >= DECK_LABEL_GAP
                       : box_gap(c, s, blw_foot_box()[0], blw_foot_box()[1]) >= mk_off,
                       str("the deck label ", name, " runs into the blower cradle's outline"));
            if (!DECK_SOCKETS && !BLOWER)
                assert(norm([max(abs(c[0]) - s[0] / 2, 0), max(abs(c[1]) - s[1] / 2, 0)]) >= fd_foot_r() + mk_off,
                       str("the deck label ", name, " runs into fan_duct's outline"));
        }
        echo(str("MARKS    ", len(mk_b) + (DECK_SOCKETS ? 0 : 1), " outlines and ", len(mk_l),
                 " labels engraved on the top face, ", DECK_MARK_W, " mm lines one layer deep, letters ",
                 DECK_LABEL_S, " / ", DECK_LABEL_H, " / ", DECK_LABEL_BIG, " mm; the thrust fan's outline is the ",
                 THRUST == "fan" ? str(TFAN, " mm cradle's") : "nozzle's"));
    }
    // ---- balance: the loaded craft's centre of mass, +x right, +y forward.
    // The trays are symmetric, so they only add mass; the packs do the trimming
    bal = concat([[G_DECK + G_SKIRT + (skp_deck() ? G_SKPAD : 0), [0, 0]], [2 * G_TRAY, [0, TRAY_Y]],
                  BLOWER ? [G_BLOWER, [0, BLW_Y]] : [G_PROP_FAN, [0, 0]],
                  THRUST == "fan" ? [G_TFAN, [0, tf_centre_y() + TF_Y]] : [G_NOZZLE, slot_centre()],
                  [G_BIN, BIN_POS], [G_STAND, [0, DECK_Y / 2 - STAND_Y / 2]],
                  [2 * G_SWITCH, [0, SW_POS[1] + SW_BEZEL_D / 2]]],
                 [for (p = PACK_POS) [G_PACK, p]]);
    bal_m = vsum([for (b = bal) b[0]]);
    bal_c = [for (k = [0, 1]) round(10 * vsum([for (b = bal) b[0] * b[1][k]]) / bal_m) / 10];
    // the race configurations (low cradles, either thrust fan, either deck)
    // are held to BAL_TARGET (the 120 mm fan has its own layout since
    // 2026-12-05: TRAY_Y, PACK_POS, PACK_TURN, SW_POS); the tall cradles,
    // the nozzle and the legacy deck only to BAL_MAX, since nothing is laid
    // out for them
    bal_race = THRUST == "fan" && CRADLE_LOW && (BLOWER || DUCT_SPLIT);
    assert(norm(bal_c) <= BAL_MAX, "the loaded craft's centre of mass is off the cushion's centre: move PACK_POS");
    assert(!bal_race || norm(bal_c) <= BAL_TARGET,
           "the race build's centre of mass is over BAL_TARGET off the deck centre: move PACK_POS (y only: x cancels by symmetry)");
    echo(str("BAL      loaded craft ~", bal_m, " g, centre of mass ", bal_c,
             " mm from the deck centre (+x right, +y forward), ",
             norm(bal_c) <= BAL_TARGET ? "on target" : "OFF TARGET", " (", BAL_TARGET,
             " mm); coin bin to the stand / the lift fan ", round(10 * bin_stand) / 10, " / ",
             round(10 * bin_fan) / 10, " mm; trim by sliding the front pack along y, ~1 mm per 10 mm"));
    echo(str("RULE 3f-ii  two 12.0 V packs (10 x 1.2 V by label), one per motor, never in series: ",
             "no two points exceed 12.0 V.  Labels face up, taped clear of them; packs peel off for impound (2a).  ",
             SWITCHES, " switch", SWITCHES == 2 ? "es" : "", " (3f-iii: one per motor)"));

    if (DECK_PRINTED) color("WhiteSmoke") deck_printed(); else deck_preview();
    under = !DECK_PRINTED ? DECK_T                      // where the guard's face sits
          : DECK_SOCKETS ? SOCK_D + SOCK_FLOOR : DECK_SKIN;

    // skirt, roughly as it looks inflated
    if (skirt) color("SkyBlue", 0.18)
        translate([0, 0, -DECK_T - 34])
            linear_extrude(34)
                rrect([DECK_X + 2 * SKIRT_OVER, DECK_Y + 2 * SKIRT_OVER], 24, center = true);

    // printed deck: the guard is part of the quarters and the duct is
    // fan_duct (below) — only the foam-board path still places the separate
    // glued-on fan parts
    if (!DECK_PRINTED) {
        color("DimGray")   translate([0, 0, -under]) mirror([0, 0, 1]) fan_guard();
        color("SteelBlue") fan_tube();
    }
    if (BLOWER) {
        // the blower (preview only: a block on its outlet edge with its
        // inlet ring on the front face) and its cradle
        color("DimGray") difference() {
            translate([-blw_b(), BLW_Y - BLW_H / 2, blw_zb()]) cube([BLW_SIZE, BLW_H, BLW_SIZE]);
            translate([blw_inlet_x(), BLW_Y + BLW_H / 2 - 1, blw_zc()]) rotate([-90, 0, 0])
                cylinder(d = BLW_INLET_D, h = 2);
            translate([0, 0, blw_zb() - 1]) linear_extrude(3) blw_opening_2d();
        }
        color("Teal") blower_cradle_installed(CRADLE_LOW);
        if (CRADLE_LOW) color("Orange") blower_guard_installed();
    } else {
        if (DECK_PRINTED && DUCT_SPLIT) color("SteelBlue") fan_duct();
        color("Teal") translate([0, 0, TUBE_H])
            if (MOTOR_TYPE == "HS390") fan_cage_hs390(); else fan_cage();

        // motor and propeller, preview only
        color("Gray", 0.8) translate([0, 0, face])
            if (MOTOR_TYPE == "HS390") cylinder(d = HS_CAN_D, h = HS_LEN);
            else cylinder(d = MOTOR_CAN_D, h = MOTOR_LEN);
        color("Black", 0.6) {
            translate([0, 0, prop_top - PROP_HUB_T]) cylinder(d = 20, h = PROP_HUB_T);
            translate([0, 0, prop_top - PROP_HUB_T / 2])
                cylinder(d = PROP_D, h = 2, center = true);
        }
    }

    // over the slot, blowing backwards: the thrust fan in its cradle with
    // card TF_CARD_N in, or the nozzle with a "12" in it
    if (THRUST == "fan") {
        color("Chocolate") translate([0, tf_centre_y(), sock_d() - drop]) tfan_cradle_installed(CRADLE_LOW);
        if (CRADLE_LOW) color("Orange") translate([0, tf_centre_y(), sock_d() - drop]) tfan_guard_installed();
        color("DarkSlateGray") translate([0, tf_centre_y() + TF_Y, tf_zb() + sock_d() - drop]) tfan_body();
        color("Gold")
            translate([TF_CARD_W / 2, tf_centre_y() + tf_y_if() + CARD_CLEAR / 2,
                       (CRADLE_LOW ? tf_zb() : tf_zt() - tf_card_len()) + sock_d() - drop])
                rotate([0, 0, 180]) rotate([90, 0, 0]) tfan_card(TF_CARD_N);   // its bed face to the fan, head forward
    } else {
        color("Chocolate")
            translate([0, -DECK_Y / 2 + SLOT_BACK, -drop]) nozzle();
        if (NOZZLE_V == 2)
            color("Gold")
                translate([-CARD_W / 2, -DECK_Y / 2 + SLOT_BACK + nz_wall_y() - CARD_CLEAR,
                           NZ_FLOOR + 0.5 - drop])
                    rotate([90, 0, 0]) card(plate_hole(12), "12");
        else
            color("Gold")
                translate([0, -DECK_Y / 2 + SLOT_BACK - nz_out_y() / 2 - SOCKET_LEN
                              - PLATE_FLANGE_T, SOCKET_Z - drop])
                    rotate([-90, 0, 0]) rotate(180) speed_plate(plate_hole(12), "12");
    }

    // cargo: rolls either side of the fan, the bin on the centreline at the
    // front (asserted clear of the lift fan and the stick stand)
    for (s = [-1, 1])
        color("SeaGreen") translate([s * TRAY_X, TRAY_Y, -drop]) nickel_tray();
    color("SeaGreen") translate([BIN_POS[0], BIN_POS[1], -drop]) coin_bin();

    // the snap-on nickel retainers, shown installed
    color("DarkSeaGreen") {
        for (s = [-1, 1])
            translate([s * TRAY_X, TRAY_Y + BAR_W / 2, -drop]) rotate([90, 0, 0]) tray_bar();
        translate([BIN_POS[0], BIN_POS[1], -drop]) bin_lid_installed();
    }

    // the two battery packs, not printed; shown so nothing else gets
    // planned for that space.  Each is taped straight onto the deck top
    // (no pocket, so no -drop)
    for (i = [0 : len(PACK_POS) - 1]) let(p = PACK_POS[i])
        color("Gray", 0.5) translate([p[0], p[1], PACK_H / 2])
            cube([pack_size(i)[0], pack_size(i)[1], PACK_H], center = true);

    // rocker switches taped on their sides, rockers facing outboard, tabs
    // and leads inboard: one per motor, right for the lift motor, left for
    // the thrust fan.  Not printed; taped straight onto the deck top (no
    // pocket, so no -drop).  Planning spot only: tape them where the wires
    // route best
    for (s = sw_sides()) translate(sw_c(s)) rotate([0, s * 90, 0]) rocker_switch();
    // the race build's wiring: a connector pair at each pack, and the runs
    // (drawn for the 92 mm fan's layout only: nothing is routed for the 120's)
    if (BLOWER && !TF_BIG) {
        wiring_lift();
        if (THRUST == "fan" && SWITCHES == 2) wiring_thrust();
    }

    // timing stick, hanging out past the front edge
    color("Crimson") translate([0, DECK_Y / 2 - STAND_Y / 2, -drop]) stick_stand();
    color("Tan") translate([0, dowel_y, 1.5 - drop]) cylinder(d = DOWEL_D, h = 240);
}


/* ==========================================================================
   DISPATCH
   ========================================================================== */
if      (PART == "assembly")    assembly();
else if (PART == "mockup")      assembly(skirt = false);   // export as STL to view
else if (PART == "fan_tube")    fan_tube();                // foam-board deck only
else if (PART == "fan_duct")    fan_duct();                // the printed prop deck's duct
else if (PART == "fan_cage")    fan_cage();
else if (PART == "fan_cage_hs390") fan_cage_hs390();
else if (PART == "fan_guard")   fan_guard();               // foam-board deck only
else if (PART == "nozzle")      nozzle();
else if (PART == "nozzle_v1")   nozzle_v1();
else if (PART == "nozzle_v2")   nozzle_v2();
else if (PART == "plate")       orifice(plate_hole(PLATE_TIME), plate_label(PLATE_TIME));
else if (PART == "plates")      orifice_set(PLATE_BATCH);
else if (PART == "plate_zero")  orifice(0, "0");
else if (PART == "plate_test")  orifice_test();
else if (PART == "nickel_tray") nickel_tray();
else if (PART == "tray_bar")    tray_bar();
else if (PART == "coin_bin")    coin_bin();
else if (PART == "bin_lid")     bin_lid();
else if (PART == "stick_stand") stick_stand();
else if (PART == "deck_fl")     deck_quarter(-1,  1);     // front left
else if (PART == "deck_fr")     deck_quarter( 1,  1);     // front right
else if (PART == "deck_bl")     deck_quarter(-1, -1);     // back left
else if (PART == "deck_br")     deck_quarter( 1, -1);     // back right
else if (PART == "deck")        deck_printed();           // all four, preview
else if (PART == "deck_fit_test") deck_fit_test();      // archived: the prop deck's
else if (PART == "bdeck_fit_test") bdeck_fit_test();    // the race deck's
else if (PART == "bdeck_fl")    deck_quarter(-1,  1);     // blower deck (BLOWER is set
else if (PART == "bdeck_fr")    deck_quarter( 1,  1);     // by these PART names)
else if (PART == "bdeck_bl")    deck_quarter(-1, -1);
else if (PART == "bdeck_br")    deck_quarter( 1, -1);
else if (PART == "bdeck")       deck_printed();
else if (PART == "blower_cradle") blower_cradle();
else if (PART == "blower_cradle_low") blower_cradle(low = true);
else if (PART == "blower_guard") blower_guard();
else if (PART == "tfan_guard" || PART == "tfan120_guard") tfan_guard();
else if (PART == "tfan_cradle_low") tfan_cradle(low = true);
else if (PART == "tfan120_cradle") tfan_cradle();        // the same two for the 120 mm fan
else if (PART == "tfan120_cradle_low") tfan_cradle(low = true);
else if (PART == "tfan120_adapter") tfan120_adapter();
else if (PART == "tfan_cradle") tfan_cradle();           // thrust fan instead of the nozzle
else if (PART == "tfan_card")   tfan_card(TF_CARD_N);
else if (PART == "tfan_cards")  tfan_cards(0);
else if (PART == "tfan_cards_b") tfan_cards(1);
else if (PART == "tfan_cards_c") tfan_cards(2);
else if (PART == "tfan_zero")   tfan_card(0);
else if (PART == "templates")   templates();
else if (PART == "wear_pad")    wear_pad();
else if (PART == "skirt_posts") skirt_posts();          // the tied centre: four posts,
else if (PART == "skirt_pad")   skirt_pad();            // the pad they screw to,
else if (PART == "skirt_gauge") skirt_gauge();          // and the air-hole gauge
else echo(str("Unknown PART: ", PART));
