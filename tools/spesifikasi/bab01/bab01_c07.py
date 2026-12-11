# -*- coding: utf-8 -*-
"""bab01_c07.py — Bab 7 Buku 01: Pecahan aljabar rasional dan domainnya."""

from _umum import bab, s

BAB = bab(
    "Pecahan aljabar rasional dan domainnya",
    "Pecahan aljabar dikerjakan sebagai operasi yang selalu bersyarat, mulai dari penentuan KPK "
    "penyebut, pembatalan faktor sekutu, sampai penataan pecahan bersusun menjadi satu pecahan "
    "tunggal, dan pembaca dapat menyederhanakan ekspresi rasional, menjumlahkan dan mengalikan "
    "pecahan berpenyebut berbeda, serta menuliskan syarat domain pada setiap langkah, dan grafik "
    "fungsi rasional, limit, dan penguraian pecahan parsial untuk keperluan integrasi tidak "
    "disentuh.",
    s(
        "Penyebut bernilai nol dan penentuan domain keabsahan",
        "Pembaca dapat menentukan domain sebuah ekspresi rasional dengan menyelesaikan syarat "
        "penyebut tidak nol sebelum melakukan operasi apa pun pada bentuk itu.",
        [
            "Syarat penyebut ≠ 0",
            "Penyelesaian persamaan penyebut untuk menemukan nilai terlarang",
            "Penulisan domain sebagai ℝ tanpa titik-titik terlarang",
            "Kasus penyebut yang tidak pernah bernilai nol",
        ],
        "Domain keabsahan ekspresi rasional adalah himpunan nilai peubah yang membuat penyebut tidak "
        "bernilai nol sehingga ekspresi itu terdefinisi dengan baik. Q(x) ≠ 0 sebagai syarat domain; "
        "x ≠ c untuk menandai nilai terlarang; domain ditulis dalam notasi interval atau sebagai ℝ "
        "tanpa titik tertentu.",
        "Samakan penyebut dengan nol, selesaikan persamaan yang muncul, lalu keluarkan seluruh "
        "akarnya dari domain; bila penyebut selalu positif, domainnya seluruh ℝ.",
        "Contoh: Ekspresi (x + 1)/(x² − 9) mensyaratkan x² − 9 ≠ 0 sehingga x ≠ 3 dan x ≠ −3, dengan "
        "domain (−∞, −3) ∪ (−3, 3) ∪ (3, ∞). Latihan: tentukan domain (x + 2)/(x² − 16).",
        "Penentuan domain untuk tiga bentuk penyebut berbeda, termasuk penyebut kuadrat dan penyebut "
        "berupa hasil kali dua faktor linear. Pembilang tidak memengaruhi domain; penyederhanaan "
        "tidak boleh menghapus nilai terlarang dari ekspresi asal meskipun faktor yang membuatnya nol "
        "ikut tercoret.",
        "Bab 3 buku ini memakai pembuat nol penyebut sebagai titik partisi garis bilangan, dan domain "
        "alami fungsi ditentukan dengan cara serupa di Buku 03 Bab 3.",
        "Menentukan domain dari bentuk yang sudah disederhanakan; memasukkan pembuat nol penyebut ke "
        "dalam domain; menganggap penyebut x² + 1 membuat ekspresi tidak terdefinisi.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai mutlak sebagai jarak.",
    ),
    s(
        "KPK penyebut untuk penjumlahan dan pengurangan pecahan",
        "Pembaca dapat menentukan kelipatan persekutuan terkecil dari beberapa penyebut polinomial "
        "lalu menyamakan pecahan sebelum menjumlah atau menguranginya.",
        [
            "Faktorisasi setiap penyebut",
            "Pembentukan KPK dari faktor berpangkat tertinggi",
            "Pengali pelengkap tiap pecahan",
            "Penyatuan pembilang",
            "Penyederhanaan hasil akhir",
        ],
        "KPK penyebut adalah polinomial berderajat terkecil yang habis dibagi oleh setiap penyebut. "
        "Menyamakan penyebut berarti mengalikan pembilang dan penyebut tiap pecahan dengan faktor "
        "pelengkapnya. KPK ditulis sebagai hasil kali faktor berbeda berpangkat tertinggi; pecahan "
        "a/P(x) dan b/Q(x) dengan pengali pelengkap Q(x) dan P(x).",
        "Faktorkan penyebut, ambil setiap faktor dengan pangkat tertingginya sebagai KPK, lalu "
        "terapkan a/P + b/Q = (aQ + bP)/(PQ) setelah pengali pelengkap masuk.",
        "Contoh: Jumlahkan 1/(x − 1) + 2/(x² − 1): karena x² − 1 = (x − 1)(x + 1), KPK-nya (x − 1)(x "
        "+ 1) sehingga hasilnya (x + 1 + 2)/(x² − 1) = (x + 3)/(x² − 1). Latihan: jumlahkan 1/(x + 1) "
        "+ 3/(x² − 1).",
        "Prosedur lima langkah pada contoh dengan tiga pecahan berpenyebut berbeda, ditutup "
        "pemeriksaan ulang lewat substitusi satu nilai peubah. Semua penyebut harus terfaktor penuh "
        "lebih dulu; bila dua penyebut memuat faktor yang sama, pangkat tertinggi yang dipakai, bukan "
        "hasil kali mentah keduanya.",
        "Bab 6 buku ini menyediakan faktorisasi yang menjadi dasar pembentukan KPK, dan pecahan hasil "
        "penjumlahan diuraikan kembali menjadi pecahan parsial di Buku 11 Bab 6.",
        "Menjumlahkan pembilang dengan pembilang dan penyebut dengan penyebut secara terpisah; "
        "memakai hasil kali kedua penyebut padahal KPK lebih kecil; lupa mendistribusikan tanda "
        "negatif pada pembilang kedua.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai mutlak sebagai jarak.",
    ),
    s(
        "Penyederhanaan dan pembatalan faktor sekutu",
        "Pembaca dapat menyederhanakan pecahan rasional dengan membatalkan faktor sekutu pada "
        "pembilang dan penyebut serta menuliskan syarat yang menyertai pembatalan itu.",
        [
            "Faktorisasi pembilang dan penyebut",
            "Pembatalan faktor yang sama",
            "Perbedaan membatalkan faktor dengan membatalkan suku",
            "Penulisan syarat x ≠ c setelah pembatalan dilakukan",
        ],
        "Faktor sekutu adalah faktor yang muncul baik pada pembilang maupun pada penyebut. Pembatalan "
        "sah hanya untuk faktor sekutu, bukan untuk suku yang sedang dijumlahkan. (x − a)/(x − a) = 1 "
        "dengan syarat x ≠ a; hasil penyederhanaan ditulis berdampingan dengan pernyataan syarat yang "
        "tetap berlaku.",
        "Faktorkan kedua bagian, coret faktor sekutu, lalu tuliskan syarat x ≠ c untuk setiap faktor "
        "yang dicoret walaupun faktor itu tidak lagi tampak pada hasil akhir.",
        "Contoh: Sederhanakan (x² − 4)/(x² − 5x + 6) = ((x − 2)(x + 2))/((x − 2)(x − 3)) = (x + 2)/(x "
        "− 3) dengan syarat tetap x ≠ 2 dan x ≠ 3. Latihan: sederhanakan (x² − 9)/(x² + x − 12) "
        "beserta syarat domainnya.",
        "Tiga contoh penyederhanaan dengan tingkat kesulitan menaik, masing-masing ditutup pernyataan "
        "domain hasil yang lengkap. Pembatalan tidak mengubah nilai ekspresi pada domainnya, tetapi "
        "mengubah domain bila syaratnya dibuang; hasil sederhana dan ekspresi asal bukan fungsi yang "
        "identik.",
        "Bab 21 buku ini membahas akibat pembatalan faktor sekutu terhadap lubang grafik, dan "
        "penyederhanaan yang sama dipakai menyiapkan limit bentuk 0/0 di Buku 03 Bab 5.",
        "Mencoret suku x² dari pembilang dan penyebut tanpa memfaktorkan; membuang syarat x ≠ 2 "
        "setelah faktornya tercoret; menyederhanakan sebelum kedua bagian difaktorkan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai mutlak sebagai jarak.",
    ),
    s(
        "Pecahan bersusun dan penataan ulang bentuknya",
        "Pembaca dapat menyederhanakan pecahan bersusun dengan mengalikan pembilang dan penyebut "
        "memakai KPK seluruh penyebut kecil yang muncul di dalamnya.",
        [
            "Bentuk pecahan di dalam pecahan",
            "Metode KPK untuk menghapus pecahan kecil",
            "Metode penyederhanaan bertahap lewat pembagian pecahan",
            "Kasus yang memuat selisih kuadrat",
        ],
        "Pecahan bersusun adalah pecahan yang pembilang atau penyebutnya masih memuat pecahan lain. "
        "Menata ulang berarti menuliskannya sebagai satu pecahan tunggal tanpa pecahan kecil. (1/x + "
        "1/y)/(1/x − 1/y) sebagai contoh bentuk bersusun; KPK penyebut kecil xy dipakai sebagai "
        "pengali pembilang sekaligus penyebut.",
        "Kalikan pembilang dan penyebut dengan KPK semua penyebut kecil: ((1/x + 1/y) · xy)/((1/x − "
        "1/y) · xy) = (y + x)/(y − x) dengan syarat x, y ≠ 0 dan x ≠ y.",
        "Contoh: Sederhanakan (1 + 1/x)/(1 − 1/x²) dengan mengalikan x² sehingga diperoleh (x² + "
        "x)/(x² − 1) = (x(x + 1))/((x − 1)(x + 1)) = x/(x − 1) dengan syarat x ≠ 0, x ≠ 1, dan x ≠ "
        "−1. Latihan: sederhanakan (1 − 1/x)/(1 + 1/x).",
        "Dua metode dikerjakan pada contoh yang sama untuk menunjukkan kesetaraan hasilnya, disertai "
        "penyederhanaan akhir dan daftar syarat keabsahan. Pengali KPK tidak boleh bernilai nol; "
        "seluruh syarat keabsahan pecahan kecil dipertahankan dan digabungkan menjadi syarat hasil "
        "akhir.",
        "Bab 4 buku ini menyediakan pengali bernilai satu yang dipakai di sini, Bab 23 buku ini "
        "memakainya pada hasil bagi beda hingga, dan bentuk serupa muncul saat menurunkan turunan "
        "fungsi rasional di Buku 04 Bab 5.",
        "Mengalikan hanya pembilang dengan KPK; membatalkan x + 1 tanpa menuliskan syarat x ≠ −1; "
        "mengerjakan pecahan bersusun dari atas tanpa menyamakan penyebut kecil lebih dulu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai mutlak sebagai jarak.",
    ),
    s(
        "Kasus batas: menyederhanakan tanpa menuliskan syarat domain",
        "Pembaca dapat menunjukkan bahwa penyederhanaan tanpa syarat domain menghasilkan fungsi yang "
        "berbeda dari fungsi asal serta membiasakan penulisan syarat di setiap langkah.",
        [
            "Perbandingan (x² − 1)/(x − 1) dengan x + 1 pada x = 1",
            "Akibat galat pada grafik dan pada evaluasi numerik",
            "Daftar periksa tiga langkah untuk mencegah galat yang sama",
        ],
        "Dua fungsi disebut sama bila domainnya identik dan nilainya identik pada setiap anggota "
        "domain. Penyederhanaan tanpa syarat melanggar kesamaan domain tersebut. f(x) = (x² − 1)/(x − "
        "1) dengan domain x ≠ 1; g(x) = x + 1 dengan domain ℝ; pernyataan f ≠ g meskipun f(x) = g(x) "
        "untuk setiap x ≠ 1.",
        "Tentukan domain ekspresi asal lebih dulu, lakukan pembatalan faktor, lalu tuliskan kembali "
        "domain asal pada hasil dan periksa dengan mengevaluasi titik yang dikecualikan.",
        "Contoh: F(x) = (x² − 1)/(x − 1) sama dengan x + 1 hanya untuk x ≠ 1; pada x = 1 nilai f "
        "tidak terdefinisi sedangkan g(1) = 2, sehingga grafik f berupa garis lurus berlubang di "
        "titik (1, 2). Latihan: tuliskan syarat domain (x² − 25)/(x − 5) sesudah disederhanakan.",
        "Satu contoh penuh yang memperlihatkan selisih domain, diikuti prosedur pemeriksaan yang "
        "dapat diulang pada bentuk rasional lain. Dalam konteks limit nilai di titik terlarang memang "
        "tidak dipakai sehingga penyederhanaan tetap berguna, tetapi untuk identitas fungsi syarat "
        "domain tidak boleh dibuang.",
        "Bab 3 buku ini menetapkan titik yang dikecualikan lewat analisis tanda dan lubang grafik "
        "akibat pembatalan dibahas tuntas pada Bab 21 buku ini, sedangkan diskontinuitas terhapuskan "
        "diklasifikasikan di Buku 03 Bab 9.",
        "Menulis (x² − 1)/(x − 1) = x + 1 tanpa syarat apa pun; menganggap penyederhanaan selalu "
        "menghasilkan fungsi identik; memeriksa hasil hanya pada satu nilai uji yang aman.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai mutlak sebagai jarak.",
    ),
)
