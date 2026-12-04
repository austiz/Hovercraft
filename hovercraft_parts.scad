/* ============================================================================
   HOVER RACER — 3D PRINTABLE PARTS
   Science Olympiad Hovercraft B, 2027 rules
   Companion file to "reference/Hover Racer Workshop.html"

   Every printed part named in the workshop lives in this one file.  Pick a part
   with the PART variable below, press F5 to look at it, F6 to render, then
   File > Export > Export as STL.  (export_stl.ps1 next to this file does all of
   them in one go.)

   THE RACE BUILD lifts with the Delta BFB1212GH blower: bdeck_* quarters +
   blower_cradle, thrust from the Wathai fan in tfan_cradle, one 12 V pack
   each.  The RS-550 + propeller (deck_* quarters + fan_cage) is the
   BACKUP lift fan, kept buildable in case the blower will not float it.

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
     "fan_cage"     BACKUP (prop deck) only: the top guard; the RS-550
                    bolts straight to its hub.  The backup build's STLs
                    (fan_cage, fan_cage_hs390, deck_*) and pictures are
                    archived in rs550\.
                    The ring on top is the duct's rounded inlet (bellmouth)
     "fan_cage_hs390"  the same cage with a hub for the HS390 motor instead
     "fan_guard"    FOAM-BOARD DECK ONLY: the guard that glues UNDER the
                    hole.  The printed deck has it built in.
     "nozzle"       the box over the 3 x 10 cm slot with the card guide
                    (NOZZLE_V = 2) or the press-fit socket (NOZZLE_V = 1).
                    "nozzle_v1" / "nozzle_v2" pick one explicitly.
                    SUPERSEDED by the thrust fan (tfan_*, below): the
                    bag-pressure jet did not push hard enough.  THRUST
                    picks which one "assembly" shows, and also whether the
                    deck quarters have the slot: only THRUST = "nozzle"
                    cuts it, so going back to the nozzle means re-exporting
                    and reprinting the back quarters.
     "plate"        one speed card (or plate for v1)  (set PLATE_TIME)
     "plates"       a batch of them (set PLATE_BATCH)
     "plate_zero"   the no-hole card for the drift test
     "plate_test"   the three calibration cards: 15, 22 and 30 mm
     "nickel_tray"  two roll slots.  Print TWO of these.
     "tray_bar"     snap-on bridge over a tray's rolls.  Print TWO.
     "coin_bin"     half roll + 20 loose nickels
     "bin_lid"      snap-on windowed lid for the coin bin
     "stick_stand"  socket for the 1/4" timing dowel
     "templates"    marking templates for the fan hole and the nozzle slot
     "wear_pad"     the 14 cm foot that is duct-taped to the outside of the
                    bag under the fan (the workshop uses a milk jug)
     "deck_fl" "deck_fr" "deck_bl" "deck_br"
                    BACKUP printed deck for the RS-550 + propeller, in four
                    quarters (front-left, front-right, back-left,
                    back-right) that replace the foam board — with the fan
                    duct and the bottom guard
                    BUILT IN: fan, straight 136 mm duct, guard grid, bag,
                    no glued flange anywhere.  "deck" shows all four put
                    together.  The top skin is SMOOTH (2026-11-07): no
                    pockets, no engraved outlines (DECK_SOCKETS and
                    DECK_MARKS are off).  The cradles sit flat on it and
                    screw down into columns under the skin; the fan_cage
                    bolts on.  The trays, bin and stand sit loose for now:
                    whatever locates them gets added ON TOP of the skin.
     "deck_fit_test" the duct seam (both halves, with its dovetail key), an
                    outer key pair, the back edge key pair (with the lip)
                    and one thrust-fan screw column.  The keys and column
                    print top face down like the blower deck, the duct
                    seam top face up like the prop deck.  Print this first;
                    adjust DT_CLR, then print the quarters.  (With
                    DECK_SOCKETS on it adds the tray and stand pockets.)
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
     "blower_cradle" the open-topped box the blower stands in: a base
                    that sits flat on the deck over the port and screws
                    down with 4x M4 x 10 (the port through it),
                    a slotted guard window over the inlet, a plain back
                    cheek, windowed end walls.  The blower slides straight
                    down into it, 0.3 mm clear all round, and sits on foam
                    strips: no screws through it.  Prints base down, no
                    supports.
     "blower_cradle_low"  the same cradle, LOW PROFILE: only the bottom
                    third of the blower (BLW_LOW_H) slips in, and the
                    inlet is wide open: no guard window, a scallop in the
                    front cheek.  Same base, screws and foam.  NO FINGER
                    GUARD: fit a 120 mm wire fan grille on the blower's
                    own holes before inspection (3/8" dowel rule).
     "tfan_cradle"  THRUST FAN instead of the nozzle: a Wathai 92 x 92 x
                    38 mm 12 V case fan (5800 rpm, 118 CFM) stands on its
                    edge where the nozzle stood, inlet to the front,
                    blowing straight back.  The cradle's base sits flat
                    on the skin (the nozzle's slot is cut only for the
                    nozzle), and four M4 x 10 screw it down
                    through its end flanges: slotted guard windows on both
                    faces and the speed cards' guide channel on the inlet
                    face.  The fan slides straight down into it, 0.3 mm
                    clear all round: no screws through it.  Prints base
                    down, no supports.
     "tfan_cradle_low"  the same cradle, LOW PROFILE: only the bottom
                    third of the fan (TF_LOW_H) slips in, both faces wide
                    open (no guard windows).  Same base and screws.  A
                    shutter card stands in the low guide and shuts the
                    inlet from the bottom up.  NO FINGER GUARD: fit 92 mm
                    wire fan grilles before inspection (3/8" dowel rule).
     "tfan120_cradle" "tfan120_cradle_low"  the same two cradles for the
                    BIG thrust fan, a Wathai 12038 (120 x 120 x 38 mm,
                    5300 rpm, 230 CFM).  Wider base (156 x 64) and its
                    own four screw positions: set TFAN = 120 and
                    re-export the back deck quarters for the columns
                    under them.  TFAN = 120 also sizes tfan_card for it.
     "tfan120_adapter"  a 7.2 mm plate that puts either 120 cradle on a
                    deck printed for the 92 mm fan, no reprint: 4x M4 x 10
                    through its counterbores into the deck's existing
                    columns, then the cradle on top with 4x M4 x 10 into
                    the plate.  8 screws in all.
     "tfan_card"    one inlet shutter card: it hangs in the guide and
                    leaves a window TF_CARD_H mm high open at the bottom
                    of the inlet.  Less window = less thrust = slower.
     "tfan_cards"   the set of them (TF_CARD_SET; six fill the bed)
     "tfan_zero"    the card that shuts the inlet: the drift test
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
     1x M3 x 8                 dowel set screw in the stick stand
     Printed deck: NO screws — the quarters lock with dovetails.  Thin
                               CA glue and clear packing tape for the
                               joints.
     Packing or duct tape for the skirt: the sheet wraps up the deck's
                               10 mm lip wall and over its ridge, and tape
                               round the wall holds and seals it (DECK_LIP,
                               ENGINEERING_CHECK 9.1b).  Cut the skirt
                               plastic 48 x 47 cm.  (The alternative is the
                               shock-cord cap: 5 ft of 1/8" or 3/16" shock
                               cord + a cord lock in a 2 cm hem, which snaps
                               over the same lip.)
     Thrust fan instead of the nozzle: the fan (Wathai 92 x 92 x 38 mm
                               12 V 4-wire) and 4x M4 x 10 (the cradle's
                               base into the deck).  No screws through
                               the fan.  The nozzle's own cards are not
                               needed.
     Batteries:  2x 12 V 2000 mAh NiMH packs, 10 x AA, bare leads (YUTSUJO
                               2-pack, Amazon B0D5MFVSRN, labelled ELXJAR,
                               or Tenergy 11606),
                               one per motor through its own switch, NEVER
                               in series (rule 3f-ii: 12.0 V max between
                               any two points, by label; lithium packs are
                               banned).  So a second toggle switch, 4 more
                               6.3 mm spade crimps, and a 12 V NiMH charger
                               that takes bare leads.  The packs are rated
                               2 A continuous: fine for the 1.2 A thrust
                               fan and the blower's 2.2-3.4 A.  The backup
                               RS-550's 5-6 A works them hard (ENGINEERING_
                               CHECK 8.5).  A third pack is the spare.
                               No printed holder: duct or gaffer tape
                               (see PACK_POS).
     4x 6.3 mm female spade crimps   the toggle switch has spade tabs; the
                               lever connectors in the shopping list do
                               not take them
     Switches: no printed holder.  Each toggle lies on its side, taped
                               flat to the deck where its wires route
                               best (SW_POS is only the planning spot for
                               the BAL line), lever free to throw and in
                               reach (rule 3f-iii).  Tape the wire runs
                               down too, clear of the fans' inlets.
     BACKUP lift fan (RS-550 + propeller on the deck_* quarters), only if
     you build it:
     2x M3 x 6 socket head     motor to cage hub.  6 mm, NO LONGER.
     6x M3 x 10 + 6x M3 nut    cage to tube lugs (nuts drop into the lugs)
     Gel CA                    for the duct seams inside the bore
     HS390 instead: 2x M2.5 x 5 socket head (M2.6 x 5 if its holes are
                               M2.6, as on the Mabuchi 385), and a
                               2.3 mm collet prop adapter
     The MECCANIXITY 5030 props have a 6 mm bore and the adapter is 5 mm:
     use the 5 mm ring from the prop's bag, and glue it if it is loose.

   Print settings  (per-part table in PRINT_SETTINGS.md next to this file)
   ------------------------------------------------------------------------
     Material     PLA.  Parts on the race craft are about 489 g sliced
                  (the bdeck quarters are the heavy ones, 52-54 g each,
                  then the two cradles, 98 and 73 g); the whole race set
                  with cards, test pieces, spares and templates is about
                  689 g (the backup prop deck's quarters are 79-82 g
                  each, +383 g with the cage).
     Layers       0.28 mm with a 0.20 first layer (FIRST_LAYER_H,
                  LAYER_H), 0.4 mm nozzle.  Layer tops fall at 0.2 + 0.28n.
                  Anything holding air has at least 3 layers (0.84): the
                  deck skin and band (solid on the bed on the blower
                  deck, which prints top face down; bridged on the prop
                  deck), the cradle bases.
     Walls        3, except fan_cage (4) and the templates and wear
                  pad (2)
     Infill       15%; fan_cage 40% (it carries the motor)
     Bridges      the decks print with the bridge direction forced to 90
                  (slice_all.ps1), thick bridges and thin-wall detection.
                  Do not reset those in the GUI.
     Supports     none for the v2 set.  Only nozzle v1 needs supports
                  (everywhere, or painted on the socket bore and box roof).
     Orientation  every part is already drawn the way it prints.  Do not
                  rotate anything except to fit the bed.

   Build order (the race build, blower deck: bdeck_* + blower_cradle)
   ------------------------------------------------------------------------
     1. Hold each quarter up to a light.  The skin prints solid on the bed
        (top face down), so expect no pinholes; tape any you find.
     2. Right side up on a flat table: lower front-right onto front-left
        (the dovetails only go in straight down), the same for the back
        pair, then lower the front half onto the back half.  No screws.
     3. Wick thin CA into every dovetail outline and seam line from the
        top face, and along the seam ribs underneath.  Clear tape over the
        joints underneath.
     4. Set the cradle flat on the middle of the deck, its port over the
        deck's port and its ear holes over the pilots (the slotted window
        faces the FRONT), and drive 4x M4 x 10 through its ears into the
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
        over the port, round inlet to the FRONT (the window): its outlet
        is at the corner without a mounting hole.  It is a slide fit, 0.3 mm
        all round, and its weight holds it on the foam.  No screws.  If it
        binds, measure the blower: the box is 120.6 x 32.6 inside.  Wires
        out the open top, with slack so they do not lift it.
     7. Blue wire (PWM) left open = full speed.  CHECK THIS ON THE BENCH:
        some 4-wire fans idle with PWM open (ENGINEERING_CHECK 8.7).
        Do NOT tie blue to the 12 V wire.
     Cut only TWO ~24 mm holes in the skirt, not six (ENGINEERING_CHECK
     section 8.7): the blower makes pressure, not flow.  If it floats but
     drags, open those two toward 28 mm before cutting a third.  Mark them
     with page 1 of skirt_hole_template.pdf (print at actual size; it
     drops round the wear pad) and cut each through a patch of clear tape.

   Build order (BACKUP: prop deck, deck_* + fan_cage + RS-550)
   ------------------------------------------------------------------------
     1. Light-test each quarter's skin; tape any pinholes.
     2. Join the quarters as in the blower build.  Bolt the bare fan_cage
        across all four duct tops: it holds the duct round while the
        glue sets.
     3. Wick thin CA into every dovetail outline and seam line from the
        top face, and along the seam ribs underneath.  Run a bead of gel
        CA down each duct seam inside the bore.  Clear tape over the
        joints underneath.  Take the cage off again.
     4. Bolt the motor to the fan_cage hub from UNDERNEATH with two M3 x 6
        screws.  The heads sit in counterbores, flush with the cage.
        Longer screws reach the windings inside the motor: 6 mm, no more.
     5. Push the adapter and propeller onto the shaft, under the cage.
     6. Drop an M3 nut into the pocket on top of each lug, lower the cage
        (with motor and prop) on, 6x M3 x 10 from above, through the six
        holes in the bellmouth ring (a 2.5 mm hex key, 15 mm+ shank).
     The propeller is larger than the duct bore, so it can only go in from
     above with the cage off.  This order is not optional.
     (Foam-board deck instead: glue fan_tube over the hole and fan_guard
     under it, airtight all the way round both flanges, then 4-6.)
     Cut all six skirt holes for the propeller (skirt_hole_template.pdf,
     page 2, each through a patch of clear tape).

   Build order (thrust fan: tfan_cradle instead of the nozzle)
   ------------------------------------------------------------------------
     1. Set the cradle flat on the deck where the nozzle stood, its
        flange holes over the four pilots, inlet (card guide) to the
        FRONT, towards the lift fan, and drive 4x M4 x 10 through the
        base's end flanges into the deck's columns, snug, not tight (they
        self-tap PLA).  The skin there is solid: the slot is cut only for
        the nozzle.
     2. Slide the fan straight down into the cradle, AIRFLOW ARROW on its
        frame pointing BACK (towards the outlet plate), wires out the open
        top.  It is a slide fit, 0.3 mm all round: no screws.  Its thrust
        pushes it forward onto the inlet plate and its weight holds it
        down.
     3. Wire the fan to its OWN pack (the front-left one) through the
        left-hand switch, and the lift fan to the rear-right pack through
        the right-hand switch (rule 3f-iii: a switch per motor).  NEVER
        join the two packs in series: rule 3f-ii caps any two points at
        12.0 V by label.  Red +, black -, blue (PWM) left OPEN = full
        speed.  CHECK THIS ON THE BENCH first.  Do NOT tie blue to the
        12 V wire.  Yellow (tach) unused, tape it.
     4. Drop a card into the guide.  "tfan_zero" shuts the inlet for the
        drift test; the others leave 15-50 mm open.  There is no magic
        number for a fan: time each card on the track and write the chart
        on a laminated card that goes to impound with the craft (rule 2a;
        ENGINEERING_CHECK section 8.8).  Change TF_CARD_SET to the
        heights that give the times you want and reprint.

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
FAN_TYPE = "prop";    // "prop" or "blower": the fan "assembly" and "deck"
                      // show.  The bdeck_* parts and blower_cradle are
                      // always the blower, whatever this says
BLOWER = FAN_TYPE == "blower"
      || PART == "bdeck_fl" || PART == "bdeck_fr" || PART == "bdeck_bl"
      || PART == "bdeck_br" || PART == "bdeck"    || PART == "blower_cradle"
      || PART == "blower_cradle_low";
CRADLE_LOW = false;   // true: "assembly" and "mockup" show the low-profile
                      // cradles (blower_cradle_low, tfan_cradle_low)
TFAN = 92;            // the thrust fan's frame: 92 (Wathai 92 x 38, what the
                      // deck is printed for) or 120 (Wathai 12038, 120 x 38,
                      // 5300 rpm, 230 CFM).  It sizes the tfan_* parts,
                      // "assembly", AND the deck's four screw columns (the
                      // 120's base is wider: re-export the back quarters).
                      // The tfan120_* parts are always the 120
TF_BIG = TFAN == 120 || PART == "tfan120_cradle" || PART == "tfan120_cradle_low"
      || PART == "tfan120_adapter";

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
// pocket floor runs solid and the cradle's base screws into four deck
// columns (tf_bolts()).
function deck_slot() = THRUST == "nozzle";

// ---------------------------------------------------------------- printed deck
// Optional replacement for the foam board: four quarters, each fits the P1S
// bed.  A thin skin (the deck's top face, printed on the bed) with a
// triangle grid of ribs underneath, like an aircraft panel.  See PART 11.
DECK_PRINTED = true;  // assembly preview: show the printed deck, not foam
DECK_SKIN   = 0.84;   // 3 layers.  The blower deck prints top face DOWN
                      // (DECK_TOP_DOWN): the skin is its first three layers,
                      // solid on the bed (0.2 + 2 x 0.28 = 0.76 printed).
                      // The prop deck prints top face UP (its duct rises out
                      // of it), so there the skin is BRIDGED over the rib
                      // cells the way the pocket floors always were: a bridge
                      // plus two layers to close it (the SOCK_FLOOR rule).
                      // Light-test it.
DECK_TOP_DOWN = true; // the blower deck's quarters print top face DOWN, the
                      // skin on the bed: no bridges, so the skin is airtight
                      // by construction and the top face comes out bed-flat.
                      // The ribs, lip, port wall, columns and keys all rise
                      // from it; the guard plates move to the top of the port
                      // so they start on the bed too; the half-ribs, side-band
                      // ties and rib feet (scaffolding for a bridged skin and
                      // a rib-first bed) are left off.  The prop deck cannot:
                      // its duct rises 50 mm above the top face, so it still
                      // prints top face up.  false = the blower deck top up too
function deck_top_down() = DECK_TOP_DOWN && BLOWER;
DECK_RIB_H  = 10;     // grid ribs, below the skin, all the way to the lip
                      // bottom.  Top face down (blower deck) they rise from
                      // the skin; top face up (prop deck) they print from
                      // the bed up and carry the bridged skin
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
DECK_MARKS  = false;  // engraved outlines showing where each part glues on.
                      // Off: the skin is smooth (2026-11-07), and whatever
                      // locates the parts gets added on top of it
DECK_MARK_D = LAYER_H; // one layer, recessed into the top surface
DECK_MARK_W = 0.8;    // a strip under each mark keeps 3 full layers
DECK_MARK_PAD = 1.2;  // under the line, this far either side of it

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
// SMOOTH SKIN since 2026-11-07: DECK_SOCKETS = false.  Nothing is cut into
// the top face; the parts sit on the flat skin and anything that locates
// them gets ADDED on top of it.  The pockets stay in the file (true brings
// them back).  What still goes through the skin either way: the blower's
// port and the cradles' M4 pilots, down their columns.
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

// ---------------------------------------------------------------- wear pad
// The workshop's 14 cm milk-jug circle, printed: flat, 2 layers, edge
// chamfered so the tape lies over it and nothing catches on the track.
// ~10 g against ~5 g of milk jug; durable and slippery.
WEAR_PAD_D  = 140;
WEAR_PAD_T  = 0.48;   // 2 layers: it only has to stay flat and slide
WEAR_PAD_CH = 0.2;    // edge chamfer: the first layer, one step in (at
                      // 0.28 layers it slices as a ~0.1 mm step: harmless)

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
TRAY_X      = 118;                        // nickel trays at (+/-TRAY_X, 0)
BIN_POS     = [62, DECK_Y / 2 - 42];      // coin bin, front right
SW_POS      = [118, -80];                 // taped switches: body centre x, back
                                          // edge y (+/-x, y); the body runs forward
SWITCHES    = 2;                          // one per motor (rule 3f-iii), mirrored
                                          // left/right; 1 = the right one only
// Batteries: two 12 V 2000 mAh NiMH packs, each a shrink-wrapped brick of
// 10 x AA with bare leads (YUTSUJO 2-pack, Amazon B0D5MFVSRN, labelled
// ELXJAR: 72.90 x 51.50 x 29.30 mm, 281.8 g by the listing; Tenergy
// 11606 is the same thing at 73.5 x 53.5 x 30.5 mm).  One pack per motor,
// NEVER in series: rule 3f-ii caps any two points at 12.0 V by label.
// They lie flat, label up, TAPED to the deck at PACK_POS (the smooth skin
// has no outline boxes now; DECK_MARKS brings them back): one in the
// rear-right corner next to the switch, one in the front-left corner.
// They are the craft's only trim weights (the rolls sit in fixed slots,
// the cradles screw down, and the rest gets located on top), so the two
// 282 g bricks are the trim weights: they are placed to balance the thrust
// fan at the back and the coin bin at the front right (the balance knobs
// below; ENGINEERING_CHECK 5.5).  No printed holder:
// two straps of duct or gaffer tape over each pack, across its 51.5 mm
// width near each end and 4 cm down onto the deck each side, clear of the
// label (rule 3f-ii, "easily viewable").  Straps over the top, not foam
// tape under it: the first build's foam-taped AA holders were a x0.8
// "fell off" (rule 4j) waiting to happen.  The straps peel off so the packs
// can be stored separately at impound (rule 2a); bring spare tape.
PACK_SIZE   = [72.9, 51.5];               // footprint, from the listing
PACK_H      = 29.3;                       // two layers of AA
PACK_POS    = [[110, -109.5],             // rear right: the pack's +y face
               [-124, 126]];              // ends 3.8 mm short of the switch;
                                          // it cannot come inboard of the
                                          // thrust fan's base.
                                          // Front left: in the corner, as
                                          // far from the bin as it goes

// ---------------------------------------------------------------- balance
// Grams, for the BAL line that assembly() prints: where the loaded craft's
// centre of mass sits.  It floats level only if that is near the cushion's
// centre (ENGINEERING_CHECK 5.5), and the taped packs are the only masses
// that move, so PACK_POS is chosen to make the BAL line read near [0, 0].
// Estimates from listings and STL volumes: weigh yours and correct them.
G_DECK      = 212;        // the four bdeck quarters and their keys, from
                          // the sliced set (top face down since 2026-11-07;
                          // the prop deck's are 322; both
                          // on centre, so only the total moves)
G_SKIRT     = 35;
G_BLOWER    = 300 + 98;   // blower + its cradle, at (0, BLW_Y).  ~295 g is
                          // Delta's sheet for the VH/SH/EH/GH family; the
                          // 230 g some listings quote is the lower-power
                          // L/M/H/HH family's sheet, a different fan
G_PROP_FAN  = 220 + 15 + 61 + 82;  // backup: RS-550 + propeller + cage, on
                          // centre, plus the 82 g the prop deck's quarters
                          // weigh over G_DECK's bdeck figure (314 vs 232)
G_TFAN      = (TF_BIG ? 380 + 50 : 190 + 72) + 19 + 6;  // fan + cradle + a card + the four base screws, on the pocket.
                          // The 120's 380 + 50 is a guess (12038 fans run 350-400 g): weigh it
G_NOZZLE    = 70;         // nozzle + a card (THRUST = "nozzle")
G_TRAY      = 25 + 400;   // tray + bar + two rolls, each side (they cancel)
G_BIN       = 23 + 200;   // bin + lid, the half roll and 20 loose, at BIN_POS
G_STAND     = 12 + 10;    // stand + dowel
G_SWITCH    = 25;         // switch + its wiring + tape, each side
G_PACK      = 282;        // each 12 V pack (listing photo)
BAL_MAX     = 15;         // centre of mass this far off the deck centre is a
                          // design error (asserted): move PACK_POS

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

TUBE_BORE   = 136;    // 4.5 mm of tip clearance round the propeller
TUBE_WALL   = 2.4;
TUBE_H      = 50;     // deck surface to the top rim
FLANGE_OD   = 164;    // 14 mm of gluing area round the bore
FLANGE_T    = 3;
LUG_N       = 6;      // cage screws
LUG_R       = 74;
LUG_D       = 12;
LUG_H       = 9;      // clearance hole depth
LUG_PHASE   = 15;     // lugs at 15, 75 ... 315 degrees: the duct is split
                      // between the four deck quarters along x = 0 and
                      // y = 0, and no lug may straddle a seam.  The cage
                      // and the legacy fan_tube share this phase.
TUBE_RIB_TOP= 2;      // the duct's seam keys stop this far below the rim
                      // (cage seat)
// dovetail keys: no screws anywhere in the deck.  Every joint is a set of
// VERTICAL dovetails (a tail on one quarter, its socket on the other), so a
// quarter only goes together one way — lowered straight down onto its
// neighbour — and then cannot pull apart sideways.  Each key is a solid
// DT_BLOCK block straddling the joint, bed to skin (to the duct rim on the
// four duct seams), cut by the tail's outline all the way through the skin.
DT_NECK     = 4;      // tail width at the joint line
DT_TIP      = 6;      // tail width at its tip (18 degree flare)
DT_DEPTH    = 3;      // how far the tail reaches across the joint
DT_CLR      = 0.05;   // per side, round the tail.  Vertical walls, so this
                      // is an XY fit: tune it on deck_fit_test's duct pair
                      // (slides down by hand, no wobble; CA wicks the gap).
                      // Fit test 2026-10-08 at 0.2: slid fine, slight XY
                      // wobble; at 0.15 still loose, so 0.05
DT_BLOCK    = [10, 10];             // key block: along the joint, across it
DT_DUCT_R   = TUBE_BORE / 2 + 5;    // duct key centre: its block runs from
                                    // the bore face (68) out to 78
DT_EDGE_IN  = 9;      // edge keys: centre this far in from the deck's edge
                      // at the joint's end (where the side bows out by
                      // LIP_CROWN).  Their blocks end 4 mm in, clear of
                      // the lip's inside face, and stand under the band's
                      // skin.  They replace the jigsaw tabs.
// keys along each joint: [position, owning side].  Joint x = 0 (V) by y,
// joint y = 0 (H) by x.  Owners alternate so every quarter has tails and
// sockets.  +/-DT_DUCT_R are the tall duct keys.  The outer H keys sit in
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

CAGE_OD     = 164;    // rim: matches FLANGE_OD, lug holes at LUG_R 74
CAGE_T      = 4;      // rim and rings
CAGE_ZONE   = TUBE_BORE;  // rings live inside this circle.  Not wider:
                          // the rim sits on the duct wall, so a slot past
                          // the bore just blows into the wall
INLET_R     = 12;     // bellmouth on top of the cage rim: radius of the
                      // flare from the bore (r 68) out to r 80.  A sharp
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

GUARD_OD    = DECK_HOLE_D + 20;   // on the printed deck the 67..75 annulus
                                  // fuses to the skin and is the ring the
                                  // duct lands on; on foam it is glue area
GUARD_T     = 3;
GUARD_ZONE  = DECK_HOLE_D + 4;
GUARD_NUB_H = 4;      // foam deck: little feet that stop the skirt sealing
                      // flat on it.  The printed deck has none: its guard
                      // prints on the bed, and the fan blows the bag
                      // plastic off it anyway
GUARD_HUB_D = 16;     // printed deck: solid disc where all four quarters
                      // meet, instead of four knife-edged slivers
GUARD_NUB_A = 22.5;   // printed deck: the duct gussets' angles, 22.5 + 45k,
                      // off the seams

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
// blower (120 x 120 x 32, 12 V, 3.30 A rated, 4 wires).  It makes ~4x the
// RS-550's pressure but half its flow, so the skirt gets 2 holes, not 6
// (ENGINEERING_CHECK 8.7).  It stands ON ITS OUTLET EDGE in the middle of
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
BLW_SIZE    = 120;    // datasheet 120 ± 1 each way
BLW_H       = 32;
BLW_HAND    = 1;      // stand it on its outlet edge, LABEL towards you: +1
                      // if the corner WITHOUT a hole (the outlet's) is at
                      // the bottom right (+x), -1 if at the bottom left.
                      // The datasheet's view from the inlet side has it
                      // top left, the outlet on the left face: that is +1
BLW_INLET_D = 76;     // the round inlet: the drawing's outermost full circle
                      // round the impeller (scaled; Delta's older BFB
                      // drawing dimensions the inlet Ø74)
BLW_INLET_OFF = 5;    // the inlet's centre is this far off the housing's
                      // middle, along the outlet edge, AWAY from the
                      // outlet's corner (scaled: the impeller's centre line
                      // is 5 mm off the 120's middle).  Centred the other
                      // way (the drawing's 60.0 to it)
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
                      // 2.0 + 60 + 2.2 + the dimensioned 55.0 = 120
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
BLW_GASKET  = 2.25;   // blower bottom to the base's top: that foam under
                      // the blower's weight alone, ~2 N net on ~7 cm² of
                      // strip, squeezed about a quarter.  The inlet window
                      // covers the inlet anywhere from BLW_FOAM / 2 to
                      // BLW_FOAM (asserted)
BLW_BAR     = 1.2;    // guard plates across the port, starting on the bed
                      // (the top of the port when the deck prints top face
                      // down, its bottom when top up): thin and
BLW_BAR_H   = 6;      // deep, edge on to the flow (~16 % blocked), GRID_OPEN
                      // apart, their top (upstream) edges chamfered
                      // GRID_CHAMF as the cage's rings, so the jet meets a
                      // point, not a flat: ~4 Pa, not ~10
BLW_COL_D   = 10;     // deck columns under the base screws, bed to skin
BLW_GUARD_ZONE = BLW_INLET_D + 4; // the slotted window over the inlet (front
                      // cheek), centred on it: 2 mm round it, not the
                      // tfan's 1, as the inlet's size and place are scaled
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
                      // export script writes the v1 set to stl\v1\ as well.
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
// (F = 2 Cd A p, ~0.1 N at best, ENGINEERING_CHECK 5.4) did not push the
// craft hard enough on the track.  So a Wathai 92 x 92 x 38 mm 12 V axial
// case fan (5800 rpm, 118 CFM, 1.2 A, dual ball bearing, 4 wires) stands on
// its edge over the nozzle slot, axis along Y, inlet to the FRONT, blowing
// straight back.  It runs at a full 12 V from its own pack; through the
// cradle's guard window it makes ~0.34 N, ~5.5 s for the 1.85 m track from
// a standing start (~4.9 s from the race start), so every target time needs
// it THROTTLED (tools/tfan_model.js).  An orifice at the OUTLET barely slows a
// fan (the jet just speeds up), so the throttle is at the INLET: a card hangs
// in a guide over the inlet window and leaves a window TF_CARD_H high open at
// the bottom.  Smaller window = less flow = less thrust (about flow squared)
// = slower.  There is no magic number for this: time each card on the track
// and keep the chart (ENGINEERING_CHECK 8.8).
// tfan_cradle is the printed part: a base that drops into the NOZZLE'S OWN
// pocket (with the fan the deck has no slot there, and four M4 x 10 screw
// the base down), an outlet plate and an inlet plate with slotted guard
// windows (the 3/8" dowel rule holds on both faces), end walls, and the
// card guide (nozzle v2's U channel) on the inlet plate.  No screws through
// the fan: it slides down into the box, TF_CLR all round, and its thrust
// pushes it forward onto the inlet plate.  Prints base down, no supports.
THRUST      = "fan";  // "fan" or "nozzle": what "assembly" shows, AND the
                      // printed deck: "fan" leaves the slot solid with the
                      // cradle's four screw columns, "nozzle" cuts the slot
                      // and its lip (re-export the back quarters).  The
                      // tfan_* and nozzle parts do not depend on it
// Each size knob is (the 120 mm fan's) : (the 92's), by TFAN.  The 120's
// frame, depth and hole pitch are the 12038 standard; its opening and hub
// are scaled off the listing photo: measure the fan before printing
TF_SIZE_92  = 92;     // the small fan's frame: the deck's printed screw
                      // columns are where ITS cradle's screws are
TF_SIZE     = TF_BIG ? 120 : TF_SIZE_92; // the fan's frame, square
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
TF_CLR      = 0.3;    // cradle inside to the frame, per side: the fan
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
                      // guide, on the base, and shuts the inlet from the
                      // bottom up (it leaves its number, less 1 mm, open at
                      // the TOP)
TF_CARD_W   = TF_BIG ? 118 : 90;    // shutter cards: wider than the window (asserted);
                      // CARD_T thick, same T head as the speed cards
TF_CARD_H   = 25;     // for PART = "tfan_card": the window it leaves open, mm
TF_CARD_SET = [15, 20, 25, 30, 40, 50]; // "tfan_cards".  The model (12 V, own
                      // pack) says ~27 s down to ~8 s, ~5.5 s with no card
                      // (~4.9 s timed from the race start); the fan's
                      // real pressure curve is unknown, so CALIBRATE, then
                      // set the heights that give the times you want.  Six
                      // cards fill the bed; print more as a second batch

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
SLOT_HALF_L = 50;     // coin bin: half roll, 39 mm of coins plus the crimps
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
// is at RET_UNDER caps the rise at ~3 mm.  The loose-20 slot is shortened
// (SLOT_LOOSE_L) and covered by a windowed lid; dimple recesses in the
// tray/bin outer walls give the snap legs a real detent (friction-only
// clips fail a shake test).
NICKEL_D     = 21.2;   // US nickel: 21.21 x 1.95 mm
NICKEL_T     = 1.95;
ROLL_D_MAX   = 22.5;   // fattest crimped bank roll seen
SLOT_LOOSE_L = 41;     // 20 x 1.95 = 39 mm of coins + 2 play (was SLOT_HALF_L:
                       // 11 mm of slop let the on-edge coins fan and climb)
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
// DaierTek 30 A toggle: M12 bushing, body about 28 x 16 mm and 30 mm
// deep, two 6.3 mm spade tabs.  No bracket: it lies on its side, taped
// to the deck, and the wire runs are taped too.  Only the preview uses
// these.
SW_BODY     = [30, 28, 16];   // lying on its side: depth (bushing axis, across
                              // the deck), width, height
SW_BUSH_L   = 10;             // M12 bushing out of the back face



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
   The printed deck has this duct built into its four quarters (PART 11);
   print this one only for a foam deck.  Glues over the 13 cm hole.  Prints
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
                    translate([LUG_R, 0, TUBE_H - LUG_H - 3])
                        cylinder(d = LUG_D, h = LUG_H + 3);
                    translate([LUG_R, 0, TUBE_H - LUG_H - 3 - LUG_D / 2 + EPS])
                        cylinder(d1 = 0, d2 = LUG_D, h = LUG_D / 2);
                    translate([TUBE_BORE / 2 + TUBE_WALL - EPS, -1.2, FLANGE_T - EPS])
                        cube([LUG_R + LUG_D / 2 - TUBE_BORE / 2 - TUBE_WALL,
                              2.4, TUBE_H - LUG_H - 3 - FLANGE_T + 2 * EPS]);
                }
            // gussets, flange to shroud
            for (a = [0 : 45 : 359])
                rotate(a)
                    translate([shroud_od / 2 - EPS, 0, FLANGE_T - EPS])
                        rotate([90, 0, 0])
                            linear_extrude(2.4, center = true)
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
function tf_card_len(h) = tf_zt() - tf_zb() - tf_win_bot() - h; // card body: hangs from the
                                                            // guide's top, leaves h open
function tf_rail()     = (2 * tf_x_out() - (TF_CARD_W + 1)) / 2; // guide rails: the end walls' front ends
function tf_cage_gap() = -(slot_centre()[1] + tf_y_gf()) - CAGE_OD / 2; // guide face to the cage ring, at x = 0
function tf_bolt_x()   = (tf_x_out() + tf_base()[0] / 2) / 2; // base screws: mid-way across the end flange
function tf_bolts()    = [for (sx = [-1, 1], sy = [-1, 1]) [sx * tf_bolt_x(), sy * TF_BOLT_Y]]; // (x, y) on the base
// the 92's base screws, whatever TFAN says: where a deck printed for the 92
// has its columns (the same sum as tf_bolt_x(), on the nozzle's flange)
function tf_bolt_x_92() = (TF_SIZE_92 / 2 + TF_CLR + TF_WALL + nz_out_x() / 2 + NZ_FLANGE) / 2;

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

// the deck's side of the base screws (installed coordinates, deck top
// z = 0): a column from the bed to the skin under each, and a self-tap
// pilot down it through the skin, stopping 1 mm above the bed
module tf_deck_cols() {
    zb = deck_bed_z();
    for (p = tf_bolts())
        translate([p[0], slot_centre()[1] + p[1], zb]) cylinder(d = TF_COL_D, h = 0.01 - DECK_SKIN - zb);
}
module tf_deck_pilots() {
    for (p = tf_bolts())
        translate([p[0], slot_centre()[1] + p[1], deck_bed_z() + 1]) cylinder(d = M4_TAP, h = -deck_bed_z() + 1);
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

// an inlet shutter card: a plain plate with the speed cards' T head on top.
// It hangs from the guide's top and leaves a window h high open at the
// bottom of the inlet.  h = 0 shuts it (the drift test).  Prints lying on
// its face, head sticking up, no supports; the height is cut into the head.
module tfan_card(h = TF_CARD_H, label = undef) {
    L   = tf_card_len(h);
    lab = is_undef(label) ? str(h) : label;
    hw  = TF_CARD_W + CARD_HEAD_W - CARD_W;              // the head overhangs as the speed cards' do
    assert(h >= 0 && L >= 10, str("Card ", lab, ": window ", h, " mm is more than the inlet has"));
    difference() {
        union() {
            linear_extrude(CARD_T) rrect([TF_CARD_W, L + EPS], 2);
            translate([(TF_CARD_W - hw) / 2, L, 0]) cube([hw, CARD_HEAD_H, CARD_HEAD_D]);
        }
        translate([TF_CARD_W / 2, L + CARD_HEAD_H + EPS, CARD_HEAD_D / 2])
            rotate([90, 0, 0]) linear_extrude(PLATE_TEXT_D + EPS)
                text(lab, size = (len(lab) > 2) ? 4 : 5, halign = "center", valign = "center");
    }
}

// the set, two columns, each row as long as its longer card
function tf_row_len(set, r) = max([for (i = [2 * r : min(2 * r + 1, len(set) - 1)]) tf_card_len(set[i])]);
function tf_row_y(set, r)   = r == 0 ? 0 : tf_row_y(set, r - 1) - (tf_row_len(set, r - 1) + CARD_HEAD_H + 6);
module tfan_cards(set = TF_CARD_SET) {
    hw = TF_CARD_W + CARD_HEAD_W - CARD_W;
    for (i = [0 : len(set) - 1])
        translate([(i % 2) * (hw + 6), tf_row_y(set, floor(i / 2)), 0]) tfan_card(set[i]);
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
   One slot for the half roll, one for the 20 loose nickels standing on edge.
   The loose slot is cut to the coin stack (SLOT_LOOSE_L): the old shared
   50 mm slot left 11 mm of slop for the coins to fan and climb in.  The
   half-roll slot stays 50 — crimped lengths vary, and a captive roll
   rattling lengthwise costs nothing.  bin_lid below closes the top.
   ========================================================================== */
