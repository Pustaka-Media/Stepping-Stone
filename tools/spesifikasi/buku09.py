# -*- coding: utf-8 -*-
"""buku09.py — Spesifikasi isi Blueprint Buku 09."""

from _umum import bab
from bab09.bab09_c01 import BAB as C01
from bab09.bab09_c02 import BAB as C02
from bab09.bab09_c03 import BAB as C03
from bab09.bab09_c04 import BAB as C04
from bab09.bab09_c05 import BAB as C05
from bab09.bab09_c06 import BAB as C06
from bab09.bab09_c07 import BAB as C07
from bab09.bab09_c08 import BAB as C08
from bab09.bab09_c09 import BAB as C09
from bab09.bab09_c10 import BAB as C10
from bab09.bab09_c11 import BAB as C11
from bab09.bab09_c12 import BAB as C12
from bab09.bab09_c13 import BAB as C13
from bab09.bab09_c14 import BAB as C14
from bab09.bab09_c15 import BAB as C15
from bab09.bab09_c16 import BAB as C16
from bab09.bab09_c17 import BAB as C17
from bab09.bab09_c18 import BAB as C18
from bab09.bab09_c19 import BAB as C19
from bab09.bab09_c20 import BAB as C20

BUKU = {
    "nomor": "09",
    "judul": (
        "Integral Tak Tentu dan Antiturunan: Operasi Balik Turunan, Keluarga "
        "Solusi, dan Pemeriksaan Hasil"
    ),
    "folder": "02. Kalkulus Integral",
    "catatan_berkas": (
        "Batas: buku ini membangun antiturunan sebagai operasi balik turunan pada satu peubah, notasi "
        "integral tak tentu, keluarga solusi, dan pemeriksaan hasil. Teknik integrasi tingkat lanjut "
        "menjadi milik Buku 11, integral tentu beserta teorema dasarnya menjadi milik Buku 10, integral "
        "tak wajar menjadi milik Buku 12, dan seluruh persamaan diferensial termasuk pengantar orde "
        "satunya menjadi milik Buku 35. Aplikasi geometri dan fisika tidak dibahas di sini."
    ),
    "daftar_bab_catatan": (
        "Buku “Integral Tak Tentu dan Antiturunan” menguraikan 20 bab berikut: Bab 1 Antiturunan sebagai "
        "Operasi Balik Turunan; Bab 2 Notasi Integral Tak Tentu dan Keluarga Solusi; Bab 3 Linearitas: "
        "Penjumlahan dan Pengeluaran Konstanta; Bab 4 Aturan Pangkat dan Pengaruh Pangkat Khusus −1; Bab "
        "5 Antiturunan Eksponensial dan Bentuk Akar; Bab 6 Antiturunan Sinus, Kosinus, dan Sekan Kuadrat; "
        "Bab 7 Bentuk Trigonometri yang Memerlukan Penulisan Ulang; Bab 8 Antiturunan Tangen, Kotangen, "
        "dan Hasil Kali Sekan; Bab 9 Antiturunan Logaritma dan Bentuk arctan Dasar; Bab 10 Pemeriksaan "
        "Balik dan Verifikasi Hasil Integral; Bab 11 Peta Bentuk Dasar dan Keterbacaan Notasi; Bab 12 "
        "Integran Bernilai Mutlak dan Fungsi Sepotong; Bab 13 Antiturunan Fungsi Periodik dan Sifat "
        "Periodenya; Bab 14 Penyederhanaan Aljabar Sebelum Integrasi; Bab 15 Substitusi Linear sebagai "
        "Jembatan ke Buku 11; Bab 16 Peran Konstanta Integrasi pada Keluarga Kurva; Bab 17 Nilai Awal dan "
        "Penentuan Konstanta dari Satu Titik; Bab 18 Kesalahan Umum Penulisan dan Pemeriksaan "
        "Antiturunan; Bab 19 Membaca Tabel Antiturunan dan Batas Keberlakuannya; Bab 20 Studi Kasus: "
        "Menyusun Antiturunan Langkah demi Langkah. Kedua puluh bab itu seluruhnya menjadi cakupan buku "
        "ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 10 Integral Tentu dan Teorema Dasar "
        "Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada "
        "Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai "
        "Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 04 "
        "pada rumpun 01. Fondasi dan Kalkulus Diferensial memuat prasyarat yang dipakai, yaitu bentuk "
        "aljabar, fungsi transenden, dan seluruh aturan diferensiasi."
    ),
    "bab": [C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20],
}
