"""Shared geometry helpers, atomic STL export, manifold verification, and preview rendering.

Reads layout.toml and hardware constants directly from cad/diorama so every
printable part stays strictly locked to the massing and clearance authority.
"""

from __future__ import annotations

import math
import os
import struct
import subprocess
import sys
from pathlib import Path
from typing import Iterable

try:
    import numpy as np
except ImportError:  # pragma: no cover - optional when only querying CAD layout/topology
    np = None  # type: ignore[assignment]


def require_numpy():
    """Return numpy, or raise if this interpreter cannot import it.

    Layout and topology helpers can load without numpy. STL export, inspection,
    and mesh repair cannot.
    """
    if np is None:
        raise ImportError(
            "numpy is required to export or inspect STL files, "
            f"but it is not installed for {sys.executable}"
        )
    return np

CAD_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = CAD_DIR.parent
PRINT_DIR = PROJECT_DIR / "print"
SCAD_OUT_DIR = Path(__file__).resolve().parent / "scad_out"
PREVIEW_DIR = PRINT_DIR / "previews"

if str(CAD_DIR) not in sys.path:
    sys.path.insert(0, str(CAD_DIR))

from diorama import DioramaLayout, HardwareBuilder  # noqa: E402


def load_context() -> tuple[DioramaLayout, HardwareBuilder, dict]:
    """Load validated layout.toml, HardwareBuilder, and computed drive geometry."""
    layout = DioramaLayout.from_file(validate=True)
    hw = HardwareBuilder(layout)
    hw.check_clearances()
    drive = hw._drive_geometry()
    return layout, hw, drive


def fmt(v: float) -> str:
    """Format a float cleanly for OpenSCAD."""
    if abs(v) < 1e-7:
        return "0"
    return f"{v:.4f}".rstrip("0").rstrip(".")


def scad_poly2d(points: Iterable[tuple[float, float]]) -> str:
    pts = ", ".join(f"[{fmt(x)}, {fmt(y)}]" for x, y in points)
    return f"polygon(points=[{pts}]);"


def scad_box(x: float, y: float, z: float, w: float, d: float, h: float) -> str:
    return f"translate([{fmt(x)}, {fmt(y)}, {fmt(z)}]) cube([{fmt(w)}, {fmt(d)}, {fmt(h)}]);"


def scad_cyl(x: float, y: float, z: float, r: float, h: float, fn: int = 36) -> str:
    return f"translate([{fmt(x)}, {fmt(y)}, {fmt(z)}]) cylinder(h={fmt(h)}, r={fmt(r)}, $fn={fn});"


def scad_cone(x: float, y: float, z: float, r1: float, r2: float, h: float, fn: int = 36) -> str:
    return (
        f"translate([{fmt(x)}, {fmt(y)}, {fmt(z)}]) "
        f"cylinder(h={fmt(h)}, r1={fmt(r1)}, r2={fmt(r2)}, $fn={fn});"
    )


def scad_polyhedron(verts: list[list[float]], faces: list[list[int]]) -> str:
    """Emit an OpenSCAD polyhedron with guaranteed CW-from-outside face winding.

    OpenSCAD requires face vertex lists ordered clockwise when viewed from outside
    the solid (so (v1-v0) x (v2-v0) points INWARD toward the interior).
    """
    cx = sum(v[0] for v in verts) / len(verts)
    cy = sum(v[1] for v in verts) / len(verts)
    cz = sum(v[2] for v in verts) / len(verts)
    oriented: list[list[int]] = []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        ux, uy, uz = v1[0] - v0[0], v1[1] - v0[1], v1[2] - v0[2]
        vx, vy, vz = v2[0] - v0[0], v2[1] - v0[1], v2[2] - v0[2]
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        # Face center relative to solid centroid
        fcx = sum(verts[i][0] for i in f) / len(f) - cx
        fcy = sum(verts[i][1] for i in f) / len(f) - cy
        fcz = sum(verts[i][2] for i in f) / len(f) - cz
        # OpenSCAD expects (v1-v0)x(v2-v0) pointing INWARD (dot < 0)
        if nx * fcx + ny * fcy + nz * fcz > 0.0:
            oriented.append(list(reversed(f)))
        else:
            oriented.append(list(f))
    pts = ", ".join(f"[{fmt(v[0])}, {fmt(v[1])}, {fmt(v[2])}]" for v in verts)
    fcs = ", ".join("[" + ", ".join(str(i) for i in f) + "]" for f in oriented)
    return f"polyhedron(points=[{pts}], faces=[{fcs}], convexity=10);"


