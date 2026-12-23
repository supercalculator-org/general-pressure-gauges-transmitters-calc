[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0.67 から 2.56 %FS へ：同じ YN-100 充油耐震圧力計で、材料グレード4条件が不確かさを3.8倍に広げた

[![Domain](https://img.shields.io/badge/domain-Chemical-%26-Piping-Engineering-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CE-01-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**レンジ・使用圧力・精度階級だけを変えた結果、全不確かさは 0.67082 %FS から 2.55734 %FS へ上昇し、最大条件は基準比 +281.23% に達した。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Chemical & Piping Engineering / 化工与管道 (`CE`) |
| サブカテゴリ | Fluid Transport & Pipe Sizing / 流体输送与管径 (`CE-01`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00371` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 同一の GB/T 1226 不確かさモデルで4条件を走らせると 0.67082 ~ 2.55734 %FS、幅は 3.81 倍。差の主因は精度階級とレンジ上限にある。

### 本レポートで回答するよくある質問

- **なぜ不確かさが最小の条件が critical になるのですか？**
- **0.67082 %FS と 2.55734 %FS の 3.81 倍は何が原因ですか？**
- **2.557342 %FS を機器選定にそのまま使えますか？**
- **グリセリン充油はこの数値に影響しますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e3-process_instrument-04-075--ce-5660` | — |
| `ce-01-013--ce-1013` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[GB/T 1226 一般圧力計・圧力伝送器 — YN-100 耐震充液圧力計：長期ドリフト ±%/年と温度影響](https://www.supercalculator.top/ja/calc/e3-process_instrument-04-075--ce-5660)** — `CE-5660` / `e3-process_instrument-04-075--ce-5660`
  - 入力パラメータ: range_max (MPa), operating_pressure (MPa), ambient_temp (°C), ref_temp (°C), accuracy_class (%FS), drift_rate (%/年), service_years (年), temp_coeff (%/10K), fill_fluid (-)
  - 出力結果: total_uncertainty_pct (%FS), total_uncertainty_mpa (MPa), drift_contribution_pct (%FS), temp_contribution_pct (%FS), base_contribution_pct (%FS), error_ratio (1), pressure_ratio_pct (%), safety_margin_pct (%), temperature_deviation_c (K), drift_accumulated_pct (%FS)
  - 準拠規格: `EXT3-GBT1226` · ソース: `src/e3-process_instrument-04-075--ce-5660.js`, `src/e3-process_instrument-04-075--ce-5660.py`
- **[循環冷却水 DN300 配管網 · 摩擦係数 λ オンライン計算機](https://www.supercalculator.top/ja/calc/ce-01-013--ce-1013)** — `CE-1013` / `ce-01-013--ce-1013`
  - 入力パラメータ: flow_rate (m3/h), pipe_id (mm), roughness (mm), density (kg/m3), viscosity (mPa.s), pipe_length (m), fitting_k (empty)
  - 出力結果: velocity (m/s), reynolds (empty), friction_factor (empty), relative_roughness (empty), head_loss_major (m), head_loss_minor (m), head_loss_total (m), pressure_drop (kPa), hydraulic_power (kW)
  - 準拠規格: `AUTH-CE-HGT20570` · ソース: `src/ce-01-013--ce-1013.js`, `src/ce-01-013--ce-1013.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/ja/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e3-process_instrument-04-075--ce-5660.js"); console.log(calculate({"range_max":1.6,"operating_pressure":0.8,"ambient_temp":25,"ref_temp":20,"accuracy_class":"1.6","drift_rate":0.5,"service_years":1,"temp_coeff":0.4,"fill_fluid":"glycerin"}, {"range_max":"MPa","operating_pressure":"MPa","ambient_temp":"°C","ref_temp":"°C","accuracy_class":"%FS","drift_rate":"%/年","service_years":"年","temp_coeff":"%/10K"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e3-process_instrument-04-075--ce-5660.py'); print(m['calculate']({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
