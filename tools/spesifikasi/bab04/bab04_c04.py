# -*- coding: utf-8 -*-
"""bab04_c04.py — Bab 4 Buku 04: Persamaan Garis Singgung dan Garis Normal Kurva."""

from _umum import bab, s

BAB = bab(
    "Persamaan Garis Singgung dan Garis Normal Kurva",
    "Bab ini memakai turunan untuk menyusun persamaan garis yang menyentuh kurva di satu titik, beserta garis "
    "yang tegak lurus terhadapnya. Kemampuan ini menjadi alat pemeriksaan pada banyak bab lain, karena garis "
    "singgung memperlihatkan arah kurva secara tepat di satu titik.",
    s(
        "Menyusun persamaan garis singgung pada satu titik kurva",
        "Pembaca mampu menyusun persamaan garis singgung kurva di satu titik dengan memakai turunan sebagai "
        "kemiringannya.",
        [
            "Bentuk y − b = m(x − a) dengan m = f′(a)",
            "Urutan kerja: titik singgung, kemiringan, persamaan garis",
            "Contoh y = x² di titik (2, 4) yang memberi y = 4x − 4",
        ],
        "Garis singgung adalah garis yang menyentuh kurva di satu titik dengan arah yang sama seperti kurva di "
        "titik itu. Persamaannya disusun dari titik singgung dan kemiringan yang diberikan turunan.",
        "Pertama pastikan titik singgung terletak pada kurva, lalu hitung kemiringannya dengan turunan, kemudian "
        "susun persamaannya, misalnya x² di (2, 4) memberi m = 4 dan y = 4x − 4.",
        "Contoh: pada y = x² garis singgung di (2, 4) adalah y = 4x − 4, yang memotong sumbu x di x = 1. Latihan: "
        "tentukan garis singgung y = x³ di titik (1, 1).",
        "Pembahasan hanya memakai bentuk persamaan garis lurus yang sudah dibahas pada Buku 01 Bab 19 dan tidak "
        "mengulang penurunannya.",
        "Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E.",
        "Memakai titik singgung yang tidak terletak pada kurva, sehingga garis yang diperoleh bukan garis "
        "singgung.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 persamaan garis "
        "singgung.",
    ),
    s(
        "Garis normal sebagai garis yang tegak lurus garis singgung",
        "Pembaca mampu menyusun persamaan garis normal dari kemiringan garis singgung, lalu memeriksa "
        "ketegaklurusannya.",
        [
            "Hubungan kemiringan: m_normal = −1/m_singgung",
            "Pemeriksaan ketegaklurusan melalui hasil kali kemiringan −1",
            "Contoh garis normal y = x² di (2, 4)",
        ],
        "Garis normal adalah garis yang tegak lurus terhadap garis singgung di titik singgung. Kemiringannya "
        "adalah kebalikan berlawanan tanda dari kemiringan garis singgung.",
        "Pertama hitung kemiringan garis singgung, lalu ambil kebalikan berlawanan tandanya, kemudian susun "
        "persamaannya, misalnya m = 4 memberi m_normal = −0,25.",
        "Contoh: pada y = x² di (2, 4) garis normalnya y = −0,25x + 4,5, dan hasil kali kedua kemiringan 4 · "
        "(−0,25) = −1. Latihan: tentukan garis normal y = x³ di (1, 1).",
        "Pembahasan tidak membahas garis normal di titik dengan garis singgung tegak; keadaan itu dibahas pada "
        "Subbab E.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Mengambil kebalikan tanpa mengubah tandanya, sehingga garisnya tidak tegak lurus melainkan hanya "
        "berbeda kemiringan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.5 garis normal.",
    ),
    s(
        "Garis singgung mendatar dan titik tempat turunan bernilai nol",
        "Pembaca mampu menemukan titik dengan garis singgung mendatar dengan menyelesaikan f′(x) = 0, lalu "
        "menuliskan persamaannya.",
        [
            "Syarat f′(x) = 0 sebagai penanda garis singgung mendatar",
            "Penulisan persamaan y = f(a) untuk garis mendatar",
            "Contoh y = x² − 4x + 1 yang bergaris singgung mendatar di x = 2",
        ],
        "Garis singgung mendatar adalah garis singgung yang sejajar sumbu x, sehingga kemiringannya nol. Titiknya "
        "diperoleh dari penyelesaian f′(x) = 0.",
        "Pertama turunkan fungsinya, lalu selesaikan f′(x) = 0, kemudian hitung nilai fungsinya di titik itu, "
        "misalnya x² − 4x + 1 memberi x = 2 dan y = −3.",
        "Contoh: y = x² − 4x + 1 mempunyai garis singgung mendatar y = −3 di titik (2, −3). Latihan: tentukan "
        "garis singgung mendatar y = x³ − 3x.",
        "Pembahasan hanya menetapkan titik dengan garis singgung mendatar; penggolongan titik itu sebagai puncak "
        "atau lembah menjadi isi Buku 06 Bab 3.",
        "Subbab ini memakai Subbab A dan menjadi bahan pemeriksaan Bab 17.",
        "Menyimpulkan titik dengan f′ = 0 selalu puncak atau lembah, padahal titik itu dapat berupa titik landai.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 garis singgung mendatar.",
    ),
    s(
        "Garis singgung yang ditarik dari satu titik di luar kurva",
        "Pembaca mampu menentukan titik singgung pada kurva bila garis singgungnya harus melalui sebuah titik di "
        "luar kurva, lalu menyusun persamaannya.",
        [
            "Penetapan titik singgung sebagai bilangan yang dicari",
            "Penyusunan persamaan dari syarat bahwa titik luar terletak pada garis",
            "Contoh garis singgung y = x² yang melalui titik (0, −1)",
        ],
        "Titik singgung dari luar kurva adalah titik pada kurva yang garis singgungnya melewati titik di luar "
        "kurva. Titik itu dicari dengan menyusun persamaan garis singgung umum, lalu memasukkan titik luarnya.",
        "Pertama tulis garis singgung umum di titik a, lalu masukkan koordinat titik luar, kemudian selesaikan "
        "persamaan untuk a, misalnya y = x² dengan titik luar (0, −1) memberi a = ±1.",
        "Contoh: garis singgung y = x² yang melalui (0, −1) menyentuh kurva di (1, 1) dan (−1, 1), dengan "
        "persamaan y = 2x − 1 dan y = −2x − 1. Latihan: tentukan garis singgung y = x² yang melalui (3, 5).",
        "Pembahasan berbatas pada kurva yang dapat diturunkan langsung; kurva implisit ditangani dengan cara "
        "serupa dan dibahas pada Buku 07.",
        "Subbab ini memakai Subbab A dan menjadi bahan latihan Bab 20.",
        "Memakai titik luar sebagai titik singgung, sehingga garisnya tidak menyinggung kurva di mana pun.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 garis singgung "
        "dari titik luar.",
    ),
    s(
        "Kasus batas: titik singgung yang garis singgungnya tidak tunggal",
        "Pembaca mampu menunjukkan titik pada kurva yang mempunyai lebih dari satu garis singgung, lalu "
        "menjelaskan sebabnya.",
        [
            "Contoh titik pada kurva yang dilewati dua kali",
            "Perbedaan garis singgung di satu titik dan garis singgung dari satu titik luar",
            "Contoh kurva dengan titik potong diri",
        ],
        "Garis singgung tidak tunggal terjadi pada titik yang dilewati kurva lebih dari sekali, sehingga di titik "
        "itu terdapat beberapa arah. Keadaan itu berbeda dari satu titik luar yang hanya menjadi tempat asal "
        "beberapa garis singgung.",
        "Pertama periksa apakah kurva melewati titik itu lebih dari sekali, lalu hitung kemiringan pada setiap "
        "lintasan, kemudian tuliskan semua garis singgungnya, misalnya kurva dengan titik potong diri di titik "
        "asal.",
        "Contoh: kurva yang dibentuk dari dua cabang yang berpotongan di satu titik mempunyai dua garis singgung di "
        "titik itu, sedangkan parabola hanya mempunyai satu garis singgung di setiap titiknya. Latihan: jelaskan "
        "perbedaan kedua keadaan itu dengan satu contoh masing-masing.",
        "Pembahasan berhenti pada satu contoh; penggolongan bentuk titik potong diri dibahas pada Buku 07 Bab 6.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 20.",
        "Menyimpulkan kurva bukan fungsi karena satu titik mempunyai dua garis singgung, padahal itu hanya "
        "menandakan titik potong diri.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.5 garis singgung pada titik potong diri.",
    ),
)
