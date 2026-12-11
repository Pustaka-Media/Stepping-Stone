# -*- coding: utf-8 -*-
"""bab25_c03.py — Bab 3 Buku 25: Uji Konservatif pada Dua Dimensi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 uji dua dimensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji turunan silang."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: The Two-Dimensional Test*."

BAB = bab(
    "Uji Konservatif pada Dua Dimensi",
    "Bab ini memakai kesejajaran turunan silang P dan Q untuk menguji sifat konservatif dua dimensi.",
    "Tanpa pembahasan syarat domain; syarat itu menjadi isi Bab 5.",
    s(
        "Rumus uji P_y = Q_x",
        "Pembaca mampu menjalankan uji, lalu menyimpulkan hasilnya pada satu medan.",
        ["Turunan silang kedua komponen", "Kesamaan sebagai syarat", "Contoh ⟨x² − y x, y² − x y⟩"],
        "Pada medan bidang F = ⟨P, Q⟩, syarat konservatif adalah P_y = Q_x. Kesamaan itu perlu pada domain terbuka dan menjadi "
        "penentu utama sebelum potensial dicari.",
        "Pertama hitung P_y, lalu hitung Q_x, kemudian bandingkan keduanya, misalnya ⟨x² − y x, y² − x y⟩.",
        "Contoh: F = ⟨x² − y x, y² − x y⟩ memberi P_y = −x dan Q_x = −y sehingga ujinya gagal. Latihan: uji medan ⟨2x y, x²⟩.",
        "Pembahasan tidak membahas kecukupan syarat pada domain berlubang; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A Bab 2 dan turunan parsial Buku 23 Bab 1.",
        "Menurunkan P terhadap x sehingga ujinya membandingkan pasangan yang salah.",
        S1,
    ),
    s(
        "Uji pada medan yang lolos",
        "Pembaca mampu menyimpulkan kelolosan uji, lalu menyebutkan langkah berikutnya.",
        ["Kesamaan turunan silang", "Langkah pencarian potensial", "Contoh ⟨2x e^{x y} + x² y e^{x y}, x³ e^{x y} + 2y⟩"],
        "Medan yang lolos uji memiliki turunan silang yang sama sehingga potensialnya ada. Langkah berikutnya adalah mencari fungsi "
        "potensial melalui integrasi bertahap.",
        "Pertama jalankan uji, lalu pastikan kesamaannya, kemudian lanjutkan ke pencarian potensial, misalnya medan berpangkat "
        "eksponensial.",
        "Contoh: F = ⟨2x e^{x y} + x² y e^{x y}, x³ e^{x y} + 2y⟩ lolos uji karena kedua turunan silangnya x² e^{x y}(x y + 3). "
        "Latihan: uji medan ⟨y², 2x y⟩.",
        "Pembahasan tidak menyelesaikan pencarian potensialnya; langkahnya ada pada Bab 6.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 2.",
        "Menyimpulkan konservatif tanpa menyebut domain tempat uji dijalankan.",
        S2,
    ),
    s(
        "Uji pada medan tetap dan medan radial",
        "Pembaca mampu menguji medan sederhana, lalu menjelaskan hasil nol turunannya.",
        ["Turunan silang nol pada medan tetap", "Medan radial dengan turunan silang sama", "Contoh ⟨3, −2⟩ dan ⟨x, y⟩"],
        "Medan tetap memiliki turunan silang nol sehingga ujinya lolos dengan mudah. Medan radial sederhana juga lolos karena kedua "
        "turunan silangnya nol.",
        "Pertama hitung turunan silangnya, lalu bandingkan, kemudian simpulkan sifatnya, misalnya medan tetap dan radial.",
        "Contoh: medan ⟨3, −2⟩ dan ⟨x, y⟩ keduanya lolos uji dengan turunan silang nol. Latihan: uji medan ⟨x + y, x + y⟩.",
        "Pembahasan tidak membahas medan radial berpangkat lain; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan pola medan Buku 22 Bab 13.",
        "Menganggap medan tetap pasti gagal uji karena komponennya bukan fungsi posisi.",
        S3,
    ),
    s(
        "Membedakan medan yang mirip melalui uji",
        "Pembaca mampu membandingkan dua medan, lalu memilih yang konservatif.",
        ["Dua medan berkomponen serupa", "Pemilihan berdasarkan uji", "Contoh ⟨y, x⟩ dan ⟨y, −x⟩"],
        "Dua medan dengan komponen serupa dapat berbeda sifatnya, dan uji turunan silang memisahkan keduanya. Perbedaan itu terlihat "
        "dari tanda pada turunan silangnya.",
        "Pertama uji medan pertama, lalu medan kedua, kemudian bandingkan hasilnya, misalnya ⟨y, x⟩ dan ⟨y, −x⟩.",
        "Contoh: ⟨y, x⟩ lolos uji dengan kedua turunan silang 1, sedangkan ⟨y, −x⟩ gagal karena P_y = 1 dan Q_x = −1. Latihan: uji "
        "⟨2x y, x²⟩ dan ⟨2x y, −x²⟩.",
        "Pembahasan tidak membahas penentuan potensial kedua medan; potensial hanya dicari bagi yang lolos.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 2.",
        "Memilih medan konservatif berdasarkan kemiripan bentuk komponennya saja.",
        S1,
    ),
    s(
        "Kasus batas: uji yang lolos pada medan tanpa potensial",
        "Pembaca mampu mengenali jebakan, lalu memeriksa domainnya sebelum menyimpulkan.",
        ["Uji lolos namun potensial tidak ada", "Peran domain berlubang", "Contoh medan kebalikan jarak"],
        "Uji turunan silang dapat lolos pada medan yang tetap tidak memiliki potensial di seluruh domainnya karena adanya lubang. "
        "Pemeriksaan domain harus dijalankan bersama ujinya.",
        "Pertama jalankan uji, lalu periksa domainnya, kemudian simpulkan keberadaan potensialnya, misalnya medan kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² lolos uji di luar titik asal namun tidak memiliki potensial pada bidang berlubang. Latihan: "
        "periksa domain setengah bidang kanan untuk medan yang sama.",
        "Pembahasan tidak membahas penanganan lubang secara rinci; rinciannya ada pada Bab 11.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian uji dua dimensi.",
        "Menerima hasil uji tanpa memeriksa bentuk domainnya.",
        S2,
    ),
)
