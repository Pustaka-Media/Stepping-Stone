#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cek_field_b04.py - penegak mutu tingkat field untuk Buku 04 tanpa calc_b4.json.

Dipakai: python3 cek_field_b02.py

Maksudnya sama dengan cek_field_b03.py: menguji naskah Brief langsung dari berkas
sumber `b04_brief_*.py` sebelum naskah itu disuntikkan ke spec, supaya sebuah galat
tidak pernah sampai masuk ke calc_b2.json.

Ambang dan pola regex disalin apa adanya dari cek_field_b03.py baris 34 sampai 56
(MIN_CHAR, MIN_PERSAMAAN, MIN_BUTIR, MIN_UNIK, RELASI, PENANDA_LANGKAH, KECUALI_Q8A,
DELEGASI, SELF_BAB, SELF_SUB, CROSS, FUNGSI, BERLAKU, LARANGAN_FRAG, CJK,
DESIMAL_TITIK). cek_field_b03.py TIDAK disunting sama sekali, karena berkas itu
sudah ter-commit dan angka temuannya menjadi baseline laporan beberapa ronde.

DUA BEDA DARI cek_field_b03.py:

1.  Kolam pembanding keunikan klausul adalah Buku 01 DAN Buku 03 sekaligus, bukan
    Buku 01 saja. Ketiganya berada dalam satu kluster dan satu katalog Calculus, dan
    `validate.py` menguji duplikasi kalimat Brief pada seluruh isi satu berkas, jadi
    sebuah klausul Buku 04 yang menyalin klausul Buku 03 harus tertangkap di sini
    lebih dulu, bukan sesudah ketiga buku digabung.
2.  Sumber naskahnya `b04_brief_*.py`.

Yang TIDAK diperiksa skrip ini, sama seperti versi Buku 03: Q8f (judul Subbab E) dan
Q8g (bab sintesis) karena keduanya membutuhkan struktur spec; R1 sampai R4 dan Q12
karena keduanya tugas cek_sendiri.py. Skrip ini juga tidak memeriksa field `catatan`,
sehingga Catatan subbab Buku 04 diuji oleh bangun_catatan_subbab.py dan validate.py.

