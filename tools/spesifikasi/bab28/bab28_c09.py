# -*- coding: utf-8 -*-
"""bab28_c09.py — Bab 9 Buku 28: Wilayah dengan Beberapa Permukaan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 wilayah berlapis."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 wilayah gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Regions with Several Surfaces*."

BAB = bab(
    "Wilayah yang Dibatasi Beberapa Permukaan",
    "Bab ini menangani volume dengan beberapa bagian permukaan dan orientasi masing-masingnya.",
    "Tanpa volume dengan permukaan yang saling memotong secara rumit; bentuk itu dipecah lebih dulu.",
    s(
        "Menyusun daftar bagian permukaan",
        "Pembaca mampu menyusun daftar, lalu menentukan normal tiap bagiannya.",
        ["Bagian atas, bawah, dan samping", "Normal keluar tiap bagian", "Contoh tabung dengan dua penutup"],
        "Volume yang dibatasi beberapa permukaan disusun daftar bagiannya terlebih dulu. Normal setiap bagian ditentukan mengarah "
        "keluar dari volume.",
        "Pertama daftar bagian permukaannya, lalu tentukan normalnya, kemudian hitung fluksnya, misalnya tabung dengan dua penutup.",
        "Contoh: tabung dengan dua penutup memiliki tiga bagian permukaan berarah keluar. Latihan: susun daftar untuk kerucut dengan "
        "penutup datar.",
        "Pembahasan tidak membahas bagian yang saling berimpit; bentuk itu ada pada Subbab E.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab C Bab 2.",
        "Menetapkan normal bagian samping mengarah ke dalam.",
        S1,
    ),
    s(
        "Menghitung fluks bagian lengkung",
        "Pembaca mampu menghitung fluks, lalu memakai parameterisasi bagian lengkungnya.",
        ["Parameterisasi silinder dan kerucut", "Normal lengkung yang berubah", "Contoh silinder terbuka"],
        "Bagian lengkung memerlukan parameterisasi sendiri sebelum fluksnya dihitung. Normalnya berubah arah sehingga integrannya "
        "bergantung posisi.",
        "Pertama parameterisasi bagian lengkungnya, lalu tentukan normalnya, kemudian hitung fluksnya, misalnya silinder terbuka.",
        "Contoh: silinder berjari-jari 1 dengan medan radial memberi fluks sisi lengkung 4π untuk tinggi 2. Latihan: hitung untuk "
        "tinggi 3.",
        "Pembahasan tidak membahas bagian lengkung dengan jari-jari berubah; bentuk itu dipecah per potongan.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 4.",
        "Memakai normal tetap pada bagian lengkung sehingga hasilnya salah.",
        S2,
    ),
    s(
        "Volume dengan dua penutup berbeda",
        "Pembaca mampu menghitung dua penutup, lalu menjumlahkan hasilnya.",
        ["Penutup atas dan bawah", "Normal berlawanan arah", "Contoh kerucut dengan alas"],
        "Volume dengan dua penutup berbeda memiliki normal yang berlawanan arah pada kedua penutupnya. Penjumlahan fluks harus "
        "memperhatikan arah itu.",
        "Pertama hitung penutup atasnya, lalu penutup bawahnya, kemudian jumlahkan dengan tanda yang tepat, misalnya kerucut dengan "
        "alas.",
        "Contoh: kerucut dengan alas datar dan puncak runcing memiliki dua bagian berarah keluar. Latihan: hitung medan ⟨0, 0, z⟩ pada "
        "bangun itu.",
        "Pembahasan tidak membahas kerucut yang terpotong puncaknya; bentuknya dipakai pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab C Bab 3.",
        "Menjumlahkan kedua penutup dengan tanda yang sama.",
        S3,
    ),
    s(
        "Pemeriksaan dengan integral volume",
        "Pembaca mampu memeriksa hasil, lalu memakai divergensi sebagai pembanding.",
        ["Perbandingan dua sisi", "Penyusunan batas volume", "Contoh tabung dengan penutup setengah bola"],
        "Hasil fluks permukaan diperiksa dengan integral volume divergensinya. Kesamaan hasil kedua sisi memastikan daftar bagian "
        "permukaannya lengkap.",
        "Pertama hitung fluks permukaannya, lalu integral volumenya, kemudian bandingkan hasilnya, misalnya tabung dengan penutup "
        "setengah bola.",
        "Contoh: tabung dengan penutup setengah bola memberi hasil yang cocok pada kedua sisi untuk medan radial. Latihan: periksa "
        "medan ⟨0, 0, 2z⟩ pada bangun yang sama.",
        "Pembahasan tidak membahas batas volume yang rumit; contoh memakai batas silinder.",
        "Subbab ini memakai Subbab A sampai C dan Subbab D Bab 5.",
        "Melewati satu bagian permukaan sehingga hasilnya tidak cocok.",
        S1,
    ),
    s(
        "Kasus batas: bagian permukaan yang berimpit",
        "Pembaca mampu memisahkan bagian berimpit, lalu menjelaskan pemusnahannya.",
        ["Bagian berimpit dua volume", "Pemusnahan fluks berimpit", "Contoh dua balok bersebelahan"],
        "Dua volume yang bersebelahan memiliki bagian permukaan berimpit dengan normal berlawanan sehingga fluksnya saling meniadakan. "
        "Pemisahan bagian itu menjelaskan mengapa gabungannya dapat dihitung sebagai satu volume.",
        "Pertama tandai bagian berimpitnya, lalu hitung fluks tiap bagian, kemudian jumlahkan hasilnya, misalnya dua balok "
        "bersebelahan.",
        "Contoh: dua balok bersebelahan setara dengan satu balok yang lebih panjang. Latihan: periksa tiga balok bersebelahan.",
        "Pembahasan tidak membahas banyak bagian berimpit; contoh dibatasi tiga balok.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian wilayah berlapis.",
        "Menjumlahkan fluks bagian berimpit dua kali searah.",
        S2,
    ),
    s(
        "Volume dengan bagian yang berlekuk",
        "Pembaca mampu memecah bagian berlekuk, lalu menghitung fluks tiap potongannya.",
        ["Lekukan sebagai bagian tambahan", "Normal pada dinding lekukan", "Contoh kubus berlekuk"],
        "Volume berlekuk memerlukan bagian permukaan tambahan pada dinding lekukannya. Setiap bagian dihitung dengan normalnya sendiri.",
        "Pertama pecah bagian berlekuknya, lalu tentukan normalnya, kemudian jumlahkan fluksnya, misalnya kubus berlekuk.",
        "Contoh: kubus dengan satu sudut terpotong memiliki bagian permukaan miring tambahan. Latihan: hitung medan ⟨0, 0, 1⟩ pada kubus "
        "berlekuk itu.",
        "Pembahasan tidak membahas lekukan dengan banyak dinding; contoh dibatasi satu lekukan.",
        "Subbab ini memakai Subbab A sampai D dan Subbab A Bab 11.",
        "Melewati dinding lekukan sehingga hasilnya terlalu kecil.",
        S1,
    ),
)
