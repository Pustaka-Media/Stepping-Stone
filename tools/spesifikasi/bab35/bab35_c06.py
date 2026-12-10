# -*- coding: utf-8 -*-
"""bab35_c06.py — Bab 6 Buku 35: PDB Linear Orde Satu dan Faktor Persekutuan."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Linear Equations*, penurunan faktor pengintegral dan langkah penyelesaian."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.5 persamaan linear orde satu."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.5 persamaan linear dan faktor pengintegral."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penyelesaian linear dengan faktor pengintegral."

BAB = bab(
    "PDB Linear Orde Satu dan Faktor Persekutuan",
    "Bab ini menyelesaikan persamaan linear orde satu dengan faktor pengintegral, yaitu pengali yang membuat ruas kiri "
    "menjadi turunan hasil kali.",
    "Pembahasan hanya menyangkut persamaan linear berbentuk y′ + p(t)y = g(t) dengan p dan g kontinu. Persamaan Bernoulli "
    "dan substitusi lain tidak dibahas di buku ini.",
    s(
        "Bentuk baku persamaan linear",
        "Pembaca mampu menata persamaan linear ke bentuk baku yang siap diselesaikan.",
        ["Koefisien satu pada y′", "Fungsi p dan g", "Pembagian koefisien"],
        "Bentuk baku menempatkan koefisien y' menjadi satu, sehingga fungsi p(t) dan g(t) dapat dibaca langsung. Persamaan "
        "yang belum berbentuk baku perlu dibagi koefisien y' lebih dahulu.",
        "Pindahkan suku y ke ruas kiri, bagi dengan koefisien y', lalu baca p(t) dan g(t) dari hasilnya.",
        "Contoh: 2y' + 4y = 6 ditata menjadi y' + 2y = 3 dengan p = 2 dan g = 3. Latihan: tata xy' − y = x² ke bentuk baku.",
        "Pembahasan tidak membahas persamaan dengan koefisien nol pada y'; keadaan itu dianggap kasus terpisah.",
        "Subbab ini melanjutkan kelinearan Bab 1 dan menjadi syarat seluruh langkah berikutnya.",
        "Memakai persamaan yang belum berbentuk baku sehingga p(t) yang dibaca keliru.",
        S1,
    ),
    s(
        "Menyusun faktor pengintegral",
        "Pembaca mampu menyusun faktor pengintegral dari fungsi p.",
        ["Rumus eksponensial", "Integral p tanpa konstanta", "Penyederhanaan"],
        "Faktor pengintegral adalah eksponensial dari integral p(t). Konstanta integrasi tidak perlu disertakan karena hanya "
        "mengalikan seluruh persamaan dengan tetapan.",
        "Hitung integral p, eksponensialkan hasilnya, lalu sederhanakan bila mungkin.",
        "Contoh: p = 2 memberi faktor e^{2t}, sedangkan p = 1/t memberi faktor t. Latihan: susun faktor untuk p = 3/t.",
        "Pembahasan tidak membahas faktor yang memuat nilai mutlak secara rinci; bentuk positif dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kunci metode.",
        "Menambahkan konstanta integrasi pada faktor sehingga persamaan menjadi berbelit tanpa manfaat.",
        S2,
    ),
    s(
        "Mengalikan dan mengenali turunan hasil kali",
        "Pembaca mampu mengubah ruas kiri menjadi turunan hasil kali setelah dikalikan faktor.",
        ["Perkalian seluruh persamaan", "Pengenalan hasil kali", "Pemeriksaan langkah"],
        "Setelah dikalikan faktor pengintegral, ruas kiri persamaan menjadi turunan dari hasil kali faktor dengan y. Bentuk "
        "itu memungkinkan kedua ruas diintegralkan langsung.",
        "Kalikan seluruh persamaan dengan faktor, tulis ruas kiri sebagai turunan hasil kali, lalu periksa kesesuaiannya.",
        "Contoh: y' + 2y = 4 dikalikan e^{2t} memberi (e^{2t}y)' = 4e^{2t}. Latihan: lakukan hal yang sama untuk "
        "y' + 3y = 1.",
        "Pembahasan tidak memakai aturan hasil kali secara formal; pengenalan pola dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi langkah yang paling rawan kekeliruan.",
        "Mengalikan hanya ruas kiri sehingga persamaan tidak lagi setara.",
        S3,
    ),
    s(
        "Mengintegralkan dan menentukan konstanta",
        "Pembaca mampu menyelesaikan persamaan linear sampai bentuk akhir dan menentukan konstantanya.",
        ["Integrasi kedua ruas", "Pembagian dengan faktor", "Penerapan syarat awal"],
        "Kedua ruas diintegralkan setelah ruas kiri menjadi turunan hasil kali. Hasilnya dibagi faktor pengintegral, lalu "
        "konstanta ditentukan dari syarat awal.",
        "Integralkan kedua ruas, bagi dengan faktor, tentukan konstanta dari syarat awal, lalu tulis jawabannya.",
        "Contoh: y' + 2y = 4 dengan y(0) = 1 memberi y = 2 − e^{−2t}. Latihan: tentukan jawaban untuk y(1) = 1.",
        "Pembahasan tidak membahas jawaban berbentuk integral yang tidak elementer; contoh dipilih yang terintegralkan.",
        "Subbab ini melanjutkan Subbab C dan menjadi penyelesaian lengkap metode.",
        "Lupa membagi dengan faktor pengintegral sehingga konstanta larut dalam eksponensial.",
        S4,
    ),
    s(
        "Menerapkan faktor pengintegral pada model tangki",
        "Pembaca mampu memakai faktor pengintegral pada model pencampuran dengan volume berubah.",
        ["Volume berubah", "Faktor bergantung waktu", "Hasil dan tafsirannya"],
        "Pada tangki dengan laju masuk dan keluar berbeda, volume berubah sehingga faktor pengintegralnya bergantung waktu. "
        "Model itu menjadi linear dengan p = laju keluar dibagi volume.",
        "Susun model laju, tata ke bentuk baku, susun faktor, selesaikan, lalu tafsirkan hasilnya.",
        "Contoh: aliran masuk 5 liter per menit berkonsentrasi 10 gram per liter dan aliran keluar 4 liter per menit dari "
        "tangki 200 liter memberi Q' + 4Q/(200 + t) = 50. Latihan: hitung laju awal perubahan Q bila Q = 1000 gram.",
        "Pembahasan tidak membahas tangki yang meluap; volume dianggap masih tertampung.",
        "Subbab ini melanjutkan Subbab D dan model tangki Bab 2.",
        "Memakai volume tetap padahal laju masuk dan keluar berbeda.",
        S1,
    ),
    s(
        "Membandingkan dengan pemisahan peubah",
        "Pembaca mampu memilih antara pemisahan peubah dan faktor pengintegral.",
        ["Persamaan terpisah", "Persamaan linear", "Pilihan yang lebih singkat"],
        "Persamaan yang dapat dipisah lebih cepat diselesaikan dengan pemisahan peubah, sedangkan persamaan linear yang tidak "
        "terpisah menuntut faktor pengintegral. Kedua cara memberi jawaban yang sama bila keduanya berlaku.",
        "Periksa apakah peubahnya dapat dipisah, bila tidak gunakan faktor pengintegral, lalu periksa hasilnya.",
        "Contoh: y' = 2ty terpisah, sedangkan y' + 2y = 4 tidak terpisah. Latihan: tentukan cara untuk y' + y = t.",
        "Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada keterpisahan.",
        "Subbab ini menutup Bab 6 dan menyambung ke pemeriksaan solusi Bab 7.",
        "Memaksakan pemisahan peubah pada persamaan linear yang tidak terpisah.",
        S2,
    ),
)
