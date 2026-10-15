# -*- coding: utf-8 -*-
"""bangun_spec_b02.py - membangun calc_b2.json dari blok indeks rancangan Executor.

Dipakai: python3 bangun_spec_b02.py

Sumber: INDEKS_B02_RANCANGAN_EKSEKUTOR.md, baris di antara `=== MULAI INDEKS ===` dan
`=== AKHIR INDEKS ===`. Format blok disamakan persis dengan blok pada
INDEKS_B03_PENETAPAN_ULANG_2.md supaya `urai()` dapat dibaca berdampingan dengan
`bangun_spec_b03.py`.

BEDA PENTING DARI bangun_spec_b03.py
    Buku 03 memiliki sha256 yang ditetapkan Auditor sebagai pengaman keaslian blok.
    Buku 02 TIDAK memiliki indeks dari Auditor, jadi tidak ada sha yang dapat dijadikan
    pengaman. Sebagai gantinya skrip ini menuntut penanda
    `MENUNGGU PENGESAHAN AUDITOR` ada pada berkas indeks, dan mencetak sha256 blok yang
    dihitung sendiri supaya setiap perubahan blok terlacak pada laporan ronde. Struktur
    22 bab ini adalah rancangan Executor atas perintah tegas Operator ronde 11 dan
    menyimpang dari standar baris 821; penyimpangan itu dinyatakan terbuka pada Bagian 1
    berkas indeks, bukan disembunyikan di dalam skrip.

Skrip ini menolak menulis bila:
  1. penanda pengesahan yang tertunda tidak ada pada berkas indeks,
  2. jumlah bab bukan 22 atau jumlah subbab per bab bukan 5,
  3. label META bukan persis sepuluh label yang dipakai Buku 01 dan Buku 03,
  4. label Brief bukan persis sepuluh label yang dipakai kedua buku itu,
  5. ada baris FOKUS, CAPAIAN, atau BATAS yang panjangnya di bawah 60 karakter,
  6. ada judul bab yang kembar, ada judul subbab yang kembar di dalam satu bab,
  7. ada judul Subbab E yang tidak diawali `Kasus batas:` atau yang topik kembar antarbab,
  8. fokus identik dengan capaian, atau batas identik dengan salah satunya,
  9. ada fragmen terlarang: elipsis, `$`, `\\frac`, `\\sqrt`, pranala Markdown, CJK,
     atau angka bertitik desimal.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEKS = os.path.join(HERE, "INDEKS_B02_RANCANGAN_EKSEKUTOR.md")
KELUAR = os.path.join(HERE, "calc_b2.json")

PENANDA_TUNDA = "MENUNGGU PENGESAHAN AUDITOR"
MULAI = "=== MULAI INDEKS ==="
AKHIR = "=== AKHIR INDEKS ==="
FILE_TITLE = "Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi"
NOMOR_BUKU = 2
JUMLAH_BAB = 22          # JUMLAH_BAB_36_BUKU.md baris 12
SUBBAB_PER_BAB = 5       # 22 x 5 = 110 subbab = 1100 field
MIN_CHAR_INDEKS = 60
META_LABEL = ("Fokus", "Level", "Posisi dalam seri", "Prasyarat",
              "Jalur inti dan pengayaan", "Tujuan buku", "Cakupan", "Batas cakupan",
              "Hasil belajar", "Pola evaluasi")
BRIEF_LABEL = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
               "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
               "Kesalahan umum", "Keterkaitan")
HURUF = tuple(chr(65 + i) for i in range(SUBBAB_PER_BAB))
AWALAN_E = "Kasus batas:"
LARANGAN = ("\u2026", "...", "$", "\\frac", "\\sqrt", "](", "<b>", "<i>", "<br")
CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
DESIMAL_TITIK = re.compile(r"\d+\.\d+")


def baca_blok():
    s = open(INDEKS, encoding="utf-8").read()
    if PENANDA_TUNDA not in s:
        sys.exit(f"penanda {PENANDA_TUNDA!r} tidak ada pada {os.path.basename(INDEKS)}; "
                 "status rancangan wajib terbaca bersama blok ini")
    if MULAI not in s or AKHIR not in s:
        sys.exit(f"penanda blok tidak ditemukan pada {INDEKS}")
    isi = s.split(MULAI, 1)[1].split(AKHIR, 1)[0]
    baris = [x.strip() for x in isi.splitlines()]
    baris = [x for x in baris if x]
    gabung = "\n".join(baris)
    h = hashlib.sha256(gabung.encode()).hexdigest()
    return baris, h, len(gabung)


def urai(baris):
    judul_buku = None
    meta = {}
    bab = []
    kini = None
    for b in baris:
        if b.startswith("JUDUL BUKU:"):
            judul_buku = b.split(":", 1)[1].strip()
        elif b.startswith("META "):
            lab, isi = b[5:].split(":", 1)
            meta[lab.strip()] = isi.strip()
        elif b.startswith("BAB "):
            kini = {"number": int(b[4:].strip()), "title": "", "fokus": "",
                    "capaian": "", "batas": "", "subbab": []}
            bab.append(kini)
        elif kini is None:
            sys.exit(f"baris di luar bab sebelum BAB pertama: {b[:60]}")
        elif b.startswith("JUDUL:"):
            kini["title"] = b.split(":", 1)[1].strip()
        elif b.startswith("FOKUS:"):
            kini["fokus"] = b.split(":", 1)[1].strip()
        elif b.startswith("CAPAIAN:"):
            kini["capaian"] = b.split(":", 1)[1].strip()
        elif b.startswith("BATAS:"):
            kini["batas"] = b.split(":", 1)[1].strip()
        elif b.startswith("SUBBAB "):
            huruf, judul = b[7:].split(":", 1)
            kini["subbab"].append((huruf.strip(), judul.strip()))
        else:
            sys.exit(f"baris tidak dikenal: {b[:60]}")
    return judul_buku, meta, bab


def periksa(judul_buku, meta, bab):
    salah = []
    if not judul_buku:
        salah.append("JUDUL BUKU tidak ada")
    elif judul_buku != FILE_TITLE:
        salah.append(f"JUDUL BUKU {judul_buku!r} != judul berkas target {FILE_TITLE!r}")
    if list(meta.keys()) != list(META_LABEL):
        salah.append(f"label META {list(meta.keys())} != {list(META_LABEL)}")
    for lab, isi in meta.items():
        if len(isi) < MIN_CHAR_INDEKS and lab != "Level":
            salah.append(f"META {lab} hanya {len(isi)} karakter (<{MIN_CHAR_INDEKS})")
    if len(bab) != JUMLAH_BAB:
        salah.append(f"jumlah bab {len(bab)} != {JUMLAH_BAB}")

    judul_bab = {}
    topik_e = {}
    for i, c in enumerate(bab, 1):
        if c["number"] != i:
            salah.append(f"nomor bab {c['number']} tidak berurutan di posisi {i}")
        for w in ("title", "fokus", "capaian", "batas"):
            if not c[w].strip():
                salah.append(f"Bab {i} {w} kosong")
            elif w != "title" and len(c[w]) < MIN_CHAR_INDEKS:
                salah.append(f"Bab {i} {w} hanya {len(c[w])} karakter (<{MIN_CHAR_INDEKS})")
        if c["fokus"] == c["capaian"]:
            salah.append(f"Bab {i} fokus identik dengan capaian")
        if c["batas"] in (c["fokus"], c["capaian"]):
            salah.append(f"Bab {i} batas identik dengan fokus atau capaian")
        judul_bab.setdefault(c["title"], []).append(i)
        huruf = [h for h, _ in c["subbab"]]
        if huruf != list(HURUF):
            salah.append(f"Bab {i} huruf subbab {huruf} != {list(HURUF)}")
        dalam_bab = {}
        for h, j in c["subbab"]:
            if not j.strip():
                salah.append(f"Bab {i} Subbab {h} judulnya kosong")
            dalam_bab.setdefault(j, []).append(h)
            if h == "E":
                if not j.startswith(AWALAN_E):
                    salah.append(f"Bab {i} Subbab E tidak diawali {AWALAN_E!r}: {j[:40]}")
                else:
                    topik_e.setdefault(j[len(AWALAN_E):].strip(), []).append(i)
        for j, hs in dalam_bab.items():
            if len(hs) > 1:
                salah.append(f"Bab {i} judul subbab kembar pada {hs}: {j[:40]}")
    for j, ns in judul_bab.items():
        if len(ns) > 1:
            salah.append(f"judul bab kembar pada Bab {ns}: {j[:50]}")
    for t, ns in topik_e.items():
        if len(ns) > 1:
            salah.append(f"topik Subbab E kembar antarbab {ns}: {t[:50]}")

    for wadah in [list(meta.values())] + [[c[w] for w in ("title", "fokus", "capaian", "batas")]
                                          + [j for _, j in c["subbab"]] for c in bab]:
        for teks in wadah:
            for frag in LARANGAN:
                if frag in teks:
                    salah.append(f"fragmen terlarang {frag!r} pada: {teks[:50]}")
            if CJK.search(teks):
                salah.append(f"karakter CJK pada: {teks[:50]}")
            if DESIMAL_TITIK.search(teks):
                salah.append(f"angka bertitik desimal pada: {teks[:50]}")

    if salah:
        for x in salah:
            print(f"  [GAGAL] {x}")
        sys.exit(f"{len(salah)} kegagalan; calc_b2.json TIDAK ditulis")
    return len(topik_e)


def main():
    baris, h, panjang = baca_blok()
    judul_buku, meta, bab = urai(baris)
    n_topik_e = periksa(judul_buku, meta, bab)

    buku = {"number": NOMOR_BUKU, "title": judul_buku,
            "meta": {k: meta[k] for k in META_LABEL}, "bab": []}
    for c in bab:
        buku["bab"].append({
            "number": c["number"], "title": c["title"], "fokus": c["fokus"],
            "capaian": c["capaian"], "batas": c["batas"], "catatan": "",
            "subbab": [{"title": j, "catatan": "",
                        "brief": {lab: "" for lab in BRIEF_LABEL}}
                       for _, j in c["subbab"]],
        })
    spec = {"file_title": FILE_TITLE, "books": [buku]}
    json.dump(spec, open(KELUAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    n_sub = sum(len(c["subbab"]) for c in buku["bab"])
    n_field = sum(len(s["brief"]) for c in buku["bab"] for s in c["subbab"])
    print("=" * 74)
    print("BANGUN SPEC BUKU 02 - RANCANGAN EKSEKUTOR, MENUNGGU PENGESAHAN AUDITOR")
    print("=" * 74)
    print(f"sha256 blok indeks : {h}")
    print(f"baris isi          : {len(baris)}   ({panjang} karakter)")
    print(f"judul buku         : {judul_buku}")
    print(f"label META         : {len(buku['meta'])}")
    print(f"bab                : {len(buku['bab'])}   (harus {JUMLAH_BAB})")
    print(f"subbab             : {n_sub}   (harus {JUMLAH_BAB * SUBBAB_PER_BAB})")
    print(f"field Brief        : {n_field}   (harus {JUMLAH_BAB * SUBBAB_PER_BAB * 10})")
    print(f"topik Subbab E unik: {n_topik_e}   (harus {JUMLAH_BAB})")
    print(f"calc_b2.json ditulis: {os.path.getsize(KELUAR)} byte")


if __name__ == "__main__":
    main()
