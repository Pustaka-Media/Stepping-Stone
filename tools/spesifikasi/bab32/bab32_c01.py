# -*- coding: utf-8 -*-
"""bab32_c01.py — Bab 1 Buku 32: Gagasan Taylor: Dari Garis Singgung ke Aproksimasi Orde Tinggi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 aproksimasi dengan polinomial."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, gagasan aproksimasi bertingkat lebih baik."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 aproksimasi polinomial."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh aproksimasi linear dan kuadratik."

BAB = bab(
    "Gagasan Taylor: Dari Garis Singgung ke Aproksimasi Orde Tinggi",
    "Bab ini menjelaskan mengapa aproksimasi linear perlu ditingkatkan ordonya, lalu memperkenalkan gagasan polinomial "
    "yang menyesuaikan turunan fungsi di satu titik.",
    "Bab ini hanya membangun gagasan. Rumus koefisien, sisa, dan batas galat dibahas pada Bab 2 dan Bab 7.",
    s(
        "Aproksimasi linear dan batasnya",
        "Pembaca mampu menjelaskan apa yang dicapai aproksimasi linear dan di mana ia meleset.",
        ["Garis singgung di pusat", "Cocok sampai turunan pertama", "Meleset jauh dari pusat"],
        "Aproksimasi linear menyesuaikan nilai fungsi dan turunan pertamanya di satu titik. Karena hanya memuat dua "
        "informasi, ketelitiannya menurun cepat ketika titik menjauh dari pusat.",
        "Tentukan pusat, tulis garis singgungnya, hitung nilai di beberapa titik, lalu bandingkan dengan nilai fungsi asli.",
        "Contoh: √(1 + x) ≈ 1 + x/2 memberi 1,05 di x = 0,1 sedangkan nilai aslinya 1,0488. Latihan: bandingkan di "
        "x = 0,5.",
        "Pembahasan tidak menurunkan rumus galat aproksimasi linear; galat dibahas pada Bab 7.",
        "Subbab ini melanjutkan garis singgung kalkulus dasar dan menjadi titik tolak seluruh Buku 32.",
        "Menganggap garis singgung tetap teliti jauh dari titik singgungnya.",
        S2,
    ),
    s(
        "Menambah kesesuaian turunan kedua",
        "Pembaca mampu menunjukkan bahwa penambahan suku kuadrat memperbaiki ketelitian aproksimasi.",
        ["Suku kuadratik", "Kesesuaian turunan kedua", "Perbaikan nilai"],
        "Menambahkan suku berpangkat dua memungkinkan polinomial menyesuaikan turunan kedua fungsi di pusat. Hasilnya "
        "lebih teliti daripada garis singgung pada titik yang sama.",
        "Susun polinomial kuadratik, sesuaikan nilai dan dua turunannya di pusat, lalu bandingkan hasilnya dengan "
        "aproksimasi linear.",
        "Contoh: √(1 + x) ≈ 1 + x/2 − x²/8 memberi 1,04875 di x = 0,1, lebih dekat ke 1,04881. Latihan: hitung di "
        "x = 0,2.",
        "Pembahasan tidak membahas pemilihan orde; pemilihan orde menjadi isi Bab 8 dan Bab 20.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan suku orde tinggi.",
        "Menambahkan suku kuadratik tanpa menyesuaikan turunan keduanya di pusat.",
        S4,
    ),
    s(
        "Pola umum: menyesuaikan turunan sampai orde n",
        "Pembaca mampu menjelaskan pola umum polinomial yang menyesuaikan turunan sampai orde ke-n.",
        ["Kesesuaian sampai orde n", "Banyak syarat", "Derajat polinomial"],
        "Polinomial berderajat n memiliki n + 1 koefisien, sehingga dapat menyesuaikan nilai fungsi dan n turunannya di "
        "pusat. Inilah gagasan dasar polinomial Taylor.",
        "Hitung turunan fungsi di pusat sampai orde n, susun syaratnya, lalu tentukan koefisien yang memenuhinya.",
        "Contoh: untuk √(1 + x) di pusat 0, turunan ketiga di pusat bernilai 3/8 sehingga koefisien kubiknya 3/48 = 1/16. "
        "Latihan: tentukan koefisien orde empat.",
        "Pembahasan tidak menuntut pembuktian keunikan polinomial; keunikan dipakai dari Buku 31 Bab 9.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan rumus koefisien pada Bab 2.",
        "Menyusun polinomial berderajat n tanpa memeriksa jumlah koefisien yang tersedia.",
        S1,
    ),
    s(
        "Mengapa pusat dipilih di titik yang mudah",
        "Pembaca mampu memilih pusat aproksimasi berdasarkan kemudahan perhitungan turunan.",
        ["Turunan mudah dihitung", "Titik yang dekat dengan sasaran", "Pusat nol sebagai pilihan umum"],
        "Pusat dipilih agar turunan fungsi di titik itu mudah dihitung dan agar titik yang ingin dihampiri tidak terlalu "
        "jauh. Pusat nol menjadi pilihan umum karena menyederhanakan bentuk suku.",
        "Periksa turunan di beberapa calon pusat, pilih yang termudah, lalu pastikan sasaran masih di dalam jangkauan.",
        "Contoh: untuk menghampiri √1,1 dipilih pusat 1 karena turunan di sana sederhana. Latihan: pilih pusat untuk "
        "menghampiri ln(1,02).",
        "Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.",
        "Subbab ini melanjutkan Subbab C dan menjadi pertimbangan praktis pada Bab 20.",
        "Memilih pusat jauh dari sasaran sehingga banyak suku diperlukan.",
        S3,
    ),
    s(
        "Dari aproksimasi ke deret",
        "Pembaca mampu menjelaskan bagaimana aproksimasi berorde naik berujung pada deret Taylor.",
        ["Polinomial orde n", "Penambahan suku", "Batas menuju deret"],
        "Bila orde polinomial dinaikkan terus, diperoleh barisan polinomial yang mendekati fungsi. Limit barisan itu "
        "adalah deret Taylor fungsi tersebut.",
        "Susun polinomial untuk beberapa orde, amati penambahan sukunya, lalu tuliskan bentuk deretnya.",
        "Contoh: polinomial √(1 + x) sampai orde tiga memberi 1 + x/2 − x²/8 + x³/16. Latihan: tulis sampai orde empat.",
        "Pembahasan tidak membuktikan bahwa deretnya mewakili fungsi; syarat itu dibahas pada Bab 9.",
        "Subbab ini menutup Bab 1 dan menyambung ke rumus koefisien Bab 2.",
        "Menyimpulkan deretnya mewakili fungsi di semua titik tanpa memeriksa sisa.",
        S2,
    ),
)
