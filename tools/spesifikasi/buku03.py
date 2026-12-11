# -*- coding: utf-8 -*-
"""buku03.py — Spesifikasi isi Blueprint Buku 03."""

from _umum import bab
from bab03.bab03_c01 import BAB as C01
from bab03.bab03_c02 import BAB as C02
from bab03.bab03_c03 import BAB as C03
from bab03.bab03_c04 import BAB as C04
from bab03.bab03_c05 import BAB as C05
from bab03.bab03_c06 import BAB as C06
from bab03.bab03_c07 import BAB as C07
from bab03.bab03_c08 import BAB as C08
from bab03.bab03_c09 import BAB as C09
from bab03.bab03_c10 import BAB as C10
from bab03.bab03_c11 import BAB as C11
from bab03.bab03_c12 import BAB as C12
from bab03.bab03_c13 import BAB as C13
from bab03.bab03_c14 import BAB as C14
from bab03.bab03_c15 import BAB as C15
from bab03.bab03_c16 import BAB as C16
from bab03.bab03_c17 import BAB as C17
from bab03.bab03_c18 import BAB as C18

BUKU = {
    "nomor": "03",
    "judul": (
        "Limit dan Kekontinuan"
    ),
    "folder": "01. Fondasi dan Kalkulus Diferensial",
    "catatan_berkas": (
        "Batas: konsep limit dan kekontinuan tingkat kalkulus lewat grafik, tabel, dan teorema dasar, "
        "tanpa bukti epsilon-delta; bukti formal menjadi milik Buku 39, turunan dan integral menjadi "
        "milik Buku 04 dan 09."
    ),
    "daftar_bab_catatan": (
        "Daftar bab Buku 03: Bab 1 Pengertian limit sebagai pendekatan terukur; Bab 2 Definisi "
        "epsilon-delta dan urutan kuantornya; Bab 3 Limit satu sisi dan syarat keterbatasan limit; "
        "Bab 4 Teknik pembuktian limit dan penolakannya; Bab 5 Bentuk tak tentu 0/0 dan pembatalan "
        "faktor sekutu; Bab 6 Teorema apit dan batas geometris; Bab 7 Limit trigonometri khusus dan "
        "syarat radian; Bab 8 Teorema nilai antara dan keberadaan akar; Bab 9 Kekontinuan satu titik "
        "dan klasifikasi diskontinuitas; Bab 10 Diskontinuitas loncat, fungsi sepotong, dan nilai "
        "mutlak; Bab 11 Hukum aljabar limit dan limit komposisi; Bab 12 Perilaku tak hingga dua arah; "
        "Bab 13 Kekontinuan hasil operasi dan fungsi elementer; Bab 14 Kriteria keberadaan limit "
        "melalui kemonotonan; Bab 15 Bentuk berulang, bersarang, dan rekursif; Bab 16 Teorema nilai "
        "ekstrem dan kekontinuan seragam; Bab 17 Sintesis: memilih alat dan menilai klaim limit; Bab "
        "18 Peta Alat Limit dan Latihan Terpadu Kekontinuan. Ke-18 bab itu seluruhnya menjadi cakupan "
        "buku ini, dan tiap bab menyatakan batasnya pada paragraf Catatan."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18,
    ],
}
