"""Build real public data for Vendors repo — from report.md (researched 2026-12-02).
No invented figures. Unknown = None / 'unknown'. FY labels follow each company's own FY.
Sources are in the Sources sheet and in docs. Run: python3 build_vendors_data.py
Outputs: data/Vendors_Market_Intelligence_2026.xlsx and data/vendors_data.json
"""
import json, pandas as pd
from pathlib import Path
ROOT = Path(__file__).parent
OUT = ROOT / "data"
OUT.mkdir(parents=True, exist_ok=True)

vendor = pd.DataFrame([
 ["Cisco","USA (San Jose, CA)",1984,"~86,200 at 26 Jul 2025; ~82,400 at 25 Jul 2026","July (last Sat)"],
 ["Huawei","China (Shenzhen)",1987,"213,000 (2025)","December (31 Dec)"],
 ["Juniper Networks","USA (Sunnyvale, CA)",1996,"11,271 (2024, last full year; defunct 2 Jul 2025)","December (31 Dec)"],
 ["HPE (HPE Aruba)","USA (Spring/Houston area, TX)",2015,"~67,000 at 31 Oct 2025","October (31 Oct)"],
 ["Fortinet","USA (Sunnyvale, CA)",2000,"15,109 (as of 1 Jan 2025); range ~14-15k","December (31 Dec)"],
 ["Palo Alto Networks","USA (Santa Clara, CA)",2005,"16,068 (FY2025); 21,921 in FY2026 after acquisitions","July (31 Jul)"],
 ["Dell Technologies","USA (Round Rock, TX)",1984,"~108,000 at 31 Jan 2025; ~97,000 at 30 Jan 2026","Jan/Feb (FY labelled by ending year)"],
 ["Extreme Networks","USA (Morrisville, NC)",1996,"~2,894 undated; ~2,881 in 2025 — range ~2,800-2,950","June (30 Jun)"],
], columns=["Vendor","HQ_Country_City","Founded","Employees_Approx","FY_End"])

revenue = pd.DataFrame([
 # Vendor, FY2021, FY2022, FY2023, FY2024, FY2025, Currency, Notes
 ["Cisco",49.82,51.56,57.00,53.80,56.65,"USD bn","Macrotrends, SEC 10-K-derived"],
 ["Huawei",636.81,642.34,704.17,862.07,880.94,"CNY bn","Huawei Annual Reports. USD disclosed: 2025 $126.02bn, 2024 $118.16bn, 2023 $99.45bn; 2021-22 USD not retrieved"],
 ["Juniper Networks",4.74,5.30,5.56,5.07,None,"USD bn","No standalone FY2025 — acquired by HPE 2 Jul 2025, ~$14bn"],
 ["HPE",27.78,28.50,29.14,30.13,34.30,"USD bn","StockAnalysis, 10-K-derived"],
 ["Fortinet",3.34,4.42,5.30,5.96,6.80,"USD bn","StockAnalysis, 10-K-derived"],
 ["Palo Alto Networks",4.26,5.50,6.89,8.03,9.22,"USD bn","Macrotrends, SEC 10-K-derived"],
 ["Dell Technologies",86.67,101.20,102.30,88.43,95.57,"USD bn","FY2021 ended 29 Jan 2021. FY2026 (ended 30 Jan 2026) $113.54bn"],
 ["Extreme Networks",1.01,1.11,1.31,1.12,1.14,"USD bn","StockAnalysis, 10-K-derived"],
], columns=["Vendor","FY2021","FY2022","FY2023","FY2024","FY2025","Currency","Notes"])

