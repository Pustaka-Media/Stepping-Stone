#!/usr/bin/env python3
"""
validasi_panduan.py — Penjaga bentuk PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md
===========================================================================
Panduan ini adalah hukum pembangunan Blueprint, jadi bentuknya ikut dijaga:

  1. Ekstensi .md, tetapi ISI wajib markup HTML (tidak boleh sintaks Markdown).
  2. Tepat satu <h1> berjudul "Panduan Pembangunan Blueprint".
  3. Tepat tiga <h2>, berurutan: Tujuan, Aturan, Larangan.
  4. Tidak ada jenjang judul lain (H3/H4/H5/H6) di luar blok contoh.
  5. Semua tag berpasangan.
  6. Bagian Aturan dan Larangan tidak boleh kosong.

Pemakaian:
    python3 .github/workflows/validasi_panduan.py [path]

Kode keluar: 0 = sah, 1 = ada pelanggaran, 2 = berkas tidak ditemukan.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PANDUAN_DEFAULT = "PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md"
JUDUL_WAJIB = "Panduan Pembangunan Blueprint"
H2_WAJIB = ["Tujuan", "Aturan", "Larangan"]
TAG_DIPERIKSA = ["h1", "h2", "p", "ul", "ol", "li", "pre", "strong", "em", "code", "details", "summary"]
MIN_BUTIR = {"Aturan": 6, "Larangan": 3}


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else PANDUAN_DEFAULT)
    if not path.is_file():
        print(f"::error::Panduan tidak ditemukan: {path}")
        return 2

    teks = path.read_text(encoding="utf-8")
    galat: list[str] = []

    # 1. tidak boleh ada sintaks Markdown
    markdown = []
    for i, baris in enumerate(teks.splitlines(), 1):
        if re.match(r"^\s{0,3}#{1,6}\s+\S", baris):
            markdown.append((i, baris.strip()[:40]))
        elif re.match(r"^\s{0,3}([-*+]|\d+\.)\s+\S", baris) and "<" not in baris:
            markdown.append((i, baris.strip()[:40]))
    if markdown:
        contoh = ", ".join(f"baris {n}" for n, _ in markdown[:3])
        galat.append(f"Masih ada sintaks Markdown ({contoh}); wajib markup HTML.")

    # 2. H1
    h1 = re.findall(r"<h1>(.*?)</h1>", teks, re.S)
    if len(h1) != 1:
        galat.append(f"Jumlah <h1> = {len(h1)}; harus tepat 1.")
    elif h1[0].strip() != JUDUL_WAJIB:
        galat.append(f"Judul H1 '{h1[0].strip()}' tidak sama dengan '{JUDUL_WAJIB}'.")

    # 3. H2 berurutan
    h2 = [x.strip() for x in re.findall(r"<h2>(.*?)</h2>", teks, re.S)]
    if h2 != H2_WAJIB:
        galat.append(f"<h2> harus tepat {H2_WAJIB} berurutan; ditemukan {h2}.")

    # 4. tidak ada judul lain
    lain = re.findall(r"<h([3-6])[^>]*>(.*?)</h\1>", teks, re.S)
    lain = [x for x in lain if x[1].strip()]
    if lain:
        galat.append(f"Ada judul di luar H1/H2: {[x[1].strip() for x in lain[:3]]}.")

    # 5. tag berpasangan
    for tag in TAG_DIPERIKSA:
        buka = len(re.findall(rf"<{tag}[\s>]", teks))
        tutup = len(re.findall(rf"</{tag}>", teks))
        if buka != tutup:
            galat.append(f"Tag <{tag}> tidak seimbang: {buka} buka vs {tutup} tutup.")

    # 6. bagian tidak boleh kosong
    for bagian in ("Aturan", "Larangan"):
        m = re.search(rf"<h2>{bagian}</h2>(.*?)(?=<h2>|\Z)", teks, re.S)
        if not m:
            continue
        isi = m.group(1)
        butir = len(re.findall(r"<li[\s>]", isi))
        if butir < MIN_BUTIR[bagian]:
            galat.append(f"Bagian '{bagian}' hanya punya {butir} butir <li>; minimal {MIN_BUTIR[bagian]}.")

    if galat:
        for g in galat:
            print(f"::error title=Panduan tidak sah::{g}")
        print(f"\nPanduan DITOLAK — {len(galat)} pelanggaran.")
        return 1

    print(f"Panduan sah: 1 H1, 3 H2 ({' / '.join(h2)}), "
          f"{teks.count('<li>')} butir, semua tag berpasangan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
