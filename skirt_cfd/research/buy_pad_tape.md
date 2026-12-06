# Buying list: wear pad face and tape for the pillow skirt

Seen 2026-12-05. Task `pad_tape`: real Amazon.com listings for the wear-pad face (UHMW-PE tape,
PTFE tape, thin HDPE/UHMW sheet, Coroplast) and for tapes that stick to the polyethylene skirt.

## How these were checked (read this first)

- **Amazon blocked every direct fetch** (HTTP 503 on `/dp/`, `/clp/` and search pages;
  camelcamelcamel 403; a plain `curl` was not permitted in this session). So no Amazon page was read
  directly.
- Every Amazon listing below was **seen in web-search results** (the search index returned the
  Amazon URL and the exact product title). The ASIN is the 10-character code in that URL. A
  listing marked "ASIN from search index" exists or existed under that URL; it may since be
  unavailable.
- Specs come from the **listing title** (what the seller claims) and, where marked, from the
  **manufacturer's page / data sheet** or another retailer (3M, Cantech, DuPont, Uline, Zoro,
  Fisher/Grainger, McMaster).
- **Amazon prices and ratings were not visible** in any search snippet. Where a price is given it
  is another retailer's, marked as such, approximate and dated 2026-12-05. Check the Amazon page
  before buying.
- The web-search budget for this run ran out before tesa 4646's spec sheet and some prices were
  checked; those are marked "not checked".
- Nothing here is invented: if a listing or spec could not be found it says **unconfirmed**.

## What the pad and tape have to do (from the brief and `rules_track.md`)

- Pad: a 140 mm disc taped under the bag centre (now 0.48 mm PLA, about 9 g). It is the part that
  touches the floor at launch and on bumps. Lower friction than PLA, smooth leading edge, light,
  and it must not peel off (rule 4j: a part that falls off is a construction penalty; 4i: the craft
  must break away from rest within 3 s).
- Tape: holds the 3-mil LDPE sheet to the PLA lip wall, patches the two 24 mm holes, and holds the
  pad. Polyethylene is low-surface-energy: ordinary packing tape lifts. Tapes made for PE vapour
  barrier / greenhouse film use adhesives formulated for it.
- Sizes for the 140 mm disc: 2 in tape needs **3 strips** butted (152 mm); 3 in or 4 in tape needs
  **2 strips**; 6 in tape covers it in **one piece**. Run any seam **fore-aft** (along travel) so no
  tape edge faces the direction of motion, and round the disc edge.
- Mass of a 140 mm disc (area 0.0154 m^2): PLA 0.48 mm about 9 g; HDPE 0.8 mm about 12 g;
  UHMW/HDPE 1.6 mm about 23 g; 10-mil UHMW tape layer about 3-4 g; 4 mm Coroplast about 8-11 g
  (sheet weight 500-700 g/m^2 typical, not checked for these listings).

## 1. UHMW-PE tape (pad face, best first choice)

UHMW tape is the standard "slick surface" tape (3M calls it a slip-plane tape for sliding
applications). Plan: tape it over the existing PLA pad (or over a thin HDPE disc), so the floor
only ever touches UHMW.

