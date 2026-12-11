# -*- coding: utf-8 -*-
"""bab40_c20.py — Bab 20 Buku 40: Latihan Aplikasi Lintas Topik: Validasi Model."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan validasi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), latihan penerapan dan pemeriksaan."
S3 = "MIT OpenCourseWare 18.01SC, *Problem Sets*, latihan validasi model."
S4 = "Paul's Online Math Notes, *Calculus — Practice Problems*, latihan terapan terpadu."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Validasi Model",
    "Bab ini menyajikan kasus yang menuntut pemilihan model dan alat kalkulus yang paling sesuai, dengan paket tugas berupa "
    "validasi melalui residu dan analisis sensitivitas beserta satuannya.",
    "Paket tugas dibatasi pada satu model dengan satu atau dua parameter. Hasil yang diserahkan berupa nilai residu, rentang "
    "sensitivitas, dan simpulan kecocokan.",
    s(
        "Menyusun paket tugas validasi",
        "Pembaca mampu menyusun paket tugas validasi model.",
        ["Data", "Model", "Keluaran yang diminta"],
        "Paket tugas validasi memuat data yang diberikan, model yang dipilih, dan keluaran yang diminta berupa residu, rentang "
        "sensitivitas, serta simpulan kecocokan.",
        "Tetapkan datanya, pilih modelnya, lalu tuliskan keluaran yang harus diserahkan.",
        "Contoh: paket tugas meminta residu, jumlah kuadrat residu, dan elastisitas pada satu parameter. Latihan: susun paket tugas "
        "untuk model aliran.",
        "Pembahasan tidak membahas paket tugas dengan banyak model; satu model dipakai.",
        "Subbab ini melanjutkan tinjauan Bab 19 dan menjadi kerangka latihan.",
        "Meminta keluaran tanpa menyebut satuannya sehingga hasilnya tidak dapat diperiksa.",
        S3,
    ),
    s(
        "Kasus lintas topik pertama: model biaya",
        "Pembaca mampu menyelesaikan kasus validasi pada model biaya.",
        ["Kalibrasi parameter", "Residu", "Kesimpulan"],
        "Kasus ini menuntut kalibrasi satu parameter dari data, perhitungan residu, dan kesimpulan kecocokan beserta batasnya.",
        "Kalibrasi parameternya, hitung residunya, lalu susun kesimpulan kecocokannya.",
        "Contoh: data (1; 2,1), (2; 3,9), dan (3; 6,2) memberi parameter 2,0357 dan jumlah kuadrat residu 0,0421. Latihan: "
        "selesaikan kasus itu dengan data (1; 3), (2; 5,9), dan (3; 9,1).",
        "Pembahasan tidak membahas model biaya bertingkat; model linear dipakai.",
        "Subbab ini melanjutkan Bab 9 dan Bab 10 serta Subbab A.",
        "Menghitung residu dengan urutan terbalik sehingga tandanya tertukar.",
        S1,
    ),
    s(
        "Kasus lintas topik kedua: model aliran",
        "Pembaca mampu menyelesaikan kasus validasi pada model aliran.",
        ["Keseimbangan", "Waktu ciri", "Sensitivitas"],
        "Kasus ini menuntut penentuan keseimbangan, waktu pendekatannya, dan sensitivitas keseimbangan terhadap laju masukan.",
        "Tentukan keseimbangannya, hitung waktu cirinya, lalu hitung sensitivitasnya terhadap masukan.",
        "Contoh: masukan 6 dengan koefisien 0,03 memberi keseimbangan 200 dan waktu ciri sekitar 33,33 jam. Latihan: kerjakan untuk "
        "masukan 10 dengan koefisien 0,04.",
        "Pembahasan tidak membahas sistem beberapa tangki; satu tangki dipakai.",
        "Subbab ini melanjutkan Bab 11 dan Bab 14 serta Subbab A.",
        "Menghitung waktu ciri sebagai koefisien keluarannya, bukan kebalikannya.",
        S4,
    ),
    s(
        "Kasus lintas topik ketiga: model periodik",
        "Pembaca mampu menyelesaikan kasus validasi pada model periodik.",
        ["Parameter dari data", "Residu pada puncak", "Kesimpulan"],
        "Kasus ini menuntut penentuan amplitudo, nilai tengah, dan periode dari data, lalu pemeriksaan residu pada beberapa titik "
        "puncak dan lembah.",
        "Tentukan parameternya, hitung nilai modelnya di titik data, lalu periksa residunya.",
        "Contoh: data dengan nilai terbesar 32 dan terkecil 24 memberi amplitudo 4 dan nilai tengah 28. Latihan: tentukan periode "
        "dari puncak pada waktu 14 dan 38.",
        "Pembahasan tidak membahas gejala dengan dua frekuensi; satu frekuensi dipakai.",
        "Subbab ini melanjutkan Bab 6 dan Bab 7 serta Subbab A.",
        "Menentukan periode dari jarak puncak ke lembah sehingga nilainya menjadi separuh.",
        S2,
    ),
    s(
        "Menyusun simpulan validasi",
        "Pembaca mampu menyusun simpulan validasi beserta satuannya.",
        ["Nilai residu", "Rentang sensitivitas", "Simpulan kecocokan"],
        "Simpulan validasi menyebut nilai residu beserta satuannya, rentang sensitivitas terhadap parameter, dan pernyataan "
        "kecocokan yang tidak melampaui data.",
        "Sajikan residunya beserta satuannya, sajikan rentang sensitivitasnya, lalu susun pernyataan kecocokannya.",
        "Contoh: residu bersatuan sama dengan besaran yang dimodelkan dan elastisitas tanpa satuan, sehingga keduanya tidak dapat "
        "dijumlahkan. Latihan: susun simpulan untuk kasus Subbab C.",
        "Pembahasan tidak membahas pengujian kecocokan formal; pernyataan bersyarat dipakai.",
        "Subbab ini menutup Bab 20 dan menyambung ke studi kasus Bab 21.",
        "Menyimpulkan model cocok tanpa menyebut rentang data yang dipakai.",
        S1,
    ),
)
