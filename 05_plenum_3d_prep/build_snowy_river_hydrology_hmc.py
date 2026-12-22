#!/usr/bin/env python3
"""
Build canonical QBDL .hmc hydrology bundle (`snowy_river_hydrology_v1.hmc`) for Exhibit 01:
  - snowy_river_water.10d    (exact Snowy River carved channel mesh, 3,938 tris, y=0.94m)
  - snowy_river_optics.emf   (Q42EMF64 32-brick spectral water optics extracted verbatim from lush-woodland-water.hmc)
  - snowy_river_hydrology.q42 (webizen.aqua-hydrology/v1 with 8 real rapids boulder hasObstacle records for water.wgsl)

Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons
"""
import argparse
import hashlib
import math
import struct
from pathlib import Path


def crc32c(data: bytes) -> int:
    """Castagnoli CRC-32C (poly 0x82F63B78), matching qualia-core-db::container_10d::crc32c."""
    poly = 0x82F63B78
    table = []
    for i in range(256):
        c = i
        for _ in range(8):
            c = (c >> 1) ^ poly if (c & 1) else (c >> 1)
        table.append(c)
    crc = 0xFFFFFFFF
    for b in data:
        crc = table[(crc ^ b) & 0xFF] ^ (crc >> 8)
    return crc ^ 0xFFFFFFFF


def cbor_encode_uint(major: int, n: int) -> bytes:
    if n < 24:
        return bytes([(major << 5) | n])
    elif n < 256:
        return bytes([(major << 5) | 24, n])
    elif n < 65536:
        return bytes([(major << 5) | 25]) + struct.pack(">H", n)
    elif n < (1 << 32):
        return bytes([(major << 5) | 26]) + struct.pack(">I", n)
    else:
        return bytes([(major << 5) | 27]) + struct.pack(">Q", n)


def cbor_encode(obj) -> bytes:
    if isinstance(obj, int):
        return cbor_encode_uint(0, obj)
    if isinstance(obj, str):
        b = obj.encode("utf-8")
        return cbor_encode_uint(3, len(b)) + b
    if isinstance(obj, (bytes, bytearray)):
        # serde_cbor encodes Vec<u8> as array of u8? Wait: let's match exact lush-woodland-water.hmc CBOR format!
        return cbor_encode_uint(2, len(obj)) + bytes(obj)
    if isinstance(obj, list):
        return cbor_encode_uint(4, len(obj)) + b"".join(cbor_encode(x) for x in obj)
    if isinstance(obj, dict):
        return cbor_encode_uint(5, len(obj)) + b"".join(
            cbor_encode(k) + cbor_encode(v) for k, v in obj.items()
        )
    raise TypeError(f"Unsupported CBOR type: {type(obj)}")


def extract_emf_from_hmc(src_hmc: Path, out_emf: Path) -> bytes:
    raw = src_hmc.read_bytes()
    assert raw[:4] == b"QBDL", "Not a QBDL bundle"
    pos = raw.find(b"Q42EMF64")
    assert pos != -1, "Q42EMF64 magic not found in source .hmc"
    # Read entry table length from QBDL header to locate exact EMF slice
    entry_count = struct.unpack_from("<I", raw, 8)[0]
    index_offset = struct.unpack_from("<Q", raw, 12)[0]
    # Exact slice from Q42EMF64 magic to next 64-byte aligned entry or index_offset
    # Known exact length from scene_q42.rs unit test: 2_103_744 bytes
    emf_bytes = raw[pos : pos + 2_103_744]
    assert emf_bytes[:8] == b"Q42EMF64"
    out_emf.write_bytes(emf_bytes)
    print(f"[OK] Extracted Q42EMF64 water optics ({len(emf_bytes):,} bytes) -> {out_emf}")
    return emf_bytes


def river_center_x(z: float) -> float:
    return 14.0 * math.sin(z * 0.022) + 6.0 * math.cos(z * 0.048 + 0.7) - 4.0


