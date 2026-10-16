#!/usr/bin/env python3
"""Buktikan apakah `Calculus.md` boleh dihapus tanpa kehilangan isi.

Perintah Operator 2026-10-16: "Hapus file Calculus.md dulu jika semua sudah
Anda pindahkan." Syaratnya bersyarat, jadi syaratnya diuji, bukan diandaikan.
Skrip ini TIDAK menghapus apa pun; ia hanya mengukur dan melaporkan.

Latar belakang yang membuat pemeriksaan ini perlu: `pipeline.run` tidak
menimpa target, ia melebur. Ia membaca berkas yang ada lalu memanggil
`splice_book` untuk tiap buku di spec, sehingga segmen buku lain dibiarkan
utuh. Konsekuensinya `Calculus.md` di HEAD memuat dua jenis isi yang asalnya
berbeda:

  Buku 01     ditulis oleh run pada commit 809efc9, kini juga ada di
              berkas per-buku hasil migrasi ronde 4
  Buku 02-36  rintisan katalog warisan origin/main (269 baris, sha 51204ad1),
              TIDAK PERNAH ditulis ulang oleh Executor

Untuk tiap segmen, skrip membandingkan dengan berkas per-buku yang sepadan:

  LENGKAP   seluruh teks segmen ada byte-per-byte di berkas per-buku
  SEBAGIAN  inti segmen ada, tetapi tidak persis (selisih whitespace atau
            ada bagian yang tidak ditemukan)
  HILANG    ada isi segmen yang tidak ditemukan di berkas per-buku mana pun

Header berkas dan celah antara header dengan segmen pertama juga diukur,
karena heading kluster warisan main dapat bersembunyi di celah itu.

Pemakaian (dari folder TOLS_BAGUN_BLUEPRINT):

    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/periksa_sebelum_hapus.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TOOLS = ROOT / "PANDUAN_PEMBAGUNAN_BLUEPRINT" / "TOLS_BAGUN_BLUEPRINT"
KATALOG = ROOT / "BLUEPRINT_PRODUKSI_EBOOK" / "01. MATEMATIKA"
KATALOG_BUKU = KATALOG / "Calculus"
KATALOG_MD = KATALOG / "Calculus.md"

RE_FOKUS = re.compile(r"\*\*Fokus:\*\*\s*(.+)")


def cari_berkas_per_buku(nomor: int) -> Path | None:
    """Cari `Blueprint Buku NN.md` di salah satu subfolder kluster."""
    cocok = sorted(KATALOG_BUKU.glob(f"*/Blueprint Buku {nomor:02d}.md"))
    return cocok[0] if cocok else None


def fokus_segmen(raw: str) -> str:
    m = RE_FOKUS.search(raw)
    return m.group(1).strip() if m else ""


def main() -> int:
    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.parse import split_file

    if not KATALOG_MD.exists():
        print(f"TIDAK ADA: {KATALOG_MD.relative_to(ROOT)}")
        return 1

    teks = KATALOG_MD.read_text(encoding="utf-8")
    layout = split_file(teks)
    header = teks[: layout.header_end]

    print("=" * 78)
    print("VERIFIKASI SEBELUM PENGHAPUSAN Calculus.md")
    print("=" * 78)
    print(f"berkas       : {KATALOG_MD.relative_to(ROOT)}")
    print(f"ukuran       : {len(teks):,} karakter, {teks.count(chr(10)) + 1} baris")
    print(f"judul berkas : {layout.title!r}")
    print(f"segmen buku  : {len(layout.segments)}")

    # ---- header dan celah sebelum segmen pertama ----
    celah = teks[layout.header_end : layout.segments[0][1]] if layout.segments else ""
    print(f"\nHEADER DAN CELAH")
    print(f"   header        : {len(header)} karakter, {header.count(chr(10)) + 1} baris")
    for baris in header.splitlines():
        print(f"      {baris!r}")
    print(f"   celah sebelum segmen pertama: {len(celah)} karakter")
    if celah.strip():
        for baris in celah.splitlines():
            if baris.strip():
                print(f"      {baris!r}")
    else:
        print("      (kosong - tidak ada heading kluster di luar segmen)")
    heading_kluster = [
        l for l in teks.splitlines() if l.startswith("## ") and not l.startswith("## BAB ")
    ]
    print(f"   heading '## ' non-BAB di seluruh berkas: {len(heading_kluster)}")
    for l in heading_kluster[:8]:
        print(f"      {l!r}")

    # ---- tiap segmen ----
    hitung = {"LENGKAP": 0, "SEBAGIAN": 0, "HILANG": 0}
    masalah: list[str] = []
    char_hilang = 0
    fokus_hilang = 0

    print(f"\nSEGMEN PER BUKU")
    print(f"   {'buku':>4}  {'char':>7}  {'bab':>4}  {'field':>6}  {'status':<9} keterangan")
    for nomor, awal, akhir in layout.segments:
        raw = teks[awal:akhir]
        n_bab = raw.count("## BAB ")
        n_field = len(re.findall(r"^- \*\*", raw, re.M))
        target = cari_berkas_per_buku(nomor)
        fokus = fokus_segmen(raw)

        if target is None:
            status, ket = "HILANG", "berkas per-buku tidak ditemukan"
            char_hilang += len(raw)
            if fokus:
                fokus_hilang += 1
        else:
            isi = target.read_text(encoding="utf-8")
            if raw in isi:
                status, ket = "LENGKAP", "byte-per-byte identik di target"
            elif raw.strip() in isi:
                status, ket = "SEBAGIAN", "inti sama, selisih hanya whitespace"
            elif fokus and fokus in isi:
                status, ket = "SEBAGIAN", "baris Fokus ada di target, bingkai tidak"
            else:
                status = "HILANG"
                if fokus:
                    ket = f"baris Fokus TIDAK ada di target ({len(fokus)} char)"
                    char_hilang += len(fokus)
                    fokus_hilang += 1
                else:
                    ket = f"segmen {len(raw)} char tidak ditemukan di target"
                    char_hilang += len(raw)
        hitung[status] += 1
        if status != "LENGKAP":
            masalah.append(f"Buku {nomor:02d}: {ket}")
        print(f"   {nomor:>4}  {len(raw):>7}  {n_bab:>4}  {n_field:>6}  {status:<9} {ket}")

    print(f"\nRINGKASAN")
    for k in ("LENGKAP", "SEBAGIAN", "HILANG"):
        print(f"   {k:<9}: {hitung[k]} segmen")
    print(f"   baris Fokus yang hanya ada di Calculus.md : {fokus_hilang}")
    print(f"   karakter yang tidak tertampung di per-buku: {char_hilang:,}")

    print(f"\nPUTUSAN SKRIP")
    if hitung["HILANG"] == 0 and hitung["SEBAGIAN"] == 0:
        print("   SYARAT TERPENUHI - seluruh isi segmen sudah ada di berkas per-buku.")
        if celah.strip() or heading_kluster:
            print("   PERHATIAN: masih ada heading kluster yang hanya ada di berkas ini.")
        return 0
    print("   SYARAT BELUM TERPENUHI - masih ada isi yang belum dipindahkan.")
    for baris in masalah:
        print(f"     - {baris}")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
