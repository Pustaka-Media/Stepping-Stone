# -*- coding: utf-8 -*-
"""bab10_c10.py — Bab 10 Buku 10: Substitusi pada Integral Tentu dan Penggantian Batas."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi pada Integral Tentu dan Penggantian Batas",
    "Bab ini membahas satu kesalahan yang paling sering muncul pada integral tentu: batas yang tidak ikut berubah "
    "ketika peubahnya diganti. Dua rute yang sah dibandingkan, lalu dipilih menurut keperluan.",
    s(
        "Dua rute yang sah pada integral tentu dengan substitusi",
        "Pembaca mampu menyelesaikan integral tentu melalui dua rute, yaitu mengganti batas atau kembali ke peubah "
        "asal, lalu menunjukkan bahwa hasilnya sama.",
        [
            "Rute satu: ganti batas, selesai dalam peubah baru",
            "Rute dua: kembali ke peubah asal, pakai batas asli",
            "Contoh ∫₀¹ 2x(x² + 1)³ dx",
        ],
        "Kedua rute sah karena keduanya menghitung bilangan yang sama. Yang tidak sah adalah campuran keduanya, yaitu "
        "integran dalam peubah baru dengan batas dalam peubah asal.",
        "Pertama pilih rute, lalu kerjakan sampai akhir tanpa berpindah rute, kemudian periksa hasilnya, misalnya "
        "u = x² + 1 pada 2x(x² + 1)³.",
        "Contoh: ∫₀¹ 2x(x² + 1)³ dx bernilai 15/4 melalui kedua rute. Latihan: kerjakan ∫₀² x(x² + 1)² dx melalui dua "
        "rute.",
        "Pembahasan tidak membahas substitusi yang memerlukan penyesuaian faktor; bentuk itu menjadi bahan Buku 11 Bab "
        "1.",
        "Subbab ini memakai Buku 09 Bab 15 dan menjadi inti bab ini.",
        "Mencampur kedua rute, sehingga lambang integral tidak lagi konsisten dan hasilnya salah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 substitusi pada "
        "integral tentu.",
    ),
    s(
        "Mengganti batas melalui peubah baru",
        "Pembaca mampu menghitung batas baru dengan menyubstitusi batas lama ke peubah baru, lalu menilai hasilnya "
        "tanpa kembali ke x.",
        [
            "Batas baru: u = g(a) dan u = g(b)",
            "Penilaian langsung dalam peubah baru",
            "Contoh batas baru pada u = x² + 1",
        ],
        "Batas lama dinyatakan dalam peubah asal, sehingga harus diubah ke peubah baru. Setelah diubah, penilaian "
        "dilakukan sepenuhnya dalam peubah baru.",
        "Pertama hitung batas baru, lalu integrasikan dalam peubah baru, kemudian nilai di batas baru itu, misalnya "
        "x dari 0 ke 1 menjadi u dari 1 ke 2.",
        "Contoh: pada u = x² + 1, batas x = 0 dan x = 1 menjadi u = 1 dan u = 2. Latihan: tentukan batas baru untuk "
        "u = 3x + 1 pada [0, 2].",
        "Pembahasan tidak membahas batas baru yang urutannya terbalik; keadaan itu sah dan tandanya menyesuaikan.",
        "Subbab ini memakai Subbab A dan menjadi rute yang paling sering dipakai.",
        "Menuliskan batas baru tanpa menghitungnya, sehingga batas lama tetap dipakai pada peubah baru.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.5 penggantian batas.",
    ),
    s(
        "Batas baru yang terbalik dan penanganan tandanya",
        "Pembaca mampu menangani batas baru yang urutannya terbalik, lalu memilih antara membalik batas atau "
        "membiarkannya.",
        [
            "Batas baru dapat menurun bila fungsi substitusinya menurun",
            "Pilihan: biarkan atau balik dengan tanda negatif",
            "Contoh u = 1 − x pada [0, 1]",
        ],
        "Substitusi yang menurun membuat batas atas baru lebih kecil daripada batas bawah baru. Kedua pilihan, yaitu "
        "membiarkan urutan itu atau membaliknya dengan tanda negatif, memberi hasil yang sama.",
        "Pertama hitung batas baru, lalu periksa urutannya, kemudian pilih penanganan yang konsisten, misalnya "
        "u = 1 − x pada [0, 1].",
        "Contoh: dengan u = 1 − x, batas x = 0 dan x = 1 menjadi u = 1 dan u = 0, dan integralnya dapat dihitung "
        "dengan urutan itu. Latihan: tangani batas baru untuk u = 2 − x pada [0, 1].",
        "Pembahasan tidak membahas substitusi yang tidak monoton; bentuk itu memerlukan pemecahan selang.",
        "Subbab ini memakai Subbab B dan Bab 3 Subbab E.",
        "Membalik batas tanpa menambahkan tanda negatif, sehingga hasilnya berlawanan tanda dengan yang benar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 batas baru terbalik.",
    ),
    s(
        "Memilih rute menurut bentuk soal",
        "Pembaca mampu memilih rute yang lebih murah berdasarkan bentuk integran dan batasnya, lalu menjelaskan "
        "alasannya.",
        [
            "Rute kembali ke x cocok bila antiturunannya mudah ditulis dalam x",
            "Rute ganti batas cocok bila batasnya sederhana",
            "Contoh perbandingan pada dua soal berbeda",
        ],
        "Pemilihan rute bergantung pada bentuk soal. Rute ganti batas lebih cepat bila batas barunya sederhana, "
        "sedangkan rute kembali ke x lebih jelas bila antiturunannya mudah dinyatakan dalam peubah asal.",
        "Pertama perkirakan bentuk batas baru, lalu perkirakan bentuk antiturunannya, kemudian pilih rute yang lebih "
        "sedikit langkahnya, misalnya batas menjadi 1 dan 2.",
        "Contoh: batas 0 dan 1 yang berubah menjadi 1 dan 2 lebih mudah ditangani dengan rute ganti batas. Latihan: "
        "pilih rute untuk ∫₁² x√(x² − 1) dx.",
        "Pembahasan tidak memberi patokan mutlak; pilihan bergantung pada kebiasaan pengerjanya juga.",
        "Subbab ini memakai Subbab A sampai C dan menjadi latihan keputusan.",
        "Memilih rute yang lebih panjang pada soal dengan batas sederhana, sehingga pekerjaan bertambah tanpa manfaat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 pemilihan rute.",
    ),
    s(
        "Kasus batas: substitusi yang tidak sah pada seluruh selang",
        "Pembaca mampu menemukan substitusi yang hanya sah pada sebagian selang, lalu memecah integralnya.",
        [
            "Syarat pembalikan substitusi pada seluruh selang",
            "Pemecahan integral di titik perubahan",
            "Contoh substitusi yang menuntut tanda berbeda",
        ],
        "Substitusi yang tidak dapat dibalik secara tunggal pada seluruh selang hanya sah pada bagian-bagiannya. "
        "Integralnya dipecah di titik perubahan, lalu setiap bagian dihitung dengan tanda yang sesuai.",
        "Pertama periksa kemonotonan substitusi, lalu pecah selang bila perlu, kemudian hitung setiap bagian, misalnya "
        "substitusi yang memuat akar kuadrat.",
        "Contoh: substitusi u = x² pada [−1, 1] tidak dapat dibalik secara tunggal, sehingga selangnya dipecah di nol. "
        "Latihan: pecah selang untuk u = x² pada [−2, 1].",
        "Pembahasan tidak membahas substitusi trigonometri; bentuk itu menjadi bahan Buku 11 Bab 8.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 18.",
        "Memakai satu tanda pembalikan untuk seluruh selang, sehingga hasil pada separuh selang salah tanda.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.5 syarat substitusi.",
    ),
)
