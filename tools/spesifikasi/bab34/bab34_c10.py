# -*- coding: utf-8 -*-
"""bab34_c10.py — Bab 10 Buku 34: Identitas Parseval dan Energi Sinyal."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 identitas Parseval pada deret Fourier."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, tafsiran energi dan contoh Parseval."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan jumlah kuadrat koefisien."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 gagasan jumlah kuadrat sebagai pembanding."

BAB = bab(
    "Identitas Parseval dan Energi Sinyal",
    "Bab ini menyatakan identitas Parseval yang menghubungkan energi fungsi pada satu periode dengan jumlah kuadrat "
    "koefisiennya, lalu memakainya menjumlahkan deret bilangan.",
    "Perhitungan dilakukan pada periode 2π. Tafsiran energi dipakai sebagai bahasa, tanpa pengembangan teori sinyal yang "
    "menjadi milik cabang lain.",
    s(
        "Energi fungsi pada satu periode",
        "Pembaca mampu menghitung energi fungsi pada satu periode.",
        ["Integral kuadrat fungsi", "Pembagi periode", "Tafsiran rata-rata kuadrat"],
        "Energi fungsi pada satu periode diukur sebagai integral kuadrat fungsi pada periode itu. Nilai itu menyatakan "
        "seberapa besar simpangan fungsi dari nol secara keseluruhan.",
        "Kuadratkan fungsi, integrasikan pada satu periode, lalu bagi dengan panjang periodenya bila rata-rata yang "
        "diinginkan.",
        "Contoh: gelombang persegi bernilai 1 dan −1 memiliki energi rata-rata 1 pada satu periode. Latihan: hitung energi "
        "rata-rata fungsi sin x.",
        "Pembahasan tidak membahas satuan fisis energi; istilah dipakai sebagai ukuran matematis.",
        "Subbab ini melanjutkan deret dan koefisien Bab 3 sampai Bab 8 dan membuka identitas Parseval.",
        "Mengintegralkan fungsi, bukan kuadratnya, sehingga hasilnya selalu nol untuk fungsi ganjil.",
        S2,
    ),
    s(
        "Identitas Parseval untuk periode 2π",
        "Pembaca mampu menuliskan identitas Parseval dan menerapkannya pada contoh.",
        ["Kuadrat suku tetap", "Jumlah kuadrat koefisien", "Faktor seperdua"],
        "Identitas Parseval menyatakan energi rata-rata fungsi sama dengan kuadrat suku tetap ditambah setengah jumlah kuadrat "
        "seluruh koefisien kosinus dan sinus.",
        "Hitung energi rata-rata fungsi, hitung ruas kanan dari koefisien, lalu periksa kesamaan keduanya.",
        "Contoh: untuk gelombang persegi, ruas kanan memberi 1 sesuai energi rata-ratanya. Latihan: periksa identitas itu "
        "untuk fungsi x².",
        "Pembahasan tidak membuktikan identitas; pemakaiannya yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus utama bab ini.",
        "Lupa faktor seperdua pada jumlah kuadrat sehingga hasilnya dua kali terlalu besar.",
        S1,
    ),
    s(
        "Menjumlahkan deret bilangan lewat Parseval",
        "Pembaca mampu memakai Parseval untuk memperoleh jumlah deret bilangan.",
        ["Koefisien yang diketahui", "Penyusunan persamaan", "Penyelesaian deret"],
        "Karena koefisien Fourier sudah diketahui, Parseval memberi persamaan yang memuat jumlah deret bilangan. Persamaan "
        "itu dapat diselesaikan untuk memperoleh nilai deretnya.",
        "Tulis identitas dengan koefisien yang diketahui, susun persamaannya, lalu selesaikan untuk deret yang dicari.",
        "Contoh: gelombang persegi memberi jumlah 1 + 1/9 + 1/25 + … = π²/8. Latihan: pakai fungsi x untuk memperoleh deret "
        "lain.",
        "Pembahasan tidak membahas pembenaran penukaran jumlah dan integral; hal itu diterima sebagai bagian identitas.",
        "Subbab ini melanjutkan Subbab B dan menjadi kegunaan khas Parseval.",
        "Menyusun persamaan dengan koefisien yang salah indeks sehingga deret yang diperoleh keliru.",
        S3,
    ),
    s(
        "Tafsiran energi sebagai sebaran koefisien",
        "Pembaca mampu menjelaskan bagaimana energi tersebar pada harmonik.",
        ["Sebaran per harmonik", "Harmonik dominan", "Penjumlahan seluruh harmonik"],
        "Setiap harmonik menyumbang energi sebesar setengah kuadrat koefisiennya. Harmonik dengan koefisien besar mendominasi "
        "energi, sedangkan harmonik kecil hampir tidak berpengaruh.",
        "Hitung sumbangan energi tiap harmonik, bandingkan besarnya, lalu tentukan harmonik yang dominan.",
        "Contoh: pada gelombang persegi, harmonik pertama menyumbang sekitar 0,81 dari total energi pada deret yang sudah ditulis. Latihan: hitung sumbangan "
        "harmonik ketiga.",
        "Pembahasan tidak membahas kerapatan spektrum; hanya sebaran pada harmonik diskret.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran praktis.",
        "Mengira harmonik pertama selalu menyumbang seluruh energi.",
        S4,
    ),
    s(
        "Memakai Parseval sebagai pemeriksaan",
        "Pembaca mampu memakai Parseval untuk memeriksa kebenaran koefisien hasil hitung.",
        ["Kesamaan dua ruas", "Penyimpangan kecil", "Penelusuran kesalahan"],
        "Bila koefisien hasil hitung benar, kedua ruas Parseval hampir sama. Penyimpangan besar menandakan ada koefisien yang "
        "keliru atau terlewat.",
        "Hitung kedua ruas, bandingkan, lalu telusuri koefisien yang mungkin keliru bila selisihnya besar.",
        "Contoh: fungsi x² pada −π sampai π memberi kedua ruas 38,96 sehingga koefisiennya terverifikasi. Latihan: periksa "
        "satu deret hasil hitung sendiri.",
        "Pembahasan tidak menetapkan ambang penyimpangan; perbandingan besarnya selisih dipakai sebagai penilaian.",
        "Subbab ini menutup Bab 10 dan menyambung ke fenomena Gibbs Bab 11.",
        "Mengabaikan selisih besar karena dianggap kesalahan pembulatan.",
        S1,
    ),
)
