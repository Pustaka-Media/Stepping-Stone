# -*- coding: utf-8 -*-
"""bab40_c21.py — Bab 21 Buku 40: Studi Kasus Lengkap: Satu Masalah Nyata dari Awal sampai Validasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), contoh penerapan lengkap."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), studi kasus pemodelan."
S3 = "MIT OpenCourseWare 18.01SC, *Case Studies*, satu masalah dari awal sampai validasi."
S4 = "Paul's Online Math Notes, *Calculus — Case Study*, contoh pemodelan bertahap."

BAB = bab(
    "Studi Kasus Lengkap: Satu Masalah Nyata dari Awal sampai Validasi",
    "Bab ini menuntun satu masalah nyata melalui seluruh siklus pemodelan beserta iterasi perbaikannya, dari perumusan sampai "
    "validasi dan simpulan bersyarat.",
    "Pembahasan dibatasi pada satu model dengan dua parameter dan data berukuran kecil. Perbandingan beberapa rancangan tidak "
    "dibahas.",
    s(
        "Merumuskan masalah dan mengumpulkan data",
        "Pembaca mampu merumuskan masalah studi kasus beserta datanya.",
        ["Pertanyaan tegas", "Data tersedia", "Batasan"],
        "Perumusan dimulai dengan pertanyaan yang tegas, dilanjutkan pengumpulan data yang tersedia, dan ditutup penetapan batasan "
        "seperti selang data dan ketelitiannya.",
        "Tulis pertanyaannya, daftar datanya, lalu tetapkan batasannya.",
        "Contoh: pertanyaan tentang biaya per satuan pada pemakaian hingga tiga ratus satuan dengan data biaya pada tiga titik. "
        "Latihan: rumuskan pertanyaan untuk masalah antrean layanan.",
        "Pembahasan tidak membahas pengumpulan data lapangan; data yang diberikan dipakai.",
        "Subbab ini melanjutkan siklus Bab 1 dan menjadi langkah pertama studi kasus.",
        "Merumuskan pertanyaan yang lebih luas daripada data yang tersedia.",
        S3,
    ),
    s(
        "Menyusun model awal",
        "Pembaca mampu menyusun model awal beserta asumsinya.",
        ["Pemilihan bentuk", "Parameter", "Asumsi tertulis"],
        "Model awal dipilih sesederhana mungkin yang masih dapat menjawab pertanyaannya, dengan parameter yang dapat dikalibrasi "
        "dan asumsi yang tertulis.",
        "Pilih bentuk modelnya, tetapkan parameternya, lalu tulis asumsinya.",
        "Contoh: model biaya linear dengan biaya tetap dan tarif per satuan dipilih untuk data biaya tiga titik. Latihan: susun "
        "model awal untuk masalah antrean.",
        "Pembahasan tidak membahas model dengan banyak parameter; model dua parameter dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah kedua.",
        "Memilih model rumit sejak awal sehingga parameternya tidak dapat dikalibrasi dari data yang ada.",
        S1,
    ),
    s(
        "Mengkalibrasi dan memverifikasi",
        "Pembaca mampu mengkalibrasi model dan memverifikasinya terhadap data.",
        ["Kalibrasi parameter", "Residu", "Ukuran galat"],
        "Kalibrasi menentukan parameter dari data, sedangkan verifikasi memeriksa residu dan ukuran galat gabungannya. Keduanya "
        "menghasilkan angka yang dilaporkan beserta satuannya.",
        "Kalibrasi parameternya, hitung residunya, lalu hitung ukuran galat gabungannya.",
        "Contoh: parameter 2,0357 memberi residu 0,0643; −0,1714; dan 0,0929 dengan jumlah kuadrat sekitar 0,0421. Latihan: "
        "verifikasi model yang Anda susun pada Subbab B.",
        "Pembahasan tidak membahas penaksiran selang; nilai tunggal dipakai.",
        "Subbab ini melanjutkan Subbab B dan verifikasi Bab 7.",
        "Melaporkan parameter tanpa melaporkan ukuran galatnya.",
        S4,
    ),
    s(
        "Mengiterasi perbaikan",
        "Pembaca mampu mengiterasi perbaikan berdasarkan pola residu.",
        ["Pola residu", "Satu perubahan", "Perbandingan versi"],
        "Iterasi perbaikan dimulai dari pembacaan pola residu, dilanjutkan perubahan satu asumsi, dan ditutup perbandingan ukuran "
        "galat antarversi.",
        "Baca pola residunya, ubah satu asumsi, hitung ulang galatnya, lalu bandingkan dengan versi sebelumnya.",
        "Contoh: residu yang berubah tanda secara teratur menandakan perlunya bentuk yang lebih lentur daripada garis lurus. "
        "Latihan: catat satu iterasi perbaikan untuk model Anda.",
        "Pembahasan tidak membahas perbaikan otomatis; perubahan manual satu per satu dipakai.",
        "Subbab ini melanjutkan Subbab C dan iterasi Bab 15.",
        "Mengubah parameter dan bentuk model sekaligus sehingga penyebab perbaikan tidak diketahui.",
        S3,
    ),
    s(
        "Menyusun simpulan validasi akhir",
        "Pembaca mampu menyusun simpulan validasi akhir studi kasus.",
        ["Kecocokan terukur", "Sensitivitas", "Simpulan bersyarat"],
        "Simpulan akhir menyebut kecocokan yang terukur, sensitivitas hasil terhadap parameter, dan pernyataan yang dibatasi pada "
        "selang datanya. Simpulan itu menjadi keluaran studi kasus.",
        "Sajikan ukuran kecocokannya, sajikan sensitivitasnya, lalu susun simpulan bersyarat beserta batasnya.",
        "Contoh: model dengan jumlah kuadrat residu 0,0421 pada tiga titik hanya dapat disimpulkan cocok pada selang satu sampai "
        "tiga satuan. Latihan: susun simpulan akhir untuk model Anda.",
        "Pembahasan tidak membahas penerapan simpulan pada keputusan organisasi; simpulan teknis dipakai.",
        "Subbab ini menutup Bab 21 dan seluruh Buku 40.",
        "Menyusun simpulan untuk selang yang lebih lebar daripada data yang dipakai.",
        S1,
    ),
)
