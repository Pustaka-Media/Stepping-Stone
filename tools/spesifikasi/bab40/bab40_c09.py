# -*- coding: utf-8 -*-
"""bab40_c09.py — Bab 9 Buku 40: Kalibrasi Parameter dari Data."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan pencocokan parameter."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penaksiran parameter."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Parameter Estimation*, kuadrat terkecil satu parameter."
S4 = "Paul's Online Math Notes, *Calculus — Least Squares*, gagasan kuadrat terkecil."

BAB = bab(
    "Kalibrasi Parameter dari Data",
    "Bab ini menentukan nilai parameter model agar paling mewakili kumpulan data yang tersedia, dengan metode yang dibatasi pada "
    "kuadrat terkecil satu parameter.",
    "Pembahasan dibatasi pada satu parameter dengan hubungan linear terhadap parameter itu. Kalibrasi beberapa parameter sekaligus "
    "tidak dibahas.",
    s(
        "Gagasan kuadrat terkecil",
        "Pembaca mampu menjelaskan gagasan kuadrat terkecil untuk satu parameter.",
        ["Jumlah kuadrat residu", "Pemilihan parameter", "Alasan pengkuadratan"],
        "Kuadrat terkecil memilih nilai parameter yang membuat jumlah kuadrat residu sekecil mungkin. Pengkuadratan mencegah residu "
        "positif dan negatif saling meniadakan.",
        "Tulis residunya, susun jumlah kuadratnya, lalu tentukan parameter yang meminimumkannya.",
        "Contoh: model dengan satu parameter pada tiga data memberi jumlah kuadrat residu yang dapat dihitung untuk tiap nilai "
        "parameter. Latihan: hitung jumlah kuadrat residu untuk parameter 2 dan 2,1.",
        "Pembahasan tidak membahas sifat statistik penaksir; pemakaian praktisnya yang dilatih.",
        "Subbab ini melanjutkan pembacaan data Bab 8 dan menjadi gagasan utama bab.",
        "Menjumlahkan residu tanpa pengkuadratan sehingga tandanya saling meniadakan.",
        S4,
    ),
    s(
        "Rumus parameter untuk hubungan linear",
        "Pembaca mampu menurunkan rumus parameter untuk hubungan yang linear terhadap parameternya.",
        ["Turunan jumlah kuadrat", "Turunan nol", "Rumus hasil"],
        "Bila model linear terhadap parameternya, jumlah kuadrat residu merupakan fungsi kuadrat parameter itu. Turunannya nol "
        "memberi rumus parameter berupa nisbah jumlah hasil kali terhadap jumlah kuadrat peubah penjelasnya.",
        "Susun jumlah kuadrat residunya, turunkan terhadap parameternya, samakan dengan nol, lalu selesaikan.",
        "Contoh: data (1; 2,1), (2; 3,9), dan (3; 6,2) memberi parameter sekitar 2,0357. Latihan: hitung parameter untuk data "
        "(1; 3), (2; 5,9), dan (3; 9,1).",
        "Pembahasan tidak membahas model tak linear terhadap parameter; bentuk linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil utama.",
        "Menurunkan jumlah kuadrat terhadap peubah penjelas, bukan terhadap parameternya.",
        S3,
    ),
    s(
        "Memeriksa hasil kalibrasi",
        "Pembaca mampu memeriksa hasil kalibrasi dengan residu dan ukuran galat.",
        ["Residu kecil", "Tanda seimbang", "Perbandingan"],
        "Hasil kalibrasi diperiksa dari kecilnya residu dan keseimbangan tandanya. Jumlah residu yang mendekati nol menandakan "
        "parameter tidak bias ke satu arah.",
        "Hitung residunya, periksa tandanya, hitung jumlah kuadratnya, lalu bandingkan dengan nilai parameter lain.",
        "Contoh: parameter 2,0357 memberi residu 0,0643; −0,1714; dan 0,0929 yang jumlahnya mendekati nol. Latihan: periksa "
        "kalibrasi pada Subbab B.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini melanjutkan Subbab B dan verifikasi Bab 7.",
        "Menerima parameter hanya karena residunya kecil tanpa memeriksa sebaran tandanya.",
        S1,
    ),
    s(
        "Kalibrasi model dengan parameter bermakna",
        "Pembaca mampu menafsirkan parameter hasil kalibrasi secara bermakna.",
        ["Satuan parameter", "Tafsiran fisis", "Kewajaran"],
        "Parameter hasil kalibrasi harus memiliki satuan dan tafsiran yang wajar bagi modelnya. Nilai yang tidak wajar menandakan "
        "bentuk model atau satuannya keliru.",
        "Periksa satuan parameternya, tafsirkan maknanya, lalu nilai apakah nilainya wajar bagi persoalannya.",
        "Contoh: parameter 2,0357 pada model biaya berarti tarif sekitar 2,04 per satuan, wajar bila tarif tercatat 2. Latihan: "
        "tafsirkan parameter yang Anda peroleh pada Subbab B.",
        "Pembahasan tidak membahas pembandingan dengan tarif resmi; kewajaran nilai dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran.",
        "Menerima parameter bernilai negatif pada besaran yang seharusnya positif.",
        S2,
    ),
    s(
        "Batas metode satu parameter",
        "Pembaca mampu menyebutkan batas kalibrasi dengan satu parameter.",
        ["Bentuk model diandaikan", "Parameter lain tetap", "Galat data"],
        "Kalibrasi satu parameter mengandaikan bentuk modelnya sudah tepat dan parameter lain tetap. Bila bentuknya keliru, "
        "kalibrasi hanya memberi nilai terbaik di dalam bentuk yang salah itu.",
        "Periksa bentuk modelnya, periksa parameter lain yang dianggap tetap, lalu catat batas kesimpulannya.",
        "Contoh: model linear yang dikalibrasi pada data melengkung tetap memberi residu berpola. Latihan: sebutkan dua keadaan yang "
        "membuat kalibrasi satu parameter tidak memadai.",
        "Pembahasan tidak membahas kalibrasi beberapa parameter; batasnya yang ditandai.",
        "Subbab ini menutup Bab 9 dan menyambung ke model ekonomi Bab 10.",
        "Menyimpulkan bentuk model sudah tepat hanya karena satu parameternya terkalibrasi baik.",
        S3,
    ),
)
