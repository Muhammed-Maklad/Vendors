"""Rebuild Vendors data in one step. Run from repo root: python3 tools/rebuild.py"""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
subprocess.check_call([sys.executable, str(ROOT / "build_vendors_data.py")])
print("Rebuilt data/Vendors_Market_Intelligence_2026.xlsx and data/vendors_data.json")
