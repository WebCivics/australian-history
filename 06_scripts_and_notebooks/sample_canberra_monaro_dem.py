#!/usr/bin/env python3
"""
Deterministic Copernicus GLO-30 (30m) DEM sampler & VibeScript generator
for Tile Group A: Canberra / Limestone Plains / Giribombery / Tinderry /
George Canning's Pass / Michelago / Kuma (Cooma).

Inputs:
  C:\\github\\australian-history\\05_plenum_3d_prep\\dem_tiles\\Copernicus_DSM_COG_10_*.tif
Outputs:
  C:\\github\\australian-history\\05_plenum_3d_prep\\dem_tiles\\canberra_tinderry_monaro_real_dem_source.png
  C:\\github\\australian-history\\05_plenum_3d_prep\\canberra_tinderry_monaro_real_dem.vibe
"""

from __future__ import annotations

import hashlib
import math
import struct
import zlib
from pathlib import Path
import numpy as np
import tifffile

ROOT = Path(r"C:\github\australian-history")
DEM_DIR = ROOT / "05_plenum_3d_prep" / "dem_tiles"
VIBE_OUT = ROOT / "05_plenum_3d_prep" / "canberra_tinderry_monaro_real_dem.vibe"
PNG_SRC_OUT = DEM_DIR / "canberra_tinderry_monaro_real_dem_source.png"

# Tile Group A bounding box: Canberra - Namadgi - Tinderry - Michelago - Cooma
# Southern edge (-36.45) overlaps cleanly with Monaro-Alps-Omeo (-36.40..-37.12)
LAT_NORTH = -35.20
LAT_SOUTH = -36.45
LON_WEST = 148.60
LON_EAST = 149.55

GRID_SIDE = 64
CELL_SPACING_M = 250.0
NAV_SIDE = 11
NAV_CELL_SPACING_M = 30.0  # Real 30m native Copernicus GLO-30 walkable sector at Limestone Plains / Molonglo
NAV_CENTER_LAT = -35.29
NAV_CENTER_LON = 149.13

RELIEF_W = 512
RELIEF_H = 512

# Tile registry: (south_deg, west_deg) -> filename
# Each Copernicus GLO-30 1x1 deg COG covers [south_deg, south_deg+1] x [west_deg, west_deg+1]
# with pixel (0, 0) at (north = south_deg + 1, west = west_deg) and 3600x3600 pixels (1 arcsec).
TILES = {
    (-36, 148): "Copernicus_DSM_COG_10_S36_00_E148_00_DEM.tif",
    (-36, 149): "Copernicus_DSM_COG_10_S36_00_E149_00_DEM.tif",
    (-37, 148): "Copernicus_DSM_COG_10_S37_00_E148_00_DEM.tif",
    (-37, 149): "Copernicus_DSM_COG_10_S37_00_E149_00_DEM.tif",
}


def load_mosaic() -> tuple[np.ndarray, float, float, float]:
    """Assemble a 2x2 degree float32 mosaic covering lat [-37, -35], lon [148, 150]."""
    mosaic = np.full((7200, 7200), np.nan, dtype=np.float32)
    for (s_deg, w_deg), fname in TILES.items():
        path = DEM_DIR / fname
        if not path.exists():
            raise FileNotFoundError(f"Missing required DEM tile: {path}")
        arr = tifffile.imread(path).astype(np.float32)
        if arr.shape != (3600, 3600):
            raise ValueError(f"Unexpected tile shape {arr.shape} for {fname}")
        row_off = 0 if s_deg == -36 else 3600
        col_off = 0 if w_deg == 148 else 3600
        mosaic[row_off : row_off + 3600, col_off : col_off + 3600] = arr
    # North edge = -35.0, West edge = 148.0, pixel size = 1/3600 deg
    return mosaic, -35.0, 148.0, 1.0 / 3600.0


