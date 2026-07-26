# 胡炆昊｜机械设计与工业数据作品集

浙江工业大学本科生，主修土木工程、辅修数据科学与大数据技术。  
求职方向：机械设计 / 智能装备 / 制造工程 / 数据分析 / 工业数据分析实习。

> 本仓库用于证明“能把问题拆开、完成计算或分析、输出可复核结果，并说明局限”，不是企业项目经历合集。

## 四个项目

| 项目 | 类型 | 代表性输出 | 状态 |
| --- | --- | --- | --- |
| 两级齿轮减速器概念设计 | 机械 | 115.2 r/min、114.6 N·m，轴径概算 20/25/35 mm | 自主概念设计与工程计算 |
| 2 kg 工件气动平行夹爪 | 机械 | 单爪可用力 170.9 N、应力 28.5 MPa、挠度 0.147 mm | 自主概念设计与工程计算 |
| 电商增长与用户留存分析 | 数据 | 渠道转化、用户漏斗、品类收入、复购分析 | 个人作品集｜模拟数据 |
| 设备故障风险与运维分析 | 数据 | 风险分层、逻辑回归、30 台优先巡检名单 | 个人作品集｜模拟数据 |

## 数据项目结果预览

| 渠道转化 | 用户漏斗 |
| --- | --- |
| ![渠道转化率](data-portfolio/01_ecommerce_growth_retention/outputs/channel_conversion.png) | ![用户漏斗](data-portfolio/01_ecommerce_growth_retention/outputs/funnel.png) |

| 设备类型故障风险 | 维护逾期风险 |
| --- | --- |
| ![设备类型故障风险](data-portfolio/02_equipment_failure_maintenance/outputs/failure_rate_by_type.png) | ![维护逾期风险](data-portfolio/02_equipment_failure_maintenance/outputs/maintenance_failure_rate.png) |

## 一键自检

Python 3.10+：

```bash
python verify_portfolio.py
```

该命令会检查关键文件、Notebook 结构、模拟数据声明，并重新运行两个机械计算脚本。  
完整复现数据项目：

```bash
cd data-portfolio
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt

cd 01_ecommerce_growth_retention
jupyter nbconvert --execute --to notebook --output executed_check.ipynb analysis.ipynb
```

第二个数据项目同理，在 `02_equipment_failure_maintenance/` 中执行。
