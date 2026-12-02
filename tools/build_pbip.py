"""Build the PBIP project (TMDL semantic model + 5-page report shell) from data/vendors_data.json.

Run:  python3 tools/build_pbip.py
Writes: pbip/Vendors.pbip
        pbip/Vendors.SemanticModel/definition.pbidataset
        pbip/Vendors.SemanticModel/model.tmdl
        pbip/Vendors.Report/definition.pbir
        pbip/Vendors.Report/report.json

Design decisions (see pbip/README.md for the full notes):
- Data is embedded in the model as typed M #table literals, generated from
  vendors_data.json, so the .pbip opens anywhere with no file-path parameter.
  Re-run this script after regenerating the data to refresh the model.
- Vendor names are normalised to the DimVendor key: 'HPE' and 'HPE Aruba'
  (used in the revenue/segment/product sheets) both become 'HPE (HPE Aruba)'.
- MarketShare is deliberately NOT related to DimVendor: its Vendor column
  also holds competitors outside the 8-vendor dimension (Arista, H3C,
  'HPE (incl. Juniper)', 'Juniper'), so a relationship would break
  referential integrity. Slice MarketShare by its own Vendor column.
- FY labels follow each company's own FY; Huawei revenue is CNY except
  where a USD figure was disclosed. Do not compare across vendors as
  calendar years. Q4-only market shares are labelled Q4 only, never
  presented as full-year.
"""

import json
import math
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "vendors_data.json").read_text())
PBIP = ROOT / "pbip"

DIM_VENDOR = "HPE (HPE Aruba)"
VENDOR_NORMALISE = {"HPE": DIM_VENDOR, "HPE Aruba": DIM_VENDOR}


