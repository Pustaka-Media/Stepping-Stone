# -*- coding: utf-8 -*-
"""bab17_c16.py — Bab 16 Buku 17: Tinjauan Terpadu Gradien, Berarah, Singgung, dan Normal."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 tinjauan alat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 tinjauan gradien."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 tinjauan terpadu."

BAB = bab(
    "Tinjauan Terpadu Gradien, Berarah, Singgung, dan Normal",
    "Bab ini merangkum empat alat utama beserta gambar geometris masing-masing. Tekanannya adalah hubungan antarempat "
    "alat itu, bukan penambahan rumus baru.",
    "Tanpa rumus baru pada bab ini; seluruh perhitungan memakai hasil Bab 1 sampai Bab 15.",
    s(
        "Empat alat dan keluarannya",
        "Pembaca mampu menyebutkan keluaran tiap alat, lalu memilih alat berdasarkan bentuk keluaran yang diminta.",
        [
            "Gradien menghasilkan vektor dua atau tiga komponen",
            "Turunan berarah menghasilkan bilangan",
            "Bidang singgung dan normal menghasilkan persamaan",
        ],
        "Gradien menghasilkan vektor, turunan berarah menghasilkan bilangan, bidang singgung menghasilkan persamaan bidang, "
        "dan normal menghasilkan vektor arah. Bentuk keluaran itu menentukan pilihan alat.",
        "Pertama periksa bentuk keluaran yang diminta soal, lalu pilih alat yang sesuai, kemudian hitung, misalnya "
        "pertanyaan laju memerlukan turunan berarah.",
        "Contoh: soal yang meminta laju pada arah tertentu memakai turunan berarah, sedangkan soal yang meminta persamaan "
        "bidang memakai bidang singgung. Latihan: sebutkan alat untuk soal yang meminta arah tegak lurus permukaan.",
        "Pembahasan tidak menambah alat baru; seluruh alat sudah dibangun pada bab sebelumnya.",
        "Subbab ini merangkum Bab 1 sampai Bab 15.",
        "Memakai gradien untuk pertanyaan yang meminta persamaan bidang, sehingga keluarannya tidak sesuai bentuk.",
        S1,
    ),
    s(
        "Hubungan gradien dengan bidang singgung",
        "Pembaca mampu menjelaskan hubungan gradien dengan bidang singgung, lalu memakainya memeriksa hasil.",
        [
            "Gradien sebagai koefisien bidang singgung",
            "Normal permukaan dari gradien ruang",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Pada permukaan grafik, gradien memberi kemiringan bidang singgung, sedangkan pada permukaan implisit gradien ruang "
        "memberi vektor normalnya. Kedua hubungan itu dipakai memeriksa hasil.",
        "Pertama hitung gradiennya, lalu susun bidang singgung atau normalnya, kemudian periksa kesesuaiannya, misalnya "
        "x² + y² memberi bidang z = 2x + 4y − 5.",
        "Contoh: gradien (2, 4) pada f(x, y) = x² + y² di (1, 2) memberi bidang singgung z = 2x + 4y − 5 dan normal "
        "(−2, −4, 1). Latihan: hubungkan gradien f(x, y) = xy di (2, 3) dengan bidang singgungnya.",
        "Pembahasan tidak membahas kelengkungan permukaan; kelengkungan itu di luar cakupan buku ini.",
        "Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8.",
        "Menganggap gradien sebagai normal permukaan grafik, padahal normalnya memiliki komponen ketiga.",
        S2,
    ),
    s(
        "Gambar geometris tiap alat",
        "Pembaca mampu menggambarkan kedudukan keempat alat pada satu titik, lalu menjelaskan arah masing-masing.",
        [
            "Gradien pada bidang domain",
            "Normal tegak lurus bidang singgung",
            "Turunan berarah sebagai proyeksi",
        ],
        "Pada satu titik, gradien digambar pada bidang domain, bidang singgung menempel pada permukaan, dan normal tegak "
        "lurus bidang itu. Turunan berarah dibaca sebagai proyeksi gradien pada arah.",
        "Pertama gambar titiknya, lalu gambar gradien pada bidang domain, kemudian gambar bidang singgung dan normalnya, "
        "misalnya x² + y² di (1, 2).",
        "Contoh: pada f(x, y) = x² + y² di (1, 2), gradien (2, 4) tergambar pada bidang domain, bidang singgung z = 2x + 4y "
        "− 5 menempel di permukaan, dan normal (−2, −4, 1) tegak lurus bidang itu. Latihan: gambarkan ketiga unsur untuk "
        "f(x, y) = xy di (2, 3).",
        "Pembahasan tidak memakai perangkat lunak penggambar; sketsa dibuat dari angka yang dihitung.",
        "Subbab ini memakai Subbab A dan B serta penampang Bab 6 Buku 15.",
        "Menggambar normal sejajar permukaan, sehingga gambarnya tidak sesuai definisi.",
        S3,
    ),
    s(
        "Meninjau kembali hasil yang mencurigakan",
        "Pembaca mampu menandai hasil yang mencurigakan pada keempat alat, lalu menelusuri penyebabnya.",
        [
            "Ciri hasil mencurigakan pada vektor, bilangan, dan persamaan",
            "Penelusuran dari keluaran ke alat",
            "Contoh turunan berarah yang melebihi norma gradien",
        ],
        "Hasil mencurigakan pada bab ini berbentuk vektor dengan panjang tidak wajar, bilangan yang melebihi norma "
        "gradien, atau persamaan bidang yang tidak melalui titik singgung. Penelusuran dimulai dari keluaran yang "
        "menyimpang.",
        "Pertama tandai keluarannya, lalu periksa alat yang dipakai, kemudian periksa titiknya, misalnya laju 11 pada "
        "gradien bernorma 2 menandakan arah belum dinormalkan.",
        "Contoh: turunan berarah 11 pada gradien bernorma 2 menandakan vektor arah belum dinormalkan. Latihan: telusuri "
        "penyebab bidang singgung yang tidak melalui titik singgungnya.",
        "Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan tiap langkah.",
        "Subbab ini memakai Bab 11 dan menutup rangkaian tinjauan bersama peta keputusan.",
        "Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.5 penelusuran hasil.",
    ),
    s(
        "Peta keputusan pemakaian alat",
        "Pembaca mampu memakai peta keputusan pemakaian alat, lalu memeriksa hasilnya dengan alat kedua.",
        [
            "Tiga pertanyaan pemilihan alat",
            "Pemeriksaan silang dengan alat kedua",
            "Contoh soal gabungan gradien dan normal",
        ],
        "Peta keputusan memilih alat lewat tiga pertanyaan: bentuk keluaran yang diminta, dimensi ruangnya, dan ada atau "
        "tidaknya titik singgung. Pemeriksaan silang memakai alat kedua bila hasilnya dapat dihitung dua cara.",
        "Pertama tanyakan bentuk keluarannya, lalu dimensi ruangnya, kemudian ada tidaknya titik singgung, misalnya normal "
        "memerlukan titik singgung.",
        "Contoh: soal yang meminta normal permukaan implisit memakai gradien ruang di titik singgung dan diperiksa dengan "
        "bidang singgungnya. Latihan: pilih alat dan pemeriksa untuk soal laju pada arah tertentu.",
        "Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat; soal seperti itu dipecah menjadi dua bagian.",
        "Subbab ini memakai Subbab A sampai C dan menutup rangkaian tinjauan.",
        "Memilih alat tanpa memeriksa silang, sehingga kekeliruan pemilihan tidak terdeteksi.",
        S1,
    ),
)
