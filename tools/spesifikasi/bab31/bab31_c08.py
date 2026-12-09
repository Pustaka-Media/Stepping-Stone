# -*- coding: utf-8 -*-
"""bab31_c08.py — Bab 8 Buku 31: Substitusi Linear pada Deret Pangkat dan Pengaruhnya pada Radius."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 substitusi pada deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh substitusi (x − a) dan 2x."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 substitusi linear pada deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, pengaruh substitusi pada interval konvergensi."

BAB = bab(
    "Substitusi Linear pada Deret Pangkat dan Pengaruhnya pada Radius",
    "Bab ini memakai substitusi berbentuk u = cx atau u = x − a untuk menggeser dan menskalakan deret pangkat beserta "
    "daerah kekonvergenannya.",
    "Substitusi linear mengubah pusat dan radius, tetapi tidak mengubah bentuk koefisien. Penentuan radius baru harus "
    "dilakukan dari syarat |u| < R, bukan disalin dari deret asal.",
    s(
        "Substitusi u = cx pada deret geometri",
        "Pembaca mampu menentukan deret dan radius baru setelah substitusi berbentuk kelipatan x.",
        ["Bentuk u = cx", "Syarat |cx| < 1", "Radius baru 1/|c|"],
        "Substitusi u = cx mengubah syarat |u| < 1 menjadi |x| < 1/|c|. Radiusnya menyusut atau melebar sesuai nilai c, "
        "sedangkan bentuk koefisiennya menyesuaikan pangkat c.",
        "Tentukan u, tulis deretnya dalam u, kembali ke x, lalu hitung radius baru dari syarat |u| < 1.",
        "Contoh: 1/(1 − 3x) = ∑ 3^k x^k dengan radius 1/3. Latihan: tentukan deret dan radius untuk 1/(1 + 4x).",
        "Pembahasan tidak memakai c negatif pada contoh utama; kasus itu hanya disebut sebagai varian tanda.",
        "Subbab ini melanjutkan fungsi geometri Bab 7 dan menjadi dasar Subbab B sampai E.",
        "Menyalin radius 1 dari deret asal tanpa menghitung ulang dari syarat |cx| < 1.",
        S2,
    ),
    s(
        "Substitusi x − a dan pergeseran pusat",
        "Pembaca mampu menggeser pusat deret pangkat lewat substitusi x − a.",
        ["Bentuk u = x − a", "Pusat baru a", "Radius yang tetap"],
        "Substitusi u = x − a memindahkan pusat deret ke a tanpa mengubah radiusnya. Deretnya menjadi deret pangkat "
        "berpusat di a dengan koefisien yang sama.",
        "Tulis u = x − a, susun deretnya dalam u, lalu tulis kembali dalam bentuk (x − a)^k beserta pusatnya.",
        "Contoh: 1/(1 − (x − 2)) = ∑ (x − 2)^k dengan pusat 2 dan radius 1. Latihan: tulis deret berpusat di 3 untuk "
        "1/(1 − (x − 3)).",
        "Pembahasan tidak membahas pusat yang bukan bilangan bulat; contoh dipilih agar tetap sederhana.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal perluasan Taylor pada Buku 32 Bab 6.",
        "Mengubah koefisien deret padahal pergeseran pusat tidak mengubahnya.",
        S3,
    ),
    s(
        "Substitusi gabungan skala dan geser",
        "Pembaca mampu menangani substitusi berbentuk u = c(x − a) sekaligus.",
        ["Bentuk c(x − a)", "Dua langkah substitusi", "Radius 1/|c|"],
        "Substitusi gabungan dapat dikerjakan bertahap: geser pusat lebih dahulu, lalu skala. Radius hasilnya 1/|c| dan "
        "pusatnya a.",
        "Bagi dua langkah, kerjakan pergeseran lalu penskalaan, tulis hasil akhirnya, lalu periksa radiusnya.",
        "Contoh: 1/(1 − 2(x − 1)) = ∑ 2^k (x − 1)^k dengan radius 1/2. Latihan: tentukan deret untuk "
        "1/(1 + 3(x + 2)).",
        "Pembahasan tidak menuntut penggabungan lebih dari dua langkah dalam satu soal.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi contoh tersulit pada bab ini.",
        "Menghitung radius dari c tanpa memeriksa tanda atau nilai mutlaknya.",
        S1,
    ),
    s(
        "Pengaruh substitusi pada titik ujung",
        "Pembaca mampu menyusun ulang pemeriksaan titik ujung setelah substitusi.",
        ["Titik ujung baru", "Pemeriksaan ulang", "Contoh berbeda hasil"],
        "Setelah substitusi, titik ujung selang berpindah sehingga pemeriksaannya harus diulang. Kesimpulan pada deret "
        "asal tidak otomatis berlaku pada deret hasil substitusi.",
        "Tentukan selang baru, substitusikan kedua titik ujungnya, periksa dengan uji deret bilangan, lalu simpulkan.",
        "Contoh: deret ∑ (2x)^k memiliki titik ujung x = ±1/2 yang harus diperiksa terpisah. Latihan: periksa titik ujung "
        "∑ (x − 1)^k/2^k.",
        "Pembahasan tidak memakai substitusi yang membuat titik ujung menjadi tak hingga; kasus itu dihindari.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi peringatan pada Bab 11.",
        "Memakai kesimpulan titik ujung deret asal tanpa memeriksa ulang.",
        S4,
    ),
    s(
        "Membalik arah: dari deret ke fungsi",
        "Pembaca mampu mengenali fungsi asal dari deret pangkat hasil substitusi.",
        ["Bentuk (x − a)^k", "Pengenalan deret geometri", "Fungsi asal"],
        "Deret berbentuk ∑ c^k (x − a)^k adalah deret geometri dengan rasio c(x − a), sehingga fungsinya dapat dikenali "
        "kembali sebagai 1/(1 − c(x − a)).",
        "Tentukan rasio deretnya, gunakan rumus jumlah geometri, lalu sederhanakan fungsinya.",
        "Contoh: ∑ 3^k (x − 1)^k sama dengan 1/(1 − 3(x − 1)) untuk |x − 1| < 1/3. Latihan: kenali fungsi dari "
        "∑ (−2)^k x^k.",
        "Pembahasan tidak membahas deret dengan koefisien bukan pangkat tetap; kasus itu memerlukan alat lain.",
        "Subbab ini menutup Bab 8 dan menyambung ke keunikan penulisan deret Bab 9.",
        "Menggunakan rumus jumlah geometri di luar daerah kekonvergenannya.",
        S2,
    ),
)
