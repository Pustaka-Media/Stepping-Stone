# -*- coding: utf-8 -*-
"""bab15_c13.py — Bab 13 Buku 15: Persamaan Garis dan Bidang dalam Ruang."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 persamaan bidang."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 bidang melalui tiga titik."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 jejak bidang."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 garis dalam ruang."
S_05 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 bidang sejajar."

BAB = bab(
    "Persamaan Garis dan Bidang dalam Ruang",
    "Bab ini mengenalkan bidang datar dan garis dalam ruang sebagai perluasan persamaan linear. Penekanannya adalah "
    "membaca kemiringan bidang dari koefisiennya tanpa memakai vektor normal.",
    "Tanpa perkalian titik dan perkalian silang; rumus dibangun dari komponen tanpa mengandaikan vektor sudah dibaca, "
    "sedangkan vektor normal, sudut antara dua bidang, dan garis tegak lurus bidang dibahas pada Buku 22.",
    s(
        "Persamaan bidang datar dan koefisiennya",
        "Pembaca mampu membaca kemiringan bidang datar dari koefisien persamaannya, lalu menentukan titik potong dengan "
        "sumbu koordinat.",
        [
            "Bentuk ax + by + cz = d",
            "Titik potong dengan ketiga sumbu koordinat",
            "Contoh 2x + 3y + 6z = 12",
        ],
        "Bidang datar dalam ruang dinyatakan oleh persamaan linear ax + by + cz = d. Perbandingan koefisien a, b, dan c "
        "menentukan arah kemiringannya, sedangkan d menentukan jauhnya dari titik asal.",
        "Pertama baca koefisien ketiga peubah, lalu cari titik potong dengan sumbu dengan menetapkan dua peubah nol, "
        "kemudian gambar bidang melalui ketiga titik itu, misalnya 2x + 3y + 6z = 12 memotong sumbu di (6, 0, 0).",
        "Contoh: bidang 2x + 3y + 6z = 12 memotong sumbu x di (6, 0, 0), sumbu y di (0, 4, 0), dan sumbu z di (0, 0, 2). "
        "Latihan: tentukan tiga titik potong bidang x + 2y + 4z = 8.",
        "Pembahasan tidak membahas sudut antara dua bidang; sudut itu memerlukan vektor normal dari Buku 22.",
        "Subbab ini memakai bidang datar Bab 5 dan menjadi dasar seluruh bab.",
        "Menganggap bidang dengan tiga koefisien berbeda sebagai permukaan lengkung, padahal persamaannya linear.",
        S_01,
    ),
    s(
        "Bidang melalui tiga titik",
        "Pembaca mampu menentukan persamaan bidang yang melalui tiga titik, lalu memeriksanya dengan ketiga titik itu.",
        [
            "Penyusunan tiga persamaan dari tiga titik",
            "Penyelesaian koefisien secara berurutan",
            "Contoh bidang melalui (1, 0, 0), (0, 2, 0), dan (0, 0, 3)",
        ],
        "Bidang melalui tiga titik ditentukan dengan menyusun tiga persamaan dari ketiga titik itu. Penyelesaiannya "
        "memberi koefisien bidang yang dicari.",
        "Pertama masukkan ketiga titik ke bentuk ax + by + cz = d, lalu selesaikan koefisiennya, kemudian periksa dengan "
        "ketiga titik, misalnya titik potong sumbu memberi x/1 + y/2 + z/3 = 1.",
        "Contoh: bidang melalui (1, 0, 0), (0, 2, 0), dan (0, 0, 3) adalah 6x + 3y + 2z = 6. Latihan: tentukan bidang "
        "melalui (2, 0, 0), (0, 2, 0), dan (0, 0, 1).",
        "Pembahasan tidak memakai determinan untuk menyelesaikan sistem tiga persamaan; penyelesaian dikerjakan dengan "
        "eliminasi sederhana.",
        "Subbab ini memakai Subbab A dan sistem persamaan linear Buku 01 Bab 6.",
        "Memakai dua titik saja lalu menyimpulkan bidangnya, padahal tak hingga bidang melewati dua titik.",
        S_02,
    ),
    s(
        "Jejak bidang pada bidang koordinat",
        "Pembaca mampu menentukan jejak sebuah bidang pada ketiga bidang koordinat, lalu memakainya menggambar bidang "
        "itu.",
        [
            "Jejak pada bidang xy dengan z = 0",
            "Jejak berupa garis pada tiap bidang koordinat",
            "Contoh jejak bidang 2x + 3y + 6z = 12",
        ],
        "Jejak bidang pada bidang koordinat diperoleh dengan menetapkan satu peubah nol. Ketiga jejak itu berupa garis "
        "dan bersama-sama membentuk segitiga yang mewakili bidangnya.",
        "Pertama tetapkan z = 0 untuk jejak pada bidang xy, lalu ulangi untuk dua sumbu lainnya, kemudian gambar "
        "ketiganya, misalnya 2x + 3y = 12 pada bidang xy.",
        "Contoh: bidang 2x + 3y + 6z = 12 berjejak 2x + 3y = 12 pada bidang xy, 2x + 6z = 12 pada bidang xz, dan "
        "3y + 6z = 12 pada bidang yz. Latihan: tentukan ketiga jejak bidang x + y + z = 6.",
        "Pembahasan tidak membahas jejak bidang pada bidang miring; jejak hanya diambil pada bidang koordinat.",
        "Subbab ini memakai Subbab A dan garis pada bidang Buku 01 Bab 8.",
        "Menetapkan dua peubah nol sekaligus, sehingga jejaknya menyusut menjadi satu titik.",
        S_03,
    ),
    s(
        "Garis dalam ruang dan arahnya",
        "Pembaca mampu menyusun persamaan garis dalam ruang dari satu titik dan arahnya, lalu memeriksa titik lain pada "
        "garis itu.",
        [
            "Garis sebagai perpotongan dua bidang",
            "Arah garis dari selisih dua titik",
            "Contoh garis melalui (1, 2, 3) dan (4, 6, 3)",
        ],
        "Garis dalam ruang dapat ditulis sebagai perpotongan dua bidang datar, atau disusun dari satu titik dan arah "
        "perubahannya. Arah garis dibaca dari selisih dua titik yang dilaluinya.",
        "Pertama tentukan arah dari selisih dua titik, lalu tulis persamaan berparameter sederhana, kemudian periksa "
        "satu titik lain, misalnya arah (3, 4, 0) dari (1, 2, 3) ke (4, 6, 3).",
        "Contoh: garis melalui (1, 2, 3) dan (4, 6, 3) memiliki arah (3, 4, 0) sehingga z tetap 3 sepanjang garis itu. "
        "Latihan: tentukan arah garis melalui (2, 0, 1) dan (2, 5, 4).",
        "Pembahasan tidak memakai notasi vektor arah; arah ditulis sebagai selisih koordinat biasa.",
        "Subbab ini memakai Subbab A dan garis pada bidang Buku 01 Bab 8.",
        "Menganggap garis dalam ruang selalu dapat ditulis sebagai satu persamaan tunggal, padahal umumnya perlu dua "
        "persamaan.",
        S_04,
    ),
    s(
        "Bidang sejajar dan bidang berimpit",
        "Pembaca mampu membedakan bidang sejajar dari bidang berimpit dengan membandingkan koefisiennya, lalu "
        "menentukan jarak antara dua bidang sejajar sederhana.",
        [
            "Perbandingan koefisien yang sebanding",
            "Bidang berimpit bila seluruh persamaan sebanding",
            "Contoh 2x + 3y + 6z = 12 dan 4x + 6y + 12z = 12",
        ],
        "Dua bidang sejajar bila koefisien ketiga peubahnya sebanding tetapi konstanta ruas kanannya tidak sebanding "
        "dengan faktor yang sama. Bila seluruh persamaan sebanding, kedua bidang berimpit.",
        "Pertama bandingkan koefisiennya, lalu periksa konstanta ruas kanan, kemudian simpulkan hubungan kedua bidang, "
        "misalnya 4x + 6y + 12z = 12 setara dengan 2x + 3y + 6z = 6 sehingga sejajar dengan 2x + 3y + 6z = 12.",
        "Contoh: 2x + 3y + 6z = 12 dan 4x + 6y + 12z = 12 sejajar, sedangkan 2x + 3y + 6z = 12 dan 4x + 6y + 12z = 24 "
        "berimpit. Latihan: tentukan hubungan x + y + z = 3 dan 2x + 2y + 2z = 8.",
        "Pembahasan tidak membahas jarak dua bidang sejajar secara umum; jarak dihitung hanya bila koefisiennya sudah "
        "disetarakan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian garis serta bidang.",
        "Menyebut dua bidang berimpit karena koefisiennya sebanding, padahal konstantanya tidak sebanding dengan faktor "
        "yang sama.",
        S_05,
    ),
)
