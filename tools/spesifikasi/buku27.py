# -*- coding: utf-8 -*-
"""buku27.py — Spesifikasi isi Blueprint Buku 27."""

from _umum import bab_batas as bab
from bab27.bab27_c01 import BAB as C01
from bab27.bab27_c02 import BAB as C02
from bab27.bab27_c03 import BAB as C03
from bab27.bab27_c04 import BAB as C04
from bab27.bab27_c05 import BAB as C05
from bab27.bab27_c06 import BAB as C06
from bab27.bab27_c07 import BAB as C07
from bab27.bab27_c08 import BAB as C08
from bab27.bab27_c09 import BAB as C09
from bab27.bab27_c10 import BAB as C10
from bab27.bab27_c11 import BAB as C11
from bab27.bab27_c12 import BAB as C12
from bab27.bab27_c13 import BAB as C13
from bab27.bab27_c14 import BAB as C14
from bab27.bab27_c15 import BAB as C15
from bab27.bab27_c16 import BAB as C16
from bab27.bab27_c17 import BAB as C17
from bab27.bab27_c18 import BAB as C18

BUKU = {
    "nomor": "27",
    "judul": "Teorema Stokes",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: teorema Stokes — pernyataan, orientasi tangan kanan, pemilihan permukaan penutup, penilaian integral permukaan "
        "pada permukaan grafik dan parametrik, aplikasi sirkulasi, serta kesalahan umum; integral permukaan medan vektor "
        "dibangun pada Buku 21, teorema Green pada Buku 26, sedangkan teorema divergensi Gauss menjadi isi Buku 28."
    ),
    "daftar_bab_catatan": (
        "Buku ini mengangkat teorema Green ke permukaan ruang. Rangkaiannya meliputi pengantar Stokes sebagai generalisasi "
        "Green, hubungan batas dan orientasi, bentuk standar, syarat kewajiban, pemilihan permukaan penutup, perhitungan curl "
        "lebih dulu, evaluasi pada permukaan grafik dan parametrik, lintasan planar di ruang, aplikasi sirkulasi fluida, "
        "ketidakbergantungan permukaan, kesalahan umum, latihan terpadu, persiapan teorema Gauss, tinjauan keluarga teorema, "
        "verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
    ],
}
