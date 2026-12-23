[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.67 到 2.56 %FS：同一塊 YN-100 充油耐震表，四組材料牌號工況把不確定度拉開 3.8 倍

[![Domain](https://img.shields.io/badge/domain-Chemical-%26-Piping-Engineering-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CE-01-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**只改量程、工作壓力與精度等級，總不確定度從 0.67082 %FS 一路爬到 2.55734 %FS，最大組比基準組高出 281.23%。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Chemical & Piping Engineering / 化工与管道 (`CE`) |
| 二級子類 | Fluid Transport & Pipe Sizing / 流体输送与管径 (`CE-01`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00371` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 同一套 GB/T 1226 不確定度模型，四組工況跑出 0.67082 ~ 2.55734 %FS，跨度 3.81 倍；精度等級從 0.4 走到 2.5，是這條曲線最陡的一段。

### 完整報告中的高頻問題

- **為什麼不確定度最低的那組反而被標成 critical？**
- **0.67082 %FS 和 2.55734 %FS 差 3.81 倍，主要差在哪個輸入？**
- **第四組 2.557342 %FS 能直接用於選型嗎？**
- **甘油充油對這幾個數值有影響嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
| --- | --- | --- | ---: | --- | --- |
| `e3-process_instrument-04-075--ce-5660` | `range_max` | number | 1.6 | MPa | MPa, kPa, bar, psi, kgf/cm2 |
| `e3-process_instrument-04-075--ce-5660` | `operating_pressure` | number | 0.8 | MPa | MPa, kPa, bar, psi, kgf/cm2 |
| `e3-process_instrument-04-075--ce-5660` | `ambient_temp` | number | 25 | °C | °C, K, °F |
| `e3-process_instrument-04-075--ce-5660` | `ref_temp` | number | 20 | °C | °C, K, °F |
| `e3-process_instrument-04-075--ce-5660` | `accuracy_class` | select | 1.6 | %FS | %FS |
| `e3-process_instrument-04-075--ce-5660` | `drift_rate` | number | 0.5 | %/年 | %/年, %/a |
| `e3-process_instrument-04-075--ce-5660` | `service_years` | number | 1 | 年 | 年, a |
| `e3-process_instrument-04-075--ce-5660` | `temp_coeff` | number | 0.4 | %/10K | %/10K, %/10℃ |
| `e3-process_instrument-04-075--ce-5660` | `fill_fluid` | select | glycerin | - | - |
| `ce-01-013--ce-1013` | `flow_rate` | number | 450 | m3/h | m3/h, m3/min, m3/s, L/s, L/min, GPM |
| `ce-01-013--ce-1013` | `pipe_id` | number | 300 | mm | mm, cm, m, in, ft |
| `ce-01-013--ce-1013` | `roughness` | number | 0.15 | mm | mm, um, m, in |
| `ce-01-013--ce-1013` | `density` | number | 995.7 | kg/m3 | kg/m3, g/cm3, lb/ft3 |
| `ce-01-013--ce-1013` | `viscosity` | number | 0.8 | mPa.s | mPa.s, Pa.s, cP, P |
| `ce-01-013--ce-1013` | `pipe_length` | number | 120 | m | m, km, ft, in |
| `ce-01-013--ce-1013` | `fitting_k` | number | 5 | empty | empty |

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
| --- | --- | --- | ---: | :---: |
| `e3-process_instrument-04-075--ce-5660` | `total_uncertainty_pct` | %FS | 3 | ✓ |
| `e3-process_instrument-04-075--ce-5660` | `total_uncertainty_mpa` | MPa | 5 |  |
| `e3-process_instrument-04-075--ce-5660` | `drift_contribution_pct` | %FS | 3 |  |
| `e3-process_instrument-04-075--ce-5660` | `temp_contribution_pct` | %FS | 3 |  |
| `e3-process_instrument-04-075--ce-5660` | `base_contribution_pct` | %FS | 3 |  |
| `e3-process_instrument-04-075--ce-5660` | `error_ratio` | 1 | 3 |  |
| `e3-process_instrument-04-075--ce-5660` | `pressure_ratio_pct` | % | 2 |  |
| `e3-process_instrument-04-075--ce-5660` | `safety_margin_pct` | % | 2 |  |
| `e3-process_instrument-04-075--ce-5660` | `temperature_deviation_c` | K | 2 |  |
| `e3-process_instrument-04-075--ce-5660` | `drift_accumulated_pct` | %FS | 3 |  |
| `ce-01-013--ce-1013` | `velocity` | m/s | 3 |  |
| `ce-01-013--ce-1013` | `reynolds` | empty | 0 |  |
| `ce-01-013--ce-1013` | `friction_factor` | empty | 5 | ✓ |
| `ce-01-013--ce-1013` | `relative_roughness` | empty | 6 |  |
| `ce-01-013--ce-1013` | `head_loss_major` | m | 3 |  |
| `ce-01-013--ce-1013` | `head_loss_minor` | m | 3 |  |
| `ce-01-013--ce-1013` | `head_loss_total` | m | 3 |  |
| `ce-01-013--ce-1013` | `pressure_drop` | kPa | 2 |  |
| `ce-01-013--ce-1013` | `hydraulic_power` | kW | 3 |  |

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e3-process_instrument-04-075--ce-5660` | — |
| `ce-01-013--ce-1013` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[GB/T 1226 一般壓力錶與壓力變送器 · YN-100 耐震充油壓力錶長期漂移與溫度影響計算器](https://www.supercalculator.top/zh-tw/calc/e3-process_instrument-04-075--ce-5660)** — `CE-5660` / `e3-process_instrument-04-075--ce-5660`
  - 輸入參數: range_max (MPa), operating_pressure (MPa), ambient_temp (°C), ref_temp (°C), accuracy_class (%FS), drift_rate (%/年), service_years (年), temp_coeff (%/10K), fill_fluid (-)
  - 輸出結果: total_uncertainty_pct (%FS), total_uncertainty_mpa (MPa), drift_contribution_pct (%FS), temp_contribution_pct (%FS), base_contribution_pct (%FS), error_ratio (1), pressure_ratio_pct (%), safety_margin_pct (%), temperature_deviation_c (K), drift_accumulated_pct (%FS)
  - 標準依據: `EXT3-GBT1226` · 原始碼: `src/e3-process_instrument-04-075--ce-5660.js`, `src/e3-process_instrument-04-075--ce-5660.py`
- **[迴圈冷卻水 DN300 管網 · 摩阻係數 λ 線上計算器](https://www.supercalculator.top/zh-tw/calc/ce-01-013--ce-1013)** — `CE-1013` / `ce-01-013--ce-1013`
  - 輸入參數: flow_rate (m3/h), pipe_id (mm), roughness (mm), density (kg/m3), viscosity (mPa.s), pipe_length (m), fitting_k (empty)
  - 輸出結果: velocity (m/s), reynolds (empty), friction_factor (empty), relative_roughness (empty), head_loss_major (m), head_loss_minor (m), head_loss_total (m), pressure_drop (kPa), hydraulic_power (kW)
  - 標準依據: `AUTH-CE-HGT20570` · 原始碼: `src/ce-01-013--ce-1013.js`, `src/ce-01-013--ce-1013.py`

## 儲存庫結構

```text
0-67-to-2-56-fs-one-yn-100-glycerin-filled-gauge-four-material-grade-cases-a-3/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/zh-tw/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e3-process_instrument-04-075--ce-5660.js"); console.log(calculate({"range_max":1.6,"operating_pressure":0.8,"ambient_temp":25,"ref_temp":20,"accuracy_class":"1.6","drift_rate":0.5,"service_years":1,"temp_coeff":0.4,"fill_fluid":"glycerin"}, {"range_max":"MPa","operating_pressure":"MPa","ambient_temp":"°C","ref_temp":"°C","accuracy_class":"%FS","drift_rate":"%/年","service_years":"年","temp_coeff":"%/10K"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e3-process_instrument-04-075--ce-5660.py'); print(m['calculate']({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
