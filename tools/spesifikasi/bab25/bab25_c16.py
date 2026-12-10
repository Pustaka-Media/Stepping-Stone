# -*- coding: utf-8 -*-
"""bab25_c16.py — Bab 16 Buku 25: Latihan Terpadu Medan Konservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Conservative Fields*."

BAB = bab(
    "Latihan Terpadu Medan Konservatif",
    "Bab ini menggabungkan uji, pencarian potensial, dan perhitungan kerja dalam satu rangkaian.",
    "Tanpa latihan pada medan dengan potensial trigonometri invers; bentuk itu ada pada Bab 14.",
    s(
        "Latihan uji cepat tiga medan",
        "Pembaca mampu menguji tiga medan, lalu mengurutkannya menurut sifatnya.",
        ["Uji pada tiga medan berbeda", "Pengurutan hasil uji", "Contoh polinomial, trigonometri, dan putar"],
        "Latihan ini meminta uji cepat pada tiga medan sekaligus. Pengurutan hasilnya memudahkan pemilihan medan yang layak dicari "
        "potensialnya.",
        "Pertama uji tiap medan, lalu tandai yang lolos, kemudian urutkan hasilnya, misalnya polinomial, trigonometri, dan putar.",
        "Contoh: di antara ⟨2x, 2y⟩, ⟨cos x, cos y⟩, dan ⟨−y, x⟩ hanya dua medan pertama yang lolos uji. Latihan: uji medan "
        "⟨y², 2x y⟩.",
        "Pembahasan tidak membahas medan bersingularitas; latihan dibatasi medan halus.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4.",
        "Menguji hanya satu komponen curl lalu menyimpulkan hasilnya.",
        S1,
    ),
    s(
        "Latihan potensial dan kerja pada lintasan berliku",
        "Pembaca mampu mencari potensial, lalu menghitung kerja lintasan berliku.",
        ["Potensial sebagai jalan pintas", "Lintasan berliku yang diganti ruas", "Contoh tiga segmen"],
        "Kerja pada lintasan berliku dihitung melalui potensial bila medannya konservatif. Hasilnya diperiksa dengan integral "
        "langsung pada salah satu segmen.",
        "Pertama cari potensialnya, lalu hitung selisihnya, kemudian periksa dengan satu segmen, misalnya lintasan tiga segmen.",
        "Contoh: medan ⟨2x, 2y⟩ pada lintasan tiga segmen dari (0, 0) ke (2, 1) memberi 5. Latihan: hitung medan ⟨3x², 3y²⟩ pada "
        "lintasan serupa dari (0, 0) ke (1, 2).",
        "Pembahasan tidak membahas pemeriksaan seluruh segmen; pemeriksaan cukup pada satu segmen.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 8.",
        "Menghitung per segmen meski potensialnya sudah tersedia.",
        S2,
    ),
    s(
        "Latihan medan yang gagal uji",
        "Pembaca mampu menolak pencarian potensial, lalu menghitung langsung.",
        ["Penolakan berdasarkan uji", "Perhitungan langsung pada ruas", "Contoh tiga medan gagal"],
        "Medan yang gagal uji tidak memiliki potensial sehingga perhitungannya dilakukan langsung. Latihan ini melatih keputusan "
        "berhenti sebelum waktu terbuang.",
        "Pertama jalankan ujinya, lalu hentikan pencarian, kemudian hitung langsung, misalnya tiga medan gagal.",
        "Contoh: medan ⟨−y, x⟩ gagal uji dan pada ruas dari (0, 0) ke (1, 0) memberi 0. Latihan: hitung medan ⟨x² − y, y² − x⟩ pada "
        "ruas yang sama.",
        "Pembahasan tidak membahas medan yang gagal hanya pada sebagian wilayah; bentuk itu ada pada Bab 10.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Mencari potensial pada medan yang sudah diketahui gagal uji.",
        S3,
    ),
    s(
        "Latihan potensial tiga peubah dan verifikasi",
        "Pembaca mampu mencari potensial ruang, lalu memverifikasi ketiga komponennya.",
        ["Integrasi bertahap tiga komponen", "Verifikasi gradien lengkap", "Contoh F = ⟨y z, x z, x y⟩"],
        "Pencarian potensial ruang memerlukan integrasi bertahap dan verifikasi ketiga komponen. Kekeliruan pada satu komponen "
        "langsung terlihat pada gradiennya.",
        "Pertama integralkan komponen pertama, lalu lanjutkan ke komponen berikutnya, kemudian verifikasi gradiennya, misalnya "
        "F = ⟨y z, x z, x y⟩.",
        "Contoh: F = ⟨y z, x z, x y⟩ memiliki potensial x y z. Latihan: cari potensial medan ⟨2x y z, x² z, x² y⟩.",
        "Pembahasan tidak membahas potensial ruang dengan komponen silang rumit; contoh memakai bentuk terpisah.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 12.",
        "Memverifikasi hanya komponen pertama sehingga komponen lain terlewat.",
        S1,
    ),
    s(
        "Latihan gabungan uji, potensial, dan laporan",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        ["Uji, potensial, kerja, verifikasi, kesimpulan", "Pemeriksaan tiap bagian", "Contoh laporan medan ruang"],
        "Laporan latihan memuat uji medan, potensial, kerja, verifikasi, dan kesimpulan. Kelima bagian itu diperiksa sebelum laporan "
        "ditutup.",
        "Pertama tuliskan hasil ujinya, lalu potensialnya, kemudian kerjanya dan verifikasinya, misalnya laporan medan ruang.",
        "Contoh: laporan memuat uji lolos, potensial x y z, kerja 1 dari (0, 0, 0) ke (1, 1, 1), dan verifikasi gradien. Latihan: "
        "susun laporan untuk medan ⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Melaporkan potensial tanpa verifikasi gradien sehingga kesalahan tidak terlacak.",
        S2,
    ),
)
