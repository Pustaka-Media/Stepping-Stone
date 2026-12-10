# -*- coding: utf-8 -*-
"""buku16.py — Spesifikasi isi Blueprint Buku 16."""

from _umum import bab
from bab16.bab16_c01 import BAB as C01
from bab16.bab16_c02 import BAB as C02
from bab16.bab16_c03 import BAB as C03
from bab16.bab16_c04 import BAB as C04
from bab16.bab16_c05 import BAB as C05
from bab16.bab16_c06 import BAB as C06
from bab16.bab16_c07 import BAB as C07
from bab16.bab16_c08 import BAB as C08
from bab16.bab16_c09 import BAB as C09
from bab16.bab16_c10 import BAB as C10
from bab16.bab16_c11 import BAB as C11
from bab16.bab16_c12 import BAB as C12
from bab16.bab16_c13 import BAB as C13
from bab16.bab16_c14 import BAB as C14
from bab16.bab16_c15 import BAB as C15
from bab16.bab16_c16 import BAB as C16
from bab16.bab16_c17 import BAB as C17
from bab16.bab16_c18 import BAB as C18
from bab16.bab16_c19 import BAB as C19
from bab16.bab16_c20 import BAB as C20
from bab16.bab16_c21 import BAB as C21

BUKU = {
    "nomor": "16",
    "judul": "Turunan Parsial dan Diferensial Total",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: turunan parsial, diferensial total, dan rantai multivariabel; gradien serta turunan berarah menjadi "
        "milik Buku 17, optimasi menjadi milik Buku 18, integral lipat menjadi milik Buku 19."
    ),
    "daftar_bab_catatan": (
        "Buku ini membangun turunan peubah majemuk dari batas dan kekontinuan fungsi dua peubah sampai studi kasus "
        "perubahan sistem: batas serta kekontinuan, definisi turunan parsial sebagai laju sesaat, aturan dasar, "
        "pangkat variabel, turunan orde dua dan kekomutannya, contoh ketakterturunan, diferensial total, propagasi "
        "galat, aturan rantai, turunan implisit, laju pada sistem terbatas, perluasan ke tiga peubah, keterdiferensialan "
        "penuh, aplikasi model, kesalahan umum, peta alat, latihan terpadu, persiapan optimasi, pembacaan laju pada "
        "model, tinjauan terpadu, serta studi kasus perubahan sistem."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11,
        C12, C13, C14, C15, C16, C17, C18, C19, C20, C21,
    ],
}
