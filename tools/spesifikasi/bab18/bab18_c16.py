# -*- coding: utf-8 -*-
"""bab18_c16.py — Bab 16 Buku 18: Kesalahan Umum Optimasi Multivariabel."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 kesalahan umum."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemeriksaan hasil."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 pemeriksaan kandidat."

BAB = bab(
    "Kesalahan Umum Optimasi Multivariabel",
    "Bab ini menghimpun kesalahan seperti mengabaikan batas domain dan lupa memeriksa kasus determinan nol.",
    "Tanpa pembahasan kesalahan pembulatan dan galat numerik; bab ini dibatasi pada kesalahan penalaran dan aljabar.",
    s(
        "Menyamakan titik kritis dengan titik optimum",
        "Pembaca mampu menjelaskan bahwa titik kritis belum tentu optimum, lalu memeriksa jenisnya dengan benar.",
        [
            "Titik kritis sebagai kandidat saja",
            "Pemeriksaan jenis dengan uji turunan kedua",
            "Contoh (0, 0) pada f(x, y) = x² − y²",
        ],
        "Titik kritis hanyalah kandidat, karena dapat berupa minimum, maksimum, atau pelana. Jenisnya harus diperiksa "
        "dengan uji turunan kedua atau perbandingan nilai.",
        "Pertama cari titik kritisnya, lalu uji jenisnya, kemudian simpulkan, misalnya (0, 0) pada x² − y² adalah pelana "
        "bukan optimum.",
        "Contoh: f(x, y) = x² − y² memiliki titik kritis (0, 0) yang berupa pelana dengan determinan Hessian −4. Latihan: "
        "uji titik kritis f(x, y) = x² + y².",
        "Pembahasan tidak membahas fungsi yang titik kritisnya membentuk kurva; seluruh contoh memiliki titik kritis terpisah.",
        "Subbab ini memakai kondisi kritis Bab 3 dan uji turunan kedua Bab 4.",
        "Melaporkan setiap titik kritis sebagai minimum karena gradiennya nol.",
        S1,
    ),
    s(
        "Menukar tanda determinan Hessian",
        "Pembaca mampu menghitung determinan Hessian dengan tanda yang benar, lalu memakai hasilnya untuk menentukan jenis.",
        [
            "Urutan turunan silang dalam determinan",
            "Tanda determinan sebagai penentu jenis",
            "Contoh f(x, y) = x² + y² + x y",
        ],
        "Determinan Hessian dihitung sebagai fxx fyy − (fxy)², dengan turunan silang dikuadratkan. Kekeliruan tanda pada "
        "suku itu membalik kesimpulan jenis titik kritisnya.",
        "Pertama hitung ketiga turunan keduanya, lalu susun determinannya, kemudian tentukan tandanya, misalnya "
        "x² + y² + x y memberi 2·2 − 1 = 3.",
        "Contoh: f(x, y) = x² + y² + x y memiliki determinan Hessian 3 sehingga titik kritisnya minimum. Latihan: hitung "
        "determinan f(x, y) = x² − y².",
        "Pembahasan tidak membahas matriks Hessian dengan suku silang yang berbeda; determinan tetap dihitung dengan rumus "
        "yang sama.",
        "Subbab ini memakai Subbab A dan Hessian Bab 4.",
        "Menjumlahkan suku silang, sehingga determinannya terlalu besar dan jenis titiknya salah.",
        S2,
    ),
    s(
        "Mengabaikan batas daerah",
        "Pembaca mampu memeriksa batas daerah, lalu memastikan optimumnya tidak hanya dicari dari titik dalam.",
        [
            "Kandidat dalam dan kandidat batas",
            "Perbandingan nilai pada keduanya",
            "Contoh f(x, y) = x + y pada cakram satuan",
        ],
        "Optimum pada daerah tertutup dapat terletak di batasnya, sehingga pemeriksaan batas tidak boleh dilewati. "
        "Perbandingan nilai pada kandidat dalam dan batas menentukan hasil akhir.",
        "Pertama cari kandidat dalamnya, lalu periksa batasnya, kemudian bandingkan nilainya, misalnya x + y pada cakram "
        "satuan tidak memiliki kandidat dalam.",
        "Contoh: f(x, y) = x + y pada cakram satuan mencapai nilai terbesar √2 di batas, bukan di titik dalam. Latihan: "
        "periksa f(x, y) = x² + y² pada cakram yang sama.",
        "Pembahasan tidak membahas batas yang terdiri atas beberapa ruas; pemeriksaan batas dilakukan satu ruas demi satu "
        "ruas.",
        "Subbab ini memakai domain tertutup Bab 6 dan ekstrem global Bab 1.",
        "Menyimpulkan optimum dari kandidat dalam saja, sehingga nilai di batasnya terlewat.",
        S3,
    ),
    s(
        "Memakai pengali tanpa memeriksa gradien kendala",
        "Pembaca mampu memeriksa gradien kendala sebelum memakai pengali, lalu menjelaskan akibat kelalaian itu.",
        [
            "Syarat gradien kendala tidak nol",
            "Kandidat yang muncul dari kendala singular",
            "Contoh kendala x² = 0",
        ],
        "Metode pengali mensyaratkan gradien kendala tidak nol di titik kandidat. Bila syarat itu dilanggar, titiknya "
        "diperiksa langsung dan hasilnya tidak boleh dilaporkan sebagai kandidat Lagrange.",
        "Pertama hitung gradien kendalanya, lalu periksa apakah nol, kemudian periksa titiknya langsung, misalnya kendala "
        "x² = 0 hanya berisi titik dengan x = 0.",
        "Contoh: kendala x² = 0 memiliki gradien nol di setiap titiknya, sehingga kandidat diperiksa langsung tanpa "
        "pengali. Latihan: periksa kendala (x − 2)² = 0.",
        "Pembahasan tidak membahas kendala singular berbentuk kurva; contoh dibatasi pada kendala yang menyusut menjadi "
        "titik.",
        "Subbab ini memakai kasus khusus Bab 11 dan pengali Bab 8.",
        "Membagi persamaan pengali dengan nol pada kendala yang gradiennya nol, sehingga penyelesaiannya hilang.",
        S1,
    ),
    s(
        "Lupa memeriksa kendala pada hasil substitusi",
        "Pembaca mampu memeriksa kendala setelah substitusi, lalu membuang hasil yang tidak memenuhinya.",
        [
            "Hasil substitusi yang melanggar kendala",
            "Pemeriksaan akhir pada persamaan kendala",
            "Contoh substitusi pada x + y = 4 dengan 0 ≤ x ≤ 4",
        ],
        "Substitusi dapat menghasilkan titik yang memenuhi fungsi sasaran tetapi melanggar kendala aslinya. Karena itu "
        "setiap hasil substitusi diperiksa kembali pada kendala.",
        "Pertama substitusikan kendalanya, lalu selesaikan fungsi satu peubahnya, kemudian periksa hasilnya pada kendala, "
        "misalnya x = 5 pada kendala 0 ≤ x ≤ 4 ditolak.",
        "Contoh: substitusi pada kendala x + y = 4 dengan 0 ≤ x ≤ 4 menolak hasil x = 5 karena di luar batas kendalanya. "
        "Latihan: periksa hasil x = −1 pada kendala yang sama.",
        "Pembahasan tidak membahas kendala berlapis; pemeriksaan dibatasi pada satu kendala dan batasnya.",
        "Subbab ini memakai substitusi Bab 7 dan batas Bab 6.",
        "Menerima hasil substitusi di luar batas kendala karena fungsinya sudah satu peubah.",
        S2,
    ),
    s(
        "Menafsirkan pengali sebagai nilai fungsi",
        "Pembaca mampu membedakan pengali dari nilai fungsi, lalu menafsirkan keduanya dengan benar.",
        [
            "Nilai fungsi pada kandidat",
            "Pengali sebagai kepekaan kendala",
            "Contoh pengali 4 dengan nilai fungsi 8",
        ],
        "Pengali menyatakan kepekaan nilai optimum terhadap kendalanya, bukan nilai fungsi pada kandidat. Kedua besaran "
        "itu memiliki satuan dan tafsir yang berbeda.",
        "Pertama hitung nilai fungsinya, lalu hitung pengalinya, kemudian tafsirkan masing-masing, misalnya nilai 8 dan "
        "pengali 4 pada masalah yang sama.",
        "Contoh: pada f(x, y) = x² + y² dengan kendala x + y = 4, nilai fungsinya 8 sedangkan pengalinya 4. Latihan: "
        "tafsirkan kedua angka itu pada masalah tersebut.",
        "Pembahasan tidak membahas tafsir satuan pengali pada masalah terapan; tafsir dibatasi pada kepekaan nilai.",
        "Subbab ini memakai tafsir pengali Bab 8 dan Bab 10.",
        "Melaporkan pengali sebagai nilai maksimum fungsi, sehingga hasil akhirnya keliru.",
        S3,
    ),
    s(
        "Menyimpulkan minimum dari satu arah saja",
        "Pembaca mampu memeriksa beberapa arah sebelum menyimpulkan minimum, lalu menjelaskan kekeliruan satu arah.",
        [
            "Pemeriksaan pada dua arah berbeda",
            "Contoh fungsi pelana yang tampak minimum",
            "Peran uji turunan kedua",
        ],
        "Kesimpulan minimum memerlukan pemeriksaan pada semua arah, bukan hanya satu arah yang dipilih. Fungsi pelana "
        "dapat tampak minimum bila hanya satu arah diperiksa.",
        "Pertama periksa arah sumbu x, lalu periksa arah sumbu y, kemudian bandingkan, misalnya x² − y² naik searah x dan "
        "turun searah y.",
        "Contoh: f(x, y) = x² − y² tampak minimum bila hanya diperiksa searah sumbu x, padahal titik asalnya pelana. "
        "Latihan: periksa f(x, y) = x² − 4y² dengan dua arah.",
        "Pembahasan tidak membahas arah miring selain arah sumbu; pemeriksaan dibatasi pada dua arah sumbu.",
        "Subbab ini memakai Subbab A sampai F dan menutup rangkaian kesalahan umum.",
        "Menyimpulkan minimum dari satu arah pemeriksaan, sehingga pelana dilaporkan sebagai minimum.",
        S1,
    ),
)