module coin_bin() {
    ox = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;
    oy = SLOT_HALF_L + 2 * TRAY_WALL;
    h  = TRAY_FLOOR + TRAY_WALL_H;
    labels = ["1/2", "20"];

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
                    rrect([SLOT_ROLL_W, s > 0 ? SLOT_LOOSE_L : SLOT_HALF_L],
                          2, center = true);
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
   bin_lid() is the PRINT orientation: plate on the bed, legs up, text
   engraved into the bed face (the fan_guard flip).  bin_lid_installed()
   is what the assembly shows.
   ========================================================================== */
module bin_lid_installed() {
    ox  = 2 * SLOT_ROLL_W + 3 * TRAY_WALL;
    oy  = SLOT_HALF_L + 2 * TRAY_WALL;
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
                translate([s * (ox / 2 - TRAY_WALL / 2) - LID_RIM_T / 2, -23,
                           RET_UNDER - 9])
                    cube([LID_RIM_T, 46, 9 + EPS]);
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
        for (yy = [-13, 0, 13]) translate([ wx, yy]) bore(LID_WIN_D, LID_T, RET_UNDER);
        for (yy = [-15, 0, 15]) translate([-wx, yy]) bore(LID_WIN_D, LID_T, RET_UNDER);
        // labels, engraved into the top face over each slot
        for (i = [0, 1])
            translate([(i == 0 ? -1 : 1) * wx, 20.5, top - 0.4])
                linear_extrude(0.4 + EPS)
                    text(["1/2", "20"][i], size = 5,
                         halign = "center", valign = "center");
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
   with the fan duct and the bottom guard BUILT IN.  The airflow is one
   monolithic piece: fan, straight 136 mm duct, guard grid, bag.  No glued
   flange anywhere; the fan_cage bolts on top and the fan cradles screw
   down, everything else presses in.

