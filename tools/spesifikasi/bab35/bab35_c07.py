# -*- coding: utf-8 -*-
"""bab35_c07.py — Bab 7 Buku 35: Keselarasan dan Pemeriksaan Solusi PDB."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Definitions*, pemeriksaan solusi dengan substitusi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 pemeriksaan jawaban persamaan diferensial."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 pemeriksaan solusi dan syarat awal."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pemeriksaan solusi lewat substitusi dan nilai awal."

BAB = bab(
    "Keselarasan dan Pemeriksaan Solusi PDB",
    "Bab ini melatih pemeriksaan jawaban persamaan diferensial lewat substitusi, pemeriksaan nilai awal, dan pemeriksaan "
    "perilaku jawaban terhadap model yang diwakilinya.",
    "Pemeriksaan bersifat aljabar dan kualitatif. Pembuktian keberadaan solusi tidak dibahas; yang dilatih adalah memastikan "
    "jawaban yang diperoleh benar.",
    s(
        "Memeriksa dengan substitusi langsung",
        "Pembaca mampu memeriksa solusi dengan mensubstitusikannya ke persamaan asal.",
        ["Penurunan jawaban", "Substitusi", "Penyederhanaan sampai identitas"],
        "Pemeriksaan dilakukan dengan menurunkan jawaban, lalu memasukkan jawaban dan turunannya ke persamaan asal. Bila "
        "diperoleh identitas, jawaban itu benar.",
        "Turunkan jawaban, substitusikan ke persamaan, sederhanakan, lalu simpulkan benar atau salah.",
        "Contoh: y = 2 − e^{−2t} memberi y' + 2y = 2e^{−2t} + 4 − 2e^{−2t} = 4 sehingga memenuhi persamaan. Latihan: periksa "
        "y = 1/3 + Ce^{−3t}.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini melanjutkan penyelesaian Bab 3 sampai Bab 6 dan menjadi kebiasaan wajib.",
        "Menyimpulkan jawaban benar karena bentuknya mirip contoh, tanpa mensubstitusikannya.",
        S1,
    ),
    s(
        "Memeriksa pemenuhan syarat awal",
        "Pembaca mampu memeriksa apakah jawaban memenuhi syarat awal yang diberikan.",
        ["Substitusi titik awal", "Kesesuaian nilai", "Pemeriksaan konstanta"],
        "Syarat awal diperiksa dengan memasukkan titik awalnya ke jawaban. Bila nilainya tidak sesuai, konstanta pada jawaban "
        "perlu ditentukan ulang.",
        "Masukkan titik awal ke jawaban, bandingkan dengan nilai yang diminta, lalu perbaiki konstantanya bila perlu.",
        "Contoh: y = 2 − e^{−2t} di t = 0 memberi 1 sesuai syarat y(0) = 1. Latihan: periksa syarat y(0) = 3 pada jawaban "
        "yang sama.",
        "Pembahasan tidak membahas pemeriksaan syarat awal pada titik singular; titik awal dianggap di dalam selang.",
        "Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan kedua.",
        "Memeriksa syarat awal dengan memasukkan nilai y, bukan nilai t.",
        S3,
    ),
    s(
        "Memeriksa keselarasan dengan model",
        "Pembaca mampu memeriksa apakah jawaban selaras dengan perilaku yang diharapkan model.",
        ["Arah perubahan", "Nilai keseimbangan", "Kewajaran hasil"],
        "Jawaban harus selaras dengan model: besaran yang seharusnya bertambah tidak boleh menurun, dan nilai keseimbangan "
        "harus tercapai bila model meramalkannya. Ketidakselarasan menandakan kekeliruan tanda atau konstanta.",
        "Periksa arah perubahan, hitung nilai keseimbangan, bandingkan dengan ramalan model, lalu telusuri kekeliruan.",
        "Contoh: pada tangki dengan masukan 50 gram per menit dan Q = 1000 gram, laju awalnya 30 gram per menit sehingga Q "
        "masih bertambah. Latihan: periksa arah perubahan bila Q = 3000 gram.",
        "Pembahasan tidak membahas pemeriksaan statistik terhadap data; keselarasan kualitatif yang diperiksa.",
        "Subbab ini melanjutkan Subbab A dan menambah pemeriksaan kualitatif.",
        "Menerima jawaban yang menurun padahal modelnya meramalkan kenaikan.",
        S2,
    ),
    s(
        "Menemukan kekeliruan dari gejala pemeriksaan",
        "Pembaca mampu menelusuri jenis kekeliruan dari gejala yang muncul saat pemeriksaan.",
        ["Gejala tanda", "Gejala konstanta", "Gejala faktor pengintegral"],
        "Gejala yang muncul saat pemeriksaan menunjuk jenis kekeliruan tertentu: tanda yang berbalik biasanya berasal dari "
        "tanda p(t), nilai awal yang meleset biasanya berasal dari konstanta, dan bentuk yang tidak menyederhana biasanya "
        "berasal dari faktor pengintegral yang salah.",
        "Catat gejala, cocokkan dengan jenis kekeliruan yang mungkin, lalu periksa langkah yang bersangkutan.",
        "Jawaban yang tidak memenuhi persamaan pada suku y menandakan kesalahan faktor pengintegral. Latihan: telusuri "
        "kekeliruan pada satu jawaban yang gagal diperiksa.",
        "Pembahasan tidak membahas penelusuran otomatis; penelusuran dilakukan langkah demi langkah.",
        "Subbab ini melanjutkan Subbab A sampai C serta menjadi keterampilan memperbaiki.",
        "Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.",
        S4,
    ),
    s(
        "Menyusun kebiasaan pemeriksaan",
        "Pembaca mampu menyusun daftar pemeriksaan singkat untuk setiap jawaban PDB.",
        ["Tiga pemeriksaan", "Urutan kerja", "Pencatatan hasil"],
        "Daftar pemeriksaan memuat tiga hal: substitusi ke persamaan, pemenuhan syarat awal, dan keselarasan dengan model. "
        "Ketiganya dikerjakan sebelum jawaban disajikan.",
        "Periksa persamaan, periksa syarat awal, periksa keselarasan, lalu catat hasilnya bersama jawaban.",
        "Jawaban y = 2 − e^{−2t} lolos ketiga pemeriksaan untuk model y' + 2y = 4 dengan y(0) = 1. Latihan: terapkan daftar "
        "itu pada satu jawaban pilihan.",
        "Pembahasan tidak menyediakan format baku; urutan tiga pemeriksaan dianggap cukup.",
        "Subbab ini menutup Bab 7 dan menyambung ke bidang arah Bab 8.",
        "Melewati pemeriksaan karena jawaban sudah terlihat rapi.",
        S2,
    ),
)
