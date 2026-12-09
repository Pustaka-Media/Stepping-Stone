# -*- coding: utf-8 -*-
"""bab19_c01.py — Bab 1 Buku 19: Integral Lipat Dua sebagai Akumulasi Dua Arah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 integral lipat dua."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral lipat dua pada persegi panjang."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Double Integrals*."

BAB = bab(
    "Integral Lipat Dua sebagai Akumulasi Dua Arah",
    "Bab ini menafsirkan integral lipat dua sebagai penjumlahan akumulatif pada luas bidang dan tebalnya.",
    "Tanpa evaluasi iteratif dan tanpa perubahan koordinat; keduanya dibangun pada Bab 2 sampai Bab 4 dan Bab 8.",
    s(
        "Akumulasi pada satu persegi panjang",
        "Pembaca mampu menjelaskan akumulasi dua arah pada persegi panjang, lalu menuliskannya sebagai jumlah Riemann ganda.",
        [
            "Pembagian persegi panjang menjadi msn subpersegi",
            "Jumlah Riemann ganda dan titik contoh",
            "Contoh f(x, y) = 4 − x − y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1",
        ],
        "Integral lipat dua menjumlahkan nilai fungsi pada potongan luas yang kecil-kecil, bukan pada potongan garis. Karena "
        "itu penjumlahannya berlapis: satu lapis untuk arah x dan satu lapis untuk arah y.",
        "Pertama bagi persegi panjangnya menjadi kisi, lalu pilih satu titik contoh pada setiap sel, kemudian jumlahkan "
        "nilai fungsi dikali luas sel, misalnya 4 − x − y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 1.",
        "Contoh: f(x, y) = 4 − x − y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1 dihampiri 0,5·(3,25 + 2,75 + 2,25 + 1,75) = 5 dengan kisi "
        "2 × 2, dan nilai itu kebetulan sama dengan nilai eksaknya karena fungsinya linear. "
        "Latihan: hampiri akumulasi f(x, y) = x + y pada persegi 0 ≤ x, y ≤ 1 dengan kisi 2 × 2.",
        "Pembahasan tidak menghitung galat hampiran; batas galat dibahas pada Bab 16.",
        "Subbab ini memakai jumlah Riemann satu peubah Buku 10 Bab 1 dan luas persegi Buku 01 Bab 10.",
        "Menjumlahkan nilai fungsi tanpa mengalikannya dengan luas sel, sehingga hasilnya kehilangan satuan luas.",
        S1,
    ),
    s(
        "Arti geometris: volume bertanda",
        "Pembaca mampu menafsirkan integral lipat dua sebagai volume bertanda, lalu menjelaskan tanda negatifnya.",
        [
            "Volume di atas bidang xy untuk fungsi positif",
            "Volume bertanda bila fungsi bernilai negatif",
            "Contoh f(x, y) = 6 − x − y pada 0 ≤ x, y ≤ 2",
        ],
        "Integral lipat dua fungsi positif sama dengan volume benda antara permukaan dan bidang xy. Bila fungsinya negatif "
        "pada sebagian wilayah, bagian itu menyumbang volume bertanda negatif.",
        "Pertama periksa tanda fungsi pada wilayahnya, lalu pisahkan bagian positif dan negatif, kemudian jumlahkan "
        "keduanya, misalnya 6 − x − y tetap positif pada persegi 0 ≤ x, y ≤ 2.",
        "Contoh: f(x, y) = 6 − x − y pada 0 ≤ x, y ≤ 2 bernilai 24 − 4 − 4 = 16, yaitu volume prisma terpotong. Latihan: "
        "tentukan bagian wilayah tempat f(x, y) = 2 − x − y bernilai negatif pada persegi yang sama.",
        "Pembahasan tidak membahas benda yang permukaannya memotong dirinya sendiri; seluruh contoh memakai grafik fungsi.",
        "Subbab ini memakai volume benda putar Buku 13 Bab 2 dan permukaan grafik Buku 15 Bab 5.",
        "Menyebut hasil integral sebagai volume padahal fungsinya negatif pada sebagian wilayah.",
        S2,
    ),
    s(
        "Satuan dan tafsir besaran",
        "Pembaca mampu menafsirkan satuan hasil integral lipat dua, lalu mencocokkannya dengan besaran yang dicari.",
        [
            "Satuan fungsi dikali satuan luas",
            "Tafsir massa, muatan, dan laju",
            "Contoh kepadatan 3 kg/m² pada luas 4 m²",
        ],
        "Satuan hasil integral lipat dua adalah satuan fungsi dikali satuan luas. Karena itu integral lipat dua dapat "
        "menyatakan massa, muatan, atau besaran lain yang terakumulasi pada bidang.",
        "Pertama tentukan satuan fungsinya, lalu kalikan dengan satuan luas, kemudian cocokkan dengan besaran yang dicari, "
        "misalnya 3 kg/m² pada luas 4 m² memberi 12 kg.",
        "Contoh: kepadatan tetap 3 kg/m² pada pelat seluas 4 m² menghasilkan massa 12 kg melalui integral lipat dua fungsi "
        "tetap. Latihan: tentukan satuan hasil integral fungsi bersatuan °C pada luas bersatuan m².",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.",
        "Subbab ini memakai kepadatan Buku 16 Bab 14 dan besaran terakumulasi Buku 14 Bab 1.",
        "Menuliskan satuan hasil sebagai satuan fungsi saja, sehingga besaran yang dilaporkan tidak sesuai.",
        S3,
    ),
    s(
        "Sifat dasar yang langsung terbaca",
        "Pembaca mampu memakai sifat dasar integral lipat dua, lalu menjelaskan alasannya lewat penjumlahan.",
        [
            "Kelinearan terhadap penjumlahan fungsi",
            "Ketaksamaan untuk fungsi yang lebih besar",
            "Contoh f(x, y) = 2 dan g(x, y) = x pada persegi satuan",
        ],
        "Integral lipat dua bersifat linear: jumlah dua fungsi terintegral sama dengan jumlah integral keduanya. Sifat itu "
        "langsung terbaca dari penjumlahan nilai pada setiap sel.",
        "Pertama pisahkan fungsinya menjadi suku-suku, lalu integralkan tiap suku, kemudian jumlahkan hasilnya, misalnya "
        "2 + x pada persegi satuan memberi 2 + 0,5.",
        "Contoh: pada persegi 0 ≤ x, y ≤ 1, integral f + g dengan f = 2 dan g = x bernilai 2 + 0,5 = 2,5. Latihan: hitung "
        "integral 3 − y pada persegi yang sama.",
        "Pembahasan tidak membahas bukti formal kelinearan; sifat itu diturunkan dari sifat penjumlahan berhingga.",
        "Subbab ini memakai kelinearan integral tentu Buku 10 Bab 3.",
        "Memisahkan suku yang memuat peubah silang lalu mengintegralkannya seolah-olah fungsi tetap.",
        S1,
    ),
    s(
        "Kasus batas: fungsi tetap pada wilayah berlubang",
        "Pembaca mampu menghitung integral fungsi tetap pada wilayah berlubang, lalu menjelaskan peran luas bersihnya.",
        [
            "Luas wilayah dikurangi luas lubang",
            "Fungsi tetap yang dapat dikeluarkan dari integral",
            "Contoh cakram berjari-jari 2 berlubang jari-jari 1",
        ],
        "Pada fungsi tetap, integral lipat dua sama dengan nilai fungsi dikali luas wilayah. Untuk wilayah berlubang, luas "
        "yang dipakai adalah luas bersih, yaitu luas wilayah dikurangi luas lubangnya.",
        "Pertama hitung luas wilayah luarnya, lalu kurangi luas lubangnya, kemudian kalikan dengan nilai fungsinya, misalnya "
        "cakram 2π·4 dikurangi π·1.",
        "Contoh: kepadatan tetap 5 pada cincin 1 ≤ x² + y² ≤ 4 memberi massa 5·(4π − π) = 15π. Latihan: hitung integral "
        "fungsi tetap 2 pada cincin 1 ≤ x² + y² ≤ 9.",
        "Pembahasan tidak membahas lubang yang terletak di tepi wilayah; bentuk itu dipecah menjadi dua bagian pada Bab 14.",
        "Subbab ini memakai luas lingkaran Buku 01 Bab 10 dan sifat fungsi tetap Subbab D.",
        "Memakai luas cakram luar tanpa mengurangi lubang, sehingga hasilnya kelebihan.",
        S2,
    ),
)
