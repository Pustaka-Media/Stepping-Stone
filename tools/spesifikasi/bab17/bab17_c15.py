# -*- coding: utf-8 -*-
"""bab17_c15.py — Bab 15 Buku 17: Verifikasi Hasil dengan Pemeriksaan Dimensi dan Tanda."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 pemeriksaan hasil."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 pemeriksaan dimensi."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 pemeriksaan tanda."

BAB = bab(
    "Verifikasi Hasil dengan Pemeriksaan Dimensi dan Tanda",
    "Bab ini memeriksa hasil gradien dan bidang singgung melalui satuan, tanda, dan kekoherensian geometris. Pemeriksaan "
    "itu menangkap kekeliruan yang tidak terlihat pada angka saja.",
    "Tanpa pembahasan analisis galat terukur dan tanpa pemeriksaan dengan perangkat lunak; keduanya dibahas pada Bab 14 "
    "dan Buku 16 Bab 17.",
    s(
        "Pemeriksaan satuan gradien",
        "Pembaca mampu memeriksa satuan gradien, lalu menyimpulkan apakah hasilnya masuk akal untuk modelnya.",
        [
            "Satuan tiap komponen gradien",
            "Perbandingan satuan komponen dengan peubahnya",
            "Contoh gradien suhu pada pelat",
        ],
        "Setiap komponen gradien bersatuan satuan keluaran per satuan peubah yang bersangkutan. Satuan yang tidak sesuai "
        "menandakan kekeliruan penurunan atau penukaran komponen.",
        "Pertama tentukan satuan keluaran dan masukannya, lalu periksa tiap komponennya, kemudian simpulkan, misalnya suhu "
        "bersatuan derajat dan posisi bersatuan meter.",
        "Contoh: gradien suhu bersatuan derajat per meter, sehingga komponen (2, 4) berarti 2 derajat per meter pada arah x. "
        "Latihan: tentukan satuan gradien biaya bila biaya bersatuan ribu rupiah dan masukan bersatuan unit.",
        "Pembahasan tidak membahas konversi satuan antar sistem; seluruh besaran memakai satuan yang sama.",
        "Subbab ini memakai gradien Bab 1 dan tafsir satuan Buku 16 Bab 19.",
        "Menuliskan satuan gradien sama dengan satuan fungsi, padahal gradien adalah perbandingan.",
        S1,
    ),
    s(
        "Pemeriksaan tanda gradien",
        "Pembaca mampu memeriksa tanda tiap komponen gradien, lalu mencocokkannya dengan perilaku fungsi pada model.",
        [
            "Tanda komponen sebagai arah kenaikan",
            "Perbandingan dengan model yang diketahui",
            "Contoh biaya yang seharusnya naik terhadap kedua masukan",
        ],
        "Tanda komponen gradien harus sesuai dengan perilaku fungsi yang diketahui. Bila model biaya naik terhadap kedua "
        "masukan, kedua komponen gradiennya seharusnya positif.",
        "Pertama tentukan tanda yang diharapkan, lalu bandingkan dengan hasil hitung, kemudian telusuri bila berbeda, "
        "misalnya biaya naik memberi tanda positif.",
        "Contoh: biaya C(x, y) = 4x + 6y + 0,5xy memiliki kedua komponen gradien positif, sesuai dengan biaya yang naik "
        "terhadap kedua masukan. Latihan: periksa tanda gradien fungsi laba yang turun terhadap biaya bahan.",
        "Pembahasan tidak membahas model dengan tanda yang berubah di dalam domain; pemeriksaan dibatasi pada satu titik.",
        "Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D.",
        "Mengabaikan tanda negatif yang seharusnya ada, sehingga arah gradiennya terbalik.",
        S2,
    ),
    s(
        "Pemeriksaan geometris bidang singgung",
        "Pembaca mampu memeriksa bidang singgung secara geometris, lalu menyimpulkan apakah bidangnya benar-benar "
        "menyinggung.",
        [
            "Bidang singgung yang melalui titik singgung",
            "Kemiringan bidang yang sesuai turunan parsial",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Bidang singgung yang benar melalui titik singgung dan memiliki kemiringan yang sama dengan permukaan di dua arah "
        "utama. Kedua ciri itu cukup untuk pemeriksaan geometris.",
        "Pertama masukkan titik singgung ke persamaan bidang, lalu baca kemiringannya, kemudian bandingkan dengan turunan "
        "parsialnya, misalnya x² + y² menuntut bidang bernilai 5 di (1, 2).",
        "Contoh: bidang z = 2x + 4y − 5 bernilai 5 di (1, 2) dan bermiring 2 serta 4, sesuai turunan parsial f di titik "
        "itu. Latihan: periksa bidang singgung f(x, y) = xy di (2, 3).",
        "Pembahasan tidak membahas pemeriksaan dengan gambar tiga dimensi; pemeriksaan memakai angka dan persamaan.",
        "Subbab ini memakai bidang singgung Bab 5 dan kemiringan Bab 5 Subbab B.",
        "Memeriksa titik singgungnya saja tanpa memeriksa kemiringannya, sehingga bidang miring yang salah tetap lolos.",
        S3,
    ),
    s(
        "Pemeriksaan kekoherensian arah normal",
        "Pembaca mampu memeriksa kekoherensian arah normal dengan bidang singgung, lalu menyimpulkan apakah keduanya "
        "sesuai.",
        [
            "Normal sebagai koefisien bidang singgung",
            "Pemeriksaan perkalian titik dengan arah bidang",
            "Contoh normal (−2, −4, 1) pada z = x² + y²",
        ],
        "Vektor normal harus tegak lurus setiap arah pada bidang singgung. Pemeriksaan kekoherensian dilakukan dengan "
        "perkalian titik antara normal dan satu arah bidang.",
        "Pertama ambil satu arah pada bidang singgung, lalu kalikan titik dengan normal, kemudian periksa hasilnya nol, "
        "misalnya (−2, −4, 1) · (1, 0, 2) = 0.",
        "Contoh: normal (−2, −4, 1) pada permukaan z = x² + y² tegak lurus arah (1, 0, 2) dan (0, 1, 4) pada bidang "
        "singgungnya. Latihan: periksa normal (3, 2, −1) terhadap arah (1, 0, 3).",
        "Pembahasan tidak membahas normalisasi vektor normal; pemeriksaan hanya memerlukan hasil perkalian titik nol.",
        "Subbab ini memakai normal permukaan Bab 8 dan bidang singgung Bab 5.",
        "Memakai arah yang tidak terletak pada bidang singgung, sehingga hasilnya bukan nol tanpa ada kekeliruan.",
        S1,
    ),
    s(
        "Kasus batas: pemeriksaan yang tidak dapat dipakai",
        "Pembaca mampu menentukan keadaan ketika pemeriksaan dimensi dan tanda tidak dapat dipakai, lalu memilih "
        "pemeriksaan pengganti.",
        [
            "Model tanpa satuan yang jelas",
            "Titik dengan gradien nol yang tidak bertanda",
            "Contoh gradien nol di titik asal",
        ],
        "Pemeriksaan satuan tidak berlaku pada model tanpa satuan, dan pemeriksaan tanda tidak berlaku pada gradien nol. "
        "Dalam keadaan itu pemeriksaan diganti dengan pengecekan titik uji atau bentuk permukaan.",
        "Pertama periksa apakah modelnya bersatuan, lalu periksa apakah gradiennya nol, kemudian pilih pemeriksaan "
        "pengganti, misalnya titik uji untuk gradien nol.",
        "Contoh: pada f(x, y) = x² + y² di titik asal gradiennya nol sehingga pemeriksaan tanda tidak bermakna, dan "
        "pemeriksaan diganti dengan penampang permukaan. Latihan: pilih pemeriksaan untuk model tanpa satuan.",
        "Pembahasan tidak membahas pemeriksaan otomatis; penggantian pemeriksaan dipilih sendiri oleh pembaca.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Memaksa pemeriksaan tanda pada gradien nol, sehingga kesimpulannya tidak bermakna.",
        S2,
    ),
)
