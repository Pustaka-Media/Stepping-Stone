# -*- coding: utf-8 -*-
"""bab34_c15.py — Bab 15 Buku 34: Peta Keputusan: Bentuk Deret Mana yang Dipakai."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §6.1 pemilihan bentuk deret."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, ringkasan bentuk deret penuh dan setengah periode."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, peta keputusan antara deret penuh, sinus saja, dan kosinus saja."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 ringkasan pemilihan bentuk pendekatan."

BAB = bab(
    "Peta Keputusan: Bentuk Deret Mana yang Dipakai",
    "Bab ini menyusun peta keputusan untuk memilih antara deret penuh, deret sinus saja, dan deret kosinus saja, berdasarkan "
    "selang tempat fungsi diketahui dan perilaku yang diinginkan.",
    "Peta bersifat ringkasan dan tidak menggantikan perhitungan pada bab asal. Rumus koefisien tetap mengikuti Bab 3, Bab 4, "
    "dan Bab 8.",
    s(
        "Peta berdasarkan selang tempat fungsi diketahui",
        "Pembaca mampu memilih bentuk deret berdasarkan panjang selang yang tersedia.",
        ["Selang satu periode", "Selang setengah periode", "Bentuk yang sesuai"],
        "Bila fungsi diketahui pada satu periode penuh, deret penuh dipakai. Bila hanya setengah periode yang tersedia, deret "
        "setengah periode dipakai dengan pilihan ekstensi.",
        "Periksa panjang selang terhadap periode, lalu pilih deret penuh atau deret setengah periode.",
        "Contoh: fungsi pada −π sampai π memakai deret penuh, sedangkan fungsi pada 0 sampai π memakai deret setengah "
        "periode. Latihan: tentukan pilihan untuk fungsi pada 0 sampai 2π.",
        "Pembahasan tidak membahas selang yang lebih pendek dari setengah periode; selang dianggap cukup.",
        "Subbab ini merangkum Bab 4 dan Bab 8 menjadi satu patokan.",
        "Memakai deret setengah periode untuk fungsi yang sudah diketahui pada satu periode penuh.",
        S3,
    ),
    s(
        "Peta berdasarkan simetri fungsi",
        "Pembaca mampu memilih bentuk deret berdasarkan simetri fungsi.",
        ["Ganjil", "Genap", "Tanpa simetri"],
        "Fungsi ganjil hanya memerlukan deret sinus, fungsi genap hanya memerlukan deret kosinus, dan fungsi tanpa simetri "
        "memerlukan deret penuh. Peta ini menghemat separuh pekerjaan pada dua kasus pertama.",
        "Periksa simetri, tentukan bentuk deret, lalu hitung hanya koefisien yang diperlukan.",
        "Fungsi x³ adalah ganjil sehingga deretnya hanya sinus, sedangkan cos x genap sehingga deretnya hanya kosinus. "
        "Latihan: tentukan bentuk deret untuk fungsi sin x + 1.",
        "Pembahasan tidak membahas fungsi yang ganjil hanya pada sebagian selang; simetri dianggap menyeluruh.",
        "Subbab ini melanjutkan Bab 5 dan menjadi patokan kedua.",
        "Menyimpulkan simetri dari satu potong grafik yang kebetulan tampak simetris.",
        S1,
    ),
    s(
        "Peta berdasarkan perilaku di titik ujung",
        "Pembaca mampu memilih ekstensi berdasarkan perilaku yang diinginkan di titik ujung.",
        ["Nilai nol di ujung", "Kemiringan nol di ujung", "Pilihan ekstensi"],
        "Ekstensi ganjil memberi nilai nol di titik ujung, sedangkan ekstensi genap memberi kemiringan nol. Pilihan itu "
        "ditentukan oleh perilaku yang dituntut soal atau gejala yang dimodelkan.",
        "Tentukan perilaku yang diinginkan di titik ujung, pilih ekstensi yang sesuai, lalu hitung koefisiennya.",
        "Contoh: getaran yang terikat mati di ujung lebih sesuai dimodelkan dengan ekstensi ganjil. Latihan: tentukan pilihan "
        "untuk suhu yang mendatar di ujung pemodelan.",
        "Pembahasan tidak membahas pemodelan fisis secara rinci; perilaku di ujung dipakai sebagai patokan.",
        "Subbab ini melanjutkan Subbab A dan B serta menambah patokan ketiga.",
        "Memilih ekstensi yang bertentangan dengan syarat batas soal.",
        S4,
    ),
    s(
        "Peta berdasarkan tuntutan ketelitian di dekat loncatan",
        "Pembaca mampu memilih bentuk deret dan jumlah suku dengan mempertimbangkan loncatan.",
        ["Jarak ke loncatan", "Jumlah suku", "Bentuk yang lebih mulus"],
        "Bila pengamatan dilakukan dekat loncatan, bentuk deret yang lebih mulus di titik itu mengurangi lonjakan. Ekstensi "
        "genap pada fungsi yang bernilai sama di kedua ujung biasanya memberi hasil lebih mulus.",
        "Periksa letak pengamatan, pilih bentuk yang lebih mulus, lalu tentukan jumlah suku yang memadai.",
        "Contoh: fungsi yang bernilai nol di kedua ujung lebih baik diperpanjang genap agar tidak menimbulkan loncatan "
        "tambahan. Latihan: tentukan pilihan untuk pengamatan di dekat ujung selang.",
        "Pembahasan tidak menghitung besar lonjakan pada setiap pilihan; pilihan didasarkan pada kemulusan.",
        "Subbab ini melanjutkan Bab 7 dan Bab 11 serta menjadi patokan keempat.",
        "Memilih bentuk yang menimbulkan loncatan tambahan lalu mengira lonjakannya kesalahan hitung.",
        S2,
    ),
    s(
        "Menerapkan peta pada soal baru",
        "Pembaca mampu menerapkan peta keputusan secara berurutan pada soal yang belum dijumpai.",
        ["Urutan pemeriksaan", "Keputusan bentuk", "Pencatatan alasan"],
        "Penerapan peta mengikuti urutan: periksa panjang selang, periksa simetri, periksa perilaku di titik ujung, lalu "
        "periksa tuntutan ketelitian. Hasilnya dicatat sebagai keputusan bentuk deret beserta alasannya.",
        "Jalankan keempat pemeriksaan berurutan, catat keputusannya, lalu mulai perhitungan koefisien.",
        "Contoh: fungsi pada 0 sampai π yang harus nol di ujung memakai ekstensi ganjil dengan deret sinus. Latihan: terapkan "
        "peta pada satu fungsi pilihan.",
        "Pembahasan tidak menjamin peta selalu memberi pilihan terbaik; peta membantu mempersempit pilihan.",
        "Subbab ini menutup Bab 15 dan menyambung ke aplikasi Bab 16.",
        "Melompat ke perhitungan tanpa menjalankan pemeriksaan sehingga bentuk deretnya tidak sesuai soal.",
        S3,
    ),
)
