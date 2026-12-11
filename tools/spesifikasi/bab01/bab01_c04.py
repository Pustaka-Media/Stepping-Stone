# -*- coding: utf-8 -*-
"""bab01_c04.py — Bab 4 Buku 01: Eksponen rasional, sifat radikal, dan rasionalisasi konjugat."""

from _umum import bab, s

BAB = bab(
    "Eksponen rasional, sifat radikal, dan rasionalisasi konjugat",
    "Hukum pangkat diperluas dari eksponen bulat ke eksponen rasional, bentuk akar disederhanakan "
    "dengan syarat basis nonnegatif, dan perkalian sekawan dipakai untuk merasionalkan penyebut "
    "maupun pembilang, dan pembaca dapat berpindah antara bentuk akar dan pangkat rasional, "
    "menyederhanakan ekspresi radikal, serta merasionalkan dengan sekawan kuadrat atau sekawan "
    "akar pangkat tiga, dan bilangan kompleks dan limit berbentuk akar tidak masuk, dan bentuk "
    "tak tentu 0/0 tidak dikerjakan di sini. Tanpa bilangan kompleks dan tanpa limit berbentuk "
    "akar; rasionalisasi dibatasi pada bentuk prasyarat, sedangkan bentuk tak tentu 0/0 milik "
    "Buku 03 Bab 5.",
    s(
        "Hukum eksponen bulat dan perluasannya ke eksponen rasional",
        "Pembaca dapat menerapkan hukum pangkat pada eksponen bulat negatif maupun nol dan "
        "memperluasnya ke eksponen rasional m/n secara konsisten.",
        [
            "Hukum aᵐ · aⁿ = aᵐ⁺ⁿ dan (aᵐ)ⁿ = aᵐⁿ",
            "Makna a⁰ = 1 untuk a ≠ 0",
            "Makna a⁻ⁿ = 1/aⁿ",
            "Pengertian a^(m/n) = ⁿ√(aᵐ)",
            "Syarat basis pada penyebut eksponen genap",
        ],
        "Eksponen rasional adalah pangkat berbentuk m/n dengan m, n ∈ ℤ dan n > 0. Akar ke-n dari a "
        "adalah bilangan yang bila dipangkatkan n menghasilkan a. aᵐ, a⁰, dan a⁻ⁿ untuk pangkat "
        "bulat; a^(m/n) = ⁿ√(aᵐ) untuk pangkat rasional; √ untuk akar kuadrat; ³√ untuk akar pangkat "
        "tiga; syarat a > 0 bila n genap.",
        "Ubah semua radikal menjadi pangkat rasional, terapkan hukum penjumlahan dan perkalian "
        "eksponen pada basis yang sama, lalu kembalikan ke bentuk akar bila hasilnya lebih ringkas.",
        "Contoh: Sederhanakan 8^(2/3) sebagai (8^(1/3))² = 2² = 4, lalu 16^(−1/2) = 1/16^(1/2) = 1/4, "
        "sehingga hasil kali keduanya adalah 4 · 1/4 = 1. Latihan: sederhanakan 27^(2/3) dan "
        "25^(−1/2).",
        "Hukum dinyatakan lengkap dengan contoh numerik dan penjelasan mengapa basis negatif dilarang "
        "pada penyebut genap, tanpa bukti formal lewat kekonvergenan. Basis harus positif bila "
        "penyebut eksponen genap; bentuk 0⁰ tidak terdefinisi dan pangkat negatif dari nol juga tidak "
        "terdefinisi sehingga harus dikeluarkan dari domain.",
        "Bab 5 buku ini memakai hukum pangkat saat membagi polinomial dan antiturunan suku berpangkat "
        "rasional dikerjakan di Buku 09 Bab 1.",
        "Menghitung 16^(−1/2) sebagai −4; menulis (2³)² sebagai 2⁵ padahal hasilnya 2⁶ = 64; menyebut "
        "a⁰ = 0 untuk basis tak nol.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 kelengkapan garis real.",
    ),
    s(
        "Menyederhanakan akar dan syarat basis nonnegatif",
        "Pembaca dapat menyederhanakan bentuk akar dengan mengeluarkan faktor kuadrat sempurna sambil "
        "menjaga syarat nonnegatif pada ekspresi di dalam akar.",
        [
            "Aturan √(ab) = √a · √b untuk a, b ≥ 0",
            "Pengeluaran faktor kuadrat sempurna",
            "Penyatuan dua akar menjadi satu",
            "Syarat x ≥ 0 pada √x",
            "Perbedaan akar kuadrat dan akar pangkat tiga",
        ],
        "Faktor kuadrat sempurna adalah bilangan atau ekspresi yang merupakan kuadrat dari bentuk "
        "lain, misalnya 4, 9, atau x². Bentuk akar sederhana tidak lagi memuat faktor kuadrat "
        "sempurna di dalam tanda akar. √(x²) = |x| dan √(4x²) = 2|x| untuk akar kuadrat; ³√(x³) = x "
        "tanpa nilai mutlak; syarat x ≥ 0 ditulis terpisah dari hasil penyederhanaan.",
        "Faktorkan isi akar menjadi kuadrat sempurna kali sisanya: √72 = √(36 · 2) = 6√2; untuk "
        "peubah, √(x⁴y²) = x²|y| karena x⁴ dan y² selalu nonnegatif.",
        "Contoh: Sederhanakan √(50x³): tulis √(25x² · 2x) = 5|x|√(2x), dan bila soal menjamin x ≥ 0 "
        "hasilnya menjadi 5x√(2x) tanpa tanda nilai mutlak. Latihan: sederhanakan √(72x⁵) dengan "
        "menuliskan syarat tanda.",
        "Prosedur faktorisasi isi akar disertai contoh dengan peubah, termasuk penulisan hasil "
        "memakai nilai mutlak ketika tanda peubah tidak diketahui. Pemecahan √(ab) = √a · √b hanya "
        "sah bila a dan b nonnegatif; pada basis negatif pemecahan itu menghasilkan nilai yang salah "
        "dan harus ditolak.",
        "Bab 1 buku ini sudah memperkenalkan galat √(x²) = x dan Bab 23 memakai konjugat akar pada "
        "hasil bagi beda hingga, sedangkan bentuk akar dalam geometri ruang muncul di Buku 15 Bab 3.",
        "Memecah √(a + b) menjadi √a + √b; menulis √(x²) = x tanpa nilai mutlak; menyamakan ³√(x³) "
        "dengan |x| padahal akar pangkat tiga menerima basis negatif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 kelengkapan garis real.",
    ),
    s(
        "Sekawan kuadrat dan pola selisih kuadrat untuk merasionalkan",
        "Pembaca dapat merasionalkan penyebut maupun pembilang yang memuat jumlah atau selisih dua "
        "akar kuadrat dengan mengalikan sekawannya.",
        [
            "Sekawan dari a + √b dan a − √b",
            "Pola (a + √b)(a − √b) = a² − b",
            "Rasionalisasi penyebut berbentuk √a ± √b",
            "Rasionalisasi pembilang sebagai persiapan limit aljabar",
        ],
        "Sekawan kuadrat dari a + √b adalah a − √b. Rasionalisasi adalah proses menghilangkan tanda "
        "akar dari penyebut atau pembilang dengan mengalikan bentuk sekawan yang sesuai. Pasangan a + "
        "√b dan a − √b; hasil kali sekawan a² − b; pengali berbentuk (a − √b)/(a − √b) yang nilainya "
        "satu untuk a ≠ √b.",
        "Kalikan pembilang dan penyebut dengan sekawan penyebut: 1/(√5 − √2) = (√5 + √2)/((√5)² − "
        "(√2)²) = (√5 + √2)/3.",
        "Contoh: Rasionalkan 6/(3 − √3) menjadi 6(3 + √3)/(9 − 3) = (18 + 6√3)/6 = 3 + √3; "
        "pemeriksaan numerik 6/(3 − 1,732) ≈ 4,732 cocok dengan 3 + 1,732. Latihan: rasionalkan 4/(2 "
        "− √2).",
        "Prosedur lengkap dengan dua contoh, termasuk penyederhanaan pecahan akhir dan penjelasan "
        "mengapa nilai ekspresi tidak berubah karena pengalinya bernilai satu. Sekawan kuadrat hanya "
        "menghilangkan akar berderajat dua; akar pangkat tiga memerlukan pengali berbeda yang dibahas "
        "pada subbab D, dan penyebut hasil tidak boleh nol.",
        "Bab 7 buku ini memakai pengali bernilai satu yang sama saat menata pecahan bersusun, dan "
        "teknik konjugat untuk menghitung limit bentuk akar dikerjakan di Buku 03 Bab 5.",
        "Mengalikan hanya penyebut dengan sekawan sehingga nilai ekspresi berubah; menulis (√5 + "
        "√2)(√5 − √2) = 5 − √2; lupa menyederhanakan pecahan pada langkah terakhir.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 kelengkapan garis real.",
    ),
    s(
        "Sekawan akar pangkat tiga dan pola jumlah pangkat",
        "Pembaca dapat merasionalkan penyebut yang memuat akar pangkat tiga dengan memakai identitas "
        "selisih dan jumlah pangkat tiga.",
        [
            "Identitas a³ − b³ = (a − b)(a² + ab + b²)",
            "Pengali trinomial untuk ³√a − ³√b",
            "Kasus penyebut ³√a tunggal",
            "Penerapan pada beda hingga yang memuat selisih kubik",
        ],
        "Sekawan pangkat tiga dari ³√a − ³√b adalah trinomial (³√a)² + ³√(ab) + (³√b)² yang hasil "
        "kalinya dengan bentuk semula menghasilkan selisih a − b. ³√x untuk akar pangkat tiga; (³√x)² "
        "ditulis ³√(x²); identitas a³ ± b³ bersama faktor trinomialnya yang bertanda tengah "
        "berlawanan.",
        "Kalikan dengan trinomial yang sama pada pembilang dan penyebut: (³√a − ³√b)(³√(a²) + ³√(ab) "
        "+ ³√(b²)) = a − b.",
        "Contoh: Rasionalkan 1/(³√5 − ³√2) dengan pengali ³√25 + ³√10 + ³√4 sehingga hasilnya (³√25 + "
        "³√10 + ³√4)/(5 − 2) = (³√25 + ³√10 + ³√4)/3. Latihan: rasionalkan 1/(³√2 − 1) dengan pengali "
        "jumlah kuadrat tiga suku.",
        "Penurunan pengali yang tepat dari identitas pangkat tiga disertai satu contoh penuh; akar "
        "berderajat empat ke atas tidak dibahas. Akar pangkat tiga terdefinisi untuk basis negatif "
        "sehingga syarat nonnegatif tidak diperlukan; untuk akar pangkat empat pola pengalinya "
        "berbeda dan berada di luar bab ini.",
        "Bab 6 buku ini memakai identitas pangkat tiga yang sama untuk memfaktorkan polinomial, dan "
        "penyederhanaan selisih kubik pada hasil bagi beda hingga muncul di Buku 04 Bab 2.",
        "Memakai sekawan kuadrat ³√a + ³√b untuk akar pangkat tiga sehingga akarnya tidak hilang; "
        "salah menuliskan tanda suku tengah pada trinomial jumlah pangkat tiga.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 kelengkapan garis real.",
    ),
    s(
        "Kasus batas: meniadakan akar tanpa memeriksa tanda basis",
        "Pembaca dapat mendeteksi galat penghilangan tanda akar yang mengabaikan tanda basis lalu "
        "memperbaikinya dengan nilai mutlak atau syarat domain.",
        [
            "Contoh √(x²) = x yang gagal untuk x negatif",
            "Bentuk √(x² − 4x + 4) yang harus menjadi |x − 2|",
            "Kasus akar pangkat tiga yang bebas nilai mutlak",
            "Penetapan domain sebelum menyederhanakan",
        ],
        "Basis akar adalah ekspresi yang terletak di dalam tanda radikal. Penghilangan akar yang sah "
        "menuntut kepastian tanda basis atau penulisan hasil dalam bentuk nilai mutlak. √(x²) = |x|; "
        "√((x − 2)²) = |x − 2|; ³√(x³) = x untuk setiap x ∈ ℝ; syarat x ≥ 2 sebagai contoh jaminan "
        "tanda.",
        "Tentukan tanda isi akar lebih dulu: bila √((x − 2)²) dilepas menjadi x − 2, tambahkan nilai "
        "mutlak, lalu uji dengan x = 0 sehingga √4 = 2 = |0 − 2|.",
        "Contoh: Pada x = −3 diperoleh √(x²) = √9 = 3 sedangkan x = −3, sehingga pernyataan √(x²) = x "
        "jelas salah; bentuk benar √(x²) = |x| memberi 3 dan tetap cocok untuk x = 3. Latihan: "
        "jelaskan mengapa √((−5)²) = 5 dan bukan −5.",
        "Tiga contoh diagnosis dengan koreksi penuh dan pemeriksaan numerik pada x negatif; tanpa "
        "pembuktian formal sifat akar. Nilai mutlak boleh dilepas hanya bila soal menjamin x berada "
        "pada wilayah yang membuat hasil pelepasan tetap tidak negatif.",
        "Bab 1 buku ini memperkenalkan galat ini pada tingkat himpunan bilangan dan Bab 2 memakai |x| "
        "sebagai jarak, sedangkan perlakuan |x| pada kekontinuan fungsi dibahas di Buku 03 Bab 10.",
        "Melepas nilai mutlak agar jawaban tampak sederhana; menganggap ³√(x³) juga memerlukan nilai "
        "mutlak; menyederhanakan tanpa menuliskan domain yang menjamin keabsahannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 kelengkapan garis real.",
    ),
)
