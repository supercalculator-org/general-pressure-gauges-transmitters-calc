**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.67 to 2.56 %FS: One YN-100 Glycerin-Filled Gauge, Four Material-Grade Cases, a 3.8x Spread

[![Domain](https://img.shields.io/badge/domain-Chemical-%26-Piping-Engineering-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CE-01-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**Change only the range, working pressure and accuracy class, and total uncertainty climbs from 0.67082 %FS to 2.55734 %FS — 281.23% above the reference case.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Chemical & Piping Engineering / 化工与管道 (`CE`) |
| Sub-category | Fluid Transport & Pipe Sizing / 流体输送与管径 (`CE-01`) |
| Calculators | 2 |
| Article ID | `TRD-00371` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> One GB/T 1226 uncertainty model, four parameter sets, 0.67082 ~ 2.55734 %FS — a 3.81x spread driven almost entirely by accuracy class and range.

### Questions answered in the full report

- **Why is the lowest-uncertainty case flagged critical?**
- **What drives the 3.81x gap between 0.67082 and 2.55734 %FS?**
- **Can I use the 2.557342 %FS result for instrument selection?**
- **Does the glycerin fill affect these numbers?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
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

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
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

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `e3-process_instrument-04-075--ce-5660` | — |
| `ce-01-013--ce-1013` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[GB/T 1226 General Pressure Gauges & Transmitters — YN-100 Shock-Resistant Filled Gauge: Long-Term Drift ±%/yr and Temperature Effect](https://www.supercalculator.top/calc/e3-process_instrument-04-075--ce-5660)** — `CE-5660` / `e3-process_instrument-04-075--ce-5660`
  - Inputs: range_max (MPa), operating_pressure (MPa), ambient_temp (°C), ref_temp (°C), accuracy_class (%FS), drift_rate (%/年), service_years (年), temp_coeff (%/10K), fill_fluid (-)
  - Outputs: total_uncertainty_pct (%FS), total_uncertainty_mpa (MPa), drift_contribution_pct (%FS), temp_contribution_pct (%FS), base_contribution_pct (%FS), error_ratio (1), pressure_ratio_pct (%), safety_margin_pct (%), temperature_deviation_c (K), drift_accumulated_pct (%FS)
  - Standard ref: `EXT3-GBT1226` · Source: `src/e3-process_instrument-04-075--ce-5660.js`, `src/e3-process_instrument-04-075--ce-5660.py`
- **[Circulating Cooling Water DN300 Network · Friction Factor λ — Online Calculator](https://www.supercalculator.top/calc/ce-01-013--ce-1013)** — `CE-1013` / `ce-01-013--ce-1013`
  - Inputs: flow_rate (m3/h), pipe_id (mm), roughness (mm), density (kg/m3), viscosity (mPa.s), pipe_length (m), fitting_k (empty)
  - Outputs: velocity (m/s), reynolds (empty), friction_factor (empty), relative_roughness (empty), head_loss_major (m), head_loss_minor (m), head_loss_total (m), pressure_drop (kPa), hydraulic_power (kW)
  - Standard ref: `AUTH-CE-HGT20570` · Source: `src/ce-01-013--ce-1013.js`, `src/ce-01-013--ce-1013.py`

## Repository layout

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

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/e3-process_instrument-04-075--ce-5660.js"); console.log(calculate({"range_max":1.6,"operating_pressure":0.8,"ambient_temp":25,"ref_temp":20,"accuracy_class":"1.6","drift_rate":0.5,"service_years":1,"temp_coeff":0.4,"fill_fluid":"glycerin"}, {"range_max":"MPa","operating_pressure":"MPa","ambient_temp":"°C","ref_temp":"°C","accuracy_class":"%FS","drift_rate":"%/年","service_years":"年","temp_coeff":"%/10K"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/e3-process_instrument-04-075--ce-5660.py'); print(m['calculate']({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
