# -*- coding: utf-8 -*-
"""bab39_c16.py — Bab 16 Buku 39: Kesalahan Umum Penulisan Bukti dan Notasi Analisis."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan penulisan bukti."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), catatan kesalahan lazim pada latihan bukti."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Writing Proofs*, kesalahan kuantor dan epsilon."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan notasi ketaksamaan."

BAB = bab(
    "Kesalahan Umum Penulisan Bukti dan Notasi Analisis",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada penulisan bukti analisis, mulai dari urutan kuantor yang "
    "tertukar sampai epsilon yang tidak konsisten.",
    "Pembahasan dibatasi pada kekeliruan penulisan dan logika bukti. Kekeliruan aritmetika biasa tidak dibahas.",
    s(
        "Urutan kuantor yang tertukar",
        "Pembaca mampu mengenali dan menghindari penukaran urutan kuantor.",
        ["Untuk setiap", "Ada", "Ketergantungan peubah"],
        "Menukar urutan dua kuantor mengubah arti pernyataan secara menyeluruh. Pernyataan dengan delta yang boleh bergantung pada "
        "epsilon tidak sama dengan pernyataan dengan delta yang berlaku untuk semua epsilon.",
        "Tulis pernyataannya, tandai urutan kuantornya, lalu periksa peubah mana yang boleh bergantung pada peubah lain.",
        "Contoh: definisi kekontinuan seragam berbeda dari kekontinuan biasa justru pada urutan dua kuantornya. Latihan: tulis kedua "
        "definisi itu berdampingan.",
        "Pembahasan tidak membahas logika orde pertama secara formal; pemeriksaan urutan kuantor dipakai.",
        "Subbab ini melanjutkan definisi limit Bab 3 dan menjadi kekeliruan pertama.",
        "Membaca definisi dari belakang sehingga urutan kuantornya terbalik.",
        S3,
    ),
    s(
        "Epsilon yang tidak konsisten",
        "Pembaca mampu menjaga konsistensi epsilon sepanjang bukti.",
        ["Epsilon sebarang", "Pembagian epsilon", "Satu nilai untuk satu tujuan"],
        "Pada satu bukti, epsilon harus dinyatakan sebarang di awal dan tidak boleh diganti nilai tertentu di tengah. Bila epsilon "
        "dibagi menjadi beberapa bagian, pembagiannya harus dijumlahkan kembali dengan benar.",
        "Nyatakan epsilon sebarang, catat setiap pembagiannya, lalu periksa jumlahnya kembali menjadi epsilon.",
        "Contoh: membagi epsilon menjadi dua untuk dua suku menuntut masing-masing suku kurang dari setengah epsilon. Latihan: "
        "periksa konsistensi epsilon pada bukti jumlah tiga suku.",
        "Pembahasan tidak membahas pemilihan epsilon terkecil; konsistensi pemakaiannya yang ditekankan.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua.",
        "Mengganti epsilon sebarang dengan nilai satu di tengah bukti.",
        S1,
    ),
    s(
        "Mengandaikan yang hendak dibuktikan",
        "Pembaca mampu menghindari pengandaian atas kesimpulan yang hendak dibuktikan.",
        ["Arah implikasi", "Cara tak langsung", "Pemeriksaan alur"],
        "Bukti yang mengandaikan kesimpulannya sendiri tidak sah karena tidak memberi informasi baru. Bukti tak langsung yang sah "
        "mengandaikan penolakan kesimpulan untuk memperoleh pertentangan.",
        "Tulis hipotesisnya, tulis kesimpulannya, lalu periksa bahwa yang diandaikan bukan kesimpulan itu sendiri.",
        "Contoh: membuktikan ketunggalan dengan mengandaikan titiknya tunggal tidak membuktikan apa pun. Latihan: susun bukti tak "
        "langsung ketunggalan yang sah.",
        "Pembahasan tidak membahas seluruh jenis bukti; dua bentuk yang lazim dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan ketiga.",
        "Mengandaikan penolakan hipotesis, bukan penolakan kesimpulan, pada bukti tak langsung.",
        S2,
    ),
    s(
        "Notasi ketaksamaan dan himpunan",
        "Pembaca mampu memakai notasi ketaksamaan dan himpunan secara tepat.",
        ["Ketaksamaan tegas", "Selang terbuka dan tertutup", "Notasi supremum"],
        "Kekeliruan notasi lazim adalah memakai ketaksamaan tegas pada tempat yang menuntut tak tegas, atau menulis selang terbuka "
        "untuk himpunan yang memuat titik ujungnya. Ketelitian notasi menentukan kebenaran pernyataan.",
        "Periksa setiap ketaksamaan, periksa keanggotaan titik ujungnya, lalu perbaiki notasinya.",
        "Contoh: potongan Dedekind menuntut ketaksamaan tegas agar tidak memiliki unsur terbesar. Latihan: perbaiki notasi selang "
        "yang seharusnya memuat titik ujung kirinya.",
        "Pembahasan tidak membahas notasi lanjutan seperti limit superior; notasi dasar dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan keempat.",
        "Menulis supremum sebagai unsur terbesar himpunan sehingga keberadaannya diandaikan tercapai.",
        S4,
    ),
    s(
        "Menyimpulkan dari contoh",
        "Pembaca mampu membedakan bukti umum dari pemeriksaan contoh.",
        ["Contoh bukan bukti", "Peran contoh", "Pernyataan berkuantor"],
        "Pernyataan berkuantor universal tidak dapat dibuktikan dengan beberapa contoh, tetapi dapat dibantah dengan satu contoh "
        "penyangkal. Pembedaan itu sering terlewat pada latihan bukti.",
        "Periksa bentuk pernyataannya, tentukan apakah contoh cukup, lalu susun bukti umum atau contoh penyangkal sesuai kebutuhan.",
        "Contoh: memeriksa keseragaman pada tiga fungsi tidak membuktikan keseragaman semua fungsi. Latihan: bantah satu pernyataan "
        "dengan contoh penyangkal.",
        "Pembahasan tidak membahas heuristik penemuan bukti; kedudukan contoh yang ditegaskan.",
        "Subbab ini menutup Bab 16 dan menyambung ke latihan pembuktian Bab 17.",
        "Menyimpulkan pernyataan universal dari pemeriksaan beberapa kasus khusus.",
        S1,
    ),
)
