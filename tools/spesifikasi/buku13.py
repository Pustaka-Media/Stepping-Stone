# -*- coding: utf-8 -*-
"""buku13.py — Spesifikasi isi Blueprint Buku 13."""

from _umum import bab
from bab13.bab13_c01 import BAB as C01
from bab13.bab13_c02 import BAB as C02
from bab13.bab13_c03 import BAB as C03
from bab13.bab13_c04 import BAB as C04
from bab13.bab13_c05 import BAB as C05
from bab13.bab13_c06 import BAB as C06
from bab13.bab13_c07 import BAB as C07
from bab13.bab13_c08 import BAB as C08
from bab13.bab13_c09 import BAB as C09
from bab13.bab13_c10 import BAB as C10
from bab13.bab13_c11 import BAB as C11
from bab13.bab13_c12 import BAB as C12
from bab13.bab13_c13 import BAB as C13
from bab13.bab13_c14 import BAB as C14
from bab13.bab13_c15 import BAB as C15
from bab13.bab13_c16 import BAB as C16
from bab13.bab13_c17 import BAB as C17
from bab13.bab13_c18 import BAB as C18
from bab13.bab13_c19 import BAB as C19
from bab13.bab13_c20 import BAB as C20
from bab13.bab13_c21 import BAB as C21

BUKU = {
    "nomor": "13",
    "judul": (
        "Aplikasi Integral pada Luas, Volume, dan Panjang Kurva: Potongan, Benda Putar, "
        "Busur, dan Permukaan"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini menerapkan integral tentu pada geometri datar dan benda putar, yaitu luas daerah, volume "
        "benda putar, panjang busur, dan luas permukaan. Kerja, massa, pusat massa, dan nilai rata-rata menjadi milik "
        "Buku 14, ukuran bangun ruang beserta penampangnya menjadi milik Buku 15, integral lipat menjadi milik Buku "
        "19, integral tak wajar menjadi milik Buku 12, dan teknik integrasi yang dipakai menjadi milik Buku 11. "
        "Rumus-rumus di sini dipakai sebagai alat, bukan diturunkan dari awal."
    ),
    "daftar_bab_catatan": (
        "Buku “Aplikasi Integral pada Luas, Volume, dan Panjang Kurva” menguraikan 21 bab berikut: Bab 1 Luas Daerah "
        "antara Dua Kurva; Bab 2 Volume Benda Putar dengan Metode Cakram; Bab 3 Volume Benda Putar dengan Metode "
        "Cincin; Bab 4 Volume Benda Putar dengan Metode Selimut Silinder; Bab 5 Volume dengan Penampang Melintang; Bab "
        "6 Pemilihan Metode Volume dan Peta Keputusan; Bab 7 Panjang Busur Kurva Kartesius; Bab 8 Panjang Busur Kurva "
        "Parametrik dan Polar; Bab 9 Luas Permukaan Benda Putar; Bab 10 Luas Daerah pada Kurva Parametrik dan Polar; "
        "Bab 11 Aplikasi Luas pada Denah dan Penampang Nyata; Bab 12 Aplikasi Volume pada Tangki dan Galian; Bab 13 "
        "Verifikasi Hasil: Uji Dimensi dan Uji Skala; Bab 14 Pendahuluan Integrasi Numerik untuk Luas dan Volume; Bab "
        "15 Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah; Bab 16 Kesalahan Umum Batas Integral dan "
        "Arah Rotasi; Bab 17 Latihan Memilih Cakram, Cincin, Selimut, atau Penampang; Bab 18 Aplikasi Terpadu dalam "
        "Satu Masalah Perancangan; Bab 19 Tinjauan Terpadu Luas, Volume, dan Panjang; Bab 20 Studi Kasus: Proyek "
        "Perancangan Benda Putar; Bab 21 Latihan Terpadu Bangun Gabungan. Kedua puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. "
        "Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar "
        "Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 14 Aplikasi Integral pada Kerja, Massa, "
        "dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 06 pada rumpun 01 "
        "memuat grafik fungsi yang menjadi prasyarat pembacaan daerah."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21],
}
