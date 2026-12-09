# -*- coding: utf-8 -*-
"""buku21.py — Spesifikasi isi Blueprint Buku 21."""

from _umum import bab_batas as bab
from bab21.bab21_c01 import BAB as C01
from bab21.bab21_c02 import BAB as C02
from bab21.bab21_c03 import BAB as C03
from bab21.bab21_c04 import BAB as C04
from bab21.bab21_c05 import BAB as C05
from bab21.bab21_c06 import BAB as C06
from bab21.bab21_c07 import BAB as C07
from bab21.bab21_c08 import BAB as C08
from bab21.bab21_c09 import BAB as C09
from bab21.bab21_c10 import BAB as C10
from bab21.bab21_c11 import BAB as C11
from bab21.bab21_c12 import BAB as C12
from bab21.bab21_c13 import BAB as C13
from bab21.bab21_c14 import BAB as C14
from bab21.bab21_c15 import BAB as C15
from bab21.bab21_c16 import BAB as C16
from bab21.bab21_c17 import BAB as C17
from bab21.bab21_c18 import BAB as C18
from bab21.bab21_c19 import BAB as C19
from bab21.bab21_c20 import BAB as C20
from bab21.bab21_c21 import BAB as C21
from bab21.bab21_c22 import BAB as C22

BUKU = {
    "nomor": "21",
    "judul": "Integral Garis dan Integral Permukaan Fungsi Skalar",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: hanya fungsi skalar pada kurva dan permukaan; medan vektor, fluks, dan sirkulasi menjadi milik Buku 24 "
        "sampai Buku 28, sedangkan luas benda putar menjadi milik Buku 13."
    ),
    "daftar_bab_catatan": (
        "Buku ini menutup integral skalar: kurva parametrik dan orientasinya, integral garis skalar beserta sifat dan "
        "pemotongan kurva, massa kawat, jembatan ke medan vektor yang didelegasikan ke Buku 24, permukaan parametrik, luas "
        "permukaan, integral permukaan pada grafik dan parameterisasi umum, orientasi dan pilihan normal, proyeksi pada bidang "
        "koordinat, massa selimut, pendahuluan aliran, kesalahan umum, peta keputusan, latihan terpadu garis dan permukaan, "
        "tinjauan terpadu, verifikasi hasil, serta studi kasus besaran campuran."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11,
        C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22,
    ],
}
