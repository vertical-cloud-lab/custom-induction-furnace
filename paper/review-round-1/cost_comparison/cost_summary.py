"""Reproduce the cost figures in SI Sec. SVI (Tables S5 and S6).

Run:  python3 cost_summary.py

Prints the bill-of-materials subtotals and totals (Table S5), and the
USD price and the ratio to the complete build for every commercial entry
of the comparison (Table S6). Table S6 shows the USD prices only; the
ratios are the ones quoted in the text of SI Sec. SVI.B and main-text
Sec. II. All inputs are typed in below with their sources; see README.md
in this folder for the exact source text.
"""

# --- Table S5: bill of materials (USD) -------------------------------------
# Rows and prices from paper/SI.tex at commit 67c995d^ (the last priced
# version, with R. Guymon's price corrections). GEN rows match East Coast
# Induction quotation 210203AP (3 Feb 2021, total $16,487.00).
GEN = {
    "GEN-1 CEIA Power Cube PW3-90/50": 8240.00,
    "GEN-2 Power Controller C-V3 Plus": 1670.00,
    "GEN-3 Recirculating chiller": 1575.00,
    "GEN-4 Heating head + cable and lines": 3337.00,
    "GEN-5 Line auto-transformer": 1665.00,
}
RETRO = {
    "RETRO-1 NI USB-6000 DAQ": 281.00,
    "RETRO-2 IMPAC ISR 6 pyrometer (used)": 385.00,
    "RETRO-3 24 V linear power supply": 51.00,
    "RETRO-4 NI-9265 + NI-9203 + cDAQ-9174": 3755.00,
    "RETRO-5 Edwards nEXT T-Station 85H": 13573.65,
    "RETRO-5A Wide-range gauge D14701000": 1543.29,
    "RETRO-6 Edwards TAV5 vent valve": 652.80,
    "RETRO-7 Inert-gas regulator": 38.00,
    "RETRO-8 KF40 overpressure centering ring": 19.00,
    "RETRO-8A KF40 centering rings (8 x 6.03)": 8 * 6.03,
    "RETRO-8B KF25 centering rings (3 x 3.75)": 3 * 3.75,
    "RETRO-9 KF40 clamps (6 x 6.09 + 23)": 6 * 6.09 + 23.00,
    "RETRO-9A KF25 clamps (3 x 5.28)": 3 * 5.28,
    "RETRO-9B KF40 elbows (39.98 + 89.80)": 39.98 + 89.80,
    "RETRO-10 Quartz discs 55 mm (3 x 18, est.)": 3 * 18.00,
    "RETRO-11 Quartz disc 2 in": 19.00,
    "RETRO-12 Inert-gas plumbing (about)": 66.00,
}
MFC_RANGE = (550.00, 1000.00)  # RETRO-6A, optional, quote range
CONS = {
    "CONS-1 Quartz tube": 67.00,
    "CONS-2 Graphite stock": 99.00,
    "CONS-3 Graphite cement": 108.00,
    "CONS-4 Alumina crucible stock": 91.00,
    "CONS-5 Zirconia crucible stock": 124.00,
    "CONS-6 Torr-Seal / O-rings": 57.00,
}
TURBO_STATION = RETRO["RETRO-5 Edwards nEXT T-Station 85H"]
NEW_PYROMETER = 5500.00  # LumaSense quote 00161403 (28 Apr 2023)

# --- Table S6: commercial systems --------------------------------------------
# Federal Reserve H.10 noon buying rates (USD per GBP) on the award dates,
# and on the publication date of the Sheffield MAIM tender (2017-11-14).
FX = {"2015-11-09": 1.5124, "2017-03-20": 1.2365, "2018-01-16": 1.3774,
      "2017-11-14": 1.3128}
# Sheffield MAIM tender estimate ("valueLow", GBP), quoted in SI Sec. SVI.B.
MAIM_TENDER_ESTIMATE_GBP = 178000.00

# Across International VIM2000 option prices (archived page, 1 Jun 2026).
AI = {
    "chamber_1kg": 25990.00,
    "chamber_3kg_add": 6000.00,
    "chamber_10kg_add": 24000.00,
    "IH25AB-2T (1kg)": 6690.00,
    "IHL35 (3Kg)": 13990.00,
    "IHL70 (10kg)": 20990.00,
    "SV21C (1kg) 220v": 3490.00,
    "CRVPro30 (3kg)": 6385.00,
    "CrvPro65 (5kg & 10kg)": 15016.00,
    "WAC-1 (1kg)": 4690.00,
    "WAC-6 (3kg)": 9590.00,
    "WAC 10P (10kg)": 17000.00,
    "tubing": 1500.00,
}

