# -*- coding: utf-8 -*-
"""bab18_c17.py — Bab 17 Buku 18: Peta Keputusan: Substitusi, Lagrange, atau Penelusuran Langsung."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 pemilihan metode."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemilihan cara."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 strategi optimasi."

BAB = bab(
    "Peta Keputusan: Substitusi, Lagrange, atau Penelusuran Langsung",
    "Bab ini menyusun urutan pemilihan metode berdasarkan bentuk kendala dan sifat fungsi.",
    "Tanpa pembahasan pemilihan algoritme numerik; penelusuran langsung dibatasi pada pemeriksaan gradien nol dan batas.",
    s(
        "Penelusuran langsung: kapan dipakai",
        "Pembaca mampu memilih penelusuran langsung, lalu menjelaskan alasan pemilihannya pada masalah tanpa kendala.",
        [
            "Masalah tanpa kendala",
            "Pemeriksaan titik kritis dan batas",
            "Contoh f(x, y) = x² + y² − 4x",
        ],
        "Penelusuran langsung dipakai bila masalah tidak memiliki kendala persamaan. Caranya mencari titik gradien nol, "
        "lalu memeriksa batas bila daerahnya terbatas.",
        "Pertama periksa apakah ada kendala persamaan, lalu cari titik kritisnya, kemudian periksa batasnya, misalnya "
        "x² + y² − 4x memberi titik kritis (2, 0).",
        "Contoh: f(x, y) = x² + y² − 4x tanpa kendala memiliki titik kritis (2, 0) sebagai minimum dengan nilai −4. "
        "Latihan: tentukan titik kritis f(x, y) = x² + y² + 6y.",
        "Pembahasan tidak membahas masalah tanpa kendala dengan banyak titik kritis; contoh dibatasi pada satu titik kritis.",
        "Subbab ini memakai kondisi kritis Bab 3 dan ekstrem global Bab 1.",
        "Memakai pengali Lagrange pada masalah tanpa kendala, sehingga tidak ada persamaan tambahan yang dapat dipakai.",
        S1,
    ),
    s(
        "Substitusi: kapan dipakai",
        "Pembaca mampu memilih substitusi, lalu menjelaskan syarat kendala yang membuatnya ringkas.",
        [
            "Kendala linear atau sederhana",
            "Satu peubah dapat dinyatakan dari kendala",
            "Contoh kendala y = 4 − x",
        ],
        "Substitusi dipakai bila kendala memungkinkan satu peubah dinyatakan dengan peubah lain tanpa akar atau pecahan "
        "rumit. Cara itu menurunkan masalah menjadi optimasi satu peubah.",
        "Pertama periksa apakah kendalanya dapat diselesaikan untuk satu peubah, lalu substitusikan, kemudian optimalkan, "
        "misalnya y = 4 − x pada fungsi dua peubah.",
        "Contoh: kendala y = 4 − x dapat disubstitusikan sehingga f(x, y) = x y menjadi 4x − x² dengan maksimum di x = 2. "
        "Latihan: substitusikan kendala y = 10 − 2x pada f = x y.",
        "Pembahasan tidak membahas kendala yang menghasilkan dua cabang; kasus itu diselesaikan dengan Lagrange.",
        "Subbab ini memakai metode substitusi Bab 7.",
        "Memaksakan substitusi pada kendala berakar, sehingga muncul dua cabang yang tidak diperiksa.",
        S2,
    ),
    s(
        "Lagrange: kapan dipakai",
        "Pembaca mampu memilih pengali Lagrange, lalu menjelaskan keadaan yang membuatnya lebih tepat daripada substitusi.",
        [
            "Kendala yang sulit diselesaikan untuk satu peubah",
            "Dua kendala sekaligus",
            "Contoh kendala x² + y² = 8",
        ],
        "Pengali Lagrange dipakai bila kendala sulit dinyatakan sebagai satu peubah atau bila ada dua kendala sekaligus. "
        "Cara itu mempertahankan bentuk kendalanya tanpa substitusi.",
        "Pertama periksa bentuk kendalanya, lalu pilih pengali bila substitusi merepotkan, kemudian susun sistemnya, "
        "misalnya x² + y² = 8 dengan fungsi x + y.",
        "Contoh: kendala x² + y² = 8 dengan f(x, y) = x + y diselesaikan dengan pengali dan memberi kandidat (2, 2). "
        "Latihan: pilih cara untuk kendala x² + y² = 25 dengan f = x y.",
        "Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada bentuk kendalanya.",
        "Subbab ini memakai pengali Lagrange Bab 8 dan Bab 9.",
        "Memakai substitusi pada kendala lingkaran, sehingga muncul akar dan dua cabang tanda.",
        S3,
    ),
    s(
        "Peta keputusan dalam bentuk bagan",
        "Pembaca mampu menyusun peta keputusan, lalu menerapkannya pada tiga masalah berbeda.",
        [
            "Pertanyaan berurutan tentang kendala",
            "Pilihan metode pada setiap jawaban",
            "Contoh tiga masalah dengan cara berbeda",
        ],
        "Peta keputusan berisi pertanyaan berurutan: apakah ada kendala, berapa banyak, dan apakah kendalanya mudah "
        "disubstitusi. Jawaban pertanyaan itu menentukan metode yang dipakai.",
        "Pertama tanyakan ada tidaknya kendala, lalu tanyakan banyaknya kendala, kemudian pilih metodenya, misalnya tanpa "
        "kendala memakai penelusuran langsung.",
        "Contoh: masalah tanpa kendala memakai penelusuran langsung, satu kendala linear memakai substitusi, dan dua "
        "kendala memakai Lagrange. Latihan: susun peta untuk masalah dengan satu kendala lingkaran.",
        "Pembahasan tidak membahas masalah dengan kendala pertidaksamaan; bentuk itu diperiksa dengan batas daerah.",
        "Subbab ini memakai Subbab A sampai C dan peta keputusan Buku 01 Bab 1.",
        "Memilih metode sebelum memeriksa bentuk kendalanya, sehingga cara yang dipakai tidak sesuai.",
        S1,
    ),
    s(
        "Kasus batas: masalah yang dapat diselesaikan dua cara",
        "Pembaca mampu menyelesaikan satu masalah dengan dua cara, lalu membandingkan hasil dan panjang langkahnya.",
        [
            "Penyelesaian substitusi dan Lagrange pada masalah yang sama",
            "Pemeriksaan kesamaan hasil",
            "Contoh f(x, y) = x² + y² dengan x + y = 4",
        ],
        "Sebagian masalah dapat diselesaikan dengan substitusi maupun Lagrange, dan kedua cara memberi kandidat yang sama. "
        "Perbandingan itu dipakai sebagai pemeriksa hasil, bukan sebagai keharusan.",
        "Pertama pilih satu cara, lalu selesaikan dengan cara lain, kemudian bandingkan hasilnya, misalnya x² + y² dengan "
        "x + y = 4 memberi (2, 2) pada kedua cara.",
        "Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memberi (2, 2) baik lewat substitusi maupun Lagrange. Latihan: "
        "bandingkan kedua cara untuk f = x y dengan x + y = 10.",
        "Pembahasan tidak membahas masalah yang hanya dapat diselesaikan satu cara; contoh dibatasi pada masalah sederhana.",
        "Subbab ini memakai Subbab B dan C serta menutup peta keputusan.",
        "Menganggap kesamaan hasil membuktikan kebenaran metode, padahal keduanya dapat salah pada kendala yang sama.",
        S2,
    ),
)
