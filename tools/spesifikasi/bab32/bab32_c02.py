# -*- coding: utf-8 -*-
"""bab32_c02.py — Bab 2 Buku 32: Rumus Deret Taylor dan Maclaurin (Koefisien Turunan ke-n)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 rumus deret Taylor dan Maclaurin."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, rumus koefisien dan contoh pertama."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 rumus koefisien Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, penurunan koefisien lewat turunan berulang."

BAB = bab(
    "Rumus Deret Taylor dan Maclaurin (Koefisien Turunan ke-n)",
    "Bab ini menurunkan rumus koefisien dengan menurunkan deret pangkat berulang lalu mengevaluasinya di pusat, dan "
    "memperkenalkan nama khusus Maclaurin untuk pusat nol.",
    "Rumus ini memberi syarat perlu bagi koefisien deret Taylor. Pemenuhan syarat itu belum menjamin deretnya mewakili "
    "fungsi; pertanyaan itu dibahas pada Bab 9.",
    s(
        "Penurunan koefisien langkah demi langkah",
        "Pembaca mampu menurunkan rumus koefisien lewat penurunan berulang dan evaluasi di pusat.",
        ["Turunan pertama di pusat", "Turunan kedua di pusat", "Pola faktorial"],
        "Menurunkan deret sekali lalu mengevaluasi di pusat memberi c_1, menurunkan dua kali memberi 2c_2, dan seterusnya. "
        "Pola faktorial inilah yang menghasilkan pembagi k!.",
        "Tulis deretnya, turunkan bertahap, evaluasi di pusat, lalu catat koefisien yang diperoleh pada tiap langkah.",
        "Contoh: deret f(x) = 1/(1 − x) di pusat 0 memberi c_2 = 1 dan c_3 = 1 sesuai turunan f''(0) = 2 dan "
        "f'''(0) = 6. Latihan: turunkan rumus untuk c_4.",
        "Pembahasan tidak membuktikan bahwa rumus ini satu-satunya; keunikan dipakai dari Buku 31 Bab 9.",
        "Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi inti bab ini.",
        "Melupakan pembagi faktorial karena hanya mengandalkan nilai turunan.",
        S2,
    ),
    s(
        "Rumus Taylor di pusat a",
        "Pembaca mampu menuliskan deret Taylor fungsi pada pusat sembarang.",
        ["Bentuk (x − a)^k", "Koefisien f^{(k)}(a)/k!", "Penulisan sigma"],
        "Deret Taylor fungsi f di pusat a berbentuk ∑ f^{(k)}(a)(x − a)^k/k!. Pusat a menentukan bentuk pangkatnya, "
        "sedangkan fungsi menentukan koefisiennya.",
        "Hitung turunan di pusat, susun koefisiennya, lalu tulis deret dengan pangkat (x − a).",
        "Contoh: f(x) = 1/x di pusat 1 memberi c_k = (−1)^k sehingga deretnya ∑ (−1)^k (x − 1)^k. Latihan: tentukan tiga "
        "koefisien pertama f(x) = √x di pusat 4.",
        "Pembahasan tidak membahas pusat yang membuat fungsi tidak terdefinisi; kasus itu dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus baku seluruh bab berikutnya.",
        "Menuliskan pangkat x^k padahal pusatnya bukan nol.",
        S1,
    ),
    s(
        "Deret Maclaurin sebagai kasus pusat nol",
        "Pembaca mampu menuliskan deret Maclaurin dan menyebutnya sebagai kasus khusus deret Taylor.",
        ["Pusat nol", "Bentuk ∑ f^{(k)}(0) x^k/k!", "Penamaan Maclaurin"],
        "Deret Maclaurin adalah deret Taylor dengan pusat nol. Namanya berbeda karena sering dipakai tersendiri, tetapi "
        "rumusnya identik dengan rumus Taylor pada a = 0.",
        "Tentukan pusatnya nol, hitung turunan di nol, susun koefisiennya, lalu tulis deretnya.",
        "Contoh: f(x) = e^x memberi deret Maclaurin ∑ x^k/k!. Latihan: tulis deret Maclaurin f(x) = 1/(1 + x) sampai "
        "empat suku.",
        "Pembahasan tidak membedakan keduanya secara konseptual; perbedaannya hanya pada nama dan pusat.",
        "Subbab ini melanjutkan Subbab B dan menjadi bentuk yang paling sering dipakai.",
        "Menyebut deret berpusat di 2 sebagai deret Maclaurin.",
        S3,
    ),
    s(
        "Polinomial Taylor dan sukunya",
        "Pembaca mampu menuliskan polinomial Taylor berorde n dan menyebut suku terakhirnya.",
        ["Notasi T_n(x)", "Suku ke-n", "Hubungan dengan deret"],
        "Polinomial Taylor T_n memuat suku sampai orde n, yaitu potongan deret Taylor setelah suku ke-n. Suku berikutnya "
        "menentukan besarnya sisa.",
        "Tulis deretnya, potong setelah suku ke-n, lalu tandai suku berikutnya sebagai suku pertama sisa.",
        "Contoh: untuk e^x, T_3(x) = 1 + x + x²/2 + x³/6 dan suku pertama sisanya x⁴/24. Latihan: tulis T_4 untuk "
        "cos x.",
        "Pembahasan tidak membahas taksiran sisa; batas sisa dibahas pada Bab 7.",
        "Subbab ini melanjutkan Subbab B dan menjadi acuan pada aproksimasi Bab 8.",
        "Memotong deret pada suku yang salah lalu menyebutnya T_n.",
        S4,
    ),
    s(
        "Kesalahan penulisan rumus yang lazim",
        "Pembaca mampu memeriksa penulisan rumus Taylor dan menemukan kekeliruan yang sering muncul.",
        ["Faktorial yang terlewat", "Pangkat yang tidak sesuai pusat", "Indeks awal"],
        "Kekeliruan tersering adalah melupakan faktorial, menulis x^k untuk pusat bukan nol, dan memulai indeks dari 1 "
        "padahal suku pertama berindeks 0.",
        "Periksa faktorial, pangkat, dan indeks awal, lalu cocokkan koefisien pertama dengan nilai fungsi di pusat.",
        "Contoh: penulisan ∑ f^{(k)}(a)(x − a)^k tanpa faktorial memberi c_1 = f'(a) yang salah. Latihan: perbaiki "
        "penulisan deret untuk f(x) = cos x di pusat 0.",
        "Pembahasan tidak menuntut pemeriksaan formal; pemeriksaan koefisien pertama sudah menangkap banyak kekeliruan.",
        "Subbab ini menutup Bab 2 dan menyambung ke pengembangan fungsi dasar Bab 3.",
        "Memeriksa rumus dengan satu suku saja sehingga kekeliruan pada suku lain lolos.",
        S2,
    ),
)
