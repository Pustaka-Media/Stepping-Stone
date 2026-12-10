# -*- coding: utf-8 -*-
"""bab08_c13.py — Bab 13 Buku 08: Estimasi Nilai Akar Persamaan Nonlinear."""

from _umum import bab, s

BAB = bab(
    "Estimasi Nilai Akar Persamaan Nonlinear",
    "Bab ini memakai aproksimasi dan teorema nilai rata-rata untuk menaksir akar persamaan f(x) = 0 tanpa solusi "
    "tertutup. Pekerjaannya selalu dua lapis: menetapkan bahwa akarnya ada, lalu mendekatinya sampai ketelitian "
    "yang dinyatakan.",
    s(
        "Menetapkan keberadaan akar melalui perubahan tanda",
        "Pembaca mampu menetapkan keberadaan akar sebuah persamaan kontinu dengan memeriksa perubahan tanda pada "
        "sebuah selang.",
        [
            "Syarat keberadaan: tanda berbeda di kedua ujung selang",
            "Peran kekontinuan pada kesimpulan itu",
            "Contoh f(x) = x³ + x − 3 yang berubah tanda di [1, 2]",
        ],
        "Perubahan tanda adalah keadaan ketika nilai fungsi di kedua ujung selang berbeda tanda. Bila fungsinya "
        "kontinu, keadaan itu menjamin adanya paling sedikit satu akar di dalam selang.",
        "Pertama pilih selang, lalu hitung nilai fungsi di kedua ujungnya, kemudian periksa tandanya, misalnya "
        "x³ + x − 3 memberi f(1) = −1 dan f(2) = 7 sehingga akarnya ada di [1, 2].",
        "Contoh: f(x) = x³ + x − 3 berubah tanda pada [1, 2] dan akarnya sekitar 1,2134. Latihan: tunjukkan "
        "x³ − 2x − 5 = 0 berakar di [2, 3].",
        "Pembahasan tidak membahas teorema nilai antara secara formal; penggunaannya di sini hanya sebagai alasan "
        "keberadaan akar, dan pembuktiannya menjadi bahan Buku 39.",
        "Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan akar hanya ada satu karena tandanya berubah sekali, padahal perubahan tanda hanya menjamin "
        "paling sedikit satu akar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 keberadaan akar "
        "melalui perubahan tanda.",
    ),
    s(
        "Menaksir akar melalui hampiran linear",
        "Pembaca mampu menaksir akar persamaan dengan memakai hampiran linear di satu titik, lalu memperbaiki "
        "taksirannya.",
        [
            "Penyusunan hampiran f(x) ≈ f(x₀) + f′(x₀)(x − x₀)",
            "Penyelesaian hampiran itu untuk x sebagai taksiran akar",
            "Contoh penaksiran akar x³ + x − 3 = 0 dari x₀ = 1",
        ],
        "Penaksiran akar melalui hampiran linear adalah cara memakai garis singgung untuk mendekati titik potong "
        "sumbu x. Hasilnya berupa satu nilai yang kemudian dapat diperbaiki dengan pengulangan.",
        "Pertama pilih titik awal, lalu susun hampiran linearnya, kemudian selesaikan persamaan hampiran itu untuk "
        "x, misalnya dari x₀ = 1 diperoleh x₁ = 1 + 1/4 = 1,25.",
        "Contoh: dari x₀ = 1 pada f(x) = x³ + x − 3 diperoleh x₁ = 1,25, kemudian dari x₁ diperoleh x₂ ≈ 1,2143. "
        "Latihan: taksir akar x³ − 2x − 5 = 0 dari x₀ = 2.",
        "Pembahasan hanya memakai satu dan dua langkah perbaikan; metode Newton secara menyeluruh sudah dibahas "
        "pada Buku 05 Bab 17 dan tidak diulang.",
        "Subbab ini memakai hampiran linear Bab 2 dan menjadi bahan Subbab C.",
        "Memakai hampiran linear di titik yang jauh dari akar, sehingga taksirannya tidak membaik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 penaksiran akar dengan hampiran linear.",
    ),
    s(
        "Membatasi galat taksiran akar",
        "Pembaca mampu membatasi galat taksiran akar dengan memakai kemiringan fungsi di sekitar akar, lalu "
        "menyatakan ketelitiannya.",
        [
            "Hubungan galat akar dengan galat nilai fungsi melalui kemiringan",
            "Bentuk batas: galat akar ≈ galat nilai / kemiringan terkecil",
            "Contoh batas galat taksiran akar x³ + x − 3",
        ],
        "Galat taksiran akar adalah jarak antara taksiran dan akar sebenarnya. Besarnya berbanding terbalik dengan "
        "kemiringan fungsi di sekitar akar, sehingga fungsi yang landai memberi taksiran yang lebih kasar.",
        "Pertama hitung nilai fungsi di taksiran, lalu tentukan kemiringan terkecil di sekitar akar, kemudian bagi "
        "keduanya, misalnya galat nilai 0,02 dengan kemiringan 5,4 memberi galat akar sekitar 0,0037.",
        "Contoh: bila f(1,25) = 0,2031 dan f′ di sekitar akar sekitar 5,4, maka galat akar taksiran 1,25 sekitar "
        "0,038. Latihan: batasi galat akar taksiran dari x₀ = 2 pada x³ − 2x − 5.",
        "Pembahasan hanya memakai perbandingan sederhana; analisis galat yang lebih teliti memakai teorema nilai "
        "rata-rata pada Bab 7.",
        "Subbab ini memakai Subbab B dan menjadi bahan Subbab D.",
        "Membagi galat nilai dengan kemiringan di titik awal, padahal yang dipakai adalah kemiringan di sekitar "
        "akar.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §2.3 batas galat taksiran akar.",
    ),
    s(
        "Menyempitkan selang sampai ketelitian yang diminta",
        "Pembaca mampu menyempitkan selang akar secara bertahap sampai lebar yang diminta, lalu melaporkan hasilnya "
        "beserta selangnya.",
        [
            "Penyempitan selang dengan membagi dua berulang",
            "Pelaporan akar beserta selang yang memuatnya",
            "Contoh penyempitan untuk x³ + x − 3 = 0 sampai lebar 0,01",
        ],
        "Penyempitan selang adalah cara memperbaiki taksiran dengan memilih bagian selang yang masih berubah tanda. "
        "Lebar selang terakhir menjadi ukuran ketelitian, bukan banyaknya angka yang ditulis.",
        "Pertama pilih selang yang berubah tanda, lalu bagi dua dan pilih bagian yang tetap berubah tanda, kemudian "
        "ulangi sampai lebar yang diminta, misalnya [1,21; 1,22] memberi akar 1,213 ± 0,005.",
        "Contoh: untuk x³ + x − 3 = 0, akarnya berada di [1,213; 1,214] setelah beberapa penyempitan, sehingga dapat "
        "dilaporkan 1,2135 ± 0,0005. Latihan: sempitkan selang akar x³ − 2x − 5 sampai lebar 0,01.",
        "Pembahasan hanya memakai pembagian dua sederhana; metode lain sudah dibahas pada Buku 05 Bab 17 dan tidak "
        "diulang di sini.",
        "Subbab ini memakai Subbab A dan C dan menjadi bahan Subbab E.",
        "Melaporkan akar dengan enam angka setelah penyempitan hanya sampai lebar 0,1, sehingga angkanya melebihi "
        "ketelitian yang dicapai.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penyempitan selang akar.",
    ),
    s(
        "Kasus batas: akar ganda yang tidak mengubah tanda",
        "Pembaca mampu menunjukkan akar yang tidak mengubah tanda fungsi, lalu menjelaskan mengapa pemeriksaan "
        "perubahan tanda tidak menemukannya.",
        [
            "Contoh f(x) = (x − 2)² yang akarnya tidak mengubah tanda",
            "Pemeriksaan melalui nilai minimum fungsi dan turunannya",
            "Contoh f(x) = x³ − 3x + 2 yang berakar ganda di 1",
        ],
        "Akar ganda adalah akar yang muncul lebih dari sekali, sehingga grafiknya hanya menyentuh sumbu x tanpa "
        "melewatinya. Akibatnya pemeriksaan perubahan tanda tidak menemukan akar itu.",
        "Pertama periksa apakah fungsi dapat difaktorkan, lalu cari titik dengan nilai nol tanpa perubahan tanda, "
        "kemudian pastikan melalui turunan, misalnya (x − 2)² bernilai nol di 2 dengan turunan juga nol.",
        "Contoh: f(x) = x³ − 3x + 2 = (x − 1)²(x + 2) mempunyai akar ganda di 1, yang tidak terdeteksi dari "
        "perubahan tanda pada [−3, 3]. Latihan: temukan akar ganda pada f(x) = x⁴ − 2x² + 1.",
        "Pembahasan berhenti pada pengenalan keadaan itu; penggolongan multiplisitas secara umum sudah dibahas pada "
        "Buku 06 Bab 2 dan tidak diulang.",
        "Subbab ini menutup Bab 13 dan menjadi peringatan agar keberadaan akar tidak hanya diperiksa dari tanda.",
        "Menyimpulkan tidak ada akar karena tandanya tidak berubah, padahal akar ganda tetap ada di titik sentuh "
        "sumbu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 akar ganda dan "
        "perubahan tanda.",
    ),
)
