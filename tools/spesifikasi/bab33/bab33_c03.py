# -*- coding: utf-8 -*-
"""bab33_c03.py — Bab 3 Buku 33: Pendekatan Akar Persamaan: Metode Newton-Raphson."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 metode Newton untuk hampiran akar."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode Newton dan syarat konvergensinya."
S3 = "Paul's Online Math Notes, *Calculus I — Newton's Method*, contoh iterasi dan peringatan turunan nol."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh Newton pada akar kuadrat dan akar pangkat tiga."

BAB = bab(
    "Pendekatan Akar Persamaan: Metode Newton-Raphson",
    "Bab ini memperkenalkan metode Newton-Raphson yang memakai garis singgung di satu tebakan untuk menaksir akar, "
    "beserta syarat agar iterasinya berhasil.",
    "Bab ini membahas mekanisme dan syarat keberhasilan, bukan analisis kecepatan yang formal. Perbandingan kecepatan "
    "dengan metode sekan ada pada Bab 5.",
    s(
        "Gagasan garis singgung",
        "Pembaca mampu menjelaskan bagaimana garis singgung di satu titik menaksir akar fungsi.",
        ["Tebakan tunggal", "Garis singgung di titik itu", "Titik potong dengan sumbu x"],
        "Metode Newton memakai garis singgung di tebakan awal. Titik potong garis itu dengan sumbu x menjadi tebakan "
        "berikutnya, dan proses diulang sampai konvergen.",
        "Tentukan tebakan, hitung nilai dan turunan fungsinya, susun garis singgungnya, lalu cari titik potong dengan "
        "sumbu x.",
        "Contoh: untuk x² − 2 dengan tebakan 1 diperoleh 1,5 lalu 1,4167. Latihan: lanjutkan satu langkah lagi dan "
        "bandingkan dengan √2 = 1,41421356.",
        "Pembahasan tidak menuntut penurunan rumus secara formal; rumus disusun dari persamaan garis singgung.",
        "Subbab ini melanjutkan metode sekan Bab 2 dan menjadi dasar Subbab B.",
        "Memakai garis potong padahal metode Newton menuntut garis singgung.",
        S2,
    ),
    s(
        "Rumus iterasi Newton",
        "Pembaca mampu memakai rumus iterasi Newton secara berurutan.",
        ["Rumus x − f(x)/f'(x)", "Syarat turunan bukan nol", "Perbaruan tebakan"],
        "Rumus Newton menyatakan tebakan baru sama dengan tebakan lama dikurangi nilai fungsi dibagi turunannya. Rumus ini "
        "hanya sah bila turunannya tidak nol di titik itu.",
        "Hitung nilai fungsi dan turunannya, bagi, kurangkan dari tebakan, lalu ulangi dengan tebakan baru.",
        "Contoh: untuk x² − 2 dari tebakan 1 diperoleh 1,5; 1,41667; 1,4142157. Latihan: hitung dua langkah dari tebakan "
        "2.",
        "Pembahasan tidak menuntut penyederhanaan aljabar rumus; perhitungan desimal empat angka dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku metode Newton.",
        "Membagi dengan turunan yang bernilai nol sehingga iterasinya meloncat tak terdefinisi.",
        S1,
    ),
    s(
        "Konvergensi cepat pada akar sederhana",
        "Pembaca mampu menunjukkan bahwa iterasinya cepat menyusutkan galat pada akar sederhana.",
        ["Galat kuadratik", "Jumlah angka yang berlipat", "Perbandingan dengan sekan"],
        "Pada akar sederhana, metode Newton memperkecil galat dengan orde kuadratik, sehingga jumlah angka benar kira-kira "
        "berlipat setiap langkah. Metode sekan lebih lambat karena memakai dua tebakan.",
        "Catat galat tiap langkah, periksa perbandingan galat berurutan, lalu simpulkan kecepatannya.",
        "Contoh: galat 0,0858 lalu 0,00245 lalu 0,0000021 lalu 3,4·10⁻¹² menunjukkan angka benar berlipat tiap langkah. Latihan: catat galat dua "
        "langkah berikutnya.",
        "Pembahasan tidak membuktikan orde kuadratik secara formal; penyusutan galat ditunjukkan lewat tabel.",
        "Subbab ini melanjutkan Subbab B dan menjadi bahan pembanding pada Bab 5.",
        "Menyimpulkan kecepatan dari dua langkah saja tanpa memeriksa penyusutan galatnya.",
        S4,
    ),
    s(
        "Kegagalan metode Newton",
        "Pembaca mampu mengenali situasi yang membuat metode Newton gagal atau melenceng.",
        ["Turunan nol", "Tebakan jauh dari akar", "Siklus berulang"],
        "Metode Newton gagal bila turunannya nol di tebakan, dan dapat melenceng bila tebakannya jauh dari akar atau bila "
        "iterasinya masuk siklus. Pemilihan tebakan awal karenanya menentukan.",
        "Periksa turunan di tebakan, periksa tanda fungsi di sekitar akar, lalu pilih tebakan yang aman sebelum iterasi.",
        "Contoh: untuk f(x) = x³ − 2x + 2 dengan tebakan 0 diperoleh turunan −2 lalu iterasi berayun tanpa konvergen. "
        "Latihan: pilih tebakan lain dan jalankan dua langkah.",
        "Pembahasan tidak membahas teori siklus secara formal; gejalanya ditunjukkan lewat contoh.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan penting bab ini.",
        "Mengulang iterasi dengan tebakan yang sama setelah turunannya nol.",
        S3,
    ),
    s(
        "Menerapkan Newton pada persamaan campuran",
        "Pembaca mampu menerapkan metode Newton pada persamaan yang memuat eksponen dan trigonometri.",
        ["Penulisan f(x) = 0", "Turunan yang mudah dihitung", "Pemilihan tebakan"],
        "Persamaan campuran diselesaikan setelah ditulis sebagai f(x) = 0. Turunan fungsinya dihitung sekali di awal dan "
        "dipakai berulang pada setiap langkah.",
        "Tulis f(x), hitung turunannya, pilih tebakan, lalu jalankan iterasi sampai kriteria penghentian terpenuhi.",
        "Contoh: untuk x = cos x dipakai f(x) = x − cos x dan f'(x) = 1 + sin x, memberi 0,7504 lalu 0,73911. Latihan: "
        "lanjutkan satu langkah.",
        "Pembahasan tidak menuntut turunan orde tinggi; hanya turunan pertama yang dipakai.",
        "Subbab ini menutup Bab 3 dan menyambung ke metode titik tetap Bab 4.",
        "Menghitung turunan ulang dengan rumus yang salah pada langkah berikutnya.",
        S2,
    ),
)
