import os
import sys
import time
import requests
from pathlib import Path

TUNNEL = os.environ["COLAB_TUNNEL_URL"].rstrip("/")
TOKEN = os.environ["COLAB_TUNNEL_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

WAVE2 = [
    (
        "bilgalera_whaling_cottage_1842",
        Path(r"C:\github\poiesis\bilgalera-whaling-cottage-1842\reference_3q.jpg"),
        Path(r"C:\github\poiesis\bilgalera-whaling-cottage-1842\colab_v1\bilgalera_whaling_cottage_1842_pbr_v1.glb"),
        Path(r"C:\github\poiesis\bilgalera-whaling-cottage-1842\colab_v1\bilgalera_whaling_cottage_1842_pbr_v2_4view.png"),
    ),
    (
        "omeo_log_gaol_1858",
        Path(r"C:\github\poiesis\omeo-log-gaol-1858\reference_3q.jpg"),
        Path(r"C:\github\poiesis\omeo-log-gaol-1858\colab_v1\omeo_log_gaol_1858_pbr_v1.glb"),
        Path(r"C:\github\poiesis\omeo-log-gaol-1858\colab_v1\omeo_log_gaol_1858_pbr_v2_4view.png"),
    ),
    (
        "lhotsky_brass_pocket_watch_1834",
        Path(r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\reference_3q.jpg"),
        Path(r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\colab_v1\lhotsky_brass_pocket_watch_1834_pbr_v1.glb"),
        Path(r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\colab_v1\lhotsky_brass_pocket_watch_1834_pbr_v2_4view.png"),
    ),
    (
        "eucalyptus_pauciflora",
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\reference_3q.jpg"),
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\colab_v1\eucalyptus_pauciflora_pbr_v1.glb"),
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\colab_v1\eucalyptus_pauciflora_pbr_v2_4view.png"),
    ),
]

def main():
    r = requests.get(f"{TUNNEL}/health", headers=HEADERS, timeout=20)
    print("Health:", r.status_code, r.text, flush=True)
    r.raise_for_status()

    # 1. Upload all 4 studio reference images
    for slug, ref_img, _, _ in WAVE2:
        resp = requests.post(
            f"{TUNNEL}/upload_ref/{slug}",
            headers={**HEADERS, "Content-Type": "image/jpeg"},
            data=ref_img.read_bytes(),
            timeout=60,
        )
        resp.raise_for_status()
        print(f"[Upload] {slug}: {resp.text}", flush=True)

    # 2. Build all 4 clean background-removed shapes + reload pipe_paint
    print("\n[Shapes] Running BackgroundRemover + Hunyuan3D-2.1 shape gen on all 4 assets...", flush=True)
    t0 = time.time()
    resp = requests.post(
        f"{TUNNEL}/wave2_build_shapes",
        headers={**HEADERS, "Content-Type": "application/json"},
        json={"slugs": [x[0] for x in WAVE2]},
        timeout=900,
    )
    resp.raise_for_status()
    print(f"[Shapes] DONE in {time.time()-t0:.1f}s: {resp.text}", flush=True)

    # 3. Delighted PBR paint + download GLB + download 4-view preview for all 4
    for slug, ref_img, out_glb, out_prev in WAVE2:
        out_glb.parent.mkdir(parents=True, exist_ok=True)
        print(f"\n[PBR Paint] Painting {slug} ...", flush=True)
        t1 = time.time()
        resp = requests.post(
            f"{TUNNEL}/paint/{slug}",
            headers={**HEADERS, "Content-Type": "application/octet-stream"},
            data=b"",
            timeout=600,
        )
        resp.raise_for_status()
        if not resp.content.startswith(b"glTF"):
            print(f"[PBR Paint] {slug} invalid GLB!")
            sys.exit(1)
        out_glb.write_bytes(resp.content)
        print(f"[PBR Paint] {slug} OK in {time.time()-t1:.1f}s -> {out_glb} ({len(resp.content):,} bytes)", flush=True)

        p_resp = requests.get(f"{TUNNEL}/preview/{slug}_pbr_v2_4view.png", headers=HEADERS, timeout=60)
        p_resp.raise_for_status()
        out_prev.write_bytes(p_resp.content)
        print(f"[Preview] {slug} -> {out_prev} ({len(p_resp.content):,} bytes)", flush=True)

    print("\nALL 4 WAVE 2 PBR GLB MASTERS & 4-VIEW PREVIEWS COMPLETE!")

if __name__ == "__main__":
    main()
