# -*- coding: utf-8 -*-
"""bab28_c07.py — Bab 7 Buku 28: Integral Volume dari Fluks."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 arah sebaliknya."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 teorema dipakai terbalik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Volume Integrals via Flux*."

BAB = bab(
    "Perolehan Integral Volume dari Kesulitan Hitung Fluks Permukaan",
    "Bab ini membalik penggunaan teorema: menilai integral permukaan lewat divergensi di dalamnya.",
    "Tanpa perhitungan volume yang batasnya tidak dapat ditulis; contoh memakai volume baku.",
    s(
        "Membaca soal dari sisi permukaan",
        "Pembaca mampu membaca soal, lalu memutuskan arah pemakaian teorema.",
        ["Permukaan yang sulit diparameterisasi", "Divergensi yang sederhana", "Contoh bola bersegi banyak"],
        "Soal yang menyajikan permukaan rumit dengan divergensi sederhana paling ringan diselesaikan dari sisi volume. Arah pemakaian "
        "teorema dipilih berdasarkan bentuk kedua sisinya.",
        "Pertama baca soal permukaannya, lalu hitung divergensinya, kemudian pilih arah pemakaiannya, misalnya bola bersegi banyak.",
        "Contoh: permukaan polihedron dengan medan linear berdivergensi tetap lebih ringan dihitung melalui volumenya. Latihan: pilih "
        "arah untuk permukaan kubus dengan medan kuadratik.",
        "Pembahasan tidak membahas permukaan dengan divergensi rumit; contoh memakai bentuk sederhana.",
        "Subbab ini memakai Subbab A Bab 5 dan Subbab D Bab 1.",
        "Memaksakan integral permukaan langsung meski permukaannya rumit.",
        S1,
    ),
    s(
        "Menghitung volume dari integral permukaan",
        "Pembaca mampu menyusun medan bantu, lalu memperoleh volume.",
        ["Medan bantu dengan divergensi satu", "Volume sebagai fluks", "Contoh medan posisi terbagi tiga"],
        "Volume dapat dihitung sebagai fluks medan bantu yang divergensinya satu. Medan posisi terbagi tiga merupakan pilihan baku "
        "untuk keperluan itu.",
        "Pertama pilih medan bantunya, lalu hitung fluksnya, kemudian tafsirkan hasilnya sebagai volume, misalnya medan posisi terbagi "
        "tiga.",
        "Contoh: medan ⟨x, y, z⟩/3 memberi fluks sama dengan volume bangunnya. Latihan: hitung volume bola satuan dengan medan bantu "
        "itu.",
        "Pembahasan tidak membahas medan bantu lain; contoh memakai bentuk posisi terbagi tiga.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 2.",
        "Memakai medan berdivergensi tiga tanpa membaginya tiga.",
        S2,
    ),
    s(
        "Contoh volume dari permukaan bersegmen",
        "Pembaca mampu menghitung fluks, lalu memeriksanya dengan rumus geometri.",
        ["Permukaan polihedron", "Pemeriksaan dengan rumus volume", "Contoh tetrahedron"],
        "Volume polihedron dihitung melalui fluks medan bantu pada seluruh sisinya. Hasilnya diperiksa dengan rumus geometri bangun "
        "tersebut.",
        "Pertama susun medan bantunya, lalu hitung fluks tiap sisi, kemudian periksa dengan rumus geometri, misalnya tetrahedron.",
        "Contoh: tetrahedron dengan titik (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1) bervolume 1/6. Latihan: hitung volume tetrahedron "
        "dengan titik (0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2).",
        "Pembahasan tidak membahas polihedron dengan sisi miring tak beraturan; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab B dan Subbab A Bab 4.",
        "Menjumlahkan fluks tanpa memeriksa arah normal tiap sisi.",
        S3,
    ),
    s(
        "Pemeriksaan hasil volume",
        "Pembaca mampu memeriksa hasil, lalu memakai batas kasar bangunnya.",
        ["Taksiran volume dari bangun pembanding", "Pemeriksaan satuan", "Contoh bola dan kubus"],
        "Hasil volume diperiksa dengan membandingkannya pada volume bangun pembanding yang memuatnya. Pemeriksaan itu menangkap "
        "kekeliruan faktor skala.",
        "Pertama taksir volumenya, lalu hitung dengan medan bantu, kemudian bandingkan hasilnya, misalnya bola dan kubus pembanding.",
        "Contoh: bola satuan bervolume 4π/3 yang berada di dalam kubus bersisi 2 bervolume 8. Latihan: periksa hasil 20 untuk bangun "
        "yang berada di dalam kubus bersisi 2.",
        "Pembahasan tidak membahas taksiran galat relatif; perbandingan memakai batas kasar.",
        "Subbab ini memakai Subbab B dan Subbab D Bab 5.",
        "Menerima hasil volume yang melampaui volume bangun pembungkusnya.",
        S1,
    ),
    s(
        "Kasus batas: volume dengan permukaan berlubang",
        "Pembaca mampu memeriksa lubang, lalu menyesuaikan hasilnya.",
        ["Lubang pada permukaan", "Koreksi fluks penutup", "Contoh bola dengan satu lubang"],
        "Permukaan berlubang tidak membentuk volume tertutup sehingga hasil fluksnya perlu dikoreksi dengan penutup. Tanpa koreksi "
        "itu volumenya terlalu kecil.",
        "Pertama periksa lubangnya, lalu hitung fluks penutupnya, kemudian koreksi hasilnya, misalnya bola dengan satu lubang.",
        "Contoh: bola dengan lubang kecil perlu ditambah fluks penutup sebesar luas lubang. Latihan: koreksi hasil untuk lubang berluas "
        "0,5.",
        "Pembahasan tidak membahas koreksi untuk lubang besar; contoh memakai lubang kecil.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian arah sebaliknya.",
        "Menganggap permukaan berlubang sudah tertutup sehingga hasilnya terlalu kecil.",
        S2,
    ),
)