def scad_prism_from_2d(points: list[tuple[float, float]], z0: float, h: float) -> str:
    pts = ", ".join(f"[{fmt(x)}, {fmt(y)}]" for x, y in points)
    return f"translate([0, 0, {fmt(z0)}]) linear_extrude(height={fmt(h)}) polygon(points=[{pts}]);"


def scad_rounded_rect_2d(x0: float, y0: float, x1: float, y1: float, r: float, fn: int = 40) -> str:
    """OpenSCAD 2D rounded rectangle using hull of 4 corner circles."""
    r = max(min(r, (x1 - x0) / 2.0 - 1e-3, (y1 - y0) / 2.0 - 1e-3), 0.1)
    pts = [
        (x0 + r, y0 + r),
        (x1 - r, y0 + r),
        (x1 - r, y1 - r),
        (x0 + r, y1 - r),
    ]
    circles = " ".join(f"translate([{fmt(cx)}, {fmt(cy)}]) circle(r={fmt(r)}, $fn={fn});" for cx, cy in pts)
    return f"hull() {{ {circles} }}"


def _parse_stl_tris(path: Path) -> np.ndarray:
    """Read ASCII or binary STL into an (N, 3, 3) float32 array of triangles."""
    require_numpy()
    data = path.read_bytes()
    if len(data) >= 84:
        tri_count = struct.unpack_from("<I", data, 80)[0]
        if 84 + tri_count * 50 == len(data):
            dt = np.dtype(
                [("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")]
            )
            arr = np.frombuffer(data, dtype=dt, offset=84, count=tri_count)
            return arr["verts"].copy()

    # ASCII STL fallback
    verts: list[tuple[float, float, float]] = []
    for line in data.decode("utf-8", errors="ignore").splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            parts = s.split()
            verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
    n = len(verts) // 3
    if n == 0:
        return np.zeros((0, 3, 3), dtype=np.float32)
    return np.array(verts[: n * 3], dtype=np.float32).reshape((n, 3, 3))


def _write_binary_stl(path: Path, tris: np.ndarray, header_text: str) -> None:
    """Write an (N, 3, 3) triangle array as compact binary STL."""
    require_numpy()
    n = tris.shape[0]
    u = tris[:, 1, :] - tris[:, 0, :]
    v = tris[:, 2, :] - tris[:, 0, :]
    normals = np.cross(u, v)
    lens = np.linalg.norm(normals, axis=1, keepdims=True)
    lens[lens == 0] = 1.0
    normals = (normals / lens).astype(np.float32)

    dt = np.dtype([("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")])
    out = np.zeros(n, dtype=dt)
    out["normal"] = normals
    out["verts"] = tris.astype(np.float32)
    out["attr"] = 0

    header = header_text.encode("ascii", errors="ignore")[:80].ljust(80, b" ")
    with path.open("wb") as fh:
        fh.write(header)
        fh.write(struct.pack("<I", n))
        fh.write(out.tobytes())