def sample_bilinear(
    mosaic: np.ndarray,
    north_lat: float,
    west_lon: float,
    deg_per_px: float,
    lats: np.ndarray,
    lons: np.ndarray,
) -> np.ndarray:
    """Bilinearly sample elevation (metres ASL) at arrays of (lat, lon)."""
    fy = (north_lat - lats) / deg_per_px
    fx = (lons - west_lon) / deg_per_px
    h, w = mosaic.shape
    fy = np.clip(fy, 0.0, h - 1.0001)
    fx = np.clip(fx, 0.0, w - 1.0001)

    y0 = np.floor(fy).astype(np.int64)
    x0 = np.floor(fx).astype(np.int64)
    y1 = np.minimum(y0 + 1, h - 1)
    x1 = np.minimum(x0 + 1, w - 1)

    wy = (fy - y0).astype(np.float32)
    wx = (fx - x0).astype(np.float32)

    v00 = mosaic[y0, x0]
    v01 = mosaic[y0, x1]
    v10 = mosaic[y1, x0]
    v11 = mosaic[y1, x1]

    return (
        v00 * (1.0 - wy) * (1.0 - wx)
        + v01 * (1.0 - wy) * wx
        + v10 * wy * (1.0 - wx)
        + v11 * wy * wx
    )


def write_rgba_png(path: Path, rgba: np.ndarray) -> None:
    """Write a deterministic 8-bit straight-alpha RGBA PNG without external deps."""
    height, width, channels = rgba.shape
    assert channels == 4 and rgba.dtype == np.uint8

    def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)

    raw_rows = b"".join(b"\x00" + rgba[y].tobytes() for y in range(height))
    compressed = zlib.compress(raw_rows, level=9)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png_bytes = (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", ihdr)
        + png_chunk(b"IDAT", compressed)
        + png_chunk(b"IEND", b"")
    )
    path.write_bytes(png_bytes)