Keluaran: laporan per kelas temuan + kode keluar 0 bila bersih, 1 bila ada temuan.
"""
import glob
import importlib.util
import json
import os
import re
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
B1 = os.path.join(HERE, "calc_b1.json")
B2 = os.path.join(HERE, "calc_b2.json")
B3 = os.path.join(HERE, "calc_b3.json")

MIN_CHAR = 60
MIN_PERSAMAAN = 90
MIN_BUTIR = 25
MIN_UNIK = 30
RELASI = ("=", "≤", "≥", "∈", "⊂", "≠")
PENANDA_LANGKAH = ("pertama", "lalu", "kemudian", "selanjutnya", "substitusikan",
                   "kalikan", "bagilah", "kurangkan", "tambahkan", "faktorkan",
                   "rasionalkan", "nyatakan", "uraikan", "sederhanakan", "uji",
                   "simpulkan")
KECUALI_Q8A = ("Persamaan atau metode",)
DELEGASI = re.compile(r"tidak dibahas di sini karena tuntas di:|tidak ada materi yang didelegasikan")
SELF_BAB = re.compile(r"Bab (\d+) buku ini(?:, Subbab ([A-Z]))?")
SELF_SUB = re.compile(r"Subbab ([A-Z]) di bab ini")
CROSS = re.compile(r"Buku (\d+) Bab (\d+)(?:, Subbab ([A-Z]))?")
FUNGSI = re.compile(r"[A-Za-z]\(")
BERLAKU = re.compile(r"domain|untuk|dengan syarat|berlaku|pada selang|pada interval")
LARANGAN_FRAG = ("…", "...", "$", "\\", "](", "<b>", "<i>", "<br")
CJK = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
DESIMAL_TITIK = re.compile(r"\d+\.\d+")


def muat_brief():
    gabung = OrderedDict()
    for p in sorted(glob.glob(os.path.join(HERE, "b04_brief_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for nb, sm in mod.BRIEF.items():
            gabung.setdefault(nb, OrderedDict())
            for huruf in sorted(sm):
                gabung[nb][huruf] = sm[huruf]
    return gabung


def klausul(teks):
    """Pecah seperti kalimat() pada rules.py: pada titik dan titik koma."""
    bagian, buf = [], ""
    for ch in teks:
        buf += ch
        if ch in ".;":
            bagian.append(buf.strip())
            buf = ""
    if buf.strip():
        bagian.append(buf.strip())
    return [b for b in bagian if len(b) > MIN_UNIK]


def serap(jalur, k):
    b = json.load(open(jalur, encoding="utf-8"))["books"][0]
    nb = f"Buku {b['number']:02d}"
    for c in b["bab"]:
        for x in c["subbab"]:
            for lab, v in x["brief"].items():
                for kl in klausul(v):
                    k.setdefault(kl, f"{nb} Bab {c['number']}")
        for w in ("fokus", "capaian", "batas"):
            for kl in klausul(c.get(w, "")):
                k.setdefault(kl, f"{nb} Bab {c['number']} tingkat bab")
    for lab, v in b.get("meta", {}).items():
        for kl in klausul(v):
            k.setdefault(kl, f"{nb} META")
    return nb


def muat_pembanding():
    hilang = [os.path.basename(p) for p in (B1, B2, B3) if not os.path.exists(p)]
    if hilang:
        return {}, f"{', '.join(hilang)} tidak ada; uji keunikan lintas buku dilewati"
    k = {}
    for jalur in (B1, B2, B3):
        serap(jalur, k)
    return k, None


def main():
    try:
        brief = muat_brief()
    except Exception as e:
        print(f"MASUKAN TAK TERBACA: {e}")
        return 2
    k_luar, peringatan = muat_pembanding()

    temuan = OrderedDict()

    def catat(kelas, lokasi, pesan=""):
        temuan.setdefault(kelas, []).append(f"{lokasi}{(' | ' + pesan) if pesan else ''}")

    n_field = n_sub = 0
    lihat_lokal = {}
    for nb in sorted(brief):
        for huruf in sorted(brief[nb]):
            n_sub += 1
            f = brief[nb][huruf]
            lok = f"B{nb}/{huruf}"
            # --- Q8a panjang minimum
            for lab, v in f.items():
                n_field += 1
                if lab not in KECUALI_Q8A and len(v) < MIN_CHAR:
                    catat("Q8a field <60 karakter", lok, f"[{lab}] {len(v)} karakter")
            if len(f.get("Keterkaitan", "")) < MIN_CHAR:
                catat("Q8a Keterkaitan <60 karakter", lok)
            # --- Q8b persamaan: panjang, relasi atau notasi fungsi
            p = f.get("Persamaan atau metode", "")
            if len(p) < MIN_PERSAMAAN:
                catat("Q8b Persamaan <90 karakter", lok, f"{len(p)} karakter")
            if not (any(r in p for r in RELASI) or FUNGSI.search(p)):
                catat("Q8b tanpa relasi matematis", lok)
            # --- Q8c butir kesalahan umum
            butir = [b.strip() for b in f.get("Kesalahan umum", "").split(";") if b.strip()]
            if len(butir) < 2:
                catat("Q8c butir Kesalahan umum <2", lok, f"{len(butir)} butir")
            for i, b in enumerate(butir, 1):
                if len(b) < MIN_BUTIR:
                    catat("Q8c butir <25 karakter", lok, f"butir {i}: {len(b)} karakter")
            # --- Q8d dua contoh berangka
            c = f.get("Contoh penerapan", "")
            if not ("Contoh pertama" in c and "contoh kedua" in c):
                catat("Q8d dua contoh tidak lengkap", lok)
            if len(re.findall(r"\d", c)) < 2:
                catat("Q8d contoh berangka kurang", lok)
            # --- Q8e final: relasi atau penanda langkah
            nrel = sum(p.count(r) for r in ("=", "≤", "≥"))
            nlang = sum(1 for m in PENANDA_LANGKAH if m in p)
            if nrel < 3 and nlang < 3:
                catat("Q8e final: relasi <3 dan penanda langkah <3", lok,
                      f"relasi={nrel}, langkah={nlang}")
            # --- Q8i tepat dua rujukan di Keterkaitan
            k = f.get("Keterkaitan", "")
            internal = len(SELF_BAB.findall(k)) + len(SELF_SUB.findall(k))
            keluar = len(CROSS.findall(k))
            if internal + keluar != 2:
                catat("Q8i jumlah rujukan != 2", lok, f"internal={internal}, keluar={keluar}")
            if internal < 1:
                catat("Q8i tanpa rujukan internal sah", lok)
            if keluar < 1:
                catat("Q8i tanpa rujukan keluar", lok)
            # --- Q8j delegasi di Asumsi dan batas
            if not DELEGASI.search(f.get("Asumsi dan batas", "")):
                catat("Q8j tanpa kalimat delegasi", lok)
            # --- Q8k domain keberlakuan pada contoh
            if not BERLAKU.search(c):
                catat("Q8k contoh tanpa domain keberlakuan", lok)
            # --- larangan karakter
            for lab, v in f.items():
                for frag in LARANGAN_FRAG:
                    if frag in v:
                        catat("fragmen terlarang", lok, f"[{lab}] '{frag}'")
                if CJK.search(v):
                    catat("karakter CJK", lok, f"[{lab}]")
                if DESIMAL_TITIK.search(v):
                    catat("angka bertitik desimal", lok,
                          f"[{lab}] '{DESIMAL_TITIK.search(v).group(0)}'")
            # --- Q8h keunikan klausul
            for lab, v in f.items():
                for kl in klausul(v):
                    if kl in lihat_lokal and lihat_lokal[kl] != lok:
                        catat("Q8h klausul kembar di dalam Buku 04", lok,
                              f"kembar dengan {lihat_lokal[kl]}: '{kl[:48]}'")
                    else:
                        lihat_lokal.setdefault(kl, lok)
                    if kl in k_luar:
                        catat("Q8h klausul menyalin buku lain", lok,
                              f"sama dengan {k_luar[kl]}: '{kl[:48]}'")

    print("=" * 74)
    print("CEK FIELD B04 - penegak mutu tingkat field tanpa calc_b4.json")
    print("=" * 74)
    print(f"Subbab diperiksa : {n_sub} pada {len(brief)} bab")
    print(f"Field diperiksa  : {n_field}")
    print(f"Klausul >30 karakter yang diuji keunikannya : {len(lihat_lokal)}")
    print(f"Klausul Buku 01 + Buku 02 + Buku 03 sebagai pembanding : {len(k_luar)}")
    if peringatan:
        print(f"PERINGATAN: {peringatan}")
    if not n_field:
        print("\nBelum ada naskah b04_brief_*.py yang dapat diuji.")
        return 0

    if not temuan:
        print("\nBERSIH: tidak ada temuan.")
        return 0
    print(f"\nKelas temuan: {len(temuan)} | total butir: {sum(len(v) for v in temuan.values())}")
    for kelas, butir in temuan.items():
        print(f"\n[{kelas}] {len(butir)}")
        for b in butir[:12]:
            print("    -", b)
        if len(butir) > 12:
            print(f"    ... dan {len(butir) - 12} lainnya")
    print(f"\nRingkasan cek_field_b04: {sum(len(v) for v in temuan.values())} temuan "
          f"pada {len(temuan)} kelas")
    return 1


if __name__ == "__main__":
    sys.exit(main())
