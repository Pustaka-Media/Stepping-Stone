# -*- coding: utf-8 -*-
"""indeks_b03.py - inventaris indeks Buku 03: apa yang TERBUKTI dan apa yang HILANG.

Dipakai: python3 indeks_b03.py

MAKSUD BERKAS INI
    calc_b3.json hilang bersama scratch di luar repo pada 2026-10-15 dan tidak pernah
    di-commit. Pemeriksaan git log --all, git fsck --lost-found, dan git reflog semuanya
    kosong, jadi indeks Buku 03 tidak tersimpan di mana pun dalam repo.

    Berkas ini memisahkan secara tegas tiga golongan bahan, supaya tidak ada Agent yang
    mengira golongan kedua atau ketiga sudah terbukti:

    GOLONGAN 1  TERBUKTI DARI REPO   dapat diperiksa ulang dengan perintah yang disebut
    GOLONGAN 2  DARI MEMORI SESI     belum terverifikasi, dan untuk judul bab berupa GLOS
                                     atau ringkasan, BUKAN judul verbatim
    GOLONGAN 3  HILANG               harus diminta ulang kepada Auditor

    Bagian yang terbukti diekstrak langsung dari 300 field, sehingga berkas ini juga
    menguji apakah peta rujukan pada Golongan 2 cocok dengan field yang benar-benar ada.

    PENANDA = "PENDING_INDEKS_DARI_AUDITOR" adalah penanda yang sama yang dijaga oleh
    suntik.py: selama penanda itu ada pada sebuah baris indeks, suntikan ditolak.
"""
import glob
import importlib.util
import json
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
PENANDA = "PENDING_INDEKS_DARI_AUDITOR"

# ---------------------------------------------------------------- GOLONGAN 1: TERBUKTI
# Terbukti dari skema calc_b1.json:  python3 -c "json.load(...)['books'][0]['meta'].keys()"
# Urutan juga dikuatkan oleh META pada rules.py perkakas.
META_LABEL = ("Fokus", "Level", "Posisi dalam seri", "Prasyarat",
              "Jalur inti dan pengayaan", "Tujuan buku", "Cakupan", "Batas cakupan",
              "Hasil belajar", "Pola evaluasi")

# Terbukti dari docstring b03_brief_03.py, satu-satunya judul bab yang tertulis verbatim
# di dalam repo.
JUDUL_BAB_TERBUKTI = {
    3: "Limit satu sisi dan syarat keterbatasan limit",
}

# Terbukti dari kunci BRIEF pada tiga berkas brief: 30 subbab, masing-masing A sampai E.
HURUF_SUBBAB = ("A", "B", "C", "D", "E")

# Pola rujukan, disalin dari validate.py perkakas supaya hitungannya sebanding.
SELF_BAB = re.compile(r"Bab (\d+) buku ini(?:, Subbab ([A-Z]))?")
SELF_SUB = re.compile(r"Subbab ([A-Z]) di bab ini")
CROSS = re.compile(r"Buku (\d+) Bab (\d+)(?:, Subbab ([A-Z]))?")
BUKU_TELANJANG = re.compile(r"Buku (\d\d)(?!\d)(?! Bab)")
CROSS_HURUF_KECIL = re.compile(r"buku (\d\d)(?!\d)")

# ---------------------------------------------------------------- GOLONGAN 2: MEMORI
# GLOS, bukan judul verbatim. Ditulis dari ringkasan memori sesi dan HARUS diganti dengan
# judul asli dari Auditor sebelum dipakai membangun spec.
JUDUL_BAB_GLOS = {
    1: "Pengertian limit sebagai pendekatan terukur",
    2: "Definisi epsilon-delta",
    3: "Limit satu sisi",
    4: "Teknik pembuktian limit dan penolakannya",
    5: "Bentuk tak tentu 0/0",
    6: "Teorema apit dan batas geometris",
    7: "Limit trigonometri khusus",
    8: "Teorema nilai antara dan keberadaan akar",
    9: "Kekontinuan satu titik dan klasifikasi diskontinuitas",
    10: "Diskontinuitas loncat, fungsi sepotong, nilai mutlak",
    11: "Hukum aljabar limit dan limit komposisi",
    12: "Perilaku tak hingga dua arah",
    13: "Kekontinuan hasil operasi dan fungsi elementer",
    14: "Kriteria keberadaan limit melalui kemonotonan",
    15: "Bentuk berulang, bersarang, atau rekursif",
    16: "Teorema nilai ekstrem dan kekontinuan seragam",
    17: "Sintesis",
}

# Peta rujukan internal Bagian 3 §3.3, dari memori sesi. Belum terverifikasi terhadap
# indeks aslinya, tetapi DAPAT diuji silang terhadap field yang ada; lihat bandingkan().
PETA_RUJUKAN_MEMORI = {
    1: [2], 4: [6, 14], 5: [11], 6: [7, 8], 7: [13], 8: [9, 16], 9: [16, 13],
    10: [9, 12], 11: [5, 4], 12: [4], 13: [8, 3, 16], 15: [14],
}