def render_hypsometric_relief(elev_hi: np.ndarray, dx_m: float, dy_m: float) -> np.ndarray:
    """Render a shaded hypsometric relief RGBA8 image from real metres ASL."""
    h, w = elev_hi.shape
    dzdy, dzdx = np.gradient(elev_hi, dy_m, dx_m)

    # Vertical exaggeration 2.2x for clear topographic readability across the corridor
    exag = 2.2
    nx = -dzdx * exag
    ny = -dzdy * exag
    nz = np.ones_like(nx)
    nlen = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-6
    nx /= nlen
    ny /= nlen
    nz /= nlen

    # NW sunlight + subtle NE fill light
    l1 = np.array([-0.55, -0.55, 0.63], dtype=np.float32)
    l1 /= np.linalg.norm(l1)
    l2 = np.array([0.40, -0.35, 0.85], dtype=np.float32)
    l2 /= np.linalg.norm(l2)

    shade1 = np.clip(nx * l1[0] + ny * l1[1] + nz * l1[2], 0.0, 1.0)
    shade2 = np.clip(nx * l2[0] + ny * l2[1] + nz * l2[2], 0.0, 1.0)
    shade = np.clip(0.28 + 0.62 * shade1 + 0.18 * shade2, 0.22, 1.08)

    # Hypsometric stops (metres ASL -> RGB) calibrated to Canberra / Limestone Plains / Tinderry / Namadgi / Monaro
    stops_m = np.array([450.0, 560.0, 750.0, 1000.0, 1300.0, 1600.0, 1920.0], dtype=np.float32)
    stops_rgb = np.array(
        [
            [52.0, 106.0, 64.0],   # 450m: Murrumbidgee river valley floor
            [92.0, 136.0, 78.0],   # 560m: Limestone Plains / Molonglo / Lake Burley Griffin basin
            [132.0, 152.0, 88.0],  # 750m: Michelago / Cooma (Kuma) Monaro tableland grass-woodland
            [172.0, 154.0, 96.0],  # 1000m: Tinderry / Brindabella montane eucalyptus slopes
            [184.0, 168.0, 136.0], # 1300m: subalpine granite ridges
            [218.0, 224.0, 232.0], # 1600m: Namadgi / Tinderry alpine snowline
            [246.0, 249.0, 255.0], # 1920m: Mt Bimberi / Namadgi summit snow
        ],
        dtype=np.float32,
    )

    r = np.interp(elev_hi, stops_m, stops_rgb[:, 0])
    g = np.interp(elev_hi, stops_m, stops_rgb[:, 1])
    b = np.interp(elev_hi, stops_m, stops_rgb[:, 2])

    # Subtle 100 m topographic contour lines
    frac = np.abs(((elev_hi / 100.0) % 1.0) - 0.5)
    contour_mask = frac > 0.465
    contour_mul = np.where(contour_mask, 0.84, 1.0).astype(np.float32)

    rgba = np.empty((h, w, 4), dtype=np.uint8)
    rgba[..., 0] = np.clip(np.round(r * shade * contour_mul), 0, 255).astype(np.uint8)
    rgba[..., 1] = np.clip(np.round(g * shade * contour_mul), 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(np.round(b * shade * contour_mul), 0, 255).astype(np.uint8)
    rgba[..., 3] = 255
    return rgba


def format_float_list(vals: np.ndarray, per_line: int = 16) -> str:
    flat = [f"{float(v):.2f}" for v in vals.ravel()]
    lines = []
    for i in range(0, len(flat), per_line):
        lines.append("    " + ", ".join(flat[i : i + per_line]))
    return "[\n" + ",\n".join(lines) + "\n  ]"


def regional_max(
    mosaic: np.ndarray,
    north_lat: float,
    west_lon: float,
    deg_per_px: float,
    lat_n: float,
    lat_s: float,
    lon_w: float,
    lon_e: float,
) -> tuple[float, float, float]:
    r0 = max(0, int(round((north_lat - lat_n) / deg_per_px)))
    r1 = min(mosaic.shape[0], int(round((north_lat - lat_s) / deg_per_px)))
    c0 = max(0, int(round((lon_w - west_lon) / deg_per_px)))
    c1 = min(mosaic.shape[1], int(round((lon_e - west_lon) / deg_per_px)))
    sub = mosaic[r0:r1, c0:c1]
    idx = int(np.nanargmax(sub))
    dr, dc = divmod(idx, sub.shape[1])
    peak_lat = north_lat - (r0 + dr) * deg_per_px
    peak_lon = west_lon + (c0 + dc) * deg_per_px
    return float(sub[dr, dc]), peak_lat, peak_lon


def main() -> None:
    mosaic, north_lat, west_lon, deg_per_px = load_mosaic()

    # 1. Exact 64x64 grid across Canberra - Namadgi - Tinderry - Michelago - Cooma
    lats_64 = np.linspace(LAT_NORTH, LAT_SOUTH, GRID_SIDE, dtype=np.float64)
    lons_64 = np.linspace(LON_WEST, LON_EAST, GRID_SIDE, dtype=np.float64)
    lon_grid_64, lat_grid_64 = np.meshgrid(lons_64, lats_64)
    elev_64 = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_64, lon_grid_64)

    # 2. Real 11x11 native 30m Copernicus GLO-30 walkable sector centered on Limestone Plains / Molonglo (-35.29, 149.13)
    half_span_lat = (NAV_SIDE * NAV_CELL_SPACING_M * 0.5) / 111_132.0
    half_span_lon = (NAV_SIDE * NAV_CELL_SPACING_M * 0.5) / (111_320.0 * math.cos(math.radians(NAV_CENTER_LAT)))
    lats_nav = np.linspace(NAV_CENTER_LAT + half_span_lat, NAV_CENTER_LAT - half_span_lat, NAV_SIDE, dtype=np.float64)
    lons_nav = np.linspace(NAV_CENTER_LON - half_span_lon, NAV_CENTER_LON + half_span_lon, NAV_SIDE, dtype=np.float64)
    lon_grid_nav, lat_grid_nav = np.meshgrid(lons_nav, lats_nav)
    elev_nav = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_nav, lon_grid_nav)

    # 3. High-res 512x512 grid from real 30m Copernicus DEM for shaded hypsometric relief PNG
    lats_hi = np.linspace(LAT_NORTH, LAT_SOUTH, RELIEF_H, dtype=np.float64)
    lons_hi = np.linspace(LON_WEST, LON_EAST, RELIEF_W, dtype=np.float64)
    lon_grid_hi, lat_grid_hi = np.meshgrid(lons_hi, lats_hi)
    elev_hi = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_hi, lon_grid_hi)

    mid_lat_rad = math.radians(0.5 * (LAT_NORTH + LAT_SOUTH))
    span_y_m = abs(LAT_NORTH - LAT_SOUTH) * 111_132.0
    span_x_m = abs(LON_EAST - LON_WEST) * 111_320.0 * math.cos(mid_lat_rad)
    dx_hi = span_x_m / (RELIEF_W - 1)
    dy_hi = span_y_m / (RELIEF_H - 1)

    relief_rgba = render_hypsometric_relief(elev_hi, dx_hi, dy_hi)
    write_rgba_png(PNG_SRC_OUT, relief_rgba)

    # 4. Print exact real elevation stats & landmark checks
    print("=== Copernicus GLO-30 (30m) Real DEM Statistics: Tile Group A (Canberra-Tinderry-Monaro) ===")
    print(f"Box: lat [{LAT_NORTH:.2f}, {LAT_SOUTH:.2f}], lon [{LON_WEST:.2f}, {LON_EAST:.2f}]")
    print(f"Corridor span: {span_x_m/1000.0:.2f} km E-W x {span_y_m/1000.0:.2f} km N-S")
    print(
        f"64x64 grid (cell_spacing_m={CELL_SPACING_M:.1f}): "
        f"min={float(elev_64.min()):.2f} m, max={float(elev_64.max()):.2f} m, "
        f"mean={float(elev_64.mean()):.2f} m, std={float(elev_64.std()):.2f} m"
    )
    print(
        f"512x512 hi-res relief: "
        f"min={float(elev_hi.min()):.2f} m, max={float(elev_hi.max()):.2f} m, "
        f"mean={float(elev_hi.mean()):.2f} m"
    )
    print(
        f"11x11 nav grid (cell_spacing_m={NAV_CELL_SPACING_M:.1f}): "
        f"min={float(elev_nav.min()):.2f} m, max={float(elev_nav.max()):.2f} m, "
        f"mean={float(elev_nav.mean()):.2f} m"
    )

    landmarks = [
        ("Canberra / Limestone Plains", -35.2809, 149.1300),
        ("Molonglo / Lake Burley Griffin", -35.2900, 149.1300),
        ("Giribombery", -35.3800, 149.1800),
        ("Michelago / George Canning's Pass", -35.7167, 149.1667),
        ("Tinderry Twins (approx)", -35.7028, 149.2667),
        ("Namadgi / Mt Bimberi", -35.6608, 148.7903),
        ("Cooma / Kuma", -36.2353, 149.1264),
    ]
    print("--- Landmark 30m Copernicus GLO-30 Elevations ---")
    for name, lat, lon in landmarks:
        val = float(sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, np.array([lat]), np.array([lon]))[0])
        print(f"  {name:36s} ({lat:.4f}, {lon:.4f}): {val:.2f} m ASL")

    t_max, t_lat, t_lon = regional_max(mosaic, north_lat, west_lon, deg_per_px, -35.60, -35.80, 149.20, 149.35)
    n_max, n_lat, n_lon = regional_max(mosaic, north_lat, west_lon, deg_per_px, -35.40, -35.85, 148.65, 148.95)
    print(f"  Tinderry Range 30m peak              ({t_lat:.4f}, {t_lon:.4f}): {t_max:.2f} m ASL")
    print(f"  Namadgi / Brindabella 30m peak       ({n_lat:.4f}, {n_lon:.4f}): {n_max:.2f} m ASL")

    # 5. Generate canberra_tinderry_monaro_real_dem.vibe
    samples_64_str = format_float_list(elev_64, per_line=16)
    samples_nav_str = format_float_list(elev_nav, per_line=16)

    vibe_source = f"""requires [capability("capability.invoke")];

// Tile Group A: Canberra / Limestone Plains / Giribombery / Tinderry / George Canning's Pass / Michelago / Kuma (Cooma)
// Source: Real Copernicus GLO-30 (30m) DEM (AWS Open Data, public domain)
// Box: lat [{LAT_NORTH:.2f}, {LAT_SOUTH:.2f}], lon [{LON_WEST:.2f}, {LON_EAST:.2f}]
// 64x64 real metres ASL: min={float(elev_64.min()):.2f} m, max={float(elev_64.max()):.2f} m, mean={float(elev_64.mean()):.2f} m

let dem_heightfield = {{
  side: {GRID_SIDE},
  cell_spacing_m: {CELL_SPACING_M:.1f},
  origin_m: [0.0, 0.0, 0.0],
  height_units: "m",
  no_data: "none",
  samples: {samples_64_str}
}};

// Model Namadgi alpine snowline (1600 m ASL) and Lake Burley Griffin / Molonglo valley floor (555 m ASL)
let hydro = capability.invoke("hypermedia.manifold.accumulate_snow_lakes", {{
  heightfield: dem_heightfield,
  snow: {{
    snow_line_m: 1600.0,
    snowfall_m: 2.0,
    melt_m: 0.25,
    talus_deg: 36.0,
    steps: 6
  }},
  lake_floor_m: 555.0,
  lake_iterations: 48,
  shore_width_m: 500.0
}});

// Seal Matter-64 (.m64) STRATA container anchored at Canberra / Limestone Plains (-35.2809, 149.1300)
let m64_strata = capability.invoke("hypermedia.geodesy.compile_m64", {{
  origin_lat_lon: [-35.2809, 149.1300],
  heightfield: hydro.heightfield,
  record_mode: "strata"
}});

// Verify per-record CRC-32C integrity of the sealed .m64 container
let m64_check = capability.invoke("hypermedia.geodesy.verify_m64", {{
  m64: m64_strata
}});

// Real 11x11 native 30m Copernicus GLO-30 walkable sector centered on Limestone Plains / Molonglo (-35.29, 149.13)
let nav_heightfield = {{
  side: {NAV_SIDE},
  cell_spacing_m: {NAV_CELL_SPACING_M:.1f},
  origin_m: [0.0, 0.0, 0.0],
  height_units: "m",
  no_data: "none",
  samples: {samples_nav_str}
}};

// Build walkable 2.5D open-world navigation polygons across the Limestone Plains / Molonglo patch
let nav = capability.invoke("hypermedia.kinetics.build_navmesh", {{
  mode: "terrain_25d",
  source: nav_heightfield,
  agent_radius_m: 1.5,
  max_slope_deg: 35.0,
  step_height_m: 10.0
}});

// Anchor geodetic coordinates for Limestone Plains (Canberra), Giribombery, Michelago, and Kuma (Cooma)
let anchor_limestone_canberra = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.1300,
  lat: -35.2809,
  zoom: 12
}});

let anchor_giribombery = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.1800,
  lat: -35.3800,
  zoom: 12
}});

let anchor_michelago = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.1667,
  lat: -35.7167,
  zoom: 12
}});

let anchor_cooma_kuma = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.1264,
  lat: -36.2353,
  zoom: 12
}});

// Import real Copernicus GLO-30 shaded hypsometric relief RGBA lattice and encode sealed PNG
let relief_rgba = capability.invoke("hypermedia.radiance.import_rgba_png", {{
  input: "real_dem_relief_src",
  profile: "8-bit"
}});

let relief_png = capability.invoke("hypermedia.radiance.encode_rgba_png", {{
  image: relief_rgba
}});

let mut asset = {{
  files: [
    {{ key: "canberra_tinderry_monaro_real_dem.m64", resource: m64_strata }},
    {{ key: "canberra_tinderry_monaro_real_dem_relief.png", resource: relief_png }},
    {{ key: "limestone_canberra_anchor.wkb", resource: anchor_limestone_canberra.wkb_resource }},
    {{ key: "giribombery_anchor.wkb", resource: anchor_giribombery.wkb_resource }},
    {{ key: "michelago_anchor.wkb", resource: anchor_michelago.wkb_resource }},
    {{ key: "cooma_kuma_anchor.wkb", resource: anchor_cooma_kuma.wkb_resource }}
  ]
}};
"""

    VIBE_OUT.write_text(vibe_source, encoding="utf-8", newline="\n")
    vibe_sha = hashlib.sha256(VIBE_OUT.read_bytes()).hexdigest()
    png_sha = hashlib.sha256(PNG_SRC_OUT.read_bytes()).hexdigest()
    print(f"Wrote {VIBE_OUT} ({VIBE_OUT.stat().st_size} bytes, sha256={vibe_sha})")
    print(f"Wrote {PNG_SRC_OUT} ({PNG_SRC_OUT.stat().st_size} bytes, sha256={png_sha})")


if __name__ == "__main__":
    main()
