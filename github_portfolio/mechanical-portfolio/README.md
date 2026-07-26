# Mechanical Design / Intelligent Equipment Portfolio

## 项目一：两级齿轮减速器概念设计

面向小型输送设备，输入为 1.5 kW、1440 r/min，总传动比 12.5。项目完成：

- 两级传动比分配；
- 齿数与模数初选；
- 各轴转速、转矩和齿轮啮合力计算；
- 轴径概算与概念尺寸选择。

代表性结果：输出转速约 115.2 r/min，输出转矩约 114.6 N·m，概念轴径为 20/25/35 mm。

## 项目二：2 kg 工件气动平行夹爪

面向自动上下料，输入为 0.5 MPa 气源、2 kg 工件、摩擦系数 0.30、安全系数 2.5。项目完成：

- 摩擦夹持需求拆解；
- 气缸初选与单爪夹紧力计算；
- 6061-T6 铝合金夹指简化悬臂梁校核；
- 导向、限位、到位检测和失压保护风险清单。

代表性结果：单爪最低法向力 81.8 N，可用夹紧力 170.9 N，最大弯曲应力 28.5 MPa，端部挠度 0.147 mm。

## 代码

- `gear_reducer_calculator.py`：传动比、转矩、齿轮力和轴径概算；
- `pneumatic_gripper_calculator.py`：夹紧力、气缸推力和夹指梁校核。

```bash
python gear_reducer_calculator.py
python pneumatic_gripper_calculator.py
```

## 诚实边界

当前作品集不声称完成完整 CAD 装配、工程图、齿面/齿根疲劳、轴承寿命、气路动态分析、样机、寿命测试或生产验证。后续补强顺序：SolidWorks 装配与工程图、完整强度/寿命校核、一个低成本夹爪样机。
