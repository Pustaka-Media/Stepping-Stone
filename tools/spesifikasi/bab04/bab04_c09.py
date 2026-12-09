# -*- coding: utf-8 -*-
"""bab04_c09.py — Bab 9 Buku 04: Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah."""

from _umum import bab, s

BAB = bab(
    "Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah",
    "Bab ini menangani fungsi yang basis dan pangkatnya sama-sama memuat peubah, misalnya x^x. Aturan pangkat dan "
    "aturan eksponensial sama-sama tidak berlaku pada fungsi semacam itu, sehingga diperlukan jalan lain, yaitu "
    "mengambil logaritma lebih dahulu.",
    s(
        "Fungsi dengan basis dan pangkat sama-sama peubah",
        "Pembaca mampu mengenali fungsi yang tidak dapat diturunkan dengan aturan pangkat maupun aturan eksponensial, "
        "lalu menjelaskan sebabnya.",
        [
            "Ciri fungsi: peubah muncul di basis dan di pangkat",
            "Kegagalan aturan pangkat dan aturan eksponensial pada fungsi semacam itu",
            "Contoh x^x, x^{2x}, dan (sin x)^x",
        ],
        "Fungsi berpangkat peubah adalah fungsi yang basis dan pangkatnya keduanya bergantung pada peubah. Aturan "
        "pangkat menuntut pangkat tetap, sedangkan aturan eksponensial menuntut basis tetap, sehingga keduanya tidak "
        "berlaku.",
        "Pertama periksa letak peubahnya, lalu bandingkan dengan bentuk baku aturan pangkat dan eksponensial, "
        "kemudian tetapkan bahwa fungsi itu memerlukan cara lain, misalnya x^x memuat peubah di kedua tempat.",
        "Contoh: x^x, x^{2x}, dan (sin x)^x semuanya berpangkat peubah, sedangkan x³ dan 3^x masing-masing hanya "
        "memuat peubah di satu tempat. Latihan: tandai mana yang berpangkat peubah antara x^π dan π^x.",
        "Pembahasan tidak membahas fungsi yang basisnya negatif; domain dibatasi pada basis positif sebagaimana "
        "dibangun pada Buku 01.",
        "Subbab ini memakai aturan pangkat Bab 2 dan aturan eksponensial Bab 6, lalu menjadi dasar Subbab B sampai "
        "E.",
        "Memakai aturan pangkat pada x^x sehingga hasilnya x · x^{x−1}, yang mengabaikan peubah pada pangkat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 fungsi berpangkat "
        "peubah.",
    ),
    s(
        "Langkah diferensiasi logaritmik dari pengambilan logaritma sampai turunan",
        "Pembaca mampu menurunkan fungsi berpangkat peubah melalui lima langkah diferensiasi logaritmik, lalu "
        "memeriksa hasilnya.",
        [
            "Langkah: ambil ln, gunakan sifat logaritma, turunkan, kalikan dengan y, tulis hasil",
            "Sifat ln(y^n) = n ln y sebagai kunci penyederhanaan",
            "Contoh y = x^x yang memberi y′ = x^x(ln x + 1)",
        ],
        "Diferensiasi logaritmik adalah cara menurunkan fungsi dengan mengambil logaritma natural pada kedua ruas "
        "lebih dahulu. Cara ini mengubah pangkat menjadi perkalian sehingga aturan yang biasa dapat dipakai.",
        "Pertama ambil ln pada kedua ruas, lalu gunakan sifat logaritma untuk menurunkan pangkat, kemudian turunkan "
        "secara implisit dan kalikan dengan y, misalnya x^x memberi ln y = x ln x dan y′/y = ln x + 1.",
        "Contoh: y = x^x mempunyai y′ = x^x(ln x + 1) sehingga y′(2) = 4(ln 2 + 1) ≈ 6,7726. Latihan: turunkan "
        "y = x^{2x} dengan cara yang sama.",
        "Pembahasan memakai aturan turunan implisit secara ringan; pembahasan tuntasnya menjadi isi Buku 07 dan tidak "
        "diulang di sini.",
        "Subbab ini memakai sifat logaritma Buku 01 Bab 21 dan menjadi pola Subbab C serta D.",
        "Lupa mengalikan hasil dengan y setelah menurunkan ln y, sehingga jawabannya masih berbentuk y′/y.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.6 diferensiasi logaritmik.",
    ),
    s(
        "Hasil kali dan hasil bagi rumit yang diringankan logaritma",
        "Pembaca mampu memakai diferensiasi logaritmik pada hasil kali dan hasil bagi yang rumit, lalu membandingkan "
        "usahanya dengan aturan langsung.",
        [
            "Penyederhanaan hasil kali panjang menjadi penjumlahan logaritma",
            "Penyederhanaan hasil bagi menjadi selisih logaritma",
            "Contoh y = x²√(x + 1)/(x − 1)³",
        ],
        "Hasil kali dan hasil bagi yang rumit dapat diringankan dengan mengambil logaritma, karena perkalian menjadi "
        "penjumlahan dan pembagian menjadi pengurangan.",
        "Pertama ambil ln pada kedua ruas, lalu uraikan menjadi penjumlahan dan pengurangan, kemudian turunkan dan "
        "kalikan dengan y, misalnya x²√(x + 1)/(x − 1)³ menjadi 2 ln x + ½ln(x + 1) − 3 ln(x − 1).",
        "Contoh: y = x²√(x + 1)/(x − 1)³ memberi y′/y = 2/x + 1/(2(x + 1)) − 3/(x − 1), sehingga y′ = y kali bentuk "
        "itu. Latihan: turunkan y = (x + 1)³(x − 2)² dengan cara ini.",
        "Pembahasan tidak menyimpulkan cara mana yang selalu lebih baik; pilihan diserahkan pada bentuk fungsinya, "
        "dan aturan langsung tetap sah.",
        "Subbab ini memakai Subbab B dan aturan hasil bagi Bab 5.",
        "Mengambil logaritma pada penjumlahan, sehingga bentuknya tidak dapat diuraikan dan caranya menjadi tidak "
        "berguna.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 diferensiasi logaritmik pada hasil kali.",
    ),
    s(
        "Memilih antara aturan langsung dan diferensiasi logaritmik",
        "Pembaca mampu memilih antara aturan langsung dan diferensiasi logaritmik berdasarkan bentuk fungsi, lalu "
        "menuliskan alasan pilihannya.",
        [
            "Kriteria: banyaknya faktor, letak peubah, dan kemudahan penyederhanaan",
            "Kasus ketika kedua cara memberi hasil sama",
            "Contoh perbandingan pada y = x³ dan y = x^x",
        ],
        "Pemilihan cara adalah keputusan praktis berdasarkan bentuk fungsi. Aturan langsung lebih singkat untuk "
        "fungsi sederhana, sedangkan diferensiasi logaritmik lebih ringkas untuk pangkat peubah dan hasil kali "
        "panjang.",
        "Pertama periksa letak peubah dan banyaknya faktor, lalu pilih caranya, kemudian periksa hasilnya pada satu "
        "titik, misalnya x³ cukup dengan aturan pangkat sedangkan x^x memerlukan logaritma.",
        "Contoh: y = x³ diturunkan lebih cepat dengan aturan pangkat, sedangkan y = x^x hanya dapat diturunkan dengan "
        "diferensiasi logaritmik. Latihan: pilih cara untuk y = (x² + 1)^{x} dan jelaskan alasannya.",
        "Pembahasan tidak membandingkan panjang pekerjaan secara rinci; kriterianya dinyatakan secara kualitatif.",
        "Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Subbab E.",
        "Memakai diferensiasi logaritmik pada fungsi yang tidak berpangkat peubah hanya karena tampak rumit, sehingga "
        "pekerjaannya menjadi lebih panjang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 pemilihan cara "
        "penurunan.",
    ),
    s(
        "Kasus batas: basis yang tidak positif pada fungsi berpangkat peubah",
        "Pembaca mampu menunjukkan fungsi berpangkat peubah yang tidak dapat diturunkan dengan logaritma karena "
        "basisnya tidak selalu positif, lalu menentukan batas domain yang sah.",
        [
            "Contoh y = x^x yang hanya sah untuk x > 0 pada cara logaritma",
            "Contoh y = (x²)^{x} yang basisnya selalu tak negatif",
            "Penetapan batas domain sebagai bagian hasil",
        ],
        "Basis tidak positif membuat logaritma tidak terdefinisi, sehingga diferensiasi logaritmik tidak dapat "
        "dipakai. Batas domain itu harus dinyatakan bersama hasil turunannya.",
        "Pertama periksa tanda basisnya, lalu tentukan bagian domain yang membuatnya positif, kemudian nyatakan "
        "batasnya pada hasil, misalnya x^x hanya diturunkan dengan cara ini untuk x > 0.",
        "Contoh: y = x^x dengan cara logaritma hanya berlaku untuk x > 0, sedangkan y = (x²)^x dapat diturunkan untuk "
        "semua x karena basisnya tak negatif. Latihan: tentukan batas domain untuk menurunkan y = (x + 1)^x.",
        "Pembahasan tidak membahas perluasan ke bilangan kompleks; seluruh pembahasan dibatasi pada bilangan nyata.",
        "Subbab ini menutup Bab 9 dan menegaskan bahwa hasil turunan selalu disertai batas domainnya.",
        "Memakai hasil turunan x^x untuk x negatif, padahal cara penurunannya hanya sah untuk x positif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.6 domain pada diferensiasi logaritmik.",
    ),
)
