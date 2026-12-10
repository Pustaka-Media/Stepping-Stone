# -*- coding: utf-8 -*-
"""bab33_c10.py — Bab 10 Buku 33: Analisis Langkah dan Galat Pendekatan Turunan."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 orde galat selisih terhingga."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran galat pada perhitungan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, perbandingan galat selisih maju dan tengah."
S4 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, penggunaan deret Taylor untuk menaksir galat."

BAB = bab(
    "Analisis Langkah dan Galat Pendekatan Turunan",
    "Bab ini menelaah hubungan antara lebar langkah dan galat taksiran turunan, termasuk cara membaca orde galat dari "
    "tabel hasil hitung.",
    "Analisis dilakukan lewat tabel galat, bukan lewat penurunan rumus umum. Turunan yang ditinjau dianggap cukup mulus.",
    s(
        "Membaca orde galat dari tabel",
        "Pembaca mampu menentukan orde galat suatu rumus dengan membandingkan galat pada dua lebar langkah.",
        ["Penggandaan atau pembagian h", "Nisbah galat", "Penentuan pangkat"],
        "Orde galat terbaca dari nisbah galat ketika h dibagi dua. Bila galat menyusut menjadi seperempat, ordonya dua; "
        "bila menjadi separuh, ordonya satu.",
        "Hitung galat pada dua h yang berbeda dengan nisbah tetap, hitung nisbah galatnya, lalu simpulkan pangkatnya.",
        "Contoh: pada selisih tengah e^x, h = 0,1 memberi galat 0,001667 dan h = 0,05 memberi 0,0004167, nisbahnya 4. "
        "Latihan: tentukan orde selisih maju dari data serupa.",
        "Pembahasan tidak memakai notasi O besar; orde dinyatakan sebagai pangkat hasil pengamatan.",
        "Subbab ini melanjutkan selisih terhingga Bab 9 dan menjadi alat analisis bab ini.",
        "Menyimpulkan orde dari satu pasang h yang kebetulan berdekatan.",
        S3,
    ),
    s(
        "Galat selisih maju secara terperinci",
        "Pembaca mampu menaksir galat selisih maju dan memeriksa kesesuaiannya dengan hasil hitung.",
        ["Suku galat seperdua h", "Turunan kedua", "Kesesuaian taksiran"],
        "Galat selisih maju kira-kira seperdua h kali turunan kedua di titik itu. Tanda galat bergantung pada tanda "
        "turunan kedua sehingga hasil dapat terlalu besar atau terlalu kecil.",
        "Hitung turunan kedua, kalikan dengan seperdua h, lalu bandingkan taksiran galat itu dengan galat sebenarnya.",
        "Contoh: pada e^x di 0 dengan h = 0,1, taksiran galat 0,05 sedangkan galat sebenarnya 0,0517. Latihan: ulangi "
        "untuk h = 0,01.",
        "Pembahasan tidak menurunkan rumus galat; rumus dipakai sebagai taksiran orde pertama.",
        "Subbab ini melanjutkan Subbab A dan memperjelas orde satu.",
        "Mengabaikan tanda galat sehingga arah penyimpangan hasil tidak diketahui.",
        S4,
    ),
    s(
        "Galat selisih tengah secara terperinci",
        "Pembaca mampu menaksir galat selisih tengah dan membandingkannya dengan selisih maju.",
        ["Suku galat seperenam h kuadrat", "Turunan ketiga", "Perbandingan langsung"],
        "Galat selisih tengah kira-kira seperenam h kuadrat kali turunan ketiga. Karena memuat h kuadrat, galatnya menyusut "
        "jauh lebih cepat daripada selisih maju.",
        "Hitung turunan ketiga, kalikan seperenam h kuadrat, lalu bandingkan dengan galat sebenarnya pada tabel.",
        "Contoh: pada e^x di 0 dengan h = 0,1, taksiran galat 0,001667 sama dengan galat sebenarnya karena turunan ketiga "
        "e^x bernilai 1. Latihan: ulangi untuk h = 0,05.",
        "Pembahasan tidak membahas suku galat orde berikutnya; taksiran orde pertama dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi keunggulan selisih tengah.",
        "Memakai turunan kedua pada rumus galat selisih tengah.",
        S3,
    ),
    s(
        "Memilih h untuk ketelitian yang diminta",
        "Pembaca mampu menentukan h yang memenuhi toleransi galat taksiran turunan.",
        ["Penyelesaian pertidaksamaan", "Pengaruh orde", "Pemeriksaan hasil"],
        "Lebar langkah yang memenuhi toleransi diperoleh dengan menyelesaikan pertidaksamaan galat. Untuk selisih tengah, "
        "kebutuhan h jauh lebih besar daripada untuk selisih maju pada toleransi yang sama.",
        "Tetapkan toleransi, susun pertidaksamaan dengan taksiran galat, selesaikan untuk h, lalu periksa hasilnya.",
        "Contoh: menuntut galat di bawah 10⁻⁴ pada e^x dengan selisih tengah memerlukan h sekitar 0,024. Latihan: hitung h "
        "untuk selisih maju dengan toleransi sama.",
        "Pembahasan tidak memperhitungkan galat pembulatan dalam pemilihan h; batas itu dibahas pada bab berikutnya.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi penerapan praktis.",
        "Memakai rumus galat selisih maju untuk menentukan h pada selisih tengah.",
        S1,
    ),
    s(
        "Batas praktis ketika h terlalu kecil",
        "Pembaca mampu menjelaskan mengapa h sangat kecil memberi hasil yang memburuk.",
        ["Selisih bilangan hampir sama", "Kehilangan angka berarti", "Nilai h yang wajar"],
        "Ketika h sangat kecil, nilai fungsi di dua titik hampir sama sehingga selisihnya kehilangan angka berarti. Galat "
        "pembulatan kemudian mendominasi dan hasilnya memburuk.",
        "Hitung taksiran pada h menurun berturut-turut, catat galatnya, lalu hentikan pengecilan ketika galat berbalik naik.",
        "Contoh: pada e^x, h = 10⁻⁸ memberi galat lebih besar daripada h = 10⁻⁵ karena kehilangan angka. Latihan: jelaskan "
        "gejala itu dengan banyaknya angka yang dipakai.",
        "Pembahasan tidak membahas jumlah angka mesin tertentu; gejalanya dijelaskan secara umum.",
        "Subbab ini melanjutkan Subbab D dan menutup analisis galat turunan.",
        "Menyimpulkan bahwa h terkecil selalu memberi taksiran terbaik.",
        S2,
    ),
)
