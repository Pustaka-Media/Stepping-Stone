# -*- coding: utf-8 -*-
"""bab15_c12.py — Bab 12 Buku 15: Fungsi Tiga Peubah dan Ruang Domainnya."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 fungsi tiga peubah."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 domain fungsi tiga peubah."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 permukaan level."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 permukaan level dan medan nilai."
S_05 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 suhu dan rapat sebagai medan."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 permukaan level kosong."

BAB = bab(
    "Fungsi Tiga Peubah dan Ruang Domainnya",
    "Bab ini memperluas fungsi dua peubah menjadi fungsi tiga peubah. Karena grafiknya tidak dapat digambar di ruang "
    "tiga dimensi, nilainya dibaca melalui permukaan level.",
    "Tanpa pembahasan integral lipat tiga dan tanpa turunan parsial fungsi tiga peubah; keduanya menjadi bahan Buku 16 "
    "dan Buku 19.",
    s(
        "Fungsi tiga peubah dan nilai pada satu titik",
        "Pembaca mampu menghitung nilai fungsi tiga peubah pada satu titik, lalu menyebutkan banyaknya peubah bebas "
        "dan keluarannya.",
        [
            "Masukan tiga bilangan dan keluaran satu bilangan",
            "Penulisan f(x, y, z) dan nilai f(1, 2, 2)",
            "Contoh f(x, y, z) = x² + y² + z²",
        ],
        "Fungsi tiga peubah menerima tiga bilangan masukan dan memberi satu bilangan keluaran. Nilainya dihitung "
        "dengan memasukkan ketiga koordinat pada rumusnya.",
        "Pertama tulis rumus fungsinya, lalu masukkan ketiga koordinat, kemudian hitung keluarannya, misalnya "
        "x² + y² + z² di (1, 2, 2) memberi 9.",
        "Contoh: f(x, y, z) = x² + y² + z² bernilai 9 di (1, 2, 2) dan 3 di (1, 1, 1). Latihan: hitung f(x, y, z) = "
        "x + 2y − z di (3, 1, 2).",
        "Pembahasan tidak membahas fungsi bernilai vektor; medan vektor menjadi bahan Buku 21.",
        "Subbab ini memakai fungsi dua peubah Bab 4.",
        "Menghitung dengan tiga suku padahal salah satu koordinat belum dimasukkan, sehingga hasilnya keliru.",
        S_01,
    ),
    s(
        "Domain fungsi tiga peubah",
        "Pembaca mampu menentukan domain fungsi tiga peubah sebagai daerah dalam ruang, lalu menjelaskan syarat yang "
        "membatasinya.",
        [
            "Syarat akar tak negatif pada tiga peubah",
            "Syarat penyebut tidak nol pada tiga peubah",
            "Contoh f(x, y, z) = √(9 − x² − y² − z²)",
        ],
        "Domain fungsi tiga peubah adalah himpunan titik ruang yang membuat rumusnya terdefinisi. Syaratnya dibaca "
        "dengan cara sama seperti pada fungsi dua peubah, tetapi daerahnya berada di ruang.",
        "Pertama tandai bentuk yang membatasi, lalu tuliskan syaratnya, kemudian gambarkan daerahnya sebagai bagian "
        "ruang, misalnya √(9 − x² − y² − z²) mensyaratkan x² + y² + z² ≤ 9.",
        "Contoh: f(x, y, z) = √(9 − x² − y² − z²) berdomain bola pejal berjari-jari 3, sedangkan 1/(x + y + z) "
        "berdomain ruang kecuali bidang x + y + z = 0. Latihan: tentukan domain f(x, y, z) = √(z − x² − y²).",
        "Pembahasan tidak membahas domain yang dibatasi beberapa syarat sekaligus secara rumit; irisan dua syarat sudah "
        "cukup dilatih.",
        "Subbab ini memakai domain Bab 4 dan persamaan bola Bab 2.",
        "Menuliskan domain sebagai daerah bidang karena terlanjur memakai kebiasaan dua peubah.",
        S_02,
    ),
    s(
        "Permukaan level sebagai pengganti grafik",
        "Pembaca mampu menyusun persamaan permukaan level sebuah fungsi tiga peubah, lalu menyebutkan bentuknya.",
        [
            "Permukaan level f(x, y, z) = k",
            "Beberapa nilai k yang berurutan",
            "Contoh f(x, y, z) = x² + y² + z² dengan k = 9",
        ],
        "Permukaan level adalah himpunan titik ruang tempat fungsi tiga peubah bernilai tetap. Karena grafiknya tidak "
        "dapat digambar di ruang tiga dimensi, permukaan level dipakai sebagai pengganti.",
        "Pertama tetapkan nilai k, lalu susun persamaannya, kemudian tentukan bentuk permukaannya, misalnya "
        "x² + y² + z² = 9 memberi bola berjari-jari 3.",
        "Contoh: f(x, y, z) = x² + y² + z² memiliki permukaan level bola berjari-jari 1, 2, dan 3 untuk k = 1, 4, dan 9. "
        "Latihan: tentukan permukaan level f(x, y, z) = x + y + z untuk k = 3.",
        "Pembahasan tidak membahas permukaan level yang saling berpotongan; bentuk itu hanya muncul pada medan yang "
        "tidak sederhana.",
        "Subbab ini memakai Subbab A dan kurva level Bab 4.",
        "Menyebut permukaan level sebagai grafik fungsi, sehingga dianggap berada di ruang empat dimensi.",
        S_03,
    ),
    s(
        "Membaca arah kenaikan dari kerapatan permukaan level",
        "Pembaca mampu menentukan arah kenaikan nilai fungsi dari kerapatan permukaan levelnya, lalu menyatakannya "
        "dalam kalimat.",
        [
            "Permukaan level rapat sebagai perubahan cepat",
            "Permukaan level renggang sebagai perubahan lambat",
            "Contoh f(x, y, z) = x² + y² + z² di sekitar titik asal",
        ],
        "Permukaan level yang rapat menandakan perubahan nilai yang cepat, sedangkan yang renggang menandakan perubahan "
        "lambat. Kerapatan itu dibaca sepanjang satu arah di ruang.",
        "Pertama pilih satu arah, lalu hitung jarak antarpermukaan level sepanjang arah itu, kemudian simpulkan "
        "kerapatannya, misalnya bola level x² + y² + z² = k makin rapat di dekat titik asal.",
        "Contoh: permukaan level x² + y² + z² = 1, 4, dan 9 berjarak 1, 1, dan 1 sepanjang sumbu x tetapi makin rapat di "
        "sekitar titik asal pada arah lain. Latihan: bandingkan kerapatan permukaan level f(x, y, z) = z.",
        "Pembahasan tidak memakai gradien untuk menyatakan arah kenaikan tercepat; gradien baru dibangun pada Buku 17.",
        "Subbab ini memakai Subbab C dan kurva level Bab 4.",
        "Menyimpulkan arah kenaikan dari satu permukaan level saja, padahal arahnya dibaca dari perbandingan dua "
        "permukaan.",
        S_04,
    ),
    s(
        "Penerapan medan nilai: suhu dan rapat",
        "Pembaca mampu menafsirkan fungsi tiga peubah sebagai medan nilai, lalu membaca permukaan levelnya sebagai "
        "himpunan titik bernilai sama.",
        [
            "Suhu T(x, y, z) sebagai medan nilai",
            "Permukaan isoterm sebagai permukaan level",
            "Contoh T(x, y, z) = 20 + z",
        ],
        "Fungsi tiga peubah sering menyatakan besaran yang terdistribusi di ruang, seperti suhu atau rapat. Permukaan "
        "levelnya menghimpun titik-titik yang bersuhu atau berapat sama.",
        "Pertama tafsirkan rumusnya sebagai besaran, lalu susun permukaan levelnya, kemudian beri nama sesuai "
        "besarannya, misalnya T = 20 + z memberi bidang mendatar untuk tiap suhu.",
        "Contoh: T(x, y, z) = 20 + z memiliki permukaan isoterm berupa bidang mendatar, dengan suhu 24 pada z = 4 dan "
        "20 pada z = 0. Latihan: tentukan permukaan isoterm T(x, y, z) = 10 − 2z pada suhu 6.",
        "Pembahasan tidak membahas perpindahan panas; laju perpindahan memerlukan turunan parsial dan dibahas pada "
        "Buku 17.",
        "Subbab ini memakai Subbab C dan D.",
        "Menganggap permukaan isoterm sebagai bidang mendatar untuk semua medan suhu, padahal bentuknya bergantung pada "
        "rumusnya.",
        S_05,
    ),
    s(
        "Kasus batas: permukaan level kosong dan permukaan level satu titik",
        "Pembaca mampu menentukan bahwa sebuah permukaan level kosong atau hanya berisi satu titik, lalu menjelaskan "
        "sebabnya dari jangkauan nilai fungsi.",
        [
            "Jangkauan nilai fungsi sebagai batas permukaan level",
            "Permukaan level kosong di luar jangkauan",
            "Contoh f(x, y, z) = x² + y² + z² pada k = −1",
        ],
        "Permukaan level kosong bila nilai k berada di luar jangkauan fungsi. Permukaan level satu titik muncul bila k "
        "tepat pada nilai terendah atau tertinggi fungsi.",
        "Pertama tentukan jangkauan nilainya, lalu bandingkan k dengan jangkauan itu, kemudian simpulkan bentuk "
        "permukaan levelnya, misalnya x² + y² + z² ≥ 0 sehingga k = −1 memberi himpunan kosong.",
        "Contoh: f(x, y, z) = x² + y² + z² memberi permukaan level kosong pada k = −1 dan satu titik pada k = 0. "
        "Latihan: tentukan permukaan level f(x, y, z) = x² + y² + z² + 1 pada k = 0.",
        "Pembahasan tidak membahas permukaan level yang berimpit; fungsi yang berbeda dapat memiliki permukaan level "
        "sama hanya bila rumusnya sebanding.",
        "Subbab ini memakai Subbab C dan menutup rangkaian fungsi tiga peubah.",
        "Menganggap permukaan level kosong sebagai kekeliruan hitung tanpa memeriksa jangkauan fungsinya.",
        S_06,
    ),
)
