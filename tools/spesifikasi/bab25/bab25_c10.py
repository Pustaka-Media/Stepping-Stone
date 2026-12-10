# -*- coding: utf-8 -*-
"""bab25_c10.py — Bab 10 Buku 25: Medan Nonkonservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan bukan konservatif."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 penolakan potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: When No Potential Exists*."

BAB = bab(
    "Medan Nonkonservatif: Contoh dan Kriteria Penolakannya",
    "Bab ini menyajikan medan yang gagal diuji konservatif beserta alasannya masing-masing.",
    "Tanpa pembahasan medan yang gagal hanya pada domain berlubang; bentuk itu menjadi isi Bab 11.",
    s(
        "Kegagalan uji turunan silang",
        "Pembaca mampu melacak penyebab kegagalan, lalu menjelaskan artinya.",
        ["Turunan silang yang berbeda", "Tafsir ketergantungan lintasan", "Contoh ⟨x² − y x, y² − x y⟩"],
        "Medan yang turunan silangnya berbeda tidak konservatif sehingga kerjanya bergantung lintasan. Selisih turunan itu sendiri "
        "menjadi ukuran putaran lokal medannya.",
        "Pertama hitung kedua turunan silangnya, lalu cari selisihnya, kemudian tafsirkan akibatnya, misalnya ⟨x² − y x, y² − x y⟩.",
        "Contoh: pada F = ⟨x² − y x, y² − x y⟩ selisih turunan silangnya y − x sehingga medannya tidak konservatif. Latihan: uji "
        "medan ⟨x y, x y⟩.",
        "Pembahasan tidak membahas besar selisih sebagai ukuran putaran; ukurannya ada pada Buku 23 Bab 6.",
        "Subbab ini memakai Subbab A Bab 3 dan tafsir putaran Buku 23 Bab 7.",
        "Menyimpulkan medan konservatif karena satu turunan silang kebetulan sama.",
        S1,
    ),
    s(
        "Kegagalan uji curl pada medan ruang",
        "Pembaca mampu menunjuk komponen curl yang gagal, lalu menjelaskan arah putarnya.",
        ["Komponen curl bukan nol", "Arah sumbu putar", "Contoh ⟨0, x, 0⟩"],
        "Medan ruang yang gagal uji curl memiliki paling sedikit satu komponen curl bukan nol. Komponen itu menunjukkan arah sumbu "
        "putaran medannya.",
        "Pertama hitung curl-nya, lalu tandai komponen yang gagal, kemudian tafsirkan arah putarnya, misalnya ⟨0, x, 0⟩.",
        "Contoh: F = ⟨0, x, 0⟩ memiliki curl ⟨0, 0, 1⟩ sehingga putarannya searah sumbu z. Latihan: uji medan ⟨z, 0, 0⟩.",
        "Pembahasan tidak membahas hubungan komponen curl dengan sirkulasi; hubungan itu ada pada Buku 27.",
        "Subbab ini memakai Subbab A Bab 4 dan Subbab A.",
        "Menganggap medan ruang konservatif karena komponen curl pertamanya nol.",
        S2,
    ),
    s(
        "Kriteria penolakan potensial",
        "Pembaca mampu menyusun kriteria, lalu memakainya untuk menolak pencarian potensial.",
        ["Uji gagal berarti hentikan pencarian", "Kegagalan fungsi sisa sebagai penanda", "Contoh medan bergagal"],
        "Bila uji turunan silang atau uji curl gagal, pencarian potensial harus dihentikan karena hasilnya tidak akan konsisten. "
        "Kegagalan pada langkah fungsi sisa menjadi penanda kedua yang setara.",
        "Pertama jalankan ujinya, lalu putuskan kelanjutannya, kemudian catat alasannya, misalnya medan bergagal.",
        "Contoh: medan ⟨y, −x⟩ gagal uji sehingga pencarian potensialnya dihentikan sejak awal. Latihan: putuskan langkah untuk "
        "medan ⟨x y, x²⟩.",
        "Pembahasan tidak membahas pencarian potensial setempat pada medan bergagal; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab E Bab 6.",
        "Memaksakan pencarian potensial meski uji sudah gagal.",
        S3,
    ),
    s(
        "Pengaruh medan nonkonservatif pada kerja tertutup",
        "Pembaca mampu menghitung kerja tertutup, lalu menjelaskan hasil bukan nol.",
        ["Kerja tertutup bukan nol", "Tafsir energi yang hilang", "Contoh medan putar"],
        "Pada medan nonkonservatif, kerja satu putaran tertutup umumnya bukan nol sehingga energinya tidak kembali utuh. Hasil itu "
        "menjadi ciri yang mudah diperiksa.",
        "Pertama hitung kerja putarannya, lalu periksa hasilnya, kemudian tafsirkan energinya, misalnya medan putar.",
        "Contoh: medan ⟨−y, x⟩ pada lingkaran satuan memberi kerja 2π sehingga energinya tidak kembali. Latihan: hitung untuk medan "
        "⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas jumlah energi yang berubah bentuk; tafsirannya dibatasi pada kerja.",
        "Subbab ini memakai Subbab A dan kerja tertutup Buku 24 Bab 7.",
        "Menganggap kerja tertutup nol hanya karena lintasannya sederhana.",
        S1,
    ),
    s(
        "Kasus batas: medan yang gagal hanya pada sebagian wilayah",
        "Pembaca mampu membatasi wilayah kegagalan, lalu menyesuaikan kesimpulannya.",
        ["Kegagalan setempat", "Wilayah yang masih konservatif", "Contoh medan dengan suku kecil"],
        "Sebagian medan gagal uji hanya pada wilayah tertentu, misalnya di dekat sumbu koordinat. Kesimpulan konservatif masih dapat "
        "diambil pada wilayah lain yang ujinya lolos.",
        "Pertama hitung selisih turunannya, lalu periksa tandanya per wilayah, kemudian batasi kesimpulannya, misalnya medan dengan "
        "suku kecil.",
        "Contoh: medan dengan selisih turunan x − y gagal pada x ≠ y namun lolos pada garis x = y. Latihan: tentukan wilayah lolos "
        "untuk selisih y − 2x.",
        "Pembahasan tidak membahas penyambungan wilayah; kesimpulan dibatasi per wilayah.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan nonkonservatif.",
        "Menyebut medan tidak konservatif di seluruh ruang hanya dari satu titik uji.",
        S2,
    ),
    s(
        "Membandingkan medan hambat dan medan putar",
        "Pembaca mampu membandingkan dua medan gagal, lalu menjelaskan beda gejala kerjanya.",
        ["Hambatan yang selalu berlawanan gerak", "Putaran yang bergantung lintasan", "Contoh dua medan"],
        "Medan hambat dan medan putar sama-sama nonkonservatif tetapi gejalanya berbeda. Hambatan selalu mengurangi kerja, sedangkan "
        "medan putar dapat menambah atau mengurangi bergantung arah lintasan.",
        "Pertama hitung kerja kedua medan pada lintasan tertutup, lalu bandingkan tandanya, kemudian jelaskan gejalanya, misalnya "
        "dua medan tersebut.",
        "Contoh: medan hambat tetap memberi kerja negatif pada kedua arah, sedangkan medan ⟨−y, x⟩ memberi tanda berlawanan. "
        "Latihan: bandingkan pada lintasan lingkaran penuh.",
        "Pembahasan tidak membahas medan hambat yang bergantung laju; contoh memakai hambatan tetap.",
        "Subbab ini memakai Subbab A dan kerja hambatan Buku 24 Bab 7.",
        "Menganggap setiap medan nonkonservatif selalu mengurangi kerja.",
        S3,
    ),
)
