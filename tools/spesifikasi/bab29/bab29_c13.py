# -*- coding: utf-8 -*-
"""bab29_c13.py — Bab 13 Buku 29: Eksistensi dan Keunikan Batas: Rangkuman Sifat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 ringkasan sifat limit barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, daftar sifat dan contoh penerapannya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 keunikan limit barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, rangkuman teorema dasar barisan."

BAB = bab(
    "Eksistensi dan Keunikan Batas: Rangkuman Sifat",
    "Bab ini menghimpun sifat-sifat limit barisan yang telah dibangun pada bab sebelumnya menjadi satu daftar kerja "
    "beserta syarat pemakaiannya.",
    "Bab ini bersifat merangkum, bukan menambah teorema baru. Rujukan tiap sifat diarahkan ke bab tempat sifat itu "
    "dibangun agar tidak terjadi pengulangan pembahasan.",
    s(
        "Keunikan limit",
        "Pembaca mampu menjelaskan mengapa satu barisan tidak dapat memiliki dua limit berhingga yang berbeda.",
        ["Andaikan dua limit", "Selisih tetap positif", "Pertentangan dengan definisi"],
        "Limit barisan, bila ada, tunggal. Andaikan ada dua nilai A dan B dengan A ≠ B, maka suku-suku jauh harus "
        "berada dekat keduanya sekaligus, dan itu mustahil bila jaraknya melebihi |A − B|.",
        "Andaikan dua limit berbeda, ambil toleransi lebih kecil dari setengah jaraknya, lalu tunjukkan pertentangannya.",
        "Contoh: barisan 1/n tidak mungkin menuju 0 dan 0,001 sekaligus. Latihan: jelaskan pertentangannya untuk calon "
        "limit 2 dan 3.",
        "Pembahasan tidak menyusun bukti epsilon secara penuh; inti pertentangannya saja yang ditunjukkan.",
        "Subbab ini merangkum definisi kerja Bab 2 dan menjadi dasar seluruh sifat pada Subbab B sampai E.",
        "Menganggap barisan berayun memiliki dua limit sekaligus alih-alih tidak memiliki limit.",
        S3,
    ),
    s(
        "Sifat aljabar yang sudah dibangun",
        "Pembaca mampu memilih sifat aljabar yang tepat dan menyebutkan syarat berlakunya.",
        ["Jumlah dan selisih", "Hasil kali dan pangkat", "Hasil bagi dengan syarat penyebut"],
        "Kelima sifat aljabar limit barisan (jumlah, selisih, kelipatan, hasil kali, hasil bagi) menuntut limit "
        "bagian-bagiannya ada dan, untuk hasil bagi, penyebutnya tidak menuju nol.",
        "Uraikan barisan menjadi bagian-bagian, periksa syarat tiap sifat, lalu gabungkan hasilnya.",
        "Contoh: (3 + 1/n)(2 − 1/n²)/(1 + 1/n) → 3 · 2/1 = 6. Latihan: hitung limit (n² + 1)/(n² + n) · (1 − 1/n).",
        "Pembahasan tidak mengulang bukti sifat-sifat ini; rujukannya ada pada Bab 6.",
        "Subbab ini merangkum Bab 6 dan menjadi bekal perhitungan pada Subbab C serta Bab 14.",
        "Memakai sifat hasil bagi padahal penyebutnya menuju nol.",
        S2,
    ),
    s(
        "Sifat urutan dan apitan",
        "Pembaca mampu memilih antara sifat urutan dan teorema apit sesuai bentuk barisan.",
        ["Ketaksamaan suku", "Pengapit dengan limit sama", "Peran nilai mutlak"],
        "Sifat urutan memindahkan ketaksamaan suku ke limit, sedangkan teorema apit menetapkan nilai limit dari dua "
        "pengapit. Keduanya berbeda fungsi: yang satu membandingkan, yang lain menetapkan.",
        "Periksa apakah bentuknya dapat dibandingkan atau perlu diapit, pilih sifatnya, lalu jalankan langkah yang sesuai.",
        "Contoh: barisan (−1)^n/n butuh apitan, sedangkan 1 − 1/n cukup dengan sifat urutan. Latihan: tentukan metode "
        "untuk sin(n)/n².",
        "Pembahasan tidak menuntut pemakaian keduanya sekaligus; contoh dipilih agar salah satunya jelas lebih tepat.",
        "Subbab ini merangkum Bab 5 dan Bab 11 serta menjadi bekal pemilihan alat pada Bab 14.",
        "Memakai sifat urutan pada barisan berayun sehingga tanda ketaksamaannya tidak sah.",
        S1,
    ),
    s(
        "Sifat keberadaan tanpa nilai",
        "Pembaca mampu membedakan pernyataan keberadaan limit dari pernyataan nilai limit.",
        ["Teorema monoton terbatas", "Bolzano-Weierstrass", "Ciri Cauchy"],
        "Ada tiga alat yang menjamin keberadaan limit tanpa memberi nilainya: teorema barisan monoton terbatas, "
        "Bolzano-Weierstrass untuk sub-barisan, dan ciri Cauchy. Nilai limitnya dicari dengan alat lain.",
        "Tentukan pertanyaannya: keberadaan atau nilai. Bila keberadaan, pilih salah satu dari tiga alat; bila nilai, "
        "pakai aritmetika limit atau titik tetap.",
        "Contoh: barisan 1 − 1/n dijamin konvergen oleh teorema monoton terbatas, sedangkan nilainya 1 diperoleh dari "
        "aritmetika limit. Latihan: tentukan alat untuk menjamin keberadaan limit barisan a_{n+1} = (a_n + 3)/2.",
        "Pembahasan tidak membuktikan ketiga alat; rujukannya tersebar pada Bab 4 dan Bab 12.",
        "Subbab ini merangkum Bab 4 dan Bab 12 serta menyambung ke latihan bukti pada Bab 15.",
        "Menyimpulkan nilai limit dari teorema yang hanya menjamin keberadaannya.",
        S4,
    ),
    s(
        "Peta sifat dalam satu tabel kerja",
        "Pembaca mampu memakai daftar sifat sebagai daftar periksa saat menghadapi barisan baru.",
        ["Daftar periksa bentuk", "Sifat yang cocok", "Syarat yang harus dipenuhi"],
        "Daftar kerja memuat bentuk barisan, sifat yang dipakai, dan syaratnya. Pemakaian daftar ini mengurangi "
        "kekeliruan memilih alat dan membuat alasan tiap langkah dapat diperiksa.",
        "Kenali bentuk barisan, cari barisnya pada tabel, penuhi syaratnya, lalu tuliskan langkah beserta sifat yang dipakai.",
        "Contoh: bentuk rasional memakai sifat hasil bagi dengan syarat penyebut tidak nol; bentuk berayun memakai "
        "apitan. Latihan: susun tabel kecil untuk lima barisan pilihan sendiri.",
        "Pembahasan tidak memuat kasus bentuk tak tentu; kasus itu dibahas tersendiri pada Bab 14.",
        "Subbab ini menutup Bab 13 dan menjadi bekal langsung bagi Bab 14 serta Bab 19.",
        "Memakai sifat tanpa menuliskan syaratnya sehingga kesalahan tidak terlihat saat diperiksa.",
        S2,
    ),
)
