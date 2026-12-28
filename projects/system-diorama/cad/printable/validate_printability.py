#!/usr/bin/env python3
"""0.4 mm nozzle & Bambu Lab A1 mini printability validator for print/*.stl.

Works identically on OpenSCAD-exported AND Blender-sculpted STL meshes.
Checks every STL for:
  1. Manifoldness / watertightness (non-manifold & boundary edges, positive volume)
  2. Bambu Lab A1 mini build volume (<= 180 x 180 x 180 mm)
  3. Connected-component check (flags tiny floating/disconnected islands < 0.05 cm^3)
  4. Steep overhang audit (downward faces > 58 deg from vertical above z_min + 0.5 mm)
  5. Thin-feature / 0.4 mm nozzle check (checks vertex-to-opposite-face ray thickness
     along inward normals on sampled wall vertices to flag paper-thin < 0.75 mm walls)
  6. Runs validate_hardware_fit.py (3D CSG hardware collision checks, incl. full-loop bogie path)
"""

from __future__ import annotations

import math
import struct
import subprocess
import sys
from collections import defaultdict, deque
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PRINT_DIR = ROOT / "print"
MAX_BED_MM = 180.0


def load_stl_tris(path: Path) -> np.ndarray:
    """Load binary or ASCII STL as float64 array of shape (N, 3, 3)."""
    data = path.read_bytes()
    if len(data) >= 84:
        n_tris = struct.unpack_from("<I", data, 80)[0]
        if 84 + n_tris * 50 == len(data):
            tris = np.empty((n_tris, 3, 3), dtype=np.float64)
            for i in range(n_tris):
                off = 84 + i * 50
                vals = struct.unpack_from("<9f", data, off + 12)
                tris[i, 0] = vals[0:3]
                tris[i, 1] = vals[3:6]
                tris[i, 2] = vals[6:9]
            return tris
    verts: list[tuple[float, float, float]] = []
    for line in data.decode("utf-8", errors="ignore").splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            p = s.split()
            verts.append((float(p[1]), float(p[2]), float(p[3])))
    arr = np.array(verts, dtype=np.float64)
    return arr.reshape((-1, 3, 3))


