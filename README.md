# 魏来平 · 机器学习学习笔记

从手写数字分类出发，系统练习数据表示、评价指标、错误分析与模型原理，并把这些方法用到信用风险数据审计中。最近整理：**2026-09-19**。

## 内容

| 模块 | 内容 | 材料 |
|---|---|---|
| 手写数字识别 | SVM 分类、混淆矩阵与误分类样本定位 | [案例、代码与结果](experiments/digits/README.md) |
| House Prices | 数据结构、target / ID 分离、类型与缺失值检查 | [数据检查](experiments/house-prices/README.md) |
| CreditRisk Lab | 15 万行信用数据的缺失模式与极端值结构审计 | [审计记录与复算](experiments/credit-risk/README.md) |
| SVM / Logistic Regression | SVM 几何、软间隔、hinge loss、核函数与 gamma；逻辑回归打分与损失 | [原理笔记](notes/svm-and-logistic-regression.md) |

[学习进度](PROGRESS.md) · [Python 对象与 shape](notes/python-and-shapes.md) · [评价指标与错误分析](notes/metrics-and-error-analysis.md) · [数据来源](sources/README.md) · [复现说明](docs/reproduction.md)

## 例子：Digits 误分类分析

`load_digits` 的 8×8 图片展开为 64 维向量，按原顺序划分 898 个训练样本和 899 个测试样本。`SVC(gamma=0.001)` 在测试集上 **871/899 正确，Accuracy 96.89%**；最集中的错误是 **5 张真实为 3 的图片被预测为 8**。

![数字分类混淆矩阵](assets/digits-confusion-matrix.png)

重点不止于准确率，而是追问错在哪一类、是哪几个样本，并提出可检验的解释。

## 信用风险数据审计

`Give Me Some Credit` 训练表共 150,000 行、12 列：`MonthlyIncome` 缺失 29,731 条（19.82%）；信用额度使用率超过 1 的有 3,321 条，其中超过 1,000 的仅 172 条。清洗时需要区分一般超额使用和极端异常值，不能把所有大于 1 的值一刀切删除。

## 复现

Python 3.12；从仓库根目录执行：

```shell
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python experiments/digits/run.py
```

Digits 随 scikit-learn 提供，无需额外下载。房价与信用数据需从[来源页](sources/README.md)获取，使用本地路径运行：

```shell
python experiments/house-prices/audit.py --data "本地房价训练表/train.csv"
python experiments/credit-risk/audit.py --data "本地信用训练表/cs-training.csv"
```

默认输出写入被 Git 忽略的 `.local/`；`results/` 保存汇总快照。

完整的建模项目见[数据分析与策略建模作品集](https://github.com/lpwei-quant/modeling-analytics-portfolio)与[信用评分卡](https://github.com/lpwei-quant/credit-scorecard)。

<sub>学习过程中使用 ChatGPT / Codex 辅助讲解与纠错。</sub>