COMMERCIAL = [
    # (tier, label, low USD, high USD)
    ("Low", "CY-SP-25VIM (marketplace range)", 7000.00, 8900.00),
    ("Low", "Across International VIM2000, 1 kg configured",
     AI["chamber_1kg"] + AI["IH25AB-2T (1kg)"] + AI["SV21C (1kg) 220v"]
     + AI["WAC-1 (1kg)"] + AI["tubing"], None),
    ("Medium", "Across International VIM2000, 3 kg configured",
     AI["chamber_1kg"] + AI["chamber_3kg_add"] + AI["IHL35 (3Kg)"]
     + AI["CRVPro30 (3kg)"] + AI["WAC-6 (3kg)"] + AI["tubing"], None),
    ("Medium", "Across International VIM2000, 10 kg configured",
     AI["chamber_1kg"] + AI["chamber_10kg_add"] + AI["IHL70 (10kg)"]
     + AI["CrvPro65 (5kg & 10kg)"] + AI["WAC 10P (10kg)"] + AI["tubing"],
     None),
    ("High", "Consarc, 10 kg steel VIM (UK university, 2015)",
     245000.00 * FX["2015-11-09"], None),
    ("High", "Consarc, multi-alloy VIM (UK university, 2018)",
     292870.00 * FX["2018-01-16"], None),
    ("High", "Marcon, VIM and casting furnace (DOE NETL, 2017)",
     536825.00, None),
    ("High", "Consarc, VIM system (UK university, 2017)",
     500000.00 * FX["2017-03-20"], None),
    ("High", "Consarc, 500 lb VIM and casting furnace (DOE NETL, 2021)",
     936400.00, None),
    ("High", "Ajax Tocco, two-furnace VIM (NASA GRC, 2020)",
     977629.00, None),
    ("High", "Ajax Tocco, same, with installation award (2021)",
     977629.00 + 167200.00, None),
]


def main() -> None:
    gen, retro, cons = sum(GEN.values()), sum(RETRO.values()), sum(CONS.values())
    build = gen + retro + cons
    print("Table S5 (USD)")
    print(f"  GEN subtotal                 {gen:12,.2f}")
    print(f"  RETRO subtotal (no RETRO-6A) {retro:12,.2f}"
          f"   with RETRO-6A {retro + MFC_RANGE[0]:,.2f}-{retro + MFC_RANGE[1]:,.2f}")
    print(f"  CONS subtotal                {cons:12,.2f}")
    print(f"  Complete build               {build:12,.2f}"
          f"   with RETRO-6A {build + MFC_RANGE[0]:,.2f}-{build + MFC_RANGE[1]:,.2f}")
    print(f"  Retrofit only (RETRO+CONS)   {retro + cons:12,.2f}"
          f"   with RETRO-6A {retro + cons + MFC_RANGE[0]:,.2f}-{retro + cons + MFC_RANGE[1]:,.2f}")
    print(f"  GEN + turbo station share    {(gen + TURBO_STATION) / build:12.1%}")
    print(f"  Other RETRO + CONS           {retro + cons - TURBO_STATION:12,.2f}")
    print(f"  New instead of used pyrometer adds "
          f"{NEW_PYROMETER - RETRO['RETRO-2 IMPAC ISR 6 pyrometer (used)']:,.2f}")
    print()
    print("Table S6 (USD; ratio = price / complete build)")
    print(f"  {'This work':7s} {'Retrofit only':55s} {retro + cons:12,.0f}"
          f"   ratio {(retro + cons) / build:5.2f}")
    for tier, label, lo, hi in COMMERCIAL:
        if hi is None:
            print(f"  {tier:7s} {label:55s} {lo:12,.0f}   ratio {lo / build:5.2f}")
        else:
            print(f"  {tier:7s} {label:55s} {lo:,.0f}-{hi:,.0f}"
                  f"   ratio {lo / build:4.2f}-{hi / build:4.2f}")
    print()
    print("Sheffield MAIM tender estimate (SI Sec. SVI.B, source d): "
          f"GBP {MAIM_TENDER_ESTIMATE_GBP:,.0f} x {FX['2017-11-14']} = "
          f"USD {MAIM_TENDER_ESTIMATE_GBP * FX['2017-11-14']:,.0f}")


if __name__ == "__main__":
    main()
