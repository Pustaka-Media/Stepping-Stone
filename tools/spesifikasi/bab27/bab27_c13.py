# -*- coding: utf-8 -*-
"""bab27_c13.py — Bab 13 Buku 27: Latihan Terpadu Teorema Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 latihan gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Stokes' Theorem*."

BAB = bab(
    "Latihan Terpadu Teorema Stokes",
    "Bab ini menggabungkan perhitungan curl, parameterisasi permukaan, dan lintasan dalam satu rangkaian.",
    "Tanpa latihan pada permukaan tertutup; bentuk itu menjadi latihan Buku 28 Bab 11.",
    s(
        "Latihan permukaan datar sederhana",
        "Pembaca mampu menghitung curl dan permukaan, lalu memeriksanya dengan jalur garis.",
        ["Curl tetap pada bidang datar", "Unsur luas bidang datar", "Contoh cakram satuan"],
        "Latihan pertama memakai bidang datar sehingga unsur luasnya sederhana. Hasilnya diperiksa melalui jalur garis pada lingkaran "
        "batasnya.",
        "Pertama hitung curl-nya, lalu susun unsur luas bidangnya, kemudian periksa dengan jalur garisnya, misalnya cakram satuan.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π dari kedua jalur. Latihan: hitung medan ⟨−3y, 3x, 0⟩ pada cakram "
        "yang sama.",
        "Pembahasan tidak membahas bidang miring pada latihan ini; bentuknya ada pada Subbab C.",
        "Subbab ini memakai Subbab A Bab 6 dan Subbab A Bab 9.",
        "Menghilangkan unsur luas sehingga hasilnya hanya integrannya.",
        S1,
    ),
    s(
        "Latihan permukaan paraboloid",
        "Pembaca mampu menyusun parameterisasi, lalu menghitung integrannya.",
        ["Normal berubah arah", "Batas proyeksi cakram", "Contoh z = 4 − x² − y²"],
        "Latihan ini memakai permukaan lengkung dengan normal yang berubah. Hasilnya diperiksa dengan batas proyeksi berbentuk cakram.",
        "Pertama parameterisasi permukaannya, lalu susun normalnya, kemudian hitung integralnya, misalnya z = 4 − x² − y².",
        "Contoh: paraboloid di atas cakram satuan dengan medan bercurl tetap memberi hasil sederhana. Latihan: hitung dengan medan "
        "⟨−2y, 2x, 0⟩.",
        "Pembahasan tidak membahas paraboloid yang terpotong miring; latihan memakai potongan mendatar.",
        "Subbab ini memakai Subbab B Bab 7 dan Subbab A Bab 8.",
        "Memakai faktor unsur luas bidang datar pada permukaan lengkung.",
        S2,
    ),
    s(
        "Latihan lintasan pada bidang miring",
        "Pembaca mampu menyusun bidang penutup, lalu menghitung hasilnya.",
        ["Normal bidang miring", "Faktor proyeksi", "Contoh segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1)"],
        "Latihan ini menuntut penyusunan bidang penutup dari lintasan tiga titik. Normal dan faktor proyeksinya dihitung lebih dulu "
        "agar integrannya sederhana.",
        "Pertama susun bidangnya, lalu hitung normal dan faktornya, kemudian hitung integrannya, misalnya segitiga bersudut tiga "
        "titik.",
        "Contoh: medan dengan curl (2z − 1) j pada bidang x + y + z = 1 memberi hasil yang terverifikasi. Latihan: hitung medan "
        "⟨z², y², x⟩ pada segitiga yang sama.",
        "Pembahasan tidak membahas lintasan dengan lebih dari tiga titik; latihan memakai segitiga.",
        "Subbab ini memakai Subbab C Bab 9 dan Subbab A Bab 5.",
        "Memakai normal bidang datar xy padahal bidangnya miring.",
        S3,
    ),
    s(
        "Latihan permukaan tabung terbuka",
        "Pembaca mampu menghitung di permukaan lengkung, lalu membandingkannya dengan permukaan datar.",
        ["Parameterisasi tabung", "Dua permukaan dengan batas sama", "Contoh tabung terbuka"],
        "Latihan ini membandingkan hasil pada tabung terbuka dengan hasil pada cakram datar yang batasnya sama. Kesamaan hasil itu "
        "memeriksa kebenaran parameterisasinya.",
        "Pertama hitung pada tabung, lalu pada cakram datarnya, kemudian bandingkan hasilnya, misalnya tabung terbuka.",
        "Contoh: tabung terbuka berjari-jari 1 dan cakram datar memberi hasil yang sama untuk medan bercurl tetap. Latihan: hitung "
        "untuk tabung berjari-jari 2.",
        "Pembahasan tidak membahas tabung dengan penutup di kedua ujungnya; bentuk itu permukaan tertutup.",
        "Subbab ini memakai Subbab A Bab 8 dan Subbab A Bab 11.",
        "Memakai parameterisasi tabung yang arah normalnya ke dalam.",
        S1,
    ),
    s(
        "Latihan gabungan dan laporan hasil",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        ["Curl, permukaan, hasil, verifikasi, tafsiran", "Pemeriksaan tiap bagian", "Contoh laporan lengkap"],
        "Laporan latihan memuat curl medan, permukaan yang dipilih, hasil hitung, verifikasi, dan tafsiran. Kelima bagian itu "
        "diperiksa sebelum laporan ditutup.",
        "Pertama tuliskan curl-nya, lalu permukaannya, kemudian hasil, verifikasi, dan tafsirannya, misalnya laporan lengkap.",
        "Contoh: laporan memuat curl tetap, permukaan cakram, hasil 2π, verifikasi jalur garis, dan tafsiran putaran. Latihan: susun "
        "laporan untuk latihan paraboloid.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan orientasi tidak terlacak.",
        S2,
    ),
)
