# -*- coding: utf-8 -*-
"""bab28_c11.py — Bab 11 Buku 28: Latihan Terpadu Teorema Gauss."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 latihan gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Divergence Theorem*."

BAB = bab(
    "Latihan Terpadu Teorema Gauss",
    "Bab ini menggabungkan perhitungan divergensi dan integral permukaan dalam satu rangkaian latihan.",
    "Tanpa latihan pada sumber titik; bentuk itu cukup disebut pada Bab 2 dan Bab 8.",
    s(
        "Latihan kubus dan balok",
        "Pembaca mampu menghitung fluks, lalu memeriksanya dengan integral volume.",
        ["Enam sisi dengan normal tetap", "Divergensi tetap pada medan linear", "Contoh kubus berukuran dua"],
        "Latihan pertama memakai bangun bersisi datar sehingga normalnya tetap. Hasilnya diperiksa dengan integral volume "
        "divergensinya.",
        "Pertama hitung fluks tiap sisinya, lalu jumlahkan, kemudian periksa dengan integral volumenya, misalnya kubus berukuran dua.",
        "Contoh: medan ⟨x, y, z⟩ pada kubus berukuran dua memberi fluks 24 dari kedua jalur. Latihan: hitung medan ⟨2x, 2y, 2z⟩ pada "
        "kubus yang sama.",
        "Pembahasan tidak membahas balok dengan sisi miring; latihan memakai balok sejajar sumbu.",
        "Subbab ini memakai Subbab A Bab 4 dan Subbab A Bab 5.",
        "Menjumlahkan fluks tiap sisi tanpa memperhatikan arah normalnya.",
        S1,
    ),
    s(
        "Latihan bola dan silinder",
        "Pembaca mampu menghitung fluks, lalu memakai koordinat yang sesuai.",
        ["Normal sejajar posisi pada bola", "Parameterisasi silinder", "Contoh bola berjari-jari dua"],
        "Latihan ini memakai bangun lengkung sehingga normalnya berubah arah. Koordinat bola dan silinder dipilih agar integrannya "
        "sederhana.",
        "Pertama pilih koordinatnya, lalu susun normalnya, kemudian hitung fluksnya, misalnya bola berjari-jari dua.",
        "Contoh: medan ⟨x, y, z⟩ pada bola berjari-jari dua memberi fluks 32π. Latihan: hitung pada silinder berjari-jari satu dan "
        "tinggi tiga untuk medan radial bidang.",
        "Pembahasan tidak membahas bangun yang tidak berpusat di titik asal; bentuk itu dipakai pada latihan berikutnya.",
        "Subbab ini memakai Subbab B Bab 4 dan Subbab B Bab 9.",
        "Memakai unsur luas bidang datar pada bangun lengkung.",
        S2,
    ),
    s(
        "Latihan permukaan gabungan",
        "Pembaca mampu menyusun daftar bagian, lalu menjumlahkan fluksnya.",
        ["Bagian datar dan lengkung", "Normal keluar tiap bagian", "Contoh tabung dengan penutup setengah bola"],
        "Latihan ini menuntut daftar bagian permukaan yang lengkap. Normal keluar tiap bagian ditetapkan sebelum perhitungan.",
        "Pertama susun daftar bagiannya, lalu hitung fluks tiap bagian, kemudian jumlahkan hasilnya, misalnya tabung dengan penutup "
        "setengah bola.",
        "Contoh: tabung dengan penutup setengah bola memberi hasil yang cocok dengan integral volumenya. Latihan: hitung medan "
        "⟨0, 0, 2z⟩ pada bangun yang sama.",
        "Pembahasan tidak membahas bangun dengan lebih dari empat bagian; latihan dibatasi empat bagian.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab D Bab 9.",
        "Melewati satu bagian permukaan sehingga hasilnya tidak cocok.",
        S3,
    ),
    s(
        "Latihan permukaan terbuka dengan penutup",
        "Pembaca mampu menutup permukaan, lalu mengoreksi hasilnya.",
        ["Penutup datar tambahan", "Koreksi fluks penutup", "Contoh setengah bola terbuka"],
        "Permukaan terbuka ditutup lebih dulu, lalu fluks penutup dikurangkan dari hasil volume. Latihan ini menguji pemahaman koreksi "
        "itu.",
        "Pertama tutup permukaannya, lalu hitung fluks volumenya, kemudian kurangkan fluks penutupnya, misalnya setengah bola terbuka.",
        "Contoh: setengah bola terbuka pada alasnya dengan medan ⟨0, 0, 1⟩ perlu koreksi fluks alas sebesar π. Latihan: hitung koreksi "
        "untuk alas berjari-jari 2.",
        "Pembahasan tidak membahas penutup lengkung; latihan memakai penutup datar.",
        "Subbab ini memakai Subbab A Bab 6 dan Subbab B Bab 6.",
        "Lupa mengoreksi fluks penutup sehingga hasilnya terlalu besar.",
        S1,
    ),
    s(
        "Latihan gabungan dan laporan hasil",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        ["Divergensi, permukaan, hasil, verifikasi, tafsiran", "Pemeriksaan tiap bagian", "Contoh laporan lengkap"],
        "Laporan latihan memuat divergensi, permukaan yang dipakai, hasil fluks, verifikasi, dan tafsiran sumbernya. Kelima bagian itu "
        "diperiksa sebelum laporan ditutup.",
        "Pertama tuliskan divergensinya, lalu permukaannya, kemudian hasil, verifikasi, dan tafsirannya, misalnya laporan lengkap.",
        "Contoh: laporan memuat divergensi 3, permukaan bola, hasil 12π, verifikasi volume, dan tafsiran sumber merata. Latihan: susun "
        "laporan untuk latihan permukaan gabungan.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan normal tidak terlacak.",
        S2,
    ),
)
