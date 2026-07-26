# 数据分析实习作品集

两个项目均为可复现的模拟数据作品集，不代表任何真实企业。

## 项目

1. `01_ecommerce_growth_retention/`：电商增长与用户留存分析
2. `02_equipment_failure_maintenance/`：设备故障风险与运维分析

每个项目包含：

- `analysis.ipynb`：已执行 Notebook；
- `data/`：项目数据；
- `sql/`：SQL 指标查询（电商项目）；
- `outputs/`：CSV 指标表和图表；
- `README.md`：项目定位、技术栈和运行方式。
- `reports/`：对应的中文分析报告，可作为面试前复盘材料。

## 运行

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

进入任一项目目录，在 Jupyter 中打开 `analysis.ipynb` 并从头运行。Notebook 使用当前目录下的 `data/` 和 `outputs/`。

## 面试前检查

- 能解释每张表的粒度、主键、分母和时间窗口；
- 能说明为什么使用去重用户、逻辑回归和未来 7 天标签；
- 能指出模拟数据、相关性、模型阈值和时间切分验证的局限；
- 两个项目在简历中都保留“个人作品集｜模拟数据”。
