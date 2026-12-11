# -*- coding: utf-8 -*-
"""buku35.py — Spesifikasi isi Blueprint Buku 35."""

from _umum import bab_batas as bab
from bab35.bab35_c01 import BAB as C01
from bab35.bab35_c02 import BAB as C02
from bab35.bab35_c03 import BAB as C03
from bab35.bab35_c04 import BAB as C04
from bab35.bab35_c05 import BAB as C05
from bab35.bab35_c06 import BAB as C06
from bab35.bab35_c07 import BAB as C07
from bab35.bab35_c08 import BAB as C08
from bab35.bab35_c09 import BAB as C09
from bab35.bab35_c10 import BAB as C10
from bab35.bab35_c11 import BAB as C11
from bab35.bab35_c12 import BAB as C12
from bab35.bab35_c13 import BAB as C13
from bab35.bab35_c14 import BAB as C14
from bab35.bab35_c15 import BAB as C15
from bab35.bab35_c16 import BAB as C16
from bab35.bab35_c17 import BAB as C17
from bab35.bab35_c18 import BAB as C18
from bab35.bab35_c19 import BAB as C19

BUKU = {
    "nomor": "35",
    "judul": "Pengantar Persamaan Diferensial Biasa: Formulasi dan Model Dasar",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: pengantar persamaan diferensial biasa orde satu — istilah dan orde, formulasi model, solusi eksponensial dan "
        "logistik, masalah nilai awal, persamaan linear dengan faktor pengintegral, pemeriksaan solusi, bidang arah, tinjauan "
        "keberadaan, solusi implisit, kasus khusus tanpa salah satu peubah, analisis dimensi, serta studi kasus; orde tinggi "
        "menjadi milik Buku 36, sistem menjadi milik Buku 37, dan metode lanjut beserta persamaan diferensial parsial menjadi "
        "milik cabang Persamaan Diferensial."
    ),
    "daftar_bab_catatan": (
        "Buku ini membuka cara kerja dengan persamaan diferensial pada tingkat kalkulus. Rangkaiannya meliputi istilah dan orde "
        "persamaan, formulasi model dari masalah nyata, solusi eksponensial untuk pertumbuhan dan peluruhan, model logistik, "
        "masalah nilai awal, persamaan linear dan faktor pengintegral, pemeriksaan solusi, bidang arah dan pembacaan kualitatif, "
        "tinjauan keberadaan dan keunikan, model kimia, model fisika pendinginan dan gerak, solusi implisit, kasus khusus tanpa "
        "salah satu peubah, kesalahan umum, analisis dimensi, latihan terpadu, tinjauan peta metode, jembatan ke orde tinggi dan "
        "sistem, serta studi kasus formulasi lengkap."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
        C19,
    ],
}
