# -*- coding: utf-8 -*-
"""buku01.py — Spesifikasi isi Blueprint Buku 01."""

from _umum import bab
from bab01.bab01_c01 import BAB as C01
from bab01.bab01_c02 import BAB as C02
from bab01.bab01_c03 import BAB as C03
from bab01.bab01_c04 import BAB as C04
from bab01.bab01_c05 import BAB as C05
from bab01.bab01_c06 import BAB as C06
from bab01.bab01_c07 import BAB as C07
from bab01.bab01_c08 import BAB as C08
from bab01.bab01_c09 import BAB as C09
from bab01.bab01_c10 import BAB as C10
from bab01.bab01_c11 import BAB as C11
from bab01.bab01_c12 import BAB as C12
from bab01.bab01_c13 import BAB as C13
from bab01.bab01_c14 import BAB as C14
from bab01.bab01_c15 import BAB as C15
from bab01.bab01_c16 import BAB as C16
from bab01.bab01_c17 import BAB as C17
from bab01.bab01_c18 import BAB as C18
from bab01.bab01_c19 import BAB as C19
from bab01.bab01_c20 import BAB as C20
from bab01.bab01_c21 import BAB as C21
from bab01.bab01_c22 import BAB as C22
from bab01.bab01_c23 import BAB as C23
from bab01.bab01_c24 import BAB as C24

BUKU = {
    "nomor": "01",
    "judul": (
        "Prasyarat Kalkulus: Fungsi, Aljabar, dan Geometri Analitik"
    ),
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: prasyarat murni — fungsi, aljabar bentuk, geometri analitik, dan trigonometri dasar — "
        "tanpa limit, turunan, maupun integral; identitas trigonometri mendalam menjadi milik cabang "
        "Trigonometri dan manipulasi bentuk aljabar menjadi milik Aljabar Buku 02."
    ),
    "daftar_bab_catatan": (
        "Daftar bab Buku 01: Bab 1 Sistem bilangan real dan garis bilangan; Bab 2 Pertidaksamaan "
        "linear, interval, dan geometri nilai mutlak; Bab 3 Analisis tanda himpunan penyelesaian; Bab "
        "4 Eksponen rasional, sifat radikal, dan rasionalisasi konjugat; Bab 5 Struktur polinomial, "
        "pembagian, dan teorema sisa; Bab 6 Faktorisasi lanjut dan akar kompleks konjugat; Bab 7 "
        "Pecahan aljabar rasional dan domainnya; Bab 8 Geometri koordinat: jarak, kemiringan, dan "
        "persamaan garis; Bab 9 Lingkaran dan parabola dalam bentuk standar; Bab 10 Elips dan "
        "hiperbola dalam bentuk standar; Bab 11 Pemetaan fungsi: definisi, notasi, domain, dan range; "
        "Bab 12 Relasi bukan fungsi dan uji garis vertikal; Bab 13 Operasi aljabar fungsi dan "
        "dekomposisi komposisi; Bab 14 Simetri fungsi: genap, ganjil, dan periodik; Bab 15 "
        "Trigonometri radian, lingkaran satuan, dan nilai fungsi; Bab 16 Identitas trigonometri kerja "
        "kalkulus; Bab 17 Fungsi eksponensial, bilangan e, dan logaritma natural; Bab 18 Fungsi "
        "sepotong-sepotong dan fungsi tangga; Bab 19 Fungsi invers: sifat satu-ke-satu "
        "(injektivitas), restriksi domain, dan grafik cermin; Bab 20 Perilaku grafik: akar, "
        "multiplisitas, dan ujung kurva; Bab 21 Fungsi rasional: faktor sekutu dan titik lubang "
        "terhapuskan; Bab 22 Kurva parametrik dan koordinat kutub dasar; Bab 23 Laju perubahan "
        "rata-rata dan hasil bagi beda hingga; Bab 24 Formulasi fungsi model dari kendala geometri "
        "dan fisis. Ke-24 bab itu seluruhnya menjadi cakupan buku ini, dan tiap bab menyatakan "
        "batasnya pada paragraf Catatan."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C23, C24,
    ],
}
