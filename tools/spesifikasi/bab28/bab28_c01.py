# -*- coding: utf-8 -*-
"""bab28_c01.py — Bab 1 Buku 28: Pengantar Teorema Gauss."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 teorema divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 teorema Gauss."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: The Divergence Theorem*."

BAB = bab(
    "Pengantar Teorema Gauss: Dari Volume ke Permukaan",
    "Bab ini menyatakan teorema Gauss sebagai penghubung integral lipat tiga dengan integral permukaan batasnya.",
    "Tanpa pembuktian penuh; gagasan pembuktiannya cukup disebut sebagai perluasan pola teorema sebelumnya.",
    s(
        "Pernyataan teorema dalam satu kalimat",
        "Pembaca mampu menyatakan teorema, lalu menyebutkan kedua sisi yang dihubungkannya.",
        ["Integral lipat tiga divergensi", "Integral permukaan medan", "Contoh bola tertutup"],
        "Teorema Gauss menyatakan integral lipat tiga divergensi medan atas sebuah volume sama dengan integral permukaan medan atas "
        "batas tertutup volume itu.",
        "Pertama kenali volumenya, lalu tentukan batas tertutupnya, kemudian tuliskan kedua sisinya, misalnya bola tertutup.",
        "Contoh: medan ⟨x, y, z⟩ pada bola berjari-jari 1 memberi sisi volume 4π dan sisi permukaan 4π. Latihan: hitung kedua sisi "
        "untuk bola berjari-jari 2.",
        "Pembahasan tidak membahas volume dengan batas yang berpotongan sendiri; contoh memakai bentuk baku.",
        "Subbab ini memakai divergensi Buku 23 Bab 2 dan integral permukaan Buku 21 Bab 8.",
        "Menuliskan teorema tanpa divergensi sehingga integrannya salah.",
        S1,
    ),
    s(
        "Perluasan pola teorema sebelumnya",
        "Pembaca mampu menempatkan teorema pada pola, lalu menjelaskan perpindahan dimensinya.",
        ["Pola batas dan turunan", "Wilayah volume dengan batas permukaan tertutup", "Contoh kubus dan bola"],
        "Teorema Gauss mengikuti pola yang sama dengan Green dan Stokes, yaitu integral batas sama dengan integral turunan di dalamnya. "
        "Pada teorema ini wilayahnya berupa volume dan batasnya permukaan tertutup.",
        "Pertama kenali wilayahnya, lalu tentukan batasnya, kemudian bandingkan polanya dengan teorema sebelumnya, misalnya kubus dan "
        "bola.",
        "Contoh: kubus tertutup dan bola tertutup sama-sama memenuhi pola itu dengan batas berupa seluruh permukaannya. Latihan: "
        "tempatkan tabung tertutup pada pola itu.",
        "Pembahasan tidak membahas bentuk umum pada lipatan; polanya dijelaskan melalui contoh.",
        "Subbab ini memakai Subbab A dan tinjauan Buku 27 Bab 15.",
        "Menempatkan permukaan terbuka sebagai wilayah teorema Gauss.",
        S2,
    ),
    s(
        "Fluks total sebagai isi sisi permukaan",
        "Pembaca mampu menghitung fluks, lalu menjelaskan perannya pada teorema.",
        ["Fluks keluar dari permukaan tertutup", "Integran divergensi", "Contoh medan radial"],
        "Fluks total keluar dari permukaan tertutup adalah sisi kiri teorema Gauss. Nilainya sama dengan integral divergensi di dalam "
        "volume yang dibatasi permukaan itu.",
        "Pertama hitung fluksnya, lalu hitung integral divergensinya, kemudian bandingkan hasilnya, misalnya medan radial.",
        "Contoh: medan ⟨x, y, z⟩ berdivergensi 3 sehingga fluks keluar bola satuan 4π. Latihan: hitung fluks medan ⟨2x, 2y, 2z⟩ pada "
        "bola yang sama.",
        "Pembahasan tidak membahas fluks pada permukaan terbuka; bentuk itu dibahas pada Buku 21 Bab 8.",
        "Subbab ini memakai Subbab A dan fluks permukaan Buku 21 Bab 8.",
        "Mengalikan divergensi dengan luas permukaan alih-alih volume.",
        S3,
    ),
    s(
        "Kegunaan praktis teorema",
        "Pembaca mampu memilih sisi yang lebih ringan, lalu menjelaskan keuntungannya.",
        ["Permukaan sulit diganti volume", "Volume sulit diganti permukaan", "Contoh permukaan bersegi banyak"],
        "Teorema Gauss dapat dipakai dua arah: mengganti integral permukaan yang sulit dengan integral volume, atau sebaliknya. "
        "Pemilihan arah bergantung bentuk keduanya.",
        "Pertama nilai kesulitan kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya permukaan bersegi banyak.",
        "Contoh: permukaan kubus dengan enam sisi lebih ringan dihitung melalui integral volume divergensinya. Latihan: pilih sisi "
        "untuk permukaan bola.",
        "Pembahasan tidak membahas permukaan yang tidak dapat ditutup; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A sampai C dan peta Buku 27 Bab 12.",
        "Memilih sisi yang lebih sulit karena mengabaikan bentuk permukaannya.",
        S1,
    ),
    s(
        "Kasus batas: volume yang batasnya tidak tertutup",
        "Pembaca mampu memeriksa ketertutupan, lalu menutup permukaannya lebih dulu.",
        ["Permukaan terbuka sebagai batas", "Penutupan tambahan", "Contoh tabung tanpa penutup"],
        "Volume yang batasnya belum tertutup memerlukan penutup tambahan sebelum teorema dipakai. Penutup itu dihitung terpisah lalu "
        "dikurangkan dari hasil akhir.",
        "Pertama periksa batasnya, lalu tambahkan penutupnya, kemudian hitung dan kurangkan hasilnya, misalnya tabung tanpa penutup.",
        "Contoh: tabung tanpa penutup atas ditutup dengan cakram datar lalu hasil cakram dikurangkan. Latihan: tutup permukaan "
        "setengah bola yang terbuka pada alasnya.",
        "Pembahasan tidak membahas penutup yang berpotongan; contoh memakai penutup datar.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar.",
        "Memakai teorema pada permukaan terbuka tanpa penutup tambahan.",
        S2,
    ),
)
