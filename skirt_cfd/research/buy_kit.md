# Bench test and build kit: Amazon listings

Seen 2026-12-05. **Every price is approximate.** Amazon changes prices daily, and most prices
below come from search-engine snapshots of the listing, not a live page.

**How the specs were checked.** Every direct fetch of amazon.com (`/dp/<ASIN>` and `/s?k=`)
returned HTTP 503, and camelcamelcamel returned 403. Every listing below was therefore
confirmed one of these ways:

- **[A-snip]**: the amazon.com `/dp/` URL came back from a web search restricted to
  amazon.com, with the title and spec text quoted from the cached page. The listing exists. The
  spec is the seller's own.
- **[3rd]**: the same model's spec or price was checked at another retailer or the maker
  (named in the row).
- **unconfirmed**: we did not see that value.

The session's web-search budget ran out before the Magnehelic and Klein ET180 price checks, so
those rows are incomplete.

Target numbers come from the repo: bag pressure 0.5 to 1 kPa (51 to 102 mm of water), holes
2 × 24 mm, wear pad 140 mm, sheet 480 × 470 mm.

---

## 1. Pressure gauge (0 to 2 kPa)

The gauge has to resolve about 20 Pa at 500 to 1000 Pa. One mm of water is 9.81 Pa.

| # | Exact title (as listed) | ASIN / URL | Brand | Range / accuracy | Price (approx., 2026-12-05) | Rating | Confirmed | Fit |
|---|---|---|---|---|---|---|---|---|
| 1a | **DIY U-tube**: 1/4 in vinyl tube (section 2) bent into a U and taped to a metre stick, water with a drop of food colouring | (tubing below) | n/a | any range. Reads to about 1 mm = 10 Pa | about $4 to 9 | n/a | physics | **Best value.** 1 kPa is a 102 mm difference between the legs, easy to read. Capillary rise is the same in both legs and cancels. Run the lead tube to a static tap through a packing-tape patch on the bag, away from the blower jet |
| 1b | "Digital Manometer HT-1890 Dual Port LCD Display Backlight Air Pressure Meter Differential Gauge Gas Pressure Tester with Storage Case 10Psi Pressure" | B07N2W26P6, https://www.amazon.com/Digital-Manometer-HT-1890-Pressure-Differential/dp/B07N2W26P6 | Walfront (seller brand) | HT-1890: ±13.79 kPa (±55 inH2O), resolution 0.01 kPa (0.01 inH2O = 2.5 Pa in inH2O mode), accuracy ±0.3 % FSO ≈ **±41 Pa** | "2 offers from $49.07" | 3.8 / 5 (13) | [A-snip]. HT-1890 spec [3rd]: testinstruments.pk, ddmeter, eBay/RISEPRO listings | **Good.** ±41 Pa is 4 to 8 % of the reading, and the differential ports read bag pressure directly. Read in inH2O for the finer step. 9 V battery: some listings say not included |
| 1c | "Boxwizard 26X15X6 Gas Pressure Meter Manometer U Gauge Ht-1890 Handheld Digital Manometer Differential Gauge Air Pressure Meter 11 Selectable Units" | B0D45C3HT4, https://www.amazon.com/Boxwizard-Manometer-Differential-Selectable-Boxwizardqfmath75zr/dp/B0D45C3HT4 | Boxwizard | same HT-1890 | $39.39 | unconfirmed | [A-snip] | Same meter, cheapest HT-1890 seen |
| 1d | "Digital Manometer, Dual Port Air Pressure Meter Pressure Gauge HVAC Gas Tester, Differential Pressure Manometer with 5/16 Inches Diameter Pressure Port, Hti-Xintai" | B07KQVWFMK, https://www.amazon.com/Digital-Manometer-Pressure-Differential-Hti-Xintai/dp/B07KQVWFMK | Hti-Xintai | the original-brand HT-1890 family. One mirror gives part no. CM-1890: check the model | unconfirmed | unconfirmed | [A-snip] | Likely fits. Its ports are 5/16 in, so use its own hoses: 1/4 in ID vinyl is a hard stretch onto a 5/16 in port |
| 1e | "Dwyer Flex-Tube Series 1222 U-Tube Manometer, 4-0-4"WC Using Red Gauge Fluid" | B00AZR67X2, https://www.amazon.com/Dwyer-Flex-Tube-U-Tube-Manometer-Tubing/dp/B00AZR67X2 | Dwyer | 8 in w.c. total ≈ 2.0 kPa, 0.1 in (25 Pa) divisions | Amazon price unconfirmed. Elsewhere $70 (Zoro) to $100 (Dwyer) | unconfirmed | [A-snip]. Range and price [3rd]: Zoro, dwyeromega.com | **Fits the range exactly** and is the real lab version of 1a. Costly for what it is. The -D model needs red gauge fluid, not water (the -W/M version is for water) |
| 1f | "SOESFOUFU U-Tube Manometer: 11.22inch High Accuracy Pressure Gauge 0-2000Pa - Easy-Read U-Shaped Differential Pressure Indicator for Gas Vacuum Pipeline Testing" | B0H1T6D35T, https://www.amazon.com/SOESFOUFU-U-Tube-Manometer-11-22inch-Differential/dp/B0H1T6D35T | SOESFOUFU | 0 to 2000 Pa water column | unconfirmed (a sibling SOESFOUFU U-tube, B0DKTS2N5F, was $19.69) | unconfirmed | [A-snip] | Right range, cheap. Gas-pipe tester with thin documentation. Same as 1a, with a printed scale |
| 1g | "Digital Manometer, Air and Gas Pressure Tester, Differential Dual Port Pressure Gauge, Large LCD Display with Backlight Klein Tools ET180 …" | B0BFD6XRD4 | Klein Tools | ±60 inH2O, **±1.5 % FS ≈ ±224 Pa** | unconfirmed | unconfirmed | [A-snip] | **Does not fit.** The error is 22 to 45 % of our reading |

