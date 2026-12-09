# -*- coding: utf-8 -*-
"""buku34.py — Spesifikasi isi Blueprint Buku 34."""

from _umum import bab_batas as bab
from bab34.bab34_c01 import BAB as C01
from bab34.bab34_c02 import BAB as C02
from bab34.bab34_c03 import BAB as C03
from bab34.bab34_c04 import BAB as C04
from bab34.bab34_c05 import BAB as C05
from bab34.bab34_c06 import BAB as C06
from bab34.bab34_c07 import BAB as C07
from bab34.bab34_c08 import BAB as C08
from bab34.bab34_c09 import BAB as C09
from bab34.bab34_c10 import BAB as C10
from bab34.bab34_c11 import BAB as C11
from bab34.bab34_c12 import BAB as C12
from bab34.bab34_c13 import BAB as C13
from bab34.bab34_c14 import BAB as C14
from bab34.bab34_c15 import BAB as C15
from bab34.bab34_c16 import BAB as C16
from bab34.bab34_c17 import BAB as C17
from bab34.bab34_c18 import BAB as C18
from bab34.bab34_c19 import BAB as C19
from bab34.bab34_c20 import BAB as C20
from bab34.bab34_c21 import BAB as C21

BUKU = {
    "nomor": "34",
    "judul": "Deret Fourier dan Aplikasi",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: deret Fourier trigonometri beserta koefisien, ortogonalitas, periode umum, simetri ganjil dan genap, syarat "
        "kekonvergenan, perilaku di titik loncatan, ekstensi setengah periode, identitas Parseval, dan aplikasi gelombang "
        "ringkas; deret pangkat serta Taylor menjadi milik Buku 31–32, persamaan diferensial penuh menjadi milik Buku 35–37, "
        "dan statistika sinyal menjadi milik cabang Statistika."
    ),
    "daftar_bab_catatan": (
        "Buku ini menutup rumpun barisan, deret, dan aproksimasi dengan cara pendekatan yang berbeda dari Taylor: gelombang "
        "dasar periodik. Rangkaiannya meliputi gagasan Fourier, ortogonalitas trigonometri, rumus koefisien, periode umum, "
        "fungsi ganjil dan genap, syarat Dirichlet, perilaku di titik ketidaklanjutan, ekstensi setengah periode, pergeseran "
        "sumbu, identitas Parseval, fenomena Gibbs, kesalahan umum, latihan koefisien, latihan konvergensi dan ekstensi, peta "
        "keputusan, aplikasi suara dan getaran, pembacaan spektrum, pendahuluan bentuk kompleks, tinjauan terpadu, latihan "
        "identitas, serta studi kasus analisis sinyal periodik."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06,
        C07, C08, C09, C10, C11, C12,
        C13, C14, C15, C16, C17, C18,
        C19, C20, C21,
    ],
}
