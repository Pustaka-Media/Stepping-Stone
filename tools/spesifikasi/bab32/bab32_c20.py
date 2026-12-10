# -*- coding: utf-8 -*-
"""bab32_c20.py — Bab 20 Buku 32: Studi Kasus: Memilih Orde Aproksimasi untuk Suatu Masalah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 soal pemilihan orde aproksimasi."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, studi kasus pemilihan orde dan pusat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal pemilihan orde."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal bertingkat pemilihan orde."

BAB = bab(
    "Studi Kasus: Memilih Orde Aproksimasi untuk Suatu Masalah",
    "Bab ini menutup Buku 32 dengan lima kasus pemilihan orde aproksimasi, masing-masing dengan tuntutan ketelitian dan "
    "batasan perhitungan yang berbeda.",
    "Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; "
    "yang disediakan adalah langkah kerja dan pemeriksaan.",
    s(
        "Kasus nilai fungsi di titik dekat nol",
        "Pembaca mampu memilih orde untuk menghampiri nilai fungsi di dekat nol dengan toleransi tertentu.",
        ["Pusat nol", "Orde minimum", "Jaminan ketelitian"],
        "Untuk sasaran dekat nol, pusat nol sudah memadai dan orde minimum ditentukan dari toleransi. Kasus ini menjadi "
        "acuan sebelum kasus yang lebih rumit.",
        "Tetapkan toleransi, tentukan orde dari batas galat, hitung nilainya, lalu tulis jaminan ketelitiannya.",
        "Contoh: e^{0,15} dengan toleransi 10⁻⁴ memerlukan n = 3 dan memberi 1,161813. Latihan: kerjakan untuk sin 0,25 "
        "dengan toleransi 10⁻⁵.",
        "Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.",
        "Subbab ini menggabungkan Bab 8 dan Bab 18 dalam satu kasus.",
        "Memilih orde dari kebiasaan tanpa menghitung batas galatnya.",
        S2,
    ),
    s(
        "Kasus nilai fungsi jauh dari pusat",
        "Pembaca mampu memindahkan pusat agar orde yang diperlukan tetap rendah.",
        ["Pemilihan pusat", "Orde tiap pusat", "Perbandingan hasil"],
        "Sasaran jauh dari nol menuntut pusat yang lebih dekat agar orde tetap rendah. Pusat dipilih di titik yang "
        "turunannya mudah dihitung dan dekat dengan sasaran.",
        "Hitung orde untuk pusat nol, hitung orde untuk pusat dekat, bandingkan, lalu pilih yang paling hemat.",
        "Contoh: ln(1,4) lewat pusat 1 cukup akurat dengan n = 5, sedangkan lewat pusat 0 memerlukan puluhan suku. Latihan: "
        "bandingkan untuk √3,8.",
        "Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.",
        "Subbab ini menggabungkan Bab 6 dan Bab 8 dalam satu kasus.",
        "Mempertahankan pusat nol lalu menambah orde sampai batas perhitungan.",
        S1,
    ),
    s(
        "Kasus tuntutan ketelitian tinggi",
        "Pembaca mampu merancang perhitungan untuk tuntutan ketelitian yang tinggi.",
        ["Orde besar", "Batas galat kecil", "Pemeriksaan angka mesin"],
        "Untuk tuntutan ketelitian tinggi, orde harus besar dan hasilnya harus diperiksa terhadap ketelitian angka mesin. "
        "Melewati batas itu membuat penambahan suku tidak lagi menambah ketelitian.",
        "Tentukan orde dari toleransi, hitung batasnya, lalu bandingkan dengan ketelitian angka yang tersedia.",
        "Contoh: menuntut galat 10⁻⁸ pada e^{0,5} memerlukan n = 8 dengan batas 8,9·10⁻⁹. Latihan: tentukan orde untuk cos 0,5 dengan "
        "toleransi 10⁻¹².",
        "Pembahasan tidak membahas galat pembulatan mesin secara rinci; hal itu menjadi isi Buku 33 Bab 8.",
        "Subbab ini menggabungkan Bab 8 dan pembacaan hasil Bab 18.",
        "Menambah suku terus tanpa memeriksa apakah angka mesin masih menampungnya.",
        S4,
    ),
    s(
        "Kasus aproksimasi untuk limit",
        "Pembaca mampu memilih orde ekspansi yang tepat pada masalah limit.",
        ["Pengenalan bentuk", "Orde penyingkap", "Hasil limit"],
        "Pada masalah limit, orde dipilih agar bentuk tak tentunya hilang. Orde yang lebih tinggi hanya menambah "
        "pekerjaan tanpa mengubah hasil.",
        "Kenali bentuknya, ekspansikan sampai dua suku tak nol, sederhanakan, lalu hitung limitnya.",
        "Contoh: (tan x − x)/x³ memerlukan ekspansi sampai orde tiga dan memberi 1/3. Latihan: hitung (x − arctan x)/x³.",
        "Pembahasan tidak menuntut ekspansi lebih dari lima suku.",
        "Subbab ini menggabungkan Bab 11 dan Bab 12 dalam satu kasus.",
        "Memakai orde yang terlalu rendah sehingga bentuk tak tentunya tetap ada.",
        S3,
    ),
    s(
        "Kasus perhitungan integral dengan jaminan",
        "Pembaca mampu menghitung integral numerik lewat deret dengan jaminan ketelitian.",
        ["Deret integran", "Integrasi suku demi suku", "Batas galat"],
        "Integral numerik lewat deret menuntut pemilihan banyak suku agar batas galatnya di bawah toleransi. Batas galat "
        "diambil dari suku pertama yang dibuang setelah integrasi.",
        "Susun deret integrannya, integrasikan, tentukan banyak suku, lalu tulis hasil beserta jaminannya.",
        "Contoh: ∫ dari 0 sampai 1 e^{−x²} dx dengan empat suku memberi 0,7429 dengan galat di bawah 0,005. Latihan: "
        "tentukan banyak suku untuk galat di bawah 10⁻⁴.",
        "Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.",
        "Subbab ini menggabungkan Buku 31 Bab 18 dan Bab 8 dalam satu kasus.",
        "Menjumlahkan suku tanpa memeriksa besar suku pertama yang dibuang.",
        S2,
    ),
    s(
        "Kasus menulis laporan pemilihan orde",
        "Pembaca mampu menuliskan laporan pemilihan orde yang dapat diperiksa.",
        ["Struktur laporan", "Alasan pemilihan orde", "Jaminan hasil"],
        "Laporan pemilihan orde memuat masalahnya, pusat yang dipilih, orde dengan alasannya, hasil, dan jaminan "
        "ketelitiannya. Struktur ini membuat keputusan dapat diperiksa ulang.",
        "Tulis masalah, pusat, orde beserta alasannya, hasil, dan jaminan, lalu periksa kelengkapan unsurnya.",
        "Contoh: laporan untuk e^{0,15} memuat pusat 0, n = 3, hasil 1,161813, jaminan empat angka. Latihan: susun "
        "laporan untuk kasus Subbab B.",
        "Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.",
        "Subbab ini menggabungkan Bab 16 dan Bab 18 serta menutup Bab 20.",
        "Menuliskan orde tanpa menjelaskan dasar pemilihannya.",
        S1,
    ),
)
