from pathlib import Path
import csv, json, math

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"; FIGURES = ROOT / "figures"
RESULTS.mkdir(exist_ok=True); FIGURES.mkdir(exist_ok=True)

def simulate(optimized):
    rows = []
    for h in range(8760):
        hour = h % 24; day = h / 24
        outdoor = 18 + 10 * math.sin(2 * math.pi * (day - 30) / 365) + 5 * math.sin(2 * math.pi * hour / 24)
        it_kw = 1500 + 250 * math.sin(2 * math.pi * (hour - 9) / 24) + 100 * math.sin(2 * math.pi * day / 7)
        it_kw = max(1000, min(2000, it_kw))
        supply = 16 if optimized and (outdoor < 15 or it_kw < 1400) else 12
        cooling_kw = it_kw * (0.19 if supply == 16 else 0.30) * (1 + max(outdoor - 20, 0) * 0.012)
        pump_kw = (35 + it_kw / 1000 * 18) * (0.62 if optimized else 1.0)
        tower_kw = (18 + max(outdoor - 10, 0) * 0.8) * (0.72 if optimized else 1.0)
        crah_kw = it_kw * (0.028 if optimized else 0.04)
        facility_kw = cooling_kw + pump_kw + tower_kw + crah_kw
        rows.append({"hour": h, "outdoor_c": round(outdoor, 3), "it_kw": round(it_kw, 3),
                     "supply_temp_c": supply, "cooling_kw": round(cooling_kw, 3),
                     "pump_kw": round(pump_kw, 3), "tower_kw": round(tower_kw, 3),
                     "crah_kw": round(crah_kw, 3), "facility_kw": round(facility_kw, 3)})
    return rows

base, opt = simulate(False), simulate(True)
def total(rows, key): return sum(r[key] for r in rows)
base_it, opt_it = total(base, "it_kw"), total(opt, "it_kw")
base_fac, opt_fac = total(base, "facility_kw"), total(opt, "facility_kw")
summary = {"baseline_pue": round((base_it + base_fac) / base_it, 3),
           "optimized_pue": round((opt_it + opt_fac) / opt_it, 3),
           "baseline_facility_mwh": round(base_fac / 1000, 1),
           "optimized_facility_mwh": round(opt_fac / 1000, 1),
           "facility_energy_saving_mwh": round((base_fac - opt_fac) / 1000, 1),
           "facility_energy_saving_pct": round((base_fac - opt_fac) / base_fac * 100, 1),
           "model_note": "8760-hour synthetic load/weather model; not enterprise telemetry."}
with (RESULTS / "hourly_baseline.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=base[0].keys()); w.writeheader(); w.writerows(base)
with (RESULTS / "hourly_optimized.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=opt[0].keys()); w.writeheader(); w.writerows(opt)
(RESULTS / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
try:
    import matplotlib.pyplot as plt
    x = list(range(168))
    plt.plot(x, [r["facility_kw"] for r in base[:168]], label="Baseline")
    plt.plot(x, [r["facility_kw"] for r in opt[:168]], label="Optimized")
    plt.title("Facility power: representative week"); plt.xlabel("Hour"); plt.ylabel("kW")
    plt.legend(); plt.grid(True, alpha=.3); plt.savefig(FIGURES / "facility_power_week.png", dpi=160, bbox_inches="tight"); plt.close()
except ImportError:
    pass
print(json.dumps(summary, ensure_ascii=False))
