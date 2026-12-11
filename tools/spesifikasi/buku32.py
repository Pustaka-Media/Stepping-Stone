# -*- coding: utf-8 -*-
"""buku32.py — Spesifikasi isi Blueprint Buku 32."""

from _umum import bab_batas as bab
from bab32.bab32_c01 import BAB as C01
from bab32.bab32_c02 import BAB as C02
from bab32.bab32_c03 import BAB as C03
from bab32.bab32_c04 import BAB as C04
from bab32.bab32_c05 import BAB as C05
from bab32.bab32_c06 import BAB as C06
from bab32.bab32_c07 import BAB as C07
from bab32.bab32_c08 import BAB as C08
from bab32.bab32_c09 import BAB as C09
from bab32.bab32_c10 import BAB as C10
from bab32.bab32_c11 import BAB as C11
from bab32.bab32_c12 import BAB as C12
from bab32.bab32_c13 import BAB as C13
from bab32.bab32_c14 import BAB as C14
from bab32.bab32_c15 import BAB as C15
from bab32.bab32_c16 import BAB as C16
from bab32.bab32_c17 import BAB as C17
from bab32.bab32_c18 import BAB as C18
from bab32.bab32_c19 import BAB as C19
from bab32.bab32_c20 import BAB as C20

BUKU = {
    "nomor": "32",
    "judul": "Deret Taylor dan Maclaurin",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: deret Taylor dan Maclaurin beserta koefisien turunan, pengembangan fungsi dasar, deret binomial, "
        "ekspansi pada pusat sembarang, sisa Lagrange, batas galat, syarat kesetaraan fungsi dengan deretnya, serta "
        "aplikasi perhitungan nilai dan limit; deret pangkat umum beserta radius dan operasinya dibangun pada Buku 31, "
        "metode numerik praktis menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal "
        "kekonvergenan menjadi milik Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku ini menuntaskan gagasan aproksimasi yang dimulai dari deret pangkat. Rangkaiannya meliputi gagasan Taylor "
        "dari garis singgung ke orde tinggi, rumus koefisien Taylor dan Maclaurin, pengembangan eksponen dan "
        "trigonometri, deret logaritma dan pangkat pecah, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, "
        "pemilihan orde, syarat fungsi analitik, contoh fungsi tandingan, perhitungan limit, deret komposisi, dua bab "
        "latihan, kesalahan umum, peta keputusan, tinjauan terpadu, aplikasi numerik, latihan lintas topik, serta studi "
        "kasus pemilihan orde."
    ),
    "bab": [
        C01, C02, C03, C04, C05,
        C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15,
        C16, C17, C18, C19, C20,
    ],
}