def is_null(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def norm_vendor(v):
    return VENDOR_NORMALISE.get(v, v)


def m_text(v):
    """M string literal (double quotes doubled)."""
    return '"' + str(v).replace('"', '""') + '"'


def m_value(v, dtype):
    if is_null(v):
        return "null"
    if dtype in ("int64", "double"):
        return repr(float(v)) if dtype == "double" else str(int(v))
    return m_text(v)


def m_table(columns, rows):
    """columns: list of (name, m-type, tmdl-type). rows: list of dicts."""
    type_list = ", ".join(f"{name} = {mtype}" for name, mtype, _, _, _ in columns)
    lines = ["let", f"\tSource = #table(",
             f"\t\ttype table [{type_list}],", "\t\t{"]
    for r in rows:
        vals = ", ".join(m_value(r.get(name), ttype) for name, _, ttype, _, _ in columns)
        lines.append("\t\t\t{" + vals + "},")
    if rows:
        lines[-1] = lines[-1].rstrip(",")
    lines += ["\t\t}", "\t)", "in", "\tSource"]
    return "\n".join(lines)


# ---------------------------------------------------------------- data prep
dim_rows = [{
    "Vendor": r["Vendor"],
    "HQ": r["HQ_Country_City"],
    "Founded": r["Founded"],
    "Employees": r["Employees_Approx"],
    "FYEnd": r["FY_End"],
} for r in DATA["vendors"]]

dim_vendors = {r["Vendor"] for r in dim_rows}


def unpivot(rows, value_name="Revenue"):
    out = []
    for r in rows:
        for year in (2021, 2022, 2023, 2024, 2025):
            v = r.get(f"FY{year}")
            if is_null(v):
                continue
            row = {k: val for k, val in r.items() if not k.startswith("FY")}
            row["Vendor"] = norm_vendor(row["Vendor"])
            row["Year"] = year
            row[value_name] = v
            out.append(row)
    return out


rev_rows = unpivot(DATA["revenue"])
seg_rows = unpivot(DATA["segment_revenue"])

ms_rows = []
for r in DATA["market_share"]:
    ms_rows.append({
        "Market": r["Market"],
        "Year": int(r["Year"]),
        "Period": r["Period"],
        "MarketSize": r["MarketSize_USD_bn"],
        "Vendor": r["Vendor"],  # NOT normalised: competitors stay as published
        "SharePct": r["SharePct"],
        "Rank": r["Rank"],
        "SourceNote": r["Source_Note"],
    })

prod_rows = [{
    "Vendor": norm_vendor(r["Vendor"]),
    "Product": r["Product"],
    "Category": r["Category"],
} for r in DATA["products"]]

egypt_rows = [{
    "Vendor": norm_vendor(r["Vendor"]),
    "Item": r["Item"],
    "DateNote": r["Date_Note"],
    "SourceURL": r["Source_URL"],
} for r in DATA["egypt_relevance"]]

src_rows = [{
    "SourceID": r["SourceID"],
    "Source": r["Source"],
    "URL": r["URL"],
    "Note": r["Note"],
} for r in DATA["sources"]]

# Referential-integrity check: every related fact vendor must be in DimVendor.
for label, rows in [("VendorRevenue", rev_rows), ("SegmentRevenue", seg_rows),
                    ("Products", prod_rows), ("EgyptRelevance", egypt_rows)]:
    bad = sorted({r["Vendor"] for r in rows} - dim_vendors)
    assert not bad, f"{label} vendors missing from DimVendor: {bad}"

# ---------------------------------------------------------------- TMDL model
# (name, m-type, tmdl-type, summarizeBy, formatString or None)
TABLES = [
    ("DimVendor", [
        ("Vendor", "text", "string", "none", None),
        ("HQ", "text", "string", "none", None),
        ("Founded", "number", "int64", "none", None),
        ("Employees", "text", "string", "none", None),
        ("FYEnd", "text", "string", "none", None),
    ], dim_rows),
    ("VendorRevenue", [
        ("Vendor", "text", "string", "none", None),
        ("Year", "number", "int64", "none", None),
        ("Revenue", "number", "double", "sum", "#,##0.00"),
        ("Currency", "text", "string", "none", None),
        ("Notes", "text", "string", "none", None),
    ], rev_rows),
    ("SegmentRevenue", [
        ("Vendor", "text", "string", "none", None),
        ("Segment", "text", "string", "none", None),
        ("Year", "number", "int64", "none", None),
        ("Revenue", "number", "double", "sum", "#,##0.00"),
        ("Currency", "text", "string", "none", None),
        ("Notes", "text", "string", "none", None),
    ], seg_rows),
    ("MarketShare", [
        ("Market", "text", "string", "none", None),
        ("Year", "number", "int64", "none", None),
        ("Period", "text", "string", "none", None),
        ("MarketSize", "number", "double", "none", "#,##0.0"),
        ("Vendor", "text", "string", "none", None),
        ("SharePct", "number", "double", "none", "#,##0.0"),
        ("Rank", "number", "double", "none", None),
        ("SourceNote", "text", "string", "none", None),
    ], ms_rows),
    ("Products", [
        ("Vendor", "text", "string", "none", None),
        ("Product", "text", "string", "none", None),
        ("Category", "text", "string", "none", None),
    ], prod_rows),
    ("EgyptRelevance", [
        ("Vendor", "text", "string", "none", None),
        ("Item", "text", "string", "none", None),
        ("DateNote", "text", "string", "none", None),
        ("SourceURL", "text", "string", "none", None),
    ], egypt_rows),
    ("Sources", [
        ("SourceID", "text", "string", "none", None),
        ("Source", "text", "string", "none", None),
        ("URL", "text", "string", "none", None),
        ("Note", "text", "string", "none", None),
    ], src_rows),
]

MEASURES = {
    "DimVendor": [
        ("Vendor Count", "DISTINCTCOUNT(DimVendor[Vendor])", "0"),
        ("Product Count", "COUNTROWS(Products)", "0"),
    ],
    "VendorRevenue": [
        ("Revenue Selected", "SUM(VendorRevenue[Revenue])", "#,##0.00"),
        ("Revenue 2025", "CALCULATE([Revenue Selected], VendorRevenue[Year] = 2025)", "#,##0.00"),
        ("Revenue YoY %",
         "VAR Prev = CALCULATE([Revenue Selected], VendorRevenue[Year] = MAX(VendorRevenue[Year]) - 1) RETURN DIVIDE([Revenue Selected] - Prev, Prev)",
         "0.0%"),
    ],
    "SegmentRevenue": [
        ("Segment Revenue", "SUM(SegmentRevenue[Revenue])", "#,##0.00"),
    ],
    "MarketShare": [
        ("Switch Share (full-year)",
         "CALCULATE(MAX(MarketShare[SharePct]), MarketShare[Market] = \"Ethernet switch\", MarketShare[Period] = \"Full-year\") / 100",
         "0.0%"),
        ("WLAN Share (full-year)",
         "CALCULATE(MAX(MarketShare[SharePct]), MarketShare[Market] = \"Enterprise WLAN\", MarketShare[Period] = \"Full-year\") / 100",
         "0.0%"),
        ("Market Size (USD bn)", "MAX(MarketShare[MarketSize])", "#,##0.0"),
    ],
}


def tmdl_table(name, columns, rows):
    t = [f"\ttable {name}"]
    for col, _mtype, dtype, summarize, fmt in columns:
        t.append(f"\t\tcolumn {col}")
        t.append(f"\t\t\tdataType: {dtype}")
        t.append(f"\t\t\tsourceColumn: {col}")
        t.append(f"\t\t\tsummarizeBy: {summarize}")
        if fmt:
            t.append(f"\t\t\tformatString: \"{fmt}\"")
        t.append("")
    for m_name, dax, fmt in MEASURES.get(name, []):
        t.append(f"\t\tmeasure '{m_name}' = {dax}")
        t.append(f"\t\t\tformatString: \"{fmt}\"")
        t.append("")
    t.append(f"\t\tpartition {name} = m")
    t.append("\t\t\tmode: import")
    t.append("\t\t\tsource:")
    t.append("\t\t\t\texpression:")
    t.append("\t\t\t\t[")
    for line in m_table(columns, rows).split("\n"):
        t.append("\t\t\t\t" + line if line else line)
    t.append("\t\t\t\t]")
    t.append("")
    return t


RELATIONSHIPS = [
    ("VendorRevenue_DimVendor", "VendorRevenue.Vendor", "DimVendor.Vendor"),
    ("SegmentRevenue_DimVendor", "SegmentRevenue.Vendor", "DimVendor.Vendor"),
    ("Products_DimVendor", "Products.Vendor", "DimVendor.Vendor"),
    ("EgyptRelevance_DimVendor", "EgyptRelevance.Vendor", "DimVendor.Vendor"),
    ("VendorRevenue_Calendar", "VendorRevenue.Year", "Calendar.Year"),
    ("SegmentRevenue_Calendar", "SegmentRevenue.Year", "Calendar.Year"),
    ("MarketShare_Calendar", "MarketShare.Year", "Calendar.Year"),
]

lines = ["model Vendors", "\tculture: en-US", ""]
for name, columns, rows in TABLES:
    lines += tmdl_table(name, columns, rows)

# Calendar: DAX calculated table, not M.
lines += [
    "\ttable Calendar",
    "",
    "\t\tcolumn Date",
    "\t\t\tdataType: dateTime",
    "\t\t\tsourceColumn: Date",
    "\t\t\tsummarizeBy: none",
    "",
    "\t\tcalculated column Year = YEAR('Calendar'[Date])",
    "\t\t\tdataType: int64",
    "",
    "\t\tpartition Calendar = calculated",
    "\t\t\tmode: import",
    "\t\t\tsource:",
    "\t\t\t\texpression:",
    "\t\t\t\t[",
    "\t\t\t\tCALENDAR(DATE(2021, 1, 1), DATE(2025, 12, 31))",
    "\t\t\t\t]",
    "",
]

for rel, from_col, to_col in RELATIONSHIPS:
    lines += [
        f"\trelationship {rel}",
        f"\t\tfromColumn: {from_col}",
        f"\t\ttoColumn: {to_col}",
        "\t\tfromCardinality: many",
        "\t\ttoCardinality: one",
        "\t\tcrossFilteringBehavior: oneDirection",
        "\t\tisActive: true",
        "",
    ]

model_tmdl = "\n".join(lines)

# ---------------------------------------------------------------- PBIP files
dataset_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "vendors-semantic-model"))

