# -*- coding: utf-8 -*-
"""bab17_c17.py — Bab 17 Buku 17: Latihan Aplikasi Lintas Topik: Gradien, Singgung, dan Normal Permukaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan lintas topik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan gabungan."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan aplikasi."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Gradien, Singgung, dan Normal Permukaan",
    "Bab ini menyajikan soal yang menuntut pemilihan cepat antara gradien, turunan berarah, bidang singgung, dan garis "
    "normal. Setiap butir memuat petunjuk bentuk keluaran yang mempersempit pilihan alat.",
    "Tanpa soal optimasi dan tanpa medan vektor; keduanya menjadi bahan Buku 18 dan Buku 21.",
    s(
        "Memilih alat dari kata kunci soal",
        "Pembaca mampu memilih alat dari kata kunci soal, lalu menyebutkan keluarannya.",
        [
            "Kata kunci arah dan laju",
            "Kata kunci bidang dan normal",
            "Contoh soal laju pada arah (1, 1)",
        ],
        "Kata kunci arah dan laju menunjuk turunan berarah, sedangkan kata kunci bidang dan normal menunjuk bidang singgung "
        "serta garis normal. Pembacaan kata kunci mempercepat pemilihan alat.",
        "Pertama tandai kata kuncinya, lalu pilih alatnya, kemudian tentukan keluarannya, misalnya laju pada arah tertentu "
        "memerlukan turunan berarah.",
        "Contoh: soal yang menanyakan laju pada arah (1, 1) memakai turunan berarah, sedangkan soal yang menanyakan "
        "persamaan bidang memakai bidang singgung. Latihan: pilih alat untuk soal yang menanyakan kemiringan terbesar.",
        "Pembahasan tidak membahas soal dengan kata kunci ganda; soal seperti itu dipecah menjadi dua bagian.",
        "Subbab ini memakai seluruh alat Bab 1 sampai Bab 10.",
        "Memilih alat dari angka pada soal, bukan dari kata kuncinya, sehingga keluarannya tidak sesuai.",
        S1,
    ),
    s(
        "Soal gabungan gradien dan normal",
        "Pembaca mampu menyelesaikan soal gabungan gradien dan normal, lalu memeriksa keduanya saling sesuai.",
        [
            "Gradien sebagai bahan normal",
            "Pemeriksaan tegak lurus dengan bidang singgung",
            "Contoh z = x² + 2y² di (1, 1)",
        ],
        "Soal gabungan meminta gradien lebih dahulu, lalu normal permukaan disusun dari gradien itu. Pemeriksaannya "
        "memakai kenyataan bahwa normal tegak lurus bidang singgung.",
        "Pertama hitung gradiennya, lalu susun normalnya, kemudian periksa tegak lurusnya, misalnya x² + 2y² di (1, 1) "
        "memberi (−2, −4, 1).",
        "Contoh: permukaan z = x² + 2y² di (1, 1) memiliki gradien (2, 4) dan normal (−2, −4, 1). Latihan: susun normal "
        "permukaan z = 2x² + y² di (1, 1).",
        "Pembahasan tidak membahas normal permukaan implisit; bentuk itu dibahas pada Bab 6.",
        "Subbab ini memakai gradien Bab 1 dan normal Bab 8.",
        "Menyusun normal dari gradien tanpa komponen ketiga, sehingga vektornya bukan normal permukaan.",
        S2,
    ),
    s(
        "Soal gabungan turunan berarah dan bidang singgung",
        "Pembaca mampu menyelesaikan soal gabungan turunan berarah dan bidang singgung, lalu menjelaskan hubungan "
        "keduanya.",
        [
            "Laju terbesar pada bidang singgung",
            "Arah tercepat sebagai bahan kemiringan",
            "Contoh z = 3x + 2y di (1, 1)",
        ],
        "Turunan berarah dan bidang singgung memberi dua sudut pandang atas kemiringan yang sama. Laju terbesar sama "
        "dengan norma gradien, yang menjadi kemiringan terjal bidang singgung.",
        "Pertama hitung gradiennya, lalu hitung laju terbesarnya, kemudian bandingkan dengan kemiringan bidang singgung, "
        "misalnya z = 3x + 2y memberi laju √13.",
        "Contoh: permukaan z = 3x + 2y memiliki gradien (3, 2) di setiap titik, sehingga laju terbesarnya √13 dan "
        "kemiringan bidang singgungnya sama dengan itu. Latihan: tentukan laju terbesar z = x + 2y.",
        "Pembahasan tidak membahas sudut kemiringan bidang secara trigonometri; pembahasan memakai laju saja.",
        "Subbab ini memakai turunan berarah Bab 3 dan bidang singgung Bab 5.",
        "Menjumlahkan komponen gradien sebagai laju terbesar, sehingga nilainya terlalu besar.",
        S3,
    ),
    s(
        "Soal dengan permukaan implisit",
        "Pembaca mampu menyelesaikan soal permukaan implisit dengan memilih gradien ruang, lalu memeriksa hasilnya dengan "
        "titik singgung.",
        [
            "Gradien ruang untuk permukaan F = 0",
            "Pemeriksaan bidang singgung dengan titik singgung",
            "Contoh x² + y² + z² = 14 di (1, 2, 3)",
        ],
        "Permukaan implisit ditangani dengan gradien ruang, bukan dengan gradien fungsi dua peubah. Pemeriksaannya "
        "memakai titik singgung pada bidang singgung yang disusun.",
        "Pertama tulis F = 0, lalu hitung gradien ruangnya, kemudian susun bidang singgungnya dan periksa titiknya, misalnya "
        "bola memberi (2, 4, 6).",
        "Contoh: permukaan x² + y² + z² = 14 di (1, 2, 3) memiliki normal (2, 4, 6) dan bidang singgung x + 2y + 3z = 14. "
        "Latihan: susun bidang singgung x² + y² + z² = 14 di (3, 2, 1).",
        "Pembahasan tidak membahas titik singular permukaan implisit; titik itu dibahas pada Bab 6.",
        "Subbab ini memakai gradien ruang Bab 6 dan normal implisit Bab 8.",
        "Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen normal hilang.",
        S1,
    ),
    s(
        "Soal berjenjang dengan satu pemeriksa akhir",
        "Pembaca mampu mengerjakan satu set soal lintas topik, lalu memeriksa seluruhnya dengan satu daftar periksa "
        "akhir.",
        [
            "Jenjang dari gradien sampai soal implisit",
            "Pemeriksa akhir berupa titik uji",
            "Contoh empat butir dengan titik uji sama",
        ],
        "Soal berjenjang lintas topik dikerjakan berurutan, lalu seluruh hasilnya diperiksa dengan satu daftar periksa "
        "akhir. Daftar itu memuat titik uji, tanda, dan bentuk keluaran.",
        "Pertama kerjakan butir termudah, lalu naik ke butir implisit, kemudian periksa semuanya dengan daftar periksa "
        "akhir, misalnya titik uji (1, 1).",
        "Contoh: empat butir tentang x² + y², xy, x² + 2y², dan x² + y² + z² = 14 diperiksa dengan daftar periksa yang sama. "
        "Latihan: periksa bidang singgung x² + y² + z² = 14 di (3, 2, 1).",
        "Pembahasan tidak membahas penilaian otomatis; daftar periksa dipakai sendiri oleh pembaca.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Memeriksa butir dengan daftar berbeda, sehingga hasilnya tidak dapat dibandingkan.",
        S2,
    ),
)
