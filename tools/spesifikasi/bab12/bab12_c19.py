# -*- coding: utf-8 -*-
"""bab12_c19.py — Bab 19 Buku 12: Tinjauan Terpadu Kekonvergenan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tinjauan Terpadu Kekonvergenan",
    "Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih bukan penambahan uji baru, melainkan "
    "pembacaan bentuk, pemilihan alat, dan penulisan kesimpulan yang dapat diperiksa.",
    s(
        "Pembacaan bentuk sebagai langkah pertama",
        "Pembaca mampu membaca ciri utama sebuah integran tak wajar, lalu menetapkan alat yang paling mungkin berhasil.",
        [
            "Ciri: jenis kejanggalan, tanda integran, dan jenis fungsinya",
            "Peta alat dari ciri ke uji",
            "Contoh empat integran berbeda",
        ],
        "Pembacaan bentuk menetapkan jenis kejanggalan, tanda integran, dan jenis fungsinya. Ketiga ciri itu menentukan "
        "alat yang dipakai tanpa perlu mencoba-coba.",
        "Pertama baca jenis kejanggalannya, lalu baca tandanya, kemudian pilih alatnya, misalnya 1/(x² + 1) dan sin x/x.",
        "Contoh: 1/x² pada [1, ∞) dibaca sebagai pangkat p, sedangkan sin x/x dibaca sebagai integran bertanda. Latihan: "
        "baca bentuk untuk e^{−x}/√x.",
        "Pembahasan tidak membahas pembacaan bentuk melalui grafik; cara itu menjadi bahan Buku 13 Bab 8.",
        "Subbab ini memakai Bab 14 Subbab A dan menjadi langkah pembuka.",
        "Melewati pembacaan bentuk dan langsung memilih uji yang paling diingat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 pembacaan bentuk.",
    ),
    s(
        "Kekonvergenan sebagai sifat yang tidak bergantung pada nilai",
        "Pembaca mampu memisahkan pertanyaan kekonvergenan dari pertanyaan nilai, lalu memilih alat yang tepat untuk "
        "masing-masing.",
        [
            "Uji menjawab status, bukan nilai",
            "Penilaian langsung untuk memperoleh nilai",
            "Contoh 1/(x² + 1) dan e^{−x}",
        ],
        "Kekonvergenan dan nilai integral adalah dua pertanyaan berbeda. Uji menjawab statusnya, sedangkan nilai menuntut "
        "penilaian antiturunan atau pendekatan numerik.",
        "Pertama jawab statusnya, lalu tentukan apakah nilainya diperlukan, kemudian pilih jalannya, misalnya "
        "1/(x² + 1).",
        "Contoh: status ∫₁^∞ dx/(x² + 1) dijawab perbandingan, sedangkan nilainya menuntut antiturunan arctangen. "
        "Latihan: jawab status dan nilai ∫₀^∞ e^{−2x} dx.",
        "Pembahasan tidak membahas penaksiran nilai melalui integrasi numerik; bentuk itu menjadi bahan Buku 10 Bab 15.",
        "Subbab ini memakai Subbab A dan Bab 14 Subbab C.",
        "Melaporkan nilai integral yang divergen seolah-olah pertanyaan statusnya sudah terjawab.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 status dan nilai.",
    ),
    s(
        "Pemeriksaan silang antara dua uji",
        "Pembaca mampu memeriksa hasil satu uji dengan uji lain, lalu menjelaskan mengapa kesimpulannya harus sejalan.",
        [
            "Uji pangkat dan uji perbandingan limit",
            "Kesepakatan sebagai tanda kebenaran",
            "Contoh 1/(x³ + 1)",
        ],
        "Dua uji yang sah harus memberi kesimpulan yang sejalan. Ketidaksepakatan menandakan syarat uji yang dilanggar "
        "atau kekeliruan pembacaan bentuk.",
        "Pertama jalankan uji pertama, lalu jalankan uji kedua, kemudian bandingkan kesimpulannya, misalnya "
        "1/(x³ + 1).",
        "Contoh: uji pangkat dan perbandingan limit sama-sama menyimpulkan konvergen untuk 1/(x³ + 1). Latihan: periksa "
        "kesepakatan untuk dx/(x^{1,5} + 1).",
        "Pembahasan tidak membahas pemeriksaan silang melalui perangkat lunak; pola ini dirancang untuk perhitungan "
        "tangan.",
        "Subbab ini memakai Subbab A dan Bab 14 Subbab E.",
        "Mengabaikan ketidaksepakatan dua uji dan memilih kesimpulan yang lebih disukai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 pemeriksaan silang.",
    ),
    s(
        "Penulisan kesimpulan yang dapat diperiksa",
        "Pembaca mampu menuliskan kesimpulan beserta alasannya, lalu memastikan alasannya dapat diperiksa pembaca lain.",
        [
            "Kesimpulan, uji yang dipakai, dan syarat yang dipenuhi",
            "Contoh penulisan lengkap",
            "Kesalahan penulisan yang sering muncul",
        ],
        "Kesimpulan yang baik menyebut uji yang dipakai dan syarat yang dipenuhi. Dengan begitu pembaca lain dapat "
        "memeriksa jalannya tanpa menebak.",
        "Pertama tulis kesimpulannya, lalu sebut uji dan syaratnya, kemudian periksa kelengkapannya, misalnya "
        "1/√(x + 1).",
        "Contoh: kesimpulan untuk ∫₁^∞ dx/√(x + 1) menyebut uji perbandingan limit dengan pembanding 1/√x. Latihan: tulis "
        "kesimpulan untuk ∫₁^∞ dx/(x² + x).",
        "Pembahasan tidak membahas format baku penulisan bukti; yang dilatih adalah penulisan yang dapat diperiksa.",
        "Subbab ini memakai Subbab A sampai C dan menjadi latihan penulisan.",
        "Menuliskan kesimpulan tanpa menyebut uji dan syaratnya, sehingga hasilnya tidak dapat diperiksa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 penulisan kesimpulan.",
    ),
    s(
        "Meninjau kembali kasus yang tampak sederhana",
        "Pembaca mampu meninjau kembali kasus yang tampak sederhana, lalu menemukan hal yang terlewat pada pandangan "
        "pertama.",
        [
            "Contoh 1/x dan 1/x² pada selang berbeda",
            "Peran titik kejanggalan yang tersembunyi",
            "Pemeriksaan ulang yang menghasilkan koreksi",
        ],
        "Kasus yang tampak sederhana sering menyimpan titik kejanggalan atau perubahan tanda yang terlewat. Peninjauan "
        "ulang dengan pertanyaan yang tepat menemukan hal itu.",
        "Pertama tanyakan letak kejanggalannya, lalu tanyakan tandanya, kemudian tanyakan batas selangnya, misalnya "
        "1/x.",
        "Contoh: 1/x pada [1, ∞) divergen, tetapi 1/x pada [2, 3] hanya integral biasa yang berhingga. Latihan: tinjau "
        "kembali 1/x² pada [−1, 1].",
        "Pembahasan tidak membahas pemeriksaan melalui grafik; cara itu menjadi bahan Buku 13 Bab 8.",
        "Subbab ini memakai Subbab A sampai D dan menjadi latihan peninjauan.",
        "Menerima kesimpulan dari pandangan pertama tanpa meninjau ulang letak kejanggalannya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 peninjauan kasus.",
    ),
    s(
        "Kasus batas: kesimpulan yang bergantung pada satu titik",
        "Pembaca mampu menunjukkan kesimpulan yang berubah karena satu titik, lalu menjelaskan mengapa perubahan itu sah.",
        [
            "Contoh integran yang berbeda di satu titik",
            "Nilai integral tidak berubah, status tetap",
            "Pembedaan nilai dan perilaku di titik",
        ],
        "Mengubah nilai integran di satu titik tidak mengubah nilai integralnya maupun statusnya. Perubahan yang "
        "berpengaruh adalah perubahan perilaku di sekitar titik kejanggalan.",
        "Pertama bandingkan kedua integran, lalu periksa nilai integralnya, kemudian periksa statusnya, misalnya integran "
        "yang berbeda di satu titik.",
        "Contoh: mengubah nilai 1/x² di x = 2 tidak mengubah ∫₁^∞ dx/x². Latihan: bandingkan 1/x dan 1/x yang diubah di "
        "satu titik.",
        "Pembahasan tidak membahas bukti formal ketidakpekaan nilai di satu titik; pernyataannya diterima sebagai sifat.",
        "Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20.",
        "Menyimpulkan status berubah karena nilai integran diubah di satu titik.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 nilai di satu titik.",
    ),
)
