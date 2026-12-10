# -*- coding: utf-8 -*-
"""bab33_c05.py — Bab 5 Buku 33: Perbandingan Cepat-Lambat dan Kegagalan Metode Akar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 perbandingan metode hampiran akar."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 catatan laju konvergensi metode Newton dan sekan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, tabel perbandingan iterasi pada soal yang sama."
S4 = "Paul's Online Math Notes, *Calculus I — Newton's Method*, peringatan kasus tebakan awal yang gagal."

BAB = bab(
    "Perbandingan Cepat-Lambat dan Kegagalan Metode Akar",
    "Bab ini membandingkan metode bagi dua, sekan, dan Newton pada soal yang sama, lalu mengumpulkan pola kegagalan yang "
    "muncul pada masing-masing metode.",
    "Perbandingan dilakukan lewat jumlah langkah untuk mencapai toleransi tertentu, bukan lewat analisis orde secara "
    "formal. Pembuktian laju konvergensi berada di luar cakupan buku ini.",
    s(
        "Menyiapkan tabel perbandingan yang adil",
        "Pembaca mampu menyusun tabel perbandingan dengan soal, tebakan, dan toleransi yang sama.",
        ["Soal tunggal", "Toleransi seragam", "Kolom jumlah langkah"],
        "Perbandingan baru bermakna bila soal, tebakan awal, dan toleransi penghentiannya sama. Tabel mencatat langkah, "
        "nilai akhir, dan selisih terhadap nilai acuan.",
        "Tetapkan satu soal, satu toleransi, lalu jalankan setiap metode dan catat langkah sampai kriteria terpenuhi.",
        "Contoh: pada x² − 2 dengan toleransi 10⁻⁶, bagi dua memerlukan 20 langkah, sekan 6 langkah, Newton 4 langkah. "
        "Latihan: susun tabel serupa untuk x² − 3.",
        "Pembahasan tidak menormalkan biaya hitung per langkah; hanya jumlah langkah yang dibandingkan.",
        "Subbab ini melanjutkan tiga metode akar pada Bab 2 sampai Bab 4.",
        "Membandingkan metode dengan toleransi berbeda sehingga hasilnya menyesatkan.",
        S3,
    ),
    s(
        "Metode bagi dua sebagai pembanding aman",
        "Pembaca mampu menjelaskan kelebihan dan kekurangan metode bagi dua dalam perbandingan.",
        ["Jaminan konvergensi", "Lambat tetapi pasti", "Syarat tanda berlawanan"],
        "Metode bagi dua selalu konvergen bila dua titik awal mengapit akar dengan tanda fungsi berlawanan. Kelemahannya "
        "hanya kecepatan, karena setiap langkah memangkas selang menjadi separuh.",
        "Periksa tanda fungsi di ujung selang, pangkas separuh tiap langkah, lalu hitung galat dari panjang selang akhir.",
        "Contoh: selang [1, 2] memerlukan 20 pemangkasan agar panjangnya di bawah 10⁻⁶. Latihan: hitung jumlah langkah "
        "untuk selang [1, 3].",
        "Pembahasan tidak menuntut bukti teorema nilai antara; jaminan diterima sebagai sifat metode.",
        "Subbab ini melanjutkan Subbab A dan berperan sebagai pembanding yang aman.",
        "Memakai bagi dua pada selang yang kedua ujungnya bertanda sama.",
        S1,
    ),
    s(
        "Mengukur laju lewat penyusutan galat",
        "Pembaca mampu menaksir laju metode dari perbandingan galat berurutan.",
        ["Galat berurutan", "Nisbah penyusutan", "Pembacaan tabel"],
        "Laju metode terbaca dari nisbah galat berurutan. Bagi dua memberi nisbah tetap sekitar 0,5, sekan menyusut lebih "
        "tajam, dan Newton menyusut paling tajam pada akar sederhana.",
        "Catat galat tiap langkah, hitung nisbahnya, lalu bandingkan dengan pola yang diharapkan pada tiap metode.",
        "Contoh: bagi dua memberi galat 0,25; 0,125; 0,0625 dengan nisbah 0,5. Latihan: hitung nisbah galat Newton pada "
        "dua langkah pertama.",
        "Pembahasan tidak memakai notasi orde konvergensi; pola nisbah dipakai sebagai pengganti.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi alat baca tabel perbandingan.",
        "Menghitung nisbah dari galat bertanda sehingga tandanya mengaburkan penyusutan.",
        S2,
    ),
    s(
        "Kegagalan karena tebakan awal",
        "Pembaca mampu menunjukkan bagaimana tebakan awal menjatuhkan metode yang tampak unggul.",
        ["Tebakan di titik stasioner", "Tebakan jauh dari akar", "Perbandingan hasil"],
        "Metode Newton dan sekan bergantung pada tebakan awal, sedangkan bagi dua hanya menuntut pengapit akar. Tebakan di "
        "titik stasioner atau terlalu jauh dapat membuat kedua metode cepat itu melenceng.",
        "Uji beberapa tebakan, catat mana yang gagal, lalu bandingkan dengan hasil bagi dua pada selang yang sama.",
        "Contoh: f(x) = x³ − 2x + 2 dengan tebakan 0 membuat Newton berayun antara 0 dan 1, sedangkan bagi dua pada [−2, "
        "−1] tetap berjalan. Latihan: ulangi dengan tebakan −1,5.",
        "Pembahasan tidak membahas daerah tarik konvergensi secara formal; pengujian tebakan dipakai sebagai pengganti.",
        "Subbab ini melanjutkan Subbab A dan menjadi sisi lemah metode cepat.",
        "Menyimpulkan metode terbaik dari satu tebakan yang kebetulan berhasil.",
        S4,
    ),
    s(
        "Kegagalan karena bentuk fungsi",
        "Pembaca mampu mengenali bentuk fungsi yang menyulitkan metode tertentu.",
        ["Akar ganda", "Turunan nol di akar", "Fungsi berosilasi"],
        "Akar ganda membuat Newton melambat karena turunannya ikut mendekati nol. Fungsi berosilasi cepat menyulitkan "
        "pemilihan tebakan, sedangkan bagi dua tetap aman asalkan pengapitnya benar.",
        "Periksa kerataan grafik di dekat akar, hitung turunan di akar, lalu pilih metode yang tidak bergantung turunan.",
        "Contoh: f(x) = (x − 1)² memiliki akar ganda di 1 sehingga Newton hanya menyusutkan galat menjadi separuh tiap "
        "langkah. Latihan: bandingkan dengan bagi dua pada [0, 2].",
        "Pembahasan tidak membahas modifikasi untuk akar ganda; gejalanya cukup dikenali.",
        "Subbab ini melanjutkan Subbab D dan melengkapi daftar kegagalan.",
        "Menganggap lambatnya Newton sebagai kesalahan hitung, bukan sifat akar ganda.",
        S2,
    ),
    s(
        "Memilih metode untuk pekerjaan nyata",
        "Pembaca mampu memilih metode akar berdasarkan jaminan, kecepatan, dan kemudahan turunan.",
        ["Kebutuhan jaminan", "Ketersediaan turunan", "Batas waktu hitung"],
        "Bagi dua dipilih ketika jaminan lebih penting daripada kecepatan. Newton dipilih ketika turunan mudah dihitung dan "
        "tebakan awal dapat dipercaya. Sekan dipakai bila turunan sulit diperoleh.",
        "Tentukan kebutuhan jaminan, periksa ketersediaan turunan, lalu pilih metode dan tetapkan kriteria penghentian.",
        "Contoh: untuk akar x = cos x yang turunannya mudah, Newton dipilih dan mencapai 0,739085 dalam tiga langkah. "
        "Latihan: tentukan pilihan untuk fungsi yang turunannya panjang.",
        "Pembahasan tidak membahas metode gabungan yang lebih rumit; pilihan di antara tiga metode dianggap cukup.",
        "Subbab ini melanjutkan seluruh bab dan menyambung ke integrasi numerik Bab 6.",
        "Memilih metode tercepat tanpa memeriksa apakah tebakan awalnya masuk akal.",
        S1,
    ),
    s(
        "Membaca hasil akhir bersama batas galatnya",
        "Pembaca mampu menuliskan hasil perbandingan dengan batas galat yang jujur.",
        ["Batas dari kriteria", "Angka yang dijamin", "Penyajian tabel"],
        "Setiap hasil ditulis bersama batas galat yang berasal dari kriteria penghentian. Hasil Newton yang berhenti pada "
        "selisih 10⁻⁶ tidak boleh ditulis sampai delapan angka.",
        "Ambil batas dari kriteria, tentukan angka terakhir yang dijamin, lalu bulatkan dan sajikan dalam tabel.",
        "Contoh: hasil 1,41421356 dengan batas 10⁻⁶ disajikan sebagai 1,41421. Latihan: sajikan hasil bagi dua dengan "
        "batas 10⁻⁴.",
        "Pembahasan tidak membahas pembulatan berganda; batas diambil dari kriteria terakhir.",
        "Subbab ini menutup Bab 5 dan menjadi kebiasaan penyajian pada bab berikutnya.",
        "Menyalin seluruh angka keluaran iterasi tanpa memeriksa batas galatnya.",
        S3,
    ),
)
