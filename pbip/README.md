# Vendors — PBIP project

Open `Vendors.pbip` in Power BI Desktop. No setup needed: the data is
embedded in the semantic model as typed M `#table` literals generated from
`data/vendors_data.json`, so there is no file-path parameter and refresh
works anywhere.

## What is in the model

- **8 tables** (608 lines of TMDL in `Vendors.SemanticModel/model.tmdl`):
  DimVendor (8), VendorRevenue (39 rows, FY2021–2025 unpivoted),
  SegmentRevenue (84), MarketShare (24), Products (41),
  EgyptRelevance (12), Sources (6), Calendar (2021–2025, DAX).
- **7 relationships**, all many-to-one, single direction:
  VendorRevenue / SegmentRevenue / Products / EgyptRelevance → DimVendor,
  and VendorRevenue / SegmentRevenue / MarketShare → Calendar[Year].
- **9 measures**: Revenue Selected, Revenue 2025, Revenue YoY %,
  Segment Revenue, Switch Share (full-year), WLAN Share (full-year),
  Market Size (USD bn), Vendor Count, Product Count.
- **5 report pages** (empty shells, 1280×720, in `Vendors.Report/report.json`):
  1. Portal, 2. Market share, 3. Revenue & segments, 4. Forecast,
  5. Deep-dive. Add visuals in Desktop following `docs/BUILD_GUIDE.md` §4.

## Two modelling decisions to know about

1. **MarketShare is not related to DimVendor.** Its Vendor column also holds
   competitors outside the 8-vendor dimension (Arista, H3C,
   "HPE (incl. Juniper)", "Juniper", "HPE Aruba"), so a relationship would
   break referential integrity. Slice MarketShare by its own Vendor column.
   This corrects `docs/BUILD_GUIDE.md` §2, which listed that relationship.
2. **Vendor names are normalised to the DimVendor key.** The source sheets
   use "HPE" (revenue/segments) and "HPE Aruba" (products/Egypt) where the
   dimension uses "HPE (HPE Aruba)". The generator maps both to the
   dimension key; MarketShare keeps its published names unchanged.

## Caveats (same as the data)

- FY labels follow each company's own FY — do not compare them as calendar
  years. Huawei revenue is CNY (USD disclosed only for 2023–2025).
- Juniper has no standalone FY2025 (acquired by HPE 2 Jul 2025).
- Market-share rows with Period = "Q4 only" are Q4 only — never present
  them as full-year. No Egypt-specific revenue/share exists publicly.

## Regenerate

After rebuilding the data (`python3 build_vendors_data.py`), refresh the
model with:

```
python3 tools/build_pbip.py
```

The generator asserts that every related fact-table vendor exists in
DimVendor, so a new vendor name in the data fails loudly instead of
producing a broken model. Verified 2026-12-02: all JSON files parse,
all relationship endpoints and measure references resolve, M partitions
are brace/paren-balanced, and every table's row count matches the JSON.
