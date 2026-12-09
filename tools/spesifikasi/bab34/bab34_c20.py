# -*- coding: utf-8 -*-
"""bab34_c20.py — Bab 20 Buku 34: Latihan Aplikasi Lintas Topik: Transformasi dan Identitas Fourier."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal penerapan identitas deret Fourier."
S2 = "MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal identitas bilangan dari deret Fourier."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan pemakaian nilai deret di titik tertentu."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 latihan pemeriksaan identitas lewat deret."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Transformasi dan Identitas Fourier",
    "Bab ini memakai deret Fourier untuk memperoleh identitas bilangan dan memeriksa kesetaraan nilai, sekaligus melatih "
    "peralihan antara bentuk trigonometri dan bentuk kompleks.",
    "Latihan dibatasi pada identitas yang muncul dari titik tertentu dan dari identitas Parseval. Pembahasan transformasi "
    "Fourier sebagai alat lanjut tidak dilakukan.",
    s(
        "Identitas dari nilai deret di satu titik",
        "Pembaca mampu memperoleh identitas bilangan dengan memasukkan satu nilai ke dalam deret Fourier.",
        ["Pemilihan titik", "Deret bilangan", "Penyelesaian identitas"],
        "Memasukkan satu nilai x ke dalam deret yang sudah diketahui memberi deret bilangan. Bila nilai fungsi di titik itu "
        "diketahui, deret bilangan tersebut dapat dijumlahkan.",
        "Pilih titik yang nilainya mudah dihitung, masukkan ke deret, lalu samakan dengan nilai fungsi di titik itu.",
        "Contoh: memasukkan x = 0 pada deret x² memberi π²/3 − 4 + 1 − 4/9 + … = 0. Latihan: masukkan x = π pada deret yang "
        "sama.",
        "Pembahasan tidak membahas pemilihan titik terbaik; titik yang dipakai dijelaskan pada contoh.",
        "Subbab ini melanjutkan nilai deret Bab 6 dan Bab 13 dalam bentuk latihan identitas.",
        "Memasukkan titik loncatan lalu memakai nilai fungsi, bukan rata-rata dua sisinya.",
        S3,
    ),
    s(
        "Identitas dari Parseval",
        "Pembaca mampu memperoleh identitas jumlah kuadrat lewat Parseval.",
        ["Energi rata-rata", "Kuadrat koefisien", "Penyelesaian deret"],
        "Parseval menyamakan energi rata-rata fungsi dengan jumlah kuadrat koefisiennya. Dengan koefisien yang sudah diketahui, "
        "persamaan itu memberi jumlah deret kuadrat kebalikan.",
        "Hitung energi rata-rata, susun persamaan Parseval, lalu selesaikan deret yang dicari.",
        "Contoh: gelombang persegi memberi 1 + 1/9 + 1/25 + … = π²/8. Latihan: pakai fungsi x untuk memperoleh identitas lain.",
        "Pembahasan tidak membahas kekonvergenan deret bilangan secara terpisah; hasilnya dipakai langsung.",
        "Subbab ini melanjutkan Parseval Bab 10 dan menjadi latihan identitas kedua.",
        "Lupa faktor seperdua sehingga deret yang diperoleh bernilai dua kali terlalu besar.",
        S1,
    ),
    s(
        "Latihan peralihan ke bentuk kompleks",
        "Pembaca mampu mengubah deret trigonometri ke bentuk kompleks dan sebaliknya.",
        ["Rumus Euler", "Penggabungan suku", "Pemeriksaan hasil"],
        "Peralihan dilakukan dengan mengganti kosinus dan sinus menurut rumus Euler, lalu menggabungkan suku berindeks positif "
        "dan negatif. Pemeriksaan dilakukan dengan mengambil bagian nyata atau imajiner hasilnya.",
        "Ganti fungsi trigonometri, gabungkan suku, tulis penjumlahan atas seluruh indeks, lalu periksa satu nilai.",
        "Contoh: deret sinus gelombang persegi berpadanan dengan koefisien −i/(nπ) pada indeks ganjil. Latihan: ubah deret "
        "kosinus fungsi x² ke bentuk kompleks.",
        "Pembahasan tidak membahas perhitungan kompleks yang panjang; contoh dipilih dari deret sederhana.",
        "Subbab ini melanjutkan bentuk kompleks Bab 18 dalam bentuk latihan.",
        "Menggabungkan suku tanpa memasangkan indeks negatifnya sehingga deretnya tidak setara.",
        S2,
    ),
    s(
        "Latihan membandingkan dua cara memperoleh nilai",
        "Pembaca mampu membandingkan nilai yang diperoleh dari deret dan dari rumus tertutup.",
        ["Nilai dari deret", "Nilai dari rumus", "Kesimpulan kesetaraan"],
        "Nilai yang diperoleh dari deret terpotong dibandingkan dengan nilai dari rumus tertutup. Kesesuaian keduanya "
        "menandakan deret dan koefisiennya sudah benar.",
        "Hitung nilai dari kedua cara, bandingkan selisihnya, lalu simpulkan kesetaraannya.",
        "Contoh: deret x dengan tiga suku di x = 1 memberi 0,8677 sedangkan nilai fungsinya 1. Latihan: hitung dengan lima "
        "suku dan bandingkan.",
        "Pembahasan tidak menetapkan ambang kesesuaian; besarnya selisih dipakai sebagai penilaian.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan silang.",
        "Membandingkan deret terpotong dengan nilai fungsi di titik loncatan sehingga selisihnya selalu besar.",
        S4,
    ),
    s(
        "Latihan menyusun deret dari grafik",
        "Pembaca mampu menyusun deret dari grafik fungsi tanpa rumus tertulis.",
        ["Pembacaan grafik", "Penentuan rumus bagian", "Perhitungan koefisien"],
        "Grafik dibaca untuk menentukan rumus pada tiap bagian selang, lalu paritas dan titik loncatannya dicatat. Setelah itu "
        "koefisien dihitung seperti biasa.",
        "Baca grafik, tulis rumus tiap bagian, periksa paritas, lalu hitung koefisiennya.",
        "Grafik berbentuk segitiga pada 0 sampai π memberi deret kosinus dengan penurunan 1/n². Latihan: susun deret untuk "
        "grafik berbentuk trapesium.",
        "Pembahasan tidak membahas grafik hasil pengukuran berderau; grafik dianggap berasal dari fungsi pasti.",
        "Subbab ini menutup Bab 20 dan menyambung ke studi kasus Bab 21.",
        "Membaca grafik pada satu bagian saja lalu memakai rumusnya untuk seluruh selang.",
        S3,
    ),
)
