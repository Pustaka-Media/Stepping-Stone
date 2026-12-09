# -*- coding: utf-8 -*-
"""bab19_c05.py — Bab 5 Buku 19: Teorema Fubini dan Kapan Urutan Boleh Ditukar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 teorema Fubini."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 teorema Fubini."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals* dan *Fubini*."

BAB = bab(
    "Teorema Fubini dan Kapan Urutan Boleh Ditukar",
    "Bab ini menetapkan syarat aman pertukaran urutan integrasi dan akibatnya pada perhitungan.",
    "Tanpa bukti formal teorema dan tanpa integral tak wajar; bukti dilewati dan integral tak wajar dibahas di Buku 12.",
    s(
        "Pernyataan teorema Fubini",
        "Pembaca mampu menyatakan teorema Fubini, lalu menyebutkan syarat yang dipakai.",
        [
            "Kekontinuan fungsi pada persegi panjang",
            "Kesamaan dua urutan integral",
            "Contoh x y pada persegi satuan",
        ],
        "Teorema Fubini menyatakan bahwa pada persegi panjang dengan fungsi kontinu, kedua urutan integrasi memberi nilai "
        "yang sama. Kesamaan itu berlaku karena penjumlahannya hanya berbeda urutan penambahan.",
        "Pertama periksa kekontinuan fungsinya, lalu hitung dengan satu urutan, kemudian periksa dengan urutan lain, misalnya "
        "x y pada persegi satuan.",
        "Contoh: x y pada 0 ≤ x, y ≤ 1 memberi 1/4 pada kedua urutan integrasi. Latihan: periksa kesamaan urutan untuk "
        "integran x² + y pada persegi 0 ≤ x, y ≤ 2.",
        "Pembahasan tidak membuktikan teorema; pernyataannya dipakai sebagai izin bertukar urutan.",
        "Subbab ini memakai integral berurutan Bab 2 dan kekontinuan Buku 03 Bab 3.",
        "Memakai teorema Fubini tanpa memeriksa wilayah dan kekontinuannya, sehingga izin bertukar urutan tidak sah.",
        S1,
    ),
    s(
        "Pertukaran urutan pada batas bergantung peubah",
        "Pembaca mampu menukar urutan pada batas bergantung peubah, lalu menuliskan batas baru yang setara.",
        [
            "Penggambaran ulang wilayah",
            "Batas baru hasil pertukaran",
            "Contoh segitiga 0 ≤ y ≤ x ≤ 1",
        ],
        "Pada batas bergantung peubah, pertukaran urutan menuntut penulisan ulang wilayahnya, bukan sekadar menukar lambang. "
        "Batas barunya dibaca dari gambar wilayah yang sama.",
        "Pertama gambar wilayahnya, lalu baca batas baru menurut arah yang baru, kemudian tuliskan integralnya, misalnya "
        "0 ≤ y ≤ x ≤ 1 menjadi x dari y sampai 1.",
        "Contoh: segitiga 0 ≤ y ≤ x ≤ 1 ditulis dengan x dari y sampai 1 dan y dari 0 sampai 1. Latihan: tukar urutan pada "
        "wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.",
        "Pembahasan tidak membahas wilayah yang memerlukan pemecahan setelah ditukar; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A dan wilayah tipe I serta tipe II Bab 4.",
        "Menukar lambang diferensial tanpa mengubah batasnya, sehingga wilayahnya ikut berubah.",
        S2,
    ),
    s(
        "Pertukaran untuk menyederhanakan integran",
        "Pembaca mampu memilih urutan yang membuat integran dapat diintegralkan, lalu menjelaskan alasannya.",
        [
            "Integran yang sulit diintegralkan pada satu urutan",
            "Urutan lain yang membuat antiturunannya tersedia",
            "Contoh ∫₀¹∫ₓ¹ e^(−y²) dy dx",
        ],
        "Sebagian integran tidak memiliki antiturunan dasar pada satu urutan, tetapi dapat diintegralkan pada urutan lain. "
        "Pertukaran urutan dipakai untuk memperoleh antiturunan yang tersedia.",
        "Pertama periksa urutan semula, lalu gambar wilayahnya, kemudian tukar urutannya dan evaluasi, misalnya e^(−y²) "
        "dengan segitiga 0 ≤ x ≤ y ≤ 1.",
        "Contoh: ∫₀¹∫ₓ¹ e^(−y²) dy dx ditukar menjadi ∫₀¹∫₀ʸ e^(−y²) dx dy sehingga bernilai (1 − e⁻¹)/2. Latihan: tukar "
        "urutan ∫₀¹∫₀ʸ x² dx dy.",
        "Pembahasan tidak membahas integran yang tetap tanpa antiturunan dasar setelah ditukar; kasus itu diselesaikan "
        "secara numerik pada Bab 16.",
        "Subbab ini memakai Subbab B dan eksponensial Buku 05 Bab 4.",
        "Menukar urutan tanpa memeriksa apakah antiturunannya benar-benar tersedia setelah ditukar.",
        S3,
    ),
    s(
        "Kapan pertukaran tidak boleh dilakukan",
        "Pembaca mampu menentukan kapan pertukaran tidak boleh dilakukan, lalu menyebutkan akibatnya.",
        [
            "Fungsi tidak kontinu pada wilayah",
            "Nilai kedua urutan yang berbeda",
            "Contoh fungsi dengan tanda berlawanan",
        ],
        "Pertukaran urutan tidak dijamin sah bila fungsinya tidak kontinu pada wilayahnya atau bila integralnya tak wajar. "
        "Pada keadaan itu kedua urutan dapat memberi nilai berbeda.",
        "Pertama periksa kekontinuan fungsinya, lalu periksa apakah integralnya wajar, kemudian putuskan boleh atau tidak, "
        "misalnya fungsi dengan kutub di dalam wilayah.",
        "Contoh: fungsi yang memiliki kutub di dalam wilayah dapat memberi nilai berbeda pada dua urutan integrasi. Latihan: "
        "periksa kekontinuan 1/(x + y) pada persegi 0 ≤ x, y ≤ 1.",
        "Pembahasan tidak membahas contoh tanding yang rumit; contoh dibatasi pada fungsi dengan kutub sederhana.",
        "Subbab ini memakai Subbab A dan integral tak wajar Buku 12 Bab 1.",
        "Menganggap pertukaran selalu sah karena hasilnya kebetulan sama pada contoh mudah.",
        S1,
    ),
    s(
        "Pemeriksaan hasil setelah pertukaran",
        "Pembaca mampu memeriksa hasil setelah pertukaran, lalu memastikan wilayah dan nilai akhirnya tetap.",
        [
            "Pemeriksaan wilayah yang sama",
            "Pemeriksaan nilai akhir yang sama",
            "Contoh segitiga dengan hasil 1/2",
        ],
        "Hasil pertukaran diperiksa dari dua hal: wilayahnya harus tetap sama dan nilai akhirnya harus sama. Bila salah "
        "satunya berubah, penulisan batas barunya keliru.",
        "Pertama periksa wilayahnya, lalu hitung nilai akhirnya, kemudian bandingkan dengan hasil urutan semula, misalnya "
        "segitiga dengan nilai 1/2.",
        "Contoh: integran x + y pada segitiga 0 ≤ x ≤ y ≤ 1 memberi 1/2 pada kedua urutan. Latihan: periksa hasil 1/3 untuk "
        "integran x y pada segitiga yang sama.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan gambar berskala; pemeriksaan dilakukan lewat batas dan nilai.",
        "Subbab ini memakai Subbab A sampai D dan pemeriksaan hasil Bab 2.",
        "Hanya memeriksa nilai akhirnya tanpa memeriksa wilayahnya, sehingga batas yang salah tetap lolos.",
        S2,
    ),
    s(
        "Kasus batas: pertukaran pada wilayah yang bercabang",
        "Pembaca mampu menangani pertukaran pada wilayah bercabang, lalu memecahnya menjadi bagian yang sah.",
        [
            "Wilayah yang terbelah dua setelah ditukar",
            "Penjumlahan dua integral hasil pemecahan",
            "Contoh wilayah di atas y = x² dan di bawah y = 1",
        ],
        "Wilayah yang setelah ditukar terbelah dua harus dipecah menjadi dua integral. Pemecahan itu dilakukan pada titik "
        "tempat batas kirinya berganti fungsi.",
        "Pertama gambar wilayahnya pada arah baru, lalu cari titik pergantiannya, kemudian jumlahkan kedua integralnya, "
        "misalnya wilayah di atas y = x² dan di bawah y = 1.",
        "Contoh: wilayah 0 ≤ y ≤ 1 dengan x dari −√y sampai √y ditulis sebagai satu integral setelah ditukar. Latihan: tukar "
        "urutan pada wilayah 0 ≤ x ≤ 1 dengan y dari x sampai 1.",
        "Pembahasan tidak membahas wilayah dengan lebih dari dua cabang; bentuknya dipecah berulang pada Bab 14.",
        "Subbab ini memakai Subbab B dan menutup rangkaian teorema Fubini.",
        "Memaksa satu integral untuk wilayah bercabang, sehingga salah satu cabangnya terlewat.",
        S3,
    ),
)
