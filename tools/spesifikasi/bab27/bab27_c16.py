# -*- coding: utf-8 -*-
"""bab27_c16.py — Bab 16 Buku 27: Verifikasi Jalur dan Permukaan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 verifikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Verifying Stokes by Two Routes*."

BAB = bab(
    "Verifikasi Hasil: Perbandingan Jalur dan Permukaan",
    "Bab ini memeriksa hasil teorema dengan membandingkan dua jalur perhitungan yang berbeda.",
    "Tanpa pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
    s(
        "Menyusun dua jalur perhitungan",
        "Pembaca mampu menyusun kedua jalur, lalu membandingkan hasilnya.",
        ["Jalur garis per segmen", "Jalur permukaan dengan curl", "Contoh cakram satuan"],
        "Verifikasi disusun dengan menghitung jalur garis dan jalur permukaan secara terpisah. Kesamaan hasil kedua jalur menjadi bukti "
        "kecocokan perhitungan.",
        "Pertama hitung jalur garisnya, lalu jalur permukaannya, kemudian bandingkan hasilnya, misalnya cakram satuan.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π dari kedua jalur. Latihan: verifikasi medan ⟨−2y, 2x, 0⟩ pada cakram "
        "yang sama.",
        "Pembahasan tidak membahas verifikasi pada permukaan lengkung rumit; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A Bab 13 dan Subbab A Bab 9.",
        "Membandingkan dua jalur yang sebenarnya memakai permukaan berbeda.",
        S1,
    ),
    s(
        "Memeriksa tanda dan orientasi",
        "Pembaca mampu memeriksa tanda, lalu melacak sumber perbedaannya.",
        ["Tanda dari arah batas", "Tanda dari normal permukaan", "Contoh dua orientasi"],
        "Perbedaan tanda antara kedua jalur biasanya berasal dari arah batas atau arah normal. Keduanya diperiksa lebih dulu sebelum "
        "mencari penyebab lain.",
        "Pertama periksa arah batasnya, lalu arah normalnya, kemudian bandingkan tandanya, misalnya dua orientasi berbeda.",
        "Contoh: hasil 2π dan −2π menandakan orientasi yang tidak serasi. Latihan: perbaiki hasil −6 pada medan putar tegar.",
        "Pembahasan tidak membahas penyebab aljabar lain; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 4.",
        "Membuang tanda negatif tanpa melacak sumbernya.",
        S2,
    ),
    s(
        "Memeriksa hasil pada permukaan lengkung",
        "Pembaca mampu memeriksa hasil, lalu memakai permukaan datar sebagai pembanding.",
        ["Permukaan lengkung dan datar", "Kesamaan hasil", "Contoh setengah bola dan cakram"],
        "Hasil pada permukaan lengkung diperiksa dengan permukaan datar yang batasnya sama. Kesamaan hasil itu memastikan "
        "parameterisasi lengkungnya benar.",
        "Pertama hitung permukaan lengkungnya, lalu permukaan datarnya, kemudian bandingkan hasilnya, misalnya setengah bola dan "
        "cakram.",
        "Contoh: setengah bola dan cakram dengan batas lingkaran satuan memberi hasil sama. Latihan: periksa hasil pada kerucut terbuka "
        "dengan cakram datarnya.",
        "Pembahasan tidak membahas permukaan tanpa pengganti datar; bentuk itu dihitung satu jalur saja.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 11.",
        "Memilih permukaan pembanding yang batasnya berbeda.",
        S3,
    ),
    s(
        "Memeriksa hasil pada lintasan bersegmen",
        "Pembaca mampu menghitung jalur garis bersegmen, lalu mencocokkannya dengan jalur permukaan.",
        ["Batas bersegmen pada bidang miring", "Pemeriksaan per segmen", "Contoh segitiga ruang"],
        "Lintasan bersegmen dihitung per segmen lalu dicocokkan dengan hasil jalur permukaan. Pemeriksaan per segmen menangkap "
        "kekeliruan arah pada salah satu sisinya.",
        "Pertama hitung tiap segmennya, lalu jumlahkan, kemudian cocokkan dengan jalur permukaannya, misalnya segitiga ruang.",
        "Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memberi hasil yang cocok pada kedua jalur. Latihan: verifikasi segitiga "
        "(2, 0, 0), (0, 2, 0), (0, 0, 2).",
        "Pembahasan tidak membahas segitiga dengan titik sudut pecahan; contoh memakai bilangan bulat.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 13.",
        "Menjumlahkan segmen tanpa memeriksa arah tiap sisinya.",
        S1,
    ),
    s(
        "Kasus batas: verifikasi yang cocok secara kebetulan",
        "Pembaca mampu mengenali kecocokan palsu, lalu menambah pemeriksaan ketiga.",
        ["Integran nol pada sebagian permukaan", "Pemeriksaan pada bagian lebih kecil", "Contoh permukaan terpecah"],
        "Kecocokan dua jalur dapat terjadi secara kebetulan bila integrannya nol pada sebagian permukaan. Pemeriksaan pada bagian yang "
        "meragukan memunculkan kekeliruan yang tersisa.",
        "Pertama hitung kedua jalur, lalu ulangi pada bagian lebih kecil, kemudian bandingkan hasilnya, misalnya permukaan terpecah.",
        "Contoh: permukaan yang dipecah dua memberi hasil sama pada kedua jalur meski salah pada satu bagian. Latihan: periksa bagian "
        "atasnya secara terpisah.",
        "Pembahasan tidak membahas pemeriksaan menyeluruh; pemeriksaan tambahan dilakukan pada bagian yang meragukan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Berhenti pada satu kecocokan tanpa memeriksa bagian yang integrannya nol.",
        S2,
    ),
)
