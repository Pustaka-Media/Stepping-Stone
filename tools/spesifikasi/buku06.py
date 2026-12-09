# -*- coding: utf-8 -*-
"""buku06.py — Spesifikasi isi Blueprint Buku 06."""

from _umum import bab
from bab06.bab06_c01 import BAB as C01
from bab06.bab06_c02 import BAB as C02
from bab06.bab06_c03 import BAB as C03
from bab06.bab06_c04 import BAB as C04
from bab06.bab06_c05 import BAB as C05
from bab06.bab06_c06 import BAB as C06
from bab06.bab06_c07 import BAB as C07
from bab06.bab06_c08 import BAB as C08
from bab06.bab06_c09 import BAB as C09
from bab06.bab06_c10 import BAB as C10
from bab06.bab06_c11 import BAB as C11
from bab06.bab06_c12 import BAB as C12
from bab06.bab06_c13 import BAB as C13
from bab06.bab06_c14 import BAB as C14
from bab06.bab06_c15 import BAB as C15
from bab06.bab06_c16 import BAB as C16
from bab06.bab06_c17 import BAB as C17
from bab06.bab06_c18 import BAB as C18
from bab06.bab06_c19 import BAB as C19
from bab06.bab06_c20 import BAB as C20

BUKU = {
    "nomor": "06",
    "judul": "Analisis Kualitatif Fungsi: Kemonotonan, Ekstrem, Asimtot, dan Sketsa Kurva",
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: buku ini membaca bentuk kurva dan menetapkan sifat fungsi, bukan mencari nilai "
        "terbaik; optimasi beserta metode numeriknya menjadi milik Buku 05, aturan diferensiasi "
        "dan notasinya menjadi milik Buku 04, diferensiasi implisit beserta fungsi invers menjadi "
        "milik Buku 07, dan hampiran linear serta teorema nilai rata-rata menjadi milik Buku 08."
    ),
    "daftar_bab_catatan": (
        "Buku “Analisis Kualitatif Fungsi” menguraikan 20 bab berikut: Bab 1 Pengantar Analisis "
        "Kualitatif Fungsi dan Kerangka Sketsa; Bab 2 Pembuat Nol, Akar Polinomial, dan Interval "
        "Tanda; Bab 3 Kemonotonan dan Uji Turunan Pertama; Bab 4 Ekstrem Lokal, Titik Belok, dan "
        "Uji Turunan Kedua; Bab 5 Sketsa Kurva dan Rentang Fungsi; Bab 6 Asimtot Datar dan "
        "Analisis Limit di Titik; Bab 7 Asimtot Miring dan Pendekatan Garis Bantu; Bab 8 Asimtot "
        "Tegak dan Perilaku Ujung Kurva; Bab 9 Kemonotonan Fungsi Non-Polinomial; Bab 10 Ekstrem "
        "Fungsi Trigonometri dan Periodik; Bab 11 Ekstrem Fungsi Eksponensial, Logaritmik, dan "
        "Komposisi; Bab 12 Kekonkavan Fungsi Aljabar dan Transenden serta Titik Belok Lanjutan; "
        "Bab 13 Analisis Perbandingan Pertumbuhan Fungsi; Bab 14 Analisis Kualitatif Fungsi "
        "Rasional Lengkap; Bab 15 Keluarga Kurva dan Pengaruh Parameter; Bab 16 Nilai "
        "Ekstrem Global dan Batas Fungsi; Bab 17 Analisis Kualitatif dengan Bantuan Teknologi; "
        "Bab 18 Kasus Batas dan Kesalahan Umum Analisis Kualitatif; Bab 19 Aplikasi Analisis "
        "Kualitatif dalam Model Terapan; Bab 20 Studi Kasus Terpadu dan Verifikasi Sketsa. Kedua "
        "puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan "
        "Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan "
        "dalam Optimasi, Buku 07 Diferensiasi Implisit dan Fungsi Invers, Buku 08 Aproksimasi "
        "Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di "
        "sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu "
        "grafik dan transformasinya serta limit dan kekontinuan."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