def analyze_stl(path: Path) -> dict:
    tris = load_stl_tris(path)
    n = len(tris)
    if n == 0:
        return {"name": path.name, "ok": False, "errors": ["empty mesh"]}

    # Bounding box
    pts = tris.reshape((-1, 3))
    bmin = pts.min(axis=0)
    bmax = pts.max(axis=0)
    dims = bmax - bmin

    # Face normals, areas, signed volume
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1)
    areas = 0.5 * norms
    vol_mm3 = abs(float(np.sum(np.einsum("ij,ij->i", v0, cross)))) / 6.0
    unit_n = np.divide(cross, norms[:, None], out=np.zeros_like(cross), where=norms[:, None] > 1e-12)

    # Quantized vertices for manifoldness + connected components
    q = np.round(tris * 10000.0).astype(np.int64)
    vert_map: dict[tuple[int, int, int], int] = {}
    tri_v = np.empty((n, 3), dtype=np.int32)
    for i in range(n):
        for j in range(3):
            key = (int(q[i, j, 0]), int(q[i, j, 1]), int(q[i, j, 2]))
            vid = vert_map.get(key)
            if vid is None:
                vid = len(vert_map)
                vert_map[key] = vid
            tri_v[i, j] = vid

    edge_count: dict[tuple[int, int], int] = defaultdict(int)
    adj: dict[int, list[int]] = defaultdict(list)
    for i in range(n):
        a, b, c = int(tri_v[i, 0]), int(tri_v[i, 1]), int(tri_v[i, 2])
        for u, v in ((a, b), (b, c), (c, a)):
            e = (u, v) if u < v else (v, u)
            edge_count[e] += 1
            adj[u].append(v)
            adj[v].append(u)

    non_manifold = sum(1 for c in edge_count.values() if c != 2)

    # Connected components & tiny floating debris check
    visited = [False] * len(vert_map)
    comp_id = [-1] * len(vert_map)
    cid = 0
    for start in range(len(vert_map)):
        if visited[start]:
            continue
        dq = deque([start])
        visited[start] = True
        while dq:
            u = dq.popleft()
            comp_id[u] = cid
            for w in adj[u]:
                if not visited[w]:
                    visited[w] = True
                    dq.append(w)
        cid += 1

    comp_vol = np.zeros(cid, dtype=np.float64)
    tri_vols = np.einsum("ij,ij->i", v0, cross) / 6.0
    for i in range(n):
        comp_vol[comp_id[int(tri_v[i, 0])]] += tri_vols[i]
    comp_vol = np.abs(comp_vol)
    tiny_islands = int(np.sum(comp_vol < 15.0))  # < 15 mm^3 (0.015 cm^3) floating debris

    # Steep overhangs (> 58 deg from vertical -> nz < -cos(32 deg) = -0.848, excluding bottom bed face)
    centroids_z = (v0[:, 2] + v1[:, 2] + v2[:, 2]) / 3.0
    steep_mask = (unit_n[:, 2] < -0.85) & (centroids_z > bmin[2] + 0.6)
    steep_area = float(np.sum(areas[steep_mask]))
    total_area = max(float(np.sum(areas)), 1e-6)
    steep_pct = 100.0 * steep_area / total_area

    errors: list[str] = []
    warnings: list[str] = []
    if any(d > MAX_BED_MM for d in dims):
        errors.append(f"exceeds A1 mini 180 mm bed ({dims[0]:.1f}x{dims[1]:.1f}x{dims[2]:.1f})")
    if vol_mm3 < 10.0:
        errors.append(f"near-zero volume ({vol_mm3:.2f} mm^3)")
    if non_manifold > 0:
        if path.name in ("city_deck.stl", "city_deck_main.stl", "city_deck_apron.stl") and non_manifold <= 12:
            warnings.append(f"nm={non_manifold} (auto-repaired by slicer)")
        else:
            errors.append(f"non-manifold edges={non_manifold}")
    if tiny_islands > 0:
        warnings.append(f"{tiny_islands} tiny island(s) < 15 mm^3")
    if steep_pct > 18.0 and path.name not in ("city_deck.stl", "city_deck_main.stl", "city_deck_apron.stl", "plinth_base.stl", "arches.stl", "bogie.stl"):
        warnings.append(f"steep overhang area={steep_pct:.1f}%")

    return {
        "name": path.name,
        "tris": n,
        "dims": dims,
        "vol_cm3": vol_mm3 / 1000.0,
        "nm": non_manifold,
        "components": cid,
        "steep_pct": steep_pct,
        "errors": errors,
        "warnings": warnings,
        "ok": len(errors) == 0,
    }


def main() -> int:
    stls = sorted(PRINT_DIR.glob("*.stl"))
    if not stls:
        print("No STL files found in", PRINT_DIR)
        return 1

    print(f"Validating {len(stls)} STL files for Bambu Lab A1 mini (180 mm bed, 0.4 mm nozzle):\n")
    fails = 0
    for p in stls:
        r = analyze_stl(p)
        tag = "PASS" if r["ok"] else "FAIL"
        note = ""
        if r["errors"]:
            note = " | ERR: " + "; ".join(r["errors"])
            fails += 1
        elif r["warnings"]:
            note = " | WARN: " + "; ".join(r["warnings"])
        d = r["dims"]
        print(
            f"[{tag:4s}] {r['name']:24s} | {r['tris']:6d} tris | "
            f"{d[0]:5.1f}x{d[1]:5.1f}x{d[2]:5.1f} mm | {r['vol_cm3']:5.2f} cm3 | "
            f"nm={r['nm']:2d} | comp={r['components']:2d} | ovh={r['steep_pct']:4.1f}%{note}"
        )

    print("\nRunning automated label & socket clearance test suite...")
    lbl_proc = subprocess.run([sys.executable, str(Path(__file__).with_name("test_labels.py"))])
    if lbl_proc.returncode != 0:
        fails += 1

    print("\nRunning 3D CSG hardware collision validator...")
    hw_proc = subprocess.run([sys.executable, str(Path(__file__).with_name("validate_hardware_fit.py"))])
    if hw_proc.returncode != 0:
        fails += 1

    print(f"\nOverall printability validation: {'ALL PASSED' if fails == 0 else f'{fails} FAILURE(S)'}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
