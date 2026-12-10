# -*- coding: utf-8 -*-
"""bab26_c18.py — Bab 18 Buku 26: Verifikasi Dua Jalur Perhitungan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 verifikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Verifying with Two Routes*."

BAB = bab(
    "Verifikasi: Membandingkan Dua Jalur Perhitungan",
    "Bab ini memeriksa hasil teorema dengan membandingkan jalur integral garis dan integral lipatnya.",
    "Tanpa pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
    s(
        "Menyusun dua jalur perhitungan",
        "Pembaca mampu menyusun kedua jalur, lalu membandingkan hasilnya.",
        ["Jalur integral garis per segmen", "Jalur integral lipat", "Contoh segitiga"],
        "Verifikasi disusun dengan menghitung integral garis per segmen dan integral lipat atas wilayahnya. Kesamaan hasil kedua jalur "
        "menjadi bukti kecocokan.",
        "Pertama hitung jalur garisnya, lalu jalur lipatnya, kemudian bandingkan hasilnya, misalnya segitiga.",
        "Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi 2 pada kedua jalur. Latihan: verifikasi medan "
        "⟨−2y, 2x⟩ pada segitiga yang sama.",
        "Pembahasan tidak membahas verifikasi untuk wilayah berlubang; bentuknya ada pada Subbab D.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 14.",
        "Membandingkan hasil dua jalur yang sama-sama memakai integral lipat.",
        S1,
    ),
    s(
        "Membandingkan dua bentuk teorema",
        "Pembaca mampu menghitung dua bentuk, lalu menjelaskan beda hasilnya.",
        ["Bentuk sirkulasi dan bentuk fluks", "Beda integrannya", "Contoh satu medan dua hasil"],
        "Perbandingan dua bentuk teorema memperlihatkan bahwa keduanya menghitung besaran berbeda pada wilayah yang sama. Hasilnya tidak "
        "seharusnya sama.",
        "Pertama hitung bentuk sirkulasi, lalu bentuk fluks, kemudian bandingkan perannya, misalnya satu medan dua hasil.",
        "Contoh: medan ⟨x, −y⟩ memberi sirkulasi 0 dan fluks 2π pada lingkaran satuan. Latihan: hitung kedua bentuk untuk medan "
        "⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas medan yang memberi kedua hasil sama; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 2.",
        "Menganggap kedua bentuk harus memberi hasil yang sama.",
        S2,
    ),
    s(
        "Memeriksa tanda dan orientasi",
        "Pembaca mampu memeriksa tanda, lalu melacak sumber perbedaannya.",
        ["Tanda dari arah batas", "Tanda dari selisih turunan", "Contoh dua orientasi"],
        "Perbedaan tanda antara kedua jalur biasanya berasal dari orientasi batas atau urutan pengurangan turunan. Pemeriksaan tanda "
        "dijalankan sebelum mencari penyebab lain.",
        "Pertama periksa arah batasnya, lalu urutan turunannya, kemudian bandingkan tandanya, misalnya dua orientasi berbeda.",
        "Contoh: hasil −2 pada jalur garis dan 2 pada jalur lipat menandakan orientasi batas yang terbalik. Latihan: perbaiki hasil "
        "−4 pada medan putar tegar.",
        "Pembahasan tidak membahas penyebab lain selain tanda; penyebab aljabar diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 12.",
        "Membuang tanda negatif tanpa melacak sumbernya.",
        S3,
    ),
    s(
        "Memeriksa hasil pada wilayah berlubang",
        "Pembaca mampu memeriksa batas lengkap, lalu mencocokkan hasil kedua jalur.",
        ["Batas luar dan lubang pada jalur garis", "Integral lipat di luar lubang", "Contoh cincin"],
        "Pada wilayah berlubang, jalur garis harus memuat batas lubangnya sedangkan jalur lipat berjalan di luar lubang. Kesamaan hasil "
        "keduanya memastikan batas sudah lengkap.",
        "Pertama hitung jalur garisnya, lalu jalur lipatnya, kemudian cocokkan hasilnya, misalnya cincin.",
        "Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π pada kedua jalur. Latihan: verifikasi fluks pada cincin "
        "yang sama.",
        "Pembahasan tidak membahas lebih dari satu lubang; contoh dibatasi satu lubang.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 10.",
        "Menghitung jalur garis tanpa batas lubang sehingga hasilnya tidak cocok.",
        S1,
    ),
    s(
        "Kasus batas: verifikasi yang cocok secara kebetulan",
        "Pembaca mampu mengenali kecocokan palsu, lalu menambah pemeriksaan ketiga.",
        ["Integran nol pada sebagian wilayah", "Pemeriksaan pada wilayah lebih kecil", "Contoh wilayah bersegmen"],
        "Kecocokan dua jalur dapat terjadi secara kebetulan bila integrannya nol pada sebagian wilayah. Pemeriksaan pada wilayah lebih "
        "kecil memunculkan kekeliruan yang tersisa.",
        "Pertama hitung kedua jalur, lalu ulangi pada wilayah lebih kecil, kemudian bandingkan hasilnya, misalnya wilayah bersegmen.",
        "Contoh: wilayah yang dibagi dua memberi hasil sama pada kedua jalur meski salah pada satu bagian. Latihan: periksa bagian "
        "kiri wilayah itu secara terpisah.",
        "Pembahasan tidak membahas pemeriksaan menyeluruh; pemeriksaan tambahan dilakukan pada bagian yang meragukan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Berhenti pada satu kecocokan tanpa memeriksa bagian wilayah yang integrannya nol.",
        S2,
    ),
)
