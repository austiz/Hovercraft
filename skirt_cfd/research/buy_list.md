# Skirt buy list: verified (skeptic pass, 2026-12-05)

Checks the three shopper reports (`buy_sheet.md`, `buy_pad_tape.md`, `buy_kit.md`) against the
materials ranking (`materials.md`) and, where a page would load, against the maker or seller.

## How much could be checked (read this first)

- **Amazon blocked this pass too** (`/dp/B0HHMHDQB7` returned HTTP 503). No Amazon page was
  re-opened here. Each ASIN's existence rests on the shopper's evidence: a page read
  (`buy_sheet.md`) or an Amazon URL in a search result (`buy_pad_tape.md`, `buy_kit.md`).
- **The web-search budget was already used up** when this pass started (both searches
  were refused). No new search was run. Direct fetches of maker or seller pages worked for
  Uline and tesa. tuckbrand.com loaded but gave no specs. Zoro and 3M returned 403, OLFA 429,
  and the Intertape PDF came back as a logo file.
- **Verified here** means a maker or seller page read in this pass, quoted below. **Shopper**
  means the shopper's evidence only. **Inferred** means a guess, labelled as one.
- Prices are approximate. Where no price was seen, check it at checkout.

### Verified in this pass

| Item | Source read | What it says |
|---|---|---|
| Uline S-12949C | uline.com product page | 3 mil, **LLDPE**, **0 % recycled**, 36 × 58 in, flat seal bottom, roll packed, 15 a carton, 6 lb a carton, $22 / $21, clear, USA |
| tesa 4646 | tesa.com/en-us/industry/tesa-4646.html | "transparent, UV-stabilized polyethylene film", acrylic PSA, **7.09 mil (180 µm)**, for "repairing damaged greenhouse films", permanent |
| Tuck Tape blue | tuckbrand.com/tuck-tape | "Blue Sheathing Tape" exists. Its image file is named 21908. Specs come from the Intertape 21908 sheet read in `mat_pad_tape.md` (solvent acrylic on UV PP, 4.1 mil, "outstanding adhesion on polyethylene", CCMC-evaluated for PE vapour barrier) |

A carton of 15 Uline bags weighs 6 lb, so one bag is about 181 g. One bag is two 36 × 58 in
layers, 2.69 m². That gives **about 67 g/m²** [calc], which agrees with 3 mil × 0.92 g/cm³
(70 g/m²).

---

## The list

