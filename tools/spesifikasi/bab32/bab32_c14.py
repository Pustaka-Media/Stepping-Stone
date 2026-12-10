# -*- coding: utf-8 -*-
"""bab32_c14.py — Bab 14 Buku 32: Latihan Perhitungan dan Pembatasan Galat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 soal taksiran galat."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pembatasan galat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal batas galat."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal taksiran dan batas galat."

BAB = bab(
    "Latihan Perhitungan dan Pembatasan Galat",
    "Bab ini menghimpun latihan yang memadukan perhitungan aproksimasi dengan pembatasan galat lewat sisa Lagrange.",
    "Setiap latihan menuntut dua hasil: nilai aproksimasi dan batas galatnya. Nilai tanpa batas galat tidak dianggap "
    "jawaban lengkap.",
    s(
        "Latihan menghitung nilai dan batas galat",
        "Pembaca mampu menghitung nilai aproksimasi beserta batas galatnya secara lengkap.",
        ["Polinomial yang dipakai", "Batas M", "Hasil dan batasnya"],
        "Perhitungan lengkap memuat polinomial T_n, titik yang dihampiri, nilai hasilnya, dan batas galat dari sisa "
        "Lagrange. Keempat unsur itu saling melengkapi.",
        "Tentukan T_n, hitung nilainya, tentukan M pada selang, lalu hitung batas galatnya dan tulis hasil lengkapnya.",
        "Contoh: sin(0,5) ≈ 0,479427 dengan batas galat aman 0,00261 untuk n = 3. Latihan: hitung cos(0,5) dengan n = 4.",
        "Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.",
        "Subbab ini merangkum Bab 7 dan Bab 8 dalam bentuk soal.",
        "Memakai M di pusat saja sebagai batas, padahal batas harus berlaku di seluruh selang.",
        S2,
    ),
    s(
        "Latihan menentukan orde dari toleransi",
        "Pembaca mampu menentukan orde minimum yang memenuhi toleransi tertentu.",
        ["Ketaksamaan galat", "Percobaan bertahap", "Orde minimum"],
        "Orde minimum ditentukan dengan menyusun ketaksamaan galat lalu mencoba nilai n secara bertahap. Orde pertama yang "
        "memenuhi toleransi adalah jawabannya.",
        "Tulis batas galat sebagai fungsi n, uji n = 1, 2, 3, lalu hentikan pada n pertama yang memenuhi toleransi.",
        "Contoh: untuk e^{0,3} dengan toleransi 10⁻⁴ diperlukan n = 4 karena n = 3 masih memberi batas 0,000456. Latihan: tentukan n untuk cos 0,5 dengan toleransi "
        "10⁻⁶.",
        "Pembahasan tidak memakai taksiran asimtotik; percobaan langsung dianggap cukup.",
        "Subbab ini merangkum Bab 8 dalam bentuk soal.",
        "Berhenti pada orde yang batasnya belum dihitung.",
        S1,
    ),
    s(
        "Latihan batas galat pada pusat bukan nol",
        "Pembaca mampu menghitung batas galat pada pengembangan berpusat di titik selain nol.",
        ["Jarak ke pusat", "Batas M pada selang", "Batas galat"],
        "Pada pusat bukan nol, jarak yang dipakai adalah |x − a| dan M dicari pada selang antara a dan x. Kedua "
        "penyesuaian ini penting agar batasnya sah.",
        "Tentukan jarak ke pusat, tentukan M pada selang itu, lalu hitung batas galat dengan rumus sisa.",
        "Contoh: ln(1,1) lewat pusat 1 dengan n = 3 memberi 0,09533 dengan batas galat di bawah 0,00003. Latihan: hitung batas untuk √1,2 lewat "
        "pusat 1.",
        "Pembahasan tidak menuntut batas terketat; batas aman sudah memenuhi tujuan.",
        "Subbab ini merangkum Bab 6 dan Bab 7 dalam bentuk soal.",
        "Memakai jarak |x| padahal pusatnya bukan nol.",
        S4,
    ),
    s(
        "Latihan memilih antara dua aproksimasi",
        "Pembaca mampu membandingkan dua aproksimasi dan memilih yang lebih hemat untuk toleransi tertentu.",
        ["Orde yang diperlukan", "Banyak suku", "Pilihan akhir"],
        "Dua aproksimasi dapat mencapai toleransi yang sama dengan orde berbeda. Aproksimasi yang memerlukan orde lebih "
        "rendah dipilih karena perhitungannya lebih ringkas.",
        "Hitung orde minimum untuk kedua aproksimasi, bandingkan, lalu pilih yang lebih hemat beserta alasannya.",
        "Contoh: menghampiri e^{0,2} lewat deret langsung memerlukan n = 3, sedangkan lewat pengembangan (1 + u)^k bentuk lain dapat lebih ringkas. Latihan: "
        "bandingkan dua cara untuk sin 0,3.",
        "Pembahasan tidak membahas percepatan konvergensi khusus; perbandingan dibatasi pada orde minimum.",
        "Subbab ini merangkum Bab 8 dan Bab 13 dalam bentuk soal.",
        "Memilih aproksimasi dengan suku awal terbesar tanpa memeriksa orde minimumnya.",
        S3,
    ),
    s(
        "Latihan menulis laporan galat",
        "Pembaca mampu menuliskan laporan perhitungan galat yang lengkap dan dapat diperiksa.",
        ["Struktur laporan", "Alasan batas M", "Kesimpulan ketelitian"],
        "Laporan galat memuat polinomial, titik, nilai, batas M beserta alasan pemilihannya, dan batas galat akhir. "
        "Struktur ini memudahkan pemeriksaan ulang.",
        "Tulis kelima unsur itu berurutan, lalu periksa apakah batas galatnya lebih besar daripada galat sebenarnya.",
        "Contoh: laporan untuk sin(0,5) memuat T_3, M = 1, dan batas 0,00261. Latihan: susun laporan untuk cos 0,4.",
        "Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.",
        "Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15.",
        "Menuliskan batas galat tanpa menjelaskan asal nilai M.",
        S2,
    ),
)
