# -*- coding: utf-8 -*-
"""bab20_c18.py — Bab 18 Buku 20: Latihan Aplikasi Lintas Topik: Pemilihan Koordinat pada Wilayah Rumit."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 sampai §15.9 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3 sampai §5.7 latihan campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Choosing Coordinates*, latihan wilayah rumit."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Pemilihan Koordinat pada Wilayah Rumit",
    "Bab ini menyajikan soal yang menuntut pemilihan sistem koordinat secara tepat dan bergantian. Paket tugas: "
    "satu domain bersimetri dengan pemilihan Jacobian yang harus dipertanggungjawabkan, disertai hasil berupa "
    "konversi batas, batas integral, dan hasil akhir.",
    "Tanpa soal yang memerlukan sistem koordinat di luar empat sistem baku; pilihan dibatasi pada kartesius, kutub, silinder, "
    "dan bola.",
    s(
        "Paket tugas: wilayah bersimetri dan pilihan Jacobian",
        "Pembaca mampu menuliskan paket tugas wilayah bersimetri, lalu mempertanggungjawabkan pilihan Jacobiannya.",
        [
            "Penulisan wilayah dengan ketaksamaan",
            "Alasan pemilihan sistem dan Jacobian",
            "Contoh irisan bola dan kerucut",
        ],
        "Paket tugas memuat wilayah, alasan pemilihan sistem, dan Jacobian yang dipakai. Pertanggungjawaban itu ditulis "
        "sebelum perhitungan dimulai, bukan sesudahnya.",
        "Pertama tuliskan wilayahnya, lalu pilih sistemnya dengan alasan, kemudian tentukan Jacobiannya, misalnya irisan bola "
        "dan kerucut.",
        "Contoh: irisan bola berjari-jari 2 di dalam kerucut φ = π/4 memilih koordinat bola dengan Jacobian ρ² sin φ. Latihan: "
        "pertanggungjawabkan pilihan untuk tabung dengan tutup bola.",
        "Pembahasan tidak membahas wilayah yang memerlukan dua sistem sekaligus dalam satu integral; bentuk itu dipecah.",
        "Subbab ini memakai peta pemilihan Bab 11 dan Jacobian Bab 12.",
        "Menuliskan pilihan sistem tanpa alasan, sehingga kekeliruan pilihan tidak terlihat.",
        S1,
    ),
    s(
        "Konversi batas pada wilayah rumit",
        "Pembaca mampu melakukan konversi batas, lalu memastikan tidak ada peubah kartesius yang tersisa.",
        [
            "Konversi batas bawah ke bentuk kutub atau bola",
            "Pemeriksaan peubah pada batas",
            "Contoh batas z dari r² sampai 4",
        ],
        "Konversi batas menuntut penggantian setiap sisi wilayah ke peubah sistem baru. Batas yang masih memuat peubah lama "
        "menandakan konversinya belum lengkap.",
        "Pertama ubah sisi bawah wilayahnya, lalu sisi atasnya, kemudian periksa peubah yang tersisa, misalnya batas z dari r² "
        "sampai 4.",
        "Contoh: wilayah di atas z = x² + y² dan di bawah z = 4 berubah menjadi batas z dari r² sampai 4. Latihan: ubah batas "
        "wilayah di atas z = x² + y² dan di bawah z = 9.",
        "Pembahasan tidak membahas batas yang memerlukan penggantian peubah umum; bentuk itu ada pada Buku 19 Bab 8.",
        "Subbab ini memakai Subbab B Bab 6 dan Subbab C Bab 10.",
        "Membiarkan x dan y pada batas, sehingga integralnya tidak dapat dievaluasi.",
        S2,
    ),
    s(
        "Penyusunan batas integral hasil konversi",
        "Pembaca mampu menyusun batas integral hasil konversi, lalu memeriksa banyaknya batas yang memuat peubah.",
        [
            "Urutan batas dari dalam ke luar",
            "Pemeriksaan batas luar konstan",
            "Contoh irisan bola dan kerucut",
        ],
        "Batas integral disusun dari lapis terdalam ke terluar, dengan batas terluar konstan. Jumlah batas yang masih memuat "
        "peubah dipakai menilai efisiensi susunannya.",
        "Pertama susun lapis terdalam, lalu lapis tengah, kemudian lapis terluar, misalnya irisan bola dan kerucut.",
        "Contoh: irisan bola dan kerucut memakai ρ dari 0 sampai 2, φ dari 0 sampai π/4, dan θ penuh. Latihan: susun batas "
        "untuk tabung dengan tutup bola.",
        "Pembahasan tidak membahas pemilihan urutan yang tidak baku; urutan yang dipakai selalu ρ, φ, θ atau z, r, θ.",
        "Subbab ini memakai Subbab B dan Subbab E Bab 10.",
        "Menempatkan batas yang memuat peubah pada lapis terluar, sehingga hasilnya bukan bilangan.",
        S3,
    ),
    s(
        "Penilaian integral dan pemeriksaan hasil",
        "Pembaca mampu menilai integral hasil konversi, lalu memeriksa hasilnya dengan rumus bangun.",
        [
            "Evaluasi berurutan pada batas baru",
            "Pemeriksaan dengan rumus bangun pembanding",
            "Contoh volume irisan bola dan kerucut",
        ],
        "Integral hasil konversi dinilai berurutan lalu diperiksa dengan rumus bangun pembandingnya. Hasil yang menyimpang jauh "
        "dari pembandingnya perlu dihitung ulang.",
        "Pertama evaluasi lapis terdalam, lalu lapis berikutnya, kemudian periksa hasilnya, misalnya irisan bola dan kerucut.",
        "Contoh: irisan bola berjari-jari 2 di dalam kerucut φ = π/4 bervolume 2π(8/3 − 4√2/3) ≈ 4,9. Latihan: periksa hasil "
        "itu terhadap volume bola penuh 32π/3.",
        "Pembahasan tidak membahas evaluasi dengan perangkat lunak; seluruh langkah dikerjakan manual.",
        "Subbab ini memakai Subbab C serta penyusunan batas pada Bab 9.",
        "Membandingkan irisan dengan bangun penuh tanpa memeriksa bagian yang terpotong.",
        S1,
    ),
    s(
        "Laporan paket tugas",
        "Pembaca mampu menyusun laporan paket tugas, lalu melengkapi keempat bagiannya.",
        [
            "Wilayah, sistem, batas, dan hasil",
            "Pemeriksaan pada setiap bagian",
            "Contoh laporan irisan bola dan kerucut",
        ],
        "Laporan paket tugas memuat empat bagian: wilayah, alasan pemilihan sistem, batas integral, dan hasil akhir. Keempat "
        "bagian itu diperiksa satu per satu sebelum laporan ditutup.",
        "Pertama tuliskan wilayahnya, lalu alasannya, kemudian batasnya, dan terakhir hasilnya, misalnya irisan bola dan "
        "kerucut.",
        "Contoh: laporan irisan bola dan kerucut memuat wilayah x² + y² + z² ≤ 4, φ = π/4, batas ρ dan φ, serta hasil ≈ 4,9. "
        "Latihan: susun laporan untuk tabung dengan tutup bola.",
        "Pembahasan tidak membahas format laporan teknis; susunan laporan dibatasi pada empat bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Melaporkan hasil akhir tanpa menyertakan alasan pemilihan sistem dan batasnya.",
        S2,
    ),
)
