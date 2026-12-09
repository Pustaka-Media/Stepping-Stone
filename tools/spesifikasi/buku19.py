# -*- coding: utf-8 -*-
"""buku19.py — Spesifikasi isi Blueprint Buku 19."""

from _umum import bab_batas as bab
from bab19.bab19_c01 import BAB as C01
from bab19.bab19_c02 import BAB as C02
from bab19.bab19_c03 import BAB as C03
from bab19.bab19_c04 import BAB as C04
from bab19.bab19_c05 import BAB as C05
from bab19.bab19_c06 import BAB as C06
from bab19.bab19_c07 import BAB as C07
from bab19.bab19_c08 import BAB as C08
from bab19.bab19_c09 import BAB as C09
from bab19.bab19_c10 import BAB as C10
from bab19.bab19_c11 import BAB as C11
from bab19.bab19_c12 import BAB as C12
from bab19.bab19_c13 import BAB as C13
from bab19.bab19_c14 import BAB as C14
from bab19.bab19_c15 import BAB as C15
from bab19.bab19_c16 import BAB as C16
from bab19.bab19_c17 import BAB as C17
from bab19.bab19_c18 import BAB as C18
from bab19.bab19_c19 import BAB as C19
from bab19.bab19_c20 import BAB as C20
from bab19.bab19_c21 import BAB as C21
from bab19.bab19_c22 import BAB as C22
from bab19.bab19_c23 import BAB as C23

BUKU = {
    "nomor": "19",
    "judul": "Integral Lipat Dua dan Tiga",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: integral lipat dua dan tiga — konsep, iterasi, dan teorema pemindahan peubah; sistem koordinat khusus "
        "menjadi milik Buku 20, integral garis-permukaan menjadi milik Buku 21 dan 24, probabilitas peubah banyak menjadi "
        "milik cabang Probabilitas."
    ),
    "daftar_bab_catatan": (
        "Buku ini menyusun akumulasi dua dan tiga dimensi mulai dari jumlah Riemann ganda, penulisan batas wilayah, "
        "teorema Fubini, sifat serta penaksiran, luas dan volume, perubahan peubah dengan Jacobian, massa dan pusat massa "
        "bidang, integral lipat tiga beserta pertukaran urutannya, pemecahan wilayah, kesalahan umum, pengantar kuadratur "
        "tensor, latihan terpadu dua dan tiga dimensi, tinjauan, peta keputusan, aplikasi terpadu, studi kasus domain "
        "terpotong, serta latihan lintas topik dengan verifikasi akhir."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C23,
    ],
}
