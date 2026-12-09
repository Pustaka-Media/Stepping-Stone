# -*- coding: utf-8 -*-
"""bab16_c03.py — Bab 3 Buku 16: Aturan Dasar dan Turunan Parsial Orde Satu."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Aturan Dasar dan Turunan Parsial Orde Satu",
    "Bab ini menerapkan aturan pangkat, hasil kali, dan hasil bagi pada tiap peubah secara terpisah. Setiap aturan "
    "dipakai dengan mengunci satu peubah, sehingga turunan sebagian tetap dihitung sebagai turunan biasa.",
    "Tanpa aturan rantai multivariabel dan tanpa turunan implisit; kedua alat itu dibahas pada Bab 9 dan Bab 10.",
    s(
        "Aturan jumlah dan kelipatan konstanta",
        "Pembaca mampu menerapkan aturan jumlah dan kelipatan konstanta pada turunan parsial, lalu memeriksanya suku "
        "demi suku.",
        [
            "Turunan jumlah sebagai jumlah turunan",
            "Kelipatan konstanta tetap di depan",
            "Contoh f(x, y) = 4x³ + 5xy − 2y²",
        ],
        "Turunan parsial jumlah fungsi adalah jumlah turunan parsial masing-masing sukunya, dan kelipatan konstanta "
        "tetap berada di depan. Kedua aturan itu berlaku per peubah.",
        "Pertama turunkan suku demi suku, lalu bawa keluar konstanta pengalinya, kemudian sederhanakan, misalnya 4x³ "
        "terhadap x memberi 12x².",
        "Contoh: f(x, y) = 4x³ + 5xy − 2y² memberi ∂f/∂x = 12x² + 5y dan ∂f/∂y = 5x − 4y. Latihan: hitung kedua turunan "
        "parsial dari 2x² − 3xy + y³.",
        "Pembahasan tidak membahas turunan fungsi sepotong; fungsi pada bab ini ditulis sebagai satu rumus tunggal.",
        "Subbab ini memakai definisi turunan parsial Bab 2 dan aturan jumlah Buku 01 Bab 14.",
        "Menurunkan konstanta pengali menjadi nol, sehingga sukunya hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan jumlah parsial.",
    ),
    s(
        "Aturan hasil kali pada turunan parsial",
        "Pembaca mampu menerapkan aturan hasil kali pada turunan parsial, lalu memeriksanya dengan menurunkan ulang "
        "secara langsung.",
        [
            "Bentuk u v dengan kedua faktor bergantung peubah",
            "Penurunan satu faktor sambil faktor lain dikunci",
            "Contoh f(x, y) = x²y³",
        ],
        "Aturan hasil kali menyatakan turunan uv adalah u'v + uv'. Pada turunan parsial, satu faktor diturunkan "
        "sedangkan faktor lainnya dianggap tetap.",
        "Pertama tandai kedua faktornya, lalu turunkan satu per satu, kemudian jumlahkan hasilnya, misalnya x²y³ terhadap "
        "x memberi 2xy³.",
        "Contoh: f(x, y) = x²y³ memberi ∂f/∂x = 2xy³ dan ∂f/∂y = 3x²y². Latihan: hitung ∂f/∂x dari (x + y)(x − y).",
        "Pembahasan tidak membahas hasil kali tiga faktor sekaligus; bentuk itu dipecah menjadi dua hasil kali "
        "berurutan.",
        "Subbab ini memakai Subbab A dan aturan hasil kali Buku 01 Bab 14.",
        "Menurunkan kedua faktor sekaligus lalu mengalikannya, sehingga muncul suku yang tidak seharusnya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 aturan hasil kali parsial.",
    ),
    s(
        "Aturan hasil bagi pada turunan parsial",
        "Pembaca mampu menerapkan aturan hasil bagi pada turunan parsial, lalu menyederhanakan hasilnya.",
        [
            "Bentuk u/v dengan penyebut tak nol",
            "Penyederhanaan pembilang setelah aturan hasil bagi",
            "Contoh f(x, y) = x/y",
        ],
        "Aturan hasil bagi menyatakan turunan u/v adalah (u'v − uv')/v². Pada turunan parsial, peubah yang dikunci "
        "diperlakukan sebagai konstanta pada kedua bagian.",
        "Pertama tandai pembilang dan penyebutnya, lalu terapkan aturan hasil bagi, kemudian sederhanakan, misalnya x/y "
        "terhadap x memberi 1/y.",
        "Contoh: f(x, y) = x/y memberi ∂f/∂x = 1/y dan ∂f/∂y = −x/y². Latihan: hitung ∂f/∂y dari (x + y)/(x − y).",
        "Pembahasan tidak membahas penyederhanaan dengan pemfaktoran rumit; hasil akhir cukup ditulis dalam bentuk "
        "pecahan sederhana.",
        "Subbab ini memakai Subbab A dan aturan hasil bagi Buku 01 Bab 14.",
        "Menukar urutan suku pada pembilang, sehingga tandanya terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan hasil bagi "
        "parsial.",
    ),
    s(
        "Turunan parsial fungsi akar dan pangkat negatif",
        "Pembaca mampu menurunkan fungsi yang memuat akar dan pangkat negatif, lalu menuliskan hasilnya dalam bentuk "
        "pangkat pecahan.",
        [
            "Penulisan akar sebagai pangkat pecahan",
            "Aturan pangkat tetap berlaku",
            "Contoh f(x, y) = √(x² + y)",
        ],
        "Fungsi akar dan pangkat negatif diturunkan dengan mengubahnya menjadi pangkat pecahan lebih dahulu. Aturan "
        "pangkat tetap berlaku seperti pada fungsi satu peubah.",
        "Pertama ubah akar menjadi pangkat setengah, lalu turunkan dengan aturan pangkat, kemudian sederhanakan, misalnya "
        "√(x² + y) terhadap y memberi 1/(2√(x² + y)).",
        "Contoh: f(x, y) = √(x² + y) memberi ∂f/∂x = x/√(x² + y) dan ∂f/∂y = 1/(2√(x² + y)). Latihan: hitung ∂f/∂x dari "
        "√(x + y²).",
        "Pembahasan tidak membahas aturan rantai dalam bentuk umum; turunan fungsi dalam kurung dihitung dengan aturan "
        "pangkat langsung.",
        "Subbab ini memakai Subbab A dan aturan pangkat Buku 01 Bab 14.",
        "Menurunkan isi akar tanpa mengalikannya dengan turunan pangkat luarnya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 pangkat pecahan parsial.",
    ),
    s(
        "Menyusun turunan parsial dari model verbal",
        "Pembaca mampu menyusun turunan parsial dari model verbal, lalu menafsirkan hasilnya sebagai laju.",
        [
            "Penyusunan rumus dari uraian model",
            "Penurunan terhadap peubah yang diminta",
            "Contoh pendapatan dari dua jenis barang",
        ],
        "Model verbal disusun lebih dahulu menjadi rumus dua peubah, lalu diturunkan terhadap peubah yang diminta. "
        "Hasilnya ditafsirkan sebagai laju pada arah peubah itu.",
        "Pertama susun rumusnya, lalu turunkan terhadap peubah yang diminta, kemudian tafsirkan hasilnya, misalnya "
        "pendapatan 30x + 45y memberi laju 30 terhadap x.",
        "Contoh: pendapatan P(x, y) = 30x + 45y memiliki ∂P/∂x = 30 dan ∂P/∂y = 45. Latihan: susun turunan parsial "
        "pendapatan P(x, y) = 25x + 40y + 2xy.",
        "Pembahasan tidak membahas model dengan kendala; kendala menjadi bahan optimasi Buku 18.",
        "Subbab ini memakai Subbab A sampai D dan tafsir laju Bab 2.",
        "Menurunkan rumus yang belum disusun lengkap, sehingga suku model ada yang terlewat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 model laju parsial.",
    ),
)
