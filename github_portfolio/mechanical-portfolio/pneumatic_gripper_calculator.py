"""Preliminary calculation for a two-finger pneumatic parallel gripper."""

from math import pi


MASS_KG = 2.0
G = 9.81
FRICTION_COEFFICIENT = 0.30
DESIGN_SAFETY_FACTOR = 2.5
PRESSURE_MPA = 0.5
CYLINDER_BORE_MM = 32.0
MECHANICAL_EFFICIENCY = 0.85
FINGER_MATERIAL = "6061-T6 aluminum"
FINGER_LENGTH_MM = 80.0
FINGER_WIDTH_MM = 20.0
FINGER_HEIGHT_MM = 12.0
ELASTIC_MODULUS_MPA = 69000.0


def required_normal_force_per_finger() -> float:
    return MASS_KG * G * DESIGN_SAFETY_FACTOR / (2.0 * FRICTION_COEFFICIENT)


def cylinder_force_per_finger() -> tuple[float, float]:
    area_mm2 = pi * (CYLINDER_BORE_MM**2) / 4.0
    theoretical_n = PRESSURE_MPA * area_mm2  # MPa = N/mm²
    usable_n = theoretical_n * MECHANICAL_EFFICIENCY / 2.0
    return theoretical_n, usable_n


def cantilever_check(load_n: float) -> tuple[float, float]:
    # Rectangular section, end load, simplified static beam model.
    b = FINGER_WIDTH_MM
    h = FINGER_HEIGHT_MM
    L = FINGER_LENGTH_MM
    inertia_mm4 = b * h**3 / 12.0
    stress_mpa = 6.0 * load_n * L / (b * h**2)
    deflection_mm = load_n * L**3 / (3.0 * ELASTIC_MODULUS_MPA * inertia_mm4)
    return stress_mpa, deflection_mm


def main():
    required = required_normal_force_per_finger()
    theoretical, usable = cylinder_force_per_finger()
    stress, deflection = cantilever_check(usable)
    print("Two-finger pneumatic gripper | concept calculation")
    print(f"required normal force per finger: {required:.1f} N")
    print(f"cylinder theoretical force: {theoretical:.1f} N")
    print(f"usable force per finger: {usable:.1f} N")
    print(f"force ratio (usable / required): {usable / required:.2f}x")
    print(f"finger: {FINGER_MATERIAL}, {FINGER_LENGTH_MM:.0f} x {FINGER_WIDTH_MM:.0f} x {FINGER_HEIGHT_MM:.0f} mm")
    print(f"bending stress: {stress:.1f} MPa")
    print(f"tip deflection: {deflection:.3f} mm")
    print("next checks: friction uncertainty, acceleration, eccentricity, guides, loss of pressure and prototype test.")


if __name__ == "__main__":
    main()
