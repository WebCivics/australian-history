#!/usr/bin/env python3
"""
Deterministic Copernicus GLO-30 (30m) DEM sampler & VibeScript generator
for Twofold Bay (Tullemullerer / Bilgalera) - Bundian Pass - Delegate - Cape Howe
coastal-to-alpine corridor.

Inputs:
  C:\\github\\australian-history\\05_plenum_3d_prep\\dem_tiles\\Copernicus_DSM_COG_10_*.tif
Outputs:
  C:\\github\\australian-history\\05_plenum_3d_prep\\dem_tiles\\twofold_bay_bundian_real_dem_source.png
  C:\\github\\australian-history\\05_plenum_3d_prep\\twofold_bay_bundian_real_dem.vibe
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
VIBE_OUT = ROOT / "05_plenum_3d_prep" / "twofold_bay_bundian_real_dem.vibe"
PNG_SRC_OUT = DEM_DIR / "twofold_bay_bundian_real_dem_source.png"

# Coastal-to-alpine corridor bounding box:
# Delegate - Bundian Pass - Towamba - Twofold Bay (Bilgalera) - Cape Howe
LAT_NORTH = -36.85
LAT_SOUTH = -37.55
LON_WEST = 148.80
LON_EAST = 150.05

GRID_SIDE = 64
# Synth 0.0.41.32 parse_heightfield admits 0 < cell_spacing_m <= 1000.0.
CELL_SPACING_M = 250.0
NAV_SIDE = 11
NAV_CELL_SPACING_M = 30.0  # Native 30m Copernicus GLO-30 coastal patch at Bilgalera / Twofold Bay
NAV_CENTER_LAT = -37.10
NAV_CENTER_LON = 149.90

RELIEF_W = 512
RELIEF_H = 512

# Tile registry: (south_deg, west_deg) -> filename
# Each Copernicus GLO-30 1x1 deg COG covers [south_deg, south_deg+1] x [west_deg, west_deg+1]
# with pixel (0, 0) at (north = south_deg + 1, west = west_deg) and 3600x3600 pixels (1 arcsec).
TILES = {
    (-37, 148): "Copernicus_DSM_COG_10_S37_00_E148_00_DEM.tif",
    (-37, 149): "Copernicus_DSM_COG_10_S37_00_E149_00_DEM.tif",
    (-37, 150): "Copernicus_DSM_COG_10_S37_00_E150_00_DEM.tif",
    (-38, 148): "Copernicus_DSM_COG_10_S38_00_E148_00_DEM.tif",
    (-38, 149): "Copernicus_DSM_COG_10_S38_00_E149_00_DEM.tif",
    (-38, 150): "Copernicus_DSM_COG_10_S38_00_E150_00_DEM.tif",
}


def load_mosaic() -> tuple[np.ndarray, float, float, float]:
    """Assemble a 2x3 degree float32 mosaic covering lat [-38, -36], lon [148, 151]."""
    mosaic = np.zeros((7200, 10800), dtype=np.float32)
    for (s_deg, w_deg), fname in TILES.items():
        path = DEM_DIR / fname
        if not path.exists():
            raise FileNotFoundError(f"Missing required DEM tile: {path}")
        arr = tifffile.imread(path).astype(np.float32)
        if arr.shape != (3600, 3600):
            raise ValueError(f"Unexpected tile shape {arr.shape} for {fname}")
        arr = np.nan_to_num(arr, nan=0.0)
        row_off = 0 if s_deg == -37 else 3600
        col_off = (w_deg - 148) * 3600
        mosaic[row_off : row_off + 3600, col_off : col_off + 3600] = arr
    # North edge = -36.0, West edge = 148.0, pixel size = 1/3600 deg
    return mosaic, -36.0, 148.0, 1.0 / 3600.0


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


def compute_sea_distance(water_mask: np.ndarray, max_steps: int = 36) -> np.ndarray:
    """Simple deterministic Manhattan/Chebyshev coastal shelf distance inside water pixels."""
    dist = np.where(water_mask, float(max_steps), 0.0).astype(np.float32)
    for _ in range(max_steps):
        padded = np.pad(dist, 1, mode="edge")
        nbr_min = np.minimum.reduce(
            [
                padded[:-2, 1:-1] + 1.0,
                padded[2:, 1:-1] + 1.0,
                padded[1:-1, :-2] + 1.0,
                padded[1:-1, 2:] + 1.0,
                padded[:-2, :-2] + 1.414,
                padded[:-2, 2:] + 1.414,
                padded[2:, :-2] + 1.414,
                padded[2:, 2:] + 1.414,
            ]
        )
        dist = np.where(water_mask, np.minimum(dist, nbr_min), 0.0)
    return np.clip(dist / float(max_steps), 0.0, 1.0)


def render_hypsometric_coastal_relief(elev_hi: np.ndarray, dx_m: float, dy_m: float) -> np.ndarray:
    """Render a shaded hypsometric + bathymetric-coastline relief RGBA8 image from real metres ASL."""
    h, w = elev_hi.shape
    dzdy, dzdx = np.gradient(elev_hi, dy_m, dx_m)

    # Vertical exaggeration 2.4x for crisp escarpment & coastal headland readability
    exag = 2.4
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

    # Hypsometric stops (metres ASL -> RGB) calibrated to Sapphire Coast / Bundian Pass / Monaro Escarpment
    stops_m = np.array([0.25, 18.0, 120.0, 320.0, 620.0, 920.0, 1280.0], dtype=np.float32)
    stops_rgb = np.array(
        [
            [212.0, 198.0, 154.0],  # 0.25m: coastal beach / Bilgalera shoreline sand
            [52.0, 112.0, 68.0],    # 18m: coastal eucalypt / Pambula-Towamba lowlands
            [42.0, 98.0, 58.0],     # 120m: dense coastal forest & Towamba river valley
            [86.0, 128.0, 70.0],    # 320m: foothills & Great Escarpment lower slopes
            [144.0, 148.0, 84.0],   # 620m: Bundian Pass / Cathcart upland transition
            [184.0, 162.0, 102.0],  # 920m: Delegate / Monaro tableland ochre
            [216.0, 206.0, 188.0],  # 1280m: high escarpment peaks (Brown Mtn / Mt Tingaringy)
        ],
        dtype=np.float32,
    )

    r_land = np.interp(elev_hi, stops_m, stops_rgb[:, 0]) * shade
    g_land = np.interp(elev_hi, stops_m, stops_rgb[:, 1]) * shade
    b_land = np.interp(elev_hi, stops_m, stops_rgb[:, 2]) * shade

    # Subtle 100 m topographic contour lines on land
    frac = np.abs(((elev_hi / 100.0) % 1.0) - 0.5)
    contour_mask = (elev_hi > 10.0) & (frac > 0.465)
    contour_mul = np.where(contour_mask, 0.84, 1.0).astype(np.float32)
    r_land *= contour_mul
    g_land *= contour_mul
    b_land *= contour_mul

    # Sea / Twofold Bay / Tasman Sea bathymetric-coastline styling (<= 0.25 m ASL)
    water_mask = elev_hi <= 0.25
    sea_t = compute_sea_distance(water_mask, max_steps=36)
    # Shallow harbor turquoise -> mid coastal blue -> deep Tasman Sea pelagic navy
    sea_stops = np.array([0.0, 0.14, 0.45, 1.0], dtype=np.float32)
    sea_rgb = np.array(
        [
            [92.0, 168.0, 184.0],  # shoreline surf / shallow harbor shelf
            [42.0, 118.0, 156.0],  # Twofold Bay & sheltered coastal waters
            [24.0, 76.0, 124.0],   # continental shelf blue
            [14.0, 46.0, 88.0],    # deep Tasman Sea
        ],
        dtype=np.float32,
    )
    r_sea = np.interp(sea_t, sea_stops, sea_rgb[:, 0])
    g_sea = np.interp(sea_t, sea_stops, sea_rgb[:, 1])
    b_sea = np.interp(sea_t, sea_stops, sea_rgb[:, 2])

    # Crisp dark coastline edge where land meets water
    padded_w = np.pad(water_mask, 1, mode="edge")
    touches_water = (
        padded_w[:-2, 1:-1]
        | padded_w[2:, 1:-1]
        | padded_w[1:-1, :-2]
        | padded_w[1:-1, 2:]
    )
    coastline_edge = (~water_mask) & touches_water

    r = np.where(water_mask, r_sea, r_land)
    g = np.where(water_mask, g_sea, g_land)
    b = np.where(water_mask, b_sea, b_land)

    r = np.where(coastline_edge, r * 0.65, r)
    g = np.where(coastline_edge, g * 0.68, g)
    b = np.where(coastline_edge, b * 0.72, b)

    rgba = np.empty((h, w, 4), dtype=np.uint8)
    rgba[..., 0] = np.clip(np.round(r), 0, 255).astype(np.uint8)
    rgba[..., 1] = np.clip(np.round(g), 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(np.round(b), 0, 255).astype(np.uint8)
    rgba[..., 3] = 255
    return rgba


def format_float_list(vals: np.ndarray, per_line: int = 16) -> str:
    flat = [f"{float(v):.2f}" for v in vals.ravel()]
    lines = []
    for i in range(0, len(flat), per_line):
        lines.append("    " + ", ".join(flat[i : i + per_line]))
    return "[\n" + ",\n".join(lines) + "\n  ]"


def main() -> None:
    mosaic, north_lat, west_lon, deg_per_px = load_mosaic()

    # 1. Exact 64x64 grid across Delegate - Bundian Pass - Towamba - Twofold Bay - Cape Howe
    lats_64 = np.linspace(LAT_NORTH, LAT_SOUTH, GRID_SIDE, dtype=np.float64)
    lons_64 = np.linspace(LON_WEST, LON_EAST, GRID_SIDE, dtype=np.float64)
    lon_grid_64, lat_grid_64 = np.meshgrid(lons_64, lats_64)
    elev_64 = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_64, lon_grid_64)

    # 2. Native 30m Copernicus GLO-30 11x11 coastal patch centered on Bilgalera / Twofold Bay (-37.10, 149.90)
    half_span_lat = (NAV_SIDE * NAV_CELL_SPACING_M * 0.5) / 111_132.0
    half_span_lon = (NAV_SIDE * NAV_CELL_SPACING_M * 0.5) / (
        111_320.0 * math.cos(math.radians(NAV_CENTER_LAT))
    )
    lats_nav = np.linspace(
        NAV_CENTER_LAT + half_span_lat, NAV_CENTER_LAT - half_span_lat, NAV_SIDE, dtype=np.float64
    )
    lons_nav = np.linspace(
        NAV_CENTER_LON - half_span_lon, NAV_CENTER_LON + half_span_lon, NAV_SIDE, dtype=np.float64
    )
    lon_grid_nav, lat_grid_nav = np.meshgrid(lons_nav, lats_nav)
    elev_nav = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_nav, lon_grid_nav)

    # 3. High-res 512x512 grid from real 30m Copernicus DEM for shaded hypsometric + bathymetric relief PNG
    lats_hi = np.linspace(LAT_NORTH, LAT_SOUTH, RELIEF_H, dtype=np.float64)
    lons_hi = np.linspace(LON_WEST, LON_EAST, RELIEF_W, dtype=np.float64)
    lon_grid_hi, lat_grid_hi = np.meshgrid(lons_hi, lats_hi)
    elev_hi = sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, lat_grid_hi, lon_grid_hi)

    mid_lat_rad = math.radians(0.5 * (LAT_NORTH + LAT_SOUTH))
    span_y_m = abs(LAT_NORTH - LAT_SOUTH) * 111_132.0
    span_x_m = abs(LON_EAST - LON_WEST) * 111_320.0 * math.cos(mid_lat_rad)
    dx_hi = span_x_m / (RELIEF_W - 1)
    dy_hi = span_y_m / (RELIEF_H - 1)

    relief_rgba = render_hypsometric_coastal_relief(elev_hi, dx_hi, dy_hi)
    write_rgba_png(PNG_SRC_OUT, relief_rgba)

    # 4. Print exact real elevation stats & landmark checks
    ocean_pct_hi = 100.0 * float(np.mean(elev_hi <= 0.25))
    print("=== Copernicus GLO-30 (30m) Real DEM Statistics (Twofold Bay - Bundian Pass - Delegate - Cape Howe) ===")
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
        f"mean={float(elev_hi.mean()):.2f} m, std={float(elev_hi.std()):.2f} m, "
        f"water<=0.25m={ocean_pct_hi:.1f}%"
    )
    print(
        f"11x11 nav grid (cell_spacing_m={NAV_CELL_SPACING_M:.1f} at Bilgalera): "
        f"min={float(elev_nav.min()):.2f} m, max={float(elev_nav.max()):.2f} m, "
        f"mean={float(elev_nav.mean()):.2f} m"
    )

    landmarks = [
        ("Bilgalera / Fisheries Beach", -37.1000, 149.9000),
        ("Twofold Bay / Eden (Tullemullerer)", -37.0800, 149.9000),
        ("Cape Howe", -37.5050, 149.9780),
        ("Green Cape", -37.2610, 150.0490),
        ("Towamba Valley", -37.0860, 149.6870),
        ("Mt Imlay (Balawan)", -37.1790, 149.7360),
        ("Bundian Pass / Cathcart escarpment", -36.8850, 149.4000),
        ("Delegate", -37.0439, 148.9408),
    ]
    print("--- Landmark 30m Copernicus GLO-30 Elevations ---")
    for name, lat, lon in landmarks:
        val = float(
            sample_bilinear(mosaic, north_lat, west_lon, deg_per_px, np.array([lat]), np.array([lon]))[0]
        )
        print(f"  {name:38s} ({lat:.4f}, {lon:.4f}): {val:.2f} m ASL")

    # 5. Generate twofold_bay_bundian_real_dem.vibe
    samples_64_str = format_float_list(elev_64, per_line=16)
    samples_nav_str = format_float_list(elev_nav, per_line=11)

    vibe_source = f"""requires [capability("capability.invoke")];

