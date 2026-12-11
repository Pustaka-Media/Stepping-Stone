# -*- coding: utf-8 -*-
"""bab18_c06.py — Bab 6 Buku 18: Ekstrem pada Domain Tertutup dan Terbatas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem pada himpunan "
S1 += "tertutup."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan batas."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 domain tertutup."

BAB = bab(
    "Ekstrem pada Domain Tertutup dan Terbatas",
    "Bab ini memeriksa interior dan seluruh batas wilayah tertutup agar ekstrem global benar-benar ditemukan.",
    "Tanpa pengali Lagrange untuk batas lengkung yang rumit; batas pada bab ini ditangani dengan substitusi atau "
    "parameterisasi sederhana.",
    s(
        "Pemeriksaan titik kritis di interior",
        "Pembaca mampu memeriksa titik kritis di interior domain tertutup, lalu mencatat nilainya untuk perbandingan.",
        [
            "Titik kritis yang terletak di dalam domain",
            "Nilai fungsi di titik kritis sebagai pembanding",
            "Contoh f(x, y) = x² + y² pada cakram x² + y² ≤ 4",
        ],
        "Titik kritis di interior domain diperiksa lebih dahulu, dan nilainya dicatat sebagai pembanding. Titik kritis di "
        "luar domain diabaikan.",
        "Pertama cari titik kritisnya, lalu periksa apakah terletak di dalam domain, kemudian catat nilainya, misalnya "
        "x² + y² memberi titik asal dengan nilai 0.",
        "Contoh: f(x, y) = x² + y² pada cakram x² + y² ≤ 4 memiliki titik kritis di titik asal dengan nilai 0. Latihan: "
        "periksa titik kritis f(x, y) = x² + y² − 2x pada cakram yang sama.",
        "Pembahasan tidak membahas titik kritis pada tepi domain; titik tepi dibahas pada Subbab B.",
        "Subbab ini memakai titik kritis Bab 3 dan uji turunan kedua Bab 4.",
        "Memakai titik kritis di luar domain, sehingga perbandingan nilainya tidak sah.",
        S1,
    ),
    s(
        "Pemeriksaan batas dengan substitusi",
        "Pembaca mampu memeriksa batas domain dengan substitusi, lalu menentukan nilai ekstrem pada batas itu.",
        [
            "Substitusi persamaan batas ke fungsi",
            "Fungsi satu peubah pada batas",
            "Contoh f(x, y) = x² + y² pada lingkaran x² + y² = 4",
        ],
        "Pada batas domain, fungsi dua peubah berubah menjadi fungsi satu peubah setelah persamaan batas disubstitusikan. "
        "Nilai ekstremnya dicari dengan alat satu peubah.",
        "Pertama tulis persamaan batasnya, lalu substitusikan ke fungsinya, kemudian cari nilai ekstrem fungsi satu peubah "
        "itu, misalnya x² + y² pada lingkaran berjari-jari 2 selalu bernilai 4.",
        "Contoh: f(x, y) = x² + y² pada lingkaran x² + y² = 4 bernilai tetap 4 di seluruh batas. Latihan: periksa batas "
        "f(x, y) = x + y pada lingkaran x² + y² = 1.",
        "Pembahasan tidak membahas parameterisasi batas yang rumit; batas selalu berbentuk lingkaran atau garis.",
        "Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05.",
        "Memeriksa batas dengan memasukkan satu titik saja, sehingga nilai terbesar di batas terlewat.",
        S2,
    ),
    s(
        "Membandingkan nilai interior dan batas",
        "Pembaca mampu membandingkan nilai interior dengan nilai batas, lalu menyimpulkan ekstrem globalnya.",
        [
            "Daftar nilai dari interior dan batas",
            "Pemilihan nilai terbesar dan terkecil",
            "Contoh f(x, y) = x + y pada cakram",
        ],
        "Ekstrem global ditentukan dengan membandingkan seluruh nilai yang tercatat dari interior dan batas. Nilai terbesar "
        "dan terkecil pada daftar itu menjadi jawabannya.",
        "Pertama susun daftar nilainya, lalu pilih yang terbesar dan terkecil, kemudian nyatakan letaknya, misalnya "
        "x + y pada cakram memberi √2 dan −√2.",
        "Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 bernilai 0 di titik asal, sedangkan nilai terbesarnya √2 dan "
        "terkecilnya −√2 di batas. Latihan: tentukan ekstrem global f(x, y) = x² + y² pada cakram yang sama.",
        "Pembahasan tidak membahas daerah dengan beberapa komponen batas; pemeriksaan tetap memakai daftar nilai.",
        "Subbab ini memakai Subbab A dan B serta nilai ekstrem Bab 1.",
        "Membandingkan hanya nilai interior, sehingga ekstrem di batas terlewat.",
        S3,
    ),
    s(
        "Domain berbentuk persegi dan segitiga",
        "Pembaca mampu memeriksa domain berbentuk persegi dan segitiga, lalu menangani tiap sisi batasnya secara terpisah.",
        [
            "Empat sisi persegi sebagai empat batas",
            "Tiga sisi segitiga dan titik sudutnya",
            "Contoh f(x, y) = x y pada persegi 0 ≤ x, y ≤ 1",
        ],
        "Domain berbentuk persegi memiliki empat sisi batas, dan segitiga memiliki tiga sisi beserta titik sudutnya. Setiap "
        "sisi diperiksa terpisah sebagai fungsi satu peubah.",
        "Pertama gambar domainnya, lalu periksa tiap sisinya, kemudian periksa titik sudutnya, misalnya xy pada persegi "
        "satuan mencapai 1 di (1, 1).",
        "Contoh: f(x, y) = x y pada persegi 0 ≤ x ≤ 1 dan 0 ≤ y ≤ 1 bernilai 0 di dua sisi dan mencapai 1 di titik (1, 1). "
        "Latihan: periksa f(x, y) = x + y pada persegi yang sama.",
        "Pembahasan tidak membahas domain dengan sisi miring lengkung; bentuk itu diserahkan ke pengali Lagrange Bab 8.",
        "Subbab ini memakai Subbab B dan garis pada bidang Buku 01 Bab 8.",
        "Memeriksa dua sisi saja, sehingga nilai di sisi lain terlewat.",
        S1,
    ),
    s(
        "Kasus batas: domain tanpa titik kritis interior",
        "Pembaca mampu menangani domain yang tidak memiliki titik kritis interior, lalu menyimpulkan letak ekstremnya.",
        [
            "Fungsi linear tanpa titik kritis",
            "Ekstrem yang seluruhnya berada di batas",
            "Contoh f(x, y) = 2x + 3y pada cakram",
        ],
        "Fungsi linear tidak memiliki titik kritis, sehingga seluruh nilai ekstremnya berada di batas domain. Pemeriksaan "
        "karena itu dipusatkan pada batas.",
        "Pertama periksa apakah ada titik kritis interior, lalu periksa batasnya bila tidak ada, kemudian simpulkan, "
        "misalnya 2x + 3y mencapai ekstrem di batas cakram.",
        "Contoh: f(x, y) = 2x + 3y pada cakram x² + y² ≤ 1 tidak memiliki titik kritis interior, dan nilai terbesarnya √13 "
        "muncul di batas. Latihan: tentukan letak ekstrem f(x, y) = x − y pada cakram yang sama.",
        "Pembahasan tidak membahas fungsi linear pada domain tidak terbatas; bentuk itu tidak memiliki ekstrem global.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian domain tertutup.",
        "Menyimpulkan fungsi tidak memiliki ekstrem karena tidak ada titik kritis, padahal ekstremnya di batas.",
        S2,
    ),
)