Other cheap 0 to 2000 Pa U-gauges that showed up (listing exists, no specs or prices checked):
B0H1NQSS7G (SOESFOUFU 1Set), B0FCCW42W3 (Holibanna), B0F3NQ4QJX, B0F89MGTYV.
A Dwyer Magnehelic 2005 (0 to 5 in = 1.25 kPa, ±2 % FS = 25 Pa) would also fit, but its listing
was never checked (budget ran out).

## 2. Clear vinyl tubing, 1/4 in

| # | Exact title | ASIN / URL | Brand | Size / material | Price (approx.) | Rating | Confirmed | Fit |
|---|---|---|---|---|---|---|---|---|
| 2a | "Eastman 1/4 Inch ID (3/8 Inch OD) PVC Clear Vinyl Tubing, 10 Foot Length, 98617" | B07PY4KM8C, https://www.amazon.com/Ez-Flo-98617-Clear-Vinyl-Tubing/dp/B07PY4KM8C | Eastman (EZ-FLO) | 1/4 in ID × 3/8 in OD, 10 ft, PVC, 19 to 55 psi | **$4.18** | 4.6 / 5 (4,751) | [A-snip] | **Best pick.** 10 ft covers a 1.5 m U plus a 1 m lead |
| 2b | "Sealproof Unreinforced PVC 1/4-Inch-ID x 3/8-Inch OD Food Grade Clear Vinyl Tubing, 10 FT," | B07D9DK94V, https://www.amazon.com/Sealproof-Unreinforced-Tubing-4-Inch-ID-8-Inch/dp/B07D9DK94V | Sealproof | 1/4 × 3/8 in, 0.125 in wall, 10 ft, PVC | "no featured offers" when cached | unconfirmed | [A-snip] | Fits if in stock |
| 2c | "Eastrans 1/4 Inch ID, 10ft Clear Vinyl Tubing, Flexible PVC Plastic Tube" | B09Y5R8SSL, https://www.amazon.com/Flexible-Lightweight-Plastic-Chemical-Resistant/dp/B09Y5R8SSL | Eastrans | 1/4 in ID, 1.55 mm wall, 10 ft, PVC (not food grade) | unconfirmed | unconfirmed | [A-snip] | Fits (food grade doesn't matter here) |
| 2d | "Rollerflex Food Grade Crystal Clear Vinyl Tubing, 1/4-Inch ID x 3/8-Inch OD, 10-FT, Made in USA" | B07D9DQ7BJ, https://www.amazon.com/clp/B07D9DQ7BJ | Rollerflex | 1/4 × 3/8 in, 10 ft | unconfirmed | unconfirmed | [A-snip] | Fits |

## 3. Hole cutting: 24 mm holes, 140 mm pad disc

**Important:** 24 mm is a metric size. Inch punch sets jump from 7/8 in (22.2 mm, −14 % area)
to 1 in (25.4 mm, +12 % area). If the hole law says area matters, either use a metric 24 mm
punch or a compass cutter, or re-run the hole sizing at 25.4 mm. Rotary circle cutters for
paper bottom out at 1 in (25.4 mm), so they cannot cut a 24 mm hole.

