# 机械与工业数据实习作品集

这是一份面向实习申请的可复现作品集，分为两条投递主线：

- `mechanical-portfolio/`：机械设计、智能装备、制造工程方向；
- `data-portfolio/`：数据分析、BI、设备数据分析、工业数字化方向。

## 真实性声明

- 机械部分是自主概念设计与前期工程计算，不代表企业量产项目、完整 CAD、有限元、样机或测试经历。
- 数据部分全部使用程序生成的模拟数据，不代表任何真实企业；模型结果仅用于展示分析和风险排序方法。

## 建议投递方式

1. 机械岗位：发送机械版简历和机械作品集。
2. 制造业数字化/设备数据岗位：发送数据版简历和数据作品集。
3. 面试前独立运行代码，能解释输入、公式、数据口径、结果、局限和下一步验证。

## 数据项目运行

```bash
cd data-portfolio
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

然后分别进入两个项目目录，打开并运行 `analysis.ipynb`。Notebook 使用当前项目目录下的 `data/` 和 `outputs/`。

## 机械项目运行

```bash
cd mechanical-portfolio
python gear_reducer_calculator.py
python pneumatic_gripper_calculator.py
```

脚本输出的是前期概算结果，不能替代完整设计校核。
