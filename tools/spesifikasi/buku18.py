# -*- coding: utf-8 -*-
"""buku18.py — Spesifikasi isi Blueprint Buku 18."""

from _umum import bab_batas as bab
from bab18.bab18_c01 import BAB as C01
from bab18.bab18_c02 import BAB as C02
from bab18.bab18_c03 import BAB as C03
from bab18.bab18_c04 import BAB as C04
from bab18.bab18_c05 import BAB as C05
from bab18.bab18_c06 import BAB as C06
from bab18.bab18_c07 import BAB as C07
from bab18.bab18_c08 import BAB as C08
from bab18.bab18_c09 import BAB as C09
from bab18.bab18_c10 import BAB as C10
from bab18.bab18_c11 import BAB as C11
from bab18.bab18_c12 import BAB as C12
from bab18.bab18_c13 import BAB as C13
from bab18.bab18_c14 import BAB as C14
from bab18.bab18_c15 import BAB as C15
from bab18.bab18_c16 import BAB as C16
from bab18.bab18_c17 import BAB as C17
from bab18.bab18_c18 import BAB as C18
from bab18.bab18_c19 import BAB as C19
from bab18.bab18_c20 import BAB as C20

BUKU = {
    "nomor": "18",
    "judul": "Optimasi Multivariabel dan Pengali Lagrange",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: optimasi fungsi peubah banyak termasuk pengali Lagrange; optimasi satu peubah menjadi milik "
        "Buku 05, pemrograman linier serta optimasi diskret menjadi milik cabang Matematika Terapan."
    ),
    "daftar_bab_catatan": (
        "Buku ini menyusun optimasi multivariabel dari ekstrem lokal dan global, kurva tingkat, kondisi kritis, "
        "Hessian, klasifikasi serta kasus tak pasti, domain tertutup, substitusi, sampai pengali Lagrange satu dan "
        "dua kendala beserta tafsir geometris dan ekonominya; rangkaiannya ditutup dengan optimasi tiga peubah, "
        "pengantar penelusuran numerik, kesalahan umum, peta keputusan, latihan terpadu, tinjauan, dan studi kasus "
        "sistem berkendala."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15, C16, C17, C18, C19, C20,
    ],
}
