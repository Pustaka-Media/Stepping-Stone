# -*- coding: utf-8 -*-
"""bab32_c08.py — Bab 8 Buku 32: Galat Jumlah Terpotong dan Pemilihan Orde yang Cukup."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 pemilihan orde aproksimasi."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh menentukan orde untuk toleransi tertentu."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 banyak suku dan ketelitian."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh penentuan n dari batas galat."

BAB = bab(
    "Galat Jumlah Terpotong dan Pemilihan Orde yang Cukup",
    "Bab ini membalik arah pemakaian sisa Lagrange: dari batas galat yang diketahui ditentukan orde polinomial yang "
    "diperlukan untuk mencapai toleransi.",
    "Penentuan orde menuntut percobaan bertahap karena batas galat bergantung pada n melalui faktorial dan pangkat. "
    "Tidak ada rumus tertutup untuk n.",
    s(
        "Menyusun ketaksamaan galat",
        "Pembaca mampu menyusun ketaksamaan yang menghubungkan batas galat dengan toleransi yang diminta.",
        ["Batas galat sebagai fungsi n", "Toleransi", "Ketaksamaan yang harus dipenuhi"],
        "Orde yang diperlukan adalah orde terkecil yang membuat batas galatnya tidak melebihi toleransi. Ketaksamaan itu "
        "disusun dari rumus sisa dengan M yang sesuai.",
        "Tulis batas galat sebagai fungsi n, tetapkan toleransi, lalu susun ketaksamaannya.",
        "Contoh: untuk e^x di x = 0,5 dengan toleransi 10⁻³, ketaksamaannya M · 0,5^{n+1}/(n+1)! ≤ 0,001. Latihan: "
        "susun ketaksamaan untuk cos x di x = 0,4.",
        "Pembahasan tidak menuntut penyelesaian ketaksamaan secara tertutup; percobaan bertahap dianggap sah.",
        "Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi langkah pertama bab ini.",
        "Menyusun ketaksamaan tanpa menyertakan faktorial sehingga ordenya terlalu kecil.",
        S2,
    ),
    s(
        "Mencoba orde bertahap",
        "Pembaca mampu menentukan orde minimum dengan mencoba beberapa nilai n secara berurutan.",
        ["Percobaan n = 1, 2, 3", "Pemeriksaan batas", "Penghentian pada orde pertama yang cukup"],
        "Orde minimum dicari dengan menaikkan n satu per satu sampai batas galat memenuhi toleransi. Karena faktorial "
        "tumbuh cepat, biasanya hanya perlu beberapa percobaan.",
        "Hitung batas untuk n = 1, bila belum cukup naikkan n, lalu hentikan pada orde pertama yang memenuhi toleransi.",
        "Contoh: untuk e^x di x = 0,5 dengan toleransi 10⁻³, n = 3 memberi batas 0,00043 sehingga cukup. Latihan: "
        "tentukan n untuk toleransi 10⁻⁵.",
        "Pembahasan tidak memakai taksiran asimtotik untuk mempercepat pencarian; percobaan langsung dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini.",
        "Menghentikan pencarian pada orde yang batasnya belum diperiksa.",
        S1,
    ),
    s(
        "Pengaruh jarak ke pusat",
        "Pembaca mampu menjelaskan bagaimana jarak titik ke pusat mempengaruhi orde yang diperlukan.",
        ["Jarak |x − a|", "Pangkat jarak", "Penambahan orde"],
        "Makin jauh titik dari pusat, makin besar pangkat jarak yang muncul sehingga orde yang diperlukan bertambah. "
        "Karena itu pemilihan pusat yang dekat dengan sasaran sangat menolong.",
        "Hitung jarak ke pusat, bandingkan kebutuhan orde pada dua jarak berbeda, lalu simpulkan pengaruhnya.",
        "Contoh: menghampiri e^{0,1} cukup dengan n = 2, sedangkan e^{1} memerlukan n = 6 untuk toleransi 10⁻³ karena batas pada n = 5 masih 0,00378. Latihan: "
        "bandingkan n untuk x = 0,2 dan x = 0,8.",
        "Pembahasan tidak menuntut tabel lengkap; dua contoh pembanding sudah cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan pemilihan pusat pada Bab 1 Subbab D.",
        "Menganggap orde yang sama selalu cukup untuk semua titik.",
        S3,
    ),
    s(
        "Galat jumlah terpotong pada deret",
        "Pembaca mampu membedakan galat pemotongan deret dari galat aproksimasi polinomial.",
        ["Pemotongan setelah suku ke-n", "Sisa deret", "Kesamaan kedua sudut pandang"],
        "Galat pemotongan deret setelah suku ke-n sama dengan sisa R_n pada titik yang sama. Kedua sudut pandang memberi "
        "batas yang sama, sehingga rumus sisa Lagrange dapat dipakai untuk keduanya.",
        "Tentukan titik dan n, tulis sisanya, lalu hitung batasnya dengan rumus yang sama.",
        "Contoh: memotong deret e^x setelah suku ke-4 di x = 0,5 memberi galat di bawah 0,00043. Latihan: hitung batas "
        "untuk pemotongan setelah suku ke-3.",
        "Pembahasan tidak membedakan kedua istilah secara formal; kesamaannya yang ditekankan.",
        "Subbab ini melanjutkan Subbab B dan menyambung ke pemilihan orde pada Bab 20.",
        "Menghitung galat pemotongan dengan suku terakhir yang dijumlahkan.",
        S4,
    ),
    s(
        "Menuliskan hasil lengkap dengan orde",
        "Pembaca mampu menuliskan hasil aproksimasi beserta orde dan batas galatnya.",
        ["Notasi T_n", "Titik yang dihampiri", "Batas galat"],
        "Hasil aproksimasi ditulis lengkap bila memuat polinomial yang dipakai, titiknya, nilai hasilnya, dan batas "
        "galatnya. Penulisan ini membuat hasil dapat diperiksa ulang.",
        "Tulis T_n, titiknya, hasil hitungnya, lalu batas galat yang diperoleh dari sisa Lagrange.",
        "Contoh: e^{0,5} ≈ T_3(0,5) = 1,64583 dengan batas galat 0,00043. Latihan: tulis hasil lengkap untuk cos 0,4.",
        "Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.",
        "Subbab ini menutup Bab 8 dan menyambung ke fungsi analitik Bab 9.",
        "Menuliskan hasil tanpa orde sehingga ketelitiannya tidak dapat diperiksa.",
        S2,
    ),
)
