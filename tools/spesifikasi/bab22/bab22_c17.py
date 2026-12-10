# -*- coding: utf-8 -*-
"""bab22_c17.py — Bab 17 Buku 22: Latihan Terpadu Medan Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 latihan medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 latihan medan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Vector Fields*."

BAB = bab(
    "Latihan Terpadu Medan Vektor",
    "Bab ini melatih menyusun, membaca, dan mengoperasikan medan dari berbagai bentuk persamaan.",
    "Tanpa turunan medan dan tanpa integral medan; keduanya ada pada Buku 23 dan Buku 24.",
    s(
        "Latihan mengevaluasi medan pada titik",
        "Pembaca mampu mengevaluasi medan pada beberapa titik, lalu menyusun tabel nilainya.",
        ["Evaluasi pada kisi titik", "Tabel nilai dua komponen", "Contoh F = ⟨x − y, 2y⟩"],
        "Evaluasi medan pada kisi titik menghasilkan tabel nilai yang menjadi dasar gambar medan. Tabel itu diperiksa dengan "
        "membandingkan dua titik yang simetris.",
        "Pertama pilih kisi titiknya, lalu hitung komponennya, kemudian susun tabelnya, misalnya F = ⟨x − y, 2y⟩.",
        "Contoh: F = ⟨x − y, 2y⟩ pada (1, 1) bernilai ⟨0, 2⟩ dan pada (−1, −1) bernilai ⟨0, −2⟩. Latihan: lengkapi tabel pada "
        "(2, 0) dan (0, 2).",
        "Pembahasan tidak membahas medan dengan komponen trigonometri; latihan memakai komponen polinomial.",
        "Subbab ini memakai komponen medan Bab 11 dan tabel nilai Bab 5.",
        "Mengevaluasi hanya komponen pertama, sehingga arah medannya tidak terbaca.",
        S1,
    ),
    s(
        "Latihan menyusun medan dari gambar",
        "Pembaca mampu menyusun persamaan medan dari gambar, lalu mengujinya pada dua titik.",
        ["Pembacaan tanda dan besar komponen", "Penyusunan persamaan sederhana", "Contoh medan yang menjauhi titik asal"],
        "Penyusunan persamaan dari gambar memerlukan pembacaan tanda dan besar relatif komponen. Persamaan yang diperoleh diuji "
        "pada dua titik dari kuadran berbeda.",
        "Pertama baca arah panahnya, lalu susun komponennya, kemudian uji pada titik kedua, misalnya medan yang menjauhi titik "
        "asal.",
        "Contoh: panah yang menjauhi titik asal dengan panjang sebanding jarak memberi F = ⟨x, y⟩. Latihan: susun medan yang "
        "menuju titik asal.",
        "Pembahasan tidak membahas pencocokan medan dengan banyak parameter; bentuk persamaan dibatasi sederhana.",
        "Subbab ini memakai Subbab B Bab 8 dan Subbab A.",
        "Menyusun persamaan dari satu titik, sehingga tanda pada kuadran lain keliru.",
        S2,
    ),
    s(
        "Latihan operasi aritmetika medan",
        "Pembaca mampu menjalankan operasi medan, lalu memeriksa hasilnya pada satu titik.",
        ["Penjumlahan dan pengurangan medan", "Perkalian dengan fungsi skalar", "Contoh 2F − G"],
        "Operasi medan dijalankan komponen demi komponen lalu diperiksa pada satu titik. Pemeriksaan itu menangkap kesalahan "
        "komponen silang dengan cepat.",
        "Pertama kalikan tiap medan dengan skalarnya, lalu kurangkan komponennya, kemudian periksa pada satu titik, misalnya "
        "2F − G untuk F = ⟨x, 0⟩ dan G = ⟨0, y⟩.",
        "Contoh: 2F − G untuk F = ⟨x, 0⟩ dan G = ⟨0, y⟩ memberi ⟨2x, −y⟩ yang pada (1, 2) bernilai ⟨2, −2⟩. Latihan: hitung "
        "F + 3G pada titik yang sama.",
        "Pembahasan tidak membahas operasi medan dengan medan sebagai pengali; perkalian dibatasi pada fungsi skalar.",
        "Subbab ini memakai aritmetika medan Bab 9 dan hasil Subbab A pada evaluasi titik.",
        "Mengalikan hanya satu komponen dengan skalar, sehingga medan hasilnya tidak sejajar aslinya.",
        S3,
    ),
    s(
        "Latihan membedakan jenis medan",
        "Pembaca mampu membedakan jenis medan, lalu memberi alasan berdasarkan komponennya.",
        ["Medan seragam, radial, dan sirkular", "Penentuan pusat medan", "Contoh tiga medan berbeda"],
        "Latihan ini meminta penentuan jenis medan beserta alasannya. Alasan harus menyebut komponen atau pusat medan, bukan hanya "
        "nama polanya.",
        "Pertama periksa keseragamannya, lalu tentukan pusatnya bila ada, kemudian namai jenisnya, misalnya tiga medan berbeda.",
        "Contoh: ⟨2, 0⟩ seragam, ⟨x, y⟩ radial berpusat di titik asal, dan ⟨−y, x⟩ sirkular berpusat di titik asal. Latihan: "
        "tentukan jenis medan ⟨y, 0⟩.",
        "Pembahasan tidak membahas medan gabungan dua pola; bentuk itu hanya disebut pada Bab 19.",
        "Subbab ini memakai keseragaman Bab 10 serta pola medan Bab 13.",
        "Menamai medan dari gambar panahnya tanpa memeriksa komponennya.",
        S1,
    ),
    s(
        "Latihan medan konservatif secara deskriptif",
        "Pembaca mampu menguji calon medan gradien, lalu menyebutkan fungsi pembangkitnya bila ada.",
        ["Pencarian fungsi pembangkit", "Uji turunan silang sederhana", "Contoh F = ⟨2x, 2y⟩"],
        "Latihan ini mencari fungsi pembangkit medan gradien. Bila fungsi itu ditemukan, medan terbukti gradien; bila turunan "
        "silangnya tidak sama, medan bukan gradien.",
        "Pertama tebak fungsi pembangkitnya, lalu periksa gradiennya, kemudian bandingkan dengan medan yang diberikan, misalnya "
        "F = ⟨2x, 2y⟩.",
        "Contoh: F = ⟨2x, 2y⟩ dibangkitkan oleh f = x² + y² karena gradiennya sama. Latihan: cari pembangkit F = ⟨2x y, x²⟩.",
        "Pembahasan tidak membahas syarat daerah terhubung sederhana; uji dibatasi pada daerah tanpa lubang.",
        "Subbab ini memakai medan gradien Bab 12 dan hasil Subbab D.",
        "Menyimpulkan medan gradien hanya karena satu komponennya cocok.",
        S2,
    ),
    s(
        "Laporan latihan medan",
        "Pembaca mampu menyusun laporan latihan medan, lalu melengkapi keempat bagiannya.",
        ["Medan, operasi, hasil, pemeriksaan", "Pemeriksaan dengan titik uji", "Contoh laporan medan radial"],
        "Laporan latihan medan memuat medan masukan, operasi yang dipakai, hasil, dan pemeriksaan. Keempat bagian itu diperiksa "
        "sebelum laporan ditutup.",
        "Pertama tuliskan medannya, lalu operasinya, kemudian hasil dan pemeriksaannya, misalnya laporan medan radial.",
        "Contoh: laporan medan radial memuat F = ⟨x, y⟩, operasi penormalan, hasil r̂, dan pemeriksaan panjang satu. Latihan: "
        "susun laporan untuk medan sirkular.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada empat bagian itu.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan medan.",
        "Melaporkan hasil operasi tanpa menyertakan titik uji pemeriksaannya.",
        S3,
    ),
)
