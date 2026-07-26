"""Preliminary calculator for a two-finger pneumatic parallel gripper."""

from __future__ import annotations

import argparse
import json
from math import pi
from pathlib import Path


G = 9.81
PRESSURE_MPA = 0.5
CYLINDER_BORE_MM = 32.0
MECHANICAL_EFFICIENCY = 0.85
DESIGN_SAFETY_FACTOR = 2.5
FINGER_MATERIAL = "6061-T6 aluminum"
FINGER_LENGTH_MM = 80.0
FINGER_WIDTH_MM = 20.0
FINGER_HEIGHT_MM = 12.0
ELASTIC_MODULUS_MPA = 69000.0
REFERENCE_YIELD_STRENGTH_MPA = 240.0


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be greater than zero")
    return number


def required_normal_force_per_finger(
    mass_kg: float, friction: float, safety_factor: float
) -> float:
    return mass_kg * G * safety_factor / (2.0 * friction)


def cylinder_force_per_finger() -> tuple[float, float]:
    area_mm2 = pi * CYLINDER_BORE_MM**2 / 4.0
    theoretical_n = PRESSURE_MPA * area_mm2  # MPa = N/mm²
    usable_n = theoretical_n * MECHANICAL_EFFICIENCY / 2.0
    return theoretical_n, usable_n


def cantilever_check(load_n: float) -> tuple[float, float]:
    """Return stress and tip deflection for a simplified end-loaded beam."""
    b = FINGER_WIDTH_MM
    h = FINGER_HEIGHT_MM
    length = FINGER_LENGTH_MM
    inertia_mm4 = b * h**3 / 12.0
    stress_mpa = 6.0 * load_n * length / (b * h**2)
    deflection_mm = (
        load_n * length**3 / (3.0 * ELASTIC_MODULUS_MPA * inertia_mm4)
    )
    return stress_mpa, deflection_mm


def calculate(mass_kg: float, friction: float, safety_factor: float) -> dict:
    required = required_normal_force_per_finger(mass_kg, friction, safety_factor)
    theoretical, usable = cylinder_force_per_finger()
    stress, deflection = cantilever_check(usable)
    capacity_kg = usable * 2.0 * friction / (G * safety_factor)
    return {
        "status": "concept calculation; not a built or tested gripper",
        "inputs": {
            "mass_kg": mass_kg,
            "friction_coefficient": friction,
            "design_safety_factor": safety_factor,
            "pressure_mpa": PRESSURE_MPA,
            "cylinder_bore_mm": CYLINDER_BORE_MM,
            "mechanical_efficiency": MECHANICAL_EFFICIENCY,
        },
        "results": {
            "required_normal_force_per_finger_n": required,
            "cylinder_theoretical_force_n": theoretical,
            "usable_force_per_finger_n": usable,
            "force_ratio": usable / required,
            "theoretical_capacity_kg_at_same_safety_factor": capacity_kg,
            "finger_bending_stress_mpa": stress,
            "finger_tip_deflection_mm": deflection,
            "static_yield_margin": REFERENCE_YIELD_STRENGTH_MPA / stress,
        },
        "finger": {
            "material": FINGER_MATERIAL,
            "length_mm": FINGER_LENGTH_MM,
            "width_mm": FINGER_WIDTH_MM,
            "height_mm": FINGER_HEIGHT_MM,
        },
        "next_checks": [
            "friction uncertainty, oil contamination and acceleration",
            "eccentric load and actual transmission geometry",
            "guides, mechanical stops and grip confirmation",
            "pressure-loss protection, prototype and lifetime test",
        ],
    }


def print_summary(result: dict) -> None:
    values = result["results"]
    print("Two-finger pneumatic gripper | concept calculation")
    print(
        "required normal force per finger: "
        f"{values['required_normal_force_per_finger_n']:.1f} N"
    )
    print(
        f"usable force per finger: {values['usable_force_per_finger_n']:.1f} N"
    )
    print(f"force ratio: {values['force_ratio']:.2f}x")
    print(f"bending stress: {values['finger_bending_stress_mpa']:.1f} MPa")
    print(f"tip deflection: {values['finger_tip_deflection_mm']:.3f} mm")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mass-kg", type=positive, default=2.0)
    parser.add_argument("--friction", type=positive, default=0.30)
    parser.add_argument("--safety-factor", type=positive, default=DESIGN_SAFETY_FACTOR)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).parent
        / "outputs"
        / "pneumatic_gripper_results.json",
        help="JSON result path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = calculate(args.mass_kg, args.friction, args.safety_factor)
    print_summary(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"saved: {args.output}")


if __name__ == "__main__":
    main()

