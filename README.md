# Vendors — Network Supplier Vendor Market Intelligence

A Power BI report you can ask in English or Arabic, for network vendors: Cisco, Huawei, Juniper Networks, HPE Aruba, Fortinet, Palo Alto Networks, Dell Technologies, Extreme Networks.

Modelled on [Moataz-Elmesmary/egypt-market-intelligence](https://github.com/Moataz-Elmesmary/egypt-market-intelligence) — PBIP + TMDL, 5 pages, Ask AI with fixed DAX queries. Every number in an answer comes from a DAX query you can open and rerun.

> Figures are estimates from public sources, not audited financials for market-share purposes. FY labels follow each company's own FY — do not compare FYs across vendors as if they were calendar years.

## The headline numbers — real public data, researched 2026-12-02

Total revenue, FY2021 → FY2025 (USD bn, unless stated):

| Vendor | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Cisco | 49.82 | 51.56 | 57.00 | 53.80 | 56.65 |
| Huawei | CNY 636.81 | CNY 642.34 | CNY 704.17 | CNY 862.07 | CNY 880.94 (USD 126.02 disclosed) |
| Juniper Networks | 4.74 | 5.30 | 5.56 | 5.07 | — no standalone FY2025, acquired by HPE 2 Jul 2025 (~$14bn) |
| HPE | 27.78 | 28.50 | 29.14 | 30.13 | 34.30 |
| Fortinet | 3.34 | 4.42 | 5.30 | 5.96 | 6.80 |
| Palo Alto Networks | 4.26 | 5.50 | 6.89 | 8.03 | 9.22 |
| Dell Technologies | 86.67 | 101.20 | 102.30 | 88.43 | 95.57 |
| Extreme Networks | 1.01 | 1.11 | 1.31 | 1.12 | 1.14 |

Market leadership, IDC full-year 2024 unless stated:
- Ethernet switch, market $41.8bn: Cisco #1 35.9%, Huawei 10.5%, HPE 5.8%
- Enterprise WLAN, market $9.4bn: Cisco #1 39.5%, HPE Aruba 15.2%, Huawei 9.0%, Juniper 5.1%
- Enterprise router, market $13.3bn: Huawei 29.22%; Cisco share % not stated in the public release
- Security appliance, Q4 2024 only, market $5.06bn: Fortinet 18.95% (tied 1st), Palo Alto 18.71% (tied 1st), Cisco 11.44%

2025, IDC: Ethernet switch market $55.1bn, but only Q4 2025 shares are public — Cisco 27.6%, Huawei 10.6%, HPE 6.7% (incl. Juniper). Do NOT present Q4 shares as full-year. WLAN full-year 2025, market $10.5bn: Cisco 37.2%, HPE incl. Juniper 19.7%, Huawei 9.6%.

## What's in this repo

```
build_vendors_data.py     real public data -> Excel + JSON, with sources
data/
  Vendors_Market_Intelligence_2026.xlsx   8 sheets: Vendor, VendorRevenue, SegmentRevenue, MarketShare, Products, Egypt_Relevance, Sources
  vendors_data.json                       same data as JSON, for MCP / AI gateway
docs/
  BUILD_GUIDE.md          how to build the PBIP report from this data
  metrics.json            headline metrics, recomputed from the data
pbip/                     Power BI project — open Vendors.pbip in Power BI Desktop; see pbip/README.md
tools/rebuild.py          rebuild data in one step
```

## Run it yourself

1. Clone this repo (private — you need access):
```
git clone https://github.com/Muhammed-Maklad/Vendors.git
```
2. Rebuild the data:
```
python3 build_vendors_data.py
```
3. Open Power BI Desktop > Get Data > Excel > `data/Vendors_Market_Intelligence_2026.xlsx` > load all sheets. Build the star schema in `docs/BUILD_GUIDE.md` — Vendor, VendorRevenue, SegmentRevenue, MarketShare, Products, Calendar.

## What you cannot confirm from public sources

- Full-year 2025 Ethernet switch and router vendor shares — IDC public releases give Q4 2025 only
- Full-year firewall / network-security shares for 2024 or 2025 — IDC gives Q4 2024 only; Gartner gives quadrant positions, not %
- Juniper FY2025 standalone revenue — does not exist, the company was acquired mid-year
- Dell standalone networking revenue; Egypt-specific revenue or share for any vendor

See `data/Vendors_Market_Intelligence_2026.xlsx`, Sources sheet, and `docs/BUILD_GUIDE.md` for every source URL.

## Sources

Huawei 2025 Annual Report, IDC Ethernet Switch / WLAN / Security Appliance Trackers, StockAnalysis / Macrotrends (SEC 10-K-derived). Full list with URLs is in the Sources sheet.
