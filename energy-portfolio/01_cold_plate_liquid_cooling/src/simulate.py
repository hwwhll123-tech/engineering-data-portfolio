from pathlib import Path
import csv, json, math

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
RESULTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

HEAT_KW = 2.0
TIN_C = 25.0
AREA_M2 = 0.01
LENGTH_M = 1.2
DIAMETER_M = 0.004
RHO = 998.0
MU = 0.001
K = 0.6
CP = 4180.0
R_SOLID = 0.025
FLOW_LPM = [4.0, 6.0, 8.0, 10.0]

def row(flow_lpm):
    qv = flow_lpm / 60000.0
    velocity = qv / (math.pi * DIAMETER_M**2 / 4)
    re = RHO * velocity * DIAMETER_M / MU
    pr = CP * MU / K
    nu = 0.023 * re**0.8 * pr**0.4
    h = nu * K / DIAMETER_M
    r_conv = 1.0 / (h * AREA_M2)
    r_total = R_SOLID + r_conv
    heat_w = HEAT_KW * 1000
    delta_t = heat_w * r_total
    tout = TIN_C + heat_w / (RHO * qv * CP)
    dp = 0.5 * RHO * velocity**2 * (0.3164 / re**0.25) * LENGTH_M / DIAMETER_M
    pump_w = dp * qv / 0.65
    return {"flow_lpm": flow_lpm, "reynolds": re, "h_w_m2k": h,
            "thermal_resistance_k_w": r_total, "outlet_temp_c": tout,
            "chip_temp_c": tout + heat_w * r_total, "pressure_drop_pa": dp,
            "pump_power_w": pump_w, "temperature_rise_c": tout - TIN_C}

rows = [row(f) for f in FLOW_LPM]
with (RESULTS / "sweep.csv").open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)
recommended = min(rows, key=lambda r: r["chip_temp_c"] + 0.02 * r["pump_power_w"])
summary = {"heat_load_kw": HEAT_KW, "recommended_flow_lpm": recommended["flow_lpm"],
           "recommended_chip_temp_c": round(recommended["chip_temp_c"], 2),
           "recommended_pump_power_w": round(recommended["pump_power_w"], 2),
           "model_note": "Simplified first-order model using water properties at 20 C."}
(RESULTS / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
try:
    import matplotlib.pyplot as plt
    plt.plot(FLOW_LPM, [r["chip_temp_c"] for r in rows], marker="o", label="Chip temperature (C)")
    plt.twinx().plot(FLOW_LPM, [r["pressure_drop_pa"] for r in rows], color="tab:red", marker="s", label="Pressure drop (Pa)")
    plt.title("Cold-plate flow sweep"); plt.xlabel("Flow (L/min)"); plt.grid(True, alpha=.3)
    plt.savefig(FIGURES / "flow_tradeoff.png", dpi=160, bbox_inches="tight"); plt.close()
except ImportError:
    pass
print(json.dumps(summary, ensure_ascii=False))

