# -*- coding: utf-8 -*-
"""bab32_c19.py — Bab 19 Buku 32: Latihan Aplikasi Lintas Topik: Aproksimasi Fungsi dan Sisa Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 soal aplikasi gabungan."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal aplikasi gabungan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal aplikasi bertingkat."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Aproksimasi Fungsi dan Sisa Taylor",
    "Bab ini menghimpun latihan yang memadukan pengembangan deret, perhitungan nilai, dan pembatasan sisa dalam satu "
    "soal.",
    "Setiap latihan menuntut lebih dari satu keterampilan, dan jawabannya dinilai lengkap hanya bila menyertakan batas "
    "galatnya.",
    s(
        "Latihan aproksimasi dengan jaminan",
        "Pembaca mampu menyelesaikan aproksimasi lengkap dengan jaminan ketelitian.",
        ["Orde dari toleransi", "Nilai aproksimasi", "Batas galat"],
        "Aproksimasi dianggap selesai bila orde dipilih dari toleransi, nilainya dihitung, dan batas galatnya dituliskan. "
        "Ketiga langkah itu saling bergantung.",
        "Tentukan orde, hitung nilai, hitung batas galat, lalu periksa bahwa batasnya di bawah toleransi.",
        "Contoh: √1,02 dengan toleransi 10⁻⁵ memerlukan n = 2 dan memberi 1,00995. Latihan: kerjakan untuk √1,05 dengan "
        "toleransi 10⁻⁴.",
        "Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.",
        "Subbab ini merangkum Bab 8 dan Bab 18 dalam bentuk soal.",
        "Memilih orde dari kebiasaan, bukan dari toleransi yang diminta.",
        S2,
    ),
    s(
        "Latihan limit lewat ekspansi",
        "Pembaca mampu menyelesaikan limit bentuk tak tentu dengan ekspansi yang tepat.",
        ["Pemilihan orde", "Penghapusan suku", "Hasil limit"],
        "Limit bentuk tak tentu diselesaikan dengan ekspansi sampai orde yang menyingkap bentuknya. Orde yang terlalu "
        "rendah menyisakan bentuk tak tentu.",
        "Ekspansikan sampai dua suku tak nol pertama, sederhanakan, lalu hitung limitnya.",
        "Contoh: (1 − cos x)/x² memberi 1/2 lewat ekspansi. Latihan: hitung (x − sin x)/x³.",
        "Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan kehematan.",
        "Subbab ini merangkum Bab 11 dalam bentuk soal.",
        "Berhenti pada orde yang masih saling menghapus.",
        S1,
    ),
    s(
        "Latihan integral lewat deret",
        "Pembaca mampu menghitung integral tentu lewat deret beserta batas galatnya.",
        ["Deret integran", "Integrasi suku demi suku", "Batas galat"],
        "Integral tentu dari integran tanpa antiturunan elementer dihitung lewat deret, lalu batas galatnya diambil dari "
        "suku pertama yang dibuang.",
        "Susun deret integrannya, integrasikan suku demi suku, hitung beberapa suku, lalu tentukan batas galatnya.",
        "Contoh: ∫ dari 0 sampai 1/2 e^{−x²} dx ≈ 0,46127 dengan batas galat 0,00001. Latihan: hitung integral yang sama "
        "dengan empat suku.",
        "Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.",
        "Subbab ini merangkum Buku 31 Bab 18 dan Bab 8 dalam bentuk soal.",
        "Menuliskan hasil integral tanpa batas galatnya.",
        S4,
    ),
    s(
        "Latihan membandingkan dua pusat",
        "Pembaca mampu membandingkan perhitungan dengan dua pusat berbeda dan memilih yang lebih hemat.",
        ["Orde tiap pusat", "Banyak suku", "Pilihan akhir"],
        "Dua pusat dapat memberi ketelitian sama dengan orde berbeda. Perbandingan orde minimum menjadi dasar pemilihan.",
        "Hitung orde minimum untuk kedua pusat, bandingkan, lalu pilih yang lebih hemat beserta alasannya.",
        "Contoh: ln(1,5) lewat pusat 1 memerlukan orde jauh lebih rendah daripada lewat pusat 0. Latihan: bandingkan "
        "untuk √4,2.",
        "Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.",
        "Subbab ini merangkum Bab 6 dan Bab 16 dalam bentuk soal.",
        "Membandingkan jumlah suku tanpa memperhatikan jarak sasaran ke pusat.",
        S3,
    ),
    s(
        "Latihan menulis jawaban lengkap",
        "Pembaca mampu menuliskan jawaban aplikasi lengkap dengan semua unsur penting.",
        ["Deret dan pusat", "Nilai hasil", "Batas galat"],
        "Jawaban aplikasi lengkap memuat deret yang dipakai, pusatnya, nilai hasilnya, dan batas galatnya. Tanpa salah "
        "satu unsur, jawaban belum dapat diperiksa ulang.",
        "Tulis keempat unsur itu, lalu periksa kewajaran hasilnya dengan satu nilai acuan bila tersedia.",
        "Contoh: '√1,02 ≈ 1 + 0,01 − 0,00005 = 1,00995 dengan batas 10⁻⁵ di pusat 0'. Latihan: tulis jawaban lengkap "
        "untuk e^{0,2}.",
        "Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.",
        "Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20.",
        "Menuliskan nilai hasil tanpa menyebut deret dan pusat yang dipakai.",
        S2,
    ),
)
