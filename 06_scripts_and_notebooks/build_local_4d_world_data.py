import json
import math
import shutil
from pathlib import Path
import numpy as np
import tifffile
from PIL import Image

DEM_DIR = Path(r"C:\github\australian-history\05_plenum_3d_prep\dem_tiles")
APP_DIR = Path(r"C:\github\australian-history\app")
TERRAIN_OUT = APP_DIR / "assets" / "terrain"
MODELS_OUT = APP_DIR / "assets" / "models"
TERRAIN_OUT.mkdir(parents=True, exist_ok=True)
MODELS_OUT.mkdir(parents=True, exist_ok=True)

# Domain spanning Canberra -> Monaro -> Mt Kosciuszko -> Omeo -> Twofold Bay
LON_MIN, LON_MAX = 147.30, 150.10
LAT_MIN, LAT_MAX = -37.55, -35.20  # south to north
GRID_W, GRID_H = 512, 512
TEX_W, TEX_H = 1024, 1024

# Tile map: Copernicus tile S{lat_s}_00_E{lon_w}_00 covers lat in [-lat_s, -lat_s+1], lon in [lon_w, lon_w+1]
# Row 0 in Copernicus GeoTIFF is north edge (-lat_s + 1), last row is south edge (-lat_s).
def load_dem_grid(w, h):
    lons = np.linspace(LON_MIN, LON_MAX, w, dtype=np.float64)
    lats = np.linspace(LAT_MAX, LAT_MIN, h, dtype=np.float64)  # row 0 = north, row h-1 = south
    elev = np.zeros((h, w), dtype=np.float32)

    tiles = {}
    for lat_s in (36, 37, 38):
        for lon_w in (147, 148, 149, 150):
            p = DEM_DIR / f"Copernicus_DSM_COG_10_S{lat_s}_00_E{lon_w}_00_DEM.tif"
            if p.exists():
                arr = tifffile.imread(str(p)).astype(np.float32)
                arr = np.nan_to_num(arr, nan=0.0)
                tiles[(lat_s, lon_w)] = arr

    for (lat_s, lon_w), arr in tiles.items():
        th, tw = arr.shape
        # Lat range of tile: [-lat_s, -lat_s + 1]
        # Lon range of tile: [lon_w, lon_w + 1]
        r_mask = (lats >= -lat_s) & (lats <= -lat_s + 1.0)
        c_mask = (lons >= lon_w) & (lons <= lon_w + 1.0)
        if not np.any(r_mask) or not np.any(c_mask):
            continue
        r_idx = np.where(r_mask)[0]
        c_idx = np.where(c_mask)[0]

        # Normalized coordinates inside tile
        ty = np.clip(((-lat_s + 1.0) - lats[r_idx]) * (th - 1), 0, th - 1).astype(np.int32)
        tx = np.clip((lons[c_idx] - lon_w) * (tw - 1), 0, tw - 1).astype(np.int32)
        elev[np.ix_(r_idx, c_idx)] = arr[np.ix_(ty, tx)]

    return elev, lons, lats

# Real geospatial rivers (WGS84 polylines traced along actual Copernicus DEM valleys)
RIVERS = [
    {
        "id": "snowy_river",
        "name": "Snowy River",
        "alluvial_gold": True,
        "width_px": 5,
        "coords": [
            [148.29, -36.46], [148.44, -36.44], [148.62, -36.42], [148.83, -36.50],
            [148.72, -36.66], [148.55, -36.73], [148.43, -36.78], [148.38, -36.96],
            [148.42, -37.18], [148.46, -37.45]
        ]
    },
    {
        "id": "murrumbidgee_river",
        "name": "Murrumbidgee River",
        "alluvial_gold": False,
        "width_px": 4,
        "coords": [
            [148.58, -35.92], [148.85, -36.10], [149.11, -36.22], [149.15, -35.98],
            [149.14, -35.72], [149.07, -35.51], [149.08, -35.30]
        ]
    },
    {
        "id": "delegate_river",
        "name": "Delegate River (Kariwon)",
        "alluvial_gold": True,
        "width_px": 3,
        "coords": [
            [149.06, -37.12], [148.95, -37.04], [148.86, -36.96], [148.74, -36.88], [148.55, -36.73]
        ]
    },
    {
        "id": "livingstone_creek_omeo",
        "name": "Livingstone Creek / Mitta Mitta (1851–1858 Omeo Goldfields)",
        "alluvial_gold": True,
        "width_px": 4,
        "coords": [
            [147.66, -37.24], [147.61, -37.15], [147.60, -37.10], [147.62, -36.98],
            [147.58, -36.82], [147.48, -36.65]
        ]
    },
    {
        "id": "towamba_river",
        "name": "Towamba / Kiah River (Twofold Bay)",
        "alluvial_gold": False,
        "width_px": 3,
        "coords": [
            [149.42, -37.08], [149.58, -37.09], [149.74, -37.11], [149.88, -37.10]
        ]
    }
]

