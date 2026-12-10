# -*- coding: utf-8 -*-
"""buku12.py — Spesifikasi isi Blueprint Buku 12."""

from _umum import bab
from bab12.bab12_c01 import BAB as C01
from bab12.bab12_c02 import BAB as C02
from bab12.bab12_c03 import BAB as C03
from bab12.bab12_c04 import BAB as C04
from bab12.bab12_c05 import BAB as C05
from bab12.bab12_c06 import BAB as C06
from bab12.bab12_c07 import BAB as C07
from bab12.bab12_c08 import BAB as C08
from bab12.bab12_c09 import BAB as C09
from bab12.bab12_c10 import BAB as C10
from bab12.bab12_c11 import BAB as C11
from bab12.bab12_c12 import BAB as C12
from bab12.bab12_c13 import BAB as C13
from bab12.bab12_c14 import BAB as C14
from bab12.bab12_c15 import BAB as C15
from bab12.bab12_c16 import BAB as C16
from bab12.bab12_c17 import BAB as C17
from bab12.bab12_c18 import BAB as C18
from bab12.bab12_c19 import BAB as C19
from bab12.bab12_c20 import BAB as C20

BUKU = {
    "nomor": "12",
    "judul": (
        "Integral Tak Wajar: Limit pada Batas Tak Hingga dan Titik Kejanggalan, "
        "Uji Kekonvergenan, dan Tafsirannya"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini menilai integral pada selang tak berhingga dan integral dengan integran yang meledak, "
        "beserta uji kekonvergenan praktisnya. Integral tak tentu menjadi milik Buku 09, integral tentu beserta "
        "teorema dasarnya menjadi milik Buku 10, teknik integrasi menjadi milik Buku 11, aplikasi geometri menjadi "
        "milik Buku 13, aplikasi fisika menjadi milik Buku 14, deret beserta ujinya menjadi milik Buku 30, dan "
        "landasan formal beserta bukti menjadi milik Buku 39. Bukti formal atas setiap uji tidak dituntut di sini."
    ),
    "daftar_bab_catatan": (
        "Buku “Integral Tak Wajar” menguraikan 20 bab berikut: Bab 1 Pengantar Integral Tak Wajar dan Klasifikasi "
        "Kasus; Bab 2 Integral dengan Batas Tak Hingga di Satu dan Dua Arah; Bab 3 Singularitas di Ujung Selang dan "
        "Penulisan Limit; Bab 4 Uji Pangkat p dan Perilaku di Ujung; Bab 5 Uji Perbandingan Langsung; Bab 6 Uji "
        "Perbandingan Limit; Bab 7 Urutan Pertumbuhan Eksponensial, Pangkat, dan Logaritma; Bab 8 Singularitas di "
        "Tengah Selang dan Pemecahan Selang; Bab 9 Konvergensi Mutlak dan Bersyarat; Bab 10 Sifat Linearitas dan "
        "Penaksiran Nilai; Bab 11 Substitusi dan Parsial pada Integral Tak Wajar; Bab 12 Integral Tak Wajar yang "
        "Bernilai Berhingga meski Integrannya Meledak; Bab 13 Uji Kekonvergenan untuk Integran Tak Bertanda; Bab 14 "
        "Rangkuman Uji dan Urutan Pemeriksaan; Bab 15 Tafsiran Geometri dan Fisis Integral Tak Wajar; Bab 16 Integral "
        "Tak Wajar dalam Model Peluruhan dan Sebaran; Bab 17 Hubungan Integral Tak Wajar dengan Deret; Bab 18 "
        "Kesalahan Umum Menilai Integral Tak Wajar; Bab 19 Tinjauan Terpadu Kekonvergenan; Bab 20 Studi Kasus: "
        "Menganalisis Integral Tak Wajar Bertahap. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain "
        "dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan "
        "Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang "
        "Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing "
        "dan tidak diulang di sini. Buku 04 pada rumpun 01 memuat limit dan kekontinuan yang menjadi prasyaratnya."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
