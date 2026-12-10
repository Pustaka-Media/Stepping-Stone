# -*- coding: utf-8 -*-
"""bab38_c05.py — Bab 5 Buku 38: Kasus F Tanpa x: Identitas Beltrami F − y′F_y′ = C."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Beltrami Identity*, penurunan identitas untuk pembobot tanpa x."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pembobot tanpa peubah bebas."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial campuran."
S4 = "Paul's Online Math Notes, *Calculus — Partial Derivatives*, aturan turunan berantai pada dua peubah."

BAB = bab(
    "Kasus F Tanpa x: Identitas Beltrami F − y′F_y′ = C",
    "Bab ini menurunkan identitas Beltrami dari persamaan Euler-Lagrange ketika pembobotnya tidak memuat peubah bebas secara "
    "eksplisit, lalu memakainya untuk menurunkan orde persamaan.",
    "Pembahasan dibatasi pada pembobot yang tidak memuat peubah bebas. Kasus pembobot tanpa fungsi (koordinat siklik) dibahas "
    "pada Bab 6.",
    s(
        "Syarat pembobot tanpa peubah bebas",
        "Pembaca mampu memeriksa apakah suatu pembobot memenuhi syarat tanpa peubah bebas.",
        ["Ketergantungan eksplisit", "Pembobot tetap", "Pemeriksaan bentuk"],
        "Syaratnya adalah turunan parsial pembobot terhadap peubah bebas sama dengan nol. Pembobot masih boleh bergantung pada "
        "peubah bebas melalui fungsi dan turunannya, tetapi tidak secara eksplisit.",
        "Periksa bentuk pembobotnya, cari ketergantungan eksplisit pada peubah bebas, lalu tetapkan apakah syaratnya terpenuhi.",
        "Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan tidak memuat peubah bebas secara eksplisit. "
        "Latihan: periksa pembobot fungsi ditambah peubah bebas.",
        "Pembahasan tidak membahas pembobot yang memuat peubah bebas secara tersamar; bentuk eksplisit yang diperiksa.",
        "Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi syarat utama bab.",
        "Menganggap pembobot yang memuat fungsi otomatis memuat peubah bebas secara eksplisit.",
        S1,
    ),
    s(
        "Menurunkan identitas Beltrami",
        "Pembaca mampu menurunkan identitas Beltrami dari persamaan Euler-Lagrange.",
        ["Turunan total", "Aturan rantai", "Suku yang saling meniadakan"],
        "Penurunan dimulai dengan menurunkan hasil kali antara turunan fungsi dan turunan parsial pembobot terhadap turunannya. "
        "Dengan menggunakan persamaan Euler-Lagrange, sebagian suku saling meniadakan sehingga tersisa turunan dari selisih "
        "pembobot dan hasil kalinya.",
        "Turunkan hasil kalinya dengan aturan rantai, gunakan persamaan Euler-Lagrange, lalu sederhanakan sampai tersisa satu "
        "turunan total.",
        "Contoh: penurunan itu menghasilkan turunan dari pembobot dikurangi hasil kali turunan fungsi dengan turunan parsialnya "
        "sama dengan nol. Latihan: ulangi penurunan itu untuk pembobot yang bergantung pada peubah bebas.",
        "Pembahasan tidak membahas penurunan dengan notasi yang lebih umum; bentuk eksplisit dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti penurunan.",
        "Menurunkan hasil kalinya tanpa memakai persamaan Euler-Lagrange sehingga sukunya tidak meniadakan.",
        S2,
    ),
    s(
        "Memakai identitas untuk menurunkan orde",
        "Pembaca mampu memakai identitas Beltrami untuk menurunkan orde persamaan.",
        ["Orde satu", "Pemisahan peubah", "Penyelesaian"],
        "Identitas Beltrami memberi persamaan orde satu karena tidak memuat turunan kedua fungsi. Persamaan itu biasanya dapat "
        "diselesaikan dengan pemisahan peubah.",
        "Tulis identitasnya, susun sebagai persamaan orde satu, pisahkan peubahnya, lalu integrasikan.",
        "Contoh: pada pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan, identitasnya memberi turunan fungsi "
        "berupa akar dari kuadrat fungsi dibagi konstanta kuadrat dikurangi satu. Latihan: selesaikan untuk fungsi berbentuk "
        "kosinus hiperbolik.",
        "Pembahasan tidak membahas kasus yang tidak dapat dipisah; bentuk terpisah dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi kegunaan utama identitas.",
        "Lupa bahwa konstanta pada identitas ditentukan oleh satu titik pada kurva, bukan oleh syarat batas keduanya.",
        S3,
    ),
    s(
        "Contoh kurva rantai",
        "Pembaca mampu menyelesaikan contoh kurva rantai dengan identitas Beltrami.",
        ["Bentuk kosinus hiperbolik", "Konstanta dari titik terendah", "Panjang busur"],
        "Contoh kurva rantai menuntut pencarian bentuk tali yang panjangnya tetap dan titik beratnya paling rendah. Penyelesaiannya "
        "berbentuk kosinus hiperbolik dengan konstanta yang ditentukan titik terendahnya.",
        "Tulis pembobotnya, gunakan identitas Beltrami, integrasikan, lalu tentukan konstantanya dari titik terendah.",
        "Contoh: kurva kosinus hiperbolik dengan parameter satu memiliki nilai 1,5431 di x = 1 dan panjang busur 2,3504 pada "
        "selang simetris. Latihan: hitung nilai fungsi itu di x = 0.",
        "Pembahasan tidak membahas penurunan syarat panjang tetap; bentuk kurvanya yang dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi contoh klasik.",
        "Menentukan konstanta dari kedua ujung sekaligus sehingga nilainya bertentangan.",
        S4,
    ),
    s(
        "Batas penggunaan identitas",
        "Pembaca mampu menyebutkan batas penggunaan identitas Beltrami.",
        ["Hanya tanpa peubah bebas", "Syarat perlu", "Pemeriksaan tambahan"],
        "Identitas Beltrami hanya berlaku bila pembobot tidak memuat peubah bebas secara eksplisit, dan tetap hanya merupakan "
        "syarat perlu. Jawaban yang diperoleh masih perlu diperiksa terhadap syarat batas dan nilai fungsionalnya.",
        "Periksa syaratnya, gunakan identitasnya, lalu periksa jawabannya terhadap syarat batas dan nilai fungsionalnya.",
        "Contoh: memakai identitas pada pembobot yang memuat peubah bebas memberi persamaan yang salah. Latihan: periksa apakah "
        "pembobot fungsi ditambah kuadrat peubah bebas memenuhi syaratnya.",
        "Pembahasan tidak membahas perluasan identitas ke kasus lain; batasnya yang ditandai.",
        "Subbab ini menutup Bab 5 dan menyambung ke koordinat siklik Bab 6.",
        "Memakai identitas pada semua pembobot tanpa memeriksa syaratnya.",
        S1,
    ),
)
