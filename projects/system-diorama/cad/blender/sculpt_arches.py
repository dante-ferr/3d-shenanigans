"""Hero Sculpt 3: Ornamented snap-in skybridge lintels (print/arches.stl).

Refines both arch lintels (8-to-9 and 3-to-tower) with:
- Sculpted radial stone voussoir arch rings + tapered beveled central keystones on E & W faces
- Multi-stepped beveled cornice & string-course moldings with corbel dentil blocks
- Beveled recessed decorative side panels (8-to-9) and arched gallery windows with sills &
  keystones + standing-seam pitched skybridge roof (3-to-tower)
- Exact snap-in end tenons (0.25 mm clearance) and flat E/W side-lay zero-support printability!
"""

from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix

from .common import (
    bool_diff_collection,
    bool_op,
    bool_union_collection,
    export_stl_atomic,
    load_layout_context,
    make_box_obj,
    make_cyl_obj,
    make_extruded_poly_obj,
    make_prism_obj,
    object_from_bmesh,
    reset_scene,
)


def _make_voussoir_ring(
    prefix: str,
    x0: float,
    w: float,
    cy: float,
    z_center: float,
    r_soffit: float,
    n_blocks: int = 9,
    max_angle_deg: float = 29.0,
    z_cap: float = 999.0,
) -> list[bpy.types.Object]:
    """Build radial beveled stone voussoir wedges + taller central keystone on E & W arch faces."""
    parts: list[bpy.types.Object] = []
    # Leave narrow crisp mortar reveals between adjacent voussoirs
    total_span = math.radians(2.0 * max_angle_deg)
    step = total_span / n_blocks
    gap = math.radians(0.85)
    mid_idx = n_blocks // 2

    for k in range(n_blocks):
        a0 = -total_span / 2.0 + k * step + gap * 0.5
        a1 = -total_span / 2.0 + (k + 1) * step - gap * 0.5
        is_key = (k == mid_idx)
        r_in = r_soffit - 0.10
        r_out = r_soffit + (1.72 if is_key else 1.05)
        # Flush to outer x0..x0+w on keystone, subtly stepped 0.10 mm inset on flanking voussoirs
        x_ins = 0.0 if is_key else 0.08
        xa, xb = x0 + x_ins, x0 + w - x_ins

        def pt_yz(r: float, ang: float) -> tuple[float, float]:
            yy = cy + r * math.sin(ang)
            zz = min(z_center + r * math.cos(ang), z_cap)
            return (yy, zz)

        poly = [
            pt_yz(r_in, a0),
            pt_yz(r_in, a1),
            pt_yz(r_out, a1),
            pt_yz(r_out, a0),
        ]
        parts.append(
            make_extruded_poly_obj(
                f"{prefix}_vous_{k}",
                poly,
                axis="X",
                start=xa,
                length=(xb - xa),
                bevel=0.07,
                bevel_segs=1,
            )
        )
    return parts


