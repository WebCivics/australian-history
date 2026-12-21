import os
import sys
import time
import requests
from pathlib import Path

TUNNEL = os.environ["COLAB_TUNNEL_URL"].rstrip("/")
TOKEN = os.environ["COLAB_TUNNEL_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

ASSETS = [
    (
        "lhotsky_1834_cart",
        Path(r"C:\github\poiesis\lhotsky-1834-cart\reference_3q.jpg"),
        Path(r"C:\github\poiesis\lhotsky-1834-cart\colab_v1\lhotsky_1834_cart_pbr_v1.glb"),
    ),
    (
        "monaro_slab_hut",
        Path(r"C:\github\poiesis\monaro-slab-hut-1834\reference_3q.jpg"),
        Path(r"C:\github\poiesis\monaro-slab-hut-1834\colab_v1\monaro_slab_hut_pbr_v1.glb"),
    ),
    (
        "eucalyptus_pulvigera",
        Path(r"C:\github\eco-intent\eucalyptus-pulvigera\reference_3q.jpg"),
        Path(r"C:\github\eco-intent\eucalyptus-pulvigera\colab_v1\eucalyptus_pulvigera_pbr_v1.glb"),
    ),
]

def main():
    r = requests.get(f"{TUNNEL}/health", headers=HEADERS, timeout=20)
    print("Health check:", r.status_code, r.text)
    r.raise_for_status()

    for slug, ref_img, out_glb in ASSETS:
        if not ref_img.exists():
            print(f"MISSING reference image: {ref_img}")
            sys.exit(1)
        out_glb.parent.mkdir(parents=True, exist_ok=True)
        print(f"\n[{slug}] Sending {ref_img.name} ({ref_img.stat().st_size} bytes) to Colab L4 /paint/{slug} ...", flush=True)
        t0 = time.time()
        resp = requests.post(
            f"{TUNNEL}/paint/{slug}",
            headers={**HEADERS, "Content-Type": "image/jpeg"},
            data=ref_img.read_bytes(),
            timeout=600,
        )
        dt = time.time() - t0
        if resp.status_code != 200:
            print(f"[{slug}] FAILED HTTP {resp.status_code} in {dt:.1f}s: {resp.text[:500]}")
            sys.exit(1)
        if not resp.content.startswith(b"glTF"):
            print(f"[{slug}] Unexpected payload (not glTF): {resp.content[:200]}")
            sys.exit(1)
        out_glb.write_bytes(resp.content)
        print(f"[{slug}] OK in {dt:.1f}s -> {out_glb} ({len(resp.content):,} bytes)", flush=True)

    print("\nALL 3 DELIGHTED PBR GLB MASTERS DOWNLOADED!")

if __name__ == "__main__":
    main()