segment = pd.DataFrame([
 ["Cisco","Networking",None,29.27,34.57,29.23,28.30,"USD bn","2021 under current definition does not exist; old 'Secure, Agile Networks' $22.73bn, not comparable"],
 ["Cisco","Security",3.38,3.70,3.86,5.08,8.09,"USD bn","FY2025 jump reflects Splunk acquisition (closed Mar 2024)"],
 ["Huawei","ICT Infrastructure",None,353.98,362.00,369.90,375.01,"CNY bn","2023 restated as 352.76 in 2024 report; 2024 restated as 365.42 in 2025 report"],
 ["Huawei","Consumer",None,214.46,251.50,339.01,344.47,"CNY bn",""],
 ["Huawei","Cloud Computing",None,45.34,55.29,38.52,32.16,"CNY bn",""],
 ["Huawei","Digital Power",None,50.81,52.61,68.68,77.31,"CNY bn",""],
 ["Juniper Networks","Enterprise (vertical)",1.67,2.02,2.56,2.34,None,"USD bn","Acquired 2025"],
 ["Juniper Networks","Service Provider (vertical)",1.84,1.89,1.84,1.50,None,"USD bn",""],
 ["Juniper Networks","Cloud (vertical)",1.23,1.39,1.16,1.24,None,"USD bn",""],
 ["Juniper Networks","Wide Area Networking (2024 solution)",None,None,None,1.47,None,"USD bn","2024 only in source"],
 ["Juniper Networks","Data Center (2024 solution)",None,None,None,0.81,None,"USD bn","2024 only"],
 ["Juniper Networks","Campus & Branch (2024 solution)",None,None,None,1.17,None,"USD bn","2024 only"],
 ["HPE","Intelligent Edge / Networking",3.29,3.62,5.38,4.53,6.85,"USD bn","FY2025 incl. Juniper from 2 Jul 2025 — break in series; FY2021-22 from Raymond James broker note"],
 ["Fortinet","Product",1.26,1.78,1.93,1.91,2.22,"USD bn",""],
 ["Fortinet","Security subscription",1.13,1.43,1.90,2.32,2.63,"USD bn",""],
 ["Fortinet","Technical support & other",0.96,1.21,1.48,1.73,1.95,"USD bn",""],
 ["Palo Alto Networks","Product",1.12,1.36,1.58,1.60,1.80,"USD bn",""],
 ["Palo Alto Networks","Subscription & support",3.14,4.14,5.31,6.42,7.42,"USD bn",""],
 ["Dell Technologies","Infrastructure Solutions Group (ISG)",None,34.37,38.36,33.89,43.59,"USD bn","No standalone networking revenue; AI servers FY2024 $1.87bn, FY2025 $9.29bn"],
 ["Extreme Networks","Product",0.70,0.76,0.93,0.70,0.70,"USD bn",""],
 ["Extreme Networks","Subscription & support",0.31,0.35,0.38,0.42,0.44,"USD bn",""],
], columns=["Vendor","Segment","FY2021","FY2022","FY2023","FY2024","FY2025","Currency","Notes"])

