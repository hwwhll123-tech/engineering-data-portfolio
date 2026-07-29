# 能源动力与数据中心热管理作品集

本目录包含两个面向能源动力、制冷与数据中心设施运维岗位的个人项目。项目使用公开常见工程参数与简化模型，结果用于展示建模、计算、验证和解释能力，不代表企业实测。

## 项目

1. `01_cold_plate_liquid_cooling`：2 kW 服务器冷板液冷回路的温升、热阻、雷诺数、压降与泵功率分析。
2. `02_data_center_pue_analysis`：8760 小时数据中心冷冻水系统能耗与 PUE 基准/优化方案对比。

## 复现

在本目录运行：

```powershell
python verify_energy_projects.py
```

仅使用 Python 标准库即可生成 CSV 和 JSON 结果。若环境安装了 matplotlib，脚本也会生成 PNG 图表。