def paint_river_pebble_beds(rgb, lons, lats, sea):
    """Paint dark wet river-pebble & slate cobble beds along all 5 real river corridors."""
    h, w, _ = rgb.shape
    for rv in RIVERS:
        pts = rv["coords"]
        rad = rv["width_px"]
        for i in range(len(pts) - 1):
            lo0, la0 = pts[i]
            lo1, la1 = pts[i + 1]
            steps = 90
            for s in range(steps + 1):
                t = s / steps
                lo = lo0 + (lo1 - lo0) * t
                la = la0 + (la1 - la0) * t
                c = int(np.clip(round((lo - LON_MIN) / (LON_MAX - LON_MIN) * (w - 1)), 0, w - 1))
                r = int(np.clip(round((LAT_MAX - la) / (LAT_MAX - LAT_MIN) * (h - 1)), 0, h - 1))
                r0, r1 = max(0, r - rad), min(h, r + rad + 1)
                c0, c1 = max(0, c - rad), min(w, c + rad + 1)
                for rr in range(r0, r1):
                    for cc in range(c0, c1):
                        if sea[rr, cc]:
                            continue
                        dist = math.hypot(rr - r, cc - c)
                        if dist <= rad * 0.55:
                            # Deep wet river channel + dark river pebbles
                            rgb[rr, cc] = rgb[rr, cc] * 0.25 + np.array([0.11, 0.16, 0.19]) * 0.75
                        elif dist <= rad:
                            # Dark slate/granite river pebble shingle bank
                            rgb[rr, cc] = rgb[rr, cc] * 0.40 + np.array([0.19, 0.18, 0.17]) * 0.60