share = pd.DataFrame([
 ["Ethernet switch","2024","Full-year",41.8,"Cisco",35.9,1,"IDC 17 Mar 2025"],
 ["Ethernet switch","2024","Full-year",41.8,"Huawei",10.5,3,"IDC 17 Mar 2025"],
 ["Ethernet switch","2024","Full-year",41.8,"HPE",5.8,None,"IDC 17 Mar 2025"],
 ["Ethernet switch","2024","Full-year",41.8,"Arista",13.0,2,"IDC 17 Mar 2025"],
 ["Ethernet switch","2024","Full-year",41.8,"H3C",4.4,None,"IDC 17 Mar 2025"],
 ["Ethernet switch","2025","Q4 only",55.1,"Cisco",27.6,1,"IDC blog — Q4 only, NOT full-year"],
 ["Ethernet switch","2025","Q4 only",55.1,"Huawei",10.6,3,"IDC blog — Q4 only"],
 ["Ethernet switch","2025","Q4 only",55.1,"HPE (incl. Juniper)",6.7,None,"IDC blog — Q4 only"],
 ["Ethernet switch","2025","Q4 only",55.1,"Arista",12.6,2,"IDC blog — Q4 only"],
 ["Enterprise router","2024","Full-year",13.3,"Huawei",29.22,None,"IDC 17 Mar 2025"],
 ["Enterprise router","2024","Full-year",13.3,"Cisco",None,None,"IDC — share % not stated in public release; revenue -28.2% FY"],
 ["Enterprise router","2024","Full-year",13.3,"H3C",2.3,None,"IDC 17 Mar 2025"],
 ["Enterprise router","2025","Q4 only",None,"Cisco",30.6,None,"IDC blog — Q4 only"],
 ["Enterprise router","2025","Q4 only",None,"Huawei",30.2,None,"IDC blog — Q4 only"],
 ["Enterprise WLAN","2024","Full-year",9.4,"Cisco",39.5,1,"IDC 17 Mar 2025; $3.7bn"],
 ["Enterprise WLAN","2024","Full-year",9.4,"HPE Aruba",15.2,2,"IDC 17 Mar 2025; $1.4bn"],
 ["Enterprise WLAN","2024","Full-year",9.4,"Huawei",9.0,3,"IDC 17 Mar 2025; $0.85bn"],
 ["Enterprise WLAN","2024","Full-year",9.4,"Juniper",5.1,None,"IDC 17 Mar 2025; $0.48bn"],
 ["Enterprise WLAN","2025","Full-year",10.5,"Cisco",37.2,1,"IDC Mar 2026; $3.9bn"],
 ["Enterprise WLAN","2025","Full-year",10.5,"HPE (incl. Juniper)",19.7,2,"IDC Mar 2026; $2.0bn"],
 ["Enterprise WLAN","2025","Full-year",10.5,"Huawei",9.6,None,"IDC Mar 2026; $1.0bn"],
 ["Network firewall / security appliance","2024","Q4 only",5.06,"Fortinet",18.95,1,"IDC 6 Mar 2025; $959m; Q4 only"],
 ["Network firewall / security appliance","2024","Q4 only",5.06,"Palo Alto Networks",18.71,1,"IDC 6 Mar 2025; $947m; Q4 only, tied 1st"],
 ["Network firewall / security appliance","2024","Q4 only",5.06,"Cisco",11.44,3,"IDC 6 Mar 2025; $579m; Q4 only"],
], columns=["Market","Year","Period","MarketSize_USD_bn","Vendor","SharePct","Rank","Source_Note"])

products = pd.DataFrame([
 ["Cisco","Catalyst 9300/9300X","Switch (campus access/distribution)"],
 ["Cisco","Catalyst 9500/9600","Switch (campus core)"],
 ["Cisco","Nexus 9000","Switch (data centre)"],
 ["Cisco","Catalyst 8000 / ASR 1000","Router"],
 ["Cisco","Secure Firewall 3100/4200 (ex-Firepower)","Firewall"],
 ["Cisco","Catalyst 9100 / CW9170 Wi-Fi 7 AP; Meraki MR","Wireless AP"],
 ["Huawei","CloudEngine S16700 / S12700E","Switch (campus core)"],
 ["Huawei","CloudEngine 16800","Switch (data centre)"],
 ["Huawei","NetEngine 8000 / AR8000","Router"],
 ["Huawei","HiSecEngine USG6600 / USG12000 AI Firewall","Firewall"],
 ["Huawei","AirEngine 8771-X1T / 6776 (Wi-Fi 7)","Wireless AP"],
 ["Juniper Networks","MX Series","Router"],
 ["Juniper Networks","PTX Series","Router (core/transport)"],
 ["Juniper Networks","QFX Series","Switch (data centre)"],
 ["Juniper Networks","EX Series","Switch (campus)"],
 ["Juniper Networks","SRX Series","Firewall"],
 ["Juniper Networks","Mist AP45/AP43","Wireless AP"],
 ["HPE Aruba","CX 6300 / 6400","Switch (campus)"],
 ["HPE Aruba","CX 8325 / 8360","Switch (data centre)"],
 ["HPE Aruba","CX 10000 (DPU, with firewall)","Switch / Firewall"],
 ["HPE Aruba","AP 730 / 750 (Wi-Fi 7)","Wireless AP"],
 ["HPE Aruba","EdgeConnect SD-WAN","Router (SD-WAN)"],
 ["Fortinet","FortiGate 600F / 1800F / 4800F","Firewall"],
 ["Fortinet","FortiSwitch 600 / 1000 series","Switch"],
 ["Fortinet","FortiAP 441K / 443K (Wi-Fi 7)","Wireless AP"],
 ["Fortinet","FortiGate SD-WAN (firewall-based)","Router function — no standalone router line"],
 ["Palo Alto Networks","PA-5400 / PA-7000 Series","Firewall"],
 ["Palo Alto Networks","VM-Series / CN-Series","Firewall (virtual/container)"],
 ["Palo Alto Networks","Prisma SD-WAN","Router (SD-WAN)"],
 ["Palo Alto Networks","Prisma Access (SASE)","Security platform — no switch or wireless AP product"],
 ["Dell Technologies","PowerSwitch Z9864F-ON (800G)","Switch (data centre spine)"],
 ["Dell Technologies","PowerSwitch Z9432F-ON","Switch (data centre)"],
 ["Dell Technologies","PowerSwitch S5248F-ON","Switch (data centre leaf)"],
 ["Dell Technologies","PowerSwitch N3248X-ON","Switch (campus/edge)"],
 ["Dell Technologies","—","No firewall, router or wireless AP flagship"],
 ["Extreme Networks","ExtremeSwitching 5520 / 5420","Switch (campus edge/aggregation)"],
 ["Extreme Networks","ExtremeSwitching 7520 / 7720","Switch (core/data centre)"],
 ["Extreme Networks","AP5020 (Wi-Fi 7)","Wireless AP"],
 ["Extreme Networks","AP4020 (Wi-Fi 7)","Wireless AP"],
 ["Extreme Networks","SLX 9540","Switch Router"],
 ["Extreme Networks","—","No standalone firewall; security via Fabric/ExtremeCloud IQ"],
], columns=["Vendor","Product","Category"])

