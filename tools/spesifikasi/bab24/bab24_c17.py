# -*- coding: utf-8 -*-
"""bab24_c17.py — Bab 17 Buku 24: Tinjauan Kerja, Sirkulasi, dan Lintasan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 rangkuman."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Review of Line Integrals*."

BAB = bab(
    "Tinjauan Kerja, Sirkulasi, dan Lintasan",
    "Bab ini merangkum tiga bacaan integral garis: kerja, sirkulasi, dan ketergantungan lintasan.",
    "Tanpa rangkuman medan konservatif; rangkumannya ada pada Buku 25 Bab 6.",
    s(
        "Peta tiga bacaan integral garis",
        "Pembaca mampu memilih bacaan yang sesuai, lalu menjelaskan alasan pemilihannya.",
        ["Kerja untuk lintasan terbuka", "Sirkulasi untuk lintasan tertutup", "Contoh dua soal berbeda"],
        "Lintasan terbuka biasanya dibaca sebagai kerja, sedangkan lintasan tertutup dibaca sebagai sirkulasi. Pemilihan bacaan "
        "menentukan tafsir hasilnya, bukan perhitungannya.",
        "Pertama periksa jenis lintasannya, lalu pilih bacaannya, kemudian tafsirkan hasilnya, misalnya dua soal berbeda.",
        "Contoh: soal pada ruas terbuka dibaca sebagai kerja, sedangkan soal pada lingkaran penuh dibaca sebagai sirkulasi. Latihan: "
        "tentukan bacaan untuk lintasan segitiga tertutup.",
        "Pembahasan tidak membahas fluks; fluks dibahas pada Buku 21 Bab 8.",
        "Subbab ini memakai tafsir kerja Bab 2 dan sirkulasi Bab 8.",
        "Membaca lintasan tertutup sebagai kerja tanpa menyebut sirkulasinya.",
        S1,
    ),
    s(
        "Ringkasan prosedur penilaian",
        "Pembaca mampu menjalankan prosedur, lalu menyusunnya untuk soal campuran.",
        ["Empat langkah penilaian", "Pemeriksaan tanda tiap segmen", "Contoh soal campuran"],
        "Prosedur penilaian tetap sama untuk semua bentuk kurva: parameterisasi, substitusi, hasil kali titik, integrasi. Perbedaan "
        "hanya terletak pada bentuk parameternya.",
        "Pertama parameterisasi kurvanya, lalu substitusi dan kalikan, kemudian integrasikan dan periksa tandanya, misalnya soal "
        "campuran.",
        "Contoh: medan ⟨y, x⟩ pada ruas dari (0, 0) ke (1, 2) memberi ∫(2t + 2t) dt = 2. Latihan: hitung medan ⟨x, y⟩ pada "
        "lintasan yang sama.",
        "Pembahasan tidak membahas prosedur untuk kurva tak halus; contoh memakai kurva halus.",
        "Subbab ini memakai penilaian Bab 3 dan orientasi Bab 9.",
        "Melewati langkah hasil kali titik sehingga diferensialnya tertukar.",
        S2,
    ),
    s(
        "Ringkasan tanda dan arah",
        "Pembaca mampu memeriksa tanda hasil, lalu menjelaskan sumbernya.",
        ["Tanda dari arah tempuh", "Tanda dari arah medan", "Contoh dua sumber tanda"],
        "Tanda hasil integral medan berasal dari dua sumber: arah tempuh dan arah medan terhadap lintasan. Keduanya diperiksa "
        "terpisah agar tidak tertukar.",
        "Pertama periksa arah tempuhnya, lalu arah medannya, kemudian tentukan tanda hasilnya, misalnya dua sumber tanda.",
        "Contoh: medan ⟨−1, 0⟩ pada ruas ke kanan memberi −2, sedangkan pada ruas ke kiri memberi 2. Latihan: tentukan tanda medan "
        "⟨0, −1⟩ pada ruas ke atas.",
        "Pembahasan tidak membahas aturan tanda pada permukaan; aturan itu ada pada Buku 21 Bab 7.",
        "Subbab ini memakai orientasi Bab 9 dan tafsir tanda Bab 1.",
        "Menyalahkan arah tempuh padahal medannya yang berlawanan arah.",
        S3,
    ),
    s(
        "Ringkasan sifat ketergantungan lintasan",
        "Pembaca mampu menggolongkan medan, lalu memakai uji cepat untuk penggolongannya.",
        ["Medan bergantung lintasan", "Medan bebas lintasan", "Contoh dua medan pembanding"],
        "Medan digolongkan menjadi bergantung lintasan dan bebas lintasan. Uji cepat dengan dua lintasan atau turunan silang "
        "mempercepat penggolongannya.",
        "Pertama pilih dua lintasan uji, lalu bandingkan hasilnya, kemudian golongkan medannya, misalnya dua medan pembanding.",
        "Contoh: medan ⟨2x, 2y⟩ tergolong bebas lintasan, sedangkan ⟨−y, x⟩ bergantung lintasan. Latihan: golongkan medan "
        "⟨x + y, x + y⟩.",
        "Pembahasan tidak membahas bukti penggolongan; buktinya ada pada Buku 25 Bab 2.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 12.",
        "Menggolongkan medan dari satu lintasan saja.",
        S1,
    ),
    s(
        "Kasus batas: rangkuman yang menyesatkan pada medan campuran",
        "Pembaca mampu memisahkan medan campuran, lalu merangkum tiap bagiannya sendiri.",
        ["Medan gabungan konservatif dan tidak", "Pemisahan bagian medan", "Contoh medan campuran"],
        "Medan campuran memuat bagian konservatif dan bagian nonkonservatif sekaligus. Rangkuman harus dijalankan per bagian agar "
        "simpulannya tidak salah.",
        "Pertama pisahkan bagian medannya, lalu rangkum tiap bagiannya, kemudian gabungkan hasilnya, misalnya medan campuran.",
        "Contoh: medan ⟨2x − y, 2y + x⟩ memuat bagian bebas lintasan ⟨2x, 2y⟩ dan bagian putar ⟨−y, x⟩. Latihan: pisahkan medan "
        "⟨3x + y, 3y − x⟩.",
        "Pembahasan tidak membahas penguraian medan secara umum; penguraian dibatasi bentuk polinomial.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan.",
        "Menggolongkan medan campuran dari bagian yang paling menonjol saja.",
        S2,
    ),
)
