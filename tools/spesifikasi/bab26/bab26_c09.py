# -*- coding: utf-8 -*-
"""bab26_c09.py — Bab 9 Buku 26: Penilaian Integral Garis Rumit."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 contoh penilaian."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 contoh penerapan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Evaluating Hard Line Integrals*."

BAB = bab(
    "Penilaian Integral Garis Rumit melalui Teorema Green",
    "Bab ini menukar integral garis sulit dengan integral lipat yang lebih ringan dievaluasi.",
    "Tanpa penanganan batas yang tidak dapat diparameterisasi; contoh memakai batas yang dapat diparameterisasi.",
    s(
        "Langkah penukaran integral garis ke integral ganda",
        "Pembaca mampu menjalankan langkah, lalu memilih sisi yang lebih ringan.",
        ["Pemilihan teorema dan bentuknya", "Perhitungan selisih turunan", "Contoh segitiga (0, 0), (1, 0), (1, 2)"],
        "Penukaran dimulai dari pemilihan bentuk teorema, lalu perhitungan selisih turunan, dan diakhiri integral lipat atas wilayah. "
        "Urutan itu memastikan integrannya sudah benar sebelum wilayahnya dihitung.",
        "Pertama tentukan bentuk teoremanya, lalu hitung integrannya, kemudian integralkan atas wilayah, misalnya segitiga bersudut "
        "tiga titik.",
        "Contoh: bentuk x y dx + x² y³ dy pada segitiga (0, 0), (1, 0), (1, 2) memberi hasil 2/3. Latihan: hitung medan "
        "⟨−y, x⟩ pada segitiga yang sama.",
        "Pembahasan tidak membahas wilayah dengan batas lengkung rumit; contoh memakai segitiga dan lingkaran.",
        "Subbab ini memakai Subbab A Bab 2 dan integral lipat dua Buku 19 Bab 3.",
        "Mengintegralkan atas wilayah yang salah sehingga batasnya tertukar.",
        S1,
    ),
    s(
        "Contoh lingkaran dengan hasil sederhana",
        "Pembaca mampu menghitung integral garis rumit, lalu menyederhanakannya dengan luas.",
        ["Medan berpangkat tiga pada lingkaran", "Penyederhanaan melalui luas", "Contoh ∮y³ dx − x³ dy"],
        "Integral garis dengan komponen berpangkat tinggi pada lingkaran dapat disederhanakan menjadi hasil kali tetapan dengan luas. "
        "Penyederhanaan itu memanfaatkan selisih turunan yang tetap.",
        "Pertama hitung selisih turunannya, lalu kalikan dengan luas wilayahnya, kemudian periksa orientasinya, misalnya "
        "∮y³ dx − x³ dy.",
        "Contoh: ∮y³ dx − x³ dy pada lingkaran berjari-jari 2 bernilai −24π. Latihan: hitung pada lingkaran berjari-jari 1.",
        "Pembahasan tidak membahas komponen berpangkat dengan selisih tidak tetap; bentuk itu dipecah per suku.",
        "Subbab ini memakai Subbab A dan luas lingkaran Buku 21 Bab 1.",
        "Menghilangkan tanda negatif pada hasil yang berasal dari orientasi negatif.",
        S2,
    ),
    s(
        "Contoh dengan wilayah bersegmen dan lengkung",
        "Pembaca mampu memecah wilayah, lalu menghitung integral lipatnya.",
        ["Wilayah campuran segmen dan busur", "Pemecahan urutan integrasi", "Contoh setengah cakram"],
        "Wilayah campuran dipecah menurut urutan integrasi yang paling ringan. Pemecahan itu menentukan batas integral lipatnya.",
        "Pertama gambar wilayahnya, lalu pilih urutan integrasinya, kemudian susun batasnya, misalnya setengah cakram.",
        "Contoh: setengah cakram satuan di atas sumbu x diintegralkan dengan batas y dari 0 sampai akar. Latihan: hitung integral "
        "lipat x atas wilayah itu.",
        "Pembahasan tidak membahas wilayah dengan batas berbentuk akar rumit; contoh dibatasi bentuk baku.",
        "Subbab ini memakai Subbab A dan urutan integrasi Buku 19 Bab 4.",
        "Memilih urutan integrasi yang memerlukan pemecahan lebih banyak.",
        S3,
    ),
    s(
        "Contoh dengan medan yang integrannya nol",
        "Pembaca mampu mengenali integrannya, lalu menyimpulkan hasilnya tanpa menghitung.",
        ["Selisih turunan nol", "Hasil nol pada semua lintasan tertutup", "Contoh medan konservatif"],
        "Bila selisih turunannya nol di seluruh wilayah, integral garis tertutupnya nol. Pengenalan itu menghemat perhitungan "
        "sepenuhnya.",
        "Pertama hitung selisih turunannya, lalu periksa hasilnya nol, kemudian simpulkan hasil integralnya, misalnya medan "
        "konservatif.",
        "Contoh: medan ⟨2x, 2y⟩ memberi selisih nol sehingga integral tertutupnya nol. Latihan: periksa medan ⟨y², 2x y⟩.",
        "Pembahasan tidak membahas wilayah berlubang dengan selisih nol; bentuk itu ada pada Bab 6.",
        "Subbab ini memakai Subbab A dan sifat konservatif Buku 25 Bab 1.",
        "Menghitung integral panjang padahal selisih turunannya sudah nol.",
        S1,
    ),
    s(
        "Kasus batas: penukaran yang menambah pekerjaan",
        "Pembaca mampu menilai beban, lalu mempertahankan integral garis langsung.",
        ["Integral lipat yang lebih sulit", "Pemilihan sisi berdasarkan beban", "Contoh medan sederhana pada batas rumit"],
        "Penukaran ke integral lipat tidak selalu meringankan, terutama bila wilayahnya sulit diintegralkan. Pada kasus seperti itu "
        "integral garis langsung lebih cepat.",
        "Pertama nilai kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya medan sederhana pada batas rumit.",
        "Contoh: medan tetap pada batas berlekuk lebih cepat dihitung langsung karena integrannya sederhana. Latihan: pilih sisi untuk "
        "medan ⟨1, 0⟩ pada batas huruf L.",
        "Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk aljabar.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian penilaian.",
        "Menukar ke integral lipat tanpa menilai kesulitan wilayahnya.",
        S2,
    ),
)
