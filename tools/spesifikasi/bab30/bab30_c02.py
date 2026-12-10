# -*- coding: utf-8 -*-
"""bab30_c02.py — Bab 2 Buku 30: Deret Geometri dan Rumus Jumlahnya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret geometri."
S2 = "Paul's Online Math Notes, *Calculus II — Special Series*, rumus deret geometri dan syaratnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 deret geometri dan penerapannya."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, penurunan rumus jumlah geometri lewat S_n − rS_n."

BAB = bab(
    "Deret Geometri dan Rumus Jumlahnya",
    "Bab ini menurunkan rumus jumlah deret geometri dengan cara mengurangkan S_n dan rS_n, lalu memakainya untuk "
    "menghitung jumlah deret yang rasionya diketahui.",
    "Rumus hanya berlaku bila |r| < 1. Kasus |r| ≥ 1 dibahas sebagai divergensi, termasuk kasus r = 1 yang jumlahnya "
    "membesar tanpa batas.",
    s(
        "Bentuk deret geometri",
        "Pembaca mampu mengenali deret geometri dan menentukan suku awal serta rasionya.",
        ["Suku awal a", "Rasio r", "Bentuk ∑ a r^{k−1}"],
        "Deret geometri memiliki rasio tetap antara suku berurutan. Bentuknya ∑ a r^{k−1}, dengan a suku pertama dan r "
        "rasio yang tidak bergantung pada k.",
        "Bagi suku berurutan untuk memperoleh r, tentukan suku pertama, lalu tulis bentuk sigmanya.",
        "Contoh: 6 + 2 + 2/3 + 2/9 + ... memiliki a = 6 dan r = 1/3. Latihan: tentukan a dan r untuk "
        "3 − 1 + 1/3 − 1/9 + ...",
        "Pembahasan tidak memasukkan deret geometri dengan rasio bergantung pada k; rasio selalu konstan.",
        "Subbab ini melanjutkan pengantar deret Bab 1 dan menjadi dasar Subbab B sampai E.",
        "Menentukan rasio dengan membagi suku yang tidak berurutan sehingga nilainya keliru.",
        S2,
    ),
    s(
        "Rumus jumlah parsial geometri",
        "Pembaca mampu menurunkan dan memakai rumus S_n untuk deret geometri.",
        ["Penurunan S_n − rS_n", "Rumus (a(1 − r^n))/(1 − r)", "Kasus r = 1"],
        "Dengan mengurangkan rS_n dari S_n, semua suku tengah saling menghapus sehingga S_n = a(1 − r^n)/(1 − r) untuk "
        "r ≠ 1. Untuk r = 1 rumusnya tidak berlaku dan S_n = na.",
        "Tulis S_n dan rS_n, kurangkan, selesaikan untuk S_n, lalu periksa hasilnya pada n kecil.",
        "Contoh: untuk a = 6 dan r = 1/3 diperoleh S_3 = 6(1 − 1/27)/(1 − 1/3) = 8,667. Latihan: hitung S_4 untuk "
        "deret itu dan bandingkan dengan penjumlahan langsung.",
        "Pembahasan tidak memakai notasi limit pada penurunan rumus; limit diambil pada Subbab C.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal rumus jumlah tak hingga pada Subbab C.",
        "Memakai rumus S_n untuk r = 1 sehingga penyebutnya nol.",
        S4,
    ),
    s(
        "Jumlah deret geometri tak hingga",
        "Pembaca mampu menetapkan jumlah deret geometri tak hingga beserta syarat konvergensinya.",
        ["Syarat |r| < 1", "Rumus a/(1 − r)", "Divergensi untuk |r| ≥ 1"],
        "Bila |r| < 1 maka r^n menuju 0 sehingga jumlahnya a/(1 − r). Bila |r| ≥ 1 jumlah parsialnya tidak menuju nilai "
        "berhingga sehingga deretnya divergen.",
        "Periksa nilai mutlak rasio, bila kurang dari 1 pakai rumus a/(1 − r), bila tidak simpulkan divergen.",
        "Contoh: 6 + 2 + 2/3 + ... memiliki jumlah 6/(1 − 1/3) = 9. Latihan: hitung jumlah 3 − 1 + 1/3 − 1/9 + ...",
        "Pembahasan tidak membahas kasus r = −1 secara terpisah; kasus itu sudah tercakup dalam |r| ≥ 1.",
        "Subbab ini melanjutkan Subbab B dan menjadi alat hitung pada Subbab D serta uji banding Bab 7.",
        "Memakai rumus a/(1 − r) pada deret dengan r = 2 sehingga hasilnya negatif dan tidak bermakna.",
        S1,
    ),
    s(
        "Deret geometri berulang dalam notasi desimal",
        "Pembaca mampu mengubah desimal berulang menjadi pecahan lewat deret geometri.",
        ["Penguraian desimal", "Rasio pangkat sepuluh", "Hasil pecahan"],
        "Desimal berulang dapat ditulis sebagai deret geometri dengan rasio 1/10, 1/100, dan seterusnya. Jumlah deret "
        "itu memberi bentuk pecahannya.",
        "Uraikan desimalnya menjadi suku-suku, tentukan rasio, hitung jumlahnya, lalu sederhanakan pecahannya.",
        "Contoh: 0,777... = 0,7 + 0,07 + ... = 0,7/(1 − 0,1) = 7/9. Latihan: ubah 0,4545... menjadi pecahan.",
        "Pembahasan tidak membahas desimal dengan dua pola berulang; contoh diambil dari pola tunggal.",
        "Subbab ini melanjutkan Subbab C dan menjadi contoh penerapan pertama rumus jumlah geometri.",
        "Mengalikan desimal dengan 10 tanpa menyusun deretnya sehingga selisihnya tidak jelas.",
        S3,
    ),
    s(
        "Penerapan: nilai sekarang dan panjang lintasan",
        "Pembaca mampu memakai deret geometri pada perhitungan nilai sekarang dan panjang lintasan berulang.",
        ["Diskonto berulang", "Lintasan memantul", "Penafsiran hasil"],
        "Banyak proses berulang memiliki besar yang menyusut dengan rasio tetap, sehingga totalnya adalah deret "
        "geometri. Total itu bermakna bila rasionya kurang dari 1 dalam nilai mutlak.",
        "Tentukan suku awal dan rasio, periksa syaratnya, hitung jumlahnya, lalu tafsirkan hasilnya dalam konteks.",
        "Contoh: bola dijatuhkan dari 3 m dan memantul 0,6 kali tinggi sebelumnya menempuh 3 + 2·3·0,6/(1 − 0,6) = 12 m. "
        "Latihan: hitung total lintasan bila pantulannya 0,5 kali.",
        "Pembahasan tidak memperhitungkan waktu atau gesekan; model hanya menyangkut panjang lintasan.",
        "Subbab ini melanjutkan Subbab C dan menjadi contoh penerapan pada Bab 19.",
        "Menjumlahkan tinggi pantulan tanpa mengalikan dua karena lintasan naik dan turun.",
        S2,
    ),
    s(
        "Kekeliruan lazim pada deret geometri",
        "Pembaca mampu menghindari kekeliruan pemilihan suku awal dan pemeriksaan rasio.",
        ["Salah suku awal", "Lupa memeriksa |r|", "Salah arah rasio"],
        "Dua kekeliruan tersering adalah memakai suku kedua sebagai a dan memakai rumus jumlah tanpa memeriksa |r|. "
        "Keduanya menghasilkan angka yang tampak wajar tetapi salah.",
        "Tandai suku pertama secara eksplisit, hitung r, periksa |r| < 1, baru masukkan ke rumus.",
        "Contoh: deret 2 + 1 + 1/2 + ... berjumlah 4, bukan 2/(1 − 1/2) yang keliru bila a diambil 1. Latihan: periksa "
        "perhitungan deret 5 + 5/2 + 5/4 + ...",
        "Pembahasan tidak membahas deret geometri dengan suku awal nol; kasus itu dianggap sepele.",
        "Subbab ini menutup Bab 2 dan menjadi peringatan pada Bab 16.",
        "Memasukkan r = −0,5 ke rumus tanpa memperhatikan tandanya sehingga arah suku terlewat.",
        S1,
    ),
)
