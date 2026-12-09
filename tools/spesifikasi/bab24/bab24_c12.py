# -*- coding: utf-8 -*-
"""bab24_c12.py — Bab 12 Buku 24: Perbandingan Lintasan Berbeda."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 perbandingan lintasan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 membandingkan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Comparing Paths*."

BAB = bab(
    "Perbandingan Lintasan Berbeda pada Satu Medan",
    "Bab ini membandingkan hasil integral beberapa lintasan untuk membaca sifat medan secara empiris.",
    "Tanpa kesimpulan umum dari dua contoh; simpulan hanya berlaku untuk medan yang diuji.",
    s(
        "Membandingkan lintasan lurus dan lengkung",
        "Pembaca mampu menghitung dua lintasan, lalu menjelaskan sumber perbedaan hasilnya.",
        ["Ruas lurus dan busur", "Perbedaan akibat arah medan", "Contoh F = ⟨−y, x⟩"],
        "Perbedaan hasil antara ruas lurus dan busur berasal dari arah medan sepanjang lintasan. Pada medan nonkonservatif, "
        "perbedaan itu tetap ada meski ujungnya sama.",
        "Pertama hitung hasil pada ruas lurus, lalu pada busurnya, kemudian bandingkan selisihnya, misalnya F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ dari (0, 0) ke (1, 1) memberi 1 lewat lintasan bersumbu dan 0 lewat ruas lurus. Latihan: bandingkan "
        "untuk F = ⟨x, y⟩.",
        "Pembahasan tidak membahas penyebab aljabar perbedaan itu; sebabnya ada pada Buku 25 Bab 3.",
        "Subbab ini memakai penilaian Bab 3 dan pembandingan Bab 5.",
        "Menyimpulkan kedua lintasan sama karena panjang busurnya sama.",
        S1,
    ),
    s(
        "Perbandingan beberapa lintasan pada medan bebas lintasan",
        "Pembaca mampu memeriksa kesamaan hasil, lalu menjelaskan artinya.",
        ["Hasil sama pada semua lintasan uji", "Hanya bergantung titik ujung", "Contoh F = ⟨2x, 2y⟩"],
        "Pada medan bebas lintasan, semua lintasan dengan ujung sama memberi hasil yang sama. Kesamaan itu menjadi ciri khas medan "
        "semacam ini.",
        "Pertama hitung tiga lintasan berbeda, lalu bandingkan hasilnya, kemudian simpulkan sifat medannya, misalnya "
        "F = ⟨2x, 2y⟩.",
        "Contoh: F = ⟨2x, 2y⟩ dari (0, 0) ke (1, 2) selalu memberi 5 pada lintasan lurus, bersegmen, maupun busur. Latihan: uji "
        "medan ⟨3x², 3y²⟩.",
        "Pembahasan tidak membahas bukti bebas lintasan; buktinya ada pada Buku 25 Bab 2.",
        "Subbab ini memakai Subbab A dan bebas lintasan Bab 5.",
        "Menyimpulkan bebas lintasan hanya dari dua lintasan yang kebetulan sama.",
        S2,
    ),
    s(
        "Perbandingan hasil pada lintasan tertutup",
        "Pembaca mampu menghitung dua kurva tertutup, lalu membandingkan sirkulasinya.",
        ["Dua kurva tertutup berbeda", "Perbandingan sirkulasi", "Contoh dua lingkaran berpusat sama"],
        "Dua kurva tertutup pada medan yang sama dapat memberi sirkulasi berbeda bergantung pada besar medan di sepanjang kurvanya. "
        "Perbandingan itu memperlihatkan pola ketergantungannya.",
        "Pertama hitung sirkulasi kurva pertama, lalu kurva kedua, kemudian bandingkan hasilnya, misalnya dua lingkaran berpusat "
        "sama.",
        "Contoh: F = ⟨−y, x⟩ memberi 2π pada lingkaran jari-jari 1 dan 8π pada jari-jari 2. Latihan: bandingkan lingkaran jari-jari "
        "1 dan 3.",
        "Pembahasan tidak membahas hubungan sirkulasi dengan luas; hubungan itu ada pada Buku 26 Bab 3.",
        "Subbab ini memakai Subbab A dan sirkulasi Bab 8.",
        "Menganggap sirkulasi sama pada semua kurva tertutup medan itu.",
        S3,
    ),
    s(
        "Perbandingan lintasan yang menyimpang dari medan",
        "Pembaca mampu memilih lintasan, lalu menjelaskan hasil nol karena arah tegak lurus.",
        ["Lintasan tegak lurus medan", "Hasil nol sebagai pembanding", "Contoh medan radial pada lingkaran"],
        "Lintasan yang selalu tegak lurus medan memberi hasil nol. Hasil itu dipakai sebagai pembanding untuk lintasan yang sebagian "
        "searah medan.",
        "Pertama periksa arah medan terhadap lintasan, lalu hitung hasilnya, kemudian bandingkan dengan lintasan searah, misalnya "
        "medan radial pada lingkaran.",
        "Contoh: medan radial ⟨x, y⟩ pada lingkaran berpusat memberi 0, sedangkan pada ruas radial memberi selisih kuadrat jarak. "
        "Latihan: hitung medan radial pada ruas dari (1, 0) ke (3, 0).",
        "Pembahasan tidak membahas lintasan yang tegak lurus hanya di sebagian titik; bentuk itu dipecah per bagian.",
        "Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13.",
        "Menyimpulkan hasil nol karena medan lemah, padahal arahnya tegak lurus.",
        S1,
    ),
    s(
        "Kasus batas: kesimpulan dari dua contoh yang menyesatkan",
        "Pembaca mampu menguji kesimpulan, lalu menambah lintasan uji sebelum menyimpulkan.",
        ["Dua contoh yang kebetulan sama", "Perlunya lintasan uji ketiga", "Contoh medan hampir bebas lintasan"],
        "Kesimpulan dari dua lintasan dapat menyesatkan bila keduanya kebetulan memberi hasil sama. Lintasan uji ketiga diperlukan "
        "sebelum sifat medannya disimpulkan.",
        "Pertama catat hasil dua lintasan, lalu pilih lintasan ketiga yang berbeda bentuknya, kemudian bandingkan hasilnya, misalnya "
        "medan hampir bebas lintasan.",
        "Contoh: medan ⟨x + 0,01y, y⟩ memberi hasil hampir sama pada dua lintasan namun berbeda pada lintasan ketiga. Latihan: uji "
        "lintasan keempat untuk medan itu.",
        "Pembahasan tidak membahas jumlah lintasan uji yang memadai; contoh memakai tiga lintasan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian perbandingan lintasan.",
        "Menyimpulkan sifat medan hanya dari dua lintasan yang dipilih kebetulan.",
        S2,
    ),
)