   Modelled the way it sits on the craft: top face at z = 0, ribs hanging
   below, duct rising to z = 50.  The BLOWER deck's quarters print TOP
   FACE DOWN (DECK_TOP_DOWN): the skin is the first three layers, solid
   on the bed, so there is no bridge in it at all; the ribs, lip, port
   wall, columns and keys rise from it, the guard plates sit at the top
   of the port so they start on the bed too, and the lip's 45 degree
   chamfer and ridge print last.  The PROP deck cannot (the duct rises
   above its top face): deck_quarter() prints it AS INSTALLED,
   raised so the lip bottom (deck_bed_z) is the bed: the lip's ridge is
   the adhesion foot, the full-depth ribs reach the bed, the skin bridges
   the rib cells (half-ribs, a band ring and the side-band ties keep
   every bridge under ~24 mm with the bridge direction forced to 90 in
   slice_all; light-test it), and the guard grid is the first 3 mm on the bed,
   under the duct.  Nothing to snap out.  Slicer auto-support OFF.

   How the four pieces lock together:
   - Vertical dovetail keys (DT_*): eleven in all.  The four next to the
     duct run from the bed to just under the rim, so they also hold the
     duct seams; four more are deck depth; three edge keys in the band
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

   Build order: see the file header, and ENGINEERING_CHECK §9.  Print
   deck_fit_test FIRST — the flip moves every fit from the tight first
   layer to the loose top surface, so SOCK_FIT gets tuned
   DOWN, and DT_CLR checked on the duct-seam pair, on coupons, before any
   2-hour quarter.
   ========================================================================== */
function tray_size()  = [2 * SLOT_ROLL_W + 3 * TRAY_WALL, SLOT_ROLL_L + 2 * TRAY_WALL];
function bin_size()   = [2 * SLOT_ROLL_W + 3 * TRAY_WALL, SLOT_HALF_L + 2 * TRAY_WALL];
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
        // the hole IS the duct bore: one straight 136 from prop to bag.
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
// skin, or bed to just under the rim for the duct keys (none on the
// blower deck)
module dt_blocks() {
    zb = deck_bed_z();
    function top(k) = (!BLOWER && abs(k[0]) == DT_DUCT_R) ? TUBE_H - TUBE_RIB_TOP : 0.01 - DECK_SKIN;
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

module deck_mark_box_2d(c, size) {
    translate(c)
        difference() { square(size, center = true);
                       offset(delta = -DECK_MARK_W) square(size, center = true); }
}

module deck_marks_2d() {
    for (p = PACK_POS) deck_mark_box_2d(p, PACK_SIZE);
    if (!DECK_SOCKETS) {                  // the pockets are the outlines otherwise
        for (s = [-1, 1]) deck_mark_box_2d([s * TRAY_X, 0], tray_size());
        deck_mark_box_2d(BIN_POS, bin_size());
        deck_mark_box_2d([0, DECK_Y / 2 - STAND_Y / 2], [STAND_X, STAND_Y]);
        deck_mark_box_2d(slot_centre(), [nz_out_x() + 2 * NZ_FLANGE, nz_out_y() + 2 * NZ_FLANGE]);
        difference() { circle(d = FLANGE_OD); circle(d = FLANGE_OD - 2 * DECK_MARK_W); }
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
module sock_tray_2d()    { for (s = [-1, 1]) translate([s * TRAY_X, 0]) rrect(tray_size(), 3, center = true); }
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
            translate([t * TRAY_X + s * (SLOT_ROLL_W + TRAY_WALL) / 2, k * 26, -SOCK_D - EPS])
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

// ---- the integral fan duct.  Full rings, drawn in installed coordinates;
// deck_quarter_installed() clips them to its 90 degrees.  The shroud is the
// old fan_tube without the flange, running from the bed (where the guard
// grid is) up through the skin to the rim.  Nothing to snap out.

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
                translate([LUG_R, 0, TUBE_H - LUG_H - 3])
                    cylinder(d = LUG_D, h = LUG_H + 3);
                translate([LUG_R, 0, TUBE_H - LUG_H - 3 - LUG_D / 2 + EPS])
                    cylinder(d1 = 0, d2 = LUG_D, h = LUG_D / 2);
                translate([TUBE_BORE / 2 + TUBE_WALL - EPS, -1.2, -EPS])
                    cube([LUG_R + LUG_D / 2 - TUBE_BORE / 2 - TUBE_WALL, 2.4,
                          TUBE_H - LUG_H - 3 + 2 * EPS]);
            }
            // gussets tying the shroud to the skin, kept off the seams
            for (a = [GUARD_NUB_A : 45 : 359])
                rotate(a) translate([od / 2 - EPS, 0, -EPS]) rotate([90, 0, 0])
                    linear_extrude(2.4, center = true)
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
// it needs no support.  The solid 67..75 annulus sits under the shroud
// wall and the rib rim; GRID_SPOKES = 8 puts a spoke along each half-axis,
// so every quarter carries a 1.2 mm half-bar on each straight edge and the
// joined deck has full 2.4 mm bars across the seams.  No standoff nubs: the
// fan's flow blows the bag plastic off the grid.
module duct_guard_full() {
    translate([0, 0, deck_bed_z()])
        difference() {
            cylinder(d = GUARD_OD, h = GUARD_T);
            ring_grid_cut(GUARD_ZONE, GUARD_HUB_D, GUARD_T);
        }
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
            // the fan duct and the guard grid on the bed under it, or the
            // blower's pads, columns, port wall and guard plates
            if (BLOWER) blw_deck_add(down); else { duct_tube_full(); duct_guard_full(); }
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
            if (DECK_MARKS)
                translate([0, 0, -DECK_SKIN - DECK_MARK_D])
                    linear_extrude(DECK_MARK_D + 0.01, convexity = 6)
                        intersection() {
                            offset(delta = DECK_MARK_PAD) deck_marks_2d();
                            deck_quarter_2d(sx, sy);
                        }
            // socket pads, this quarter's share
            if (DECK_SOCKETS)
                intersection() {
                    sock_pads();
                    translate([0, 0, -20]) linear_extrude(40, convexity = 6) deck_quarter_2d(sx, sy);
                }
            // the thrust fan cradle's screw columns (none cross a joint)
            if (!deck_slot()) tf_deck_cols();
        }
        // this quarter's side of both joints, through the full height
        translate([0, 0, deck_bed_z() - 1]) linear_extrude(TUBE_H - deck_bed_z() + 2, convexity = 10)
            intersection() { deck_side_2d("V", sx); deck_side_2d("H", sy); }
      }
        if (DECK_SOCKETS) sock_cuts();
        if (!deck_slot()) tf_deck_pilots();
        if (BLOWER) blw_deck_cuts(down);
        // skirt tape line: a groove in the strip under the band (legacy, lip off)
        if (!DECK_LIP)
            translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D - EPS])
                linear_extrude(DECK_TAPE_D + EPS) deck_tape_line_2d();
        // engraved outlines on the top face
        if (DECK_MARKS)
            translate([0, 0, -DECK_MARK_D]) linear_extrude(DECK_MARK_D + 0.01) deck_marks_2d();
    }
}

