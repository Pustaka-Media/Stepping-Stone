# -*- coding: utf-8 -*-
"""bab40_c12.py — Bab 12 Buku 40: Diskret vs Kontinu: Memilih Bentuk Model."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan model diskret dan kontinu."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pendekatan kontinu."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Discrete versus Continuous*, pemilihan bentuk model."
S4 = "Paul's Online Math Notes, *Calculus — Modeling Choice*, contoh perbandingan model."

BAB = bab(
    "Diskret vs Kontinu: Memilih Bentuk Model",
    "Bab ini menimbang kapan model diskret lebih tepat daripada model kontinu dan sebaliknya, berdasarkan sifat besaran dan "
    "pertanyaan yang diajukan.",
    "Pembahasan dibatasi pada dua bentuk model itu. Model campuran dan model dengan tunda waktu tidak dibahas.",
    s(
        "Sifat besaran dan bentuk model",
        "Pembaca mampu menentukan bentuk model dari sifat besarannya.",
        ["Besaran cacah", "Besaran malar", "Pertanyaan"],
        "Besaran cacah seperti jumlah barang lebih wajar dimodelkan diskret, sedangkan besaran malar seperti suhu dan jarak lebih "
        "wajar dimodelkan kontinu. Pertanyaan yang diajukan dapat mengubah pilihan itu.",
        "Periksa sifat besarannya, periksa pertanyaannya, lalu tentukan bentuk modelnya.",
        "Contoh: jumlah kendaraan per jam bersifat cacah, sedangkan laju alirannya dapat dimodelkan malar. Latihan: tentukan bentuk "
        "model untuk jumlah pelanggan dan untuk laju kedatangannya.",
        "Pembahasan tidak membahas pembulatan sebagai jembatan; pilihan bentuk model dipakai.",
        "Subbab ini melanjutkan model aliran Bab 11 dan menjadi gagasan utama bab.",
        "Memilih bentuk model dari kebiasaan, bukan dari sifat besarannya.",
        S3,
    ),
    s(
        "Model diskret dan beda hingga",
        "Pembaca mampu menyusun model diskret dengan beda hingga.",
        ["Selisih antar langkah", "Langkah waktu", "Perubahan"],
        "Model diskret menyatakan perubahan besaran antar langkah sebagai selisih, bukan turunan. Ukuran langkahnya menentukan "
        "ketelitian model itu.",
        "Tetapkan langkahnya, tulis selisihnya, lalu susun hubungan antar langkahnya.",
        "Contoh: tabungan yang berbunga setiap tahun dimodelkan dengan mengalikan saldo tiap langkah. Latihan: susun model diskret "
        "untuk populasi yang berubah tiap bulan.",
        "Pembahasan tidak membahas kestabilan model beda hingga; contoh sederhana dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk pertama.",
        "Memakai langkah waktu yang terlalu besar sehingga perubahannya tidak tertangkap.",
        S1,
    ),
    s(
        "Model kontinu dan pendekatan malar",
        "Pembaca mampu menyusun model kontinu dari gejala yang sebenarnya berlangkah.",
        ["Perubahan kecil", "Turunan", "Pendekatan"],
        "Gejala berlangkah dapat didekati model kontinu bila langkahnya jauh lebih kecil daripada skala waktu yang dipersoalkan. "
        "Pendekatan itu memudahkan pemakaian alat kalkulus.",
        "Periksa skala langkahnya, bandingkan dengan skala pertanyaannya, lalu tentukan apakah pendekatan malar wajar.",
        "Contoh: bunga harian pada tabungan dapat didekati model malar bila ditanyakan untuk beberapa tahun. Latihan: tentukan "
        "apakah kedatangan pelanggan per menit wajar dimodelkan malar.",
        "Pembahasan tidak membahas galat pendekatan malar secara rinci; kewajaran skala dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi bentuk kedua.",
        "Memakai pendekatan malar untuk gejala yang langkahnya sebanding skala pertanyaan.",
        S4,
    ),
    s(
        "Kriteria memilih bentuk model",
        "Pembaca mampu memakai kriteria untuk memilih bentuk model.",
        ["Sifat besaran", "Skala langkah", "Ketersediaan data"],
        "Pemilihan bentuk model mempertimbangkan sifat besarannya, skala langkahnya, dan ketersediaan datanya. Data berlangkah "
        "sering lebih mudah dipakai pada model diskret.",
        "Terapkan ketiga kriterianya, bandingkan hasilnya, lalu tetapkan bentuk model yang dipakai.",
        "Contoh: data harian yang hanya tersedia per hari lebih wajar dipakai pada model diskret. Latihan: terapkan kriteria pada "
        "data pilihan Anda.",
        "Pembahasan tidak membahas penggabungan kedua model; satu bentuk dipilih.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi keputusan.",
        "Memilih model kontinu meskipun datanya hanya tersedia per langkah besar.",
        S2,
    ),
    s(
        "Pengaruh pilihan pada kesimpulan",
        "Pembaca mampu menjelaskan pengaruh pilihan bentuk model pada kesimpulannya.",
        ["Selisih hasil", "Ketelitian", "Pernyataan hasil"],
        "Kedua bentuk model dapat memberi kesimpulan yang sedikit berbeda. Selisihnya mengecil ketika langkahnya mengecil, dan "
        "pernyataan hasil sebaiknya menyebut bentuk model yang dipakai.",
        "Hitung kedua bentuknya, bandingkan hasilnya, lalu nyatakan kesimpulan beserta bentuk modelnya.",
        "Contoh: model diskret tahunan dan model malar memberi saldo yang berbeda sedikit setelah beberapa tahun. Latihan: "
        "bandingkan kedua bentuk untuk data pilihan Anda.",
        "Pembahasan tidak membahas analisis galat bentuk model; perbandingan hasil dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke kesalahan formulasi Bab 13.",
        "Menyajikan hasil satu bentuk model tanpa menyebut bentuk yang dipakai.",
        S3,
    ),
)
