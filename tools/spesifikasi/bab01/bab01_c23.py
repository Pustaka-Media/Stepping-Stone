# -*- coding: utf-8 -*-
"""bab01_c23.py — Bab 23 Buku 01: Laju perubahan rata-rata dan hasil bagi beda hingga."""

from _umum import bab, s

BAB = bab(
    "Laju perubahan rata-rata dan hasil bagi beda hingga",
    "Rasio perubahan dua titik pada sebuah kurva dipakai sebagai jembatan menuju turunan, dan "
    "hasil bagi beda hingga [f(x + h) − f(x)]/h disusun untuk berbagai fungsi lalu disederhanakan "
    "melalui faktorisasi atau perkalian konjugat, dan pembaca dapat menafsirkan hasilnya sebagai "
    "kemiringan garis sekan dan mengukur perubahan tanpa menyebut turunan, dan batas h menuju nol "
    "dan notasi turunan tidak diambil, sedangkan penyederhanaannya berhenti pada bentuk yang "
    "h-nya sudah tercoret dengan syarat h ≠ 0.",
    s(
        "Δy/Δx sebagai kemiringan garis sekan",
        "Pembaca memahami hasil bagi perubahan sebagai kemiringan garis yang menghubungkan dua titik "
        "pada kurva serta dapat menghitungnya dari pasangan koordinat.",
        [
            "Definisi garis sekan",
            "Perhitungan Δy/Δx dari dua titik pada kurva",
            "Tafsiran hasil bagi sebagai laju perubahan rata-rata",
            "Perbandingan dua pasangan titik pada kurva yang sama",
        ],
        "Garis sekan adalah garis lurus yang melalui dua titik pada sebuah kurva. Laju perubahan "
        "rata-rata adalah hasil bagi perubahan nilai fungsi dengan perubahan nilai peubah pada sebuah "
        "interval. Δx = x₂ − x₁ dan Δy = f(x₂) − f(x₁); hasil bagi Δy/Δx dengan syarat Δx ≠ 0; "
        "interval [x₁, x₂] sebagai wilayah perhitungannya.",
        "Hitung nilai fungsi pada kedua ujung interval, kurangkan untuk memperoleh Δy, bagi dengan "
        "Δx, lalu tafsirkan hasilnya sebagai kemiringan garis sekan pada interval itu.",
        "Contoh: Untuk f(x) = x² pada interval [1, 3] diperoleh Δy/Δx = (9 − 1)/(3 − 1) = 4, "
        "sedangkan pada [1, 2] hasilnya (4 − 1)/(2 − 1) = 3 sehingga lajunya menurun saat interval "
        "menyempit. Latihan: tentukan laju perubahan rata-rata f(x) = x² pada [2, 5].",
        "Perhitungan pada tiga pasangan titik sebuah parabola disertai tafsiran laju rata-rata pada "
        "setiap interval yang dipilih. Hasil bagi bergantung pada interval yang dipilih kecuali "
        "fungsinya linear; pada kurva lengkung nilainya berubah ketika interval digeser atau "
        "dipersempit.",
        "Bab 8 buku ini memperkenalkan kemiringan sebagai rasio perubahan pada garis lurus, dan "
        "penyempitan interval menuju satu titik menjadi dasar definisi turunan di Buku 04 Bab 1.",
        "Menghitung Δy/Δx dengan membagi selisih x oleh selisih y; memakai satu titik saja sehingga "
        "hasil baginya nol; menyamakan laju rata-rata dengan laju pada satu titik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "teorema sisa.",
    ),
    s(
        "Menyusun hasil bagi beda hingga untuk fungsi umum",
        "Pembaca dapat menyusun hasil bagi beda hingga untuk fungsi umum dengan peubah tambahan h "
        "lalu menguraikan setiap sukunya secara sistematis.",
        [
            "Bentuk baku hasil bagi beda hingga",
            "Penguraian f(x + h) untuk polinomial, rasional, dan akar",
            "Penataan suku agar faktor h terlihat",
            "Pencantuman syarat h ≠ 0",
        ],
        "Hasil bagi beda hingga adalah rasio selisih nilai fungsi pada x + h dan pada x terhadap h "
        "itu sendiri. Bentuk ini menjadi bahan baku definisi turunan setelah batas h menuju nol "
        "diambil. [f(x + h) − f(x)]/h dengan syarat h ≠ 0; penguraian (x + h)² = x² + 2xh + h²; tanda "
        "kurung wajib pada setiap substitusi berbentuk jumlah.",
        "Substitusikan x + h ke aturan fungsi, kurangkan dengan f(x), kelompokkan suku menurut "
        "pangkat h, lalu bagi seluruhnya dengan h setelah faktor h dikeluarkan.",
        "Contoh: Untuk f(x) = 3x² + 1 diperoleh f(x + h) = 3x² + 6xh + 3h² + 1 sehingga hasil baginya "
        "(6xh + 3h²)/h = 6x + 3h dengan syarat h ≠ 0. Latihan: susun hasil bagi beda hingga f(x) = "
        "2x² + 3.",
        "Penyusunan lengkap untuk empat jenis fungsi disertai penguraian aljabar pada setiap langkah "
        "tanpa meringkas suku yang hilang. Bentuk ini hanya berlaku untuk h ≠ 0 karena nilainya pada "
        "h = 0 tidak terdefinisi sehingga penyederhanaan harus mempertahankan syarat itu sampai "
        "langkah terakhir.",
        "Bab 11 buku ini menetapkan notasi evaluasi f(x + h) yang menjadi langkah pertama penyusunan, "
        "dan bentuk 6x + 3h ini menjadi turunan 6x setelah batas diambil di Buku 04 Bab 1.",
        "Menulis f(x + h) = f(x) + f(h) untuk fungsi non-linear; membagi hanya suku pertama dengan h; "
        "melupakan syarat h ≠ 0 setelah h tercoret dari pembilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "teorema sisa.",
    ),
    s(
        "Penyederhanaan melalui faktorisasi dan perkalian konjugat",
        "Pembaca dapat menyederhanakan hasil bagi beda hingga yang memuat pecahan atau akar dengan "
        "memakai faktorisasi maupun perkalian konjugat.",
        [
            "Penyamaan penyebut untuk fungsi rasional",
            "Pengeluaran faktor h pada pembilang",
            "Perkalian konjugat untuk fungsi akar",
            "Penyederhanaan hasil akhir beserta syarat h ≠ 0",
        ],
        "Konjugat pada penyederhanaan beda hingga adalah pengali berbentuk jumlah atau selisih yang "
        "sama dengan bentuk akar asal sehingga selisih kuadratnya menghilangkan tanda akar. Untuk "
        "f(x) = √x dipakai pengali (√(x + h) + √x)/(√(x + h) + √x); untuk f(x) = 1/x dipakai "
        "penyamaan penyebut x(x + h).",
        "Untuk fungsi akar kalikan pembilang dan penyebut dengan konjugat sehingga selisih kuadratnya "
        "menghasilkan h lalu coret h dengan syarat h ≠ 0; untuk pecahan samakan penyebutnya lebih "
        "dulu.",
        "Contoh: Untuk f(x) = √x hasil baginya (√(x + h) − √x)/h dikalikan konjugat menjadi h/(h(√(x "
        "+ h) + √x)) = 1/(√(x + h) + √x) dengan syarat h ≠ 0 dan x > 0. Latihan: sederhanakan hasil "
        "bagi beda hingga f(x) = √x dengan perkalian konjugat.",
        "Dua contoh penuh masing-masing untuk fungsi rasional dan fungsi akar, dengan seluruh langkah "
        "aljabar dituliskan tanpa ringkasan. Konjugat hanya menghilangkan akar berderajat dua; untuk "
        "fungsi yang memuat akar pangkat tiga diperlukan pengali trinomial seperti yang dibahas pada "
        "Bab 4.",
        "Bab 4 buku ini menyediakan teknik konjugat yang dipakai di sini, Bab 7 melatih penyamaan "
        "penyebut untuk fungsi rasional, dan bentuk sederhana ini menjadi turunan fungsi akar di Buku "
        "04 Bab 2.",
        "Mengalikan hanya pembilang dengan konjugat; mencoret h sebelum selisih kuadratnya dihitung; "
        "menyederhanakan hasil bagi fungsi rasional tanpa menyamakan penyebut lebih dulu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "teorema sisa.",
    ),
    s(
        "Hasil bagi beda hingga sebagai alat ukur perubahan",
        "Pembaca dapat memakai hasil bagi beda hingga sebagai alat ukur laju perubahan rata-rata baik "
        "pada data diskret maupun pada model fungsi satu peubah.",
        [
            "Pemakaian pada data diskret dua titik",
            "Pemakaian pada model fungsi kontinu",
            "Pemilihan lebar interval pengukuran",
            "Tafsiran satuan hasil bagi dalam konteks fisis",
        ],
        "Lebar interval adalah nilai h yang dipilih ketika mengukur laju perubahan rata-rata. Satuan "
        "hasil bagi adalah satuan besaran keluaran dibagi satuan besaran masukan. h untuk lebar "
        "interval; Δs/Δt untuk laju perubahan jarak terhadap waktu; hasil bagi dituliskan bersama "
        "satuannya, misalnya meter per detik.",
        "Tentukan dua titik pengukuran, hitung selisih nilai keluaran dibagi selisih nilai masukan, "
        "lalu nyatakan hasilnya bersama satuan dan lebar interval yang dipakai.",
        "Contoh: Sebuah benda menempuh s(t) = t² meter dengan t dalam detik; pada interval [2, 5] "
        "laju rata-ratanya (25 − 4)/3 = 7 m/s, sedangkan pada [2, 3] hasilnya (9 − 4)/1 = 5 m/s. "
        "Latihan: tentukan laju rata-rata benda dengan s(t) = 3t² pada [1, 4].",
        "Tiga contoh penerapan dengan satuan dinyatakan eksplisit, disertai pembahasan pengaruh "
        "pemilihan lebar interval terhadap nilai yang diperoleh. Nilai hasil bagi menggambarkan "
        "rata-rata pada interval dan bukan laju pada satu saat; semakin lebar intervalnya, semakin "
        "besar kemungkinan nilainya menyimpang dari laju sesaat.",
        "Bab 24 buku ini memakai model fungsi yang sama untuk menyusun besaran dari kendala fisis, "
        "dan laju sesaat sebagai nilai batas hasil bagi ini ditetapkan di Buku 04 Bab 1.",
        "Menyebut laju rata-rata sebagai laju sesaat; menghilangkan satuan pada hasil akhir; memilih "
        "interval terlalu lebar lalu menyimpulkan lajunya tidak berubah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "teorema sisa.",
    ),
    s(
        "Kasus batas: menyederhanakan h tanpa memeriksa syarat h ≠ 0",
        "Pembaca dapat menunjukkan mengapa pencoretan h pada hasil bagi beda hingga wajib disertai "
        "syarat h ≠ 0 serta menjelaskan akibat bila syarat itu dibuang.",
        [
            "Asal bentuk 0/0 pada h = 0",
            "Makna pencoretan h sebagai penyederhanaan bersyarat",
            "Akibat membuang syarat terhadap pernyataan kesamaan fungsi",
            "Kebiasaan menuliskan syarat pada langkah akhir",
        ],
        "Bentuk tak tentu 0/0 adalah hasil bagi yang pembilang dan penyebutnya sama-sama nol sehingga "
        "nilainya tidak dapat ditentukan secara langsung. Penyederhanaan bersyarat sah hanya di luar "
        "titik yang membuat penyebut nol. [f(x + h) − f(x)]/h dengan h ≠ 0; kemunculan bentuk 0/0 "
        "pada h = 0; hasil sederhana seperti 6x + 3h yang setara hanya untuk h ≠ 0.",
        "Tuliskan syarat h ≠ 0 sejak bentuk hasil bagi ditulis, lakukan penyederhanaannya, lalu "
        "pertahankan syarat itu pada hasil akhir agar kesetaraan kedua bentuk tetap sah.",
        "Contoh: Pada f(x) = 1/x hasil baginya −1/(x(x + h)) untuk h ≠ 0; bila h = 0 disubstitusikan "
        "ke bentuk asal diperoleh 0/0 sehingga penyederhanaan tanpa syarat menghasilkan pernyataan "
        "yang cacat. Latihan: jelaskan mengapa pembatalan h menuntut syarat h ≠ 0.",
        "Diagnosis pada dua contoh fungsi disertai penulisan ulang hasil yang benar, ditutup prosedur "
        "periksa dua langkah. Dalam definisi turunan nilai pada h = 0 memang tidak dipakai karena "
        "yang diambil adalah perilakunya saat h mendekati nol, tetapi pada identitas aljabar syarat "
        "itu tidak boleh dibuang.",
        "Bab 7 buku ini menetapkan kebiasaan menuliskan syarat setelah pembatalan faktor, dan "
        "perlakuan bentuk 0/0 secara formal melalui limit dikerjakan di Buku 03 Bab 5.",
        "Mencoret h lalu menyatakan kedua bentuk identik untuk semua h; menyubstitusi h = 0 sebelum "
        "penyederhanaan selesai; menuliskan hasil tanpa syarat padahal penyederhanaannya memakai "
        "pembagian.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "teorema sisa.",
    ),
)
