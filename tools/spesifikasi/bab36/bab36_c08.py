# -*- coding: utf-8 -*-
"""bab36_c08.py — Bab 8 Buku 36: PDB Linear Koefisien Variabel: Bentuk Euler-Cauchy."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Euler Equations*, bentuk Euler-Cauchy dan penyelesaiannya."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan koefisien variabel khusus."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan persamaan berkoefisien variabel."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Euler-Cauchy Equations*, substitusi eksponensial dan akar karakteristiknya."

BAB = bab(
    "PDB Linear Koefisien Variabel: Bentuk Euler-Cauchy",
    "Bab ini membahas satu kelas persamaan berkoefisien variabel yang masih dapat diselesaikan dengan persamaan "
    "karakteristik, yaitu bentuk Euler-Cauchy.",
    "Pembahasan dibatasi pada selang x positif. Perilaku di sekitar titik nol dan titik singular lain hanya disinggung sebagai "
    "batas.",
    s(
        "Mengenali bentuk Euler-Cauchy",
        "Pembaca mampu mengenali persamaan berbentuk Euler-Cauchy.",
        ["Pangkat x sepadan orde", "Koefisien tetap", "Selang positif"],
        "Bentuk Euler-Cauchy memiliki koefisien berupa pangkat x yang sepadan dengan orde turunannya, misalnya x²y'' dan xy'. "
        "Bentuk itu memungkinkan penyelesaian dengan substitusi pangkat.",
        "Periksa kesepadanan pangkat x dengan orde turunan, bila sepadan gunakan bentuk Euler-Cauchy, lalu tetapkan selangnya.",
        "Contoh: x²y'' + 2xy' − 2y = 0 berbentuk Euler-Cauchy. Latihan: periksa apakah x²y'' + xy' + y = 0 berbentuk sama.",
        "Pembahasan tidak membahas persamaan berkoefisien variabel lain; hanya bentuk Euler-Cauchy dipakai.",
        "Subbab ini melanjutkan koefisien tetap Bab 2 dan membuka kelas koefisien variabel.",
        "Menganggap semua persamaan berkoefisien variabel dapat diselesaikan dengan cara koefisien tetap.",
        S1,
    ),
    s(
        "Substitusi pangkat dan persamaan indikatif",
        "Pembaca mampu menurunkan persamaan indikatif dengan substitusi pangkat.",
        ["Substitusi x^r", "Persamaan dalam r", "Akar indikatif"],
        "Substitusi y = x^{r} mengubah bentuk Euler-Cauchy menjadi polinomial dalam r yang disebut persamaan indikatif. "
        "Akar-akarnya menentukan bentuk solusi.",
        "Substitusikan x^{r}, sederhanakan, susun persamaan indikatifnya, lalu tentukan akarnya.",
        "Contoh: x²y'' + 2xy' − 2y = 0 memberi r² + r − 2 = 0 dengan akar 1 dan −2. Latihan: turunkan persamaan indikatif "
        "x²y'' + xy' − y = 0.",
        "Pembahasan tidak membahas penurunan rumus secara umum; substitusi langsung dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat utama bab ini.",
        "Menurunkan x^{r} dua kali tanpa mengalikan pangkat dengan benar sehingga koefisiennya keliru.",
        S4,
    ),
    s(
        "Akar real berbeda dan berulang",
        "Pembaca mampu menyusun solusi Euler-Cauchy dari akar real.",
        ["Pangkat berbeda", "Pangkat berulang", "Faktor ln x"],
        "Akar real berbeda memberi solusi berupa pangkat x^{r}. Akar berulang memberi solusi kedua berupa x^{r} ln x, meniru "
        "peran faktor t pada koefisien tetap.",
        "Tentukan akarnya, susun pangkatnya, lalu tambahkan faktor ln x bila akarnya berulang.",
        "Contoh: akar 1 dan −2 memberi y = c₁x + c₂x^{−2}. Latihan: selesaikan persamaan dengan akar 2 berulang.",
        "Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.",
        "Subbab ini melanjutkan Subbab B dan menjadi kasus pertama solusi.",
        "Memakai faktor x, bukan ln x, pada akar berulang.",
        S2,
    ),
    s(
        "Akar kompleks pada bentuk Euler-Cauchy",
        "Pembaca mampu menangani akar kompleks pada bentuk Euler-Cauchy.",
        ["Akar kompleks", "Pangkat dan logaritma", "Bentuk kosinus dan sinus"],
        "Akar kompleks pada persamaan indikatif memberi solusi yang memuat x^{p} dikali kosinus dan sinus dari q ln x. "
        "Osilasinya berlangsung terhadap ln x, bukan terhadap x.",
        "Tentukan akar kompleksnya, susun pangkat dan logaritmanya, lalu tulis solusi kosinus-sinusnya.",
        "Contoh: akar −1 ± 2i memberi solusi x^{−1}(c₁ cos(2 ln x) + c₂ sin(2 ln x)). Latihan: susun solusi untuk akar "
        "±3i.",
        "Pembahasan tidak membahas osilasi yang makin rapat ketika x menuju nol; gejala itu disebut sebagai catatan.",
        "Subbab ini melanjutkan Subbab B dan akar kompleks Bab 3.",
        "Menuliskan osilasi terhadap x, bukan terhadap ln x, sehingga bentuk solusinya salah.",
        S3,
    ),
    s(
        "Batas selang dan titik singular",
        "Pembaca mampu menjelaskan mengapa solusi Euler-Cauchy dibatasi pada selang tertentu.",
        ["Selang x positif", "Titik nol sebagai singular", "Penyajian hasil"],
        "Bentuk Euler-Cauchy memiliki titik singular di x = 0 sehingga solusinya dinyatakan pada selang x positif atau x "
        "negatif, tidak melintasi nol. Selang itu perlu disebut bersama jawabannya.",
        "Tentukan titik singular, pilih selang yang tidak melintasinya, lalu sajikan jawaban bersama selangnya.",
        "Contoh: solusi y = c₁x + c₂x^{−2} berlaku pada x > 0 tanpa melintasi nol. Latihan: tentukan selang bagi jawaban yang "
        "memuat ln x.",
        "Pembahasan tidak membahas penyelesaian di sekitar titik singular; batas selang yang ditekankan.",
        "Subbab ini menutup Bab 8 dan menyambung ke getaran bebas Bab 9.",
        "Menyajikan jawaban untuk semua x tanpa menyebut titik singularnya.",
        S1,
    ),
)
