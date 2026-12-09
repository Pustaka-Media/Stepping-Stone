# -*- coding: utf-8 -*-
"""bab27_c04.py — Bab 4 Buku 27: Syarat Kewajiban dan Orientasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 syarat teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 syarat berlaku."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Hypotheses of Stokes*."

BAB = bab(
    "Syarat Kewajiban dan Orientasi Tangan Kanan",
    "Bab ini merangkum syarat kontinuitas medan dan kecocokan orientasi agar teorema sah.",
    "Tanpa pembahasan syarat pada permukaan dengan singularitas ganda; bentuk itu di luar cakupan.",
    s(
        "Kontinuitas medan dan turunannya",
        "Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema bila gagal.",
        ["Komponen medan yang halus", "Turunan parsial yang kontinu", "Contoh medan bersuku 1/x"],
        "Teorema Stokes menuntut komponen medan beserta turunannya kontinu pada permukaan dan batasnya. Pelanggaran syarat itu "
        "membuat hasil teorema tidak dapat dijamin.",
        "Pertama periksa komponennya, lalu turunannya, kemudian putuskan pemakaian teorema, misalnya medan bersuku 1/x.",
        "Contoh: medan ⟨1/x, 0, 0⟩ tidak memenuhi syarat pada permukaan yang memuat x = 0. Latihan: periksa medan ⟨0, 1/y, 0⟩ pada "
        "cakram satuan.",
        "Pembahasan tidak membahas integral tak wajar permukaan; contoh memakai permukaan yang menghindari singularitas.",
        "Subbab ini memakai Subbab A Bab 3 dan kontinuitas Buku 09 Bab 1.",
        "Menerapkan teorema pada permukaan yang memuat titik singular medan.",
        S1,
    ),
    s(
        "Permukaan berorientasi dan halus sepotong-sepotong",
        "Pembaca mampu memeriksa kehalusan, lalu memecah permukaan bila perlu.",
        ["Permukaan halus sepotong-sepotong", "Normal yang berubah terus menerus", "Contoh kubus dan bidang terlipat"],
        "Teorema berlaku pada permukaan berorientasi yang halus sepotong-sepotong. Permukaan dengan lipatan dipecah pada garis "
        "lipatannya.",
        "Pertama periksa kehalusannya, lalu pecah pada lipatannya, kemudian tentukan normal tiap bagian, misalnya bidang terlipat.",
        "Contoh: atap berbentuk dua bidang miring dipecah pada garis pertemuan keduanya. Latihan: pecah permukaan berbentuk huruf V.",
        "Pembahasan tidak membahas permukaan dengan tak berhingga lipatan; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Memakai satu normal untuk permukaan yang terlipat.",
        S2,
    ),
    s(
        "Kecocokan orientasi kedua sisi",
        "Pembaca mampu memeriksa kecocokan, lalu menyesuaikan tandanya.",
        ["Normal dan arah batas yang serasi", "Gejala tanda berlawanan", "Contoh cakram dua normal"],
        "Kedua sisi teorema hanya dapat disamakan bila orientasi normal dan arah batasnya serasi menurut aturan tangan kanan. "
        "Ketidakcocokan itu terlihat sebagai selisih tanda.",
        "Pertama periksa normalnya, lalu arah batasnya, kemudian sesuaikan tandanya, misalnya cakram dua normal.",
        "Contoh: hasil 2π pada sisi garis dan −2π pada sisi permukaan menandakan orientasi yang tidak serasi. Latihan: perbaiki hasil "
        "−6 pada medan putar tegar.",
        "Pembahasan tidak membahas penyesuaian untuk permukaan berbatas ganda; bentuk itu dipecah lebih dulu.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab C Bab 3.",
        "Membalik tanda salah satu sisi tanpa memeriksa orientasinya.",
        S3,
    ),
    s(
        "Daftar periksa sebelum memakai teorema",
        "Pembaca mampu menyusun daftar, lalu menjalankannya pada satu soal.",
        ["Syarat medan, permukaan, batas, orientasi", "Urutan pemeriksaan", "Contoh soal lengkap"],
        "Daftar periksa memuat empat butir: kontinuitas medan, kehalusan permukaan, kecocokan batas, dan kecocokan orientasi. "
        "Keempatnya diperiksa sebelum teorema dipakai.",
        "Pertama periksa medannya, lalu permukaannya, kemudian batas dan orientasinya, misalnya soal lengkap.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memenuhi keempat butir sehingga teorema langsung dipakai. Latihan: periksa medan "
        "⟨z, 0, 0⟩ pada permukaan setengah bola.",
        "Pembahasan tidak membahas pemeriksaan otomatis; daftar dijalankan manual.",
        "Subbab ini memakai Subbab A sampai C dan Subbab B Bab 2.",
        "Melewati pemeriksaan kehalusan permukaan sehingga lipatan terabaikan.",
        S1,
    ),
    s(
        "Kasus batas: permukaan yang tidak dapat diorientasikan",
        "Pembaca mampu mengenali permukaan bermasalah, lalu memilih permukaan lain.",
        ["Permukaan satu sisi", "Kegagalan menetapkan normal", "Contoh pita puntir"],
        "Sebagian permukaan tidak dapat diberi orientasi dua sisi sehingga teorema tidak dapat dipakai. Permukaan pengganti dengan "
        "batas sama dipilih agar teorema tetap berlaku.",
        "Pertama periksa orientabilitas permukaannya, lalu pilih permukaan pengganti, kemudian hitung, misalnya pita puntir.",
        "Contoh: pita puntir tidak dapat diorientasikan sehingga diganti cakram dengan batas yang sama. Latihan: pilih pengganti untuk "
        "permukaan berbentuk tabung terbuka.",
        "Pembahasan tidak membahas bukti ketidakorientasian; contoh memakai pita puntir sebagai kasus baku.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian syarat.",
        "Memaksakan orientasi pada permukaan satu sisi.",
        S2,
    ),
)
