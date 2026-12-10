# -*- coding: utf-8 -*-
"""bab27_c18.py — Bab 18 Buku 27: Studi Kasus Integral Sulit dengan Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 studi kasus."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with Stokes*."

BAB = bab(
    "Studi Kasus: Menyelesaikan Integral Sulit dengan Stokes",
    "Bab ini menuntun penyelesaian integral garis tertutup yang sulit melalui jalur permukaan.",
    "Kasus dibatasi pada lintasan planar pada bidang miring dan permukaan paraboloid dengan batas lingkaran.",
    s(
        "Membaca soal lintasan kasus",
        "Pembaca mampu membaca soal, lalu menilai kesulitan jalur garisnya.",
        ["Lintasan bersegmen pada bidang miring", "Komponen berpangkat tinggi", "Contoh tiga segmen"],
        "Soal kasus memuat lintasan bersegmen dengan komponen berpangkat tinggi sehingga jalur garisnya panjang. Penilaian itu menjadi "
        "alasan pemakaian teorema Stokes.",
        "Pertama tuliskan lintasan dan medannya, lalu nilai beban jalur garisnya, kemudian catat permukaan pembentangnya, misalnya tiga "
        "segmen.",
        "Contoh: lintasan tiga segmen dengan komponen berpangkat tiga menuntut tiga integral panjang. Latihan: nilai beban soal pada "
        "lingkaran dengan komponen berpangkat dua.",
        "Pembahasan tidak membahas lintasan yang tidak planar; kasus memakai lintasan planar.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 1.",
        "Memilih jalur garis tanpa menilai bebannya lebih dulu.",
        S1,
    ),
    s(
        "Menghitung curl medan kasus",
        "Pembaca mampu menghitung curl, lalu menyederhanakannya sebelum mencari permukaan.",
        ["Curl dengan suku silang", "Penyederhanaan integrannya", "Contoh medan z² i − 3x y j + x³ y³ k"],
        "Curl medan kasus dihitung lebih dulu lalu disederhanakan. Hasilnya menentukan bentuk integrannya pada permukaan yang dipilih.",
        "Pertama hitung curl-nya, lalu kelompokkan sukunya, kemudian sederhanakan, misalnya medan "
        "z² i − 3x y j + x³ y³ k.",
        "Contoh: medan z² i − 3x y j + x³ y³ k memiliki curl dengan komponen yang saling menghapus pada permukaan paraboloid tertentu. "
        "Latihan: hitung curl medan ⟨x² y, y² z, z² x⟩.",
        "Pembahasan tidak membahas penyederhanaan dengan identitas vektor; curl dihitung langsung.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 6.",
        "Melangkah ke permukaan tanpa menyederhanakan curl lebih dahulu.",
        S2,
    ),
    s(
        "Memilih permukaan penutup kasus",
        "Pembaca mampu memilih permukaan, lalu menyusun normal dan faktornya.",
        ["Bidang miring dari tiga titik", "Paraboloid dengan batas lingkaran", "Contoh dua pilihan"],
        "Permukaan kasus dipilih yang paling ringan, misalnya bidang miring dari titik sudut lintasan atau cakram mendatar di dalam "
        "paraboloid. Normal dan faktor luasnya dihitung setelah pilihan ditetapkan.",
        "Pertama susun kandidat permukaannya, lalu hitung normalnya, kemudian pilih yang paling sederhana, misalnya dua pilihan.",
        "Contoh: lintasan pada z = 5 − x² − y² di atas z = 1 dapat dibentangi cakram datar di z = 1 berjari-jari 2. Latihan: pilih "
        "permukaan untuk lintasan pada bidang z = x + y.",
        "Pembahasan tidak membahas permukaan yang tidak dapat diproyeksikan tunggal; kasus memakai cakram dan bidang.",
        "Subbab ini memakai Subbab A sampai B dan Subbab B Bab 5.",
        "Memilih permukaan lengkung padahal cakram datar sudah membentangi lintasan.",
        S3,
    ),
    s(
        "Menghitung hasil dan menafsirkannya",
        "Pembaca mampu menghitung hasil, lalu menafsirkan tandanya.",
        ["Integral permukaan dengan normal tetap", "Tafsir tanda hasil", "Contoh hasil nol"],
        "Hasil integral permukaan kasus dihitung dengan normal tetap sehingga integrannya sederhana. Tandanya ditafsirkan menurut arah "
        "normal dan arah batas yang dipilih.",
        "Pertama hitung integrannya, lalu kalikan dengan luas permukaannya, kemudian tafsirkan tandanya, misalnya hasil nol.",
        "Contoh: medan z² i − 3x y j + x³ y³ k pada paraboloid dengan batas lingkaran berjari-jari 2 memberi hasil 0. Latihan: "
        "tafsirkan hasil 12 pada kasus bidang miring.",
        "Pembahasan tidak membahas hasil dengan komponen curl yang saling menghapus; bentuknya dijelaskan pada contoh.",
        "Subbab ini memakai Subbab C dan Subbab C Bab 3.",
        "Membuang tanda negatif sehingga arah putarannya tertukar.",
        S1,
    ),
    s(
        "Verifikasi dua jalur dan laporan kasus",
        "Pembaca mampu memverifikasi hasil, lalu menyusun laporan kasusnya.",
        ["Verifikasi dengan jalur garis", "Pemeriksaan tanda dan satuan", "Contoh laporan kasus"],
        "Hasil kasus diverifikasi dengan menghitung jalur garis pada satu segmen atau dengan permukaan pengganti. Laporan memuat soal, "
        "curl, permukaan, hasil, dan verifikasinya.",
        "Pertama verifikasi hasilnya, lalu susun laporannya, kemudian periksa tanda dan satuannya, misalnya laporan kasus.",
        "Contoh: laporan memuat curl tersederhanakan, permukaan cakram, hasil 0, dan verifikasi melalui satu segmen. Latihan: susun "
        "laporan untuk kasus bidang miring.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan orientasi tidak terlacak.",
        S2,
    ),
)
