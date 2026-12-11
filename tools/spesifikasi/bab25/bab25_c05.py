# -*- coding: utf-8 -*-
"""bab25_c05.py — Bab 5 Buku 25: Domain Simpel Terhubung."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain terhubung sederhana."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat domain."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Simply Connected Domains*."

BAB = bab(
    "Domain Simpel Terhubung dan Kelengkungan Jalur",
    "Bab ini menjelaskan mengapa bentuk domain menentukan keabsahan uji curl nol.",
    "Tanpa bukti topologi formal; domain dibatasi bidang dan ruang dengan lubang sederhana.",
    s(
        "Arti simpel terhubung secara intuitif",
        "Pembaca mampu memeriksa domain, lalu memutuskan kesimpulan uji yang sah.",
        ["Domain tanpa lubang", "Setiap lekukan tertutup dapat menyusut", "Contoh bidang, bidang berlubang, dan ruang berlubang"],
        "Domain simpel terhubung tidak memiliki lubang sehingga setiap lekukan tertutup di dalamnya dapat menyusut ke satu titik. "
        "Pada domain seperti itu, uji curl nol cukup untuk menjamin potensial.",
        "Pertama gambar domainnya, lalu periksa lubangnya, kemudian tentukan jenis kesimpulan yang boleh diambil, misalnya bidang "
        "penuh dan bidang berlubang.",
        "Contoh: bidang penuh dan setengah bidang simpel terhubung, sedangkan bidang tanpa titik asal tidak. Latihan: periksa ruang "
        "tanpa sumbu z.",
        "Pembahasan tidak membahas definisi homotopi; penjelasan dibatasi pada penyusutan lekukan.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4.",
        "Menyimpulkan domain simpel terhubung hanya karena tampak lebar.",
        S1,
    ),
    s(
        "Bidang berlubang satu titik",
        "Pembaca mampu mengenali lubang satu titik, lalu menjelaskan akibatnya pada potensial.",
        ["Bidang tanpa titik asal", "Potensial yang tidak menyeluruh", "Contoh medan kebalikan jarak"],
        "Bidang tanpa satu titik tidak simpel terhubung sehingga uji curl nol tidak menjamin potensial menyeluruh. Potensial masih "
        "dapat dicari pada potongan domain yang tidak memuat lubang itu.",
        "Pertama tandai lubangnya, lalu potong domainnya, kemudian cari potensial setempat, misalnya medan kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² memiliki potensial sudut kutub hanya pada potongan bidang yang menghindari sumbu negatif. "
        "Latihan: cari potongan lain yang juga sah.",
        "Pembahasan tidak membahas potongan domain yang rumit; contoh memakai potongan setengah bidang.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 4.",
        "Menghitung potensial setempat lalu menyebutnya berlaku di seluruh bidang berlubang.",
        S2,
    ),
    s(
        "Ruang tanpa satu garis",
        "Pembaca mampu membedakan lubang garis dari lubang titik, lalu menjelaskan akibatnya.",
        ["Ruang tanpa sumbu z", "Lingkaran yang tidak dapat menyusut", "Contoh medan berputar di sekitar sumbu"],
        "Ruang tanpa satu garis tidak simpel terhubung karena lingkaran yang mengelilingi garis itu tidak dapat menyusut. Akibatnya "
        "uji curl nol tidak menjamin potensial menyeluruh pada domain tersebut.",
        "Pertama tandai garis lubangnya, lalu periksa lingkaran pengelilingnya, kemudian batasi kesimpulannya, misalnya medan "
        "berputar di sekitar sumbu.",
        "Contoh: medan ⟨−y, x, 0⟩/ρ² bercurl nol di luar sumbu z tetapi sirkulasinya 2π pada lingkaran pengeliling. Latihan: periksa "
        "lingkaran berjari-jari 2.",
        "Pembahasan tidak membahas bilangan lilit pada ruang berlubang; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab B dan medan sirkular Buku 22 Bab 13.",
        "Menganggap ruang tanpa garis sama dengan ruang penuh karena tampak luas.",
        S3,
    ),
    s(
        "Uji potongan domain sebagai pemeriksaan",
        "Pembaca mampu memilih potongan, lalu menjelaskan hasil uji pada tiap potongan.",
        ["Potongan yang menghindari lubang", "Hasil potensial yang berbeda tetapan", "Contoh dua potongan"],
        "Pada domain berlubang, potensial dapat dicari pada beberapa potongan yang masing-masing menghindari lubang. Hasilnya boleh "
        "berbeda tetapan antarpotongan.",
        "Pertama pilih potongannya, lalu cari potensial di tiap potongan, kemudian bandingkan hasilnya, misalnya dua potongan bidang.",
        "Contoh: potongan setengah bidang atas memberi potensial sudut 0 sampai π, sedangkan potongan bawah π sampai 2π. Latihan: "
        "cari potensial pada potongan yang dimulai dari sudut −π/2.",
        "Pembahasan tidak membahas penyambungan potongan; penyambungan itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Subbab A Bab 4.",
        "Memakai satu potongan lalu menyimpulkan potensial berlaku di seluruh domain berlubang.",
        S1,
    ),
    s(
        "Kasus batas: domain simpel terhubung yang dipotong titik singular",
        "Pembaca mampu memeriksa domain setelah pemotongan, lalu menyesuaikan kesimpulannya.",
        ["Domain yang berubah karena singularitas", "Kesimpulan yang hanya berlaku setempat", "Contoh bidang dengan titik terpencil"],
        "Medan dengan singularitas titik membuat domain efektifnya berlubang meski daerah soalnya tampak penuh. Kesimpulan uji harus "
        "disesuaikan dengan domain efektif itu.",
        "Pertama tandai singularitasnya, lalu tentukan domain efektifnya, kemudian uji sifat konservatifnya, misalnya bidang dengan "
        "titik terpencil.",
        "Contoh: medan dengan singularitas di titik asal tidak dapat disebut konservatif menyeluruh pada cakram satuan. Latihan: "
        "periksa cakram berjari-jari 2 yang memuat titik asal.",
        "Pembahasan tidak membahas medan dengan banyak singularitas; contoh memakai satu titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian domain.",
        "Menganggap daerah soal penuh padahal memuat titik singular medan.",
        S2,
    ),
    s(
        "Membandingkan domain bidang dan ruang",
        "Pembaca mampu membandingkan kedua domain, lalu menjelaskan perbedaan akibat lubangnya.",
        ["Lubang titik pada bidang", "Lubang garis pada ruang", "Contoh lingkaran pengeliling"],
        "Pada bidang, lubang berbentuk titik sudah cukup menggagalkan penyusutan lekukan. Pada ruang, lubang harus berbentuk garis "
        "agar lingkaran pengeliling tidak dapat menyusut.",
        "Pertama gambarkan lubangnya, lalu periksa lekukan pengelilingnya, kemudian bandingkan kedua kasus, misalnya lingkaran "
        "pengeliling.",
        "Contoh: bidang tanpa titik asal dan ruang tanpa sumbu z sama-sama memuat lekukan yang tidak dapat menyusut. Latihan: "
        "tentukan bentuk lubang pada ruang tanpa satu titik.",
        "Pembahasan tidak membahas lubang berbentuk permukaan tertutup; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A sampai C dan Subbab A Bab 4.",
        "Menganggap lubang titik pada ruang juga menggagalkan penyusutan lingkaran.",
        S3,
    ),
)
