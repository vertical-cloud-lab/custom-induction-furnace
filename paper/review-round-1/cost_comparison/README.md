# Cost comparison: provenance for SI Tables S5 and S6

R. Guymon asked on 2026-12-12 (PR 21) to restore the bill of materials with
per-part costs and to compare the build's total cost with commercial
induction furnaces at low, medium, and high price points. This also
answers Reviewer 1 (R1.4; annotations A1 and A18). This folder records where
every number in SI Sec. SVI came from.

- `cost_summary.py` reproduces the subtotals, totals, USD conversions, and
  ratios. Run it with `python3 cost_summary.py`; it has no dependencies.

All web sources were accessed on 2026-12-12. Prices are nominal; none is
adjusted for inflation.

## Table S5: bill of materials

The rows and prices are those of `paper/SI.tex` at commit `67c995d^`, the
last priced version, which includes R. Guymon's price corrections. They
were removed in `67c995d` (2026-08-13) because of the RSI price policy. New
in this revision are the group subtotals and totals, and RETRO-9's total is
now exact ($59.54, which is 6 × $6.09 + $23; it was "about $60").

| Quantity | Value | Source |
|---|---|---|
| Generator package (GEN-1 to GEN-5) | $16,487.00 | East Coast Induction quotation 210203AP, 3 Feb 2021 (`docs/quotes/EastCoastInduction-CEIA.docx` on `main`): $8,240 + $3,337 + $1,575 + $1,670 + $1,665, freight collect |
| RETRO subtotal, without the optional MFC | $20,702.39 | sum of RETRO rows |
| CONS subtotal | $546.00 | sum of CONS rows |
| Complete build | $37,735.39 ($38,285.39–$38,735.39 with the MFC) | GEN + RETRO + CONS |
| Retrofit only | $21,248.39 ($21,798.39–$22,248.39 with the MFC) | RETRO + CONS |
| Generator package + turbopumping station | 79.7 % of the complete build | |
| New pyrometer instead of used | +$5,115 | LumaSense quotation 00161403, 28 Apr 2023, "ISR 6 Advanced, 800…2500°C, through-lens-sighting, RS485 … USD 5,500.00" (`docs/quotes/University of Utah - ISR 6 Advanced_V1.pdf` on `main`) |

The totals exclude shipping, tax, the tantalum and boron nitride parts of
the ceramic configuration (vendor records were not kept), and items that the
table does not list, such as the control computer and the LabVIEW license.

## Table S6: commercial systems

Tiers: low is below $50k, medium is $50k to $250k, and high is above
$250k.

