# PS2 BIOS Hash Registry & Verification CLI

Machine-readable cryptographic checksum registry (`SHA-256`, `CRC32`, `MD5`) and zero-dependency Python CLI verifier for PlayStation 2 retail BIOS files (`SCPH-10000` through `SCPH-90004` across USA, Europe PAL, and Japan).

Maintained by **[P2BIOS](https://p2bios.com/)** — an independent PS2 BIOS download and setup platform (third-party, not affiliated with Sony Interactive Entertainment Inc. or the PCSX2 Team).

> **Repository Scope:** This GitHub repository contains **checksum metadata and local verification code only** — zero copyrighted `.bin` firmware binaries are hosted here.

---

## Free Browser Tools on P2BIOS

* **[Browser BIOS Hash Inspector](https://p2bios.com/tools/bios-inspector)** — Verify local PS2 BIOS file size (`4,194,304 bytes`) and matching `SHA-256`, `CRC32`, and `MD5` checksums directly in your browser.
* **[PCSX2 Log Debugger](https://p2bios.com/tools/log-debugger)** — Paste a PCSX2 emulator log in your browser to diagnose BIOS, boot, and configuration errors instantly.
* **[Master PS2 BIOS Checksum Table](https://p2bios.com/bios-hashes)** — Complete reference table for USA, Europe PAL, and Japan models.

---

## Quick CLI Usage (Python 3.10+, Zero Dependencies)

```bash
python verify_bios.py /path/to/your/scph39001.bin
```

JSON output for scripts or emulator frontends:
```bash
python verify_bios.py /path/to/your/scph39001.bin --json
```

---

## Reference Checksum Registry (`data/bios-hashes.json`)

Every standard PlayStation 2 retail BIOS image measures exactly **4,194,304 bytes (4.00 MiB)**.

| Model | Region | Chassis | Version | Date | Size (Bytes) | CRC32 | MD5 |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `SCPH-10000` | Japan (NTSC-J) | V0 (GH-001) | v01.00 | 2000-01-17 | 4,194,304 | `36DDE71E` | `acf4730ceb38ac9d8c7d8e21f2614600` |
| `SCPH-15000` | Japan (NTSC-J) | V1 (GH-003) | v01.01 | 2000-06-15 | 4,194,304 | `B9AEF432` | `b30a11e86095111b1574d75d50697ad3` |
| `SCPH-18000` | Japan (NTSC-J) | V3 (GH-008) | v01.20 | 2000-08-18 | 4,194,304 | `C36F76E2` | `d7b547c3d063a4d67794dfcefde4fd51` |
| `SCPH-30000` | Japan (NTSC-J) | V4 (GH-010) | v01.20 | 2000-11-20 | 4,194,304 | `F6B8F77E` | `685c2c43141f5be6ea064d1421c60be0` |
| `SCPH-30001` | USA (NTSC-U/C) | V4 (GH-012) | v01.20 | 2000-10-06 | 4,194,304 | `26578C1D` | `ed5efe40498b2c4e50e72c07d3e83c58` |
| `SCPH-30001R` | USA (NTSC-U/C) | V5 (GH-015) | v01.50 | 2001-04-12 | 4,194,304 | `9E15B468` | `762024e31de3bea224dce473b11d7b1c` |
| `SCPH-30004` | Europe (PAL) | V4 (GH-010) | v01.20 | 2000-11-24 | 4,194,304 | `A5DFF51E` | `241c09a8ebf8698caef7970dcaee2ce5` |
| `SCPH-30004R` | Europe (PAL) | V6 (GH-015) | v01.60 | 2001-10-04 | 4,194,304 | `9386A740` | `28922c703cc7d2cf856f177f2985b3a9` |
| `SCPH-39001` | USA (NTSC-U/C) | V9 (GH-022) | v01.60 | 2002-02-07 | 4,194,304 | `A19E0BF5` | `d5ce2c7d119f563ce04bc04dbc3a323e` |
| `SCPH-39004` | Europe (PAL) | V9 (GH-022) | v01.60 | 2002-02-07 | 4,194,304 | `68BB2475` | `8359638e857c8bc18c3c18ac17d9cc3c` |
| `SCPH-50001` | USA (NTSC-U/C) | V9/V10 (GH-026) | v01.70 | 2003-02-20 | 4,194,304 | `08569527` | `b9a8934b84df0df31dcfe6bd70a11f61` |
| `SCPH-50004` | Europe (PAL) | V9/V10 (GH-026) | v01.90 | 2003-06-23 | 4,194,304 | `799A5080` | `41ec63c5369a1c3c6f77b5763a72e4e1` |
| `SCPH-70000` | Japan (NTSC-J) | V12 (GH-035) | v02.00 | 2004-06-14 | 4,194,304 | `2837EFB1` | `0eee5d1c779aa50e94edd168b4ebf42e` |
| `SCPH-70004` | Europe (PAL) | V12 (GH-035) | v02.00 | 2004-06-14 | 4,194,304 | `2CEE2905` | `dc752f160044f2ed5fc1f4964db2a095` |
| `SCPH-70012` | USA (NTSC-U/C) | V12 (GH-035) | v02.00 | 2004-06-14 | 4,194,304 | `9BA0F595` | `d333558cc14561c1fdc334c75d5f37b7` |
| `SCPH-75001` | USA (NTSC-U/C) | V14 (GH-040) | v02.20 | 2005-09-02 | 4,194,304 | `89E23B18` | `33cae2358872b22ecdf5642ea407c1b5` |
| `SCPH-77001` | USA (NTSC-U/C) | V15 (GH-051) | v02.20 | 2006-02-10 | 4,194,304 | `9BE2D148` | `1b4b6c3f811de13d966b24e7989c94de` |
| `SCPH-90001` | USA (NTSC-U/C) | V18 (GH-070) | v02.30 | 2008-02-20 | 4,194,304 | `ACAE9A18` | `cff3480b2252a06e5d776c2915d39603` |
| `SCPH-90004` | Europe (PAL) | V18 (GH-072) | v02.30 | 2008-02-20 | 4,194,304 | `1C80E53B` | `cd557e28329b37a1f5999f8489823cc1` |

*(Full 64-character `SHA-256` hashes and hardware revision notes are included in [`data/bios-hashes.json`](data/bios-hashes.json).)*

---

## Standard Emulator BIOS Directory Paths

| Platform / Emulator | Default BIOS Folder | Setup Guide |
| :--- | :--- | :--- |
| **Windows 10/11 (PCSX2 2.0+)** | `%USERPROFILE%\Documents\PCSX2\bios\` | [Windows 11 Setup](https://p2bios.com/setup/pcsx2-windows-11) |
| **Steam Deck (EmuDeck)** | `~/Emulation/bios/` | [Steam Deck Setup](https://p2bios.com/setup/steam-deck-emudeck) |
| **Android (NetherSX2)** | `/storage/emulated/0/Emulation/PS2/bios/` | [Android Setup](https://p2bios.com/setup/android-nethersx2) |
| **macOS (Apple Silicon)** | `~/Library/Application Support/PCSX2/bios/` | [macOS Setup](https://p2bios.com/setup/macos-apple-silicon) |

---

## License

MIT License — see [`LICENSE`](LICENSE). PlayStation and PS2 are registered trademarks of Sony Interactive Entertainment Inc. P2BIOS is an independent third-party platform and is not affiliated with Sony Interactive Entertainment Inc. or PCSX2.
