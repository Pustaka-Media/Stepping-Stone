# -*- coding: utf-8 -*-
"""bab40_c07.py — Bab 7 Buku 40: Verifikasi Model terhadap Data Nyata."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan kecocokan model."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan galat dan residu."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Model Validation*, residu dan ukuran galat."
S4 = "Paul's Online Math Notes, *Calculus — Applications*, contoh pemeriksaan model."

BAB = bab(
    "Verifikasi Model terhadap Data Nyata",
    "Bab ini memeriksa kesesuaian hasil model dengan data pengamatan serta mengukur deviasinya melalui residu dan ukuran galat "
    "beserta satuannya.",
    "Pembahasan dibatasi pada model dengan satu peubah penjelas dan data berukuran kecil. Penaksiran selang kepercayaan tidak "
    "dibahas.",
    s(
        "Residu dan satuannya",
        "Pembaca mampu menghitung residu beserta satuannya.",
        ["Selisih nilai", "Tanda residu", "Satuan"],
        "Residu adalah selisih antara nilai terukur dan nilai model pada titik yang sama. Residual bersatuan sama dengan besaran "
        "yang dimodelkan sehingga tandanya menunjukkan arah penyimpangan.",
        "Hitung nilai modelnya, kurangkan dari nilai terukur, lalu catat satuannya.",
        "Contoh: model dengan koefisien sekitar 2,0357 pada data (1; 2,1), (2; 3,9), dan (3; 6,2) memberi residu sekitar 0,0643; "
        "−0,1714; dan 0,0929. Latihan: hitung residu untuk data yang Anda pilih.",
        "Pembahasan tidak membahas residu ternormalisasi; residu biasa dipakai.",
        "Subbab ini melanjutkan verifikasi pada siklus Bab 1 dan menjadi ukuran pertama.",
        "Mengurangkan nilai model dari nilai terukur dengan urutan terbalik sehingga tanda residunya terbalik.",
        S3,
    ),
    s(
        "Ukuran galat gabungan",
        "Pembaca mampu menghitung ukuran galat gabungan dari semua residu.",
        ["Jumlah kuadrat", "Akar rata-rata kuadrat", "Perbandingan model"],
        "Ukuran galat gabungan yang lazim adalah jumlah kuadrat residu atau akar rata-rata kuadratnya. Keduanya membandingkan "
        "beberapa model pada data yang sama.",
        "Kuadratkan tiap residunya, jumlahkan, bagi dengan jumlah data bila perlu, lalu ambil akarnya.",
        "Contoh: tiga residu pada Subbab A memberi jumlah kuadrat sekitar 0,0421. Latihan: hitung akar rata-rata kuadratnya untuk "
        "data yang sama.",
        "Pembahasan tidak membahas pembobotan data; setiap data dianggap sama penting.",
        "Subbab ini melanjutkan Subbab A dan menjadi ukuran kedua.",
        "Menjumlahkan residu tanpa menguadratkannya sehingga tanda positif dan negatif saling meniadakan.",
        S1,
    ),
    s(
        "Pola residu dan maknanya",
        "Pembaca mampu membaca pola residu dan menyimpulkan maknanya.",
        ["Pola sistematis", "Sebaran acak", "Perbaikan model"],
        "Residu yang tersebar acak menandakan model sudah menangkap kecenderungan utama. Residu yang berpola, misalnya selalu "
        "positif di ujung, menandakan bentuk modelnya kurang tepat.",
        "Urutkan residunya menurut peubah penjelas, periksa polanya, lalu tentukan perlu tidaknya perubahan bentuk model.",
        "Contoh: residu yang berubah tanda secara teratur pada data di Subbab A menandakan bentuk linear belum memadai. Latihan: "
        "periksa pola residu untuk data pilihan Anda.",
        "Pembahasan tidak membahas uji statistik pola residu; pembacaan visual dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting.",
        "Menyimpulkan model memadai hanya karena ukuran galatnya kecil tanpa memeriksa polanya.",
        S4,
    ),
    s(
        "Membandingkan dua model",
        "Pembaca mampu membandingkan dua model pada data yang sama.",
        ["Ukuran galat", "Jumlah parameter", "Kewajaran hasil"],
        "Perbandingan model memakai ukuran galat yang sama, tetapi model dengan parameter lebih banyak tidak otomatis lebih baik. "
        "Kewajaran hasil dan jumlah parameter perlu diperhitungkan.",
        "Hitung ukuran galat kedua model, bandingkan jumlah parameternya, lalu nilai kewajaran hasilnya.",
        "Contoh: model linear dan model kuadratik dibandingkan pada data yang sama; model kuadratik hanya dipilih bila galatnya jauh "
        "lebih kecil. Latihan: bandingkan dua model pada data pilihan Anda.",
        "Pembahasan tidak membahas kriteria pemilihan model formal; perbandingan sederhana dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi keputusan model.",
        "Memilih model dengan galat terkecil meskipun hasilnya tidak wajar secara fisis.",
        S2,
    ),
    s(
        "Menyusun laporan verifikasi",
        "Pembaca mampu menyusun laporan verifikasi singkat.",
        ["Data dan model", "Ukuran galat", "Kesimpulan bersyarat"],
        "Laporan verifikasi memuat data yang dipakai, model beserta parameternya, ukuran galat, dan kesimpulan yang menyebut batas "
        "keberlakuannya. Laporan itu menjadi dasar keputusan pada langkah berikutnya.",
        "Tulis data dan modelnya, sajikan ukuran galatnya, beri tafsiran pola residunya, lalu tutup dengan kesimpulan bersyarat.",
        "Contoh: laporan menyebut model linear dengan koefisien 2,0357 dan jumlah kuadrat residu 0,0421 beserta catatan pola "
        "residunya. Latihan: susun laporan untuk model periodik Bab 6.",
        "Pembahasan tidak membahas format laporan lembaga tertentu; kerangka umum dipakai.",
        "Subbab ini menutup Bab 7 dan menyambung ke pembacaan data Bab 8.",
        "Menyajikan ukuran galat tanpa menyebut data yang dipakai sehingga hasilnya tidak dapat diperiksa.",
        S3,
    ),
)
