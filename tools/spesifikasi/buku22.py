# -*- coding: utf-8 -*-
"""buku22.py — Spesifikasi isi Blueprint Buku 22."""

from _umum import bab_batas as bab
from bab22.bab22_c01 import BAB as C01
from bab22.bab22_c02 import BAB as C02
from bab22.bab22_c03 import BAB as C03
from bab22.bab22_c04 import BAB as C04
from bab22.bab22_c05 import BAB as C05
from bab22.bab22_c06 import BAB as C06
from bab22.bab22_c07 import BAB as C07
from bab22.bab22_c08 import BAB as C08
from bab22.bab22_c09 import BAB as C09
from bab22.bab22_c10 import BAB as C10
from bab22.bab22_c11 import BAB as C11
from bab22.bab22_c12 import BAB as C12
from bab22.bab22_c13 import BAB as C13
from bab22.bab22_c14 import BAB as C14
from bab22.bab22_c15 import BAB as C15
from bab22.bab22_c16 import BAB as C16
from bab22.bab22_c17 import BAB as C17
from bab22.bab22_c18 import BAB as C18
from bab22.bab22_c19 import BAB as C19
from bab22.bab22_c20 import BAB as C20

BUKU = {
    "nomor": "22",
    "judul": "Medan Vektor: Definisi, Visualisasi, dan Operasi Dasar",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: vektor dan medan vektor sebagai objek — definisi, visualisasi, dan operasi dasar; divergensi dan curl menjadi "
        "milik Buku 23, integral garis medan menjadi milik Buku 24, sedangkan teorema Green, Stokes, dan Gauss menjadi milik "
        "Buku 26 sampai Buku 28."
    ),
    "daftar_bab_catatan": (
        "Buku ini meletakkan bahasa vektor: komponen, panjang, vektor satuan, hasil kali titik dan hasil kali vektor, garis dan "
        "bidang berarah, lalu medan vektor sebagai pemetaan titik ke vektor. Setelah itu medan dibaca dan dioperasikan: jenis "
        "medan gaya, kecepatan, dan gradien, visualisasi panah serta garis alir, pembacaan dari persamaan dan gambar, "
        "aritmetika medan, keseragaman, notasi komponen, gradien sebagai medan, pola radial dan sirkular, penerapan fisika, "
        "kesalahan umum, latihan terpadu operasi vektor dan medan, tinjauan terpadu, jembatan ke Buku 23 sampai Buku 25, dan "
        "studi kasus penyusunan medan dari konteks fisika."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15, C16, C17, C18, C19, C20,
    ],
}
