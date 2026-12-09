# -*- coding: utf-8 -*-
"""bab29_c08.py — Bab 8 Buku 29: Perbandingan Laju Pertumbuhan: Pangkat, Eksponen, Faktorial."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 perbandingan laju pertumbuhan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian factorial dan exponential growth."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 contoh barisan dengan faktorial."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh n!/n^n dan pembandingan pangkat."

BAB = bab(
    "Perbandingan Laju Pertumbuhan: Pangkat, Eksponen, Faktorial",
    "Bab ini menyusun urutan laju pertumbuhan antara pangkat, eksponen, dan faktorial, lalu memakainya untuk menetapkan limit nisbah.",
    "Urutan yang dibangun bersifat kualitatif: cukup menyatakan mana yang menang untuk n besar. Bukti formal lewat "
    "aturan L'Hôpital berulang dirujuk pada Bab 10.",
    s(
        "Tangga pertumbuhan logaritma, pangkat, eksponen, faktorial",
        "Pembaca mampu mengurutkan keempat jenis pertumbuhan dan memakainya untuk menebak limit nisbah.",
        ["Logaritma paling lambat", "Eksponen mengalahkan pangkat", "Faktorial mengalahkan eksponen"],
        "Untuk n besar berlaku log n ≪ n^p ≪ a^n ≪ n! dengan p > 0 dan a > 1. Jenis yang lebih kanan menang bila "
        "keduanya muncul dalam satu nisbah.",
        "Kenali jenis pembilang dan penyebut, tentukan pemenangnya menurut tangga, lalu simpulkan limit nisbahnya.",
        "Contoh: n²/2^n → 0, sedangkan 2^n/n² → ∞ dan n!/2^n → ∞. Latihan: tentukan limit n^10/1,1^n.",
        "Pembahasan tidak memberi bukti formal tangga ini; bukti dipilih untuk dua kasus saja pada Subbab C dan D.",
        "Subbab ini melanjutkan barisan geometri dan polinomial Bab 7 dan menjadi alat pemilihan uji pada Buku 30 Bab 12.",
        "Menganggap pangkat selalu menang karena pangkatnya besar, padahal eksponen tetap menang.",
        S1,
    ),
    s(
        "Nisbah pangkat dan eksponen",
        "Pembaca mampu menghitung limit n^p/a^n untuk p > 0 dan a > 1 dengan penyederhanaan bertahap.",
        ["Bentuk n^p/a^n", "Pengaruh p pada kecepatan", "Nilai a mendekati 1"],
        "Untuk p > 0 dan a > 1, n^p/a^n selalu menuju 0. Mendekatnya a ke 1 memperlambat penurunan, tetapi limit "
        "tetap 0 selama a > 1.",
        "Tulis sebagai (n/a^{n/p})^p, periksa perilaku bagian dalamnya, lalu simpulkan limit keseluruhannya.",
        "Contoh: n³/2^n → 0 dengan a_10 = 1000/1024 ≈ 0,977 dan a_20 ≈ 0,0076. Latihan: hitung n²/1,5^n untuk "
        "n = 10 dan n = 20.",
        "Pembahasan tidak memakai turunan; cara itu baru muncul setelah kaitan limit fungsi dibuka pada Bab 10.",
        "Subbab ini melanjutkan tangga Subbab A dan dipakai pada uji rasio serta uji akar di Buku 30 Bab 10 dan 11.",
        "Menyimpulkan limit 0 padahal a < 1 sehingga nisbahnya justru membesar.",
        S2,
    ),
    s(
        "Faktorial dan nisbah n!/n^n",
        "Pembaca mampu menaksir besar faktorial dan menghitung limit nisbah yang memuatnya.",
        ["Pertumbuhan faktorial", "Nisbah n!/n^n", "Batas atas lewat perkalian"],
        "Faktorial tumbuh lebih cepat daripada eksponen mana pun. Nisbah n!/n^n menuju 0 karena setiap faktor "
        "pembilang paling besar sama dengan faktor penyebut yang bersesuaian.",
        "Tulis nisbah sebagai hasil kali faktor, apit setiap faktor dengan 1/n, lalu gunakan metode apit.",
        "Contoh: n!/n^n = (1/n)(2/n)···(n/n) ≤ 1/n sehingga menuju 0. Latihan: tentukan limit 3^n/n! dengan uji rasio.",
        "Pembahasan tidak memakai aproksimasi Stirling; taksiran cukup lewat ketaksamaan sederhana.",
        "Subbab ini melanjutkan Subbab A dan menopang uji rasio pada deret yang memuat faktorial di Buku 30 Bab 10.",
        "Menghitung n!/n^n sebagai 1 karena pembilang dan penyebut sama-sama memuat n faktor.",
        S4,
    ),
    s(
        "Pangkat yang pangkatnya juga tumbuh",
        "Pembaca mampu menangani barisan berbentuk (1 + 1/n)^n dan n^{1/n} yang tidak masuk tangga biasa.",
        ["Bentuk n^{1/n}", "Kaitan dengan eksponen dan logaritma", "Nilai limit 1"],
        "Barisan n^{1/n} menuju 1, meskipun tampak seperti pangkat yang membesar. Hal ini terjadi karena pertumbuhan "
        "pangkat kalah cepat dibanding akar ke-n.",
        "Ambil logaritma suku umumnya, hitung limit logaritma itu, lalu kembalikan lewat eksponensial.",
        "Contoh: n^{1/n} memberi 1; 2^{1/2} ≈ 1,414; 100^{1/100} ≈ 1,047; 10000^{1/10000} ≈ 1,0009. Latihan: tentukan "
        "limit (3n)^{1/n}.",
        "Pembahasan memakai logaritma secara ringkas; penggunaannya yang sistematis ada pada Bab 10 dan Bab 14.",
        "Subbab ini melanjutkan Subbab B dan dipakai pada uji akar di Buku 30 Bab 11.",
        "Menyimpulkan limit ∞ karena pangkatnya naik, padahal akar ke-n menekannya.",
        S3,
    ),
    s(
        "Latihan menetapkan pemenang nisbah",
        "Pembaca mampu memilih pemenang pertumbuhan pada nisbah campuran dan menyebut alasannya.",
        ["Nisbah campuran tiga jenis", "Alasan pemilihan", "Pemeriksaan dengan suku besar"],
        "Pada nisbah campuran, pemenangnya adalah jenis paling kanan pada tangga pertumbuhan yang muncul di pembilang "
        "atau penyebut. Alasannya wajib disebut, bukan hanya hasilnya.",
        "Daftar jenis yang muncul, urutkan menurut tangga, tentukan sisi pemenang, lalu tuliskan limit beserta alasannya.",
        "Contoh: (n! + 3^n)/(n^5 + 2^n) → ∞ karena faktorial di pembilang mengalahkan semua penyebut. Latihan: "
        "tentukan limit (n^3 + 2^n)/(n! + 5).",
        "Pembahasan tidak menuntut perhitungan eksak; yang dinilai ketepatan alasan dan arah hasil.",
        "Subbab ini merangkum Bab 8 dan menjadi bekal peta keputusan uji deret pada Buku 30 Bab 12.",
        "Memilih pemenang dari suku yang angkanya kebetulan besar pada n kecil.",
        S2,
    ),
)
