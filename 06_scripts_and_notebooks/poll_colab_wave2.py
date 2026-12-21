import os
import sys
import time
import requests
from pathlib import Path

TUNNEL = os.environ["COLAB_TUNNEL_URL"].rstrip("/")
TOKEN = os.environ["COLAB_TUNNEL_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

TARGETS = {
    "bilgalera_whaling_cottage_1842": (
        Path(r"C:\github\poiesis\bilgalera-whaling-cottage-1842\colab_v1\bilgalera_whaling_cottage_1842_pbr_v1.glb"),
        Path(r"C:\github\poiesis\bilgalera-whaling-cottage-1842\colab_v1\bilgalera_whaling_cottage_1842_pbr_v2_4view.png"),
    ),
    "omeo_log_gaol_1858": (
        Path(r"C:\github\poiesis\omeo-log-gaol-1858\colab_v1\omeo_log_gaol_1858_pbr_v1.glb"),
        Path(r"C:\github\poiesis\omeo-log-gaol-1858\colab_v1\omeo_log_gaol_1858_pbr_v2_4view.png"),
    ),
    "lhotsky_brass_pocket_watch_1834": (
        Path(r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\colab_v1\lhotsky_brass_pocket_watch_1834_pbr_v1.glb"),
        Path(r"C:\github\poiesis\lhotsky-brass-pocket-watch-1834\colab_v1\lhotsky_brass_pocket_watch_1834_pbr_v2_4view.png"),
    ),
    "eucalyptus_pauciflora": (
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\colab_v1\eucalyptus_pauciflora_pbr_v1.glb"),
        Path(r"C:\github\eco-intent\eucalyptus-pauciflora\colab_v1\eucalyptus_pauciflora_pbr_v2_4view.png"),
    ),
}

def main():
    downloaded = set()
    t0 = time.time()
    while len(downloaded) < len(TARGETS):
        try:
            r = requests.get(f"{TUNNEL}/wave2_poll", headers=HEADERS, timeout=25)
            r.raise_for_status()
            data = r.json()
        except Exception as e:
            print(f"[{time.time()-t0:5.0f}s] Poll retry: {e}", flush=True)
            time.sleep(15)
            continue

        statuses = {k: v.get("status") for k, v in data.get("assets", {}).items()}
        print(f"[{time.time()-t0:5.0f}s] Status: {statuses}", flush=True)

        for slug, info in data.get("assets", {}).items():
            st = info.get("status")
            if st == "error":
                print(f"[{slug}] ERROR on Colab: {info}", flush=True)
                sys.exit(1)
            if st == "done" and slug not in downloaded:
                out_glb, out_prev = TARGETS[slug]
                out_glb.parent.mkdir(parents=True, exist_ok=True)
                rg = requests.get(f"{TUNNEL}/download_glb/{slug}", headers=HEADERS, timeout=120)
                rg.raise_for_status()
                assert rg.content.startswith(b"glTF"), f"{slug} invalid glTF!"
                out_glb.write_bytes(rg.content)

                rp = requests.get(f"{TUNNEL}/preview/{slug}_pbr_v2_4view.png", headers=HEADERS, timeout=60)
                rp.raise_for_status()
                out_prev.write_bytes(rp.content)
                downloaded.add(slug)
                print(f"  -> Downloaded {slug}: GLB={len(rg.content):,} bytes, Preview={len(rp.content):,} bytes", flush=True)

        if len(downloaded) < len(TARGETS):
            time.sleep(20)

    print("\nALL 4 WAVE 2 PBR GLB MASTERS & 4-VIEW PREVIEWS DOWNLOADED CLEANLY!")

if __name__ == "__main__":
    main()
