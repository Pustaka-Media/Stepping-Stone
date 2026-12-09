# -*- coding: utf-8 -*-
"""buku15.py — Spesifikasi isi Blueprint Buku 15."""

from _umum import bab
from bab15.bab15_c01 import BAB as C01
from bab15.bab15_c02 import BAB as C02
from bab15.bab15_c03 import BAB as C03
from bab15.bab15_c04 import BAB as C04
from bab15.bab15_c05 import BAB as C05
from bab15.bab15_c06 import BAB as C06
from bab15.bab15_c07 import BAB as C07
from bab15.bab15_c08 import BAB as C08
from bab15.bab15_c09 import BAB as C09
from bab15.bab15_c10 import BAB as C10
from bab15.bab15_c11 import BAB as C11
from bab15.bab15_c12 import BAB as C12
from bab15.bab15_c13 import BAB as C13
from bab15.bab15_c14 import BAB as C14
from bab15.bab15_c15 import BAB as C15
from bab15.bab15_c16 import BAB as C16
from bab15.bab15_c17 import BAB as C17
from bab15.bab15_c18 import BAB as C18
from bab15.bab15_c19 import BAB as C19
from bab15.bab15_c20 import BAB as C20
from bab15.bab15_c21 import BAB as C21
from bab15.bab15_c22 import BAB as C22

BUKU = {
    "nomor": "15",
    "judul": "Fungsi Multivariabel dan Geometri Ruang",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: pengantar fungsi peubah banyak dan geometri ruang — oktan, jarak, bola, permukaan kuadrik, "
        "garis, bidang, domain, dan permukaan level — tanpa turunan parsial; limit serta kekontinuan fungsi dua "
        "peubah dibuka pada Buku 16 Bab 1, gradien dan bidang singgung menjadi milik Buku 17."
    ),
    "daftar_bab_catatan": (
        "Buku ini menguraikan geometri ruang dan fungsi peubah banyak sebagai persiapan turunan parsial: "
        "oktan dan koordinat titik, jarak serta titik tengah, persamaan bola dan permukaan kuadratis, penampang "
        "potong sebagai alat baca bentuk, persamaan garis dan bidang tanpa mengandaikan vektor, jarak titik ke "
        "bidang, daerah solusi pertidaksamaan, klasifikasi kuadrik, dan penutup berupa jembatan pertanyaan laju "
        "pada permukaan yang dijawab di Buku 16."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22,
    ],
}
