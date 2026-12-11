# -*- coding: utf-8 -*-
"""bab33_c22.py — Bab 22 Buku 33: Verifikasi Hasil Numerik terhadap Penyelesaian Eksak Sederhana."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 pemeriksaan hasil integrasi hampiran."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 pemeriksaan dengan integral eksak."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, pengujian program hitung pada kasus yang jawabannya diketahui."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh pemeriksaan aturan pada polinomial."

BAB = bab(
    "Verifikasi Hasil Numerik terhadap Penyelesaian Eksak Sederhana",
    "Bab ini menutup rangkaian metode numerik dengan membiasakan pemeriksaan hasil terhadap kasus yang penyelesaian eksaknya "
    "diketahui, sehingga kesalahan rumus dapat ditemukan sebelum dipakai pada masalah sulit.",
    "Verifikasi dilakukan pada fungsi uji sederhana. Pemeriksaan ini menilai kebenaran penerapan rumus, bukan menjamin "
    "ketelitian pada semua fungsi.",
    s(
        "Mengapa hasil numerik perlu diverifikasi",
        "Pembaca mampu menjelaskan manfaat verifikasi pada kasus yang jawabannya diketahui.",
        ["Deteksi kesalahan rumus", "Deteksi kesalahan bobot", "Kepercayaan pada hasil"],
        "Verifikasi pada kasus sederhana memperlihatkan apakah rumus dan bobot yang dipakai benar. Kesalahan yang lolos pada "
        "kasus sederhana hampir pasti terbawa ke kasus sulit.",
        "Pilih kasus uji, hitung dengan metode, bandingkan dengan jawaban eksak, lalu periksa apakah selisihnya sesuai orde.",
        "Contoh: aturan trapesium pada ∫ dari 0 sampai 1 x² dx memberi 0,34375, sedangkan jawaban eksaknya 1/3. Latihan: "
        "verifikasi aturan Simpson pada fungsi yang sama.",
        "Pembahasan tidak membahas verifikasi otomatis; pemeriksaan manual pada satu atau dua kasus dianggap cukup.",
        "Subbab ini melanjutkan seluruh metode Buku 33 dan menjadi penutup rangkaiannya.",
        "Menganggap hasil yang tampak wajar sudah benar tanpa membandingkannya pada kasus uji.",
        S3,
    ),
    s(
        "Fungsi uji polinomial",
        "Pembaca mampu memakai polinomial sebagai fungsi uji karena integralnya mudah dihitung.",
        ["Integral eksak sederhana", "Uji orde ketepatan", "Perbandingan aturan"],
        "Polinomial dipakai sebagai fungsi uji karena integral eksaknya mudah diperoleh. Pengujian pada polinomial berderajat "
        "naik juga memperlihatkan derajat tertinggi yang masih dihitung tepat oleh suatu aturan.",
        "Hitung integral eksak, terapkan aturan, bandingkan, lalu naikkan derajat sampai aturan tidak lagi tepat.",
        "Contoh: trapesium tepat untuk derajat satu, sedangkan Simpson tepat sampai derajat tiga. Latihan: uji aturan "
        "trapesium pada x³.",
        "Pembahasan tidak membahas fungsi uji trigonometri secara khusus; polinomial dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi kasus uji utama.",
        "Menyimpulkan mutu aturan dari satu polinomial derajat rendah saja.",
        S4,
    ),
    s(
        "Verifikasi metode akar pada persamaan berakar sederhana",
        "Pembaca mampu memverifikasi metode akar pada persamaan yang akarnya diketahui.",
        ["Akar yang diketahui", "Iterasi terbatas", "Pemeriksaan penyusutan galat"],
        "Persamaan seperti x² − 4 = 0 memiliki akar yang diketahui sehingga hasil iterasi dapat langsung diperiksa. Penyusutan "
        "galat juga dapat dicocokkan dengan orde metode yang dipakai.",
        "Pilih persamaan berakar sederhana, jalankan iterasi, bandingkan dengan akar yang diketahui, lalu periksa ordenya.",
        "Contoh: Newton pada x² − 4 dari tebakan 1 memberi 2,5; 2,05; 2,0006 menuju akar 2. Latihan: verifikasi metode sekan "
        "pada persamaan yang sama.",
        "Pembahasan tidak membahas persamaan dengan akar irasional sebagai kasus uji utama; akar sederhana dipakai.",
        "Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 lewat pemeriksaan.",
        "Memverifikasi hanya nilai akhir tanpa memeriksa penyusutan galatnya.",
        S1,
    ),
    s(
        "Verifikasi metode turunan pada fungsi eksponensial",
        "Pembaca mampu memverifikasi taksiran turunan pada fungsi yang turunannya diketahui.",
        ["Turunan eksak", "Tiga bentuk selisih", "Kesesuaian orde"],
        "Fungsi eksponensial memiliki turunan yang sama dengan fungsinya sehingga mudah dipakai sebagai kasus uji. Ketiga "
        "bentuk selisih dapat diperiksa ordenya pada satu fungsi yang sama.",
        "Hitung turunan eksak, terapkan ketiga bentuk selisih, hitung galatnya, lalu cocokkan dengan orde masing-masing.",
        "Contoh: pada e^x di 0 dengan h = 0,1 selisih maju memberi galat 0,0517 dan selisih tengah 0,00167. Latihan: "
        "verifikasi selisih mundur pada fungsi yang sama.",
        "Pembahasan tidak membahas fungsi dengan turunan tak terbatas; fungsi mulus dipakai sebagai kasus uji.",
        "Subbab ini melanjutkan selisih terhingga Bab 9 dan Bab 10.",
        "Memakai h sangat kecil sehingga galat pembulatan mengaburkan hasil verifikasi.",
        S2,
    ),
    s(
        "Verifikasi langkah Euler pada persamaan linear",
        "Pembaca mampu memverifikasi langkah Euler pada persamaan yang solusinya berbentuk eksponensial.",
        ["Solusi eksak", "Tabel iterasi", "Pemeriksaan arah galat"],
        "Persamaan y' = ky memiliki solusi eksak berbentuk eksponensial sehingga hasil Euler dapat diperiksa langsung. Arah "
        "galat juga dapat dicocokkan dengan kecekungan solusinya.",
        "Hitung solusi eksak, jalankan iterasi, bandingkan di titik akhir, lalu periksa arah galatnya.",
        "Contoh: y' = y dengan h = 0,5 memberi 5,0625 di x = 2, sedangkan solusi eksaknya 7,3891 sehingga galatnya 2,3266. "
        "Latihan: verifikasi untuk h = 0,25.",
        "Pembahasan tidak membahas persamaan tak linear; persamaan linear dipakai sebagai kasus uji.",
        "Subbab ini melanjutkan langkah Euler Bab 12 dan Bab 13.",
        "Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.",
        S3,
    ),
    s(
        "Menyusun daftar periksa verifikasi",
        "Pembaca mampu menyusun daftar periksa yang dipakai sebelum menerima hasil numerik.",
        ["Kasus uji wajib", "Pemeriksaan orde", "Pencatatan hasil"],
        "Daftar periksa memuat kasus uji untuk setiap metode, pemeriksaan orde galat, dan pencatatan hasil verifikasi. Daftar "
        "itu menjadikan pemeriksaan kebiasaan, bukan tindakan sewaktu-waktu.",
        "Susun daftar, jalankan pada satu kasus uji per metode, catat hasilnya, lalu simpan bersama hasil perhitungan utama.",
        "Contoh: daftar memuat polinomial untuk integrasi, x² − 4 untuk akar, dan e^x untuk turunan. Latihan: lengkapi daftar "
        "untuk interpolasi.",
        "Pembahasan tidak menyediakan format baku; urutan tiga bagian dianggap cukup.",
        "Subbab ini menutup Bab 22 dan seluruh rangkaian Buku 33.",
        "Menyusun daftar tetapi tidak pernah menjalankannya pada perhitungan nyata.",
        S1,
    ),
)
