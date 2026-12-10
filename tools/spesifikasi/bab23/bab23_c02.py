# -*- coding: utf-8 -*-
"""bab23_c02.py — Bab 2 Buku 23: Divergensi Definisi dan Perhitungan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 divergensi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Divergence*."

BAB = bab(
    "Divergensi: Definisi dan Perhitungan",
    "Bab ini mendefinisikan divergensi sebagai operator diferensial ∇· pada koordinat Kartesius, bukan perkalian dengan nilai "
    "gradien suatu fungsi, dan melatih perhitungannya pada komponen medan.",
    "Tanpa bentuk divergensi pada koordinat lengkung; bentuk kutub dibahas sebagai pengantar pada Bab 12.",
    s(
        "Definisi divergensi melalui operator nabla",
        "Pembaca mampu menuliskan definisi divergensi, lalu membedakannya dari hasil kali titik biasa.",
        ["div F = ∇·F", "Jumlah turunan komponen searah", "Contoh F = ⟨x, y, z⟩"],
        "Divergensi medan F = ⟨P, Q, R⟩ adalah jumlah P_x + Q_y + R_z. Operator nabla bekerja sebagai turunan, bukan sebagai "
        "vektor yang dikalikan biasa.",
        "Pertama turunkan P terhadap x, lalu Q terhadap y, kemudian R terhadap z, dan jumlahkan ketiganya, misalnya "
        "F = ⟨x, y, z⟩.",
        "Contoh: F = ⟨x, y, z⟩ berdivergensi 1 + 1 + 1 = 3. Latihan: hitung divergensi F = ⟨x², y², z²⟩.",
        "Pembahasan tidak membahas definisi divergensi melalui limit fluks; definisi operator dipakai sebagai titik tolak.",
        "Subbab ini memakai turunan komponen Bab 1 dan operator nabla Buku 22 Bab 12.",
        "Menjumlahkan komponen medan tanpa menurunkannya, sehingga hasilnya bukan divergensi.",
        S1,
    ),
    s(
        "Perhitungan pada medan dua dimensi",
        "Pembaca mampu menghitung divergensi medan bidang, lalu menjelaskan komponen ketiga yang tidak ada.",
        ["div F = P_x + Q_y pada bidang", "Komponen R yang tidak muncul", "Contoh F = ⟨x², y⟩"],
        "Pada medan bidang, divergensi hanya memuat dua suku karena komponen ketiganya nol dan tidak bergantung z. Bentuk itu "
        "sering dipakai pada aliran lapisan tipis.",
        "Pertama turunkan P terhadap x, lalu Q terhadap y, kemudian jumlahkan tanpa suku ketiga, misalnya F = ⟨x², y⟩.",
        "Contoh: F = ⟨x², y⟩ berdivergensi 2x + 1. Latihan: hitung divergensi F = ⟨x y, x − y⟩.",
        "Pembahasan tidak membahas aliran tiga dimensi yang diproyeksikan; medan bidang dipakai apa adanya.",
        "Subbab ini memakai Subbab A dan medan bidang Buku 22 Bab 11.",
        "Menambahkan turunan komponen ketiga meskipun medannya hanya dua dimensi.",
        S2,
    ),
    s(
        "Divergensi pada medan ruang dengan suku campuran",
        "Pembaca mampu menghitung divergensi medan ruang, lalu memeriksa hasilnya pada satu titik.",
        ["Suku turunan yang berbeda peubah", "Pemeriksaan pada satu titik", "Contoh F = ⟨x y z, y² z, z³⟩"],
        "Pada medan ruang, setiap komponen diturunkan terhadap peubah yang sesuai dengan posisinya. Pemeriksaan pada satu titik "
        "memastikan turunannya tidak tertukar.",
        "Pertama turunkan tiap komponen terhadap peubah posisinya, lalu jumlahkan, kemudian periksa pada satu titik, misalnya "
        "F = ⟨x y z, y² z, z³⟩.",
        "Contoh: F = ⟨x y z, y² z, z³⟩ berdivergensi y z + 2y z + 3z², yang pada (1, 2, 1) bernilai 2 + 4 + 3 = 9. Latihan: hitung "
        "divergensi di titik (0, 1, 2).",
        "Pembahasan tidak membahas medan dengan komponen trigonometri; contoh memakai komponen polinomial.",
        "Subbab ini memakai Subbab A dan tabel turunan Bab 1.",
        "Menurunkan komponen P terhadap y, padahal seharusnya terhadap x.",
        S3,
    ),
    s(
        "Divergensi sebagai medan skalar",
        "Pembaca mampu menafsirkan divergensi sebagai fungsi skalar, lalu menghitungnya di beberapa titik.",
        ["Hasil berupa fungsi skalar", "Nilai berbeda di titik berbeda", "Contoh F = ⟨x², y², 0⟩"],
        "Divergensi menghasilkan fungsi skalar yang nilainya dapat berbeda di setiap titik. Karena itu divergensi disebut juga "
        "medan skalar turunan dari medan vektor.",
        "Pertama hitung rumus umumnya, lalu evaluasi di dua titik, kemudian bandingkan nilainya, misalnya F = ⟨x², y², 0⟩.",
        "Contoh: F = ⟨x², y², 0⟩ berdivergensi 2x + 2y yang bernilai 4 di (1, 1) dan 0 di (1, −1). Latihan: hitung nilainya di "
        "(2, 3).",
        "Pembahasan tidak membahas medan divergensi sebagai medan vektor; hasilnya selalu skalar.",
        "Subbab ini memakai Subbab A sampai C dan komponen skalar Buku 22 Bab 5.",
        "Menuliskan hasil divergensi sebagai vektor, sehingga operasi berikutnya salah.",
        S1,
    ),
    s(
        "Kasus batas: divergensi nol di seluruh medan",
        "Pembaca mampu mengenali medan berdivergensi nol, lalu menyebutkan contohnya.",
        ["Syarat jumlah turunan nol", "Contoh medan tak termampatkan", "Contoh F = ⟨−y, x, 0⟩"],
        "Medan berdivergensi nol memiliki jumlah turunan komponennya nol di seluruh titik. Medan seperti itu disebut tak "
        "termampatkan dan menjadi contoh penting pada aliran fluida.",
        "Pertama hitung divergensinya, lalu periksa hasilnya nol, kemudian tafsirkan sifat tak termampatkannya, misalnya "
        "F = ⟨−y, x, 0⟩.",
        "Contoh: F = ⟨−y, x, 0⟩ berdivergensi 0 + 0 + 0 = 0 sehingga tak termampatkan. Latihan: periksa F = ⟨−y, x, z⟩.",
        "Pembahasan tidak membahas bukti fisis tak termampatkan; sifat itu hanya dibaca dari nilai divergensinya.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian definisi divergensi.",
        "Menyimpulkan medan tak termampatkan hanya karena satu suku turunannya nol.",
        S2,
    ),
)
