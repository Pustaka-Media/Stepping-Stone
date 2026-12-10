# -*- coding: utf-8 -*-
"""bab24_c13.py — Bab 13 Buku 24: Kesalahan Umum Integral Garis Medan Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Mistakes with Line Integrals*."

BAB = bab(
    "Kesalahan Umum Integral Garis Medan Vektor",
    "Bab ini menghimpun kesalahan seperti orientasi terbalik dan lupa mengalikan turunan parameter.",
    "Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 dan Buku 27.",
    s(
        "Lupa mengganti dr dengan turunan parameter",
        "Pembaca mampu mengenali unsur yang hilang, lalu memperbaiki penulisannya.",
        ["dr harus diganti r′(t) dt", "Gejala hasil yang berdimensi salah", "Contoh medan ⟨x, y⟩ pada ruas"],
        "Kesalahan tersering adalah menulis F · dr lalu mengintegralkan F terhadap t tanpa mengganti dr. Akibatnya hasilnya "
        "kehilangan satu pangkat parameter dan satuannya tidak sesuai.",
        "Pertama periksa ada tidaknya r′(t), lalu tuliskan ulang integralnya, kemudian hitung kembali, misalnya medan ⟨x, y⟩ pada "
        "ruas.",
        "Contoh: medan ⟨x, y⟩ pada r(t) = (t, t) seharusnya memberi ∫2t dt = 1, bukan ∫2t² dt. Latihan: perbaiki hasil medan ⟨0, x⟩ "
        "pada ruas yang sama.",
        "Pembahasan tidak membahas kesalahan notasi diferensial pada bentuk P dx + Q dy; bentuk itu diperiksa sebagai pembanding.",
        "Subbab ini memakai penilaian Bab 3 dan aturan rantai Buku 10 Bab 2.",
        "Mengintegralkan komponen medan langsung terhadap t tanpa turunan parameternya.",
        S1,
    ),
    s(
        "Orientasi terbalik pada batas parameter",
        "Pembaca mampu memeriksa arah tempuh, lalu memperbaiki batas parameternya.",
        ["Batas yang menurunkan arah", "Tanda hasil yang terbalik", "Contoh ruas dari (1, 0) ke (0, 0)"],
        "Batas parameter yang tidak sesuai arah tempuh membalik tanda hasil. Pemeriksaan arah titik ujungnya menangkap kesalahan itu "
        "sebelum integral dihitung.",
        "Pertama tentukan arah tempuh soal, lalu susun batas parameternya, kemudian periksa tanda hasilnya, misalnya ruas dari (1, 0) "
        "ke (0, 0).",
        "Contoh: medan ⟨1, 0⟩ dari (1, 0) ke (0, 0) bernilai −1, bukan 1. Latihan: perbaiki hasil medan ⟨2, 0⟩ dari (3, 0) ke "
        "(1, 0).",
        "Pembahasan tidak membahas orientasi pada permukaan; aturan itu ada pada Buku 27 Bab 3.",
        "Subbab ini memakai orientasi Bab 9 dan penilaian Bab 3.",
        "Memakai batas 0 sampai 1 untuk semua soal meski arah tempuhnya berlawanan.",
        S2,
    ),
    s(
        "Menukar komponen P dan Q",
        "Pembaca mampu memeriksa pasangan komponen, lalu memperbaiki hasil kali titiknya.",
        ["Pasangan dx dengan P", "Pasangan dy dengan Q", "Contoh medan ⟨x, 2y⟩"],
        "Bentuk P dx + Q dy menuntut pasangan yang tetap antara komponen dan diferensialnya. Menukar pasangan itu mengubah hasil "
        "integral meski bentuk medannya sama.",
        "Pertama tandai pasangan komponennya, lalu susun hasil kali titiknya, kemudian periksa dengan medan tetap, misalnya "
        "⟨x, 2y⟩.",
        "Contoh: medan ⟨x, 2y⟩ pada ruas dari (0, 0) ke (1, 1) memberi ∫(t + 2t) dt = 3/2, bukan ∫(2t + t) dt pada medan lain. "
        "Latihan: hitung medan ⟨2x, y⟩ pada ruas yang sama.",
        "Pembahasan tidak membahas kesalahan pada medan ruang; bentuk tiga komponen diperiksa pada Bab 14.",
        "Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2.",
        "Menjumlahkan kedua komponen tanpa memperhatikan pasangan diferensialnya.",
        S3,
    ),
    s(
        "Menganggap hasil integral selalu positif",
        "Pembaca mampu menafsirkan tanda, lalu mempertahankan tanda hasilnya.",
        ["Kerja negatif yang sah", "Sirkulasi bertanda", "Contoh gaya hambat"],
        "Hasil integral medan dapat negatif dan tanda itu bagian dari jawaban. Membuang tanda membuat tafsiran arah kerja menjadi "
        "salah.",
        "Pertama hitung hasilnya dengan tanda, lalu tafsirkan arahnya, kemudian periksa kesesuaiannya dengan medan, misalnya gaya "
        "hambat.",
        "Contoh: gaya hambat ⟨−2, 0⟩ pada ruas berpanjang 3 memberi kerja −6 yang sah. Latihan: tafsirkan hasil −10 pada medan "
        "⟨0, −5⟩ sepanjang 2 satuan.",
        "Pembahasan tidak membahas nilai mutlak hasil; nilai mutlak hanya dipakai untuk besar kerja.",
        "Subbab ini memakai tafsir tanda Bab 1 dan kerja negatif Bab 2.",
        "Menuliskan hasil sebagai nilai mutlak sehingga arah kerja hilang.",
        S1,
    ),
    s(
        "Kasus batas: dua kesalahan yang saling menghapus",
        "Pembaca mampu memeriksa kesalahan berganda, lalu memakai pemeriksaan titik ujung.",
        ["Kesalahan tanda berpasangan", "Pemeriksaan dengan medan tetap", "Contoh lintasan bersegmen"],
        "Kesalahan tanda pada dua segmen dapat saling menghapus sehingga hasil akhirnya tampak benar. Pemeriksaan dengan medan tetap "
        "atau perhitungan per segmen memunculkannya kembali.",
        "Pertama hitung per segmen, lalu bandingkan dengan hasil gabungan, kemudian periksa dengan medan tetap, misalnya lintasan "
        "bersegmen.",
        "Contoh: kesalahan tanda pada dua segmen berlawanan arah membuat hasil gabungan nol padahal seharusnya 4. Latihan: periksa "
        "lintasan tiga segmen dengan medan tetap.",
        "Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan dilakukan manual per segmen.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menerima hasil akhir karena tampak wajar, padahal segmennya bertanda salah.",
        S2,
    ),
)