def build_biome_albedo(elev, lons, lats):
    h, w = elev.shape
    # Compute slope & hillshade
    gy, gx = np.gradient(elev, 250.0, 250.0)
    slope = np.sqrt(gx * gx + gy * gy)
    lx, ly, lz = -0.55, -0.55, 0.63
    nx, ny, nz = -gx, -gy, np.ones_like(elev)
    nlen = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-6
    shade = np.clip((nx * lx + ny * ly + nz * lz) / nlen, 0.24, 1.15)

    lon_grid, lat_grid = np.meshgrid(lons, lats)
    rgb = np.zeros((h, w, 3), dtype=np.float32)

    # Real Tasman Sea / Twofold Bay ocean ONLY on the far eastern NSW coast (lon > 149.72 & elev <= 0.5 m)
    # Inland NSW / Victoria / Monaro / Kosciuszko / Omeo have ZERO ocean!
    sea = (elev <= 0.5) & (lon_grid > 149.72)
    rgb[sea] = [0.06, 0.21, 0.35]

    # Coastal lowlands (<= 350 m, non-sea): deep coastal eucalyptus forest
    m1 = (~sea) & (elev <= 350.0)
    t = np.clip((elev[m1] - 0.5) / 349.5, 0, 1)[:, None]
    rgb[m1] = (1 - t) * np.array([0.19, 0.33, 0.18]) + t * np.array([0.25, 0.37, 0.21])

    # Foothills & Bundian forest (350 - 780 m): olive-sage eucalypt bushland
    m2 = (elev > 350.0) & (elev <= 780.0)
    t = np.clip((elev[m2] - 350.0) / 430.0, 0, 1)[:, None]
    rgb[m2] = (1 - t) * np.array([0.25, 0.37, 0.21]) + t * np.array([0.46, 0.44, 0.28])

    # Monaro Volcanic Province basalt tableland (780 - 1150 m): golden tussock & ferrosol plains
    m3 = (elev > 780.0) & (elev <= 1150.0)
    t = np.clip((elev[m3] - 780.0) / 370.0, 0, 1)[:, None]
    rgb[m3] = (1 - t) * np.array([0.48, 0.45, 0.28]) + t * np.array([0.34, 0.39, 0.25])

    # Sub-alpine Kosciuszko Batholith Snow Gum belt (1150 - 1780 m)
    m4 = (elev > 1150.0) & (elev <= 1780.0)
    t = np.clip((elev[m4] - 1150.0) / 630.0, 0, 1)[:, None]
    rgb[m4] = (1 - t) * np.array([0.34, 0.39, 0.25]) + t * np.array([0.47, 0.48, 0.46])

    # Alpine granite ridges & snowfields (> 1780 m)
    m5 = elev > 1780.0
    t = np.clip((elev[m5] - 1780.0) / 360.0, 0, 1)[:, None]
    rgb[m5] = (1 - t) * np.array([0.56, 0.56, 0.54]) + t * np.array([0.88, 0.90, 0.92])

    # Geological cliff & rock exposures driven by real Lachlan Orogen provinces:
    # 1. Boyd Volcanic Complex & Merimbula Group red-sandstone/rhyolite sea cliffs (Twofold Bay / Eden coast)
    devonian_coast = (~sea) & (lon_grid > 149.68) & (elev < 260.0) & (slope > 0.14)
    rgb[devonian_coast] = rgb[devonian_coast] * 0.25 + np.array([0.58, 0.29, 0.21]) * 0.75

    # 2. Kosciuszko Batholith pale granite cliffs & tors (west of 148.75, high relief)
    granite_cliff = (~sea) & (lon_grid < 148.80) & (slope > 0.22)
    rgb[granite_cliff] = rgb[granite_cliff] * 0.30 + np.array([0.53, 0.53, 0.50]) * 0.70

    # 3. Monaro dark basalt escarpment rock faces
    basalt_cliff = (~sea) & (lon_grid >= 148.80) & (lon_grid <= 149.68) & (slope > 0.24)
    rgb[basalt_cliff] = rgb[basalt_cliff] * 0.35 + np.array([0.30, 0.28, 0.26]) * 0.65

    # Paint dark river-pebble & slate cobble beds along the 5 real river systems
    paint_river_pebble_beds(rgb, lons, lats, sea)

    rgb[~sea] *= shade[~sea, None]
    rgb = np.clip(rgb * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb)

def sample_elev(elev, lon, lat):
    u = (lon - LON_MIN) / (LON_MAX - LON_MIN)
    v = (LAT_MAX - lat) / (LAT_MAX - LAT_MIN)
    c = int(np.clip(round(u * (elev.shape[1] - 1)), 0, elev.shape[1] - 1))
    r = int(np.clip(round(v * (elev.shape[0] - 1)), 0, elev.shape[0] - 1))
    return float(elev[r, c])

def smooth_dem(elev, passes=2):
    """Slope-preserving binomial smoothing: keeps rounded Australian ridges smooth while preserving steep gorges & coastal cliffs."""
    out = elev.copy()
    sea = elev <= 0.5
    gy, gx = np.gradient(elev, 250.0, 250.0)
    steep_cliff = np.sqrt(gx * gx + gy * gy) > 0.30
    for _ in range(passes):
        p = np.pad(out, 1, mode="edge")
        sm = (
            p[1:-1, 1:-1] * 4.0
            + (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) * 2.0
            + (p[:-2, :-2] + p[:-2, 2:] + p[2:, :-2] + p[2:, 2:]) * 1.0
        ) / 16.0
        out = np.where(steep_cliff, out * 0.75 + sm * 0.25, sm)
        out[sea] = elev[sea]
    return out

