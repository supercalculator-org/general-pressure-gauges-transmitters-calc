/* eslint-disable */
// Auto-exported from items_workspaces/CE-5660.json -> implementation.js_code
// Calculator CE-5660 | slug e3-process_instrument-04-075--ce-5660 | https://www.supercalculator.top/calc/e3-process_instrument-04-075--ce-5660
// Standard ref: EXT3-GBT1226
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;

  const P_FACTOR = { 'MPa': 1.0, 'kPa': 0.001, 'bar': 0.1, 'psi': 0.006894757293168361, 'kgf/cm2': 0.0980665 };
  const toMPa = (v, unit) => v * (P_FACTOR[unit] !== undefined ? P_FACTOR[unit] : 1.0);
  const toC = (v, unit) => {
    if (unit === 'K') return v - 273.15;
    if (unit === '°F' || unit === 'F') return (v - 32) * 5 / 9;
    return v;
  };

  const rangeMax = Math.max(toMPa(num(inp.range_max, 1.6), u.range_max || 'MPa'), 1e-9);
  const opP = Math.max(toMPa(num(inp.operating_pressure, 0.8), u.operating_pressure || 'MPa'), 0);
  const tAmb = toC(num(inp.ambient_temp, 25), u.ambient_temp || '°C');
  const tRef = toC(num(inp.ref_temp, 20), u.ref_temp || '°C');

  const accRaw = parseFloat(inp.accuracy_class);
  const accClass = Math.max(isFinite(accRaw) ? accRaw : 1.6, 0.01);
  const driftRate = Math.max(num(inp.drift_rate, 0.5), 0);
  const years = Math.max(num(inp.service_years, 1), 0);
  const tempCoeff = Math.max(num(inp.temp_coeff, 0.4), 0);

  const FILL_FACTOR = { 'glycerin': 1.0, 'silicone': 0.85, 'fluorocarbon': 0.7 };
  const fillFactor = FILL_FACTOR[inp.fill_fluid] !== undefined ? FILL_FACTOR[inp.fill_fluid] : 1.0;
  const tempCoeffEff = tempCoeff * fillFactor;

  const dT = Math.abs(tAmb - tRef);
  const tempErr = tempCoeffEff * dT / 10;
  const driftErr = driftRate * years;
  const baseErr = accClass;
  const totalPct = Math.sqrt(baseErr * baseErr + tempErr * tempErr + driftErr * driftErr);
  const totalMpa = totalPct * rangeMax / 100;
  const ratio = totalPct / baseErr;
  const pressureRatio = opP / rangeMax * 100;
  const margin = (1 - ratio) * 100;

  let status = 'safe';
  let idx = 0;
  if (ratio > 1.6) { status = 'critical'; idx = 2; }
  else if (ratio > 1.2) { status = 'warning'; idx = 1; }

  const steps = [
    { step_no: 1, key: 'unit_normalization', formula: 'P_SI = P × f_unit ; T_SI = (T − 32) × 5/9', substituted: 'range_max=' + rangeMax.toFixed(4) + ' MPa, op=' + opP.toFixed(4) + ' MPa, T=' + tAmb.toFixed(2) + ' °C', value: rangeMax, unit: 'MPa' },
    { step_no: 2, key: 'temperature_deviation', formula: 'ΔT = |T_amb − T_ref|', substituted: '|' + tAmb.toFixed(2) + ' − ' + tRef.toFixed(2) + '|', value: dT, unit: 'K' },
    { step_no: 3, key: 'temp_contribution', formula: 'e_T = k_T × ΔT / 10 × f_fill', substituted: tempCoeff.toFixed(3) + ' × ' + dT.toFixed(2) + ' / 10 × ' + fillFactor.toFixed(2), value: tempErr, unit: '%FS' },
    { step_no: 4, key: 'drift_contribution', formula: 'e_D = r_drift × N', substituted: driftRate.toFixed(3) + ' × ' + years.toFixed(2), value: driftErr, unit: '%FS' },
    { step_no: 5, key: 'rss_combination', formula: 'U = √(a² + e_T² + e_D²)', substituted: '√(' + baseErr.toFixed(3) + '² + ' + tempErr.toFixed(4) + '² + ' + driftErr.toFixed(4) + '²)', value: totalPct, unit: '%FS' },
    { step_no: 6, key: 'absolute_error', formula: 'ΔP = U × FS / 100', substituted: totalPct.toFixed(4) + ' × ' + rangeMax.toFixed(4) + ' / 100', value: totalMpa, unit: 'MPa' },
    { step_no: 7, key: 'threshold_ratio', formula: 'k = U / a', substituted: totalPct.toFixed(4) + ' / ' + baseErr.toFixed(3), value: ratio, unit: '1' }
  ];

  return {
    outputs: {
      total_uncertainty_pct: totalPct,
      total_uncertainty_mpa: totalMpa,
      drift_contribution_pct: driftErr,
      temp_contribution_pct: tempErr,
      base_contribution_pct: baseErr,
      error_ratio: ratio,
      pressure_ratio_pct: pressureRatio,
      safety_margin_pct: margin,
      temperature_deviation_c: dT,
      drift_accumulated_pct: driftErr
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
