# -*- coding: utf-8 -*-
"""bab29_c19.py — Bab 19 Buku 29: Latihan Terpadu Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 soal latihan barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, himpunan latihan limit barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 soal latihan gabungan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Sequences*, soal latihan bertingkat."

BAB = bab(
    "Latihan Terpadu Barisan",
    "Bab ini menghimpun latihan yang menuntut pemilihan alat dari beberapa kemungkinan, bukan pemakaian satu rumus "
    "yang baru saja diajarkan.",
    "Tingkat kesulitan latihan dinaikkan bertahap, tetapi seluruh alat yang dipakai sudah dibahas pada Bab 1 sampai 18. "
    "Tidak ada materi baru pada bab ini.",
    s(
        "Latihan bentuk rasional dan akar",
        "Pembaca mampu menyelesaikan barisan berbentuk rasional dan akar dengan langkah yang tepat dan ringkas.",
        ["Pembagian pangkat tertinggi", "Rasionalisasi", "Pemeriksaan hasil"],
        "Barisan rasional diselesaikan dengan pembagian pangkat tertinggi, sedangkan barisan berselisih akar memerlukan "
        "rasionalisasi. Pemilihan langkah bergantung pada bentuk sukunya.",
        "Kenali bentuknya, pilih pembagian atau rasionalisasi, sederhanakan, lalu hitung limit beserta alasannya.",
        "Contoh: (√(n² + 2n))/(n + 1) → 1 karena masing-masing bagian dibagi n. Latihan: hitung limit "
        "(3n² − 2√n)/(n² + 5).",
        "Pembahasan tidak memakai L'Hôpital untuk bentuk akar; cara itu hanya dipakai bila diperlukan pada bentuk lain.",
        "Subbab ini merangkum Bab 6 dan Bab 8 dalam bentuk soal.",
        "Memakai rasionalisasi pada bentuk yang cukup diselesaikan dengan pembagian sehingga langkahnya berlebih.",
        S2,
    ),
    s(
        "Latihan barisan geometri dan faktorial",
        "Pembaca mampu memilih uji rasio atau tangga pertumbuhan pada barisan yang memuat pangkat dan faktorial.",
        ["Rasio suku berdekatan", "Tangga pertumbuhan", "Nisbah campuran"],
        "Barisan yang memuat pangkat dengan basis tetap lebih mudah dibaca lewat uji rasio, sedangkan nisbah campuran "
        "lebih cepat dibaca lewat tangga pertumbuhan.",
        "Hitung rasio atau bandingkan jenis pertumbuhannya, tentukan arahnya, lalu tuliskan limit beserta alasannya.",
        "Contoh: 3^n/n³ → ∞ karena eksponen mengalahkan pangkat. Latihan: tentukan limit (n! + 2^n)/(n^n + 3^n).",
        "Pembahasan tidak menuntut perhitungan nilai tengah; cukup arah dan alasannya.",
        "Subbab ini merangkum Bab 7 dan Bab 8 dalam bentuk soal.",
        "Membandingkan suku pada n kecil lalu menyimpulkan arah jangka panjangnya.",
        S3,
    ),
    s(
        "Latihan bentuk tak tentu",
        "Pembaca mampu menyelesaikan bentuk tak tentu campuran dan menyebut bentuknya lebih dahulu.",
        ["Pengenalan bentuk", "Penulisan ulang", "Pengembalian logaritma"],
        "Setiap soal bentuk tak tentu dimulai dengan penamaan bentuknya. Penamaan ini menentukan penulisan ulang yang "
        "dipakai, dan pada bentuk berpangkatan menuntut pengembalian lewat eksponensial.",
        "Sebut bentuknya, tulis ulang, hitung limit, periksa langkah pengembalian, lalu simpulkan.",
        "Contoh: n(1 − cos(1/n)) berbentuk 0·∞ dan setelah ditulis ulang menuju 0. Latihan: tentukan limit "
        "(1 + 2/n)^{n/3}.",
        "Pembahasan tidak memakai deret untuk cos; pendekatan itu masuk Buku 32 Bab 11.",
        "Subbab ini merangkum Bab 14 dalam bentuk soal bertingkat.",
        "Menyebut bentuk tak tentu secara keliru sehingga langkah penulisan ulangnya tidak sesuai.",
        S1,
    ),
    s(
        "Latihan bukti singkat",
        "Pembaca mampu menuliskan bukti singkat kekonvergenan atau ketidakkonvergenan dalam lima sampai delapan baris.",
        ["Pemilihan alat", "Urutan langkah", "Kelengkapan syarat"],
        "Bukti singkat tetap menuntut pemilihan alat yang tepat, urutan langkah yang runtut, dan penyebutan syarat. "
        "Panjang bukti bukan ukuran kesahihannya.",
        "Tentukan apa yang hendak ditunjukkan, pilih alat, tulis langkahnya, sebut syaratnya, lalu tutup kesimpulannya.",
        "Contoh: bukti bahwa (1 + (−1)^n)/n → 0 cukup lewat apitan dengan 2/n. Latihan: buktikan bahwa "
        "n/(n² + 1) konvergen dan tentukan limitnya.",
        "Pembahasan tidak menuntut penulisan kuantor; yang dinilai kesahihan dan kelengkapan alasan.",
        "Subbab ini merangkum Bab 15 dalam bentuk latihan bertingkat.",
        "Menutup bukti dengan kesimpulan yang lebih kuat daripada yang ditunjukkan.",
        S4,
    ),
    s(
        "Latihan campuran dengan verifikasi numerik",
        "Pembaca mampu memadukan perhitungan analitis dan pemeriksaan numerik pada satu soal.",
        ["Hasil analitis", "Tabel pembanding", "Pemeriksaan kewajaran"],
        "Verifikasi numerik dipakai untuk memeriksa kewajaran hasil analitis, bukan untuk menggantikannya. Bila keduanya "
        "berbeda, kesalahannya harus dicari pada langkah analitis lebih dahulu.",
        "Hitung secara analitis, susun tabel pembanding, bandingkan hasilnya, lalu telusuri bila ada ketidaksesuaian.",
        "Contoh: limit (1 + 1/n)^n ditetapkan e ≈ 2,718 dan tabel pada n = 1000 memberi 2,7169 sehingga hasilnya wajar. "
        "Latihan: verifikasi limit (1 − 1/n)^n dengan tabel.",
        "Pembahasan tidak menuntut ketelitian lebih dari empat angka di belakang koma.",
        "Subbab ini merangkum Bab 18 dan menutup rangkaian latihan inti Buku 29.",
        "Mengubah hasil analitis agar cocok dengan tabel, bukan memeriksa ulang langkah analitisnya.",
        S2,
    ),
)
