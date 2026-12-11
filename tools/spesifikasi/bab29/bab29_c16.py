# -*- coding: utf-8 -*-
"""bab29_c16.py — Bab 16 Buku 29: Pengantar Deret sebagai Penjumlahan Barisan Tanpa Batas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret dan jumlah parsial."
S2 = "Paul's Online Math Notes, *Calculus II — Series Intro*, definisi jumlah parsial dan deret konvergen."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 deret tak hingga dan jumlah parsial."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret teleskopik dan jumlah parsialnya."

BAB = bab(
    "Pengantar Deret sebagai Penjumlahan Barisan Tanpa Batas",
    "Bab ini memperkenalkan deret sebagai limit jumlah parsial, sehingga pertanyaan tentang deret selalu diterjemahkan "
    "menjadi pertanyaan tentang barisan.",
    "Pembahasan dibatasi pada gagasan dan contoh pengantar. Seluruh uji konvergensi, termasuk uji integral dan uji "
    "banding, menjadi isi Buku 30.",
    s(
        "Jumlah parsial dan barisan jumlah parsial",
        "Pembaca mampu membentuk barisan jumlah parsial dari suatu deret dan menghitung beberapa sukunya.",
        ["S_n = a_1 + ... + a_n", "Barisan jumlah parsial", "Penulisan deret"],
        "Jumlah parsial S_n adalah jumlah n suku pertama. Deret tak hingga dinyatakan konvergen bila barisan S_n "
        "konvergen, dan jumlah deretnya adalah limit barisan itu.",
        "Tulis suku umum, bentuk S_n untuk beberapa n, susun barisannya, lalu periksa apakah barisannya menuju nilai tertentu.",
        "Contoh: deret 1/2 + 1/4 + 1/8 + ... memberi S_1 = 0,5; S_2 = 0,75; S_3 = 0,875 sehingga menuju 1. Latihan: "
        "susun S_1 sampai S_4 untuk deret 1/3 + 1/9 + 1/27 + ...",
        "Pembahasan tidak memakai rumus jumlah deret geometri; rumus itu dibahas pada Buku 30 Bab 2.",
        "Subbab ini melanjutkan barisan pada Bab 1 dan menjadi dasar seluruh pembahasan deret berikutnya.",
        "Menjumlahkan suku-suku deret secara langsung tanpa membentuk barisan jumlah parsial.",
        S2,
    ),
    s(
        "Deret sebagai limit barisan jumlah parsial",
        "Pembaca mampu menyatakan ulang pertanyaan deret menjadi pertanyaan limit barisan.",
        ["Definisi konvergensi deret", "Jumlah sebagai limit", "Kaitan dengan Bab 2"],
        "Deret konvergen bila barisan jumlah parsialnya konvergen, dan jumlahnya adalah limit barisan itu. Dengan "
        "demikian seluruh alat limit barisan dari bab sebelumnya langsung berlaku.",
        "Bentuk S_n, hitung limitnya dengan alat barisan, lalu tafsirkan hasilnya sebagai jumlah deret.",
        "Contoh: deret 1/(1·2) + 1/(2·3) + ... memiliki S_n = 1 − 1/(n+1) sehingga jumlahnya 1. Latihan: tentukan "
        "jumlah deret dengan S_n = 2 − 1/2^n.",
        "Pembahasan tidak memakai uji konvergensi apa pun; seluruh kesimpulan diperoleh dari limit jumlah parsial.",
        "Subbab ini melanjutkan Subbab A dan memakai definisi limit barisan Bab 2.",
        "Menganggap jumlah deret sebagai nilai S_n untuk n tertentu yang cukup besar.",
        S1,
    ),
    s(
        "Deret teleskopik sebagai contoh pembuka",
        "Pembaca mampu menyederhanakan jumlah parsial deret teleskopik dan menentukan jumlahnya.",
        ["Pemecahan pecahan", "Suku yang saling menghapus", "Sisa dua suku"],
        "Pada deret teleskopik, suku-sukunya saling menghapus sehingga S_n menyusut menjadi selisih dua suku saja. "
        "Jumlah deretnya adalah limit dari selisih itu.",
        "Pecah suku umum menjadi selisih dua pecahan, tulis S_n, coret suku yang berpasangan, lalu hitung limit sisanya.",
        "Contoh: 1/(n(n+1)) = 1/n − 1/(n+1) memberi S_n = 1 − 1/(n+1) sehingga jumlahnya 1. Latihan: tentukan jumlah "
        "deret dengan suku 1/(n(n+2)).",
        "Pembahasan hanya memakai pemecahan pecahan sederhana; pemecahan yang lebih rumit dihindari.",
        "Subbab ini melanjutkan Subbab B dan menjadi contoh baku pada peta uji di Buku 30 Bab 12.",
        "Mencoret suku yang tidak benar-benar berpasangan sehingga sisa S_n keliru.",
        S4,
    ),
    s(
        "Deret geometri sebagai pengenalan",
        "Pembaca mampu mengenali deret geometri dan menaksir jumlahnya dari pola jumlah parsialnya.",
        ["Rasio tetap", "Jumlah parsial bertingkat", "Kecenderungan jumlah"],
        "Deret geometri memiliki rasio tetap antar suku. Jumlah parsialnya mendekati nilai berhingga bila |r| < 1 dan "
        "membesar tanpa batas bila |r| ≥ 1.",
        "Tentukan rasio, hitung beberapa jumlah parsial, amati arahnya, lalu simpulkan kecenderungan jumlahnya.",
        "Contoh: deret 1 + 1/2 + 1/4 + ... memiliki S_1 = 1; S_2 = 1,5; S_3 = 1,75; S_4 = 1,875 sehingga menuju 2. "
        "Latihan: amati jumlah parsial deret 1 + 3 + 9 + 27 + ...",
        "Rumus jumlah deret geometri beserta syaratnya dibahas pada Buku 30 Bab 2, bukan di sini.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan ke pembahasan deret geometri di Buku 30.",
        "Menyimpulkan deret geometri dengan r = 2 konvergen karena sukunya masih kecil pada awal.",
        S3,
    ),
    s(
        "Deret harmonik sebagai pengenalan divergensi",
        "Pembaca mampu menunjukkan bahwa deret harmonik divergen meskipun sukunya menuju nol.",
        ["Suku menuju nol", "Jumlah parsial tetap membesar", "Contoh pengelompokan"],
        "Deret harmonik 1 + 1/2 + 1/3 + ... memiliki suku yang menuju nol, tetapi jumlah parsialnya membesar tanpa "
        "batas. Jadi suku menuju nol tidak cukup untuk menjamin konvergensi deret.",
        "Kelompokkan suku-sukunya, tunjukkan setiap kelompok menyumbang paling sedikit 1/2, lalu simpulkan divergensinya.",
        "Contoh: kelompok (1/3 + 1/4) > 1/2 dan (1/5 + ... + 1/8) > 1/2 sehingga S_n melewati setiap batas. Latihan: "
        "tunjukkan kelompok berikutnya juga melebihi 1/2.",
        "Bukti lengkap lewat uji integral disimpan untuk Buku 30 Bab 6; di sini dipakai pengelompokan sederhana.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan penting bagi uji keharusan di Buku 30 Bab 5.",
        "Menyimpulkan deret konvergen hanya karena suku umumnya menuju nol.",
        S1,
    ),
    s(
        "Membedakan barisan dan deret",
        "Pembaca mampu menjelaskan perbedaan objek barisan dan deret serta akibatnya pada jenis pertanyaan.",
        ["Objek barisan a_n", "Objek deret jumlah S_n", "Perbedaan kriteria"],
        "Barisan menanyakan tujuan suku-sukunya, sedangkan deret menanyakan tujuan jumlah parsialnya. Barisan yang "
        "konvergen dapat menghasilkan deret yang divergen, seperti pada deret harmonik.",
        "Tentukan objek yang ditanyakan, pilih barisan yang sesuai, lalu gunakan kriteria kekonvergenan yang tepat.",
        "Contoh: barisan 1/n konvergen ke 0, tetapi deret 1 + 1/2 + 1/3 + ... divergen. Latihan: bandingkan barisan "
        "1/n² dengan deretnya.",
        "Pembahasan tidak menetapkan kriteria deret selain lewat jumlah parsial; uji khusus ada pada Buku 30.",
        "Subbab ini menutup Bab 16 dan menjadi bekal penting bagi Bab 17 serta Buku 30 Bab 3.",
        "Menjawab pertanyaan deret dengan memeriksa limit suku umumnya saja.",
        S2,
    ),
)