def _build_arch_8_to_9(z0: float) -> bpy.types.Object:
    """Arch 8-to-9: ornate classical stone footbridge (x=67..73, y=14..25, z_clear=48.7, z_top=52.7).

    Features radial stone voussoirs, tapered keystone, dentil cornice, balustraded side
    parapets with corner & central capstone piers, and a stone-paved recessed top walkway!
    """
    ax, ay, aw, ad = 67.0, 14.0, 6.0, 11.0
    azb, azt = z0 + 8.0, z0 + 12.0   # 48.7..52.7
    acy = ay + ad / 2.0              # 19.5
    z_deck = azt - 0.92              # 51.78 (recessed bridge deck floor, leaving 0.92 mm for balustrade & piers!)

    # Main lintel body inset 0.34 mm on E & W so pilasters, voussoirs, keystone & cornice pop!
    body = make_box_obj("a1_body", ax + 0.34, ay, azb - 0.85, ax + aw - 0.34, ay + ad, z_deck)

    add_parts: list[bpy.types.Object] = [
        # End stone pilaster strips flush with x=67 and x=73 (rock-solid flat bed contact for side-lay printing!)
        make_box_obj("a1_pil_s", ax, ay, azb - 0.85, ax + aw, ay + 1.15, z_deck, bevel=0.10, bevel_segs=2),
        make_box_obj("a1_pil_n", ax, ay + ad - 1.15, azb - 0.85, ax + aw, ay + ad, z_deck, bevel=0.10, bevel_segs=2),
        # Stepped molded bridge deck cornice (flush to x=67..73, z = 51.34..51.84)
        make_box_obj("a1_cornice_sub", ax + 0.14, ay, z_deck - 0.62, ax + aw - 0.14, ay + ad, z_deck - 0.28, bevel=0.07, bevel_segs=1),
        make_box_obj("a1_cornice_deck", ax, ay, z_deck - 0.34, ax + aw, ay + ad, z_deck + 0.06, bevel=0.12, bevel_segs=2),
        # Exact snap-in end tenons (4.0 x 2.2 x 1.2 mm, 0.25 mm clearance) with tiny assembly tip chamfer
        make_box_obj("a1_tenon_s", ax + 1.0, ay - 1.20, azb + 0.90, ax + 5.0, ay + 0.20, azb + 3.10, bevel=0.12, bevel_segs=1),
        make_box_obj("a1_tenon_n", ax + 1.0, ay + ad - 0.20, azb + 0.90, ax + 5.0, ay + ad + 1.20, azb + 3.10, bevel=0.12, bevel_segs=1),
    ]

    # Chunky dentil corbel brackets tucked beneath the cornice on both E & W faces
    for k in range(7):
        dy = ay + 1.55 + k * (ad - 3.10) / 6.0
        if abs(dy - acy) < 1.15:
            continue  # leave clean room for central keystone!
        add_parts.append(
            make_box_obj(
                f"a1_dent_{k}",
                ax + 0.08, dy - 0.32, z_deck - 0.86,
                ax + aw - 0.08, dy + 0.32, z_deck - 0.32,
                bevel=0.06, bevel_segs=1,
            )
        )

    # Radial stone voussoir arch ring + prominent beveled central keystone
    add_parts.extend(
        _make_voussoir_ring(
            "a1", ax, aw, acy, azb - 9.20, 9.75,
            n_blocks=9, max_angle_deg=29.0, z_cap=z_deck - 0.30,
        )
    )

    # Ornate top classical balustraded parapets along BOTH E & W edges (z = 51.78..52.70!)
    # Keeps flat flush outer contact at x=67.0 and x=73.0 for zero-support side-lay printing!
    par_t = 1.05
    for side_idx, (px0, px1) in enumerate(((ax, ax + par_t), (ax + aw - par_t, ax + aw))):
        # Lower balustrade plinth rail & molded top handrail coping (z = 52.28..52.54)
        add_parts.append(make_box_obj(f"a1_par_bot_{side_idx}", px0 + 0.04, ay + 0.15, z_deck - 0.02, px1 - 0.04, ay + ad - 0.15, z_deck + 0.24, bevel=0.06, bevel_segs=1))
        add_parts.append(make_box_obj(f"a1_par_top_{side_idx}", px0, ay + 0.10, azt - 0.42, px1, ay + ad - 0.10, azt - 0.16, bevel=0.09, bevel_segs=2))

        # 3 chunky sculpted stone piers per side (South end, Center keystone pedestal, North end) reaching z_top = 52.70!
        for p_idx, (py0, py1) in enumerate(((ay, ay + 1.35), (acy - 0.82, acy + 0.82), (ay + ad - 1.35, ay + ad))):
            add_parts.append(make_box_obj(f"a1_pier_{side_idx}_{p_idx}", px0, py0, z_deck - 0.04, px1, py1, azt - 0.12, bevel=0.09, bevel_segs=2))
            # Beveled pyramidal capstone finial topping each pier strictly at z_top = 52.70!
            add_parts.append(make_box_obj(f"a1_pcap_{side_idx}_{p_idx}", px0 + 0.12, py0 + 0.12, azt - 0.22, px1 - 0.12, py1 - 0.12, azt, bevel=0.09, bevel_segs=2))

        # Sculpted miniature stone balusters marching between the piers (0.68 mm wide, 100% 0.4 mm printable!)
        for span_idx, (sy0, sy1) in enumerate(((ay + 1.55, acy - 1.00), (acy + 1.00, ay + ad - 1.55))):
            n_bal = 3
            for bi in range(n_bal):
                by_c = sy0 + (bi + 0.5) * (sy1 - sy0) / n_bal
                add_parts.append(
                    make_box_obj(
                        f"a1_bal_{side_idx}_{span_idx}_{bi}",
                        px0 + 0.14, by_c - 0.30, z_deck + 0.14,
                        px1 - 0.14, by_c + 0.30, azt - 0.32,
                        bevel=0.08, bevel_segs=2,
                    )
                )

    # Sculpted stone-paved bridge walkway flagstones between the two parapets (x = 68.10..71.90)
    n_pave = 7
    for pi in range(n_pave):
        py_c = ay + 1.05 + pi * (ad - 2.10) / (n_pave - 1)
        add_parts.append(
            make_box_obj(
                f"a1_pave_{pi}",
                ax + par_t + 0.08, py_c - 0.44, z_deck - 0.05,
                ax + aw - par_t - 0.08, py_c + 0.44, z_deck + 0.26,
                bevel=0.08, bevel_segs=1,
            )
        )

    # Subtle sculpted recessed panel frames flanking the keystone on E & W
    for py in (ay + 1.45, acy + 1.75):
        add_parts.append(
            make_box_obj(
                f"a1_pframe_{py:.1f}",
                ax + 0.16, py, azb + 1.10,
                ax + aw - 0.16, py + 2.30, z_deck - 0.72,
                bevel=0.08, bevel_segs=1,
            )
        )

    bool_union_collection(body, add_parts, solver="MANIFOLD", delete_added=True)

    # Cuts: Smooth segmental arch soffit + crisp beveled recessed side panels
    soffit = make_cyl_obj("a1_soffit", acy, azb - 9.20, ax - 1.0, aw + 2.0, 9.75, segs=64, axis="X")
    cuts = [soffit]
    for py in (ay + 1.78, acy + 2.08):
        cuts.append(make_box_obj(f"a1_pan_w_{py:.1f}", ax - 0.20, py, azb + 1.38, ax + 0.68, py + 1.64, z_deck - 0.96, bevel=0.08, bevel_segs=1))
        cuts.append(make_box_obj(f"a1_pan_e_{py:.1f}", ax + aw - 0.68, py, azb + 1.38, ax + aw + 0.20, py + 1.64, z_deck - 0.96, bevel=0.08, bevel_segs=1))

    bool_diff_collection(body, cuts, solver="MANIFOLD", delete_cutters=True)
    return body


