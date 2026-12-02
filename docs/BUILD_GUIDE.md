# Build Guide — Vendors Power BI

## 1. Data

Run `python3 build_vendors_data.py`. It writes:
- `data/Vendors_Market_Intelligence_2026.xlsx` — 8 sheets
- `data/vendors_data.json` — same data, for the AI gateway / MCP server

All figures are real public data researched 2026-12-02, with sources in the Sources sheet. Unknowns are blank / "unknown" — do not fill them with estimates.

Key breaks to keep in the model:
- Juniper was acquired by HPE on 2 Jul 2025 (~$14bn). No standalone Juniper FY2025. From then, IDC reports HPE and Juniper together. HPE FY2025 Networking ($6.85bn) includes ~3 months of Juniper.
- Cisco changed product categories in FY2023 — no 2021 Networking figure under the current definition.
- Huawei restated 2023 ICT Infrastructure (CNY 362.0bn in the 2023 report vs 352.8bn in the 2024 report). Pick one vintage and label it.
- Huawei is in CNY. USD disclosed only: 2025 $126.02bn, 2024 $118.16bn, 2023 $99.45bn. Do not convert 2021–22 CNY with a later FX rate.
- Market-share Q4 figures are Q4 only. Never present them as full-year.

## 2. Semantic model — star schema

Tables (from the Excel sheets):
- DimVendor — Vendor, HQ, Founded, Employees
- VendorRevenue — Vendor, FY2021–FY2025, Currency. Unpivot FY columns in Power Query to Year / Revenue.
- SegmentRevenue — Vendor, Segment, Year, Revenue. Unpivot the same way.
- MarketShare — Market, Year, Period (Full-year / Q4 only), Vendor, SharePct, Rank, MarketSize
- Products — Vendor, Product, Category
- Calendar — build in DAX: `Calendar = CALENDAR(DATE(2021,1,1), DATE(2025,12,31))`, or use the year dimension from VendorRevenue.

Relationships: VendorRevenue[Vendor] → DimVendor[Vendor], SegmentRevenue[Vendor] → DimVendor[Vendor], Products[Vendor] → DimVendor[Vendor], EgyptRelevance[Vendor] → DimVendor[Vendor]. Single direction. MarketShare is NOT related to DimVendor: its Vendor column also holds competitors outside the 8-vendor dimension (Arista, H3C, "HPE (incl. Juniper)", "Juniper", "HPE Aruba"), so a relationship would break referential integrity — slice MarketShare by its own Vendor column. Vendor names are normalised to the DimVendor key in the model ("HPE" and "HPE Aruba" → "HPE (HPE Aruba)"); see `pbip/README.md`.

## 3. DAX measures — copy-paste

```dax
Revenue Selected = SUM(VendorRevenue[Revenue])
Revenue 2025 = CALCULATE([Revenue Selected], VendorRevenue[Year] = 2025)
Revenue YoY % =
  VAR Prev = CALCULATE([Revenue Selected], VendorRevenue[Year] = MAX(VendorRevenue[Year]) - 1)
  RETURN DIVIDE([Revenue Selected] - Prev, Prev)

Switch Share Selected = MAX(MarketShare[SharePct])
WLAN Share Selected = MAX(MarketShare[SharePct])
```

Filter MarketShare by Market = "Ethernet switch" / "Enterprise WLAN" and Period = "Full-year" for the headline cards. Add a warning card when Period = "Q4 only" is selected: "Q4 only — not full-year".

Vendor scorecard (for the comparison page, using only public data):
- Switch share, WLAN share, Revenue growth YoY, Segment growth. Do not invent an SLA / delivery score — this dataset has no vendor SLA data.

## 4. Pages — 5 pages, like the Egypt repo

1. **Portal** — headline KPIs: Cisco revenue 2025, Huawei revenue 2025, switch market size 2024, WLAN leader. Competitor board: revenue by vendor, 2021–2025 line.
2. **Market share & map** — switch / WLAN / router / firewall share by year. Note the Q4-only caveat on the page.
3. **Revenue & segments** — total revenue by vendor and year, segment revenue (Cisco Networking vs Security, Fortinet Product vs Subscription, Palo Alto Product vs Subscription & support, HPE Networking, Dell ISG).
4. **Forecast** — Power BI built-in forecast on VendorRevenue by year, or a simple 2026 trend. Label it as a trend, not a backtested model — the Egypt repo's 6-model backtest needs quarterly data, which is not in this public dataset.
5. **Deep-dive** — one vendor at a time: profile, revenue history, segments, products, market share, Egypt relevance.

## 5. Ask AI — 7 tools, renamed from the Egypt repo

vendor_share, vendor_trend, vendor_revenue, forecast, get_kpis, where_sold, sources. Each tool is a fixed DAX query with checked arguments, run against the model Power BI Desktop has open. The model gets back a few rows, never a table. Every answer shows its route, DAX and trace id. Scope-gate: refuse questions the model does not hold — e.g. "What is Juniper's FY2025 revenue?" (does not exist), "What is Cisco's Egypt revenue?" (not disclosed), "What is the full-year 2025 firewall share?" (not published).

## 6. Push to GitHub

This folder is a ready-to-push copy of the private repo Muhammed-Maklad/Vendors (empty, no files yet).

```
cd vendors-repo
git init
git add .
git commit -m "Vendors market intelligence: real public data, FY2021-2025"
git branch -M main
git remote add origin https://github.com/Muhammed-Maklad/Vendors.git
git push -u origin main
```

You need to run the push from a machine signed in to GitHub as Muhammed-Maklad — I cannot push to your private repo from here without your GitHub access.

## 7. PBIP project (built 2026-12-02)

`pbip/` now holds the real project, not a skeleton — see `pbip/README.md`:

- `pbip/Vendors.pbip` — open in Power BI Desktop.
- `pbip/Vendors.SemanticModel/model.tmdl` — 8 tables, 7 relationships,
  9 measures. Data is embedded as M `#table` literals from
  `data/vendors_data.json`, so no file-path parameter is needed.
- `pbip/Vendors.Report/report.json` — 5 empty pages (Portal, Market share,
  Revenue & segments, Forecast, Deep-dive). Add visuals per §4.
- `tools/build_pbip.py` — regenerates the whole `pbip/` folder from the
  JSON. Re-run it after rebuilding the data.
