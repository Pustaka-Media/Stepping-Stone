# -*- coding: utf-8 -*-
"""bab26_c14.py — Bab 14 Buku 26: Latihan Terpadu Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Green's Theorem*."

BAB = bab(
    "Latihan Terpadu Teorema Green",
    "Bab ini menggabungkan penilaian integral garis, luas, dan fluks dalam satu rangkaian latihan.",
    "Tanpa latihan pada wilayah berlubang berlapis; bentuk itu dibatasi pada Bab 10.",
    s(
        "Latihan sirkulasi pada segitiga",
        "Pembaca mampu menghitung sirkulasi, lalu memeriksanya dengan integral lipat.",
        ["Parameterisasi tiga segmen", "Pemeriksaan dengan integral lipat", "Contoh segitiga (0, 0), (1, 0), (1, 2)"],
        "Sirkulasi segitiga dihitung per segmen lalu diperiksa dengan integral lipat. Pemeriksaan itu menangkap kekeliruan tanda pada "
        "salah satu segmen.",
        "Pertama parameterisasi ketiga segmennya, lalu jumlahkan hasilnya, kemudian periksa dengan integral lipat, misalnya segitiga "
        "bersudut tiga titik.",
        "Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi sirkulasi 2 dari kedua jalur. Latihan: hitung medan "
        "⟨−2y, 2x⟩ pada segitiga yang sama.",
        "Pembahasan tidak membahas segitiga dengan titik sudut pecahan; latihan memakai bilangan bulat.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 9.",
        "Menjumlahkan segmen tanpa memeriksa arah tiap sisinya.",
        S1,
    ),
    s(
        "Latihan luas dengan tiga rumus",
        "Pembaca mampu menghitung luas, lalu membandingkan hasil ketiga rumus.",
        ["Rumus x dy, y dx, dan setengah selisih", "Perbandingan hasil", "Contoh elips"],
        "Luas yang sama dihitung melalui tiga rumus untuk memastikan hasilnya konsisten. Perbandingan itu juga memperlihatkan rumus "
        "mana yang paling ringkas.",
        "Pertama hitung dengan rumus pertama, lalu kedua dan ketiga, kemudian bandingkan hasilnya, misalnya elips.",
        "Contoh: elips dengan setengah sumbu 2 dan 1 memberi luas 2π dari ketiga rumus. Latihan: hitung luas lingkaran berjari-jari "
        "1,5.",
        "Pembahasan tidak membahas luas wilayah tak tertutup; rumus hanya berlaku pada batas tertutup.",
        "Subbab ini memakai Subbab A sampai C Bab 5.",
        "Memakai rumus luas pada lintasan yang belum tertutup.",
        S2,
    ),
    s(
        "Latihan fluks pada wilayah bersegmen",
        "Pembaca mampu menghitung fluks, lalu memeriksanya dengan divergensi.",
        ["Fluks per sisi bersegmen", "Pemeriksaan dengan integral lipat divergensi", "Contoh persegi panjang"],
        "Fluks wilayah bersegmen dihitung per sisi lalu diperiksa dengan integral lipat divergensinya. Pemeriksaan itu menangkap "
        "kekeliruan normal pada salah satu sisi.",
        "Pertama hitung fluks tiap sisi, lalu jumlahkan, kemudian periksa dengan integral lipat, misalnya persegi panjang.",
        "Contoh: medan ⟨x, y⟩ pada persegi panjang 2 kali 1 memberi fluks 4 dari kedua jalur. Latihan: hitung medan ⟨2x, 0⟩ pada "
        "persegi yang sama.",
        "Pembahasan tidak membahas wilayah dengan sisi lengkung; latihan memakai wilayah bersegmen.",
        "Subbab ini memakai Subbab A Bab 7 dan Subbab C Bab 11.",
        "Memakai normal yang sama untuk sisi yang berlawanan arah.",
        S3,
    ),
    s(
        "Latihan wilayah berlubang",
        "Pembaca mampu menghitung dua batas, lalu memeriksa hasilnya.",
        ["Batas luar dan lubang", "Pemeriksaan dengan pengurangan luas", "Contoh cincin"],
        "Latihan wilayah berlubang menuntut perhitungan dua batas dengan orientasi berlawanan. Hasilnya diperiksa dengan pengurangan "
        "luas atau divergensi.",
        "Pertama hitung batas luarnya, lalu batas lubangnya, kemudian periksa hasilnya, misalnya cincin.",
        "Contoh: medan ⟨−y, x⟩ pada cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π. Latihan: hitung fluks medan "
        "⟨x, y⟩ pada cincin yang sama.",
        "Pembahasan tidak membahas lubang dengan bentuk tak beraturan; latihan memakai lingkaran.",
        "Subbab ini memakai Subbab B Bab 10 dan Subbab A.",
        "Menjumlahkan kedua batas dengan orientasi yang sama.",
        S1,
    ),
    s(
        "Latihan gabungan dan laporan hasil",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        ["Metode, integrannya, hasil, verifikasi, tafsiran", "Pemeriksaan tiap bagian", "Contoh laporan lengkap"],
        "Laporan latihan memuat metode yang dipilih, integrannya, hasil hitung, verifikasi, dan tafsiran. Kelima bagian itu diperiksa "
        "sebelum laporan ditutup.",
        "Pertama tuliskan metode dan integrannya, lalu hasilnya, kemudian verifikasi dan tafsirannya, misalnya laporan lengkap.",
        "Contoh: laporan memuat metode teorema, integrannya 2, hasil 2, verifikasi dengan integral garis, dan tafsiran putaran. "
        "Latihan: susun laporan untuk latihan fluks.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan tanda tidak terlacak.",
        S2,
    ),
)
