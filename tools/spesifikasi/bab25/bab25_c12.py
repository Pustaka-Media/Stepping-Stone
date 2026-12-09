# -*- coding: utf-8 -*-
"""bab25_c12.py — Bab 12 Buku 25: Latihan Menemukan Potensial."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Potential Functions*."

BAB = bab(
    "Latihan Menemukan Potensial Langkah demi Langkah",
    "Bab ini melatih prosedur pencarian potensial pada berbagai bentuk medan.",
    "Tanpa latihan potensial pada medan bersingularitas; bentuk itu diuji pada Bab 11.",
    s(
        "Latihan potensial polinomial dua peubah",
        "Pembaca mampu mencari potensial, lalu memverifikasinya dengan gradien.",
        ["Integrasi komponen pertama", "Penentuan fungsi sisa", "Contoh F = ⟨2x + y, x + 2y⟩"],
        "Medan polinomial dua peubah memberi potensial yang juga polinomial. Verifikasi dengan gradien memastikan fungsi sisanya "
        "sudah benar.",
        "Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian verifikasi gradiennya, misalnya "
        "F = ⟨2x + y, x + 2y⟩.",
        "Contoh: F = ⟨2x + y, x + 2y⟩ memiliki potensial x² + x y + y². Latihan: cari potensial medan ⟨3x², 2y⟩.",
        "Pembahasan tidak membahas potensial berpangkat tinggi; latihan dibatasi derajat dua.",
        "Subbab ini memakai prosedur Bab 6 dan uji Bab 3.",
        "Menuliskan potensial tanpa memverifikasi gradiennya.",
        S1,
    ),
    s(
        "Latihan potensial dengan fungsi trigonometri",
        "Pembaca mampu mencari potensial, lalu memeriksa tanda turunannya.",
        ["Turunan sinus dan kosinus", "Tanda yang berpasangan", "Contoh F = ⟨cos x, cos y⟩"],
        "Medan dengan komponen trigonometri memberi potensial yang juga trigonometri. Tanda pada turunannya perlu diperiksa karena "
        "turunan kosinus bernilai negatif.",
        "Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian verifikasi tandanya, misalnya "
        "F = ⟨cos x, cos y⟩.",
        "Contoh: F = ⟨cos x, cos y⟩ memiliki potensial sin x + sin y. Latihan: cari potensial medan ⟨−sin x, −sin y⟩.",
        "Pembahasan tidak membahas medan dengan campuran trigonometri dan polinomial; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan turunan trigonometri Buku 09 Bab 3.",
        "Menghilangkan tanda negatif pada turunan kosinus.",
        S2,
    ),
    s(
        "Latihan potensial dengan fungsi eksponensial",
        "Pembaca mampu mencari potensial, lalu memakai aturan hasil kali pada verifikasi.",
        ["Turunan eksponensial berpasangan", "Aturan hasil kali pada verifikasi", "Contoh F = ⟨e^{x}, e^{y}⟩"],
        "Medan dengan komponen eksponensial memberi potensial eksponensial yang sederhana bila peubahnya terpisah. Verifikasi "
        "memakai aturan hasil kali bila komponennya saling memuat.",
        "Pertama integralkan komponen pertamanya, lalu tentukan fungsi sisanya, kemudian verifikasi dengan aturan hasil kali, "
        "misalnya F = ⟨e^{x}, e^{y}⟩.",
        "Contoh: F = ⟨e^{x}, e^{y}⟩ memiliki potensial e^{x} + e^{y}. Latihan: cari potensial medan ⟨y e^{x y}, x e^{x y}⟩.",
        "Pembahasan tidak membahas potensial berbentuk logaritma eksponensial; bentuk itu jarang muncul.",
        "Subbab ini memakai Subbab A dan turunan eksponensial Buku 09 Bab 2.",
        "Menurunkan eksponensial campuran tanpa aturan hasil kali.",
        S3,
    ),
    s(
        "Latihan potensial tiga peubah",
        "Pembaca mampu mengintegralkan tiga komponen, lalu menentukan dua fungsi sisa.",
        ["Fungsi sisa dua tahap", "Verifikasi ketiga komponen", "Contoh F = ⟨2x, 2y, 2z⟩"],
        "Pencarian potensial tiga peubah menuntut dua fungsi sisa yang ditentukan bertahap. Verifikasi dilakukan pada ketiga "
        "komponennya.",
        "Pertama integralkan komponen pertama, lalu tentukan fungsi sisa pertama, kemudian fungsi sisa kedua, misalnya "
        "F = ⟨2x, 2y, 2z⟩.",
        "Contoh: F = ⟨2x, 2y, 2z⟩ memiliki potensial x² + y² + z². Latihan: cari potensial medan ⟨y z, x z, x y⟩.",
        "Pembahasan tidak membahas potensial dengan komponen silang rumit; contoh memakai bentuk terpisah.",
        "Subbab ini memakai Subbab A dan prosedur Bab 6.",
        "Menentukan hanya satu fungsi sisa sehingga komponen ketiga terlewat.",
        S1,
    ),
    s(
        "Latihan potensial dan hitung kerja",
        "Pembaca mampu menghubungkan keduanya, lalu menghitung kerja melalui selisih potensial.",
        ["Potensial sebagai alat hitung kerja", "Selisih nilai di kedua ujung", "Contoh medan polinomial"],
        "Setelah potensial ditemukan, kerja dihitung sebagai selisih nilainya di kedua ujung. Latihan gabungan ini menguji kedua "
        "keterampilan sekaligus.",
        "Pertama cari potensialnya, lalu hitung nilainya di kedua ujung, kemudian kurangkan, misalnya medan polinomial.",
        "Contoh: potensial x² + x y + y² memberi kerja 3 dari (0, 0) ke (1, 1). Latihan: hitung kerja medan ⟨2x + y, x + 2y⟩ dari "
        "(1, 0) ke (2, 1).",
        "Pembahasan tidak membahas kerja pada medan nonkonservatif; latihan dibatasi medan berpotensial.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan potensial.",
        "Menghitung kerja dengan integral garis meski potensialnya sudah tersedia.",
        S2,
    ),
)
