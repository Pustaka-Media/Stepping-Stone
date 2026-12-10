# -*- coding: utf-8 -*-
"""bab28_c18.py — Bab 18 Buku 28: Tinjauan Rumpun Kalkulus Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–16.9 rangkuman."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–6.6 rangkuman."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Review of Vector Calculus*."

BAB = bab(
    "Tinjauan Rumpun Kalkulus Vektor: Dari Medan ke Teorema",
    "Bab ini merangkum perjalanan tujuh buku rumpun kalkulus vektor dari medan vektor sampai teorema integral.",
    "Tanpa materi baru; bab ini hanya menyusun ulang gagasan yang sudah dibangun pada Buku 22 sampai Buku 28.",
    s(
        "Alur dari medan ke operator",
        "Pembaca mampu menyusun alur, lalu menempatkan tiap operator pada buku asalnya.",
        ["Medan vektor dan visualisasinya", "Gradien, divergensi, dan curl", "Contoh satu medan sepanjang alur"],
        "Alur rumpun dimulai dari pengenalan medan, lalu naik ke operator turunan gradien, divergensi, dan curl. Setiap operator dibaca "
        "melalui tafsir sumber atau putarannya.",
        "Pertama kenali medannya, lalu tentukan operator yang dipakai, kemudian tafsirkan hasilnya, misalnya satu medan sepanjang alur.",
        "Contoh: medan ⟨x − y, x + y, 0⟩ dibaca gradiennya, divergensinya 2, dan curl-nya ⟨0, 0, 2⟩. Latihan: kerjakan alur yang sama "
        "untuk medan ⟨2x, −2y, 0⟩.",
        "Pembahasan tidak mengulang definisi operator; definisinya ada pada Buku 22 dan Buku 23.",
        "Subbab ini memakai Buku 22 Bab 5 dan Buku 23 Bab 2.",
        "Menukar tafsir divergensi dan curl sehingga sumber dan putaran tertukar.",
        S1,
    ),
    s(
        "Alur dari operator ke integral",
        "Pembaca mampu menyusun alur, lalu menempatkan tiap integral pada buku asalnya.",
        ["Integral garis medan vektor", "Integral permukaan dan integral volume", "Contoh satu medan pada tiga integral"],
        "Setelah operator, alur berlanjut ke integral garis medan vektor, integral permukaan, dan integral volume. Ketiga integral itu "
        "menjadi bahan teorema pada buku berikutnya.",
        "Pertama tentukan dimensi wilayahnya, lalu pilih integralnya, kemudian hitung, misalnya satu medan pada tiga integral.",
        "Contoh: medan ⟨−y, x, 0⟩ dihitung pada lintasan, permukaan, dan volume yang berbeda. Latihan: pilih integral untuk soal pada "
        "permukaan tertutup.",
        "Pembahasan tidak mengulang prosedur penilaian; prosedurnya ada pada Buku 24, Buku 21, dan Buku 19.",
        "Subbab ini memakai Buku 24 Bab 3 dan Buku 21 Bab 8.",
        "Memakai integral garis untuk soal fluks permukaan.",
        S2,
    ),
    s(
        "Alur dari integral ke teorema",
        "Pembaca mampu menyusun alur, lalu memilih teorema untuk satu soal baru.",
        ["Green untuk wilayah bidang", "Stokes untuk permukaan", "Gauss untuk volume"],
        "Alur berakhir pada tiga teorema integral yang menghubungkan batas dengan isinya. Pemilihan teorema mengikuti dimensi wilayah "
        "soalnya.",
        "Pertama kenali wilayahnya, lalu pilih teoremanya, kemudian hitung kedua sisinya, misalnya satu soal baru.",
        "Contoh: soal sirkulasi pada lingkaran memakai Green, soal segitiga ruang memakai Stokes, dan soal bola tertutup memakai Gauss. "
        "Latihan: pilih teorema untuk soal pada kubus tertutup.",
        "Pembahasan tidak mengulang pernyataan teorema; pernyataannya ada pada Buku 26 sampai Buku 28.",
        "Subbab ini memakai Subbab A Bab 12 dan Subbab A Buku 27 Bab 15.",
        "Memilih teorema berdasarkan bentuk medan tanpa melihat wilayahnya.",
        S3,
    ),
    s(
        "Peta keterampilan yang harus dikuasai",
        "Pembaca mampu memeriksa keterampilan, lalu menyusun daftar latihan pribadinya.",
        ["Membaca medan dan operatornya", "Memilih lintasan dan permukaan", "Memeriksa orientasi dan syarat"],
        "Peta keterampilan memuat tiga kelompok kemampuan: membaca medan, memilih wilayah hitung, dan memeriksa syarat. Ketiga "
        "kelompok itu dipakai menyusun daftar latihan pribadi.",
        "Pertama periksa penguasaan tiap kelompok, lalu catat yang masih lemah, kemudian susun latihannya, misalnya daftar pribadi.",
        "Contoh: pembaca yang sering keliru tanda perlu melatih orientasi pada Buku 26 Bab 8 dan Buku 27 Bab 2. Latihan: susun daftar "
        "latihan untuk kelompok yang paling lemah.",
        "Pembahasan tidak menyediakan penilaian otomatis; pemeriksaan dilakukan sendiri.",
        "Subbab ini memakai Subbab A sampai C dan daftar periksa Buku 28 Bab 3.",
        "Melatih kelompok yang sudah dikuasai sehingga kelompok lemah terabaikan.",
        S1,
    ),
    s(
        "Kesalahan yang paling sering berulang",
        "Pembaca mampu mengenali kesalahan berulang, lalu menyusun pencegahannya.",
        ["Orientasi terbalik", "Syarat domain yang terlewat", "Permukaan atau wilayah yang tidak lengkap"],
        "Tiga kesalahan yang paling sering berulang pada rumpun ini adalah orientasi terbalik, syarat domain yang terlewat, dan wilayah "
        "yang tidak lengkap. Pencegahan disusun sebagai daftar periksa singkat.",
        "Pertama kenali kesalahannya, lalu susun pencegahannya, kemudian terapkan pada satu soal, misalnya soal campuran.",
        "Contoh: soal pada medan kebalikan jarak sering salah karena titik singularnya terlewat. Latihan: susun pencegahan untuk soal "
        "pada wilayah berlubang.",
        "Pembahasan tidak mengulang seluruh daftar kesalahan; daftarnya ada pada Buku 26 Bab 12 dan Buku 27 Bab 12.",
        "Subbab ini memakai Subbab D dan kesalahan umum Buku 28 Bab 10.",
        "Memeriksa hasil tanpa memeriksa syarat dan orientasinya.",
        S2,
    ),
    s(
        "Jembatan ke topik lanjutan",
        "Pembaca mampu menyebut topik lanjutan, lalu menjelaskan kaitannya dengan rumpun ini.",
        ["Bentuk diferensial", "Kalkulus medan pada koordinat lengkung", "Teorema integral pada dimensi lebih tinggi"],
        "Rumpun kalkulus vektor menjadi titik tolak bagi bentuk diferensial, kalkulus pada koordinat lengkung, dan teorema integral "
        "berdimensi lebih tinggi. Ketiganya memperluas gagasan yang sudah dibangun di sini.",
        "Pertama kenali topik lanjutannya, lalu hubungkan dengan teorema yang sudah dipelajari, kemudian catat bahan yang perlu "
        "disiapkan, misalnya tiga topik tersebut.",
        "Contoh: bentuk diferensial memperumum notasi P dx + Q dy yang dipakai pada teorema Green. Latihan: jelaskan kaitan teorema "
        "Stokes dengan bentuk diferensial permukaan.",
        "Pembahasan tidak membahas topik lanjutan secara rinci; kaitannya hanya disebut sebagai arah pengembangan.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian tinjauan rumpun.",
        "Menganggap topik lanjutan terpisah sepenuhnya dari teorema yang sudah dipelajari.",
        S3,
    ),
)
