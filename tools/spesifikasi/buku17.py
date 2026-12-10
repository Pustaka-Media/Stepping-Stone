# -*- coding: utf-8 -*-
"""buku17.py — Spesifikasi isi Blueprint Buku 17."""

from _umum import bab
from bab17.bab17_c01 import BAB as C01
from bab17.bab17_c02 import BAB as C02
from bab17.bab17_c03 import BAB as C03
from bab17.bab17_c04 import BAB as C04
from bab17.bab17_c05 import BAB as C05
from bab17.bab17_c06 import BAB as C06
from bab17.bab17_c07 import BAB as C07
from bab17.bab17_c08 import BAB as C08
from bab17.bab17_c09 import BAB as C09
from bab17.bab17_c10 import BAB as C10
from bab17.bab17_c11 import BAB as C11
from bab17.bab17_c12 import BAB as C12
from bab17.bab17_c13 import BAB as C13
from bab17.bab17_c14 import BAB as C14
from bab17.bab17_c15 import BAB as C15
from bab17.bab17_c16 import BAB as C16
from bab17.bab17_c17 import BAB as C17
from bab17.bab17_c18 import BAB as C18

BUKU = {
    "nomor": "17",
    "judul": "Gradien, Turunan Berarah, dan Bidang Singgung",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: gradien, turunan berarah, bidang singgung dan normal, serta hampiran linear permukaan; optimasi "
        "berbasis gradien menjadi milik Buku 18, medan vektor beserta operasinya menjadi milik Buku 22–23."
    ),
    "daftar_bab_catatan": (
        "Buku ini menghubungkan turunan parsial dengan arah dan geometri permukaan: gradien beserta modul vektor "
        "dasarnya, arah kenaikan tercepat, turunan berarah, kondisi stasioner, bidang singgung permukaan grafik dan "
        "implisit, pendekatan linear, vektor normal serta garis normal, perluasan ke tiga peubah, aplikasi medan suhu "
        "dan biaya, kesalahan umum, latihan terpadu, jalan menuju optimasi, estimasi nilai beserta galatnya, "
        "pemeriksaan dimensi dan tanda, tinjauan terpadu, latihan lintas topik, dan studi kasus permukaan model."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09,
        C10, C11, C12, C13, C14, C15, C16, C17, C18,
    ],
}
