# -*- coding: utf-8 -*-
"""bab10_c07.py — Bab 7 Buku 10: Teorema Dasar Kalkulus Bagian Kedua Penilaian melalui Antiturunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Teorema Dasar Kalkulus Bagian Kedua: Penilaian melalui Antiturunan",
    "Bab ini memberi cara menghitung integral tentu tanpa menjumlahkan potongan: cari antiturunan, lalu kurangkan "
    "nilainya di kedua batas. Cara inilah yang membuat integral tentu dapat dipakai sehari-hari.",
    s(
        "Pernyataan teorema dan penilaian batas",
        "Pembaca mampu menghitung integral tentu melalui antiturunan dan pengurangan nilai di kedua batas, lalu "
        "memeriksa hasilnya dengan apitan.",
        [
            "Rumus penilaian ∫ₐᵇ f = F(b) − F(a)",
            "Penulisan kurung siku pada batas",
            "Contoh ∫₀¹ x² dx",
        ],
        "Bila F adalah antiturunan f pada selang yang memuat a dan b, nilai integral tentu sama dengan selisih nilai F "
        "di kedua batas. Konstanta integrasi tidak memengaruhi hasil karena saling menghapus.",
        "Pertama cari antiturunannya, lalu hitung nilainya di batas atas dan bawah, kemudian kurangkan, misalnya "
        "x² menjadi x³/3.",
        "Contoh: ∫₀¹ x² dx = 1/3 − 0 = 1/3, dan hasilnya berada di dalam apitan 0 ≤ nilai ≤ 1. Latihan: hitung "
        "∫₁² x² dx.",
        "Pembahasan tidak membuktikan teorema; bukti lengkap menjadi bahan Buku 39 Bab 3.",
        "Subbab ini memakai Bab 6 Subbab B dan Buku 09 Bab 4 dan menjadi alat hitung utama buku ini.",
        "Menambahkan konstanta C pada hasil akhir integral tentu, sehingga nilainya tidak lagi berupa bilangan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 teorema dasar bagian "
        "kedua.",
    ),
    s(
        "Penilaian dengan tanda kurung siku dan urutan pengurangan",
        "Pembaca mampu menuliskan langkah penilaian secara lengkap, lalu menjelaskan akibat penukaran urutan "
        "pengurangan.",
        [
            "Urutan: nilai di batas atas dikurangi nilai di batas bawah",
            "Penukaran urutan mengubah tanda hasil",
            "Contoh ∫₁³ (2x + 1) dx",
        ],
        "Pengurangan dilakukan dengan urutan tetap, yaitu batas atas dikurangi batas bawah. Penukaran urutan "
        "menghasilkan negatif dari nilai yang benar, sehingga mudah dikenali.",
        "Pertama tuliskan antiturunannya, lalu substitusi batas atas, kemudian kurangkan hasil batas bawah, misalnya "
        "2x + 1 menjadi x² + x.",
        "Contoh: ∫₁³ (2x + 1) dx = (9 + 3) − (1 + 1) = 10. Latihan: hitung ∫₀² (3x² − 1) dx.",
        "Pembahasan tidak membahas penilaian dengan batas yang memuat parameter; bentuk itu dibahas pada Bab 8.",
        "Subbab ini memakai Subbab A dan menjadi latihan ketelitian.",
        "Mengurangkan nilai batas atas dengan batas bawah secara tertukar, sehingga hasilnya negatif tanpa alasan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 penilaian batas.",
    ),
    s(
        "Memilih antiturunan yang paling sederhana",
        "Pembaca mampu memilih antiturunan tanpa konstanta, lalu menjelaskan mengapa pilihan itu tidak mengubah "
        "hasil.",
        [
            "Konstanta saling menghapus pada selisih",
            "Pemilihan bentuk antiturunan yang paling mudah",
            "Contoh dua antiturunan berbeda pada ∫₀² 3x² dx",
        ],
        "Setiap antiturunan memberi hasil yang sama pada penilaian batas, karena konstanta muncul di kedua nilai lalu "
        "saling menghapus. Karena itu, antiturunan dengan konstanta nol selalu cukup.",
        "Pertama cari antiturunan tanpa konstanta, lalu nilai di kedua batas, kemudian periksa hasilnya dengan "
        "antiturunan lain, misalnya x³ dan x³ + 7 pada 3x².",
        "Contoh: ∫₀² 3x² dx = 8, baik memakai x³ maupun x³ + 7. Latihan: hitung ∫₁² 4x³ dx dengan dua antiturunan "
        "berbeda.",
        "Pembahasan tidak membahas antiturunan yang berbeda bentuk; kesetaraan bentuk sudah dibahas pada Buku 09 Bab "
        "16 Subbab F.",
        "Subbab ini memakai Subbab A dan Buku 09 Bab 16 dan menjadi penyederhanaan kerja.",
        "Membawa konstanta ke dalam penilaian lalu salah menghitung selisihnya, padahal konstanta itu selalu "
        "menghapus.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §4.4 penilaian dengan antiturunan.",
    ),
    s(
        "Menilai integral yang memerlukan penulisan ulang lebih dahulu",
        "Pembaca mampu menyederhanakan integran sebelum mencari antiturunannya, lalu menilai hasilnya pada batas.",
        [
            "Penulisan ulang bentuk akar dan pecahan",
            "Pemecahan suku sebelum penilaian",
            "Contoh ∫₁⁴ (√x + 1/x) dx",
        ],
        "Sebagian integran belum siap dinilai karena bentuknya belum termasuk bentuk dasar. Penulisan ulang lebih "
        "dahulu membuat antiturunannya tersedia.",
        "Pertama sederhanakan integran, lalu cari antiturunan, kemudian nilai di kedua batas, misalnya √x menjadi "
        "x^{1/2}.",
        "Contoh: ∫₁⁴ (√x + 1/x) dx = (16/3 − 2/3) + (ln 4 − 0) = 14/3 + ln 4. Latihan: hitung ∫₁⁴ (x + √x) dx.",
        "Pembahasan tidak membahas integran yang memerlukan teknik lanjut; bentuk itu menjadi bahan Buku 11.",
        "Subbab ini memakai Buku 09 Bab 14 dan menjadi latihan terpadu.",
        "Menilai batas sebelum integran disederhanakan, sehingga antiturunannya sulit ditemukan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 penilaian setelah "
        "penyederhanaan.",
    ),
    s(
        "Kasus batas: penilaian yang melintasi titik tak kontinu",
        "Pembaca mampu mengenali integral yang melintasi titik tak kontinu, lalu menyatakan bahwa teorema dasar tidak "
        "dapat langsung dipakai.",
        [
            "Syarat antiturunan kontinu pada selang tertutup",
            "Contoh 1/x² pada [−1, 1]",
            "Tindakan: pecah selang atau tandai sebagai tak wajar",
        ],
        "Teorema dasar menuntut antiturunan yang kontinu pada seluruh selang. Bila selangnya melintasi titik tak "
        "kontinu, penilaian langsung memberi hasil yang menyesatkan.",
        "Pertama periksa kekontinuan integran pada selang, lalu pecah selang bila perlu, kemudian nilai setiap bagian, "
        "misalnya 1/x² pada [−1, 1].",
        "Contoh: penilaian langsung 1/x² pada [−1, 1] memberi −2, padahal integrannya positif sehingga hasilnya tidak "
        "mungkin. Latihan: jelaskan mengapa hasil itu salah.",
        "Pembahasan tidak membahas nilai integral tak wajar; bentuk itu menjadi bahan Buku 12 Bab 7 dan Bab 8.",
        "Subbab ini menutup Bab 7 dan menjadi peringatan paling penting pada buku ini.",
        "Memakai teorema pada selang yang memuat titik tak kontinu, sehingga hasilnya bertanda salah tanpa disadari.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.3 syarat teorema dasar.",
    ),
)
