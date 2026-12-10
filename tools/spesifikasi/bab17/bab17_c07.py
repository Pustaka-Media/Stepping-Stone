# -*- coding: utf-8 -*-
"""bab17_c07.py — Bab 7 Buku 17: Pendekatan Linear Permukaan dan Perkiraan Nilai."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 linearisasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 hampiran linear."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 perkiraan nilai."

BAB = bab(
    "Pendekatan Linear Permukaan dan Perkiraan Nilai",
    "Bab ini memakai bidang singgung sebagai alat memperkirakan nilai fungsi di sekitar titik kerja. Linearisasi "
    "permukaan karena itu menjadi dasar seluruh perkiraan nilai pada bab ini.",
    "Tanpa pembahasan sisa orde dua dan tanpa taksiran galat terukur; keduanya menjadi bahan Bab 14.",
    s(
        "Linearisasi permukaan di titik kerja",
        "Pembaca mampu menyusun linearisasi permukaan di satu titik kerja, lalu menuliskannya sebagai fungsi dua peubah.",
        [
            "Bentuk L(x, y) sebagai bidang singgung",
            "Titik kerja sebagai pusat linearisasi",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Linearisasi permukaan adalah fungsi linear yang berimpit dengan bidang singgung di titik kerja. Fungsinya dipakai "
        "menghitung nilai pendekatan tanpa mengevaluasi rumus aslinya.",
        "Pertama tentukan titik kerjanya, lalu hitung nilai dan kedua turunan parsialnya, kemudian susun fungsi linearnya, "
        "misalnya x² + y² di (1, 2) memberi L = 2x + 4y − 5.",
        "Contoh: f(x, y) = x² + y² di titik kerja (1, 2) memiliki linearisasi L(x, y) = 2x + 4y − 5. Latihan: susun "
        "linearisasi f(x, y) = xy di (2, 3).",
        "Pembahasan tidak membahas linearisasi pada titik dengan turunan tak hingga; titik itu dibahas pada Bab 5.",
        "Subbab ini memakai bidang singgung Bab 5 dan pendekatan linear Buku 16 Bab 7.",
        "Menuliskan linearisasi tanpa nilai fungsi, sehingga hasilnya bukan bidang singgung.",
        S1,
    ),
    s(
        "Memperkirakan nilai dengan linearisasi",
        "Pembaca mampu memperkirakan nilai fungsi dengan linearisasi, lalu membandingkannya dengan nilai sebenarnya.",
        [
            "Substitusi titik dekat ke fungsi linear",
            "Perbandingan dengan nilai sebenarnya",
            "Contoh f(x, y) = x² + y² di (1,1; 1,9)",
        ],
        "Nilai pendekatan diperoleh dengan memasukkan titik dekat ke fungsi linearisasi. Selisihnya terhadap nilai "
        "sebenarnya mengecil bila titiknya makin dekat ke titik kerja.",
        "Pertama susun linearisasinya, lalu masukkan titik dekatnya, kemudian bandingkan dengan nilai sebenarnya, misalnya "
        "x² + y² di (1,1; 1,9) memberi 4,8 dan sebenarnya 4,82.",
        "Contoh: f(x, y) = x² + y² diperkirakan bernilai 4,8 di (1,1; 1,9) dengan linearisasi, sedangkan nilai sebenarnya "
        "4,82. Latihan: perkirakan nilai xy di (2,1; 3,1) dengan linearisasi di (2, 3).",
        "Pembahasan tidak membahas pemilihan titik kerja yang paling tepat; titik kerja selalu diberikan pada soal.",
        "Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 5.",
        "Memakai linearisasi di titik kerja yang jauh dari titik perkiraan, sehingga selisihnya besar.",
        S2,
    ),
    s(
        "Membaca linearisasi sebagai perkiraan perubahan",
        "Pembaca mampu membaca linearisasi sebagai perkiraan perubahan nilai, lalu menghubungkannya dengan diferensial "
        "total.",
        [
            "Perubahan nilai sebagai jumlah dua suku",
            "Kesetaraan dengan diferensial total",
            "Contoh perubahan f(x, y) = x² + y² dari (1, 2)",
        ],
        "Perubahan nilai yang diperkirakan linearisasi sama dengan diferensial total di titik kerja. Kedua cara itu "
        "memakai turunan parsial sebagai koefisien perubahan.",
        "Pertama hitung linearisasinya, lalu kurangkan nilai di titik kerja, kemudian bandingkan dengan diferensial total, "
        "misalnya x² + y² memberi 2Δx + 4Δy.",
        "Contoh: f(x, y) = x² + y² dari (1, 2) berubah dengan perkiraan 2Δx + 4Δy, sama dengan diferensial totalnya. "
        "Latihan: tentukan perkiraan perubahan xy dari (2, 3) dengan Δx = 0,1 dan Δy = 0,1.",
        "Pembahasan tidak membahas perubahan besar; bentuk itu dibahas pada Subbab E.",
        "Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7.",
        "Menambahkan suku kuadrat pada perkiraan, padahal linearisasi hanya memuat suku linear.",
        S3,
    ),
    s(
        "Memilih titik kerja yang tepat",
        "Pembaca mampu memilih titik kerja yang membuat perhitungan mudah, lalu memeriksa ketepatan perkiraannya.",
        [
            "Titik kerja dengan nilai mudah dihitung",
            "Kedekatan titik kerja ke titik sasaran",
            "Contoh perkiraan √(4,02) lewat f(x, y) dua peubah",
        ],
        "Titik kerja dipilih agar nilainya mudah dihitung dan tetap dekat dengan titik sasaran. Kedua syarat itu menjaga "
        "perkiraan tetap sederhana sekaligus cukup tepat.",
        "Pertama tentukan titik sasaran, lalu pilih titik kerja terdekat dengan nilai mudah, kemudian susun linearisasinya, "
        "misalnya 4 sebagai titik kerja untuk 4,02.",
        "Contoh: memperkirakan nilai di (2,02; 2,98) lebih baik memakai titik kerja (2, 3) daripada (0, 0). Latihan: pilih "
        "titik kerja untuk memperkirakan nilai f(x, y) = x²y di (3,01; 1,98).",
        "Pembahasan tidak membahas pemilihan titik kerja secara optimasi; pemilihan dilakukan dengan pemeriksaan "
        "kedekatan.",
        "Subbab ini memakai Subbab B dan pemeriksaan taksiran Buku 16 Bab 14.",
        "Memilih titik kerja yang jauh agar angkanya bulat, sehingga perkiraannya menyimpang.",
        S1,
    ),
    s(
        "Kasus batas: perkiraan yang menyimpang jauh",
        "Pembaca mampu menentukan kapan perkiraan linear menyimpang jauh, lalu menjelaskan sebabnya dari kelengkungan "
        "permukaan.",
        [
            "Penyimpangan besar pada permukaan yang melengkung kuat",
            "Pengaruh jarak titik sasaran dari titik kerja",
            "Contoh f(x, y) = x² + y² dari (1, 2) ke (3, 4)",
        ],
        "Perkiraan linear menyimpang jauh bila titik sasaran berjauhan dari titik kerja atau permukaannya melengkung kuat. "
        "Pada keadaan itu nilai sebenarnya berbeda jauh dari nilai linearisasi.",
        "Pertama hitung perkiraannya, lalu hitung nilai sebenarnya, kemudian bandingkan selisihnya, misalnya x² + y² dari "
        "(1, 2) ke (3, 4) menyimpang 8.",
        "Contoh: f(x, y) = x² + y² dari titik kerja (1, 2) ke titik (3, 4) diperkirakan 17 dan sebenarnya 25, sehingga "
        "menyimpang 8. Latihan: bandingkan perkiraan dan nilai sebenarnya untuk xy dari (2, 3) ke (4, 5).",
        "Pembahasan tidak membahas batas galat terukur; batas itu menjadi bahan Bab 14.",
        "Subbab ini memakai Subbab B dan menutup rangkaian pendekatan linear.",
        "Memakai perkiraan linear untuk titik yang jauh tanpa memeriksa penyimpangannya.",
        S2,
    ),
)
