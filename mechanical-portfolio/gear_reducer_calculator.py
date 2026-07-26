"""Two-stage spur-gear reducer preliminary calculator.

The calculation reproduces the concept design in the portfolio. It is not a
production design, safety certification, or substitute for fatigue checks.
"""

from __future__ import annotations

import argparse
import json
from math import pi, radians, tan
from pathlib import Path


STAGE_EFFICIENCY = 0.96
PRESSURE_ANGLE_DEG = 20.0
ALLOWABLE_TORSIONAL_STRESS_MPA = 23.0  # concept estimate only
STAGES = (
    {"name": "stage_1", "driver_teeth": 20, "driven_teeth": 70, "module_mm": 2.0},
    {"name": "stage_2", "driver_teeth": 21, "driven_teeth": 75, "module_mm": 2.5},
)


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be greater than zero")
    return number


def torque_from_power(power_kw: float, rpm: float) -> float:
    return 9550.0 * power_kw / rpm


def gear_forces(torque_nm: float, driver_teeth: int, module_mm: float) -> dict[str, float]:
    pitch_diameter_m = driver_teeth * module_mm / 1000.0
    tangential_n = 2.0 * torque_nm / pitch_diameter_m
    radial_n = tangential_n * tan(radians(PRESSURE_ANGLE_DEG))
    return {
        "pitch_diameter_mm": pitch_diameter_m * 1000.0,
        "tangential_force_n": tangential_n,
        "radial_force_n": radial_n,
    }


def torsion_diameter_mm(torque_nm: float) -> float:
    """Estimate a minimum shaft diameter from a pure-torsion model."""
    tau_pa = ALLOWABLE_TORSIONAL_STRESS_MPA * 1e6
    return (16.0 * torque_nm / (pi * tau_pa)) ** (1.0 / 3.0) * 1000.0


def calculate(power_kw: float, input_rpm: float) -> dict:
    input_torque = torque_from_power(power_kw, input_rpm)
    speed = input_rpm
    torque = input_torque
    shaft_speeds = [speed]
    shaft_torques = [torque]
    stages = []

    for stage in STAGES:
        ratio = stage["driven_teeth"] / stage["driver_teeth"]
        forces = gear_forces(torque, stage["driver_teeth"], stage["module_mm"])
        speed /= ratio
        torque *= ratio * STAGE_EFFICIENCY
        shaft_speeds.append(speed)
        shaft_torques.append(torque)
        stages.append(
            {
                **stage,
                "ratio": ratio,
                "output_speed_rpm": speed,
                "output_torque_nm": torque,
                **forces,
            }
        )

    shafts = [
        {
            "shaft": index,
            "speed_rpm": rpm,
            "torque_nm": torque_nm,
            "minimum_diameter_mm": torsion_diameter_mm(torque_nm),
        }
        for index, (rpm, torque_nm) in enumerate(
            zip(shaft_speeds, shaft_torques), start=1
        )
    ]
    return {
        "status": "concept calculation; not a production design",
        "inputs": {
            "power_kw": power_kw,
            "input_rpm": input_rpm,
            "stage_efficiency": STAGE_EFFICIENCY,
            "pressure_angle_deg": PRESSURE_ANGLE_DEG,
        },
        "total_ratio": STAGES[0]["driven_teeth"]
        / STAGES[0]["driver_teeth"]
        * STAGES[1]["driven_teeth"]
        / STAGES[1]["driver_teeth"],
        "stages": stages,
        "shafts": shafts,
        "next_checks": [
            "tooth contact and root fatigue",
            "shaft fatigue and bearing life",
            "key connections and housing stiffness",
            "CAD assembly, drawings, prototype and test",
        ],
    }


def print_summary(result: dict) -> None:
    inputs = result["inputs"]
    print("Two-stage spur-gear reducer | concept calculation")
    print(
        f"input: {inputs['power_kw']:.2f} kW, {inputs['input_rpm']:.1f} r/min, "
        f"ratio={result['total_ratio']:.3f}"
    )
    for stage in result["stages"]:
        print(
            f"{stage['name']}: ratio={stage['ratio']:.3f}, "
            f"speed={stage['output_speed_rpm']:.1f} r/min, "
            f"torque={stage['output_torque_nm']:.2f} N·m, "
            f"Ft={stage['tangential_force_n']:.1f} N, "
            f"Fr={stage['radial_force_n']:.1f} N"
        )
    print("shaft diameter estimates:")
    for shaft in result["shafts"]:
        print(
            f"  shaft_{shaft['shaft']}: {shaft['speed_rpm']:.1f} r/min, "
            f"{shaft['torque_nm']:.2f} N·m -> "
            f"{shaft['minimum_diameter_mm']:.1f} mm"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--power-kw", type=positive, default=1.5)
    parser.add_argument("--input-rpm", type=positive, default=1440.0)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).parent / "outputs" / "gear_reducer_results.json",
        help="JSON result path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = calculate(args.power_kw, args.input_rpm)
    print_summary(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"saved: {args.output}")


if __name__ == "__main__":
    main()

