# -*- coding: utf-8 -*-
"""bab40_c08.py — Bab 8 Buku 40: Membaca Data: Kesalahan Pengukuran dan Kecenderungan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan ketelitian data."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan galat pengukuran."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Data and Error*, galat mutlak dan relatif."
S4 = "Paul's Online Math Notes, *Calculus — Data Analysis*, kecenderungan data."

BAB = bab(
    "Membaca Data: Kesalahan Pengukuran dan Kecenderungan",
    "Bab ini menganalisis kesalahan baca dan kecenderungan data sebelum model disusun atau dinilai, sehingga galat pengukuran "
    "tidak tertukar dengan kekeliruan model.",
    "Pembahasan dibatasi pada galat acak dan galat sistematis sederhana. Perambatan galat melalui hitungan rumit tidak dibahas.",
    s(
        "Galat mutlak dan galat relatif",
        "Pembaca mampu membedakan galat mutlak dari galat relatif.",
        ["Selisih nilai", "Perbandingan terhadap nilai", "Pemakaian"],
        "Galat mutlak adalah selisih nilai terukur dan nilai sebenarnya, sedangkan galat relatif adalah galat mutlak dibagi nilai "
        "sebenarnya. Galat relatif memudahkan perbandingan antarbesaran berbeda skala.",
        "Tentukan galat mutlaknya, bagi dengan nilai sebenarnya, lalu nyatakan hasilnya dalam persen bila perlu.",
        "Contoh: pengukuran 19,8 untuk nilai sebenarnya 20 memberi galat mutlak 0,2 dan galat relatif 1 persen. Latihan: hitung "
        "kedua galat untuk pengukuran 4,9 pada nilai sebenarnya 5.",
        "Pembahasan tidak membahas galat pengukuran bersatuan majemuk; besaran tunggal dipakai.",
        "Subbab ini melanjutkan verifikasi Bab 7 dan menjadi ukuran pertama bab.",
        "Membagi galat dengan nilai terukur, bukan nilai sebenarnya, sehingga galat relatifnya sedikit berbeda.",
        S3,
    ),
    s(
        "Galat acak dan sistematis",
        "Pembaca mampu membedakan galat acak dari galat sistematis.",
        ["Sebaran dua arah", "Penyimpangan satu arah", "Penanganan"],
        "Galat acak tersebar di kedua arah dan dapat dikurangi dengan pengukuran berulang, sedangkan galat sistematis menyimpang "
        "satu arah dan tidak hilang dengan pengulangan. Keduanya menuntut penanganan berbeda.",
        "Periksa arah penyimpangan datanya, tentukan jenis galatnya, lalu tentukan cara penanganannya.",
        "Contoh: alat yang belum dikalibrasi memberi galat sistematis sehingga semua bacaan terlalu tinggi 0,2. Latihan: tentukan "
        "jenis galat pada data yang semua bacaannya terlalu rendah.",
        "Pembahasan tidak membahas kalibrasi alat secara rinci; pembedaan jenis galat dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi pembeda penting.",
        "Menganggap galat sistematis hilang dengan pengukuran berulang.",
        S1,
    ),
    s(
        "Rata-rata dan sebaran data",
        "Pembaca mampu menghitung rata-rata dan sebaran data sederhana.",
        ["Rata-rata", "Simpangan", "Sebaran"],
        "Rata-rata memberi nilai wakil, sedangkan sebaran menunjukkan tingkat ketidakpastian datanya. Data dengan rata-rata sama "
        "dapat memiliki sebaran yang sangat berbeda.",
        "Hitung rata-ratanya, hitung simpangan tiap data, lalu ringkas sebarannya.",
        "Contoh: data 2,1; 3,9; dan 6,2 memiliki rata-rata sekitar 4,0667 dengan simpangan baku sekitar 2,0551. Latihan: hitung "
        "rata-rata dan sebaran untuk tiga data pilihan Anda.",
        "Pembahasan tidak membahas sebaran berbobot; data tanpa bobot dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi ringkasan data.",
        "Memakai rata-rata sebagai satu-satunya gambaran data sehingga sebarannya terlewat.",
        S4,
    ),
    s(
        "Membaca kecenderungan",
        "Pembaca mampu membaca kecenderungan data secara wajar.",
        ["Arah kecenderungan", "Titik menyimpang", "Kehati-hatian"],
        "Kecenderungan data dibaca dari arah perubahan nilai antar titik, dengan memperhatikan titik yang menyimpang jauh. Titik "
        "semacam itu perlu diperiksa sebelum dipakai menyusun model.",
        "Urutkan datanya, tentukan arah kecenderungannya, lalu periksa titik yang menyimpang jauh.",
        "Contoh: data yang naik dari 2,1 ke 6,2 menunjukkan kecenderungan naik dengan laju sekitar dua per satuan. Latihan: baca "
        "kecenderungan pada data pilihan Anda.",
        "Pembahasan tidak membahas penghalusan data; pembacaan langsung dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi langkah sebelum pemodelan.",
        "Menyimpulkan kecenderungan dari dua titik yang kebetulan berdekatan.",
        S2,
    ),
    s(
        "Pengaruh galat pada kesimpulan model",
        "Pembaca mampu menjelaskan pengaruh galat data pada kesimpulan model.",
        ["Ketelitian parameter", "Ketelitian kesimpulan", "Pernyataan hasil"],
        "Galat data membatasi ketelitian parameter model dan karenanya membatasi ketelitian kesimpulan. Kesimpulan yang lebih teliti "
        "daripada datanya tidak dapat dipertanggungjawabkan.",
        "Taksir galat datanya, telusuri pengaruhnya pada parameternya, lalu sesuaikan ketelitian pernyataan hasil.",
        "Contoh: data dengan galat satu persen tidak mendukung kesimpulan parameter sampai empat angka. Latihan: tentukan jumlah "
        "angka yang wajar untuk data pilihan Anda.",
        "Pembahasan tidak membahas perambatan galat secara formal; penyesuaian ketelitian dipakai.",
        "Subbab ini menutup Bab 8 dan menyambung ke kalibrasi parameter Bab 9.",
        "Menyajikan parameter sampai banyak angka meskipun datanya hanya dua angka.",
        S1,
    ),
)
