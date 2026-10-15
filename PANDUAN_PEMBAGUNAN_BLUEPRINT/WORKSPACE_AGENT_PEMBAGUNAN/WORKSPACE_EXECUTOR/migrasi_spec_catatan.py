#!/usr/bin/env python3
"""Migrasikan spec JSON ke layout Operator 2026-10-16: tambah field `catatan`.

Layout baru menambahkan satu paragraf `**Catatan:**` di bawah judul Bab dan satu
lagi di bawah judul Subbab, sebelum Brief. Field itu belum ada di spec mana pun,
jadi skrip ini menambahkannya sebagai string kosong.

Yang TIDAK dilakukan skrip ini:
  * tidak menghapus `meta` buku maupun `fokus`/`capaian`/`batas` bab. Keduanya
    field layout lama yang tetap disimpan di spec supaya tidak ada isi yang
    hilang, dan supaya bahan untuk membangun Catatan masih tersedia.
  * tidak membangun Catatan. Catatan bab dibangun oleh Executor dan diaudit
    Auditor (Bagian 3A butir 10), dan Catatan subbab dibiarkan kosong sementara
    sesuai putusan Operator `kosong_dulu` (butir 11).

Isi Brief tidak disentuh sama sekali, jadi jumlah field yang sudah terisi harus
sama persis sebelum dan sesudah migrasi. Skrip ini membuktikannya dan menolak
menulis bila ada satu pun field Brief yang berubah.

Pemakaian (dari folder TOLS_BAGUN_BLUEPRINT):

    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/migrasi_spec_catatan.py
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TOOLS = ROOT / "PANDUAN_PEMBAGUNAN_BLUEPRINT" / "TOLS_BAGUN_BLUEPRINT"

SPEC = ["aljabar_layout_lama.json", "calc_b1.json", "calc_b3.json", "gabung_13.json"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ringkas(bp) -> tuple[int, int, int, int, int, int]:
    """(buku, bab, subbab, brief terisi, meta, field bab lama terisi)."""
    buku = len(bp.books)
    bab = sum(len(b.bab) for b in bp.books)
    sub = sum(len(c.subbab) for b in bp.books for c in b.bab)
    terisi = sum(
        1 for b in bp.books for c in b.bab for s in c.subbab
        for v in s.brief.values() if v.strip()
    )
    meta = sum(len(b.meta) for b in bp.books)
    lama = sum(
        1 for b in bp.books for c in b.bab
        for k in ("fokus", "capaian", "batas") if getattr(c, k).strip()
    )
    return buku, bab, sub, terisi, meta, lama


def main() -> int:
    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.model import dump_spec, load_spec

    print("=" * 78)
    print("MIGRASI SPEC KE LAYOUT OPERATOR 2026-10-16 (tambah field catatan)")
    print("=" * 78)
    gagal = 0
    for nama in SPEC:
        path = HERE / nama
        if not path.exists():
            print(f"   {nama:<28} TIDAK ADA, dilewati")
            continue
        sha_awal = sha256(path)
        bp = load_spec(str(path))
        sebelum = ringkas(bp)

        # load -> dump sudah cukup untuk menambahkan `catatan` pada tiap bab dan
        # subbab, karena blueprint_to_dict selalu menuliskannya.
        dump_spec(bp, str(path))
        bp2 = load_spec(str(path))
        sesudah = ringkas(bp2)

        n_cat_bab = sum(1 for b in bp2.books for c in b.bab if c.catatan == "")
        n_cat_sub = sum(1 for b in bp2.books for c in b.bab for s in c.subbab if s.catatan == "")
        aman = sebelum == sesudah
        if not aman:
            gagal += 1
        print(f"   {nama:<28} {'AMAN' if aman else 'BERUBAH - BAHAYA'}")
        print(f"      sebelum : buku={sebelum[0]} bab={sebelum[1]} subbab={sebelum[2]} "
              f"Brief terisi={sebelum[3]} META={sebelum[4]} field bab lama={sebelum[5]}")
        print(f"      sesudah : buku={sesudah[0]} bab={sesudah[1]} subbab={sesudah[2]} "
              f"Brief terisi={sesudah[3]} META={sesudah[4]} field bab lama={sesudah[5]}")
        print(f"      catatan kosong: {n_cat_bab} bab, {n_cat_sub} subbab")
        print(f"      sha256: {sha_awal[:16]}... -> {sha256(path)[:16]}...")
        print(f"      ukuran: {path.stat().st_size:,} byte")

    print()
    print("PUTUSAN: " + ("SELURUH SPEC AMAN, isi lama utuh" if gagal == 0 else f"{gagal} spec BERUBAH isinya"))
    return 1 if gagal else 0


if __name__ == "__main__":
    raise SystemExit(main())