def inspect_stl(path: Path) -> dict:
    """Compute bounding box, triangle count, volume, and edge manifoldness of an STL."""
    require_numpy()
    tris = _parse_stl_tris(path)
    n = int(tris.shape[0])
    if n == 0:
        return {
            "name": path.name,
            "triangles": 0,
            "valid": False,
            "error": "empty mesh",
        }
    flat = tris.reshape(-1, 3)
    vmin = flat.min(axis=0)
    vmax = flat.max(axis=0)
    size = vmax - vmin

    # Signed volume via tetrahedra from origin
    v0, v1, v2 = tris[:, 0].astype(np.float64), tris[:, 1].astype(np.float64), tris[:, 2].astype(np.float64)
    vol_mm3 = float(np.sum(np.einsum("ij,ij->i", v0, np.cross(v1, v2))) / 6.0)

    # Edge manifoldness check (quantized to 1e-4 mm)
    q = np.round(tris * 1e4).astype(np.int64)
    e01 = np.stack([q[:, 0], q[:, 1]], axis=1)
    e12 = np.stack([q[:, 1], q[:, 2]], axis=1)
    e20 = np.stack([q[:, 2], q[:, 0]], axis=1)
    edges = np.concatenate([e01, e12, e20], axis=0)
    # Canonical undirected edge
    a = edges[:, 0]
    b = edges[:, 1]
    swap = (a[:, 0] > b[:, 0]) | ((a[:, 0] == b[:, 0]) & (a[:, 1] > b[:, 1])) | (
        (a[:, 0] == b[:, 0]) & (a[:, 1] == b[:, 1]) & (a[:, 2] > b[:, 2])
    )
    u_a = np.where(swap[:, None], b, a)
    u_b = np.where(swap[:, None], a, b)
    undir = np.concatenate([u_a, u_b], axis=1)
    _, counts = np.unique(undir, axis=0, return_counts=True)
    non_manifold_edges = int(np.sum(counts != 2))

    fits_a1_mini = bool(size[0] <= 180.0 and size[1] <= 180.0 and size[2] <= 180.0)
    return {
        "name": path.name,
        "triangles": n,
        "min": [round(float(x), 3) for x in vmin],
        "max": [round(float(x), 3) for x in vmax],
        "size": [round(float(x), 3) for x in size],
        "volume_cm3": round(vol_mm3 / 1000.0, 2),
        "non_manifold_edges": non_manifold_edges,
        "manifold": non_manifold_edges == 0 and vol_mm3 > 0.0,
        "fits_a1_mini": fits_a1_mini,
    }


def export_scad_to_stl(scad_source: str, name: str, *, quiet: bool = False) -> dict:
    """Write .scad source, render via OpenSCAD to temp file, convert to binary STL, and atomically publish."""
    require_numpy()
    SCAD_OUT_DIR.mkdir(parents=True, exist_ok=True)
    PRINT_DIR.mkdir(parents=True, exist_ok=True)

    scad_path = SCAD_OUT_DIR / f"{name}.scad"
    scad_path.write_text(scad_source, encoding="utf-8")

    raw_tmp = PRINT_DIR / f".{name}.raw.stl.tmp"
    bin_tmp = PRINT_DIR / f".{name}.stl.tmp"
    final_stl = PRINT_DIR / f"{name}.stl"

    cmd = ["openscad", "--export-format=binstl", "-o", str(raw_tmp), str(scad_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"OpenSCAD failed for {name}:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )

    tris = _parse_stl_tris(raw_tmp)
    if tris.shape[0] == 0:
        raise RuntimeError(
            f"OpenSCAD produced empty STL for {name}.\nSTDERR:\n{proc.stderr}"
        )

    if name in {"city_deck_main", "city_deck"}:
        from .road_marks import imprint_flat_road_marks

        tris = imprint_flat_road_marks(tris)

    _write_binary_stl(bin_tmp, tris, f"System Diorama - {name} (Bambu Lab A1 mini)")
    if raw_tmp.exists():
        raw_tmp.unlink()
    os.replace(bin_tmp, final_stl)

    stats = inspect_stl(final_stl)
    if not quiet:
        status = "MANIFOLD" if stats["manifold"] else f"WARN(nm={stats['non_manifold_edges']})"
        s = stats["size"]
        print(
            f"[STL] {final_stl.name:20s} | {stats['triangles']:7d} tris | "
            f"{s[0]:6.2f}x{s[1]:6.2f}x{s[2]:6.2f} mm | {stats['volume_cm3']:6.2f} cm3 | {status}"
        )
        if proc.stderr.strip():
            # Surface any CGAL / OpenSCAD warnings concisely
            warn_lines = [ln for ln in proc.stderr.splitlines() if "WARNING" in ln or "ERROR" in ln]
            for ln in warn_lines[:5]:
                print(f"      openscad: {ln}")
    return stats


def render_preview_png(
    scad_path: Path,
    out_png: Path,
    camera: str,
    *,
    projection: str = "p",
    imgsize: str = "1400,900",
    colorscheme: str = "Tomorrow",
) -> Path:
    """Render a headless OpenSCAD preview PNG."""
    out_png.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "openscad",
        "--preview",
        "--csglimit=500000",
        f"--projection={projection}",
        f"--camera={camera}",
        f"--imgsize={imgsize}",
        f"--colorscheme={colorscheme}",
        "-o",
        str(out_png),
        str(scad_path),
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True)
    return out_png
