# -*- coding: utf-8 -*-
"""buku11.py — Spesifikasi isi Blueprint Buku 11."""

from _umum import bab
from bab11.bab11_c01 import BAB as C01
from bab11.bab11_c02 import BAB as C02
from bab11.bab11_c03 import BAB as C03
from bab11.bab11_c04 import BAB as C04
from bab11.bab11_c05 import BAB as C05
from bab11.bab11_c06 import BAB as C06
from bab11.bab11_c07 import BAB as C07
from bab11.bab11_c08 import BAB as C08
from bab11.bab11_c09 import BAB as C09
from bab11.bab11_c10 import BAB as C10
from bab11.bab11_c11 import BAB as C11
from bab11.bab11_c12 import BAB as C12
from bab11.bab11_c13 import BAB as C13
from bab11.bab11_c14 import BAB as C14
from bab11.bab11_c15 import BAB as C15
from bab11.bab11_c16 import BAB as C16
from bab11.bab11_c17 import BAB as C17
from bab11.bab11_c18 import BAB as C18
from bab11.bab11_c19 import BAB as C19
from bab11.bab11_c20 import BAB as C20

BUKU = {
    "nomor": "11",
    "judul": (
        "Teknik Integrasi: Substitusi, Parsial, Trigonometri, dan Pecahan "
        "Parsial beserta Strategi Memilihnya"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini membangun seluruh teknik integrasi pada satu peubah beserta strategi memilih dan "
        "memeriksanya. Integral tentu beserta teorema dasarnya menjadi milik Buku 10, integral tak wajar "
        "menjadi milik Buku 12, aplikasi geometri menjadi milik Buku 13, aplikasi fisika menjadi milik Buku "
        "14, dan integral lipat menjadi milik Buku 19. Bukti formal atas setiap rumus tidak dituntut di sini."
    ),
    "daftar_bab_catatan": (
        "Buku “Teknik Integrasi” menguraikan 20 bab berikut: Bab 1 Substitusi sebagai Balikan Aturan Rantai; "
        "Bab 2 Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan; Bab 3 Integrasi Parsial: Dasar dan "
        "Pemilihan u serta dv; Bab 4 Integrasi Parsial Berulang dan Bentuk Siklik; Bab 5 Integral Pangkat "
        "Sinus dan Kosinus; Bab 6 Hasil Kali ke Jumlah dan Identitas Trigonometri; Bab 7 Substitusi Tangen "
        "Separuh; Bab 8 Penguraian Pecahan Parsial dengan Faktor Linier; Bab 9 Pecahan Parsial: Faktor "
        "Berulang dan Kuadrat Tak Tereduksi; Bab 10 Pecahan Parsial: Pembagian Polinomial dan Derajat "
        "Pembilang; Bab 11 Substitusi Trigonometri untuk Bentuk a² − x²; Bab 12 Substitusi Trigonometri "
        "untuk Bentuk x² ± a²; Bab 13 Rasionalisasi dan Bentuk Akar Kubik; Bab 14 Menggabungkan Teknik dalam "
        "Satu Integral; Bab 15 Peta Keputusan Memilih Teknik; Bab 16 Teknik pada Integral Tentu dan Evaluasi "
        "Batas; Bab 17 Tabel Integrasi dan Sistem Aljabar Komputer; Bab 18 Perbandingan Efisiensi Teknik pada "
        "Contoh yang Sama; Bab 19 Kesalahan Umum Penerapan Teknik Integrasi; Bab 20 Studi Kasus: "
        "Menyelesaikan Integral Rumit Bertahap. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. "
        "Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 "
        "Integral Tentu dan Teorema Dasar Kalkulus, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral "
        "pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai "
        "Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 04 dan Buku 07 pada "
        "rumpun 01 memuat prasyarat yang dipakai, yaitu aturan diferensiasi dan invers fungsi trigonometri."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
