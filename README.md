# 魏来平 · 机器学习学习记录

从手写数字分类开始，逐步学习数据表示、评价指标、错误分析与模型原理；目前把这些基础带到信用风险数据审计中。

**当前主线：CreditRisk Lab 的 Data Audit。** 已检查缺失模式和信用额度使用率的极端右尾，下一步仍需整理审计结论，再决定清洗规则。模型理论方面，SVM 主线已做闭卷复述，逻辑回归的打分、损失和正则化链条仍需补齐。

这是一份持续学习记录。实验能运行、概念已接触和本人能够独立复述，分别记录。最近整理：**2026-09-19**。

## 学到哪里了

| 模块 | 当前状态 | 可查看的材料 |
|---|---|---|
| 手写数字识别 | 已完成固定配置分类与误分类样本定位；本次重新运行核对 | [案例、代码与结果](experiments/digits/README.md) |
| House Prices | 已进行数据结构、target/ID 分离、类型和缺失值初查；尚未训练回归模型 | [数据入门练习](experiments/house-prices/README.md) |
| CreditRisk Lab | 当前实践主线：15 万行数据的缺失与异常结构审计；尚未进入清洗和建模 | [审计记录与复算](experiments/credit-risk/README.md) |
| SVM / Logistic Regression | SVM 几何、软间隔、hinge loss、核与 gamma 已做主线复述；LR 有明确待补点 | [理论进度与自测](notes/svm-and-logistic-regression.md) |

[完整进度与下次入口](PROGRESS.md) · [Python 对象与 shape](notes/python-and-shapes.md) · [评价指标与错误分析](notes/metrics-and-error-analysis.md) · [来源和 AI 协作](sources/README.md) · [本次复现范围](docs/reproduction.md)

## 一个已经跑通的例子

`load_digits` 的 8×8 图片展开为 64 维向量，按原顺序划分 898 个训练样本和 899 个测试样本。固定使用 `SVC(gamma=0.001)`，本次重算 **871/899 正确，Accuracy 为 96.89%**；其中 **5 张真实为 3 的图片被预测为 8**。

![固定配置下的数字分类混淆矩阵](assets/digits-confusion-matrix.png)

学习重点从“准确率是多少”继续到“错在哪一类、是哪几个样本、怎样提出待检验的解释”。结果仅对应这一次固定划分，不能表示已完成模型调优或生产部署。

## 当前实践：信用风险数据审计

对 `Give Me Some Credit` 的本地训练表重新核算：150,000 行、12 列；`MonthlyIncome` 缺失 29,731 条，约 19.82%。信用额度使用率超过 1 的记录有 3,321 条，但超过 1,000 的仅 172 条。后续处理必须区分一般超额使用和极端尾部，不能直接把所有大于 1 的值删除。

这里只输出汇总统计，保留原始数据不变。当前没有信用评分模型、AUC 成绩或业务部署。

## 快速复现

Python 3.12；从本仓库根目录执行：

```shell
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python experiments/digits/run.py
```

Digits 随 scikit-learn 提供，无需额外下载客户数据。房价与信用数据需从[来源页](sources/README.md)自行合法获取，使用本地文件路径运行：

```shell
python experiments/house-prices/audit.py --data "本地房价训练表/train.csv"
python experiments/credit-risk/audit.py --data "本地信用训练表/cs-training.csv"
```

默认输出进入被 Git 忽略的 `.local/`。`results/` 保存本次实际复算的汇总快照；未公开原始 Kaggle 表、私人会话、课堂课件和未整理的个人笔记。

## 我的参与

我在本地跟随案例编写、运行和解释代码，通过提问、复述和错误纠正推进学习。ChatGPT / Codex 参与讲解、纠错和笔记辅助；本仓库的可移植入口、文档整理及本次验证由 Codex 辅助完成。整理结果不作为本人独立完成全部工程代码的证明。

已经完成的数模研究另见[数据分析与策略建模作品集](https://github.com/lpwei-quant/modeling-analytics-portfolio)。
