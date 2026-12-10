# -*- coding: utf-8 -*-
"""buku39.py — Spesifikasi isi Blueprint Buku 39."""

from _umum import bab_batas as bab
from bab39.bab39_c01 import BAB as C01
from bab39.bab39_c02 import BAB as C02
from bab39.bab39_c03 import BAB as C03
from bab39.bab39_c04 import BAB as C04
from bab39.bab39_c05 import BAB as C05
from bab39.bab39_c06 import BAB as C06
from bab39.bab39_c07 import BAB as C07
from bab39.bab39_c08 import BAB as C08
from bab39.bab39_c09 import BAB as C09
from bab39.bab39_c10 import BAB as C10
from bab39.bab39_c11 import BAB as C11
from bab39.bab39_c12 import BAB as C12
from bab39.bab39_c13 import BAB as C13
from bab39.bab39_c14 import BAB as C14
from bab39.bab39_c15 import BAB as C15
from bab39.bab39_c16 import BAB as C16
from bab39.bab39_c17 import BAB as C17
from bab39.bab39_c18 import BAB as C18
from bab39.bab39_c19 import BAB as C19
from bab39.bab39_c20 import BAB as C20
from bab39.bab39_c21 import BAB as C21
from bab39.bab39_c22 import BAB as C22
from bab39.bab39_c23 import BAB as C23
from bab39.bab39_c24 import BAB as C24
BUKU = {
    "nomor": "39",
    "judul": "Analisis Real untuk Kalkulus",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: landasan analisis real yang dipakai kalkulus — limit epsilon-delta, kekontinuan, integral Riemann, dan "
        "konvergensi; aksioma lapangan abstrak menjadi milik Aljabar rumpun 04 dan analisis fungsi kompleks menjadi milik Aljabar "
        "Buku 10."
    ),
    "daftar_bab_catatan": (
        "Buku ini membangun landasan formal bagi kalkulus. Rangkaiannya meliputi konstruksi bilangan real lewat potongan Dedekind, "
        "kerapatan rasional dan sifat Archimedes, logika epsilon-delta, supremum dan selang bersarang, teorema kekontinuan, aturan "
        "mengerut, akar polinomial, teorema limit, turunan, teorema nilai rata-rata, kekonvergenan seragam, deret bilangan, deret "
        "fungsi, integrabilitas Riemann, teorema dasar kalkulus, kesalahan penulisan bukti, empat bab latihan pembuktian, tinjauan "
        "rantai teorema, peta kepemilikan, jembatan intuisi, serta studi kasus rantai bukti lengkap."
    ),
    "bab": [
    C01, C02, C03, C04, C05, C06,
    C07, C08, C09, C10, C11, C12,
    C13, C14, C15, C16, C17, C18,
    C19, C20, C21, C22, C23, C24,
    ],
}
