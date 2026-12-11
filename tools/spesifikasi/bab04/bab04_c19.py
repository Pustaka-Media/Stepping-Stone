# -*- coding: utf-8 -*-
"""bab04_c19.py — Bab 19 Buku 04: Pratinjau Pemakaian Turunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pratinjau Pemakaian Turunan",
    "Bab ini menunjukkan ke mana turunan dibawa setelah aturannya dikuasai. Setiap subbab hanya membuka pintu dan "
    "menegaskan buku mana yang melanjutkannya, sehingga pembaca mengetahui peta jalan tanpa mendahului isi buku "
    "berikutnya.",
    s(
        "Optimasi: dari turunan nol sampai nilai terbesar",
        "Pembaca mampu menjelaskan mengapa titik dengan turunan nol menjadi calon nilai ekstrem, lalu menyebut buku yang "
        "melanjutkan pembahasannya.",
        [
            "Titik stasioner sebagai calon ekstrem",
            "Peran uji turunan pertama dan kedua",
            "Contoh L(x) = x(20 − x) yang mencapai terbesar di x = 10",
        ],
        "Optimasi mencari nilai terbesar atau terkecil sebuah fungsi pada daerah yang dibatasi. Turunan menjadi alat "
        "utamanya karena titik ekstrem di bagian dalam daerah selalu memiliki turunan nol atau tidak terturunkan.",
        "Pertama susun fungsi sasaran, lalu tentukan turunannya, kemudian cari titik turunan nol dan bandingkan nilainya "
        "dengan titik ujung, misalnya x(20 − x) berturunan 20 − 2x sehingga titik stasionernya x = 10.",
        "Contoh: L(x) = x(20 − x) mempunyai turunan 20 − 2x sehingga L′(x) = 0 di x = 10 dengan L = 100. Latihan: "
        "tentukan calon titik ekstrem A(x) = x(12 − x).",
        "Pembahasan berhenti pada pengenalan; penyusunan model, kendala, dan uji ekstrem lengkap dibahas pada Buku 05.",
        "Subbab ini memakai Bab 1 Subbab D dan Bab 4 Subbab C dan membuka jalan ke Buku 05 Bab 1 sampai Bab 7.",
        "Memilih titik turunan nol tanpa membandingkan dengan titik ujung, sehingga nilai terbesar di ujung terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 pengantar optimasi.",
    ),
    s(
        "Bentuk kurva: naik, turun, dan kecekungan",
        "Pembaca mampu menafsirkan tanda turunan pertama dan kedua pada bentuk kurva, lalu menyebut kelanjutannya di "
        "buku berikutnya.",
        [
            "Tanda f′ menentukan arah naik atau turun",
            "Tanda f″ menentukan kecekungan dan titik belok",
            "Contoh f(x) = x³ − 3x",
        ],
        "Bentuk kurva dibaca dari dua turunan: turunan pertama memberi arah, turunan kedua memberi kelengkungan. "
        "Keduanya menjadi bahan analisis kualitatif yang lebih lengkap.",
        "Pertama tentukan tanda f′, lalu tentukan tanda f″, kemudian susun gambaran bentuknya, misalnya x³ − 3x naik di "
        "luar selang (−1, 1) dan turun di dalamnya.",
        "Contoh: f(x) = x³ − 3x mempunyai f′ = 3x² − 3 dan f″ = 6x, sehingga titik beloknya di x = 0. Latihan: tentukan "
        "arah dan kecekungan f(x) = x⁴ − 2x².",
        "Pembahasan tidak menggambar kurva secara lengkap; asimtot, daerah terlarang, dan sketsa akhir dibahas pada "
        "Buku 06.",
        "Subbab ini memakai Bab 7 Subbab A dan membuka jalan ke Buku 06 Bab 1 sampai Bab 8.",
        "Menyimpulkan kecekungan dari tanda f′ saja, sehingga kurva yang naik diperkirakan selalu cekung ke atas.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §4.1 pengantar bentuk kurva.",
    ),
    s(
        "Fungsi implisit dan turunan fungsi invers",
        "Pembaca mampu menjelaskan gagasan penurunan fungsi yang tidak ditulis sebagai y = f(x), lalu menyebut buku yang "
        "membahasnya.",
        [
            "Penurunan kedua ruas persamaan sebagai gagasan dasar",
            "Fungsi invers dan turunannya",
            "Contoh x² + y² = 25 dan y = arcsin x",
        ],
        "Sebagian fungsi hanya dikenal melalui persamaan yang mengaitkan x dan y. Menurunkan kedua ruas persamaan "
        "memungkinkan kemiringan dicari tanpa menulis y secara eksplisit.",
        "Pertama turunkan kedua ruas terhadap x dengan memperlakukan y sebagai fungsi x, lalu selesaikan untuk y′, "
        "kemudian periksa hasilnya pada satu titik, misalnya x² + y² = 25 memberi 2x + 2yy′ = 0.",
        "Contoh: pada x² + y² = 25 diperoleh y′ = −x/y, sehingga di titik (3, 4) kemiringannya −3/4. Latihan: tentukan "
        "y′ dari x² + xy = 6.",
        "Pembahasan tidak membahas turunan implisit orde tinggi maupun titik singular; keduanya dibahas pada Buku 07.",
        "Subbab ini memakai Bab 3 Subbab C dan Bab 13 Subbab B dan membuka jalan ke Buku 07 Bab 1 sampai Bab 7.",
        "Menurunkan y sebagai konstanta, sehingga persamaan x² + y² = 25 hanya menghasilkan 2x = 0.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.6 pengantar penurunan implisit.",
    ),
    s(
        "Hampiran linear dan pengantar teorema nilai rata-rata",
        "Pembaca mampu memperkirakan nilai fungsi melalui garis singgung, lalu menjelaskan gagasan teorema nilai rata-rata "
        "secara lisan.",
        [
            "Hampiran f(a + h) ≈ f(a) + f′(a)h",
            "Galat hampiran sebagai persoalan tersendiri",
            "Teorema nilai rata-rata sebagai jaminan keberadaan titik",
        ],
        "Hampiran linear memakai garis singgung sebagai pengganti kurva di sekitar sebuah titik. Teorema nilai rata-rata "
        "memberi jaminan bahwa hampiran semacam itu memiliki dasar yang dapat diperiksa.",
        "Pertama pilih titik a dan simpangan h yang kecil, lalu hitung f(a) dan f′(a), kemudian susun hampirannya, "
        "misalnya √4,1 dihampiri dari √4 dengan turunan 1/(2√4).",
        "Contoh: √4,1 dihampiri sebagai 2 + 0,1/4 = 2,025, sedangkan nilai sebenarnya sekitar 2,0248. Latihan: hampiri "
        "√9,2 dan sebutkan arah galatnya.",
        "Pembahasan tidak membahas batas galat, diferensial, dan pembuktian teorema nilai rata-rata; semuanya dibahas "
        "pada Buku 08 Bab 1 sampai Bab 10.",
        "Subbab ini memakai Bab 4 Subbab A dan membuka jalan ke Buku 08 Bab 1 sampai Bab 10.",
        "Memakai hampiran di titik yang jauh dari a, sehingga galatnya membesar tanpa disadari.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 pengantar hampiran linear.",
    ),
    s(
        "Laju berkaitan sebagai jembatan ke pemodelan",
        "Pembaca mampu menjelaskan bagaimana laju berkaitan dipakai pada soal nyata, lalu menyebut kelanjutannya pada "
        "buku aplikasi.",
        [
            "Laju berkaitan sebagai penerapan aturan rantai pada waktu",
            "Peran model geometri dalam pemodelan",
            "Contoh balon yang mengembang",
        ],
        "Laju berkaitan menghubungkan laju perubahan satu besaran dengan laju besaran lain melalui aturan rantai. Pola "
        "ini menjadi kerangka pemodelan pada banyak soal terapan.",
        "Pertama tuliskan hubungan antar besaran, lalu turunkan terhadap waktu, kemudian masukkan nilai yang diketahui, "
        "misalnya V = (4/3)πr³ memberi dV/dt = 4πr² dr/dt.",
        "Contoh: balon dengan dV/dt = 100 cm³/s pada r = 5 cm mengembang dengan dr/dt = 1/π cm/s. Latihan: hitung dr/dt "
        "pada r = 10 cm dengan laju yang sama.",
        "Pembahasan tidak mengulang lima langkah penyusunan model; langkah itu sudah dilatih pada Bab 14.",
        "Subbab ini memakai Bab 14 Subbab B dan membuka jalan ke Buku 05 Bab 8 dan Buku 06 Bab 16.",
        "Menurunkan besaran yang berubah terhadap waktu sebagai konstanta, sehingga laju yang dicari menjadi nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.9 laju berkaitan pada "
        "pemodelan.",
    ),
    s(
        "Peta jalan: apa yang belum dibahas di buku ini",
        "Pembaca mampu menyusun peta isi buku lanjutan berdasarkan pertanyaan yang belum terjawab, lalu memilih buku yang "
        "tepat untuk setiap pertanyaan.",
        [
            "Lima pertanyaan yang belum terjawab oleh Buku 04",
            "Pemetaan pertanyaan ke Buku 05 sampai Buku 08",
            "Contoh pertanyaan tentang nilai terbesar dan tentang galat",
        ],
        "Buku ini berhenti pada aturan dan pemeriksaan turunan. Pertanyaan tentang pemakaian, pembalikan, dan ketelitian "
        "sengaja ditinggalkan agar pembaca mengetahui batas dirinya sendiri.",
        "Pertama kumpulkan pertanyaan yang muncul selama membaca, lalu golongkan menurut jenisnya, kemudian cocokkan "
        "dengan buku lanjutan, misalnya pertanyaan tentang nilai terbesar masuk ke Buku 05.",
        "Contoh: pertanyaan tentang nilai terbesar masuk ke Buku 05, tentang bentuk kurva ke Buku 06, tentang fungsi "
        "implisit ke Buku 07, dan tentang galat ke Buku 08. Latihan: susun peta tiga pertanyaanmu sendiri.",
        "Pembahasan hanya memetakan isi; tidak ada materi baru yang diperkenalkan pada subbab ini.",
        "Subbab ini menutup Bab 19 dan menjadi jembatan ke studi kasus Bab 20.",
        "Menganggap buku ini sudah memuat seluruh pemakaian turunan, sehingga pembaca berhenti sebelum aplikasinya "
        "dikuasai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), kata pengantar peta isi kalkulus.",
    ),
)
