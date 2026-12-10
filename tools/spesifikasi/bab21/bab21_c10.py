# -*- coding: utf-8 -*-
"""bab21_c10.py — Bab 10 Buku 21: Integral Permukaan Fungsi Skalar pada Grafik z = f(x,y)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 integral permukaan grafik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 integral permukaan pada grafik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Surface Integrals on Graphs*."

BAB = bab(
    "Integral Permukaan Fungsi Skalar pada Grafik z = f(x,y)",
    "Bab ini menilai integral permukaan pada permukaan yang dinyatakan sebagai grafik dua peubah.",
    "Tanpa permukaan implisit dan tanpa permukaan parametrik umum; keduanya dibahas pada Bab 11.",
    s(
        "Rumus ∬ g(x, y, z) dS pada grafik",
        "Pembaca mampu memakai rumus integral permukaan pada grafik, lalu menjelaskan tiap faktornya.",
        [
            "Penggantian z dengan f(x, y)",
            "Faktor akar unsur luas",
            "Contoh g = z pada bidang z = x + y",
        ],
        "Pada grafik, peubah z diganti dengan f(x, y) dan unsurnya menjadi akar dari satu ditambah kuadrat turunan parsialnya. "
        "Faktor akar itu berasal dari kemiringan permukaannya.",
        "Pertama ganti z pada integrannya, lalu susun faktor akarnya, kemudian integralkan pada proyeksinya, misalnya g = z pada "
        "bidang z = x + y.",
        "Contoh: integral z pada bidang z = x + y di atas persegi satuan bernilai √3 ≈ 1,73. Latihan: hitung integral x pada "
        "bidang yang sama.",
        "Pembahasan tidak membahas grafik yang proyeksinya berimpit; bentuk itu dipecah pada lipatannya.",
        "Subbab ini memakai unsur luas Bab 8 dan Subbab D Bab 9.",
        "Memakai dA sebagai unsur permukaan, sehingga kemiringan permukaannya terlewat.",
        S1,
    ),
    s(
        "Penilaian pada bidang datar",
        "Pembaca mampu menilai integral permukaan pada bidang datar, lalu memakai faktor kemiringannya secara utuh.",
        [
            "Faktor kemiringan yang konstan",
            "Penggantian z oleh persamaan bidang",
            "Contoh x + y pada bidang z = 1",
        ],
        "Pada bidang datar, faktor unsurnya konstan sehingga dapat dikeluarkan dari integral. Integral yang tersisa hanya "
        "dihitung pada proyeksinya.",
        "Pertama hitung faktor kemiringannya, lalu keluarkan faktor itu, kemudian integralkan pada proyeksinya, misalnya bidang "
        "datar z = 1.",
        "Contoh: integral x + y pada bidang z = 1 di atas persegi satuan bernilai 1. Latihan: hitung integral x y pada bidang "
        "yang sama.",
        "Pembahasan tidak membahas bidang yang tidak dapat ditulis sebagai grafik tegak; bentuk itu memakai Bab 11.",
        "Subbab ini memakai Subbab A dan unsur luas Subbab E Bab 8.",
        "Menghitung integral pada proyeksi lalu lupa mengalikan faktor kemiringannya.",
        S2,
    ),
    s(
        "Penilaian pada paraboloid",
        "Pembaca mampu menilai integral permukaan pada paraboloid, lalu memakai koordinat kutub untuk batasnya.",
        [
            "Faktor akar yang bergantung jari-jari",
            "Batas kutub pada proyeksi",
            "Contoh g = z pada z = x² + y²",
        ],
        "Pada paraboloid, faktor unsurnya bergantung pada jari-jari sehingga batasnya lebih mudah ditulis dalam koordinat kutub. "
        "Integrannya juga berubah menjadi bentuk kutub.",
        "Pertama susun faktor akarnya, lalu ubah batasnya ke kutub, kemudian integralkan, misalnya g = z pada paraboloid.",
        "Contoh: integral z pada paraboloid z = x² + y² di atas cakram satuan bernilai π(25√5 + 1)/60 ≈ 2,98. Latihan: hitung "
        "integral 1 pada paraboloid yang sama.",
        "Pembahasan tidak membahas paraboloid yang terpotong bidang miring; bentuk itu memerlukan batas tambahan.",
        "Subbab ini memakai Subbab A dan integral kutub Buku 20 Bab 3.",
        "Mengubah integrannya ke kutub tetapi lupa mengubah faktor unsurnya.",
        S3,
    ),
    s(
        "Penilaian pada silinder sebagai grafik",
        "Pembaca mampu menilai integral permukaan pada silinder yang ditulis sebagai grafik, lalu memeriksa batasnya.",
        [
            "Silinder sebagai grafik z = f(x, y)",
            "Batas proyeksi yang berupa cincin",
            "Contoh selimut z = √(1 − x²)",
        ],
        "Sebagian silinder dapat ditulis sebagai grafik dengan proyeksi berupa cincin. Batas cincin itu membuat integrasinya "
        "memerlukan dua bagian atau koordinat kutub.",
        "Pertama tuliskan silindernya sebagai grafik, lalu tentukan proyeksinya, kemudian integralkan pada batas itu, misalnya "
        "selimut z = √(1 − x²).",
        "Contoh: silinder z = √(1 − x²) di atas persegi −1 ≤ x ≤ 1 dan 0 ≤ y ≤ 2 memiliki luas 4. Latihan: hitung luas "
        "silinder itu bila tingginya 3.",
        "Pembahasan tidak membahas silinder yang tidak dapat ditulis sebagai satu grafik; bentuk itu memakai Bab 11.",
        "Subbab ini memakai Subbab A dan luas permukaan Bab 9.",
        "Menuliskan proyeksi silinder sebagai persegi penuh, sehingga bagian yang tidak ada ikut terhitung.",
        S1,
    ),
    s(
        "Pemeriksaan hasil integral permukaan",
        "Pembaca mampu memeriksa hasil integral permukaan, lalu membandingkannya dengan taksiran.",
        [
            "Taksiran dari nilai fungsi terkecil dan terbesar",
            "Perkalian dengan luas permukaan",
            "Contoh g = z pada bidang miring",
        ],
        "Hasil integral permukaan terletak di antara nilai fungsi terkecil dan terbesarnya dikali luas permukaan. Perbandingan "
        "itu menangkap kekeliruan besar dengan cepat.",
        "Pertama hitung luas permukaannya, lalu tentukan selang nilai fungsinya, kemudian apit hasilnya, misalnya g = z pada "
        "bidang miring.",
        "Contoh: integral z pada bidang z = x + y di atas persegi satuan terletak antara 0 dan 2√3 ≈ 3,46. Latihan: apit "
        "integral z pada bidang z = 3 di atas persegi satuan.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.",
        "Subbab ini memakai Subbab A sampai D dan taksiran Bab 9.",
        "Membandingkan hasil dengan luas proyeksi, padahal pembandingnya harus luas permukaan.",
        S2,
    ),
    s(
        "Kasus batas: grafik yang tegak",
        "Pembaca mampu mengenali grafik yang tegak, lalu menjelaskan kegagalan penulisan z = f(x, y).",
        [
            "Bidang tegak yang tidak dapat ditulis sebagai grafik",
            "Proyeksi yang mengecil menjadi garis",
            "Contoh bidang x = 1",
        ],
        "Bidang tegak tidak dapat ditulis sebagai z = f(x, y) karena proyeksinya mengecil menjadi garis. Bidang seperti itu "
        "memerlukan penulisan x = f(y, z) atau y = f(x, z).",
        "Pertama periksa posisi bidangnya, lalu tentukan penulisan yang tepat, kemudian susun unsurnya, misalnya bidang x = 1.",
        "Contoh: bidang x = 1 di atas 0 ≤ y ≤ 1 dan 0 ≤ z ≤ 1 memiliki luas 1 dan harus ditulis x = f(y, z). Latihan: tuliskan "
        "bidang y = 2 dengan cara yang tepat.",
        "Pembahasan tidak membahas bidang miring yang proyeksinya berupa garis; bentuk itu jarang muncul pada contoh.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral pada grafik.",
        "Memaksa bidang tegak menjadi z = f(x, y), sehingga unsur luasnya menjadi nol.",
        S3,
    ),
)
