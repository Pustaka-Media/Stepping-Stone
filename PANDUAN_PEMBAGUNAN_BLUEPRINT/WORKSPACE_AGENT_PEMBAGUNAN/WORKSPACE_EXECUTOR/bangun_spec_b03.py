# -*- coding: utf-8 -*-
"""bangun_spec_b03.py - membangun calc_b3.json dari blok indeks penetapan ulang Auditor.

Dipakai: python3 bangun_spec_b03.py

Sumber: INDEKS_B03_PENETAPAN_ULANG_2.md, baris di antara `=== MULAI INDEKS ===` dan
`=== AKHIR INDEKS ===`. Keaslian blok sudah diverifikasi terhadap sha256 yang disebut
Auditor (3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30) sebelum
berkas ini dijalankan.

Struktur spec disalin dari calc_b1.json agar `validate`, `run`, dan `cek_sendiri.py`
membaca bentuk yang sama: {"file_title", "books":[{"number","title","meta","bab":[...]}]}.

Skrip ini menolak menulis bila:
  1. sha256 blok tidak cocok dengan yang ditetapkan Auditor, atau
  2. jumlah bab, subbab, label META, atau label Brief tidak persis seperti yang diwajibkan,
     atau
  3. ada baris indeks yang panjangnya di bawah 60 karakter (ambang cek_sendiri.py).
Dengan begitu tidak mungkin ada spec setengah jadi atau hasil karangan yang terbentuk.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEKS = os.path.join(HERE, "INDEKS_B03_PENETAPAN_ULANG_2.md")
KELUAR = os.path.join(HERE, "calc_b3.json")

SHA256_AMAN = "3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30"
MULAI = "=== MULAI INDEKS ==="
AKHIR = "=== AKHIR INDEKS ==="
# Operator menetapkan 2026-10-16 bahwa keluaran Buku 03 diarahkan ke berkas per-buku
# dari struktur katalog baru di main, yaitu Calculus/01. Fondasi dan Kalkulus Diferensial/
# Blueprint Buku 03.md, bukan lagi ke Calculus.md monolitik. Karena itu file_title spec
# disamakan dengan judul bukunya: pipeline.run memakai file_title hanya ketika berkas
# target belum ada, dan bila target itu kelak harus dibuat ulang maka H1 yang benar
# adalah judul buku, bukan judul katalog. Judulnya dibaca dari baris JUDUL BUKU pada
# blok indeks, jadi sama dengan yang dipasang siapkan_target_b03.py pada berkas target.
FILE_TITLE = "Limit dan Kekontinuan"

# KOREKSI_P1 - substitusi tercatat atas teks yang berasal dari blok indeks Auditor.
#
# Berkas INDEKS_B03_PENETAPAN_ULANG_2.md adalah penetapan Auditor dan TIDAK disunting
# di sini: sha256 bloknya (SHA256_AMAN) diverifikasi apa adanya sebelum spec ditulis.
# Auditor sendiri menyatakan baris 43 indeks itu keliru (lihat T1-1 laporan audit enam
# lensa ronde 12 dan RALAT_DAN_KAIDAH_AUDITOR_R12.md bagian 1 butir 2: "berkas
# Trigonometri Buku 04 sampai Buku 07" bukan trigonometri dalam katalog Calculus,
# melainkan turunan, penerapan turunan, dan asimtot) dan menahan perbaikannya sampai
# Operator memutus perkara P-1. Operator memutus 2026-10-17: OPSI A, pemilik yang benar
# `Buku 01 Bab 15 sampai Bab 16` (terverifikasi dari calc_b1.json).
#
# Karena putusan itu mengubah isi spec tetapi tidak boleh mengubah berkas indeks,
# koreksinya diterapkan di sini sebagai substitusi yang dicatat dan dijaga: setiap
# pasangan wajib cocok tepat satu kali, dan bila tidak, skrip berhenti tanpa menulis.
# Bentuk (lokasi, teks lama, teks baru); lokasi = "META <label>" atau "<nomor bab> batas".
KOREKSI_P1 = [
    ("META Batas cakupan",
     "pembuktian menyeluruh identitas trigonometri di berkas Trigonometri Buku 04 sampai Buku 07",
     "penurunan identitas trigonometri kerja kalkulus di Buku 01 Bab 15 sampai Bab 16"),
    ("7 batas",
     "Identitas trigonometri tidak diturunkan di sini karena pembuktiannya tuntas di: "
     "berkas Trigonometri Buku 04 sampai Buku 07",
     "Identitas trigonometri tidak diturunkan di sini karena penurunannya tuntas di: "
     "Buku 01 Bab 15 sampai Bab 16"),
]


def terapkan_koreksi_p1(meta, bab):
    """Terapkan KOREKSI_P1 pada hasil urai blok indeks. Gagal keras bila anchor tidak tunggal."""
    for lokasi, lama, baru in KOREKSI_P1:
        if lokasi.startswith("META "):
            label = lokasi.split(" ", 1)[1]
            if label not in meta:
                sys.exit(f"KOREKSI_P1 {lokasi}: label META tidak ada; calc_b3.json tidak ditulis")
            if meta[label].count(lama) != 1 and meta[label].count(baru) < 1:
                sys.exit(f"KOREKSI_P1 {lokasi}: teks sasaran ditemukan "
                         f"{meta[label].count(lama)} kali (harus 1); calc_b3.json tidak ditulis")
            if meta[label].count(lama) == 1:
                meta[label] = meta[label].replace(lama, baru, 1)
                print(f"  [KOREKSI P-1] {lokasi}: alamat lama diganti pemilik terverifikasi")
        else:
            nomor, w = lokasi.split()
            sasaran = next((c for c in bab if c["number"] == int(nomor)), None)
            if sasaran is None:
                sys.exit(f"KOREKSI_P1 {lokasi}: bab tidak ada; calc_b3.json tidak ditulis")
            if sasaran[w].count(lama) != 1 and sasaran[w].count(baru) < 1:
                sys.exit(f"KOREKSI_P1 {lokasi}: teks sasaran ditemukan "
                         f"{sasaran[w].count(lama)} kali (harus 1); calc_b3.json tidak ditulis")
            if sasaran[w].count(lama) == 1:
                sasaran[w] = sasaran[w].replace(lama, baru, 1)
                print(f"  [KOREKSI P-1] Bab {nomor} {w}: alamat lama diganti pemilik terverifikasi")
NOMOR_BUKU = 3
JUMLAH_BAB = 17
SUBBAB_PER_BAB = 5
MIN_CHAR_INDEKS = 60
META_LABEL = ("Fokus", "Level", "Posisi dalam seri", "Prasyarat",
              "Jalur inti dan pengayaan", "Tujuan buku", "Cakupan", "Batas cakupan",
              "Hasil belajar", "Pola evaluasi")
BRIEF_LABEL = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
               "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
               "Kesalahan umum", "Keterkaitan")
HURUF = tuple(chr(65 + i) for i in range(SUBBAB_PER_BAB))


def baca_blok():
    s = open(INDEKS, encoding="utf-8").read()
    if MULAI not in s or AKHIR not in s:
        sys.exit(f"penanda blok tidak ditemukan pada {INDEKS}")
    isi = s.split(MULAI, 1)[1].split(AKHIR, 1)[0]
    baris = [x.strip() for x in isi.splitlines()]
    baris = [x for x in baris if x]
    gabung = "\n".join(baris)
    h = hashlib.sha256(gabung.encode()).hexdigest()
    if h != SHA256_AMAN:
        sys.exit(f"sha256 blok {h} tidak cocok dengan {SHA256_AMAN}; berkas di git yang menang")
    if len(baris) != 181 or len(gabung) != 24198:
        sys.exit(f"blok {len(baris)} baris / {len(gabung)} karakter, seharusnya 181 / 24198")
    return baris, h


def urai(baris):
    judul_buku = None
    meta = {}
    bab = []
    kini = None
    for b in baris:
        if b.startswith("JUDUL BUKU:"):
            judul_buku = b.split(":", 1)[1].strip()
        elif b.startswith("META "):
            sisa = b[5:]
            lab, isi = sisa.split(":", 1)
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
    if list(meta.keys()) != list(META_LABEL):
        salah.append(f"label META {list(meta.keys())} != {list(META_LABEL)}")
    if len(bab) != JUMLAH_BAB:
        salah.append(f"jumlah bab {len(bab)} != {JUMLAH_BAB}")
    for i, c in enumerate(bab, 1):
        if c["number"] != i:
            salah.append(f"nomor bab {c['number']} tidak berurutan di posisi {i}")
        for w in ("title", "fokus", "capaian", "batas"):
            if not c[w].strip():
                salah.append(f"Bab {i} {w} kosong")
            elif w != "title" and len(c[w]) < MIN_CHAR_INDEKS:
                salah.append(f"Bab {i} {w} hanya {len(c[w])} karakter (<{MIN_CHAR_INDEKS})")
        huruf = [h for h, _ in c["subbab"]]
        if huruf != list(HURUF):
            salah.append(f"Bab {i} huruf subbab {huruf} != {list(HURUF)}")
        for h, j in c["subbab"]:
            if not j.strip():
                salah.append(f"Bab {i} Subbab {h} judulnya kosong")
    if salah:
        for x in salah:
            print(f"  [GAGAL] {x}")
        sys.exit(f"{len(salah)} kegagalan; calc_b3.json TIDAK ditulis")


def main():
    baris, h = baca_blok()
    judul_buku, meta, bab = urai(baris)
    terapkan_koreksi_p1(meta, bab)
    periksa(judul_buku, meta, bab)

    buku = {"number": NOMOR_BUKU, "title": judul_buku,
            "meta": {k: meta[k] for k in META_LABEL}, "bab": []}
    for c in bab:
        buku["bab"].append({
            "number": c["number"], "title": c["title"], "fokus": c["fokus"],
            "capaian": c["capaian"], "batas": c["batas"],
            "subbab": [{"title": j, "brief": {lab: "" for lab in BRIEF_LABEL}}
                       for _, j in c["subbab"]],
        })
    spec = {"file_title": FILE_TITLE, "books": [buku]}
    json.dump(spec, open(KELUAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    n_sub = sum(len(c["subbab"]) for c in buku["bab"])
    n_field = sum(len(s["brief"]) for c in buku["bab"] for s in c["subbab"])
    print(f"sha256 blok indeks : {h}")
    print(f"baris isi          : {len(baris)}")
    print(f"judul buku         : {judul_buku}")
    print(f"label META         : {len(buku['meta'])}")
    print(f"bab                : {len(buku['bab'])}")
    print(f"subbab             : {n_sub}   (harus {JUMLAH_BAB * SUBBAB_PER_BAB})")
    print(f"field Brief        : {n_field}   (harus {JUMLAH_BAB * SUBBAB_PER_BAB * 10})")
    print(f"calc_b3.json ditulis: {os.path.getsize(KELUAR)} byte")


if __name__ == "__main__":
    main()