def main():
    print("Stitching real Copernicus GLO-30 DEM (512x512 cliff-preserving smoothed heightmap + 1024x1024 geology albedo)...")
    elev_512, lons_512, lats_512 = load_dem_grid(GRID_W, GRID_H)
    elev_1024, lons_1024, lats_1024 = load_dem_grid(TEX_W, TEX_H)
    elev_512 = smooth_dem(elev_512, passes=2)
    elev_1024 = smooth_dem(elev_1024, passes=1)

    bin_path = TERRAIN_OUT / "copernicus_dem_512.bin"
    elev_512.astype(np.float32).tofile(str(bin_path))

    albedo_img = build_biome_albedo(elev_1024, lons_1024, lats_1024)
    albedo_path = TERRAIN_OUT / "copernicus_albedo_1024.png"
    albedo_img.save(str(albedo_path))

    sites = [
        ("limestone_plains", "Limestone Plains / Kembery (Canberra)", 149.130, -35.280),
        ("cooma", "Cooma / Monaro Tableland", 149.126, -36.235),
        ("chains_of_ponds", "Monaro Chains of Ponds (CSIRO TR 43/01)", 149.020, -36.420),
        ("kariwon", "Kariwon 1834 Expedition Camp (Delegate)", 148.945, -37.040),
        ("mutong", "Mutong (Lhotsky Dead-Reckoning Point)", 148.910, -36.850),
        ("kosciuszko", "Mt Kosciuszko / Snowy Alpine Ridge", 148.263, -36.456),
        ("pass_britannia", "Pass Britannia / Snowy Gorge", 148.430, -36.710),
        ("omeo", "Lake Omeo & 1858 Omeo Log Gaol", 147.600, -37.100),
        ("bilgalera", "Bilgalera / Twofold Bay (1834-1842)", 149.905, -37.080),
    ]
    site_elevs = {}
    for key, label, lon, lat in sites:
        z = sample_elev(elev_512, lon, lat)
        site_elevs[key] = {"label": label, "lon": lon, "lat": lat, "elev_m": round(z, 1)}
        print(f"  {key:18s}: ({lat:.3f}, {lon:.3f}) -> {z:6.1f} m")

    meta = {
        "source": "Copernicus GLO-30 Public Domain DEM (10 stitched GeoTIFF tiles S36E148..S38E150)",
        "lon_min": LON_MIN,
        "lon_max": LON_MAX,
        "lat_min": LAT_MIN,
        "lat_max": LAT_MAX,
        "grid_w": GRID_W,
        "grid_h": GRID_H,
        "min_elev_m": round(float(elev_512.min()), 2),
        "max_elev_m": round(float(elev_512.max()), 2),
        "sites": site_elevs,
        "rivers": RIVERS,
    }
    (TERRAIN_OUT / "terrain_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    # Stage all 7 delighted PBR GLB masters
    model_sources = [
        (r"C:\github\poiesis\lhotsky-1834-cart\colab_v1\lhotsky_1834_cart_pbr_v1.glb", "lhotsky_1834_cart_pbr_v1.glb"),
        (r"C:\github\poiesis\monaro-slab-hut-1834\colab_v1\monaro_slab_hut_pbr_v1.glb", "monaro_slab_hut_pbr_v1.glb"),
        (r"C:\github\poiesis\bilgalera-whaling-cottage-1842\colab_v1\bilgalera_whaling_cottage_1842_pbr_v1.glb", "bilgalera_whaling_cottage_1842_pbr_v1.glb"),
        (r"C:\github\poiesis\omeo-log-gaol-1858\colab_v1\omeo_log_gaol_1858_pbr_v1.glb", "omeo_log_gaol_1858_pbr_v1.glb"),
        (r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\colab_v1\lhotsky_brass_pocket_watch_1834_pbr_v1.glb", "lhotsky_brass_pocket_watch_1834_pbr_v1.glb"),
        (r"C:\github\eco-intent\eucalyptus-pulvigera\colab_v1\eucalyptus_pulvigera_pbr_v1.glb", "eucalyptus_pulvigera_pbr_v1.glb"),
        (r"C:\github\eco-intent\eucalyptus-pauciflora\colab_v1\eucalyptus_pauciflora_pbr_v1.glb", "eucalyptus_pauciflora_pbr_v1.glb"),
    ]
    for src, dst_name in model_sources:
        shutil.copy2(src, MODELS_OUT / dst_name)
        print(f"Staged model: {dst_name} ({(MODELS_OUT / dst_name).stat().st_size:,} bytes)")

    # Fix relative import in local GLTFLoader.js so BufferGeometryUtils resolves locally
    gltf_js = APP_DIR / "vendor" / "GLTFLoader.js"
    txt = gltf_js.read_text(encoding="utf-8")
    if "../utils/BufferGeometryUtils.js" in txt:
        gltf_js.write_text(txt.replace("../utils/BufferGeometryUtils.js", "./BufferGeometryUtils.js"), encoding="utf-8")
        print("Patched local GLTFLoader.js import path.")

    print(f"DONE! Terrain min={meta['min_elev_m']} m, max={meta['max_elev_m']} m")

if __name__ == "__main__":
    main()
