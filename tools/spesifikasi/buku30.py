# -*- coding: utf-8 -*-
"""buku30.py — Spesifikasi isi Blueprint Buku 30."""

from _umum import bab_batas as bab
from bab30.bab30_c01 import BAB as C01
from bab30.bab30_c02 import BAB as C02
from bab30.bab30_c03 import BAB as C03
from bab30.bab30_c04 import BAB as C04
from bab30.bab30_c05 import BAB as C05
from bab30.bab30_c06 import BAB as C06
from bab30.bab30_c07 import BAB as C07
from bab30.bab30_c08 import BAB as C08
from bab30.bab30_c09 import BAB as C09
from bab30.bab30_c10 import BAB as C10
from bab30.bab30_c11 import BAB as C11
from bab30.bab30_c12 import BAB as C12
from bab30.bab30_c13 import BAB as C13
from bab30.bab30_c14 import BAB as C14
from bab30.bab30_c15 import BAB as C15
from bab30.bab30_c16 import BAB as C16
from bab30.bab30_c17 import BAB as C17
from bab30.bab30_c18 import BAB as C18
from bab30.bab30_c19 import BAB as C19
from bab30.bab30_c20 import BAB as C20

BUKU = {
    "nomor": "30",
    "judul": "Deret Tak Hingga dan Uji Konvergensi",
    "folder": "05. Barisan, Deret, dan Aproksimasi",
    "catatan_berkas": (
        "Batas: deret tak hingga beserta seluruh uji konvergensinya, termasuk uji integral, uji banding, uji rasio, "
        "uji akar, deret berganti tanda, dan konvergensi mutlak; barisan dan limitnya dibangun pada Buku 29, deret "
        "pangkat dan operasinya menjadi milik Buku 31, deret Taylor menjadi milik Buku 32, aproksimasi numerik menjadi "
        "milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39."
    ),
    "daftar_bab_catatan": (
        "Buku ini melanjutkan teori barisan dengan penjumlahan tak hingga. Rangkaiannya meliputi pengantar deret dan "
        "jumlah parsial, deret geometri, definisi kekonvergenan, sifat deret konvergen, syarat keharusan suku menuju "
        "nol, uji integral, uji perbandingan, uji banding batas, deret p, uji rasio, uji akar, peta keputusan pemilihan "
        "uji, deret berganti tanda, konvergensi mutlak, perbandingan nilai mutlak, kesalahan umum, latihan terpadu, "
        "deret fungsi, taksiran konstanta, serta studi kasus penentuan kekonvergenan."
    ),
    "bab": [
        C01, C02, C03, C04, C05,
        C06, C07, C08, C09, C10,
        C11, C12, C13, C14, C15,
        C16, C17, C18, C19, C20,
    ],
}