Layout (revised 2026-12-16 at R. Guymon's request, PR 21): the table shows
each price in US dollars only, with no ratio column and no sterling amounts.
Each commercial entry starts with the maker in bold (for a contract award,
the recipient), followed by the model or description in normal text. The
price source has its own column, with the full citation in the SI source
list (a–h). Each price tier has a header row, and a thin gray rule
separates the systems. The cost ratios quoted in the SI text (Sec. SVI.B)
and in main-text Sec. II are price divided by the complete build
($37,735.39); `cost_summary.py` prints them.

### Low and medium: vendor and marketplace list prices

**(a) Zhengzhou CY Scientific Instrument, CY-SP-25VIM** (marketplace listing)
<https://cykylabequipment.en.made-in-china.com/product/UvsQOIilfWRN/China-25kw-Small-Horizontal-Vacuum-Induction-Melting-Furnace-Upto-2000c.html>

- Price: "US$7,000.00-8,900.00 1 Piece(MOQ)"
- Package: "Complete System Package: Includes heater, quartz tube, graphite crucible, chiller, vacuum pump, and mobile cart."
- Vacuum: "One 120L/m Rotary Vane Vacuum Pump is included", "upto 10e-2 torr vacuum", "may choose turbo pump at extra cost to reach 10e-5 torr vacuum".
- Temperature: "Continuous Working Temp. Range: 1000ºC~1700ºC". The title says "Upto 2000c"; the table uses the specification.
- Power: "Max. Oscillating Power: 15KW", "Max. Input Power: 7 KW". The title says 25 kW.
- Crucible: "1"(OD) x 0.59"(ID) x 3.75"(Deep)", "~8ml". Tube: "80mm(OD) x 76mm(ID) x 355mm(L)".
- Control: "B type Thermocouple with Alumina Sheath", "Precision digital temperature controller with Automatic PID tunning".

**(b) Across International VIM2000** (vendor list prices)
The live page, <https://www.acrossinternational.com/vacuum-induction-melting-furnaces-vim-1-100kg.html>,
returned HTTP 403 to automated requests. The prices below were read from
the Wayback Machine copy of 1 June 2026:
<https://web.archive.org/web/20260601204422/https://www.acrossinternational.com/vacuum-induction-melting-furnaces-vim-1-100kg.html>.

- Base: "SKU VIM2000 … Price $25,990.00", with the "1-Kg melting capacity" selected.
- Capacity options: "3-Kg melting capacity + $6,000.00", "10-Kg melting capacity + $24,000.00". The 5, 7, 25, 50, and 100 kg sizes are "Call for Price".
- Induction heaters: "IH25AB-2T (1kg) + $6,690.00", "IHL35 (3Kg) + $13,990.00", "IHL70 (10kg) + $20,990.00".
- Vacuum pumps: "SV21C (1kg) 220v + $3,490.00", "CRVPro30 (3kg) + $6,385.00", "CrvPro65 (5kg & 10kg) + $15,016.00".
- Chillers: "WAC-1 (1kg) + $4,690.00", "WAC-6 (3kg) + $9,590.00", "WAC 10P (10kg) + $17,000.00".
- Tubing: "Tubing & accessories package + $1,500.00".
- Scope: "Induction Heater NOT INCLUDED, to be used in conjunction with an induction heater and chiller."
- Specifications: "Maximum temperature > 2000C"; "Chamber diameter 300mm"; "Maximum vacuum < 0.75 micron / 0.001 Pascal". These two vacuum figures disagree, and the table quotes 0.75 mTorr. The optional accessories include "Rough vacuum pump, turbo pump". No temperature measurement is listed.

The configured totals use the cheapest options marked for each size:

| Size | Calculation | Total |
|---|---|---|
| 1 kg | 25,990 + 6,690 + 3,490 + 4,690 + 1,500 | $42,360 |
| 3 kg | 25,990 + 6,000 + 13,990 + 6,385 + 9,590 + 1,500 | $63,455 |
| 10 kg | 25,990 + 24,000 + 20,990 + 15,016 + 17,000 + 1,500 | $104,496 |

### High: public contract awards

The US federal awards below come from the USAspending API, at
`https://api.usaspending.gov/api/v2/awards/<generated id>/`. The
human-readable pages are at `https://www.usaspending.gov/award/<generated id>`.

| Ref. | Award (generated id) | Recipient | Description (verbatim) | Obligation | Signed | Office |
|---|---|---|---|---|---|---|
| (e) | `CONT_AWD_DEFE0030505_8900_-NONE-_-NONE-` | Marcon International USA, Inc | "VACUUM INDUCTION MELTING (VIM) AND CASTING FURNACE" | $536,825.00 | 2017-07-06 | DOE, National Energy Technology Laboratory (8 offers) |
| (g) | `CONT_AWD_89243321PFE000397_8900_-NONE-_-NONE-` | Consarc Corporation | "PURCHASE OF A VIM AND CASTING FURNACE" | $936,400.00 | 2021-02-02 | DOE, National Energy Technology Laboratory (5 offers) |
| (h) | `CONT_AWD_80GRC020P0015_8000_-NONE-_-NONE-` | Ajax Tocco Magnethermic Corp | "A VERSATILE VACUUM INDUCTION MELTING (VIM) SYSTEM FOR ALLOY PROCESSING AND DEVELOPMENT PURPOSES." | $977,629.00 | 2020-07-13 | NASA Glenn Research Center (8 offers) |
| (h) | `CONT_AWD_80NSSC21P1937_8000_-NONE-_-NONE-` | Ajax Tocco Magnethermic Corp | "INSTALLATION OF THE VACUUM INDUCTIONS MELTING EQUIPMENT" | $167,200.00 | 2021-07-19 | NASA Shared Services Center |

Specifications of (g) come from "Attachment B – Minimum Specifications"
of the NETL solicitation
(<https://sam.gov/opp/66d6048816934540967455fe6538c719/view>):

- a "turn-key" system;
- "melting steel and nickel alloy ingots up to 500 pounds";
- "temperatures up to 1650C";
- "induction power supply rated at a minimum of 200kW";
- "Ultimate vacuum of 10-3 torr (1 micron) … mechanical pump, roots-style blower, and diffusion pump";
- "melt bath temperature measurement equipment";
- a thermocouple probe and "A two-color optical pyrometer … shall be offered as an option".

Specifications of (h) come from solicitation 80GRC020Q0004
(<https://sam.gov/opp/d43d2c776bf54138aba612f1cb77edaa/view>):

- a "melt charge of between 20 kg. and 50 kg." with a "100 kW, 1 kHz power supply";
- "approximately 5 kg." with a "50 kW, 10 kHz power supply";
- "vacuum level is 5 x 10-4 torr in an empty chamber";
- "A dry vacuum screw pump assembly";
- argon or nitrogen backfill;
- immersion thermocouple probes;
- "Ability to program PLC with power level as a function of time or temperature".

The UK awards come from the Contracts Finder API, at
`https://www.contractsfinder.service.gov.uk/api/rest/2/get_published_notice/json/<notice id>`.
The human-readable pages are at `https://www.contractsfinder.service.gov.uk/Notice/<notice id>`.
These refused plain automated requests, but the API did not.

| Ref. | Notice id | Buyer | Title (verbatim) | Award | Date | GBP rate | USD |
|---|---|---|---|---|---|---|---|
| (c) | `d4dc9059-fcd0-4d1d-b879-ab9ad09c6c10` | University of Warwick | "Vacuum Inducton Melting Furnace (VIM) Capable of Casting up to 10kg of Steel CJ-07-15-WMG-VIM-SS - AWARD" | Consarc Engineering Ltd, £245,000 | 2015-11-09 | 1.5124 | $370,538 |
| (d) | `cb29f771-5cf0-4c2a-9d8e-ac09a9809571` | University of Sheffield | "1824/JN - Multi Alloy Induction Melter (MAIM)" | Consarc Engineering Limited, £292,870 | 2018-01-16 | 1.3774 | $403,399 |
| (d) | `6eb4d128-f1e9-43d3-bd6d-8db7f39f7702` | University of Sheffield | same tender, "valueLow": 178000 (estimate) | (tender, published 2017-11-14T11:40:16Z) | 2017-11-14 | 1.3128 | $233,678 |
| (f) | `7a5678f6-322d-46a8-a997-664207bdf059` | University of Sheffield | "1593/JO Vacuum Induction Melting System" | Consarc Engineering Ltd, £500,000 | 2017-03-20 | 1.2365 | $618,250 |

The exchange rates are the Federal Reserve H.10 noon buying rates in New
York (USD per GBP) on the award dates:
<https://www.federalreserve.gov/releases/h10/hist/dat00_uk.htm>
("9-NOV-15 1.5124", "20-MAR-17 1.2365", "16-JAN-18 1.3774"). The SI text
quotes the Sheffield tender estimate in US dollars, converted at the rate
on the tender's publication date ("14-NOV-17 1.3128"; rates and the
tender date re-checked on 2026-12-16).

## Considered but not used

These leads turned up during the search. Their figures were taken from the
search records and were **not re-checked**, because none of them is used.

- **Medium-tier purchase records.** None verifiable was found. An Indian
  government purchase order for a vacuum induction melting furnace (INR
  54,00,000 basic) appeared only as a search snippet; the PDF returns 404,
  and its year is unknown. The medium tier therefore rests on the Across
  International list prices.
- **Air-melt induction furnaces.** Not vacuum, so not comparable. Examples:
  an Inductotherm "VIP Power-Trak Induction Furnace" (UK, £74,000, 2022) and
  an Inductotherm 100 kg foundry furnace (UK, £148,000, 2018).
- **Heating method not stated, or resistance-heated.** Excluded: a Centorr
  "ultra high temperature inert gas and vacuum furnace" (NASA, $93,850,
  2013); Materials Research Furnaces awards (2020, 2022); a Linn High Therm
  Bridgman furnace (UK, 2018); and a marketplace "induction" listing whose
  specifications describe a graphite resistance element.
- **Bare induction heaters with no chamber.** Excluded because they are
  not furnaces. Examples: an MTI 6 kW desktop heater listed at $9,998, and
  federal purchases of a 10 kW Ambrell EASYHEAT system ($47,900, 2022) and
  a 50 kW induction power supply ($65,200, 2020).
- **Lower-priced marketplace furnaces with inconsistent specifications.**
  Not used. Examples: Henan Dming DM-VIF ($19,999–$59,999) and other CY
  listings ($5,600–$21,000).
- **MTI vacuum induction systems** (SP-15VIM, SP7TC, IH-1600). These show
  "RFQ" on the page, with no public price.
