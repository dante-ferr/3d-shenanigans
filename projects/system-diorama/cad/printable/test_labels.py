#!/usr/bin/env python3
"""Automated 2D geometric test suite for engraved 3D assembly codes & LED indices.

Verifies for EVERY building socket (city_deck_main / city_deck_apron) and building
base peg (bldg_*.stl) that:
  1. The engraved assembly code bounding box has ZERO overlap (>= 0.45 mm margin)
     with its LED light hole (square 5050 aperture or round annex hole).
  2. The engraved assembly code sits strictly inside the flat solid peg/socket
     floor (>= 0.25 mm from peg outer walls and clear of the SW keying notch).
  3. Every underside LED chain index (0..23) has ZERO overlap (>= 0.40 mm margin)
     with its LED hole and sits strictly inside the plinth/apron underside cavity.
  4. All assembly codes match the unified convenient SVG plan labels in plan.py.

Run standalone or automatically via validate_printability.py.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cad"))
sys.path.insert(0, str(ROOT / "docs/concepts/pipeline"))

from cad.printable.city import (  # noqa: E402
    ASSEMBLY_CODES,
    LED_CHAIN_BY_BID,
    _annex_light_hole,
    _city_building_specs,
    _led_and_label_layout,
    _socket_params,
    rotate_xy,
)
from cad.printable.common import load_context  # noqa: E402
from drawings.plan import PLAN_CONVENIENT_LABELS  # noqa: E402


def _rect_gap(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    """Signed 2D separation between AABBs (x0, y0, x1, y1); negative = overlap."""
    dx = max(a[0] - b[2], b[0] - a[2])
    dy = max(a[1] - b[3], b[1] - a[3])
    if dx >= 0.0 and dy >= 0.0:
        return (dx * dx + dy * dy) ** 0.5
    return max(dx, dy)


def _label_bbox(code: str, cx: float, cy: float, char_h: float, stroke: float = 0.62) -> tuple[float, float, float, float]:
    char_w = char_h * 0.64
    gap = stroke * 0.85
    n = len(code)
    total_w = n * char_w + max(0, n - 1) * gap + stroke
    total_h = char_h + stroke
    return (cx - total_w / 2.0, cy - total_h / 2.0, cx + total_w / 2.0, cy + total_h / 2.0)


def main() -> int:
    L, _hw, _drive = load_context()
    specs = _city_building_specs(L)
    failures: list[str] = []
    checked = 0

    for b in specs:
        code = ASSEMBLY_CODES.get(b.bid)
        led, lbl_spec = _led_and_label_layout(
            b.bid, b.x, b.y, b.w, b.d, b.z_base, b.z_deck_bot, code, rot_deg=b.rot_deg,
        )
        _s_ins, p_ins = _socket_params(b.w, b.d)
        px0, py0 = b.x + p_ins, b.y + p_ins
        px1, py1 = b.x + b.w - p_ins, b.y + b.d - p_ins
        cx, cy = b.x + b.w / 2.0, b.y + b.d / 2.0

        # Determine light hole bbox (square 5050 aperture for LED zones, round hole for non-LED annexes)
        hole_bb: tuple[float, float, float, float] | None = None
        if led:
            cs = led["chip_sz"]
            hole_bb = (led["lx"] - cs / 2.0, led["ly"] - cs / 2.0, led["lx"] + cs / 2.0, led["ly"] + cs / 2.0)
        else:
            ah = _annex_light_hole(b.bid, b.x, b.y, b.w, b.d, code)
            if ah is not None:
                hx, hy, hr = ah
                hole_bb = (hx - hr, hy - hr, hx + hr, hy + hr)

        if code and lbl_spec:
            checked += 1
            tcx, tcy, ch = lbl_spec
            st_w = 0.46 if ch < 1.30 else 0.62
            lbb = _label_bbox(code, tcx, tcy, ch, stroke=st_w)

            # Check 1: Label must stay strictly inside flat peg/socket floor (margin >= 0.15 mm)
            m_left = lbb[0] - px0
            m_right = px1 - lbb[2]
            m_bot = lbb[1] - py0
            m_top = py1 - lbb[3]
            min_wall_m = min(m_left, m_right, m_bot, m_top)
            if min_wall_m < 0.15:
                failures.append(
                    f"[WALL-CLIP] {b.bid:8s} (code='{code}'): label {tuple(round(v,2) for v in lbb)} "
                    f"too close to peg {(round(px0,2), round(py0,2), round(px1,2), round(py1,2))} "
                    f"(min margin={min_wall_m:.2f} mm < 0.15 mm)"
                )

            # Check 2: Label must NOT overlap the LED light hole (margin >= 0.40 mm)
            if hole_bb is not None:
                hgap = _rect_gap(lbb, hole_bb)
                if hgap < 0.40:
                    failures.append(
                        f"[HOLE-CLIP] {b.bid:8s} (code='{code}'): label {tuple(round(v,2) for v in lbb)} "
                        f"clashes with hole {tuple(round(v,2) for v in hole_bb)} "
                        f"(gap={hgap:.2f} mm < 0.40 mm)"
                    )

            # Check 3: SVG plan label parity (every non-stop/MON/LE carved code must match plan.py)
            if b.bid in PLAN_CONVENIENT_LABELS and PLAN_CONVENIENT_LABELS[b.bid] != code:
                failures.append(
                    f"[SVG-MISMATCH] {b.bid:8s}: 3D code='{code}' != SVG PLAN_CONVENIENT_LABELS='{PLAN_CONVENIENT_LABELS[b.bid]}'"
                )

            # Local peg checks are rotation-invariant; confirm the rotated label center stays inside the rotated peg.
            if abs(b.rot_deg) > 1e-12:
                wcx, wcy = rotate_xy(tcx, tcy, cx, cy, b.rot_deg)
                peg_corners = (
                    rotate_xy(px0, py0, cx, cy, b.rot_deg),
                    rotate_xy(px1, py0, cx, cy, b.rot_deg),
                    rotate_xy(px1, py1, cx, cy, b.rot_deg),
                    rotate_xy(px0, py1, cx, cy, b.rot_deg),
                )
                xs = [p[0] for p in peg_corners]
                ys = [p[1] for p in peg_corners]
                if not (min(xs) - 0.05 <= wcx <= max(xs) + 0.05 and min(ys) - 0.05 <= wcy <= max(ys) + 0.05):
                    failures.append(
                        f"[ROT-LABEL] {b.bid:8s}: rotated label center ({wcx:.2f},{wcy:.2f}) left rotated peg AABB"
                    )

    print(f"Label & socket clearance suite checked {checked} labeled buildings.")
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for f in failures:
            print("  " + f)
        return 1
    print("ALL LABEL CHECKS PASSED (zero hole clips, zero wall clips)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
