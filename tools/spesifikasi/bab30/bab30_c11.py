# -*- coding: utf-8 -*-
"""bab30_c11.py — Bab 11 Buku 30: Uji Akar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 uji akar."
S2 = "Paul's Online Math Notes, *Calculus II — Root Test*, syarat, kesimpulan, dan contohnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 uji akar dan perbandingannya dengan uji rasio."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh uji akar pada deret dengan pangkat k."

BAB = bab(
    "Uji Akar",
    "Bab ini memakai akar ke-k dari suku deret untuk menetapkan kekonvergenan, terutama pada deret yang pangkatnya "
    "bergantung pada indeks.",
    "Uji akar dan uji rasio memiliki pola kesimpulan yang sama dan sama-sama gagal pada L = 1. Perbandingan keduanya "
    "menjadi isi Subbab D.",
    s(
        "Pernyataan uji akar",
        "Pembaca mampu menyatakan uji akar dan memakainya pada deret bentuk pangkat k.",
        ["Akar ke-k dari |a_k|", "Kesimpulan untuk L < 1 dan L > 1", "Kasus gagal L = 1"],
        "Bila limit akar ke-k dari |a_k| sama dengan L, deret konvergen mutlak untuk L < 1, divergen untuk L > 1, dan "
        "tidak disimpulkan apa pun untuk L = 1.",
        "Ambil akar ke-k suku mutlaknya, sederhanakan, hitung limitnya, lalu simpulkan menurut nilai L.",
        "Contoh: untuk ∑ (k/(2k+1))^k diperoleh akar ke-k menuju 1/2 sehingga deretnya konvergen. Latihan: selidiki "
        "∑ (3/(k+2))^k.",
        "Pembahasan tidak membuktikan uji akar; buktinya dirujuk pada perbandingan dengan deret geometri.",
        "Subbab ini melanjutkan uji rasio Bab 10 dan menjadi alat utama Subbab B sampai D.",
        "Mengambil akar ke-k hanya pada sebagian faktor sehingga nilai L-nya keliru.",
        S2,
    ),
    s(
        "Menyederhanakan akar ke-k",
        "Pembaca mampu menyederhanakan bentuk akar ke-k yang memuat pangkat dan bilangan tetap.",
        ["Sifat (ab)^{1/k}", "Pangkat yang saling menghapus", "Batas tetap"],
        "Akar ke-k menghapus pangkat ke-k, sedangkan akar ke-k dari bilangan tetap menuju 1. Kedua sifat ini yang membuat "
        "perhitungan uji akar menjadi sederhana.",
        "Pisahkan faktor berpangkat k, ambil akarnya, sederhanakan faktor tetap, lalu hitung limit tiap bagian.",
        "Contoh: akar ke-k dari (7/3^k) sama dengan 7^{1/k}/3 yang menuju 1/3. Latihan: sederhanakan akar ke-k dari "
        "(5^k/k^k).",
        "Pembahasan memakai fakta bahwa akar ke-k bilangan positif menuju 1 tanpa membuktikannya.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan hitung utama pada bab ini.",
        "Menganggap akar ke-k dari bilangan tetap tetap bernilai bilangan itu.",
        S3,
    ),
    s(
        "Uji akar pada deret dengan pangkat bergantung k",
        "Pembaca mampu memilih uji akar sebagai alat utama ketika pangkat suku bergantung pada indeks.",
        ["Bentuk b_k^k", "Akar yang menghapus pangkat", "Nilai L dari basis"],
        "Deret berbentuk ∑ (b_k)^k paling tepat diselesaikan dengan uji akar, karena akar ke-k langsung memberi b_k. "
        "Limit b_k itulah nilai L yang dipakai.",
        "Tulis suku sebagai pangkat ke-k, ambil akarnya, hitung limit basisnya, lalu simpulkan menurut nilai L.",
        "Contoh: ∑ (1 + 1/k)^{k²} memberi akar ke-k (1 + 1/k)^k yang menuju e > 1 sehingga divergen. Latihan: selidiki "
        "∑ (k/(k+3))^{k}.",
        "Pembahasan tidak menuntut perhitungan limit bentuk 1^∞ yang rumit; cukup hasil bakunya.",
        "Subbab ini melanjutkan Subbab A dan memakai limit bentuk 1^∞ dari Buku 29 Bab 14.",
        "Menyimpulkan konvergensi karena basisnya menuju 1 tanpa menghitung pangkatnya.",
        S1,
    ),
    s(
        "Perbandingan uji akar dan uji rasio",
        "Pembaca mampu memilih antara uji akar dan uji rasio berdasarkan bentuk deretnya.",
        ["Kekuatan uji akar", "Kekuatan uji rasio", "Kesamaan pola kesimpulan"],
        "Uji akar lebih kuat pada deret berpangkatan k, sedangkan uji rasio lebih mudah pada deret berfaktorial. Keduanya "
        "memakai ambang 1 dan sama-sama gagal pada L = 1.",
        "Periksa bentuk sukunya, pilih uji yang lebih sederhana, lalu tuliskan alasan pemilihannya.",
        "Contoh: ∑ (k/3)^k lebih mudah dengan uji akar, sedangkan ∑ 3^k/k! lebih mudah dengan uji rasio. Latihan: pilih "
        "uji untuk ∑ (2k/(k+1))^k.",
        "Pembahasan tidak memakai kedua uji pada satu deret sebagai pembanding hasil; pemilihan satu uji dianggap cukup.",
        "Subbab ini melanjutkan Subbab A sampai C dan menyiapkan peta keputusan Bab 12.",
        "Memakai uji rasio pada deret berpangkatan k sehingga nisbahnya menjadi rumit.",
        S4,
    ),
    s(
        "Kasus gagal uji akar",
        "Pembaca mampu mengenali deret yang uji akarnya memberi L = 1 dan memilih uji pengganti.",
        ["Deret p dengan L = 1", "Deret rasional dengan L = 1", "Uji pengganti"],
        "Uji akar gagal pada deret p dan deret rasional karena akar ke-k dari 1/k^p menuju 1. Pada kasus ini uji banding "
        "atau uji integral tetap memberi kesimpulan.",
        "Hitung L, bila L = 1 hentikan, pilih uji banding atau integral, lalu lanjutkan sampai kesimpulan diperoleh.",
        "Contoh: ∑ 1/k^3 memberi L = 1 sehingga diselesaikan dengan uji p. Latihan: tentukan uji pengganti untuk "
        "∑ 1/(k^{1,5}).",
        "Pembahasan tidak memaksa uji akar pada deret rasional; peralihan uji dinilai sebagai bagian jawaban.",
        "Subbab ini melanjutkan Subbab D dan menjadi peringatan pada Bab 12.",
        "Menyimpulkan konvergensi setelah memperoleh L = 1.",
        S2,
    ),
)
