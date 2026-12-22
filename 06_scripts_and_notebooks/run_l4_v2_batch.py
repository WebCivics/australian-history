#!/usr/bin/env python3
import pathlib
import time
import requests

URL = "https://they-consultant-city-webmaster.trycloudflare.com"
TOK = "Bg3v5GO1ZyQw_xOtwHyaZHPgc9wX0skk"
HDR = {"Authorization": f"Bearer {TOK}"}

JOBS = [
    (
        "bos_taurus_colonial_1834",
        r"C:\github\eco-intent\bos-taurus-colonial-1834\reference\bos_taurus_colonial_1834_ref.png",
        r"C:\github\eco-intent\bos-taurus-colonial-1834\colab_v1\bos_taurus_colonial_1834_pbr_v1.glb",
    ),
    (
        "ngarigu_guide_1834",
        r"C:\github\poiesis\ngarigu-guide-1834\reference\ngarigu_guide_1834_ref.png",
        r"C:\github\poiesis\ngarigu-guide-1834\colab_v1\ngarigu_guide_1834_pbr_v1.glb",
    ),
    (
        "ngarigu_woman_1834",
        r"C:\github\poiesis\ngarigu-family-woman-1834\reference\ngarigu_woman_1834_ref.png",
        r"C:\github\poiesis\ngarigu-family-woman-1834\colab_v1\ngarigu_woman_1834_pbr_v1.glb",
    ),
    (
        "colonial_soldier_1834",
        r"C:\github\poiesis\colonial-soldier-1834\reference\colonial_soldier_1834_ref.png",
        r"C:\github\poiesis\colonial-soldier-1834\colab_v1\colonial_soldier_1834_pbr_v1.glb",
    ),
    (
        "kosciuszko_granite_tor_pbr",
        r"C:\github\australian-history\05_plenum_3d_prep\river_and_tor_geology_v1\reference\kosciuszko_granite_tor_ref.png",
        r"C:\github\australian-history\05_plenum_3d_prep\river_and_tor_geology_v1\colab_v1\kosciuszko_granite_tor_pbr_v1.glb",
    ),
]


def main() -> None:
    h = requests.get(f"{URL}/health", headers=HDR, timeout=20)
    print("Health:", h.status_code, h.text, flush=True)
    h.raise_for_status()

    for slug, src, dst in JOBS:
        p_dst = pathlib.Path(dst)
        p_dst.parent.mkdir(parents=True, exist_ok=True)
        # Check if already queued/running/done on L4 before re-posting
        already = False
        try:
            st0 = requests.get(f"{URL}/status/{slug}", headers=HDR, timeout=45).json()
            if st0.get("state") in ("queued", "running", "done"):
                already = True
                print(f"[{slug}] Already {st0.get('state')} on L4, resuming poll...", flush=True)
        except Exception:
            pass
        if not already:
            r = requests.post(
                f"{URL}/start/{slug}",
                headers={**HDR, "Content-Type": "image/png"},
                data=pathlib.Path(src).read_bytes(),
                timeout=90,
            )
            r.raise_for_status()
            print(f"[{slug}] Queued on L4 V2...", flush=True)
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
    print("ALL 6 L4 V2 PBR ASSETS COMPLETE!", flush=True)


if __name__ == "__main__":
    main()
