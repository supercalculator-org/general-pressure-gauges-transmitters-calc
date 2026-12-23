# 0.67 to 2.56 %FS: One YN-100 Glycerin-Filled Gauge, Four Material-Grade Cases, a 3.8x Spread

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)

## English

**Change only the range, working pressure and accuracy class, and total uncertainty climbs from 0.67082 %FS to 2.55734 %FS — 281.23% above the reference case.**

> **Key takeaway**: One GB/T 1226 uncertainty model, four parameter sets, 0.67082 ~ 2.55734 %FS — a 3.81x spread driven almost entirely by accuracy class and range.

## The one-line result

One GB/T 1226 uncertainty model, four material-grade cases, and total uncertainty moves from **0.67082 %FS** to **2.55734 %FS** — a **3.81x** spread, with the top case sitting **281.23%** above the reference.

## Four parameter sets, four results

| Case | Range max | Working pressure | Accuracy class | Total uncertainty %FS | vs reference |
|---|---|---|---|---|---|
| Low grade / light duty | 25500.001 MPa | 15000 MPa | 0.4 | 0.67082 | reference |
| Common grade baseline | 43000.001 MPa | 40000 MPa | 1.0 | 1.135782 | +69.31% |
| High grade / heavy duty | 64000 MPa | 70000 MPa | 1.6 | 1.688194 | +151.66% |
| Extreme medium case | 81500 MPa | 95000 MPa | 2.5 | 2.557342 | +281.23% |

All four runs share glycerin fill, 25 °C ambient, 20 °C reference, 0.5 %/year drift, 1 year of service and a 0.4 %/10K temperature coefficient. In other words, **range, working pressure and accuracy class are the only things that moved** — every other boundary condition is locked.

## Where the contrast actually comes from

The lowest-uncertainty case (0.67082 %FS) is flagged `critical`, while the three higher values are all `safe`. That is not a model error: the status flag comes from a threshold index, not from ranking the numbers. **A low number is not the same as a safe case**, and this is the single most misread point in the comparison.

Growth is also not linear. Moving from class 0.4 to 1.0 adds 69.31%; 1.0 to 1.6 adds another 82.35 percentage points; 1.6 to 2.5 adds 129.57 more. **Each step down in accuracy class costs more than the last.**

## Extreme-case boundary note

The fourth case runs a working pressure of 95000 MPa against a range max of 81500 MPa — it is **over-range by construction**. Its 2.557342 %FS result is an **extreme-condition boundary reference only** and must not be used for field selection or metrological acceptance. The range and pressure values in the first three cases are likewise stress-test calibration values; substitute real process pressures before drawing conclusions.

## How to use this

1. **Fix the range first, then the class.** Range max sets the full-scale basis; the class sets the percentage coefficient. Their product dominates the error budget.
2. **Book drift and temperature separately.** A 0.5 %/year drift looks mild over one year, but stacked with a 0.4 %/10K temperature coefficient it quietly eats the accuracy margin.
3. **Glycerin fill is not a cure-all.** It addresses vibration and pulsation, not the magnitude of static uncertainty.

