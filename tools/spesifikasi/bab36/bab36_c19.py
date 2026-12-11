# -*- coding: utf-8 -*-
"""bab36_c19.py — Bab 19 Buku 36: Jembatan ke Sistem PDB: Fase dan Kestabilan Bersama."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, pengubahan persamaan orde tinggi menjadi sistem."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem padanan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan pengubahan orde."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah fase dan kestabilan bersama."

BAB = bab(
    "Jembatan ke Sistem PDB: Fase dan Kestabilan Bersama",
    "Bab ini mengubah persamaan orde tinggi menjadi sistem persamaan orde satu, lalu menunjukkan bahwa kestabilan yang "
    "dibaca dari akar karakteristik sepadan dengan kestabilan sistem itu.",
    "Pembahasan dibatasi pada pengubahan dan pembacaan kestabilan. Analisis bidang fase secara penuh menjadi urusan Buku 37.",
    s(
        "Mengubah persamaan orde tinggi menjadi sistem",
        "Pembaca mampu mengubah satu persamaan orde tinggi menjadi sistem orde satu.",
        ["Peubah fase", "Turunan berantai", "Jumlah persamaan"],
        "Pengubahan dilakukan dengan menetapkan peubah fase sebagai turunan-turunan berturut-turut. Persamaan orde n berubah "
        "menjadi sistem n persamaan orde satu.",
        "Tetapkan peubah fase, tulis turunannya, lalu susun sistemnya dan periksa jumlah persamaannya.",
        "Contoh: y'' + y = 0 menjadi y' = v dan v' = −y. Latihan: ubah y'' + 3y' + 2y = 0 menjadi sistem.",
        "Pembahasan tidak membahas sistem tak linear; pengubahan pada persamaan linear dipakai.",
        "Subbab ini melanjutkan seluruh metode Bab 2 sampai Bab 13 dan membuka jembatan ke Buku 37.",
        "Menetapkan peubah fase tanpa menuliskan turunannya sehingga sistemnya tidak lengkap.",
        S4,
    ),
    s(
        "Membaca titik tetap dari sistem",
        "Pembaca mampu menentukan titik tetap sistem hasil pengubahan.",
        ["Turunan nol", "Titik asal", "Tafsiran"],
        "Titik tetap sistem dicari dengan menetapkan semua turunan sama dengan nol. Untuk persamaan linear homogen, titik "
        "tetapnya adalah titik asal pada ruang fase.",
        "Tetapkan turunan nol, selesaikan sistemnya, lalu tafsirkan titik tetap itu pada model asalnya.",
        "Contoh: sistem y' = v dan v' = −y memiliki titik tetap di (0, 0) yang sepadan dengan kesetimbangan. Latihan: cari titik "
        "tetap untuk sistem dari y'' + 3y' + 2y = 0.",
        "Pembahasan tidak membahas titik tetap sistem tak linear; sistem linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah pembacaan.",
        "Mencari titik tetap dengan menetapkan peubah fase nol, bukan turunannya.",
        S1,
    ),
    s(
        "Kesepadanan akar dan kestabilan sistem",
        "Pembaca mampu menunjukkan kesepadanan akar karakteristik dengan kestabilan sistem.",
        ["Akar dan nilai eigen", "Tanda bagian real", "Kesimpulan sama"],
        "Matriks sistem hasil pengubahan memiliki nilai eigen yang sama dengan akar karakteristik persamaan asalnya. Karena itu "
        "kesimpulan kestabilan dari akar karakteristik sepadan dengan kesimpulan dari nilai eigen.",
        "Susun matriks sistemnya, bandingkan nilai eigennya dengan akar karakteristik, lalu simpulkan kestabilannya.",
        "Contoh: persamaan dengan akar −1 ± 2i menghasilkan matriks dengan nilai eigen −1 ± 2i sehingga keduanya stabil. "
        "Latihan: bandingkan untuk akar −2 dan −3.",
        "Pembahasan tidak membahas nilai eigen berulang yang tidak diagonalisabel; kasus sederhana dipakai.",
        "Subbab ini melanjutkan Subbab B dan kestabilan Bab 13.",
        "Menganggap kedua sudut pandang dapat memberi kesimpulan berbeda pada sistem yang sama.",
        S3,
    ),
    s(
        "Gambar fase sederhana",
        "Pembaca mampu menggambar sketsa fase untuk sistem orde dua sederhana.",
        ["Arah lintasan", "Bentuk lintasan", "Pusat dan spiral"],
        "Sketsa fase memperlihatkan lintasan solusi pada bidang peubah fase. Akar kompleks memberi lintasan spiral menuju atau "
        "menjauhi titik asal, sedangkan akar imajiner murni memberi lintasan melingkar.",
        "Tentukan jenis akarnya, tentukan arah lintasannya, lalu gambar beberapa lintasan dari syarat awal berbeda.",
        "Contoh: akar ±3i memberi lintasan melingkar mengelilingi titik asal. Latihan: gambar lintasan untuk akar −1 ± 2i.",
        "Pembahasan tidak membahas kestabilan struktural; sketsa sederhana yang dilatih.",
        "Subbab ini melanjutkan Subbab C dan menjadi bekal Buku 37.",
        "Menggambar lintasan yang saling berpotongan, padahal lintasan solusi tidak berpotongan.",
        S4,
    ),
    s(
        "Apa yang dilanjutkan di Buku 37",
        "Pembaca mampu menyebutkan hal yang akan dilanjutkan pada buku berikutnya.",
        ["Sistem linear", "Bidang fase penuh", "Model multivariabel"],
        "Buku 37 melanjutkan pembahasan sistem linear, analisis bidang fase secara penuh, dan model multivariabel seperti "
        "interaksi dua populasi. Bab ini hanya menyiapkan pengubahan dan pembacaan awal.",
        "Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan judul bab pada buku berikutnya.",
        "Contoh: pengubahan orde tinggi menjadi sistem sudah diperoleh, sedangkan analisis bidang fase penuh belum. Latihan: "
        "sebutkan dua model multivariabel yang mungkin dibahas.",
        "Pembahasan tidak membahas isi Buku 37 secara rinci; hanya kaitannya yang ditunjukkan.",
        "Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20.",
        "Menganggap pengubahan menjadi sistem sudah menyelesaikan seluruh persoalan sistem.",
        S2,
    ),
)
