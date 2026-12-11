# -*- coding: utf-8 -*-
"""bab09_c08.py — Bab 8 Buku 09: Antiturunan Tangen, Kotangen, dan Hasil Kali Sekan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan Tangen, Kotangen, dan Hasil Kali Sekan",
    "Bab ini menggarap bentuk trigonometri yang antiturunannya memuat logaritma dan bentuk hasil kali sekan "
    "dengan tangen. Keduanya menjadi jembatan menuju keluarga logaritma pada Bab 9.",
    s(
        "Antiturunan tan x melalui penulisan sin x/cos x",
        "Pembaca mampu menurunkan antiturunan tangen melalui penulisan sebagai hasil bagi, lalu memeriksa hasilnya "
        "dengan penurunan.",
        [
            "Penulisan tan x = sin x/cos x",
            "Munculnya −ln|cos x| atau ln|sec x|",
            "Contoh ∫tan x dx dan ∫₀^{π/4} tan x dx",
        ],
        "Tangen tidak memiliki antiturunan dasar, tetapi bentuk hasil baginya memuat pembilang yang merupakan "
        "negatif turunan penyebutnya. Pola itu menghasilkan logaritma nilai mutlak.",
        "Pertama tuliskan tangen sebagai hasil bagi, lalu kenali pola turunan penyebut, kemudian tuliskan hasilnya "
        "dalam logaritma, misalnya tan x menjadi −ln|cos x|.",
        "Contoh: ∫tan x dx = −ln|cos x| + C = ln|sec x| + C, dan ∫₀^{π/4} tan x dx = ½ ln 2 ≈ 0,3466. Latihan: "
        "hitung ∫tan(2x) dx.",
        "Pembahasan tidak memberi teknik umum untuk hasil bagi; pola yang dipakai di sini hanya berlaku karena "
        "pembilangnya turunan penyebut.",
        "Subbab ini memakai Bab 6 Subbab A dan menjadi pratinjau Bab 15.",
        "Menuliskan hasil sebagai ln|cos x| tanpa tanda negatif, sehingga turunannya menjadi −tan x.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 antiturunan "
        "tangen.",
    ),
    s(
        "Antiturunan cot x dan pasangan tandanya",
        "Pembaca mampu menurunkan antiturunan kotangen dengan pola yang sama seperti tangen, lalu membandingkan "
        "tanda keduanya.",
        [
            "Penulisan cot x = cos x/sin x",
            "Hasil ln|sin x| tanpa tanda negatif di depan",
            "Contoh ∫cot x dx",
        ],
        "Kotangen memiliki pola hasil bagi yang sama, tetapi susunan pembilang dan penyebutnya menghasilkan tanda "
        "yang berbeda dari tangen. Perbandingan keduanya memudahkan pemeriksaan.",
        "Pertama tuliskan kotangen sebagai hasil bagi, lalu kenali turunan penyebutnya, kemudian tuliskan hasil "
        "logaritma dengan tanda yang benar, misalnya cot x menjadi ln|sin x|.",
        "Contoh: ∫cot x dx = ln|sin x| + C, sedangkan ∫tan x dx = −ln|cos x| + C. Latihan: periksa kedua hasil "
        "dengan menurunkannya.",
        "Pembahasan tidak membahas kotangen berpangkat; bentuk itu memerlukan pengurangan pangkat pada Buku 11.",
        "Subbab ini memakai Subbab A dan menegaskan pola hasil bagi.",
        "Menukar tanda kedua hasil karena menganggap tangen dan kotangen bersifat simetris sepenuhnya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 antiturunan kotangen.",
    ),
    s(
        "Hasil kali sekan dengan tangen dan kosekan dengan kotangen",
        "Pembaca mampu memakai pasangan turunan sekan dan kosekan untuk mengintegrasikan hasil kali yang sesuai, "
        "lalu memeriksa tandanya.",
        [
            "Turunan sec x adalah sec x tan x",
            "Turunan csc x adalah −csc x cot x",
            "Contoh ∫sec x tan x dx dan ∫csc x cot x dx",
        ],
        "Hasil kali sekan dengan tangen adalah turunan sekan, dan hasil kali kosekan dengan kotangen adalah negatif "
        "turunan kosekan. Keduanya memberi antiturunan yang sangat singkat.",
        "Pertama kenali pasangan hasil kalinya, lalu pilih pasangan turunan yang sesuai, kemudian periksa tandanya, "
        "misalnya sec x tan x kembali ke sec x.",
        "Contoh: ∫sec x tan x dx = sec x + C, dan ∫csc x cot x dx = −csc x + C. Latihan: hitung "
        "∫2 sec x tan x dx.",
        "Pembahasan tidak membahas sekan berpangkat dua atau lebih; bentuk itu dibahas pada Buku 11 Bab 4.",
        "Subbab ini memakai Bab 6 Subbab C dan menjadi bekal Bab 19.",
        "Menuliskan antiturunan csc x cot x sebagai csc x tanpa tanda negatif.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 hasil kali sekan dan tangen.",
    ),
    s(
        "Sekan dan kosekan tunggal: bentuk yang memerlukan penulisan khusus",
        "Pembaca mampu menyatakan bahwa antiturunan sec x dan csc x tidak termasuk bentuk dasar, lalu mengenali "
        "bentuk bakunya bila muncul pada tabel.",
        [
            "Alasan sec x dan csc x tidak masuk daftar dasar",
            "Bentuk baku yang memuat ln|sec x + tan x|",
            "Contoh ∫sec x dx dan ∫csc x dx",
        ],
        "Antiturunan sekan tunggal memuat logaritma dari gabungan sekan dan tangen, bukan bentuk sederhana. "
        "Kekhususan ini membuatnya ditempatkan di luar daftar dasar.",
        "Pertama kenali bahwa bentuknya bukan hasil kali, lalu cari bentuk baku pada tabel, kemudian periksa dengan "
        "penurunan, misalnya sec x menghasilkan ln|sec x + tan x|.",
        "Contoh: ∫sec x dx = ln|sec x + tan x| + C, dan ∫csc x dx = ln|csc x − cot x| + C. Latihan: periksa "
        "∫sec x dx dengan menurunkan hasilnya.",
        "Pembahasan tidak menurunkan bentuk baku itu; penurunannya memerlukan perkalian dengan bentuk sekawan yang "
        "dibahas pada Buku 11 Bab 2.",
        "Subbab ini memakai Subbab C dan menjadi alasan keberadaan Bab 19.",
        "Menganggap ∫sec x dx termasuk bentuk dasar seperti ∫sec²x dx, sehingga hasilnya ditulis tan x.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 antiturunan sekan.",
    ),
    s(
        "Kasus batas: antiturunan yang hanya sah pada selang tanda tertentu",
        "Pembaca mampu menentukan selang tempat antiturunan tangen dan kotangen sah, lalu menuliskan hasilnya "
        "dengan tanda mutlak yang tepat.",
        [
            "Titik nol kosinus dan sinus sebagai batas selang",
            "Fungsi nilai mutlak di dalam logaritma",
            "Contoh antiturunan tan x pada (0, π/2) dan (π/2, π)",
        ],
        "Antiturunan tangen dan kotangen memuat logaritma dari fungsi yang berubah tanda. Nilai mutlak diperlukan "
        "agar hasilnya sah pada kedua selang, dan batas selang harus disebut.",
        "Pertama cari titik nol penyebutnya, lalu tentukan selang yang bersambung, kemudian tuliskan hasil dengan "
        "nilai mutlak, misalnya tan x pada (0, π/2) dan (π/2, π).",
        "Contoh: antiturunan tan x adalah −ln|cos x| + C, dan konstanta pada kedua selang boleh berbeda. Latihan: "
        "tentukan selang sah antiturunan cot x.",
        "Pembahasan tidak membahas fungsi sepotong yang menyatukan dua selang; bentuk itu menjadi bahan Bab 12.",
        "Subbab ini menutup Bab 8 dan menyerahkan pembaca ke keluarga logaritma Bab 9.",
        "Menuliskan ln(cos x) tanpa nilai mutlak, sehingga hasilnya tidak terdefinisi pada separuh domain.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 batas selang "
        "antiturunan trigonometri.",
    ),
)
