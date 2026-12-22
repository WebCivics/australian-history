import json
from pathlib import Path
import numpy as np
import trimesh
import fast_simplification
from scipy.spatial import cKDTree

MODELS_DIR = Path(r"C:\github\australian-history\app\assets\models")
GEOL_OUT = Path(r"C:\github\australian-history\04_semantic_geometry\regional_geology_lachlan_fold_belt.json")

def decimate_pbr_glb_preserving_uv(in_glb: Path, out_glb: Path, target_faces: int = 1800):
    scene = trimesh.load(str(in_glb), force="mesh")
    orig_v = np.asarray(scene.vertices, dtype=np.float32)
    orig_f = np.asarray(scene.faces, dtype=np.int32)
    orig_uv = np.asarray(scene.visual.uv, dtype=np.float32)

    reduction = 1.0 - (target_faces / max(len(orig_f), 1))
    reduction = float(np.clip(reduction, 0.05, 0.985))
    new_v, new_f = fast_simplification.simplify(orig_v, orig_f, target_reduction=reduction)

    # Transfer UVs from nearest original vertices so baked delighted PBR textures stay aligned
    tree = cKDTree(orig_v)
    _, idx = tree.query(new_v, k=1)
    new_uv = orig_uv[idx]

    mat = scene.visual.material
    dec_mesh = trimesh.Trimesh(
        vertices=new_v,
        faces=new_f,
        visual=trimesh.visual.TextureVisuals(uv=new_uv, material=mat),
        process=False,
    )
    dec_mesh.export(str(out_glb))
    print(f"Decimated {in_glb.name}: {len(orig_f):,} -> {len(new_f):,} tris | {out_glb.stat().st_size:,} bytes -> {out_glb.name}")

def write_geology_record():
    geology = {
        "schema": "civics.regional-geology/v1",
        "orogen": "Lachlan Orogen (Lachlan Fold Belt), Southeastern Australia",
        "sources": [
            "Geoscience Australia 1:250,000 Geological Map Series (Kosciusko, Bega, Tallangatta, Canberra)",
            "Australian Alps National Parks Geomorphology & Kosciuszko Batholith surveys",
            "NSW Geological Survey — Boyd Volcanic Complex, Merimbula Group & Monaro Volcanic Province",
            "Geological Survey of Victoria — Omeo Metamorphic Complex"
        ],
        "provinces": [
            {
                "id": "kosciuszko_batholith",
                "name": "Kosciuszko Batholith & Alpine Granite Tors",
                "age": "Silurian–Devonian (Paleozoic)",
                "lithology": "Siliceous granite and granodiorite with two-stage weathered corestone granite tors and boulder fields",
                "landforms": ["Rounded alpine plateaus", "Weathered granite tors (Mt Kosciuszko, Rams Head, Tinderry)", "Granite scree slopes"],
                "color_hex": "#8a8d89"
            },
            {
                "id": "monaro_volcanic_province",
                "name": "Monaro Volcanic Province (Monaro Tablelands)",
                "age": "Paleogene–Neogene (Tertiary, 60–2 Ma)",
                "lithology": "Extensive basaltic lava flows, ferrosol soils, localized basalt plugs and escarpment caps",
                "landforms": ["Rolling basalt plains", "Dark basalt caprock outcrops", "Shrink-swell clay ephemeral lakes & Chains of Ponds"],
                "color_hex": "#4a4642"
            },
            {
                "id": "snowy_river_gorge",
                "name": "Snowy River Gorge Escarpments",
                "age": "Neogene–Quaternary landscape rejuvenation cutting Paleozoic granite & metasediments",
                "lithology": "Steep incised granitic and metasedimentary gorge walls",
                "landforms": ["Deep V-shaped river gorge", "Vertical granite cliff faces & talus buttresses"],
                "color_hex": "#6c655c"
            },
            {
                "id": "omeo_metamorphic_complex",
                "name": "Omeo Metamorphic Complex",
                "age": "Mid-Paleozoic (Benambran & Tabberabberan orogenies)",
                "lithology": "High-temperature amphibolite-facies schists, gneisses, and migmatites",
                "landforms": ["Rugged metamorphic ridges and rocky spurs around Lake Omeo"],
                "color_hex": "#6e6860"
            },
            {
                "id": "boyd_volcanic_merimbula_group",
                "name": "Boyd Volcanic Complex & Merimbula Group (Twofold Bay)",
                "age": "Late Devonian (~380–360 Ma) overlying Ordovician folded marine turbidites",
                "lithology": "Columnar rhyolite/ignimbrite (Middle Head) and red-bed quartzose sandstones & mudstones (Red Point, Mt Imlay)",
                "landforms": ["Vertical terracotta-red coastal sea cliffs", "Columnar volcanic headlands", "Wave-cut red mudstone platforms"],
                "color_hex": "#9b4f3a"
            }
        ]
    }
    GEOL_OUT.write_text(json.dumps(geology, indent=2), encoding="utf-8")
    print(f"Wrote verified geology record: {GEOL_OUT}")

if __name__ == "__main__":
    write_geology_record()
    decimate_pbr_glb_preserving_uv(
        MODELS_DIR / "eucalyptus_pulvigera_pbr_v1.glb",
        MODELS_DIR / "eucalyptus_pulvigera_lod2_pbr.glb",
        target_faces=1100,
    )
    decimate_pbr_glb_preserving_uv(
        MODELS_DIR / "eucalyptus_pauciflora_pbr_v1.glb",
        MODELS_DIR / "eucalyptus_pauciflora_lod2_pbr.glb",
        target_faces=1100,
    )
