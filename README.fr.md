[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0,67 à 2,56 %FS : un même manomètre YN-100 à bain de glycérine, quatre nuances de matériau, un écart de 3,8x

[![Domain](https://img.shields.io/badge/domain-Chemical-%26-Piping-Engineering-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CE-01-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**En ne changeant que l'étendue, la pression de service et la classe de précision, l'incertitude totale passe de 0,67082 %FS à 2,55734 %FS, soit +281,23 % par rapport au cas de référence.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Chemical & Piping Engineering / 化工与管道 (`CE`) |
| Sous-catégorie | Fluid Transport & Pipe Sizing / 流体输送与管径 (`CE-01`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00371` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Un seul modèle d'incertitude GB/T 1226, quatre jeux de paramètres : 0,67082 ~ 2,55734 %FS, un écart de 3,81x porté presque entièrement par la classe de précision et l'étendue.

### Questions traitées dans le rapport complet

- **Pourquoi le cas à plus faible incertitude est-il marqué critical ?**
- **Qu'est-ce qui explique l'écart de 3,81x entre 0,67082 et 2,55734 %FS ?**
- **Puis-je utiliser 2,557342 %FS pour choisir un instrument ?**
- **Le remplissage à la glycérine influence-t-il ces valeurs ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e3-process_instrument-04-075--ce-5660` | — |
| `ce-01-013--ce-1013` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[GB/T 1226 Manomètres et transmetteurs de pression généraux — YN-100 antichoc rempli : dérive à long terme ±%/an et effet de la température](https://www.supercalculator.top/fr/calc/e3-process_instrument-04-075--ce-5660)** — `CE-5660` / `e3-process_instrument-04-075--ce-5660`
  - Entrées: range_max (MPa), operating_pressure (MPa), ambient_temp (°C), ref_temp (°C), accuracy_class (%FS), drift_rate (%/年), service_years (年), temp_coeff (%/10K), fill_fluid (-)
  - Sorties: total_uncertainty_pct (%FS), total_uncertainty_mpa (MPa), drift_contribution_pct (%FS), temp_contribution_pct (%FS), base_contribution_pct (%FS), error_ratio (1), pressure_ratio_pct (%), safety_margin_pct (%), temperature_deviation_c (K), drift_accumulated_pct (%FS)
  - Référence normative: `EXT3-GBT1226` · Source: `src/e3-process_instrument-04-075--ce-5660.js`, `src/e3-process_instrument-04-075--ce-5660.py`
- **[Réseau DN300 d'eau de refroidissement en circulation · Coefficient de frottement λ — Calculateur en ligne](https://www.supercalculator.top/fr/calc/ce-01-013--ce-1013)** — `CE-1013` / `ce-01-013--ce-1013`
  - Entrées: flow_rate (m3/h), pipe_id (mm), roughness (mm), density (kg/m3), viscosity (mPa.s), pipe_length (m), fitting_k (empty)
  - Sorties: velocity (m/s), reynolds (empty), friction_factor (empty), relative_roughness (empty), head_loss_major (m), head_loss_minor (m), head_loss_total (m), pressure_drop (kPa), hydraulic_power (kW)
  - Référence normative: `AUTH-CE-HGT20570` · Source: `src/ce-01-013--ce-1013.js`, `src/ce-01-013--ce-1013.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases](https://www.supercalculator.top/fr/insights/ce-01-material-grade-pressure-gauge-uncertainty-4-cases)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e3-process_instrument-04-075--ce-5660.js"); console.log(calculate({"range_max":1.6,"operating_pressure":0.8,"ambient_temp":25,"ref_temp":20,"accuracy_class":"1.6","drift_rate":0.5,"service_years":1,"temp_coeff":0.4,"fill_fluid":"glycerin"}, {"range_max":"MPa","operating_pressure":"MPa","ambient_temp":"°C","ref_temp":"°C","accuracy_class":"%FS","drift_rate":"%/年","service_years":"年","temp_coeff":"%/10K"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e3-process_instrument-04-075--ce-5660.py'); print(m['calculate']({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