def _build_arch_3_to_tower(z0: float) -> bpy.types.Object:
    """Arch 3-to-tower: x=110..116 (w=6), y=53..64 (d=11), z_clear=48.7, z_top=56.7."""
    ax, ay, aw, ad = 110.0, 53.0, 6.0, 11.0
    azb, azt = z0 + 8.0, z0 + 16.0   # 48.7..56.7
    acy = ay + ad / 2.0              # 58.5
    z_roof0 = azt - 1.50             # 55.20 (matches preview_colors.json 55.22 split!)

    # Main 2-story skybridge gallery body (inset 0.34 mm on E/W)
    body = make_box_obj("a2_body", ax + 0.34, ay, azb - 1.0, ax + aw - 0.34, ay + ad, z_roof0 + 0.15)

    add_parts: list[bpy.types.Object] = [
        # End corner pilasters flush to x=110..116 (flat bed contact for zero-support side-lay printing!)
        make_box_obj("a2_pil_s", ax, ay, azb - 1.0, ax + aw, ay + 1.15, z_roof0 + 0.05, bevel=0.10, bevel_segs=2),
        make_box_obj("a2_pil_n", ax, ay + ad - 1.15, azb - 1.0, ax + aw, ay + ad, z_roof0 + 0.05, bevel=0.10, bevel_segs=2),
        # Center pilaster mullion between the 2 arched gallery windows
        make_box_obj("a2_pil_mid", ax + 0.14, acy - 0.55, azb + 2.35, ax + aw - 0.14, acy + 0.55, z_roof0 - 0.50, bevel=0.08, bevel_segs=1),
        # Molded beveled mid string course & upper eave cornice
        make_box_obj("a2_string", ax, ay, azb + 2.25, ax + aw, ay + ad, azb + 2.90, bevel=0.12, bevel_segs=2),
        make_box_obj("a2_eave", ax, ay, z_roof0 - 0.62, ax + aw, ay + ad, z_roof0 + 0.05, bevel=0.12, bevel_segs=2),
        # Exact snap-in end tenons (4.0 x 4.5 x 1.2 mm, 0.25 mm clearance)
        make_box_obj("a2_tenon_s", ax + 1.0, ay - 1.20, azb + 1.75, ax + 5.0, ay + 0.20, azb + 6.25, bevel=0.12, bevel_segs=1),
        make_box_obj("a2_tenon_n", ax + 1.0, ay + ad - 0.20, azb + 1.75, ax + 5.0, ay + ad + 1.20, azb + 6.25, bevel=0.12, bevel_segs=1),
    ]

    # Radial stone voussoir arch ring + central keystone under mid string course
    add_parts.extend(
        _make_voussoir_ring(
            "a2", ax, aw, acy, azb - 9.00, 9.55,
            n_blocks=9, max_angle_deg=29.0, z_cap=azb + 2.38,
        )
    )

    # Chunky dentil corbels under upper eave cornice
    for k in range(6):
        dy = ay + 1.70 + k * (ad - 3.40) / 5.0
        add_parts.append(make_box_obj(f"a2_dent_{k}", ax + 0.08, dy - 0.34, z_roof0 - 0.94, ax + aw - 0.08, dy + 0.34, z_roof0 - 0.56, bevel=0.06, bevel_segs=1))

    # Molded window sills & crown keystones for the 2 arched gallery windows on each side
    for wy in (ay + 3.10, ay + ad - 3.10):
        add_parts.append(make_box_obj(f"a2_sill_{wy:.1f}", ax + 0.06, wy - 1.15, azb + 2.95, ax + aw - 0.06, wy + 1.15, azb + 3.30, bevel=0.07, bevel_segs=1))
        add_parts.append(make_box_obj(f"a2_wkey_{wy:.1f}", ax + 0.08, wy - 0.32, azb + 5.15, ax + aw - 0.08, wy + 0.32, azb + 5.82, bevel=0.06, bevel_segs=1))

    # Shallow pitched skybridge roof (z = 55.20..56.70) with standing-seam ribs & beveled ridge cap!
    r_verts = [
        (ax, ay, z_roof0),
        (ax + aw, ay, z_roof0),
        (ax + aw, ay + ad, z_roof0),
        (ax, ay + ad, z_roof0),
        (ax + aw / 2.0, ay, azt - 0.14),
        (ax + aw / 2.0, ay + ad, azt - 0.14),
    ]
    r_faces = [(0, 3, 2, 1), (0, 4, 5, 3), (1, 2, 5, 4), (0, 1, 4), (2, 3, 5)]
    add_parts.append(make_prism_obj("a2_roof", r_verts, r_faces, bevel=0.10, bevel_segs=2))
    # Beveled ridge roll along Y (reaches exact z_top = 56.70)
    add_parts.append(make_box_obj("a2_ridge", ax + aw / 2.0 - 0.34, ay + 0.06, azt - 0.42, ax + aw / 2.0 + 0.34, ay + ad - 0.06, azt, bevel=0.12, bevel_segs=2))
    # Standing-seam roof ribs running down both roof slopes
    for k in range(5):
        ry = ay + 1.45 + k * (ad - 2.90) / 4.0
        rib_v = [
            (ax + 0.08, ry - 0.22, z_roof0 - 0.02),
            (ax + aw - 0.08, ry - 0.22, z_roof0 - 0.02),
            (ax + aw - 0.08, ry + 0.22, z_roof0 - 0.02),
            (ax + 0.08, ry + 0.22, z_roof0 - 0.02),
            (ax + aw / 2.0, ry - 0.18, azt - 0.04),
            (ax + aw / 2.0, ry + 0.18, azt - 0.04),
        ]
        add_parts.append(make_prism_obj(f"a2_rrib_{k}", rib_v, r_faces, bevel=0.04, bevel_segs=1))

    bool_union_collection(body, add_parts, solver="MANIFOLD", delete_added=True)

    # Cuts: Smooth segmental arch soffit + 2 recessed arched gallery windows on each side (W & E)
    cuts: list[bpy.types.Object] = [
        make_cyl_obj("a2_soffit", acy, azb - 9.00, ax - 1.0, aw + 2.0, 9.55, segs=64, axis="X")
    ]
    for wy in (ay + 3.10, ay + ad - 3.10):
        # Arched window silhouette in (Y, Z) extruded along X
        win_w = 1.72
        rect_h = 1.32
        arch_r = win_w / 2.0
        z_wb = azb + 3.25
        poly = [(wy - arch_r, z_wb), (wy + arch_r, z_wb)]
        for s in range(13):
            ang = math.pi * s / 12.0
            poly.append((wy + arch_r * math.cos(ang), z_wb + rect_h + arch_r * math.sin(ang)))
        # West face cut (0.75 mm deep) and East face cut (0.75 mm deep)
        cuts.append(make_extruded_poly_obj(f"a2_win_w_{wy:.1f}", poly, axis="X", start=ax - 0.25, length=1.18))
        cuts.append(make_extruded_poly_obj(f"a2_win_e_{wy:.1f}", poly, axis="X", start=ax + aw - 0.93, length=1.18))

    bool_diff_collection(body, cuts, solver="MANIFOLD", delete_cutters=True)
    return body


def build_arches() -> dict:
    reset_scene()
    L, _hw, _specs, _touch = load_layout_context()
    z0 = float(L.plinth["h"]) + L.curb   # 40.70

    a1 = _build_arch_8_to_9(z0)
    a2 = _build_arch_3_to_tower(z0)

    # Combine both disjoint lintels into one object (2 components, zero overlap -> MANIFOLD!)
    bool_op(a1, a2, operation="UNION", solver="MANIFOLD", delete_cutter=True)
    return export_stl_atomic(a1, "arches.stl")
