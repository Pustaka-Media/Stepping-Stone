# -*- coding: utf-8 -*-
"""bab30_c10.py — Bab 10 Buku 30: Uji Rasio."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 uji rasio."
S2 = "Paul's Online Math Notes, *Calculus II — Ratio Test*, syarat, kesimpulan, dan contohnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 uji rasio dan uji akar."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh uji rasio pada deret dengan faktorial."

BAB = bab(
    "Uji Rasio",
    "Bab ini memakai nisbah suku berurutan untuk menetapkan kekonvergenan deret, terutama pada deret yang memuat "
    "faktorial dan pangkat dengan basis tetap.",
    "Uji rasio memberi kesimpulan tegas hanya bila limit nisbahnya bukan 1. Kasus L = 1 adalah kasus gagal yang harus "
    "ditangani uji lain, dan hal ini menjadi fokus Subbab E.",
    s(
        "Pernyataan uji rasio",
        "Pembaca mampu menyatakan uji rasio beserta tiga kemungkinan kesimpulannya.",
        ["Nisbah |a_{k+1}/a_k|", "Kesimpulan untuk L < 1 dan L > 1", "Kasus gagal L = 1"],
        "Bila limit |a_{k+1}/a_k| sama dengan L, maka deret konvergen mutlak untuk L < 1, divergen untuk L > 1, dan "
        "uji tidak memberi kesimpulan untuk L = 1.",
        "Susun nisbah dua suku berurutan, sederhanakan, hitung limitnya, lalu pilih kesimpulan sesuai nilai L.",
        "Contoh: untuk ∑ 1/k! diperoleh nisbah 1/(k+1) dengan L = 0 sehingga deretnya konvergen. Latihan: selidiki "
        "∑ k!/3^k.",
        "Pembahasan tidak membahas bukti uji rasio; buktinya dirujuk pada perbandingan dengan deret geometri.",
        "Subbab ini melanjutkan uji banding Bab 8 dan menjadi alat utama Subbab B sampai D.",
        "Menyimpulkan konvergensi ketika L = 1 padahal uji tidak memberi kesimpulan.",
        S2,
    ),
    s(
        "Uji rasio pada deret dengan faktorial",
        "Pembaca mampu menyederhanakan nisbah yang memuat faktorial tanpa menguraikan semua faktornya.",
        ["Sifat (k+1)! = (k+1)k!", "Pembatalan faktor", "Hasil limit"],
        "Pada nisbah yang memuat faktorial, faktor sekutu dibatalkan sehingga tersisa beberapa faktor sederhana. "
        "Cara ini menghindari penulisan faktorial secara panjang.",
        "Tulis nisbahnya, gunakan sifat faktorial, batalkan faktor sekutu, sederhanakan, lalu hitung limitnya.",
        "Contoh: untuk ∑ 1/k! nisbahnya menjadi 1/(k+1) sehingga L = 0. Latihan: tentukan L untuk ∑ k!/k^k.",
        "Pembahasan tidak memakai aproksimasi Stirling; pembatalan faktor sudah cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada peta uji Bab 12.",
        "Menguraikan faktorial menjadi perkalian panjang lalu kehilangan faktor yang seharusnya dibatalkan.",
        S4,
    ),
    s(
        "Uji rasio pada deret berpangkat",
        "Pembaca mampu menangani deret dengan pangkat k dan basis tetap lewat uji rasio.",
        ["Bentuk a^k", "Nisbah basis", "Nilai L sama dengan basis"],
        "Pada deret ∑ a^k, nisbah suku berurutan tepat sama dengan a sehingga L = |a|. Deretnya konvergen bila |a| < 1 "
        "dan divergen bila |a| > 1.",
        "Susun nisbahnya, sederhanakan pangkatnya, baca nilai L, lalu simpulkan.",
        "Contoh: ∑ (3/4)^k memberi L = 3/4 sehingga konvergen. Latihan: selidiki ∑ (5/2)^k/k².",
        "Pembahasan tidak memakai uji akar; uji itu dibahas pada Bab 11 sebagai pembanding.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar uji deret pangkat pada Buku 31 Bab 2.",
        "Membaca L dari pangkat tertinggi alih-alih dari nisbah suku berurutan.",
        S1,
    ),
    s(
        "Uji rasio pada campuran pangkat dan faktorial",
        "Pembaca mampu menentukan pemenang pertumbuhan lewat nilai L yang diperoleh.",
        ["Nisbah campuran", "Batas L", "Penafsiran hasil"],
        "Pada deret yang memuat pangkat dan faktorial sekaligus, uji rasio memberi L yang menunjukkan pemenangnya. "
        "Nilai L = 0 berarti faktorial menang, sedangkan L tak hingga berarti pangkat menang.",
        "Susun nisbahnya, batalkan faktor, hitung L, lalu tafsirkan hasilnya menurut jenis pertumbuhan yang dominan.",
        "Contoh: ∑ 2^k/k! memberi L = 0 sehingga konvergen, sedangkan ∑ k!/2^k memberi L tak hingga sehingga divergen. "
        "Latihan: selidiki ∑ 3^k k!/k^k.",
        "Pembahasan tidak membahas deret yang L-nya bergantung pada k; kasus itu dihindari.",
        "Subbab ini melanjutkan Subbab B dan C serta memakai tangga pertumbuhan Buku 29 Bab 8.",
        "Menganggap L = 0 berarti deret divergen karena nisbahnya mengecil.",
        S3,
    ),
    s(
        "Kasus gagal L sama dengan satu",
        "Pembaca mampu mengenali deret yang gagal diuji rasio dan memilih uji pengganti.",
        ["Contoh deret p", "Penyebab kegagalan", "Uji pengganti"],
        "Uji rasio gagal pada deret p dan deret rasional, karena nisbahnya menuju 1. Pada kasus ini uji banding atau uji "
        "integral lebih tepat dan tetap memberi kesimpulan.",
        "Hitung L, bila L = 1 hentikan uji rasio, pilih uji banding atau integral, lalu lanjutkan dengan uji itu.",
        "Contoh: ∑ 1/k² memberi L = 1 sehingga harus diselesaikan dengan uji integral atau uji p. Latihan: tentukan uji "
        "pengganti untuk ∑ 1/(k² + k).",
        "Pembahasan tidak memaksa uji rasio pada semua deret; peralihan uji justru dinilai.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 12 serta Bab 16.",
        "Melanjutkan perhitungan setelah L = 1 lalu menyimpulkan konvergensi.",
        S2,
    ),
    s(
        "Memilih uji rasio secara tepat",
        "Pembaca mampu mengenali ciri deret yang paling cocok diselesaikan dengan uji rasio.",
        ["Ciri faktorial", "Ciri pangkat tetap", "Ciri campuran"],
        "Uji rasio paling cocok untuk deret yang memuat faktorial, pangkat dengan basis tetap, atau campuran keduanya. "
        "Untuk deret rasional dan deret p, uji lain lebih hemat.",
        "Kenali cirinya, bila memuat faktorial atau basis tetap pakai uji rasio, bila tidak pilih uji banding.",
        "Contoh: ∑ k²/2^k cocok untuk uji rasio karena memuat basis tetap 2. Latihan: pilih uji untuk ∑ k/(k³ + 1).",
        "Pembahasan tidak membahas deret dengan basis yang berubah bersama k; kasus itu memakai uji akar.",
        "Subbab ini menutup Bab 10 dan menyambung ke uji akar Bab 11.",
        "Memakai uji rasio pada deret rasional sehingga berakhir pada L = 1 tanpa kesimpulan.",
        S1,
    ),
)
