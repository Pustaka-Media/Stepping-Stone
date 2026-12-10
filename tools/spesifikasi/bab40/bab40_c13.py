# -*- coding: utf-8 -*-
"""bab40_c13.py — Bab 13 Buku 40: Kesalahan Umum dalam Memformulasikan Model."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan kesalahan pemodelan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan asumsi model."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Common Modeling Errors*, kekeliruan formulasi."
S4 = "Paul's Online Math Notes, *Calculus — Modeling Pitfalls*, contoh kesalahan model."

BAB = bab(
    "Kesalahan Umum dalam Memformulasikan Model",
    "Bab ini menghimpun kesalahan yang paling sering muncul saat memformulasikan model, mulai dari peubah yang terlewat sampai "
    "asumsi yang bertentangan dan skala yang salah.",
    "Pembahasan dibatasi pada kekeliruan formulasi. Kekeliruan perhitungan setelah model tersusun tidak dibahas.",
    s(
        "Peubah yang terlewat",
        "Pembaca mampu mengenali kekeliruan karena peubah yang terlewat.",
        ["Pengaruh nyata", "Ketiadaan peubah", "Pemeriksaan"],
        "Kekeliruan lazim adalah meninggalkan peubah yang berpengaruh nyata sehingga model tidak dapat menjelaskan penyimpangan "
        "data. Peubah yang terlewat biasanya muncul sebagai pola residu.",
        "Periksa residunya, cari peubah yang mungkin menjelaskan polanya, lalu lengkapi modelnya.",
        "Contoh: residu yang selalu positif pada suhu tinggi menandakan pengaruh suhu belum masuk model. Latihan: sebutkan peubah "
        "yang mungkin terlewat pada model biaya perjalanan.",
        "Pembahasan tidak membahas pemilihan peubah secara statistik; pemeriksaan residu dipakai.",
        "Subbab ini melanjutkan verifikasi Bab 7 dan kesalahan pertama.",
        "Menambahkan peubah tanpa dasar sehingga modelnya menjadi tidak dapat diperiksa.",
        S3,
    ),
    s(
        "Asumsi yang bertentangan",
        "Pembaca mampu mengenali asumsi yang saling bertentangan.",
        ["Dua asumsi", "Pertentangan", "Perbaikan"],
        "Dua asumsi dapat bertentangan bila keduanya menuntut hal yang berlawanan, misalnya volume tetap sekaligus laju masuk yang "
        "berubah-ubah tanpa pengaturan. Pertentangan semacam itu membuat model tidak dapat diselesaikan secara wajar.",
        "Daftar asumsinya, bandingkan satu per satu, lalu perbaiki asumsi yang bertentangan.",
        "Contoh: mengandaikan pencampuran sempurna sekaligus aliran yang tidak bercampur merupakan pertentangan. Latihan: periksa "
        "dua asumsi pada model pilihan Anda.",
        "Pembahasan tidak membahas pemeriksaan asumsi secara formal; perbandingan berpasangan dipakai.",
        "Subbab ini melanjutkan penulisan asumsi Bab 2 dan menjadi kesalahan kedua.",
        "Menyimpan dua asumsi bertentangan karena masing-masing tampak wajar sendiri-sendiri.",
        S1,
    ),
    s(
        "Skala yang salah",
        "Pembaca mampu mengenali kekeliruan pemilihan skala.",
        ["Satuan berbeda", "Orde besaran", "Akibat hasil"],
        "Kekeliruan skala muncul ketika satuan berbeda dicampur atau pengaruh kecil dibuang pada skala yang justru menjadikannya "
        "penting. Akibatnya hasil model menyimpang jauh tanpa tanda yang jelas.",
        "Periksa satuan tiap besaran, bandingkan ordenya, lalu sesuaikan skalanya.",
        "Contoh: memakai jam dan detik dalam satu persamaan tanpa pengubahan membuat laju alirannya salah seribu kali. Latihan: "
        "periksa satuan pada model yang Anda susun.",
        "Pembahasan tidak membahas analisis dimensi lanjut; konsistensi satuan dipakai.",
        "Subbab ini melanjutkan Subbab B dan Bab 2 serta menjadi kesalahan ketiga.",
        "Membuang pengaruh yang kecil pada skala laboratorium padahal penting pada skala lapangan.",
        S2,
    ),
    s(
        "Kesalahan penafsiran hasil",
        "Pembaca mampu menghindari kesalahan penafsiran hasil model.",
        ["Nilai model", "Batas keberlakuan", "Pernyataan"],
        "Kesalahan penafsiran muncul ketika nilai model dianggap berlaku di luar batasnya atau ketika angka yang belum tentu "
        "bermakna ditafsirkan secara berlebihan. Penafsiran harus menyebut batas dan ketelitiannya.",
        "Periksa batas modelnya, periksa ketelitian angkanya, lalu susun pernyataan yang sesuai.",
        "Contoh: nilai model pada jumlah produksi jauh di luar data tidak dapat ditafsirkan sebagai perkiraan yang sah. Latihan: "
        "perbaiki satu pernyataan tafsiran pada laporan Anda.",
        "Pembahasan tidak membahas penafsiran ekonomi atau fisis secara khusus; batas dan ketelitian dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi kesalahan keempat.",
        "Menyimpulkan nilai masa depan dari model yang hanya cocok pada data masa lalu yang pendek.",
        S4,
    ),
    s(
        "Daftar periksa formulasi",
        "Pembaca mampu memakai daftar periksa sebelum model dipakai.",
        ["Peubah lengkap", "Asumsi konsisten", "Satuan dan skala"],
        "Daftar periksa memuat kelengkapan peubah, konsistensi asumsi, serta kesesuaian satuan dan skala. Ketiga butir itu "
        "menangkap sebagian besar kekeliruan formulasi sebelum perhitungan dimulai.",
        "Periksa ketiga butirnya secara berurutan, perbaiki yang gagal, lalu lanjutkan ke perhitungan.",
        "Contoh: model yang lulus daftar periksa ini masih dapat gagal di verifikasi data, tetapi tidak lagi gagal karena "
        "formulasi. Latihan: terapkan daftar ini pada model Bab 11.",
        "Pembahasan tidak membahas pemeriksaan otomatis; daftar periksa manual dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke analisis sensitivitas Bab 14.",
        "Melewati daftar periksa karena perhitungannya sudah terlihat berjalan.",
        S3,
    ),
)
