# -*- coding: utf-8 -*-
"""buku28.py — Spesifikasi isi Blueprint Buku 28."""

from _umum import bab_batas as bab
from bab28.bab28_c01 import BAB as C01
from bab28.bab28_c02 import BAB as C02
from bab28.bab28_c03 import BAB as C03
from bab28.bab28_c04 import BAB as C04
from bab28.bab28_c05 import BAB as C05
from bab28.bab28_c06 import BAB as C06
from bab28.bab28_c07 import BAB as C07
from bab28.bab28_c08 import BAB as C08
from bab28.bab28_c09 import BAB as C09
from bab28.bab28_c10 import BAB as C10
from bab28.bab28_c11 import BAB as C11
from bab28.bab28_c12 import BAB as C12
from bab28.bab28_c13 import BAB as C13
from bab28.bab28_c14 import BAB as C14
from bab28.bab28_c15 import BAB as C15
from bab28.bab28_c16 import BAB as C16
from bab28.bab28_c17 import BAB as C17
from bab28.bab28_c18 import BAB as C18

BUKU = {
    "nomor": "28",
    "judul": "Teorema Divergensi Gauss",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: teorema divergensi Gauss — pernyataan fluks total, syarat permukaan tertutup dan normal keluar, penerapan pada "
        "volume sederhana dan permukaan sulit, penutup tambahan, tafsir sumber, serta peta keluarga teorema vektor; integral "
        "permukaan medan vektor dibangun pada Buku 21, teorema Green pada Buku 26, dan teorema Stokes pada Buku 27."
    ),
    "daftar_bab_catatan": (
        "Buku ini menutup rumpun kalkulus vektor dengan teorema divergensi. Rangkaiannya meliputi pengantar dari volume ke "
        "permukaan, bentuk standar dan fluks total, syarat kewajiban, penggunaan pada volume sederhana, perhitungan fluks sulit, "
        "pemilihan permukaan tertutup, perolehan integral volume dari fluks, neraca sumber, wilayah berlapis, kesalahan umum, "
        "latihan terpadu, peta tiga teorema vektor, verifikasi dua jalur, aplikasi medan fisika, latihan pemilihan teorema, "
        "latihan lintas topik, studi kasus masalah medan, serta tinjauan rumpun kalkulus vektor."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
    ],
}
