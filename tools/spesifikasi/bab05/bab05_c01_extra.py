# -*- coding: utf-8 -*-
"""bab05_c01_extra.py — Subbab F tambahan Bab 1 Buku 05 (variasi Pasal 7)."""

from _umum import s

S6 = s(
    "Ringkasan kosakata dan peta alat optimasi",
    "Pembaca mampu memetakan setiap pertanyaan optimasi ke alat yang tersedia pada buku ini, "
    "lalu menyebutkan bab tempat alat itu dibangun.",
    [
        "Peta empat pertanyaan: apakah ada kendala, apakah kendalanya dapat diselesaikan, apakah "
        "selangnya tertutup, dan apakah selesaian eksaknya tersedia",
        "Peta lima alat: prosedur selang tertutup, substitusi, pengali Lagrange, Newton dan sekan, "
        "serta metode gradien",
        "Peta bab rujukan tiap alat beserta batasnya",
    ],
    "Peta alat adalah daftar pertanyaan yang menuntun pemilihan metode: tanpa kendala memakai "
    "prosedur selang tertutup Bab 4, dengan kendala yang dapat diselesaikan memakai substitusi "
    "Bab 14, kendala yang tidak dapat diselesaikan memakai pengali Lagrange Bab 15, selesaian "
    "eksak yang tidak tersedia memakai Newton atau sekan Bab 17, dan masalah berdimensi banyak "
    "memakai metode gradien Bab 18.",
    "Pertama tandai ada tidaknya kendala pada soal, lalu periksa apakah kendalanya dapat "
    "diselesaikan terhadap satu peubah, kemudian periksa apakah selesaian eksaknya tersedia, dan "
    "terakhir pilih alat yang sesuai dengan urutan itu, misalnya memaksimumkan x·y dengan "
    "x + y = 10 memakai substitusi Bab 14.",
    "Contoh: kotak bervolume tetap dengan bahan terbatas memakai prosedur selang tertutup setelah "
    "kendalanya dipakai, sedangkan kendala x³ + y³ + xy = 4 memaksa pemakaian pengali Lagrange "
    "Bab 15. Latihan: sebutkan alat dan babnya untuk soal memaksimumkan laba dengan kapasitas "
    "produksi yang terbatas.",
    "Peta ini hanya mencakup alat yang dibangun pada Buku 05; masalah dengan kendala "
    "pertidaksamaan banyak dan masalah tak linear berskala besar tidak dibahas di rumpun ini dan "
    "menjadi bahan Aljabar Linier Buku 18 serta Ilmu Komputer Buku 33.",
    "Subbab ini menutup Bab 1 dengan pandangan menyeluruh, sehingga pembaca mengetahui bahwa "
    "setiap bab berikutnya menempati satu kotak pada peta ini.",
    "Memilih alat yang paling baru dipelajari untuk semua soal, tanpa memeriksa bentuk kendalanya "
    "lebih dahulu.",
    "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
    "(2005), Bab 12 peta metode optimasi berkendala.",
)
