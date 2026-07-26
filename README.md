# 胡炆昊｜机械设计与工业数据作品集

浙江工业大学本科生，主修土木工程、辅修数据科学与大数据技术。  
求职方向：机械设计 / 智能装备 / 制造工程 / 数据分析 / 工业数据分析实习。

> 本仓库用于证明“能把问题拆开、完成计算或分析、输出可复核结果，并说明局限”，不是企业项目经历合集。

## 先看什么

| 投递方向 | 推荐入口 | 能证明什么 |
| --- | --- | --- |
| 机械设计、智能装备、制造工程 | [`mechanical-portfolio/`](mechanical-portfolio/) | 需求拆解、传动与夹持计算、单位检查、工程判断 |
| 数据分析、BI、工业数字化 | [`data-portfolio/`](data-portfolio/) | SQL、Python、数据质量、指标口径、建模与复现 |
| 不确定作品集怎么使用 | [`PORTFOLIO_GUIDE_作品集用途与面试使用.md`](PORTFOLIO_GUIDE_作品集用途与面试使用.md) | 投递、面试和真实性边界 |
| 第一次上传 GitHub | [`UPLOAD_GUIDE_上传说明.md`](UPLOAD_GUIDE_上传说明.md) | 网页拖拽与 GitHub Desktop 两种方法 |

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

## 真实性与隐私

- 机械部分是自主概念设计与前期工程计算，不代表企业量产项目、完整 CAD、有限元、样机或测试经历。
- 数据部分全部使用程序生成的模拟数据，不代表任何真实企业；模型仅用于方法展示和风险排序。
- 公开仓库只保留姓名和联系邮箱，不放手机号、身份证、住址、密码、令牌或企业内部数据。
- 联系邮箱：`hwwhll123@gmail.com`

