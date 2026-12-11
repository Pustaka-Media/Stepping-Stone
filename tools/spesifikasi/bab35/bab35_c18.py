# -*- coding: utf-8 -*-
"""bab35_c18.py — Bab 18 Buku 35: Jembatan ke PDB Orde Lebih Tinggi dan Sistem."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan orde lebih tinggi sebagai lanjutan."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pengantar orde dua dan arah lanjutan."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, hubungan orde dua dengan sistem orde satu."
S4 = "Paul's Online Math Notes, *Differential Equations — Second Order DE's*, pengantar orde dua dan syarat awalnya."

BAB = bab(
    "Jembatan ke PDB Orde Lebih Tinggi dan Sistem",
    "Bab ini menyiapkan pembaca untuk Buku 36 dan Buku 37: menjelaskan apa yang berubah ketika orde naik, dan bagaimana satu "
    "persamaan orde dua dapat ditulis sebagai dua persamaan orde satu.",
    "Pembahasan bersifat pengantar. Metode penyelesaian orde tinggi tidak diturunkan di sini, melainkan pada Buku 36.",
    s(
        "Apa yang berubah ketika orde naik",
        "Pembaca mampu menjelaskan perbedaan pokok antara persamaan orde satu dan orde dua.",
        ["Dua konstanta", "Dua syarat awal", "Perilaku berosilasi"],
        "Persamaan orde dua memuat turunan kedua sehingga solusi umumnya memiliki dua konstanta dan menuntut dua syarat awal. "
        "Perilakunya dapat berosilasi, sesuatu yang tidak muncul pada orde satu.",
        "Periksa orde tertinggi, hitung jumlah konstanta, lalu tentukan jumlah syarat awal yang diperlukan.",
        "Contoh: y'' + y = 0 memiliki solusi umum dengan dua konstanta sehingga memerlukan y(0) dan y'(0). Latihan: tentukan "
        "jumlah syarat untuk persamaan orde tiga.",
        "Pembahasan tidak membahas metode penyelesaian orde dua; hanya ciri umumnya.",
        "Subbab ini menutup rangkaian orde satu dan membuka orde tinggi.",
        "Memberi satu syarat awal pada persamaan orde dua sehingga solusinya belum tertentu.",
        S3,
    ),
    s(
        "Menuliskan persamaan orde dua sebagai sistem orde satu",
        "Pembaca mampu mengubah satu persamaan orde dua menjadi dua persamaan orde satu.",
        ["Peubah baru", "Hubungan turunan", "Sistem yang setara"],
        "Persamaan orde dua dapat ditulis sebagai sistem dua persamaan orde satu dengan menetapkan peubah baru untuk turunan "
        "pertama. Sistem itu setara dengan persamaan asalnya.",
        "Tetapkan peubah baru, tulis turunannya, susun sistemnya, lalu periksa kesetaraannya.",
        "Contoh: y'' + y = 0 menjadi y' = v dan v' = −y. Latihan: ubah y'' + 2y' + y = 0 menjadi sistem.",
        "Pembahasan tidak menyelesaikan sistemnya; hanya penulisan ulang yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Buku 37.",
        "Menetapkan peubah baru tanpa menuliskan turunannya sehingga sistemnya tidak lengkap.",
        S4,
    ),
    s(
        "Mengapa sistem diperlukan",
        "Pembaca mampu menjelaskan keadaan yang menuntut sistem persamaan, bukan satu persamaan.",
        ["Besaran yang saling terkait", "Model dua populasi", "Model mekanis"],
        "Sistem diperlukan ketika beberapa besaran saling memengaruhi sehingga laju tiap besaran bergantung pada besaran lain. "
        "Model dua populasi dan model mekanis dengan beberapa massa termasuk keadaan itu.",
        "Periksa jumlah besaran yang saling terkait, bila lebih dari satu susun sistem, lalu tentukan syarat awalnya.",
        "Contoh: model pemangsa dan mangsa menuntut dua persamaan yang saling bergantung. Latihan: sebutkan satu gejala lain "
        "yang menuntut sistem.",
        "Pembahasan tidak membahas penyelesaian sistem; hanya perlunya sistem yang dijelaskan.",
        "Subbab ini melanjutkan Subbab B dan menjadi alasan Buku 37.",
        "Memaksakan model satu besaran pada gejala yang jelas melibatkan dua besaran.",
        S2,
    ),
    s(
        "Membaca hasil orde tinggi secara kualitatif",
        "Pembaca mampu menjelaskan cara membaca perilaku solusi orde tinggi tanpa menyelesaikannya.",
        ["Nilai keseimbangan", "Arah gerak", "Osilasi"],
        "Pembacaan kualitatif pada orde tinggi memakai gagasan yang sama seperti orde satu: titik keseimbangan dan arah gerak "
        "di sekitarnya. Perbedaannya, gerak dapat berputar mengelilingi keseimbangan.",
        "Tentukan keseimbangan, periksa arah gerak di sekitarnya, lalu simpulkan apakah solusinya menuju, menjauh, atau "
        "berputar.",
        "Contoh: pada sistem dari y'' + y = 0, solusi berputar mengelilingi titik asal tanpa menuju atau menjauh. Latihan: "
        "tentukan arah putaran untuk sistem hasil Subbab B.",
        "Pembahasan tidak membahas klasifikasi keseimbangan secara formal; gambaran kualitatifnya yang diberikan.",
        "Subbab ini melanjutkan pembacaan medan Bab 8 dan menjadi bekal Buku 37.",
        "Menganggap semua solusi orde tinggi menuju keseimbangan seperti pada orde satu.",
        S1,
    ),
    s(
        "Menyiapkan daftar pertanyaan sebelum lanjut",
        "Pembaca mampu menyusun daftar pertanyaan yang perlu dijawab sebelum mempelajari orde tinggi.",
        ["Jumlah syarat awal", "Bentuk solusi", "Pemeriksaan"],
        "Daftar pertanyaan itu memuat jumlah syarat awal yang diperlukan, bentuk solusi yang diharapkan, dan cara memeriksa "
        "jawaban. Daftar tersebut memudahkan peralihan ke Buku 36.",
        "Tulis ketiga pertanyaan, jawab dengan bekal buku ini, lalu tandai yang belum terjawab sebagai bahan Buku 36.",
        "Contoh: pertanyaan tentang cara menentukan dua konstanta dijawab oleh dua syarat awal. Latihan: susun daftar untuk "
        "satu persamaan pilihan.",
        "Pembahasan tidak menjawab pertanyaan orde tinggi; daftar disiapkan sebagai bekal.",
        "Subbab ini menutup Bab 18 dan menyambung ke studi kasus Bab 19.",
        "Melanjutkan ke orde tinggi tanpa menyadari bahwa jumlah syarat awalnya berbeda.",
        S3,
    ),
)
