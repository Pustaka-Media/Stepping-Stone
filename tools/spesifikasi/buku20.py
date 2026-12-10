# -*- coding: utf-8 -*-
"""buku20.py — Spesifikasi isi Blueprint Buku 20."""

from _umum import bab_batas as bab
from bab20.bab20_c01 import BAB as C01
from bab20.bab20_c02 import BAB as C02
from bab20.bab20_c03 import BAB as C03
from bab20.bab20_c04 import BAB as C04
from bab20.bab20_c05 import BAB as C05
from bab20.bab20_c06 import BAB as C06
from bab20.bab20_c07 import BAB as C07
from bab20.bab20_c08 import BAB as C08
from bab20.bab20_c09 import BAB as C09
from bab20.bab20_c10 import BAB as C10
from bab20.bab20_c11 import BAB as C11
from bab20.bab20_c12 import BAB as C12
from bab20.bab20_c13 import BAB as C13
from bab20.bab20_c14 import BAB as C14
from bab20.bab20_c15 import BAB as C15
from bab20.bab20_c16 import BAB as C16
from bab20.bab20_c17 import BAB as C17
from bab20.bab20_c18 import BAB as C18
from bab20.bab20_c19 import BAB as C19

BUKU = {
    "nomor": "20",
    "judul": "Koordinat Polar, Silinder, dan Bola dalam Integrasi",
    "folder": "03. Kalkulus Multivariabel",
    "catatan_berkas": (
        "Batas: penerapan koordinat kutub, silinder, dan bola pada integral lipat; teknik integral lipat umum menjadi "
        "milik Buku 19 dan kegeometrian statis murni menjadi milik cabang Geometri."
    ),
    "daftar_bab_catatan": (
        "Buku ini menyusun koordinat khusus untuk integrasi: konversi kutub beserta grafik dan luas daerahnya, integral "
        "lipat kutub dengan Jacobian r, konik dalam bentuk fokus-garis arah, pengantar dan integral silinder serta bola, "
        "volume bangun simetris, penentuan batas efisien, peta pemilihan koordinat, faktor Jacobian tiap sistem, aplikasi "
        "luas dan volume radial, kesalahan umum konversi, latihan terpadu kutub serta silinder dan bola, estimasi dan "
        "verifikasi hasil, latihan lintas topik, dan studi kasus pemilihan sistem koordinat."
    ),
    "bab": [
        C01, C02, C03, C04, C05, C06, C07, C08, C09,
        C10, C11, C12, C13, C14, C15, C16, C17, C18, C19,
    ],
}
