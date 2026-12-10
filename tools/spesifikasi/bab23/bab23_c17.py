# -*- coding: utf-8 -*-
"""bab23_c17.py — Bab 17 Buku 23: Latihan Terpadu Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 latihan curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 latihan curl."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Curl*."

BAB = bab(
    "Latihan Terpadu Curl",
    "Bab ini melatih perhitungan curl pada medan dua dan tiga dimensi dengan berbagai notasi.",
    "Tanpa penerapan teorema Stokes pada latihan ini; teoremanya ada pada Buku 27.",
    s(
        "Latihan pada medan bidang dengan notasi kurung siku",
        "Pembaca mampu menghitung curl medan bidang, lalu menafsirkan arah putarnya.",
        ["Bentuk ⟨P, Q, 0⟩", "Hasil berarah sumbu z", "Contoh F = ⟨x² y, x y², 0⟩"],
        "Medan bidang dengan notasi kurung siku dihitung curl-nya melalui selisih Q_x − P_y. Arah hasilnya selalu sepanjang sumbu "
        "z.",
        "Pertama turunkan Q terhadap x, lalu P terhadap y, kemudian kurangkan dan tafsirkan tandanya, misalnya "
        "F = ⟨x² y, x y², 0⟩.",
        "Contoh: F = ⟨x² y, x y², 0⟩ memiliki curl ⟨0, 0, y² − x²⟩. Latihan: hitung curl ⟨x y, x², 0⟩.",
        "Pembahasan tidak membahas medan bidang pada bidang miring; bidang yang dipakai selalu bidang xy.",
        "Subbab ini memakai Subbab B Bab 6 dan Subbab A Bab 8.",
        "Menghilangkan komponen z pada hasil, padahal curl medan bidang tetap bervektor tiga komponen.",
        S1,
    ),
    s(
        "Latihan pada medan dengan notasi basis",
        "Pembaca mampu menghitung curl dari notasi basis, lalu menuliskan hasilnya dalam bentuk yang sama.",
        ["Bentuk P i + Q j + R k", "Konversi bolak-balik notasi", "Contoh F = y i + z j + x k"],
        "Notasi basis memuat koefisien i, j, k yang setara dengan komponen pertama, kedua, dan ketiga. Hasil curl dituliskan "
        "kembali dalam bentuk basis agar sesuai soal.",
        "Pertama baca koefisien tiap basis, lalu hitung curl-nya, kemudian tuliskan hasilnya dalam basis, misalnya "
        "F = y i + z j + x k.",
        "Contoh: F = y i + z j + x k memiliki curl −i − j − k. Latihan: hitung curl x i + x y j + z k.",
        "Pembahasan tidak membahas notasi lain seperti vektor kolom; notasi yang dipakai kurung siku dan basis.",
        "Subbab ini memakai Subbab A dan penulisan basis Buku 22 Bab 1.",
        "Menukar koefisien j dan k saat menuliskan hasil, sehingga komponennya bergeser.",
        S2,
    ),
    s(
        "Latihan pada medan ruang dengan tiga komponen",
        "Pembaca mampu menghitung curl medan ruang, lalu memeriksanya dengan identitas.",
        ["Tiga komponen hasil", "Pemeriksaan dengan div curl = 0", "Contoh F = ⟨x z, y z, x y⟩"],
        "Curl medan ruang diperiksa dengan identitas div curl = 0. Pemeriksaan itu memastikan tidak ada kekeliruan tanda pada "
        "komponen hasil.",
        "Pertama hitung curl-nya, lalu hitung divergensi hasil itu, kemudian periksa hasilnya nol, misalnya "
        "F = ⟨x z, y z, x y⟩.",
        "Contoh: F = ⟨x z, y z, x y⟩ memiliki curl ⟨x − y, x − y, 0⟩ yang berdivergensi 0. Latihan: periksa curl "
        "F = ⟨x², y², z²⟩.",
        "Pembahasan tidak membahas medan dengan singularitas; medan pada latihan selalu halus.",
        "Subbab ini memakai Subbab C Bab 6 dan identitas Bab 10.",
        "Menerima hasil yang gagal identitas karena komponennya tampak sesuai pola.",
        S3,
    ),
    s(
        "Latihan menentukan medan irrotasional",
        "Pembaca mampu menguji kandidat medan, lalu memilih yang irrotasional.",
        ["Uji curl nol pada beberapa kandidat", "Pemilihan berdasarkan hasil uji", "Contoh tiga kandidat medan"],
        "Latihan ini meminta pemilihan medan irrotasional di antara beberapa kandidat. Uji curl dijalankan pada setiap kandidat "
        "lalu hasilnya dibandingkan.",
        "Pertama hitung curl tiap kandidat, lalu bandingkan hasilnya dengan nol, kemudian pilih yang irrotasional, misalnya tiga "
        "kandidat medan.",
        "Contoh: di antara ⟨x, y, 0⟩, ⟨−y, x, 0⟩, dan ⟨x, −y, 0⟩ hanya kandidat kedua yang bercurl bukan nol sedangkan dua kandidat lain bercurl nol. Latihan: uji "
        "kandidat ⟨2x y, x², 0⟩.",
        "Pembahasan tidak membahas uji konservatif pada daerah berlubang; uji di sini hanya curl.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 6.",
        "Memilih medan irrotasional dari bentuk komponennya tanpa menghitung curl.",
        S1,
    ),
    s(
        "Latihan menyusun medan dengan curl tertentu",
        "Pembaca mampu menyusun medan dengan curl yang diminta, lalu memeriksanya.",
        ["Penyusunan komponen sederhana", "Pemeriksaan dengan perhitungan curl", "Contoh curl tetap ⟨0, 0, 2⟩"],
        "Latihan ini meminta penyusunan medan yang curl-nya diketahui. Medan hasil susunan diperiksa dengan menghitung curl-nya "
        "kembali.",
        "Pertama pilih bentuk komponennya, lalu sesuaikan selisih turunannya, kemudian periksa hasilnya, misalnya curl tetap "
        "⟨0, 0, 2⟩.",
        "Contoh: medan ⟨−y, x, 0⟩ memiliki curl ⟨0, 0, 2⟩ sehingga cocok untuk permintaan itu. Latihan: susun medan bercurl tetap "
        "⟨0, 0, −4⟩.",
        "Pembahasan tidak membahas ketunggalan medan; banyak medan memiliki curl yang sama.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan curl.",
        "Menganggap jawaban hanya satu, sehingga medan lain yang juga sah ditolak.",
        S2,
    ),
)
