# -*- coding: utf-8 -*-
"""buku33.py — Spesifikasi isi Blueprint Buku 33."""

from _umum import bab_batas as bab
from bab33.bab33_c01 import BAB as C01
from bab33.bab33_c02 import BAB as C02
from bab33.bab33_c03 import BAB as C03
from bab33.bab33_c04 import BAB as C04
from bab33.bab33_c05 import BAB as C05
from bab33.bab33_c06 import BAB as C06
from bab33.bab33_c07 import BAB as C07
from bab33.bab33_c08 import BAB as C08
from bab33.bab33_c09 import BAB as C09
from bab33.bab33_c10 import BAB as C10
from bab33.bab33_c11 import BAB as C11
from bab33.bab33_c12 import BAB as C12
from bab33.bab33_c13 import BAB as C13
from bab33.bab33_c14 import BAB as C14
from bab33.bab33_c15 import BAB as C15
from bab33.bab33_c16 import BAB as C16
from bab33.bab33_c17 import BAB as C17
from bab33.bab33_c18 import BAB as C18
from bab33.bab33_c19 import BAB as C19
from bab33.bab33_c20 import BAB as C20
from bab33.bab33_c21 import BAB as C21
from bab33.bab33_c22 import BAB as C22

BUKU = {
    "nomor": "33",
    "judul": "Aproksimasi Numerik dalam Kalkulus",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: metode numerik untuk akar, turunan, integral, dan PDB orde satu beserta analisis galat, pemilihan langkah, "
        "dan verifikasi hasil; metode Newton-Raphson dibahas sebagai satu di antara metode akar pada bab awal lalu "
        "pengembangannya menjadi milik Buku 08, deret sebagai aproksimasi fungsi menjadi milik Buku 32, dan implementasi "
        "komputer menjadi milik cabang Ilmu Komputer."
    ),
    "daftar_bab_catatan": (
        "Buku ini menyatukan cara memperoleh nilai hampiran ketika jawaban eksak tidak terjangkau. Rangkaiannya meliputi "
        "klasifikasi galat, tiga metode akar, iterasi titik tetap, perbandingan dan kegagalan metode akar, aturan trapesium "
        "dan jumlah Riemann, aturan Simpson, analisis galat integrasi, selisih terhingga untuk turunan, pemilihan lebar "
        "langkah, interpolasi polinomial, langkah Euler untuk PDB, kestabilan iterasi, propagasi galat, pertimbangan memilih "
        "metode analitik, dua bab latihan terpadu, kesalahan umum, peta metode, latihan aplikasi, studi kasus pemilihan "
        "langkah, serta verifikasi hasil terhadap penyelesaian eksak."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
        C19, C20, C21, C22,
    ],
}