// Twofold Bay (Tullemullerer / Bilgalera) - Bundian Pass - Delegate - Cape Howe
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

// Model sea-level (0.5 m) coastal harbor water for Twofold Bay & Tasman Sea
let hydro = capability.invoke("hypermedia.manifold.accumulate_snow_lakes", {{
  heightfield: dem_heightfield,
  snow: {{
    snow_line_m: 1350.0,
    snowfall_m: 0.5,
    melt_m: 0.25,
    talus_deg: 36.0,
    steps: 6
  }},
  lake_floor_m: 0.5,
  lake_iterations: 48,
  shore_width_m: 500.0
}});

// Seal Matter-64 (.m64) STRATA container anchored at Twofold Bay (-37.08, 149.90)
let m64_strata = capability.invoke("hypermedia.geodesy.compile_m64", {{
  origin_lat_lon: [-37.08, 149.90],
  heightfield: hydro.heightfield,
  record_mode: "strata"
}});

// Verify per-record CRC-32C integrity of the sealed .m64 container
let m64_check = capability.invoke("hypermedia.geodesy.verify_m64", {{
  m64: m64_strata
}});

// Native 30m Copernicus GLO-30 11x11 coastal patch centered on Bilgalera / Twofold Bay (-37.10, 149.90)
let nav_heightfield = {{
  side: {NAV_SIDE},
  cell_spacing_m: {NAV_CELL_SPACING_M:.1f},
  origin_m: [0.0, 0.0, 0.0],
  height_units: "m",
  no_data: "none",
  samples: {samples_nav_str}
}};

