#!/usr/bin/env python3
"""
Build geologically grounded Lachlan Orogen / Snowy River / Livingstone Creek assets:
  1. kosciuszko_granite_tor_v2.glb      — Jointed, cryofractured Kosciuszko granite tor blocks (not blobby spheres)
  2. snowy_river_cobble_bar_v1.glb      — 3D river floor bed of 4-15cm pebbles/cobbles + 30-80cm sub-angular river rocks
  3. snowy_river_rapids_riffle_v1.glb   — 40-80cm emergent rapids boulders with turbulent whitewater foam collars

Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
from pathlib import Path
import numpy as np
import trimesh
from PIL import Image


def fractured_subangular_rock(
    sx: float,
    sy: float,
    sz: float,
    seed: int,
    offset=(0.0, 0.0, 0.0),
    rot_euler=(0.0, 0.0, 0.0),
    angularity: float = 0.22,
    subdivisions: int = 2,
) -> tuple[trimesh.Trimesh, np.ndarray]:
    """
    Create a realistic sub-angular weathered granite or metamorphic schist rock
    by clipping/flattening a subdivided sphere along random natural joint planes,
    adding micro-roughness, and smoothing edges slightly so it is neither a
    smooth balloon nor a sharp crystal gemstone.
    """
    rng = np.random.default_rng(seed)
    sph = trimesh.creation.icosphere(subdivisions=subdivisions, radius=1.0)
    v = sph.vertices.copy()

    # Apply 5-7 random geological joint planes (softly beveled plane flattening)
    n_planes = rng.integers(5, 8)
    for _ in range(n_planes):
        n = rng.normal(0.0, 1.0, 3)
        n /= np.linalg.norm(n) + 1e-8
        d = rng.uniform(0.58, 0.86)
        proj = v @ n
        excess = np.maximum(proj - d, 0.0)
        # Soft-beveled flattening along joint plane
        v -= np.outer(excess * (0.72 + angularity * 0.4), n)

    # Multi-frequency geological surface cragginess
    p = rng.uniform(0, 6.28, 6)
    crag = (
        0.07 * np.sin(3.7 * v[:, 0] + p[0]) * np.cos(3.3 * v[:, 2] + p[1])
        + 0.05 * np.cos(6.1 * v[:, 1] + p[2]) * np.sin(5.4 * v[:, 0] + p[3])
        + 0.03 * np.sin(10.5 * v[:, 2] + p[4]) * np.cos(9.8 * v[:, 1] + p[5])
    )
    v *= (1.0 + crag)[:, None]

    # Non-uniform rock proportions (sub-angular slabs/cobbles)
    v[:, 0] *= sx
    v[:, 1] *= sy
    v[:, 2] *= sz

    # Apply Euler rotation
    rx, ry, rz = rot_euler
    Rx = np.array([[1, 0, 0], [0, np.cos(rx), -np.sin(rx)], [0, np.sin(rx), np.cos(rx)]])
    Ry = np.array([[np.cos(ry), 0, np.sin(ry)], [0, 1, 0], [-np.sin(ry), 0, np.cos(ry)]])
    Rz = np.array([[np.cos(rz), -np.sin(rz), 0], [np.sin(rz), np.cos(rz), 0], [0, 0, 1]])
    v = v @ (Rz @ Ry @ Rx).T

    # Box-projected UVs for crisp rock grain without polar pinching
    u = (v[:, 0] * 0.35 + v[:, 2] * 0.25) % 1.0
    w = (v[:, 1] * 0.45 + v[:, 2] * 0.15) % 1.0
    uv = np.stack([u, w], axis=-1).astype(np.float32)

    v += np.array(offset, dtype=np.float64)
    return trimesh.Trimesh(vertices=v.astype(np.float32), faces=sph.faces.copy(), process=False), uv


def make_granite_tor_pbr(size: int = 1024):
    """Kosciuszko Batholith speckled grey/pink-feldspar granite with dark biotite, crevices & alpine lichen."""
    rng = np.random.default_rng(183401)
    # Multi-scale noise
    c1 = np.array(Image.fromarray(rng.normal(0, 1, (size // 16, size // 16)).astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    c2 = np.array(Image.fromarray(rng.normal(0, 1, (size // 4, size // 4)).astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    grain = rng.uniform(0.0, 1.0, (size, size))

    # Quartz (light), pink/buff feldspar, dark biotite speckles
    speck_dark = (grain < 0.14).astype(np.float32) * -0.18
    speck_light = (grain > 0.86).astype(np.float32) * 0.12
    cracks = (np.abs(c2) < 0.08).astype(np.float32) * -0.16

    r = np.clip(0.46 + 0.08 * c1 + 0.05 * c2 + speck_dark + speck_light + cracks, 0.08, 0.88)
    g = np.clip(0.44 + 0.07 * c1 + 0.05 * c2 + speck_dark + speck_light + cracks, 0.08, 0.85)
    b = np.clip(0.40 + 0.06 * c1 + 0.04 * c2 + speck_dark + speck_light + cracks, 0.07, 0.80)

    # Alpine yellow-green crustose lichen patches
    lichen = np.clip((c1 - 0.75) * 1.9, 0.0, 0.65)
    r = r * (1 - lichen) + 0.56 * lichen
    g = g * (1 - lichen) + 0.58 * lichen
    b = b * (1 - lichen) + 0.24 * lichen

    albedo = Image.fromarray(np.clip(np.stack([r, g, b], axis=-1) * 255, 0, 255).astype(np.uint8), mode="RGB")
    rough = np.clip((0.84 - 0.08 * c2 + 0.08 * (grain - 0.5)) * 255, 155, 248).astype(np.uint8)
    mr = Image.fromarray(np.stack([np.full_like(rough, 255), rough, np.zeros_like(rough)], axis=-1), mode="RGB")
    return albedo, mr


def make_wet_river_rock_pbr(size: int = 1024):
    """Dark wet Snowy River / Livingstone Creek cobbles & schist/granite stones with glossy wet sheen."""
    rng = np.random.default_rng(183402)
    c1 = np.array(Image.fromarray(rng.normal(0, 1, (size // 12, size // 12)).astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    c2 = np.array(Image.fromarray(rng.normal(0, 1, (size // 3, size // 3)).astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    grain = rng.uniform(0.0, 1.0, (size, size))

    # Rich dark wet river-stone palette: charcoal schist, wet grey-brown granite, subtle quartz veins
    vein = (np.abs(c1 * 0.7 + c2 * 0.3) < 0.035).astype(np.float32) * 0.32
    r = np.clip(0.20 + 0.08 * c1 + 0.04 * c2 + (grain - 0.5) * 0.07 + vein, 0.05, 0.78)
    g = np.clip(0.19 + 0.07 * c1 + 0.04 * c2 + (grain - 0.5) * 0.07 + vein, 0.05, 0.76)
    b = np.clip(0.18 + 0.06 * c1 + 0.03 * c2 + (grain - 0.5) * 0.06 + vein * 0.9, 0.05, 0.72)

    albedo = Image.fromarray(np.clip(np.stack([r, g, b], axis=-1) * 255, 0, 255).astype(np.uint8), mode="RGB")
    # Wet river rocks have lower roughness (0.28..0.46) for natural water sheen
    rough = np.clip((0.36 + 0.10 * c2 + 0.06 * (grain - 0.5)) * 255, 60, 165).astype(np.uint8)
    mr = Image.fromarray(np.stack([np.full_like(rough, 255), rough, np.zeros_like(rough)], axis=-1), mode="RGB")
    return albedo, mr


def make_rapids_rock_and_foam_pbr(size: int = 1024):
    """Split atlas: top half (v < 0.5) = wet dark/grey river rapids granite; bottom half (v >= 0.5) = churning whitewater foam."""
    albedo_rock, mr_rock = make_wet_river_rock_pbr(size)
    a = np.array(albedo_rock, dtype=np.float32) / 255.0
    m = np.array(mr_rock, dtype=np.float32) / 255.0

    rng = np.random.default_rng(183403)
    h2 = size // 2
    f1 = np.array(Image.fromarray(rng.normal(0, 1, (h2 // 8, size // 8)).astype(np.float32), mode="F").resize((size, h2), Image.BILINEAR))
    f2 = rng.uniform(0.0, 1.0, (h2, size))

    # Aerated whitewater foam with pale glacial blue-green troughs
    foam = np.clip(0.84 + 0.12 * f1 + 0.06 * (f2 - 0.5), 0.58, 0.99)
    a[h2:, :, 0] = np.clip(foam * 0.94, 0.50, 0.99)
    a[h2:, :, 1] = np.clip(foam * 0.98, 0.56, 0.99)
    a[h2:, :, 2] = np.clip(foam * 1.00, 0.62, 1.00)
    m[h2:, :, 1] = 0.22  # glossy wet foam

    return (
        Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8), mode="RGB"),
        Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8), mode="RGB"),
    )


def combine_parts(parts, albedo, mr, mat_name: str, out_path: Path):
    verts, faces, uvs = [], [], []
    v_off = 0
    for mesh, uv in parts:
        verts.append(mesh.vertices)
        faces.append(mesh.faces + v_off)
        uvs.append(uv)
        v_off += len(mesh.vertices)
    mat = trimesh.visual.material.PBRMaterial(
        name=mat_name,
        baseColorTexture=albedo,
        metallicRoughnessTexture=mr,
        metallicFactor=1.0,
        roughnessFactor=1.0,
        doubleSided=False,
    )
    combined = trimesh.Trimesh(
        vertices=np.concatenate(verts, axis=0),
        faces=np.concatenate(faces, axis=0),
        visual=trimesh.visual.TextureVisuals(uv=np.concatenate(uvs, axis=0), material=mat),
        process=False,
    )
    combined.export(str(out_path))
    b = combined.bounds
    print(f"[OK] {out_path.name}: {len(combined.faces):,} tris, min_y={b[0][1]:+.4f}, max_y={b[1][1]:+.4f}")


def main():
    base = Path(r"C:\github\australian-history\05_plenum_3d_prep\river_and_tor_geology_v1")
    base.mkdir(parents=True, exist_ok=True)

    # 1. Jointed Kosciuszko Granite Tor Outcrop (blocky cryofractured slabs stacked naturally)
    tor_parts = [
        fractured_subangular_rock(1.9, 1.15, 1.45, seed=101, offset=(0.0, 0.55, 0.0), rot_euler=(0.06, 0.3, -0.05), angularity=0.35, subdivisions=2),
        fractured_subangular_rock(1.35, 0.85, 1.15, seed=102, offset=(0.45, 1.45, -0.15), rot_euler=(-0.08, 1.1, 0.09), angularity=0.38, subdivisions=2),
        fractured_subangular_rock(1.25, 0.72, 0.95, seed=103, offset=(-1.45, 0.35, 0.65), rot_euler=(0.12, 2.2, -0.1), angularity=0.32, subdivisions=2),
        fractured_subangular_rock(0.95, 0.58, 0.82, seed=104, offset=(1.55, 0.28, 0.75), rot_euler=(-0.05, 0.8, 0.14), angularity=0.30, subdivisions=2),
        fractured_subangular_rock(0.75, 0.45, 0.68, seed=105, offset=(-0.35, 0.22, -1.35), rot_euler=(0.1, 3.1, 0.04), angularity=0.34, subdivisions=2),
    ]
    a_tor, mr_tor = make_granite_tor_pbr(1024)
    combine_parts(tor_parts, a_tor, mr_tor, "kosciuszko_jointed_granite_tor", base / "kosciuszko_granite_tor_v2.glb")

    # 2. Snowy River Cobble & River-Rock Bed Patch (6m x 4m: 65 small 5-16cm cobbles + 10 larger 30-75cm sub-angular rocks)
    rng = np.random.default_rng(183455)
    cobble_parts = []
    # 65 smaller river cobbles & pebbles (5cm..18cm diameter, flattened slightly like real water-worn cobbles)
    for i in range(65):
        cx = rng.uniform(-3.0, 3.0)
        cz = rng.uniform(-2.2, 2.2)
        rx = rng.uniform(0.05, 0.16)
        rz = rng.uniform(0.05, 0.15)
        ry = rng.uniform(0.035, 0.09)
        rot = (rng.uniform(-0.3, 0.3), rng.uniform(0, 6.28), rng.uniform(-0.3, 0.3))
        cobble_parts.append(
            fractured_subangular_rock(rx, ry, rz, seed=500 + i, offset=(cx, ry * 0.45, cz), rot_euler=rot, angularity=0.18, subdivisions=1)
        )
    # 10 larger sub-angular river rocks (30cm..78cm diameter, irregular non-round shapes)
    for j in range(10):
        cx = rng.uniform(-2.6, 2.6)
        cz = rng.uniform(-1.9, 1.9)
        rx = rng.uniform(0.18, 0.42)  # radius 18..42cm -> diameter 36..84cm!
        rz = rng.uniform(0.16, 0.38)
        ry = rng.uniform(0.14, 0.32)
        rot = (rng.uniform(-0.4, 0.4), rng.uniform(0, 6.28), rng.uniform(-0.4, 0.4))
        cobble_parts.append(
            fractured_subangular_rock(rx, ry, rz, seed=700 + j, offset=(cx, ry * 0.55, cz), rot_euler=rot, angularity=0.28, subdivisions=2)
        )
    a_cob, mr_cob = make_wet_river_rock_pbr(1024)
    combine_parts(cobble_parts, a_cob, mr_cob, "snowy_river_cobble_bed", base / "snowy_river_cobble_bar_v1.glb")

    # 3. Snowy River Rapids & Whitewater Riffle Cluster (50-80cm emergent rocks + sculpted whitewater foam wakes)
    rapids_parts = []
    rock_specs = [
        (0.0, 0.0, 0.42, 0.34, 0.36, 901),
        (1.15, 0.45, 0.38, 0.30, 0.32, 902),
        (-1.05, -0.35, 0.36, 0.28, 0.34, 903),
        (0.45, -0.95, 0.30, 0.26, 0.28, 904),
        (-0.65, 0.85, 0.34, 0.27, 0.31, 905),
        (1.85, -0.40, 0.28, 0.22, 0.26, 906),
    ]
    for cx, cz, rx, ry, rz, sd in rock_specs:
        m, uv = fractured_subangular_rock(rx, ry, rz, seed=sd, offset=(cx, ry * 0.45, cz), rot_euler=(0.1, sd * 0.7, -0.08), angularity=0.30, subdivisions=2)
        # Map rock UVs into top half of atlas (v in [0.02, 0.46])
        uv[:, 1] = uv[:, 1] * 0.44 + 0.02
        rapids_parts.append((m, uv))

        # Sculpted foaming whitewater collar + downstream wake ribbon around each emergent boulder
        wake = trimesh.creation.icosphere(subdivisions=2, radius=1.0)
        wv = wake.vertices.copy()
        # Flatten into turbulent frothy collar hugging water surface (y ~ 0.14..0.24) and trailing downstream (+z)
        wv[:, 0] *= rx * 1.65
        wv[:, 2] *= rz * 2.35
        wv[:, 1] = np.clip(wv[:, 1], -0.1, 1.0) * 0.09 + 0.14 + 0.03 * np.sin(wv[:, 0] * 7.0 + wv[:, 2] * 5.0)
        wv[:, 2] += rz * 0.75  # trail downstream
        wv += np.array([cx, 0.0, cz])
        wuv = np.stack([
            (wv[:, 0] * 0.5) % 1.0,
            np.clip(0.54 + ((wv[:, 2] * 0.4) % 0.42), 0.54, 0.96),
        ], axis=-1).astype(np.float32)
        rapids_parts.append((trimesh.Trimesh(vertices=wv.astype(np.float32), faces=wake.faces.copy(), process=False), wuv))

    a_rap, mr_rap = make_rapids_rock_and_foam_pbr(1024)
    combine_parts(rapids_parts, a_rap, mr_rap, "snowy_river_rapids_riffle", base / "snowy_river_rapids_riffle_v1.glb")


if __name__ == "__main__":
    main()
