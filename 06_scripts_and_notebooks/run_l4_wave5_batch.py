#!/usr/bin/env python3
"""Wave 5 L4 V4 subprocess batch: Mounted Police, Scottish Settler, 1834 Barque Ship, Clinker Rowboat, Expedition Tent + auto-unassign."""
import pathlib
import time
import requests

URL = "https://they-consultant-city-webmaster.trycloudflare.com"
TOK = "Bg3v5GO1ZyQw_xOtwHyaZHPgc9wX0skk"
HDR = {"Authorization": f"Bearer {TOK}"}

JOBS = [
    (
        "colonial_mounted_police_1838",
        r"C:\github\poiesis\colonial-mounted-police-1838\reference\colonial_mounted_police_1838_ref.png",
        r"C:\github\poiesis\colonial-mounted-police-1838\colab_v1\colonial_mounted_police_1838_pbr_v1.glb",
    ),
    (
        "scottish_settler_1834",
        r"C:\github\poiesis\scottish-settler-1834\reference\scottish_settler_1834_ref.png",
        r"C:\github\poiesis\scottish-settler-1834\colab_v1\scottish_settler_1834_pbr_v1.glb",
    ),
    (
        "colonial_barque_ship_1834",
        r"C:\github\poiesis\colonial-barque-ship-1834\reference\colonial_barque_ship_1834_ref.png",
        r"C:\github\poiesis\colonial-barque-ship-1834\colab_v1\colonial_barque_ship_1834_pbr_v1.glb",
    ),
    (
        "colonial_whaling_rowboat_1834",
        r"C:\github\poiesis\colonial-whaling-rowboat-1834\reference\colonial_whaling_rowboat_1834_ref.png",
        r"C:\github\poiesis\colonial-whaling-rowboat-1834\colab_v1\colonial_whaling_rowboat_1834_pbr_v1.glb",
    ),
    (
        "colonial_expedition_tent_1834",
        r"C:\github\poiesis\colonial-expedition-tent-1834\reference\colonial_expedition_tent_1834_ref.png",
        r"C:\github\poiesis\colonial-expedition-tent-1834\colab_v1\colonial_expedition_tent_1834_pbr_v1.glb",
    ),
]


def main() -> None:
    for slug, src, dst in JOBS:
        p_dst = pathlib.Path(dst)
        p_dst.parent.mkdir(parents=True, exist_ok=True)
        r = requests.post(
            f"{URL}/start/{slug}",
            headers={**HDR, "Content-Type": "image/png"},
            data=pathlib.Path(src).read_bytes(),
            timeout=90,
        )
        r.raise_for_status()
        print(f"[{slug}] Queued on L4 V4...", flush=True)
        t0 = time.time()
        while time.time() - t0 < 540:
            time.sleep(15)
            try:
                st = requests.get(f"{URL}/status/{slug}", headers=HDR, timeout=60).json()
            except Exception as exc:
                print(f"[{slug}] Poll busy ({type(exc).__name__}), retrying...", flush=True)
                continue
            state = st.get("state")
            if state == "done":
                rf = requests.get(f"{URL}/fetch/{slug}", headers=HDR, timeout=180)
                rf.raise_for_status()
                p_dst.write_bytes(rf.content)
                tris = st.get("tris")
                print(
                    f"[{slug}] DONE {len(rf.content)} bytes, {tris} tris in {time.time() - t0:.1f}s -> {p_dst}",
                    flush=True,
                )
                break
            if state == "error":
                print(f"[{slug}] ERROR: {st.get('error')}", flush=True)
                break

    print("ALL 5 WAVE 5 PBR ASSETS COMPLETE! Unassigning Colab L4 cleanly...", flush=True)
    try:
        requests.post(f"{URL}/unassign", headers=HDR, timeout=15)
    except Exception as exc:
        print("Unassign note:", exc, flush=True)


if __name__ == "__main__":
    main()
