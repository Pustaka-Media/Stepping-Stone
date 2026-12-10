# -*- coding: utf-8 -*-
"""bab28_c03.py — Bab 3 Buku 28: Syarat Kewajiban."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 syarat teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 syarat berlaku."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Hypotheses of the Divergence Theorem*."

BAB = bab(
    "Syarat Kewajiban: Permukaan Tertutup dan Normal Keluar",
    "Bab ini menetapkan syarat tertutupnya permukaan dan konsistensi normal mengarah keluar.",
    "Tanpa pembahasan permukaan tertutup yang berpotongan sendiri; bentuk itu dikecualikan.",
    s(
        "Permukaan tertutup tanpa lubang",
        "Pembaca mampu memeriksa ketertutupan, lalu menentukan kelayakan teorema.",
        ["Permukaan tertutup penuh", "Lubang yang membatalkan ketertutupan", "Contoh bola dan tabung"],
        "Teorema Gauss menuntut permukaan yang tertutup penuh tanpa lubang sehingga volumenya terkurung. Permukaan berlubang tidak "
        "memenuhi syarat itu.",
        "Pertama periksa ketertutupannya, lalu cari lubangnya, kemudian putuskan kelayakan teorema, misalnya bola dan tabung.",
        "Contoh: bola tertutup memenuhi syarat, sedangkan tabung tanpa penutup atas tidak. Latihan: periksa permukaan kubus tanpa satu "
        "sisi.",
        "Pembahasan tidak membahas penambahan penutup pada permukaan berlubang; bentuknya ada pada Bab 6.",
        "Subbab ini memakai Subbab A Bab 1 dan Subbab E Bab 1.",
        "Menerapkan teorema pada permukaan yang masih berlubang.",
        S1,
    ),
    s(
        "Normal keluar yang konsisten",
        "Pembaca mampu memeriksa arah normal, lalu menyesuaikan tanda hasilnya.",
        ["Normal selalu mengarah keluar", "Gejala tanda berlawanan", "Contoh bola dua normal"],
        "Normal pada permukaan tertutup harus mengarah keluar di seluruh titiknya. Normal yang sebagian mengarah ke dalam membalik tanda "
        "sumbangan bagian itu.",
        "Pertama periksa arah normalnya, lalu sesuaikan bagian yang terbalik, kemudian hitung fluksnya, misalnya bola dua normal.",
        "Contoh: normal ke dalam pada bola membalik tanda fluks menjadi negatif. Latihan: perbaiki hasil fluks pada kubus dengan satu "
        "sisi berbalik.",
        "Pembahasan tidak membahas permukaan dengan normal tak terdefinisi; bentuk itu dikecualikan.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 2.",
        "Memakai normal ke dalam pada seluruh permukaan tanpa membalik tanda hasilnya.",
        S2,
    ),
    s(
        "Kontinuitas medan di dalam volume",
        "Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema bila gagal.",
        ["Komponen medan yang halus", "Turunan parsial yang kontinu", "Contoh medan bersuku 1/x"],
        "Medan harus halus beserta turunannya di seluruh volume dan pada batasnya. Pelanggaran syarat itu membuat hasil teorema tidak "
        "dapat dijamin.",
        "Pertama periksa komponennya, lalu turunannya, kemudian putuskan pemakaian teorema, misalnya medan bersuku 1/x.",
        "Contoh: medan ⟨1/x, 0, 0⟩ tidak memenuhi syarat pada kubus yang memuat x = 0. Latihan: periksa medan ⟨0, 1/y, 0⟩ pada kubus "
        "satuan.",
        "Pembahasan tidak membahas integral tak wajar volume; contoh memakai volume yang menghindari singularitas.",
        "Subbab ini memakai Subbab A dan kontinuitas Buku 09 Bab 1.",
        "Menerapkan teorema pada volume yang memuat titik singular medan.",
        S3,
    ),
    s(
        "Daftar periksa sebelum memakai teorema",
        "Pembaca mampu menyusun daftar, lalu menjalankannya pada satu soal.",
        ["Syarat medan, ketertutupan, normal, orientasi", "Urutan pemeriksaan", "Contoh soal lengkap"],
        "Daftar periksa memuat empat butir: kontinuitas medan, ketertutupan permukaan, arah normal, dan konsistensi orientasinya. "
        "Keempatnya diperiksa sebelum teorema dipakai.",
        "Pertama periksa medannya, lalu permukaannya, kemudian normalnya, misalnya soal lengkap.",
        "Contoh: medan ⟨x, y, z⟩ pada bola tertutup memenuhi keempat butir sehingga teorema langsung dipakai. Latihan: periksa medan "
        "⟨z, 0, 0⟩ pada kubus tertutup.",
        "Pembahasan tidak membahas pemeriksaan otomatis; daftar dijalankan manual.",
        "Subbab ini memakai Subbab A sampai C dan Subbab B Bab 2.",
        "Melewati pemeriksaan ketertutupan sehingga permukaan terbuka dipakai.",
        S1,
    ),
    s(
        "Kasus batas: volume dengan batas berimpit",
        "Pembaca mampu memisahkan bagian berimpit, lalu menghitung fluksnya.",
        ["Bagian batas yang berimpit", "Pemusnahan fluks berimpit", "Contoh lempeng berlapis"],
        "Volume dengan bagian batas yang berimpit memiliki fluks yang saling meniadakan pada bagian itu. Pemisahan bagian berimpit "
        "memperlihatkan hasil akhirnya.",
        "Pertama tandai bagian berimpitnya, lalu hitung fluks tiap bagian, kemudian jumlahkan hasilnya, misalnya lempeng berlapis.",
        "Contoh: dua lempeng yang berimpit saling meniadakan fluks pada bidang pertemuannya. Latihan: periksa tiga lempeng berlapis.",
        "Pembahasan tidak membahas volume dengan banyak bidang berimpit; contoh dibatasi tiga lempeng.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian syarat.",
        "Menjumlahkan fluks bagian berimpit dua kali searah.",
        S2,
    ),
)
