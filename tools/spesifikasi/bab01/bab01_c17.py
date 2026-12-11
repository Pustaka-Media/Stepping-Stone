# -*- coding: utf-8 -*-
"""bab01_c17.py — Bab 17 Buku 01: Fungsi eksponensial, bilangan e, dan logaritma natural."""

from _umum import bab, s

BAB = bab(
    "Fungsi eksponensial, bilangan e, dan logaritma natural",
    "Pertumbuhan eksponensial berbasis aˣ dibahas lebih dulu dengan syarat a > 0 dan a ≠ 1, lalu "
    "bilangan e dikenalkan dari gagasan pertumbuhan berkesinambungan, dan ln x ditempatkan "
    "sebagai inversnya, dan pembaca dapat mengevaluasi dan menyederhanakan bentuk "
    "eksponensial-logaritmik, mengubah basis logaritma, serta menentukan domain dan range kedua "
    "fungsi, dan turunan aˣ maupun ln x dan model logistik tidak dikerjakan, sedangkan limit yang "
    "mendefinisikan e diperkenalkan secara intuitif lewat nilai numerik.",
    s(
        "Fungsi aˣ dengan syarat a > 0 dan a ≠ 1",
        "Pembaca dapat mengenali fungsi eksponensial dari bentuknya, menjelaskan alasan syarat pada "
        "basisnya, dan membedakan pertumbuhan dari peluruhan.",
        [
            "Bentuk f(x) = aˣ dengan a > 0",
            "Alasan a ≠ 1 ditolak",
            "Alasan basis negatif tidak dipakai",
            "Sifat a > 1 sebagai pertumbuhan dan 0 < a < 1 sebagai peluruhan",
            "Titik tetap (0, 1)",
        ],
        "Fungsi eksponensial adalah fungsi yang peubahnya berada pada eksponen dengan basis konstan "
        "positif. Pertumbuhan eksponensial terjadi bila basis lebih dari satu dan peluruhan bila "
        "basis di antara nol dan satu. f(x) = aˣ dengan a > 0 dan a ≠ 1; domain ℝ serta range (0, ∞); "
        "titik (0, 1) selalu dilalui karena a⁰ = 1.",
        "Evaluasi memakai hukum pangkat a^(x+y) = aˣaʸ dan a^(−x) = 1/aˣ, lalu bandingkan dua basis "
        "pada masukan yang sama untuk menentukan mana yang tumbuh lebih cepat.",
        "Contoh: Untuk f(x) = 2ˣ diperoleh f(3) = 8, f(−2) = 1/4, dan f(0) = 1; untuk g(x) = (1/2)ˣ "
        "diperoleh g(3) = 1/8 sehingga g meluruh ketika f tumbuh. Latihan: tentukan f(2), f(−1), dan "
        "f(0) untuk f(x) = 3ˣ.",
        "Sifat dasar diturunkan dari hukum pangkat disertai tiga contoh evaluasi dan perbandingan dua "
        "basis berbeda pada masukan yang sama. Basis negatif menghasilkan nilai yang tidak "
        "terdefinisi pada banyak x rasional sehingga ditolak, dan basis satu menghasilkan fungsi "
        "konstan yang tidak memiliki invers.",
        "Bab 4 buku ini menyediakan hukum pangkat yang menjadi dasar seluruh sifat fungsi ini, dan "
        "inversnya dibahas pada subbab C sementara turunannya dikerjakan di Buku 04 Bab 6.",
        "Menulis (−2)ˣ sebagai fungsi eksponensial yang terdefinisi di seluruh ℝ; menyamakan aˣ "
        "dengan xᵃ; menyebut range fungsi peluruhan sebagai bilangan negatif karena basisnya pecahan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "eksponen rasional.",
    ),
    s(
        "Bilangan e dari pertumbuhan berkesinambungan",
        "Pembaca memahami asal bilangan e dari proses pertumbuhan yang dimampatkan menjadi berulang "
        "tanpa batas dan dapat memakai bentuk eˣ sebagai basis alami.",
        [
            "Bentuk (1 + 1/n)ⁿ yang mendekati e",
            "Nilai e ≈ 2,71828",
            "Makna pertumbuhan berkesinambungan",
            "Perbandingan majemuk diskret dengan majemuk kontinu",
            "Alasan e menjadi basis alami kalkulus",
        ],
        "Bilangan e adalah nilai yang didekati oleh (1 + 1/n)ⁿ ketika n membesar tanpa batas. "
        "Pertumbuhan berkesinambungan adalah pertumbuhan yang dimampatkan sehingga terjadi pada "
        "setiap saat. e ≈ 2,71828; bentuk (1 + 1/n)ⁿ dengan n ∈ ℕ; bentuk setara (1 + x/n)ⁿ yang "
        "mendekati eˣ untuk n yang besar.",
        "Hitung (1 + 1/n)ⁿ untuk n = 10, 100, 1000, dan 10000, amati nilai yang menetap di sekitar "
        "2,718, lalu pakai e sebagai basis fungsi eksponensial alami.",
        "Contoh: Nilai (1 + 1/10)¹⁰ ≈ 2,5937, (1 + 1/100)¹⁰⁰ ≈ 2,7048, (1 + 1/1000)¹⁰⁰⁰ ≈ 2,7169, dan "
        "(1 + 1/10000)¹⁰⁰⁰⁰ ≈ 2,7181 sehingga barisannya mendekati e ≈ 2,71828. Latihan: hitung (1 + "
        "1/100)¹⁰⁰ secara kasar dan bandingkan dengan e ≈ 2,71828.",
        "Perhitungan numerik (1 + 1/n)ⁿ untuk empat nilai n yang menaik, diikuti penjelasan intuitif "
        "mengapa nilainya tidak tumbuh tanpa batas. Penjelasan memakai pendekatan numerik, bukan "
        "bukti kekonvergenan barisan; bukti formalnya menuntut kemonotonan dan keterbatasan yang "
        "dibahas di Buku 29 Bab 4.",
        "Bab 23 buku ini memakai bentuk hasil bagi yang serupa ketika mendekati nilai turunan, dan "
        "kekonvergenan barisan yang menjamin keberadaan e dibuktikan di Buku 29 Bab 4.",
        "Menyebut e bernilai tepat 2,718 sehingga perhitungan lanjutan melenceng; mengira (1 + 1/n)ⁿ "
        "tumbuh tanpa batas; menukar eˣ dengan 10ˣ pada model pertumbuhan alami.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "eksponen rasional.",
    ),
    s(
        "ln x sebagai invers exp beserta pasangan domain dan range",
        "Pembaca dapat memakai logaritma natural sebagai invers fungsi eksponensial alami serta "
        "menentukan domain dan range keduanya dari hubungan invers tersebut.",
        [
            "Definisi ln x = y tepat bila eʸ = x",
            "Domain ln x yaitu x > 0 dengan range ℝ",
            "Domain eˣ yaitu ℝ dengan range (0, ∞)",
            "Sifat ln(eˣ) = x dan e^(ln x) = x",
            "Nilai ln 1 dan ln e",
        ],
        "Logaritma natural ln x adalah eksponen yang harus diberikan kepada e agar hasilnya x. Dua "
        "fungsi saling invers bila komposisi keduanya pada domain yang sesuai menghasilkan fungsi "
        "identitas. y = ln x setara dengan eʸ = x; ln(eˣ) = x untuk setiap x ∈ ℝ; e^(ln x) = x untuk "
        "setiap x > 0; ln 1 = 0 dan ln e = 1.",
        "Ubah bentuk logaritma menjadi bentuk eksponensial untuk menyelesaikan persamaan dan "
        "sebaliknya, lalu pakai pasangan identitas invers untuk menyederhanakan komposisi kedua "
        "fungsi.",
        "Contoh: Selesaikan eˣ = 7 dengan mengambil ln kedua ruas sehingga x = ln 7 ≈ 1,9459, lalu "
        "periksa e^1,9459 ≈ 7,00 yang cocok dengan ruas kanan persamaan. Latihan: selesaikan e^x = 10 "
        "lalu periksa hasilnya.",
        "Hubungan invers ditunjukkan lewat pasangan nilai numerik, disertai penentuan domain dan "
        "range kedua fungsi secara eksplisit. Numerus harus positif sehingga ln 0 dan ln dari "
        "bilangan negatif tidak terdefinisi pada bilangan real; penyelesaian persamaan logaritma "
        "wajib disertai pemeriksaan syarat itu.",
        "Bab 19 buku ini membahas invers secara umum beserta syarat sifat satu-ke-satu (injektivitas) "
        "yang menjamin keberadaannya, dan domain fungsi logaritma dipakai menentukan kekontinuan di "
        "Buku 03 Bab 13.",
        "Menulis ln(x + y) = ln x + ln y; menganggap domain ln x seluruh ℝ; menyimpulkan e^(ln x) = x "
        "berlaku juga untuk x negatif.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "eksponen rasional.",
    ),
    s(
        "Sifat logaritma dan perubahan basis",
        "Pembaca dapat menerapkan sifat logaritma pada hasil kali, hasil bagi, dan pangkat serta "
        "mengubah logaritma sebarang basis menjadi logaritma natural.",
        [
            "Sifat ln(xy) = ln x + ln y",
            "Sifat ln(x/y) = ln x − ln y",
            "Sifat ln(xⁿ) = n ln x untuk x > 0",
            "Rumus perubahan basis log_b x = ln x/ln b",
            "Penerapan pada basis 10 dan basis 2",
        ],
        "Sifat logaritma adalah aturan yang mengubah operasi pada numerus menjadi operasi pada hasil "
        "logaritma. Perubahan basis adalah penulisan ulang logaritma dari satu basis ke basis lain "
        "memakai perbandingan logaritma natural. log_b x dengan b > 0 dan b ≠ 1; lambang log x tanpa "
        "basis sering berarti basis 10; ln untuk basis e; syarat x > 0 berlaku pada seluruh bentuk.",
        "Turunkan dari eᵘeᵛ = e^(u+v): bila u = ln x dan v = ln y maka xy = eᵘ⁺ᵛ sehingga ln(xy) = u "
        "+ v, dan untuk perubahan basis pakai log_b x = ln x/ln b.",
        "Contoh: Hitung log₂ 5 = ln 5/ln 2 ≈ 1,6094/0,6931 ≈ 2,3219, lalu periksa 2^2,3219 ≈ 5,00 "
        "yang sesuai dengan definisi logaritma basis dua. Latihan: hitung log₃ 7 dan periksa dengan 3 "
        "pangkat hasilnya.",
        "Tiga sifat diturunkan dari hukum pangkat e, diikuti rumus perubahan basis dengan dua contoh "
        "hitung numerik yang diperiksa balik. Sifat penjumlahan hanya sah untuk x dan y positif; pada "
        "pangkat genap bentuk ln(x²) = 2 ln|x| memerlukan nilai mutlak agar tetap sah untuk x "
        "negatif.",
        "Bab 4 buku ini menyediakan hukum pangkat yang menjadi sumber sifat logaritma, dan bentuk "
        "ln|x| muncul kembali sebagai hasil integrasi 1/x di Buku 09 Bab 4.",
        "Menulis ln(x + y) sebagai ln x + ln y; menghilangkan nilai mutlak pada bentuk ln(x²) = 2 ln "
        "x; memakai perubahan basis dengan membagi ln b oleh ln x.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "eksponen rasional.",
    ),
    s(
        "Kasus batas: menganggap ln(x²) sama dengan 2 ln x tanpa nilai mutlak",
        "Pembaca dapat menunjukkan bahwa penyederhanaan ln(x²) = 2 ln x hanya sah untuk x positif "
        "lalu memperbaiki bentuknya dengan menyisipkan nilai mutlak.",
        [
            "Perbandingan domain kedua bentuk",
            "Contoh numerik pada x negatif",
            "Bentuk benar ln(x²) = 2 ln|x|",
            "Akibat galat pada penyelesaian persamaan dan pada hasil integrasi",
        ],
        "Penyederhanaan bersyarat adalah pengubahan bentuk yang sah hanya pada sebagian domain. Nilai "
        "mutlak di dalam logaritma memperluas keabsahan bentuk ke seluruh x tak nol. ln(x²) dengan "
        "domain x ≠ 0; bentuk 2 ln x dengan domain x > 0; bentuk benar 2 ln|x| dengan domain x ≠ 0.",
        "Bandingkan domain kedua ruas: karena x² > 0 untuk setiap x ≠ 0 sedangkan ln x menuntut x > "
        "0, sisipkan nilai mutlak agar domain ruas kanan menyamai ruas kiri.",
        "Contoh: Pada x = −2 diperoleh ln(x²) = ln 4 ≈ 1,386 sedangkan 2 ln x tidak terdefinisi; "
        "bentuk benar 2 ln|x| = 2 ln 2 ≈ 1,386 yang cocok dengan ruas kiri. Latihan: jelaskan mengapa "
        "ln(x²) = 2 ln x gagal pada x = −3.",
        "Diagnosis lewat perbandingan domain dan satu nilai uji negatif, diikuti koreksi bentuk serta "
        "pernyataan syarat yang menyertainya. Koreksi ini berlaku untuk pangkat genap; pada pangkat "
        "ganjil seperti ln(x³) = 3 ln x syarat x > 0 tetap diperlukan dan tidak dapat diganti nilai "
        "mutlak begitu saja.",
        "Bab 1 buku ini memperkenalkan peran nilai mutlak pada bentuk √(x²), Bab 4 melatih "
        "penulisannya pada ekspresi akar, dan hasil integrasi 1/x yang benar dituliskan ln|x| + C di "
        "Buku 09 Bab 4.",
        "Menulis ln(x²) = 2 ln x tanpa syarat apa pun; membuang nilai mutlak setelah mengintegralkan "
        "1/x; menganggap penyisipan nilai mutlak mengubah nilai fungsi pada x positif.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "eksponen rasional.",
    ),
)
