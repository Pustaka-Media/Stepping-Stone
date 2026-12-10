# -*- coding: utf-8 -*-
"""bab31_c21.py — Bab 21 Buku 31: Perbandingan Deret Pangkat dan Deret Umum."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 perbandingan deret pangkat dan deret umum."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, catatan perbedaan deret pangkat dan deret bilangan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 kedudukan deret pangkat di antara deret lain."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, perbandingan sifat deret pangkat dan deret umum."

BAB = bab(
    "Perbandingan Deret Pangkat dan Deret Umum",
    "Bab ini menempatkan deret pangkat di antara deret lain: apa yang dimiliki bersama dengan deret umum dan apa yang "
    "hanya dimiliki deret pangkat.",
    "Bab ini bersifat membandingkan dan tidak menambah alat baru. Seluruh rujukan diarahkan ke bab tempat sifat itu "
    "dibangun.",
    s(
        "Persamaan: keduanya deret fungsi suku",
        "Pembaca mampu menjelaskan sifat yang dimiliki deret pangkat bersama deret umum.",
        ["Jumlah parsial", "Uji kekonvergenan", "Sifat kelinieran"],
        "Deret pangkat adalah deret fungsi, sehingga jumlah parsial, uji kekonvergenan, dan sifat kelinieran dari Buku 30 "
        "tetap berlaku. Perbedaannya terletak pada bentuk suku dan struktur daerahnya.",
        "Perlakukan deret pangkat sebagai deret fungsi, lalu terapkan uji yang sesuai pada titik atau selang tertentu.",
        "Contoh: ∑ x^k diuji dengan uji rasio sebagai deret bilangan pada x tetap. Latihan: uji ∑ x^k/2^k di x = 1.",
        "Pembahasan tidak mengulang uji dari Buku 30; uji itu dipakai sebagai alat pinjaman.",
        "Subbab ini melanjutkan deret fungsi Buku 30 Bab 18 dan menjadi kerangka perbandingan.",
        "Menganggap deret pangkat memerlukan uji yang sama sekali berbeda dari deret bilangan.",
        S2,
    ),
    s(
        "Perbedaan: daerah kekonvergenan berupa selang",
        "Pembaca mampu menjelaskan mengapa deret pangkat memiliki daerah kekonvergenan berbentuk selang.",
        ["Selang berpusat di a", "Radius seragam", "Deret umum tanpa struktur itu"],
        "Daerah kekonvergenan deret pangkat selalu berbentuk selang berpusat di a dengan radius R. Deret fungsi umum tidak "
        "memiliki jaminan bentuk daerah seperti itu.",
        "Tentukan pusat dan radiusnya, tulis selangnya, lalu bandingkan dengan deret fungsi umum yang daerahnya sembarang.",
        "Contoh: deret ∑ x^k/k² konvergen pada selang [−1, 1]. Latihan: bandingkan dengan deret fungsi yang daerahnya "
        "hanya titik rasional.",
        "Pembahasan tidak membahas deret fungsi dengan daerah yang lebih rumit daripada selang.",
        "Subbab ini melanjutkan Subbab A dan menjadi pembeda utama bab ini.",
        "Menganggap setiap deret fungsi memiliki daerah berbentuk selang.",
        S1,
    ),
    s(
        "Perbedaan: operasi yang dijamin",
        "Pembaca mampu menjelaskan operasi mana yang dijamin pada deret pangkat tetapi tidak pada deret umum.",
        ["Turunan dan integrasi suku demi suku", "Penukaran di dalam radius", "Deret umum tanpa jaminan"],
        "Pada deret pangkat, turunan dan integrasi suku demi suku dijamin di dalam radius. Pada deret fungsi umum, "
        "penukaran seperti itu tidak dijamin tanpa syarat tambahan.",
        "Periksa apakah deretnya deret pangkat, bila ya operasi penukaran boleh dipakai di dalam radius.",
        "Contoh: turunan ∑ x^k sah untuk |x| < 1, sedangkan deret fungsi umum belum tentu. Latihan: jelaskan mengapa "
        "sifat ini memudahkan perhitungan.",
        "Pembahasan tidak membahas syarat keseragaman secara teknis; jaminan di dalam radius dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan memakai operasi Bab 6.",
        "Menukar turunan dan penjumlahan pada deret fungsi umum tanpa syarat.",
        S3,
    ),
    s(
        "Perbedaan: ketunggalan koefisien",
        "Pembaca mampu menjelaskan bahwa ketunggalan koefisien hanya berlaku pada deret pangkat.",
        ["Koefisien tunggal", "Dasar deret Taylor", "Deret umum tanpa jaminan"],
        "Deret pangkat suatu fungsi memiliki koefisien tunggal, sehingga fungsi dan deretnya saling menentukan. Deret "
        "fungsi umum tidak memiliki sifat ini.",
        "Bandingkan koefisien dua deret pangkat, lalu simpulkan kesamaannya bila fungsinya sama.",
        "Contoh: dua penulisan 1/(1 − x) sebagai deret pangkat harus memiliki koefisien sama. Latihan: jelaskan akibatnya "
        "pada penentuan deret Taylor.",
        "Pembahasan tidak membuktikan ketunggalan; buktinya dirujuk pada Bab 9.",
        "Subbab ini melanjutkan Subbab A dan memakai keunikan Bab 9.",
        "Menyimpulkan kesamaan koefisien pada deret fungsi umum.",
        S4,
    ),
    s(
        "Kedudukan deret pangkat di antara deret lain",
        "Pembaca mampu menempatkan deret pangkat di antara deret bilangan, deret fungsi umum, dan deret Fourier.",
        ["Deret bilangan", "Deret fungsi umum", "Deret Fourier"],
        "Deret pangkat berada di antara deret bilangan dan deret fungsi umum: ia deret fungsi dengan struktur sangat "
        "teratur. Deret Fourier memiliki struktur lain dan dibahas pada Buku 34.",
        "Urutkan jenis deret dari yang paling khusus ke paling umum, tempatkan deret pangkat, lalu tandai ciri "
        "pembeda tiap tingkat.",
        "Contoh: deret bilangan adalah kasus khusus, deret pangkat lebih umum, deret Fourier memakai basis trigonometri. "
        "Latihan: tempatkan deret Taylor dalam urutan itu.",
        "Pembahasan tidak membahas deret Fourier secara teknis; hanya kedudukannya yang disebut.",
        "Subbab ini menutup Bab 21 dan menutup Buku 31.",
        "Menempatkan deret pangkat sebagai kasus paling umum dari semua deret fungsi.",
        S2,
    ),
)
