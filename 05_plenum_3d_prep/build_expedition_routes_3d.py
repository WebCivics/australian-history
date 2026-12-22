#!/usr/bin/env python3
"""
Build genuine 3D terrain-grounded historical expedition route tracks & survey cairns
from the georeferenced archival maps (Lhotsky 1834 / Andrews 1977, McFarlane 1835-36 /
Strzelecki 1840, Arrowsmith 1842 / Bundian Way) draped directly onto the real
Copernicus GLO-30 DEM heightfield.

Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
import trimesh
from PIL import Image


def load_dem_sampler(grid_path: Path):
    data = json.loads(grid_path.read_text(encoding="utf-8"))
    half = float(data["half_size"])
    n = int(data["n"])
    heights = np.array(data["heights"], dtype=np.float64).reshape((n, n))

    def sample(x: float, z: float) -> float:
        u = ((x + half) / (2.0 * half)) * (n - 1)
        v = ((z + half) / (2.0 * half)) * (n - 1)
        u = max(0.0, min(n - 1.0001, u))
        v = max(0.0, min(n - 1.0001, v))
        i0, j0 = int(u), int(v)
        fu, fv = u - i0, v - j0
        h00 = heights[j0, i0]
        h10 = heights[j0, i0 + 1]
        h01 = heights[j0 + 1, i0]
        h11 = heights[j0 + 1, i0 + 1]
        return float((h00 * (1 - fu) + h10 * fu) * (1 - fv) + (h01 * (1 - fu) + h11 * fu) * fv)

    return sample


def catmull_rom_chain(pts: list[tuple[float, float]], samples_per_seg: int = 28) -> np.ndarray:
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0 = np.array(p[i - 1], dtype=np.float64)
        p1 = np.array(p[i], dtype=np.float64)
        p2 = np.array(p[i + 1], dtype=np.float64)
        p3 = np.array(p[i + 2], dtype=np.float64)
        for s in range(samples_per_seg):
            t = s / samples_per_seg
            t2, t3 = t * t, t * t * t
            pos = 0.5 * (
                (2.0 * p1)
                + (-p0 + p2) * t
                + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
                + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
            )
            out.append(pos)
    out.append(np.array(pts[-1], dtype=np.float64))
    return np.array(out, dtype=np.float64)


def build_ribbon_and_cairns(
    waypoints: list[tuple[float, float]],
    cairn_indices: list[int],
    sample_y,
    half_width: float = 1.25,
    lift_center: float = 0.14,
    lift_edge: float = 0.04,
) -> tuple[trimesh.Trimesh, np.ndarray]:
    curve = catmull_rom_chain(waypoints, samples_per_seg=26)
    n_pts = len(curve)
    verts = []
    uvs = []
    faces = []

    # 4-column cross-section per curve point: outer-left, inner-left, inner-right, outer-right
    # so the track hugs uneven cross-slopes cleanly without floating edges.
    offsets = [-half_width, -half_width * 0.45, half_width * 0.45, half_width]
    lifts = [lift_edge, lift_center, lift_center, lift_edge]
    u_coords = [0.0, 0.28, 0.72, 1.0]

    dist_acc = 0.0
    for i in range(n_pts):
        if i > 0:
            dist_acc += float(np.linalg.norm(curve[i] - curve[i - 1]))
        if i == 0:
            tang = curve[1] - curve[0]
        elif i == n_pts - 1:
            tang = curve[-1] - curve[-2]
        else:
            tang = curve[i + 1] - curve[i - 1]
        tlen = float(np.linalg.norm(tang))
        if tlen < 1e-6:
            tang = np.array([1.0, 0.0])
        else:
            tang = tang / tlen
        # Right normal in XZ plane
        right = np.array([-tang[1], tang[0]])

        cx, cz = float(curve[i, 0]), float(curve[i, 1])
        for off, lf, u in zip(offsets, lifts, u_coords):
            px = cx + right[0] * off
            pz = cz + right[1] * off
            gy = sample_y(px, pz)
            # Follow the actual Copernicus DEM ground & shallow cobble river-ford bed naturally (no floating bridge)
            py = gy + lf
            verts.append([px, py, pz])
            uvs.append([u, dist_acc * 0.22])

    for i in range(n_pts - 1):
        row0 = i * 4
        row1 = (i + 1) * 4
        for c in range(3):
            a, b = row0 + c, row0 + c + 1
            d, e = row1 + c, row1 + c + 1
            faces.append([a, d, b])
            faces.append([b, d, e])

    # Add stacked granite survey cairns + weathered timber blaze posts at key dry-land historical waypoints
    for idx in cairn_indices:
        wx, wz = waypoints[idx]
        # Offset cairn to dry bank side of track (+2.2m) so it flanks the trail cleanly
        cx, cz = wx + 2.2, wz - 1.4
        cy = sample_y(cx, cz)
        if cy < 1.25:
            # Move onto dry eastern bank if near river ford
            cx += 6.5
            cy = sample_y(cx, cz)
        if cy < 1.25:
            continue

        # Base stone cairn (3 stacked slightly irregular rocks)
        for layer, (rad, h_off) in enumerate([(0.68, 0.22), (0.48, 0.56), (0.32, 0.84)]):
            rock = trimesh.creation.icosphere(subdivisions=1, radius=rad)
            rv = rock.vertices.copy()
            rv[:, 1] *= 0.58
            rv += np.array([cx, cy + h_off, cz])
            base_v = len(verts)
            verts.extend(rv.tolist())
            for pt in rv:
                uvs.append([float(pt[0] * 0.45 + pt[2] * 0.35), float(pt[1] * 0.55 + pt[2] * 0.25)])
            faces.extend((rock.faces + base_v).tolist())

        # Survey blaze post rising 2.4m out of cairn
        post = trimesh.creation.cylinder(radius=0.075, height=2.4, sections=8)
        pv = post.vertices.copy()
        pv += np.array([cx, cy + 1.35, cz])
        base_v = len(verts)
        verts.extend(pv.tolist())
        for pt in pv:
            uvs.append([float(pt[0] * 1.4 + pt[2] * 1.1), float(pt[1] * 0.55)])
        faces.extend((post.faces + base_v).tolist())

    mesh = trimesh.Trimesh(
        vertices=np.array(verts, dtype=np.float32),
        faces=np.array(faces, dtype=np.int32),
        process=False,
    )
    return mesh, np.array(uvs, dtype=np.float32)


def make_track_texture(primary_rgb: tuple[float, float, float], rut_rgb: tuple[float, float, float], size: int = 512) -> tuple[Image.Image, Image.Image]:
    rng = np.random.default_rng(183499)
    xs = np.linspace(0.0, 1.0, size)
    ys = np.linspace(0.0, 1.0, size)
    U, V = np.meshgrid(xs, ys)
    noise = rng.normal(0.0, 0.045, (size, size))

    # Dual cart-wheel / horse-track ruts near u=0.32 and u=0.68, feathered edges near u=0 and u=1
    rut = np.exp(-((U - 0.32) / 0.09) ** 2) + np.exp(-((U - 0.68) / 0.09) ** 2)
    rut = np.clip(rut, 0.0, 1.0)
    center_stripe = np.exp(-((U - 0.50) / 0.05) ** 2) * 0.25

    rgb = np.zeros((size, size, 3), dtype=np.float32)
    for c in range(3):
        base = primary_rgb[c] * (1.0 - 0.55 * rut) + rut_rgb[c] * (0.55 * rut) + center_stripe * 0.12
        rgb[:, :, c] = np.clip(base + noise, 0.05, 0.96)

    albedo = Image.fromarray((rgb * 255).astype(np.uint8), mode="RGB")
    mr = np.zeros((size, size, 3), dtype=np.uint8)
    mr[:, :, 1] = np.clip((0.86 + noise * 0.4) * 255, 160, 245).astype(np.uint8)
    mr[:, :, 2] = 0
    return albedo, Image.fromarray(mr, mode="RGB")


def export_route_glb(mesh: trimesh.Trimesh, uvs: np.ndarray, albedo: Image.Image, mr: Image.Image, out_glb: Path):
    mat = trimesh.visual.material.PBRMaterial(
        name=out_glb.stem,
        baseColorTexture=albedo,
        metallicRoughnessTexture=mr,
        metallicFactor=0.0,
        roughnessFactor=0.90,
        doubleSided=True,
    )
    mesh.visual = trimesh.visual.TextureVisuals(uv=uvs, material=mat)
    out_glb.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(str(out_glb))
    print(f"Wrote {out_glb} ({len(mesh.vertices)} verts, {len(mesh.faces)} tris)")


def main():
    grid_path = Path(r"C:\github\australian-history\05_plenum_3d_prep\real_dem_terrain_v2\terrain_height_grid.json")
    out_dir = Path(r"C:\github\australian-history\05_plenum_3d_prep\expedition_routes_v1")
    out_dir.mkdir(parents=True, exist_ok=True)
    sample_y = load_dem_sampler(grid_path)

    # 1. Lhotsky 1834 Expedition Route (Andrews 1977 / Lhotsky 1834-35):
    #    NE Monaro approach -> Kariwon / Plato's Plains Camp -> Snowy River Ford -> Mt William IV / Alps ridge
    lhotsky_pts = [
        (115.0, -78.0),
        (74.0, -34.0),
        (42.0, -4.0),
        (24.0, 15.5),   # Kariwon / Plato's Plains camp (Lhotsky 1834 cart)
        (10.0, 11.0),
        (-4.5, 4.0),    # Snowy River ford crossing
        (-22.0, -14.0),
        (-38.0, -30.0),
        (-52.0, -45.0), # Mt William IV / Kosciuszko alpine ridge
        (-86.0, -74.0),
        (-128.0, -104.0),
    ]
    m1, uv1 = build_ribbon_and_cairns(lhotsky_pts, [3, 5, 8], sample_y, half_width=1.35)
    a1, mr1 = make_track_texture((0.76, 0.56, 0.30), (0.44, 0.29, 0.14))
    export_route_glb(m1, uv1, a1, mr1, out_dir / "lhotsky_1834_route_track.glb")

    # 2. McFarlane 1835-1836 & Strzelecki 1840 Omeo Overland Track:
    #    Kariwon -> Snowy River crossing -> McFarlane's Omeo slab hut -> 1858 Omeo Log Gaol -> SW toward Lake Omeo
    mcfarlane_pts = [
        (24.0, 15.5),   # Kariwon / Currawang junction
        (9.0, 18.5),
        (-5.5, 19.5),   # Snowy River stock crossing
        (-21.5, 21.0),  # Front yard of McFarlane's Omeo slab hut bench (clears hut footprint)
        (-30.5, 17.5),  # Front yard of 1858 Omeo Log Gaol bench (clears gaol footprint)
        (-58.0, 26.0),
        (-96.0, 48.0),  # Toward Lake Omeo / McFarlin's Station
        (-148.0, 82.0),
    ]
    m2, uv2 = build_ribbon_and_cairns(mcfarlane_pts, [3, 4, 6], sample_y, half_width=1.25)
    a2, mr2 = make_track_texture((0.68, 0.44, 0.26), (0.36, 0.22, 0.13))
    export_route_glb(m2, uv2, a2, mr2, out_dir / "mcfarlane_1836_omeo_track.glb")

    # 3. Bundian Way & Arrowsmith 1842 Twofold Bay Corridor:
    #    Kariwon -> SE ridge -> Bilgalera / Twofold Bay headland
    bundian_pts = [
        (24.0, 15.5),
        (38.0, 26.0),
        (56.0, 40.0),   # Bilgalera / Twofold Bay headland terrace
        (88.0, 62.0),
        (132.0, 90.0),
    ]
    m3, uv3 = build_ribbon_and_cairns(bundian_pts, [2], sample_y, half_width=1.15)
    a3, mr3 = make_track_texture((0.52, 0.58, 0.40), (0.30, 0.34, 0.22))
    export_route_glb(m3, uv3, a3, mr3, out_dir / "bundian_twofold_track.glb")


if __name__ == "__main__":
    main()
