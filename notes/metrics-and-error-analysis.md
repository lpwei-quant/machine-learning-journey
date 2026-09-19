# 从准确率到错误分析

已有学习路线是：整体准确率 → 混淆矩阵 → 高频误分类方向 → Boolean Mask → 原始图片 → 待检验假设。

Accuracy 是当前测试集上正确预测的比例。它不能单独回答每类如何出错。scikit-learn 的混淆矩阵以真实标签为行、预测标签为列；`cm[3,8]=5` 表示 5 张真实为 3 的图片被预测成 8。

混淆矩阵保留计数，不能恢复样本身份。要回到配对的 `X_test`、`y_test`、`y_pred`：

```python
mask = (y_test == 3) & (y_pred == 8)
errors = X_test[mask]
```

## Precision、Recall 和 F1

先指定正类，再定义 TP、FP、FN、TN。以一种数字类别作正类时，也可用“一类对其余类别”的视角理解。

$$
P=\frac{TP}{TP+FP},\qquad R=\frac{TP}{TP+FN},\qquad F_1=\frac{2PR}{P+R}.
$$

Precision 关注预测为正的集合；Recall 关注真实为正的集合。评价数据上的比例不自动等于单个未来样本的概率。分母为零时须说明计算约定，公开程序使用 `zero_division=0`。

对正数 P、R，`min(P,R) ≤ F1 ≤ max(P,R)`。F1 易受较小值影响，但不会小于两者最小值。原先用并联电阻作类比时漏掉系数 2，已在进度记录中纠正。

## 观察、假设、验证

“几张误分类图片左上部更密集”是视觉观察产生的假设。要讨论它是否解释错误，需要定义可计算特征，并与正确识别的同类样本作有设计的比较。目前没有完成这个检验，也没有证明因果关系。

现有测试集已参与错误分析；后续若据此改模型，需要新的验证与最终评估安排，不能反复选择该测试集上得分最高的参数后再声称无偏泛化成绩。

资料：[官方 Digits 示例](https://scikit-learn.org/stable/auto_examples/classification/plot_digits_classification.html)。本页记录已学方法及必要纠错，不是新增实验成绩。
