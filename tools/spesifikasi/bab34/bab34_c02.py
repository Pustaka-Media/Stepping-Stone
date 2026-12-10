# -*- coding: utf-8 -*-
"""bab34_c02.py — Bab 2 Buku 34: Ortogonalitas Trigonometri pada Satu Periode."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 ortogonalitas fungsi trigonometri."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, perhitungan integral hasil kali sinus dan kosinus."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 integral fungsi trigonometri."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, tabel integral ortogonalitas pada satu periode."

BAB = bab(
    "Ortogonalitas Trigonometri pada Satu Periode",
    "Bab ini menunjukkan bahwa hasil kali dua gelombang dasar yang berbeda terintegrasi menjadi nol pada satu periode, dan "
    "sifat itulah yang memungkinkan koefisien Fourier dihitung satu per satu.",
    "Perhitungan dilakukan pada periode 2π. Perluasan ke periode umum ditunda sampai Bab 4 agar sifat dasarnya terlihat "
    "lebih dahulu.",
    s(
        "Makna ortogonal pada fungsi",
        "Pembaca mampu menjelaskan arti ortogonal untuk fungsi dan menghubungkannya dengan hasil kali titik pada vektor.",
        ["Hasil kali dalam fungsi", "Nilai nol pada satu periode", "Kemiripan dengan vektor tegak lurus"],
        "Dua fungsi disebut ortogonal pada suatu selang bila integral hasil kalinya nol. Gagasan ini meniru hasil kali titik "
        "dua vektor yang tegak lurus dan bernilai nol.",
        "Susun integral hasil kali kedua fungsi, hitung pada satu periode, lalu simpulkan ortogonal atau tidak.",
        "Contoh: sin x dan cos x saling ortogonal pada selang −π sampai π karena integral hasil kalinya nol. Latihan: periksa "
        "pasangan sin x dan sin 2x.",
        "Pembahasan tidak memakai istilah ruang hasil kali dalam secara formal; gagasan kecocokan yang ditekankan.",
        "Subbab ini melanjutkan bentuk umum deret Fourier Bab 1 dan menjadi dasar perhitungan koefisien.",
        "Menganggap ortogonal berarti grafik kedua fungsi tidak pernah berpotongan.",
        S4,
    ),
    s(
        "Integral sinus dan kosinus pada satu periode penuh",
        "Pembaca mampu menghitung integral sinus dan kosinus pada satu periode penuh.",
        ["Periode penuh", "Hasil nol", "Kasus fungsi kuadrat"],
        "Integral sin nx dan cos nx pada satu periode penuh selalu nol untuk n bilangan bulat bukan nol. Sebaliknya integral "
        "kuadrat fungsi itu pada periode penuh tidak nol, melainkan setengah periode.",
        "Hitung antiturunannya, masukkan batas satu periode, lalu periksa apakah hasilnya nol atau setengah periode.",
        "Contoh: integral cos 2x dari −π sampai π bernilai nol, sedangkan integral cos² 2x bernilai π. Latihan: hitung integral "
        "sin² 3x pada periode yang sama.",
        "Pembahasan tidak membahas periode selain 2π; perluasan ada pada Bab 4.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil hitung yang dipakai berulang.",
        "Memakai batas setengah periode sehingga hasilnya tidak nol dan rumusnya menjadi keliru.",
        S3,
    ),
    s(
        "Hasil kali dua kosinus berbeda frekuensi",
        "Pembaca mampu menunjukkan bahwa hasil kali cos mx dan cos nx bernilai nol pada satu periode bila m ≠ n.",
        ["Rumus hasil kali ke jumlah", "Suku berfrekuensi beda", "Hasil nol"],
        "Hasil kali dua kosinus dapat diubah menjadi jumlah dua kosinus berfrekuensi m + n dan m − n. Kedua suku itu "
        "berintegral nol pada satu periode penuh selama frekuensinya bukan nol.",
        "Ubah hasil kali menjadi jumlah, integrasikan tiap suku, lalu simpulkan hasilnya nol untuk m ≠ n.",
        "Contoh: integral cos 2x cos 3x dari −π sampai π bernilai 0. Latihan: hitung integral cos x cos 4x.",
        "Pembahasan tidak menuntut penurunan rumus hasil kali ke jumlah; rumus itu dipakai sebagai alat.",
        "Subbab ini melanjutkan Subbab B dan menjadi pasangan ortogonal pertama.",
        "Mengubah hasil kali menjadi jumlah dengan tanda yang salah sehingga kesimpulannya keliru.",
        S2,
    ),
    s(
        "Hasil kali sinus dan kosinus serta sinus berbeda frekuensi",
        "Pembaca mampu menunjukkan ortogonalitas pasangan campuran dan pasangan sinus berbeda frekuensi.",
        ["Fungsi ganjil dikali genap", "Rumus hasil kali sinus", "Kesimpulan umum"],
        "Hasil kali sinus dengan kosinus selalu fungsi ganjil sehingga integralnya nol pada selang simetris. Hasil kali dua "
        "sinus berbeda frekuensi juga berintegral nol karena dapat diubah menjadi selisih dua kosinus.",
        "Periksa paritas hasil kalinya atau ubah menjadi jumlah, lalu integrasikan pada satu periode penuh.",
        "Contoh: integral sin 2x cos 2x dari −π sampai π bernilai 0, dan integral sin x sin 3x juga 0. Latihan: hitung "
        "integral sin 2x sin 5x.",
        "Pembahasan tidak membahas pasangan dengan frekuensi sama; kasus itu menjadi isi Subbab E.",
        "Subbab ini melanjutkan Subbab C dan melengkapi pasangan ortogonal.",
        "Menyimpulkan hasil nol untuk semua pasangan tanpa memeriksa frekuensinya.",
        S1,
    ),
    s(
        "Kasus frekuensi sama dan nilai normanya",
        "Pembaca mampu menghitung integral kuadrat gelombang dasar yang menjadi penyebut rumus koefisien.",
        ["Kuadrat kosinus", "Kuadrat sinus", "Nilai π pada periode 2π"],
        "Bila frekuensinya sama, hasil kali tidak lagi berintegral nol. Integral cos² nx dan sin² nx pada satu periode penuh "
        "bernilai π, dan nilai itulah yang muncul sebagai penyebut pada rumus koefisien.",
        "Hitung integral kuadrat dengan rumus sudut ganda, masukkan batas satu periode, lalu catat nilai π.",
        "Contoh: integral cos² 3x dari −π sampai π bernilai π. Latihan: hitung integral sin² 4x dan bandingkan.",
        "Pembahasan tidak memakai istilah norma fungsi; nilai integral kuadrat dipakai langsung sebagai penyebut.",
        "Subbab ini menutup Bab 2 dan menyambung ke rumus koefisien Bab 3.",
        "Menganggap integral kuadrat juga nol sehingga pembagian koefisien menjadi tak terdefinisi.",
        S4,
    ),
    s(
        "Ortogonalitas pada periode umum",
        "Pembaca mampu memeriksa ortogonalitas gelombang dasar ketika periodenya bukan 2π.",
        ["Panjang periode 2L", "Pembagi L", "Hasil nol"],
        "Pada periode 2L, gelombang dasarnya adalah cos(nπx/L) dan sin(nπx/L). Hasil kali dua gelombang berbeda frekuensi "
        "tetap berintegral nol, tetapi integral kuadrat fungsi itu bernilai L, bukan π.",
        "Tentukan L, susun integral hasil kali pada satu periode, lalu periksa hasil nol atau nilai L.",
        "Contoh: pada periode 4 dengan L = 2, integral cos²(πx/2) dari −2 sampai 2 bernilai 2. Latihan: periksa ortogonalitas "
        "cos(πx/2) dan cos(πx).",
        "Pembahasan tidak menurunkan ulang rumus ortogonalitas; hasilnya diperiksa lewat contoh.",
        "Subbab ini melengkapi Subbab C sampai E dan menyambung ke periode umum Bab 4.",
        "Memakai nilai π sebagai hasil integral kuadrat padahal periodenya bukan 2π.",
        S2,
    ),
)
