# -*- coding: utf-8 -*-
"""bab24_c21.py — Bab 21 Buku 24: Studi Kasus Lintasan Majemuk."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 studi kasus kerja."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with Composite Paths*."

BAB = bab(
    "Studi Kasus: Menghitung Kerja pada Sistem Lintasan Majemuk",
    "Bab ini menuntun perhitungan kerja pada lintasan berpotongan beberapa segmen dan lengkung. Spesifikasi kasus: lintasan "
    "majemuk dengan satu medan gaya berkomponen polinomial sehingga hasilnya dapat diverifikasi melalui perhitungan per segmen.",
    "Kasus dibatasi pada medan gaya bidang berkomponen polinomial derajat satu dan lintasan majemuk tiga sampai empat bagian.",
    s(
        "Membaca sketsa lintasan majemuk",
        "Pembaca mampu membaca sketsa, lalu menyusun daftar segmen beserta arahnya.",
        ["Pembacaan titik sudut", "Daftar segmen berarah", "Contoh lintasan tiga segmen"],
        "Sketsa lintasan majemuk dibaca dengan mencatat titik sudutnya menurut urutan tempuh. Daftar segmen berarah itu menjadi dasar "
        "perhitungan per bagian.",
        "Pertama tandai titik sudutnya, lalu susun daftar segmen menurut arah tempuh, kemudian tentukan parameterisasi tiap segmen, "
        "misalnya lintasan tiga segmen.",
        "Contoh: lintasan dari (0, 0) ke (2, 0), lalu ke (2, 2), lalu ke (0, 2) memiliki tiga segmen berarah. Latihan: susun daftar "
        "segmen untuk lintasan empat titik.",
        "Pembahasan tidak membahas lintasan dengan segmen lengkung; segmen lengkung diuji pada Subbab C.",
        "Subbab ini memakai penilaian Bab 3 dan kurva bersegmen Bab 4.",
        "Mengabaikan arah tempuh sehingga urutan titik sudutnya tertukar.",
        S1,
    ),
    s(
        "Memilih parameterisasi tiap segmen",
        "Pembaca mampu memilih parameter, lalu menyusun integral tiap segmen.",
        ["Parameter linear untuk segmen lurus", "Batas parameter yang naik", "Contoh dua segmen tegak lurus"],
        "Segmen lurus paling tepat diparameterisasi secara linear dari titik awal ke titik akhir. Batas parameter yang selalu naik "
        "menjaga arah tempuh sesuai sketsa.",
        "Pertama tentukan titik awal dan akhir segmen, lalu susun parameter linearnya, kemudian tuliskan integralnya, misalnya dua "
        "segmen tegak lurus.",
        "Contoh: segmen dari (2, 0) ke (2, 2) diparameterisasi r(t) = (2, 2t) dengan 0 ≤ t ≤ 1. Latihan: parameterisasi segmen dari "
        "(2, 2) ke (0, 2).",
        "Pembahasan tidak membahas parameterisasi yang lebih lambat atau lebih cepat; parameter linear dipakai selalu.",
        "Subbab ini memakai Subbab A dan parameterisasi Buku 21 Bab 1.",
        "Memakai batas 0 sampai 1 tanpa menyesuaikan panjang segmennya.",
        S2,
    ),
    s(
        "Menghitung kerja segmen lurus",
        "Pembaca mampu menghitung kerja tiap segmen, lalu memeriksa tandanya.",
        ["Hasil kali titik dengan turunan tetap", "Pemeriksaan tanda per segmen", "Contoh medan gaya polinomial"],
        "Pada segmen lurus, turunan parameternya tetap sehingga hasil kali titiknya menjadi fungsi linear parameter. Pemeriksaan "
        "tanda tiap segmen mencegah kesalahan penjumlahan.",
        "Pertama substitusikan medannya, lalu kalikan dengan turunan tetapnya, kemudian integrasikan dan periksa tandanya, misalnya "
        "medan gaya polinomial.",
        "Contoh: medan ⟨x, y⟩ pada segmen dari (0, 0) ke (2, 0) memberi ∫2t dt = 2. Latihan: hitung medan yang sama pada segmen "
        "berikutnya.",
        "Pembahasan tidak membahas medan yang berganti di antara segmen; medan kasus berlaku di seluruh lintasan.",
        "Subbab ini memakai Subbab B dan Subbab A Bab 4.",
        "Menghitung kerja segmen dengan panjang segmen sebagai pengganti integralnya.",
        S3,
    ),
    s(
        "Menghitung kerja segmen lengkung",
        "Pembaca mampu menghitung kerja busur, lalu menggabungkannya dengan segmen lurus.",
        ["Parameterisasi busur lingkaran", "Penggabungan dengan segmen lurus", "Contoh busur seperempat lingkaran"],
        "Segmen lengkung pada kasus biasanya berupa busur lingkaran berpusat di salah satu titik sudut. Kerjanya dihitung dengan "
        "parameter sudut lalu digabungkan dengan segmen lurus lainnya.",
        "Pertama parameterisasi busurnya, lalu hitung kerjanya, kemudian jumlahkan dengan segmen sebelumnya, misalnya busur "
        "seperempat lingkaran.",
        "Contoh: medan ⟨−y, x⟩ pada busur satuan dari (1, 0) ke (0, 1) memberi π/2. Latihan: gabungkan busur itu dengan segmen "
        "lurus sebelum dan sesudahnya.",
        "Pembahasan tidak membahas busur elips; kasus memakai busur lingkaran.",
        "Subbab ini memakai Subbab C dan sirkulasi Bab 8.",
        "Memakai batas sudut yang berlawanan arah sehingga tandanya terbalik.",
        S1,
    ),
    s(
        "Verifikasi dan laporan kerja majemuk",
        "Pembaca mampu memverifikasi hasil, lalu menyusun laporan singkat kasusnya.",
        ["Verifikasi dengan perhitungan per segmen", "Pemeriksaan tanda dan satuan", "Contoh laporan kasus"],
        "Hasil kerja majemuk diverifikasi dengan menghitung ulang per segmen dan memeriksa tanda serta satuannya. Laporan kasus "
        "memuat daftar segmen, kerja tiap segmen, jumlah, dan verifikasinya.",
        "Pertama susun daftar segmen, lalu tuliskan kerja tiap segmen, kemudian jumlahkan dan verifikasi hasilnya, misalnya laporan "
        "kasus.",
        "Contoh: laporan memuat kerja 2, 2, dan 0 pada tiga segmen dengan jumlah 4 yang terverifikasi. Latihan: susun laporan untuk "
        "lintasan empat segmen dengan satu busur.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini.",
        "Melaporkan jumlah kerja tanpa daftar segmen sehingga kesalahan tidak terlacak.",
        S2,
    ),
)
