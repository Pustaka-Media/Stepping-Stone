# -*- coding: utf-8 -*-
"""bab37_c16.py — Bab 16 Buku 37: Latihan Terpadu Formulasi dan Penyelesaian Sistem."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, latihan gabungan formulasi dan penyelesaian."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 latihan sistem."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 latihan sistem linear."
S4 = "MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan sistem dengan syarat awal."

BAB = bab(
    "Latihan Terpadu Formulasi dan Penyelesaian Sistem",
    "Bab ini menggabungkan penulisan, penyelesaian, dan pembacaan kualitatif sistem dalam satu rangkaian latihan yang saling "
    "memeriksa.",
    "Pembahasan dibatasi pada sistem dua peubah yang dapat diselesaikan dengan tangan. Soal yang menuntut perangkat lunak tidak "
    "dipakai.",
    s(
        "Alur kerja latihan sistem",
        "Pembaca mampu menjalani alur kerja latihan sistem secara berurutan.",
        ["Tulis sistem", "Selesaikan", "Baca kualitatif"],
        "Alur kerja latihan dimulai dengan menulis sistem, dilanjutkan penyelesaian kuantitatif, dan ditutup pembacaan kualitatif "
        "berupa bidang fase. Ketiga tahap itu saling memeriksa.",
        "Tulis sistemnya, tentukan penyelesaiannya, gambar bidang fasenya, lalu periksa kesesuaian keduanya.",
        "Contoh: sistem x' = y dan y' = −x diselesaikan menjadi solusi berputar dengan bidang fase berbentuk lingkaran. Latihan: "
        "kerjakan alur yang sama untuk x' = 2y dan y' = 2x.",
        "Pembahasan tidak membahas sistem berukuran lebih besar; dua peubah dipakai.",
        "Subbab ini melanjutkan seluruh bab penyelesaian dan menjadi kerangka latihan.",
        "Melewati pembacaan bidang fase sehingga kekeliruan tanda tidak terdeteksi.",
        S4,
    ),
    s(
        "Latihan akar real dan syarat awal",
        "Pembaca mampu menyelesaikan sistem dengan akar real beserta syarat awalnya.",
        ["Akar real", "Vektor karakteristik", "Dua syarat"],
        "Latihan jenis ini menuntut penentuan akar real, pencarian vektor karakteristiknya, dan penerapan dua syarat awal. "
        "Hasilnya diperiksa dengan mensubstitusikannya ke kedua persamaan.",
        "Hitung akarnya, cari vektornya, susun solusi umum, terapkan syarat awal, lalu periksa hasilnya.",
        "Contoh: matriks dengan entri 1, 2, 3, 2 memiliki akar −1 dan 4 sehingga solusinya memuat dua eksponensial. Latihan: "
        "terapkan x(0) = 1 dan y(0) = 0.",
        "Pembahasan tidak membahas akar real yang sangat berdekatan; kasus berbeda dipakai.",
        "Subbab ini melanjutkan penyelesaian Bab 10 dan Subbab A.",
        "Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya keliru.",
        S1,
    ),
    s(
        "Latihan akar kompleks",
        "Pembaca mampu menyelesaikan sistem dengan akar kompleks dan menafsirkan arah putarnya.",
        ["Nilai imajiner", "Arah putar", "Lintasan spiral atau lingkaran"],
        "Akar kompleks memberi lintasan berputar; tanda bagian realnya menentukan apakah lintasan menuju, menjauh, atau melingkari "
        "titik asal. Arah putarnya ditentukan tanda bagian imajinernya.",
        "Hitung akarnya, tentukan tanda bagian real dan imajinernya, lalu susun solusi beserta arah putarnya.",
        "Contoh: matriks dengan entri 0, 1, −1, 0 memiliki akar ±i sehingga lintasannya lingkaran berlawanan jarum jam. Latihan: "
        "tentukan arah putar untuk matriks dengan entri 0, −1, 1, 0.",
        "Pembahasan tidak membahas arah putar secara formal; pembacaan tanda dipakai.",
        "Subbab ini melanjutkan Subbab B dan akar kompleks Bab 10.",
        "Menyimpulkan arah putar dari gambar tanpa memeriksa tanda bagian imajinernya.",
        S3,
    ),
    s(
        "Latihan formulasi dari cerita",
        "Pembaca mampu menyusun sistem dari uraian cerita dan menyelesaikannya.",
        ["Penetapan besaran", "Neraca laju", "Penyelesaian"],
        "Latihan formulasi menuntut penerjemahan uraian menjadi besaran dan neraca laju sebelum penyelesaian. Kekeliruan pada "
        "tahap ini tidak dapat diperbaiki oleh penyelesaian yang benar.",
        "Tetapkan besarannya, susun neraca lajunya, tulis sistemnya, lalu selesaikan dan tafsirkan.",
        "Contoh: uraian tentang dua tangki terhubung diterjemahkan menjadi dua persamaan terkait. Latihan: susun sistem untuk "
        "uraian dua ruang yang bertukar panas.",
        "Pembahasan tidak membahas cerita yang memuat data berlebih; data yang diperlukan dipakai.",
        "Subbab ini melanjutkan formulasi Bab 3 dan Subbab A.",
        "Memulai perhitungan sebelum besarannya ditetapkan sehingga sistemnya tidak sesuai cerita.",
        S2,
    ),
    s(
        "Latihan membaca bidang fase",
        "Pembaca mampu membaca bidang fase sistem pada latihan.",
        ["Titik keseimbangan", "Arah lintasan", "Kesimpulan kualitatif"],
        "Pembacaan bidang fase menuntut penandaan titik keseimbangan, arah lintasan, dan kesimpulan tentang keberlangsungan "
        "keadaan. Pembacaan itu menjadi pemeriksaan bagi hasil kuantitatif.",
        "Tandai titik keseimbangannya, gambar arah lintasannya, lalu simpulkan keadaan yang bertahan.",
        "Contoh: bidang fase dengan satu titik menarik dan satu pelana menandakan hanya satu keadaan yang bertahan. Latihan: "
        "baca bidang fase model kompetisi Bab 13.",
        "Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.",
        "Subbab ini melanjutkan bidang fase Bab 5 sampai Bab 7 dan Subbab A.",
        "Menyimpulkan keadaan yang bertahan dari satu lintasan saja.",
        S4,
    ),
    s(
        "Memeriksa jawaban latihan",
        "Pembaca mampu memeriksa jawaban latihan sistem secara sistematis.",
        ["Substitusi ke kedua persamaan", "Pemeriksaan syarat", "Pemeriksaan jumlah konstanta"],
        "Pemeriksaan sistematis mencakup substitusi ke kedua persamaan, pemenuhan syarat awal, dan jumlah konstanta yang sesuai "
        "jumlah peubah. Ketiga hal itu menangkap sebagian besar kekeliruan.",
        "Substitusikan jawaban ke kedua persamaan, periksa syarat awalnya, hitung konstantanya, lalu telusuri bagian yang gagal.",
        "Contoh: jawaban dengan tiga konstanta pada sistem dua peubah langsung menandakan kekeliruan. Latihan: periksa jawaban "
        "Latihan Subbab B dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 16 dan menyambung ke jembatan kalkulus variasi Bab 17.",
        "Memeriksa hanya satu persamaan sehingga kekeliruan pada persamaan lain terlewat.",
        S1,
    ),
)
