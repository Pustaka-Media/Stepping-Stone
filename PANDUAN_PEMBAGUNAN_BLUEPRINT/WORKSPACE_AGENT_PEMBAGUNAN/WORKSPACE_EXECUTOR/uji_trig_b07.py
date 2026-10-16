# -*- coding: utf-8 -*-
"""uji_trig_b07.py - penghitung ulang angka trigonometri pada field Brief Buku 03 Bab 7.

Dipakai: python3 uji_trig_b07.py
Kode keluar: 0 = seluruh pernyataan cocok; 1 = ada yang meleset atau tidak tertulis.

MENGAPA BERKAS INI ADA (cakupan jujur)
    rehitung_b03.py hanya menguji ruas yang polanya dapat diturunkan mesin dari teks field,
    yaitu selang dari sebuah pusat dan sebuah lebar, serta kebalikan 1/x. Bab 7 tidak memuat
    delta maupun epsilon, sehingga TIDAK ADA angka Bab 7 yang terjangkau rehitung_b03.py.
    Membiarkan celah itu berarti 50 field baru lolos tanpa satu pun angkanya dihitung ulang.
    Berkas ini menutup celah itu khusus untuk Bab 7 dengan menghitung ulang setiap nilai
    trigonometri langsung dari math.sin, math.cos, math.tan, dan math.pi.

CARA UJI (dua arah, bukan satu arah)
    Setiap baris menyatakan: nilai yang dihitung dari rumus, jumlah desimal yang tertulis
    pada field, dan field tempat angka itu harus muncul. Skrip menghitung ulang nilainya,
    membulatkannya ke jumlah desimal yang benar-benar tertulis, lalu mencari string itu
    di dalam field yang disebut. Jadi yang diuji bukan hanya "angkanya benar", melainkan
    "angka yang benar itu yang benar-benar tertulis di field itu". Bila sebuah angka pada
    field disunting tanpa menghitung ulang, skrip ini gagal.

    Pembulatan memakai ROUND_HALF_UP agar cocok dengan kuantum() pada rehitung_b03.py.

CAKUPAN yang DICETAK: jumlah pernyataan yang diuji dan jumlah kejadian angka pada Bab 7,
supaya tidak ada yang membacanya sebagai "seluruh angka Buku 03 sudah diuji".
"""
import importlib.util
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from math import sin, cos, tan, pi

HERE = os.path.dirname(os.path.abspath(__file__))
SUMBER = os.path.join(HERE, "b03_brief_07.py")
ANGKA = re.compile(r"-?\d+(?:,\d+)?")


def fmt(nilai, ndes):
    """Bulatkan ke ndes desimal lalu tulis dengan koma desimal, seperti pada field."""
    q = Decimal(1).scaleb(-ndes) if ndes else Decimal(1)
    d = Decimal(repr(float(nilai))).quantize(q, rounding=ROUND_HALF_UP)
    return str(d).replace(".", ",")


