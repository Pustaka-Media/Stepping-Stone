# -*- coding: utf-8 -*-
"""bab31_c01.py — Bab 1 Buku 31: Pengantar Deret Pangkat: Bentuk dan Notasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, bentuk ∑ c_n (x − a)^n dan notasi pusat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret pangkat dan pusatnya."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh deret pangkat tergeser."

BAB = bab(
    "Pengantar Deret Pangkat: Bentuk dan Notasi",
    "Bab ini memperkenalkan deret pangkat sebagai deret fungsi berbentuk ∑ c_k (x − a)^k, dengan penekanan pada peran "
    "pusat a dan koefisien c_k.",
    "Bab ini hanya menetapkan bentuk dan notasi. Penentuan radius serta operasi deret pangkat dibahas pada Bab 2 "
    "sampai Bab 8.",
    s(
        "Bentuk baku deret pangkat",
        "Pembaca mampu mengenali deret pangkat dan menentukan pusat serta koefisiennya.",
        ["Pusat a", "Koefisien c_k", "Pangkat (x − a)^k"],
        "Deret pangkat berbentuk ∑ c_k (x − a)^k dengan a sebagai pusat dan c_k sebagai koefisien. Seluruh sifatnya "
        "bergantung pada kedua unsur itu, bukan hanya pada bentuk pangkatnya.",
        "Tulis suku umumnya, pisahkan bagian (x − a) dari koefisien, lalu tentukan a dan c_k.",
        "Contoh: ∑ (x − 2)^k/3^k memiliki pusat a = 2 dan koefisien c_k = 1/3^k. Latihan: tentukan a dan c_k untuk "
        "∑ k (x + 1)^k.",
        "Pembahasan tidak memakai deret dengan dua variabel; hanya satu variabel real yang dibahas.",
        "Subbab ini melanjutkan deret fungsi Buku 30 Bab 18 dan menjadi dasar seluruh Buku 31.",
        "Menganggap pusat selalu nol sehingga bentuk (x − a) diabaikan.",
        S2,
    ),
    s(
        "Deret pangkat dengan pusat nol",
        "Pembaca mampu menangani deret pangkat yang pusatnya di nol sebagai kasus khusus.",
        ["Bentuk ∑ c_k x^k", "Pusat di nol", "Kemudahan perhitungan"],
        "Bila pusatnya nol, deret pangkat menjadi ∑ c_k x^k. Bentuk ini paling sering dipakai karena perhitungannya "
        "paling sederhana, dan deret dengan pusat lain dapat digeser ke bentuk ini.",
        "Kenali bentuknya, tetapkan bahwa a = 0, lalu kerjakan perhitungan pada bentuk paling sederhana itu.",
        "Contoh: ∑ x^k/k! adalah deret pangkat berpusat di nol. Latihan: tentukan pusat dan koefisien ∑ 2^k x^k.",
        "Pembahasan tidak memakai deret dengan pusat tak hingga; pusat selalu bilangan real berhingga.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk pilihan pada latihan Bab 11.",
        "Menggeser deret ke pusat nol tanpa menyesuaikan koefisiennya.",
        S4,
    ),
    s(
        "Nilai di pusat dan konvensi 0 pangkat 0",
        "Pembaca mampu menjelaskan mengapa deret pangkat selalu konvergen di pusatnya.",
        ["Suku saat x = a", "Konvensi 0^0 = 1", "Kesimpulan konvergensi"],
        "Di x = a seluruh suku dengan k ≥ 1 menjadi nol, sedangkan suku k = 0 bernilai c_0 karena 0^0 diambil sebagai 1. "
        "Akibatnya deret selalu konvergen di pusatnya dengan jumlah c_0.",
        "Substitusikan x = a, hitung tiap suku, gunakan konvensi untuk suku pertama, lalu simpulkan jumlahnya.",
        "Contoh: ∑ (x − 3)^k/2^k di x = 3 memberi suku pertama 1 dan suku lain nol sehingga jumlahnya 1. Latihan: "
        "tentukan jumlah di pusat untuk ∑ k (x + 2)^k.",
        "Pembahasan memakai konvensi 0^0 = 1 tanpa membahas perdebatan notasi; konvensi ini baku pada deret pangkat.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan daerah kekonvergenan tidak pernah kosong.",
        "Menyimpulkan deret pangkat divergen di pusatnya karena suku pertamanya tampak tak tentu.",
        S1,
    ),
    s(
        "Kaitan dengan deret geometri",
        "Pembaca mampu memandang deret geometri sebagai deret pangkat dengan koefisien konstan.",
        ["Koefisien c_k = 1", "Rasio x", "Batas |x| < 1"],
        "Deret geometri ∑ x^k adalah deret pangkat paling sederhana, dengan semua koefisien sama dengan 1. Daerah "
        "kekonvergenannya |x| < 1 menjadi acuan bagi deret pangkat lain.",
        "Bandingkan suku umumnya dengan c_k x^k, tentukan koefisiennya, lalu tentukan daerahnya dengan uji rasio.",
        "Contoh: ∑ (x/2)^k sama dengan deret geometri dengan rasio x/2 sehingga konvergen untuk |x| < 2. Latihan: "
        "tentukan daerah kekonvergenan ∑ (3x)^k.",
        "Pembahasan tidak mengulang rumus jumlah geometri; rumus itu sudah dibahas pada Buku 30 Bab 2.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan fungsi geometri sebagai deret pangkat pada Bab 7.",
        "Memakai batas |x| < 1 pada deret yang rasionya bukan x.",
        S3,
    ),
    s(
        "Deret pangkat tergeser dan penulisan indeks",
        "Pembaca mampu menuliskan deret pangkat dengan indeks awal selain nol tanpa mengubah isinya.",
        ["Indeks awal k = 0 atau k = 1", "Penyesuaian pangkat", "Kesetaraan bentuk"],
        "Indeks awal deret pangkat boleh dimulai dari bilangan lain asalkan koefisien dan pangkatnya disesuaikan. "
        "Pergeseran indeks tidak mengubah himpunan suku, hanya penulisannya.",
        "Tentukan suku pertama yang diinginkan, geser indeksnya, sesuaikan koefisien dan pangkat, lalu periksa dua suku "
        "pertama hasilnya.",
        "Contoh: ∑ dari k=1 x^k/k sama dengan ∑ dari k=0 x^{k+1}/(k+1). Latihan: tulis ∑ dari k=2 x^k dalam bentuk "
        "indeks mulai nol.",
        "Pembahasan tidak memakai pergeseran ganda; cukup satu pergeseran per langkah.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan penting pada operasi deret Bab 4 dan Bab 6.",
        "Menggeser indeks tanpa menyesuaikan pangkat sehingga sukunya bergeser.",
        S2,
    ),
)
