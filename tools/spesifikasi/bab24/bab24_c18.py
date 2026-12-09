# -*- coding: utf-8 -*-
"""bab24_c18.py — Bab 18 Buku 24: Analisis Dimensi dan Verifikasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 verifikasi hasil."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 analisis dimensi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Sanity Checks for Line Integrals*."

BAB = bab(
    "Analisis Dimensi dan Verifikasi Hasil Integral Garis",
    "Bab ini memeriksa hasil terhadap satuan dan perkiraan kasar agar kesalahan langkah cepat tertangkap.",
    "Tanpa penanganan galat numerik; pemeriksaan dibatasi pada satuan dan batas kasar.",
    s(
        "Memeriksa satuan hasil",
        "Pembaca mampu memeriksa satuan, lalu menolak hasil yang satuannya tidak sesuai.",
        ["Satuan medan kali satuan panjang", "Satuan kerja sebagai pembanding", "Contoh medan gaya"],
        "Satuan integral medan adalah satuan komponen medan dikali satuan panjang. Pada medan gaya, hasilnya harus bersatuan kerja "
        "seperti joule.",
        "Pertama tuliskan satuan medan, lalu kalikan dengan satuan panjang, kemudian cocokkan dengan hasilnya, misalnya medan gaya.",
        "Contoh: medan berkomponen newton pada lintasan meter memberi hasil joule, bukan newton. Latihan: tentukan satuan hasil "
        "medan berkomponen volt per meter.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan pada sistem soal.",
        "Subbab ini memakai satuan kerja Bab 2 dan penilaian Bab 3.",
        "Menuliskan satuan hasil sama dengan satuan medan tanpa panjang.",
        S1,
    ),
    s(
        "Perkiraan kasar melalui panjang dan besar medan",
        "Pembaca mampu memperkirakan hasil, lalu membandingkannya dengan hasil hitung.",
        ["Batas atas ‖F‖·panjang lintasan", "Perkiraan melalui nilai rata-rata", "Contoh medan berukuran tetap"],
        "Hasil integral tidak melebihi hasil kali panjang lintasan dengan besar medan terbesar. Perkiraan itu menangkap kesalahan "
        "pangkat pada hasil hitung.",
        "Pertama cari besar medan terbesar, lalu kalikan dengan panjang lintasan, kemudian bandingkan dengan hasil, misalnya medan "
        "berukuran tetap.",
        "Contoh: medan berukuran 2 pada lintasan berpanjang 5 memberi hasil paling besar 10. Latihan: periksa hasil 25 pada data "
        "yang sama.",
        "Pembahasan tidak membahas taksiran galat relatif; perbandingan dilakukan pada batas atas saja.",
        "Subbab ini memakai panjang vektor Buku 22 Bab 1 dan Subbab A.",
        "Menerima hasil yang melampaui batas atas tanpa memeriksa ulang parameternya.",
        S2,
    ),
    s(
        "Pemeriksaan dengan medan tetap pembanding",
        "Pembaca mampu menyusun pembanding, lalu memakai medan tetap untuk menguji tanda tiap segmen.",
        ["Medan tetap yang searah lintasan", "Pemeriksaan tanda per segmen", "Contoh lintasan bersegmen"],
        "Medan tetap yang searah tiap segmen memberi hasil sebesar panjang segmennya. Pembanding itu menguji tanda dan urutan batas "
        "pada setiap segmen.",
        "Pertama susun medan tetap pembandingnya, lalu hitung hasilnya, kemudian bandingkan dengan panjang segmennya, misalnya "
        "lintasan bersegmen.",
        "Contoh: medan pembanding ⟨1, 0⟩ pada segmen datar berpanjang 3 memberi 3, sedangkan arah sebaliknya −3. Latihan: uji "
        "lintasan tiga segmen dengan pembanding yang sama.",
        "Pembahasan tidak membahas pembanding lengkung; pembanding selalu medan tetap sederhana.",
        "Subbab ini memakai medan tetap Bab 4 dan Subbab A.",
        "Memakai pembanding yang tidak searah lintasan sehingga hasilnya nol tanpa makna.",
        S3,
    ),
    s(
        "Pemeriksaan melalui simetri lintasan",
        "Pembaca mampu memakai simetri, lalu menjelaskan pemusnahan sumbangan yang berlawanan.",
        ["Simetri lintasan tertutup", "Sumbangan yang saling meniadakan", "Contoh lingkaran penuh"],
        "Pada lintasan bersimetri, bagian yang berhadapan dapat memberi sumbangan berlawanan yang saling meniadakan. Pemeriksaan itu "
        "menjelaskan hasil nol tanpa menghitung integralnya.",
        "Pertama periksa simetri lintasannya, lalu bandingkan sumbangan bagian yang berhadapan, kemudian simpulkan hasilnya, misalnya "
        "lingkaran penuh.",
        "Contoh: medan ⟨x, 0⟩ pada lingkaran penuh berpusat memberi hasil nol karena sumbangan kanan dan kiri meniadakan. Latihan: "
        "periksa medan ⟨0, y⟩ pada lingkaran yang sama.",
        "Pembahasan tidak membahas simetri pada kurva tak tertutup; contoh memakai lintasan tertutup.",
        "Subbab ini memakai Subbab B dan lintasan tertutup Bab 5.",
        "Menyimpulkan hasil nol dari simetri yang tidak dimiliki medannya.",
        S1,
    ),
    s(
        "Kasus batas: verifikasi yang lolos meski hasilnya salah",
        "Pembaca mampu memilih verifikasi yang saling melengkapi, lalu menolak verifikasi tunggal.",
        ["Verifikasi satuan yang tidak cukup", "Perlunya verifikasi kedua", "Contoh hasil yang lolos satuan"],
        "Verifikasi satuan dapat lolos meskipun parameternya salah karena kesalahan itu tidak mengubah satuan. Verifikasi kedua "
        "melalui pembanding atau perkiraan kasar diperlukan.",
        "Pertama jalankan verifikasi satuan, lalu lakukan perkiraan kasar, kemudian bandingkan keduanya, misalnya hasil yang lolos "
        "satuan.",
        "Contoh: hasil 6 dari medan berukuran 1 pada lintasan berpanjang 2 lolos satuan tetapi melampaui batas atas 2. Latihan: "
        "periksa hasil 0,5 pada data yang sama.",
        "Pembahasan tidak membahas daftar verifikasi yang lengkap; contoh memakai dua verifikasi utama.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Berhenti pada verifikasi satuan sehingga kesalahan parameter tidak terdeteksi.",
        S2,
    ),
)
