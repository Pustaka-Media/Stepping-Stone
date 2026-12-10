# -*- coding: utf-8 -*-
"""bab40_c15.py — Bab 15 Buku 40: Iterasi Perbaikan Model Berdasarkan Temuan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan perbaikan model."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan iterasi pemodelan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Iterative Modeling*, perbaikan berdasarkan residu."
S4 = "Paul's Online Math Notes, *Calculus — Model Refinement*, contoh perbaikan model."

BAB = bab(
    "Iterasi Perbaikan Model Berdasarkan Temuan",
    "Bab ini memperbaiki asumsi dan struktur model ketika verifikasi menunjukkan deviasi besar, dengan urutan perbaikan yang "
    "dapat dipertanggungjawabkan.",
    "Pembahasan dibatasi pada perbaikan satu atau dua asumsi pada satu waktu. Penggantian menyeluruh bentuk model hanya disebut "
    "sebagai pilihan terakhir.",
    s(
        "Membaca temuan verifikasi",
        "Pembaca mampu membaca temuan verifikasi sebagai dasar perbaikan.",
        ["Ukuran galat", "Pola residu", "Prioritas"],
        "Temuan verifikasi dibaca dari ukuran galat dan pola residunya. Pola yang jelas menunjuk asumsi tertentu yang perlu "
        "diperbaiki lebih dahulu.",
        "Hitung ukuran galatnya, periksa pola residunya, lalu tentukan asumsi yang paling mungkin menjadi penyebabnya.",
        "Contoh: residu yang membesar searah peubah menunjuk asumsi kesebandingan yang perlu diganti. Latihan: baca temuan "
        "verifikasi pada model pilihan Anda.",
        "Pembahasan tidak membahas diagnosa statistik; pembacaan pola dipakai.",
        "Subbab ini melanjutkan verifikasi Bab 7 dan sensitivitas Bab 14.",
        "Memperbaiki parameter lebih dahulu padahal polanya menunjuk kesalahan bentuk model.",
        S3,
    ),
    s(
        "Mengubah satu asumsi pada satu waktu",
        "Pembaca mampu mengubah satu asumsi pada satu waktu dan menilai akibatnya.",
        ["Perubahan tunggal", "Perbandingan galat", "Pencatatan"],
        "Perbaikan dilakukan dengan mengubah satu asumsi pada satu waktu agar akibatnya dapat dikenali. Perubahan serentak membuat "
        "penyebab perbaikan tidak dapat dipastikan.",
        "Ubah satu asumsi, hitung ulang modelnya, bandingkan galatnya, lalu catat hasilnya sebelum mengubah asumsi lain.",
        "Contoh: menambahkan pengaruh satu peubah lebih dahulu menunjukkan apakah galatnya turun sebelum mengubah bentuk fungsi. "
        "Latihan: ubah satu asumsi pada model Anda dan catat akibatnya.",
        "Pembahasan tidak membahas perbaikan otomatis; perubahan tunggal manual dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi aturan kerja.",
        "Mengubah beberapa asumsi sekaligus sehingga penyebab perbaikan tidak diketahui.",
        S1,
    ),
    s(
        "Kapan bentuk model diganti",
        "Pembaca mampu memutuskan kapan bentuk model perlu diganti.",
        ["Perbaikan asumsi gagal", "Pola tetap", "Pilihan terakhir"],
        "Bila perbaikan asumsi tidak menurunkan galat dan pola residunya tetap, bentuk model perlu diganti. Penggantian itu "
        "menuntut penyusunan model baru dari langkah formulasi.",
        "Coba perbaikan asumsi lebih dahulu, periksa pola residunya, lalu putuskan penggantian bentuk bila perbaikan gagal.",
        "Contoh: model linear yang tetap berpola residu setelah ditambah peubah perlu diganti bentuk kuadratik. Latihan: tentukan "
        "keputusan untuk model pilihan Anda.",
        "Pembahasan tidak membahas pemilihan bentuk pengganti secara sistematis; keputusan praktis dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi keputusan penting.",
        "Mengganti bentuk model berulang kali tanpa mencatat perbaikan yang sudah dicoba.",
        S2,
    ),
    s(
        "Mencatat riwayat perbaikan",
        "Pembaca mampu mencatat riwayat perbaikan model.",
        ["Versi model", "Perubahan", "Alasan"],
        "Riwayat perbaikan memuat versi model, perubahan yang dilakukan, dan alasan perubahannya beserta ukuran galatnya. Catatan "
        "itu mencegah pengulangan perbaikan yang sudah gagal.",
        "Buat tabel versinya, isi perubahan dan alasannya, lalu catat ukuran galat tiap versi.",
        "Contoh: tabel tiga versi model menunjukkan penurunan galat dari 0,0421 ke nilai yang lebih kecil setelah satu peubah "
        "ditambahkan. Latihan: susun tabel riwayat untuk model Anda.",
        "Pembahasan tidak membahas pengelolaan versi perangkat lunak; catatan tabel dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi dokumentasi.",
        "Menyimpan hanya versi terakhir sehingga alasan perubahannya hilang.",
        S4,
    ),
    s(
        "Batas jumlah iterasi",
        "Pembaca mampu menetapkan batas jumlah iterasi perbaikan.",
        ["Perbaikan berulang", "Manfaat mengecil", "Keputusan berhenti"],
        "Perbaikan berulang cepat memberi manfaat pada awalnya, tetapi manfaatnya mengecil setelah beberapa putaran. Batas iterasi "
        "ditetapkan agar pekerjaan berhenti ketika perbaikan tambahan tidak lagi sepadan.",
        "Catat penurunan galat tiap putaran, bandingkan dengan usaha perbaikannya, lalu tetapkan batas berhentinya.",
        "Contoh: penurunan galat dari putaran ketiga ke keempat yang sangat kecil menandakan perbaikan tambahan tidak sepadan. "
        "Latihan: tetapkan batas iterasi untuk model Anda.",
        "Pembahasan tidak membahas kriteria berhenti formal; penilaian manfaat dipakai.",
        "Subbab ini menutup Bab 15 dan menyambung ke pengomunikasian model Bab 16.",
        "Melanjutkan perbaikan tanpa batas sehingga model tidak pernah selesai.",
        S3,
    ),
)
