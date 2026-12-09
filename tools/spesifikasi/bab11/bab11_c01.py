# -*- coding: utf-8 -*-
"""bab11_c01.py — Bab 1 Buku 11: Substitusi sebagai Balikan Aturan Rantai."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi sebagai Balikan Aturan Rantai",
    "Bab pembuka ini menempatkan substitusi sebagai pembalikan aturan rantai, bukan sebagai trik. Dari situ "
    "diturunkan cara memilih peubah bantu dan cara memeriksa hasilnya.",
    s(
        "Mengapa substitusi membalik aturan rantai",
        "Pembaca mampu menjelaskan asal usul substitusi dari aturan rantai, lalu memakainya untuk mengenali integran "
        "yang dapat disubstitusi.",
        [
            "Aturan rantai menghasilkan faktor turunan fungsi dalam",
            "Substitusi mengambil fungsi dalam sebagai peubah bantu",
            "Contoh 2x(x² + 1)⁵ sebagai hasil aturan rantai",
        ],
        "Substitusi bekerja karena aturan rantai meninggalkan faktor turunan fungsi dalam pada hasil turunan. Faktor "
        "itu menjadi penanda bahwa integran berasal dari fungsi majemuk.",
        "Pertama cari fungsi dalam yang turunannya muncul sebagai faktor, lalu tetapkan peubah bantunya, kemudian "
        "ganti seluruh integran, misalnya u = x² + 1 pada 2x(x² + 1)⁵.",
        "Contoh: ∫2x(x² + 1)⁵ dx = (x² + 1)⁶/6 + C. Latihan: kerjakan ∫3x²(x³ − 4)⁷ dx.",
        "Pembahasan tidak membahas substitusi yang memerlukan penyesuaian faktor peubah; bentuk itu dibahas pada "
        "Subbab C.",
        "Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi dasar seluruh bab.",
        "Memilih peubah bantu yang bukan fungsi dalam, sehingga faktor turunannya tidak muncul dan integran tidak "
        "tersederhanakan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 aturan substitusi.",
    ),
    s(
        "Langkah baku substitusi dan pengembalian peubah",
        "Pembaca mampu menjalankan lima langkah substitusi secara tetap, lalu memeriksa hasilnya dengan penurunan.",
        [
            "Langkah: pilih u, hitung du, ganti, integrasikan, kembalikan",
            "Pemeriksaan bahwa tidak ada peubah asal yang tertinggal",
            "Contoh ∫cos(3x) dx secara formal",
        ],
        "Substitusi dijalankan dengan urutan tetap agar tidak ada bagian integran yang terlewat. Pemeriksaan terpenting "
        "adalah memastikan tidak ada x yang tersisa di dalam integral.",
        "Pertama tetapkan u, lalu hitung du, kemudian ganti integran dan diferensialnya, lalu integrasikan, dan "
        "terakhir kembalikan ke x, misalnya u = 3x pada cos(3x).",
        "Contoh: ∫cos(3x) dx = sin(3x)/3 + C. Latihan: kerjakan ∫e^{5x} dx dengan langkah yang sama.",
        "Pembahasan tidak membahas substitusi ganda; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi pola kerja bab ini.",
        "Mengganti integran tanpa mengganti diferensialnya, sehingga dx tertinggal dan hasilnya salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 langkah substitusi.",
    ),
    s(
        "Menyesuaikan faktor konstanta pada substitusi",
        "Pembaca mampu menyesuaikan faktor konstanta agar du tersedia, lalu menjelaskan mengapa faktor peubah tidak "
        "dapat diperlakukan sama.",
        [
            "Konstanta boleh disesuaikan dengan mengalikan atau membagi",
            "Faktor peubah tidak boleh dikeluarkan",
            "Contoh ∫x e^{x²} dx dan ∫x² e^{x³} dx",
        ],
        "Faktor konstanta yang kurang dapat dilengkapi karena konstanta tidak bergantung pada peubah integrasi. Faktor "
        "yang memuat peubah harus dinyatakan melalui u, bukan dikeluarkan.",
        "Pertama hitung du, lalu bandingkan dengan faktor yang tersedia, kemudian sesuaikan konstantanya, misalnya "
        "du = 2x dx pada e^{x²}.",
        "Contoh: ∫x e^{x²} dx = e^{x²}/2 + C. Latihan: kerjakan ∫x² e^{x³} dx.",
        "Pembahasan tidak membahas penyesuaian yang menuntut penyelesaian x dalam u; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai Subbab B dan menjadi keterampilan kunci.",
        "Mengeluarkan faktor peubah dari integral seolah konstanta, sehingga hasilnya tidak sah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 penyesuaian konstanta.",
    ),
    s(
        "Ketika peubah masih tersisa: menyelesaikan x dalam u",
        "Pembaca mampu menyatakan sisa peubah melalui peubah bantu, lalu melanjutkan integrasi sampai selesai.",
        [
            "Penyelesaian u = g(x) untuk x",
            "Penggantian sisa peubah dengan bentuk dalam u",
            "Contoh ∫x√(x + 1) dx",
        ],
        "Bila setelah substitusi masih ada peubah asal, peubah itu harus dinyatakan melalui u. Penyelesaian u = g(x) "
        "memberi bentuk penggantinya.",
        "Pertama tetapkan u, lalu selesaikan x dalam u bila perlu, kemudian ganti seluruh sisa peubah, misalnya "
        "u = x + 1 pada x√(x + 1).",
        "Contoh: ∫x√(x + 1) dx = 2(x + 1)^{5/2}/5 − 2(x + 1)^{3/2}/3 + C. Latihan: kerjakan ∫x(x − 2)⁴ dx.",
        "Pembahasan tidak membahas penyelesaian yang memerlukan akar bertanda ganda; bentuk itu memerlukan pemecahan "
        "selang.",
        "Subbab ini memakai Subbab C dan menjadi perluasan langkah baku.",
        "Membiarkan sisa peubah di dalam integral, sehingga integralnya tidak dapat diselesaikan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 substitusi dengan "
        "penyelesaian x.",
    ),
    s(
        "Kasus batas: substitusi yang tidak memperbaiki bentuk",
        "Pembaca mampu mengenali substitusi yang gagal menyederhanakan integran, lalu memilih teknik lain atau berhenti.",
        [
            "Tanda kegagalan: bentuk tetap rumit setelah substitusi",
            "Pilihan: teknik lain, penulisan ulang, atau bentuk tak tertutup",
            "Contoh ∫x² cos(x²) dx",
        ],
        "Substitusi tidak selalu berhasil. Bila bentuknya tidak menjadi lebih sederhana, teknik lain atau penghentian "
        "yang jujur lebih baik daripada melanjutkan dengan paksa.",
        "Pertama lakukan substitusi, lalu periksa bentuk hasilnya, kemudian pilih jalan lain bila tidak sederhana, "
        "misalnya x² cos(x²).",
        "Contoh: ∫x² cos(x²) dx tidak tersederhanakan dengan u = x² karena sisa x tidak dapat dinyatakan dengan mudah. "
        "Latihan: tentukan apakah ∫x³ e^{x²} dx dapat disubstitusi.",
        "Pembahasan tidak memberi teknik lain pada subbab ini; teknik parsiil dibahas pada Bab 3.",
        "Subbab ini menutup Bab 1 dan menandai batas substitusi.",
        "Melanjutkan substitusi yang gagal karena sudah terlanjur menulis u, sehingga pekerjaan tidak pernah selesai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.3 batas substitusi.",
    ),
)
