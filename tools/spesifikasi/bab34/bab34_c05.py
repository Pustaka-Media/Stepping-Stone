# -*- coding: utf-8 -*-
"""bab34_c05.py — Bab 5 Buku 34: Deret Fourier Fungsi Ganjil dan Genap."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 penyederhanaan deret untuk fungsi ganjil dan genap."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh fungsi ganjil dan genap."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 simetri fungsi dan integralnya."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, penggunaan simetri untuk mempercepat perhitungan koefisien."

BAB = bab(
    "Deret Fourier Fungsi Ganjil dan Genap",
    "Bab ini menunjukkan bagaimana simetri fungsi menghapus separuh perhitungan koefisien, sehingga deretnya hanya memuat "
    "sinus atau hanya memuat kosinus.",
    "Pembahasan berlaku untuk selang simetris di sekitar nol. Fungsi yang tidak memiliki simetri dibahas sebagai pembanding "
    "pada subbab terakhir.",
    s(
        "Fungsi ganjil dan deret sinus saja",
        "Pembaca mampu mengenali fungsi ganjil dan menyusun deretnya tanpa suku kosinus.",
        ["Syarat f(−x) = −f(x)", "Koefisien kosinus nol", "Suku tetap nol"],
        "Fungsi ganjil memenuhi f(−x) = −f(x) sehingga hasil kalinya dengan kosinus menjadi fungsi ganjil dan berintegral "
        "nol. Deretnya karena itu hanya memuat suku sinus.",
        "Periksa syarat keganjilan, simpulkan koefisien kosinus nol, lalu hitung hanya koefisien sinus.",
        "Contoh: f(x) = x pada −π sampai π adalah fungsi ganjil sehingga deretnya hanya memuat sinus. Latihan: periksa apakah "
        "x³ juga ganjil dan hitung koefisien sinus pertamanya.",
        "Pembahasan tidak membahas fungsi ganjil yang terdefinisi pada selang tak simetris; kesimetrian dianggap syarat.",
        "Subbab ini melanjutkan periode umum Bab 4 dan menjadi penyederhanaan pertama.",
        "Menyimpulkan fungsi ganjil dari grafik setengah selang saja tanpa memeriksa seluruh selang.",
        S3,
    ),
    s(
        "Fungsi genap dan deret kosinus saja",
        "Pembaca mampu mengenali fungsi genap dan menyusun deretnya tanpa suku sinus.",
        ["Syarat f(−x) = f(x)", "Koefisien sinus nol", "Suku tetap boleh ada"],
        "Fungsi genap memenuhi f(−x) = f(x) sehingga hasil kalinya dengan sinus menjadi ganjil dan berintegral nol. Deretnya "
        "hanya memuat suku tetap dan suku kosinus.",
        "Periksa syarat kegenapan, simpulkan koefisien sinus nol, lalu hitung suku tetap dan koefisien kosinus.",
        "Contoh: f(x) = x² pada −π sampai π adalah fungsi genap dengan deret kosinus saja. Latihan: hitung koefisien kosinus "
        "kedua fungsi itu.",
        "Pembahasan tidak membahas fungsi genap yang tidak kontinu; contoh diambil dari fungsi mulus.",
        "Subbab ini melanjutkan Subbab A dan menjadi pasangan penyederhanaannya.",
        "Mengira fungsi genap tidak memiliki suku tetap sehingga rata-ratanya diabaikan.",
        S2,
    ),
    s(
        "Menghitung integral pada setengah selang",
        "Pembaca mampu memakai simetri untuk menghitung integral pada setengah selang saja.",
        ["Penggandaan integral", "Setengah selang", "Penghematan kerja"],
        "Untuk fungsi genap, integral pada selang simetris sama dengan dua kali integral pada setengah selang. Untuk fungsi "
        "ganjil, integralnya nol sehingga perhitungan dapat dilewati.",
        "Periksa paritas fungsi, gandakan integral setengah selang bila genap, lalu lanjutkan perhitungan koefisien.",
        "Contoh: koefisien kosinus x² dapat dihitung sebagai dua kali integral dari 0 sampai π. Latihan: hitung koefisien "
        "sinus x³ dengan cara yang sama.",
        "Pembahasan tidak membahas fungsi yang hanya genap pada sebagian selang; paritas dianggap menyeluruh.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi jalan pintas hitung.",
        "Menggandakan integral fungsi ganjil sehingga hasilnya menjadi dua kali nilai yang seharusnya nol.",
        S4,
    ),
    s(
        "Membaca deret dari grafik fungsi",
        "Pembaca mampu menebak bentuk deret hanya dengan memeriksa grafik fungsi.",
        ["Simetri grafik", "Nilai rata-rata", "Bentuk deret dugaan"],
        "Grafik yang simetris terhadap titik asal menandakan fungsi ganjil sehingga deretnya hanya sinus. Grafik yang "
        "simetris terhadap sumbu tegak menandakan fungsi genap sehingga deretnya hanya kosinus.",
        "Periksa simetri grafik, tentukan nilai rata-ratanya, lalu tulis bentuk deret dugaannya sebelum menghitung.",
        "Contoh: gelombang gigi gergaji yang simetris terhadap titik asal memiliki deret sinus saja. Latihan: tentukan bentuk "
        "deret untuk grafik yang simetris terhadap sumbu tegak.",
        "Pembahasan tidak membahas grafik yang setengah simetris; bentuk deretnya dianggap mengikuti simetri menyeluruh.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi pemeriksaan cepat.",
        "Menyimpulkan simetri dari satu potong grafik tanpa memeriksa seluruh periode.",
        S1,
    ),
    s(
        "Fungsi tanpa simetri dan konsekuensinya",
        "Pembaca mampu menjelaskan mengapa fungsi tanpa simetri memerlukan kedua jenis suku.",
        ["Tidak ganjil tidak genap", "Kedua koefisien terpakai", "Beban hitung"],
        "Fungsi tanpa simetri tidak memenuhi syarat ganjil maupun genap sehingga deretnya memuat suku tetap, kosinus, dan "
        "sinus. Beban perhitungannya karena itu paling besar.",
        "Periksa kedua syarat simetri, bila keduanya gagal hitung seluruh koefisien, lalu periksa dengan nilai di satu titik.",
        "Contoh: fungsi yang bernilai 1 pada selang 0 sampai π dan 2 pada selang −π sampai 0 tidak memiliki simetri. Latihan: "
        "tentukan koefisien mana yang perlu dihitung untuk fungsi itu.",
        "Pembahasan tidak membahas penguraian fungsi tak simetris menjadi bagian ganjil dan genap; hal itu disebut sebagai "
        "kemungkinan.",
        "Subbab ini melanjutkan Subbab D dan menyambung ke syarat kekonvergenan Bab 6.",
        "Memaksa fungsi tak simetris masuk ke deret sinus saja lalu menyimpulkan hasilnya salah.",
        S2,
    ),
    s(
        "Memakai simetri untuk memeriksa hasil",
        "Pembaca mampu memakai simetri sebagai pemeriksaan hasil perhitungan koefisien.",
        ["Koefisien yang harus nol", "Pemeriksaan tanda", "Penelusuran kesalahan"],
        "Bila fungsi ganjil tetapi perhitungan memberi koefisien kosinus tidak nol, ada kesalahan pada perhitungan. "
        "Pemeriksaan ini murah dan menangkap kekeliruan tanda maupun batas integral.",
        "Catat koefisien yang seharusnya nol, bandingkan dengan hasil hitung, lalu telusuri kesalahan bila tidak sesuai.",
        "Contoh: koefisien kosinus x yang tidak nol menandakan batas integral tertukar. Latihan: susun pemeriksaan untuk satu "
        "fungsi pilihan.",
        "Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan manual dianggap cukup.",
        "Subbab ini menutup Bab 5 setelah fungsi tanpa simetri dibahas.",
        "Mengabaikan koefisien yang seharusnya nol karena dianggap pembulatan kecil.",
        S3,
    ),
)
