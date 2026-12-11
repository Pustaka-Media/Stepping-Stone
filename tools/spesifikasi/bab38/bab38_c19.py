# -*- coding: utf-8 -*-
"""bab38_c19.py — Bab 19 Buku 38: Studi Kasus: Menyelesaikan Masalah Optimasi Fungsi."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap masalah brakistokron."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 contoh penerapan lengkap."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 contoh panjang busur."
S4 = "Paul's Online Math Notes, *Calculus — Applications*, contoh penerapan terpadu."

BAB = bab(
    "Studi Kasus: Menyelesaikan Masalah Optimasi Fungsi",
    "Bab ini menuntun satu masalah variasi lengkap dari penyusunan integral sampai verifikasi solusinya, dengan satu lintasan "
    "terpilih yang diperiksa dari beberapa sisi.",
    "Pembahasan dibatasi pada satu masalah dengan parameter yang diberikan. Perbandingan beberapa ukuran sekaligus tidak dibahas.",
    s(
        "Merumuskan masalah dan parameternya",
        "Pembaca mampu merumuskan masalah variasi studi kasus beserta parameternya.",
        ["Titik ujung", "Ukuran yang dinilai", "Asumsi"],
        "Perumusan dimulai dengan menetapkan titik ujung, memilih ukuran yang dinilai, dan menuliskan asumsi seperti tanpa "
        "gesekan. Asumsi itu membatasi keberlakuan jawabannya.",
        "Tetapkan titik ujungnya, pilih ukurannya, tulis asumsi, lalu susun fungsionalnya.",
        "Contoh: masalah lintasan tercepat dari (0, 0) ke (π, 2) tanpa gesekan dengan percepatan gravitasi 9,8. Latihan: rumuskan "
        "masalah serupa dengan titik ujung (π/2, 1).",
        "Pembahasan tidak membahas ketidakpastian parameter; nilai tunggal dipakai.",
        "Subbab ini melanjutkan perumusan masalah Bab 1 dan menjadi langkah pertama.",
        "Menuliskan jawaban tanpa menyebut asumsi sehingga batasnya kabur.",
        S1,
    ),
    s(
        "Menyusun fungsional waktu tempuh",
        "Pembaca mampu menyusun fungsional waktu tempuh untuk studi kasus.",
        ["Kekekalan energi", "Kecepatan", "Integral waktu"],
        "Fungsional waktu tempuh disusun dari kekekalan energi yang memberi kecepatan bergantung tinggi. Integral waktunya "
        "memuat panjang busur dibagi kecepatan itu.",
        "Tulis kecepatannya, tulis unsur panjang busurnya, lalu susun integral waktunya beserta batasnya.",
        "Contoh: fungsional waktu tempuh untuk studi kasus ini memuat akar perbandingan antara satu tambah kuadrat kemiringan dan "
        "tinggi. Latihan: tulis fungsionalnya untuk tinggi awal yang berbeda.",
        "Pembahasan tidak membahas gesekan dan putaran; partikel tanpa gesekan dipakai.",
        "Subbab ini melanjutkan Subbab A dan rumus brakistokron Bab 13.",
        "Menuliskan kecepatan sebanding tinggi, padahal sebanding akar tingginya.",
        S2,
    ),
    s(
        "Menyelesaikan persamaan Euler-Lagrange",
        "Pembaca mampu menyelesaikan persamaan Euler-Lagrange studi kasus.",
        ["Identitas Beltrami", "Sikloide", "Parameter"],
        "Pembobot studi kasus tidak memuat peubah bebas sehingga identitas Beltrami berlaku. Penyelesaiannya memberi sikloide "
        "berparameter yang harus disesuaikan dengan titik ujungnya.",
        "Terapkan identitasnya, integrasikan, tulis bentuk berparameternya, lalu sesuaikan parameternya dengan titik ujung.",
        "Contoh: titik ujung (0, 0) dan (π, 2) dipenuhi sikloide dengan parameter satu pada parameter sudut π. Latihan: sesuaikan "
        "parameter untuk titik ujung (2π, 0).",
        "Pembahasan tidak membahas penyesuaian parameter yang menuntut penyelesaian numerik; contoh yang sesuai dipakai.",
        "Subbab ini melanjutkan Subbab B dan identitas Beltrami Bab 5.",
        "Menyesuaikan parameter dari satu koordinat saja sehingga koordinat lainnya tidak terpenuhi.",
        S3,
    ),
    s(
        "Menghitung waktu tempuh dan membandingkannya",
        "Pembaca mampu menghitung waktu tempuh jawaban dan membandingkannya dengan lintasan lain.",
        ["Nilai integral", "Garis lurus", "Hampiran diskrit"],
        "Waktu tempuh jawaban dihitung dari integralnya dan dibandingkan dengan lintasan lain. Perbandingan itu menunjukkan bahwa "
        "lintasan terpendek tidak memberi waktu tercepat.",
        "Hitung integral waktunya, hitung waktu lintasan pembanding, lalu bandingkan hasilnya.",
        "Contoh: sikloide memerlukan waktu sekitar 1,0035, sedangkan garis lurus memerlukan sekitar 1,1896. Latihan: hitung waktu "
        "untuk lintasan patah dengan satu titik antara.",
        "Pembahasan tidak membahas galat integrasi numerik secara rinci; nilai acuan dipakai.",
        "Subbab ini melanjutkan Subbab C dan perbandingan Bab 13.",
        "Menganggap garis lurus selalu memberi waktu tercepat karena lintasannya terpendek.",
        S4,
    ),
    s(
        "Menyusun simpulan dan verifikasi",
        "Pembaca mampu menyusun simpulan studi kasus beserta verifikasinya.",
        ["Substitusi balik", "Syarat batas", "Simpulan bersyarat"],
        "Verifikasi dilakukan dengan memeriksa pemenuhan identitas, syarat batas, dan perbandingan nilai. Simpulan disusun "
        "bersyarat pada asumsi tanpa gesekan dan bentuk partikel.",
        "Periksa jawabannya, bandingkan nilainya, lalu susun simpulan yang menyebut asumsinya.",
        "Contoh: jawaban sikloide memenuhi syarat batas dan memberi waktu lebih singkat daripada garis lurus. Latihan: susun "
        "simpulan untuk studi kasus dengan titik ujung berbeda.",
        "Pembahasan tidak membahas penerapan pada rancangan nyata; simpulan pada batas model yang dipakai.",
        "Subbab ini menutup Bab 19 dan seluruh Buku 38.",
        "Menyusun simpulan umum padahal modelnya satu partikel tanpa gesekan.",
        S1,
    ),
)
