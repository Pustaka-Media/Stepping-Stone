# -*- coding: utf-8 -*-
"""bab18_c20.py — Bab 20 Buku 18: Studi Kasus: Optimasi Sistem dengan Kendala."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus kendala."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 studi kasus."

BAB = bab(
    "Studi Kasus: Optimasi Sistem dengan Kendala",
    "Bab ini menuntun satu masalah nyata yang menuntut seluruh alur optimasi terkendala sampai simpulan. "
    "Spesifikasi kasus: optimasi kendala anggaran pada dua peubah beserta kandidat dan hasil pemeriksaan yang "
    "diserahkan.",
    "Tanpa pembahasan model ekonometrika dan optimasi dinamis; studi kasus dibatasi pada sistem dua peubah dengan satu "
    "atau dua kendala linear.",
    s(
        "Perumusan kasus anggaran dua komoditas",
        "Pembaca mampu merumuskan kasus anggaran dua komoditas, lalu menuliskan sasaran dan kendalanya.",
        [
            "Dua komoditas dengan harga tetap",
            "Manfaat sebagai fungsi sasaran",
            "Contoh anggaran 3x + 5y = 60",
        ],
        "Kasus anggaran dua komoditas dirumuskan dengan kendala pengeluaran linear dan fungsi manfaat dua peubah. Seluruh "
        "harga dianggap tetap sepanjang analisis.",
        "Pertama tetapkan harga dan anggarannya, lalu susun fungsi manfaatnya, kemudian tulis kendalanya, misalnya "
        "3x + 5y = 60.",
        "Contoh: anggaran 3x + 5y = 60 dengan manfaat U(x, y) = x y menjadi kasus optimasi terbatas. Latihan: rumuskan "
        "kasus anggaran 2x + 4y = 40 dengan manfaat x²y.",
        "Pembahasan tidak membahas perubahan harga; seluruh kasus memakai harga tetap.",
        "Subbab ini memakai aplikasi ekonomi Bab 12 dan kendala Bab 8.",
        "Menuliskan anggaran sebagai pertidaksamaan tanpa menyebut batasnya, sehingga kendalanya tidak jelas.",
        S1,
    ),
    s(
        "Penyelesaian dan pemeriksaan kandidat",
        "Pembaca mampu menyelesaikan kasus anggaran, lalu memeriksa kandidatnya pada kendala dan syarat gradien.",
        [
            "Sistem Lagrange untuk kasus anggaran",
            "Pemeriksaan kandidat pada kendala",
            "Contoh U(x, y) = x y dengan 3x + 5y = 60",
        ],
        "Kandidat kasus anggaran dicari dengan menyamakan gradien manfaat dan gradien anggaran. Kandidat itu lalu "
        "diperiksa pada persamaan anggarannya.",
        "Pertama susun sistem Lagrangenya, lalu selesaikan bersama anggarannya, kemudian periksa kandidatnya, misalnya "
        "x y dengan 3x + 5y = 60 memberi (10, 6).",
        "Contoh: U(x, y) = x y dengan anggaran 3x + 5y = 60 memiliki kandidat (10, 6) dengan manfaat 60. Latihan: "
        "selesaikan U(x, y) = x y dengan anggaran 2x + 2y = 40.",
        "Pembahasan tidak membahas kandidat di batas anggaran berupa titik sudut; bentuk itu hanya disinggung.",
        "Subbab ini memakai Subbab A dan penyelesaian Lagrange Bab 12.",
        "Menyelesaikan sistem gradien tanpa memasukkan persamaan anggaran, sehingga kandidatnya tidak memenuhi kendala.",
        S2,
    ),
    s(
        "Tafsir pengali pada kasus anggaran",
        "Pembaca mampu menafsirkan pengali kasus anggaran, lalu menjelaskan artinya bagi keputusan pembelian.",
        [
            "Nilai bayangan satu satuan anggaran",
            "Perbandingan pengali dengan harga",
            "Contoh λ = 2 pada anggaran 3x + 5y = 60",
        ],
        "Pengali pada kasus anggaran menyatakan tambahan manfaat dari satu satuan tambahan anggaran. Nilainya dipakai "
        "menilai apakah penambahan anggaran masih bermanfaat.",
        "Pertama hitung pengalinya, lalu tafsirkan besarannya, kemudian hubungkan dengan keputusan, misalnya λ = 2 berarti "
        "satu satuan anggaran menambah manfaat 2.",
        "Contoh: pada U(x, y) = x y dengan anggaran 3x + 5y = 60, pengalinya 2 sehingga tambahan satu satuan anggaran "
        "menaikkan manfaat sekitar 2. Latihan: tafsirkan pengali 1,5 pada kasus anggaran lain.",
        "Pembahasan tidak membahas perubahan selera konsumen; tafsir dibatasi pada kepekaan terhadap anggaran.",
        "Subbab ini memakai tafsir pengali Bab 12 dan tinjauan Bab 19.",
        "Menafsirkan pengali sebagai harga satuan komoditas, padahal pengali menyatakan kepekaan terhadap anggaran.",
        S3,
    ),
    s(
        "Kasus dua kendala: anggaran dan kuota",
        "Pembaca mampu menyelesaikan kasus dengan anggaran dan kuota, lalu memeriksa kedua kendalanya.",
        [
            "Kendala anggaran dan kendala kuota",
            "Dua pengali pada satu kasus",
            "Contoh 3x + 5y = 60 dengan x + y = 16",
        ],
        "Kasus dua kendala memerlukan dua pengali, satu untuk anggaran dan satu untuk kuota. Kandidatnya harus memenuhi "
        "kedua persamaan kendala sekaligus.",
        "Pertama susun sistem dua pengalinya, lalu selesaikan bersama kedua kendalanya, kemudian periksa keduanya, "
        "misalnya 3x + 5y = 60 dengan x + y = 16 memberi (10, 6).",
        "Contoh: kendala 3x + 5y = 60 dan x + y = 16 berpotongan di (10, 6), sehingga kandidatnya tunggal. Latihan: "
        "periksa kandidat kendala 2x + 4y = 40 dan x + y = 12.",
        "Pembahasan tidak membahas kuota yang berupa pertidaksamaan; bentuk itu diperiksa dengan membandingkan batasnya.",
        "Subbab ini memakai dua kendala Bab 9 dan Subbab B.",
        "Memakai satu pengali untuk dua kendala, sehingga kandidatnya tidak memenuhi salah satu kendala.",
        S1,
    ),
    s(
        "Kasus batas: kuota yang tidak membatasi",
        "Pembaca mampu menentukan kuota yang tidak membatasi, lalu menjelaskan akibatnya bagi hasil optimum.",
        [
            "Kuota yang lebih longgar daripada kebutuhan",
            "Pengali kuota yang bernilai nol",
            "Contoh kuota x + y = 30 pada anggaran 3x + 5y = 60",
        ],
        "Kuota yang lebih longgar daripada kebutuhan optimum tidak mengubah hasil, sehingga pengalinya bernilai nol. "
        "Kasus itu diselesaikan seperti masalah satu kendala.",
        "Pertama selesaikan kasus anggaran tanpa kuota, lalu periksa apakah hasilnya memenuhi kuota, kemudian simpulkan, "
        "misalnya (10, 6) memenuhi x + y = 30.",
        "Contoh: pada U(x, y) = x y dengan anggaran 3x + 5y = 60 dan kuota x + y = 30, kandidat (10, 6) sudah memenuhi "
        "kuota sehingga pengali kuotanya nol. Latihan: periksa kuota x + y = 12 pada kasus yang sama.",
        "Pembahasan tidak membahas kuota yang berubah sepanjang waktu; kuota dianggap tetap.",
        "Subbab ini memakai Subbab D dan menutup rangkaian studi kasus.",
        "Memaksakan dua pengali pada kuota yang tidak membatasi, sehingga sistemnya tidak berpenyelesaian.",
        S2,
    ),
    s(
        "Laporan hasil dan pemeriksaan akhir",
        "Pembaca mampu menyusun laporan hasil studi kasus, lalu menjalankan pemeriksaan akhir atas laporannya.",
        [
            "Susunan laporan: model, kandidat, nilai, tafsir",
            "Pemeriksaan kendala dan jenis titik",
            "Contoh laporan kasus anggaran",
        ],
        "Laporan hasil memuat model, kandidat, nilai optimum, dan tafsirnya. Pemeriksaan akhir memastikan kandidat "
        "memenuhi kendala, jenisnya teruji, dan tafsirnya masuk akal.",
        "Pertama tulis modelnya, lalu cantumkan kandidat dan nilainya, kemudian tambahkan tafsir dan pemeriksaan, misalnya "
        "kasus anggaran dengan manfaat 60.",
        "Contoh: laporan kasus U(x, y) = x y dengan 3x + 5y = 60 memuat kandidat (10, 6), nilai 60, dan pengali 2. "
        "Latihan: susun laporan untuk kasus pada Subbab D.",
        "Pembahasan tidak membahas format laporan teknis; susunan laporan dibatasi pada empat bagian itu.",
        "Subbab ini memakai tinjauan Bab 19 dan seluruh bab sebelumnya.",
        "Melaporkan nilai optimum tanpa tafsir, sehingga hasilnya tidak dapat dipakai mengambil keputusan.",
        S3,
    ),
)
