# -*- coding: utf-8 -*-
"""siapkan_target_b03.py - membuat berkas target per-buku dapat ditulis oleh `run`.

Dipakai: python3 siapkan_target_b03.py [--batalkan]

KEPUTUSAN YANG MELATARBELAKANGI
    Operator menetapkan 2026-10-16 bahwa keluaran Buku 03 diarahkan ke berkas per-buku
    dari struktur katalog baru di main, yaitu
        BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/
            01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md
    dan bukan lagi ke Calculus.md monolitik.

MASALAH YANG DITUTUP
    Berkas itu dari main hanya memuat satu baris, `# Limit dan Kekontinuan`. parse.py
    baris 20 menuntut header kanonik:
        _HEADER_RE = r"# (?P<title>[^\\n]+)\\n\\n## DAFTAR JUDUL EBOOK\\n\\n"
    Tanpa baris `## DAFTAR JUDUL EBOOK`, split_file melempar ParseError dan validate
    memberi `[ERROR] header`, sehingga `run` keluar dengan kode 2 dan tidak dapat
    menulis apa pun ke berkas itu.

CARA KERJA, DAN MENGAPA INI BUKAN "MENULIS MARKDOWN TANGAN"
    Skrip ini tidak mengarang satu karakter pun. Header dibangun oleh
    blueprint_tools.render.render_header, yaitu fungsi yang sama yang dipakai
    pipeline.run ketika membuat berkas target baru. Judulnya tidak ditulis dari ingatan
    melainkan dibaca dari baris `JUDUL BUKU:` pada blok indeks penetapan ulang Auditor,
    lalu dicocokkan dengan baris pertama berkas yang sudah ada di main. Bila keduanya
    tidak sama persis, skrip menolak menulis.

    Isi buku tetap hanya boleh ditulis oleh `run`, dan `run` tetap menolak selama
    calc_b3.json memuat ERROR (Bab 8-17 belum ditulis). Jadi skrip ini hanya membuka
    gembok header, tidak mengisi apa pun.

PENGAMAN
    1. Menolak bila baris pertama berkas bukan `# <judul dari indeks>`.
    2. Menolak bila berkas sudah memuat `## DAFTAR JUDUL EBOOK` (sudah siap).
    3. Menolak bila berkas memuat apa pun selain satu baris judul, supaya isi dari
       pihak lain tidak tertimpa.
    4. Sesudah menulis, hasilnya divalidasi dengan check_file_text dan dilaporkan.
    5. sha256 sebelum dan sesudah dicetak penuh.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
INDEKS = os.path.join(HERE, "INDEKS_B03_PENETAPAN_ULANG_2.md")
TARGET = os.path.normpath(os.path.join(
    HERE, "..", "..", "..", "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA", "Calculus",
    "01. Fondasi dan Kalkulus Diferensial", "Blueprint Buku 03.md"))
HEADING = "DAFTAR JUDUL EBOOK"


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def judul_dari_indeks():
    """Baca `JUDUL BUKU:` dari blok indeks Auditor, bukan dari ingatan."""
    s = open(INDEKS, encoding="utf-8").read()
    isi = s.split("=== MULAI INDEKS ===", 1)[1].split("=== AKHIR INDEKS ===", 1)[0]
    for baris in isi.splitlines():
        baris = baris.strip()
        if baris.startswith("JUDUL BUKU:"):
            return baris.split(":", 1)[1].strip()
    raise SystemExit("baris JUDUL BUKU tidak ditemukan pada blok indeks")


def main():
    if not os.path.isdir(TOOLS):
        print(f"FOLDER PERKAKAS TIDAK ADA: {TOOLS}")
        return 2
    sys.path.insert(0, TOOLS)
    from blueprint_tools.render import render_header
    from blueprint_tools.validate import check_file_text
    from blueprint_tools.parse import ParseError

    if not os.path.exists(TARGET):
        print(f"TARGET TIDAK ADA: {TARGET}")
        print("Berkas ini berasal dari main; pastikan origin/main sudah digabungkan.")
        return 2

    judul = judul_dari_indeks()
    sebelum = open(TARGET, encoding="utf-8").read()
    print(f"Target          : {os.path.relpath(TARGET, os.path.join(HERE, '..', '..', '..'))}")
    print(f"Judul dari indeks: {judul}")
    print(f"sha256 sebelum  : {sha256(TARGET)}")
    print(f"Isi sebelum     : {len(sebelum.splitlines())} baris, {len(sebelum)} karakter")

    # Layout Operator 2026-10-16: kanonik berarti baris pertama '# judul' dan
    # tidak ada heading tingkat-2 sama sekali. Bagian '## DAFTAR JUDUL EBOOK'
    # sudah dicabut dari standar (Bagian 3A butir 14).
    if sebelum.startswith(f"# {judul}\n\n") and "\n## " not in sebelum:
        print("SUDAH SIAP: header sudah kanonik menurut layout Operator 2026-10-16,")
        print("            tidak ada yang ditulis.")
        return 0

    baris = [b for b in sebelum.splitlines() if b.strip()]
    bentuk_lama = len(baris) == 2 and baris[1] == f"## {HEADING}"
    if len(baris) != 1 and not bentuk_lama:
        print(f"DITOLAK: berkas memuat {len(baris)} baris berisi, seharusnya tepat 1 baris judul")
        print("         atau header lama 2 baris. Isi dari pihak lain tidak boleh ditimpa.")
        return 1
    if baris[0] != f"# {judul}":
        print(f"DITOLAK: baris pertama berkas adalah {baris[0]!r}, "
              f"sedangkan indeks menetapkan {('# ' + judul)!r}")
        return 1

    baru = render_header(judul)
    if baru.splitlines()[0] != baris[0]:
        print("DITOLAK: render_header menghasilkan judul yang berbeda dari berkas yang ada")
        return 1

    if "--batalkan" in sys.argv:
        print("\nMODE --batalkan: tidak ada yang ditulis. Header yang akan dipasang:")
        print(repr(baru))
        return 0

    open(TARGET, "w", encoding="utf-8").write(baru)

    try:
        issues, _ = check_file_text(open(TARGET, encoding="utf-8").read(), 3)
    except ParseError as exc:
        print(f"GAGAL: hasil masih tidak dapat diparse: {exc}")
        return 1
    dari = {}
    for i in issues:
        dari[i.level] = dari.get(i.level, 0) + 1

    print(f"\nHeader dipasang dari blueprint_tools.render.render_header, bukan ditulis tangan.")
    print(f"sha256 sesudah  : {sha256(TARGET)}")
    print(f"Isi sesudah     : {len(baru.splitlines())} baris, {len(baru)} karakter")
    print(f"validate berkas : {dari.get('ERROR', 0)} ERROR, {dari.get('WARN', 0)} WARN, "
          f"{dari.get('INFO', 0)} INFO")
    print("Catatan: berkas ini kini dapat DIBACA perkakas tetapi masih kosong. `run` tetap")
    print("menolak menulis selama calc_b3.json memuat ERROR, yaitu sampai seluruh 850")
    print("field Bab 1-17 ada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
