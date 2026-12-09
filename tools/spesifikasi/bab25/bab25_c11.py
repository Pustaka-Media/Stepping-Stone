# -*- coding: utf-8 -*-
"""bab25_c11.py — Bab 11 Buku 25: Curl Nol tetapi Tidak Konservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain berlubang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji yang menyesatkan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl-Free but Not Conservative*."

BAB = bab(
    "Curl Nol tetapi Tidak Konservatif pada Domain Tak Simpel",
    "Bab ini menganalisis kasus khas ketika uji curl lolos tetapi potensial tetap tidak ada.",
    "Tanpa perhitungan bilangan lilit yang formal; pengamatan dibatasi pada sirkulasi satu lingkaran pengeliling.",
    s(
        "Medan kebalikan jarak sebagai contoh utama",
        "Pembaca mampu menghitung curl dan sirkulasi, lalu menjelaskan pertentangannya.",
        ["Curl nol di luar titik asal", "Sirkulasi 2π pada lingkaran pengeliling", "Contoh ⟨−y, x, 0⟩/r²"],
        "Medan kebalikan jarak memiliki curl nol di semua titik di luar pusatnya tetapi sirkulasi 2π pada lingkaran pengeliling. "
        "Pertentangan itu menunjukkan uji curl tidak cukup pada domain berlubang.",
        "Pertama hitung curl-nya, lalu hitung sirkulasi pengeliling, kemudian bandingkan hasilnya, misalnya "
        "⟨−y, x, 0⟩/r².",
        "Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol namun sirkulasinya pada lingkaran satuan 2π. Latihan: hitung sirkulasi medan itu "
        "pada lingkaran berjari-jari 3.",
        "Pembahasan tidak membahas potensial sudut secara rinci; potensial setempatnya ada pada Subbab C.",
        "Subbab ini memakai uji curl Bab 4 dan domain berlubang Bab 5.",
        "Menyimpulkan konservatif hanya dari curl nol tanpa menghitung sirkulasi pengeliling.",
        S1,
    ),
    s(
        "Sebab kegagalan: lubang di dalam kurva",
        "Pembaca mampu menjelaskan peran lubang, lalu membedakan dua kurva pengeliling.",
        ["Lubang sebagai penghalang penyusutan", "Dua kurva yang tidak dapat disusutkan", "Contoh dua lingkaran sepusat"],
        "Kegagalan terjadi karena kurva pengeliling tidak dapat disusutkan melewati lubang. Dua lingkaran sepusat di sekitar lubang "
        "karena itu tidak dapat disamakan hasilnya dengan kurva yang tidak mengelilingi lubang.",
        "Pertama tandai lubangnya, lalu periksa letak kurvanya, kemudian tentukan sifat hasilnya, misalnya dua lingkaran sepusat.",
        "Contoh: lingkaran sepusat berjari-jari 1 dan 3 sama-sama memberi sirkulasi 2π, sedangkan lingkaran yang tidak memuat pusat "
        "memberi 0. Latihan: periksa lingkaran berpusat di (5, 0) berjari-jari 1.",
        "Pembahasan tidak membahas penyusutan kurva secara topologi; penjelasannya dibatasi gambar.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 5.",
        "Menganggap semua kurva tertutup pada domain berlubang memberi hasil sama.",
        S2,
    ),
    s(
        "Potensial setempat dan batasnya",
        "Pembaca mampu menentukan potensial setempat, lalu menyebutkan batas berlakunya.",
        ["Potensial sudut kutub", "Potongan domain yang menghindari lubang", "Contoh sudut θ"],
        "Medan kebalikan jarak memiliki potensial setempat berupa sudut kutub, tetapi fungsi itu melompat saat melewati potongan "
        "domain. Potensial itu karena itu hanya berlaku pada satu potongan.",
        "Pertama pilih potongan domainnya, lalu tentukan potensial sudutnya, kemudian tentukan selang nilainya, misalnya sudut θ.",
        "Contoh: potensial θ berlaku pada 0 ≤ θ < 2π dan melompat 2π pada potongan. Latihan: tentukan selang nilai untuk potongan "
        "yang dimulai dari −π.",
        "Pembahasan tidak membahas penyambungan potensial antarpotongan; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab B dan Subbab D Bab 5.",
        "Memakai potensial sudut sebagai fungsi menyeluruh tanpa potongan.",
        S3,
    ),
    s(
        "Pemeriksaan praktis sebelum menyimpulkan",
        "Pembaca mampu menyusun pemeriksaan, lalu memakainya pada soal baru.",
        ["Uji curl dan sirkulasi pengeliling", "Pemeriksaan letak lubang", "Contoh medan serupa"],
        "Sebelum menyimpulkan sifat konservatif, uji curl dijalankan bersama pemeriksaan sirkulasi pada satu kurva pengeliling. "
        "Kedua pemeriksaan itu menutup celah yang ditinggalkan uji curl saja.",
        "Pertama jalankan uji curl, lalu periksa sirkulasi pengelilingnya, kemudian simpulkan sifatnya, misalnya medan serupa.",
        "Contoh: medan ⟨−y, x, 0⟩/r² lolos uji curl namun sirkulasinya 2π sehingga tidak konservatif. Latihan: periksa medan "
        "⟨−y, x, 0⟩/(x² + y²).",
        "Pembahasan tidak membahas pemeriksaan untuk lubang berbentuk garis lengkung; contoh memakai lubang titik.",
        "Subbab ini memakai Subbab A sampai C dan uji curl Bab 4.",
        "Melewati pemeriksaan sirkulasi sehingga medan berlubang dianggap konservatif.",
        S1,
    ),
    s(
        "Kasus batas: medan berlubang yang tetap konservatif",
        "Pembaca mampu membedakan dua medan berlubang, lalu menjelaskan pembedanya.",
        ["Medan berlubang berpotensial", "Pembedaan melalui sirkulasi", "Contoh medan radial"],
        "Tidak semua medan pada domain berlubang bersifat tidak konservatif. Medan radial ⟨x, y⟩ tetap memiliki potensial meski "
        "domainnya berlubang, karena sirkulasi pengelilingnya nol.",
        "Pertama hitung curl-nya, lalu hitung sirkulasi pengelilingnya, kemudian bandingkan dengan medan kebalikan jarak, misalnya "
        "medan radial.",
        "Contoh: medan ⟨x, y⟩ pada lingkaran pengeliling memberi sirkulasi 0 sehingga tetap konservatif. Latihan: periksa medan "
        "⟨2x, 2y⟩ pada lingkaran yang sama.",
        "Pembahasan tidak membahas medan berlubang dengan banyak lubang; contoh memakai satu lubang titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus curl nol.",
        "Menyimpulkan tidak konservatif hanya karena domainnya berlubang.",
        S2,
    ),
)
