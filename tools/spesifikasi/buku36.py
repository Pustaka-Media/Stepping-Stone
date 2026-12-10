# -*- coding: utf-8 -*-
"""buku36.py — Spesifikasi isi Blueprint Buku 36."""

from _umum import bab_batas as bab
from bab36.bab36_c01 import BAB as C01
from bab36.bab36_c02 import BAB as C02
from bab36.bab36_c03 import BAB as C03
from bab36.bab36_c04 import BAB as C04
from bab36.bab36_c05 import BAB as C05
from bab36.bab36_c06 import BAB as C06
from bab36.bab36_c07 import BAB as C07
from bab36.bab36_c08 import BAB as C08
from bab36.bab36_c09 import BAB as C09
from bab36.bab36_c10 import BAB as C10
from bab36.bab36_c11 import BAB as C11
from bab36.bab36_c12 import BAB as C12
from bab36.bab36_c13 import BAB as C13
from bab36.bab36_c14 import BAB as C14
from bab36.bab36_c15 import BAB as C15
from bab36.bab36_c16 import BAB as C16
from bab36.bab36_c17 import BAB as C17
from bab36.bab36_c18 import BAB as C18
from bab36.bab36_c19 import BAB as C19
from bab36.bab36_c20 import BAB as C20
BUKU = {
    "nomor": "36",
    "judul": "Pengantar Persamaan Diferensial Orde Tinggi",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: persamaan diferensial linier orde tinggi dan penerapan dasarnya; pengantar orde satu menjadi milik Buku 35, "
        "sistem menjadi milik Buku 37, metode lanjut serta persamaan diferensial parsial menjadi milik cabang Persamaan "
        "Diferensial."
    ),
    "daftar_bab_catatan": (
        "Buku ini melanjutkan persamaan diferensial ke orde tinggi. Rangkaiannya meliputi pengurangan orde, persamaan "
        "karakteristik dengan akar real, berulang, dan kompleks, orde tiga ke atas, metode koefisien tak tentu untuk gaya "
        "polinomial, eksponen, dan trigonometri, bentuk Euler-Cauchy, getaran bebas dan teredam, osilasi terdorong serta "
        "resonansi, rangkaian RLC, kestabilan dan perilaku jangka panjang, aplikasi teknik, kesalahan umum, latihan terpadu, "
        "latihan aplikasi, tinjauan peta metode, jembatan ke sistem, serta studi kasus getaran teredam."
    ),
    "bab": [
    C01, C02, C03, C04, C05, C06,
    C07, C08, C09, C10, C11, C12,
    C13, C14, C15, C16, C17, C18,
    C19, C20,
    ],
}