| Item | Pick | URL | Spec | ≈ Price | Confidence | Why |
|---|---|---|---|---|---|---|
| **Sheet: best** | Uline S-12949C contractor bag, 3 mil clear | https://www.uline.com/Product/Detail/S-12949C/Trash-Liners-Bags/Uline-Contractors-Bags-44-55-Gallon-3-Mil-Clear | 3 mil virgin LLDPE, 36 × 58 in, 15 bags | $22 a carton (+ freight, not seen) | **High** (verified here) | `materials.md` §3.1 pick: a known resin with no recycled content, like what is used now. It is a bag, but each layer is a seamless 91 × 147 cm single sheet: slit it and cut the 48 × 47 cm piece clear of the bottom seal and the side folds. That gives 4–6 skirts a bag. |
| Sheet: backup | Farm Plastic Supply clear sheeting, 4 mil, 3 × 100 ft | https://www.amazon.com/dp/B0855CLNSH | 4 mil LDPE (seller states "low-density polyethylene"), rolled flat, 91 cm wide | ~$45 | Medium (shopper read the page) | A true flat roll with no fold creases, and 994 ratings. It is heavier (~21 g a sheet against 16 g), but `materials.md` §1 shows a sheet's weight costs under 1 Pa, so that doesn't matter. Its slip-additive content is unknown, so run tilt test T1 on it. |
| **Pad body: best** | Keep the printed `wear_pad` (0.48 mm PLA, ~9 g) | (in the repo) | n/a | $0 | High | `materials.md` §3.3: geometry decides lift, not the pad. Don't buy a pad body until the sims ask for stand-off. |
| Pad body: backup | 3/16 in foam board, any craft brand, bought locally | none | ~5 mm thick, about 6 g a disc (**unverified: weigh one**) | ~$3–5 | Low | Only if the sims want ~5 mm of stand-off (`materials.md` §3.3). Face it with the UHMW tape below. |
| **Floor-face tape: best** | WOD SPT7A UHMW slick tape, 3 in × 10 ft | https://www.amazon.com/dp/B0DHLPQHJ2 | UHMW-PE film with acrylic adhesive (listing title). **Thickness is not stated**: "~7 mil" is inferred from the model number | not seen | Medium (search index only) | `materials.md` §3.2: μ 0.07–0.12 against PLA's 0.35–0.55. Use 2 strips with the seam running fore-aft, on the **PLA pad only**, trimmed to the pad outline. Never lap it onto the film: acrylic holds poorly on PE. 10 ft is about 20 pads. |
| Floor-face tape: backup | Skived PTFE tape, 3 mil, silicone adhesive, 2 in × 36 yd | https://www.amazon.com/dp/B01E659IFW | skived PTFE film 3 mil (title) | not seen | Medium (search index only) | It is also the `materials.md` §3.7 A/B. Friction is a tie with UHMW, but it wears faster. The silicone adhesive grips PLA, not LDPE, so it goes on the pad only. Use 3 strips. |
| **Tape, lip wrap: best** | Tuck Tape blue sheathing tape (Intertape/Cantech 21908), 2.4 in × 180 ft | https://www.amazon.com/dp/B07MCW1N5W | solvent acrylic on UV PP, 4.1 mil, PE-rated | not seen | Medium-high | The only tape here rated for PE film. Run it over the ridge so its top edge lands on PLA. It leaves residue when removed. The Amazon title's "Epoxy Resin Tape" is keyword stuffing, not the chemistry. Check that the listing photo shows **blue**, not the red 205. |
| Tape, lip wrap: backup | DuPont Tyvek tape, 1.88 in × 164 ft | https://www.amazon.com/dp/B000OZX35K (or Ace, $24.99) | acrylic on PP; peels at 1.75 N/cm on PE straight away and 2.2 N/cm at 72 h (DuPont bulletin, `mat_pad_tape.md`) | ~$25 | Medium-high | It clears the ~1.26 N/cm worst-case joint load, and you can buy it locally. |
| **Tape, hole patches: best** | tesa 4646 greenhouse repair tape, 4 in × 36 yd | https://www.amazon.com/dp/B0CK7H2RZG | PE film, acrylic, 7.09 mil (**verified at tesa**) | not seen | Medium-high (the spec is verified; the Amazon listing comes from the search index only) | `materials.md` §3.4: PE tape on PE film. Stick a 50 mm patch with rounded corners on the **inside** face, then cut the hole through both layers. It also makes the pad-edge ring. |
| Tape, hole patches: backup | A&A Green Store greenhouse repair tape, 4 in × 108 ft | https://www.amazon.com/dp/B07HJYZZ8X | single-coated, 6 mil (search snippet) | not seen | Medium | Same kind of tape. Its adhesive is not documented. |
| **Manometer: best** | DIY water U-tube: Eastman 98617 vinyl tubing, 1/4 in ID × 3/8 in OD, 10 ft, taped to a metre stick | https://www.amazon.com/dp/B07PY4KM8C | PVC; 1 mm of water = 9.81 Pa, so 1 kPa reads as 102 mm | ~$4 | High (physics; listing from shopper) | Reads to about 10 Pa, which is better than any digital meter here. 4.6 stars from 4,751 ratings. |
| Manometer: backup | HT-1890 digital differential manometer (Boxwizard; or the Walfront listing B07N2W26P6, $49) | https://www.amazon.com/dp/B0D45C3HT4 | ±13.79 kPa, ±0.3 % FS = **±41 Pa** [calc] | ~$39 | Medium | ±41 Pa is 4–8 % of the reading: good enough for A/B tests, worse than the U-tube. Use the hoses it comes with. Walfront's listing has 3.8 stars from 13 ratings. |
| **Hole cutter: best** | OLFA CMP-1 compass cutter | https://www.amazon.com/dp/B000BK7NWC | cuts 10–150 mm circles (shopper confirmed this at 4 other retailers), 6 spare blades | ~$12 | High | One tool for the 24 mm holes and the 140 mm pad. Set the radius with a ruler: 12.0 mm, not the dial. Cut through the patch and the film together. |
| Hole cutter: backup | Mayhew Pro 50565 hollow punch, 24 mm | https://zoro.com/mayhew-pro-hollow-punch-round-steel-24mm-x-1-14-in-50565/i/G4595394 | exactly 24 mm | ~$22 (Zoro, per the shopper; **403 to me**) | Medium | The only true 24 mm punch found, and it is not on Amazon. Punch onto end-grain wood, never onto the cutting mat. |

Optional: a cutting mat of at least 24 × 36 in (Fiskars B000YZASYO, ~$33). An 18 × 24 in mat is
narrower than the sheet.

**Basket:** about $22 for the Uline carton (+ freight), $12 for the cutter and $4 for the tubing,
plus the unpriced WOD, tesa and Tuck rolls (likely $15–40 each, **unverified**). That is roughly
$100–150.

