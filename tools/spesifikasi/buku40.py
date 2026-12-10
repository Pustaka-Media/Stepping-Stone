# -*- coding: utf-8 -*-
"""buku40.py — Spesifikasi isi Blueprint Buku 40."""

from _umum import bab_batas as bab
from bab40.bab40_c01 import BAB as C01
from bab40.bab40_c02 import BAB as C02
from bab40.bab40_c03 import BAB as C03
from bab40.bab40_c04 import BAB as C04
from bab40.bab40_c05 import BAB as C05
from bab40.bab40_c06 import BAB as C06
from bab40.bab40_c07 import BAB as C07
from bab40.bab40_c08 import BAB as C08
from bab40.bab40_c09 import BAB as C09
from bab40.bab40_c10 import BAB as C10
from bab40.bab40_c11 import BAB as C11
from bab40.bab40_c12 import BAB as C12
from bab40.bab40_c13 import BAB as C13
from bab40.bab40_c14 import BAB as C14
from bab40.bab40_c15 import BAB as C15
from bab40.bab40_c16 import BAB as C16
from bab40.bab40_c17 import BAB as C17
from bab40.bab40_c18 import BAB as C18
from bab40.bab40_c19 import BAB as C19
from bab40.bab40_c20 import BAB as C20
from bab40.bab40_c21 import BAB as C21
BUKU = {
    "nomor": "40",
    "judul": "Pemodelan dengan Kalkulus",
    "folder": "06. Kalkulus Terapan dan Lanjutan",
    "catatan_berkas": (
        "Batas: siklus pemodelan dan studi kasus yang memakai alat kalkulus satu hingga multivariabel; teori lengkap alat tersebut "
        "menjadi milik Buku 03–35 sesuai topiknya, optimasi model operasional menjadi milik cabang Matematika Terapan."
    ),
    "daftar_bab_catatan": (
        "Buku ini menutup rangkaian kalkulus terapan dengan siklus pemodelan. Rangkaiannya meliputi proses pemodelan dari masalah "
        "ke persamaan dan kembali, variabel, asumsi, dan skala, model proporsional dan kebalikan, lintasan parabola proyektil, "
        "fungsi tangga dan biaya diskret, fungsi periodik, verifikasi terhadap data, pembacaan data dan kesalahan pengukuran, "
        "kalibrasi parameter, model ekonomi sederhana, model aliran, pilihan diskret atau kontinu, kesalahan formulasi, analisis "
        "sensitivitas, iterasi perbaikan, pengomunikasian model, peta keputusan, latihan formulasi, tinjauan dari persamaan ke "
        "keputusan, latihan validasi lintas topik, serta studi kasus lengkap."
    ),
    "bab": [
    C01, C02, C03, C04, C05, C06,
    C07, C08, C09, C10, C11, C12,
    C13, C14, C15, C16, C17, C18,
    C19, C20, C21,
    ],
}
