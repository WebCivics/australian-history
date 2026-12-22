#!/usr/bin/env python3
"""Clean any Hunyuan3D-2 GLB so it has zero degenerate 3D/UV faces and clean vertex normals for .10d v2 sealing."""
import sys
from pathlib import Path
import numpy as np
import trimesh


def clean_glb(src: Path, dst: Path) -> None:
    m = trimesh.load(str(src), force="mesh")
    f = m.faces
    v = m.vertices.astype(np.float64)
    uv = m.visual.uv.astype(np.float64).copy()

    # 1. Remove zero-area 3D faces
    e1 = v[f[:, 1]] - v[f[:, 0]]
    e2 = v[f[:, 2]] - v[f[:, 0]]
    area3 = 0.5 * np.linalg.norm(np.cross(e1, e2), axis=1)

    # 2. Remove zero-area UV faces
    du1 = uv[f[:, 1]] - uv[f[:, 0]]
    du2 = uv[f[:, 2]] - uv[f[:, 0]]
    area_uv = np.abs(du1[:, 0] * du2[:, 1] - du1[:, 1] * du2[:, 0])

    mask = (area3 > 1e-6) & (area_uv > 1e-6)
    m.update_faces(mask)
    m.remove_unreferenced_vertices()

    # Remove any vertices whose incident faces cancel out to a zero normal or degenerate tangent
    for _ in range(4):
        vv = m.vertices.astype(np.float64)
        ff = m.faces
        uuv = m.visual.uv.astype(np.float64)
        vn = m.vertex_normals.astype(np.float64)
        p0, p1, p2 = vv[ff[:, 0]], vv[ff[:, 1]], vv[ff[:, 2]]
        u0, u1, u2 = uuv[ff[:, 0]], uuv[ff[:, 1]], uuv[ff[:, 2]]
        ee1, ee2 = p1 - p0, p2 - p0
        dd1, dd2 = u1 - u0, u2 - u0
        det = dd1[:, 0] * dd2[:, 1] - dd1[:, 1] * dd2[:, 0]
        inv = np.where(np.abs(det) > 1e-12, 1.0 / det, 0.0)
        ft = (ee1 * dd2[:, 1:2] - ee2 * dd1[:, 1:2]) * inv[:, None]
        ft_raw = ee1 * dd2[:, 1:2] - ee2 * dd1[:, 1:2]
        vt = np.zeros_like(vv)
        vt_raw = np.zeros_like(vv)
        np.add.at(vt, ff[:, 0], ft)
        np.add.at(vt, ff[:, 1], ft)
        np.add.at(vt, ff[:, 2], ft)
        np.add.at(vt_raw, ff[:, 0], ft_raw)
        np.add.at(vt_raw, ff[:, 1], ft_raw)
        np.add.at(vt_raw, ff[:, 2], ft_raw)
        vt_ortho = vt - vn * np.sum(vn * vt, axis=1, keepdims=True)
        vt_raw_ortho = vt_raw - vn * np.sum(vn * vt_raw, axis=1, keepdims=True)
        bad_v = (
            (np.linalg.norm(vt_ortho, axis=1) < 1e-3)
            | (np.linalg.norm(vt_raw_ortho, axis=1) < 1e-5)
            | (np.linalg.norm(vn, axis=1) < 1e-3)
        )
        if not bad_v.any():
            break
        m.update_faces(~np.any(bad_v[ff], axis=1))
        m.remove_unreferenced_vertices()

    m.export(str(dst), include_normals=True)
    print(f"Cleaned {src.name} -> {dst.name}: {len(m.faces)}/{len(f)} tris kept, min_y={m.bounds[0][1]:.4f}, height={m.bounds[1][1] - m.bounds[0][1]:.4f}")


if __name__ == "__main__":
    from pathlib import Path
    clean_glb(Path(sys.argv[1]), Path(sys.argv[2]))