# Anggaran R1 dari docstring b03_brief_04_06.py, dapat diuji silang terhadap field.
ANGGARAN_R1_MEMORI = {1: 2, 2: 1, 3: 2, 4: 3, 5: 2, 6: 3}

# ---------------------------------------------------------------- GOLONGAN 3: HILANG
HILANG = [
    "Baris indeks Fokus, Capaian, dan Batas untuk Bab 1 sampai 17 (51 baris).",
    "Judul 35 subbab Bab 1 sampai 7.",
    "Judul 50 subbab Bab 8 sampai 17.",
    "Judul bab verbatim untuk Bab 1, 2, dan 4 sampai 17; hanya Bab 3 yang tersisa.",
    "Judul buku verbatim Buku 03.",
    "Isi 10 label META Buku 03; hanya nama dan urutan labelnya yang terbukti.",
    "angka_acuan_b03.md asli §1 sampai §14, 278 baris.",
    "rehitung_b03.py asli dengan 116 pernyataan aritmetika.",
    "INSTRUKSI_AUDIT_6_LENSA_B03.md asli, 350 baris, sha256 08b7e4d787a313fb.",
    "Tiga laporan ronde yang sudah diserahkan.",
]


def muat_brief():
    gabung = OrderedDict()
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for nb, sm in mod.BRIEF.items():
            gabung.setdefault(nb, OrderedDict())
            for huruf in sorted(sm):
                gabung[nb][huruf] = sm[huruf]
    return gabung


def baca_rujukan(brief):
    """Hitung rujukan yang BENAR-BENAR ADA pada field, per bab."""
    hasil = OrderedDict()
    for nb, sm in brief.items():
        internal, sub_internal, lintas, telanjang = [], [], [], []
        for huruf, field in sm.items():
            for label, teks in field.items():
                for m in SELF_BAB.finditer(teks):
                    internal.append((huruf, label, int(m.group(1)), teks[
                        max(0, m.start() - 30):m.end() + 30].strip()))
                for m in SELF_SUB.finditer(teks):
                    sub_internal.append((huruf, label, m.group(1)))
                for m in CROSS.finditer(teks):
                    lintas.append((huruf, label, int(m.group(1)), int(m.group(2))))
                for m in BUKU_TELANJANG.finditer(teks):
                    telanjang.append((huruf, label, int(m.group(1))))
        hasil[nb] = {"internal": internal, "sub_internal": sub_internal,
                     "lintas": lintas, "telanjang": telanjang}
    return hasil


def bandingkan(ruj):
    """Uji silang Golongan 2 terhadap Golongan 1: cocokkan peta memori dengan field.

    GALAT METRIK YANG DIPERBAIKI DI SINI
        Versi pertama menghitung anggaran R1 sebagai len(set(bab tujuan maju)), yaitu
        jumlah bab berbeda. Anggaran R1 dihitung per KEMUNCULAN rujukan, sehingga Bab 4
        yang merujuk Bab 12 tiga kali terbaca memakai 1 dari 3 slot padahal memakai 3 dari
        3. Sekarang kemunculan dan bab berbeda dilaporkan terpisah.

    Peta §3.3 pada memori adalah peta milik BARIS INDEKS. Baris indeks itu hilang, jadi
    rujukan yang disebut peta tidak wajib muncul pada field Brief; selisih dua arah
    dilaporkan apa adanya dan tidak diputuskan sendiri di sini.
    """
    laporan = []
    for nb in sorted(ruj):
        kemunculan_maju = [t for _, _, t, _ in ruj[nb]["internal"] if t > nb]
        kemunculan_mundur = [t for _, _, t, _ in ruj[nb]["internal"] if t < nb]
        dengan_frasa = sum(1 for _, _, t, ctx in ruj[nb]["internal"]
                           if t > nb and "didefinisikan pada" in ctx)
        beda_maju = sorted(set(kemunculan_maju))
        beda_mundur = sorted(set(kemunculan_mundur))
        memori = sorted(PETA_RUJUKAN_MEMORI.get(nb, []))
        laporan.append({
            "bab": nb,
            "kemunculan_internal": len(kemunculan_maju) + len(kemunculan_mundur),
            "kemunculan_maju": len(kemunculan_maju),
            "maju_dengan_frasa": dengan_frasa,
            "bab_maju_berbeda": beda_maju,
            "bab_mundur_berbeda": beda_mundur,
            "subbab_internal": len(ruj[nb]["sub_internal"]),
            "peta_memori": memori,
            "memori_tak_di_field": sorted(set(memori) - set(beda_maju) - set(beda_mundur)),
            "field_tak_di_memori": sorted(
                (set(beda_maju) | set(beda_mundur)) - set(memori)),
            "anggaran_memori": ANGGARAN_R1_MEMORI.get(nb),
        })
    return laporan


