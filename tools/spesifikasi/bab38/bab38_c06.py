# -*- coding: utf-8 -*-
"""bab38_c06.py — Bab 6 Buku 38: Kasus F Tanpa y: Koordinat Siklik dan Momentum Konjugat."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Cyclic Coordinates*, koordinat siklik dan besaran yang tetap."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pembobot tanpa fungsi."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial."
S4 = "Paul's Online Math Notes, *Calculus — Partial Derivatives*, ketergantungan pembobot pada fungsi."

BAB = bab(
    "Kasus F Tanpa y: Koordinat Siklik dan Momentum Konjugat",
    "Bab ini membahas pembobot yang tidak memuat fungsi secara eksplisit sehingga turunan parsialnya terhadap fungsi sama dengan "
    "nol dan momentum konjugatnya tetap.",
    "Pembahasan dibatasi pada pembobot tanpa fungsi. Kasus pembobot tanpa peubah bebas pada Bab 5 dibedakan secara tegas di "
    "sini.",
    s(
        "Syarat pembobot tanpa fungsi",
        "Pembaca mampu membedakan pembobot tanpa fungsi dari pembobot tanpa peubah bebas.",
        ["Turunan parsial nol", "Koordinat siklik", "Perbedaan syarat"],
        "Pembobot disebut tanpa fungsi bila turunan parsialnya terhadap fungsi sama dengan nol. Syarat itu berbeda dari syarat "
        "pada Bab 5 yang menuntut turunan parsial terhadap peubah bebas nol.",
        "Periksa kedua turunan parsialnya, bandingkan dengan syarat tiap kasus, lalu tentukan kasus yang berlaku.",
        "Contoh: pembobot yang hanya memuat turunan fungsi memenuhi kedua syarat sekaligus. Latihan: periksa pembobot yang hanya "
        "memuat peubah bebas dan turunannya.",
        "Pembahasan tidak membahas pembobot yang memenuhi salah satu syarat secara tersamar; bentuk eksplisit dipakai.",
        "Subbab ini melanjutkan identitas Beltrami Bab 5 dan menjadi pembeda penting.",
        "Menganggap kedua syarat itu sama sehingga kasusnya tertukar.",
        S1,
    ),
    s(
        "Momentum konjugat yang tetap",
        "Pembaca mampu menjelaskan mengapa momentum konjugat tetap pada kasus ini.",
        ["Turunan parsial pembobot", "Persamaan Euler-Lagrange", "Konstanta"],
        "Bila pembobot tidak memuat fungsi, turunan parsialnya terhadap fungsi lenyap. Persamaan Euler-Lagrange lalu menyatakan "
        "bahwa turunan total momentum konjugatnya nol, sehingga besaran itu tetap.",
        "Tulis persamaan Euler-Lagrange, hilangkan suku yang lenyap, lalu simpulkan ketetapan momentum konjugatnya.",
        "Contoh: pembobot yang hanya memuat turunan memberi momentum konjugat tetap sehingga turunannya konstan. Latihan: "
        "tentukan momentum konjugat untuk pembobot kuadrat turunan.",
        "Pembahasan tidak membahas arti fisis momentum konjugat secara rinci; ketetapannya yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab.",
        "Menyimpulkan ketetapan fungsi itu sendiri, padahal yang tetap adalah momentum konjugatnya.",
        S3,
    ),
    s(
        "Memakai ketetapan untuk menyelesaikan",
        "Pembaca mampu memakai ketetapan momentum konjugat untuk menyelesaikan masalah.",
        ["Persamaan orde satu", "Pemisahan", "Penyelesaian"],
        "Ketetapan momentum konjugat memberi persamaan orde satu yang menghubungkan turunan fungsi dengan peubahnya. Persamaan "
        "itu biasanya dapat diselesaikan dengan integrasi langsung.",
        "Tulis ketetapannya, susun persamaan untuk turunan fungsinya, integrasikan, lalu sesuaikan dengan syarat batas.",
        "Contoh: momentum konjugat tetap sebesar satu memberi turunan fungsi konstan sehingga jawabannya garis lurus. Latihan: "
        "selesaikan untuk momentum konjugat sebesar dua.",
        "Pembahasan tidak membahas persamaan yang tidak dapat diintegralkan secara elementer; contoh sederhana dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi penerapan.",
        "Mengintegralkan momentum konjugat sebagai fungsi, padahal nilainya tetap.",
        S2,
    ),
    s(
        "Contoh dengan koordinat siklik",
        "Pembaca mampu menerapkan gagasan koordinat siklik pada contoh mekanika sederhana.",
        ["Koordinat sudut", "Ketergantungan pembobot", "Besaran tetap"],
        "Pada masalah mekanika, peubah yang tidak muncul pada pembobot disebut koordinat siklik. Momentum konjugat yang "
        "bersesuaian dengan koordinat itu tetap sepanjang gerak.",
        "Tentukan peubah yang tidak muncul, cari momentum konjugatnya, lalu simpulkan ketetapannya.",
        "Contoh: pembobot yang tidak memuat sudut memberi momentum sudut tetap. Latihan: tentukan koordinat siklik pada pembobot "
        "yang tidak memuat salah satu koordinat.",
        "Pembahasan tidak membahas mekanika Hamilton secara rinci; ketetapan momentum yang dipakai.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan prinsip aksi Bab 14.",
        "Menganggap semua koordinat siklik memberi momentum tetap yang sama.",
        S4,
    ),
    s(
        "Membandingkan dua kasus khusus",
        "Pembaca mampu membandingkan kasus tanpa peubah bebas dengan kasus tanpa fungsi.",
        ["Beltrami", "Momentum konjugat", "Pilihan yang tepat"],
        "Kasus tanpa peubah bebas memakai identitas Beltrami, sedangkan kasus tanpa fungsi memakai ketetapan momentum konjugat. "
        "Bila keduanya berlaku, kedua jalur memberi hasil yang sama sehingga yang lebih sederhana dipilih.",
        "Periksa kedua syaratnya, pilih jalur yang berlaku, lalu bandingkan hasilnya bila keduanya berlaku.",
        "Contoh: pembobot yang hanya memuat turunan memenuhi kedua syarat dan keduanya menuntun pada garis lurus. Latihan: "
        "bandingkan hasil kedua jalur untuk pembobot kuadrat turunan.",
        "Pembahasan tidak membahas kasus yang hanya memenuhi satu syarat secara panjang; contoh dipakai.",
        "Subbab ini menutup Bab 6 dan menyambung ke penyelesaian Euler-Lagrange Bab 7.",
        "Memakai identitas Beltrami pada kasus yang sebenarnya hanya memenuhi syarat momentum konjugat.",
        S1,
    ),
)
