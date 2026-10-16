# -*- coding: utf-8 -*-
"""migrasi_buku01.py - memindahkan Buku 01 dari Calculus.md ke berkas per-buku.

Dipakai: python3 migrasi_buku01.py [--batalkan]

PERINTAH YANG MELATARBELAKANGI
    Operator menetapkan 2026-10-16 bahwa keluaran diarahkan ke berkas per-buku dari
    struktur katalog baru di main. Buku 03 sudah disiapkan. Ronde ini Operator
    memerintahkan Buku 01 ikut dipindahkan, dan secara tegas memilih untuk MEMBIARKAN
    Calculus.md apa adanya sampai nasibnya diputuskan terpisah. Jadi skrip ini hanya
    menulis Blueprint Buku 01.md dan tidak menyentuh Calculus.md sama sekali.

KABAR LANJUTAN (masih 2026-10-16, ronde berikutnya)
    Nasib yang ditunda itu sudah diputuskan: Operator memerintahkan Calculus.md
    DIHAPUS sesudah isi uniknya direkam lebih dulu ke PETA_KATALOG_CALCULUS.md.
    Berkas sumber skrip ini karena itu tidak ada lagi, dan uji kesetiaan tidak
    dapat diulang. Menjalankan skrip ini sekarang mencetak penjelasan tersebut
    lalu keluar dengan kode 3 tanpa menulis apa pun; itu bukan kegagalan.

YANG DIPINDAHKAN
    Buku 01: 24 bab, 120 subbab, 1.200 field Brief, 10 label META. Sumbernya
    calc_b1.json, yaitu spec yang bervalidasi 0 ERROR, 0 WARN, 125 INFO.

MENGAPA LEWAT PERKAKAS, BUKAN SALIN-TEMPEL
    Penulisan isi dilakukan oleh `python3 -m blueprint_tools run`, satu-satunya jalur
    tulis yang diakui (validasi spec, sisip, validasi ulang, tulis atomik). Skrip ini
    tidak menyusun Markdown sendiri. Satu-satunya bagian yang ditulis skrip adalah
    header kanonik, dan itu pun dibangun oleh blueprint_tools.render.render_header,
    fungsi yang sama yang dipakai pipeline.run ketika membuat berkas target baru.

    Alasan header perlu dipasang: berkas dari main hanya memuat satu baris judul,
    sedangkan parse.py baris 20 menuntut '# Judul' lalu '## DAFTAR JUDUL EBOOK'.
    Tanpa itu run keluar dengan kode 2 sebelum menulis apa pun.

UJI KESETIAAN (inti dari skrip ini)
    Memindahkan isi tanpa membuktikan kesetiaan hanyalah memindahkan risiko. Karena itu
    segmen Buku 01 dipotong dari Calculus.md memakai parse.split_file SEBELUM migrasi,
    lalu dibandingkan byte-per-byte dengan segmen Buku 01 pada berkas per-buku SESUDAH
    migrasi. Bila satu karakter pun berubah, skrip melaporkan gagal dan keluar kode 1.
    sha256 Calculus.md juga dicatat sebelum dan sesudah untuk membuktikan berkas itu
    tidak tersentuh.

PENGAMAN
    1. Menolak bila baris pertama target bukan '# <judul buku dari calc_b1.json>'.
    2. Menolak bila target memuat lebih dari satu baris berisi, supaya isi pihak lain
       tidak tertimpa.
    3. Menolak bila target sudah memuat segmen buku, yaitu migrasi sudah pernah jalan.
    4. Tidak menulis apa pun dalam mode --batalkan.
"""
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
SPEC_B1 = os.path.join(HERE, "calc_b1.json")
KATALOG = os.path.join(ROOT, "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Calculus.md")
TARGET = os.path.join(ROOT, "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Calculus",
                      "01. Fondasi dan Kalkulus Diferensial", "Blueprint Buku 01.md")
HEADING = "DAFTAR JUDUL EBOOK"
NOMOR_BUKU = 1


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def segmen_buku(path, nomor, split_file):
    """Potong segmen satu buku dari sebuah berkas katalog, memakai parser perkakas."""
    teks = open(path, encoding="utf-8").read()
    layout = split_file(teks)
    for n, awal, akhir in layout.segments:
        if n == nomor:
            return teks[awal:akhir]
    return None


