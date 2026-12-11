# -*- coding: utf-8 -*-
"""bab10_c16.py — Bab 16 Buku 10: Integrasi Numerik Aturan Simpson dan Batas Galat."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integrasi Numerik: Aturan Simpson dan Batas Galat",
    "Bab ini menutup pembahasan numerik dengan aturan berorde lebih tinggi dan batas galat yang dapat dijamin. "
    "Batas galat membuat hasil hampiran dapat dipakai dengan tanggung jawab.",
    s(
        "Aturan Simpson sebagai gabungan titik tengah dan trapesium",
        "Pembaca mampu menerapkan aturan Simpson melalui bobot 1-4-2-4-1, lalu menjelaskan asalnya dari dua aturan "
        "sebelumnya.",
        [
            "Rumus Sₙ dengan bobot 1, 4, 2, 4, …, 1",
            "Hubungan S₂ₙ = (2/3)Mₙ + (1/3)Tₙ",
            "Contoh aturan Simpson pada ∫₁² dx/x",
        ],
        "Aturan Simpson menggabungkan titik tengah dan trapesium dengan bobot dua banding satu. Penggabungan itu "
        "menghapus suku galat utama, sehingga hasilnya jauh lebih teliti.",
        "Pertama pastikan banyak potongan genap, lalu terapkan bobot 1-4-2-4-1, kemudian kalikan dengan h/3, misalnya "
        "n = 2 pada ∫₁² dx/x.",
        "Contoh: dengan n = 2, aturan Simpson memberi 0,694444 untuk ∫₁² dx/x, lebih dekat ke ln 2 daripada kedua aturan "
        "sebelumnya. Latihan: hitung S₄ untuk integral yang sama.",
        "Pembahasan tidak membahas penurunan rumus bobot; penurunannya memerlukan interpolasi kuadratik.",
        "Subbab ini memakai Bab 15 Subbab A sampai C dan menjadi aturan numerik terbaik pada buku ini.",
        "Memakai banyak potongan ganjil, sehingga bobot 1-4-2-4-1 tidak dapat diterapkan sampai ujung.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.4 aturan Simpson.",
    ),
    s(
        "Ketepatan aturan Simpson pada polinomial",
        "Pembaca mampu menunjukkan bahwa aturan Simpson tepat untuk polinomial sampai derajat tiga, lalu menjelaskan "
        "akibatnya.",
        [
            "Ketepatan eksak pada polinomial derajat ≤ 3",
            "Contoh ∫₀¹ x³ dx dengan n = 2",
            "Akibat: galat bergantung pada turunan keempat",
        ],
        "Aturan Simpson menghampiri integran dengan parabola, tetapi galatnya justru hilang pada polinomial sampai "
        "derajat tiga. Karena itu, batas galatnya dinyatakan melalui turunan keempat.",
        "Pertama hitung dengan aturan Simpson, lalu bandingkan dengan nilai tepatnya, kemudian periksa sisa galatnya, "
        "misalnya x³ pada [0, 1].",
        "Contoh: ∫₀¹ x³ dx dihitung dengan n = 2 memberi tepat 0,25. Latihan: hitung ∫₀¹ x⁴ dx dengan n = 2 dan "
        "bandingkan dengan 0,2.",
        "Pembahasan tidak membahas bukti ketepatan itu; bukti menjadi bahan analisis numerik lanjut.",
        "Subbab ini memakai Subbab A dan menjadi alasan bentuk batas galat.",
        "Menganggap aturan Simpson tepat untuk semua polinomial, padahal ketepatannya berhenti pada derajat tiga.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.5 ketepatan aturan Simpson.",
    ),
    s(
        "Batas galat untuk titik tengah dan trapesium",
        "Pembaca mampu menghitung batas galat kedua aturan melalui turunan kedua integran, lalu memakainya untuk "
        "menentukan banyak potongan.",
        [
            "Batas |E_T| ≤ K(b − a)³/(12n²) dan |E_M| ≤ K(b − a)³/(24n²)",
            "K sebagai batas |f″| pada selang",
            "Contoh penentuan n untuk galat di bawah 0,001",
        ],
        "Batas galat memberi jaminan, bukan ramalan. Nilainya dihitung dari batas turunan kedua integran, lalu dipakai "
        "untuk menentukan banyak potongan yang memenuhi target.",
        "Pertama tentukan batas turunan kedua, lalu susun pertidaksamaan galat, kemudian selesaikan untuk n, misalnya "
        "1/x pada [1, 2].",
        "Contoh: untuk ∫₁² dx/x dengan batas |f″| ≤ 2, trapesium memerlukan n ≥ 13 untuk galat di bawah 0,001. Latihan: "
        "tentukan n untuk aturan titik tengah dengan target yang sama.",
        "Pembahasan tidak membahas batas galat yang lebih tajam; bentuk itu memerlukan analisis lanjut.",
        "Subbab ini memakai Bab 15 Subbab D dan menjadi inti bab ini.",
        "Menganggap batas galat sama dengan galat sebenarnya, padahal batas itu hanya jaminan terburuk.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 batas galat aturan "
        "numerik.",
    ),
    s(
        "Batas galat aturan Simpson",
        "Pembaca mampu menghitung batas galat aturan Simpson melalui turunan keempat, lalu membandingkannya dengan "
        "batas kedua aturan sebelumnya.",
        [
            "Batas |E_S| ≤ K(b − a)⁵/(180n⁴)",
            "K sebagai batas |f⁽⁴⁾| pada selang",
            "Contoh perbandingan banyak potongan yang diperlukan",
        ],
        "Batas galat Simpson bergantung pada pangkat empat banyak potongan, sehingga penyusutan galatnya jauh lebih "
        "cepat. Akibatnya, banyak potongan yang diperlukan untuk target yang sama jauh lebih sedikit.",
        "Pertama tentukan batas turunan keempat, lalu susun pertidaksamaan galat, kemudian selesaikan untuk n yang "
        "genap, misalnya pada 1/x.",
        "Contoh: pada ∫₁² dx/x aturan Simpson dengan n = 4 sudah memberi galat jauh di bawah 0,001. Latihan: hitung "
        "batas galat S₄ untuk integral yang sama.",
        "Pembahasan tidak membahas batas galat untuk integran yang turunan keempatnya tidak terbatas; keadaan itu "
        "membatalkan jaminannya.",
        "Subbab ini memakai Subbab C dan menjadi penutup pembahasan galat.",
        "Memakai batas galat Simpson ketika turunan keempat tidak ada, sehingga jaminan yang diklaim tidak berlaku.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.4 batas galat Simpson.",
    ),
    s(
        "Kasus batas: galat pembulatan pada perhitungan panjang",
        "Pembaca mampu menjelaskan munculnya galat pembulatan pada perhitungan numerik, lalu memilih cara "
        "menguranginya.",
        [
            "Galat pembulatan dari penjumlahan banyak suku",
            "Pengaruh banyak potongan pada galat pembulatan",
            "Contoh penjumlahan seribu suku",
        ],
        "Galat numerik tidak hanya berasal dari hampiran aturan, tetapi juga dari pembulatan setiap suku. Pada "
        "penjumlahan yang sangat panjang, galat pembulatan dapat menyaingi galat aturannya.",
        "Pertama perkirakan besar galat pembulatan per suku, lalu kalikan dengan banyak suku, kemudian bandingkan dengan "
        "galat aturan, misalnya seribu suku.",
        "Contoh: penjumlahan seribu suku dengan galat 10⁻¹⁶ per suku dapat menyumbang galat 10⁻¹³, yang masih jauh di "
        "bawah galat aturan. Latihan: perkirakan galat pembulatan untuk sepuluh ribu suku.",
        "Pembahasan tidak membahas galat pembulatan pada perangkat keras tertentu; pembahasan itu menjadi bahan Buku 08 "
        "Bab 14.",
        "Subbab ini menutup Bab 16 dan menjadi peringatan bagi pemakaian aturan secara berlebihan.",
        "Menambah banyak potongan tanpa henti, sehingga galat pembulatan justru membesar tanpa manfaat.",
        "Burden, Faires, and Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 galat pembulatan.",
    ),
)
