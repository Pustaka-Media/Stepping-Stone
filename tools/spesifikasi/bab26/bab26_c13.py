# -*- coding: utf-8 -*-
"""bab26_c13.py — Bab 13 Buku 26: Peta Keputusan Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 strategi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 strategi perhitungan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: When to Use Green's Theorem*."

BAB = bab(
    "Peta Keputusan: Pakai Teorema Green atau Integrasi Langsung",
    "Bab ini menyusun kriteria memilih antara integral garis langsung dan jalan pintas teorema.",
    "Tanpa peta keputusan untuk teorema Stokes; peta itu ada pada Buku 27 Bab 12.",
    s(
        "Kriteria pertama: bentuk batas wilayah",
        "Pembaca mampu menilai bentuk batas, lalu memilih metode yang sesuai.",
        ["Batas bersegmen banyak", "Batas lengkung berparameter rumit", "Contoh dua batas"],
        "Batas dengan banyak segmen atau parameter rumit biasanya lebih ringan diselesaikan melalui integral lipat. Kriteria pertama "
        "karena itu adalah bentuk batas wilayahnya.",
        "Pertama periksa bentuk batasnya, lalu nilai beban parameternya, kemudian pilih metodenya, misalnya dua batas berbeda.",
        "Contoh: batas segi enam beraturan lebih ringan diselesaikan dengan integral lipat. Latihan: pilih metode untuk batas "
        "lingkaran satuan.",
        "Pembahasan tidak membahas batas dengan parameter rumit yang tak dapat ditulis; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A Bab 4 dan Subbab D Bab 1.",
        "Memparameterisasi batas bersegmen banyak padahal integral lipat lebih ringan.",
        S1,
    ),
    s(
        "Kriteria kedua: bentuk integrannya",
        "Pembaca mampu menilai integrannya, lalu memilih sisi yang lebih ringan.",
        ["Integran sederhana pada integral lipat", "Integran rumit pada integral garis", "Contoh dua medan"],
        "Integran yang sederhana lebih murah diintegralkan berulang, sedangkan integrannya yang rumit lebih baik dihindari. Kriteria "
        "kedua karena itu menyangkut bentuk integrannya.",
        "Pertama tentukan integrannya, lalu nilai kesulitannya, kemudian pilih sisinya, misalnya dua medan berbeda.",
        "Contoh: selisih turunan yang tetap jauh lebih ringan daripada komponen berpangkat tinggi pada lintasan. Latihan: pilih sisi "
        "untuk medan ⟨x³ y², x² y³⟩.",
        "Pembahasan tidak membahas integrannya yang tak terintegralkan secara elementer; contoh memakai bentuk polinomial.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 9.",
        "Memilih integral lipat untuk integrannya yang rumit tanpa memeriksa komponennya.",
        S2,
    ),
    s(
        "Kriteria ketiga: syarat teorema",
        "Pembaca mampu memeriksa syarat, lalu menolak teorema bila syarat gagal.",
        ["Kontinuitas medan", "Wilayah tanpa lubang atau dengan batas lengkap", "Contoh medan bersingularitas"],
        "Teorema hanya dipakai bila syarat kontinuitas dan wilayah terpenuhi. Bila syarat gagal, integrasi langsung atau pemecahan "
        "wilayah menjadi pilihan.",
        "Pertama periksa syaratnya, lalu putuskan pemakaian teorema, kemudian pilih alternatifnya, misalnya medan bersingularitas.",
        "Contoh: medan ⟨1/x, 0⟩ pada wilayah yang memuat x = 0 harus dihitung langsung. Latihan: putuskan metode untuk medan "
        "⟨0, 1/y⟩.",
        "Pembahasan tidak membahas wilayah berlubang dengan potongan; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A Bab 4 dan Subbab A Bab 12.",
        "Memakai teorema meski syarat kontinuitasnya gagal.",
        S3,
    ),
    s(
        "Peta keputusan tiga tingkat",
        "Pembaca mampu menjalankan peta, lalu memutuskan metode pada satu soal.",
        ["Pemeriksaan berurutan tiga kriteria", "Keputusan akhir metode", "Contoh soal lengkap"],
        "Peta keputusan memeriksa syarat lebih dulu, lalu bentuk integrannya, kemudian bentuk batasnya. Urutan itu mencegah pemakaian "
        "metode yang tidak sah.",
        "Pertama periksa syaratnya, lalu integrannya, kemudian batasnya, dan terakhir putuskan metodenya, misalnya soal lengkap.",
        "Contoh: medan ⟨−y, x⟩ pada segitiga memenuhi syarat dan integrannya tetap sehingga integral lipat dipilih. Latihan: putuskan "
        "metode untuk medan ⟨y³, x³⟩ pada persegi.",
        "Pembahasan tidak membahas penilaian beban secara kuantitatif; penilaian memakai bentuk aljabar.",
        "Subbab ini memakai Subbab A sampai C dan peta Buku 25 Bab 15.",
        "Memeriksa bentuk batas lebih dulu sehingga syarat teorema terlewat.",
        S1,
    ),
    s(
        "Kasus batas: soal yang sama ringan pada kedua metode",
        "Pembaca mampu memilih metode, lalu memakai pemeriksaan silang sebagai keuntungan.",
        ["Beban setara pada kedua metode", "Pemeriksaan silang antarmetode", "Contoh wilayah persegi"],
        "Sebagian soal memberi beban setara pada kedua metode sehingga pilihan bebas. Pada kasus itu kedua metode dipakai sebagai "
        "pemeriksaan silang.",
        "Pertama hitung dengan satu metode, lalu dengan metode lain, kemudian bandingkan hasilnya, misalnya wilayah persegi.",
        "Contoh: medan ⟨−y, x⟩ pada persegi satuan memberi hasil 2 dari kedua metode. Latihan: periksa hasil 4 pada persegi dua "
        "satuan.",
        "Pembahasan tidak membahas pemeriksaan silang untuk soal bersingularitas; bentuk itu dihitung satu metode saja.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian peta keputusan.",
        "Memilih satu metode tanpa memanfaatkan kesempatan pemeriksaan silang.",
        S2,
    ),
)
