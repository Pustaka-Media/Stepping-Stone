# -*- coding: utf-8 -*-
"""buku37.py — Spesifikasi isi Blueprint Buku 37."""

from _umum import bab_batas as bab
from bab37.bab37_c01 import BAB as C01
from bab37.bab37_c02 import BAB as C02
from bab37.bab37_c03 import BAB as C03
from bab37.bab37_c04 import BAB as C04
from bab37.bab37_c05 import BAB as C05
from bab37.bab37_c06 import BAB as C06
from bab37.bab37_c07 import BAB as C07
from bab37.bab37_c08 import BAB as C08
from bab37.bab37_c09 import BAB as C09
from bab37.bab37_c10 import BAB as C10
from bab37.bab37_c11 import BAB as C11
from bab37.bab37_c12 import BAB as C12
from bab37.bab37_c13 import BAB as C13
from bab37.bab37_c14 import BAB as C14
from bab37.bab37_c15 import BAB as C15
from bab37.bab37_c16 import BAB as C16
from bab37.bab37_c17 import BAB as C17
from bab37.bab37_c18 import BAB as C18
BUKU = {
    "nomor": "37",
    "judul": "Pengantar Sistem Persamaan Diferensial: Formulasi dan Model Multivariabel",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: pengantar sistem persamaan diferensial — formulasi model, titik tetap, dan analisis kualitatif sederhana; "
        "persamaan tunggal menjadi milik Buku 35–36 dan teori sistem tingkat lanjut menjadi milik cabang Persamaan Diferensial."
    ),
    "daftar_bab_catatan": (
        "Buku ini membuka cara kerja dengan sistem persamaan diferensial. Rangkaiannya meliputi notasi dan peubah keadaan, "
        "penulisan ulang orde tinggi, formulasi model terkait, penyelesaian eksak sederhana, bidang arah dan trajektori, titik "
        "keseimbangan, kestabilan menarik dan menolak, besaran konservasi, nilai karakteristik, penyelesaian sistem linear, "
        "model predasi, model SIR, model kompetisi dan kerja sama, sistem non-homogen, kesalahan umum, latihan terpadu, "
        "jembatan ke kalkulus variasi, serta studi kasus sistem interaktif."
    ),
    "bab": [
    C01, C02, C03, C04, C05, C06,
    C07, C08, C09, C10, C11, C12,
    C13, C14, C15, C16, C17, C18,
    ],
}
