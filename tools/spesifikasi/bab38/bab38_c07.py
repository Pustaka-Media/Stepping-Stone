# -*- coding: utf-8 -*-
"""bab38_c07.py — Bab 7 Buku 38: Solusi Awal: Mengintegrasikan Persamaan Euler-Lagrange."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penyelesaian persamaan turunan kedua."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Solving Euler-Lagrange*, langkah penyelesaian dari bentuk khas ke solusi."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan linear orde dua."
S4 = "Paul's Online Math Notes, *Differential Equations — Second Order*, penyelesaian persamaan orde dua."

BAB = bab(
    "Solusi Awal: Mengintegrasikan Persamaan Euler-Lagrange",
    "Bab ini melatih penyelesaian persamaan Euler-Lagrange dari bentuk khasnya sampai solusi eksplisit yang memenuhi syarat "
    "batas.",
    "Pembahasan dibatasi pada persamaan yang dapat diselesaikan dengan dua integrasi atau dengan penurunan orde. Persamaan tak "
    "linear yang rumit tidak dibahas.",
    s(
        "Kasus turunan kedua konstan",
        "Pembaca mampu menyelesaikan kasus ketika persamaan Euler-Lagrange tereduksi menjadi turunan kedua konstan.",
        ["Dua integrasi", "Dua konstanta", "Garis lurus"],
        "Sebagian besar masalah panjang busur menghasilkan persamaan turunan kedua sama dengan nol. Penyelesaiannya menuntut dua "
        "integrasi dan memberi garis lurus dengan dua konstanta.",
        "Integrasikan sekali, integrasikan lagi, lalu tentukan kedua konstantanya dari syarat batas.",
        "Contoh: syarat nol di nol dan satu di satu memberi jawaban y = x. Latihan: selesaikan untuk syarat satu di nol dan tiga di "
        "dua.",
        "Pembahasan tidak membahas kasus dengan kemiringan tak hingga; bentuk fungsi dipakai.",
        "Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi kasus paling sederhana.",
        "Menentukan konstanta dari satu ujung saja sehingga jawabannya belum tunggal.",
        S1,
    ),
    s(
        "Kasus persamaan linear orde dua",
        "Pembaca mampu menyelesaikan kasus persamaan linear orde dua berkoefisien tetap.",
        ["Persamaan karakteristik", "Akar real atau kompleks", "Syarat batas"],
        "Sebagian pembobot menghasilkan persamaan linear orde dua berkoefisien tetap. Penyelesaiannya memakai persamaan "
        "karakteristik seperti pada Buku 36, lalu disesuaikan dengan syarat batasnya.",
        "Susun persamaan karakteristiknya, tentukan akarnya, tulis solusi umumnya, lalu terapkan syarat batasnya.",
        "Contoh: pembobot turunan kuadrat ditambah fungsi kuadrat memberi akar satu dan minus satu sehingga jawabannya kombinasi "
        "eksponensial. Latihan: selesaikan bila pembobotnya memberi akar ±2.",
        "Pembahasan tidak mengulang seluruh kasus akar Buku 36; bentuk yang muncul diulang secukupnya.",
        "Subbab ini melanjutkan Subbab A dan pengetahuan Buku 36.",
        "Menerapkan syarat awal, bukan syarat batas, sehingga kedua konstantanya tidak dapat ditentukan.",
        S3,
    ),
    s(
        "Penurunan orde lewat identitas",
        "Pembaca mampu menurunkan orde persamaan dengan identitas Beltrami atau ketetapan momentum.",
        ["Persamaan orde satu", "Integrasi langsung", "Pemeriksaan"],
        "Bila pembobot memenuhi salah satu syarat khusus, persamaan Euler-Lagrange dapat diturunkan ordenya menjadi persamaan "
        "orde satu. Persamaan itu diselesaikan dengan integrasi langsung atau pemisahan peubah.",
        "Periksa syarat khususnya, turunkan ordenya, integrasikan, lalu periksa hasilnya pada persamaan asalnya.",
        "Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan menghasilkan persamaan orde satu yang "
        "terpisah. Latihan: selesaikan untuk fungsi berbentuk kosinus hiperbolik dengan parameter dua.",
        "Pembahasan tidak membahas penurunan orde dengan cara lain; identitas Beltrami dan momentum dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta Bab 5 dan Bab 6.",
        "Menurunkan orde tanpa memeriksa apakah syarat khususnya benar-benar terpenuhi.",
        S2,
    ),
    s(
        "Menyesuaikan dengan syarat batas",
        "Pembaca mampu menyesuaikan solusi umum dengan syarat batas pada masalah variasi.",
        ["Dua syarat", "Sistem persamaan", "Kasus tanpa solusi"],
        "Syarat batas pada masalah variasi memberi dua persamaan untuk dua konstanta. Pada sebagian masalah, sistem itu tidak "
        "memiliki penyelesaian sehingga tidak ada fungsi stasioner dengan bentuk yang diandaikan.",
        "Terapkan kedua syarat, selesaikan sistemnya, lalu periksa apakah penyelesaiannya ada dan masuk akal.",
        "Contoh: syarat yang saling bertentangan pada persamaan turunan kedua nol menandakan tidak ada garis lurus yang memenuhi. "
        "Latihan: periksa keberadaan jawaban untuk syarat nol di nol dan nol di satu.",
        "Pembahasan tidak membahas kasus tanpa solusi secara panjang; keberadaannya diperiksa.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi kendali kelayakan.",
        "Memaksakan solusi dengan konstanta yang tidak masuk akal meskipun sistemnya tidak konsisten.",
        S4,
    ),
    s(
        "Memeriksa nilai fungsional akhir",
        "Pembaca mampu memeriksa nilai fungsional jawaban yang diperoleh.",
        ["Nilai integral", "Perbandingan kandidat", "Kesimpulan terbatas"],
        "Nilai fungsional jawaban dihitung dan dibandingkan dengan kandidat lain yang memenuhi syarat batas. Perbandingan itu "
        "menguatkan dugaan minimum, tetapi belum membuktikannya.",
        "Hitung nilai fungsionalnya, bandingkan dengan kandidat lain, lalu simpulkan dengan menyebut batasnya.",
        "Contoh: jawaban sinus hiperbolik memberi nilai 1,3130, lebih kecil daripada garis lurus yang memberi 1,3333. Latihan: "
        "bandingkan dengan kandidat fungsi pangkat tiga.",
        "Pembahasan tidak membuktikan minimum secara menyeluruh; pemeriksaan variasi kedua ada di Bab 12.",
        "Subbab ini menutup Bab 7 dan menyambung ke ujung bebas Bab 8.",
        "Menyimpulkan jawaban pasti minimum hanya karena nilainya lebih kecil dari satu kandidat.",
        S1,
    ),
)
