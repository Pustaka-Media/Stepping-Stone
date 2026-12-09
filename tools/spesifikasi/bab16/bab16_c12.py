# -*- coding: utf-8 -*-
"""bab16_c12.py — Bab 12 Buku 16: Turunan Parsial pada Fungsi Tiga Peubah dan Ruang Peubah Umum."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Turunan Parsial pada Fungsi Tiga Peubah dan Ruang Peubah Umum",
    "Bab ini memperluas definisi dan aturan dasar ke fungsi dengan tiga peubah atau lebih. Setiap turunan parsial hanya "
    "melibatkan satu peubah bergerak, sedangkan peubah lainnya dikunci.",
    "Tanpa pembahasan operator diferensial dan tanpa turunan berarah; kedua alat itu menjadi bahan Buku 17.",
    s(
        "Turunan parsial fungsi tiga peubah",
        "Pembaca mampu menghitung ketiga turunan parsial fungsi tiga peubah, lalu menafsirkan tiap arahnya.",
        [
            "Peubah bergerak satu per satu",
            "Lambang f_x, f_y, dan f_z",
            "Contoh f(x, y, z) = x²y + yz²",
        ],
        "Fungsi tiga peubah memiliki tiga turunan parsial orde satu. Setiap turunannya dihitung dengan mengunci dua "
        "peubah lainnya.",
        "Pertama pilih arah yang diturunkan, lalu kunci dua peubah lain, kemudian turunkan seperti biasa, misalnya "
        "x²y + yz² memberi f_x = 2xy.",
        "Contoh: f(x, y, z) = x²y + yz² memberi f_x = 2xy, f_y = x² + z², dan f_z = 2yz. Latihan: hitung ketiga turunan "
        "parsial dari xyz.",
        "Pembahasan tidak membahas turunan parsial fungsi bernilai vektor; medan vektor menjadi bahan Buku 21.",
        "Subbab ini memakai turunan parsial Bab 3 dan fungsi tiga peubah Bab 12 Buku 15.",
        "Menurunkan dua peubah sekaligus, sehingga hasilnya bukan turunan parsial terhadap satu peubah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 fungsi tiga peubah.",
    ),
    s(
        "Aturan dasar pada fungsi tiga peubah",
        "Pembaca mampu menerapkan aturan jumlah, hasil kali, dan hasil bagi pada fungsi tiga peubah, lalu memeriksa "
        "hasilnya.",
        [
            "Aturan yang sama berlaku per peubah",
            "Hasil kali tiga faktor",
            "Contoh f(x, y, z) = x y z + x²",
        ],
        "Aturan jumlah, hasil kali, dan hasil bagi berlaku sama pada fungsi tiga peubah. Setiap aturan diterapkan dengan "
        "mengunci dua peubah lain.",
        "Pertama tandai peubah yang bergerak, lalu terapkan aturan yang sesuai, kemudian sederhanakan, misalnya xyz "
        "terhadap x memberi yz.",
        "Contoh: f(x, y, z) = xyz + x² memberi f_x = yz + 2x, f_y = xz, dan f_z = xy. Latihan: hitung f_y dan f_z dari "
        "x²yz.",
        "Pembahasan tidak membahas hasil kali empat faktor sekaligus; bentuk itu dipecah menjadi beberapa hasil kali.",
        "Subbab ini memakai Subbab A dan aturan dasar Bab 3.",
        "Menurunkan semua faktor pada hasil kali, sehingga muncul suku yang tidak seharusnya ada.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 aturan dasar tiga peubah.",
    ),
    s(
        "Diferensial total fungsi tiga peubah",
        "Pembaca mampu menyusun diferensial total fungsi tiga peubah, lalu menaksir perubahannya pada satu contoh.",
        [
            "Tiga suku sumbangan perubahan",
            "Penaksiran perubahan kecil gabungan",
            "Contoh f(x, y, z) = x² + y² + z²",
        ],
        "Diferensial total fungsi tiga peubah menjumlahkan tiga suku, masing-masing berupa turunan parsial dikali "
        "perubahan kecil peubahnya.",
        "Pertama hitung ketiga turunan parsial, lalu kalikan dengan perubahan kecil masing-masing, kemudian jumlahkan, "
        "misalnya x² + y² + z² memberi 2x dx + 2y dy + 2z dz.",
        "Contoh: f(x, y, z) = x² + y² + z² di (1, 2, 2) dengan perubahan 0,01 pada tiap peubah memberi taksiran "
        "perubahan 0,1. Latihan: susun diferensial total dari xyz.",
        "Pembahasan tidak membahas diferensial total pada fungsi lebih dari tiga peubah; polanya hanya disebut sama.",
        "Subbab ini memakai Subbab A dan diferensial total Bab 7.",
        "Melupakan salah satu suku, sehingga sumbangan satu peubah hilang dari taksiran.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial tiga peubah.",
    ),
    s(
        "Turunan orde dua pada tiga peubah",
        "Pembaca mampu menghitung turunan orde dua fungsi tiga peubah, lalu menyebutkan banyaknya turunan yang mungkin.",
        [
            "Sembilan turunan orde dua",
            "Kekomutan pada fungsi mulus",
            "Contoh f(x, y, z) = x²y + z²",
        ],
        "Fungsi tiga peubah memiliki sembilan turunan parsial orde dua. Pada fungsi mulus, turunan campuran dengan urutan "
        "berbeda memberi hasil sama.",
        "Pertama turunkan sekali, lalu turunkan hasilnya sekali lagi, kemudian bandingkan urutannya, misalnya x²y memberi "
        "f_xy = 2x.",
        "Contoh: f(x, y, z) = x²y + z² memberi f_xx = 2y, f_xy = 2x, dan f_zz = 2. Latihan: hitung f_yz dari xyz.",
        "Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.",
        "Subbab ini memakai Subbab A dan orde dua Bab 5.",
        "Menghitung hanya tiga turunan orde dua, padahal seluruhnya ada sembilan.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 orde dua tiga peubah.",
    ),
    s(
        "Turunan parsial pada ruang peubah umum",
        "Pembaca mampu menyusun turunan parsial fungsi n peubah, lalu menjelaskan pola yang berlaku umum.",
        [
            "Lambang f_xi untuk peubah ke-i",
            "Penguncian n − 1 peubah lainnya",
            "Contoh f(x₁, x₂, x₃, x₄) = x₁x₂ + x₃x₄",
        ],
        "Fungsi n peubah memiliki n turunan parsial orde satu. Setiap turunannya dihitung dengan mengunci n − 1 peubah "
        "lainnya.",
        "Pertama tentukan peubah yang bergerak, lalu kunci sisanya, kemudian turunkan seperti biasa, misalnya x₁x₂ + x₃x₄ "
        "memberi turunan x₂ terhadap peubah pertama.",
        "Contoh: f(x₁, x₂, x₃, x₄) = x₁x₂ + x₃x₄ memberi f_x₁ = x₂, f_x₂ = x₁, f_x₃ = x₄, dan f_x₄ = x₃. Latihan: susun "
        "turunan parsial dari x₁² + x₂² + x₃².",
        "Pembahasan tidak memakai notasi matriks Jacobi; notasi itu hanya disebut sebagai cara penulisan lanjutan.",
        "Subbab ini memakai Subbab A dan pola turunan parsial Bab 3.",
        "Menurunkan peubah yang tidak muncul pada suku, sehingga hasilnya bukan nol.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.3 ruang peubah umum.",
    ),
    s(
        "Kasus batas: peubah yang tidak muncul dan turunan nol",
        "Pembaca mampu menentukan turunan parsial yang bernilai nol karena peubahnya tidak muncul, lalu menjelaskan "
        "artinya.",
        [
            "Turunan nol pada peubah yang tidak muncul",
            "Tafsir nol sebagai tidak peka terhadap peubah itu",
            "Contoh f(x, y, z) = x + y",
        ],
        "Turunan parsial terhadap peubah yang tidak muncul pada rumus bernilai nol. Artinya, nilai fungsi tidak berubah "
        "ketika peubah itu bergerak.",
        "Pertama periksa apakah peubahnya muncul, lalu simpulkan turunannya nol, kemudian tafsirkan ketidakpekaannya, "
        "misalnya x + y tidak bergantung pada z.",
        "Contoh: f(x, y, z) = x + y memiliki f_z = 0, sehingga nilainya tidak berubah ketika z bergerak. Latihan: tentukan "
        "f_z dari x² + y².",
        "Pembahasan tidak membahas turunan nol pada seluruh titik versus nol pada satu titik; keduanya dibedakan lewat "
        "pemeriksaan.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah.",
        "Menganggap turunan terhadap peubah yang tidak muncul sebagai satu, sehingga tafsirnya terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 peubah yang tidak muncul.",
    ),
)
