# -*- coding: utf-8 -*-
"""bab19_c16.py — Bab 16 Buku 19: Estimasi dan Pendekatan Integral Lipat secara Numerik (Pengantar)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 hampiran jumlah Riemann."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 hampiran dan galat awal."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian hampiran diskrit."

BAB = bab(
    "Estimasi dan Pendekatan Integral Lipat secara Numerik (Pengantar)",
    "Bab ini memperkenalkan pendekatan diskrit dua dan tiga dimensi sebagai pengantar ke Buku 33. Batas: hanya "
    "kuadratur tensor sederhana dua dan tiga dimensi dengan asumsi serta galat awal; aturan kuadratur satu dimensi "
    "milik Buku 33 Bab 6 sampai Bab 8 dan perluasan multidimensi belum mempunyai pemilik rinci sehingga tidak boleh "
    "ditagih ke Buku 33.",
    "Hanya kuadratur tensor sederhana dua dan tiga dimensi dengan asumsi serta galat awal; aturan kuadratur satu dimensi "
    "milik Buku 33 Bab 6 sampai Bab 8 dan perluasan multidimensi belum mempunyai pemilik rinci sehingga tidak boleh "
    "ditagih ke Buku 33.",
    s(
        "Hampiran titik tengah dua dimensi",
        "Pembaca mampu menghampiri integral lipat dua dengan titik tengah sel, lalu menaksir galatnya secara kasar.",
        [
            "Pembagian wilayah menjadi sel",
            "Nilai fungsi di titik tengah sel",
            "Contoh x² + y² pada persegi satuan dengan 2 × 2 sel",
        ],
        "Hampiran titik tengah dua dimensi menjumlahkan nilai fungsi di titik tengah setiap sel dikali luas selnya. "
        "Hampirannya mendekati nilai eksak ketika selnya diperkecil.",
        "Pertama bagi wilayahnya menjadi sel, lalu ambil titik tengah tiap sel, kemudian jumlahkan nilai fungsi dikali luas "
        "sel, misalnya x² + y² pada persegi satuan.",
        "Contoh: hampiran titik tengah dengan 2 × 2 sel untuk x² + y² pada persegi satuan bernilai 0,625, sedangkan nilai "
        "eksaknya 2/3 ≈ 0,667. Latihan: hitung hampiran dengan 4 × 4 sel.",
        "Pembahasan tidak menurunkan orde galat; penurunan orde menjadi bagian Buku 33.",
        "Subbab ini memakai jumlah Riemann Bab 1 dan titik tengah Buku 10 Bab 5.",
        "Mengambil titik sudut sel sebagai wakil, padahal titik tengah memberi hampiran yang lebih baik.",
        S1,
    ),
    s(
        "Hampiran tiga dimensi dan biaya hitungnya",
        "Pembaca mampu menghampiri integral lipat tiga, lalu menjelaskan pertumbuhan biaya hitungnya.",
        [
            "Pembagian kotak menjadi sel ruang",
            "Pertumbuhan jumlah sel terhadap n",
            "Contoh x + y + z pada kotak satuan dengan 2 × 2 × 2 sel",
        ],
        "Hampiran tiga dimensi memakai sel ruang dengan titik tengah masing-masing. Jumlah sel tumbuh sebanding pangkat tiga "
        "banyaknya pembagian, sehingga biaya hitungnya naik cepat.",
        "Pertama bagi kotaknya menjadi sel, lalu ambil titik tengahnya, kemudian jumlahkan nilai dikali volume sel, misalnya "
        "x + y + z pada kotak satuan.",
        "Contoh: hampiran 2 × 2 × 2 sel untuk x + y + z pada kotak satuan bernilai 1,5, sama dengan nilai eksaknya. Latihan: "
        "hitung jumlah sel bila pembagian dinaikkan menjadi 4.",
        "Pembahasan tidak membahas pemilihan jumlah sel yang optimal; pembagian dipilih dari ketelitian yang diinginkan.",
        "Subbab ini memakai Subbab A dan jumlah Riemann tiga lapis Bab 10.",
        "Menaikkan jumlah sel tanpa mempertimbangkan biaya hitung, sehingga perhitungannya tidak selesai.",
        S2,
    ),
    s(
        "Aturan trapesium dan Simpson sebagai pembanding",
        "Pembaca mampu memakai aturan satu dimensi sebagai pembanding, lalu menjelaskan batas pemakaiannya.",
        [
            "Aturan trapesium satu dimensi",
            "Aturan Simpson satu dimensi",
            "Contoh x² pada 0 ≤ x ≤ 1 dengan dua selang",
        ],
        "Aturan trapesium dan Simpson satu dimensi dipakai sebagai pembanding hasil hampiran dua dimensi. Aturan Simpson "
        "lebih teliti pada fungsi licin, tetapi menuntut jumlah selang genap.",
        "Pertama pilih aturan satu dimensi, lalu hitung hampirannya, kemudian bandingkan dengan hasil dua dimensi, misalnya "
        "x² pada 0 ≤ x ≤ 1.",
        "Contoh: aturan trapesium dengan dua selang memberi 0,375 untuk x² pada 0 ≤ x ≤ 1, sedangkan Simpson memberi 1/3 tepat. "
        "Latihan: hitung aturan trapesium dengan empat selang.",
        "Pembahasan tidak menurunkan aturan kuadratur; penurunannya ada pada Buku 33 Bab 6 sampai Bab 8.",
        "Subbab ini memakai aturan trapesium Buku 10 Bab 5 dan Subbab A.",
        "Memakai aturan Simpson dengan jumlah selang ganjil, sehingga aturannya tidak dapat diterapkan.",
        S3,
    ),
    s(
        "Asumsi yang menyertai hampiran",
        "Pembaca mampu menyebutkan asumsi hampiran, lalu menjelaskan akibat pelanggarannya.",
        [
            "Kekontinuan fungsi pada wilayah",
            "Keterbatasan perubahan fungsi di dalam sel",
            "Contoh fungsi yang berubah cepat dekat tepi",
        ],
        "Hampiran numerik mengasumsikan fungsi kontinu dan perubahannya tidak terlalu cepat di dalam satu sel. Bila asumsi "
        "itu dilanggar, hampirannya dapat menyimpang jauh meski selnya kecil.",
        "Pertama periksa kekontinuan fungsinya, lalu periksa perubahan nilainya di dalam sel, kemudian perkecil selnya bila "
        "perlu, misalnya fungsi yang berubah cepat dekat tepi.",
        "Contoh: fungsi yang naik tajam di dekat tepi memerlukan sel lebih kecil agar hampirannya mendekati nilai eksak. "
        "Latihan: periksa hampiran 1/(x + 0,01) pada persegi satuan.",
        "Pembahasan tidak membahas bukti kekonvergenan; asumsi hanya dipakai sebagai syarat pemakaian.",
        "Subbab ini memakai kekontinuan Buku 03 Bab 3 dan Subbab A.",
        "Memperkecil sel tanpa memeriksa kekontinuan, sehingga hampirannya tetap menyimpang.",
        S1,
    ),
    s(
        "Menaksir galat secara kasar",
        "Pembaca mampu menaksir galat hampiran secara kasar, lalu menentukan apakah hampirannya sudah memadai.",
        [
            "Perbandingan dua tingkat pembagian",
            "Selisih hasil sebagai taksiran galat",
            "Contoh x² + y² dengan 2 × 2 dan 4 × 4 sel",
        ],
        "Galat hampiran ditaksir dari selisih hasil dua tingkat pembagian yang berbeda. Selisih itu menjadi gambaran kasar "
        "seberapa jauh hasilnya masih bergeser.",
        "Pertama hitung hampiran dengan pembagian kasar, lalu hitung dengan pembagian lebih halus, kemudian bandingkan "
        "selisihnya, misalnya x² + y² pada 2 × 2 dan 4 × 4 sel.",
        "Contoh: hampiran 0,625 pada 2 × 2 sel dan 0,656 pada 4 × 4 sel memberi selisih 0,031 untuk x² + y² pada persegi "
        "satuan. Latihan: hitung selisih antara 4 × 4 dan 8 × 8 sel.",
        "Pembahasan tidak memberikan batas galat yang dijamin; taksiran hanya bersifat kasar.",
        "Subbab ini memakai Subbab A dan pemeriksaan hasil Bab 2.",
        "Menyimpulkan hasilnya sudah tepat karena dua tingkat pembagian memberi angka yang berdekatan.",
        S2,
    ),
    s(
        "Kasus batas: wilayah yang tidak persegi",
        "Pembaca mampu menangani wilayah tidak persegi, lalu menjelaskan perlakuan sel di tepinya.",
        [
            "Sel yang terpotong tepi wilayah",
            "Pilihan memperkecil sel atau memakai sel penuh",
            "Contoh wilayah segitiga dengan sel 2 × 2",
        ],
        "Pada wilayah tidak persegi, sebagian sel terpotong tepinya sehingga luasnya tidak penuh. Sel seperti itu dihitung "
        "dengan luas sebenarnya atau dihindari dengan memperkecil selnya.",
        "Pertama tandai sel yang terpotong, lalu hitung luas sebenarnya tiap sel, kemudian jumlahkan, misalnya segitiga "
        "0 ≤ y ≤ x ≤ 1.",
        "Contoh: wilayah segitiga 0 ≤ y ≤ x ≤ 1 dengan sel 2 × 2 memiliki dua sel penuh dan dua sel terpotong. Latihan: "
        "tentukan luas tiap sel terpotong untuk segitiga itu.",
        "Pembahasan tidak membahas metode sel adaptif; pembagian tetap seragam pada bab ini.",
        "Subbab ini memakai Subbab A sampai E dan menutup pengantar numerik.",
        "Menghitung sel terpotong sebagai sel penuh, sehingga hasilnya melebihi luas wilayahnya.",
        S3,
    ),
)
