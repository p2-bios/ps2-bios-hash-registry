#!/usr/bin/env python3
"""
P2BIOS — PlayStation 2 BIOS Checksum Verifier
Verifies local PS2 BIOS ROM images (4,194,304 bytes) against the
P2BIOS 19-model checksum registry (SHA-256, CRC32, MD5).

Notice: This tool performs local read-only cryptographic hashing only.
It does not contain, download, or distribute copyrighted firmware binaries.
Browser Inspector: https://p2bios.com/tools/bios-inspector
PCSX2 Log Debugger: https://p2bios.com/tools/log-debugger
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zlib
from pathlib import Path

EXPECTED_BYTES = 4_194_304
TRUNCATED_BOOT_ROM_BYTES = 524_288


def load_registry(registry_path: Path) -> list[dict]:
    with registry_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def compute_hashes(file_path: Path) -> dict[str, str | int]:
    md5 = hashlib.md5()
    sha1 = hashlib.sha1()
    sha256 = hashlib.sha256()
    crc = 0
    total_size = 0

    with file_path.open("rb") as fh:
        while chunk := fh.read(65536):
            total_size += len(chunk)
            crc = zlib.crc32(chunk, crc)
            md5.update(chunk)
            sha1.update(chunk)
            sha256.update(chunk)

    return {
        "size_bytes": total_size,
        "crc32": f"{crc & 0xFFFFFFFF:08X}",
        "md5": md5.hexdigest().lower(),
        "sha1": sha1.hexdigest().lower(),
        "sha256": sha256.hexdigest().lower(),
    }


def match_entry(hashes: dict[str, str | int], registry: list[dict]) -> dict | None:
    for entry in registry:
        if (
            entry["sha256"].lower() == hashes["sha256"]
            or entry["md5"].lower() == hashes["md5"]
            or entry["crc32"].upper() == hashes["crc32"]
        ):
            return entry
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify a locally dumped PlayStation 2 BIOS image against the P2BIOS hash registry."
    )
    parser.add_argument("bios_file", type=Path, help="Path to local .bin BIOS dump")
    parser.add_argument(
        "--registry",
        type=Path,
        default=Path(__file__).resolve().parent / "data" / "bios-hashes.json",
        help="Path to bios-hashes.json registry",
    )
    parser.add_argument("--json", action="store_true", help="Output verification result as JSON")
    args = parser.parse_args()

    if not args.bios_file.is_file():
        print(f"Error: File not found: {args.bios_file}", file=sys.stderr)
        return 2

    if not args.registry.is_file():
        print(f"Error: Registry not found: {args.registry}", file=sys.stderr)
        return 2

    registry = load_registry(args.registry)
    hashes = compute_hashes(args.bios_file)
    matched = match_entry(hashes, registry)

    if matched:
        status = "VERIFIED_RETAIL_MATCH"
    elif hashes["size_bytes"] == EXPECTED_BYTES:
        status = "UNRECOGNIZED_4MB_BINARY"
    elif hashes["size_bytes"] == TRUNCATED_BOOT_ROM_BYTES:
        status = "TRUNCATED_BOOT_ROM_512KB"
    else:
        status = "SIZE_MISMATCH"

    result = {
        "file": str(args.bios_file),
        "status": status,
        "hashes": hashes,
        "match": matched,
        "reference": "https://p2bios.com/bios-hashes",
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"File:    {args.bios_file.name}")
        print(f"Size:    {hashes['size_bytes']:,} bytes (expected {EXPECTED_BYTES:,} bytes)")
        print(f"CRC32:   {hashes['crc32']}")
        print(f"MD5:     {hashes['md5']}")
        print(f"SHA-1:   {hashes['sha1']}")
        print(f"SHA-256: {hashes['sha256']}")
        print(f"Status:  {status}")
        if matched:
            print(
                f"Match:   {matched['model']} ({matched['region']}) | "
                f"Chassis {matched['chassis']} | {matched['version']} ({matched['date']})"
            )
            print(f"Notes:   {matched['notes']}")
        else:
            print("Match:   None — verify dump integrity or inspect at https://p2bios.com/tools/bios-inspector")

    return 0 if matched else 1


if __name__ == "__main__":
    raise SystemExit(main())