// Build walkable 2.5D coastal navigation polygons at Bilgalera / Twofold Bay
let nav = capability.invoke("hypermedia.kinetics.build_navmesh", {{
  mode: "terrain_25d",
  source: nav_heightfield,
  agent_radius_m: 1.5,
  max_slope_deg: 35.0,
  step_height_m: 10.0
}});

// Anchor geodetic coordinates for Bilgalera, Twofold Bay/Eden, Cape Howe, and Delegate
let anchor_bilgalera = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.90,
  lat: -37.10,
  zoom: 12
}});

let anchor_twofold_bay_eden = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.90,
  lat: -37.08,
  zoom: 12
}});

let anchor_cape_howe = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 149.978,
  lat: -37.505,
  zoom: 12
}});

let anchor_delegate = capability.invoke("hypermedia.locus.transcode_geospatial_vector", {{
  lon: 148.9408,
  lat: -37.0439,
  zoom: 12
}});

// Import real Copernicus GLO-30 shaded hypsometric + bathymetric-coastline relief RGBA lattice and encode sealed PNG
let relief_rgba = capability.invoke("hypermedia.radiance.import_rgba_png", {{
  input: "real_dem_relief_src",
  profile: "8-bit"
}});

let relief_png = capability.invoke("hypermedia.radiance.encode_rgba_png", {{
  image: relief_rgba
}});

let mut asset = {{
  files: [
    {{ key: "twofold_bay_bundian_real_dem.m64", resource: m64_strata }},
    {{ key: "twofold_bay_bundian_real_dem_relief.png", resource: relief_png }},
    {{ key: "bilgalera_anchor.wkb", resource: anchor_bilgalera.wkb_resource }},
    {{ key: "twofold_bay_eden_anchor.wkb", resource: anchor_twofold_bay_eden.wkb_resource }},
    {{ key: "cape_howe_anchor.wkb", resource: anchor_cape_howe.wkb_resource }},
    {{ key: "delegate_anchor.wkb", resource: anchor_delegate.wkb_resource }}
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
