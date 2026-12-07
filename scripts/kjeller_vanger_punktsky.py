# /// script
# requires-python = ">=3.10"
# dependencies = ["pye57", "numpy", "scipy", "matplotlib", "ifcopenshell"]
# ///
"""
Count the concrete strip foundations from 1983 ("vanger") between the stone wall and the canal in the laser
scan point cloud (Fjordgata 30, T197.59).

Steps:
1. Read the segmented point cloud "UB" (under the building, 10 mm) and apply its pose (local -> UTM32/NN2000).
2. Find the columns in the cloud as small vertical clusters in a horizontal slice below the deck.
3. Read the columns in IFC "eksisterende" with their grid coordinates (u from axis A, v from axis 9).
4. Fit a 2D rigid transform cloud -> (u, v) by matching columns (rotation search + offset voting, then least
   squares on the matched pairs).
5. Cut out the area between the stone wall and the canal, make a height map seen from above and cross sections
   across the strips, oriented like the architect's drawings (Nidelva to the left).

Inputs: prosjektering/kjeller/beregninger/vanger_punktsky.json.
Outputs: prosjektering/kjeller/beregninger/vanger_punktsky_resultat.json and vanger_punktsky.png/.svg.

Usage (from the project root):
    uv run scripts/kjeller_vanger_punktsky.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

DATA = Path("prosjektering/kjeller/beregninger/vanger_punktsky.json")


def v(d, k):
    return d[k]["v"]


def quat_to_R(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def read_cloud(path):
    import pye57
    e = pye57.E57(path)
    h = e.get_header(0)
    raw = e.read_scan_raw(0)
    xyz = np.column_stack([raw["cartesianX"], raw["cartesianY"], raw["cartesianZ"]])
    R, t = quat_to_R(h.rotation), np.asarray(h.translation)
    world = xyz @ R.T + t                                       # UTM32 E, N and NN2000
    rgb = np.column_stack([raw["colorRed"], raw["colorGreen"], raw["colorBlue"]]).astype(np.uint8)
    return world, rgb


def ifc_columns(path):
    import ifcopenshell
    import ifcopenshell.geom
    from ifc_egenvekt import grid_frame
    f = ifcopenshell.open(path)
    uvf = grid_frame(f)
    s = ifcopenshell.geom.settings()
    s.set(s.USE_WORLD_COORDS, True)
    out = []
    for el in f.by_type("IfcColumn"):
        try:
            sh = ifcopenshell.geom.create_shape(s, el)
        except Exception:
            continue
        p = np.array(sh.geometry.verts).reshape(-1, 3)
        if p[:, 2].min() > 1.5 or p[:, 2].max() < 2.0:            # columns standing in the basement/crawl space
            continue
        u_, v_ = uvf(p[:, 0].mean() * 1000, p[:, 1].mean() * 1000)
        out.append((u_, v_))
    return np.array(out)


def detect_columns(world, z0, z1, cell, amin, amax):
    from scipy import ndimage
    m = (world[:, 2] > z0) & (world[:, 2] < z1)
    p = world[m, :2]
    lo = p.min(axis=0)
    ij = np.floor((p - lo) / cell).astype(int)
    grid = np.zeros(ij.max(axis=0) + 1, dtype=bool)
    grid[ij[:, 0], ij[:, 1]] = True
    lab, n = ndimage.label(grid)
    cents = []
    for k in range(1, n + 1):
        cells = np.argwhere(lab == k)
        area = len(cells) * cell * cell
        ext = (cells.max(axis=0) - cells.min(axis=0) + 1) * cell
        if amin <= area <= amax and ext.max() < 0.9:
            cents.append(lo + (cells.mean(axis=0) + 0.5) * cell)
    return np.array(cents)


def fit_transform(src, dst, tol):
    """2D rigid transform src -> dst by rotation search and offset voting, refined by least squares."""
    best = None
    for th in np.radians(np.arange(0, 360, 0.5)):
        c, s_ = np.cos(th), np.sin(th)
        R = np.array([[c, -s_], [s_, c]])
        rs = src @ R.T
        off = (dst[None, :, :] - rs[:, None, :]).reshape(-1, 2)
        q = np.round(off / tol).astype(int)
        keys, counts = np.unique(q, axis=0, return_counts=True)
        k = counts.argmax()
        if best is None or counts[k] > best[0]:
            best = (counts[k], R, keys[k] * tol)
    _, R, t = best
    for _ in range(5):                                         # refine on matched pairs
        rs = src @ R.T + t
        d = np.linalg.norm(rs[:, None, :] - dst[None, :, :], axis=2)
        j = d.argmin(axis=1)
        ok = d[np.arange(len(src)), j] < tol
        A, B = src[ok], dst[j[ok]]
        ca, cb = A.mean(axis=0), B.mean(axis=0)
        U, _, Vt = np.linalg.svd((A - ca).T @ (B - cb))
        Rn = (U @ Vt).T
        if np.linalg.det(Rn) < 0:
            Vt[-1] *= -1
            Rn = (U @ Vt).T
        R, t = Rn, cb - ca @ Rn.T
    rs = src @ R.T + t
    d = np.linalg.norm(rs[:, None, :] - dst[None, :, :], axis=2)
    res = d.min(axis=1)
    ok = res < tol
    return R, t, int(ok.sum()), float(np.sqrt(np.mean(res[ok] ** 2)))


def find_strips(d, rel, hmax, ground, ut, cell):
    """Continuous raised strips along v between the wall and the canal."""
    st = v(d, "striper")
    us = ut["u"][0] + (np.arange(rel.shape[0]) + 0.5) * cell
    vs = ut["v"][0] + (np.arange(rel.shape[1]) + 0.5) * cell
    jv = (vs >= st["v_omraade"][0]) & (vs <= st["v_omraade"][1])
    raised = np.nan_to_num(rel[:, jv], nan=0.0) >= st["min_hoyde_m"]
    frac = raised.mean(axis=1)
    on = frac >= st["min_andel"]
    out = []
    i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j + 1 < len(on) and on[j + 1]:
                j += 1
            width = (j - i + 1) * cell
            if width >= st["min_bredde_m"]:
                core = slice(i + 2, j - 1) if j - i > 4 else slice(i, j + 1)
                rows = raised[core]
                cols_on = rows.mean(axis=0) >= 0.5
                vv = vs[jv][cols_on]
                top = hmax[core][:, jv]
                gr = ground[core][:, jv]
                def at(vlo, vhi, arr):
                    k = (vs[jv] >= vlo) & (vs[jv] <= vhi)
                    return round(float(np.nanmedian(arr[:, k])), 2)
                u_lo, u_hi = float(us[i] - cell / 2), float(us[j] + cell / 2)
                wall = any(lo <= u_lo and u_hi <= hi for lo, hi in st["veggsoner_u"])
                out.append({"type": "veggfundament ved langveggen" if wall else "vange",
                            "u": [round(u_lo, 2), round(u_hi, 2)],
                            "bredde_m": round(width, 2), "andel_hevet": round(float(frac[i:j + 1].mean()), 2),
                            "v_hevet": [round(float(vv.min()), 2), round(float(vv.max()), 2)] if len(vv) else None,
                            "topp_ved_muren": at(22.0, 23.0, top), "topp_ved_kanalen": at(31.0, 32.0, top),
                            "over_terreng_ved_muren_m": round(at(22.0, 23.0, top) - at(22.0, 23.0, gr), 2),
                            "over_terreng_ved_kanalen_m": round(at(31.0, 32.0, top) - at(31.0, 32.0, gr), 2)})
            i = j + 1
        else:
            i += 1
    return out


def plot(d, hmax, rel, ut, cell, cols_pc, cols_ifc, sections, strips):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    gp = json.loads(Path("prosjektering/kjeller/tegninger/graveplan_grunnlag.json").read_text(encoding="utf-8"))
    ifcv = json.loads(DATA.with_name("vanger_ifc.json").read_text(encoding="utf-8"))
    fig = plt.figure(figsize=(16.5, 11.7))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.25, 1], hspace=0.28, wspace=0.18)
    ext = [ut["v"][0], ut["v"][0] + hmax.shape[1] * cell, ut["u"][0], ut["u"][0] + hmax.shape[0] * cell]
    for k, (arr, title, cmap, lim) in enumerate([(hmax, "Høyeste punkt under dekket (kote NN2000)", "terrain", (-0.6, 2.0)),
                                                 (rel, "Høyde over terrenget rundt (m)", "magma", (0.0, 1.2))]):
        ax = fig.add_subplot(gs[0, k])
        im = ax.imshow(arr, origin="lower", extent=ext, cmap=cmap, vmin=lim[0], vmax=lim[1], interpolation="nearest")
        fig.colorbar(im, ax=ax, shrink=0.7)
        for s_ in ifcv["vanger"]:
            ax.add_patch(plt.Rectangle((s_["v"][0], s_["u"][0]), s_["v"][1] - s_["v"][0], s_["u"][1] - s_["u"][0], fill=False,
                                       ec="cyan", lw=1.0, ls="--", label="Betongvange i IFC" if s_ is ifcv["vanger"][0] else None))
        for s_ in ifcv["skiver_under_vangene_uavklart"]:
            if s_["u"][1] - s_["u"][0] < 3:
                ax.add_patch(plt.Rectangle((s_["v"][0], s_["u"][0]), s_["v"][1] - s_["v"][0], s_["u"][1] - s_["u"][0], fill=False,
                                           ec="white", lw=0.6, ls=":"))
        ax.scatter(cols_pc[:, 1], cols_pc[:, 0], s=10, facecolors="none", edgecolors="lime", label="Søyle i skyen")
        ax.scatter(cols_ifc[:, 1], cols_ifc[:, 0], s=6, c="red", marker="x", label="Søyle i IFC")
        for vs in sections:
            ax.axvline(vs, color="white", lw=0.6)
            ax.text(vs, ut["u"][1] - 0.3, f"{vs:g}".replace(".", ","), color="white", fontsize=7, ha="center", va="top")
        for name, av in gp["akser_v"].items():
            if ut["v"][0] <= av <= ut["v"][1]:
                ax.text(av, ut["u"][0] - 0.5, name, ha="center", va="top", fontsize=8, color="#2e7d32")
        for name, au in gp["akser_u"].items():
            ax.text(ut["v"][1] + 0.3, au, name, va="center", fontsize=8, color="#2e7d32")
        ax.set_xlim(ut["v"][1], ut["v"][0])                    # Nidelva to the left, as the architect's drawings
        ax.set_ylim(ut["u"][0], ut["u"][1])
        ax.set_xlabel("v (m) fra akse 9 – Nidelva til venstre")
        ax.set_ylabel("u (m) fra akse A (Fjordgata 32 nederst, Fjordgata 28 øverst)")
        ax.set_title(title, fontsize=10)
        for n_, s_ in enumerate([x for x in strips if x["type"] == "vange"]):
            ax.text(ut["v"][0] + 1.0, (s_["u"][0] + s_["u"][1]) / 2, f"V{n_ + 1}", color="white" if k else "black",
                    fontsize=9, weight="bold", va="center", ha="right")
        if k == 0:
            ax.legend(loc="lower left", fontsize=7)
    ax = fig.add_subplot(gs[1, :])
    off = 0.0
    for vs, pts in sections.items():
        if len(pts):
            ax.scatter(pts[:, 0], pts[:, 1] + off, s=0.3, c="k")
            ax.text(18.9, np.nanmedian(pts[:, 1]) + off + 0.3, f"v = {vs:g}".replace(".", ","), fontsize=8, ha="right")
        off += 2.5
    ax.set_xlim(-1.5, 19.0)                                    # as K-200: axis A (Fjordgata 32) to the left
    ax.set_xlabel("u (m) fra akse A – Fjordgata 32 til venstre, Fjordgata 28 til høyre (som K-200)")
    ax.set_ylabel("kote, hvert snitt forskjøvet 2,5 m")
    for name, au in gp["akser_u"].items():
        ax.axvline(au, color="#2e7d32", lw=0.4, ls="-.")
        ax.text(au, ax.get_ylim()[1], name, ha="center", va="bottom", fontsize=8, color="#2e7d32")
    ax.set_title("Tverrsnitt på tvers av vangene (punkter innenfor ± 5 cm)", fontsize=10)
    fig.suptitle("Betongvangene mellom natursteinsmuren og kanalen i punktskyen fra laserskanningen 2023 (UB, 10 mm)", fontsize=12)
    stem = DATA.with_name("vanger_punktsky")
    from figure_io import save_figure
    save_figure(fig, stem)
    print(f"wrote {stem}.png/.svg")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    d = json.loads(DATA.read_text(encoding="utf-8"))
    world, rgb = read_cloud(v(d, "punktsky"))
    print(f"points: {len(world):,}, z {world[:, 2].min():.2f}..{world[:, 2].max():.2f}")
    cols_ifc = ifc_columns(v(d, "ifc"))
    sc = v(d, "soyler")
    cols_pc = detect_columns(world, *sc["z_snitt_nn2000"], sc["rute_m"], *sc["areal_m2"])
    print(f"columns: cloud {len(cols_pc)}, IFC {len(cols_ifc)}")
    R, t, nmatch, rms = fit_transform(cols_pc, cols_ifc, sc["maks_avvik_m"])
    rot = np.degrees(np.arctan2(R[1, 0], R[0, 0]))
    print(f"transform: rotation {rot:.2f} deg, matched {nmatch}, rms {rms:.3f} m")
    uvw = np.column_stack([world[:, :2] @ R.T + t, world[:, 2]])

    ut = v(d, "utsnitt")
    m = ((uvw[:, 1] > ut["v"][0]) & (uvw[:, 1] < ut["v"][1]) & (uvw[:, 0] > ut["u"][0]) & (uvw[:, 0] < ut["u"][1])
         & (uvw[:, 2] > ut["z_nn2000"][0]) & (uvw[:, 2] < ut["z_nn2000"][1]))
    P, C = uvw[m], rgb[m]
    cell = v(d, "hoydekart_rute_m")
    nu = int((ut["u"][1] - ut["u"][0]) / cell) + 1
    nv = int((ut["v"][1] - ut["v"][0]) / cell) + 1
    iu = ((P[:, 0] - ut["u"][0]) / cell).astype(int)
    iv = ((P[:, 1] - ut["v"][0]) / cell).astype(int)
    hmax = np.full((nu, nv), np.nan)
    np.fmax.at(hmax, (iu, iv), P[:, 2])
    hmin = np.full((nu, nv), np.nan)
    np.fmin.at(hmin, (iu, iv), P[:, 2])

    sections = {}
    w = v(d, "tverrsnitt_bredde_m")
    for vs in v(d, "tverrsnitt_v"):
        s = np.abs(P[:, 1] - vs) < w / 2
        sections[vs] = P[s][:, [0, 2]]

    from scipy import ndimage
    filled = np.where(np.isnan(hmax), np.nanmin(hmax), hmax)
    ground = ndimage.percentile_filter(filled, 10, size=int(3.0 / cell))
    rel = np.where(np.isnan(hmax), np.nan, hmax - ground)
    strips = find_strips(d, rel, hmax, ground, ut, cell)
    for s_ in strips:
        print(s_)
    plot(d, hmax, rel, ut, cell, cols_pc @ R.T + t, cols_ifc, sections, strips)
    out = {"punkter_i_skyen": int(len(world)), "punkter_i_utsnittet": int(len(P)),
           "soyler_i_skyen": int(len(cols_pc)), "soyler_i_ifc": int(len(cols_ifc)),
           "transformasjon": {"rotasjon_grader": round(float(rot), 3), "translasjon": [round(float(x), 3) for x in t],
                              "parede_soyler": nmatch, "rms_m": round(rms, 3)},
           "striper": strips, "antall_vanger": sum(1 for x in strips if x["type"] == "vange")}
    DATA.with_name("vanger_punktsky_resultat.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
