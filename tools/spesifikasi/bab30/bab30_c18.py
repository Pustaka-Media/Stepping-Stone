# -*- coding: utf-8 -*-
"""bab30_c18.py — Bab 18 Buku 30: Pendahuluan Deret Fungsi dan Kekonvergenannya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret fungsi dan jumlah parsialnya."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 pengantar deret fungsi."
S3 = "Paul's Online Math Notes, *Calculus II — Power Series*, bagian deret fungsi sebagai pendahuluan deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret fungsi sederhana dan daerah kekonvergenannya."

BAB = bab(
    "Pendahuluan Deret Fungsi dan Kekonvergenannya",
    "Bab ini memperluas pembahasan deret bilangan ke deret yang sukunya berupa fungsi, dengan penekanan pada "
    "penentuan daerah kekonvergenannya.",
    "Pembahasan berhenti pada deret fungsi secara umum. Deret pangkat dengan radius dan operasinya menjadi isi "
    "Buku 31, sedangkan deret Taylor menjadi isi Buku 32.",
    s(
        "Deret fungsi dan jumlah parsialnya",
        "Pembaca mampu menuliskan deret fungsi dan membentuk jumlah parsial fungsinya.",
        ["Suku f_k(x)", "Jumlah parsial S_n(x)", "Nilai deret pada titik"],
        "Deret fungsi berbentuk ∑ f_k(x) dengan jumlah parsial S_n(x). Pada setiap titik x, deret ini menjadi deret "
        "bilangan yang dapat diperiksa dengan uji dari bab sebelumnya.",
        "Tulis jumlah parsialnya, pilih titik x, periksa kekonvergenan deret bilangannya, lalu tulis fungsi jumlahnya.",
        "Contoh: ∑ x^k memiliki jumlah parsial (1 − x^{n+1})/(1 − x) yang konvergen untuk |x| < 1. Latihan: tulis "
        "jumlah parsial ∑ x^k/k.",
        "Pembahasan tidak memakai kekonvergenan seragam; hal itu menjadi isi Buku 31 Bab 18.",
        "Subbab ini melanjutkan deret bilangan Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Menjumlahkan deret fungsi dengan rumus deret bilangan tanpa memeriksa titiknya.",
        S2,
    ),
    s(
        "Daerah kekonvergenan deret fungsi",
        "Pembaca mampu menentukan himpunan titik tempat deret fungsi konvergen.",
        ["Pemeriksaan per titik", "Batas daerah", "Penulisan selang"],
        "Daerah kekonvergenan adalah himpunan semua x yang membuat deret bilangannya konvergen. Batasnya ditentukan oleh "
        "uji yang dipakai, biasanya uji rasio atau uji akar.",
        "Terapkan uji pada suku mutlaknya, selesaikan ketaksamaan yang muncul, periksa titik batasnya, lalu tulis daerahnya.",
        "Contoh: ∑ x^k/k konvergen untuk |x| < 1 dan divergen di x = 1 serta konvergen di x = −1. Latihan: tentukan "
        "daerah kekonvergenan ∑ x^k/k².",
        "Pembahasan tidak membahas deret fungsi yang daerahnya rumit; daerahnya selalu berbentuk selang.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal deret pangkat pada Buku 31 Bab 3.",
        "Menuliskan daerah kekonvergenan tanpa memeriksa titik batasnya.",
        S3,
    ),
    s(
        "Uji rasio pada deret fungsi",
        "Pembaca mampu memakai uji rasio untuk memperoleh batas daerah kekonvergenan.",
        ["Nisbah |f_{k+1}/f_k|", "Ketaksamaan dalam x", "Batas daerah"],
        "Uji rasio pada deret fungsi menghasilkan ketaksamaan dalam x. Himpunan x yang memenuhi ketaksamaan itu adalah "
        "bagian dalam daerah kekonvergenan.",
        "Susun nisbahnya, sederhanakan sebagai fungsi x, selesaikan ketaksamaan kurang dari 1, lalu periksa batasnya.",
        "Contoh: ∑ x^k/k! memberi nisbah |x|/(k+1) yang menuju 0 untuk semua x sehingga daerahnya seluruh garis real. "
        "Latihan: tentukan daerah untuk ∑ x^k/k².",
        "Pembahasan tidak memakai uji akar pada deret fungsi; uji rasio sudah memadai untuk contoh yang dipilih.",
        "Subbab ini melanjutkan Subbab B dan menjadi keterampilan inti bab ini.",
        "Menyelesaikan ketaksamaan tanpa memeriksa apakah nisbahnya bergantung pada x.",
        S4,
    ),
    s(
        "Fungsi jumlah dan sifatnya",
        "Pembaca mampu menuliskan fungsi jumlah deret dan memeriksa sifatnya pada daerah kekonvergenan.",
        ["Fungsi jumlah S(x)", "Kesinambungan pada daerah", "Peringatan di titik batas"],
        "Fungsi jumlah S(x) adalah nilai deret pada setiap titik daerahnya. Sifat S pada titik batas dapat berbeda dari "
        "sifatnya di dalam daerah, sehingga pemeriksaan batas selalu dilakukan terpisah.",
        "Tentukan daerahnya, tulis fungsi jumlahnya, lalu periksa perilakunya di dalam dan di titik batas.",
        "Contoh: ∑ x^k memberi S(x) = 1/(1 − x) untuk |x| < 1, sedangkan di x = 1 deretnya divergen. Latihan: tentukan "
        "S(x) untuk ∑ x^k/2^k.",
        "Pembahasan tidak membahas penukaran limit dengan turunan atau integral; hal itu menjadi isi Buku 31 Bab 6.",
        "Subbab ini melanjutkan Subbab B dan C dan menyiapkan deret pangkat pada Buku 31.",
        "Menganggap fungsi jumlah berlaku juga pada titik batas yang sebenarnya divergen.",
        S1,
    ),
    s(
        "Kaitan deret fungsi dengan deret pangkat",
        "Pembaca mampu menjelaskan bahwa deret pangkat adalah bentuk khusus deret fungsi.",
        ["Bentuk c_k(x − a)^k", "Kaitan dengan deret fungsi umum", "Jembatan ke Buku 31"],
        "Deret pangkat adalah deret fungsi dengan suku berbentuk c_k(x − a)^k. Karena itu seluruh gagasan pada bab ini "
        "berlaku, dan Buku 31 hanya menambahkan struktur khusus pada daerah kekonvergenannya.",
        "Kenali bentuk sukunya, tetapkan a dan c_k, lalu tentukan daerahnya dengan uji yang sama seperti pada bab ini.",
        "Contoh: ∑ (x − 2)^k/3^k adalah deret pangkat dengan a = 2 dan c_k = 1/3^k. Latihan: tentukan a dan c_k untuk "
        "∑ k x^k.",
        "Pembahasan tidak membahas radius konvergensi secara khusus; topik itu menjadi isi Buku 31 Bab 2.",
        "Subbab ini menutup Bab 18 dan menyambung langsung ke Buku 31.",
        "Menganggap deret pangkat memiliki daerah kekonvergenan yang selalu berbentuk seluruh garis real.",
        S3,
    ),
)
