# -*- coding: utf-8 -*-
"""bab28_c05.py — Bab 5 Buku 28: Menghitung Fluks Permukaan yang Sulit."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 fluks sulit."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 contoh penerapan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Hard Flux Integrals*."

BAB = bab(
    "Menghitung Fluks Permukaan yang Sulit",
    "Bab ini menukar integral permukaan rumit dengan integral lipat tiga yang lebih ringan.",
    "Tanpa permukaan yang tidak tertutup; bentuk itu memerlukan penutup tambahan pada Bab 6.",
    s(
        "Langkah penukaran fluks ke integral volume",
        "Pembaca mampu menjalankan langkah, lalu memilih sisi yang lebih ringan.",
        ["Pemeriksaan ketertutupan", "Perhitungan divergensi", "Contoh kubus bersisi enam"],
        "Penukaran dimulai dari pemeriksaan ketertutupan permukaan, lalu perhitungan divergensi, dan diakhiri integral lipat tiga. "
        "Urutan itu memastikan integrannya sudah benar.",
        "Pertama periksa ketertutupannya, lalu hitung divergensinya, kemudian integralkan atas volumenya, misalnya kubus bersisi enam.",
        "Contoh: permukaan bola yang sulit diparameterisasi diganti integral divergensi 3 atas volume 4π/3 dan memberi 4π. Latihan: "
        "kerjakan medan ⟨2x, 2y, 2z⟩ pada bola yang sama.",
        "Pembahasan tidak membahas permukaan yang terlipat; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A Bab 2 dan integral lipat tiga Buku 19 Bab 6.",
        "Mengintegralkan divergensi atas luas permukaan alih-alih volume.",
        S1,
    ),
    s(
        "Contoh tabung dengan paraboloid",
        "Pembaca mampu menyusun volume, lalu menghitung integralnya.",
        ["Batas silinder dan paraboloid", "Divergensi tetap", "Contoh z = 4 − 3r²"],
        "Volume yang dibatasi tabung dan paraboloid memerlukan penyusunan batas silinder. Divergensi tetap membuat integralnya sekedar "
        "volume kali tetapan.",
        "Pertama hitung divergensinya, lalu susun batas volumenya, kemudian hitung hasilnya, misalnya z = 4 − 3r² dengan 0 ≤ r ≤ 1 dan "
        "0 ≤ z ≤ 1.",
        "Contoh: medan berdivergensi 1 pada tabung dan paraboloid dengan 0 ≤ r ≤ 1 dan 0 ≤ z ≤ 1 memberi fluks 5π/2. Latihan: hitung "
        "untuk medan berdivergensi 2.",
        "Pembahasan tidak membahas batas paraboloid yang lebih tinggi dari tabungnya; contoh memakai potongan mendatar.",
        "Subbab ini memakai Subbab A dan koordinat silinder Buku 20 Bab 3.",
        "Memakai batas kulit silinder alih-alih volume penuh.",
        S2,
    ),
    s(
        "Fluks pada permukaan yang dibentuk beberapa bagian",
        "Pembaca mampu memecah permukaan, lalu menjumlahkan hasilnya.",
        ["Permukaan gabungan beberapa bangun", "Normal tiap bagian", "Contoh kerucut dengan alas"],
        "Permukaan gabungan dipecah menurut bangun penyusunnya lalu dijumlahkan. Pemeriksaan ketertutupan dilakukan sebelum pemecahan.",
        "Pertama periksa ketertutupannya, lalu pecah bagiannya, kemudian jumlahkan fluksnya, misalnya kerucut dengan alas datar.",
        "Contoh: kerucut dengan alas datar membentuk permukaan tertutup dengan dua bagian. Latihan: pecah permukaan berbentuk tabung "
        "dengan penutup setengah bola.",
        "Pembahasan tidak membahas permukaan dengan lebih dari empat bagian; contoh dibatasi tiga bagian.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 2.",
        "Menjumlahkan bagian tanpa memeriksa arah normalnya.",
        S3,
    ),
    s(
        "Pemeriksaan hasil melalui taksiran volume",
        "Pembaca mampu menaksir hasil, lalu memakainya menolak jawaban yang melampaui batas.",
        ["Batas hasil dari divergensi terbesar", "Perbandingan dengan volume", "Contoh medan berdivergensi tetap"],
        "Fluks tidak melebihi hasil kali divergensi terbesar dengan volumenya. Taksiran itu dipakai menolak hasil yang terlalu besar.",
        "Pertama cari divergensi terbesarnya, lalu kalikan dengan volumenya, kemudian bandingkan dengan hasil, misalnya medan "
        "berdivergensi tetap.",
        "Contoh: divergensi 2 pada volume 4π memberi fluks paling besar 8π. Latihan: periksa hasil 10π pada data yang sama.",
        "Pembahasan tidak membahas taksiran galat relatif; perbandingan memakai batas atas saja.",
        "Subbab ini memakai Subbab A dan verifikasi Buku 27 Bab 16.",
        "Menerima hasil yang melampaui batas atas tanpa memeriksa batas volumenya.",
        S1,
    ),
    s(
        "Kasus batas: penukaran yang menambah pekerjaan",
        "Pembaca mampu menilai beban, lalu mempertahankan integral permukaan langsung.",
        ["Integral volume yang sulit", "Pemilihan sisi berdasarkan beban", "Contoh medan sederhana pada permukaan baku"],
        "Penukaran ke integral volume tidak selalu meringankan, terutama bila batas volumenya rumit. Pada kasus seperti itu integral "
        "permukaan langsung lebih cepat.",
        "Pertama nilai kedua sisi, lalu pilih yang ringan, kemudian hitung, misalnya medan sederhana pada permukaan baku.",
        "Contoh: medan tetap pada bola lebih cepat dihitung langsung melalui luas permukaannya. Latihan: pilih sisi untuk medan "
        "⟨1, 0, 0⟩ pada kubus.",
        "Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk aljabar.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian fluks sulit.",
        "Menukar ke integral volume tanpa menilai kesulitan batasnya.",
        S2,
    ),
)