def main():
    brief = muat_brief()
    ruj = baca_rujukan(brief)
    lap = bandingkan(ruj)

    print("=" * 76)
    print("INVENTARIS INDEKS BUKU 03")
    print("=" * 76)
    print("\nGOLONGAN 1 - TERBUKTI DARI REPO")
    print(f"  Label META dan urutannya : {len(META_LABEL)} label (dari calc_b1.json)")
    print(f"  Judul bab verbatim       : {len(JUDUL_BAB_TERBUKTI)} "
          f"(Bab {sorted(JUDUL_BAB_TERBUKTI)})")
    print(f"  Bab yang fieldnya ada    : {sorted(brief)} "
          f"({sum(len(v) for v in brief.values())} subbab)")
    print(f"  Huruf subbab             : {''.join(HURUF_SUBBAB)} pada setiap bab")

    print("\nGOLONGAN 2 - DARI MEMORI SESI, DIUJI SILANG TERHADAP FIELD")
    print(f"  Glos judul bab           : {len(JUDUL_BAB_GLOS)} (BUKAN verbatim)")
    print(f"  Peta rujukan §3.3        : {len(PETA_RUJUKAN_MEMORI)} bab")
    print("\n  Anggaran R1 per bab: kemunculan dihitung, bukan jumlah bab berbeda")
    print()
    print("  Bab | R1 maju (berfrasa) | Anggaran memori | Bab maju | Bab mundur | Subbab X | Melebihi 3?")
    print("  ----+--------------------+-----------------+----------+------------+----------+------------")
    for x in lap:
        lebih = "YA" if x["kemunculan_maju"] > 3 else "tidak"
        ang = x["anggaran_memori"] if x["anggaran_memori"] is not None else "-"
        print(f"  {x['bab']:>3} | {x['kemunculan_maju']:>2} ({x['maju_dengan_frasa']:>2})         | "
              f"{str(ang):>15} | {str(x['bab_maju_berbeda']):<8} | "
              f"{str(x['bab_mundur_berbeda']):<10} | {x['subbab_internal']:>8} | {lebih}")

    print("\n  Selisih peta §3.3 milik memori terhadap field Brief:")
    print("  Bab | Disebut peta tetapi tidak ada di field | Ada di field tetapi tidak disebut peta")
    print("  ----+-------------------------------------+--------------------------------------")
    for x in lap:
        if not x["peta_memori"] and not x["field_tak_di_memori"]:
            continue
        print(f"  {x['bab']:>3} | {str(x['memori_tak_di_field'] or '-'):<35} | "
              f"{str(x['field_tak_di_memori'] or '-')}")
    print("\n  Catatan: peta §3.3 adalah peta milik BARIS INDEKS, dan baris indeks itu")
    print("  hilang. Rujukan tingkat indeks tidak wajib muncul pada field Brief, jadi")
    print("  selisih di atas belum tentu cacat; ia baru dapat diputuskan setelah Auditor")
    print("  mengirim ulang indeksnya.")

    print("\n  Rujukan lintas buku yang benar-benar tertulis pada field:")
    semua = {}
    for nb in sorted(ruj):
        for _, _, bk, bb in ruj[nb]["lintas"]:
            semua.setdefault((bk, bb), []).append(nb)
    for (bk, bb) in sorted(semua):
        print(f"    Buku {bk:02d} Bab {bb:<3} dirujuk dari Bab {sorted(set(semua[(bk,bb)]))}")
    tel = {}
    for nb in sorted(ruj):
        for _, _, bk in ruj[nb]["telanjang"]:
            tel.setdefault(bk, []).append(nb)
    if tel:
        print("  Delegasi tingkat buku tanpa nomor bab:")
        for bk in sorted(tel):
            print(f"    Buku {bk} dirujuk dari Bab {sorted(set(tel[bk]))}")

    print("\nGOLONGAN 3 - HILANG, HARUS DIMINTA ULANG KEPADA AUDITOR")
    for i, h in enumerate(HILANG, 1):
        print(f"  {i:>2}. {h}")

    json.dump({"terbukti": {"meta_label": list(META_LABEL),
                            "judul_bab": JUDUL_BAB_TERBUKTI,
                            "bab_dengan_field": sorted(brief)},
               "memori": {"glos_judul_bab": JUDUL_BAB_GLOS,
                          "peta_rujukan": {str(k): v for k, v in PETA_RUJUKAN_MEMORI.items()},
                          "anggaran_r1": ANGGARAN_R1_MEMORI},
               "uji_silang": lap,
               "hilang": HILANG},
              open(os.path.join(HERE, "indeks_b03_inventaris.json"), "w",
                   encoding="utf-8"), ensure_ascii=False, indent=2)
    print("\nindeks_b03_inventaris.json ditulis")
    lebih = [x["bab"] for x in lap if x["kemunculan_maju"] > 3]
    tanpa = [x["bab"] for x in lap
             if x["kemunculan_maju"] and x["maju_dengan_frasa"] != x["kemunculan_maju"]]
    if lebih:
        print(f"PERHATIAN: Bab {lebih} memakai lebih dari tiga rujukan internal maju")
    if tanpa:
        print(f"PERHATIAN: Bab {tanpa} punya rujukan maju tanpa frasa 'didefinisikan pada'")
    if not lebih and not tanpa:
        print("R1 pada 300 field Bab 1-6: tidak ada bab yang melebihi tiga rujukan maju, "
              "dan seluruh rujukan maju memakai frasa 'didefinisikan pada'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
