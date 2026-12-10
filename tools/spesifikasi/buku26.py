# -*- coding: utf-8 -*-
"""buku26.py — Spesifikasi isi Blueprint Buku 26."""

from _umum import bab_batas as bab
from bab26.bab26_c01 import BAB as C01
from bab26.bab26_c02 import BAB as C02
from bab26.bab26_c03 import BAB as C03
from bab26.bab26_c04 import BAB as C04
from bab26.bab26_c05 import BAB as C05
from bab26.bab26_c06 import BAB as C06
from bab26.bab26_c07 import BAB as C07
from bab26.bab26_c08 import BAB as C08
from bab26.bab26_c09 import BAB as C09
from bab26.bab26_c10 import BAB as C10
from bab26.bab26_c11 import BAB as C11
from bab26.bab26_c12 import BAB as C12
from bab26.bab26_c13 import BAB as C13
from bab26.bab26_c14 import BAB as C14
from bab26.bab26_c15 import BAB as C15
from bab26.bab26_c16 import BAB as C16
from bab26.bab26_c17 import BAB as C17
from bab26.bab26_c18 import BAB as C18
from bab26.bab26_c19 import BAB as C19
from bab26.bab26_c20 import BAB as C20

BUKU = {
    "nomor": "26",
    "judul": "Teorema Green dan Penerapannya",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: teorema Green pada bidang — dua bentuk standar, gagasan bukti, syarat, rumus luas, sirkulasi dan fluks batas, "
        "serta wilayah berlubang; integral garisnya dibangun pada Buku 24, medan konservatifnya pada Buku 25, sedangkan "
        "teorema Stokes dan Gauss menjadi isi Buku 27 dan Buku 28."
    ),
    "daftar_bab_catatan": (
        "Buku ini memperkenalkan teorema integral pertama pada kalkulus vektor. Rangkaiannya meliputi pengantar sirkulasi dan "
        "luas, dua bentuk standar teorema, gagasan bukti untuk wilayah sederhana, syarat kewajiban, rumus luas melalui "
        "integral garis, sirkulasi batas, bentuk fluks, parameterisasi tertutup, penilaian integral rumit, wilayah berlubang, "
        "aplikasi fluida, kesalahan umum, peta keputusan, latihan terpadu dan latihan luas, tinjauan curl-sirkulasi, "
        "persiapan teorema Stokes, verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07,
        C08, C09, C10, C11, C12, C13, C14,
        C15, C16, C17, C18, C19, C20,
    ],
}