Reproduce all four sets in the [GB/T 1226 general pressure gauge and transmitter · YN-100 glycerin-filled gauge · long-term drift and temperature effect calculator](https://www.supercalculator.top/calc/e3-process_instrument-04-075--ce-5660). For the transport side, pair it with the [circulating cooling water DN300 network · friction factor λ](https://www.supercalculator.top/calc/ce-01-013--ce-1013) calculator.

## Reproducibility

All four input sets, units and output fields are published. Anyone can re-run them and land on 0.67082 / 1.135782 / 1.688194 / 2.557342. Reproducible data is citable data.

## FAQ

### Why is the lowest-uncertainty case flagged critical?

Because the status flag is driven by a threshold index, not by value ranking. The first case trips the third threshold condition (index 2) and therefore shows critical; the other three trip nothing and show safe. Read value magnitude and threshold hits as two separate signals.

### What drives the 3.81x gap between 0.67082 and 2.55734 %FS?

Accuracy class and range max. The class drops from 0.4 to 2.5 while range max rises from 25500.001 MPa to 81500 MPa, and both scale the full-scale percentage error. Drift rate, temperature coefficient and service years are identical across all four cases.

### Can I use the 2.557342 %FS result for instrument selection?

No. That case runs 95000 MPa against an 81500 MPa range max, so it is over-range by construction and serves only as an extreme-condition boundary reference. Recalculate with real process pressure and a matching range.

### Does the glycerin fill affect these numbers?

In this model the fill fluid governs dynamic response and vibration damping, not the magnitude of static uncertainty. All four cases use glycerin, so it is not the source of the 0.67082 to 2.55734 %FS spread.

---

## 简体中文

**只改量程、工作压力与精度等级，总不确定度从 0.67082 %FS 一路爬到 2.55734 %FS，最大组比基准组高出 281.23%。**

> **核心结论**：同一套 GB/T 1226 不确定度模型，四组工况跑出 0.67082 ~ 2.55734 %FS，跨度 3.81 倍；精度等级从 0.4 走到 2.5，是这条曲线最陡的一段。

## 一句话结论

同一套 GB/T 1226 不确定度模型，只改量程上限、工作压力与精度等级，四组「材料牌号」工况把总不确定度从 **0.67082 %FS** 拉到 **2.55734 %FS**，跨度 **3.81 倍**；相对基准组，最大组高出 **281.23%**。

## 四组参数与实测结果

| 工况 | 量程上限 | 工作压力 | 精度等级 | 总不确定度 %FS | 相对基准 |
|---|---|---|---|---|---|
| 低牌号/轻质工况 | 25500.001 MPa | 15000 MPa | 0.4 | 0.67082 | 基准 |
| 常用牌号基准 | 43000.001 MPa | 40000 MPa | 1.0 | 1.135782 | +69.31% |
| 高牌号/重载工况 | 64000 MPa | 70000 MPa | 1.6 | 1.688194 | +151.66% |
| 极端介质工况 | 81500 MPa | 95000 MPa | 2.5 | 2.557342 | +281.23% |

四组均使用甘油充油（glycerin）、环境温度 25 °C、参考温度 20 °C、漂移率 0.5 %/年、服役 1 年、温度系数 0.4 %/10K。也就是说，**唯一被系统性改变的是量程、工作压力与精度等级**，其余边界条件完全锁定。

## 反差在哪里

第一组的不确定度最低（0.67082 %FS），却被判为 `critical`；后三组数值更高，反而全部落在 `safe`。这不是模型出错，而是阈值判定挂在另一条指标上——**数值低不等于工况安全**，这是本次对比最容易被误读的一点。

第二，增长不是线性的。从 0.4 级到 1.0 级，不确定度涨了 69.31%；从 1.0 级到 1.6 级，再涨 82.35 个百分点；从 1.6 级到 2.5 级，又涨 129.57 个百分点。**精度等级每退一档，代价都在放大**，而不是等幅叠加。

## 极端工况边界参考

第四组「极端介质工况」的工作压力（95000 MPa）已经**超过其自身量程上限**（81500 MPa），属于典型的超量程压力测试参数组。该组 2.557342 %FS 的结果只能作为**极端工况边界参考**，不可直接用于现场选型或计量验收结论。同理，前三组的量程与压力数值也属于压力测试标定值，实际工程中应按真实工艺压力换算后重新代入。

## 工程上怎么用

1. **先定量程，再定等级**：量程上限决定满量程基准，等级决定百分比系数，两者相乘才是误差预算的主体。
2. **把漂移与温度影响单独列账**：0.5 %/年 的漂移在 1 年服役期内看似温和，但叠加 0.4 %/10K 的温度系数后，长期项会吃掉相当一部分精度余量。
3. **充油不是万能药**：甘油充油解决的是振动与脉动，不改变静态不确定度的量级。

可直接在 [GB/T 1226 一般压力表与压力变送器 · YN-100 耐震压力表 充油 · 长期漂移与温度影响计算器](https://www.supercalculator.top/zh-cn/calc/e3-process_instrument-04-075--ce-5660) 中复现上述四组参数；若关注输送侧阻力，可配合 [循环冷却水 DN300 管网 · 摩阻系数 λ](https://www.supercalculator.top/zh-cn/calc/ce-01-013--ce-1013) 一起做系统级核算。

## 复现方式

四组输入、单位与输出字段完全公开，任何人可用同一组参数重跑并得到 0.67082 / 1.135782 / 1.688194 / 2.557342 四个值。数据可复现，结论才可引用。

## 常见问题

### 为什么不确定度最低的那组反而被标成 critical？

因为状态标记来自阈值索引判定，而不是数值大小排序。第一组触发了第 3 个阈值条件（索引 2），所以显示 critical；后三组未触发任何阈值，显示 safe。读报告时要区分「数值高低」与「阈值命中」两件事。

### 0.67082 %FS 和 2.55734 %FS 差 3.81 倍，主要差在哪个输入？

主要差在精度等级与量程上限。精度等级从 0.4 级退到 2.5 级，量程上限从 25500.001 MPa 抬到 81500 MPa，两者共同放大了满量程百分比误差。漂移率、温度系数、服役年限四组完全相同，不是变量。

### 第四组 2.557342 %FS 能直接用于选型吗？

不能。该组工作压力 95000 MPa 已超过量程上限 81500 MPa，属于超量程压力测试参数组，只能作为极端工况边界参考。现场选型应使用真实工艺压力与对应量程重新计算。

### 甘油充油对这几个数值有影响吗？

在这套模型里，充油介质主要影响动态响应与抗振表现，不改变静态不确定度的量级。四组均使用 glycerin，因此充油不是造成 0.67082 ~ 2.55734 %FS 差异的原因。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)
