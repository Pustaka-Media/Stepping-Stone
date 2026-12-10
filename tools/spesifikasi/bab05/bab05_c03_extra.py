# -*- coding: utf-8 -*-
"""bab05_c03_extra.py — Subbab F tambahan Bab 3 Buku 05 (variasi Pasal 7)."""

from _umum import s

S6 = s(
    "Latihan terpadu: dua uji pada satu fungsi",
    "Pembaca mampu mengerjakan satu fungsi dari awal sampai akhir, yaitu menentukan titik kritis, "
    "menetapkan jenisnya dengan kedua uji, dan memilih nilai ekstrem globalnya.",
    [
        "Satu fungsi lengkap dengan tiga titik kritis yang harus ditetapkan jenisnya",
        "Pengerjaan ganda: uji turunan pertama dan uji turunan kedua pada fungsi yang sama",
        "Pembandingan hasil kedua uji sebagai pemeriksaan silang",
    ],
    "Pengerjaan ganda adalah prosedur mengerjakan satu fungsi dengan dua uji berbeda untuk "
    "memastikan hasilnya sama. Titik kritis yang jenisnya berbeda antara kedua uji menandakan "
    "kesalahan hitung pada salah satu langkah.",
    "Pertama tentukan titik kritis dari f′(x) = 0, lalu tetapkan jenisnya dengan perubahan tanda "
    "f′, kemudian tetapkan jenisnya sekali lagi dengan tanda f″ di tiap titik, dan terakhir "
    "bandingkan hasilnya, misalnya f(x) = x³ − 3x² memberi titik kritis 0 dan 2 dengan "
    "f″(0) = −6 serta f″(2) = 6.",
    "Contoh: f(x) = x³ − 3x² mempunyai maksimum lokal f(0) = 0 dan minimum lokal f(2) = −4, dan "
    "kedua uji memberi jawaban yang sama. Latihan: kerjakan f(x) = x⁴ − 4x² dengan kedua uji dan "
    "sebutkan seluruh ekstrem lokalnya.",
    "Latihan gabungan ini tidak memperkenalkan gagasan baru; fungsi dengan titik kritis tempat f″ "
    "tidak terdefinisi tetap diselesaikan dengan uji turunan pertama sebagaimana dinyatakan pada "
    "Bab 2.",
    "Subbab ini menutup Bab 3 dengan latihan yang memakai Bab 2 dan Bab 3 sekaligus, dan "
    "menyiapkan pemakaiannya pada Bab 4.",
    "Menghentikan pengerjaan setelah satu uji tanpa memeriksa hasilnya dengan uji yang lain, "
    "sehingga kesalahan hitung pada satu uji tidak pernah tertangkap.",
    "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 latihan gabungan uji "
    "turunan pertama dan kedua.",
)