| # | Exact title | ASIN / URL | Brand | Size range | Price (approx.) | Rating | Confirmed | Fit |
|---|---|---|---|---|---|---|---|---|
| 3a | "OLFA Compass Circle Cutter (CMP-1) - Cuts up to 6", Screw-Fixed Blade" | B000BK7NWC, https://www.amazon.com/OLFA-9911-Compass-Circle-Cutter/dp/B000BK7NWC | OLFA | **10 to 150 mm** diameter, includes 6 COB-1 blades | **$11.77** (offers $10.66 to $12.20) | 4.3 / 5 (2,303) | [A-snip]. The 1 to 15 cm range [3rd]: The Hidden Lair, Prex Hobby, Texas Art, Preservation Equipment | **Best pick: cuts both the 24 mm holes and the 140 mm pad.** Its dial markings are poor (reviewers say so), so set the radius with a ruler: 12.0 mm. Tape the film flat on the mat first. Cut the tape patch and the film together: the tape stiffens the film so it doesn't stretch. Use a fresh blade |
| 3b | "Prima Causa 13 Sharp Hollow Punch Tool Set Leather Kit Gasket Hole" | B01MG4R9P9, https://www.amazon.com/Prima-Causa-Hollow-Leather-Gasket/dp/B01MG4R9P9 | Prima Causa | 3/16 to 1-3/8 in (5 to 35 mm), 13 heads incl. 25, 28, 32 mm | unconfirmed | unconfirmed | [A-snip] | Gives a clean, round, repeatable hole, but **no 24 mm**. Punch onto a hard board (end-grain wood or a PE kitchen board) with a mallet, never on the self-healing mat |
| 3c | "Sutekus Hole Punch Set 14pcs Sharp Hollow Punch Kit Gasket Punch Set Gasket Cutter Foam Cutter Leather Punches Tools 3/16" to 1-3/8"" | B0C9Q4KBFH, https://www.amazon.com/Sutekus-Hole-Hollow-Leather-Punches/dp/B0C9Q4KBFH | Sutekus | 5 to 35 mm in inch steps: 13, 16, 19, 22, 25, 28, 32 mm | unconfirmed | unconfirmed | [A-snip] | As 3b. 22 and 25 mm bracket 24 mm |
| 3d | "ABN Hollow Punch Kit Leather Punches Tools Hole Punch Set Gasket Punch Set Gasket Cutter 3/16 to 1-3/8in (5-35mm)" | B07PQYRG9K, https://www.amazon.com/ABN-Hollow-Leather-Punches-Gasket/dp/B07PQYRG9K | ABN | 5 to 35 mm (inch steps) | unconfirmed | unconfirmed | [A-snip] | As 3b |
| 3e | Mayhew Pro 24 mm hollow punch, mfr # 50565 | Amazon listing **unconfirmed**. Zoro: https://zoro.com/mayhew-pro-hollow-punch-round-steel-24mm-x-1-14-in-50565/i/G4595394 | Mayhew | exactly 24 mm | $21.75 at Zoro | n/a | [3rd] Zoro | **The only exact 24 mm punch found.** Not confirmed on Amazon. (The 16-piece Mayhew 66004 metric set, 3 to 30 mm, has a 24 mm punch but costs $225+, so it isn't worth it.) |
| 3f | "NEIKO 02604A Hole Punch Set, SAE & Metric, 3/16 – 1-3/8 & 5 – 35mm, 14 piece" | https://www.amazon.com/clp/B09YYWYNJ4 | NEIKO | SAE + metric heads | unconfirmed | unconfirmed | [A-snip] title only | Might include a 24 mm head; **its metric sizes are unconfirmed**. Check the size list before buying |

## 4. Cutting mat

The 480 × 470 mm sheet has to lie flat on the mat, so **24 × 36 in (610 × 915 mm) is the
smallest that works**. An 18 × 24 in mat (457 × 610 mm) is narrower than the sheet.

| # | Exact title | ASIN / URL | Brand | Size / material | Price (approx.) | Rating | Confirmed | Fit |
|---|---|---|---|---|---|---|---|---|
| 4a | "Fiskars Self Healing Cutting Mat for Quilting, Arts and Crafts, 24" x 36" Grid, Sewing Mat, Craft Cutting Board, Sewing Supplies and Quilting Tools" | B000YZASYO, https://www.amazon.com/Fiskars-12-83727097J-Healing-Rotary-Cutting/dp/B000YZASYO | Fiskars | 24 × 36 in, self-healing, grid | **$32.97** | 4.7 / 5 (12,149) | [A-snip] | **Best pick.** The grid also helps lay out the hole centres at ±100 mm |
| 4b | "WORKLION 24" x 36" Large Self Healing PVC Cutting Mat, Double Sided, Gridded Rotary Cutting Board for Craft, Fabric, Quilting, Sewing, Scrapbooking - Art Project…" | B07MPB4GN4, https://www.amazon.com/WORKLION-Healing-Cutting-Quilting-Scrapbooking/dp/B07MPB4GN4 | WORKLION | 24 × 36 in, 5-layer PVC, double-sided | unconfirmed | 4.7 / 5 (≈13,200) | [A-snip]. Rating [3rd]: desertcart mirrors | Fits |
| 4c | "OLFA Double-Sided Self-Healing Rotary Mat 24"X36"-Green, RM-MG-01" | B0D48RCZ39, https://www.amazon.com/OLFA-Double-Sided-Self-Healing-Rotary-RM-MG-01/dp/B0D48RCZ39 | OLFA | 24 × 36 in, double-sided | seen $41.99 to $64.84 (coupons vary) | unconfirmed | [A-snip] | Fits. Premium price |

