# -*- coding: utf-8 -*-
"""bab24_c19.py — Bab 19 Buku 24: Latihan Aplikasi Lintas Topik."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan campuran."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 soal campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Mixed Line Integral Problems*."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Parametrisasi Lintasan dan Perhitungan Kerja",
    "Bab ini menyajikan soal yang menuntut pemilihan cepat antara kerja, sirkulasi, dan estimasi.",
    "Tanpa soal yang memerlukan fungsi potensial; soal potensial ada pada Buku 25 Bab 7.",
    s(
        "Soal pemilihan bacaan",
        "Pembaca mampu memilih bacaan, lalu menjelaskan dasarnya pada soal cerita.",
        ["Kata kunci lintasan terbuka dan tertutup", "Pemilihan kerja atau sirkulasi", "Contoh dua soal cerita"],
        "Soal cerita memuat kata kunci yang menunjukkan jenis lintasannya. Kata kunci itu dipakai memilih bacaan kerja atau "
        "sirkulasi.",
        "Pertama baca soal ceritanya, lalu tandai kata kunci lintasannya, kemudian pilih bacaannya, misalnya dua soal cerita.",
        "Contoh: soal tentang benda yang berpindah tempat dibaca sebagai kerja, sedangkan soal tentang satu putaran penuh dibaca "
        "sebagai sirkulasi. Latihan: pilih bacaan untuk soal tentang kipas yang berputar satu kali.",
        "Pembahasan tidak membahas soal fluks; fluks dibahas pada Buku 21 Bab 8.",
        "Subbab ini memakai tinjauan Bab 17 dan tafsir kerja Bab 2.",
        "Memilih sirkulasi untuk lintasan terbuka karena medannya berputar.",
        S1,
    ),
    s(
        "Soal pemilihan parameterisasi",
        "Pembaca mampu memilih parameterisasi, lalu menjelaskan alasan pemilihannya.",
        ["Kurva grafik dengan parameter x", "Lingkaran dengan parameter sudut", "Contoh dua kurva berbeda"],
        "Bentuk kurva menentukan pilihan parameterisasi: grafik fungsi memakai x, sedangkan lingkaran memakai sudut. Pilihan itu "
        "menjaga turunan parameternya tetap sederhana.",
        "Pertama kenali bentuk kurvanya, lalu pilih parameternya, kemudian hitung turunannya, misalnya parabola dan lingkaran.",
        "Contoh: parabola y = x² diparameterisasi dengan x, sedangkan lingkaran jari-jari 2 dengan sudut. Latihan: pilih "
        "parameterisasi untuk elips.",
        "Pembahasan tidak membahas parameterisasi alternatif yang lebih rumit; pilihan dibatasi dua bentuk itu.",
        "Subbab ini memakai pemilihan lintasan Bab 11 dan kurva parametrik Buku 21 Bab 1.",
        "Memakai parameter sudut untuk kurva yang bukan lingkaran.",
        S2,
    ),
    s(
        "Soal estimasi sebelum hitung",
        "Pembaca mampu menaksir hasil, lalu memakai taksiran untuk memeriksa jawaban.",
        ["Taksiran tanda hasil", "Taksiran besar hasil", "Contoh medan dan lintasan campuran"],
        "Taksiran tanda dan besar hasil dilakukan sebelum perhitungan. Taksiran itu menjadi pembanding cepat bagi jawaban akhir.",
        "Pertama taksir tandanya, lalu taksir besarnya, kemudian hitung dan bandingkan, misalnya medan dan lintasan campuran.",
        "Contoh: medan ⟨2, 1⟩ pada lintasan berpanjang 3 memberi taksiran antara 0 dan 9, dan hasil hitung 6 sesuai taksiran. "
        "Latihan: taksir hasil medan ⟨−1, 2⟩ pada lintasan berpanjang 4.",
        "Pembahasan tidak membahas taksiran galat; taksiran hanya dipakai sebagai batas kasar.",
        "Subbab ini memakai Subbab A dan verifikasi Bab 18.",
        "Menaksir hasil dari panjang lintasan saja tanpa memperhatikan arah medan.",
        S3,
    ),
    s(
        "Soal lintasan bersegmen dengan medan berbeda",
        "Pembaca mampu menangani medan berbeda per segmen, lalu menjumlahkan hasilnya.",
        ["Medan yang berganti tiap segmen", "Penjumlahan hasil per segmen", "Contoh dua segmen berbeda"],
        "Sebagian soal memakai medan berbeda pada tiap segmen, misalnya medan gaya yang berganti di batas wilayah. Hasilnya "
        "dijumlahkan setelah tiap segmen dihitung dengan medannya sendiri.",
        "Pertama tentukan medan tiap segmen, lalu hitung masing-masing, kemudian jumlahkan hasilnya, misalnya dua segmen berbeda.",
        "Contoh: medan ⟨1, 0⟩ pada segmen pertama berpanjang 2 dan medan ⟨0, 1⟩ pada segmen tegak berpanjang 3 memberi 2 + 3 = 5. "
        "Latihan: hitung bila medan kedua diganti ⟨0, 2⟩.",
        "Pembahasan tidak membahas medan yang berganti di tengah segmen; batas medan selalu berimpit dengan titik segmen.",
        "Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4.",
        "Memakai satu medan untuk seluruh lintasan meski medannya berganti.",
        S1,
    ),
    s(
        "Soal gabungan dan pemeriksaan menyeluruh",
        "Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa hasilnya dengan tiga cara.",
        ["Pemeriksaan satuan, tanda, dan besar", "Penyusunan langkah soal gabungan", "Contoh soal lengkap"],
        "Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui satuan, tanda, dan besar. Ketiga "
        "pemeriksaan itu menangkap kesalahan yang berbeda.",
        "Pertama susun langkahnya, lalu hitung, kemudian periksa dengan tiga cara itu, misalnya soal lengkap.",
        "Contoh: kerja medan ⟨y, x⟩ pada ruas dari (0, 0) ke (1, 2) bernilai 2 dan lolos ketiga pemeriksaan. Latihan: selesaikan "
        "soal medan ⟨x², y²⟩ pada lintasan bersegmen.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Melewati pemeriksaan tanda sehingga hasil negatif ditulis positif.",
        S2,
    ),
    s(
        "Soal dengan arah tempuh yang ditentukan sketsa",
        "Pembaca mampu menetapkan arah dari sketsa, lalu menyesuaikan tanda hasilnya.",
        ["Pembacaan arah dari panah sketsa", "Penyesuaian tanda hasil", "Contoh sketsa berlawanan arah baku"],
        "Sketsa soal sering menetapkan arah tempuh yang berlawanan dengan arah baku. Arah itu harus dibaca dari panahnya lalu dipakai "
        "menyesuaikan tanda hasil.",
        "Pertama baca arah panahnya, lalu hitung dengan arah baku, kemudian sesuaikan tandanya, misalnya sketsa berlawanan arah "
        "baku.",
        "Contoh: sirkulasi baku 2π pada sketsa yang arahnya dibalik menjadi −2π. Latihan: sesuaikan hasil 6 untuk sketsa sebaliknya.",
        "Pembahasan tidak membahas sketsa tiga dimensi; sketsa pada latihan selalu bidang.",
        "Subbab ini memakai Subbab A dan orientasi Bab 9.",
        "Mengabaikan panah sketsa sehingga tanda hasilnya berlawanan.",
        S1,
    ),
)
