# -*- coding: utf-8 -*-
"""bab28_c16.py — Bab 16 Buku 28: Latihan Lintas Topik Volume dan Fluks."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 latihan campuran."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 soal campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Volume and Flux*."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Volume dan Fluks pada Wilayah Tertutup",
    "Bab ini menyajikan soal lintas teorema yang menuntut pembacaan struktur masalah secara tepat.",
    "Tanpa soal dengan sumber titik; bentuk itu cukup disebut pada Bab 2 dan Bab 14.",
    s(
        "Soal fluks pada bangun bersisi datar",
        "Pembaca mampu menghitung fluks, lalu memeriksanya dengan volume.",
        ["Bangun bersisi datar", "Normal tetap tiap sisi", "Contoh balok berukuran tiga"],
        "Bangun bersisi datar memberi normal tetap sehingga fluksnya mudah dihitung per sisi. Pemeriksaan dengan volume memastikan "
        "daftar sisinya lengkap.",
        "Pertama daftar sisinya, lalu hitung fluks tiap sisi, kemudian periksa dengan volumenya, misalnya balok berukuran tiga.",
        "Contoh: medan ⟨x, y, z⟩ pada balok berukuran tiga dengan tinggi dua memberi fluks yang cocok dengan volumenya. Latihan: hitung "
        "medan ⟨2x, 0, 0⟩ pada balok yang sama.",
        "Pembahasan tidak membahas balok dengan sisi miring; latihan memakai balok sejajar sumbu.",
        "Subbab ini memakai Subbab A Bab 11 dan Subbab A Bab 4.",
        "Melewati sisi belakang balok sehingga hasilnya terlalu kecil.",
        S1,
    ),
    s(
        "Soal fluks pada bangun lengkung",
        "Pembaca mampu memilih koordinat, lalu menghitung fluksnya.",
        ["Koordinat bola dan silinder", "Normal yang berubah arah", "Contoh bola dan tabung"],
        "Bangun lengkung menuntut pemilihan koordinat yang sesuai agar integrannya sederhana. Normalnya berubah arah sehingga "
        "integrannya bergantung posisi.",
        "Pertama pilih koordinatnya, lalu susun normalnya, kemudian hitung fluksnya, misalnya bola dan tabung.",
        "Contoh: medan ⟨0, 0, z⟩ pada tabung berjari-jari dua dan tinggi satu memberi fluks 4π. Latihan: hitung medan yang sama pada "
        "tabung berjari-jari satu.",
        "Pembahasan tidak membahas bangun dengan sumbu miring; bentuk itu dipakai pada latihan lanjutan.",
        "Subbab ini memakai Subbab B Bab 11 dan Subbab B Bab 9.",
        "Memakai unsur luas bidang datar pada bangun lengkung.",
        S2,
    ),
    s(
        "Soal volume dari integral permukaan",
        "Pembaca mampu memilih medan bantu, lalu menghitung volumenya.",
        ["Medan bantu berdivergensi satu", "Pemeriksaan dengan rumus geometri", "Contoh polihedron"],
        "Volume bangun dihitung melalui fluks medan bantu berdivergensi satu. Hasilnya diperiksa dengan rumus geometri bangun tersebut.",
        "Pertama pilih medan bantunya, lalu hitung fluksnya, kemudian periksa dengan rumus geometri, misalnya polihedron.",
        "Contoh: tetrahedron bersudut satuan bervolume 1/6 dari kedua cara. Latihan: hitung volume tetrahedron bersudut dua.",
        "Pembahasan tidak membahas polihedron dengan banyak sisi; latihan dibatasi empat sisi.",
        "Subbab ini memakai Subbab B Bab 7 dan Subbab C Bab 7.",
        "Memakai medan berdivergensi tiga tanpa membaginya tiga.",
        S3,
    ),
    s(
        "Soal volume dengan dua penutup berbeda",
        "Pembaca mampu menghitung dua penutup, lalu menjumlahkan hasilnya dengan tanda tepat.",
        ["Penutup atas datar dan penutup bawah lengkung", "Normal berlawanan arah", "Contoh tabung dengan penutup setengah bola"],
        "Bangun dengan dua penutup berbeda memiliki normal yang berlawanan arah pada kedua penutupnya. Penjumlahan fluksnya harus "
        "memperhatikan arah itu.",
        "Pertama hitung penutup atasnya, lalu penutup bawahnya, kemudian jumlahkan dengan tanda tepat, misalnya tabung dengan penutup "
        "setengah bola.",
        "Contoh: tabung berjari-jari satu dengan penutup setengah bola dan medan ⟨0, 0, z⟩ memberi hasil tertentu pada kedua jalur. "
        "Latihan: hitung untuk medan ⟨0, 0, 2z⟩.",
        "Pembahasan tidak membahas penutup yang terpotong miring; latihan memakai penutup datar dan setengah bola.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab C Bab 9.",
        "Menjumlahkan kedua penutup dengan tanda yang sama.",
        S3,
    ),
    s(
        "Soal gabungan dan pemeriksaan menyeluruh",
        "Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa dengan tiga cara.",
        ["Pemeriksaan normal, syarat, dan besar", "Penyusunan langkah soal gabungan", "Contoh soal lengkap"],
        "Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui arah normal, syarat teorema, dan taksiran "
        "besar. Ketiga pemeriksaan itu menangkap kesalahan berbeda.",
        "Pertama susun langkahnya, lalu hitung, kemudian periksa ketiga hal itu, misalnya soal lengkap.",
        "Contoh: soal pada balok dengan satu sisi berlubang memberi hasil yang lolos setelah koreksi penutup. Latihan: selesaikan soal "
        "pada tabung terbuka dengan medan radial.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Melewati pemeriksaan syarat sehingga teorema dipakai pada permukaan berlubang.",
        S2,
    ),
)
