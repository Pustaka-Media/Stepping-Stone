# -*- coding: utf-8 -*-
"""bab10_c12.py — Bab 12 Buku 10: Integran Sepotong dan Titik Pemecah Selang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integran Sepotong dan Titik Pemecah Selang",
    "Bab ini menggarap integran yang rumusnya berganti di dalam selang. Integralnya dipecah di titik ganti, lalu "
    "setiap bagian dihitung dengan rumusnya sendiri.",
    s(
        "Memecah integral di titik ganti rumus",
        "Pembaca mampu memecah integral integran sepotong di titik ganti, lalu menghitung setiap bagian secara "
        "terpisah.",
        [
            "Titik ganti sebagai batas pemecahan",
            "Penjumlahan hasil kedua bagian",
            "Contoh integran bernilai x lalu 2x",
        ],
        "Integran sepotong memiliki rumus berbeda pada setiap bagian selang. Integralnya dipecah di titik ganti agar "
        "setiap bagian memakai rumus yang berlaku.",
        "Pertama tentukan titik ganti, lalu pecah integralnya, kemudian hitung setiap bagian, misalnya integran "
        "bernilai x pada [0, 1] dan 2x pada [1, 2].",
        "Contoh: ∫₀² f(x) dx dengan f(x) = x pada [0, 1] dan 2x pada (1, 2] bernilai ½ + 3 = 3,5. Latihan: hitung "
        "integral serupa dengan f(x) = x² lalu 1.",
        "Pembahasan tidak membahas integran sepotong yang memiliki lebih dari dua bagian; polanya sama dan diulang.",
        "Subbab ini memakai Bab 4 Subbab B dan menjadi pola dasar bab ini.",
        "Memakai satu rumus untuk seluruh selang, sehingga bagian yang memakai rumus lain dihitung salah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 integran sepotong.",
    ),
    s(
        "Nilai mutlak sebagai integran sepotong",
        "Pembaca mampu membuka nilai mutlak menjadi rumus sepotong, lalu menghitung integralnya pada selang yang "
        "melintasi titik ganti.",
        [
            "Titik nol fungsi dalam sebagai titik ganti",
            "Pembukaan nilai mutlak pada dua atau tiga selang",
            "Contoh ∫₀³ |x − 1| dx",
        ],
        "Nilai mutlak setara dengan fungsi sepotong yang berganti tanda di titik nol fungsi dalamnya. Setelah dibuka, "
        "integralnya dipecah dengan pola yang sama seperti Subbab A.",
        "Pertama cari titik nol fungsi dalamnya, lalu buka nilai mutlaknya, kemudian pecah integralnya, misalnya "
        "|x − 1| berganti di x = 1.",
        "Contoh: ∫₀³ |x − 1| dx = ½ + 2 = 2,5. Latihan: hitung ∫₋₁² |x| dx.",
        "Pembahasan tidak membahas nilai mutlak bertingkat; bentuk itu dibuka dari dalam ke luar.",
        "Subbab ini memakai Subbab A dan Buku 09 Bab 12.",
        "Membuka nilai mutlak tanpa mencari titik nolnya, sehingga batas pemecahan salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 nilai mutlak pada integral tentu.",
    ),
    s(
        "Fungsi tangga dan penjumlahan bagian tetap",
        "Pembaca mampu menghitung integral fungsi tangga sebagai jumlah luas persegi panjang, lalu memeriksanya dengan "
        "pemecahan selang.",
        [
            "Fungsi tangga bernilai tetap per bagian",
            "Luas persegi panjang sebagai hasil kali nilai dan lebar",
            "Contoh fungsi tangga tiga nilai",
        ],
        "Fungsi tangga tidak berubah di dalam setiap bagian, sehingga integralnya adalah jumlah luas persegi panjang. "
        "Cara ini sama dengan pemecahan selang, tetapi lebih cepat.",
        "Pertama tentukan nilai dan lebar setiap bagian, lalu hitung luasnya, kemudian jumlahkan, misalnya fungsi "
        "bernilai 1, 2, dan 3 pada tiga bagian sama lebar.",
        "Contoh: fungsi bernilai 1, 2, dan 3 pada tiga bagian selebar 1 memberi integral 6. Latihan: hitung integral "
        "fungsi tangga dengan lebar bagian berbeda.",
        "Pembahasan tidak membahas fungsi tangga dengan tak hingga banyak loncatan; bentuk itu di luar cakupan buku "
        "ini.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan silang.",
        "Menjumlahkan nilai fungsi tanpa mengalikannya dengan lebar bagian, sehingga hasilnya bukan integral.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 fungsi tangga.",
    ),
    s(
        "Titik ganti yang berada di luar selang",
        "Pembaca mampu menentukan bahwa titik ganti di luar selang tidak memerlukan pemecahan, lalu memilih rumus yang "
        "berlaku pada seluruh selang.",
        [
            "Pemeriksaan letak titik ganti terhadap selang",
            "Satu rumus berlaku bila titik ganti di luar selang",
            "Contoh titik ganti di x = 5 pada selang [0, 2]",
        ],
        "Bila titik ganti berada di luar selang integrasi, seluruh selang memakai satu rumus. Pemecahan yang tidak "
        "perlu hanya menambah pekerjaan tanpa mengubah hasil.",
        "Pertama bandingkan letak titik ganti dengan batas selang, lalu pilih rumus yang berlaku, kemudian hitung tanpa "
        "memecah, misalnya titik ganti di x = 5 pada [0, 2].",
        "Contoh: pada selang [0, 2] dengan titik ganti x = 5, integran memakai rumus cabang pertama sepanjang selang. "
        "Latihan: tentukan rumus yang berlaku pada [3, 4] bila titik ganti di x = 2.",
        "Pembahasan tidak membahas titik ganti yang tepat berimpit dengan batas; keadaan itu tetap memerlukan "
        "pemeriksaan rumus.",
        "Subbab ini memakai Subbab A dan menjadi penghematan kerja.",
        "Memecah integral di titik yang berada di luar selang, sehingga muncul batas yang tidak berurutan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 integran sepotong pada selang terbatas.",
    ),
    s(
        "Pemeriksaan hasil integral sepotong",
        "Pembaca mampu memeriksa hasil integral sepotong melalui apitan dan perbandingan bagian, lalu menunjukkan "
        "kekeliruan yang tertangkap.",
        [
            "Apitan per bagian sebagai pemeriksaan",
            "Perbandingan besar sumbangan setiap bagian",
            "Contoh pemeriksaan pada integran nilai mutlak",
        ],
        "Setiap bagian integral sepotong dapat diapit secara terpisah, sehingga hasil akhirnya mudah diperiksa. Cara "
        "ini menangkap kesalahan pada bagian yang sumbangannya kecil.",
        "Pertama apit setiap bagian, lalu jumlahkan apitannya, kemudian bandingkan dengan hasil hitung, misalnya "
        "|x − 1| pada [0, 3].",
        "Contoh: bagian [0, 1] pada ∫₀³ |x − 1| dx paling besar 1, dan hasil totalnya 2,5 sesuai apitan. Latihan: apit "
        "∫₀² f(x) dx untuk f bernilai x lalu x².",
        "Pembahasan tidak membahas apitan yang lebih tajam per bagian; pemecahan lebih halus dapat dipakai bila perlu.",
        "Subbab ini memakai Subbab A sampai D dan menjadi penutup bab.",
        "Menerima hasil yang berada di luar apitan, sehingga kesalahan pada salah satu bagian tidak terdeteksi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 pemeriksaan integral "
        "sepotong.",
    ),
)
