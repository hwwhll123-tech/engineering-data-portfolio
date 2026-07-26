# 机械设计与智能装备作品集

本目录包含两个自主概念设计与工程计算项目。重点不是证明已经做出量产产品，而是展示从工况输入到方案、计算、工程判断和下一步验证的完整思路。

## 项目一：两级齿轮减速器概念设计

### 设计输入

| 输入 | 数值 |
| --- | --- |
| 应用 | 小型输送设备 |
| 功率 / 输入转速 | 1.5 kW / 1440 r/min |
| 总传动比 | 12.5 |
| 形式 | 两级标准直齿圆柱齿轮 |
| 压力角 / 单级效率 | 20° / 0.96 |

### 已完成与结果

- 分配两级传动比，初选 20/70 齿、模数 2.0 mm 与 21/75 齿、模数 2.5 mm；
- 建立转速—转矩链，得到中间轴 411.4 r/min、输出轴 115.2 r/min、输出转矩 114.6 N·m；
- 计算两级圆周力和径向力，第二级圆周力约 1273.3 N，是轴系受力的主要输入；
- 按纯扭转作轴径概算，得到 13.0/19.5/29.4 mm，并选取概念轴径 20/25/35 mm。

代码：[`gear_reducer_calculator.py`](gear_reducer_calculator.py)  
示例输出：[`outputs/gear_reducer_results.json`](outputs/gear_reducer_results.json)

## 项目二：2 kg 工件气动平行夹爪

### 设计输入

| 输入 | 数值 |
| --- | --- |
| 工件质量 | 2 kg |
| 气源压力 | 0.5 MPa |
| 摩擦系数 / 安全系数 | 0.30 / 2.5 |
| 气缸缸径 / 机械效率 | 32 mm / 85% |
| 夹指 | 6061-T6，80 × 20 × 12 mm |

### 已完成与结果

- 按双指摩擦夹持模型得到单爪最低法向力 81.8 N；
- 32 mm 气缸理论推力 402.1 N，考虑效率并均分后单爪可用力 170.9 N，为最低需求的 2.09 倍；
- 将夹指简化为端部受力悬臂梁，得到最大弯曲应力 28.5 MPa、端部挠度 0.147 mm；
- 识别摩擦系数、偏载、加速度、导向、失压保护和夹持确认等关键风险。

代码：[`pneumatic_gripper_calculator.py`](pneumatic_gripper_calculator.py)  
示例输出：[`outputs/pneumatic_gripper_results.json`](outputs/pneumatic_gripper_results.json)

## 运行

两个脚本均只使用 Python 标准库：

```bash
python gear_reducer_calculator.py
python pneumatic_gripper_calculator.py
```

修改工况示例：

```bash
python gear_reducer_calculator.py --power-kw 2.2 --input-rpm 1450
python pneumatic_gripper_calculator.py --mass-kg 3 --friction 0.25
```

## 诚实边界

- 当前属于概念设计和前期计算，不是企业项目或已定型产品。
- 减速器尚未完成齿面/齿根疲劳、轴疲劳、轴承寿命、键连接、箱体、完整 CAD 与制造图。
- 夹爪尚未完成实际机构、气路动态、偏载、寿命、失压试验、样机与生产验证。
- 后续补强优先级：真实 CAD 装配与工程图 → 完整强度/寿命校核 → 低成本夹爪样机与测试记录。

