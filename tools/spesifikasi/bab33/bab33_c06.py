# -*- coding: utf-8 -*-
"""bab33_c06.py — Bab 6 Buku 33: Pendekatan Integral: Aturan Trapesium dan Jumlah Riemann."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 dan §7.7 aturan trapesium."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 integrasi numerik dengan aturan trapesium."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, perbandingan jumlah kiri, kanan, titik tengah, dan trapesium."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh aturan trapesium dan taksiran galatnya."

BAB = bab(
    "Pendekatan Integral: Aturan Trapesium dan Jumlah Riemann",
    "Bab ini memperkenalkan cara menaksir nilai integral tentu ketika antiturunannya sulit diperoleh, mulai dari jumlah "
    "Riemann sampai aturan trapesium.",
    "Semua taksiran dihitung dengan lebar langkah seragam. Pemilihan langkah yang tidak seragam tidak dibahas pada bab ini.",
    s(
        "Mengapa integral perlu ditaksir",
        "Pembaca mampu menjelaskan keadaan yang menuntut taksiran integral.",
        ["Antiturunan bukan fungsi elementer", "Data pengukuran diskret", "Biaya hitung"],
        "Taksiran integral diperlukan ketika antiturunannya tidak dapat ditulis dengan fungsi elementer atau ketika yang "
        "tersedia hanya data pada sejumlah titik. Taksiran juga dipakai untuk memeriksa hasil eksak.",
        "Periksa ketersediaan antiturunan, bila tidak ada pilih aturan taksiran, lalu tentukan lebar langkahnya.",
        "Contoh: ∫ dari 0 sampai 1 e^{−x²} dx tidak memiliki antiturunan elementer. Latihan: sebutkan satu integral lain "
        "yang serupa.",
        "Pembahasan tidak membahas integral lipat atau integral tak wajar; hanya integral tentu berhingga.",
        "Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 dan menjadi pintu masuk integrasi numerik.",
        "Menganggap taksiran numerik lebih rendah mutunya daripada hasil eksak dalam segala hal.",
        S2,
    ),
    s(
        "Jumlah kiri, kanan, dan titik tengah",
        "Pembaca mampu menghitung jumlah Riemann kiri, kanan, dan titik tengah untuk fungsi sederhana.",
        ["Partisi selang", "Titik wakil", "Pengaruh kemonotonan"],
        "Jumlah Riemann memakai satu titik wakil pada tiap subselang. Untuk fungsi menaik, jumlah kiri menjadi taksiran "
        "bawah dan jumlah kanan menjadi taksiran atas, sedangkan titik tengah biasanya lebih dekat.",
        "Bagi selang menjadi n bagian, pilih titik wakil, jumlahkan nilai fungsi dikali lebar, lalu bandingkan ketiga hasil.",
        "Contoh: untuk ∫ dari 0 sampai 1 x² dx dengan n = 4 diperoleh jumlah kiri 0,21875, kanan 0,46875, titik tengah "
        "0,328125, sedangkan nilai eksaknya 1/3. Latihan: hitung ulang dengan n = 8.",
        "Pembahasan tidak menurunkan batas galat jumlah Riemann; perbandingan hasil dipakai sebagai pengganti.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar aturan trapesium.",
        "Memakai titik kiri pada fungsi menurun lalu menyebutnya taksiran atas.",
        S1,
    ),
    s(
        "Aturan trapesium",
        "Pembaca mampu menerapkan aturan trapesium dan menjelaskan mengapa ia lebih baik daripada jumlah kiri atau kanan.",
        ["Rata-rata dua jumlah", "Rumus dengan faktor seperdua", "Bentuk geometri trapesium"],
        "Aturan trapesium mengambil rata-rata jumlah kiri dan jumlah kanan, sehingga galat kedua ujungnya saling "
        "meniadakan. Secara geometri, daerah diganti oleh trapesium di tiap subselang.",
        "Hitung lebar langkah, jumlahkan nilai fungsi di titik dalam dengan bobot satu, ujung dengan bobot seperdua, lalu "
        "kalikan lebar langkah.",
        "Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4 diperoleh 0,742984, sedangkan nilai acuannya 0,746824. "
        "Latihan: hitung dengan n = 8 dan bandingkan.",
        "Pembahasan tidak membahas aturan trapesium pada langkah tidak seragam; lebar langkah dianggap tetap.",
        "Subbab ini melanjutkan Subbab B dan menjadi aturan dasar bab ini.",
        "Menjumlahkan nilai ujung dengan bobot penuh sehingga hasilnya terlalu besar.",
        S4,
    ),
    s(
        "Pengaruh lebar langkah",
        "Pembaca mampu menunjukkan bagaimana lebar langkah mempengaruhi ketelitian taksiran.",
        ["Pemangkasan lebar langkah", "Perbaikan hasil", "Batas praktis"],
        "Taksiran ialah nilai integral hasil aturan berhingga suku; galat ialah selisihnya terhadap nilai acuan; orde "
        "perbaikan menyatakan seberapa cepat galat menyusut ketika lebar langkah diperkecil.",
        "Mengecilkan lebar langkah memperbaiki taksiran, tetapi perbaikannya makin kecil pada langkah sangat halus karena "
        "galat pembulatan ikut membesar. Langkah kerja: hitung taksiran pada dua lebar, bandingkan galatnya, lalu "
        "tetapkan lebar yang memadai.",
        "Contoh: trapesium n = 4 memberi 0,742984 dan n = 8 memberi 0,745866, sedangkan acuannya 0,746824. Latihan: "
        "taksir hasil n = 16.",
        "Pembahasan tidak menurunkan orde galat trapesium; pola perbaikan dibaca dari tabel.",
        "Subbab ini melanjutkan Subbab C dan menjadi alasan pemilihan langkah.",
        "Menganggap pengecilan langkah selalu memperbaiki hasil tanpa batas.",
        S3,
    ),
    s(
        "Menaksir galat dari selisih dua taksiran",
        "Pembaca mampu memakai selisih dua taksiran sebagai penaksir galat.",
        ["Selisih dua lebar langkah", "Faktor koreksi", "Penyajian hasil"],
        "Selisih antara taksiran berlangkah kasar dan halus memberi gambaran besarnya galat taksiran halus. Untuk aturan "
        "trapesium, galatnya sekitar sepertiga selisih itu.",
        "Hitung dua taksiran, ambil selisihnya, terapkan faktor koreksi, lalu sajikan hasil bersama batas galatnya.",
        "Contoh: selisih 0,002882 antara n = 8 dan n = 4 memberi taksiran galat 0,00096 untuk n = 8. Latihan: hitung "
        "taksiran serupa untuk n = 16.",
        "Pembahasan tidak membahas ekstrapolasi Richardson secara rinci; faktor koreksi dipakai sebagai penaksir kasar.",
        "Subbab ini melanjutkan Subbab D dan menyambung ke aturan Simpson Bab 7.",
        "Menyebut selisih dua taksiran sebagai batas galat yang pasti.",
        S1,
    ),
    s(
        "Menerapkan trapesium pada data pengukuran",
        "Pembaca mampu menerapkan aturan trapesium pada data yang hanya tersedia di sejumlah titik.",
        ["Data berjarak sama", "Tidak ada rumus fungsi", "Tafsiran luas"],
        "Aturan trapesium dapat dipakai tanpa rumus fungsi asalkan nilai pada titik-titik pengukuran tersedia dan jaraknya "
        "sama. Hasilnya ditafsirkan sebagai luas daerah di bawah kurva yang melalui titik itu.",
        "Susun tabel nilai, kalikan lebar jarak, beri bobot seperdua pada ujung, lalu jumlahkan.",
        "Contoh: data kecepatan pada lima waktu berjarak 2 detik memberi jarak tempuh sebagai luas trapesium. Latihan: "
        "hitung jarak dari data lima titik lain.",
        "Pembahasan tidak membahas data berjarak tidak sama; jarak seragam dianggap syarat.",
        "Subbab ini menutup Bab 6 dan menyambung ke aturan Simpson Bab 7.",
        "Memakai data berjarak tidak sama dengan rumus trapesium berjarak seragam.",
        S2,
    ),
)
