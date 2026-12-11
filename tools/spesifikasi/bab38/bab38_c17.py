# -*- coding: utf-8 -*-
"""bab38_c17.py — Bab 17 Buku 38: Latihan Terpadu Persamaan Euler-Lagrange."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan persamaan Euler-Lagrange."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 latihan penerapan."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan turunan parsial dan integral."
S4 = "Paul's Online Math Notes, *Differential Equations — Practice*, latihan persamaan orde dua."

BAB = bab(
    "Latihan Terpadu Persamaan Euler-Lagrange",
    "Bab ini menggabungkan berbagai bentuk pembobot dalam satu rangkaian latihan penyelesaian, dari penulisan fungsional sampai "
    "pemeriksaan jawabannya.",
    "Pembahasan dibatasi pada pembobot orde satu dan dua dengan ujung terikat. Soal yang menuntut perangkat lunak tidak dipakai.",
    s(
        "Alur latihan Euler-Lagrange",
        "Pembaca mampu menjalani alur latihan Euler-Lagrange secara berurutan.",
        ["Tulis fungsional", "Susun persamaan", "Periksa jawaban"],
        "Alur latihan dimulai dengan menulis fungsional, dilanjutkan penyusunan persamaan Euler-Lagrange, dan ditutup pemeriksaan "
        "jawaban terhadap syarat batas dan nilai fungsionalnya.",
        "Tulis fungsionalnya, susun persamaannya, selesaikan, lalu periksa jawabannya.",
        "Contoh: pembobot panjang busur diselesaikan menjadi garis lurus dan diperiksa terhadap kedua ujungnya. Latihan: kerjakan "
        "alur yang sama untuk pembobot fungsi ditambah turunan kuadrat.",
        "Pembahasan tidak membahas soal dengan ujung bebas; ujung terikat dipakai.",
        "Subbab ini melanjutkan seluruh bab penurunan dan menjadi kerangka latihan.",
        "Melewati pemeriksaan jawaban sehingga kekeliruan tanda tidak terdeteksi.",
        S1,
    ),
    s(
        "Latihan pembobot tanpa x",
        "Pembaca mampu menyelesaikan latihan dengan pembobot tanpa peubah bebas.",
        ["Identitas Beltrami", "Orde satu", "Integrasi"],
        "Latihan jenis ini memakai identitas Beltrami untuk menurunkan orde persamaan, lalu menyelesaikannya dengan integrasi. "
        "Pembaca dilatih memeriksa syaratnya lebih dahulu.",
        "Periksa syaratnya, terapkan identitasnya, integrasikan, lalu sesuaikan dengan syarat batasnya.",
        "Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan memberi jawaban kosinus hiperbolik dengan "
        "parameter satu dan nilai 1,5431 di x = 1. Latihan: kerjakan dengan parameter dua.",
        "Pembahasan tidak membahas pembobot tanpa peubah bebas yang tak linear berat; contoh sedang dipakai.",
        "Subbab ini melanjutkan identitas Beltrami Bab 5 dan Subbab A.",
        "Memakai identitas tanpa memeriksa apakah pembobotnya benar-benar tanpa peubah bebas.",
        S2,
    ),
    s(
        "Latihan pembobot tanpa y",
        "Pembaca mampu menyelesaikan latihan dengan pembobot tanpa fungsi.",
        ["Momentum konjugat", "Ketetapan", "Penyelesaian"],
        "Latihan jenis ini memakai ketetapan momentum konjugat sehingga persamaannya turun menjadi orde satu. Penyelesaiannya "
        "menuntut integrasi dan penyesuaian dengan syarat batas.",
        "Periksa syaratnya, tulis ketetapan momentumnya, integrasikan, lalu tentukan konstantanya.",
        "Contoh: momentum konjugat tetap sebesar satu memberi turunan fungsi konstan sehingga jawabannya garis lurus. Latihan: "
        "selesaikan untuk momentum tetap sebesar akar dua.",
        "Pembahasan tidak membahas kasus momentum yang bergantung tanda; contoh sederhana dipakai.",
        "Subbab ini melanjutkan momentum konjugat Bab 6 dan Subbab A.",
        "Menganggap momentum konjugat sama dengan fungsi sehingga persamaannya keliru.",
        S3,
    ),
    s(
        "Latihan dengan kendala integral",
        "Pembaca mampu menyelesaikan latihan dengan satu kendala integral.",
        ["Fungsional gabungan", "Pengali", "Nilai kendala"],
        "Latihan jenis ini menuntut penyusunan fungsional gabungan dengan pengali, penyelesaian persamaan Euler-Lagrange, dan "
        "penentuan pengalinya dari nilai kendalanya.",
        "Susun fungsional gabungannya, selesaikan persamaannya, tentukan pengalinya, lalu periksa kendalanya.",
        "Contoh: masalah isoperimetrik dengan keliling 2π memberi lingkaran berjari-jari satu dan luas sekitar 3,1416. Latihan: "
        "kerjakan dengan keliling 4π.",
        "Pembahasan tidak membahas dua kendala sekaligus; satu kendala dipakai.",
        "Subbab ini melanjutkan kendala integral Bab 9 dan Subbab A.",
        "Menentukan pengali dari syarat batas sehingga kendalanya tidak terpenuhi.",
        S4,
    ),
    s(
        "Latihan pembobot dengan turunan kedua",
        "Pembaca mampu menyelesaikan latihan dengan pembobot yang memuat turunan kedua.",
        ["Orde empat", "Empat syarat", "Integrasi berulang"],
        "Latihan jenis ini menuntut persamaan orde empat dengan empat syarat batas. Penyelesaiannya dilakukan dengan integrasi "
        "berulang atau dengan bentuk eksponensial.",
        "Susun persamaannya, integrasikan, terapkan empat syaratnya, lalu periksa hasilnya.",
        "Contoh: pembobot kuadrat turunan kedua memberi fungsi kubik sebagai jawaban dengan empat konstanta. Latihan: terapkan "
        "syarat nol dan kemiringan nol di kedua ujung.",
        "Pembahasan tidak membahas pembobot dengan turunan ketiga; orde dua dipakai.",
        "Subbab ini melanjutkan Bab 11 dan Subbab A.",
        "Memberi dua syarat saja sehingga dua konstanta jawabannya tidak tertentu.",
        S1,
    ),
    s(
        "Memeriksa jawaban latihan",
        "Pembaca mampu memeriksa jawaban latihan secara sistematis.",
        ["Substitusi balik", "Syarat batas", "Nilai fungsional"],
        "Pemeriksaan sistematis mencakup substitusi ke persamaan Euler-Lagrange, pemenuhan syarat batas, dan perbandingan nilai "
        "fungsional dengan kandidat lain. Ketiga butir itu menangkap sebagian besar kekeliruan.",
        "Substitusikan jawabannya, periksa syarat batasnya, hitung nilai fungsionalnya, lalu telusuri bagian yang gagal.",
        "Contoh: jawaban sinus hiperbolik bernilai 1,3130, lebih kecil daripada garis lurus bernilai 1,3333. Latihan: periksa "
        "jawaban Latihan Subbab B dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 17 dan menyambung ke tinjauan Bab 18.",
        "Memeriksa syarat batas tanpa memeriksa persamaan Euler-Lagrangenya.",
        S2,
    ),
)