| # | Exact title (as indexed) | ASIN / URL | Brand | Thickness, material, adhesive | Size | Price (approx., 2026-12-05) | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 1a | WOD SPT7A UHMW Polyethylene Transparent Film Slick Tape, 4 inch x 36 yd. Aggressive Adhesive - Ideal For Squeak Reduction, Drawers, and Bearings | B07JFK4HG9, https://www.amazon.com/WOD-Polyethylene-Transparent-Tape-Aggressive/dp/B07JFK4HG9 | WOD | UHMW-PE film, acrylic adhesive (listing). Thickness not in title; WOD's SPT7A is the ~7 mil grade by its name (SPT10A is listed elsewhere as 11.8 mil total): **thickness unconfirmed** | 4 in x 36 yd | Amazon price not seen | not seen | ASIN from search index; material/adhesive from listing snippet | **Good.** 2 strips cover the disc. 36 yd is far more than needed |
| 1b | WOD SPT7A UHMW Polyethylene Transparent Film Slick Tape, 3 inch x 10 ft. Aggressive Adhesive - Ideal For Squeak Reduction, Drawers, and Bearings | B0DHLPQHJ2, https://www.amazon.com/WOD-Polyethylene-Transparent-Tape-Aggressive/dp/B0DHLPQHJ2 | WOD | as 1a | 3 in x 10 ft | not seen | not seen | ASIN from search index | **Best size for us**: 10 ft = about 20 pads, 2 strips per disc, cheapest roll likely |
| 1c | uhmw,Ultra High Molecular Weight Polyethylene Tape(3" x 5Yds, 10Mils) | B0GZNFQM7L, https://www.amazon.com/clp/B0GZNFQM7L | generic (unbranded) | UHMW-PE, 10 mil (title) | 3 in x 5 yd | not seen | not seen | ASIN from `/clp/` URL in search index; spec from title only | Good size; thicker film wears longer. Unknown seller quality |
| 1d | WOD SPT7A UHMW Polyethylene Transparent Film Slick Tape, 2 inch x 36 yd. Aggressive Adhesive | B07JF72FH2, https://www.amazon.com/clp/B07JF72FH2 | WOD | as 1a | 2 in x 36 yd | not seen | not seen | ASIN from `/clp/` URL | Works (3 strips) but more seams |
| 1e | TapeCase, 2-36-423-10, Squeak Reduction UHMW Polyethylene Tape, High Tack Acrylic Adhesive, Translucent, 2 in x 36 yd, 1 Roll | B00823J61Q, https://www.amazon.com/clp/B00823J61Q | TapeCase (converter of 3M 5423-type stock by the part number) | UHMW-PE, high-tack acrylic; "-10" suffix suggests 10 mil, **not stated** | 2 in x 36 yd | not seen | not seen | ASIN from `/clp/` URL | Works (3 strips) |
| 1f | GGR Supplies UHMW Tape Low Friction Slippery Polyethylene Film ..., Clear, 4 in x 36 yds | B082VJPGVS (`/clp/` URL; size variant not pinned), https://www.amazon.com/clp/B082VJPGVS | GGR Supplies | UHMW-PE; thickness **not found** | 4 in x 36 yd (one variant) | not seen | not seen | title from search index; thickness unconfirmed | Possible; check thickness on the page |
| 1g | 3M UHMW Film Tape 5421 Transparent, 3 in x 18 yd 6.7 mil | B000SPO4DG, https://www.amazon.com/clp/B000SPO4DG | 3M | UHMW-PE 6.7 mil, rubber adhesive (3M 5421 spec) | 3 in x 18 yd | not seen on Amazon | not seen | ASIN from `/clp/` URL; spec on 3m.com (5421 product pages) | Good, genuine 3M. 3M marks it industrial-only, so Amazon stock is third-party resale |

Not on Amazon (reference, confirmed on the seller's site): **3M 5423** (12 mil UHMW, rubber
adhesive, liner) at Uline 2 in x 18 yd (S-18660) and Zoro 2 in x 5 yd (G4244563); 3M notes it is
"not for consumer sale". Grainger/Fisher list a **6 in x 5 yd, 6.7 mil** UHMW tape
(Fisher 502754310): the only one-piece 140 mm option found. McMaster "Low-Friction UHMW Tape"
comes 1/4 in to 6 in wide and wider.

## 2. PTFE (Teflon) film tape

PTFE has the lowest friction of anything here (Zoro lists a PTFE sheet at COF 0.07), but the
film is soft and wears faster than UHMW against a rough floor, and thin films nick. Two kinds
show up: **skived PTFE film** (smooth, what we want) and **PTFE-coated fibreglass cloth**
(much tougher, but the weave texture is rougher; it is the "heat sealer" tape). No adhesive PTFE
sheet 140 mm or wider was found on Amazon (McMaster sells adhesive-back PTFE film by the foot).

| # | Exact title | ASIN / URL | Brand | Thickness, material, adhesive | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 2a | Skived PTFE (Teflon) Tape, 3 mil w/Silicone Adhesive, 2 inch x 36 Yards | B01E659IFW, https://www.amazon.com/Skived-Teflon-Silicone-Adhesive-yards/dp/B01E659IFW | MJ May (per search snippet) | skived PTFE 3 mil, silicone adhesive | 2 in x 36 yd | not seen | not seen | ASIN from search index; spec from title | **Best PTFE pick.** 3 strips; silicone adhesive grips PLA/HDPE but poorly on LDPE, so stick it to the pad, not the bag |
| 2b | Skived PTFE (Teflon) Tape, 5 mil w/Silicone Adhesive, 2 inch x 36 Yards | B01E659MGM, https://www.amazon.com/Skived-Teflon-Silicone-Adhesive-yards/dp/B01E659MGM | MJ May | skived PTFE 5 mil, silicone | 2 in x 36 yd | not seen | not seen | as 2a | Thicker, more wear life; same use |
| 2c | 3M 5480 Gray PTFE Skived Film Tape Roll - 2 in. x 15 ft. Non Stick with Pressure Sensitive Silicone Adhesive | B007Y7FGN8, https://www.amazon.com/clp/B007Y7FGN8 | 3M (reseller roll) | skived PTFE, 3.7 mil (3M 5480 spec), silicone | 2 in x 15 ft | not seen; Uline 2 in x 36 yd roll is about $460 for reference | not seen | ASIN from `/clp/` URL; spec on 3m.com / Uline | Genuine 3M in a short roll: right amount for a few pads |
| 2d | Skived PTFE Tapes 2 Mil (80204) (2" (50.8mm) x 36Yd-1 Roll Per Case, Natural) | B01NC2Y9B8, https://www.amazon.com/Skived-Tapes-50-8mm-36Yd-1-Natural/dp/B01NC2Y9B8 | not stated | skived PTFE 2 mil | 2 in x 36 yd | not seen | not seen | ASIN from search index | Thin, wears through soonest; lowest priority |
| 2e | 2"x10m White PTFE Teflon Tape Nonstick Tape 500℉ High-Temp Fiberglass Adhesive Tape | B078KG159Z, https://www.amazon.com/Teflon-Nonstick-High-Temp-Fiberglass-Adhesive/dp/B078KG159Z | not stated | PTFE-coated **fibreglass cloth**, 0.13 mm (130 um), silicone | 2 in x 33 ft | not seen | not seen | ASIN and spec from search snippet | Tough and cheap, but woven texture; use if skived tape wears through |
| 2f | Heat Resistant Tape, 2 Inch x 33 Feet High Temperature Tape PTFE Adhesive ... White, 0.13mm Thick | B0GQK7FZZX, https://us.amazon.com/Resistant-Temperature-Waterproof-Insulation-Protection/dp/B0GQK7FZZX | not stated | "PTFE adhesive", 0.13 mm; film vs cloth **not stated** | 2 in x 33 ft | not seen | not seen | ASIN from search index | Unknown construction; skip unless 2a-2c are out |

## 3. Thin HDPE / UHMW sheet (cut a 140 mm disc instead of PLA)

Thin sheet on Amazon is scarce: the thinnest found is 1/32 in (0.8 mm) HDPE; UHMW starts at
1/16 in (1.6 mm). Both cut with scissors / a utility knife and a printed or paper template.
At 0.8 mm HDPE is still flexible enough to follow the bag; 1.6 mm is stiff and about 23 g.

| # | Exact title | ASIN / URL | Brand | Thickness, material | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 3a | HDPE (High Density Polyethylene) White Sheet .032" (1/32) x 12" x 12" 32 pcs | B09LK3VQP7, https://www.amazon.com/HDPE-Density-Polyethylene-White-Sheet/dp/B09LK3VQP7 | not stated | HDPE 0.032 in (0.81 mm) | 12 x 12 in, 32 pieces | not seen | not seen | ASIN and title from search index | **Best sheet pick**: 0.8 mm, ~12 g disc, 4 discs per sheet, lots of spares. HDPE takes the PE-film tapes below well |
| 3b | UHMW PE Black Sheet 1/16" .062" x 12" x 24" 2 Pcs | B09LJ2F6WR, https://www.amazon.com/clp/B09LJ2F6WR | not stated | UHMW-PE 1.6 mm | 12 x 24 in, 2 pieces | not seen | not seen | ASIN from `/clp/` URL | Slipperiest and toughest sheet, but ~23 g and stiff. Use if pads wear through |
| 3c | UHMW Polyethylene Plastic Sheet, White, 1/16 in Thick x 24 in Wide x 48 in Long | B0C3TBL73B, https://www.amazon.com/clp/B0C3TBL73B | not stated | UHMW-PE 1.6 mm | 24 x 48 in | not seen | not seen | ASIN from `/clp/` URL | Far more than needed |
| 3d | (Plastic-Craft) UHMW sheet, virgin natural, 1/16" (0.0625") x 12" x 12" | B0C2JML628, https://www.amazon.com/UHMW-Sheet-Virgin-Natural-Thick/dp/B0C2JML628 | Plastic-Craft | UHMW-PE 1.6 mm, about 0.33 lb | 12 x 12 in | not seen | not seen | ASIN from search index; exact full title **not captured** | Small UHMW option |
| 3e | DMiotech 12 x 12 x 1/16 Inch Plastic UHMW Sheets | **unconfirmed** (no URL captured) | DMiotech | UHMW 1.6 mm | 12 x 12 in | not seen | "Amazon's Choice" per snippet | search snippet only | Listing seen in a summary, URL not; check before buying |

Off Amazon (confirmed on seller sites): McMaster HDPE squares 12 x 12 x 1/32 in; Zoro "USA
Industrials" HDPE 12 x 12 x 1/16 in (G2422526) and 24 x 12 x 1/16 in at about $10.39 (G900436869).

## 4. Corrugated plastic (Coroplast) 2-4 mm

Corrugated polypropylene. Good for **cutting templates and a stiff test pad**, not a good floor
face: PP is less slick than UHMW/PTFE, the flutes leave open edges that can catch, and a 4 mm rigid
disc stops the bag from conforming. If used as a pad, cover the floor face with UHMW tape and run
the flutes fore-aft.

| # | Exact title | ASIN / URL | Brand | Thickness, material | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 4a | Corrugated Plastic 4mm Boards - 18"x12" (10 Sheets) …Vertical (White) | B07D5FBJKX, https://www.amazon.com/clp/B07D5FBJKX | not stated | PP twinwall 4 mm | 12 x 18 in, 10 sheets | not seen | not seen | ASIN from `/clp/` URL | Right size and count for templates + test pads |
| 4b | WAF 4MM Corrugated Plastic Sheets (white, 18 x 12 x 0.4 in per listing dimensions) | B0BSB4RFGL, https://www.amazon.com/Corrugated-Plastic-Waterproof-Lightweight-WholesaleArtsFrames-com/dp/B0BSB4RFGL | WholesaleArtsFrames (WAF) | PP twinwall 4 mm | 12 x 18 in, single sheet listing | not seen | not seen | ASIN from search index | OK, single sheet |
| 4c | 10 Pack Sibe-R-Plastics Corrugated Plastic Sheets-Sign 12" x 24" Vertical Black and White | B09LJD8QKM, https://www.amazon.com/clp/B09LJD8QKM | Sibe-R-Plastic | PP twinwall, thickness **not in title** (Sibe-R sells 4 mm) | 12 x 24 in, 10 | not seen; Walmart's 2-pack 12 x 12 x 4 mm white about $11 for reference | not seen | ASIN from `/clp/` URL | OK |
| 4d | Corrugated Plastic 18" x 24" 4mm White Blank Sign Sheets Coroplast Intepro | B00U6DXLT8, https://www.amazon.com/clp/B00U6DXLT8 | Intepro (Coroplast) | PP twinwall 4 mm | 18 x 24 in | not seen | not seen | ASIN from `/clp/` URL | Bigger than needed |

No 2-3 mm Coroplast listing was found on Amazon in this run (**unconfirmed**).

## 5. Tapes that stick to polyethylene

### 5.1 Greenhouse / poly film repair tape (PE film + acrylic made for PE)

Best for: hole patches (cut the 24 mm holes through these), the pad-to-bag joint, sealing the
lip. Clear, thin, conformable, UV-stable.

| # | Exact title | ASIN / URL | Brand | Spec | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 5a | tesa Greenhouse Repair Tape [UV Resistant] (4646): 4 in. x 36 yds. (Clear) | B0CK7H2RZG, https://www.amazon.com/clp/B0CK7H2RZG | tesa | PE greenhouse repair tape, clear, UV (title); thickness **not checked** | 4 in x 36 yd | not seen | not seen | ASIN from `/clp/` URL | **Top pick**: brand-name, 4 in wide makes one-piece hole patches |
| 5b | A&A Green Store Greenhouse Plastic Poly Permanent Repair Tape UV Clear (4 in. x 108 ft.) | B07HJYZZ8X, https://www.amazon.com/Green-Store-Greenhouse-Plastic-Permanent/dp/B07HJYZZ8X | A&A Green Store | single-coated, 6 mil (snippet) | 4 in x 108 ft | not seen | not seen | ASIN and spec from search snippet | Good |
| 5c | Jiggly Greenhouse 4 Inch x 49 Feet Plastic Repair Tape Roll | B07W86VVR3, https://www.amazon.com/Greenhouse-Plastic-Repair-Tape-Roll/dp/B07W86VVR3 | Jiggly Greenhouse | UV-stabilised PE, paper liner (snippet) | 4 in x 49 ft | not seen | not seen | ASIN from search index | Good, short roll |
| 5d | Pueatte Greenhouse Repair Tape, 6.3 mil Thickness Greenhouse Plastic Tape, Clear UV Resistant Greenhouse Sheeting Coverings Film Tape(4inX263ft) | B0DS3Q6KC1, https://www.amazon.com/Greenhouse-Thickness-Resistant-Coverings-4inX263ft/dp/B0DS3Q6KC1 | Pueatte | 6.3 mil clear PE | 4 in x 263 ft | not seen | not seen | ASIN from search index | Good, more than needed |
| 5e | GOETOR Greenhouse Tape Plastic Polyethylene Film Repair Tape 4 Inch x 100 FT Heavy-Duty ... | B0BPX8588C, https://www.amazon.com/GOETOR-Greenhouse-Plastic-Polyethylene-Repair/dp/B0BPX8588C | GOETOR | PE film repair tape | 4 in x 100 ft | not seen | not seen | ASIN from search index | Good |

"Lockdown", "Tufftape" and a Nashua poly repair tape: **not found** on Amazon in this run
(unconfirmed). The nearest documented equivalent is 3M Polyethylene Tape 480 (made for patching
PE sheeting; 3m.com), not looked up on Amazon.

### 5.2 Tuck Tape (Cantech) and similar sheathing / vapour-barrier tape

Best for: the main skirt-to-lip wrap (strong, holds on PE and on PLA).

| # | Exact title | ASIN / URL | Brand | Spec | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 5f | Tuck Tape Construction Sheathing Tape, Vapor Barrier PE Tape, Epoxy Resin Tape, 2.4 in x 180 ft, Blue | B07MCW1N5W, https://www.amazon.com/Tuck-Tape-Construction-Grade-Sheathing/dp/B07MCW1N5W | Cantech Tuck Tape | Blue = Cantech 219 "for PE vapour barrier": UV polypropylene film, solvent acrylic, 4.1 mil, 60 oz/in to steel; "outstanding adhesion on polyethylene" | 60 mm x 55 m | not seen | not seen | ASIN from search index; spec from Cantech 21908 data sheet and Canadian retailers | **Top pick for the lip wrap**: the one Tuck Tape made for PE film |
| 5g | Tuck Tape Construction Sheathing Tape, Epoxy Resin Tape, 2.4 in x 180 ft (Red) | Amazon.com ASIN **unconfirmed** (the indexed URL B088R7Z8ML is amazon.co.uk) | Cantech Tuck Tape | Red = 205: UV PP film, solvent acrylic, 3 mil, 40 oz/in | 60 mm x 55 m | third-party sites $34-90 (unreliable) | not seen | Cantech 205 data sheet | Works, but the blue one is the PE grade |
| 5h | 3M Construction Seaming Tape 8087CW, Red | Amazon listing seen in a summary, ASIN **unconfirmed** | 3M | BOPP backing, acrylic PSA, rated as vapour-barrier seal on PE film (3M TDS) | 60 mm x 50 m | not seen | not seen | 3M data sheet; Uline S-16205 | Good alternative; 3M marks it industrial-only |

### 5.3 Tyvek tape

| # | Exact title | ASIN / URL | Brand | Spec | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 5i | Tyvek Sheathing Tape 1.88" x 164' | B000OZX35K, https://www.amazon.com/clp/B000OZX35K | DuPont Tyvek | polypropylene film, acrylic (eBay "TYTAPE2" description); made for Tyvek, which is HDPE | 1.88 in x 164 ft | Amazon not seen; Ace $24.99, Walmart about $26 for reference | not seen | ASIN from `/clp/` URL; spec from DuPont / Ace / Walmart | Good on PE, white, narrower. Second choice to blue Tuck Tape |

### 5.4 3M VHB LSE

| # | Exact title | ASIN / URL | Brand | Spec | Size | Price | Rating | How confirmed | Fit |
|---|---|---|---|---|---|---|---|---|---|
| 5j | 3M VHB LSE (LSE-060WF / LSE-110WF / LSE-160WF) | **unconfirmed**: no Amazon listing found | 3M | double-sided acrylic foam for low-surface-energy plastics | | | | not found | Not needed for a taped bag: double-sided foam would only matter for bonding the pad to the bag face-to-face |
| 5k | 3M VHB Tape 4991, 1" x 5 yards, Gray, Double-Sided, Permanent, High Strength, Long-Term Durability | B007Y7H29E, https://www.amazon.com/3M-Double-Sided-Permanent-Long-Term-Durability/dp/B007Y7H29E | 3M | 2.3 mm grey acrylic foam (title) | 1 in x 5 yd | not seen | not seen | ASIN from search index | **Does not fit**: 4991 is general-purpose VHB, not the LSE adhesive, and 2.3 mm is thick and heavy. Listed only so nobody buys it by mistake |

## Recommended order (one basket)

1. **WOD SPT7A UHMW 3 in x 10 ft** (B0DHLPQHJ2): face the existing PLA pad (2 strips, seam
   fore-aft). Fallback: the 10-mil generic 3 in x 5 yd (B0GZNFQM7L) or 3M 5421 3 in (B000SPO4DG).
2. **tesa 4646 greenhouse repair tape 4 in** (B0CK7H2RZG): hole patches and pad edge. Fallback:
   A&A 6 mil (B07HJYZZ8X).
3. **Blue Tuck Tape** (B07MCW1N5W): lip wrap. Fallback: Tyvek tape (B000OZX35K).
4. Optional: **HDPE 1/32 in 12 x 12 32-pack** (B09LK3VQP7) for spare pads; **skived PTFE 3 mil 2 in**
   (B01E659IFW) as an A/B against UHMW on the actual track floor; one **Coroplast 4 mm 12 x 18
   10-pack** (B07D5FBJKX) for templates.

Before buying, open each Amazon page and confirm: thickness, width, that it is in stock, price,
and (for 3M parts) that the seller is credible.
