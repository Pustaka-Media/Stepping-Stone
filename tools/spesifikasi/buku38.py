# -*- coding: utf-8 -*-
"""buku38.py — Spesifikasi isi Blueprint Buku 38."""

from _umum import bab_batas as bab
from bab38.bab38_c01 import BAB as C01
from bab38.bab38_c02 import BAB as C02
from bab38.bab38_c03 import BAB as C03
from bab38.bab38_c04 import BAB as C04
from bab38.bab38_c05 import BAB as C05
from bab38.bab38_c06 import BAB as C06
from bab38.bab38_c07 import BAB as C07
from bab38.bab38_c08 import BAB as C08
from bab38.bab38_c09 import BAB as C09
from bab38.bab38_c10 import BAB as C10
from bab38.bab38_c11 import BAB as C11
from bab38.bab38_c12 import BAB as C12
from bab38.bab38_c13 import BAB as C13
from bab38.bab38_c14 import BAB as C14
from bab38.bab38_c15 import BAB as C15
from bab38.bab38_c16 import BAB as C16
from bab38.bab38_c17 import BAB as C17
from bab38.bab38_c18 import BAB as C18
from bab38.bab38_c19 import BAB as C19
BUKU = {
    "nomor": "38",
    "judul": "Kalkulus Variasi",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: kalkulus variasi tingkat pengantar — persamaan Euler-Lagrange dan masalah klasik; optimasi fungsi satu peubah "
        "menjadi milik Buku 05 dan optimasi peubah banyak menjadi milik Buku 18, persamaan diferensial menjadi milik Buku 35–37, "
        "sisi teoretis tingkat lanjut tidak dibahas."
    ),
    "daftar_bab_catatan": (
        "Buku ini memperkenalkan pencarian fungsi optimal lewat kalkulus variasi. Rangkaiannya meliputi pergeseran dari optimasi "
        "angka ke optimasi fungsi, ruang fungsi dan variasi kecil, masalah dasar dengan batas tetap, persamaan Euler-Lagrange, "
        "identitas Beltrami, koordinat siklik, penyelesaian awal, ujung bebas dan transversalitas, kendala integral isoperimetrik, "
        "pengayaan fungsi dua peubah, pembobot dengan turunan kedua, pemeriksaan variasi kedua, masalah lintasan terpendek dan "
        "brakistokron, prinsip aksi stasioner, pendekatan numerik, kesalahan umum, latihan terpadu, tinjauan peta, serta studi "
        "kasus masalah optimasi fungsi."
    ),
    "bab": [
    C01, C02, C03, C04, C05, C06,
    C07, C08, C09, C10, C11, C12,
    C13, C14, C15, C16, C17, C18,
    C19,
    ],
}
