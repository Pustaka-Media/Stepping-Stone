# -*- coding: utf-8 -*-
"""bab12_c17.py — Bab 17 Buku 12: Hubungan Integral Tak Wajar dengan Deret."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Hubungan Integral Tak Wajar dengan Deret",
    "Bab ini membuka jembatan ke deret tanpa memasuki wilayahnya. Yang dibahas hanya dua arah kaitan: dari deret ke "
    "integral melalui uji integral, dan dari integral ke deret melalui pendekatan bertahap.",
    s(
        "Uji integral sebagai jembatan",
        "Pembaca mampu menjelaskan gagasan uji integral, lalu memakainya untuk menyimpulkan status deret dari status "
        "integral.",
        [
            "Fungsi positif yang menurun",
            "Jumlah deret dan integral sebagai dua bentuk yang sebanding",
            "Contoh deret 1/n²",
        ],
        "Uji integral menyimpulkan kekonvergenan deret dari kekonvergenan integral yang bersesuaian. Syaratnya adalah "
        "fungsi yang positif, kontinu, dan menurun.",
        "Pertama pastikan syarat fungsinya, lalu uji integralnya, kemudian simpulkan status deretnya, misalnya deret "
        "1/n².",
        "Contoh: deret 1/n² konvergen karena ∫₁^∞ dx/x² konvergen. Latihan: simpulkan status deret 1/n^{1,5}.",
        "Pembahasan tidak membahas bukti uji integral; bukti itu menjadi bahan Buku 30 Bab 8.",
        "Subbab ini memakai Bab 4 Subbab A dan menjadi jembatan ke Buku 30.",
        "Menyimpulkan nilai jumlah deret dari nilai integral, padahal uji integral hanya memberi status.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 uji integral.",
    ),
    s(
        "Batas galat melalui integral",
        "Pembaca mampu menaksir galat jumlah berhingga dengan integral ekor, lalu menyatakan batas galatnya.",
        [
            "Ekor deret dan integral ekor",
            "Batas galat atas dan bawah",
            "Contoh jumlah 1/n² sampai N suku",
        ],
        "Ekor deret dapat ditaksir melalui integral ekor yang bersesuaian. Taksiran itu memberi batas galat atas dan "
        "bawah bagi jumlah yang dipotong.",
        "Pertama potong deretnya, lalu taksir ekornya melalui integral, kemudian nyatakan batas galatnya, misalnya "
        "1/n².",
        "Contoh: ekor deret 1/n² setelah N suku dibatasi oleh ∫_N^∞ dx/x² = 1/N. Latihan: taksir ekor deret 1/n³ "
        "setelah N suku.",
        "Pembahasan tidak membahas percepatan konvergensi; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Bab 10 Subbab C.",
        "Menaksir galat dengan satu batas saja, sehingga arah galatnya tidak diketahui.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 batas galat deret.",
    ),
    s(
        "Integral sebagai pendekatan jumlah deret",
        "Pembaca mampu memakai integral untuk menaksir jumlah deret, lalu membandingkan taksiran itu dengan jumlah "
        "sebagian.",
        [
            "Jumlah sebagian sebagai pendekatan",
            "Koreksi melalui integral ekor",
            "Contoh deret 1/n² dengan sepuluh suku",
        ],
        "Jumlah sebagian memberi pendekatan bawah bagi deret menurun, dan integral ekor memberi koreksi tambahan. "
        "Gabungan keduanya menaksir jumlah deret dengan ketelitian lebih baik.",
        "Pertama hitung jumlah sebagiannya, lalu tambahkan koreksi integral, kemudian nyatakan taksirannya, misalnya "
        "1/n².",
        "Contoh: jumlah sepuluh suku pertama 1/n² sekitar 1,5498, dan jumlah deretnya sekitar 1,6449. Latihan: taksir "
        "jumlah deret 1/n² dengan lima suku.",
        "Pembahasan tidak membahas rumus Euler-Maclaurin; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan B dan menjadi penerapan.",
        "Menganggap jumlah sebagian sebagai nilai deret tanpa menyebut galatnya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 pendekatan jumlah deret.",
    ),
    s(
        "Kesamaan bentuk antara integral dan deret",
        "Pembaca mampu menunjukkan kesamaan bentuk antara integral tak wajar dan deret, lalu menjelaskan batas "
        "kesamaannya.",
        [
            "Jumlah suku dan integral pada selang",
            "Kesamaan patokan pangkat p",
            "Perbedaan yang tetap ada",
        ],
        "Integral tak wajar dan deret memiliki patokan pangkat yang serupa tetapi tidak identik. Kesamaan bentuknya "
        "menolong, sedangkan perbedaannya mencegah pemakaian patokan secara sembarangan.",
        "Pertama bandingkan patokannya, lalu periksa syarat masing-masing, kemudian simpulkan dengan hati-hati, misalnya "
        "pangkat p.",
        "Contoh: deret 1/n^p dan integral dx/x^p sama-sama konvergen untuk p lebih besar dari satu. Latihan: bandingkan "
        "syarat untuk bentuk 1/(n ln n).",
        "Pembahasan tidak membahas deret berganti tanda; bentuk itu menjadi bahan Buku 30 Bab 9.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab A.",
        "Memindahkan patokan integral ke deret tanpa memeriksa syarat monotonnya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 kesamaan bentuk deret.",
    ),
    s(
        "Kasus batas: deret yang tidak memiliki padanan integral",
        "Pembaca mampu mengenali deret yang tidak memiliki padanan integral yang sah, lalu menyatakan batas jembatan "
        "ini.",
        [
            "Fungsi yang tidak monoton",
            "Contoh deret dengan pola yang berubah",
            "Peralihan ke uji lain di Buku 30",
        ],
        "Sebagian deret tidak memiliki padanan integral yang memenuhi syarat monoton. Pada keadaan itu, jembatan ini "
        "tidak dapat dipakai dan uji lain di Buku 30 diperlukan.",
        "Pertama periksa monotonisitas fungsinya, lalu cari uji lain bila syaratnya gagal, kemudian simpulkan, misalnya "
        "deret dengan pola berubah.",
        "Contoh: deret yang sukunya naik turun tidak memiliki padanan integral yang monoton. Latihan: periksa syarat "
        "untuk deret 1/(n + (−1)ⁿ).",
        "Pembahasan tidak membahas uji lain secara rinci; uji itu menjadi bahan Buku 30 Bab 7 sampai Bab 9.",
        "Subbab ini menutup Bab 17 dan menetapkan batas jembatan.",
        "Memaksakan uji integral pada deret yang fungsinya tidak monoton, sehingga kesimpulannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 batas jembatan deret.",
    ),
)
