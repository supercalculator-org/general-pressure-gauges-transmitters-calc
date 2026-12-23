# Auto-exported from items_workspaces/CE-1013.json -> implementation.python_code
# Calculator CE-1013 | slug ce-01-013--ce-1013 | https://www.supercalculator.top/calc/ce-01-013--ce-1013
# Standard ref: AUTH-CE-HGT20570
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    u = units if isinstance(units, dict) else {}
    G = 9.80665

    FLOW_F = {'m3/h': 1.0 / 3600.0, 'm3/min': 1.0 / 60.0, 'm3/s': 1.0, 'L/s': 0.001, 'L/min': 1.0 / 60000.0, 'GPM': 6.30901964e-5}
    DIA_F = {'mm': 0.001, 'cm': 0.01, 'm': 1.0, 'in': 0.0254, 'ft': 0.3048}
    ROUGH_F = {'mm': 0.001, 'um': 1e-06, 'm': 1.0, 'in': 0.0254}
    RHO_F = {'kg/m3': 1.0, 'g/cm3': 1000.0, 'lb/ft3': 16.018463}
    MU_F = {'mPa.s': 0.001, 'Pa.s': 1.0, 'cP': 0.001, 'P': 0.1}
    LEN_F = {'m': 1.0, 'km': 1000.0, 'ft': 0.3048, 'in': 0.0254}

    def num(v, d):
        try:
            n = float(v)
        except (TypeError, ValueError):
            return float(d)
        return n if math.isfinite(n) else float(d)

    def unit_of(m, k, d):
        return k if isinstance(k, str) and k in m else d

    u_flow = unit_of(FLOW_F, u.get('flow_rate'), 'm3/h')
    u_dia = unit_of(DIA_F, u.get('pipe_id'), 'mm')
    u_rgh = unit_of(ROUGH_F, u.get('roughness'), 'mm')
    u_rho = unit_of(RHO_F, u.get('density'), 'kg/m3')
    u_mu = unit_of(MU_F, u.get('viscosity'), 'mPa.s')
    u_len = unit_of(LEN_F, u.get('pipe_length'), 'm')

    q_in = num(inp.get('flow_rate', 450), 450)
    d_in = num(inp.get('pipe_id', 300), 300)
    l_in = num(inp.get('pipe_length', 120), 120)
    e_in = num(inp.get('roughness', 0.15), 0.15)
    r_in = num(inp.get('density', 995.7), 995.7)
    m_in = num(inp.get('viscosity', 0.8), 0.8)
    k_in = num(inp.get('fitting_k', 5.0), 5.0)

    Q_raw = q_in * FLOW_F[u_flow]
    D_raw = d_in * DIA_F[u_dia]
    L_raw = l_in * LEN_F[u_len]
    E_raw = e_in * ROUGH_F[u_rgh]
    R_raw = r_in * RHO_F[u_rho]
    M_raw = m_in * MU_F[u_mu]

    Q = Q_raw if Q_raw > 0 else 0.0
    D = D_raw if D_raw > 0 else 1e-09
    L = L_raw if L_raw > 0 else 0.0
    rho = R_raw if R_raw > 0 else 1e-09
    mu = M_raw if M_raw > 0 else 1e-12
    K = k_in if k_in > 0 else 0.0
    eps = E_raw if E_raw > 0 else 0.0
    if eps > D * 0.5:
        eps = D * 0.5

    area = math.pi * D * D / 4.0
    velocity = Q / area if area > 0 else 0.0
    reynolds = rho * velocity * D / mu
    rel_rough = eps / D

    lam = 0.0
    regime = 'no-flow'
    iterations = 0

    if Q > 0 and velocity > 0 and reynolds > 0:
        if reynolds < 2300.0:
            lam = 64.0 / reynolds
            regime = 'laminar'
        else:
            sj_inner = rel_rough / 3.7 + 5.74 / math.pow(reynolds, 0.9)
            sj = 0.25 / math.pow(math.log10(sj_inner), 2) if sj_inner > 0 else 0.02
            if not math.isfinite(sj) or sj <= 0:
                sj = 0.02
            f = sj
            for i in range(80):
                inner = rel_rough / 3.7 + 2.51 / (reynolds * math.sqrt(f))
                if inner <= 0:
                    break
                rhs = -2.0 * math.log10(inner)
                fn = 1.0 / (rhs * rhs) if rhs != 0 else 0.0
                iterations = i + 1
                if not math.isfinite(fn) or fn <= 0:
                    break
                if abs(fn - f) < 1e-13:
                    f = fn
                    break
                f = fn
            lam = f
            regime = 'transitional' if reynolds < 4000.0 else 'turbulent'

    vel_head = (velocity * velocity) / (2.0 * G)
    hf_major = lam * (L / D) * vel_head
    hf_minor = K * vel_head
    hf_total = hf_major + hf_minor
    d_p = rho * G * hf_total / 1000.0
    power = rho * G * Q * hf_total / 1000.0

    status = 'safe'
    idx = 0
    if Q <= 0 or reynolds < 2300.0:
        status = 'critical'
        idx = 2
    elif velocity > 3.0 or velocity < 0.6:
        status = 'critical'
        idx = 2
    elif velocity > 2.5 or velocity < 1.0 or regime == 'transitional':
        status = 'warning'
        idx = 1

    steps = [
        {'step_no': 1, 'key': 'flow_rate', 'formula': 'Q_SI = Q_in * f_flow', 'substituted': '%s %s -> %.8f m3/s' % (q_in, u_flow, Q), 'value': Q, 'unit': 'm3/s'},
        {'step_no': 2, 'key': 'pipe_id', 'formula': 'D_SI = D_in * f_len', 'substituted': '%s %s -> %.6f m' % (d_in, u_dia, D), 'value': D, 'unit': 'm'},
        {'step_no': 3, 'key': 'area', 'formula': 'A = pi * D^2 / 4', 'substituted': 'pi * %.6f^2 / 4 = %.8f' % (D, area), 'value': area, 'unit': 'm2'},
        {'step_no': 4, 'key': 'velocity', 'formula': 'v = Q / A', 'substituted': '%.8f / %.8f = %.6f' % (Q, area, velocity), 'value': velocity, 'unit': 'm/s'},
        {'step_no': 5, 'key': 'reynolds', 'formula': 'Re = rho * v * D / mu', 'substituted': '%.3f * %.6f * %.6f / %.8f = %.1f' % (rho, velocity, D, mu, reynolds), 'value': reynolds, 'unit': 'empty'},
        {'step_no': 6, 'key': 'relative_roughness', 'formula': 'eps_rel = eps / D', 'substituted': '%.8f / %.6f = %.8f' % (eps, D, rel_rough), 'value': rel_rough, 'unit': 'empty'},
        {'step_no': 7, 'key': 'friction_factor', 'formula': '1/sqrt(L) = -2*log10(eps_rel/3.7 + 2.51/(Re*sqrt(L)))', 'substituted': 'Re=%.1f, eps_rel=%.8f, iter=%d -> lambda=%.6f' % (reynolds, rel_rough, iterations, lam), 'value': lam, 'unit': 'empty'},
        {'step_no': 8, 'key': 'head_loss_major', 'formula': 'hf = lambda * (L/D) * v^2/(2g)', 'substituted': '%.6f * %.3f * %.6f = %.4f' % (lam, (L / D), vel_head, hf_major), 'value': hf_major, 'unit': 'm'},
        {'step_no': 9, 'key': 'head_loss_total', 'formula': 'hm = K * v^2/(2g); H = hf + hm; dP = rho*g*H', 'substituted': 'hm=%.4f m, H=%.4f m, dP=%.3f kPa' % (hf_minor, hf_total, d_p), 'value': hf_total, 'unit': 'm'},
        {'step_no': 10, 'key': 'hydraulic_power', 'formula': 'P = rho * g * Q * H / 1000', 'substituted': '%.3f * 9.80665 * %.8f * %.4f / 1000 = %.4f' % (rho, Q, hf_total, power), 'value': power, 'unit': 'kW'},
        {'step_no': 11, 'key': 'threshold_index', 'formula': 'status = f(v, Re)', 'substituted': 'v=%.4f m/s, Re=%.1f, regime=%s -> %s' % (velocity, reynolds, regime, status), 'value': idx, 'unit': 'index'}
    ]

    return {
        'outputs': {
            'velocity': velocity,
            'reynolds': reynolds,
            'friction_factor': lam,
            'relative_roughness': rel_rough,
            'head_loss_major': hf_major,
            'head_loss_minor': hf_minor,
            'head_loss_total': hf_total,
            'pressure_drop': d_p,
            'hydraulic_power': power
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'flow_rate': 450, 'pipe_id': 300, 'roughness': 0.15, 'density': 995.7, 'viscosity': 0.8, 'pipe_length': 120, 'fitting_k': 5}, {'flow_rate': 'm3/h', 'pipe_id': 'mm', 'roughness': 'mm', 'density': 'kg/m3', 'viscosity': 'mPa.s', 'pipe_length': 'm', 'fitting_k': 'empty'}), ensure_ascii=False, indent=2))
