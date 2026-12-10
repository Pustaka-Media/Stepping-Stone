# -*- coding: utf-8 -*-
"""bab01_c06.py — Bab 6 Buku 01: Faktorisasi lanjut dan akar kompleks konjugat."""

from _umum import bab, s

BAB = bab(
    "Faktorisasi lanjut dan akar kompleks konjugat",
    "Faktorisasi didorong sampai tuntas atas bilangan real dengan pola tingkat tinggi seperti "
    "pengelompokan serta selisih dan jumlah pangkat, lalu dijelaskan mengapa pasangan akar "
    "kompleks konjugat selalu membentuk faktor kuadrat real, dan pembaca mampu mengenali faktor "
    "kuadrat tak tereduksi dan menyusun polinomial berkoefisien real dari daftar akar yang "
    "diberikan, dan penguraian pecahan parsial lengkap tidak dikerjakan, dan teorema dasar "
    "aljabar hanya dinyatakan sebagai penjamin jumlah akar. Tanpa penguraian pecahan parsial "
    "lengkap yang milik Bab 7 dan tanpa pembuktian teorema dasar aljabar; teorema itu hanya "
    "dinyatakan lalu dipakai.",
    s(
        "Faktorisasi dengan pengelompokan dan pemisahan kuadrat",
        "Pembaca dapat memfaktorkan polinomial bersuku empat dengan pengelompokan serta mengenali "
        "pola selisih kuadrat yang tersembunyi di dalam kelompoknya.",
        [
            "Pengelompokan dua-dua pada polinomial derajat tiga",
            "Pengeluaran faktor persekutuan tiap kelompok",
            "Pola selisih kuadrat a² − b²",
            "Pola kuadrat sempurna a² ± 2ab + b²",
        ],
        "Pengelompokan adalah teknik memisahkan suku menjadi beberapa kelompok yang masing-masing "
        "memiliki faktor persekutuan. Pola selisih kuadrat adalah bentuk a² − b² yang selalu "
        "terfaktor menjadi (a − b)(a + b). ax³ + bx² + cx + d sebagai bentuk umum bersuku empat; (a − "
        "b)(a + b) untuk selisih kuadrat; (a ± b)² untuk kuadrat sempurna.",
        "Kelompokkan suku pertama dengan kedua serta ketiga dengan keempat, keluarkan faktor "
        "persekutuan tiap kelompok, lalu keluarkan binomial yang sama dari kedua kelompok itu.",
        "Contoh: Faktorkan x³ + 2x² + 3x + 6 = x²(x + 2) + 3(x + 2) = (x + 2)(x² + 3); faktor x² + 3 "
        "tak tereduksi atas ℝ karena diskriminannya 0 − 12 = −12. Latihan: faktorkan x³ + 3x² + 2x + "
        "6 dengan pengelompokan.",
        "Tiga pola dikerjakan penuh pada contoh berkoefisien sederhana dan setiap hasil ditutup "
        "verifikasi lewat perkalian balik. Pengelompokan berhasil hanya bila binomial hasil kedua "
        "kelompok sama; bila tidak sama, urutan suku boleh ditata ulang atau metode pada subbab B "
        "dipakai.",
        "Bab 3 buku ini memakai hasil faktorisasi sebagai titik partisi tabel tanda, dan faktor "
        "kuadrat tak tereduksi muncul lagi sebagai penyebut pecahan parsial di Buku 11 Bab 6.",
        "Mengeluarkan faktor persekutuan dengan tanda yang salah pada kelompok kedua; menganggap x² + "
        "3 masih terpecah atas bilangan real; tidak memeriksa hasil dengan perkalian balik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "pertidaksamaan linear.",
    ),
    s(
        "Pola selisih dan jumlah pangkat tinggi",
        "Pembaca dapat memfaktorkan selisih dan jumlah pangkat tiga maupun pangkat empat memakai "
        "identitas baku lalu mengenali faktor yang masih tersisa.",
        [
            "Identitas a³ − b³ dan a³ + b³ bersama trinomialnya",
            "A⁴ − b⁴ sebagai selisih kuadrat bertingkat",
            "A⁴ + b⁴ lewat penambahan dan pengurangan 2a²b²",
            "Substitusi u = x² pada polinomial kuadratik dalam x²",
        ],
        "Selisih pangkat tiga adalah a³ − b³ yang terfaktor menjadi (a − b)(a² + ab + b²). Jumlah "
        "pangkat tiga adalah a³ + b³ yang terfaktor menjadi (a + b)(a² − ab + b²). a³ ± b³ dengan "
        "trinomial a² ∓ ab + b²; a⁴ − b⁴ = (a² − b²)(a² + b²); peubah pengganti u = x² untuk bentuk "
        "kuadratik dalam x².",
        "Untuk a⁴ − b⁴ faktorkan dua kali menjadi (a − b)(a + b)(a² + b²); untuk a⁴ + b⁴ tulis (a² + "
        "b²)² − 2a²b² = (a² + √2ab + b²)(a² − √2ab + b²).",
        "Contoh: Faktorkan x⁴ − 16 = (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4), dan x³ + 27 = (x + "
        "3)(x² − 3x + 9) dengan trinomial berdiskriminan 9 − 36 = −27. Latihan: faktorkan x⁴ − 81 dan "
        "x³ + 8.",
        "Identitas dinyatakan lalu dipakai pada dua contoh, termasuk faktorisasi bertingkat sampai "
        "tidak tersisa faktor yang dapat dipecah atas ℝ. Identitas berlaku untuk ekspresi real mana "
        "pun; substitusi u = x² hanya sah bila polinomialnya benar-benar kuadratik dalam x² tanpa "
        "suku berpangkat ganjil.",
        "Bab 4 buku ini sudah memakai identitas pangkat tiga untuk merasionalkan akar kubik, dan "
        "faktor hasil pola ini menjadi penyebut pada penguraian pecahan parsial di Buku 11 Bab 7.",
        "Menulis a³ + b³ = (a + b)(a² + ab + b²) dengan tanda suku tengah yang keliru; berhenti pada "
        "(x² − 4)(x² + 4) padahal selisih kuadrat masih terpecah; mengira a⁴ + b⁴ = (a² + b²)².",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "pertidaksamaan linear.",
    ),
    s(
        "Faktor kuadrat tak tereduksi dan pasangan akar konjugat",
        "Pembaca memahami bahwa akar kompleks polinomial berkoefisien real selalu datang berpasangan "
        "konjugat dan bahwa pasangan itu menghasilkan faktor kuadrat real.",
        [
            "Bentuk akar p ± qi",
            "Hasil kali (x − (p + qi))(x − (p − qi))",
            "Diskriminan negatif sebagai penanda faktor tak tereduksi",
            "Penyusunan faktor real dari daftar akar campuran",
        ],
        "Konjugat dari p + qi adalah p − qi dengan i² = −1. Faktor kuadrat tak tereduksi adalah "
        "faktor berderajat dua berdiskriminan negatif yang tidak terpecah lagi atas bilangan real. i "
        "sebagai satuan imajiner dengan i² = −1; akar ditulis p ± qi; faktor kuadrat hasilnya x² − "
        "2px + (p² + q²).",
        "Kalikan pasangannya: (x − p − qi)(x − p + qi) = (x − p)² + q² = x² − 2px + p² + q², dan "
        "diskriminannya 4p² − 4(p² + q²) = −4q² yang pasti negatif untuk q ≠ 0.",
        "Contoh: Akar 1 ± 2i menghasilkan faktor (x − 1)² + 4 = x² − 2x + 5; dikalikan faktor (x − 3) "
        "diperoleh P(x) = x³ − 5x² + 11x − 15 yang seluruh koefisiennya real. Latihan: susun faktor "
        "kuadrat dari akar 2 ± i.",
        "Perkalian pasangan konjugat dikerjakan penuh sampai diperoleh koefisien real; pembuktian "
        "teorema akar konjugat lewat pemetaan lapangan tidak diberikan. Seluruh koefisien polinomial "
        "harus real; bila koefisiennya kompleks, akar tidak wajib berpasangan konjugat sehingga "
        "kesimpulan ini tidak dapat dipakai.",
        "Bab 5 buku ini menyediakan teorema faktor untuk memverifikasi hasil kali tersebut, dan akar "
        "kompleks sebagai sumber solusi berosilasi muncul di Buku 36 Bab 3.",
        "Menuliskan faktor untuk akar 1 ± 2i sebagai (x − 1)(x − 2i); mengira diskriminan negatif "
        "berarti polinomial tidak punya faktor real sama sekali; menghitung i² sebagai 1.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "pertidaksamaan linear.",
    ),
    s(
        "Teorema dasar aljabar sebagai pernyataan penjamin akar",
        "Pembaca menerima teorema dasar aljabar sebagai jaminan bahwa polinomial berderajat n "
        "memiliki tepat n akar kompleks bila dihitung bersama multiplisitasnya.",
        [
            "Pernyataan teorema tanpa bukti",
            "Pengertian multiplisitas",
            "Akibat berupa faktorisasi penuh atas ℂ",
            "Akibat berupa faktorisasi atas ℝ menjadi faktor linear dan kuadrat tak tereduksi",
        ],
        "Multiplisitas akar adalah banyaknya kemunculan faktor (x − c) pada faktorisasi penuh. "
        "Teorema dasar aljabar menjamin sedikitnya satu akar kompleks untuk setiap polinomial tak "
        "konstan. P(x) berderajat n dengan akar c₁, c₂, sampai cₙ di ℂ; faktorisasi penuh ditulis "
        "P(x) = aₙ(x − c₁)(x − c₂) dan faktor berikutnya sampai cₙ.",
        "Jumlahkan multiplisitas seluruh akar lalu samakan dengan derajat; bila banyaknya akar real "
        "kurang dari n, kekurangannya adalah akar kompleks yang datang berpasangan konjugat.",
        "Contoh: Polinomial derajat 4 dengan akar real 1 dan −2 serta faktor kuadrat x² + 4 memiliki "
        "akar 1, −2, 2i, dan −2i sehingga jumlah multiplisitasnya tepat 4. Latihan: sebutkan "
        "banyaknya akar kompleks polinomial derajat 5 menurut teorema dasar aljabar.",
        "Pernyataan dan dua akibatnya disertai contoh penghitungan jumlah akar; bukti analitik maupun "
        "aljabar dinyatakan berada di luar bahasan buku ini. Pernyataan umum berlaku untuk koefisien "
        "kompleks, tetapi kesimpulan pasangan konjugat dan faktorisasi real hanya sah bila seluruh "
        "koefisiennya real.",
        "Bab 5 buku ini menyediakan alat untuk menemukan akar yang dijamin keberadaannya, dan "
        "keberadaan akar real polinomial berderajat ganjil dibuktikan lewat teorema nilai antara di "
        "Buku 03 Bab 8.",
        "Menganggap teorema dasar aljabar menjamin n akar real; menghitung akar berulang sebagai satu "
        "akar saja; menyimpulkan polinomial berderajat ganjil tidak memiliki akar real.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "pertidaksamaan linear.",
    ),
    s(
        "Kasus batas: menyusun polinomial dari akar konjugat dan galat menukar selisih dengan jumlah",
        "Pembaca dapat menyusun polinomial berkoefisien real dari daftar akar yang memuat pasangan "
        "konjugat sekaligus menghindari galat menukar identitas selisih dengan jumlah pangkat.",
        [
            "Prosedur mengalikan faktor dari akar yang diketahui",
            "Penentuan koefisien utama",
            "Galat menuliskan trinomial a³ − b³ dengan tanda tengah milik a³ + b³",
            "Verifikasi hasil lewat substitusi akar",
        ],
        "Polinomial tersusun dari akar adalah polinomial yang faktornya dibentuk langsung dari daftar "
        "akar yang diketahui. Galat tanda adalah kesalahan menuliskan tanda suku tengah pada "
        "trinomial hasil faktorisasi. P(x) = aₙ(x − c₁)(x − c₂)(x − c₃); trinomial selisih a² + ab + "
        "b² dan trinomial jumlah a² − ab + b²; syarat P(cₖ) = 0 sebagai alat verifikasi.",
        "Kelompokkan pasangan akar konjugat menjadi faktor kuadrat real lebih dulu agar perkalian "
        "lebih ringkas, kalikan seluruh faktor, lalu terakhir kalikan koefisien utamanya.",
        "Contoh: Akar 2, −1, dan 1 ± i memberi P(x) = (x − 2)(x + 1)((x − 1)² + 1) = (x² − x − 2)(x² "
        "− 2x + 2) = x⁴ − 3x³ + 2x² + 2x − 4, dan P(2) = 16 − 24 + 8 + 4 − 4 = 0. Latihan: susun "
        "polinomial berderajat 3 dari akar 1 dan 2 + i.",
        "Dua contoh penyusunan lengkap dengan verifikasi substitusi, lalu satu contoh diagnosis galat "
        "tanda pada trinomial beserta perbaikannya. Derajat hasil sama dengan banyaknya akar yang "
        "diberikan; bila koefisien utama tidak ditentukan soal, nilai 1 dipakai dan pilihan itu "
        "dinyatakan secara eksplisit.",
        "Bab 4 buku ini memperkenalkan identitas pangkat tiga yang sama untuk rasionalisasi, "
        "pembagian sintetik pada Bab 5 memverifikasi hasil kalinya, dan akar kompleks sebagai "
        "pembangkit osilasi dipakai di Buku 36 Bab 4.",
        "Menuliskan a³ − b³ = (a − b)(a² − ab + b²); memasukkan faktor (x − i) tanpa pasangannya "
        "sehingga koefisien tidak real; lupa mengalikan koefisien utama yang ditentukan soal.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "pertidaksamaan linear.",
    ),
)
