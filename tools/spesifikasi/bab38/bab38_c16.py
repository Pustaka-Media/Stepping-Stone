# -*- coding: utf-8 -*-
"""bab38_c16.py — Bab 16 Buku 38: Kesalahan Umum Kalkulus Variasi."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Common Errors*, kekeliruan lazim pada masalah variasi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan syarat batas pada masalah variasi."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), kesalahan turunan parsial."
S4 = "Paul's Online Math Notes, *Differential Equations — Boundary Value*, kesalahan penerapan syarat batas."

BAB = bab(
    "Kesalahan Umum Kalkulus Variasi",
    "Bab ini menghimpun kekeliruan yang paling sering muncul, mulai dari lupa syarat batas sampai salah memilih kasus khusus "
    "pembobot.",
    "Pembahasan dibatasi pada kekeliruan yang berkaitan dengan bab-bab sebelumnya. Kekeliruan aritmetika biasa tidak dibahas.",
    s(
        "Lupa syarat batas",
        "Pembaca mampu mengenali dan menghindari kekeliruan lupa syarat batas.",
        ["Dua ujung", "Jumlah konstanta", "Pemeriksaan"],
        "Kekeliruan lazim adalah menyelesaikan persamaan Euler-Lagrange tanpa menerapkan syarat batas. Jawabannya masih memuat "
        "dua konstanta sehingga tidak menentukan satu lintasan.",
        "Hitung jumlah konstanta jawabannya, terapkan syarat di kedua ujung, lalu periksa hasilnya.",
        "Contoh: jawaban garis lurus tanpa syarat batas masih memuat kemiringan dan potong sumbu yang belum ditentukan. Latihan: "
        "tentukan kedua konstanta untuk ujung (0, 0) dan (2, 4).",
        "Pembahasan tidak membahas masalah dengan ujung bebas; kasus terikat dipakai.",
        "Subbab ini melanjutkan penyelesaian Bab 7 dan menjadi kekeliruan pertama.",
        "Menerapkan syarat batas pada persamaan yang salah sehingga konstantanya tidak memenuhi.",
        S4,
    ),
    s(
        "Salah memilih kasus khusus",
        "Pembaca mampu menghindari kekeliruan pemilihan kasus pembobot.",
        ["Tanpa peubah bebas", "Tanpa fungsi", "Pemeriksaan syarat"],
        "Kekeliruan lazim adalah memakai identitas Beltrami pada pembobot yang masih memuat peubah bebas, atau memakai ketetapan "
        "momentum pada pembobot yang masih memuat fungsi. Keduanya memberi persamaan yang salah.",
        "Periksa kedua turunan parsialnya, cocokkan dengan syarat tiap kasus, lalu pilih jalur yang berlaku.",
        "Contoh: pembobot yang memuat peubah bebas tidak boleh memakai identitas Beltrami. Latihan: tentukan jalur untuk pembobot "
        "yang memuat fungsi dan peubah bebas.",
        "Pembahasan tidak membahas pembobot yang memenuhi satu syarat secara tersamar; bentuk eksplisit dipakai.",
        "Subbab ini melanjutkan Bab 5 dan Bab 6 serta menjadi kekeliruan kedua.",
        "Memakai kedua jalur sekaligus sehingga konstantanya berlebihan.",
        S1,
    ),
    s(
        "Kekeliruan turunan parsial",
        "Pembaca mampu menghindari kekeliruan pada turunan parsial pembobot.",
        ["Anggapan peubah tetap", "Urutan turunan", "Pemeriksaan"],
        "Saat menurunkan pembobot terhadap turunan fungsi, fungsi dan peubah bebas harus dianggap tetap. Kekeliruan pada anggapan "
        "itu membuat persamaan Euler-Lagrangenya salah.",
        "Tandai peubah yang dianggap tetap, hitung turunannya, lalu periksa dengan menurunkan ulang secara terpisah.",
        "Contoh: menurunkan pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan terhadap turunannya menghasilkan "
        "bentuk yang memuat fungsi sebagai faktor tetap. Latihan: periksa turunan itu untuk fungsi konstan.",
        "Pembahasan tidak mengulang aturan turunan parsial; pemeriksaan hasil yang dilatih.",
        "Subbab ini melanjutkan penurunan Bab 4 dan menjadi kekeliruan ketiga.",
        "Menurunkan fungsi ketika yang diturunkan adalah turunannya.",
        S3,
    ),
    s(
        "Menganggap stasioner berarti minimum",
        "Pembaca mampu menghindari kekeliruan menamai setiap titik stasioner sebagai minimum.",
        ["Syarat perlu", "Variasi kedua", "Contoh pembanding"],
        "Persamaan Euler-Lagrange hanya memberi syarat perlu sehingga jawabannya dapat berupa maksimum atau titik pelana. "
        "Penamaan minimum menuntut pemeriksaan tambahan.",
        "Periksa tanda variasi keduanya, bandingkan nilai fungsional dengan kandidat lain, lalu namai titiknya dengan tepat.",
        "Contoh: pembobot turunan kuadrat dikurangi fungsi kuadrat memberi titik stasioner yang bukan minimum. Latihan: periksa "
        "satu jawaban Bab 7 dengan daftar ini.",
        "Pembahasan tidak membahas pembuktian syarat cukup; pemeriksaan praktis dipakai.",
        "Subbab ini melanjutkan Bab 12 dan menjadi kekeliruan keempat.",
        "Menyebut titik pelana sebagai titik belok fungsional sehingga istilahnya keliru.",
        S2,
    ),
    s(
        "Mengabaikan kendala",
        "Pembaca mampu menghindari kekeliruan mengabaikan kendala integral.",
        ["Fungsional gabungan", "Pengali", "Nilai kendala"],
        "Pada masalah dengan kendala integral, menyelesaikan fungsional utamanya saja memberi jawaban yang tidak memenuhi "
        "kendalanya. Kendala harus dimasukkan melalui fungsional gabungan.",
        "Periksa apakah ada kendala, susun fungsional gabungannya, selesaikan, lalu tentukan pengalinya dari nilai kendalanya.",
        "Contoh: memaksimumkan luas tanpa kendala keliling memberi jawaban yang tidak terbatas. Latihan: periksa jawaban masalah "
        "isoperimetrik Bab 9.",
        "Pembahasan tidak membahas kendala pertaksamaan; kendala kesamaan dipakai.",
        "Subbab ini menutup Bab 16 dan menyambung ke latihan terpadu Bab 17.",
        "Menentukan pengali dari syarat batas, bukan dari nilai kendalanya.",
        S1,
    ),
)
