# -*- coding: utf-8 -*-
"""bab01_c05.py — Bab 5 Buku 01: Struktur polinomial, pembagian, dan teorema sisa."""

from _umum import bab, s

BAB = bab(
    "Struktur polinomial, pembagian, dan teorema sisa",
    "Struktur polinomial dikenalkan lewat suku, koefisien, dan derajat, lalu dilengkapi algoritma "
    "pembagian bersusun dan sintetik Horner serta teorema sisa dan teorema faktor sebagai alat "
    "uji akar, dan pembaca dapat membagi polinomial dengan dua cara, menyimpulkan sisa cukup dari "
    "evaluasi P(c), dan mendaftar akar rasional kandidat sebelum memfaktorkan, dan faktorisasi "
    "atas bilangan kompleks dan turunan polinomial tidak dikerjakan, sedangkan aturan tanda "
    "Descartes dipakai sebagai alat hitung dan bukan sebagai sesuatu yang dibuktikan.",
    s(
        "Suku, koefisien, derajat, dan bentuk umum polinomial",
        "Pembaca dapat mengenali struktur polinomial satu peubah, menyebut derajat serta koefisien "
        "utamanya, dan membedakan polinomial dari ekspresi rasional.",
        [
            "Bentuk umum P(x) = aₙxⁿ + a₁x + a₀ dengan n bulat tak negatif",
            "Pengertian derajat dan koefisien utama",
            "Suku konstan",
            "Polinomial monik",
            "Pembeda polinomial dari pecahan rasional",
        ],
        "Polinomial satu peubah adalah jumlah berhingga suku berbentuk aₖxᵏ dengan k bilangan bulat "
        "tak negatif. Derajat adalah pangkat tertinggi yang koefisiennya tak nol, dan koefisien utama "
        "adalah koefisien suku tersebut. P(x) untuk polinomial; aₙ, a₁, a₀ untuk koefisien; n untuk "
        "derajat dengan syarat aₙ ≠ 0; polinomial nol tidak diberi derajat.",
        "Susun polinomial menurut pangkat menurun, baca derajat dari suku pertama yang koefisiennya "
        "tak nol, dan baca konstanta dari suku yang tidak memuat peubah.",
        "Contoh: Pada P(x) = 4x⁵ − 2x³ + 7x − 1 derajatnya 5, koefisien utamanya 4, koefisien x² "
        "bernilai 0 karena sukunya tidak muncul, dan suku konstannya −1. Latihan: sebutkan derajat, "
        "koefisien utama, dan koefisien x² pada 3x⁴ − x² + 5.",
        "Pengenalan struktur disertai latihan menunjuk derajat dan koefisien tiap suku; operasi "
        "pembagian belum dikerjakan dan ditunda ke subbab B. Koefisien dianggap bilangan real dan "
        "eksponen harus bulat tak negatif sehingga bentuk seperti √x dan 1/x bukan polinomial.",
        "Bab 4 buku ini menyediakan hukum pangkat yang menjamin bentuk aₖxᵏ, dan pembagian polinomial "
        "sebagai langkah awal pecahan parsial dibahas di Buku 11 Bab 6.",
        "Menyebut 1/x sebagai polinomial berderajat −1; membaca derajat dari suku terakhir yang "
        "tertulis; menganggap suku berkoefisien nol ikut menaikkan derajat.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan rasional dan irasional.",
    ),
    s(
        "Pembagian bersusun dan pembagian sintetik Horner",
        "Pembaca dapat membagi polinomial secara bersusun maupun dengan skema sintetik Horner lalu "
        "menuliskan hasil sebagai hasil tambah sisa atas pembagi.",
        [
            "Langkah pembagian bersusun",
            "Skema sintetik untuk pembagi x − c",
            "Penataan koefisien termasuk pengisian suku yang hilang",
            "Perbandingan kesetaraan hasil kedua cara",
        ],
        "Hasil bagi adalah polinomial yang diperoleh dari pembagian, sisa adalah polinomial "
        "berderajat lebih rendah daripada pembagi, dan skema Horner adalah tata letak koefisien untuk "
        "pembagian sintetik. P(x) = (x − c)H(x) + S dengan S berupa konstanta untuk pembagi linear; "
        "koefisien dituliskan menurun dan suku yang hilang diisi angka 0.",
        "Sintetik: turunkan koefisien utama, kalikan dengan c, tambahkan ke koefisien berikutnya, dan "
        "ulangi sampai habis; angka terakhir adalah sisa sedangkan baris di atasnya adalah koefisien "
        "hasil bagi.",
        "Contoh: Bagi P(x) = 2x³ − 3x² + 0x + 4 oleh x − 2 secara sintetik dengan c = 2: baris "
        "koefisien 2, 1, 2, 8 memberi hasil bagi 2x² + x + 2 dan sisa 8. Latihan: bagi 2x³ + x² − 4x "
        "+ 1 oleh x − 1 dengan pembagian sintetik.",
        "Kedua metode dikerjakan penuh pada contoh yang sama agar hasilnya dapat diperiksa silang; "
        "bukti teorema pembagian yang abstrak tidak diberikan. Skema sintetik hanya berlaku untuk "
        "pembagi linear berbentuk x − c; pembagi kuadrat atau pembagi dengan koefisien utama bukan "
        "satu memerlukan pembagian bersusun.",
        "Bab 3 buku ini memakai faktorisasi hasil pembagian untuk menyusun tabel tanda, dan pembagian "
        "yang sama menjadi syarat penguraian pecahan parsial di Buku 11 Bab 7.",
        "Melupakan suku yang hilang sehingga seluruh kolom bergeser; memakai c = −2 untuk pembagi x − "
        "2; menganggap angka terakhir sebagai bagian hasil bagi.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan rasional dan irasional.",
    ),
    s(
        "Teorema sisa dan teorema faktor",
        "Pembaca dapat menentukan sisa pembagian oleh x − c cukup dengan mengevaluasi P(c) serta "
        "memutuskan apakah x − c merupakan faktor polinomial itu.",
        [
            "Pernyataan teorema sisa",
            "Teorema faktor sebagai akibat langsungnya",
            "Sisa pembagian oleh ax − b",
            "Verifikasi faktor lewat substitusi",
            "Pemakaian keduanya pada polinomial berderajat tinggi",
        ],
        "Teorema sisa menyatakan sisa pembagian P(x) oleh x − c sama dengan P(c). Teorema faktor "
        "menyatakan x − c merupakan faktor P(x) tepat bila P(c) = 0. P(c) untuk nilai polinomial di "
        "c; x − c sebagai pembagi linear; sisa ditulis S = P(c); untuk pembagi ax − b sisanya P(b/a) "
        "dengan a ≠ 0.",
        "Substitusikan c ke P: dari P(x) = (x − c)H(x) + S diperoleh P(c) = 0 · H(c) + S = S, dan "
        "bila S = 0 maka P(x) = (x − c)H(x) sehingga x − c faktor.",
        "Contoh: Untuk P(x) = x³ − 4x² + x + 6 diperoleh P(2) = 8 − 16 + 2 + 6 = 0 sehingga x − 2 "
        "faktor, dan P(−1) = −1 − 4 − 1 + 6 = 0 sehingga x + 1 juga faktor dengan faktor ketiga x − "
        "3. Latihan: tentukan sisa pembagian x³ − 2x + 4 oleh x + 2 memakai teorema sisa.",
        "Pernyataan diturunkan langsung dari bentuk P(x) = (x − c)H(x) + S tanpa mengulang pembagian, "
        "disertai tiga contoh penerapan berbeda. Pembagi harus linear; untuk pembagi kuadrat sisa "
        "berbentuk px + q sehingga diperlukan dua persamaan dan teorema sisa tunggal tidak mencukupi.",
        "Bab 6 buku ini meneruskan faktor yang ditemukan menjadi faktorisasi tuntas, dan akar "
        "polinomial sebagai pembuat nol grafik dianalisis di Buku 06 Bab 2.",
        "Menyamakan sisa pembagian oleh x − c dengan P(−c); menyimpulkan x − c faktor hanya karena "
        "P(c) mendekati nol; memakai teorema sisa pada pembagi kuadrat tanpa penyesuaian.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan rasional dan irasional.",
    ),
    s(
        "Uji akar rasional dan penyaringan kandidatnya",
        "Pembaca dapat mendaftar kandidat akar rasional sebuah polinomial berkoefisien bulat lalu "
        "menyaringnya lewat substitusi atau pembagian sintetik.",
        [
            "Pernyataan uji akar rasional p/q",
            "Faktor dari konstanta dan dari koefisien utama",
            "Penyaringan kandidat memakai teorema sisa",
            "Kasus polinomial monik",
            "Batas metode saat seluruh kandidat gagal",
        ],
        "Akar rasional adalah solusi berbentuk p/q dengan p, q ∈ ℤ dan q ≠ 0. Uji akar rasional "
        "membatasi p sebagai pembagi konstanta a₀ dan q sebagai pembagi koefisien utama aₙ. Kandidat "
        "ditulis x = ± p/q dengan p pembagi a₀ dan q pembagi aₙ; daftar kandidat dinyatakan sebagai "
        "himpunan, misalnya {±1, ±3, ±1/2, ±3/2}.",
        "Daftarkan pembagi a₀ dan aₙ, bentuk semua rasio ±p/q yang sudah disederhanakan, uji satu per "
        "satu sampai diperoleh nilai nol, lalu bagi polinomial dengan faktor yang ditemukan.",
        "Contoh: Untuk P(x) = 2x³ − 3x² − 8x − 3 kandidatnya ±1, ±3, ±1/2, ±3/2; P(1) = −12 sedangkan "
        "P(3) = 54 − 27 − 24 − 3 = 0 sehingga x − 3 faktor dan hasil baginya 2x² + 3x + 1 = (2x + "
        "1)(x + 1). Latihan: sebutkan kandidat akar rasional 3x³ − 2x² − 7x + 2.",
        "Pendaftaran seluruh kandidat untuk satu contoh, penyaringan sampai akar ditemukan, lalu "
        "penurunan derajat polinomial dengan pembagian. Seluruh koefisien harus bilangan bulat; bila "
        "akarnya irasional atau kompleks, semua kandidat gagal dan metode faktorisasi pada Bab 6 yang "
        "dipakai.",
        "Bab 3 buku ini memakai akar yang ditemukan sebagai titik partisi tabel tanda, dan banyaknya "
        "akar real menentukan bentuk grafik yang dianalisis di Buku 06 Bab 5.",
        "Melupakan kandidat negatif dan pecahan; tidak menyederhanakan rasio p/q sehingga daftar "
        "memuat duplikat; berhenti menyelidiki setelah satu kandidat gagal.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan rasional dan irasional.",
    ),
    s(
        "Kasus batas: membatasi banyaknya akar dengan aturan tanda Descartes",
        "Pembaca dapat memakai aturan tanda Descartes untuk membatasi banyaknya akar positif dan akar "
        "negatif sebelum menguji kandidat satu per satu.",
        [
            "Banyaknya perubahan tanda pada P(x) sebagai batas akar positif",
            "Perubahan tanda pada P(−x) sebagai batas akar negatif",
            "Pengurangan dengan kelipatan dua",
            "Penafsiran kekurangan akar sebagai kompleks",
        ],
        "Perubahan tanda adalah pergantian dari koefisien positif ke negatif atau sebaliknya pada "
        "urutan pangkat menurun. Aturan tanda Descartes membatasi banyaknya akar positif memakai "
        "jumlah perubahan itu. P(x) dan P(−x) sebagai dua bentuk yang dibandingkan; v₊ untuk "
        "banyaknya perubahan tanda pada P(x); v₋ untuk banyaknya perubahan pada P(−x).",
        "Hitung v₊: banyaknya akar positif sama dengan v₊ atau v₊ − 2 atau v₊ − 4 sampai tidak "
        "negatif; ulangi perhitungan pada P(−x) untuk memperoleh batas akar negatif.",
        "Contoh: Pada P(x) = x³ − 4x² + x + 6 ada dua perubahan tanda sehingga akar positifnya 2 atau "
        "0, sedangkan P(−x) = −x³ − 4x² − x + 6 memiliki satu perubahan sehingga tepat ada satu akar "
        "negatif. Latihan: tentukan banyaknya akar positif paling banyak pada x³ − 3x² + 4 memakai "
        "aturan tanda Descartes.",
        "Penerapan aturan pada dua polinomial disertai kesimpulan banyaknya akar tiap jenis; aturan "
        "diterima sebagai pernyataan tanpa pembuktian. Koefisien nol dilewati ketika menghitung "
        "perubahan tanda; aturan hanya memberi batas atas sehingga pengujian kandidat tetap "
        "diperlukan untuk memastikan jumlahnya.",
        "Bab 6 buku ini memakai batas ini untuk menduga pasangan akar kompleks konjugat, dan jaminan "
        "keberadaan akar real dibahas lewat analisis kelengkapan di Buku 39 Bab 7.",
        "Menghitung koefisien nol sebagai perubahan tanda; menyimpulkan banyaknya akar pasti sama "
        "dengan v₊; lupa menyusun suku menurut pangkat menurun sebelum menghitung perubahan.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan rasional dan irasional.",
    ),
)
