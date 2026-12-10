# -*- coding: utf-8 -*-
"""bab19_c09.py — Bab 9 Buku 19: Massa dan Pusat Massa Bidang dengan Kepadatan Titik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa dan pusat massa."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa bidang."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian massa dan pusat massa."

BAB = bab(
    "Massa dan Pusat Massa Bidang dengan Kepadatan Titik",
    "Bab ini menghitung massa dan letak pusat massa bidang yang kepadatannya bervariasi. Bab ini pemilik kepadatan "
    "dua peubah umum beserta massa dan pusat massa bidang yang tidak tereduksi.",
    "Momen inersia hanya disinggung sebagai perluasan; pembahasan rincinya di luar cakupan buku ini.",
    s(
        "Massa pelat dengan kepadatan dua peubah",
        "Pembaca mampu menghitung massa pelat dengan kepadatan dua peubah, lalu menafsirkan satuannya.",
        [
            "Kepadatan sebagai fungsi dua peubah",
            "Integral kepadatan pada wilayah pelat",
            "Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2",
        ],
        "Massa pelat sama dengan integral lipat kepadatannya pada wilayah pelat. Kepadatan bersatuan massa per luas, "
        "sehingga hasilnya bersatuan massa.",
        "Pertama tentukan wilayah pelatnya, lalu tuliskan kepadatannya, kemudian integralkan pada wilayah itu, misalnya "
        "kepadatan x + y pada persegi 0 ≤ x, y ≤ 2.",
        "Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi massa 8 satuan massa. Latihan: hitung massa kepadatan "
        "2x pada persegi yang sama.",
        "Pembahasan tidak membahas pelat yang kepadatannya tidak kontinu; kepadatan selalu dianggap kontinu.",
        "Subbab ini memakai kepadatan Buku 16 Bab 14 dan integral lipat Bab 2.",
        "Mengalikan kepadatan di satu titik dengan luas pelat, padahal kepadatannya berubah antartitik.",
        S1,
    ),
    s(
        "Momen terhadap sumbu koordinat",
        "Pembaca mampu menghitung momen terhadap sumbu koordinat, lalu menuliskan integrannya dengan benar.",
        [
            "Momen terhadap sumbu x memakai lengan y",
            "Momen terhadap sumbu y memakai lengan x",
            "Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2",
        ],
        "Momen terhadap sumbu x dihitung dengan lengan y, sedangkan momen terhadap sumbu y memakai lengan x. Penamaan itu "
        "mengikuti jarak titik ke sumbu yang bersangkutan.",
        "Pertama pilih sumbunya, lalu kalikan kepadatan dengan jarak ke sumbu itu, kemudian integralkan, misalnya momen "
        "terhadap sumbu x memakai y(x + y).",
        "Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi momen terhadap sumbu x sebesar 28/3 dan terhadap sumbu y "
        "juga 28/3. Latihan: hitung momen terhadap sumbu y untuk kepadatan 2x.",
        "Pembahasan tidak membahas momen terhadap sumbu miring; sumbu yang dipakai hanya sumbu koordinat.",
        "Subbab ini memakai Subbab A dan momen gaya Buku 14 Bab 5.",
        "Menukar lengan x dan y pada kedua momen, sehingga koordinat pusat massanya tertukar.",
        S2,
    ),
    s(
        "Pusat massa dari momen dan massa",
        "Pembaca mampu menentukan pusat massa dari momen dan massa, lalu memeriksa letaknya di dalam wilayah.",
        [
            "Koordinat pusat massa sebagai momen dibagi massa",
            "Pemeriksaan letak di dalam wilayah",
            "Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2",
        ],
        "Pusat massa memiliki koordinat momen terhadap sumbu y dibagi massa dan momen terhadap sumbu x dibagi massa. "
        "Letaknya selalu berada di dalam wilayah pelat.",
        "Pertama hitung massa dan kedua momennya, lalu bagi momen dengan massanya, kemudian periksa letaknya, misalnya "
        "pusat massa pada (1; 1) untuk pelat simetris.",
        "Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi pusat massa (7/6; 7/6) setelah momen 28/3 dibagi massa "
        "8. Latihan: tentukan pusat massa kepadatan x pada persegi yang sama.",
        "Pembahasan tidak membahas pusat massa yang berada di luar wilayah akibat kepadatan negatif; kepadatan selalu positif.",
        "Subbab ini memakai Subbab A dan B serta pusat massa Buku 14 Bab 5.",
        "Membagi momen dengan luas wilayah, sehingga koordinat pusat massanya tidak bersatuan panjang.",
        S3,
    ),
    s(
        "Pusat massa pada wilayah simetris",
        "Pembaca mampu memakai simetri wilayah, lalu menyimpulkan satu koordinat pusat massanya tanpa menghitung.",
        [
            "Simetri wilayah dan kepadatan",
            "Koordinat yang langsung bernilai nol",
            "Contoh cakram dengan kepadatan x² + y²",
        ],
        "Wilayah dan kepadatan yang simetris terhadap sebuah sumbu membuat pusat massanya terletak pada sumbu itu. Karena "
        "itu satu koordinatnya dapat disimpulkan tanpa perhitungan.",
        "Pertama periksa simetri wilayah dan kepadatannya, lalu simpulkan koordinat pada sumbu simetri, kemudian hitung "
        "koordinat lainnya, misalnya cakram dengan kepadatan x² + y².",
        "Contoh: cakram x² + y² ≤ 1 dengan kepadatan x² + y² memiliki pusat massa di titik asal karena simetris. Latihan: "
        "tentukan letak pusat massa setengah cakram y ≥ 0 dengan kepadatan tetap.",
        "Pembahasan tidak membahas simetri yang hanya berlaku pada kepadatannya; kedua syarat harus terpenuhi.",
        "Subbab ini memakai Subbab C dan simetri Subbab B Bab 6.",
        "Menyimpulkan pusat massa di titik asal padahal kepadatannya tidak simetris.",
        S1,
    ),
    s(
        "Kepadatan yang tereduksi menjadi satu peubah",
        "Pembaca mampu mengenali kepadatan yang hanya bergantung satu peubah, lalu menyederhanakan perhitungannya.",
        [
            "Kepadatan yang hanya bergantung pada x",
            "Penyederhanaan integral dalam",
            "Contoh kepadatan x pada persegi 0 ≤ x, y ≤ 2",
        ],
        "Kepadatan yang hanya bergantung pada satu peubah membuat integral dalamnya menjadi perkalian panjang sisi dengan "
        "nilai kepadatan. Penyederhanaan itu memperpendek perhitungan tanpa mengubah hasil.",
        "Pertama periksa ketergantungan kepadatannya, lalu sederhanakan integral dalamnya, kemudian hitung integral luarnya, "
        "misalnya kepadatan x pada persegi 0 ≤ x, y ≤ 2.",
        "Contoh: kepadatan x pada persegi 0 ≤ x, y ≤ 2 memberi massa 2·2 = 4 setelah integral dalam disederhanakan. Latihan: "
        "hitung massa kepadatan y pada persegi yang sama.",
        "Pembahasan tidak membahas kepadatan yang hanya bergantung sudut; bentuk itu memerlukan koordinat kutub.",
        "Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 2.",
        "Menyederhanakan integral dalam padahal batasnya bergantung peubah luar, sehingga hasilnya salah.",
        S2,
    ),
    s(
        "Kasus batas: wilayah yang tidak seragam",
        "Pembaca mampu menangani wilayah tidak seragam, lalu menentukan bagian yang perlu dipecah.",
        [
            "Wilayah dengan dua kepadatan berbeda",
            "Penjumlahan momen tiap bagian",
            "Contoh pelat dua bagian dengan kepadatan 1 dan 3",
        ],
        "Pelat yang tersusun dari dua bagian berkepadatan berbeda dihitung bagian demi bagian. Massa dan momen total adalah "
        "jumlah massa dan momen setiap bagian.",
        "Pertama pecah pelatnya menurut kepadatannya, lalu hitung massa dan momen tiap bagian, kemudian jumlahkan, misalnya "
        "setengah persegi berkepadatan 1 dan setengahnya 3.",
        "Contoh: pelat 2 × 1 dengan kepadatan 1 pada x ≤ 1 dan 3 pada x > 1 memiliki massa 4 dan pusat massa di x = 1,25. "
        "Latihan: hitung pusat massa bila kepadatan kedua bagian tertukar.",
        "Pembahasan tidak membahas kepadatan yang berubah secara bertahap di antara kedua bagian; bentuk itu memakai fungsi "
        "kontinu.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian pusat massa bidang.",
        "Merata-ratakan kedua kepadatan tanpa menimbang luasnya, sehingga pusat massanya bergeser.",
        S3,
    ),
)