## 5. Talc or baby powder (footprint test)

Use: dust the bench floor lightly, hover the craft, and read the contact marks (see
`aircaster_pillow.md` §footprint). A fine talc leaves a crisper mark than cornstarch. Wipe the
pad and the bag before timed runs, and never use powder at the event: it changes floor friction.

| # | Exact title | ASIN / URL | Brand | Material / size | Price (approx.) | Rating | Confirmed | Fit |
|---|---|---|---|---|---|---|---|---|
| 5a | "1 Quart Super Purity Talcum Powder, Extremely Fine Talc Powder for Chalk Painting, Multiple Purpose Talcum Unscented with Excellent Lubrication, for Bike and Auto Tire Repairing - by TITGGI" | B0B7DLTJ15, https://www.amazon.com/Powder-Extremely-Talc-Unscented-Lubrication/dp/B0B7DLTJ15 | TITGGI | talc, 6.5 µm, 1 qt, unscented | unconfirmed | unconfirmed | [A-snip]. Particle size [3rd]: desertcart | **Best for marks** (fine, unscented). A quart is far more than we need |
| 5b | "Besucce 2.2 LBS Super Purity Talcum Powder, Extremely Fine Talc Powder for Chalk Painting, …" | B0CQQRP5GM, https://www.amazon.com/Besucce-Extremely-Unscented-Excellent-Lubrication/dp/B0CQQRP5GM | Besucce | talc, 2.2 lb, no additives | unconfirmed | unconfirmed | [A-snip] | Fits, oversized |
| 5c | "Pure Natural Talcum Powder Ideal for Rubber and Latex Garments Unscented Talc" | B07VJY92VZ, https://www.amazon.com/Natural-Talcum-Powder-Garments-Unscented/dp/B07VJY92VZ | unconfirmed | talc, unscented | unconfirmed | unconfirmed | [A-snip] | Fits, smaller pack |
| 5d | "Johnson's Baby Powder, Pure Cornstarch with Aloe & Vitamin E, 15-Ounce Bottles (Pack of 6)" (single 15 oz: B0009STDJW, scented) | B001E96MJE, https://www.amazon.com/Johnsons-Baby-Cornstarch-Vitamin-15-Ounce/dp/B001E96MJE | Johnson's (Kenvue) | cornstarch (Johnson's is no longer talc), 15 oz | unconfirmed | unconfirmed | [A-snip] | Works, but is coarser. **Cheapest route: a bottle from any pharmacy** |

## 6. "Hovercraft skirt material" on Amazon

**None found.** Searches for hovercraft skirt material or fabric on amazon.com returned only
clothing, kayak spray skirts (PVC-coated nylon) and mobile-home skirting. Real hovercraft
skirt cloth (16 to 18 oz neoprene- or vinyl-coated nylon: Universal Hovercraft, Sevtec,
Trelleborg) is sold by hovercraft suppliers, not on Amazon. At 0.5 to 1 kPa and 2.7 kg it would
also be far too stiff and heavy for this bag.

The one kit listing with a skirt: "Strawbees Hovercraft Kit STEM Building Set, 76 Pieces",
B082WL96P6 (https://www.amazon.com/Strawbees-Hovercraft-STEM-Building-Pieces/dp/B082WL96P6)
[A-snip]. Its skirt is unspecified and sized for that kit. **Does not fit.** For the skirt film,
use the material shortlist (`mat_*.md` / `materials.md`).

---

## Suggested basket (about $55 to $100)

| Item | Pick | ≈ $ |
|---|---|---|
| Gauge | DIY U-tube from 2a (+ a metre stick you own). Add 1b/1c HT-1890 if you want a digital number | 4 (+39 to 49) |
| Tubing | 2a Eastman 98617 | 4 |
| Hole cutter | 3a OLFA CMP-1 (24 mm and 140 mm). Optional 3e Mayhew 24 mm punch for repeat holes | 12 (+22) |
| Mat | 4a Fiskars 24 × 36 | 33 |
| Powder | any baby powder (5d) or 5a talc | 5 to 15 |
