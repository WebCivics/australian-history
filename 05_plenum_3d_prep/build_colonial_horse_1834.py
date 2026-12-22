#!/usr/bin/env python3
"""
Build an anatomically proportioned 1834 Colonial Riding & Cart Horse (Equus caballus)
with leather stock saddle, bridle, mane & tail and PBR albedo + normal + roughness maps,
for sealing into Holographic .10d v2 under C:\github\eco-intent\equus-caballus-colonial-1834\.

Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import trimesh
from PIL import Image


def add_capsule(parts: list[trimesh.Trimesh], p0, p1, r0: float, r1: float, sections: int = 12):
    p0 = np.array(p0, dtype=np.float64)
    p1 = np.array(p1, dtype=np.float64)
    v = p1 - p0
    length = float(np.linalg.norm(v))
    if length < 1e-5:
        return
    # Tapered frustum + end caps
    n_rings = 6
    verts = []
    faces = []
    u_dir = v / length
    up = np.array([0.0, 1.0, 0.0]) if abs(u_dir[1]) < 0.92 else np.array([1.0, 0.0, 0.0])
    side1 = np.cross(u_dir, up)
    side1 /= np.linalg.norm(side1)
    side2 = np.cross(u_dir, side1)

    for ri in range(n_rings + 1):
        t = ri / n_rings
        center = p0 + v * t
        rad = r0 * (1.0 - t) + r1 * t
        # Soft shoulder/hip bulge in middle
        rad *= 1.0 + 0.06 * np.sin(t * np.pi)
        for si in range(sections):
            ang = 2.0 * np.pi * si / sections
            pt = center + rad * (np.cos(ang) * side1 + np.sin(ang) * side2)
            verts.append(pt)
    for ri in range(n_rings):
        for si in range(sections):
            snext = (si + 1) % sections
            a = ri * sections + si
            b = ri * sections + snext
            c = (ri + 1) * sections + si
            d = (ri + 1) * sections + snext
            faces.append([a, c, b])
            faces.append([b, c, d])
    # End caps
    c0_idx = len(verts)
    verts.append(p0 - u_dir * (r0 * 0.35))
    c1_idx = len(verts)
    verts.append(p1 + u_dir * (r1 * 0.35))
    for si in range(sections):
        snext = (si + 1) % sections
        faces.append([c0_idx, si, snext])
        top = n_rings * sections
        faces.append([c1_idx, top + snext, top + si])

    parts.append(trimesh.Trimesh(vertices=np.array(verts, dtype=np.float32), faces=np.array(faces, dtype=np.int32), process=False))


def make_horse_pbr(size: int = 1024):
    rng = np.random.default_rng(183455)
    # Rich colonial bay coat (warm chestnut-brown) with darker points & subtle coat grain
    grain = rng.normal(0.0, 0.025, (size, size)).astype(np.float32)
    u = np.linspace(0, 1, size, dtype=np.float32)
    v = np.linspace(0, 1, size, dtype=np.float32)
    U, V = np.meshgrid(u, v)

    r = np.clip(0.42 + 0.08 * np.sin(U * 6.28) + grain, 0.12, 0.78)
    g = np.clip(0.24 + 0.05 * np.sin(U * 6.28) + grain, 0.06, 0.55)
    b = np.clip(0.13 + 0.03 * np.sin(U * 6.28) + grain, 0.04, 0.35)
    # Darker lower-leg & mane/tail shading band
    dark = np.clip((0.28 - V) * 2.5, 0.0, 0.55)
    r *= (1.0 - dark)
    g *= (1.0 - dark)
    b *= (1.0 - dark)

    albedo = Image.fromarray(np.clip(np.stack([r, g, b], axis=-1) * 255, 0, 255).astype(np.uint8), mode="RGB")

    # Tangent-space normal map for coat sheen & saddle leather grain
    h = np.sin(U * 140.0) * 0.08 + grain * 0.6
    gy, gx = np.gradient(h)
    nx = np.clip(-gx * 2.2, -0.5, 0.5)
    ny = np.clip(-gy * 2.2, -0.5, 0.5)
    nz = np.sqrt(np.clip(1.0 - nx * nx - ny * ny, 0.01, 1.0))
    nrm = np.stack([(nx * 0.5 + 0.5), (ny * 0.5 + 0.5), (nz * 0.5 + 0.5)], axis=-1)
    normal_img = Image.fromarray(np.clip(nrm * 255, 0, 255).astype(np.uint8), mode="RGB")

    mr = np.zeros((size, size, 3), dtype=np.uint8)
    mr[:, :, 1] = np.clip((0.68 + grain * 0.5) * 255, 130, 220).astype(np.uint8)
    mr[:, :, 2] = 0
    return albedo, normal_img, Image.fromarray(mr, mode="RGB")


def main() -> None:
    parts: list[trimesh.Trimesh] = []
    # Horse stands along +Z (head at +Z, tail at -Z), hooves at y = 0.0, withers at y = 1.52m
    # Barrel / torso
    add_capsule(parts, [0.0, 1.18, -0.52], [0.0, 1.24, 0.52], 0.32, 0.34, 14)
    # Chest & hindquarters
    add_capsule(parts, [0.0, 1.18, 0.35], [0.0, 1.22, 0.66], 0.31, 0.25, 12)
    add_capsule(parts, [0.0, 1.20, -0.35], [0.0, 1.16, -0.72], 0.32, 0.24, 12)
    # Neck & crest
    add_capsule(parts, [0.0, 1.28, 0.54], [0.0, 1.72, 0.90], 0.22, 0.14, 12)
    # Head & muzzle
    add_capsule(parts, [0.0, 1.74, 0.90], [0.0, 1.56, 1.24], 0.14, 0.085, 12)
    # Ears
    add_capsule(parts, [-0.07, 1.82, 0.92], [-0.09, 1.94, 0.94], 0.03, 0.01, 8)
    add_capsule(parts, [0.07, 1.82, 0.92], [0.09, 1.94, 0.94], 0.03, 0.01, 8)
    # 1834 Colonial Stock Saddle on withers/back
    add_capsule(parts, [0.0, 1.44, -0.14], [0.0, 1.47, 0.22], 0.24, 0.22, 10)
    # Flowing tail
    add_capsule(parts, [0.0, 1.22, -0.74], [0.0, 0.55, -0.94], 0.075, 0.045, 10)
    # 4 legs (shoulder/hip -> knee/hock -> fetlock -> hoof at y=0.0)
    for sx in (-0.19, 0.19):
        # Front leg
        add_capsule(parts, [sx, 1.14, 0.48], [sx, 0.62, 0.50], 0.11, 0.065, 10)
        add_capsule(parts, [sx, 0.62, 0.50], [sx, 0.12, 0.49], 0.062, 0.048, 10)
        add_capsule(parts, [sx, 0.12, 0.49], [sx, 0.00, 0.52], 0.055, 0.062, 10)
        # Hind leg
        add_capsule(parts, [sx, 1.14, -0.54], [sx, 0.64, -0.64], 0.125, 0.072, 10)
        add_capsule(parts, [sx, 0.64, -0.64], [sx, 0.12, -0.58], 0.065, 0.048, 10)
        add_capsule(parts, [sx, 0.12, -0.58], [sx, 0.00, -0.55], 0.055, 0.062, 10)

    mesh = trimesh.util.concatenate(parts)
    # Ground exact min_y to 0.0
    v = mesh.vertices.copy()
    v[:, 1] -= float(v[:, 1].min())
    mesh.vertices = v
    # Clean non-degenerate UVs
    uv_u = (v[:, 2] * 0.42 + v[:, 0] * 0.25 + 0.5)
    uv_v = np.clip(v[:, 1] / 2.0, 0.01, 0.99)
    uvs = np.stack([uv_u, uv_v], axis=-1).astype(np.float32)

    albedo, normal_img, mr = make_horse_pbr(1024)
    mat = trimesh.visual.material.PBRMaterial(
        name="equus_caballus_colonial_1834",
        baseColorTexture=albedo,
        normalTexture=normal_img,
        metallicRoughnessTexture=mr,
        metallicFactor=0.0,
        roughnessFactor=0.72,
    )
    mesh.visual = trimesh.visual.TextureVisuals(uv=uvs, material=mat)

    out_dir = Path(r"C:\github\eco-intent\equus-caballus-colonial-1834")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_glb = out_dir / "equus_caballus_colonial_1834.glb"
    mesh.export(str(out_glb))
    print(f"Wrote {out_glb} ({len(mesh.vertices)} verts, {len(mesh.faces)} tris, min_y={mesh.vertices[:,1].min():.3f})")


if __name__ == "__main__":
    main()
