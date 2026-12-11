# -*- coding: utf-8 -*-
"""buku05.py — Spesifikasi isi Blueprint Buku 05.

Buku 05 — Aplikasi Turunan dalam Optimasi (Calculus, rumpun 01).
Sumber utama: Burden-Faires-Burden 10e (metode numerik), Chiang-Wainwright 4e
(optimasi ekonomi, Lagrange), Stewart-Clegg-Watson 9e (optimasi satu peubah),
Nocedal-Wright 2e (metode gradien), Rowland-Tozer 4e (Cmax/tmax).
"""

from _umum import bab
from bab05.bab05_c01 import BAB as C01
from bab05.bab05_c02 import BAB as C02
from bab05.bab05_c03 import BAB as C03
from bab05.bab05_c04 import BAB as C04
from bab05.bab05_c05 import BAB as C05
from bab05.bab05_c06 import BAB as C06
from bab05.bab05_c07 import BAB as C07
from bab05.bab05_c08 import BAB as C08
from bab05.bab05_c09 import BAB as C09
from bab05.bab05_c10 import BAB as C10
from bab05.bab05_c11 import BAB as C11
from bab05.bab05_c12 import BAB as C12
from bab05.bab05_c13 import BAB as C13
from bab05.bab05_c14 import BAB as C14
from bab05.bab05_c15 import BAB as C15
from bab05.bab05_c16 import BAB as C16
from bab05.bab05_c17 import BAB as C17
from bab05.bab05_c18 import BAB as C18
from bab05.bab05_c19 import BAB as C19
from bab05.bab05_c20 import BAB as C20

BUKU = {
    "nomor": "05",
    "judul": "Aplikasi Turunan dalam Optimasi: Ekstrem, Kendala, dan Metode Numerik",
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: seluruh buku bekerja pada optimasi fungsi satu peubah beserta pratinjau "
        "terbatas untuk kendala dan dua peubah; analisis kualitatif grafik menjadi milik "
        "Buku 06, diferensiasi implisit dan fungsi invers menjadi milik Buku 07, aproksimasi "
        "serta teorema nilai rata-rata menjadi milik Buku 08, dan pemilik sebenarnya pengali "
        "Lagrange, Hessian, serta metode gradien adalah Aljabar Linier Buku 18 dan Ilmu "
        "Komputer Buku 33 yang disebut pada bab terkait."
    ),
    "daftar_bab_catatan": (
        "Buku “Aplikasi Turunan dalam Optimasi” menguraikan 20 bab berikut: "
        "Bab 1 Konsep Dasar Optimasi dan Ekstremum; Bab 2 Titik Kritis dan Uji Turunan "
        "Pertama; Bab 3 Uji Turunan Kedua dan Kekonkavan; Bab 4 Optimasi pada Interval "
        "Tertutup; Bab 5 Optimasi Fungsi Rasional; Bab 6 Optimasi Fungsi Trigonometri; "
        "Bab 7 Aplikasi Optimasi dalam Geometri: Luas dan Volume; Bab 8 Aplikasi Optimasi "
        "dalam Geometri: Jarak dan Lintasan; Bab 9 Aplikasi Optimasi dalam Ekonomi: "
        "Keuntungan dan Biaya; Bab 10 Aplikasi Optimasi dalam Ekonomi: Elastisitas dan "
        "Pendapatan; Bab 11 Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan; Bab 12 "
        "Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi; Bab 13 Aplikasi Optimasi "
        "dalam Teknik dan Desain; Bab 14 Optimasi dengan Kendala Satu Variabel "
        "(Substitusi); Bab 15 Optimasi dengan Kendala (Pengali Lagrange); Bab 16 "
        "Pengantar Optimasi Multivariabel; Bab 17 Optimasi Numerik: Metode Newton dan "
        "Sekan; Bab 18 Optimasi Numerik: Metode Gradien; Bab 19 Kasus Batas dan Analisis "
        "Sensitivitas; Bab 20 Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu. "
        "Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku-buku lain dalam "
        "rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan "
        "Diferensiasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit "
        "dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — "
        "membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 "
        "pada rumpun yang sama memuat prasyarat yang dipakai, yaitu fungsi dan geometri "
        "analitik, transformasi grafik, serta limit dan kekontinuan."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19,
        C20,
    ],
}