egypt = pd.DataFrame([
 ["Cisco","MoU with Egypt Ministry of Communications and IT to expand AI use across government and priority sectors, with PM Mostafa Madbouly and CEO Chuck Robbins","Ahram Online — date not verified in source, do not state a date","https://english.ahram.org.eg/UI/Front/Inner.aspx?NewsContentID=575694"],
 ["Cisco","EGPC–Cisco framework agreement to support digital transformation and secure petroleum-sector infrastructure, EGYPS 2023","15 Feb 2023","https://www.petroleum.gov.eg/en/media-center/news/news-pages/Pages/mop_15022023_05.aspx"],
 ["Cisco","Cisco Networking Academy partnership with Ain Shams University (first Cisco Academy on a university campus, Faculty of Business)","Ain Shams University","https://www.asu.edu.eg/related-news/Cyber?page=3"],
 ["Huawei","EMC (Egyptian Maintenance Company) – Huawei Technologies Egypt MoU on ICT infrastructure for digital transformation in oil & gas, EGYPS 2023","15 Feb 2023","https://www.petroleum.gov.eg/en/media-center/news/news-pages/Pages/mop_15022023_05.aspx"],
 ["Huawei","Huawei Egypt Partner Summit 2026, Four Seasons Nile Plaza, Cairo; Huawei Academy at Ain Shams University honoured","2026","https://www.asu.edu.eg/related-news/Cyber?page=3"],
 ["Huawei","EMEA revenue CNY 161,356m in 2025 vs CNY 148,355m in 2024 (EMEA total, not Egypt-specific)","Huawei 2025 Annual Report, verified live 2026-12-02","https://www.huawei.com/en/annual-report/2025"],
 ["HPE Aruba","HPE Aruba Networking at 2024 EMEA Stakeholder Conference (Hospitality & Real Estate), Dubai, showcasing Wi-Fi 7 — indicative only","5-7 Nov 2024","Social-media summary in search results; no primary press release retrieved"],
 ["Juniper Networks","No Egypt-specific public source found","—","—"],
 ["Fortinet","No Egypt-specific public source found","—","—"],
 ["Palo Alto Networks","No Egypt-specific public source found","—","—"],
 ["Dell Technologies","No Egypt-specific public source found","—","—"],
 ["Extreme Networks","No Egypt-specific public source found","—","—"],
], columns=["Vendor","Item","Date_Note","Source_URL"])

