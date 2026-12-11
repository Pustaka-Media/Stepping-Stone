# -*- coding: utf-8 -*-
"""bab15_c14.py — Bab 14 Buku 15: Jarak Titik ke Bidang dan Proyeksi Titik."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 jarak titik ke bidang."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 rumus jarak titik ke bidang."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 jarak ke bidang melalui "
S_03 += "koefisien ternormalisasi."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 pemeriksaan jarak dengan titik pada bidang."
S_05 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 jarak dua bidang sejajar."
S_06 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 kasus titik pada bidang."

BAB = bab(
    "Jarak Titik ke Bidang dan Proyeksi Titik",
    "Bab ini menghitung jarak sebuah titik ke bidang datar. Rumusnya memakai koefisien bidang dan memberi hasil yang "
    "langsung dapat diperiksa dengan titik lain pada bidang yang sama.",
    "Tanpa pembahasan jarak titik ke garis dalam ruang dan jarak dua garis bersilangan; keduanya memerlukan perkalian "
    "silang dari Buku 22.",
    s(
        "Rumus jarak titik ke bidang",
        "Pembaca mampu menghitung jarak sebuah titik ke bidang datar dengan rumus koefisien, lalu menyatakan hasilnya "
        "sebagai bilangan tak negatif.",
        [
            "Bentuk rumus dengan nilai mutlak pembilang",
            "Penyebut sebagai akar jumlah kuadrat koefisien",
            "Contoh jarak (1, 2, 3) ke 2x + 2y + z = 6",
        ],
        "Jarak titik (x₀, y₀, z₀) ke bidang ax + by + cz = d adalah |ax₀ + by₀ + cz₀ − d| dibagi √(a² + b² + c²). Nilai "
        "mutlak dipakai agar hasilnya tak negatif.",
        "Pertama masukkan koordinat titik ke ruas kiri, lalu kurangi dengan d dan ambil nilai mutlaknya, kemudian bagi "
        "dengan akar jumlah kuadrat koefisien, misalnya |2 + 4 + 3 − 6|/3 = 1.",
        "Contoh: jarak (1, 2, 3) ke 2x + 2y + z = 6 adalah |2 + 4 + 3 − 6|/3 = 1. Latihan: hitung jarak (0, 0, 0) ke "
        "3x + 4y + 12z = 39.",
        "Pembahasan tidak membahas jarak berarah; tanda hasil hitung diabaikan karena jarak selalu tak negatif.",
        "Subbab ini memakai bidang datar Bab 13 dan jarak ruang Bab 3.",
        "Membagi dengan jumlah kuadrat koefisien tanpa menarik akar, sehingga hasilnya terlalu kecil.",
        S_01,
    ),
    s(
        "Jarak titik asal ke sebuah bidang",
        "Pembaca mampu menghitung jarak titik asal ke bidang datar, lalu menyederhanakan hasilnya menjadi bentuk paling "
        "ringkas.",
        [
            "Pembilang berupa nilai mutlak konstanta d",
            "Penyebut berupa akar jumlah kuadrat koefisien",
            "Contoh jarak titik asal ke 3x + 4y + 12z = 39",
        ],
        "Jarak titik asal ke bidang ax + by + cz = d adalah |d| dibagi √(a² + b² + c²). Bentuk itu merupakan kasus "
        "khusus rumus umum dengan titik (0, 0, 0).",
        "Pertama ambil nilai mutlak konstanta ruas kanan, lalu hitung akar jumlah kuadrat koefisien, kemudian bagi, "
        "misalnya 39 dibagi 13 memberi 3.",
        "Contoh: jarak titik asal ke 3x + 4y + 12z = 39 adalah 39/13 = 3, sedangkan jarak titik asal ke 2x + 2y + z = 6 "
        "adalah 2. Latihan: hitung jarak titik asal ke x + 2y + 2z = 9.",
        "Pembahasan tidak membahas bidang yang melalui titik asal sebagai kasus khusus; jaraknya nol dan langsung "
        "dibaca dari konstanta d yang nol.",
        "Subbab ini memakai Subbab A dan menyederhanakan hasil bagi.",
        "Lupa mengambil nilai mutlak sehingga jarak dilaporkan negatif untuk bidang dengan d negatif.",
        S_02,
    ),
    s(
        "Menyetarakan koefisien sebelum menghitung jarak",
        "Pembaca mampu menyetarakan koefisien dua bidang sejajar, lalu menghitung jarak antara keduanya.",
        [
            "Penyetaraan koefisien dengan faktor pengali",
            "Jarak dua bidang sejajar sebagai selisih konstanta",
            "Contoh 2x + 3y + 6z = 12 dan 4x + 6y + 12z = 36",
        ],
        "Jarak dua bidang sejajar dihitung setelah koefisien keduanya disetarakan. Setelah itu jaraknya adalah selisih "
        "konstanta ruas kanan dibagi akar jumlah kuadrat koefisien.",
        "Pertama samakan koefisien dengan mengalikan salah satu persamaan, lalu kurangkan konstantanya, kemudian bagi "
        "dengan akar jumlah kuadrat koefisien, misalnya selisih 18 dibagi 7 memberi 18/7.",
        "Contoh: 2x + 3y + 6z = 12 dan 4x + 6y + 12z = 36 jaraknya |18 − 12|/7 = 6/7 ≈ 0,86 setelah koefisien "
        "disetarakan. Latihan: hitung jarak x + y + z = 3 dan 2x + 2y + 2z = 10.",
        "Pembahasan tidak membahas jarak bidang yang tidak sejajar; dua bidang yang berpotongan memiliki jarak nol di "
        "garis potongnya.",
        "Subbab ini memakai Subbab A dan bidang sejajar Bab 13.",
        "Menghitung selisih konstanta tanpa menyetarakan koefisien lebih dahulu, sehingga hasilnya bukan jarak.",
        S_03,
    ),
    s(
        "Pemeriksaan hasil dengan menggeser titik sejajar bidang",
        "Pembaca mampu memeriksa hasil jarak dengan menggeser titik sejajar bidang, lalu menjelaskan mengapa hasilnya "
        "tetap sama.",
        [
            "Pergeseran yang memenuhi aΔx + bΔy + cΔz = 0",
            "Jarak yang tetap pada pergeseran sejajar bidang",
            "Contoh (1, 2, 3) dan (2, 2, 1) pada bidang 2x + 2y + z = 6",
        ],
        "Menggeser titik sejauh (Δx, Δy, Δz) yang memenuhi aΔx + bΔy + cΔz = 0 tidak mengubah jaraknya ke bidang "
        "ax + by + cz = d. Sifat itu dipakai memeriksa hasil hitung.",
        "Pertama pilih pergeseran yang menghasilkan nol pada ruas kiri, lalu hitung jarak kedua titik, kemudian "
        "bandingkan, misalnya pergeseran (1, 0, −2) memberi jarak 1 untuk kedua titik.",
        "Contoh: titik (1, 2, 3) dan (2, 2, 1) sama-sama berjarak 1 dari bidang 2x + 2y + z = 6 karena selisihnya "
        "(1, 0, −2) memenuhi 2 − 2 = 0. Latihan: periksa jarak (0, 0, 1) dan (1, −1, 1) ke bidang z = 0.",
        "Pembahasan tidak membahas proyeksi titik ke bidang; kaki jarak tidak dihitung karena arah tegak lurusnya "
        "memerlukan vektor dari Buku 22.",
        "Subbab ini memakai Subbab A dan jarak ruang Bab 3.",
        "Menganggap setiap pergeseran menjaga jarak, padahal hanya pergeseran sejajar bidang yang tidak mengubahnya.",
        S_04,
    ),
    s(
        "Jarak pada bidang mendatar dan bidang tegak",
        "Pembaca mampu menghitung jarak ke bidang mendatar dan bidang tegak sebagai kasus sederhana, lalu menjelaskan "
        "mengapa hasilnya langsung terbaca.",
        [
            "Bidang z = c sebagai bidang mendatar",
            "Bidang x = c sebagai bidang tegak",
            "Contoh jarak (2, 5, 7) ke z = 3 dan ke x = 6",
        ],
        "Jarak titik ke bidang mendatar z = c adalah selisih koordinat z-nya, sedangkan jarak ke bidang tegak x = c "
        "adalah selisih koordinat x-nya. Kedua bentuk itu merupakan kasus khusus rumus umum.",
        "Pertama kenali jenis bidangnya, lalu ambil selisih koordinat yang sesuai, kemudian tuliskan hasilnya, misalnya "
        "jarak (2, 5, 7) ke z = 3 adalah 4.",
        "Contoh: jarak (2, 5, 7) ke bidang z = 3 adalah 4, sedangkan jaraknya ke bidang x = 6 adalah 4 juga. Latihan: "
        "hitung jarak (4, 1, 2) ke bidang y = 5.",
        "Pembahasan tidak membahas bidang miring dengan satu koefisien nol lainnya; bentuk itu tetap dihitung dengan "
        "rumus umum.",
        "Subbab ini memakai Subbab A dan bidang datar Bab 13.",
        "Mengambil selisih koordinat yang salah untuk bidang tegak, sehingga jaraknya tertukar dengan koordinat lain.",
        S_05,
    ),
    s(
        "Kasus batas: titik pada bidang dan jarak nol",
        "Pembaca mampu menentukan bahwa sebuah titik terletak pada bidang, lalu menjelaskan arti jarak nol dalam "
        "perhitungan.",
        [
            "Pembilang nol sebagai tanda titik pada bidang",
            "Pemeriksaan dengan substitusi langsung",
            "Contoh titik (2, 1, 0) pada 2x + 2y + z = 6",
        ],
        "Jarak sebuah titik ke bidang bernilai nol tepat ketika titik itu terletak pada bidang tersebut. Pembilang rumus "
        "jarak menjadi nol, sehingga hasilnya nol tanpa perlu membagi lagi.",
        "Pertama substitusikan titik ke persamaan bidang, lalu periksa apakah hasilnya sama dengan d, kemudian simpulkan, "
        "misalnya (2, 1, 0) memberi 4 + 2 + 0 = 6 sehingga jaraknya nol.",
        "Contoh: titik (2, 1, 0) terletak pada 2x + 2y + z = 6 sehingga jaraknya 0, sedangkan (2, 1, 1) berjarak 1/3. "
        "Latihan: tentukan jarak (1, 1, 1) ke bidang x + y + z = 3.",
        "Pembahasan tidak membahas jarak titik ke permukaan lengkung; jarak seperti itu memerlukan optimasi pada Buku 18.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian jarak titik ke bidang.",
        "Melaporkan jarak nol sebagai kekeliruan hitung, padahal titiknya memang terletak pada bidang.",
        S_06,
    ),
)
