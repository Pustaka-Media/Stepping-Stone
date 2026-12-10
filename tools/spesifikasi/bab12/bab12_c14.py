# -*- coding: utf-8 -*-
"""bab12_c14.py — Bab 14 Buku 12: Rangkuman Uji dan Urutan Pemeriksaan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Rangkuman Uji dan Urutan Pemeriksaan",
    "Bab ini menyusun seluruh uji menjadi satu urutan pemeriksaan. Urutan itu diarahkan dari pemeriksaan termurah ke "
    "pemeriksaan termahal agar pekerjaan tidak berputar.",
    s(
        "Urutan pemeriksaan dari murah ke mahal",
        "Pembaca mampu menerapkan urutan pemeriksaan pada integral tak wajar yang belum dikenal, lalu menjelaskan alasan "
        "setiap tahap.",
        [
            "Penggolongan jenis kejanggalan lebih dahulu",
            "Uji pangkat sebelum uji perbandingan",
            "Penilaian langsung sebagai tahap terakhir",
        ],
        "Urutan pemeriksaan disusun dari yang paling murah: golongkan jenisnya, terapkan uji pangkat, lalu uji "
        "perbandingan, dan nilai langsung bila perlu.",
        "Pertama golongkan kejanggalannya, lalu terapkan uji pangkat, kemudian beralih ke perbandingan bila perlu, "
        "misalnya dx/(x² + 1).",
        "Contoh: 1/(x² + 1) langsung dikenali konvergen melalui perbandingan dengan 1/x². Latihan: susun urutan untuk "
        "dx/(x ln x).",
        "Pembahasan tidak membahas urutan yang berlaku untuk semua bentuk; urutan ini adalah anjuran praktis.",
        "Subbab ini merangkum Bab 3 sampai Bab 13.",
        "Memulai dengan penilaian langsung, sehingga pekerjaan panjang dilakukan padahal statusnya sudah dapat dibaca.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 urutan pemeriksaan.",
    ),
    s(
        "Tabel uji dan wilayah berlakunya",
        "Pembaca mampu memakai tabel uji beserta wilayah berlakunya, lalu memilih uji yang tepat untuk sebuah integran.",
        [
            "Uji pangkat, perbandingan langsung, dan perbandingan limit",
            "Syarat tak negatif dan syarat limit nisbah",
            "Contoh empat integran berbeda",
        ],
        "Setiap uji memiliki wilayah berlaku sendiri, dan memilih uji di luar wilayahnya membuat kesimpulan tidak sah. "
        "Tabel uji menampilkan syarat itu berdampingan dengan rumusnya.",
        "Pertama periksa syarat uji, lalu pilih yang sesuai, kemudian terapkan, misalnya empat integran berbeda.",
        "Contoh: integran bertanda memerlukan nilai mutlak sebelum perbandingan dapat dipakai. Latihan: pilih uji untuk "
        "1/√(x³ + 1).",
        "Pembahasan tidak memuat tabel sebagai hafalan; tabel dipakai sebagai alat bantu berpikir.",
        "Subbab ini memakai Subbab A dan Bab 4 sampai Bab 9.",
        "Memakai uji tanpa memeriksa syaratnya, sehingga kesimpulan yang diperoleh tidak sah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 tabel uji.",
    ),
    s(
        "Membaca hasil uji sebagai keputusan akhir",
        "Pembaca mampu menyusun keputusan akhir dari beberapa uji, lalu menuliskannya dengan alasan yang jelas.",
        [
            "Satu kesimpulan per soal",
            "Alasan yang menyertai kesimpulan",
            "Contoh penulisan keputusan",
        ],
        "Keputusan akhir harus berupa satu kesimpulan disertai alasannya. Beberapa uji boleh dipakai, tetapi kesimpulan "
        "yang dilaporkan tetap satu.",
        "Pertama jalankan uji yang diperlukan, lalu susun alasannya, kemudian tuliskan kesimpulannya, misalnya "
        "dx/√(x³ + 1).",
        "Contoh: ∫₁^∞ dx/√(x³ + 1) konvergen karena nisbahnya terhadap 1/x^{1,5} berhingga dan positif. Latihan: tulis "
        "keputusan untuk ∫₁^∞ dx/(x + √x).",
        "Pembahasan tidak membahas penulisan bukti formal; yang dilatih adalah penulisan keputusan yang dapat diperiksa.",
        "Subbab ini memakai Subbab B dan menjadi latihan penulisan.",
        "Melaporkan beberapa kesimpulan yang saling bertentangan tanpa memilih yang sah.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 keputusan akhir.",
    ),
    s(
        "Kesalahan urutan yang mahal",
        "Pembaca mampu mengenali kesalahan urutan yang memakan banyak waktu, lalu memperbaiki kebiasaan pemeriksaannya.",
        [
            "Menilai langsung tanpa memeriksa status",
            "Mengulang uji yang sama pada bentuk setara",
            "Contoh pekerjaan yang berputar",
        ],
        "Kesalahan urutan membuat pekerjaan berputar tanpa hasil. Pemeriksaan status lebih dahulu menghemat hampir "
        "seluruh pekerjaan penilaian.",
        "Pertama periksa statusnya, lalu pilih jalan penilaian, kemudian periksa hasilnya, misalnya integran rasional "
        "pada selang tak berhingga.",
        "Contoh: menilai ∫₁^∞ dx/(x² + 1) dengan antiturunan sebelum memeriksa statusnya adalah pekerjaan yang "
        "sebenarnya tidak perlu. Latihan: tentukan urutan untuk ∫₀¹ dx/√(1 − x²).",
        "Pembahasan tidak membahas penghematan waktu secara kuantitatif; yang ditekankan adalah urutan berpikir.",
        "Subbab ini memakai Subbab A dan menjadi peringatan praktis.",
        "Mengulang uji yang sama pada bentuk yang setara, sehingga pekerjaan tidak menambah informasi apa pun.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 kesalahan urutan.",
    ),
    s(
        "Kasus batas: uji yang saling bertentangan",
        "Pembaca mampu menangani dua uji yang memberi kesimpulan berbeda, lalu menemukan sumber pertentangannya.",
        [
            "Contoh uji pangkat dan perbandingan yang berbeda",
            "Sumber pertentangan pada syarat uji",
            "Pemeriksaan ulang syarat sebagai jalan keluar",
        ],
        "Dua uji yang saling bertentangan menandakan adanya syarat yang dilanggar pada salah satunya. Pemeriksaan ulang "
        "syarat uji menyelesaikan pertentangan itu.",
        "Pertama periksa syarat setiap uji, lalu temukan yang dilanggar, kemudian ulangi dengan uji yang sah, misalnya "
        "integran dengan logaritma.",
        "Contoh: uji pangkat memberi konvergen pada 1/(x ln x) karena ordenya dibaca salah. Latihan: periksa syarat pada "
        "uji untuk 1/(x ln²x).",
        "Pembahasan tidak membahas pertentangan yang berasal dari kekeliruan hitung; bentuk itu diperiksa pada Bab 18.",
        "Subbab ini menutup Bab 14 dan menjadi jembatan ke Bab 15.",
        "Memilih kesimpulan yang paling disukai ketika dua uji bertentangan, tanpa mencari sumbernya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 uji bertentangan.",
    ),
)
