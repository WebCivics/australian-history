#!/usr/bin/env python3
"""
Build a Lachlan Orogen Weathered Granite Boulder Cluster (.glb + 1024x1024 PBR maps)
for history.civics.au Exhibit 01 (Snowy River Gorge & Kosciuszko Batholith).
Organic rounded weathered granite tors (NOT faceted gemstones).
Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
from pathlib import Path
import numpy as np
import trimesh
from PIL import Image


def smooth_granite_boulder(rx: float, ry: float, rz: float, seed: int, offset=(0.0, 0.0, 0.0)) -> trimesh.Trimesh:
    # Smooth high-subdivision icosphere deformed by low-order spherical harmonics (rounded weathered tor)
    sph = trimesh.creation.icosphere(subdivisions=3, radius=1.0)
    v = sph.vertices.copy()
    x, y, z = v[:, 0], v[:, 1], v[:, 2]
    rng = np.random.default_rng(seed)
    p1, p2, p3 = rng.uniform(0, 6.28, 3)
    # Gentle low-frequency geological weathering (broad rounded lobes, never sharp crystal facets)
    disp = (
        1.0
        + 0.14 * np.sin(2.1 * x + p1) * np.cos(1.9 * z + p2)
        + 0.09 * np.cos(3.2 * y + p3) * np.sin(2.4 * x - p2)
        + 0.05 * np.sin(4.1 * z + p1) * np.cos(3.7 * y + p3)
    )
    v[:, 0] = x * disp * rx + offset[0]
    # Gently flatten bottom so boulder sits solidly embedded in soil/riverbed
    vy = y * disp * ry
    vy = np.where(vy < -0.35 * ry, -0.35 * ry + (vy + 0.35 * ry) * 0.35, vy)
    v[:, 1] = vy + offset[1]
    v[:, 2] = z * disp * rz + offset[2]

    # Spherical UVs
    nrm = v - np.array(offset)
    r = np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-6
    u = 0.5 + np.arctan2(nrm[:, 2], nrm[:, 0]) / (2.0 * np.pi)
    w = 0.5 - np.arcsin(np.clip(nrm[:, 1] / r[:, 0], -1.0, 1.0)) / np.pi
    uv = np.stack([u, w], axis=-1).astype(np.float32)

    return trimesh.Trimesh(vertices=v.astype(np.float32), faces=sph.faces.copy(), process=False), uv


def make_granite_pbr(size: int = 1024):
    rng = np.random.default_rng(1834)
    # Multi-scale weathered grey-ochre Kosciuszko granite with lichen & mica speckles
    base = rng.normal(0.0, 1.0, (size // 8, size // 8))
    macro = np.array(Image.fromarray(base.astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    med = np.array(Image.fromarray(rng.normal(0.0, 1.0, (size // 2, size // 2)).astype(np.float32), mode="F").resize((size, size), Image.BILINEAR))
    speck = rng.uniform(0.0, 1.0, (size, size))

    # Grey-warm Kosciuszko granite + subtle olive-grey lichen patches on upper faces
    r = np.clip(0.42 + 0.08 * macro + 0.04 * med + (speck - 0.5) * 0.08, 0.12, 0.82)
    g = np.clip(0.41 + 0.07 * macro + 0.04 * med + (speck - 0.5) * 0.07, 0.12, 0.80)
    b = np.clip(0.37 + 0.06 * macro + 0.03 * med + (speck - 0.5) * 0.06, 0.10, 0.74)

    # Subtle alpine moss/lichen patches
    lichen = np.clip((macro - 0.65) * 1.8, 0.0, 0.55)
    r = r * (1 - lichen) + 0.34 * lichen
    g = g * (1 - lichen) + 0.39 * lichen
    b = b * (1 - lichen) + 0.24 * lichen

    albedo = Image.fromarray(np.clip(np.stack([r, g, b], axis=-1) * 255, 0, 255).astype(np.uint8), mode="RGB")
    rough = np.clip((0.86 - 0.08 * macro + 0.04 * med) * 255, 165, 248).astype(np.uint8)
    mr = Image.fromarray(np.stack([np.full_like(rough, 255), rough, np.zeros_like(rough)], axis=-1), mode="RGB")
    return albedo, mr


def main():
    out_dir = Path(r"C:\github\australian-history\05_plenum_3d_prep\granite_boulders_v1")
    out_dir.mkdir(parents=True, exist_ok=True)

    parts = [
        smooth_granite_boulder(1.8, 1.25, 1.5, seed=11, offset=(0.0, 0.45, 0.0)),
        smooth_granite_boulder(1.25, 0.9, 1.1, seed=29, offset=(1.45, 0.25, 0.65)),
        smooth_granite_boulder(0.95, 0.7, 0.9, seed=47, offset=(-1.3, 0.2, 0.8)),
        smooth_granite_boulder(0.75, 0.55, 0.7, seed=63, offset=(0.4, 0.15, -1.25)),
    ]
    verts_list, faces_list, uvs_list = [], [], []
    v_off = 0
    for m, uv in parts:
        verts_list.append(m.vertices)
        faces_list.append(m.faces + v_off)
        uvs_list.append(uv)
        v_off += len(m.vertices)

    albedo, mr = make_granite_pbr(1024)
    mat = trimesh.visual.material.PBRMaterial(
        name="kosciuszko_batholith_granite",
        baseColorTexture=albedo,
        metallicRoughnessTexture=mr,
        metallicFactor=1.0,
        roughnessFactor=1.0,
        doubleSided=False,
    )
    mesh = trimesh.Trimesh(
        vertices=np.concatenate(verts_list, axis=0),
        faces=np.concatenate(faces_list, axis=0),
        visual=trimesh.visual.TextureVisuals(uv=np.concatenate(uvs_list, axis=0), material=mat),
        process=False,
    )
    glb = out_dir / "lachlan_granite_boulder_cluster_v1.glb"
    mesh.export(str(glb))
    print(f"[OK] Built weathered Lachlan Orogen granite boulder cluster: {glb} ({len(mesh.faces):,} tris)")


if __name__ == "__main__":
    main()
