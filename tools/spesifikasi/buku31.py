# -*- coding: utf-8 -*-
"""buku31.py — Spesifikasi isi Blueprint Buku 31."""

from _umum import bab_batas as bab
from bab31.bab31_c01 import BAB as C01
from bab31.bab31_c02 import BAB as C02
from bab31.bab31_c03 import BAB as C03
from bab31.bab31_c04 import BAB as C04
from bab31.bab31_c05 import BAB as C05
from bab31.bab31_c06 import BAB as C06
from bab31.bab31_c07 import BAB as C07
from bab31.bab31_c08 import BAB as C08
from bab31.bab31_c09 import BAB as C09
from bab31.bab31_c10 import BAB as C10
from bab31.bab31_c11 import BAB as C11
from bab31.bab31_c12 import BAB as C12
from bab31.bab31_c13 import BAB as C13
from bab31.bab31_c14 import BAB as C14
from bab31.bab31_c15 import BAB as C15
from bab31.bab31_c16 import BAB as C16
from bab31.bab31_c17 import BAB as C17
from bab31.bab31_c18 import BAB as C18
from bab31.bab31_c19 import BAB as C19
from bab31.bab31_c20 import BAB as C20
from bab31.bab31_c21 import BAB as C21

BUKU = {
    "nomor": "31",
    "judul": "Deret Pangkat dan Radius Konvergensi",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: deret pangkat beserta radius dan interval konvergensi, operasi penjumlahan dan perkalian, turunan dan "
        "integrasi suku demi suku, fungsi geometri sebagai deret, substitusi linear, keunikan koefisien, dan titik "
        "singular sebagai batas radius; barisan dan deret beserta ujinya dibangun pada Buku 29 dan Buku 30, deret "
        "Taylor beserta sisa dan batas galatnya menjadi milik Buku 32, aproksimasi numerik menjadi milik Buku 33, "
        "deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku ini memperluas deret bilangan menjadi deret fungsi berpangkatan. Rangkaiannya meliputi bentuk dan notasi "
        "deret pangkat, radius lewat uji rasio dan uji akar, interval beserta perilaku titik ujung, sifat dan operasi "
        "penjumlahan, perkalian deret, turunan dan integrasi suku demi suku, fungsi geometri sebagai sumber deret, "
        "substitusi linear, keunikan penulisan, titik singular sebagai batas radius, latihan radius dan interval, "
        "latihan operasi, kesalahan umum, peta keputusan, tinjauan terpadu, jembatan ke deret Taylor, dua bab aplikasi, "
        "latihan lintas topik, studi kasus, serta perbandingan deret pangkat dengan deret umum."
    ),
    "bab": [
        C01, C02, C03, C04, C05,
        C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15,
        C16, C17, C18, C19, C20,
        C21,
    ],
}
