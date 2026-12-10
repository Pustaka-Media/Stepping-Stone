# -*- coding: utf-8 -*-
"""bab04_c08.py — Bab 8 Buku 04: Notasi Turunan, Satuan, dan Tafsiran Laju."""

from _umum import bab, s

BAB = bab(
    "Notasi Turunan, Satuan, dan Tafsiran Laju",
    "Bab ini membahas tiga notasi turunan yang lazim dipakai, satuan hasilnya, dan cara membaca hasil itu sebagai "
    "laju. Kerapian notasi bukan urusan hiasan: banyak kesalahan pada buku lain bermula dari mencampur notasi "
    "tanpa alasan.",
    s(
        "Tiga notasi turunan dan pemakaiannya",
        "Pembaca mampu memilih di antara notasi aksen, notasi d, dan notasi titik, lalu menjelaskan kapan "
        "masing-masing dipakai.",
        [
            "Notasi aksen f′(x) untuk fungsi yang dinyatakan dengan rumus",
            "Notasi d y/dx untuk menegaskan peubah penurunnya",
            "Contoh penulisan yang tepat untuk y = x² dalam ketiga notasi",
        ],
        "Notasi aksen menandakan turunan terhadap peubah yang jelas dari konteksnya. Notasi d menyebutkan peubah "
        "penurun secara tegas, dan notasi titik dipakai untuk turunan terhadap waktu.",
        "Pertama tentukan peubah penurunnya, lalu pilih notasi yang menyebutkannya dengan jelas, kemudian periksa "
        "konsistensi pemakaian dalam satu pekerjaan, misalnya dy/dx untuk y = x² menghasilkan 2x.",
        "Contoh: y = x² dapat ditulis y′ = 2x atau dy/dx = 2x, sedangkan laju terhadap waktu ditulis ẏ. Latihan: "
        "tuliskan turunan V = (4/3)πr³ dalam dua notasi berbeda.",
        "Pembahasan tidak membahas notasi turunan parsial; notasi itu menjadi bahan Buku 16 dan tidak dipakai di "
        "sini.",
        "Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E.",
        "Mencampur dua notasi dalam satu persamaan, sehingga peubah penurunnya menjadi tidak jelas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 notasi turunan.",
    ),
    s(
        "Satuan turunan dan pembacaannya",
        "Pembaca mampu menuliskan satuan turunan dari satuan kedua besaran yang dihubungkan, lalu membacanya dalam "
        "kalimat.",
        [
            "Satuan turunan sebagai perbandingan satuan keluaran dan masukan",
            "Pembacaan kalimat: per satuan masukan",
            "Contoh s(t) dalam meter yang memberi satuan meter per detik",
        ],
        "Satuan turunan adalah satuan besaran keluaran dibagi satuan besaran masukan. Karena itu turunan selalu "
        "dibaca sebagai perubahan keluaran per satu satuan masukan.",
        "Pertama tentukan satuan keluaran dan masukannya, lalu susun perbandingannya, kemudian bacalah sebagai "
        "kalimat, misalnya s dalam meter dan t dalam detik memberi meter per detik.",
        "Contoh: A(r) = πr² dengan r dalam cm memberi A′ bersatuan cm² per cm, yang dapat disederhanakan menjadi cm. "
        "Latihan: tentukan satuan turunan biaya total terhadap jumlah barang bila biaya dalam rupiah dan jumlah "
        "dalam unit.",
        "Pembahasan tidak membahas konversi satuan yang rumit; konversi sederhana memakai kaidah Buku 01 dan tidak "
        "diulang.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menuliskan satuan turunan sama dengan satuan fungsi, sehingga hasilnya tidak dapat dibaca sebagai laju.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 satuan turunan.",
    ),
    s(
        "Tafsiran turunan sebagai laju sesaat pada soal cerita",
        "Pembaca mampu menafsirkan turunan pada soal cerita, lalu menyatakan hasilnya dalam kalimat yang menyebut "
        "satuan dan titiknya.",
        [
            "Pembacaan hasil sebagai laju pada satu titik tertentu",
            "Penyebutan arah perubahan melalui tanda hasil",
            "Contoh biaya marginal pada C(q) = 0,05q² + 3q",
        ],
        "Tafsiran laju pada soal cerita menyatakan berapa besar perubahan keluaran untuk setiap tambahan satu "
        "satuan masukan pada titik tertentu. Tandanya menunjukkan arah perubahan.",
        "Pertama hitung turunan di titik yang ditanyakan, lalu tentukan satuannya, kemudian susun kalimatnya, "
        "misalnya C′(20) = 5 berarti tambahan biaya sekitar 5 rupiah per unit pada unit ke-20.",
        "Contoh: C(q) = 0,05q² + 3q memberi C′(20) = 5, sehingga biaya tambahan sekitar 5 satuan per unit ketika "
        "produksi mencapai 20 unit. Latihan: tafsirkan C′(50) untuk fungsi biaya yang sama.",
        "Pembahasan tidak membahas penafsiran ekonomi yang lebih rumit seperti elastisitas; hal itu sudah dibahas "
        "pada Buku 05 Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi bahan Bab 14.",
        "Menyebut laju tanpa titiknya, sehingga angkanya tidak dapat dibaca karena laju berubah dari titik ke titik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 tafsiran laju pada "
        "soal cerita.",
    ),
    s(
        "Notasi turunan pada fungsi implisit dan berparameter",
        "Pembaca mampu menuliskan turunan pada fungsi yang dinyatakan secara implisit atau berparameter, lalu "
        "menjelaskan mengapa notasinya berbeda.",
        [
            "Penulisan dy/dx pada relasi implisit",
            "Penulisan dy/dx = (dy/dt)/(dx/dt) pada kurva berparameter",
            "Contoh relasi x² + y² = 25 dan kurva x = t², y = t³",
        ],
        "Pada relasi implisit, turunan ditulis dengan notasi d karena y bukan fungsi eksplisit dari x. Pada kurva "
        "berparameter, turunan diperoleh dari perbandingan dua laju terhadap parameter.",
        "Pertama tentukan bentuk penyajian kurvanya, lalu pilih notasi yang sesuai, kemudian hitung hasilnya, "
        "misalnya x² + y² = 25 memberi dy/dx = −x/y.",
        "Contoh: untuk x = t² dan y = t³ diperoleh dy/dx = (3t²)/(2t) = 1,5t, sehingga di t = 2 kemiringannya 3. "
        "Latihan: tentukan dy/dx untuk x = t, y = t² + 1.",
        "Pembahasan hanya menyebut notasi dan cara hitungnya; penurunan implisit secara menyeluruh menjadi isi Buku "
        "07 dan kurva berparameter dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 13 serta Bab 19.",
        "Menuliskan dy/dx pada kurva berparameter sebagai dy/dt, sehingga hasilnya masih memuat parameter.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 notasi turunan implisit dan berparameter.",
    ),
    s(
        "Kasus batas: satuan turunan yang berubah karena satuan masukan diubah",
        "Pembaca mampu menunjukkan perubahan nilai turunan ketika satuan masukan diubah, lalu menjelaskan bahwa "
        "angkanya berubah walaupun keadaannya sama.",
        [
            "Contoh laju dalam meter per detik yang menjadi meter per menit",
            "Perubahan angka tanpa perubahan keadaan yang diamati",
            "Contoh konversi satuan pada fungsi biaya per lusin",
        ],
        "Perubahan satuan masukan mengubah angka turunan karena turunan dihitung per satu satuan masukan. Keadaan "
        "yang diamati tidak berubah, hanya satuannya.",
        "Pertama catat satuan asal, lalu konversi satuannya, kemudian sesuaikan angkanya, misalnya 20 m/s sama "
        "dengan 1200 m/menit sehingga angkanya menjadi enam puluh kali.",
        "Contoh: laju 0,5 meter per detik sama dengan 30 meter per menit, sehingga angkanya berubah tanpa perubahan "
        "gerak. Latihan: ubah C′(q) = 5 rupiah per unit menjadi rupiah per lusin.",
        "Pembahasan berhenti pada konversi sederhana; konversi satuan majemuk tidak dibahas karena tidak menambah "
        "pemahaman turunan.",
        "Subbab ini menutup Bab 8 dan menjadi peringatan agar satuan selalu ditulis.",
        "Melaporkan angka turunan tanpa satuannya, sehingga pembaca tidak tahu per satuan apa angka itu berlaku.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1 satuan dan konsistensi "
        "perhitungan.",
    ),
)
