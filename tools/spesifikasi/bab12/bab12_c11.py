# -*- coding: utf-8 -*-
"""bab12_c11.py — Bab 11 Buku 12: Substitusi dan Parsial pada Integral Tak Wajar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi dan Parsial pada Integral Tak Wajar",
    "Bab ini memindahkan dua teknik utama Buku 11 ke wilayah tak wajar. Yang berubah bukan tekniknya, melainkan "
    "kewajiban menuliskan limit pada batas yang terpengaruh.",
    s(
        "Substitusi dengan batas tak berhingga",
        "Pembaca mampu menerapkan substitusi pada integral tak wajar, lalu menyesuaikan batas barunya dengan benar.",
        [
            "Penggantian batas tak berhingga ke peubah baru",
            "Arah batas setelah substitusi",
            "Contoh ∫₁^∞ e^{−√x}/√x dx",
        ],
        "Substitusi pada integral tak wajar tetap mengubah batas seperti biasa. Batas tak berhingga dapat berpindah nilai "
        "tetapi tetap menjadi batas tak berhingga atau berhingga sesuai pemetaannya.",
        "Pertama tetapkan substitusinya, lalu hitung batas barunya, kemudian nilai integralnya, misalnya "
        "e^{−√x}/√x.",
        "Contoh: dengan u = √x, ∫₁^∞ e^{−√x}/√x dx menjadi 2∫₁^∞ e^{−u} du = 2/e. Latihan: hitung "
        "∫₁^∞ dx/(x√x) dengan substitusi.",
        "Pembahasan tidak membahas substitusi yang memetakan selang tak berhingga menjadi selang berhingga; bentuk itu "
        "dibahas pada Bab 12.",
        "Subbab ini memakai Bab 1 Subbab B dan Buku 11 Bab 1.",
        "Menukar batas tanpa menghitung pemetaannya, sehingga batas barunya tidak sesuai dengan selang asli.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 substitusi pada "
        "integral tak wajar.",
    ),
    s(
        "Parsial dengan batas tak berhingga",
        "Pembaca mampu menerapkan integrasi parsial pada integral tak wajar, lalu menilai suku uv melalui limit.",
        [
            "Suku uv dinilai melalui limit",
            "Integral sisa tetap tak wajar",
            "Contoh ∫₁^∞ ln x/x² dx",
        ],
        "Pada integrasi parsial dengan batas tak berhingga, suku uv dinilai melalui limit dan integral sisanya tetap "
        "tak wajar. Kedua bagian harus diselesaikan sebelum hasilnya ditulis.",
        "Pertama tentukan u dan dv, lalu nilai suku uv melalui limit, kemudian selesaikan integral sisanya, misalnya "
        "ln x/x².",
        "Contoh: ∫₁^∞ ln x/x² dx = 1. Latihan: hitung ∫₁^∞ ln x/x³ dx.",
        "Pembahasan tidak membahas pemilihan u dan dv; pemilihan itu sudah dibahas pada Buku 11 Bab 3.",
        "Subbab ini memakai Subbab A dan Buku 11 Bab 3.",
        "Menilai suku uv tanpa limit, seolah-olah tak berhingga dapat disubstitusikan sebagai bilangan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 parsial pada integral tak wajar.",
    ),
    s(
        "Teknik yang mengubah kejanggalan menjadi keteraturan",
        "Pembaca mampu memilih substitusi yang menghapus kejanggalan, lalu menilai integralnya tanpa pemecahan selang.",
        [
            "Contoh 1/√x pada (0, 1]",
            "Substitusi menghapus titik kejanggalan",
            "Pemeriksaan batas baru",
        ],
        "Sebagian substitusi memindahkan titik kejanggalan ke batas baru yang teratur. Bila hal itu terjadi, penulisan "
        "limit tetap dipertahankan agar keabsahannya terjaga.",
        "Pertama pilih substitusi yang menghapus akar, lalu hitung batas barunya, kemudian nilai integralnya, misalnya "
        "1/√x.",
        "Contoh: dengan u = √x, ∫₀¹ dx/√x menjadi 2∫₀¹ du = 2. Latihan: hitung ∫₀¹ dx/∛x dengan substitusi.",
        "Pembahasan tidak membahas substitusi yang memindahkan kejanggalan ke dalam selang; bentuk itu dipecah lagi.",
        "Subbab ini memakai Subbab A dan Bab 3 Subbab B.",
        "Melupakan bahwa titik kejanggalan masih ada setelah substitusi, sehingga limitnya tidak ditulis.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 substitusi penghapus kejanggalan.",
    ),
    s(
        "Batas cakupan: teknik yang tidak menolong",
        "Pembaca mampu mengenali integral tak wajar yang tidak tertutup walau teknik sudah dipakai, lalu memilih jalan "
        "pendekatan.",
        [
            "Contoh e^{−x²} pada seluruh garis",
            "Teknik tidak menghasilkan antiturunan dasar",
            "Pilihan: numerik atau perbandingan",
        ],
        "Sebagian integral tak wajar berhingga nilainya tetapi tidak memiliki antiturunan dasar. Perbandingan atau "
        "integrasi numerik menjadi jalan yang jujur untuk menaksir nilainya.",
        "Pertama pastikan tidak ada antiturunan dasar, lalu pilih jalan pendekatan, kemudian nyatakan batasnya, misalnya "
        "e^{−x²}.",
        "Contoh: ∫₀^∞ e^{−x²} dx berhingga tetapi antiturunannya bukan fungsi dasar. Latihan: tentukan jalan untuk "
        "∫₀^∞ sin(x²) dx.",
        "Pembahasan tidak membahas nilai eksak integral Gauss; nilai itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A sampai C dan menjadi batas jujur.",
        "Melaporkan antiturunan yang tidak ada, sehingga hasilnya tidak dapat diperiksa dengan penurunan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 teknik yang tidak menolong.",
    ),
    s(
        "Kasus batas: substitusi yang membalik arah selang",
        "Pembaca mampu menangani substitusi yang membalik arah selang, lalu menyesuaikan tanda hasilnya.",
        [
            "Contoh x = 1/u pada [1, ∞)",
            "Pembalikan arah batas",
            "Pemeriksaan tanda hasil",
        ],
        "Substitusi tertentu membalik arah selang, sehingga batas atas dan bawah bertukar. Penyesuaian tanda harus "
        "dilakukan agar hasilnya tetap sah.",
        "Pertama periksa arah pemetaan, lalu tukar batasnya, kemudian sesuaikan tandanya, misalnya x = 1/u.",
        "Contoh: dengan x = 1/u pada [1, ∞), batas berubah menjadi (0, 1] dengan arah terbalik. Latihan: kerjakan "
        "∫₁^∞ dx/x² dengan substitusi x = 1/u.",
        "Pembahasan tidak membahas substitusi yang tidak monoton pada seluruh selang; bentuk itu dipecah lebih dahulu.",
        "Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 18.",
        "Mengabaikan pembalikan arah, sehingga hasilnya menjadi negatif dari nilai yang seharusnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 substitusi pembalik "
        "arah.",
    ),
)
