# -*- coding: utf-8 -*-
"""bab35_c05.py — Bab 5 Buku 35: Masalah Nilai Awal dan Penentuan Konstanta."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 masalah nilai awal dan solusi khusus."
S2 = "Paul's Online Math Notes, *Differential Equations — Definitions*, perbedaan solusi umum dan solusi yang memenuhi nilai awal."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 masalah nilai awal orde satu."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penerapan syarat awal pada solusi umum."

BAB = bab(
    "Masalah Nilai Awal dan Penentuan Konstanta",
    "Bab ini membahas cara memilih satu solusi dari keluarga solusi melalui syarat awal, termasuk akibat syarat yang "
    "mustahil dan syarat yang memberi lebih dari satu jawaban.",
    "Pembahasan dibatasi pada persamaan orde satu sehingga hanya ada satu konstanta yang perlu ditentukan. Syarat awal "
    "berupa nilai turunan tidak dibahas.",
    s(
        "Bentuk masalah nilai awal",
        "Pembaca mampu menuliskan masalah nilai awal secara lengkap.",
        ["Persamaan dan syarat", "Titik awal", "Selang berlakunya jawaban"],
        "Masalah nilai awal terdiri atas persamaan diferensial dan satu syarat berbentuk y(t₀) = y₀. Pasangan itu memilih "
        "satu solusi khusus dari keluarga solusi umum.",
        "Tulis persamaan, tulis syarat beserta titiknya, lalu tentukan selang tempat jawaban berlaku.",
        "Contoh: y' = 2y dengan y(0) = 3 adalah masalah nilai awal dengan satu syarat. Latihan: tulis masalah nilai awal "
        "untuk y' = −y dengan y(1) = 5.",
        "Pembahasan tidak membahas masalah syarat batas di dua titik; hanya satu titik awal yang dipakai.",
        "Subbab ini melanjutkan solusi umum Bab 1 dan model Bab 3–4.",
        "Menuliskan syarat awal tanpa menyebut titiknya sehingga konstanta tidak dapat ditentukan.",
        S3,
    ),
    s(
        "Menentukan konstanta dari syarat awal",
        "Pembaca mampu menentukan konstanta solusi umum dengan mensubstitusikan syarat awal.",
        ["Substitusi t₀", "Penyelesaian konstanta", "Penulisan jawaban akhir"],
        "Konstanta ditentukan dengan memasukkan nilai t₀ ke solusi umum dan menyamakannya dengan y₀. Setelah konstanta "
        "diperoleh, jawaban khusus ditulis tanpa konstanta sembarang.",
        "Substitusikan titik awal ke solusi umum, selesaikan konstantanya, lalu tulis jawaban khususnya.",
        "Contoh: solusi umum y = Ce^{2t} dengan y(0) = 3 memberi C = 3 sehingga y = 3e^{2t}. Latihan: tentukan C untuk "
        "y(1) = 5 pada persamaan yang sama.",
        "Pembahasan tidak membahas penentuan konstanta dari dua syarat; orde satu hanya memerlukan satu syarat.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku.",
        "Mensubstitusikan syarat awal ke turunan, bukan ke fungsi solusinya.",
        S2,
    ),
    s(
        "Syarat awal yang mustahil",
        "Pembaca mampu mengenali syarat awal yang tidak dapat dipenuhi solusi.",
        ["Penyelesaian yang bertentangan", "Pembagian oleh nol", "Kesimpulan tidak ada solusi"],
        "Sebagian syarat awal tidak dapat dipenuhi karena menghasilkan persamaan yang bertentangan, misalnya nilai nol pada "
        "solusi yang tidak pernah nol. Keadaan itu berarti masalahnya tidak memiliki solusi.",
        "Substitusikan syarat, periksa apakah persamaannya dapat diselesaikan, lalu simpulkan ada atau tidaknya solusi.",
        "Contoh: y = Ce^{2t} tidak dapat memenuhi y(0) = 0 kecuali C = 0, sehingga y ≡ 0 adalah satu-satunya kemungkinan. "
        "Latihan: periksa syarat y(0) = −1 pada solusi y = e^{t}.",
        "Pembahasan tidak membahas kriteria keberadaan yang formal; pemeriksaan aljabar dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan penting.",
        "Memaksakan nilai konstanta yang tidak ada agar syaratnya terpenuhi.",
        S1,
    ),
    s(
        "Syarat awal pada persamaan tak linear",
        "Pembaca mampu menerapkan syarat awal pada solusi tak linear dan memperhatikan cabangnya.",
        ["Cabang solusi", "Tanda akar", "Pemilihan cabang"],
        "Persamaan tak linear dapat menghasilkan solusi berbentuk akar atau pecahan sehingga ada beberapa cabang. Syarat awal "
        "memilih cabang yang berlaku.",
        "Tentukan solusi umum, periksa cabang yang tersedia, pilih cabang yang memenuhi syarat, lalu periksa selangnya.",
        "Contoh: y' = y² dengan y(0) = 1 memberi y = 1/(1 − t) yang hanya berlaku untuk t < 1. Latihan: tentukan cabang untuk "
        "y(0) = −1.",
        "Pembahasan tidak membahas perlekatan cabang solusi; pemilihan cabang dilakukan lewat syarat awal.",
        "Subbab ini melanjutkan Subbab B dan menjadi contoh solusi yang berhenti berlaku.",
        "Memakai solusi di luar selang berlakunya sehingga nilainya meloncat tak berhingga.",
        S4,
    ),
    s(
        "Selang berlakunya jawaban",
        "Pembaca mampu menentukan selang tempat jawaban masalah nilai awal berlaku.",
        ["Titik singular", "Batas selang", "Pemeriksaan jawaban"],
        "Selang berlaku dibatasi oleh titik tempat jawaban tidak terdefinisi atau oleh titik awal penyelesaian. Di luar "
        "selang itu, rumus jawaban tidak lagi mewakili solusi.",
        "Cari titik singular, tentukan selang yang memuat titik awal, lalu periksa jawaban di dalam selang itu.",
        "Jawaban y = 1/(1 − t) berlaku pada selang t < 1 karena di t = 1 penyebutnya nol. Latihan: tentukan selang untuk "
        "y = 1/(2 − t).",
        "Pembahasan tidak membahas perpanjangan solusi melewati titik singular; batas selang dianggap tegas.",
        "Subbab ini menutup Bab 5 dan menyambung ke persamaan linear Bab 6.",
        "Menyebut jawaban berlaku untuk semua t padahal ada titik singular.",
        S3,
    ),
)
