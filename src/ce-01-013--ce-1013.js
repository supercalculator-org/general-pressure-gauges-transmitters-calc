/* eslint-disable */
// Auto-exported from items_workspaces/CE-1013.json -> implementation.js_code
// Calculator CE-1013 | slug ce-01-013--ce-1013 | https://www.supercalculator.top/calc/ce-01-013--ce-1013
// Standard ref: AUTH-CE-HGT20570
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const G = 9.80665;

  const FLOW_F = { 'm3/h': 1 / 3600, 'm3/min': 1 / 60, 'm3/s': 1, 'L/s': 0.001, 'L/min': 1 / 60000, 'GPM': 6.30901964e-5 };
  const DIA_F = { 'mm': 0.001, 'cm': 0.01, 'm': 1, 'in': 0.0254, 'ft': 0.3048 };
  const ROUGH_F = { 'mm': 0.001, 'um': 1e-6, 'm': 1, 'in': 0.0254 };
  const RHO_F = { 'kg/m3': 1, 'g/cm3': 1000, 'lb/ft3': 16.018463 };
  const MU_F = { 'mPa.s': 0.001, 'Pa.s': 1, 'cP': 0.001, 'P': 0.1 };
  const LEN_F = { 'm': 1, 'km': 1000, 'ft': 0.3048, 'in': 0.0254 };

  const num = (v, d) => { const n = Number(v); return Number.isFinite(n) ? n : d; };
  const has = (m, k) => (typeof k === 'string') && Object.prototype.hasOwnProperty.call(m, k);

  const uFlow = has(FLOW_F, u.flow_rate) ? u.flow_rate : 'm3/h';
  const uDia = has(DIA_F, u.pipe_id) ? u.pipe_id : 'mm';
  const uRgh = has(ROUGH_F, u.roughness) ? u.roughness : 'mm';
  const uRho = has(RHO_F, u.density) ? u.density : 'kg/m3';
  const uMu = has(MU_F, u.viscosity) ? u.viscosity : 'mPa.s';
  const uLen = has(LEN_F, u.pipe_length) ? u.pipe_length : 'm';

  const qIn = num(inp.flow_rate, 450);
  const dIn = num(inp.pipe_id, 300);
  const lIn = num(inp.pipe_length, 120);
  const eIn = num(inp.roughness, 0.15);
  const rIn = num(inp.density, 995.7);
  const mIn = num(inp.viscosity, 0.8);
  const kIn = num(inp.fitting_k, 5.0);

  const Qraw = qIn * FLOW_F[uFlow];
  const Draw = dIn * DIA_F[uDia];
  const Lraw = lIn * LEN_F[uLen];
  const Eraw = eIn * ROUGH_F[uRgh];
  const Rraw = rIn * RHO_F[uRho];
  const Mraw = mIn * MU_F[uMu];

  const Q = Qraw > 0 ? Qraw : 0;
  const D = Draw > 0 ? Draw : 1e-9;
  const L = Lraw > 0 ? Lraw : 0;
  const rho = Rraw > 0 ? Rraw : 1e-9;
  const mu = Mraw > 0 ? Mraw : 1e-12;
  const K = kIn > 0 ? kIn : 0;
  let eps = Eraw > 0 ? Eraw : 0;
  if (eps > D * 0.5) { eps = D * 0.5; }

  const area = Math.PI * D * D / 4;
  const velocity = Q / area;
  const reynolds = rho * velocity * D / mu;
  const relRough = eps / D;

  let lambda = 0;
  let regime = 'no-flow';
  let iterations = 0;

  if (Q > 0 && velocity > 0 && reynolds > 0) {
    if (reynolds < 2300) {
      lambda = 64 / reynolds;
      regime = 'laminar';
    } else {
      const sj = 0.25 / Math.pow(Math.log10(relRough / 3.7 + 5.74 / Math.pow(reynolds, 0.9)), 2);
      let f = (Number.isFinite(sj) && sj > 0) ? sj : 0.02;
      for (let i = 0; i < 80; i += 1) {
        const rhs = -2 * Math.log10(relRough / 3.7 + 2.51 / (reynolds * Math.sqrt(f)));
        const fn = 1 / (rhs * rhs);
        iterations = i + 1;
        if (!Number.isFinite(fn) || fn <= 0) { break; }
        if (Math.abs(fn - f) < 1e-13) { f = fn; break; }
        f = fn;
      }
      lambda = f;
      regime = reynolds < 4000 ? 'transitional' : 'turbulent';
    }
  }

  const velHead = (velocity * velocity) / (2 * G);
  const hfMajor = lambda * (L / D) * velHead;
  const hfMinor = K * velHead;
  const hfTotal = hfMajor + hfMinor;
  const dP = rho * G * hfTotal / 1000;
  const power = rho * G * Q * hfTotal / 1000;

  let status = 'safe';
  let idx = 0;
  if (Q <= 0 || reynolds < 2300) {
    status = 'critical';
    idx = 2;
  } else if (velocity > 3.0 || velocity < 0.6) {
    status = 'critical';
    idx = 2;
  } else if (velocity > 2.5 || velocity < 1.0 || regime === 'transitional') {
    status = 'warning';
    idx = 1;
  }

  const steps = [
    {
      step_no: 1,
      key: 'flow_rate',
      formula: 'Q_SI = Q_in * f_flow',
      substituted: String(qIn) + ' ' + uFlow + ' -> ' + Q.toFixed(8) + ' m3/s',
      value: Q,
      unit: 'm3/s'
    },
    {
      step_no: 2,
      key: 'pipe_id',
      formula: 'D_SI = D_in * f_len',
      substituted: String(dIn) + ' ' + uDia + ' -> ' + D.toFixed(6) + ' m',
      value: D,
      unit: 'm'
    },
    {
      step_no: 3,
      key: 'area',
      formula: 'A = pi * D^2 / 4',
      substituted: 'pi * ' + D.toFixed(6) + '^2 / 4 = ' + area.toFixed(8),
      value: area,
      unit: 'm2'
    },
    {
      step_no: 4,
      key: 'velocity',
      formula: 'v = Q / A',
      substituted: Q.toFixed(8) + ' / ' + area.toFixed(8) + ' = ' + velocity.toFixed(6),
      value: velocity,
      unit: 'm/s'
    },
    {
      step_no: 5,
      key: 'reynolds',
      formula: 'Re = rho * v * D / mu',
      substituted: rho.toFixed(3) + ' * ' + velocity.toFixed(6) + ' * ' + D.toFixed(6) + ' / ' + mu.toFixed(8) + ' = ' + reynolds.toFixed(1),
      value: reynolds,
      unit: 'empty'
    },
    {
      step_no: 6,
      key: 'relative_roughness',
      formula: 'eps_rel = eps / D',
      substituted: eps.toFixed(8) + ' / ' + D.toFixed(6) + ' = ' + relRough.toFixed(8),
      value: relRough,
      unit: 'empty'
    },
    {
      step_no: 7,
      key: 'friction_factor',
      formula: '1/sqrt(L) = -2*log10(eps_rel/3.7 + 2.51/(Re*sqrt(L)))',
      substituted: 'Re=' + reynolds.toFixed(1) + ', eps_rel=' + relRough.toFixed(8) + ', iter=' + iterations + ' -> lambda=' + lambda.toFixed(6),
      value: lambda,
      unit: 'empty'
    },
    {
      step_no: 8,
      key: 'head_loss_major',
      formula: 'hf = lambda * (L/D) * v^2/(2g)',
      substituted: lambda.toFixed(6) + ' * ' + (L / D).toFixed(3) + ' * ' + velHead.toFixed(6) + ' = ' + hfMajor.toFixed(4),
      value: hfMajor,
      unit: 'm'
    },
    {
      step_no: 9,
      key: 'head_loss_total',
      formula: 'hm = K * v^2/(2g); H = hf + hm; dP = rho*g*H',
      substituted: 'hm=' + hfMinor.toFixed(4) + ' m, H=' + hfTotal.toFixed(4) + ' m, dP=' + dP.toFixed(3) + ' kPa',
      value: hfTotal,
      unit: 'm'
    },
    {
      step_no: 10,
      key: 'hydraulic_power',
      formula: 'P = rho * g * Q * H / 1000',
      substituted: rho.toFixed(3) + ' * 9.80665 * ' + Q.toFixed(8) + ' * ' + hfTotal.toFixed(4) + ' / 1000 = ' + power.toFixed(4),
      value: power,
      unit: 'kW'
    },
    {
      step_no: 11,
      key: 'threshold_index',
      formula: 'status = f(v, Re)',
      substituted: 'v=' + velocity.toFixed(4) + ' m/s, Re=' + reynolds.toFixed(1) + ', regime=' + regime + ' -> ' + status,
      value: idx,
      unit: 'index'
    }
  ];

  return {
    outputs: {
      velocity: velocity,
      reynolds: reynolds,
      friction_factor: lambda,
      relative_roughness: relRough,
      head_loss_major: hfMajor,
      head_loss_minor: hfMinor,
      head_loss_total: hfTotal,
      pressure_drop: dP,
      hydraulic_power: power
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
