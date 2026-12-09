# -*- coding: utf-8 -*-
"""bab34_c17.py — Bab 17 Buku 34: Membaca Spektrum dari Besaran Koefisien."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 gagasan sebaran koefisien pada deret Fourier."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, penyajian amplitudo harmonik sebagai spektrum."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan penurunan besaran koefisien terhadap indeks."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 gagasan suku dominan pada deret."

BAB = bab(
    "Membaca Spektrum dari Besaran Koefisien",
    "Bab ini memperkenalkan cara membaca sebaran koefisien sebagai spektrum: harmonik mana yang besar, seberapa cepat "
    "koefisien menurun, dan apa artinya bagi bentuk gelombang.",
    "Spektrum dibaca dari koefisien deret trigonometri, bukan dari transformasi Fourier. Pengolahan sinyal secara rinci "
    "berada di cabang lain.",
    s(
        "Menyusun daftar amplitudo harmonik",
        "Pembaca mampu menyusun daftar amplitudo harmonik dari koefisien deret.",
        ["Amplitudo gabungan", "Indeks harmonik", "Penyusunan tabel"],
        "Amplitudo tiap harmonik diperoleh dengan menggabungkan koefisien kosinus dan sinus yang berindeks sama. Daftar itu "
        "disusun menurut indeks dan menjadi bahan pembacaan spektrum.",
        "Hitung amplitudo gabungan tiap indeks, susun tabelnya, lalu urutkan menurut indeks.",
        "Contoh: pada gelombang persegi, amplitudo harmonik pertama 1,2732 dan ketiga 0,4244. Latihan: susun daftar untuk "
        "gelombang gigi gergaji.",
        "Pembahasan tidak memakai notasi akar kuadrat jumlah kuadrat secara formal; penggabungan dijelaskan lewat contoh.",
        "Subbab ini melanjutkan koefisien Bab 3 dan menjadi dasar pembacaan spektrum.",
        "Menjumlahkan amplitudo kosinus dan sinus secara langsung, padahal keduanya digabungkan secara geometris.",
        S2,
    ),
    s(
        "Laju penurunan koefisien",
        "Pembaca mampu menjelaskan bagaimana laju penurunan koefisien menentukan kemulusan gelombang.",
        ["Penurunan 1/n", "Penurunan 1/n²", "Hubungan dengan kemulusan"],
        "Koefisien yang menurun secepat 1/n menandakan gelombang berloncatan, sedangkan penurunan 1/n² menandakan gelombang "
        "yang menerus tetapi turunannya berloncatan. Makin cepat penurunannya, makin mulus gelombangnya.",
        "Periksa pola penurunan koefisien, bandingkan dengan 1/n atau 1/n², lalu simpulkan kemulusan gelombangnya.",
        "Contoh: gelombang persegi menurun secepat 1/n sedangkan gelombang segitiga menurun secepat 1/n², sehingga gelombang "
        "segitiga lebih mulus. Latihan: tentukan kemulusan gelombang yang koefisiennya menurun 1/n³.",
        "Pembahasan tidak membuktikan hubungan itu secara umum; pola dibaca dari contoh yang dibahas.",
        "Subbab ini melanjutkan Subbab A dan menjadi tafsiran kemulusan.",
        "Menyimpulkan kemulusan dari besar koefisien pertama saja tanpa memeriksa pola penurunannya.",
        S3,
    ),
    s(
        "Membaca harmonik dominan",
        "Pembaca mampu menentukan harmonik dominan dan menjelaskan pengaruhnya pada bentuk gelombang.",
        ["Amplitudo terbesar", "Sumbangan bentuk", "Contoh pembanding"],
        "Harmonik dengan amplitudo terbesar menyumbang bentuk gelombang paling banyak. Menghapus harmonik itu mengubah bentuk "
        "gelombang jauh lebih besar daripada menghapus harmonik kecil.",
        "Urutkan amplitudo, tandai yang terbesar, lalu bandingkan bentuk gelombang dengan dan tanpa harmonik itu.",
        "Contoh: pada gelombang persegi harmonik pertama menyumbang sekitar 0,81 dari energi. Latihan: hitung sumbangan "
        "harmonik ketiga.",
        "Pembahasan tidak membahas analisis sumbangan secara statistik; perbandingan amplitudo dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi tafsiran pentingnya harmonik tertentu.",
        "Menganggap harmonik berindeks besar selalu dominan karena indeksnya besar.",
        S1,
    ),
    s(
        "Spektrum gelombang yang berbeda",
        "Pembaca mampu membandingkan spektrum beberapa gelombang baku.",
        ["Gelombang persegi", "Gelombang gigi gergaji", "Gelombang segitiga"],
        "Gelombang persegi hanya memiliki harmonik ganjil dengan penurunan 1/n, gelombang gigi gergaji memiliki seluruh "
        "harmonik dengan penurunan 1/n, dan gelombang segitiga memiliki harmonik ganjil dengan penurunan 1/n².",
        "Hitung amplitudo beberapa harmonik tiap gelombang, susun tabel pembanding, lalu jelaskan bedanya.",
        "Contoh: gelombang segitiga memiliki amplitudo harmonik ketiga sebesar 1/9 dari harmonik pertama. Latihan: bandingkan "
        "dengan gelombang persegi.",
        "Pembahasan tidak membahas spektrum kontinu; hanya spektrum harmonik diskret.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi pembanding bentuk.",
        "Menyamakan spektrum gelombang persegi dan segitiga karena keduanya hanya memiliki harmonik ganjil.",
        S4,
    ),
    s(
        "Memakai spektrum untuk menaksir jumlah suku",
        "Pembaca mampu memakai spektrum untuk menaksir jumlah suku yang diperlukan mencapai ketelitian tertentu.",
        ["Amplitudo sisa", "Penjumlahan ekor deret", "Perkiraan jumlah suku"],
        "Karena amplitudo harmonik diketahui, besar sisa deret dapat ditaksir dari jumlah amplitudo harmonik yang dibuang. "
        "Taksiran itu dipakai menentukan jumlah suku yang memadai.",
        "Hitung amplitudo harmonik berikutnya, jumlahkan sampai di bawah toleransi, lalu tetapkan jumlah sukunya.",
        "Contoh: pada gelombang persegi, harmonik kesebelas beramplitudo 0,1157 sehingga suku setelahnya dapat diabaikan untuk "
        "ketelitian 0,1. Latihan: tentukan jumlah suku untuk ketelitian 0,05.",
        "Pembahasan tidak memakai batas sisa yang ketat; penjumlahan amplitudo dipakai sebagai taksiran.",
        "Subbab ini melanjutkan Subbab D dan menyambung ke penyajian spektrum.",
        "Mengabaikan ekor deret yang jumlahnya masih di atas toleransi yang diminta.",
        S2,
    ),
    s(
        "Menyajikan spektrum dalam tabel dan gambar batang",
        "Pembaca mampu menyajikan spektrum dalam tabel dan gambar batang sederhana.",
        ["Sumbu indeks", "Tinggi batang", "Pembacaan cepat"],
        "Spektrum disajikan dengan indeks harmonik pada sumbu mendatar dan amplitudo pada sumbu tegak. Penyajian batang "
        "memudahkan pembacaan harmonik dominan tanpa menghitung ulang.",
        "Susun tabel amplitudo, gambar batang pada tiap indeks, lalu tandai harmonik terbesar.",
        "Contoh: spektrum gelombang persegi hanya memiliki batang pada indeks 1, 3, 5, dan seterusnya. Latihan: gambar "
        "spektrum gelombang segitiga.",
        "Pembahasan tidak memakai perangkat lunak penggambar; gambar batang dibuat dengan tangan.",
        "Subbab ini melanjutkan Subbab A sampai D dan menutup Bab 17.",
        "Menggambar batang pada indeks genap untuk gelombang persegi sehingga spektrumnya keliru.",
        S3,
    ),
)
