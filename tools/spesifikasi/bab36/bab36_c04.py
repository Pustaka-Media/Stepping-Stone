# -*- coding: utf-8 -*-
"""bab36_c04.py — Bab 4 Buku 36: Karakteristik Orde Tiga ke Atas dan Osilasi yang Dibangkitkannya."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Higher Order Homogeneous*, akar real dan kompleks pada orde tinggi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 perluasan ke orde tiga."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan orde lebih tinggi."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Higher Order ODEs*, akar berulang dan pasangan kompleks pada orde tinggi."

BAB = bab(
    "Karakteristik Orde Tiga ke Atas dan Osilasi yang Dibangkitkannya",
    "Bab ini memperluas cara kerja persamaan karakteristik ke orde tiga dan lebih, termasuk akar berulang dan pasangan "
    "kompleks yang muncul bersamaan.",
    "Pembahasan dibatasi pada koefisien tetap yang polinomialnya dapat difaktorkan dengan tangan. Polinomial berderajat tinggi "
    "yang menuntut metode numerik tidak dibahas.",
    s(
        "Menurunkan polinomial derajat tiga",
        "Pembaca mampu menurunkan polinomial karakteristik orde tiga dan memfaktorkannya.",
        ["Derajat tiga", "Pemfaktoran bertahap", "Akar pertama"],
        "Polinomial orde tiga diturunkan dengan cara yang sama seperti orde dua. Pemfaktoran dimulai dengan menebak satu akar "
        "bulat, lalu membagi untuk memperoleh faktor kuadrat sisanya.",
        "Turunkan polinomialnya, tebak satu akar bulat, bagi polinomialnya, lalu faktorkan sisa kuadratnya.",
        "Contoh: r³ − 6r² + 11r − 6 = 0 memiliki akar 1, 2, dan 3. Latihan: faktorkan r³ − r = 0.",
        "Pembahasan tidak membahas rumus akar kubik; pemfaktoran dengan akar bulat dipakai.",
        "Subbab ini melanjutkan akar real Bab 2 dan menjadi perluasan orde.",
        "Menebak akar tanpa memeriksanya sehingga pemfaktoran berikutnya gagal.",
        S1,
    ),
    s(
        "Kombinasi akar real dan berulang",
        "Pembaca mampu menyusun solusi ketika akar orde tinggi bercampur real dan berulang.",
        ["Akar real berbeda", "Akar berulang", "Faktor t berpangkat"],
        "Setiap akar real berbeda menyumbang satu eksponensial, sedangkan akar real berulang berpangkat m menyumbang "
        "eksponensial yang dikalikan polinomial derajat m − 1 dalam t.",
        "Kelompokkan akar menurut nilainya, hitung pangkat kebersamaannya, lalu susun suku sesuai pangkat itu.",
        "Contoh: akar 2 berulang dua kali menyumbang (c₁ + c₂t)e^{2t}. Latihan: susun suku untuk akar −1 berulang tiga kali.",
        "Pembahasan tidak membahas akar berulang berpangkat sangat tinggi; contoh dibatasi sampai pangkat tiga.",
        "Subbab ini melanjutkan Subbab A dan akar berulang Bab 2.",
        "Menuliskan satu suku untuk akar berulang sehingga jumlah konstantanya kurang.",
        S4,
    ),
    s(
        "Pasangan kompleks pada orde tinggi",
        "Pembaca mampu menangani pasangan akar kompleks yang muncul pada orde tinggi.",
        ["Pasangan konjugat", "Suku kosinus dan sinus", "Beberapa pasangan"],
        "Setiap pasangan akar kompleks menyumbang suku kosinus dan sinus dengan amplitudo eksponensial. Bila ada dua pasangan "
        "berbeda, muncul dua frekuensi sekaligus sehingga solusinya merupakan jumlah dua osilasi.",
        "Cari pasangan kompleksnya, susun suku osilasinya, lalu jumlahkan bila ada lebih dari satu pasangan.",
        "Contoh: akar ±2i dan ±3i memberi solusi dengan osilasi berfrekuensi 2 dan 3. Latihan: susun solusi untuk akar ±i dan "
        "akar real 1.",
        "Pembahasan tidak membahas fenomena layangan antar dua frekuensi; jumlah osilasi yang ditunjukkan.",
        "Subbab ini melanjutkan akar kompleks Bab 3 pada orde tinggi.",
        "Menggabungkan dua pasangan kompleks menjadi satu suku sehingga salah satu frekuensinya hilang.",
        S3,
    ),
    s(
        "Menghitung jumlah konstanta",
        "Pembaca mampu menentukan jumlah konstanta solusi umum orde tinggi.",
        ["Derajat polinomial", "Jumlah akar", "Jumlah syarat awal"],
        "Jumlah konstanta solusi umum sama dengan derajat polinomial karakteristik, yaitu orde persamaannya. Jumlah syarat awal "
        "yang diperlukan juga sama dengan angka itu.",
        "Periksa derajat polinomial, hitung jumlah akarnya beserta kebersamaannya, lalu tentukan jumlah konstanta.",
        "Contoh: orde tiga memerlukan tiga konstanta dan tiga syarat awal. Latihan: tentukan jumlah syarat untuk persamaan "
        "orde empat.",
        "Pembahasan tidak membahas syarat awal yang saling bergantung; syarat dianggap bebas.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan kelengkapan.",
        "Menuliskan solusi orde tiga dengan dua konstanta saja.",
        S2,
    ),
    s(
        "Membaca perilaku jangka panjang orde tinggi",
        "Pembaca mampu menentukan suku yang mendominasi perilaku jangka panjang.",
        ["Akar dengan bagian nyata terbesar", "Peluruhan tercepat", "Dominasi"],
        "Perilaku jangka panjang ditentukan oleh akar dengan bagian nyata terbesar. Bila bagian nyata itu negatif, seluruh "
        "solusi meluruh; bila positif, solusi tumbuh mengikuti suku tersebut.",
        "Bandingkan bagian nyata semua akar, tandai yang terbesar, lalu simpulkan perilaku keseluruhan.",
        "Contoh: akar −1, −2, dan 0,5 membuat solusi tumbuh karena suku e^{0,5t} mendominasi. Latihan: tentukan perilaku untuk "
        "akar −1, −1, dan −3.",
        "Pembahasan tidak membahas kasus bagian nyata nol secara rinci; kasus itu disebut sebagai batas.",
        "Subbab ini menutup Bab 4 dan menyambung ke koefisien tak tentu Bab 5.",
        "Menyimpulkan peluruhan dari akar terkecil, bukan dari bagian nyata terbesar.",
        S1,
    ),
)
