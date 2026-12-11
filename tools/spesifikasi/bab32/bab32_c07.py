# -*- coding: utf-8 -*-
"""bab32_c07.py — Bab 7 Buku 32: Sisa Lagrange dan Pembatasan Galat Aproksimasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran galat dan sisa Lagrange."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, bentuk sisa dan pembatasan galat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 sisa Taylor dan batas galat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh pembatasan galat dengan M."

BAB = bab(
    "Sisa Lagrange dan Pembatasan Galat Aproksimasi",
    "Bab ini memperkenalkan bentuk sisa Lagrange dan memakainya untuk membatasi galat polinomial Taylor pada suatu "
    "selang.",
    "Pembatasan galat menuntut batas atas turunan ke-(n+1) pada selang, bukan hanya di pusat. Pencarian batas M inilah "
    "bagian tersulit pada bab ini.",
    s(
        "Definisi sisa dan perannya",
        "Pembaca mampu menyatakan hubungan fungsi, polinomial Taylor, dan sisa.",
        ["f(x) = T_n(x) + R_n(x)", "Sisa sebagai galat", "Ketergantungan pada x dan n"],
        "Sisa R_n adalah selisih antara fungsi dan polinomial Taylor-nya. Karena itu galat aproksimasi tepat sama dengan "
        "nilai sisa pada titik yang dihampiri.",
        "Tulis hubungannya, tentukan titik yang dihampiri, lalu hitung selisihnya sebagai nilai sisa.",
        "Contoh: untuk e^x dengan T_3 di x = 0,2, sisa sekitar 0,000069 dan positif. Latihan: tentukan tanda sisa "
        "untuk cos x dengan T_2 di x = 0,3.",
        "Pembahasan tidak menurunkan bentuk sisa; bentuk itu dipakai sebagai rumus siap pakai.",
        "Subbab ini melanjutkan polinomial Taylor Bab 2 dan menjadi dasar Subbab B sampai E.",
        "Menyamakan galat dengan suku terakhir yang dijumlahkan.",
        S2,
    ),
    s(
        "Bentuk Lagrange untuk sisa",
        "Pembaca mampu menuliskan bentuk Lagrange sisa Taylor beserta letak titik antaranya.",
        ["Rumus R_n(x)", "Turunan ke-(n+1)", "Titik c di antara a dan x"],
        "Bentuk Lagrange menyatakan R_n(x) sama dengan turunan ke-(n+1) fungsi di suatu titik c dikali (x − a)^{n+1} "
        "dibagi (n+1)!. Titik c berada di antara pusat a dan titik x.",
        "Tulis rumusnya, tentukan n dan pusatnya, lalu sebutkan bahwa c berada di antara a dan x.",
        "Contoh: untuk T_2 e^x di pusat 0, sisanya e^c x³/6 dengan c di antara 0 dan x. Latihan: tulis sisa untuk T_3 "
        "sin x di pusat 0.",
        "Pembahasan tidak membuktikan bentuk Lagrange; bentuknya dipakai sebagai rumus baku.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti Bab 7.",
        "Menuliskan turunan ke-n padahal rumusnya memakai turunan ke-(n+1).",
        S1,
    ),
    s(
        "Mencari batas atas turunan pada selang",
        "Pembaca mampu menentukan batas M untuk turunan ke-(n+1) pada selang yang relevan.",
        ["Batas M pada selang", "Pemeriksaan tanda turunan", "Pemilihan batas aman"],
        "Batas galat diperoleh dengan mengganti turunan di titik c oleh batas atasnya pada seluruh selang. Batas M harus "
        "sah untuk setiap c yang mungkin, sehingga dipilih batas aman.",
        "Tentukan bentuk turunan ke-(n+1), periksa nilainya pada selang, ambil batas terbesarnya, lalu tulis M.",
        "Contoh: untuk e^x pada [0;0,2] dipakai M = e^{0,2} ≈ 1,2214. Latihan: tentukan M untuk sin x pada [0;0,5] "
        "dengan n = 3.",
        "Pembahasan tidak menuntut batas terketat; batas aman yang mudah dibuktikan dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi langkah tersulit pada pembatasan galat.",
        "Mengambil nilai turunan di pusat sebagai batas, padahal batas harus berlaku di seluruh selang.",
        S3,
    ),
    s(
        "Menghitung batas galat",
        "Pembaca mampu menghitung batas galat aproksimasi dengan rumus sisa Lagrange.",
        ["Substitusi M", "Pangkat (x − a)^{n+1}", "Pembagi (n+1)!"],
        "Setelah M ditentukan, batas galat diperoleh dengan mengganti turunan oleh M pada rumus sisa. Hasilnya berupa "
        "bilangan yang bergantung pada jarak x ke pusat.",
        "Tulis rumusnya, sisipkan M dan jarak ke pusat, hitung batasnya, lalu bandingkan dengan toleransi.",
        "Contoh: untuk e^x dengan T_3 di x = 0,2 diperoleh batas galat 1,2214 · 0,0016/24 ≈ 0,0000814. Latihan: hitung "
        "batas galat untuk T_4 di x = 0,5.",
        "Pembahasan tidak menuntut batas terketat; batas dari M aman sudah memenuhi syarat.",
        "Subbab ini melanjutkan Subbab C dan menjadi hasil akhir bab ini.",
        "Memakai jarak ke pusat tanpa memangkatkan ke-(n+1).",
        S2,
    ),
    s(
        "Membandingkan batas galat dengan galat sebenarnya",
        "Pembaca mampu memeriksa bahwa batas galat memang lebih besar daripada galat sebenarnya.",
        ["Galat sebenarnya", "Batas aman", "Pemeriksaan kewajaran"],
        "Batas galat dari sisa Lagrange selalu lebih besar atau sama dengan galat sebenarnya. Bila hasilnya lebih kecil, "
        "ada kekeliruan pada penentuan M atau pada perhitungan batasnya.",
        "Hitung galat sebenarnya dengan nilai acuan, bandingkan dengan batasnya, lalu telusuri bila batasnya lebih kecil.",
        "Contoh: batas 0,0000814 pada contoh Subbab D memang lebih besar daripada galat sebenarnya 0,000069. Latihan: "
        "periksa hal serupa untuk cos x dengan T_2 di x = 0,3.",
        "Pembahasan tidak menuntut penghitungan galat sebenarnya secara teliti; pemeriksaan kewajaran sudah cukup.",
        "Subbab ini menutup Bab 7 dan menyambung ke pemilihan orde Bab 8.",
        "Menerima batas galat yang lebih kecil daripada galat sebenarnya tanpa memeriksa ulang.",
        S4,
    ),
)
