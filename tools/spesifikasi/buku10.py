# -*- coding: utf-8 -*-
"""buku10.py — Spesifikasi isi Blueprint Buku 10."""

from _umum import bab
from bab10.bab10_c01 import BAB as C01
from bab10.bab10_c02 import BAB as C02
from bab10.bab10_c03 import BAB as C03
from bab10.bab10_c04 import BAB as C04
from bab10.bab10_c05 import BAB as C05
from bab10.bab10_c06 import BAB as C06
from bab10.bab10_c07 import BAB as C07
from bab10.bab10_c08 import BAB as C08
from bab10.bab10_c09 import BAB as C09
from bab10.bab10_c10 import BAB as C10
from bab10.bab10_c11 import BAB as C11
from bab10.bab10_c12 import BAB as C12
from bab10.bab10_c13 import BAB as C13
from bab10.bab10_c14 import BAB as C14
from bab10.bab10_c15 import BAB as C15
from bab10.bab10_c16 import BAB as C16
from bab10.bab10_c17 import BAB as C17
from bab10.bab10_c18 import BAB as C18
from bab10.bab10_c19 import BAB as C19
from bab10.bab10_c20 import BAB as C20

BUKU = {
    "nomor": "10",
    "judul": (
        "Integral Tentu dan Teorema Dasar Kalkulus: Jumlah Riemann, Akumulasi, "
        "dan Integrasi Numerik"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini membangun integral tentu dari jumlah Riemann, seluruh sifat dasarnya, teorema dasar "
        "kalkulus beserta tafsiran akumulasi, dan integrasi numerik pada tingkat dasar. Teknik integrasi "
        "menjadi milik Buku 11, integral tak wajar menjadi milik Buku 12, aplikasi geometri menjadi milik "
        "Buku 13, dan aplikasi fisika menjadi milik Buku 14. Bukti formal epsilon-delta atas teorema di "
        "sini tidak dituntut dan menjadi bahan Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku “Integral Tentu dan Teorema Dasar Kalkulus” menguraikan 20 bab berikut: Bab 1 Luas sebagai "
        "Batas Jumlah: Gagasan Awal; Bab 2 Jumlah Riemann Kiri, Kanan, dan Tengah; Bab 3 Definisi Integral "
        "Tentu melalui Batas Jumlah; Bab 4 Sifat Integral Tentu dan Tafsir Luas Bertanda; Bab 5 Penaksiran "
        "Nilai Integral dan Sifat Perbandingan; Bab 6 Teorema Dasar Kalkulus Bagian Pertama: Fungsi "
        "Akumulasi; Bab 7 Teorema Dasar Kalkulus Bagian Kedua: Penilaian melalui Antiturunan; Bab 8 Turunan "
        "Integral dengan Batas Bervariabel; Bab 9 Teorema Perubahan Total dan Tafsiran Akumulasi; Bab 10 "
        "Substitusi pada Integral Tentu dan Penggantian Batas; Bab 11 Simetri, Fungsi Ganjil-Genap, dan "
        "Integran Bernilai Mutlak; Bab 12 Integran Sepotong dan Titik Pemecah Selang; Bab 13 Membaca "
        "Integral dari Grafik Laju dan Grafik Turunan; Bab 14 Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat; "
        "Bab 15 Integrasi Numerik: Aturan Titik Tengah dan Trapesium; Bab 16 Integrasi Numerik: Aturan "
        "Simpson dan Batas Galat; Bab 17 Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral; Bab "
        "18 Kesalahan Umum Penilaian Integral Tentu; Bab 19 Tinjauan Terpadu Teorema Dasar Kalkulus; Bab 20 "
        "Studi Kasus: Menghitung Akumulasi Langkah demi Langkah. Kedua puluh bab itu seluruhnya menjadi "
        "cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan "
        "Antiturunan, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada "
        "Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — "
        "membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 08 pada rumpun 01. "
        "Fondasi dan Kalkulus Diferensial memuat prasyarat yang dipakai, yaitu limit, kekontinuan, dan "
        "seluruh aturan diferensiasi."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