def main():
    batalkan = "--batalkan" in sys.argv
    if not os.path.exists(KATALOG):
        print("Calculus.md SUDAH DIHAPUS atas perintah Operator 2026-10-16.")
        print("Migrasi Buku 01 ke berkas per-buku sudah selesai dan di-commit pada")
        print("commit 0f09831, dengan segmen terbukti identik byte-per-byte sepanjang")
        print("252.958 karakter. Uji kesetiaan skrip ini membandingkan segmen di")
        print("Calculus.md dengan segmen pada target, jadi tanpa berkas sumber itu")
        print("perbandingannya tidak dapat diulang.")
        print("Rekaman isi unik katalog ada di PETA_KATALOG_CALCULUS.md, dan keadaan")
        print("sebelum penghapusan dapat dipulihkan dari riwayat git.")
        print(f"Target migrasi tetap ada: {os.path.relpath(TARGET, ROOT)}")
        print("Tidak ada yang ditulis. Ini BUKAN kegagalan migrasi.")
        return 3
    for p, nama in ((SPEC_B1, "calc_b1.json"), (TARGET, "target")):
        if not os.path.exists(p):
            print(f"{nama} TIDAK ADA: {p}")
            return 2
    sys.path.insert(0, TOOLS)
    from blueprint_tools.render import render_header
    from blueprint_tools.parse import split_file, ParseError
    from blueprint_tools.validate import check_file_text

    spec = json.load(open(SPEC_B1, encoding="utf-8"))
    sha_awal_katalog = sha256(KATALOG)
    buku = next(b for b in spec["books"] if b["number"] == NOMOR_BUKU)
    judul = buku["title"]
    n_bab = len(buku["bab"])
    n_sub = sum(len(c["subbab"]) for c in buku["bab"])
    n_field = sum(len(c["subbab"]) * 10 for c in buku["bab"])

    print("=" * 74)
    print("MIGRASI BUKU 01 KE BERKAS PER-BUKU")
    print("=" * 74)
    print(f"Judul dari calc_b1.json : {judul}")
    print(f"Isi yang dipindahkan    : {n_bab} bab, {n_sub} subbab, {n_field} field Brief")
    print(f"Target                  : {os.path.relpath(TARGET, ROOT)}")
    print(f"sha256 Calculus.md awal : {sha_awal_katalog}")
    print(f"sha256 target awal      : {sha256(TARGET)}")

    # --- Segmen pembanding diambil SEBELUM apa pun ditulis.
    try:
        asal = segmen_buku(KATALOG, NOMOR_BUKU, split_file)
    except ParseError as exc:
        print(f"Calculus.md tidak dapat diparse: {exc}")
        return 2
    if asal is None:
        print(f"Segmen Buku {NOMOR_BUKU:02d} tidak ditemukan pada Calculus.md")
        return 2
    print(f"Segmen Buku 01 di Calculus.md : {len(asal)} karakter, "
          f"{len(asal.splitlines())} baris")

    sebelum = open(TARGET, encoding="utf-8").read()

    # Pengaman 3: bila target sudah memuat segmen buku, migrasi sudah pernah dijalankan.
    # Skrip tidak menulis ulang; ia beralih menjadi mode verifikasi supaya dijalankan
    # berulang kali tetap aman dan tetap berguna.
    try:
        sudah = segmen_buku(TARGET, NOMOR_BUKU, split_file)
    except ParseError:
        sudah = None
    if sudah is not None:
        print("\nSUDAH TERMIGRASI: target telah memuat segmen Buku "
              f"{NOMOR_BUKU:02d}, tidak ada yang ditulis ulang.")
        print("Beralih ke mode verifikasi.")
        sama = asal == sudah
        print(f"Segmen Buku 01 di Calculus.md : {len(asal)} karakter")
        print(f"Segmen Buku 01 di target      : {len(sudah)} karakter")
        print(f"Identik byte-per-byte         : {'YA' if sama else 'TIDAK'}")
        sha_katalog = sha256(KATALOG)
        print(f"sha256 Calculus.md            : {sha_katalog}")
        print(f"Calculus.md tersentuh         : "
              f"{'YA - INI PENYIMPANGAN' if sha_katalog != sha_awal_katalog else 'TIDAK'}")
        return 0 if sama else 1

    baris = [b for b in sebelum.splitlines() if b.strip()]
    if len(baris) != 1 or baris[0] != f"# {judul}":
        print(f"DITOLAK: target memuat {len(baris)} baris berisi dan baris pertamanya "
              f"{baris[0] if baris else '(kosong)'!r}, seharusnya tepat '# {judul}'")
        return 1

    # --- Pasang header kanonik bila belum ada.
    if f"## {HEADING}" in sebelum:
        print("Header kanonik sudah ada, tidak dipasang ulang")
    else:
        baru = render_header(judul)
        if baru.splitlines()[0] != baris[0]:
            print("DITOLAK: render_header menghasilkan judul berbeda dari berkas yang ada")
            return 1
        if batalkan:
            print(f"\nMODE --batalkan: header yang akan dipasang {baru!r}")
            return 0
        open(TARGET, "w", encoding="utf-8").write(baru)
        print(f"Header kanonik dipasang oleh render_header, sha256 {sha256(TARGET)}")

    # --- Tulis isi lewat jalur tulis tunggal resmi.
    perintah = [sys.executable, "-m", "blueprint_tools", "run", SPEC_B1,
                "--target", TARGET] + (["--dry-run"] if batalkan else [])
    hasil = subprocess.run(perintah, cwd=TOOLS, capture_output=True, text=True)
    ekor = (hasil.stdout + hasil.stderr).strip().splitlines()
    print("\nKeluaran `blueprint_tools run`:")
    for b in ekor[-6:]:
        print("    " + b)
    if hasil.returncode != 0:
        print(f"run gagal dengan kode {hasil.returncode}; target tidak diubah lebih lanjut")
        return 1
    if batalkan:
        print("\nMODE --batalkan: berhenti pada dry-run, isi tidak ditulis")
        return 0

    # --- Uji kesetiaan: segmen Buku 01 pada target harus identik dengan yang di katalog.
    try:
        kini = segmen_buku(TARGET, NOMOR_BUKU, split_file)
    except ParseError as exc:
        print(f"Target hasil migrasi tidak dapat diparse: {exc}")
        return 1
    if kini is None:
        print("Segmen Buku 01 tidak ditemukan pada target hasil migrasi")
        return 1

    sama = asal == kini
    print("\n" + "=" * 74)
    print("HASIL")
    print("=" * 74)
    print(f"Segmen Buku 01 di Calculus.md : {len(asal)} karakter")
    print(f"Segmen Buku 01 di target      : {len(kini)} karakter")
    print(f"Identik byte-per-byte         : {'YA' if sama else 'TIDAK'}")
    if not sama:
        for i, (a, b) in enumerate(zip(asal, kini)):
            if a != b:
                print(f"    beda pertama di karakter {i}: {asal[i-40:i+40]!r} melawan "
                      f"{kini[i-40:i+40]!r}")
                break

    issues, _ = check_file_text(open(TARGET, encoding="utf-8").read())
    hitung = {}
    for i in issues:
        hitung[i.level] = hitung.get(i.level, 0) + 1
    print(f"validate target               : {hitung.get('ERROR', 0)} ERROR, "
          f"{hitung.get('WARN', 0)} WARN, {hitung.get('INFO', 0)} INFO")
    for i in issues:
        if i.level == "WARN":
            print(f"    {i}")

    sha_katalog = sha256(KATALOG)
    print(f"sha256 Calculus.md sesudah    : {sha_katalog}")
    print(f"Calculus.md tersentuh         : {'YA - INI PENYIMPANGAN' if sha_katalog != sha_awal_katalog else 'TIDAK'}")
    print(f"sha256 target sesudah         : {sha256(TARGET)}")
    print(f"Ukuran target                 : {len(open(TARGET, encoding='utf-8').read().splitlines())} baris, "
          f"{os.path.getsize(TARGET)} byte")
    return 0 if sama else 1


if __name__ == "__main__":
    sys.exit(main())
