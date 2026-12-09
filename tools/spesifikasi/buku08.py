# -*- coding: utf-8 -*-
"""buku08.py — Spesifikasi isi Blueprint Buku 08."""

from _umum import bab
from bab08.bab08_c01 import BAB as C01
from bab08.bab08_c02 import BAB as C02
from bab08.bab08_c03 import BAB as C03
from bab08.bab08_c04 import BAB as C04
from bab08.bab08_c05 import BAB as C05
from bab08.bab08_c06 import BAB as C06
from bab08.bab08_c07 import BAB as C07
from bab08.bab08_c08 import BAB as C08
from bab08.bab08_c09 import BAB as C09
from bab08.bab08_c10 import BAB as C10
from bab08.bab08_c11 import BAB as C11
from bab08.bab08_c12 import BAB as C12
from bab08.bab08_c13 import BAB as C13
from bab08.bab08_c14 import BAB as C14
from bab08.bab08_c15 import BAB as C15
from bab08.bab08_c16 import BAB as C16
from bab08.bab08_c17 import BAB as C17
from bab08.bab08_c18 import BAB as C18
from bab08.bab08_c19 import BAB as C19

BUKU = {
    "nomor": "08",
    "judul": (
        "Aproksimasi Linear dan Teorema Nilai Rata-Rata: Galat, Ketaksamaan, "
        "dan Konsekuensi Turunan"
    ),
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: buku ini membangun hampiran linear, diferensial, pembatasan galat, dan teorema nilai "
        "rata-rata beserta konsekuensinya. Aturan diferensiasi beserta notasinya menjadi milik Buku 04, "
        "analisis bentuk kurva menjadi milik Buku 06, teknik implisit dan invers menjadi milik Buku 07, "
        "sedangkan teorema Taylor beserta bentuk sisa serta operasi deret menjadi milik Buku 31 dan "
        "Buku 32. Bukti formal epsilon-delta atas semua teorema di sini tidak dituntut dan menjadi "
        "bahan Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku “Aproksimasi Linear dan Teorema Nilai Rata-Rata” menguraikan 19 bab berikut: Bab 1 "
        "Pengantar Aproksimasi dan Pengukuran Galat; Bab 2 Aproksimasi Linear dan Diferensial; Bab 3 "
        "Ketaksamaan Nilai Mutlak dan Pembatasan Galat; Bab 4 Selisih Pangkat dan Galat Orde Tinggi; "
        "Bab 5 Teorema Rolle; Bab 6 Teorema Nilai Rata-Rata Klasik; Bab 7 Ketaksamaan Dasar dari "
        "Teorema Nilai Rata-Rata; Bab 8 Membuktikan Ketaksamaan dan Kemonotonan dengan MVT; Bab 9 "
        "Teorema Nilai Rata-Rata Cauchy; Bab 10 Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton; "
        "Bab 11 Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya; Bab 12 Pendekatan Fungsi "
        "Eksponensial, Logaritma, dan Trigonometri; Bab 13 Estimasi Nilai Akar Persamaan Nonlinear; "
        "Bab 14 Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata; Bab 15 Pendahuluan Deret "
        "Taylor: Dari Linear ke Orde Tinggi; Bab 16 Keterbatasan Aproksimasi Linear dan Titik "
        "Gagalnya; Bab 17 Kesalahan Umum Penulisan Galat dan Notasi Diferensial; Bab 18 Tinjauan "
        "Terpadu Aproksimasi dan Teorema Nilai Rata-Rata; Bab 19 Studi Kasus: Memilih Aproksimasi "
        "yang Tepat. Kesembilan belas bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam "
        "rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku "
        "05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi "
        "Implisit dan Fungsi Invers — membahas pokoknya masing-masing dan tidak diulang di sini. Buku "
        "01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, "
        "kekontinuan, dan nilai mutlak."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19],
}
