# -*- coding: utf-8 -*-
"""bab30_c13.py — Bab 13 Buku 30: Deret Alternatif dan Uji Kebergantian."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 deret berganti tanda."
S2 = "Paul's Online Math Notes, *Calculus II — Alternating Series Test*, syarat b_k menurun dan menuju nol."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 uji deret berganti tanda."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret harmonik berganti tanda."

BAB = bab(
    "Deret Alternatif dan Uji Kebergantian",
    "Bab ini membahas deret yang tandanya bergantian dan menetapkan syarat cukup agar deret seperti itu konvergen.",
    "Uji kebergantian hanya membuktikan konvergensi, tidak pernah membuktikan divergensi. Kesalahpahaman ini menjadi "
    "fokus Subbab D, dan galat taksirannya dibahas pada Subbab E.",
    s(
        "Bentuk deret berganti tanda",
        "Pembaca mampu menuliskan deret berganti tanda dalam bentuk baku dan menentukan suku positifnya.",
        ["Bentuk (−1)^k b_k", "Bentuk (−1)^{k−1} b_k", "Syarat b_k ≥ 0"],
        "Deret berganti tanda ditulis (−1)^k b_k atau (−1)^{k−1} b_k dengan b_k ≥ 0. Faktor tanda dipisahkan agar "
        "syarat uji hanya diperiksa pada b_k.",
        "Pisahkan faktor tanda, tentukan b_k, periksa tandanya, lalu tulis bentuk bakunya.",
        "Contoh: deret 1 − 1/2 + 1/3 − 1/4 + ... ditulis (−1)^{k−1}/k dengan b_k = 1/k. Latihan: tulis "
        "−1/2 + 1/4 − 1/8 + ... dalam bentuk baku.",
        "Pembahasan tidak memasukkan faktor tanda ke dalam b_k; pemisahan ini penting agar syarat uji tidak kacau.",
        "Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi dasar Subbab B sampai E.",
        "Memasukkan tanda ke dalam b_k sehingga syarat b_k ≥ 0 tidak terpenuhi.",
        S1,
    ),
    s(
        "Syarat uji kebergantian",
        "Pembaca mampu memeriksa kedua syarat uji kebergantian sebelum menyimpulkan konvergensi.",
        ["b_k menuju nol", "b_k menurun", "Kemenurunan cukup akhirnya"],
        "Deret berganti tanda konvergen bila b_k menurun dan b_k menuju 0. Kedua syarat wajib; memenuhi salah satunya "
        "saja tidak cukup.",
        "Periksa kemonotonan b_k lewat selisih atau turunan, periksa limitnya, lalu simpulkan bila keduanya terpenuhi.",
        "Contoh: b_k = 1/k menurun dan menuju 0 sehingga deret harmonik berganti tanda konvergen. Latihan: periksa "
        "kedua syarat untuk b_k = 1/√k.",
        "Pembahasan tidak membuktikan uji kebergantian; buktinya dirujuk pada pengelompokan suku berpasangan.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti bab ini.",
        "Memeriksa limit b_k saja tanpa memeriksa kemonotonannya.",
        S2,
    ),
    s(
        "Membuktikan kemenurunan b_k",
        "Pembaca mampu membuktikan b_k menurun lewat turunan fungsi atau perbandingan langsung.",
        ["Turunan fungsi bersambung", "Perbandingan b_{k+1} dan b_k", "Perkecilan penyebut"],
        "Kemenurunan dibuktikan dengan menunjukkan b_{k+1} ≤ b_k, atau lewat turunan fungsi yang memperluas b_k. Bila "
        "turunannya negatif pada selang yang relevan, barisan b_k menurun.",
        "Bentuk fungsi f(x) yang sesuai, hitung turunannya, tentukan tandanya, lalu simpulkan kemonotonannya.",
        "Contoh: b_k = k/(k² + 1) menurun untuk k ≥ 2 karena turunan f'(x) = (1 − x²)/(x² + 1)² negatif untuk x > 1. "
        "Latihan: buktikan b_k = 1/(k ln k) menurun untuk k ≥ 3.",
        "Pembahasan tidak menuntut pembuktian formal lewat induksi; turunan atau perbandingan langsung dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi keterampilan yang diuji pada latihan Bab 17.",
        "Menyimpulkan kemenurunan dari dua suku pertama tanpa memeriksa bentuk umumnya.",
        S3,
    ),
    s(
        "Uji ini tidak membuktikan divergensi",
        "Pembaca mampu menjelaskan batas uji kebergantian dan memilih uji lain saat syaratnya gagal.",
        ["Kegagalan b_k menuju nol", "Uji divergensi sebagai pengganti", "Kasus kemenurunan gagal"],
        "Bila b_k tidak menuju nol, deretnya divergen menurut uji divergensi, bukan menurut uji kebergantian. Bila "
        "kemenurunan gagal tetapi b_k menuju nol, uji ini tidak memberi kesimpulan apa pun.",
        "Periksa limit b_k, bila tidak nol pakai uji divergensi, bila nol tetapi tidak menurun cari uji lain.",
        "Contoh: (−1)^k k²/(k² + 5) divergen karena b_k menuju 1. Latihan: tentukan kesimpulan untuk deret berganti "
        "tanda dengan b_k = (2 + (−1)^k)/k.",
        "Pembahasan tidak membahas deret yang konvergen meski b_k tidak monoton; contoh seperti itu dihindari.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16.",
        "Menyimpulkan divergensi dari kegagalan kemenurunan saja.",
        S4,
    ),
    s(
        "Galat taksiran deret berganti tanda",
        "Pembaca mampu menaksir galat penghentian deret berganti tanda dengan suku pertama yang dibuang.",
        ["Batas galat oleh b_{N+1}", "Arah galat", "Pemilihan N"],
        "Pada deret berganti tanda yang memenuhi syarat, galat penghentian tidak melebihi suku pertama yang dibuang, dan "
        "tanda galatnya mengikuti tanda suku itu.",
        "Hentikan pada N, ambil suku berikutnya sebagai batas galat, lalu pilih N agar batasnya di bawah toleransi.",
        "Contoh: untuk deret harmonik berganti tanda, menghentikan pada 100 suku memberi galat di bawah 1/101 ≈ 0,0099. "
        "Latihan: tentukan N agar galatnya di bawah 0,001.",
        "Pembahasan tidak menurunkan bukti batas galat; batas dipakai sebagai akibat langsung syarat uji.",
        "Subbab ini melanjutkan Subbab B dan menyambung ke penaksiran jumlah pada Bab 19.",
        "Memakai suku terakhir yang dijumlahkan sebagai batas galat, bukan suku berikutnya.",
        S1,
    ),
    s(
        "Membedakan konvergensi bersyarat dari mutlak",
        "Pembaca mampu mengenali deret berganti tanda yang konvergen tetapi tidak konvergen mutlak.",
        ["Contoh harmonik berganti tanda", "Nilai mutlaknya divergen", "Istilah konvergensi bersyarat"],
        "Deret harmonik berganti tanda konvergen, tetapi deret nilai mutlaknya divergen. Deret seperti ini disebut "
        "konvergen bersyarat, dan pembahasannya dilanjutkan pada Bab 14.",
        "Periksa konvergensi deret aslinya, periksa deret nilai mutlaknya, lalu bandingkan kedua hasilnya.",
        "Contoh: ∑ (−1)^{k−1}/k konvergen, sedangkan ∑ 1/k divergen sehingga konvergensinya bersyarat. Latihan: periksa "
        "∑ (−1)^{k−1}/k² terhadap kedua jenis konvergensi.",
        "Pembahasan tidak membahas penataan ulang suku; topik itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 13 dan menyambung langsung ke konvergensi mutlak pada Bab 14.",
        "Menyebut deret berganti tanda konvergen mutlak hanya karena deret aslinya konvergen.",
        S2,
    ),
)
