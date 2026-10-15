#!/usr/bin/env python3
"""Pasang header kanonik Pasal 3A pada seluruh berkas per-buku katalog Calculus.

Perintah Operator 2026-10-16 (putusan `pasang_semua`): 34 berkas per-buku
selain Buku 01 dan Buku 03 masih rintisan satu baris warisan `origin/main` dan
gagal `validate` dengan `[ERROR] header`. Berkas per-buku kini menjadi lokasi
katalog yang sah, jadi semuanya harus terbaca perkakas.

Yang dilakukan skrip ini hanyalah memasang header hasil `render_header`, yaitu
header yang dibangkitkan mesin. Tidak ada satu pun kalimat blueprint yang
disusun di sini, dan tidak ada field Brief yang ditulis.

Sejak layout Operator 2026-10-16 header kanonik hanya satu baris judul, tanpa
bagian `## DAFTAR JUDUL EBOOK`. Skrip ini menerima dua bentuk lama yang keduanya
hanya header tanpa isi, yaitu rintisan satu baris warisan origin/main dan header
dua baris hasil pemasangan ronde 5, lalu menggantinya dengan bentuk baru. Berkas
yang memuat isi buku tidak pernah ditimpa.

Pengaman:

  1. Berkas yang headernya sudah kanonik dilewati, tidak ditulis ulang.
  2. Berkas yang bentuknya bukan tepat satu baris `# judul` DITOLAK dan
     dilaporkan, supaya isi apa pun yang tidak terduga tidak pernah tertimpa.
  3. Judul dibaca dari baris pertama berkas itu sendiri lalu DICOCOKKAN dengan
     judul segmen yang sepadan di `Calculus.md`. Bila berbeda, berkas ditolak.
     Bila `Calculus.md` sudah tidak ada, pencocokan dilewati dan dilaporkan.
  4. Sesudah ditulis, tiap berkas diperiksa `check_file_text` dan wajib 0 ERROR.
  5. `Calculus.md` dan seluruh berkas di luar katalog Calculus tidak disentuh;
     sha256 keduanya dicetak sebelum dan sesudah.

Pemakaian (dari folder TOLS_BAGUN_BLUEPRINT):

    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/pasang_header_katalog.py --dry-run
    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/pasang_header_katalog.py
    python3 ../WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/pasang_header_katalog.py --batalkan
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TOOLS = ROOT / "PANDUAN_PEMBAGUNAN_BLUEPRINT" / "TOLS_BAGUN_BLUEPRINT"
MATEMATIKA = ROOT / "BLUEPRINT_PRODUKSI_EBOOK" / "01. MATEMATIKA"
KATALOG_BUKU = MATEMATIKA / "Calculus"
KATALOG_MD = MATEMATIKA / "Calculus.md"
ALJABAR_MD = MATEMATIKA / "Aljabar.md"

RE_BARIS_JUDUL = re.compile(r"^# (.+?)\s*$")
RE_JUDUL_SEGMEN = re.compile(r"<summary><strong>Buku (\d+): (.+?)</strong></summary>")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "-"


def baca_judul_katalog() -> dict[int, str] | None:
    """Judul tiap buku menurut segmen Calculus.md, atau None bila berkas tiada."""
    if not KATALOG_MD.exists():
        return None
    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.parse import split_file

    teks = KATALOG_MD.read_text(encoding="utf-8")
    try:
        layout = split_file(teks)
    except Exception:
        return None
    hasil: dict[int, str] = {}
    for nomor, awal, akhir in layout.segments:
        m = RE_JUDUL_SEGMEN.search(teks[awal:akhir])
        if m:
            hasil[int(m.group(1))] = m.group(2).strip()
    return hasil


def berkas_per_buku() -> list[tuple[int, Path]]:
    hasil = []
    for f in sorted(KATALOG_BUKU.glob("*/Blueprint Buku *.md")):
        m = re.match(r"Blueprint Buku (\d+)\.md$", f.name)
        if m:
            hasil.append((int(m.group(1)), f))
    return sorted(hasil)


def sudah_kanonik(teks: str) -> tuple[bool, str]:
    """Kanonik bila baris pertama '# judul' dan TIDAK ada heading tingkat-2.

    Layout Operator 2026-10-16 tidak memuat bagian '## DAFTAR JUDUL EBOOK',
    jadi keberadaan heading tingkat-2 apa pun berarti berkas masih berheader
    lama dan perlu dipasang ulang.
    """
    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.parse import ParseError, split_file

    try:
        layout = split_file(teks)
    except ParseError:
        return False, ""
    if layout.multi:
        return False, layout.title
    return True, layout.title


def main() -> int:
    dry = "--dry-run" in sys.argv
    batalkan = "--batalkan" in sys.argv

    sys.path.insert(0, str(TOOLS))
    from blueprint_tools.render import render_header
    from blueprint_tools.validate import ERROR, INFO, WARN, check_file_text

    daftar = berkas_per_buku()
    if not daftar:
        print(f"TIDAK ADA berkas per-buku di {KATALOG_BUKU}")
        return 2

    judul_katalog = baca_judul_katalog()
    sha_kat_awal = sha256(KATALOG_MD)
    sha_alj_awal = sha256(ALJABAR_MD)

    mode = "PEMBATALAN (kembalikan ke rintisan satu baris)" if batalkan else (
        "DRY-RUN (tidak menulis)" if dry else "PEMASANGAN HEADER"
    )
    print("=" * 78)
    print(f"PASANG HEADER KATALOG CALCULUS - {mode}")
    print("=" * 78)
    print(f"berkas per-buku ditemukan : {len(daftar)}")
    print(f"Calculus.md               : {'ada' if judul_katalog is not None else 'SUDAH DIHAPUS'}"
          f" (sha256 {sha_kat_awal[:16]}...)")
    print(f"Aljabar.md                : sha256 {sha_alj_awal[:16]}... (tidak boleh tersentuh)")
    if judul_katalog is None:
        print("catatan                   : pencocokan judul dengan katalog dilewati")
    print()
    print(f"   {'buku':>4}  {'tindakan':<14}  {'E/W/I':<9} keterangan")

    n_tulis = n_lewati = n_tolak = 0
    tolak: list[str] = []
    error_sesudah: list[str] = []

    for nomor, path in daftar:
        teks = path.read_text(encoding="utf-8")
        kanonik, judul_lama = sudah_kanonik(teks)
        rel = f"{path.parent.name}/{path.name}"

        if batalkan:
            if not kanonik:
                n_lewati += 1
                print(f"   {nomor:>4}  {'LEWATI':<14}  {'-':<9} belum kanonik, tidak ada yang dibatalkan")
                continue
            kepala = render_header(judul_lama)
            if teks != kepala:
                n_tolak += 1
                tolak.append(f"Buku {nomor:02d}: isi bukan header saja, pembatalan ditolak")
                print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} memuat isi, pembatalan ditolak")
                continue
            baru = f"# {judul_lama}\n"
            if not dry:
                path.write_text(baru, encoding="utf-8")
            n_tulis += 1
            print(f"   {nomor:>4}  {'KEMBALIKAN':<14}  {'-':<9} {rel} -> rintisan satu baris")
            continue

        if kanonik:
            issues, _ = check_file_text(teks)
            e = sum(1 for i in issues if i.level == ERROR)
            w = sum(1 for i in issues if i.level == WARN)
            inf = sum(1 for i in issues if i.level == INFO)
            n_lewati += 1
            print(f"   {nomor:>4}  {'SUDAH KANONIK':<14}  {e}/{w}/{inf:<7} judul {judul_lama!r}")
            continue

        isi_baris = [l for l in teks.splitlines() if l.strip()]
        # Dua bentuk lama diterima karena keduanya hanya header, tanpa isi:
        #   a) rintisan satu baris warisan origin/main: '# judul'
        #   b) header lama hasil pemasangan ronde 5: '# judul' + '## DAFTAR JUDUL EBOOK'
        if len(isi_baris) not in (1, 2):
            n_tolak += 1
            tolak.append(f"Buku {nomor:02d}: {len(isi_baris)} baris isi, bentuk tidak dikenali")
            print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} {len(isi_baris)} baris isi, bentuk tak dikenali")
            continue
        m = RE_BARIS_JUDUL.match(isi_baris[0])
        if not m:
            n_tolak += 1
            tolak.append(f"Buku {nomor:02d}: baris pertama bukan '# judul'")
            print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} baris pertama bukan '# judul'")
            continue
        if len(isi_baris) == 2 and not isi_baris[1].startswith("## "):
            n_tolak += 1
            tolak.append(f"Buku {nomor:02d}: baris kedua bukan heading, bentuk tidak dikenali")
            print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} baris kedua bukan heading")
            continue
        if "<details>" in teks:
            n_tolak += 1
            tolak.append(f"Buku {nomor:02d}: memuat isi buku, header tidak boleh ditimpa")
            print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} memuat isi, tidak ditimpa")
            continue
        judul = m.group(1).strip()

        if judul_katalog is not None:
            acuan = judul_katalog.get(nomor)
            if acuan is None:
                n_tolak += 1
                tolak.append(f"Buku {nomor:02d}: tidak ada segmen sepadan di Calculus.md")
                print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} tak ada segmen sepadan di katalog")
                continue
            if acuan != judul:
                n_tolak += 1
                tolak.append(f"Buku {nomor:02d}: judul {judul!r} != katalog {acuan!r}")
                print(f"   {nomor:>4}  {'TOLAK':<14}  {'-':<9} judul tidak cocok dengan katalog")
                continue

        baru = render_header(judul)
        issues, _ = check_file_text(baru)
        e = sum(1 for i in issues if i.level == ERROR)
        w = sum(1 for i in issues if i.level == WARN)
        inf = sum(1 for i in issues if i.level == INFO)
        if e:
            error_sesudah.append(f"Buku {nomor:02d}: {e} ERROR sesudah pemasangan")
        if not dry:
            path.write_text(baru, encoding="utf-8")
        n_tulis += 1
        print(f"   {nomor:>4}  {'PASANG HEADER':<14}  {e}/{w}/{inf:<7} {rel}")

    sha_kat_akhir = sha256(KATALOG_MD)
    sha_alj_akhir = sha256(ALJABAR_MD)

    print()
    print("RINGKASAN")
    print(f"   ditulis / dikembalikan : {n_tulis}")
    print(f"   dilewati (sudah siap)  : {n_lewati}")
    print(f"   ditolak                : {n_tolak}")
    for t in tolak:
        print(f"      - {t}")
    for t in error_sesudah:
        print(f"      - {t}")
    print(f"   Calculus.md : {sha_kat_awal[:16]}... -> {sha_kat_akhir[:16]}..."
          f" {'(tidak berubah)' if sha_kat_awal == sha_kat_akhir else '(BERUBAH!)'}")
    print(f"   Aljabar.md  : {sha_alj_awal[:16]}... -> {sha_alj_akhir[:16]}..."
          f" {'(tidak berubah)' if sha_alj_awal == sha_alj_akhir else '(BERUBAH!)'}")

    if dry:
        print("\nDRY-RUN: tidak ada berkas yang ditulis.")
    return 1 if (tolak or error_sesudah or sha_alj_awal != sha_alj_akhir) else 0


if __name__ == "__main__":
    raise SystemExit(main())
