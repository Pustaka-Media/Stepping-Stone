# -*- coding: utf-8 -*-
"""bab19_c12.py — Bab 12 Buku 19: Massa dan Pusat Massa Benda Ruang."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa benda ruang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa benda ruang."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Center of Mass*."

BAB = bab(
    "Massa dan Pusat Massa Benda Ruang",
    "Bab ini menentukan massa dan pusat massa benda padat dengan kepadatan ruang yang tidak seragam.",
    "Momen inersia dan tensor inersia tidak dibahas; buku ini berhenti pada pusat massa.",
    s(
        "Massa benda dengan kepadatan ruang",
        "Pembaca mampu menghitung massa benda dengan kepadatan ruang, lalu menafsirkan satuannya.",
        [
            "Kepadatan sebagai fungsi tiga peubah",
            "Integral kepadatan pada benda",
            "Contoh kepadatan z pada kubus 0 ≤ x, y, z ≤ 1",
        ],
        "Massa benda sama dengan integral lipat tiga kepadatannya pada benda itu. Kepadatan bersatuan massa per volume, "
        "sehingga hasilnya bersatuan massa.",
        "Pertama tentukan batas bendanya, lalu tuliskan kepadatannya, kemudian integralkan, misalnya kepadatan z pada kubus "
        "satuan.",
        "Contoh: kepadatan z pada kubus 0 ≤ x, y, z ≤ 1 memberi massa 1/2 satuan massa. Latihan: hitung massa kepadatan "
        "x + y pada kubus yang sama.",
        "Pembahasan tidak membahas kepadatan yang tidak kontinu; kepadatan selalu dianggap kontinu pada bendanya.",
        "Subbab ini memakai Subbab E Bab 10 dan kepadatan Buku 16 Bab 14.",
        "Mengalikan kepadatan di satu titik dengan volume benda, padahal kepadatannya berubah antartitik.",
        S1,
    ),
    s(
        "Momen terhadap bidang koordinat",
        "Pembaca mampu menghitung momen terhadap bidang koordinat, lalu memakai lengan yang tepat.",
        [
            "Momen terhadap bidang xy memakai lengan z",
            "Momen terhadap bidang xz memakai lengan y",
            "Contoh kepadatan z pada kubus satuan",
        ],
        "Momen terhadap bidang xy memakai lengan z, momen terhadap bidang xz memakai lengan y, dan momen terhadap bidang yz "
        "memakai lengan x. Lengannya adalah jarak tegak lurus ke bidang itu.",
        "Pertama pilih bidangnya, lalu kalikan kepadatan dengan jaraknya, kemudian integralkan, misalnya momen terhadap "
        "bidang xy memakai z·ρ.",
        "Contoh: kepadatan z pada kubus satuan memberi momen terhadap bidang xy sebesar 1/3. Latihan: hitung momen terhadap "
        "bidang yz untuk kepadatan x.",
        "Pembahasan tidak membahas momen terhadap bidang miring; bidang yang dipakai hanya bidang koordinat.",
        "Subbab ini memakai Subbab A dan momen bidang Bab 9.",
        "Memakai lengan x untuk momen terhadap bidang xy, sehingga koordinat pusat massanya tertukar.",
        S2,
    ),
    s(
        "Pusat massa benda ruang",
        "Pembaca mampu menentukan pusat massa benda ruang, lalu memeriksa letaknya di dalam benda.",
        [
            "Tiga koordinat pusat massa dari momen dan massa",
            "Pemeriksaan letak di dalam benda",
            "Contoh kepadatan z pada kubus satuan",
        ],
        "Pusat massa benda ruang memiliki tiga koordinat, masing-masing berupa momen terhadap bidang yang tegak lurus "
        "sumbunya dibagi massanya. Letaknya selalu di dalam benda.",
        "Pertama hitung massa dan ketiga momennya, lalu bagi tiap momen dengan massanya, kemudian periksa letaknya, misalnya "
        "kepadatan z pada kubus satuan.",
        "Contoh: kepadatan z pada kubus satuan dengan massa 1/2 memberi pusat massa (1/2; 1/2; 2/3). Latihan: tentukan pusat "
        "massa kepadatan x pada kubus yang sama.",
        "Pembahasan tidak membahas pusat massa di luar benda akibat kepadatan negatif; kepadatan selalu positif.",
        "Subbab ini memakai Subbab A dan B serta pusat massa Bab 9.",
        "Membagi momen dengan volume benda, sehingga koordinat pusat massanya tidak bersatuan panjang.",
        S3,
    ),
    s(
        "Pusat massa pada benda bersimetri dua bidang",
        "Pembaca mampu menentukan pusat massa benda yang simetris terhadap dua bidang koordinat, lalu menghitung satu "
        "koordinat sisanya.",
        [
            "Simetri terhadap bidang xz dan bidang yz",
            "Dua koordinat yang langsung nol",
            "Contoh setengah bola z ≥ 0 berjari-jari 1",
        ],
        "Benda yang simetris terhadap bidang xz dan bidang yz memiliki pusat massa pada sumbu z, sehingga koordinat x dan y "
        "pusat massanya nol. Perhitungan tinggal menyisakan satu koordinat.",
        "Pertama periksa kedua bidang simetrinya, lalu nolkan dua koordinatnya, kemudian hitung koordinat ketiga lewat momen "
        "terhadap bidang xy, misalnya setengah bola berjari-jari 1.",
        "Contoh: setengah bola z ≥ 0 berjari-jari 1 berkepadatan tetap memiliki pusat massa (0; 0; 3/8) karena volumenya 2π/3 "
        "dan momen xy-nya π/4. Latihan: tentukan pusat massa setengah bola berjari-jari 2.",
        "Pembahasan tidak membahas benda yang hanya simetris terhadap satu bidang; kasus itu masih menyisakan dua koordinat "
        "untuk dihitung.",
        "Subbab ini memakai Subbab C dan simetri bidang Bab 6 Buku 19.",
        "Menyimpulkan dua koordinat nol hanya dengan memeriksa satu bidang simetri.",
        S1,
    ),
    s(
        "Kepadatan yang hanya bergantung satu arah",
        "Pembaca mampu menyederhanakan perhitungan kepadatan satu arah, lalu menghitung massanya lebih cepat.",
        [
            "Kepadatan yang hanya bergantung pada z",
            "Penyederhanaan dua lapis integral",
            "Contoh kepadatan z pada balok 2 × 2 × 3",
        ],
        "Kepadatan yang hanya bergantung pada satu arah membuat dua lapis integralnya menjadi luas penampang. Penyederhanaan "
        "itu mempercepat perhitungan tanpa mengubah hasil.",
        "Pertama periksa ketergantungan kepadatannya, lalu sederhanakan dua lapis integral, kemudian hitung lapis terakhirnya, "
        "misalnya kepadatan z pada balok 2 × 2 × 3.",
        "Contoh: kepadatan z pada balok 0 ≤ x, y ≤ 2 dan 0 ≤ z ≤ 3 memberi massa 4·(9/2) = 18. Latihan: hitung massa "
        "kepadatan z pada balok 1 × 1 × 2.",
        "Pembahasan tidak membahas kepadatan yang bergantung pada dua arah sekaligus; bentuk itu dihitung berurutan.",
        "Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 10.",
        "Menyederhanakan dua lapis integral padahal batasnya bergantung peubah luar.",
        S2,
    ),
    s(
        "Kasus batas: benda dua lapis kepadatan",
        "Pembaca mampu menghitung benda dua lapis kepadatan, lalu menjumlahkan momen tiap lapisnya.",
        [
            "Dua lapis dengan kepadatan berbeda",
            "Penjumlahan massa dan momen tiap lapis",
            "Contoh balok dua lapis berkepadatan 1 dan 2",
        ],
        "Benda yang tersusun dua lapis berkepadatan berbeda dihitung lapis demi lapis. Massa dan momen total adalah jumlah "
        "dari kedua lapis itu.",
        "Pertama pecah bendanya menurut lapisnya, lalu hitung massa dan momennya, kemudian jumlahkan, misalnya balok dua "
        "lapis berkepadatan 1 dan 2.",
        "Contoh: balok 1 × 1 × 2 dengan lapis bawah berkepadatan 1 dan lapis atas berkepadatan 2 memiliki massa 3 dan pusat "
        "massa di z = 7/6. Latihan: hitung pusat massa bila kepadatan lapisnya tertukar.",
        "Pembahasan tidak membahas kepadatan yang berubah bertahap di antara lapisnya; bentuk itu memakai fungsi kontinu.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian pusat massa benda ruang.",
        "Merata-ratakan kedua kepadatan tanpa menimbang volumenya, sehingga pusat massanya bergeser.",
        S3,
    ),
)
