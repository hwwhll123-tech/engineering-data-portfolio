"""Run lightweight, dependency-free checks for the portfolio package."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REQUIRED_FILES = (
    "README.md",
    "UPLOAD_GUIDE_上传说明.md",
    "PORTFOLIO_GUIDE_作品集用途与面试使用.md",
    "mechanical-portfolio/gear_reducer_calculator.py",
    "mechanical-portfolio/pneumatic_gripper_calculator.py",
    "data-portfolio/01_ecommerce_growth_retention/analysis.ipynb",
    "data-portfolio/02_equipment_failure_maintenance/analysis.ipynb",
)


def check_required_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        raise RuntimeError(f"missing required files: {missing}")


def check_notebooks() -> None:
    for relative in REQUIRED_FILES[-2:]:
        notebook = json.loads((ROOT / relative).read_text(encoding="utf-8"))
        cells = notebook.get("cells", [])
        if not any(cell.get("cell_type") == "code" for cell in cells):
            raise RuntimeError(f"no code cells: {relative}")
        text = "\n".join(
            "".join(cell.get("source", []))
            for cell in cells
            if cell.get("cell_type") == "markdown"
        )
        if "模拟" not in text:
            raise RuntimeError(f"simulation disclosure missing: {relative}")


def run_mechanical_scripts() -> None:
    for script in (
        "mechanical-portfolio/gear_reducer_calculator.py",
        "mechanical-portfolio/pneumatic_gripper_calculator.py",
    ):
        subprocess.run([sys.executable, str(ROOT / script)], check=True)


def main() -> None:
    check_required_files()
    check_notebooks()
    run_mechanical_scripts()
    print("PASS: required files, notebook disclosures and mechanical calculations")


if __name__ == "__main__":
    main()

