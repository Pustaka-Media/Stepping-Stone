# -*- coding: utf-8 -*-
"""bab34_c19.py — Bab 19 Buku 34: Tinjauan Terpadu Deret Fourier."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §6.1 deret Fourier."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, ringkasan rumus koefisien dan nilai di titik loncatan."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, ringkasan bentuk trigonometri dan kompleks."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 ringkasan pendekatan fungsi lewat deret."

BAB = bab(
    "Tinjauan Terpadu Deret Fourier",
    "Bab ini menyatukan seluruh gagasan Buku 34 dalam satu tinjauan: dari gagasan superposisi sampai bentuk kompleks, beserta "
    "hal yang perlu diperiksa pada setiap tahap.",
    "Tinjauan bersifat ringkasan dan tidak menambah rumus baru. Rincian tiap rumus tetap berada pada bab asalnya.",
    s(
        "Alur dari gelombang ke deret",
        "Pembaca mampu menceritakan alur penyusunan deret Fourier dari awal sampai akhir.",
        ["Gagasan superposisi", "Ortogonalitas", "Perhitungan koefisien"],
        "Alurnya dimulai dari gagasan bahwa gelombang rumit dapat disusun dari gelombang dasar, dilanjutkan dengan ortogonalitas "
        "yang memungkinkan koefisien dihitung satu per satu, lalu ditutup dengan penulisan deret lengkap.",
        "Tulis alurnya dalam tiga tahap, tandai rumus yang dipakai pada tiap tahap, lalu periksa kelengkapannya.",
        "Contoh: gelombang persegi melewati ketiga tahap dan menghasilkan deret sinus berharmonik ganjil. Latihan: susun alur "
        "untuk gelombang segitiga.",
        "Pembahasan tidak menambahkan tahap baru; alur mengikuti bab yang telah dibahas.",
        "Subbab ini merangkum Bab 1 sampai Bab 4.",
        "Melewati tahap pemeriksaan ortogonalitas lalu memakai rumus koefisien tanpa alasan.",
        S3,
    ),
    s(
        "Rumus pokok dalam satu tempat",
        "Pembaca mampu menyebutkan rumus pokok deret Fourier beserta syarat pemakaiannya.",
        ["Rumus suku tetap", "Rumus kosinus dan sinus", "Pembagi dan batas"],
        "Rumus pokok mencakup suku tetap dengan pembagi 2L, koefisien kosinus dan sinus dengan pembagi L, serta batas integral "
        "selebar satu periode. Syarat pemakaiannya adalah selang selebar periode dengan argumen yang sesuai.",
        "Tulis ketiga rumus, tandai pembaginya, lalu periksa kesesuaiannya dengan periode fungsi yang ditangani.",
        "Contoh: pada periode 2L rumusnya memakai argumen nπx/L. Latihan: sesuaikan rumus untuk fungsi berperiode 6.",
        "Pembahasan tidak membahas bentuk setengah periode secara terpisah; bentuk itu dirujuk ke Bab 8.",
        "Subbab ini merangkum Bab 3, Bab 4, dan Bab 8.",
        "Mencampur pembagi 2π dan 2L sehingga rumusnya tidak konsisten dengan periode yang dipakai.",
        S1,
    ),
    s(
        "Hal yang wajib diperiksa sebelum menghitung",
        "Pembaca mampu menyusun daftar pemeriksaan sebelum perhitungan koefisien dimulai.",
        ["Periode dan selang", "Paritas fungsi", "Titik loncatan"],
        "Daftar pemeriksaan memuat periode, paritas, dan titik loncatan. Ketiganya menentukan bentuk deret, koefisien yang "
        "dapat dilewati, dan nilai yang dicapai deret di titik istimewa.",
        "Periksa ketiga hal itu, catat hasilnya, lalu mulai perhitungan dengan bentuk deret yang sudah dipastikan.",
        "Contoh: fungsi ganjil berperiode 2π dengan satu loncatan per periode memerlukan pemeriksaan ketiga hal itu. Latihan: "
        "susun daftar untuk satu fungsi pilihan.",
        "Pembahasan tidak menyediakan format baku; urutan tiga pemeriksaan dianggap cukup.",
        "Subbab ini merangkum Bab 5 sampai Bab 8.",
        "Melewati pemeriksaan titik loncatan lalu memakai nilai deret di titik itu sebagai nilai fungsi.",
        S2,
    ),
    s(
        "Kesetaraan bentuk trigonometri dan kompleks",
        "Pembaca mampu menunjukkan bahwa kedua bentuk deret menghasilkan gelombang yang sama.",
        ["Rumus Euler", "Hubungan koefisien", "Pemeriksaan nilai"],
        "Kedua bentuk deret menggambarkan gelombang yang sama karena dihubungkan rumus Euler. Pemeriksaan sederhana dapat "
        "dilakukan dengan mengambil bagian imajiner deret kompleks dan membandingkannya dengan deret sinus.",
        "Tulis kedua bentuk, hubungkan koefisiennya, lalu periksa nilainya di satu titik yang sama.",
        "Contoh: bagian imajiner deret kompleks gelombang persegi sama dengan deret sinusnya. Latihan: periksa kesetaraan itu "
        "untuk fungsi x.",
        "Pembahasan tidak membahas pembuktian kesetaraan secara umum; pemeriksaan pada contoh dipakai.",
        "Subbab ini merangkum Bab 18 dan menutup tinjauan rumus.",
        "Membandingkan bagian nyata kedua bentuk lalu menyimpulkan keduanya tidak setara.",
        S4,
    ),
    s(
        "Peta kesulitan soal deret Fourier",
        "Pembaca mampu memperkirakan tingkat kesulitan soal dari ciri fungsinya.",
        ["Fungsi mulus", "Fungsi berloncatan", "Fungsi berganti rumus"],
        "Soal dengan fungsi mulus dan simetris paling mudah karena banyak koefisien lenyap. Fungsi berloncatan menambah "
        "kebutuhan pemeriksaan titik istimewa, sedangkan fungsi berganti rumus menuntut pemecahan integral.",
        "Periksa ketiga ciri itu, perkirakan pekerjaan yang diperlukan, lalu siapkan pemeriksaan yang sesuai.",
        "Contoh: fungsi berganti rumus pada dua selang menuntut dua integral untuk setiap koefisien. Latihan: perkirakan "
        "kesulitan satu soal pilihan.",
        "Pembahasan tidak memberi skala kesulitan yang baku; perkiraan didasarkan pada ciri fungsi.",
        "Subbab ini menutup Bab 19 dan menyambung ke latihan lintas topik Bab 20.",
        "Menganggap semua soal deret Fourier sama panjangnya sehingga perencanaan waktu meleset.",
        S3,
    ),
)