# (subbab, label, rumus sebagai teks, nilai dihitung, desimal tertulis)
# Nilai dihitung ditulis sebagai lambda agar benar-benar dievaluasi ulang di sini.
UJI = [
    # --- Subbab A: bentuk baku pertama dari teorema apit
    ("A", "Persamaan atau metode", "cos(0,05)", lambda: cos(0.05), 8),
    ("A", "Persamaan atau metode", "sin(0,05)/0,05", lambda: sin(0.05) / 0.05, 8),
    ("A", "Contoh penerapan", "cos(0,05)", lambda: cos(0.05), 8),
    ("A", "Contoh penerapan", "sin(0,05)/0,05", lambda: sin(0.05) / 0.05, 8),
    ("A", "Contoh penerapan", "1 − cos(0,05), yaitu jarak kedua ujung penjepit",
     lambda: 1 - cos(0.05), 8),
    ("A", "Contoh penerapan", "sin(−0,2)/(−0,2)", lambda: sin(-0.2) / (-0.2), 8),
    ("A", "Contoh penerapan", "sin(0,2)/0,2, pembanding kegenapan",
     lambda: sin(0.2) / 0.2, 8),

    # --- Subbab B: limit kosinus dan selisih satu kurang kosinus
    ("B", "Persamaan atau metode", "(1 − cos(0,1))/0,1²",
     lambda: (1 - cos(0.1)) / 0.1 ** 2, 8),
    ("B", "Contoh penerapan", "(1 − cos(0,1))/0,1²",
     lambda: (1 - cos(0.1)) / 0.1 ** 2, 8),
    ("B", "Contoh penerapan", "1/2 − (1 − cos(0,1))/0,1², yaitu jarak ke 1/2",
     lambda: 0.5 - (1 - cos(0.1)) / 0.1 ** 2, 8),
    ("B", "Contoh penerapan", "(1 − cos(0,02))/0,02²",
     lambda: (1 - cos(0.02)) / 0.02 ** 2, 8),

    # --- Subbab C: limit tangen dan titik luar domain
    ("C", "Persamaan atau metode", "sin(0,05)/0,05", lambda: sin(0.05) / 0.05, 8),
    ("C", "Persamaan atau metode", "1/cos(0,05)", lambda: 1 / cos(0.05), 8),
    ("C", "Persamaan atau metode", "tan(0,05)/0,05, hasil kali kedua faktor",
     lambda: tan(0.05) / 0.05, 8),
    ("C", "Contoh penerapan", "tan(0,05)", lambda: tan(0.05), 8),
    ("C", "Contoh penerapan", "tan(0,05)/0,05", lambda: tan(0.05) / 0.05, 8),
    ("C", "Contoh penerapan", "π/2", lambda: pi / 2, 8),
    ("C", "Contoh penerapan", "tan(1,57), nilai dekat titik luar domain",
     lambda: tan(1.57), 4),

    # --- Subbab D: penyesuaian argumen dan koefisien
    ("D", "Persamaan atau metode", "sin(3·0,1)/(2·0,1)", lambda: sin(0.3) / 0.2, 8),
    ("D", "Persamaan atau metode", "3/2, nilai tujuan bentuk itu", lambda: 3 / 2, 1),
    ("D", "Contoh penerapan", "(1 − cos(4·0,05))/0,05²",
     lambda: (1 - cos(0.2)) / 0.05 ** 2, 8),
    ("D", "Contoh penerapan", "sin(0,1 derajat)/0,1 = sin(0,1·π/180)/0,1",
     lambda: sin(0.1 * pi / 180) / 0.1, 8),
    ("D", "Contoh penerapan", "π/180, nilai tujuan pada satuan derajat",
     lambda: pi / 180, 8),

    # --- Subbab E: fungsi sinc dan nilai yang harus didefinisikan ulang
    ("E", "Persamaan atau metode", "sin(0,2)/0,2", lambda: sin(0.2) / 0.2, 8),
    ("E", "Persamaan atau metode", "1 − sin(0,2)/0,2, yaitu galat terhadap nilai pengganti",
     lambda: 1 - sin(0.2) / 0.2, 8),
    ("E", "Persamaan atau metode", "1 − sin(0,02)/0,02", lambda: 1 - sin(0.02) / 0.02, 8),
    ("E", "Contoh penerapan", "sin(0,02)/0,02", lambda: sin(0.02) / 0.02, 8),
    ("E", "Contoh penerapan", "1 − sin(0,02)/0,02", lambda: 1 - sin(0.02) / 0.02, 8),
    ("E", "Contoh penerapan", "π", lambda: pi, 8),
]

