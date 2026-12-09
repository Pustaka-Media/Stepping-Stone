"""_umum.py — Pembantu penulisan spesifikasi Brief.

Bentuk satu Brief (8 label, urutan tetap sesuai PANDUAN Aturan 3):
Tujuan, Poin bahasan, Definisi & notasi, Rumus & prosedur,
Contoh & latihan, Batas Cakupan, Keterkaitan, Kesalahan umum.
"""

from __future__ import annotations


def s(judul, tujuan, poin, definisi, prosedur, contoh, batas, kait, salah, sumber):
    return {
        "judul": judul,
        "tujuan": tujuan,
        "poin": poin,
        "definisi_notasi": definisi,
        "prosedur": prosedur,
        "contoh": contoh,
        "batas": batas,
        "keterkaitan": kait,
        "kesalahan": salah,
        "sumber": sumber,
    }


def bab(judul, catatan, *subbab):
    return (judul, catatan, list(subbab))
