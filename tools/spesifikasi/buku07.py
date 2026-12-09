# -*- coding: utf-8 -*-
"""buku07.py — Spesifikasi isi Blueprint Buku 07."""

from _umum import bab
from bab07.bab07_c01 import BAB as C01
from bab07.bab07_c02 import BAB as C02
from bab07.bab07_c03 import BAB as C03
from bab07.bab07_c04 import BAB as C04
from bab07.bab07_c05 import BAB as C05
from bab07.bab07_c06 import BAB as C06
from bab07.bab07_c07 import BAB as C07
from bab07.bab07_c08 import BAB as C08
from bab07.bab07_c09 import BAB as C09
from bab07.bab07_c10 import BAB as C10
from bab07.bab07_c11 import BAB as C11
from bab07.bab07_c12 import BAB as C12
from bab07.bab07_c13 import BAB as C13
from bab07.bab07_c14 import BAB as C14
from bab07.bab07_c15 import BAB as C15
from bab07.bab07_c16 import BAB as C16
from bab07.bab07_c17 import BAB as C17
from bab07.bab07_c18 import BAB as C18
from bab07.bab07_c19 import BAB as C19
from bab07.bab07_c20 import BAB as C20
from bab07.bab07_c21 import BAB as C21

BUKU = {
    "nomor": "07",
    "judul": "Diferensiasi Implisit dan Fungsi Invers: Notasi, Cabang, dan Turunan Invers",
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: buku ini menuntaskan teknik diferensiasi lanjutan satu peubah, yaitu penurunan "
        "persamaan yang mengikat dua peubah dan penurunan fungsi invers beserta pemilihan cabangnya. "
        "Aturan diferensiasi dasar beserta notasinya menjadi milik Buku 04, analisis bentuk kurva dan "
        "kemonotonan menjadi milik Buku 06, hampiran linear serta teorema nilai rata-rata menjadi milik "
        "Buku 08, dan turunan parsial beserta pembuktian penuh rumus Fx dan Fy menjadi milik Buku 16 "
        "serta Buku 17."
    ),
    "daftar_bab_catatan": (
        "Buku “Diferensiasi Implisit dan Fungsi Invers” menguraikan 21 bab berikut: Bab 1 Diferensiasi "
        "Implisit: Dasar Aturan dan Notasi dy/dx; Bab 2 Restriksi Domain, Syarat Kebalikan Fungsi, dan "
        "Pengantar Invers; Bab 3 Garis Singgung Tegak dan Uji Garis Vertikal; Bab 4 Turunan Orde Tinggi "
        "secara Implisit; Bab 5 Turunan Implisit pada Ekspresi Majemuk dan Campuran; Bab 6 Titik "
        "Singular dan Geometri Kurva Implisit; Bab 7 Audit Cabang Implisit: Titik Uji, Singularitas, "
        "dan Keluaran Baru; Bab 8 Cabang Utama Invers Trigonometri dan Pemilihannya; Bab 9 Turunan "
        "Fungsi Invers melalui Aturan Rantai; Bab 10 Turunan Invers Trigonometri Dasar; Bab 11 Turunan "
        "arccot, arcsec, dan arccsc; Bab 12 Komposisi Berlapis dengan Fungsi Invers; Bab 13 Aplikasi "
        "Turunan Invers dalam Persamaan Transenden; Bab 14 Aplikasi Implisit dalam Model Fisika dan "
        "Ekonomi; Bab 15 Kekonkavan dan Titik Belok pada Kurva Implisit; Bab 16 Turunan Implisit "
        "melalui Turunan Parsial; Bab 17 Identitas Implisit dan Pembuktian Sifat Fungsi Invers; Bab 18 "
        "Kesalahan Umum Diferensiasi Implisit dan Turunan Invers; Bab 19 Kasus Batas pada Fungsi "
        "Invers: Titik Ujung dan Asimtot; Bab 20 Aplikasi Terpadu: Persamaan Implisit dalam Geometri "
        "dan Fisika; Bab 21 Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik. Kedua "
        "puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan "
        "Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan dalam "
        "Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 08 Aproksimasi Linear dan Teorema Nilai "
        "Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 "
        "pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, dan kekontinuan."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21],
}