// print orientation.  Blower deck (deck_top_down()): TOP FACE DOWN, turned
// over about X, so the skin is the first three layers on the bed and
// everything else rises from it; the lip's 45 degree chamfer and ridge come
// last, at the top.  Prop deck: AS INSTALLED, top face up, raised so the
// lip bottom (deck_bed_z) is the bed plane.  The lip's ridge lands on the
// bed and is the part's adhesion foot; the duct rises 50 mm above the skin;
// the skin itself bridges the rib cells (light-test it — see
// PRINT_SETTINGS.md).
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
            if (BLOWER) blw_deck_add(down); else { duct_tube_full(); duct_guard_full(); }
            dt_blocks();
            if (DECK_SOCKETS) sock_pads();
            if (!deck_slot()) tf_deck_cols();
            if (DECK_LIP) deck_lip();
            if (!DECK_LIP)
                translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D])
                    linear_extrude(DECK_TAPE_D + 0.01, convexity = 6) offset(delta = 1.5) deck_tape_line_2d();
        }
        if (DECK_SOCKETS) sock_cuts();
        if (!deck_slot()) tf_deck_pilots();
        if (BLOWER) blw_deck_cuts(down);
        if (!DECK_LIP)
            translate([0, 0, -DECK_BAND_SKIN - DECK_TAPE_D - EPS])
                linear_extrude(DECK_TAPE_D + EPS) deck_tape_line_2d();
    }
}