# Identitas yang diklaim pada field tetapi tidak menghasilkan angka tertulis, sehingga
# diuji sebagai kesamaan numerik pada beberapa masukan, bukan sebagai pencarian string.
# Toleransi 1e-12 cukup ketat untuk menandakan kesamaan identitas, bukan kebetulan.
IDENTITAS = [
    ("B", "Notasi", "1 − cos x = 2 sin²(x/2)",
     lambda x: 1 - cos(x), lambda x: 2 * sin(x / 2) ** 2, (0.1, 0.02, 0.5, 1.0)),
    ("C", "Notasi", "tan x = sin x / cos x",
     lambda x: tan(x), lambda x: sin(x) / cos(x), (0.05, 0.3, 1.0)),
    ("C", "Persamaan atau metode", "tan x / x = (sin x / x)(1 / cos x)",
     lambda x: tan(x) / x, lambda x: (sin(x) / x) * (1 / cos(x)), (0.05, 0.3)),
    ("A", "Notasi", "sin(−x)/(−x) = sin x / x, yaitu kegenapan fungsinya",
     lambda x: sin(-x) / (-x), lambda x: sin(x) / x, (0.2, 0.05, 1.0)),
    ("D", "Notasi", "sin kx / x = k sin u / u dengan u = kx",
     lambda x: sin(3 * x) / x, lambda x: 3 * sin(3 * x) / (3 * x), (0.1, 0.05)),
]

TOL = 1e-12


def main():
    if not os.path.exists(SUMBER):
        print(f"MASUKAN TIDAK ADA: {SUMBER}")
        return 2
    util = importlib.util.spec_from_file_location("b03_brief_07", SUMBER)
    mod = importlib.util.module_from_spec(util)
    util.loader.exec_module(mod)
    field = mod.BRIEF[7]

    diuji = meleset = tak_tulis = 0
    rincian = []
    for huruf, label, rumus, hitung, ndes in UJI:
        teks = field[huruf].get(label, "")
        if not teks:
            meleset += 1
            rincian.append(f"  MELESET   B7/{huruf} [{label}] field kosong untuk {rumus}")
            continue
        harapan = fmt(hitung(), ndes)
        diuji += 1
        if harapan not in teks:
            # Bedakan dua sebab: angkanya tidak tertulis sama sekali, atau tertulis beda.
            tak_tulis += 1
            rincian.append(f"  TIDAK TERTULIS  B7/{huruf} [{label}] {rumus} = {harapan} "
                           f"({ndes} desimal) tidak ditemukan pada field")

    n_angka = sum(len(ANGKA.findall(v)) for h in field.values() for v in h.values())

    n_id = gagal_id = 0
    for huruf, label, nama, kiri, kanan, masukan in IDENTITAS:
        for x in masukan:
            n_id += 1
            a, b = kiri(x), kanan(x)
            if abs(a - b) > TOL:
                gagal_id += 1
                rincian.append(f"  MELESET   B7/{huruf} [{label}] identitas {nama} gagal pada "
                               f"x = {x}: ruas kiri {a} ruas kanan {b}")

    print("=" * 74)
    print("UJI TRIG B07 - penghitung ulang angka trigonometri field Bab 7")
    print("=" * 74)
    print(f"Field diperiksa            : 5 subbab pada 1 bab (Buku 03 Bab 7)")
    print(f"Kejadian angka di Bab 7    : {n_angka}")
    print(f"Pernyataan dihitung ulang  : {diuji}")
    print(f"  cocok dan tertulis       : {diuji - tak_tulis}")
    print(f"  tidak tertulis pada field: {tak_tulis}")
    print(f"Identitas diuji            : {n_id} kesamaan pada {len(IDENTITAS)} identitas")
    print(f"  identitas gagal          : {gagal_id}")
    print(f"Cakupan                    : {diuji + n_id} pernyataan dari {n_angka} kejadian angka")
    for r in rincian:
        print(r)
    print(f"\nTotal {diuji} angka dan {n_id} kesamaan identitas direhitung | "
          f"meleset: {meleset + gagal_id} | tidak tertulis: {tak_tulis}")
    if meleset or tak_tulis or gagal_id:
        print("PUTUSAN: ADA YANG MELESET")
        return 1
    print("PUTUSAN: BERSIH")
    return 0


if __name__ == "__main__":
    sys.exit(main())
