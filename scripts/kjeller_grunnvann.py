# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "matplotlib"]
# ///
"""
Groundwater in the basement pit (Fjordgata 30, T197.27): how the tide in the canal propagates into the fill under the
building, how much it is damped and delayed at the pit, how long the bottom of the shear-key trenches (+0.35) and the
pit bottom (+0.85) stay dry, and the lag of the groundwater on land behind a falling storm surge (input to the sliding
check, AN73).

Model: one-dimensional linear diffusion of the head in the fill, dh/dt = D d2h/dx2 with D = k b / Sy, from the canal
edge (x = 0, head = sea level) inland, with no flow at the far end. Crank-Nicolson with the time step of the tide
prognosis (10 min). Driven by Kartverket's prognosis for April-September 2027 and by a synthetic storm surge.

Inputs: prosjektering/kjeller/beregninger/grunnvann.json.
Outputs: grunnvann_resultat.json and grunnvann.png/.svg in the same folder.

Usage (from the project root):
    uv run scripts/kjeller_grunnvann.py
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded

sys.path.insert(0, str(Path(__file__).parent))
from kjeller_beregninger import read_tide, windows  # noqa: E402

DATA = Path("prosjektering/kjeller/beregninger/grunnvann.json")


def v(d, k):
    return d[k]["v"]


def simulate(sea, dt_s, D, L, n, h0=None):
    """Head h(x, t) on n nodes over [0, L]; h(0) = sea, no flow at x = L. Returns array (len(sea), n)."""
    dx = L / (n - 1)
    r = D * dt_s / dx ** 2
    m = n - 1                                     # unknowns at nodes 1..n-1
    ab = np.zeros((3, m))
    ab[0, 1:] = -r / 2
    ab[1, :] = 1 + r
    ab[2, :-1] = -r / 2
    ab[2, -2] = -r                                 # no-flow at the far end (ghost node): row of the last node
    h = np.full(n, sea[0] if h0 is None else h0, dtype=float)
    h[0] = sea[0]
    out = np.empty((len(sea), n))
    out[0] = h
    for i in range(1, len(sea)):
        rhs = np.empty(m)
        hi = h[1:]
        left = np.concatenate([[h[0]], h[1:-1]])
        right = np.concatenate([h[2:], [h[-2]]])
        rhs[:] = hi + r / 2 * (left - 2 * hi + right)
        rhs[0] += r / 2 * sea[i]                   # boundary at the new time level
        h[0] = sea[i]
        h[1:] = solve_banded((1, 1), ab, rhs)
        out[i] = h
    return out


def lag_and_ratio(t_h, sea, gw):
    """Amplitude ratio and lag (hours) of the semidiurnal tide at a point, by cross-correlation."""
    s = sea - sea.mean()
    g = gw - gw.mean()
    dt = t_h[1] - t_h[0]
    best, lag = -1e9, 0
    kmax = int(10 / dt)
    for k in range(0, kmax):
        c = np.dot(s[: len(s) - k], g[k:])
        if c > best:
            best, lag = c, k
    assert lag < kmax - 1, "lag search hit its limit"
    return float(np.std(g) / np.std(s)), float(lag * dt)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t_all, sea_all = read_tide(Path(v(d, "prognose")))
    dt_s = (t_all[1] - t_all[0]) * 3600
    L, n = v(d, "domene_m"), v(d, "noder")
    dx = L / (n - 1)
    levels = v(d, "nivaaer")
    b = v(d, "vannfoerende_tykkelse_m")
    vt, mg = v(d, "vaertillegg_m"), v(d, "margin_m")
    spin = int(v(d, "innkjoring_doegn") * 24 * 3600 / dt_s)
    st = v(d, "stormflo")
    res = {"prognose": {"min": round(float(sea_all.min()), 2), "maks": round(float(sea_all.max()), 2)}, "varianter": []}
    series_for_plot = {}
    for edge, k, sy in itertools.product(v(d, "kanalkant_v"), v(d, "permeabilitet_m_s"), v(d, "magasinkoeffisient")):
        D = k * b / sy
        pts = {name: max(edge - vv, 0.0) for name, vv in v(d, "punkter_v").items()}
        H = simulate(sea_all, dt_s, D, L, n, h0=float(sea_all.mean()))[spin:]
        t_h, sea = t_all[spin:], sea_all[spin:]
        row = {"kanalkant_v": edge, "k_m_s": k, "Sy": sy, "D_m2_s": round(D, 4), "punkter": {}}
        for name, x in pts.items():
            g = H[:, int(round(x / dx))]
            ratio, lag = lag_and_ratio(t_h, sea, g)
            p = {"x_fra_randen_m": round(x, 1), "andel_av_variasjonen": round(ratio, 2), "forsinkelse_t": round(lag, 1),
                 "min": round(float(g.min()), 2), "maks": round(float(g.max()), 2), "min_minus_sjo_min": round(float(g.min() - sea.min()), 2)}
            for lname, lv in levels.items():
                dur = windows(t_h, g, lv - mg)
                p[lname] = {"andel_tid_tort": round(float((g < lv).mean()), 3),
                            "andel_tid_tort_med_margin": round(float((g < lv - mg).mean()), 3),
                            "andel_tid_tort_med_margin_og_vaer": round(float((g + vt < lv - mg).mean()), 3),
                            "median_tort_vindu_med_margin_t": round(float(np.median(dur)), 1) if len(dur) > 5 else None}
            row["punkter"][name] = p
            if edge == v(d, "kanalkant_v")[0] and k == v(d, "permeabilitet_m_s")[0] and sy == v(d, "magasinkoeffisient")[-1]:
                series_for_plot[name] = (t_h, sea, g)
        # storm surges with spin-up
        row["stormflo"] = []
        for amp, sig in itertools.product(st["tidevann_amplitude"], st["varighet_sigma_t"]):
            tt = np.arange(0, (10 + 8) * 24, dt_s / 3600)
            tp = (10 + 3) * 24.0
            tp = tp + ((0 - tp) % st["periode_t"])
            surge = st["topp"] - amp
            sea_s = amp * np.cos(2 * np.pi * (tt - tp) / st["periode_t"]) + surge * np.exp(-0.5 * ((tt - tp) / sig) ** 2)
            Hs = simulate(sea_s, dt_s, D, L, n, h0=0.0)
            falling = tt > tp
            gf = Hs[:, int(round(pts["gropa ved Fjordgata"] / dx))]
            gm = Hs[:, int(round(pts["gropa ved muren"] / dx))]
            dif = np.where(falling, gf - sea_s, -np.inf)
            i_d = int(np.argmax(dif))
            vk = v(d, "vannkraft")
            hF, hM = np.maximum(gf - vk["bunn"], 0.0), np.maximum(gm - vk["bunn"], 0.0)
            Fw = 0.5 * 10.0 * (hF ** 2 - hM ** 2) * vk["bredde_m"]
            iF = int(np.argmax(Fw))
            row["stormflo"].append({
                "maks_netto_vannkraft_kN": round(float(Fw[iF])), "da_fjordgata_muren": [round(float(gf[iF]), 2), round(float(gm[iF]), 2)],
                "tidevann_amplitude": amp, "varighet_sigma_t": sig,
                "maks_grunnvann_fjordgata": round(float(gf.max()), 2),
                "maks_fjordgata_over_sjo_fallende_m": round(float(dif[i_d]), 2),
                "da_sjo": round(float(sea_s[i_d]), 2), "da_fjordgata": round(float(gf[i_d]), 2),
                "maks_fjordgata_over_muren_m": round(float(np.max(gf - gm)), 2),
                "fjordgata_naar_sjoen_faller_forbi": {f"{lv:g}": round(float(gf[np.argmax(falling & (sea_s <= lv))]), 2)
                                                      for lv in (2.7, 2.2, 1.7)}})
        res["varianter"].append(row)
        pm = row["punkter"]["gropa ved muren"]
        print(edge, k, sy, pm["andel_av_variasjonen"], pm["forsinkelse_t"], pm["maks"],
              {kk: pm["bunn grøfter for tenner"][kk] for kk in ("andel_tid_tort", "andel_tid_tort_med_margin", "andel_tid_tort_med_margin_og_vaer")})
    vk = v(d, "vannkraft")
    res["glidning_vannkraft_kN"] = {k_: round(0.5 * 10.0 * (max(l_ - vk["bunn"], 0) ** 2 - max(s_ - vk["bunn"], 0) ** 2) * vk["bredde_m"])
                                    for k_, (s_, l_) in vk["glidning_tilstander"].items()}
    out = DATA.with_name("grunnvann_resultat.json")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    plot(series_for_plot, levels, d)
    print(f"wrote {out}")
    return 0


def plot(series, levels, d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    t_h, sea, _ = next(iter(series.values()))
    i0 = max(0, int(np.argmax(sea)) - 6 * 24 * 4)
    i1 = i0 + 6 * 24 * 8
    tt = (t_h[i0:i1] - t_h[i0]) / 24
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(tt, sea[i0:i1], color="#1565c0", lw=1.2, label="Sjøen (Kartverkets prognose)")
    for (name, (_, _, g)), col in zip(series.items(), ["#2e7d32", "#ef6c00", "#6a1b9a"]):
        ax.plot(tt, g[i0:i1], color=col, lw=1, label=f"Grunnvann, {name}")
    for name, lv in levels.items():
        ax.axhline(lv, color="black", lw=0.6, ls="--")
        ax.text(tt[-1], lv + 0.03, name, ha="right", fontsize=8)
    k = v(d, "permeabilitet_m_s")[0]
    sy = v(d, "magasinkoeffisient")[-1]
    ax.set_title(f"Grunnvann i gropa ved springflo, minst permeable variant (k = {k:g} m/s, Sy = {sy:g}). "
                 "Modell, ingen målinger.", fontsize=10)
    ax.set_xlabel("døgn")
    ax.set_ylabel("kote (NN2000)")
    ax.legend(loc="lower left", fontsize=8)
    fig.tight_layout()
    stem = DATA.with_name("grunnvann")
    from figure_io import save_figure
    save_figure(fig, stem)


if __name__ == "__main__":
    raise SystemExit(main())
