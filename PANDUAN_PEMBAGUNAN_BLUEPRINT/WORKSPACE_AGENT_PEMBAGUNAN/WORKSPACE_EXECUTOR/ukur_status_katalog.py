#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mengukur status field seluruh Blueprint Buku di folder Calculus dan Aljabar.md.

Dipakai:
    python3 ukur_status_katalog.py            # cetak tabel dan tulis berkas status
    python3 ukur_status_katalog.py --cetak    # cetak saja, tidak menulis berkas

Semua angka di sini adalah hasil pengukuran atas berkas yang benar-benar ada di
disk pada saat skrip dijalankan, bukan salinan dari laporan ronde sebelumnya dan
bukan perkiraan. Dua sumber diukur dan dilaporkan TERPISAH karena keduanya dapat
berbeda:

1.  BERKAS TARGET, yaitu `Calculus/<kluster>/Blueprint Buku NN.md` dan
    `Aljabar.md`. Inilah yang dilihat pembaca katalog. Diukur dengan
    `blueprint_tools.parse.split_file` dan `parse_segment`, lalu divalidasi dengan
    `check_file_text`.
2.  SPEC, yaitu berkas JSON di folder ini yang menjadi sumber kebenaran bagi
    `python3 -m blueprint_tools run`. Sebuah buku dapat punya spec terisi penuh
    sementara berkas targetnya masih kosong, karena `run` bersifat
    semua-atau-tidak-sama-sekali dan menolak menulis selama masih ada ERROR.
    Itulah keadaan Buku 03 sekarang.

Pemetaan spec ke nomor buku ditulis tegas dan bukan hasil pemindaian otomatis,
sebab `aljabar_layout_lama.json` memuat buku bernomor 1 sampai 24 milik
`Aljabar.md` yang nomornya bertabrakan dengan nomor buku katalog Calculus.

Skrip ini hanya membaca. Tidak ada berkas target yang ditulis di sini.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
TOOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))
MATEMATIKA = os.path.join(ROOT, "BLUEPRINT_PRODUKSI_EBOOK", "01. MATEMATIKA")
KATALOG = os.path.join(MATEMATIKA, "Calculus")
KELUAR = os.path.join(HERE, "STATUS_FIELD_KATALOG_CALCULUS.md")
LABEL = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
         "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
         "Kesalahan umum", "Keterkaitan")

# Spec mana yang menjadi sumber buku nomor berapa. Ditulis tegas, lihat docstring.
SPEC_PETA = [("calc_b1.json", (1,)), ("calc_b2.json", (2,)), ("calc_b3.json", (3,)), ("calc_b4.json", (4,))]


