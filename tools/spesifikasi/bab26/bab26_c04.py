# -*- coding: utf-8 -*-
"""bab26_c04.py — Bab 4 Buku 26: Syarat Kewajiban Teorema."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 syarat teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 syarat berlaku."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Hypotheses of Green's Theorem*."

BAB = bab(
    "Syarat Kewajiban: Kontinuitas Medan dan Wilayah Tanpa Lubang",
    "Bab ini menetapkan syarat kontinuitas komponen medan dan kepatuhan wilayah agar teorema berlaku.",
    "Tanpa pembuktian syarat; syarat dipakai sebagai daftar periksa sebelum teorema diterapkan.",
    s(
        "Kontinuitas komponen pada wilayah tertutup",
        "Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema bila syarat gagal.",
        ["Komponen kontinu pada wilayah dan batas", "Turunan parsial yang kontinu", "Contoh medan bersuku 1/x"],
        "Teorema Green menuntut komponen medan beserta turunan parsialnya kontinu pada wilayah tertutup dan batasnya. Pelanggaran "
        "syarat itu membuat hasil teorema tidak dapat dijamin.",
        "Pertama periksa komponennya, lalu periksa turunannya, kemudian putuskan pemakaian teorema, misalnya medan bersuku 1/x.",
        "Contoh: medan ⟨1/x, 0⟩ tidak memenuhi syarat pada wilayah yang memuat x = 0. Latihan: periksa medan ⟨1/y, 0⟩ pada persegi "
        "satuan.",
        "Pembahasan tidak membahas integral tak wajar pada batas; contoh memakai wilayah yang menghindari singularitas.",
        "Subbab ini memakai Subbab A Bab 1 dan kontinuitas Buku 09 Bab 1.",
        "Menerapkan teorema meski komponen medan tidak terdefinisi di dalam wilayah.",
        S1,
    ),
    s(
        "Wilayah tanpa lubang dan batas tunggal",
        "Pembaca mampu memeriksa batas wilayah, lalu menentukan jumlah batas yang dipakai.",
        ["Batas tunggal pada wilayah tanpa lubang", "Batas ganda pada wilayah berlubang", "Contoh cakram dan cincin"],
        "Wilayah tanpa lubang memiliki satu batas sehingga teorema dapat diterapkan langsung. Wilayah berlubang memiliki batas "
        "tambahan yang harus diperhitungkan.",
        "Pertama gambar batasnya, lalu hitung jumlahnya, kemudian tentukan penanganannya, misalnya cakram dan cincin.",
        "Contoh: cakram memiliki satu batas, sedangkan cincin memiliki dua batas berorientasi berlawanan. Latihan: periksa batas "
        "wilayah berbentuk huruf C.",
        "Pembahasan tidak membahas penanganan penuh wilayah berlubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 1.",
        "Menghitung hanya batas luar pada wilayah berlubang sehingga hasilnya salah.",
        S2,
    ),
    s(
        "Batas yang halus sepotong-sepotong",
        "Pembaca mampu memeriksa kehalusan, lalu memecah batas bila perlu.",
        ["Batas halus sepotong-sepotong", "Titik sudut pada batas", "Contoh persegi dan segitiga"],
        "Teorema tetap berlaku pada batas yang halus sepotong-sepotong, asalkan titik sudutnya berhingga. Batas seperti itu dipecah "
        "pada titik sudutnya saat integral garis dihitung.",
        "Pertama tandai titik sudutnya, lalu pecah batasnya, kemudian hitung integral tiap bagian, misalnya persegi dan segitiga.",
        "Contoh: batas persegi dipecah menjadi empat segmen yang masing-masing halus. Latihan: hitung batas segitiga dengan tiga "
        "segmen.",
        "Pembahasan tidak membahas batas dengan tak berhingga titik sudut; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A dan batas bersegmen Buku 24 Bab 4.",
        "Menghitung batas bersudut sebagai satu kurva halus.",
        S3,
    ),
    s(
        "Daftar periksa sebelum memakai teorema",
        "Pembaca mampu menyusun daftar, lalu menjalankannya pada satu soal.",
        ["Syarat medan, turunan, wilayah, orientasi", "Urutan pemeriksaan", "Contoh soal lengkap"],
        "Daftar periksa memuat empat butir: kontinuitas medan, kontinuitas turunan, kepatuhan wilayah, dan orientasi batas. Keempatnya "
        "diperiksa sebelum teorema dipakai.",
        "Pertama periksa medannya, lalu wilayahnya, kemudian orientasinya, misalnya soal lengkap.",
        "Contoh: medan ⟨−y, x⟩ pada cakram memenuhi keempat butir sehingga teorema langsung dipakai. Latihan: periksa medan "
        "⟨y/x, 0⟩ pada cakram yang memuat x = 0.",
        "Pembahasan tidak membahas pemeriksaan otomatis; daftar dijalankan manual.",
        "Subbab ini memakai Subbab A sampai C dan Subbab C Bab 2.",
        "Melewati pemeriksaan orientasi sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Kasus batas: syarat yang lolos tetapi wilayah tidak terbatas",
        "Pembaca mampu mengenali wilayah tak terbatas, lalu memakai pendekatan lain.",
        ["Wilayah tak terbatas", "Batas di tak hingga", "Contoh setengah bidang"],
        "Teorema Green diturunkan untuk wilayah terbatas sehingga wilayah tak terbatas memerlukan pendekatan melalui limit. Pemakaian "
        "langsung pada wilayah tak terbatas tidak sah.",
        "Pertama periksa keterbatasan wilayahnya, lalu tentukan pendekatannya, kemudian hitung melalui limit, misalnya setengah "
        "bidang.",
        "Contoh: wilayah setengah bidang dihitung melalui limit cakram besar yang batasnya menjauh. Latihan: jelaskan langkah untuk "
        "wilayah kuadran pertama.",
        "Pembahasan tidak membahas kekonvergenan limit secara rinci; contoh memakai medan yang mengecil di jauh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian syarat.",
        "Menerapkan teorema langsung pada wilayah tak terbatas tanpa limit.",
        S2,
    ),
)
