# -*- coding: utf-8 -*-
"""bab15_c15.py — Bab 15 Buku 15: Lingkaran, Bola, dan Daerah dalam Bidang Tegak."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 potongan bola."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 lingkaran potong bola."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 sabuk bola."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 luas penampang potong."
S_05 = "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), Bab 9 tali busur dan jarak titik pada lingkaran."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 bidang singgung bola."

BAB = bab(
    "Lingkaran, Bola, dan Daerah dalam Bidang Tegak",
    "Bab ini membaca hasil pemotongan bola oleh bidang datar sebagai lingkaran, lalu menghitung jari-jari, luas, dan "
    "tali busurnya. Setiap hasil diperiksa dengan jarak pusat ke bidang pemotong.",
    "Tanpa perhitungan luas selimut bola dan volume bagian bola; keduanya memerlukan integral permukaan serta integral "
    "lipat pada Buku 19 dan Buku 20.",
    s(
        "Lingkaran potong bola oleh bidang datar",
        "Pembaca mampu menentukan pusat dan jari-jari lingkaran potong bola oleh bidang datar, lalu memeriksanya dengan "
        "jarak pusat.",
        [
            "Pusat lingkaran potong sebagai titik pada bidang",
            "Jari-jari potong dari akar selisih kuadrat",
            "Contoh bola berjari-jari 5 dipotong bidang berjarak 3 dari pusat",
        ],
        "Bola yang dipotong bidang datar menghasilkan lingkaran. Pusat lingkaran itu adalah titik pada bidang yang "
        "terdekat ke pusat bola, dan jari-jarinya adalah √(R² − d²).",
        "Pertama tentukan jarak pusat bola ke bidang, lalu hitung jari-jari potongnya, kemudian tuliskan lingkarannya, "
        "misalnya R = 5 dan d = 3 memberi jari-jari 4.",
        "Contoh: bola x² + y² + z² = 25 yang dipotong bidang z = 3 memberi lingkaran x² + y² = 16 berpusat (0, 0, 3) "
        "berjari-jari 4. Latihan: tentukan jari-jari potong bola x² + y² + z² = 25 oleh bidang z = 4.",
        "Pembahasan tidak membahas luas bagian bola yang terpotong; luas itu memerlukan integral permukaan pada Buku 20.",
        "Subbab ini memakai bola Bab 2 dan perpotongan Bab 11.",
        "Menganggap jari-jari lingkaran potong sama dengan jari-jari bola untuk setiap ketinggian bidang.",
        S_01,
    ),
    s(
        "Memeriksa titik pada lingkaran potong",
        "Pembaca mampu memeriksa apakah sebuah titik terletak pada lingkaran potong, lalu memakai pemeriksaan itu "
        "melacak kekeliruan jari-jari.",
        [
            "Syarat titik pada bola dan pada bidang sekaligus",
            "Pemeriksaan dengan dua persamaan",
            "Contoh titik (4, 0, 3) pada potongan bola x² + y² + z² = 25",
        ],
        "Titik terletak pada lingkaran potong bila memenuhi persamaan bola dan persamaan bidang pemotongnya sekaligus. "
        "Pemeriksaan dengan dua persamaan itu cukup untuk melacak kekeliruan jari-jari.",
        "Pertama masukkan titik ke persamaan bola, lalu masukkan ke persamaan bidang, kemudian simpulkan, misalnya "
        "(4, 0, 3) memberi 16 + 9 = 25 dan z = 3.",
        "Contoh: titik (4, 0, 3) terletak pada lingkaran potong bola x² + y² + z² = 25 oleh bidang z = 3, sedangkan "
        "(5, 0, 3) tidak. Latihan: periksa (0, 4, 3) pada potongan yang sama.",
        "Pembahasan tidak membahas pemeriksaan dengan gambar; seluruh pemeriksaan memakai dua persamaan itu.",
        "Subbab ini memakai Subbab A dan pemeriksaan titik pada bola Bab 2.",
        "Memeriksa titik hanya pada persamaan bidangnya, sehingga titik di luar bola tetap dilaporkan terletak pada "
        "lingkaran potong.",
        S_02,
    ),
    s(
        "Sabuk bola di antara dua bidang sejajar",
        "Pembaca mampu menentukan batas sabuk bola di antara dua bidang sejajar, lalu menyebutkan bentuk daerahnya.",
        [
            "Sabuk sebagai bagian bola di antara dua bidang",
            "Jari-jari potong pada kedua batas",
            "Contoh bola berjari-jari 5 di antara z = 3 dan z = 5",
        ],
        "Sabuk bola adalah bagian bola yang terletak di antara dua bidang sejajar. Jari-jari potongnya mengecil dari "
        "batas bawah ke batas atas bila kedua bidang berada pada sisi yang sama.",
        "Pertama tentukan jari-jari potong pada kedua batas, lalu bandingkan, kemudian sebutkan bentuk sabuknya, "
        "misalnya z = 3 dan z = 5 pada bola berjari-jari 5 memberi jari-jari 4 dan 0.",
        "Contoh: bola x² + y² + z² = 25 di antara z = 3 dan z = 5 memberi sabuk dengan jari-jari 4 di bawah dan 0 di "
        "atas. Latihan: tentukan jari-jari potong bola berjari-jari 5 pada z = −3 dan z = 0.",
        "Pembahasan tidak menghitung luas sabuk bola; luas itu memerlukan integral permukaan pada Buku 20.",
        "Subbab ini memakai Subbab A dan pertidaksamaan Bab 16.",
        "Menganggap jari-jari sabuk tetap sepanjang ketinggian, padahal potongannya mengecil.",
        S_03,
    ),
    s(
        "Luas lingkaran potong pada tiap ketinggian",
        "Pembaca mampu menghitung luas lingkaran potong pada beberapa ketinggian, lalu membandingkan urutannya.",
        [
            "Luas potong sebagai π(R² − d²)",
            "Luas terbesar pada bidang melalui pusat",
            "Contoh bola berjari-jari 5 pada z = 0, 3, dan 4",
        ],
        "Luas lingkaran potong adalah π(R² − d²), dengan d jarak bidang ke pusat bola. Luas itu terbesar ketika bidang "
        "melalui pusat bola dan mengecil menuju tepi.",
        "Pertama hitung jari-jari potong, lalu terapkan rumus luas lingkaran, kemudian bandingkan dengan luas potong di "
        "ketinggian lain, misalnya z = 0 memberi 25π dan z = 3 memberi 16π.",
        "Contoh: bola berjari-jari 5 memberi luas potong 25π pada z = 0, 16π pada z = 3, dan 9π pada z = 4. Latihan: "
        "hitung luas potong bola berjari-jari 5 pada z = 4,8.",
        "Pembahasan tidak membahas luas irisan bola dengan bidang miring; bentuk itu dihitung dengan rumus jarak yang "
        "sama setelah jaraknya ditentukan.",
        "Subbab ini memakai Subbab A dan luas lingkaran Buku 01 Bab 9.",
        "Memakai jari-jari bola langsung pada rumus luas, sehingga luas potong selalu dilaporkan terbesar.",
        S_04,
    ),
    s(
        "Tali busur pada lingkaran potong",
        "Pembaca mampu menghitung panjang tali busur pada lingkaran potong, lalu memeriksanya dengan jarak antartitik.",
        [
            "Tali busur sebagai jarak dua titik pada lingkaran potong",
            "Tali busur terpanjang sebagai diameter potong",
            "Contoh titik (4, 0, 3) dan (0, 4, 3) pada potongan bola",
        ],
        "Tali busur lingkaran potong adalah jarak dua titik pada lingkaran itu. Tali busur terpanjangnya adalah diameter "
        "lingkaran potong, yaitu dua kali jari-jari potongnya.",
        "Pertama pastikan kedua titik terletak pada lingkaran potong, lalu hitung jaraknya, kemudian bandingkan dengan "
        "diameter potong, misalnya jarak (4, 0, 3) ke (0, 4, 3) adalah √32 ≈ 5,66.",
        "Contoh: titik (4, 0, 3) dan (0, 4, 3) terletak pada potongan bola berjari-jari 5 oleh z = 3 dengan tali busur "
        "√32 ≈ 5,66, sedangkan diameternya 8. Latihan: hitung tali busur (4, 0, 3) dan (−4, 0, 3).",
        "Pembahasan tidak membahas busur lingkaran dan panjangnya; panjang busur memerlukan sudut dan dibahas pada "
        "Buku 22.",
        "Subbab ini memakai Subbab A dan B serta jarak ruang Bab 3.",
        "Menyebut tali busur sebagai diameter untuk setiap pasangan titik, padahal hanya pasangan berhadapan yang "
        "mencapai diameter.",
        S_05,
    ),
    s(
        "Kasus batas: bidang singgung dan potongan kosong",
        "Pembaca mampu menentukan kapan bidang menyinggung bola dan kapan potongannya kosong, lalu menjelaskan sebabnya "
        "dari jarak pusat.",
        [
            "Bidang singgung saat jarak pusat sama dengan jari-jari",
            "Potongan kosong saat jarak pusat lebih besar daripada jari-jari",
            "Contoh bidang z = 5 pada bola berjari-jari 5",
        ],
        "Bidang menyinggung bola bila jaraknya ke pusat sama dengan jari-jari, sehingga lingkaran potongnya menyusut "
        "menjadi satu titik. Bila jaraknya lebih besar, potongannya kosong.",
        "Pertama hitung jarak pusat ke bidang, lalu bandingkan dengan jari-jari, kemudian simpulkan, misalnya jarak 5 "
        "pada bola berjari-jari 5 memberi satu titik singgung.",
        "Contoh: bidang z = 5 menyinggung bola x² + y² + z² = 25 di titik (0, 0, 5), sedangkan bidang z = 6 memberi "
        "potongan kosong. Latihan: tentukan kedudukan bidang z = −5 terhadap bola x² + y² + z² = 25.",
        "Pembahasan tidak membahas bidang singgung pada permukaan lengkung lain; bidang singgung umum memerlukan "
        "gradien dari Buku 17.",
        "Subbab ini memakai Subbab A dan kasus batas bola Bab 2.",
        "Menyebut potongan kosong sebagai lingkaran berjari-jari nol, padahal jari-jari nol hanya terjadi pada "
        "penyinggungan.",
        S_06,
    ),
)