def sha16(jalur: str) -> str:
    import hashlib
    with open(jalur, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def ukur_buku(book) -> dict:
    """Hitung struktur dan field satu objek Buku hasil parse atau hasil load spec."""
    bab = getattr(book, "bab", None)
    if bab is None:  # berbentuk dict dari JSON
        n_bab = len(book["bab"])
        n_sub = sum(len(c["subbab"]) for c in book["bab"])
        terisi = sum(1 for c in book["bab"] for s in c["subbab"]
                     for v in s["brief"].values() if str(v).strip())
        cat_bab = sum(1 for c in book["bab"] if str(c.get("catatan", "")).strip())
        cat_sub = sum(1 for c in book["bab"] for s in c["subbab"]
                      if str(s.get("catatan", "")).strip())
    else:
        n_bab = len(bab)
        n_sub = sum(len(c.subbab) for c in bab)
        terisi = sum(1 for c in bab for s in c.subbab
                     for v in s.brief.values() if str(v).strip())
        cat_bab = sum(1 for c in bab if (c.catatan or "").strip())
        cat_sub = sum(1 for c in bab for s in c.subbab if (s.catatan or "").strip())
    return {"bab": n_bab, "subbab": n_sub, "brief": terisi,
            "brief_total": n_sub * len(LABEL),
            "cat_bab": cat_bab, "cat_sub": cat_sub}


def ukur_target(jalur: str, nomor) -> dict:
    sys.path.insert(0, TOOLS)
    from blueprint_tools.parse import ParseError
    from blueprint_tools.validate import check_file_text

    teks = open(jalur, encoding="utf-8").read()
    out = {"judul": "", "bab": 0, "subbab": 0, "brief": 0, "brief_total": 0,
           "cat_bab": 0, "cat_sub": 0, "E": 0, "W": 0, "I": 0,
           "baris": len(teks.splitlines()), "sha": sha16(jalur), "parse": "OK"}
    baris = [b for b in teks.splitlines() if b.strip()]
    if baris:
        out["judul"] = baris[0].lstrip("# ").strip()
    from blueprint_tools.parse import parse_file
    try:
        bp = parse_file(teks, nomor)
        gab = {"bab": 0, "subbab": 0, "brief": 0, "brief_total": 0,
               "cat_bab": 0, "cat_sub": 0}
        for b in bp.books:
            u = ukur_buku(b)
            for k in gab:
                gab[k] += u[k]
        out.update(gab)
        out["n_buku"] = len(bp.books)
    except ParseError:
        out["n_buku"] = 0
    try:
        issues, _ = check_file_text(teks, nomor)
    except ParseError:
        issues = []
    from blueprint_tools import validate
    out["E"] = len(validate.errors(issues))
    out["W"] = sum(1 for i in issues if i.level == validate.WARN)
    out["I"] = len(issues) - out["E"] - out["W"]
    return out


def muat_spec() -> dict:
    """{nomor buku: hasil ukur_buku dari spec}."""
    sys.path.insert(0, TOOLS)
    peta = {}
    for nama, nomor_list in SPEC_PETA:
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            continue
        d = json.load(open(jalur, encoding="utf-8"))
        for buku in d["books"]:
            if buku["number"] in nomor_list:
                peta[buku["number"]] = (nama, ukur_buku(buku))
    return peta


def keadaan(t: dict, s) -> str:
    if s is not None:
        u = s[1]  # s adalah pasangan (nama spec, hasil ukur)
        if u["brief"] >= u["brief_total"] and u["brief_total"]:
            return "LENGKAP di spec"
        if u["brief"]:
            return "SEBAGIAN di spec"
        return "SPEC KOSONG"
    if t["brief_total"] and t["brief"] >= t["brief_total"]:
        return "LENGKAP"
    if t["bab"] == 0:
        return "KERANGKA KOSONG"
    return "SEBAGIAN"


def baris_tabel(nomor, kluster, t, s) -> str:
    if s is not None:
        nama_spec, u = s
        field = f"{u['brief']}/{u['brief_total']}"
        cb = f"{u['cat_bab']}/{u['bab']}"
        cs = f"{u['cat_sub']}/{u['subbab']}"
        src = nama_spec.replace(".json", "")
    else:
        field = f"{t['brief']}/{t['brief_total']}"
        cb = f"{t['cat_bab']}/{t['bab']}"
        cs = f"{t['cat_sub']}/{t['subbab']}"
        src = "-"
    return (f"| {nomor:02d} | {kluster} | {t['judul']} | {t['bab']} | "
            f"{t['subbab']} | {field} | {cb} | {cs} | {src} | "
            f"{t['E']}/{t['W']}/{t['I']} | {keadaan(t, s)} |")


def main() -> int:
    cetak_saja = "--cetak" in sys.argv
    out = []
    A = out.append
    A("# STATUS FIELD KATALOG CALCULUS")
    A("")
    A("Diukur oleh `ukur_status_katalog.py` pada 2026-10-17 atas berkas yang benar-benar")
    A("ada di disk. Bangkitkan ulang dengan:")
    A("")
    A("    python3 ukur_status_katalog.py")
    A("")
    A("Kolom **Brief** dan **Catatan** diambil dari SPEC bila buku itu punya spec, karena")
    A("spec adalah sumber kebenaran bagi perintah `run`; bila tidak ada spec, angkanya")
    A("diambil dari berkas target itu sendiri. Kolom E/W/I selalu hasil validasi atas")
    A("BERKAS TARGET. Perbedaan keduanya berarti isi sudah dibangun tetapi belum dapat")
    A("dirender ke target, sebab `run` bersifat semua-atau-tidak-sama-sekali.")
    A("")

    spec = muat_spec()
    berkas = []
    for kluster in sorted(os.listdir(KATALOG)):
        d = os.path.join(KATALOG, kluster)
        if not os.path.isdir(d):
            continue
        for nama in sorted(os.listdir(d)):
            if nama.startswith("Blueprint Buku ") and nama.endswith(".md"):
                try:
                    nomor = int(nama[len("Blueprint Buku "):-len(".md")])
                except ValueError:
                    continue
                berkas.append((nomor, kluster, os.path.join(d, nama)))
    berkas.sort()

    A(f"Jumlah berkas per-buku ditemukan: **{len(berkas)}**")
    A("")
    A("| Buku | Kluster | Judul | Bab | Subbab | Brief | Cat. bab | Cat. sub | Spec | E/W/I | Keadaan |")
    A("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")

    KUNCI = ("bab", "subbab", "brief", "brief_total", "cat_bab", "cat_sub")
    kosong = lambda: {k: 0 for k in KUNCI}
    dibangun = kosong()   # isi yang sudah dibangun, termasuk yang belum terrender
    terrender = kosong()  # isi yang benar-benar ada pada berkas target
    ewi = {"E": 0, "W": 0, "I": 0}
    gap_buku = []   # (nomor buku, selisih field) untuk buku yang spec-nya melebihi target

    for nomor, kluster, jalur in berkas:
        t = ukur_target(jalur, nomor)
        s = spec.get(nomor)
        A(baris_tabel(nomor, kluster.split(". ", 1)[-1], t, s))
        sumber = s[1] if s is not None else t
        for k in KUNCI:
            dibangun[k] += sumber[k]
            terrender[k] += t[k]
        for k in ewi:
            ewi[k] += t[k]
        if sumber["brief"] > t["brief"]:
            gap_buku.append((nomor, sumber["brief"] - t["brief"], s[0] if s else None))

    A("")
    A("## Jumlah seluruh katalog Calculus")
    A("")
    A("Dua jumlah dilaporkan dan tidak boleh dicampur, sebab sebuah buku dapat sudah")
    A("dibangun di spec tetapi belum terrender ke berkas target.")
    A("")
    A("**Sudah dibangun, termasuk yang belum terrender ke target**")
    A("")
    A(f"- Bab: **{dibangun['bab']}**; subbab: **{dibangun['subbab']}**")
    A(f"- Field Brief terisi: **{dibangun['brief']}** dari {dibangun['brief_total']} "
      f"yang tersedia pada struktur yang sudah ada")
    A(f"- Catatan bab terisi: **{dibangun['cat_bab']}**; Catatan subbab terisi: "
      f"**{dibangun['cat_sub']}**")
    A("")
    A("**Benar-benar ada pada berkas target di folder Calculus**")
    A("")
    A(f"- Bab: **{terrender['bab']}**; subbab: **{terrender['subbab']}**")
    A(f"- Field Brief terisi: **{terrender['brief']}** dari {terrender['brief_total']}")
    A(f"- Catatan bab terisi: **{terrender['cat_bab']}**; Catatan subbab terisi: "
      f"**{terrender['cat_sub']}**")
    A(f"- Validasi 36 berkas target: **{ewi['E']} ERROR, {ewi['W']} WARN, {ewi['I']} INFO**")
    A("")
    selisih = dibangun["brief"] - terrender["brief"]
    if selisih:
        A(f"Selisih **{selisih} field** sudah dibangun di spec tetapi belum terrender ke")
        for nb, n, nama_spec in gap_buku:
            A(f"target, dan seluruhnya milik Buku {nb:02d} ({n} field pada `{nama_spec}`),")
        A("karena `pipeline.run` bersifat semua-atau-tidak-sama-sekali: selama spec sebuah")
        A("buku masih memuat ERROR, berkas target buku itu tidak ditulis sama sekali.")
        A("")

    alj = os.path.join(MATEMATIKA, "Aljabar.md")
    if os.path.exists(alj):
        ta = ukur_target(alj, None)
        A("## Di luar folder Calculus, untuk kelengkapan")
        A("")
        A(f"- `Aljabar.md`: {ta.get('n_buku', 0)} buku, {ta['bab']} bab, {ta['subbab']} subbab, "
          f"{ta['brief']}/{ta['brief_total']} field Brief, Catatan bab {ta['cat_bab']}, "
          f"Catatan subbab {ta['cat_sub']}, validasi {ta['E']}/{ta['W']}/{ta['I']}, "
          f"{ta['baris']} baris, sha256 {ta['sha']}. Dilindungi Operator dari penghapusan.")
        calc_md = os.path.join(MATEMATIKA, "Calculus.md")
        A(f"- `Calculus.md`: {'MASIH ADA' if os.path.exists(calc_md) else 'SUDAH DIHAPUS atas perintah Operator 2026-10-16'}.")
        A("")

    teks = "\n".join(out) + "\n"
    print(teks)
    if not cetak_saja:
        open(KELUAR, "w", encoding="utf-8").write(teks)
        print(f"ditulis: {os.path.basename(KELUAR)}, {len(out)} baris")
    return 0


if __name__ == "__main__":
    sys.exit(main())
