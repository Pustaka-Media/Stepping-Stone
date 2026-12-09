# -*- coding: utf-8 -*-
"""bab04_c06.py — Bab 6 Buku 04: Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma."""

from _umum import bab, s

BAB = bab(
    "Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma",
    "Bab ini melengkapi aturan turunan untuk keluarga fungsi transenden. Dua hal perlu diperhatikan lebih dari "
    "biasa: kewajiban memakai radian pada fungsi trigonometri, dan munculnya faktor tambahan pada turunan "
    "logaritma berbasis selain e.",
    s(
        "Turunan sinus dan cosinus serta kewajiban memakai radian",
        "Pembaca mampu menurunkan sinus dan cosinus, lalu menjelaskan mengapa sudut wajib dinyatakan dalam radian.",
        [
            "Hasil (sin x)′ = cos x dan (cos x)′ = −sin x",
            "Alasan radian: limit sin h/h bernilai 1 hanya dalam radian",
            "Contoh y = sin x di x = 0 yang memberi turunan 1",
        ],
        "Turunan sinus adalah cosinus dan turunan cosinus adalah sinus negatif, asalkan sudutnya dinyatakan dalam "
        "radian. Bila sudut dinyatakan dalam derajat, hasilnya memperoleh faktor tambahan π/180.",
        "Pertama pastikan sudut dalam radian, lalu turunkan dengan aturan yang sesuai, kemudian kalikan dengan "
        "turunan sudutnya bila sudutnya bukan x, misalnya sin(3x) memberi 3 cos(3x).",
        "Contoh: y = sin x mempunyai y′(0) = 1, sedangkan y = sin(2x) mempunyai y′(0) = 2. Latihan: turunkan "
        "y = cos(5x) dan hitung nilainya di x = 0.",
        "Pembahasan tidak mengulang limit trigonometri khusus yang sudah dibahas pada Buku 03 Bab 7; di sini hasil "
        "itu dipakai sebagai alasan kewajiban radian.",
        "Subbab ini memakai limit trigonometri Buku 03 Bab 7 dan menjadi dasar Subbab B sampai E.",
        "Menurunkan sin x sebagai cos x pada sudut derajat tanpa faktor π/180, sehingga hasilnya terlalu besar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan sinus dan "
        "cosinus.",
    ),
    s(
        "Turunan tangen dan fungsi trigonometri lainnya",
        "Pembaca mampu menurunkan tangen, sekan, dan kotangen dengan memakai aturan hasil bagi, lalu menyebutkan "
        "bentuk bakunya.",
        [
            "Hasil (tan x)′ = sec² x",
            "Hasil (sec x)′ = sec x tan x",
            "Contoh y = tan x di x = π/4 yang memberi turunan 2",
        ],
        "Turunan tangen dan fungsi trigonometri lainnya diperoleh dari aturan hasil bagi atau aturan rantai. Bentuk "
        "bakunya dinyatakan dengan sekan dan tangen.",
        "Pertama tulis fungsinya sebagai hasil bagi sinus dan cosinus, lalu turunkan dengan aturan hasil bagi, "
        "kemudian sederhanakan ke bentuk baku, misalnya tan x = sin x/cos x memberi sec² x.",
        "Contoh: y = tan x mempunyai y′(π/4) = sec²(π/4) = 2, dan y = sec x mempunyai y′ = sec x tan x. Latihan: "
        "turunkan y = cot x dan nyatakan dalam cosecan.",
        "Pembahasan tidak menurunkan setiap fungsi trigonometri dari definisi; bentuk baku dipakai sebagai hasil "
        "akhir dan penurunannya lewat aturan hasil bagi cukup.",
        "Subbab ini memakai aturan hasil bagi Bab 5 dan menjadi bahan Subbab C.",
        "Menuliskan turunan tan x sebagai sec x, sehingga pangkat duanya hilang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.5 turunan tangen dan sekan.",
    ),
    s(
        "Turunan fungsi eksponensial basis e dan basis a",
        "Pembaca mampu menurunkan fungsi eksponensial berbasis e dan berbasis lain, lalu menjelaskan asal faktor "
        "tambahan pada basis selain e.",
        [
            "Hasil (e^x)′ = e^x yang tidak berubah bentuk",
            "Hasil (a^x)′ = a^x ln a dengan faktor tambahan",
            "Contoh y = 2^x di x = 1 yang memberi 2 ln 2 ≈ 1,3863",
        ],
        "Turunan e^x sama dengan fungsinya sendiri. Untuk basis lain, turunannya memperoleh faktor ln a karena basis "
        "itu dapat ditulis sebagai e^{x ln a}.",
        "Pertama tulis basisnya sebagai pangkat e bila perlu, lalu turunkan dengan aturan rantai, kemudian periksa "
        "faktornya, misalnya 2^x = e^{x ln 2} memberi 2^x ln 2.",
        "Contoh: y = 2^x mempunyai y′(1) = 2 ln 2 ≈ 1,3863, sedangkan y = e^x mempunyai y′(1) = e ≈ 2,7183. "
        "Latihan: turunkan y = 3^x dan hitung nilainya di x = 0.",
        "Pembahasan tidak membahas bilangan e sebagai limit; pengertiannya sudah dibahas pada Buku 01 dan hanya "
        "dipakai di sini.",
        "Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Subbab D.",
        "Menurunkan a^x sebagai a^x tanpa faktor ln a, sehingga hasilnya hanya benar untuk basis e.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan fungsi "
        "eksponensial.",
    ),
    s(
        "Turunan logaritma alami dan logaritma berbasis a",
        "Pembaca mampu menurunkan logaritma natural dan logaritma berbasis lain, lalu menjelaskan peran nilai "
        "mutlak pada hasilnya.",
        [
            "Hasil (ln x)′ = 1/x untuk x > 0",
            "Hasil (log_a x)′ = 1/(x ln a)",
            "Contoh y = ln(3x) yang memberi turunan 1/x",
        ],
        "Turunan logaritma natural adalah 1/x pada domain positifnya. Untuk logaritma berbasis lain, hasilnya "
        "memperoleh pembagi ln a.",
        "Pertama pastikan domainnya positif, lalu turunkan dengan aturan yang sesuai, kemudian kalikan dengan "
        "turunan isinya bila argumennya bukan x, misalnya ln(3x) memberi 3/(3x) = 1/x.",
        "Contoh: y = ln(3x) mempunyai y′ = 1/x, sedangkan y = log₁₀ x mempunyai y′ = 1/(x ln 10). Latihan: turunkan "
        "y = ln(x² + 1) dan hitung nilainya di x = 1.",
        "Pembahasan tidak membahas logaritma dari bilangan negatif; seluruh pemakaian dibatasi pada domain positif "
        "sebagaimana dibangun pada Buku 01.",
        "Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Bab 9.",
        "Menurunkan log_a x sebagai 1/x tanpa pembagi ln a, sehingga hasilnya hanya benar untuk logaritma natural.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 turunan logaritma.",
    ),
    s(
        "Kasus batas: turunan fungsi trigonometri yang memuat nilai mutlak",
        "Pembaca mampu menurunkan fungsi trigonometri yang dibungkus nilai mutlak, lalu menunjukkan titik tempat "
        "turunannya tidak ada.",
        [
            "Contoh y = |sin x| di titik x = 0 dan x = π",
            "Titik tempat lapisan luar tidak terturunkan",
            "Perbandingan dengan y = sin|x| yang berbeda titik bermasalahnya",
        ],
        "Fungsi trigonometri bermuatan nilai mutlak adalah komposisi dengan lapisan luar berupa nilai mutlak. "
        "Turunannya ada di hampir semua titik, kecuali di titik tempat isinya nol.",
        "Pertama tentukan titik tempat isi nilai mutlak nol, lalu turunkan per penggal, kemudian periksa titik "
        "sambungnya, misalnya |sin x| tidak terturunkan di x = kπ.",
        "Contoh: y = |sin x| tidak terturunkan di x = 0 dan x = π, sedangkan y = sin|x| tidak terturunkan hanya di "
        "x = 0 karena lapisan dalamnya yang bermasalah. Latihan: periksa titik tak terturunkan y = |cos x| pada "
        "[0, 2π].",
        "Pembahasan berhenti pada penunjukan titik; penggolongan tuntasnya dibahas pada Bab 11 dan Bab 12.",
        "Subbab ini menutup Bab 6 dan menyiapkan Bab 12.",
        "Menurunkan |sin x| sebagai cos x di semua titik, padahal di titik nol isinya turunannya tidak ada.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.5 komposisi dengan nilai mutlak.",
    ),
)
