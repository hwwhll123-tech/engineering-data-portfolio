"""Run both energy projects and perform lightweight validation."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
projects = [
    ROOT / "01_cold_plate_liquid_cooling" / "src" / "simulate.py",
    ROOT / "02_data_center_pue_analysis" / "src" / "simulate.py",
]
for script in projects:
    subprocess.run([sys.executable, str(script)], check=True)

cold = json.loads((ROOT / "01_cold_plate_liquid_cooling" / "results" / "summary.json").read_text())
pue = json.loads((ROOT / "02_data_center_pue_analysis" / "results" / "summary.json").read_text())
assert cold["heat_load_kw"] == 2.0
assert cold["recommended_flow_lpm"] == 10.0
assert pue["optimized_pue"] < pue["baseline_pue"]
assert pue["facility_energy_saving_pct"] > 5
print("Energy project verification passed.")
print(json.dumps({"cold_plate": cold, "pue": pue}, ensure_ascii=False, indent=2))
