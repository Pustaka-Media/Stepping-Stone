# -*- coding: utf-8 -*-
"""bab33_c02.py — Bab 2 Buku 33: Pendekatan Akar Persamaan: Metode Sekan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 metode hampiran akar."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode sekan dan hampiran akar."
S3 = "Paul's Online Math Notes, *Calculus I — Newton's Method*, catatan metode sekan sebagai pembanding."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh iterasi sekan pada akar kuadrat."

BAB = bab(
    "Pendekatan Akar Persamaan: Metode Sekan",
    "Bab ini memperkenalkan metode sekan, yaitu iterasi yang memakai dua tebakan awal dan garis potong di antara "
    "keduanya untuk menaksir akar persamaan.",
    "Pembahasan hanya menyangkut mekanisme iterasi dan penghentiannya. Pembandingan kecepatan dengan metode lain "
    "dibahas pada Bab 5.",
    s(
        "Gagasan garis potong",
        "Pembaca mampu menjelaskan bagaimana garis potong dua titik dipakai menaksir akar.",
        ["Dua tebakan awal", "Garis melalui dua titik", "Titik potong dengan sumbu x"],
        "Metode sekan memakai garis lurus yang melalui dua titik grafik fungsi. Titik potong garis itu dengan sumbu x "
        "menjadi tebakan berikutnya, menggantikan salah satu titik lama.",
        "Tentukan dua tebakan, hitung nilai fungsi di keduanya, susun garis potongnya, lalu cari titik potong dengan "
        "sumbu x.",
        "Contoh: untuk f(x) = x² − 2 dengan tebakan 1 dan 2 diperoleh titik potong di x = 4/3. Latihan: lanjutkan satu "
        "langkah dengan tebakan 2 dan 4/3.",
        "Pembahasan tidak menuntut penurunan rumus secara formal; rumus disusun dari kemiringan garis potong.",
        "Subbab ini melanjutkan pembahasan akar pada kalkulus dasar dan menjadi dasar Subbab B.",
        "Memakai satu tebakan saja lalu menyusun garis potong yang tidak terdefinisi.",
        S2,
    ),
    s(
        "Rumus iterasi sekan",
        "Pembaca mampu memakai rumus iterasi sekan secara berurutan.",
        ["Rumus dengan dua suku sebelumnya", "Pembagi selisih nilai fungsi", "Penggantian tebakan"],
        "Rumus sekan menyatakan tebakan baru dari dua tebakan sebelumnya dan nilai fungsinya. Setelah tebakan baru "
        "diperoleh, tebakan tertua dibuang dan proses diulang.",
        "Tulis rumusnya, hitung nilai fungsi tiap tebakan, lalu perbarui pasangan tebakan untuk langkah berikutnya.",
        "Contoh: untuk x² − 2 dari 1 dan 2 diperoleh 1,3333 lalu 1,4 lalu 1,4146. Latihan: lanjutkan dua langkah "
        "berikutnya.",
        "Pembahasan tidak menuntut penyederhanaan aljabar rumus; perhitungan desimal empat angka dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku metode sekan.",
        "Memakai pasangan tebakan yang sama pada langkah berikutnya sehingga iterasi berhenti bergerak.",
        S1,
    ),
    s(
        "Kriteria penghentian iterasi",
        "Pembaca mampu memilih kriteria penghentian yang sah dan menerapkannya.",
        ["Selisih dua tebakan", "Nilai fungsi kecil", "Kombinasi keduanya"],
        "Iterasi dihentikan ketika selisih dua tebakan berurutan lebih kecil dari toleransi, atau ketika nilai fungsinya "
        "cukup dekat nol. Kedua kriteria dapat dipakai bersama agar lebih aman.",
        "Tetapkan toleransi, hitung selisih tiap langkah, lalu hentikan ketika kriteria terpenuhi dan tulis hasilnya.",
        "Contoh: pada x² − 2, langkah keempat memberi 1,4142157 dengan selisih 0,000002 dari tebakan sebelumnya. Latihan: "
        "tentukan langkah penghentian untuk toleransi 10⁻⁶.",
        "Pembahasan tidak membahas kriteria yang lebih canggih; dua kriteria di atas dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi syarat keabsahan hasil iterasi.",
        "Menghentikan iterasi karena jumlah langkah habis, bukan karena kriteria terpenuhi.",
        S4,
    ),
    s(
        "Kegagalan metode sekan",
        "Pembaca mampu mengenali situasi yang membuat metode sekan gagal atau melambat.",
        ["Pembagi nol", "Dua tebakan terlalu dekat", "Akar ganda"],
        "Metode sekan gagal bila nilai fungsi di dua tebakan sama sehingga pembaginya nol. Iterasi juga melambat bila dua "
        "tebakan terlalu dekat atau bila akarnya berganda.",
        "Periksa nilai fungsi di kedua tebakan, bila sama ganti tebakan, lalu amati kecepatan penurunan selisihnya.",
        "Contoh: pada f(x) = x² dengan tebakan simetris −1 dan 1, nilai fungsinya sama sehingga rumus tidak terdefinisi. "
        "Latihan: pilih tebakan lain yang menghindari masalah itu.",
        "Pembahasan tidak membahas perbaikan algoritme; penggantian tebakan dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan C serta menyambung ke pembandingan metode Bab 5.",
        "Melanjutkan iterasi setelah pembagi nol muncul sehingga hasilnya tidak bermakna.",
        S3,
    ),
    s(
        "Menerapkan sekan pada persamaan campuran",
        "Pembaca mampu menerapkan metode sekan pada persamaan yang mencampur fungsi trigonometri dan polinomial.",
        ["Persamaan x = cos x", "Penulisan f(x) = 0", "Pemilihan tebakan awal"],
        "Persamaan campuran diselesaikan dengan menulisnya sebagai f(x) = 0 lebih dahulu. Tebakan awal dipilih dari "
        "perkiraan letak akar melalui pemeriksaan tanda fungsi.",
        "Tulis f(x), periksa tanda di beberapa titik, pilih dua tebakan yang mengapit akar, lalu jalankan iterasi.",
        "Contoh: untuk x = cos x dipakai f(x) = x − cos x dengan tebakan 0 dan 1, menghasilkan 0,7363; 0,73912; lalu 0,739085. "
        "Latihan: lanjutkan satu langkah dan periksa selisihnya.",
        "Pembahasan tidak menjamin konvergensi untuk semua tebakan; pemilihan tebakan yang mengapit akar diutamakan.",
        "Subbab ini menutup Bab 2 dan menyambung ke metode Newton-Raphson Bab 3.",
        "Memilih dua tebakan pada sisi yang sama tanpa memeriksa tanda fungsi.",
        S2,
    ),
)
