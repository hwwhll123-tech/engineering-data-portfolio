"""Two-stage spur-gear reducer concept calculation.

This script reproduces the preliminary calculation described in the portfolio.
It is an engineering estimate, not a production design or safety certification.
"""

from math import cos, pi, radians, tan


POWER_KW = 1.5
INPUT_RPM = 1440.0
TOTAL_RATIO = 12.5
STAGE_EFFICIENCY = 0.96
PRESSURE_ANGLE_DEG = 20.0
ALLOWABLE_TORSIONAL_STRESS_MPA = 23.0  # concept estimate only

STAGES = [
    {"name": "stage_1", "driver_teeth": 20, "driven_teeth": 70, "module_mm": 2.0},
    {"name": "stage_2", "driver_teeth": 21, "driven_teeth": 75, "module_mm": 2.5},
]


def torque_from_power(power_kw: float, rpm: float) -> float:
    return 9550.0 * power_kw / rpm


def gear_forces(torque_nm: float, driver_teeth: int, module_mm: float):
    pitch_diameter_m = driver_teeth * module_mm / 1000.0
    tangential_n = 2.0 * torque_nm / pitch_diameter_m
    radial_n = tangential_n * tan(radians(PRESSURE_ANGLE_DEG))
    return pitch_diameter_m, tangential_n, radial_n


def torsion_diameter_mm(torque_nm: float) -> float:
    """Minimum diameter from a pure-torsion concept formula."""
    tau_pa = ALLOWABLE_TORSIONAL_STRESS_MPA * 1e6
    d_m = (16.0 * torque_nm / (pi * tau_pa)) ** (1.0 / 3.0)
    return d_m * 1000.0


def main():
    input_torque = torque_from_power(POWER_KW, INPUT_RPM)
    speed = INPUT_RPM
    torque = input_torque
    print("Two-stage spur-gear reducer | concept calculation")
    print(f"input: {POWER_KW:.2f} kW, {INPUT_RPM:.1f} r/min, ratio={TOTAL_RATIO:.3f}")
    print(f"input torque: {input_torque:.2f} N·m")

    shaft_torques = [input_torque]
    shaft_speeds = [speed]
    for stage in STAGES:
        ratio = stage["driven_teeth"] / stage["driver_teeth"]
        speed /= ratio
        torque *= ratio * STAGE_EFFICIENCY
        shaft_speeds.append(speed)
        shaft_torques.append(torque)
        d, ft, fr = gear_forces(
            shaft_torques[-2], stage["driver_teeth"], stage["module_mm"]
        )
        print(
            f"{stage['name']}: ratio={ratio:.3f}, pitch_diameter={d*1000:.1f} mm, "
            f"speed={speed:.1f} r/min, torque={torque:.2f} N·m, "
            f"Ft={ft:.1f} N, Fr={fr:.1f} N"
        )

    print("shaft diameter estimates:")
    for i, (rpm, t) in enumerate(zip(shaft_speeds, shaft_torques), start=1):
        print(f"  shaft_{i}: {rpm:.1f} r/min, {t:.2f} N·m -> {torsion_diameter_mm(t):.1f} mm")
    print("next checks: tooth contact/root fatigue, bearing life, key, housing, CAD and test.")


if __name__ == "__main__":
    main()
