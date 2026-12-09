# -*- coding: utf-8 -*-
"""buku14.py — Spesifikasi isi Blueprint Buku 14."""

from _umum import bab
from bab14.bab14_c01 import BAB as C01
from bab14.bab14_c02 import BAB as C02
from bab14.bab14_c03 import BAB as C03
from bab14.bab14_c04 import BAB as C04
from bab14.bab14_c05 import BAB as C05
from bab14.bab14_c06 import BAB as C06
from bab14.bab14_c07 import BAB as C07
from bab14.bab14_c08 import BAB as C08
from bab14.bab14_c09 import BAB as C09
from bab14.bab14_c10 import BAB as C10
from bab14.bab14_c11 import BAB as C11
from bab14.bab14_c12 import BAB as C12
from bab14.bab14_c13 import BAB as C13
from bab14.bab14_c14 import BAB as C14
from bab14.bab14_c15 import BAB as C15
from bab14.bab14_c16 import BAB as C16
from bab14.bab14_c17 import BAB as C17
from bab14.bab14_c18 import BAB as C18
from bab14.bab14_c19 import BAB as C19
from bab14.bab14_c20 import BAB as C20

BUKU = {
    "nomor": "14",
    "judul": (
        "Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata: Besaran Kumulatif "
        "pada Satu Peubah"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini menerapkan integral tentu pada besaran fisis satu peubah, yaitu kerja, massa dan pusat massa, "
        "serta nilai rata-rata fungsi. Geometri murni berupa luas, volume, dan panjang busur menjadi milik Buku 13, "
        "integral tak wajar menjadi milik Buku 12, teknik integrasi yang dipakai menjadi milik Buku 11, probabilitas "
        "beserta nilai harapannya menjadi milik cabang Probabilitas, analisis data menjadi milik cabang Statistika, "
        "dan integrasi peubah banyak menjadi milik Buku 19. Penurunan hukum fisika tidak dituntut di sini; yang "
        "dibangun adalah penerjemahan besaran fisis menjadi integral."
    ),
    "daftar_bab_catatan": (
        "Buku “Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata” menguraikan 20 bab berikut: Bab 1 Pengantar "
        "Besaran Kumulatif; Bab 2 Kerja oleh Gaya Tetap dan Gaya yang Berubah; Bab 3 Kerja Pegas dan Gaya Pemulih; "
        "Bab 4 Kerja pada Gerak Satu Dimensi dan Kaitan Energi; Bab 5 Massa Kawat dan Kepadatan Linear; Bab 6 Massa "
        "Pelat Tipis dan Kepadatan Permukaan; Bab 7 Pusat Massa Kawat dan Pelat; Bab 8 Nilai Rata-Rata Fungsi pada "
        "Selang Tertutup; Bab 9 Sifat Nilai Rata-Rata dan Teorema Nilai Rata-Rata Integral; Bab 10 Nilai Rata-Rata "
        "pada Model Ekonomi dan Sosial; Bab 11 Media dengan Kepadatan Tidak Seragam; Bab 12 Tekanan dan Gaya "
        "Hidrostatis pada Permukaan Tegak; Bab 13 Kerja Memompa Fluida dari Tangki; Bab 14 Kerja Memompa dan "
        "Pemilihan Sumbu Acuan; Bab 15 Kesalahan Umum Model, Satuan, dan Batas Integral; Bab 16 Peta Keputusan "
        "Pemilihan Model Integral; Bab 17 Verifikasi Hasil melalui Uji Skala dan Pendekatan Kasar; Bab 18 Aplikasi "
        "Terpadu Kerja, Massa, dan Rata-Rata dalam Satu Sistem; Bab 19 Tinjauan Terpadu Besaran Kumulatif; Bab 20 "
        "Studi Kasus: Menghitung Kerja, Massa, dan Rata-Rata dari Pengukuran. Kedua puluh bab itu seluruhnya menjadi "
        "cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan "
        "Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral "
        "Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva — membahas pokoknya "
        "masing-masing dan tidak diulang di sini. Buku 05 pada rumpun 01 memuat optimasi yang menjadi prasyarat "
        "pemilihan model."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
