# -*- coding: utf-8 -*-
"""buku29.py — Spesifikasi isi Blueprint Buku 29."""

from _umum import bab_batas as bab
from bab29.bab29_c01 import BAB as C01
from bab29.bab29_c02 import BAB as C02
from bab29.bab29_c03 import BAB as C03
from bab29.bab29_c04 import BAB as C04
from bab29.bab29_c05 import BAB as C05
from bab29.bab29_c06 import BAB as C06
from bab29.bab29_c07 import BAB as C07
from bab29.bab29_c08 import BAB as C08
from bab29.bab29_c09 import BAB as C09
from bab29.bab29_c10 import BAB as C10
from bab29.bab29_c11 import BAB as C11
from bab29.bab29_c12 import BAB as C12
from bab29.bab29_c13 import BAB as C13
from bab29.bab29_c14 import BAB as C14
from bab29.bab29_c15 import BAB as C15
from bab29.bab29_c16 import BAB as C16
from bab29.bab29_c17 import BAB as C17
from bab29.bab29_c18 import BAB as C18
from bab29.bab29_c19 import BAB as C19
from bab29.bab29_c20 import BAB as C20
from bab29.bab29_c21 import BAB as C21
from bab29.bab29_c22 import BAB as C22
from bab29.bab29_c23 import BAB as C23
from bab29.bab29_c24 import BAB as C24

BUKU = {
    "nomor": "29",
    "judul": "Barisan dan Kekonvergenan",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: barisan bilangan dan kekonvergenannya termasuk tinjauan barisan sekolah; deret beserta seluruh uji "
        "konvergensi menjadi milik Buku 30, deret pangkat dan Taylor menjadi milik Buku 31 dan Buku 32, aproksimasi "
        "numerik menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan bukti epsilon-N formal menjadi milik "
        "Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku ini membuka rumpun barisan, deret, dan aproksimasi dengan teori barisan. Rangkaiannya meliputi notasi "
        "indeks, definisi batas beserta uji dasarnya, landasan kelengkapan lewat supremum, kemonotonan dan bukti "
        "kekonvergenan e, metode apit, teorema aritmetika limit, barisan geometri dan polinomial, perbandingan laju "
        "pertumbuhan, barisan rekursif, kaitan dengan limit fungsi, sifat pertidaksamaan, sub-barisan dan ciri Cauchy, "
        "rangkuman sifat limit, bentuk tak tentu, latihan bukti, pengantar deret sebagai penjumlahan tanpa batas, "
        "kesalahan umum, aproksimasi numerik, latihan terpadu, aplikasi pertumbuhan, barisan fungsi, pembacaan grafik "
        "dan tabel, tinjauan teori, serta studi kasus analisis kekonvergenan."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
        C19, C20, C21, C22, C23, C24,
    ],
}
