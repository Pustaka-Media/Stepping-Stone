# -*- coding: utf-8 -*-
"""bab39_c18.py — Bab 18 Buku 39: Latihan Pembuktian: Batas dan Kekontinuan Fungsi."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan limit dan kekontinuan."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §4.2 sampai §4.5."
S3 = "MIT OpenCourseWare 18.100A, *Problem Sets*, latihan epsilon-delta."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan limit formal."

BAB = bab(
    "Latihan Pembuktian: Batas dan Kekontinuan Fungsi",
    "Bab ini melatih pembuktian limit dan kekontinuan langsung dari definisi epsilon-delta dengan pola penaksiran yang baku.",
    "Pembahasan dibatasi pada fungsi elementer dan titik berhingga. Limit di tak hingga hanya dipakai sebagai pembanding.",
    s(
        "Pola bukti limit linear",
        "Pembaca mampu membuktikan limit fungsi linear dari definisi.",
        ["Taksiran selisih", "Pemilihan delta", "Pemeriksaan"],
        "Pada fungsi linear, selisih nilai fungsi terhadap limitnya sebanding dengan jarak titiknya. Karena itu delta dapat dipilih "
        "sebesar epsilon dibagi kemiringannya.",
        "Taksir selisihnya, pilih delta yang sesuai, lalu periksa bahwa syaratnya terpenuhi untuk semua titik.",
        "Contoh: fungsi dua x ditambah satu menuju tiga di titik satu menuntut delta sebesar setengah epsilon. Latihan: buktikan "
        "limit fungsi tiga x dikurangi dua di titik dua.",
        "Pembahasan tidak membahas fungsi yang kemiringannya nol; fungsi linear tak konstan dipakai.",
        "Subbab ini melanjutkan definisi limit Bab 3 dan menjadi pola pertama.",
        "Memilih delta tanpa memeriksa bahwa taksirannya berlaku untuk semua titik di lingkungannya.",
        S1,
    ),
    s(
        "Pola bukti limit kuadratik",
        "Pembaca mampu membuktikan limit fungsi kuadratik dengan pembatasan delta lebih dahulu.",
        ["Batas delta awal", "Faktor jarak", "Pemilihan akhir"],
        "Pada fungsi kuadratik, selisihnya memuat faktor jarak dan faktor lain yang harus dibatasi. Pembatasan dilakukan dengan "
        "memilih delta lebih kecil daripada satu terlebih dahulu.",
        "Batasi delta lebih dahulu, taksir faktor lainnya, lalu pilih delta akhir yang memenuhi epsilon.",
        "Contoh: fungsi kuadrat di titik satu menuntut pembatasan delta menjadi paling besar satu agar faktornya terbatas oleh "
        "tiga. Latihan: buktikan limit fungsi kuadrat di titik dua.",
        "Pembahasan tidak membahas fungsi berderajat lebih tinggi; derajat dua dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi pola kedua.",
        "Memilih delta besar tanpa membatasi faktor lainnya sehingga taksirannya tidak berlaku.",
        S3,
    ),
    s(
        "Bukti kekontinuan di satu titik",
        "Pembaca mampu membuktikan kekontinuan fungsi di satu titik.",
        ["Definisi limit", "Nilai fungsi", "Kesimpulan"],
        "Kekontinuan di satu titik dibuktikan dengan menunjukkan bahwa limit fungsinya di titik itu sama dengan nilai fungsinya. "
        "Buktinya memakai pola limit yang sama dengan tambahan pemeriksaan nilainya.",
        "Buktikan limitnya, periksa nilai fungsinya di titik itu, lalu bandingkan keduanya.",
        "Contoh: fungsi nilai mutlak kontinu di nol meskipun tidak terdiferensiasi di sana. Latihan: buktikan kekontinuan fungsi "
        "akar di titik satu.",
        "Pembahasan tidak membahas kekontinuan seragam; kekontinuan di satu titik dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta Bab 5.",
        "Menyimpulkan kekontinuan dari adanya limit tanpa memeriksa nilai fungsinya.",
        S2,
    ),
    s(
        "Bukti ketidakkontinuan",
        "Pembaca mampu membuktikan bahwa suatu fungsi tidak kontinu di satu titik.",
        ["Penolakan definisi", "Pilihan epsilon", "Titik penyangkal"],
        "Ketidakkontinuan dibuktikan dengan menolak definisi: memilih satu epsilon yang tidak dapat dipenuhi oleh delta mana pun, "
        "lalu menunjukkan titik penyangkalnya untuk setiap delta.",
        "Pilih epsilon yang sesuai, ambil delta sebarang, tunjukkan titik penyangkalnya, lalu simpulkan ketidakkontinuannya.",
        "Contoh: fungsi tangga yang melompat di nol tidak kontinu di titik itu karena selisihnya tetap satu. Latihan: buktikan "
        "ketidakkontinuan fungsi satu per x di nol.",
        "Pembahasan tidak membahas jenis ketidakkontinuan; bukti penolakan yang dilatih.",
        "Subbab ini melanjutkan Subbab C dan penolakan definisi Bab 3.",
        "Memilih epsilon yang masih dapat dipenuhi sehingga penolakannya gagal.",
        S4,
    ),
    s(
        "Pemeriksaan bukti limit",
        "Pembaca mampu memeriksa bukti limit secara sistematis.",
        ["Epsilon sebarang", "Ketergantungan delta", "Konsistensi"],
        "Pemeriksaan bukti limit mencakup pernyataan epsilon sebarang, ketergantungan delta yang sah, dan konsistensi pemakaiannya. "
        "Ketiganya menangkap kekeliruan yang paling sering muncul.",
        "Periksa pernyataan epsilonnya, periksa ketergantungan deltanya, lalu periksa konsistensi pemakaiannya.",
        "Contoh: bukti yang memilih delta lebih besar daripada satu pada kasus kuadratik tidak sah bila tidak dibatasi lebih dahulu. "
        "Latihan: periksa bukti Latihan Subbab B dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 18 dan menyambung ke latihan turunan Bab 19.",
        "Menerima bukti dengan delta yang bergantung pada titik yang diperiksa.",
        S1,
    ),
)
