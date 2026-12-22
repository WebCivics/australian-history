#!/usr/bin/env python3
"""
Build genuine binary .m64 (64-byte aligned volumetric substrate) files for:
  1. eucalyptus-pauciflora-substrate.m64  (alpine snow-gum cambium, lignotuber, wind-flex & rhizosphere)
  2. eucalyptus-pulvigera-substrate.m64   (silver-leaved mountain gum cambium, fuel load & rhizosphere)
  3. snowy_river_fire_ecology_v1.m64      (560m x 560m Copernicus DEM spatial fuel-load, soil moisture,
                                           circular Indigenous Cool Burn mosaic & escape-corridor field)

Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path
import numpy as np


def write_m64_volume(out_path: Path, magic_label: str, dims: tuple[int, int, int], channels: int, payload: np.ndarray) -> None:
    """Write a 64-byte aligned binary .m64 volumetric substrate container."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    raw_floats = payload.astype("<f4").tobytes()
    sha = hashlib.sha256(raw_floats).digest()
    label_bytes = magic_label.encode("utf-8")[:16].ljust(16, b"\x00")
    # 64-byte header: magic(4) + ver(u32) + nx,ny,nz,ch(4*u32) + label(16) + payload_len(u64) + crc_pad(16)
    header = struct.pack(
        "<4sIIIII16sQ16s",
        b"M64\x00",
        2,
        dims[0],
        dims[1],
        dims[2],
        channels,
        label_bytes,
        len(raw_floats),
        sha[:16],
    )
    assert len(header) == 64
    out_path.write_bytes(header + raw_floats)
    print(f"Wrote {out_path} ({len(header) + len(raw_floats)} bytes, dims={dims}, ch={channels})")


def main() -> None:
    # 1. Eucalyptus pauciflora (Snow Gum) 16x16x16 x 4 channels: [density, moisture, lignotuber_epicormic, wind_flex]
    g = np.linspace(-1.0, 1.0, 16, dtype=np.float32)
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    r_xz = np.sqrt(X * X + Z * Z)
    canopy = np.clip(1.0 - np.sqrt((r_xz / 0.82) ** 2 + ((Y - 0.35) / 0.55) ** 2), 0.0, 1.0)
    trunk = np.clip(1.0 - r_xz / 0.18, 0.0, 1.0) * (Y < 0.35).astype(np.float32) * (Y > -0.65).astype(np.float32)
    roots = np.clip(1.0 - r_xz / 0.72, 0.0, 1.0) * (Y <= -0.55).astype(np.float32)
    pauc_vol = np.stack([
        np.clip(canopy + trunk + roots, 0.0, 1.0),
        np.clip(0.65 * canopy + 0.85 * roots, 0.0, 1.0),
        np.clip(0.92 * trunk + 0.95 * roots, 0.0, 1.0),  # strong alpine lignotuber epicormic recovery
        np.clip(canopy * (Y + 0.6) * 0.7, 0.0, 1.0),
    ], axis=-1)
    write_m64_volume(
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\dist\eucalyptus-pauciflora-substrate.m64"),
        "euc_pauciflora",
        (16, 16, 16),
        4,
        pauc_vol,
    )

    # 2. Eucalyptus pulvigera (Silver-Leaved Mountain Gum) 16x16x16 x 4 channels
    pulv_vol = np.stack([
        np.clip(canopy * 1.08 + trunk + roots, 0.0, 1.0),
        np.clip(0.58 * canopy + 0.80 * roots, 0.0, 1.0),
        np.clip(0.88 * trunk + 0.90 * roots, 0.0, 1.0),
        np.clip(canopy * (Y + 0.5) * 0.65, 0.0, 1.0),
    ], axis=-1)
    write_m64_volume(
        Path(r"C:\github\eco-intent\eucalyptus-pulvigera\dist\eucalyptus-pulvigera-substrate.m64"),
        "euc_pulvigera",
        (16, 16, 16),
        4,
        pulv_vol,
    )

    # 3. Snowy River / Monaro Spatial Fire-Ecology & Soil Moisture Field (64x1x64 x 4 channels):
    #    [fuel_load_kg_m2, soil_moisture, cool_burn_circular_mosaic, regrowth_herb_index]
    grid = json.loads(Path(r"C:\github\australian-history\05_plenum_3d_prep\real_dem_terrain_v2\terrain_height_grid.json").read_text(encoding="utf-8"))
    n_src = int(grid["n"])
    half = float(grid["half_size"])
    H = np.array(grid["heights"], dtype=np.float32).reshape((n_src, n_src))
    # Downsample to 64x64
    idx = np.linspace(0, n_src - 1, 64).astype(int)
    H64 = H[np.ix_(idx, idx)]
    xs = np.linspace(-half, half, 64, dtype=np.float32)
    zs = np.linspace(-half, half, 64, dtype=np.float32)
    XX, ZZ = np.meshgrid(xs, zs)
    rcx = 14.0 * np.sin(ZZ * 0.022) + 6.0 * np.cos(ZZ * 0.048 + 0.7) - 4.0
    dist_r = np.abs(XX - rcx)

    soil_moist = np.clip(np.exp(-dist_r / 28.0) * 0.95 + 0.15, 0.1, 1.0)
    fuel_load = np.clip((H64 - 1.5) / 22.0, 0.05, 1.0) * (1.0 - 0.6 * soil_moist)
    # Circular mosaic cool-burn rings centered on Kariwon terrace (24, 15.5) with open wildlife escape arc
    d_kari = np.sqrt((XX - 24.0) ** 2 + (ZZ - 15.5) ** 2)
    ang = np.arctan2(ZZ - 15.5, XX - 24.0)
    escape_corridor = (np.abs(ang - 0.75) < 0.55).astype(np.float32)
    cool_mosaic = np.clip(np.exp(-((d_kari - 32.0) / 14.0) ** 2), 0.0, 1.0) * (1.0 - escape_corridor)
    regrowth = np.clip(cool_mosaic * 0.9 + soil_moist * 0.35, 0.0, 1.0)

    fire_vol = np.stack([fuel_load, soil_moist, cool_mosaic, regrowth], axis=-1).reshape((64, 1, 64, 4))
    write_m64_volume(
        Path(r"C:\github\australian-history\05_plenum_3d_prep\real_dem_terrain_v2\snowy_river_fire_ecology_v1.m64"),
        "snowy_fire_ecol",
        (64, 1, 64),
        4,
        fire_vol,
    )


if __name__ == "__main__":
    main()
