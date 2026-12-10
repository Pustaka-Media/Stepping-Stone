# -*- coding: utf-8 -*-
"""buku25.py — Spesifikasi isi Blueprint Buku 25."""

from _umum import bab_batas as bab
from bab25.bab25_c01 import BAB as C01
from bab25.bab25_c02 import BAB as C02
from bab25.bab25_c03 import BAB as C03
from bab25.bab25_c04 import BAB as C04
from bab25.bab25_c05 import BAB as C05
from bab25.bab25_c06 import BAB as C06
from bab25.bab25_c07 import BAB as C07
from bab25.bab25_c08 import BAB as C08
from bab25.bab25_c09 import BAB as C09
from bab25.bab25_c10 import BAB as C10
from bab25.bab25_c11 import BAB as C11
from bab25.bab25_c12 import BAB as C12
from bab25.bab25_c13 import BAB as C13
from bab25.bab25_c14 import BAB as C14
from bab25.bab25_c15 import BAB as C15
from bab25.bab25_c16 import BAB as C16
from bab25.bab25_c17 import BAB as C17
from bab25.bab25_c18 import BAB as C18

BUKU = {
    "nomor": "25",
    "judul": "Medan Konservatif dan Potensial Skalar",
    "folder": "04. Kalkulus Vektor",
    "catatan_berkas": (
        "Batas: medan konservatif — definisi bebas lintasan, uji turunan silang dan curl nol, domain simpel terhubung, "
        "pencarian potensial, selisih potensial, serta penerapan fisika; integral garis medan vektor sendiri dibangun pada "
        "Buku 24, sedangkan teorema Green dan Stokes yang memakai sifat ini menjadi isi Buku 26 dan Buku 27."
    ),
    "daftar_bab_catatan": (
        "Buku ini merampungkan gagasan jalan pintas yang disinggung pada Buku 24. Rangkaiannya meliputi pengantar medan "
        "konservatif, bentuk gradien F = ∇φ, uji turunan silang dua dimensi, uji curl nol tiga dimensi, domain simpel "
        "terhubung, prosedur pencarian potensial, tetapan dan acuan energi, selisih potensial, penerapan gravitasi dan "
        "listrik, medan nonkonservatif, kasus curl nol tanpa potensial, latihan potensial, kekeliruan umum, potensial bidang, "
        "peta keputusan metode, latihan terpadu, persiapan teorema vektor, serta studi kasus model gaya."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09,
        C10, C11, C12, C13, C14, C15, C16, C17, C18,
    ],
}
