# -*- coding: utf-8 -*-
"""buku23.py — Spesifikasi isi Blueprint Buku 23."""

from _umum import bab_batas as bab
from bab23.bab23_c01 import BAB as C01
from bab23.bab23_c02 import BAB as C02
from bab23.bab23_c03 import BAB as C03
from bab23.bab23_c04 import BAB as C04
from bab23.bab23_c05 import BAB as C05
from bab23.bab23_c06 import BAB as C06
from bab23.bab23_c07 import BAB as C07
from bab23.bab23_c08 import BAB as C08
from bab23.bab23_c09 import BAB as C09
from bab23.bab23_c10 import BAB as C10
from bab23.bab23_c11 import BAB as C11
from bab23.bab23_c12 import BAB as C12
from bab23.bab23_c13 import BAB as C13
from bab23.bab23_c14 import BAB as C14
from bab23.bab23_c15 import BAB as C15
from bab23.bab23_c16 import BAB as C16
from bab23.bab23_c17 import BAB as C17
from bab23.bab23_c18 import BAB as C18
from bab23.bab23_c19 import BAB as C19

BUKU = {
    "nomor": "23",
    "judul": "Divergensi dan Curl: Definisi dan Interpretasi",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: divergensi dan curl — definisi, perhitungan, dan interpretasi pada koordinat Kartesius; peran keduanya di "
        "dalam teorema Green, Stokes, dan Gauss menjadi milik Buku 26 sampai Buku 28, sedangkan bentuk silinder dan bola "
        "diserahkan ke cabang lanjutan."
    ),
    "daftar_bab_catatan": (
        "Buku ini membangun dua operator turunan medan: divergensi sebagai ∇· dan curl sebagai ∇×, beserta tafsir sumber serta "
        "putaran. Rangkaiannya meliputi tinjauan turunan parsial komponen, definisi dan perhitungan kedua operator, tafsir "
        "geometris, penerapan pada pola medan khas, sifat dan aturan diferensiasi, identitas divergensi curl, Laplasian, bentuk "
        "kutub pengantar, aplikasi kebocoran dan vortisitas, kesalahan umum, latihan terpadu divergensi dan curl, tinjauan "
        "persiapan teorema vektor, serta studi kasus analisis medan."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15, C16, C17, C18, C19,
    ],
}
