# -*- coding: utf-8 -*-
"""bab06_c07.py — Bab 7 Buku 06: Asimtot Miring dan Pendekatan Garis Bantu."""

from _umum import bab, s

BAB = bab(
    "Asimtot Miring dan Pendekatan Garis Bantu",
    "Bab ini menangani ujung kurva yang tidak mendatar, yaitu ketika selisih antara kurva dan sebuah "
    "garis lurus mengecil menuju nol. Alatnya pembagian polinomial dan selisih terhadap garis calon, "
    "sehingga asimtot miring dapat ditetapkan tanpa menebak dari gambar.",
    s(
        "Pengertian asimtot miring dan syaratnya",
        "Pembaca mampu menyatakan syarat sebuah garis miring menjadi asimtot dan menunjukkan mengapa "
        "syarat itu berbeda dari syarat asimtot datar.",
        [
            "Syarat: selisih f(x) − (mx + b) menuju nol ketika x menuju tak hingga",
            "Kemunculan asimtot miring pada fungsi rasional berderajat pembilang satu lebih tinggi",
            "Perbedaan asimtot miring dari garis yang hanya menyinggung kurva di satu titik",
        ],
        "Asimtot miring adalah garis y = mx + b dengan m ≠ 0 yang didekati kurva di kejauhan, yaitu "
        "bila selisih f(x) − (mx + b) menuju nol. Syarat itu lebih lemah daripada kesamaan nilai, "
        "sehingga garisnya tidak harus berpotongan dengan kurva.",
        "Pertama tebak bentuk garis dari perilaku ujung, lalu hitung selisih f(x) − (mx + b), kemudian "
        "periksa apakah selisihnya menuju nol, misalnya f(x) = (x² + 1)/x = x + 1/x mendekati garis "
        "y = x.",
        "Contoh: f(x) = (x² + 1)/x mempunyai asimtot miring y = x karena selisihnya 1/x menuju nol "
        "ketika x membesar. Latihan: periksa apakah y = x merupakan asimtot miring f(x) = (x² + 3)/x.",
        "Syarat di sini hanya dipakai untuk mengenali asimtot miring; cara menemukan garisnya secara "
        "sistematis dibahas pada Subbab B, dan asimtot miring pada kurva parametrik berada di luar "
        "cakupan buku ini.",
        "Subbab ini melanjutkan kasus derajat lebih besar yang disisakan Bab 6 Subbab B.",
        "Menganggap garis yang memotong kurva di dua titik sebagai asimtot, padahal kedekatan di "
        "kejauhan yang menjadi syaratnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 "
        "asimtot miring melalui pembagian polinomial.",
    ),
    s(
        "Menemukan garis miring dengan pembagian polinomial",
        "Pembaca mampu menentukan persamaan asimtot miring fungsi rasional dengan membagi pembilang "
        "oleh penyebut dan mengambil bagian hasil bagi linear.",
        [
            "Pelaksanaan pembagian polinomial panjang pada pembilang dan penyebut",
            "Pembacaan hasil bagi sebagai garis dan sisa sebagai selisih yang menuju nol",
            "Contoh f(x) = (x² + 2x + 3)/(x − 1) yang memberi asimtot y = x + 3",
        ],
        "Pembagian polinomial memecah f menjadi hasil bagi q(x) ditambah sisa r(x)/penyebut. Bila "
        "derajat hasil bagi satu, bagian itu menjadi asimtot miring dan sisa itu yang mengecil menuju "
        "nol.",
        "Pertama bagi pembilang oleh penyebut, lalu ambil bagian hasil bagi berderajat satu sebagai "
        "garis, kemudian periksa bahwa sisa dibagi penyebut menuju nol, misalnya (x² + 2x + 3)/(x − 1) "
        "= x + 3 + 6/(x − 1) sehingga asimtotnya y = x + 3.",
        "Contoh: f(x) = (x² + 2x + 3)/(x − 1) mempunyai asimtot miring y = x + 3 dan asimtot tegak "
        "x = 1. Latihan: tentukan asimtot miring f(x) = (2x² − 3x + 1)/(x + 1).",
        "Pembagian panjang di sini dipakai sebagai alat; landasan formalnya sudah dibahas pada Buku 01 "
        "Bab 5 dan tidak diulang, dan asimtot miring fungsi non-rasional tidak dibahas di bab ini.",
        "Subbab ini menjadi alat utama Bab 7 dan memakai pembagian polinomial Buku 01 Bab 5.",
        "Mengambil seluruh hasil bagi termasuk sisa sebagai persamaan garis, sehingga garisnya "
        "memuat pecahan dan bukan garis lurus.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 pembagian polinomial untuk "
        "asimtot miring.",
    ),
    s(
        "Fungsi yang ujungnya menyerupai kurva lain",
        "Pembaca mampu menemukan kurva pendekat sebuah fungsi yang ujungnya bukan garis lurus, "
        "misalnya parabola, dan menyatakan selisih yang mengecil menuju nol.",
        [
            "Pendekatan ujung oleh kurva berderajat lebih tinggi, misalnya y = x²",
            "Penyusunan selisih terhadap kurva calon dan pemeriksaan limitnya",
            "Contoh f(x) = x² + 1/x yang ujungnya menyerupai parabola y = x²",
        ],
        "Kurva pendekat adalah kurva selain garis lurus yang didekati fungsi di kejauhan, dengan "
        "selisih menuju nol. Pada fungsi rasional, bentuk pendekatnya dibaca dari bagian hasil bagi "
        "berderajat lebih dari satu.",
        "Pertama bagi pembilang oleh penyebut, lalu ambil bagian hasil bagi yang berderajat lebih "
        "tinggi sebagai kurva pendekat, kemudian periksa sisa yang menuju nol, misalnya "
        "f(x) = (x³ + 1)/x = x² + 1/x sehingga ujungnya menyerupai parabola y = x².",
        "Contoh: f(x) = (x³ + 1)/x mempunyai kurva pendekat y = x² dengan selisih 1/x yang menuju nol "
        "ketika x membesar. Latihan: tentukan kurva pendekat f(x) = (x⁴ + 3x)/x².",
        "Pembahasan dibatasi pada fungsi rasional dengan hasil bagi polinomial; pendekatan ujung oleh "
        "fungsi transenden tidak dibahas, sedangkan perbandingan laju pertumbuhan menjadi isi Bab 13.",
        "Subbab ini memperluas gagasan asimtot miring dan menyiapkan Bab 13 tentang perbandingan "
        "pertumbuhan.",
        "Menyebut parabola pendekat sebagai asimtot, padahal istilah asimtot lazim dipakai untuk "
        "garis lurus saja.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 pendekatan ujung fungsi "
        "rasional.",
    ),
    s(
        "Menggambar kurva bersama asimtot miringnya",
        "Pembaca mampu menggambar kurva yang mempunyai asimtot miring sekaligus asimtot tegak, dengan "
        "urutan langkah yang benar.",
        [
            "Penggambaran garis asimtot lebih dahulu sebagai kerangka",
            "Penempatan titik penanda kurva terhadap garis asimtot itu",
            "Pemeriksaan bahwa ruas kurva mendekati garis tanpa memotongnya di kejauhan",
        ],
        "Sketsa dengan asimtot miring dibuat dengan menggambar kedua garis bantu lebih dahulu, lalu "
        "menempatkan titik penanda, kemudian menarik ruas yang mendekati garis-garis itu di kejauhan.",
        "Pertama gambar asimtot miring dan asimtot tegak, lalu tandai titik potong sumbu dan titik "
        "kritis, kemudian gambar ruas yang mendekati garis bantu, misalnya f(x) = (x² + 2x + 3)/(x − "
        "1) dengan asimtot y = x + 3 dan x = 1.",
        "Contoh: f(x) = (x² + 2x + 3)/(x − 1) mempunyai titik potong sumbu y di −3, asimtot tegak "
        "x = 1, dan asimtot miring y = x + 3, sehingga kedua ruas kurvanya mendekati garis miring itu "
        "di kejauhan. Latihan: susun sketsa f(x) = (x² + 1)/x dengan asimtot y = x dan x = 0.",
        "Penggambaran perilaku dekat asimtot tegak secara rinci menjadi isi Bab 8, dan pemeriksaan "
        "titik kritis fungsi rasional sudah dibahas pada Buku 05 Bab 5.",
        "Subbab ini menyatukan Bab 5, Bab 6, dan Bab 7, dan menjadi contoh pertama gambar yang "
        "memakai dua jenis asimtot sekaligus.",
        "Menarik ruas kurva memotong asimtot miring di kejauhan, padahal selisihnya harus mengecil "
        "menuju nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "sketsa fungsi rasional dengan asimtot miring.",
    ),
    s(
        "Kasus batas: fungsi dengan asimtot miring di satu sisi saja",
        "Pembaca mampu menunjukkan fungsi yang mempunyai asimtot miring hanya untuk x menuju tak "
        "hingga positif, lalu menjelaskan penyebabnya.",
        [
            "Contoh fungsi yang memuat akar sehingga bentuk ujungnya berbeda di kiri dan kanan",
            "Pemeriksaan limit di kedua arah secara terpisah",
            "Kesimpulan bahwa asimtot harus disebut beserta sisi berlakunya",
        ],
        "Asimtot satu sisi adalah asimtot yang hanya berlaku untuk x menuju ∞ atau hanya untuk x "
        "menuju −∞. Keadaan itu muncul ketika bentuk fungsi berubah menurut tanda x, misalnya pada "
        "fungsi yang memuat akar dari x².",
        "Pertama tulis fungsi dalam bentuk yang membedakan tanda x, lalu hitung limit di kedua arah, "
        "kemudian tetapkan asimtot beserta sisinya, misalnya f(x) = x + √(x² + 1) menyerupai 2x di "
        "kanan dan 0 di kiri.",
        "Contoh: f(x) = √(x² + 1) mempunyai asimtot y = x untuk x → ∞ dan y = −x untuk x → −∞, "
        "sehingga tidak ada satu garis miring yang berlaku di kedua sisi. Latihan: tentukan asimtot "
        "satu sisi f(x) = x − √(x² + 4).",
        "Pembahasan berhenti pada dua keluarga fungsi; asimtot fungsi implisit menjadi isi Bab 15, "
        "dan pemeriksaan limit yang dipakai sudah dibangun pada Buku 03 Bab 12.",
        "Subbab ini menutup Bab 7 dan menegaskan bahwa asimtot wajib disebut bersama sisinya, pesan "
        "yang dipakai pada Bab 14.",
        "Menuliskan satu persamaan asimtot miring untuk kedua sisi, padahal bentuk ujungnya berbeda "
        "karena tanda akar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 asimtot pada fungsi berakar.",
    ),
)