---

## Rejected or flagged

| Listing / claim | Verdict | Why |
|---|---|---|
| `buy_sheet` top pick: unbranded 3 mil sheeting, B0HHMHDQB7 | **Demoted** | It has 8 ratings and no brand, and it states neither the resin grade nor the recycled content. `materials.md` §3.1 asks for a stated grade. Uline is the like-for-like. |
| Frost King 2 mil drop cloth, B0017TZGU2 | Test stock only | It is folded, so it has creases (leak paths). 2 mil halves the MD tear of already weak film. |
| Husky / any contractor bag with no resin stated | Reject | No stated LLDPE and unknown recycled content (`materials.md` §3.1). |
| 1, 1.5 and 6 mil LDPE; 6 mil greenhouse film | Reject | Too thin to survive grit, or heavy and stiff. |
| Thin HDPE painter's plastic, 0.31 mil (3M, Husky, TRM) | Reject | 8 µm thick, with an Elmendorf tear of 7/40 g: it splits from a nick (`materials.md` §4). |
| Dura-Lar BoPET, 1 mil and 3 mil | Reject | Creases into leak paths, film-on-film μ 0.4, and tears straight across from a nick (`materials.md` §4). |
| TPU (NBEADS B0BFPC6RY6, SOFPLATE B0HD5TBRVP) | Reject | Stretches 4–7 % and is tacky. The NBEADS listing's own table says "Vinyl", which contradicts its title. |
| PEVA shower liners (Amazon Basics, Utopia, LiBa) | Reject | Thickness is unstated, EVA is tacky, and they are heavy (the PVC/curtain class in `materials.md` §4). |
| emma kites 40D PU ripstop, B00ZR81X56 ("best fabric") | **Reject: contradicts `materials.md`** | Taping puts the PU face down (μ 0.3–0.5), the weave gives an uneven air film, and cut holes fray. `materials.md` demoted Silpoly PU for the same reasons. |
| Silnylon (B09VXFCV91, B09VWZQT22) | Reject | Tape won't stick to silicone, and the listing says so itself. |
| Tyvek 1443R; Tyvek ground sheet as a "floor-side wear layer" | Reject | 1443R is porous. `materials.md` §3.7 puts nothing on the sheet's floor face. |
| HDPE 1/32 in sheet (B09LK3VQP7), UHMW 1/16 in sheet (B09LJ2F6WR) | Reject as pad | HDPE has μ 0.28 and no advantage over PLA + UHMW tape. The UHMW sheet gives a 23 g stiff disc. |
| Coroplast 4 mm (B07D5FBJKX) | Templates only | It is PP, its flutes catch, and it is rigid. |
| 3M 5421 UHMW, 3 in (B000SPO4DG) | Flag: price | The spec is genuine (6.7 mil, rubber adhesive), but 3M sells it industrial-only, and 1 in × 18 yd is $124 at Zoro (`mat_pad_tape.md`). A 3 in roll is likely $300+ [inferred]. |
| Generic UHMW 10 mil, B0GZNFQM7L | Flag | /clp/ URL only and an unknown seller. Keep it as a third choice if WOD is out of stock. |
| PTFE-coated fibreglass tape (B078KG159Z, B0GQK7FZZX) | Reject | Woven texture, or construction not stated. |
| 3M VHB 4991 | Reject | General-purpose VHB, not the LSE adhesive, and 2.3 mm thick. |
| Klein ET180 manometer | Reject | ±1.5 % of full scale ≈ ±224 Pa. |
| Inch hollow-punch sets (Prima Causa, Sutekus, ABN) | Reject | No 24 mm head (22.2 or 25.4 mm). |
| Dwyer 1222 U-tube | Not needed | It fits the range but costs $70–100 and needs red gauge fluid. The DIY tube does the same job. |
| Strawbees kit; "hovercraft skirt material" | Reject | Nothing on Amazon fits. |

### Errors in the shopper summaries

1. **pad_tape:** "WOD SPT7A ~7 mil" is inferred from the model number. No listing states it.
2. **pad_tape:** calls the blue Tuck Tape "Cantech 219". The data sheet's grade is **21908**.
   The Amazon title's "epoxy resin" is wrong: the adhesive is solvent acrylic.
3. **sheet:** the "best fabric" (PU ripstop) and the "Tyvek ground sheet as wear layer" both
   contradict `materials.md`, the final ranking.
4. **sheet:** the like-for-like pick ignores `materials.md`'s named grade (Uline LLDPE). The
   current skirt is a contractor **bag**, and a bag panel is seamless and big enough.
5. No ASIN was found to be invented. None could be re-opened in this pass, because Amazon
   returns 503.
