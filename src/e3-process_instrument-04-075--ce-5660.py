# Auto-exported from items_workspaces/CE-5660.json -> implementation.python_code
# Calculator CE-5660 | slug e3-process_instrument-04-075--ce-5660 | https://www.supercalculator.top/calc/e3-process_instrument-04-075--ce-5660
# Standard ref: EXT3-GBT1226
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def num(v, d):
        try:
            if isinstance(v, bool):
                return d
            if isinstance(v, (int, float)) and math.isfinite(v):
                return float(v)
        except Exception:
            pass
        return d

    P_FACTOR = {'MPa': 1.0, 'kPa': 0.001, 'bar': 0.1, 'psi': 0.006894757293168361, 'kgf/cm2': 0.0980665}

    def to_mpa(v, unit):
        return v * P_FACTOR.get(unit, 1.0)

    def to_c(v, unit):
        if unit == 'K':
            return v - 273.15
        if unit in ('°F', 'F'):
            return (v - 32.0) * 5.0 / 9.0
        return v

    range_max = max(to_mpa(num(inp.get('range_max'), 1.6), u.get('range_max', 'MPa')), 1e-9)
    op_p = max(to_mpa(num(inp.get('operating_pressure'), 0.8), u.get('operating_pressure', 'MPa')), 0.0)
    t_amb = to_c(num(inp.get('ambient_temp'), 25.0), u.get('ambient_temp', '°C'))
    t_ref = to_c(num(inp.get('ref_temp'), 20.0), u.get('ref_temp', '°C'))

    acc_raw = inp.get('accuracy_class', 1.6)
    try:
        acc_class = float(acc_raw)
    except (TypeError, ValueError):
        acc_class = 1.6
    acc_class = max(acc_class, 0.01)

    drift_rate = max(num(inp.get('drift_rate'), 0.5), 0.0)
    years = max(num(inp.get('service_years'), 1.0), 0.0)
    temp_coeff = max(num(inp.get('temp_coeff'), 0.4), 0.0)

    FILL_FACTOR = {'glycerin': 1.0, 'silicone': 0.85, 'fluorocarbon': 0.7}
    fill_factor = FILL_FACTOR.get(inp.get('fill_fluid', 'glycerin'), 1.0)
    temp_coeff_eff = temp_coeff * fill_factor

    d_t = abs(t_amb - t_ref)
    temp_err = temp_coeff_eff * d_t / 10.0
    drift_err = drift_rate * years
    base_err = acc_class
    total_pct = math.sqrt(base_err * base_err + temp_err * temp_err + drift_err * drift_err)
    total_mpa = total_pct * range_max / 100.0
    ratio = total_pct / base_err
    pressure_ratio = op_p / range_max * 100.0
    margin = (1.0 - ratio) * 100.0

    status = 'safe'
    idx = 0
    if ratio > 1.6:
        status = 'critical'
        idx = 2
    elif ratio > 1.2:
        status = 'warning'
        idx = 1

    steps = [
        {'step_no': 1, 'key': 'unit_normalization', 'formula': 'P_SI = P × f_unit ; T_SI = (T − 32) × 5/9', 'substituted': 'range_max=' + format(range_max, '.4f') + ' MPa, op=' + format(op_p, '.4f') + ' MPa, T=' + format(t_amb, '.2f') + ' °C', 'value': range_max, 'unit': 'MPa'},
        {'step_no': 2, 'key': 'temperature_deviation', 'formula': 'ΔT = |T_amb − T_ref|', 'substituted': '|' + format(t_amb, '.2f') + ' − ' + format(t_ref, '.2f') + '|', 'value': d_t, 'unit': 'K'},
        {'step_no': 3, 'key': 'temp_contribution', 'formula': 'e_T = k_T × ΔT / 10 × f_fill', 'substituted': format(temp_coeff, '.3f') + ' × ' + format(d_t, '.2f') + ' / 10 × ' + format(fill_factor, '.2f'), 'value': temp_err, 'unit': '%FS'},
        {'step_no': 4, 'key': 'drift_contribution', 'formula': 'e_D = r_drift × N', 'substituted': format(drift_rate, '.3f') + ' × ' + format(years, '.2f'), 'value': drift_err, 'unit': '%FS'},
        {'step_no': 5, 'key': 'rss_combination', 'formula': 'U = √(a² + e_T² + e_D²)', 'substituted': '√(' + format(base_err, '.3f') + '² + ' + format(temp_err, '.4f') + '² + ' + format(drift_err, '.4f') + '²)', 'value': total_pct, 'unit': '%FS'},
        {'step_no': 6, 'key': 'absolute_error', 'formula': 'ΔP = U × FS / 100', 'substituted': format(total_pct, '.4f') + ' × ' + format(range_max, '.4f') + ' / 100', 'value': total_mpa, 'unit': 'MPa'},
        {'step_no': 7, 'key': 'threshold_ratio', 'formula': 'k = U / a', 'substituted': format(total_pct, '.4f') + ' / ' + format(base_err, '.3f'), 'value': ratio, 'unit': '1'}
    ]

    return {
        'outputs': {
            'total_uncertainty_pct': total_pct,
            'total_uncertainty_mpa': total_mpa,
            'drift_contribution_pct': drift_err,
            'temp_contribution_pct': temp_err,
            'base_contribution_pct': base_err,
            'error_ratio': ratio,
            'pressure_ratio_pct': pressure_ratio,
            'safety_margin_pct': margin,
            'temperature_deviation_c': d_t,
            'drift_accumulated_pct': drift_err
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'range_max': 1.6, 'operating_pressure': 0.8, 'ambient_temp': 25, 'ref_temp': 20, 'accuracy_class': '1.6', 'drift_rate': 0.5, 'service_years': 1, 'temp_coeff': 0.4, 'fill_fluid': 'glycerin'}, {'range_max': 'MPa', 'operating_pressure': 'MPa', 'ambient_temp': '°C', 'ref_temp': '°C', 'accuracy_class': '%FS', 'drift_rate': '%/年', 'service_years': '年', 'temp_coeff': '%/10K'}), ensure_ascii=False, indent=2))