function tot_before(c, gap, i) = i == 0 ? 0 : tot_before(c, gap, i - 1) + c[i - 1][1][0] + gap;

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
    col = [[-50, -140],   [40, 32]];    // nozzle pocket corner: the slot lip, or
                                        // (thrust fan) a base screw column:
                                        // drive an M4 x 10 into it
    c = DECK_SOCKETS
      ? [[[TRAY_X, 30],  [64, 40]],     // one end of a tray pocket, two pegs
         col,
         [[14, DECK_Y / 2 - 10], [32, 32]]]   // stick-stand pocket corner: its
                                        // shoulder (the forward stop), the
                                        // lip and ridge.  Glue nothing: drop
                                        // the stand in and push it forward.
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
    // the duct seam: both halves of the y = 0 joint crossing the shroud at
    // +X — lug with its nut trap, the full-height dovetail key, butt faces
    // and the guard's half-bars on the bed.  The crop reaches DT_DEPTH + 1
    // past the joint so the tail (which sticks across it) is kept; the
    // halves sit DT_DEPTH + 3 apart so it clears the socket.  Lower one
    // half onto the other.  The tail should slide all the way down by hand with no
    // wobble: tune DT_CLR (tight: up 0.05; wobbly: down 0.05).  The prop
    // deck's duct: top face up, as its quarters print.
    dxp = tot / 2 + gap + 20;
    dsp = (DT_DEPTH + 3) / 2;
    for (s = [-1, 1])
        translate([dxp - 72, s * dsp, up])
            intersection() {
                deck_quarter_installed(1, s, false);
                translate([52, s > 0 ? -DT_DEPTH - 1 : -26, -12])
                    cube([40, 26 + DT_DEPTH + 1, 64]);
            }
    // an outer key (the V key at y = 100): deck depth only, 10 mm of
    // engagement instead of the duct key's 50.  Just the key blocks and the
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