sources = pd.DataFrame([
 ["S1","Huawei 2025 Annual Report","https://www.huawei.com/en/annual-report/2025","Verified live 2026-12-02, publ. 31 Mar 2026"],
 ["S2","IDC Ethernet Switch Tracker 4Q24","https://www.idc.com/resource-center/press-releases/idcs-worldwide-quarterly-ethernet-switch-tracker-shows-double-digit-increases-in-4q24-fueled-by-datacenter-demand-despite-13-3-year-over-year-growth-in-4q24-overall-market-declined-5-4-for/","Verified live 2026-12-02, 17 Mar 2025"],
 ["S3","IDC WLAN Tracker 4Q24","https://www.idc.com/resource-center/press-releases/enterprise-wlan-market-grew-3-2-in-fourth-quarter-of-2024-according-to-idc-worldwide-wlan-tracker-adoption-of-wi-fi-6e-and-wi-fi-7-standards-drive-growth/","Verified live 2026-12-02, 17 Mar 2025"],
 ["S4","IDC Security Appliance Tracker 4Q24","https://www.idc.com/resource-center/press-releases/steady-and-resilient-security-appliance-market-grows-1-5-to-5-1b-in-4q24-with-emea-leading-at-12-4-and-global-shipments-up-2-7-according-to-idc/","Verified live 2026-12-02, 6 Mar 2025"],
 ["S5","StockAnalysis / Macrotrends (10-K-derived aggregators)","https://stockanalysis.com/stocks/hpe/revenue/","Index — figures derived from SEC 10-K XBRL"],
 ["S6","Huawei 2024 / 2023 Annual Reports","https://www.huawei.com/en/annual-report/2024","Index"],
], columns=["SourceID","Source","URL","Note"])

readme = pd.DataFrame([
 ["Purpose","Real public data for Network Supplier Vendor Power BI — Cisco, Huawei, Juniper, HPE Aruba, Fortinet, Palo Alto, Dell, Extreme. Researched 2026-12-02."],
 ["Warning","Figures are estimates from public sources, not audited financials for market-share purposes. FY labels follow each company's own FY — do NOT compare FYs across vendors as calendar years."],
 ["Unknowns","Juniper FY2025 standalone (acquired 2 Jul 2025), full-year 2025 switch/router/firewall shares, full-year firewall shares 2024/2025, Dell standalone networking revenue, Egypt-specific revenue/share for any vendor. Q4 shares are labelled Q4 only — do NOT present as full-year."],
 ["Sheets","Vendor | VendorRevenue | SegmentRevenue | MarketShare | Products | Egypt_Relevance | Sources"],
], columns=["Item","Details"])

with pd.ExcelWriter(OUT/"Vendors_Market_Intelligence_2026.xlsx", engine="openpyxl") as w:
    readme.to_excel(w, sheet_name="README", index=False)
    vendor.to_excel(w, sheet_name="Vendor", index=False)
    revenue.to_excel(w, sheet_name="VendorRevenue", index=False)
    segment.to_excel(w, sheet_name="SegmentRevenue", index=False)
    share.to_excel(w, sheet_name="MarketShare", index=False)
    products.to_excel(w, sheet_name="Products", index=False)
    egypt.to_excel(w, sheet_name="Egypt_Relevance", index=False)
    sources.to_excel(w, sheet_name="Sources", index=False)
    from openpyxl.utils import get_column_letter
    for ws in w.sheets.values():
        ws.freeze_panes="A2"; ws.auto_filter.ref=ws.dimensions
        for col in ws.columns:
            mx=max((len(str(c.value)) if c.value is not None else 0) for c in col)
            ws.column_dimensions[get_column_letter(col[0].column)].width=min(42, max(12, mx+2))

data = {
 "title":"Vendors Market Intelligence — real public data",
 "researched":"2026-12-02",
 "vendors": vendor.to_dict("records"),
 "revenue": revenue.to_dict("records"),
 "segment_revenue": segment.to_dict("records"),
 "market_share": share.to_dict("records"),
 "products": products.to_dict("records"),
 "egypt_relevance": egypt.to_dict("records"),
 "sources": sources.to_dict("records"),
}
(OUT/"vendors_data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print("VendorRevenue rows", len(revenue), "Segment", len(segment), "Share", len(share), "Products", len(products))
print("Saved", OUT)