(PBIP / "Vendors.SemanticModel").mkdir(parents=True, exist_ok=True)
(PBIP / "Vendors.Report").mkdir(parents=True, exist_ok=True)

(PBIP / "Vendors.pbip").write_text(json.dumps({
    "version": "1.0",
    "artifacts": [
        {"report": {"path": "Vendors.Report"}},
        {"model": {"path": "Vendors.SemanticModel"}},
    ],
    "settings": {"enableAutoRecovery": True},
}, indent=2) + "\n")

(PBIP / "Vendors.SemanticModel" / "definition.pbidataset").write_text(json.dumps({
    "version": "1.0",
    "name": "Vendors",
    "id": dataset_id,
    "settings": {"defaultCulture": "en-US"},
}, indent=2) + "\n")

(PBIP / "Vendors.SemanticModel" / "model.tmdl").write_text(model_tmdl)

(PBIP / "Vendors.Report" / "definition.pbir").write_text(json.dumps({
    "version": "1.0",
    "datasetReference": {"byPath": {"path": "../Vendors.SemanticModel"}},
}, indent=2) + "\n")

PAGES = [
    ("Portal", "1. Portal"),
    ("MarketShare", "2. Market share"),
    ("RevenueSegments", "3. Revenue & segments"),
    ("Forecast", "4. Forecast"),
    ("DeepDive", "5. Deep-dive"),
]
sections = []
for key, display in PAGES:
    sections.append({
        "name": str(uuid.uuid5(uuid.NAMESPACE_URL, f"vendors-report-page:{key}")),
        "displayName": display,
        "filters": "{}",
        "ordinal": len(sections),
        "visualContainers": [],
        "config": "{}",
        "width": 1280,
        "height": 720,
    })
(PBIP / "Vendors.Report" / "report.json").write_text(json.dumps(
    {"name": "Vendors", "sections": sections}, indent=2) + "\n")

print(f"pbip written: {len(TABLES) + 1} tables, {len(RELATIONSHIPS)} relationships, "
      f"{sum(len(v) for v in MEASURES.values())} measures")
print(f"rows: DimVendor={len(dim_rows)} VendorRevenue={len(rev_rows)} "
      f"SegmentRevenue={len(seg_rows)} MarketShare={len(ms_rows)} "
      f"Products={len(prod_rows)} EgyptRelevance={len(egypt_rows)} Sources={len(src_rows)}")
