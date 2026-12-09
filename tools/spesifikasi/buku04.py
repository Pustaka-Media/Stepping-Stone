# -*- coding: utf-8 -*-
"""buku04.py — Spesifikasi isi Blueprint Buku 04."""

from _umum import bab
from bab04.bab04_c01 import BAB as C01
from bab04.bab04_c02 import BAB as C02
from bab04.bab04_c03 import BAB as C03
from bab04.bab04_c04 import BAB as C04
from bab04.bab04_c05 import BAB as C05
from bab04.bab04_c06 import BAB as C06
from bab04.bab04_c07 import BAB as C07
from bab04.bab04_c08 import BAB as C08
from bab04.bab04_c09 import BAB as C09
from bab04.bab04_c10 import BAB as C10
from bab04.bab04_c11 import BAB as C11
from bab04.bab04_c12 import BAB as C12
from bab04.bab04_c13 import BAB as C13
from bab04.bab04_c14 import BAB as C14
from bab04.bab04_c15 import BAB as C15
from bab04.bab04_c16 import BAB as C16
from bab04.bab04_c17 import BAB as C17
from bab04.bab04_c18 import BAB as C18
from bab04.bab04_c19 import BAB as C19
from bab04.bab04_c20 import BAB as C20

BUKU = {
    "nomor": "04",
    "judul": (
        "Turunan dan Aturan Diferensiasi: Definisi, Aturan, Notasi, dan "
        "Pemeriksaan Hasil"
    ),
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: buku ini membangun turunan dari definisi limit, seluruh aturan diferensiasi fungsi satu "
        "peubah beserta notasinya, dan cara memeriksa kewajaran hasil turunan. Optimasi menjadi milik "
        "Buku 05, analisis kualitatif kurva menjadi milik Buku 06, diferensiasi implisit beserta fungsi "
        "invers menjadi milik Buku 07, dan hampiran linear serta teorema nilai rata-rata menjadi milik "
        "Buku 08. Keempat buku itu hanya dipratinjau di sini pada Bab 19."
    ),
    "daftar_bab_catatan": (
        "Buku “Turunan dan Aturan Diferensiasi” menguraikan 20 bab berikut: Bab 1 Definisi Turunan: "
        "Kemiringan Garis Singgung dan Laju Sesaat; Bab 2 Menghitung Turunan dari Definisi: Fungsi "
        "Pangkat dan Fungsi Akar; Bab 3 Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai; Bab 4 "
        "Persamaan Garis Singgung dan Garis Normal Kurva; Bab 5 Aturan Hasil Bagi dan Turunan Fungsi "
        "Rasional; Bab 6 Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma; Bab 7 Turunan Tingkat "
        "Tinggi dan Pola Turunan Berulang; Bab 8 Notasi Turunan, Satuan, dan Tafsiran Laju; Bab 9 "
        "Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah; Bab 10 Keterdiferensialan dan "
        "Kekontinuan: Turunan Sepihak; Bab 11 Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung "
        "Tegak; Bab 12 Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak; Bab 13 Turunan Kurva Parametrik; "
        "Bab 14 Laju Berkaitan pada Soal Geometri; Bab 15 Aturan Rantai Berlapis dan Strategi Memilih "
        "Aturan; Bab 16 Menyederhanakan Bentuk Sebelum Menurunkan; Bab 17 Pemeriksaan Kewajaran Hasil "
        "Turunan; Bab 18 Kesalahan Umum Aturan Diferensiasi dan Cara Menemukannya; Bab 19 Pratinjau "
        "Pemakaian Turunan: Optimasi, Kurva, Implisit, dan Hampiran; Bab 20 Studi Kasus Terpadu: "
        "Menurunkan Fungsi Majemuk dan Melaporkan Hasilnya. Kedua puluh bab itu seluruhnya menjadi "
        "cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 05 "
        "Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi "
        "Implisit dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas "
        "pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama "
        "memuat prasyarat yang dipakai, yaitu bentuk aljabar, grafik fungsi, limit, dan kekontinuan."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