module assembly(skirt = true) {
    drop     = DECK_PRINTED ? sock_d() : 0;   // parts sit in pockets, or on the skin
    face     = TUBE_H + HUB_T;              // motor face height (the duct is
                                            // part of the deck: no pocket drop)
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
    assert(LUG_R * sin(LUG_PHASE) - LUG_D / 2 - DT_BLOCK[1] / 2 > 2,
           "a cage lug fouls a duct dovetail key — check LUG_PHASE");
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
    echo(str("DUCT     lug edge to dovetail key: ",
             LUG_R * sin(LUG_PHASE) - LUG_D / 2 - DT_BLOCK[1] / 2,
             " mm;  quarter print height: ", TUBE_H + DECK_BAND_SKIN + LIP_H, " mm"));

    // ---- blower checks (always run: the bdeck parts use these numbers)
    nz_top   = slot_centre()[1] + nz_out_y() / 2 + NZ_FLANGE;   // nozzle pocket's front edge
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
             blw_y_in() - blw_y_lab(), ", window ", BLW_GUARD_ZONE, ";  guard plates ", BLW_BAR,
             " x ", BLW_BAR_H, " chamfered ", GRID_CHAMF, " (edge opening ", blw_plate_gap(), ");  cradle ", 2 * blw_x_out(), " x ",
             blw_y1() - blw_y0(), ", ", blw_zt(), " mm above the deck;  pocket to nozzle / bin / tray pockets ",
             nz_gap, " / ", bin_gap, " / ", tray_gap, " mm;  base screws into the deck ",
             CR_SCREW_L - CR_BASE, " mm;  blower on ", BLW_GASKET, " mm of foam, no screws"));

    // ---- thrust fan checks (always run: the tfan parts use these numbers)
    tf_b     = tf_base();
    tf_stack = [tf_y_ob(), tf_y_gf()];                         // the box, y
    assert(tf_stack[0] >= -tf_b[1] / 2 && tf_stack[1] <= tf_b[1] / 2,
           "the fan's cradle runs off its base: move TF_Y");
    assert(2 * tf_x_out() <= tf_b[0], "the cradle's end walls run off its base");
    assert(tf_rail() >= 2.4, "card guide rails under 2.4 mm: narrow TF_CARD_W");
    assert(TF_CARD_W >= TF_WIN_D + 1, "a shutter card is narrower than the inlet window");
    assert(TF_WIN_D / 2 + 2 <= tf_x_in() && tf_win_bot() >= 1
           && TF_SIZE - tf_win_bot() - TF_WIN_D >= 1, "a fan guard window runs off its plate");
    assert(tf_cage_gap() >= 2, "the fan's card guide runs into the cage ring: lower TF_Y");
    assert(TF_BASE_SCREW_L - TF_BASE >= 6, "the fan cradle's base screws reach under 6 mm into the deck");
    assert(TF_BASE_SCREW_L - TF_BASE < -deck_bed_z() - sock_d() - 1, "the fan cradle's base screws poke out under the deck");
    assert(tf_bolt_x() - TF_HEAD_D / 2 >= tf_x_out() + 2, "a fan cradle base screw head runs into an end wall");
    assert(tf_bolt_x() + TF_COL_D / 2 <= tf_b[0] / 2 && TF_BOLT_Y + TF_COL_D / 2 <= tf_b[1] / 2,
           "a fan cradle base screw column runs off the base");
    echo(str("THRUST   ", THRUST == "fan" ? "fan, the deck's slot left solid" : "nozzle over the slot",
             ".  Fan cradle ", 2 * tf_x_out(),
             " x ", tf_stack[1] - tf_stack[0], " on the nozzle's ", tf_b[0], " x ", tf_b[1],
             " pocket; fan axis ", tf_zc(), " mm, cradle top ", tf_zt(),
             " mm above the deck; card guide to the cage ring ", tf_cage_gap(),
             " mm; fan slides in, no screws; base screws at x ", tf_bolt_x(),
             ", ", TF_BASE_SCREW_L - TF_BASE, " mm into the deck; cards leave ", TF_CARD_SET,
             " mm of the inlet open"));

    // ---- battery packs: two 12 V bricks taped down, clear of the fan's
    // pocket, the stand and the deck edge (the taped switches go round them)
    pk_s = PACK_SIZE / 2;
    for (p = PACK_POS) {
        assert(abs(p[0]) + pk_s[0] <= DECK_X / 2 - 2 && abs(p[1]) + pk_s[1] <= DECK_Y / 2 - 2,
               "a pack reaches the deck edge: move PACK_POS");
        assert(p[1] > 0 || abs(p[0]) - pk_s[0] >= tf_base()[0] / 2 + 2,
               "a pack runs into the nozzle pocket: move PACK_POS");
        assert(p[1] < 0 || abs(p[0]) - pk_s[0] >= STAND_X / 2 + 2,
               "a pack runs into the stick stand: move PACK_POS");
        assert(norm([abs(p[0]) - pk_s[0], abs(p[1]) - pk_s[1]]) >= FLANGE_OD / 2 + 1,
               "a pack's inner corner is under the cage ring: move PACK_POS");
    }
    // ---- balance: the loaded craft's centre of mass, +x right, +y forward.
    // The trays are symmetric, so they only add mass; the packs do the trimming
    bal = concat([[G_DECK + G_SKIRT + 2 * G_TRAY, [0, 0]],
                  BLOWER ? [G_BLOWER, [0, BLW_Y]] : [G_PROP_FAN, [0, 0]],
                  THRUST == "fan" ? [G_TFAN, slot_centre() + [0, TF_Y]] : [G_NOZZLE, slot_centre()],
                  [G_BIN, BIN_POS], [G_STAND, [0, DECK_Y / 2 - STAND_Y / 2]],
                  [2 * G_SWITCH, [0, SW_POS[1] + SW_BODY[1] / 2]]],
                 [for (p = PACK_POS) [G_PACK, p]]);
    bal_m = vsum([for (b = bal) b[0]]);
    bal_c = [for (k = [0, 1]) round(10 * vsum([for (b = bal) b[0] * b[1][k]]) / bal_m) / 10];
    assert(norm(bal_c) <= BAL_MAX, "the loaded craft's centre of mass is off the cushion's centre: move PACK_POS");
    echo(str("BAL      loaded craft ~", bal_m, " g, centre of mass ", bal_c,
             " mm from the deck centre (+x right, +y forward); trim by sliding a pack, ~1 mm per 10 mm"));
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

    // printed deck: the duct and guard are part of the quarters — only the
    // foam-board path still places the separate glued-on fan parts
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
    } else {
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
    // the TF_CARD_H card in, or the nozzle with a "12" in it
    if (THRUST == "fan") {
        color("Chocolate") translate([0, slot_centre()[1], sock_d() - drop]) tfan_cradle_installed(CRADLE_LOW);
        color("DarkSlateGray") translate([0, slot_centre()[1] + TF_Y, tf_zb() + sock_d() - drop]) tfan_body();
        color("Gold")
            translate([-TF_CARD_W / 2, slot_centre()[1] + tf_y_if() + CARD_CLEAR / 2,
                       (CRADLE_LOW ? tf_zb() : tf_zt() - tf_card_len(TF_CARD_H)) + sock_d() - drop])
                mirror([0, 1, 0]) rotate([90, 0, 0]) tfan_card(TF_CARD_H);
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

    // cargo: rolls either side of the fan, bin off to one side at the front
    // (keep it clear of the fan tube flange and the stick stand)
    for (s = [-1, 1])
        color("SeaGreen") translate([s * TRAY_X, 0, -drop]) nickel_tray();
    color("SeaGreen") translate([BIN_POS[0], BIN_POS[1], -drop]) coin_bin();

    // the snap-on nickel retainers, shown installed
    color("DarkSeaGreen") {
        for (s = [-1, 1])
            translate([s * TRAY_X, BAR_W / 2, -drop]) rotate([90, 0, 0]) tray_bar();
        translate([BIN_POS[0], BIN_POS[1], -drop]) bin_lid_installed();
    }

    // the two battery packs, not printed; shown so nothing else gets
    // planned for that space.  Each is taped straight onto the deck top
    // (no pocket, so no -drop)
    for (p = PACK_POS)
        color("Gray", 0.5) translate([p[0], p[1], PACK_H / 2])
            cube([PACK_SIZE[0], PACK_SIZE[1], PACK_H], center = true);

    // toggle switches taped on their sides, levers pointing inboard: one
    // per motor, right for the lift motor, left for the thrust fan.  Not
    // printed; taped straight onto the deck top (no pocket, so no -drop).
    // Planning spot only: tape them where the wires route best
    for (s = sw_sides()) translate([s * SW_POS[0], SW_POS[1] + SW_BODY[1] / 2]) {
        color("DimGray") translate([0, 0, SW_BODY[2] / 2]) cube(SW_BODY, center = true);
        color("Silver") translate([-s * SW_BODY[0] / 2, 0, SW_BODY[2] / 2]) rotate([0, -s * 90, 0]) {
            cylinder(d = 12, h = SW_BUSH_L);
            cylinder(d = 6, h = SW_BUSH_L + 18);
        }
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
else if (PART == "deck_fit_test") deck_fit_test();
else if (PART == "bdeck_fl")    deck_quarter(-1,  1);     // blower deck (BLOWER is set
else if (PART == "bdeck_fr")    deck_quarter( 1,  1);     // by these PART names)
else if (PART == "bdeck_bl")    deck_quarter(-1, -1);
else if (PART == "bdeck_br")    deck_quarter( 1, -1);
else if (PART == "bdeck")       deck_printed();
else if (PART == "blower_cradle") blower_cradle();
else if (PART == "blower_cradle_low") blower_cradle(low = true);
else if (PART == "tfan_cradle_low") tfan_cradle(low = true);
else if (PART == "tfan120_cradle") tfan_cradle();        // the same two for the 120 mm fan
else if (PART == "tfan120_cradle_low") tfan_cradle(low = true);
else if (PART == "tfan120_adapter") tfan120_adapter();
else if (PART == "tfan_cradle") tfan_cradle();           // thrust fan instead of the nozzle
else if (PART == "tfan_card")   tfan_card(TF_CARD_H);
else if (PART == "tfan_cards")  tfan_cards();
else if (PART == "tfan_zero")   tfan_card(0, "0");
else if (PART == "templates")   templates();
else if (PART == "wear_pad")    wear_pad();
else echo(str("Unknown PART: ", PART));
