# -*- coding: utf-8 -*-
"""buku24.py — Spesifikasi isi Blueprint Buku 24."""

from _umum import bab_batas as bab
from bab24.bab24_c01 import BAB as C01
from bab24.bab24_c02 import BAB as C02
from bab24.bab24_c03 import BAB as C03
from bab24.bab24_c04 import BAB as C04
from bab24.bab24_c05 import BAB as C05
from bab24.bab24_c06 import BAB as C06
from bab24.bab24_c07 import BAB as C07
from bab24.bab24_c08 import BAB as C08
from bab24.bab24_c09 import BAB as C09
from bab24.bab24_c10 import BAB as C10
from bab24.bab24_c11 import BAB as C11
from bab24.bab24_c12 import BAB as C12
from bab24.bab24_c13 import BAB as C13
from bab24.bab24_c14 import BAB as C14
from bab24.bab24_c15 import BAB as C15
from bab24.bab24_c16 import BAB as C16
from bab24.bab24_c17 import BAB as C17
from bab24.bab24_c18 import BAB as C18
from bab24.bab24_c19 import BAB as C19
from bab24.bab24_c20 import BAB as C20
from bab24.bab24_c21 import BAB as C21

BUKU = {
    "nomor": "24",
    "judul": "Integral Garis pada Medan Vektor",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: integral garis medan vektor — notasi F · dr, penilaian melalui parameter, kerja dan sirkulasi, ketergantungan "
        "lintasan; medan konservatif dan potensial skalar menjadi isi Buku 25, sedangkan teorema Green, Stokes, dan Gauss "
        "beserta integral permukaan menjadi isi Buku 26 sampai Buku 28."
    ),
    "daftar_bab_catatan": (
        "Buku ini memindahkan pembaca dari integral garis fungsi skalar ke integral garis medan vektor. Rangkaiannya meliputi "
        "pengantar notasi F · dr, tafsir kerja, penilaian dengan parameter, kasus medan tetap, lintasan tertutup, medan pegas "
        "dan gravitasi, medan hambatan, sirkulasi, orientasi, kontinuitas medan, pemilihan lintasan, perbandingan lintasan, "
        "kesalahan umum, latihan terpadu, jembatan ke teorema Green dan potensial, tinjauan, analisis dimensi, latihan lintas "
        "topik, aplikasi gaya dan aliran, serta studi kasus lintasan majemuk."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08,
        C09, C10, C11, C12, C13, C14, C15, C16,
        C17, C18, C19, C20, C21,
    ],
}
