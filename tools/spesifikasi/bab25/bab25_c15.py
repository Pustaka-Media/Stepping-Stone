# -*- coding: utf-8 -*-
"""bab25_c15.py — Bab 15 Buku 25: Peta Keputusan Uji atau Hitung Langsung."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 strategi perhitungan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 strategi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Choosing a Method*."

BAB = bab(
    "Peta Keputusan: Uji Konservatif atau Hitung Lintasan Langsung",
    "Bab ini menyusun urutan langkah memilih antara menghitung integral langsung dan memakai potensial.",
    "Tanpa peta keputusan untuk integral permukaan; peta itu ada pada Buku 28 Bab 3.",
    s(
        "Peta keputusan empat langkah",
        "Pembaca mampu menjalankan peta, lalu memilih metode pada satu soal.",
        ["Langkah uji sifat medan", "Langkah pemeriksaan domain", "Contoh soal dua metode"],
        "Peta keputusan dimulai dari uji sifat medan, lalu pemeriksaan domain, kemudian pemilihan metode. Urutan itu mencegah "
        "pemakaian potensial pada medan yang tidak memenuhinya.",
        "Pertama jalankan ujinya, lalu periksa domainnya, kemudian pilih metode sesuai hasilnya, misalnya dua soal berbeda.",
        "Contoh: medan ⟨2x, 2y⟩ lolos uji sehingga kerja dihitung lewat potensial, sedangkan ⟨−y, x⟩ dihitung langsung. Latihan: "
        "putuskan metode untuk medan ⟨y z, x z, x y⟩.",
        "Pembahasan tidak membahas waktu tempuh perhitungan; pemilihan didasarkan pada sifat medan.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4.",
        "Memilih potensial lebih dulu lalu baru menguji medannya.",
        S1,
    ),
    s(
        "Kapan integral langsung lebih cepat",
        "Pembaca mampu menilai beban hitung, lalu memilih integral langsung pada kasus tertentu.",
        ["Parameterisasi sederhana", "Lintasan pendek dan lurus", "Contoh medan nonkonservatif pada ruas"],
        "Integral langsung lebih cepat bila lintasannya sederhana dan medannya tidak konservatif. Pada kasus seperti itu pencarian "
        "potensial hanya membuang waktu.",
        "Pertama nilai bentuk lintasannya, lalu periksa sifat medannya, kemudian pilih integral langsung bila sesuai, misalnya medan "
        "nonkonservatif pada ruas.",
        "Contoh: medan ⟨−y, x⟩ pada ruas lurus dari (0, 0) ke (1, 1) dihitung langsung dan memberi 0. Latihan: hitung medan yang sama "
        "pada ruas tegak dari (1, 0) ke (1, 1).",
        "Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk aljabar.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Memaksakan pencarian potensial meski medannya gagal uji.",
        S2,
    ),
    s(
        "Kapan potensial lebih cepat",
        "Pembaca mampu menilai beban hitung, lalu memilih potensial pada kasus berliku.",
        ["Lintasan berliku atau bersegmen banyak", "Medan konservatif yang sudah diketahui", "Contoh lintasan majemuk"],
        "Potensial lebih cepat bila lintasannya berliku atau terdiri atas banyak segmen. Selisih nilai potensial di kedua ujung "
        "menggantikan seluruh perhitungan segmen.",
        "Pertama pastikan medannya konservatif, lalu cari potensialnya, kemudian hitung selisihnya, misalnya lintasan majemuk.",
        "Contoh: medan ⟨2x, 2y⟩ pada lintasan lima segmen dari (0, 0) ke (1, 2) cukup dihitung dengan selisih potensial 5. Latihan: "
        "hitung medan ⟨3x², 3y²⟩ pada lintasan serupa dari (0, 0) ke (1, 1).",
        "Pembahasan tidak membahas pencarian potensial yang sulit; contoh memakai potensial sederhana.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 8.",
        "Menghitung tiap segmen meski medannya konservatif dan potensialnya tersedia.",
        S3,
    ),
    s(
        "Peta keputusan pada medan dengan singularitas",
        "Pembaca mampu memeriksa singularitas, lalu menyesuaikan pilihan metodenya.",
        ["Singularitas di dalam lintasan", "Pemilihan metode yang harus diubah", "Contoh lingkaran pengeliling"],
        "Medan dengan singularitas di dalam lintasan tidak dapat diselesaikan dengan potensial menyeluruh. Pilihan metodenya "
        "bergeser ke perhitungan langsung atau pemecahan lintasan.",
        "Pertama tandai singularitasnya, lalu periksa letaknya terhadap lintasan, kemudian pilih metode yang sesuai, misalnya "
        "lingkaran pengeliling.",
        "Contoh: medan ⟨−y, x, 0⟩/r² pada lingkaran pengeliling harus dihitung langsung dan memberi 2π. Latihan: tentukan metode "
        "untuk lingkaran yang tidak memuat pusat.",
        "Pembahasan tidak membahas pemecahan lintasan di titik singular; bentuk itu ada pada Buku 24 Bab 10.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 11.",
        "Memakai potensial sudut tanpa memotong domain sehingga hasilnya melompat.",
        S1,
    ),
    s(
        "Kasus batas: peta keputusan yang keliru karena uji cepat",
        "Pembaca mampu memeriksa uji cepat, lalu memakai uji lengkap sebelum memutuskan.",
        ["Uji cepat dua lintasan yang menyesatkan", "Perlunya uji turunan atau curl", "Contoh medan serupa"],
        "Uji cepat dengan dua lintasan dapat menyesatkan bila lintasan yang dipilih kebetulan memberi hasil sama. Uji turunan silang "
        "atau uji curl harus dijalankan sebelum metode dipilih.",
        "Pertama jalankan uji cepat, lalu lengkapi dengan uji turunan, kemudian putuskan metodenya, misalnya medan serupa.",
        "Contoh: medan ⟨x + 0,01y, y⟩ memberi hasil hampir sama pada dua lintasan namun gagal uji turunan silang. Latihan: putuskan "
        "metode untuk medan itu.",
        "Pembahasan tidak membahas toleransi galat uji cepat; keputusan memakai uji turunan yang bersifat pasti.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian peta keputusan.",
        "Memilih potensial berdasarkan dua lintasan uji yang kebetulan sama.",
        S2,
    ),
    s(
        "Peta keputusan untuk medan tiga dimensi",
        "Pembaca mampu menjalankan peta pada medan ruang, lalu memilih metode yang sesuai.",
        ["Uji curl tiga komponen", "Pemilihan metode lintasan ruang", "Contoh dua medan ruang"],
        "Pada medan ruang, peta keputusan memakai uji curl sebelum pemilihan metode. Medan dengan curl nol dan domain simpel "
        "terhubung diselesaikan lewat potensial.",
        "Pertama hitung curl-nya, lalu periksa domainnya, kemudian pilih metodenya, misalnya dua medan ruang.",
        "Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga dihitung lewat potensial x y z. Latihan: putuskan metode untuk medan "
        "⟨z, 0, 0⟩.",
        "Pembahasan tidak membahas medan ruang bersingularitas garis; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 4.",
        "Memakai uji dua dimensi pada medan ruang sehingga komponen z terlewat.",
        S3,
    ),
)
