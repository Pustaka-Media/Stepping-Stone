# -*- coding: utf-8 -*-
"""bab19_c10.py — Bab 10 Buku 19: Integral Lipat Tiga: Konsep dan Evaluasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 integral lipat tiga."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 integral lipat tiga."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*."

BAB = bab(
    "Integral Lipat Tiga: Konsep dan Evaluasi",
    "Bab ini mengembangkan akumulasi tiga arah pada ruang beserta integrasi berurutannya.",
    "Tanpa koordinat silinder dan bola; kedua sistem itu menjadi milik Buku 20.",
    s(
        "Akumulasi tiga arah pada kotak",
        "Pembaca mampu menjelaskan akumulasi tiga arah pada kotak, lalu menuliskannya sebagai jumlah Riemann tiga lapis.",
        [
            "Pembagian kotak menjadi sel-sel kecil",
            "Jumlah Riemann tiga lapis",
            "Contoh f(x, y, z) = x + y + z pada kotak satuan",
        ],
        "Integral lipat tiga menjumlahkan nilai fungsi pada potongan volume kecil-kecil. Karena itu penjumlahannya "
        "berlapis tiga, satu lapis untuk setiap peubah.",
        "Pertama bagi kotaknya menjadi kisi tiga arah, lalu pilih titik contoh pada setiap sel, kemudian jumlahkan nilai "
        "fungsi dikali volume sel, misalnya x + y + z pada kotak satuan.",
        "Contoh: f(x, y, z) = x + y + z pada kotak 0 ≤ x, y, z ≤ 1 bernilai 3/2 karena ketiga sukunya menyumbang 1/2. "
        "Latihan: hitung f(x, y, z) = x y z pada kotak yang sama.",
        "Pembahasan tidak menghitung galat hampiran; batas galat dibahas pada Bab 16.",
        "Subbab ini memakai jumlah Riemann Bab 1 dan volume balok Buku 15 Bab 11.",
        "Menjumlahkan nilai fungsi tanpa mengalikan volume sel, sehingga satuannya bukan besaran ruang.",
        S1,
    ),
    s(
        "Integrasi berurutan tiga lapis",
        "Pembaca mampu mengevaluasi integral tiga lapis, lalu menyebutkan urutan pengerjaannya.",
        [
            "Integral terdalam terhadap satu peubah",
            "Dua peubah lain dibekukan",
            "Contoh z x y pada kotak satuan",
        ],
        "Integral lipat tiga dievaluasi dari lapis terdalam ke terluar. Pada setiap lapis hanya satu peubah yang bergerak, "
        "sedangkan dua peubah lainnya dibekukan.",
        "Pertama kerjakan lapis terdalam, lalu lapis tengah, kemudian lapis terluar, misalnya z x y pada kotak satuan.",
        "Contoh: integran z x y pada kotak satuan bernilai (1/2)(1/2)(1/2) = 1/8. Latihan: hitung integran x² y z pada kotak "
        "0 ≤ x, y, z ≤ 1.",
        "Pembahasan tidak membahas urutan yang batasnya berubah; urutan tetap dz dy dx pada bab ini.",
        "Subbab ini memakai Subbab A dan integrasi berurutan Bab 2.",
        "Mengevaluasi dua lapis sekaligus, sehingga salah satu batas terlewat.",
        S2,
    ),
    s(
        "Batas konstan dan pemisahan integran",
        "Pembaca mampu memakai batas konstan, lalu memisahkan integran hasil kali tiga fungsi satu peubah.",
        [
            "Batas konstan pada ketiga arah",
            "Pemisahan menjadi tiga integral tentu",
            "Contoh x² y z³ pada kotak 0 ≤ x, y, z ≤ 2",
        ],
        "Pada kotak dengan batas konstan, integran hasil kali tiga fungsi satu peubah dapat dipisah menjadi hasil kali tiga "
        "integral tentu. Pemisahan itu mempersingkat perhitungan tiga lapis.",
        "Pertama pisahkan faktornya, lalu integralkan masing-masing pada batasnya, kemudian kalikan hasilnya, misalnya "
        "x² y z³ pada kotak 0 ≤ x, y, z ≤ 2.",
        "Contoh: integran x² y z³ pada kotak 0 ≤ x, y, z ≤ 2 bernilai (8/3)(2)(4) = 64/3. Latihan: hitung integran x y² z "
        "pada kotak yang sama.",
        "Pembahasan tidak membahas pemisahan pada batas bergantung peubah; bentuk itu harus dikerjakan berurutan.",
        "Subbab ini memakai Subbab B dan pemisahan Subbab C Bab 2.",
        "Memisahkan integral pada batas bergantung peubah, sehingga nilainya tidak sesuai.",
        S3,
    ),
    s(
        "Batas bergantung peubah pada integral tiga lapis",
        "Pembaca mampu menyusun batas bergantung peubah, lalu memastikan hanya batas terluar yang konstan.",
        [
            "Batas terdalam berupa fungsi dua peubah",
            "Batas tengah berupa fungsi satu peubah",
            "Contoh z dari 0 sampai 1 − x − y",
        ],
        "Pada integral tiga lapis, batas terdalam boleh memuat dua peubah dan batas tengah memuat satu peubah, sedangkan "
        "batas terluar harus konstan. Setiap batas hanya memuat peubah yang sudah ditetapkan di luarnya.",
        "Pertama tetapkan batas terluar, lalu batas tengah, kemudian batas terdalam, misalnya z dari 0 sampai 1 − x − y "
        "dengan y dari 0 sampai 1 − x.",
        "Contoh: batas z dari 0 sampai 1 − x − y, y dari 0 sampai 1 − x, dan x dari 0 sampai 1 memberi volume 1/6 untuk "
        "integran tetap 1. Latihan: hitung volume dengan z dari 0 sampai 2(1 − x − y).",
        "Pembahasan tidak membahas urutan selain dz dy dx; urutan lain dibahas pada Bab 13.",
        "Subbab ini memakai batas berganda Bab 3 dan Subbab B.",
        "Membiarkan peubah y muncul pada batas terluar, sehingga hasilnya bergantung pada peubah bebas.",
        S1,
    ),
    s(
        "Tafsir besaran pada integral tiga lapis",
        "Pembaca mampu menafsirkan besaran hasil integral tiga lapis, lalu mencocokkan satuannya.",
        [
            "Satuan fungsi dikali satuan volume",
            "Tafsir massa dan muatan ruang",
            "Contoh kepadatan 2 kg/m³ pada volume 5 m³",
        ],
        "Satuan hasil integral tiga lapis adalah satuan fungsi dikali satuan volume. Karena itu integral ini dipakai untuk "
        "massa, muatan, dan besaran lain yang terakumulasi pada ruang.",
        "Pertama tentukan satuan fungsinya, lalu kalikan dengan satuan volume, kemudian cocokkan dengan besaran yang dicari, "
        "misalnya kepadatan 2 kg/m³ pada volume 5 m³.",
        "Contoh: kepadatan tetap 2 kg/m³ pada benda bervolume 5 m³ memberi massa 10 kg. Latihan: tentukan satuan hasil "
        "integral fungsi bersatuan °C pada volume bersatuan m³.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.",
        "Subbab ini memakai satuan Bab 1 dan volume Buku 15 Bab 11.",
        "Menuliskan satuan hasil sebagai satuan fungsi saja, sehingga besarannya tidak sesuai.",
        S2,
    ),
    s(
        "Kasus batas: kotak yang menyusut menjadi bidang",
        "Pembaca mampu mengenali kotak yang menyusut, lalu menjelaskan mengapa integralnya bernilai nol.",
        [
            "Batas terdalam yang berimpit",
            "Volume nol dan integral nol",
            "Contoh z dari 0 sampai 0",
        ],
        "Kotak yang salah satu batasnya berimpit menyusut menjadi bidang datar, sehingga volumenya nol. Integral lipat tiga "
        "pada benda itu juga bernilai nol.",
        "Pertama periksa ketiga batasnya, lalu bandingkan batas terdalamnya, kemudian perbaiki batas yang berimpit, misalnya "
        "z dari 0 sampai 0.",
        "Contoh: batas z dari 0 sampai 0 membuat bendanya berupa bidang datar dengan volume nol. Latihan: periksa batas z "
        "dari 1 sampai 1 pada kotak 0 ≤ x, y ≤ 2.",
        "Pembahasan tidak membahas benda yang volumenya nol hanya di satu titik; bentuk itu tetap memiliki volume positif.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian konsep integral tiga lapis.",
        "Menyimpulkan bendanya tidak ada padahal hanya satu batasnya yang tertulis sama.",
        S3,
    ),
)
