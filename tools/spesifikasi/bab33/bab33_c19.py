# -*- coding: utf-8 -*-
"""bab33_c19.py — Bab 19 Buku 33: Tinjauan Metode dan Galat dalam Satu Peta."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan §4.8, §7.7, dan §9.2."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §3.6 dan §4.9."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, peta hubungan metode akar, integral, dan turunan."
S4 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, ringkasan pemakaian hampiran pada kalkulus."

BAB = bab(
    "Tinjauan Metode dan Galat dalam Satu Peta",
    "Bab ini menyatukan seluruh metode pada Buku 33 dalam satu peta: masalah apa yang ditangani, data apa yang diperlukan, "
    "dan galat apa yang melekat.",
    "Peta bersifat ringkasan dan tidak menggantikan pembahasan tiap metode. Rincian rumus tetap berada pada bab asalnya.",
    s(
        "Peta masalah dan metode yang sesuai",
        "Pembaca mampu memetakan jenis masalah ke metode yang sesuai.",
        ["Akar persamaan", "Integral tentu", "Turunan di satu titik", "Solusi PDB"],
        "Empat jenis masalah pada buku ini memiliki metode khasnya: akar memakai bagi dua, sekan, atau Newton; integral "
        "memakai trapesium atau Simpson; turunan memakai selisih terhingga; dan PDB memakai langkah Euler.",
        "Tentukan jenis masalah, pilih metode yang sesuai, lalu catat data yang diperlukan metode itu.",
        "Contoh: masalah akar x = cos x diselesaikan Newton dengan tebakan 0 dan hasil 0,739085. Latihan: petakan empat soal "
        "pilihan ke metodenya.",
        "Pembahasan tidak menambah metode baru; peta hanya merangkum yang sudah dibahas.",
        "Subbab ini merangkum Bab 2 sampai Bab 13.",
        "Memakai metode integral untuk masalah akar karena keduanya melibatkan partisi.",
        S3,
    ),
    s(
        "Peta kebutuhan data",
        "Pembaca mampu menentukan data yang wajib tersedia bagi setiap metode.",
        ["Rumus fungsi atau tabel", "Turunan fungsi", "Nilai awal"],
        "Newton menuntut turunan, sekan dan bagi dua hanya menuntut nilai fungsi, interpolasi menuntut tabel, dan langkah "
        "Euler menuntut nilai awal. Peta ini mencegah pemilihan metode yang datanya tidak tersedia.",
        "Periksa data yang tersedia, cocokkan dengan kebutuhan metode, lalu pilih metode yang datanya terpenuhi.",
        "Contoh: tanpa turunan, Newton tidak dapat dipakai sehingga sekan atau bagi dua yang dipilih. Latihan: petakan "
        "kebutuhan data untuk interpolasi.",
        "Pembahasan tidak membahas penaksiran turunan dari data sebagai pengganti; hal itu sudah dibahas Bab 9.",
        "Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan kelayakan.",
        "Memilih Newton pada data tabel yang tidak memiliki turunan.",
        S1,
    ),
    s(
        "Peta galat dan orde penyusutannya",
        "Pembaca mampu membandingkan orde galat berbagai metode dalam satu tabel.",
        ["Orde satu", "Orde dua", "Orde empat", "Perbaikan hasil"],
        "Bagi dua menyusutkan galat secara linear, selisih terhingga orde satu juga linear, selisih tengah dan trapesium "
        "berorde dua, sedangkan Simpson berorde empat. Orde menentukan seberapa cepat hasil membaik.",
        "Susun tabel metode beserta ordonya, lalu pakai tabel itu untuk menaksir usaha yang diperlukan.",
        "Contoh: pada galat 10⁻², Simpson n = 4 memberi 0,0000312 sedangkan trapesium n = 4 memberi 0,00384. Latihan: "
        "susun tabel orde untuk metode lain.",
        "Pembahasan tidak menurunkan orde secara formal; orde diambil dari hasil pembahasan tiap bab.",
        "Subbab ini melanjutkan Bab 8 dan Bab 10 serta menjadi ringkasan galat.",
        "Menganggap orde lebih tinggi selalu berarti hasil lebih baik tanpa memeriksa kemulusan fungsi.",
        S2,
    ),
    s(
        "Peta pemeriksaan hasil",
        "Pembaca mampu memilih pemeriksaan yang sesuai untuk setiap metode.",
        ["Perbandingan dua langkah", "Perbandingan dengan acuan", "Pemeriksaan tanda"],
        "Setiap metode memiliki pemeriksaan yang murah: perbandingan dua langkah untuk integrasi dan PDB, perbandingan "
        "dengan acuan sederhana untuk akar dan turunan, serta pemeriksaan tanda untuk hasil yang mencurigakan.",
        "Pilih pemeriksaan yang sesuai, jalankan sebelum menyajikan hasil, lalu catat batas galat yang diperoleh.",
        "Contoh: hasil trapesium n = 8 diperiksa dengan n = 4 dan selisihnya dipakai menaksir galat. Latihan: susun "
        "pemeriksaan untuk hasil interpolasi.",
        "Pembahasan tidak menuntut pemeriksaan ganda pada setiap hasil; satu pemeriksaan dianggap cukup.",
        "Subbab ini melanjutkan Subbab C dan menjadi kebiasaan penutup.",
        "Menyajikan hasil tanpa pemeriksaan karena angkanya tampak masuk akal.",
        S4,
    ),
    s(
        "Peta biaya hitung",
        "Pembaca mampu membandingkan biaya hitung berbagai metode secara kasar.",
        ["Jumlah evaluasi fungsi", "Kebutuhan turunan", "Kemudahan data"],
        "Biaya hitung diukur dari banyaknya evaluasi fungsi dan turunan. Newton menuntut dua evaluasi per langkah tetapi "
        "langkahnya sedikit, sedangkan bagi dua hanya satu evaluasi tetapi langkahnya banyak.",
        "Hitung jumlah evaluasi tiap metode untuk satu soal, bandingkan dengan ketelitian yang dicapai, lalu pilih yang "
        "paling sepadan.",
        "Contoh: pada x² − 2 dengan toleransi 10⁻⁶, Newton memerlukan 4 langkah dan bagi dua 20 langkah. Latihan: hitung "
        "evaluasi untuk soal lain.",
        "Pembahasan tidak memakai satuan waktu; perbandingan bersifat jumlah evaluasi.",
        "Subbab ini menutup Bab 19 dan menyambung ke latihan lintas topik Bab 20.",
        "Membandingkan metode hanya dari jumlah langkah tanpa memperhitungkan evaluasi per langkah.",
        S3,
    ),
)
