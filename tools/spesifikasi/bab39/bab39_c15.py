# -*- coding: utf-8 -*-
"""bab39_c15.py — Bab 15 Buku 39: Teorema Dasar Kalkulus: Bukti dari Sifat Kelengkapan."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.3 teorema dasar kalkulus."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §7.5 teorema dasar kalkulus."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Fundamental Theorem*, kedua bagian teorema dasar."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 teorema dasar kalkulus."

BAB = bab(
    "Teorema Dasar Kalkulus: Bukti dari Sifat Kelengkapan",
    "Bab ini membuktikan kedua bagian teorema dasar kalkulus dari landasan yang sudah dibangun, yaitu kelengkapan, kekontinuan, dan "
    "integrabilitas Riemann.",
    "Pembahasan dibatasi pada fungsi kontinu di selang tertutup. Perluasan ke fungsi yang terintegralkan tetapi tidak kontinu "
    "hanya disebut sebagai catatan.",
    s(
        "Fungsi akumulasi dan turunannya",
        "Pembaca mampu membuktikan bagian pertama teorema dasar kalkulus.",
        ["Fungsi akumulasi", "Hasil bagi beda", "Nilai di titik"],
        "Bagian pertama menyatakan bahwa fungsi akumulasi dari fungsi kontinu terdiferensiasi dan turunannya sama dengan fungsi "
        "aslinya. Pembuktiannya menaksir hasil bagi bedanya dengan nilai fungsi di titik itu.",
        "Susun fungsi akumulasinya, taksir hasil bagi bedanya, gunakan kekontinuan fungsinya, lalu simpulkan turunannya.",
        "Contoh: fungsi akumulasi dari fungsi identitas memiliki turunan yang sama dengan fungsi identitas itu. Latihan: tentukan "
        "turunan fungsi akumulasi dari fungsi kuadrat.",
        "Pembahasan tidak membahas fungsi akumulasi dengan batas bawah berubah; batas bawah tetap dipakai.",
        "Subbab ini melanjutkan integrabilitas Bab 14 dan menjadi bagian pertama teorema.",
        "Menaksir hasil bagi beda dengan nilai fungsi di titik ujung, bukan di titik dalam selangnya.",
        S3,
    ),
    s(
        "Bagian kedua dan pemakaian antiturunan",
        "Pembaca mampu membuktikan bagian kedua teorema dasar kalkulus.",
        ["Antiturunan", "Selisih nilai ujung", "Pembuktian"],
        "Bagian kedua menyatakan bahwa integral fungsi kontinu sama dengan selisih nilai antiturunannya di kedua ujung selang. "
        "Pembuktiannya memakai bagian pertama dan akibat bahwa dua antiturunan hanya berbeda konstanta.",
        "Ambil antiturunannya, gunakan akibat selisih konstan, lalu hitung selisih nilai di kedua ujungnya.",
        "Contoh: integral fungsi identitas dari nol sampai satu bernilai setengah, sesuai selisih nilai antiturunannya. Latihan: "
        "hitung integral fungsi kuadrat dari nol sampai dua dengan cara yang sama.",
        "Pembahasan tidak membahas antiturunan yang sulit dicari; kasus elementer dipakai.",
        "Subbab ini melanjutkan Subbab A dan akibat Bab 10.",
        "Menghitung selisih dengan urutan terbalik sehingga tandanya keliru.",
        S1,
    ),
    s(
        "Ketergantungan pada kelengkapan",
        "Pembaca mampu menelusuri ketergantungan teorema dasar kalkulus pada kelengkapan.",
        ["Rantai bukti", "Teorema perantara", "Akar kelengkapan"],
        "Teorema dasar kalkulus bergantung pada integrabilitas, kekontinuan, teorema nilai ekstrem, dan akhirnya kelengkapan. "
        "Penelusuran rantai itu menunjukkan bahwa hasil akhir kalkulus berdiri di atas aksioma pertama buku ini.",
        "Daftar teorema perantaranya, susun urutannya, lalu hubungkan dengan kelengkapan sebagai akarnya.",
        "Contoh: bagian pertama bergantung pada kriteria keterintegralkan dan kekontinuan seragam pada selang tertutup. Latihan: "
        "susun rantai untuk bagian kedua.",
        "Pembahasan tidak membahas seluruh rantai secara rinci; urutan utamanya yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A dan B serta Bab 1.",
        "Memakai teorema nilai antara untuk membuktikan kelengkapan sehingga rantainya melingkar.",
        S2,
    ),
    s(
        "Pemakaian pada perhitungan integral",
        "Pembaca mampu memakai teorema dasar kalkulus untuk menghitung integral secara sah.",
        ["Antiturunan elementer", "Batas selang", "Pemeriksaan hasil"],
        "Perhitungan integral dengan antiturunan menjadi sah karena teorema dasar kalkulus. Hasilnya diperiksa dengan menaksir "
        "nilainya lewat jumlah atas dan bawah.",
        "Cari antiturunannya, hitung selisihnya di kedua ujung, lalu periksa dengan taksiran jumlah.",
        "Contoh: integral fungsi kuadrat dari nol sampai satu bernilai sepertiga, terletak antara jumlah bawah 0,21875 dan jumlah "
        "atas 0,46875 dengan empat bagian. Latihan: periksa integral fungsi identitas dengan cara yang sama.",
        "Pembahasan tidak membahas teknik integrasi lanjutan; antiturunan elementer dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi penerapan.",
        "Memakai antiturunan yang turunannya bukan fungsi aslinya sehingga hasilnya keliru.",
        S4,
    ),
    s(
        "Batas teorema dan catatan perluasan",
        "Pembaca mampu menyebutkan batas teorema dasar kalkulus yang dipakai.",
        ["Fungsi kontinu", "Selang tertutup", "Perluasan yang tidak dibahas"],
        "Teorema yang dibuktikan dibatasi pada fungsi kontinu di selang tertutup. Perluasan ke fungsi yang terintegralkan tetapi "
        "tidak kontinu hanya disebut sebagai catatan tanpa bukti.",
        "Periksa syarat fungsinya, periksa selangnya, lalu tentukan apakah teoremanya berlaku.",
        "Contoh: fungsi dengan satu lompatan masih terintegralkan, tetapi bagian pertama teorema tidak berlaku di titik lompatan. "
        "Latihan: sebutkan dua syarat yang tidak boleh dilanggar.",
        "Pembahasan tidak membuktikan perluasan itu; batasnya yang ditandai.",
        "Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16.",
        "Memakai bagian pertama teorema pada fungsi yang tidak kontinu di titik yang diperiksa.",
        S1,
    ),
)
