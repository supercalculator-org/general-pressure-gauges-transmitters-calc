---
name: 0-67-to-2-56-fs-one-yn-100-glycerin-filled-gauge-four-material-grade-cases-a-3
description: 'Data comparison report: 0.67 to 2.56 %FS: One YN-100 Glycerin-Filled Gauge, Four Material-Grade Cases, a 3.8x Spread. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0.67 to 2.56 %FS: One YN-100 Glycerin-Filled Gauge, Four Material-Grade Cases, a 3.8x Spread'
  - 'pressure gauge uncertainty'
  - 'GB/T 1226'
  - 'YN-100 vibration-resistant gauge'
  - 'long-term drift'
  - 'temperature effect'
  - 'e3-process_instrument-04-075--ce-5660'
  - 'ce-01-013--ce-1013'
---

# 0.67 to 2.56 %FS: One YN-100 Glycerin-Filled Gauge, Four Material-Grade Cases, a 3.8x Spread

[![Domain](https://img.shields.io/badge/domain-Chemical-%26-Piping-Engineering-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CE-01-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Change only the range, working pressure and accuracy class, and total uncertainty climbs from 0.67082 %FS to 2.55734 %FS — 281.23% above the reference case.

Domain: **Chemical & Piping Engineering / 化工与管道** (`CE`), sub-category `CE-01` (Fluid Transport & Pipe Sizing). Article `TRD-00371`, key `ce-01-material-grade-pressure-gauge-uncertainty-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `CE-5660` — GB/T 1226 General Pressure Gauges & Transmitters — YN-100 Shock-Resistant Filled Gauge: Long-Term Drift ±%/yr and Temperature Effect

- Slug: `e3-process_instrument-04-075--ce-5660` · Site: https://www.supercalculator.top/calc/e3-process_instrument-04-075--ce-5660 · Standard: `EXT3-GBT1226`
- Source: `src/e3-process_instrument-04-075--ce-5660.js` / `src/e3-process_instrument-04-075--ce-5660.py`
- Inputs:
  - `range_max` (number, default `1.6`, unit `MPa`, allowed: MPa / kPa / bar / psi / kgf/cm2)
  - `operating_pressure` (number, default `0.8`, unit `MPa`, allowed: MPa / kPa / bar / psi / kgf/cm2)
  - `ambient_temp` (number, default `25`, unit `°C`, allowed: °C / K / °F)
  - `ref_temp` (number, default `20`, unit `°C`, allowed: °C / K / °F)
  - `accuracy_class` (select, default `1.6`, unit `%FS`, allowed: %FS)
  - `drift_rate` (number, default `0.5`, unit `%/年`, allowed: %/年 / %/a)
  - `service_years` (number, default `1`, unit `年`, allowed: 年 / a)
  - `temp_coeff` (number, default `0.4`, unit `%/10K`, allowed: %/10K / %/10℃)
  - `fill_fluid` (select, default `glycerin`, unit `-`, allowed: -)
- Outputs:
  - `total_uncertainty_pct` (unit `%FS`, precision 3, PRIMARY)
  - `total_uncertainty_mpa` (unit `MPa`, precision 5)
  - `drift_contribution_pct` (unit `%FS`, precision 3)
  - `temp_contribution_pct` (unit `%FS`, precision 3)
  - `base_contribution_pct` (unit `%FS`, precision 3)
  - `error_ratio` (unit `1`, precision 3)
  - `pressure_ratio_pct` (unit `%`, precision 2)
  - `safety_margin_pct` (unit `%`, precision 2)
  - `temperature_deviation_c` (unit `K`, precision 2)
  - `drift_accumulated_pct` (unit `%FS`, precision 3)

### `CE-1013` — Circulating Cooling Water DN300 Network · Friction Factor λ — Online Calculator

- Slug: `ce-01-013--ce-1013` · Site: https://www.supercalculator.top/calc/ce-01-013--ce-1013 · Standard: `AUTH-CE-HGT20570`
- Source: `src/ce-01-013--ce-1013.js` / `src/ce-01-013--ce-1013.py`
- Inputs:
  - `flow_rate` (number, default `450`, unit `m3/h`, allowed: m3/h / m3/min / m3/s / L/s / L/min / GPM)
  - `pipe_id` (number, default `300`, unit `mm`, allowed: mm / cm / m / in / ft)
  - `roughness` (number, default `0.15`, unit `mm`, allowed: mm / um / m / in)
  - `density` (number, default `995.7`, unit `kg/m3`, allowed: kg/m3 / g/cm3 / lb/ft3)
  - `viscosity` (number, default `0.8`, unit `mPa.s`, allowed: mPa.s / Pa.s / cP / P)
  - `pipe_length` (number, default `120`, unit `m`, allowed: m / km / ft / in)
  - `fitting_k` (number, default `5`, unit `empty`, allowed: empty)
- Outputs:
  - `velocity` (unit `m/s`, precision 3)
  - `reynolds` (unit `empty`, precision 0)
  - `friction_factor` (unit `empty`, precision 5, PRIMARY)
  - `relative_roughness` (unit `empty`, precision 6)
  - `head_loss_major` (unit `m`, precision 3)
  - `head_loss_minor` (unit `m`, precision 3)
  - `head_loss_total` (unit `m`, precision 3)
  - `pressure_drop` (unit `kPa`, precision 2)
  - `hydraulic_power` (unit `kW`, precision 3)

## When to use

- Answering quantitative questions in Chemical & Piping Engineering / Fluid Transport & Pipe Sizing, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e3-process_instrument-04-075--ce-5660.js"); console.log(calculate({"range_max":1.6,"operating_pressure":0.8,"ambient_temp":25,"ref_temp":20,"accuracy_class":"1.6","drift_rate":0.5,"service_years":1,"temp_coeff":0.4,"fill_fluid":"glycerin"}, {"range_max":"MPa","operating_pressure":"MPa","ambient_temp":"°C","ref_temp":"°C","accuracy_class":"%FS","drift_rate":"%/年","service_years":"年","temp_coeff":"%/10K"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e3-process_instrument-04-075--ce-5660.py'); print(m['calculate']({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
