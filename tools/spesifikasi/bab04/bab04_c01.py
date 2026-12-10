# -*- coding: utf-8 -*-
"""bab04_c01.py — Bab 1 Buku 04: Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat."""

from _umum import bab, s

BAB = bab(
    "Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat",
    "Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai "
    "kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran. "
    "Pembaca dilatih menyusun hasil bagi itu, mengambil limitnya pada satu titik, lalu memperluasnya "
    "menjadi fungsi turunan yang berlaku untuk banyak titik.",
    s(
        "Kemiringan garis sekan dan hasil bagi beda hingga",
        "Pembaca mampu menyusun hasil bagi beda hingga sebuah fungsi pada dua titik, lalu membacanya sebagai "
        "kemiringan garis sekan.",
        [
            "Bentuk hasil bagi (f(x + h) − f(x))/h",
            "Pembacaan hasil bagi sebagai kemiringan garis yang menghubungkan dua titik",
            "Contoh f(x) = x² yang memberi hasil bagi 2x + h",
        ],
        "Garis sekan adalah garis yang menghubungkan dua titik pada kurva. Kemiringannya disebut hasil bagi "
        "beda hingga, yaitu selisih nilai fungsi dibagi selisih masukannya.",
        "Pertama pilih titik x dan tambahan h, lalu susun selisih nilai fungsinya, kemudian bagi dengan h, "
        "misalnya f(x) = x² memberi ((x + h)² − x²)/h = 2x + h.",
        "Contoh: pada f(x) = x² dengan x = 1 dan h = 0,1 hasil baginya 2,1, yaitu kemiringan garis yang "
        "menghubungkan (1, 1) dan (1,1; 1,21). Latihan: susun hasil bagi beda hingga f(x) = x³ pada x = 2.",
        "Pembahasan memakai hasil bagi ini sebagai titik tolak; penyederhanaan bentuk aljabarnya sudah "
        "dibahas pada Buku 01 Bab 23 dan tidak diulang.",
        "Subbab ini memakai bentuk aljabar Buku 01 Bab 7 dan menjadi dasar Subbab B sampai E.",
        "Menghitung selisih nilai fungsi tetapi lupa membaginya dengan h, sehingga hasilnya bukan kemiringan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 kemiringan "
        "garis sekan.",
    ),
    s(
        "Definisi turunan pada satu titik sebagai limit hasil bagi",
        "Pembaca mampu mengambil limit hasil bagi beda hingga, lalu menyatakan hasilnya sebagai turunan pada "
        "satu titik beserta notasinya.",
        [
            "Definisi f′(a) = lim h→0 (f(a + h) − f(a))/h",
            "Notasi f′(a), dy/dx di x = a, dan arti keduanya",
            "Contoh f(x) = x² di a = 1 yang memberi f′(1) = 2",
        ],
        "Turunan pada satu titik adalah nilai limit hasil bagi beda hingga ketika h menuju nol. Nilai itu "
        "menyatakan kemiringan garis singgung di titik tersebut.",
        "Pertama susun hasil bagi di titik a, lalu sederhanakan agar h tidak lagi menjadi pembagi, kemudian "
        "ambil limitnya, misalnya x² di a = 1 memberi limit 2 + h yang menuju 2.",
        "Contoh: f(x) = x² mempunyai f′(1) = 2 dan f′(3) = 6, sehingga rumus 2a berlaku untuk setiap titik a. "
        "Latihan: tentukan f′(2) untuk f(x) = x² + 1 dari definisi.",
        "Pembahasan tidak membahas definisi epsilon-delta; pengertian limit dipakai sebagaimana dibangun pada "
        "Buku 03, dan pembuktian formalnya menjadi bahan Buku 39.",
        "Subbab ini memakai limit Buku 03 Bab 3 dan menjadi dasar Subbab C sampai E.",
        "Mengambil limit dengan memasukkan h = 0 terlalu awal, sehingga muncul bentuk 0/0 yang tidak dapat "
        "diselesaikan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.1 definisi turunan.",
    ),
    s(
        "Turunan sebagai fungsi dan aturan turunannya",
        "Pembaca mampu memperluas turunan di satu titik menjadi fungsi turunan yang berlaku untuk banyak "
        "titik, lalu menuliskan aturannya.",
        [
            "Peralihan dari f′(a) ke f′(x) sebagai fungsi",
            "Penulisan hasil sebagai aturan yang berlaku untuk seluruh domain",
            "Contoh f(x) = x² yang memberi f′(x) = 2x",
        ],
        "Fungsi turunan adalah fungsi yang memetakan setiap titik x ke nilai turunan di titik itu. Aturannya "
        "diperoleh dengan mengerjakan limit hasil bagi pada x yang dibiarkan sebagai lambang.",
        "Pertama kerjakan limit hasil bagi dengan x sebagai lambang, lalu sederhanakan, kemudian tuliskan "
        "aturannya, misalnya x² memberi 2x + h yang menuju 2x.",
        "Contoh: f(x) = x² mempunyai f′(x) = 2x sehingga f′(−1) = −2 dan f′(0) = 0. Latihan: tentukan f′(x) "
        "untuk f(x) = 3x + 5 dari definisi.",
        "Pembahasan hanya membangun turunan untuk fungsi sederhana; aturan umum yang mempercepat pekerjaan "
        "dibangun pada Bab 2 dan Bab 3.",
        "Subbab ini memakai Subbab B dan menjadi bahan Subbab D.",
        "Menuliskan f′(x) sebagai bilangan tunggal, sehingga turunan dianggap sama di semua titik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 turunan sebagai fungsi.",
    ),
    s(
        "Garis singgung dan laju sesaat sebagai dua makna turunan",
        "Pembaca mampu membaca turunan sebagai kemiringan garis singgung dan sebagai laju sesaat, lalu "
        "memindahkan satu tafsiran ke tafsiran lain pada satu soal.",
        [
            "Makna geometri: kemiringan garis singgung di satu titik",
            "Makna kinematika: laju perubahan sesaat sebuah besaran",
            "Contoh benda jatuh dengan s(t) = 5t²",
        ],
        "Dua makna turunan adalah dua cara membaca satu bilangan. Secara geometri nilainya adalah kemiringan "
        "garis singgung, dan secara kinematika nilainya adalah laju perubahan sesaat besaran yang diukur.",
        "Pertama hitung turunannya, lalu pilih tafsiran yang sesuai dengan pertanyaan, kemudian nyatakan "
        "hasilnya beserta satuannya, misalnya s(t) = 5t² memberi s′(2) = 20 meter per detik.",
        "Contoh: pada s(t) = 5t² laju di t = 2 adalah 20 m/s, dan bilangan yang sama menyatakan kemiringan "
        "garis singgung kurva s di t = 2. Latihan: tafsirkan turunan A(r) = πr² di r = 3 dalam dua cara.",
        "Pembahasan tidak membahas percepatan sebagai turunan kedua secara rinci; turunan tingkat tinggi "
        "dibahas pada Bab 7.",
        "Subbab ini memakai Subbab C dan menjadi bahan Bab 8.",
        "Menyebut satuan kemiringan sebagai meter, padahal kemiringan tidak bersatuan atau bersatuan "
        "perbandingan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 dua tafsiran "
        "turunan.",
    ),
    s(
        "Kasus batas: titik sudut tajam tempat kemiringan kiri dan kanan berbeda",
        "Pembaca mampu menunjukkan titik tempat turunan tidak ada karena kemiringan dari kiri dan kanan "
        "berbeda, lalu menjelaskan mengapa definisi limit tidak memberi nilai.",
        [
            "Contoh f(x) = |x| di titik asal",
            "Pemeriksaan hasil bagi dari kiri dan dari kanan yang berbeda",
            "Kesimpulan bahwa turunan tidak ada walaupun fungsinya kontinu",
        ],
        "Titik sudut tajam adalah titik tempat kurva berbelok mendadak sehingga kemiringan dari kiri dan dari "
        "kanan berbeda. Pada titik itu limit hasil bagi tidak ada, sehingga turunannya tidak ada.",
        "Pertama hitung hasil bagi dari kiri, lalu dari kanan, kemudian bandingkan keduanya, misalnya |x| "
        "memberi −1 dari kiri dan 1 dari kanan di titik asal.",
        "Contoh: f(x) = |x| tidak terturunkan di 0 karena limit dua sisinya berbeda, sedangkan f(x) = x² "
        "terturunkan di 0 dengan limit 0 dari kedua sisi. Latihan: periksa keterturunan f(x) = |x − 2| di "
        "x = 2.",
        "Pembahasan hanya menunjukkan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab "
        "11.",
        "Subbab ini menutup Bab 1 dan menjadi pintu masuk Bab 11.",
        "Menyimpulkan fungsi tidak kontinu karena turunannya tidak ada, padahal fungsi sudut tajam tetap "
        "kontinu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 titik tempat turunan tidak ada.",
    ),
)
