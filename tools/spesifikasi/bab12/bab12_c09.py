# -*- coding: utf-8 -*-
"""bab12_c09.py — Bab 9 Buku 12: Konvergensi Mutlak dan Bersyarat."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Konvergensi Mutlak dan Bersyarat",
    "Bab ini memakai nilai mutlak integran sebagai perantara ketika tandanya tidak seragam. Hasilnya memisahkan dua "
    "tingkat kekonvergenan yang kekuatannya berbeda.",
    s(
        "Nilai mutlak sebagai perantara",
        "Pembaca mampu menjelaskan mengapa nilai mutlak dipakai pada integran bertanda, lalu menuliskan integral "
        "pembandingnya.",
        [
            "Integran bertanda berubah-ubah",
            "Integral nilai mutlak sebagai pembanding",
            "Contoh ∫₁^∞ sin x/x dx",
        ],
        "Pada integran bertanda berubah, uji perbandingan tidak langsung berlaku. Nilai mutlaknya menjadikan integran "
        "tak negatif sehingga uji perbandingan dapat dipakai sebagai perantara.",
        "Pertama ambil nilai mutlak integrannya, lalu uji kekonvergenan integral itu, kemudian simpulkan, misalnya "
        "sin x/x.",
        "Contoh: ∫₁^∞ |sin x/x| dx dipakai sebagai perantara untuk menilai ∫₁^∞ sin x/x dx. Latihan: tuliskan integral "
        "nilai mutlak untuk cos x/x².",
        "Pembahasan tidak membahas pembuktian melalui uji Dirichlet; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi langkah pertama bab ini.",
        "Memakai uji perbandingan pada integran bertanda tanpa mengambil nilai mutlaknya lebih dahulu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 nilai mutlak.",
    ),
    s(
        "Konvergensi mutlak",
        "Pembaca mampu membuktikan konvergensi mutlak, lalu menyimpulkan konvergensi integral aslinya.",
        [
            "Konvergensi integral nilai mutlak",
            "Konvergensi mutlak sebagai sifat yang lebih kuat",
            "Contoh ∫₁^∞ cos x/x² dx",
        ],
        "Bila integral nilai mutlaknya konvergen, integral aslinya juga konvergen. Sifat itu disebut konvergensi mutlak "
        "dan lebih kuat daripada konvergensi biasa.",
        "Pertama uji integral nilai mutlaknya, lalu simpulkan kekonvergenan mutlak, kemudian lanjutkan ke integral asli, "
        "misalnya cos x/x².",
        "Contoh: ∫₁^∞ cos x/x² dx konvergen mutlak karena 1/x² pembanding yang konvergen. Latihan: uji "
        "∫₁^∞ sin 2x/x³ dx.",
        "Pembahasan tidak membahas bukti formal implikasinya; bukti itu memakai kriteria Cauchy.",
        "Subbab ini memakai Subbab A dan menjadi hasil utama.",
        "Menyimpulkan konvergensi mutlak dari konvergensi biasa, padahal arah implikasinya hanya satu.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 konvergensi mutlak.",
    ),
    s(
        "Konvergensi bersyarat",
        "Pembaca mampu menunjukkan integral yang konvergen tetapi tidak mutlak, lalu menyebutkan syaratnya.",
        [
            "Contoh ∫₁^∞ sin x/x dx",
            "Konvergensi tanpa konvergensi mutlak",
            "Peran ayunan tanda dalam kekonvergenan",
        ],
        "Sebagian integral konvergen hanya karena ayunan tandanya, bukan karena peluruhan mutlaknya. Integral semacam itu "
        "disebut konvergen bersyarat.",
        "Pertama tunjukkan integral nilai mutlaknya divergen, lalu tunjukkan integral aslinya konvergen, kemudian "
        "simpulkan, misalnya sin x/x.",
        "Contoh: ∫₁^∞ sin x/x dx konvergen, tetapi ∫₁^∞ |sin x/x| dx divergen. Latihan: tentukan jenis konvergensi "
        "∫₁^∞ cos x/x dx.",
        "Pembahasan tidak membahas bukti kekonvergenan bersyarat melalui uji Dirichlet; bukti itu di luar cakupan buku "
        "ini.",
        "Subbab ini memakai Subbab B dan menjadi pasangan pembedanya.",
        "Menyimpulkan divergensi integral asli dari divergensi integral nilai mutlaknya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 konvergensi bersyarat.",
    ),
    s(
        "Kekuatan implikasi yang satu arah",
        "Pembaca mampu menjelaskan arah implikasi antara dua jenis konvergensi, lalu memakainya untuk membaca kesimpulan "
        "yang sah.",
        [
            "Mutlak menghasilkan konvergensi biasa",
            "Konvergensi biasa tidak menghasilkan kemutlakan",
            "Contoh pembanding dua arah",
        ],
        "Hubungan kedua jenis konvergensi bersifat satu arah. Konvergensi mutlak menjamin konvergensi biasa, tetapi "
        "konvergensi biasa tidak menjamin kemutlakan.",
        "Pertama tentukan jenis yang sudah terbukti, lalu baca implikasinya, kemudian hindari arah yang tidak sah, "
        "misalnya sin x/x.",
        "Contoh: dari ∫|f| yang konvergen dapat disimpulkan ∫f konvergen, tetapi tidak sebaliknya. Latihan: tentukan "
        "kesimpulan sah untuk ∫₁^∞ |cos x|/x² dx.",
        "Pembahasan tidak membahas implikasi pada integral lipat; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan C dan menjadi patokan logika.",
        "Membalik arah implikasi, sehingga konvergensi biasa dipakai untuk menyimpulkan kemutlakan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 arah implikasi.",
    ),
    s(
        "Kasus batas: konvergensi yang bergantung pada titik pemecahan",
        "Pembaca mampu memeriksa apakah status integral bertanda berubah ketika titik pemecahan digeser, lalu "
        "menjelaskan sebabnya.",
        [
            "Contoh integran dengan dua kejanggalan",
            "Ketidakbergantungan pada titik pemecahan",
            "Pemeriksaan melalui dua pilihan titik",
        ],
        "Status kekonvergenan integral tak wajar tidak bergantung pada titik pemecahan yang dipilih, asalkan titik itu "
        "terletak di dalam selang dan tidak berimpit dengan kejanggalan.",
        "Pertama pilih titik pemecahan, lalu nilai kedua bagiannya, kemudian ulangi dengan titik lain dan bandingkan, "
        "misalnya integran dengan kejanggalan di dua tempat.",
        "Contoh: memecah di x = 3 atau x = 5 memberi status yang sama asalkan kedua titik itu aman. Latihan: periksa "
        "∫₁^∞ dx/x² dengan pemecahan di x = 2 dan x = 10.",
        "Pembahasan tidak membahas kebebasan pemecahan secara formal; pernyataannya diterima sebagai sifat.",
        "Subbab ini menutup Bab 9 dan menjadi peringatan bagi Bab 18.",
        "Menyimpulkan status berbeda dari dua titik pemecahan, padahal selisihnya hanya akibat kekeliruan hitung.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 titik pemecahan.",
    ),
)