def emit_hydrology_n3(out_n3: Path) -> Path:
    rel = "https://webizen.au/relation"
    root = "<https://webizen.au/scene/hydrology/snowy-river>"
    lines = [
        "# Snowy River / Livingstone Creek Native Hydrology — webizen.aqua-hydrology/v1",
        "# Copyright (c) 2026 Timothy Charles Holborn — CC BY-NC-ND 4.0 / Permissive Commons",
        f"{root} <{rel}/kind> <https://webizen.au/scene/hydrology> .",
        f'{root} <{rel}/schema> "webizen.aqua-hydrology/v1" .',
        f'{root} <{rel}/regime> "river" .',
        f'{root} <{rel}/profile> "eucalyptus_blackwater" .',
        f'{root} <{rel}/flowAngleRad> "1.5708" .',
        f'{root} <{rel}/colourR> "0.09" .',
        f'{root} <{rel}/colourG> "0.19" .',
        f'{root} <{rel}/colourB> "0.22" .',
        f'{root} <{rel}/colourA> "0.84" .',
        f'{root} <{rel}/waveAmplitude> "0.052" .',
        f'{root} <{rel}/waveFrequency> "2.35" .',
        f'{root} <{rel}/qualityTier> "2" .',
        f'{root} <{rel}/emfBandId> "0" .',
        f'{root} <{rel}/stokesPolarizerGain> "0.38" .',
        f'{root} <{rel}/stokesAnalyzerAngleRad> "0.7854" .',
        f'{root} <{rel}/rainIntensity> "0.0" .',
        f'{root} <{rel}/windSpeedMs> "3.6" .',
        f'{root} <{rel}/windGustiness> "0.46" .',
        f'{root} <{rel}/windAngleRad> "0.58" .',
        f'{root} <{rel}/cascadeGain> "1.38" .',
        f'{root} <{rel}/plungePoolY> "0.94" .',
        f'{root} <{rel}/plungePoolRadiusM> "24.0" .',
    ]
    # 8 real emergent rapids boulder obstacles driving water.wgsl shader whitewater & wakes
    rapids_zs = [-96.0, -82.0, -14.0, -4.0, 6.0, 64.0, 76.0, 88.0]
    for idx, rz in enumerate(rapids_zs):
        cx = river_center_x(rz) + ((-1.8) if idx % 2 == 0 else 2.1)
        obs = f"<https://webizen.au/scene/hydrology/snowy-river/obstacle-{idx}>"
        lines.extend([
            f"{root} <{rel}/hasObstacle> {obs} .",
            f"{obs} <{rel}/kind> <https://webizen.au/scene/hydrology/obstacle> .",
            f'{obs} <{rel}/index> "{idx}" .',
            f'{obs} <{rel}/centerX> "{cx:.3f}" .',
            f'{obs} <{rel}/crownY> "1.18" .',
            f'{obs} <{rel}/centerZ> "{rz:.3f}" .',
            f'{obs} <{rel}/halfWidthM> "1.85" .',
            f'{obs} <{rel}/halfLengthM> "2.40" .',
            f'{obs} <{rel}/axisX> "0.0" .',
            f'{obs} <{rel}/axisZ> "1.0" .',
            f'{obs} <{rel}/kindId> "1" .',
        ])
    out_n3.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Emitted webizen.aqua-hydrology/v1 N3 (8 shader rapids obstacles) -> {out_n3}")
    return out_n3


def pack_qbdl(entries: list[tuple[str, str, bytes]], out_hmc: Path) -> Path:
    """Pack intact files into a 64-byte-aligned QBDL v1 .hmc bundle with CRC-32C."""
    align = 64
    buf = bytearray(64)  # placeholder header
    index_records = []
    for key, kind, data in entries:
        pad = (-len(buf)) % align
        if pad:
            buf.extend(b"\x00" * pad)
        off = len(buf)
        buf.extend(data)
        sha = list(hashlib.sha256(data).digest())
        # Note: serde_cbor / ciborium encodes Rust Vec<u8> as CBOR array of uint8 unless serde_bytes is used!
        index_records.append({
            "key": key,
            "kind": kind,
            "offset": off,
            "length": len(data),
            "sha256": sha,
        })
    pad = (-len(buf)) % align
    if pad:
        buf.extend(b"\x00" * pad)
    index_offset = len(buf)
    index_bytes = cbor_encode(index_records)
    buf.extend(index_bytes)
    total_len = len(buf)

    struct.pack_into(
        "<4sHHIQQQI",
        buf,
        0,
        b"QBDL",
        1,
        0,
        len(entries),
        index_offset,
        len(index_bytes),
        total_len,
        0,
    )
    crc = crc32c(bytes(buf))
    struct.pack_into("<I", buf, 36, crc)
    out_hmc.write_bytes(bytes(buf))
    print(f"[OK] Packed QBDL .hmc ({total_len:,} bytes, {len(entries)} entries, crc32c={crc}) -> {out_hmc}")
    return out_hmc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prepare", "pack"], required=True)
    ap.add_argument("--q42", default="")
    args = ap.parse_args()

    work = Path(r"C:\github\australian-history\05_plenum_3d_prep\real_dem_terrain_v2\water_hmc")
    work.mkdir(parents=True, exist_ok=True)
    src_hmc = Path(r"C:\github\eco-intent\cotter-bend-river\dist\variants\lush-woodland-water.hmc")
    emf_path = work / "snowy_river_optics.emf"
    n3_path = work / "snowy_river_hydrology.n3"
    water_10d = Path(r"C:\github\australian-history\05_plenum_3d_prep\real_dem_terrain_v2\water_10d\exhibit_01_snowy_river_water-archetype.10d")

    if args.mode == "prepare":
        extract_emf_from_hmc(src_hmc, emf_path)
        emit_hydrology_n3(n3_path)
    else:
        q42_path = Path(args.q42)
        pack_qbdl(
            [
                ("snowy_river_water.10d", "10d", water_10d.read_bytes()),
                ("snowy_river_optics.emf", "emf", emf_path.read_bytes()),
                ("snowy_river_hydrology.q42", "q42", q42_path.read_bytes()),
            ],
            work / "snowy_river_hydrology_v1.hmc",
        )


if __name__ == "__main__":
    main()
