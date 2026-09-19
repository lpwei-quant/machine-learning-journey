# 来源、输入和协作边界

## 数据来源

| 实验 | 获取入口 | 公开范围 |
|---|---|---|
| Digits | [scikit-learn 官方示例](https://scikit-learn.org/stable/auto_examples/classification/plot_digits_classification.html)，使用库内置 `load_digits` | 参数、汇总结果、混淆矩阵和 5 张真实误分类图片 |
| House Prices | [Kaggle 竞赛数据页](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data) | 必需的结构、类型与缺失汇总；不复制原始训练/测试表 |
| CreditRisk Lab | [Give Me Some Credit 数据页](https://www.kaggle.com/competitions/GiveMeSomeCredit/data) | 公开汇总统计；不复制逐行客户记录、原始表和数据字典文件 |

Kaggle 页面可能要求登录和接受数据使用条件。输入哈希见 [input-hashes.json](input-hashes.json)，来自已存在的本地学习文件；本次未重新下载 Kaggle 数据核对字节。不同来源或重新保存的 CSV 若哈希不一致，审计入口会停止，要求先核对版本。

原始数据和外部课程材料的权利归各自权利人。公开学习代码不为第三方原始材料另行授予分发许可。本包没有上传课堂 PDF、聊天导出、私人笔记全文或环境凭据。

## 学习证据

- 本地两份 Digits 学习脚本、房价数据入门脚本。
- 本地 `CreditRisk Lab / 01_data_audit.ipynb` 的已写单元及保存输出。
- 本地第一周、第二周机器学习笔记与 2026-09-18 的信用审计记录。
- 2026-09-19 的 SVM/LR 闭卷复述和纠错记录，仅提炼学习状态，不发布私人对话。

本地原件哈希和整理方式记录在 [provenance.json](provenance.json)。原件保持不变。旧笔记中的历史停点可以早于本仓库当前状态，最新 [PROGRESS.md](../PROGRESS.md) 是统一入口。

## 个人与 AI 的工作

本人参与学习代码的编写运行、问题提出、概念复述、错误分析和学习阶段取舍。ChatGPT / Codex 参与讲解、纠错、示例和笔记辅助；本次可移植脚本、文档、图像导出与验证由 Codex 辅助整理。

整理不是独立能力考试。没有把模型运行成功归为本人独立实现全部算法，也没有把尚未训练的房价或信用模型包装成完工项目。
