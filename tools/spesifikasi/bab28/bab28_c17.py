# -*- coding: utf-8 -*-
"""bab28_c17.py — Bab 17 Buku 28: Studi Kasus Masalah Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 studi kasus."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with Gauss*."

BAB = bab(
    "Studi Kasus: Menyelesaikan Masalah Medan dengan Teorema Gauss",
    "Bab ini menuntun analisis lengkap satu masalah medan dari menyusun permukaan sampai verifikasi akhir.",
    "Kasus dibatasi pada medan bidang berkomponen linear dan volume berbatas tabung dengan penutup paraboloid atau datar.",
    s(
        "Membaca masalah medan kasus",
        "Pembaca mampu membaca masalah, lalu menyebutkan besaran yang akan dicari.",
        ["Medan dan volume kasus", "Besaran yang dicari", "Contoh medan berdivergensi tetap"],
        "Masalah kasus menyajikan medan dan volume yang sudah ditentukan. Besaran yang dicari adalah fluks keluar dan tafsiran sumber di "
        "dalamnya.",
        "Pertama tuliskan medan dan volumenya, lalu catat besaran yang dicari, kemudian susun rencana langkahnya, misalnya medan "
        "berdivergensi tetap.",
        "Contoh: medan berdivergensi 1 pada tabung dan paraboloid meminta fluks keluar serta tafsiran sumbernya. Latihan: catat besaran "
        "untuk medan berdivergensi bergantung posisi.",
        "Pembahasan tidak membahas medan bersingularitas; kasus memakai medan halus.",
        "Subbab ini memakai Subbab A Bab 1 dan Subbab B Bab 2.",
        "Melewati pencatatan volume sehingga batas integralnya tidak jelas.",
        S1,
    ),
    s(
        "Menyusun permukaan tertutup kasus",
        "Pembaca mampu menyusun permukaan, lalu memastikan ketertutupannya.",
        ["Sisi lengkung dan penutup", "Pemeriksaan ketertutupan", "Contoh tabung dengan paraboloid"],
        "Permukaan kasus disusun dari sisi lengkung dan penutupnya. Ketertutupan diperiksa sebelum teorema dipakai.",
        "Pertama daftar bagian permukaannya, lalu periksa ketertutupannya, kemudian tentukan normalnya, misalnya tabung dengan "
        "paraboloid.",
        "Contoh: tabung dengan penutup paraboloid z = 4 − 3r² dan alas datar membentuk permukaan tertutup. Latihan: susun permukaan "
        "untuk tabung dengan penutup setengah bola.",
        "Pembahasan tidak membahas permukaan dengan lebih dari tiga bagian; kasus dibatasi tiga bagian.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 3.",
        "Melewati alas datar sehingga permukaannya tidak tertutup.",
        S2,
    ),
    s(
        "Menghitung divergensi dan integral volume",
        "Pembaca mampu menghitung divergensi, lalu mengintegralkannya atas volume.",
        ["Divergensi medan linear", "Batas volume silinder", "Contoh volume 5π/2"],
        "Divergensi medan linear pada kasus biasanya tetap sehingga integral volumenya sekedar volume kali tetapan. Batas volumenya "
        "disusun dalam koordinat silinder.",
        "Pertama hitung divergensinya, lalu susun batas volumenya, kemudian integralkan, misalnya medan berdivergensi 1.",
        "Contoh: medan berdivergensi 1 pada volume 5π/2 memberi fluks 5π/2. Latihan: hitung untuk medan berdivergensi 2 pada volume "
        "yang sama.",
        "Pembahasan tidak membahas batas paraboloid yang memotong tabungnya; kasus memakai potongan mendatar.",
        "Subbab ini memakai Subbab B dan integral lipat tiga Buku 19 Bab 6.",
        "Memakai luas permukaan sebagai pengganti volume pada integralnya.",
        S3,
    ),
    s(
        "Menafsirkan hasil dan sumbernya",
        "Pembaca mampu menafsirkan hasil, lalu menentukan sebaran sumbernya.",
        ["Fluks sebagai sumber bersih", "Sebaran sumber merata", "Contoh tafsiran kasus"],
        "Fluks hasil kasus ditafsirkan sebagai sumber bersih di dalam volume. Karena divergensinya tetap, sumbernya tersebar merata di "
        "seluruh volume.",
        "Pertama baca tanda fluksnya, lalu hubungkan dengan divergensinya, kemudian simpulkan sebarannya, misalnya tafsiran kasus.",
        "Contoh: fluks 5π/2 dengan volume 5π/2 menandakan sumber merata berkerapatan 1. Latihan: tafsirkan hasil 5π untuk volume yang "
        "sama.",
        "Pembahasan tidak membahas rekonstruksi sebaran dari data permukaan; tafsiran dibatasi pada kerapatan tetap.",
        "Subbab ini memakai Subbab C dan Subbab A Bab 8.",
        "Menyimpulkan sumber terpusat padahal divergensinya tetap.",
        S1,
    ),
    s(
        "Verifikasi dan laporan kasus",
        "Pembaca mampu memverifikasi hasil, lalu menyusun laporan kasusnya.",
        ["Verifikasi dengan satu bagian permukaan", "Pemeriksaan tanda dan satuan", "Contoh laporan kasus"],
        "Hasil kasus diverifikasi dengan menghitung satu bagian permukaan secara langsung atau membandingkan dua jalur. Laporan memuat "
        "medan, permukaan, hasil, verifikasi, dan tafsirannya.",
        "Pertama verifikasi hasilnya, lalu susun laporannya, kemudian periksa tanda dan satuannya, misalnya laporan kasus.",
        "Contoh: laporan memuat divergensi 1, volume 5π/2, hasil 5π/2, verifikasi melalui alas datar, dan tafsiran sumber merata. "
        "Latihan: susun laporan untuk kasus tabung dengan penutup setengah bola.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan normal tidak terlacak.",
        S2,
    ),
    s(
        "Membandingkan kasus dengan medan berdivergensi nol",
        "Pembaca mampu membandingkan dua medan, lalu menjelaskan hasil fluks nol.",
        ["Medan berdivergensi nol pada volume kasus", "Fluks total nol", "Contoh medan penyeimbang"],
        "Medan berdivergensi nol pada volume kasus memberi fluks total nol meski alirannya tidak nol. Perbandingan dengan medan kasus "
        "utama memperlihatkan peran divergensi.",
        "Pertama hitung divergensinya, lalu periksa keseimbangannya, kemudian hitung fluksnya, misalnya medan penyeimbang.",
        "Contoh: medan ⟨x, −y, 0⟩ pada volume kasus memberi fluks nol. Latihan: periksa medan ⟨2x, −2y, 0⟩ pada volume yang sama.",
        "Pembahasan tidak membahas medan dengan divergensi berubah tanda; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A sampai D dan Subbab A Bab 8.",
        "Menyimpulkan tidak ada aliran karena fluks totalnya nol.",
        S3,
    ),
)
