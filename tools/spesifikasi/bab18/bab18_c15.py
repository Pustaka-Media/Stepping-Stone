# -*- coding: utf-8 -*-
"""bab18_c15.py — Bab 15 Buku 18: Penelusuran Titik Kritis secara Numerik (Pendahuluan)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 penelusuran numerik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 pendahuluan metode numerik."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 penelusuran kandidat."

BAB = bab(
    "Penelusuran Titik Kritis secara Numerik (Pendahuluan)",
    "Bab ini memperkenalkan penelusuran gradien numerik sebagai pengantar, dengan metode rincinya di Buku 33. "
    "Batas: penelusuran hanya pengantar; rincian metode gradien beserta konvergensinya menjadi milik Buku 33 Bab "
    "19, dan delegasi itu disinkronkan pada kedua sisi sebelum naskah.",
    "Bab ini hanya pengantar; rincian algoritme, laju konvergensi, dan analisis galat dibahas di Buku 33 Bab 19. Kedua "
    "sisi harus disinkronkan sebelum naskah ditulis agar tidak ada tumpang tindih.",
    s(
        "Kapan penyelesaian eksak tidak tersedia",
        "Pembaca mampu mengenali keadaan ketika sistem gradien nol tidak dapat diselesaikan secara eksak, lalu memilih "
        "pendekatan numerik.",
        [
            "Sistem tak linear yang bercampur fungsi transenden",
            "Tanda bahwa penyelesaian eksak tidak tersedia",
            "Contoh gradien yang memuat sinus dan suku kuadrat",
        ],
        "Sistem gradien nol yang memuat fungsi transenden dan suku kuadrat umumnya tidak dapat diselesaikan secara eksak. "
        "Pada keadaan itu kandidat dicari dengan pendekatan numerik.",
        "Pertama tulis sistem gradien nolnya, lalu periksa apakah bentuknya dapat diselesaikan eksak, kemudian pilih cara "
        "numerik bila tidak, misalnya 2x + sin y = 0 dan 2y + sin x = 0.",
        "Contoh: sistem 2x + sin y = 0 dan 2y + sin x = 0 tidak dapat diselesaikan eksak, sehingga kandidatnya dicari "
        "secara numerik. Latihan: periksa apakah sistem 2x + y = 0 dan x + 2y = 0 dapat diselesaikan eksak.",
        "Pembahasan tidak membahas bukti ketiadaan penyelesaian eksak; keadaan itu dikenali dari bentuk fungsinya.",
        "Subbab ini memakai kondisi kritis Bab 3 dan persamaan transenden Buku 05 Bab 6.",
        "Memaksakan penyelesaian eksak pada sistem transenden lalu membulatkan hasil antara.",
        S1,
    ),
    s(
        "Gagasan iterasi dari tebakan awal",
        "Pembaca mampu menjalankan satu langkah iterasi dari tebakan awal, lalu menilai perbaikannya.",
        [
            "Tebakan awal yang wajar",
            "Satu langkah perbaikan dengan gradien",
            "Contoh f(x, y) = x² + y² + sin(x y) dari (0,4; 0,4)",
        ],
        "Penelusuran numerik berawal dari tebakan awal yang wajar, lalu diperbaiki berulang memakai nilai gradien di titik "
        "itu. Setiap langkah diharapkan mendekati titik gradien nol.",
        "Pertama pilih tebakan awal, lalu hitung gradiennya, kemudian perbaiki titiknya, misalnya dari (0,4; 0,4) menuju "
        "titik yang gradiennya lebih kecil.",
        "Contoh: pada f(x, y) = x² + y² + sin(x y) dengan tebakan awal (0,4; 0,4), gradiennya (0,8 + 0,4 cos 0,16; "
        "0,8 + 0,4 cos 0,16) ≈ (1,19; 1,19) sehingga titiknya perlu digeser ke arah berlawanan. Latihan: hitung gradien di "
        "(0,2; 0,2).",
        "Pembahasan tidak membahas pemilihan tebakan awal yang sistematis; tebakan diambil dari gambaran kurva tingkat.",
        "Subbab ini memakai Subbab A dan gradien Bab 3.",
        "Memakai tebakan awal yang jauh dari kandidat, sehingga iterasinya tidak menuju titik yang dicari.",
        S2,
    ),
    s(
        "Pemeriksaan hasil numerik dengan nilai fungsi",
        "Pembaca mampu memeriksa hasil numerik dengan nilai fungsi, lalu memastikan hasilnya bukan galat pembulatan.",
        [
            "Perbandingan nilai fungsi di sekitar hasil",
            "Pemeriksaan gradien yang mendekati nol",
            "Contoh hasil (0,45; 0,45) pada f = x² + y² + sin(x y)",
        ],
        "Hasil numerik diperiksa dengan menghitung nilai fungsi di sekitar titik itu. Bila nilainya berubah naik pada semua "
        "arah, titik itu memang minimum, bukan galat pembulatan.",
        "Pertama hitung nilai fungsinya, lalu hitung nilai di beberapa titik tetangga, kemudian bandingkan, misalnya "
        "nilai di (0,45; 0,45) lebih kecil daripada di (0,5; 0,5).",
        "Contoh: pada f(x, y) = x² + y² + sin(x y), titik (0,45; 0,45) memberi nilai ≈ 0,203 + 0,203 + 0,200 = 0,606. Latihan: "
        "bandingkan dengan nilai di (0,5; 0,5).",
        "Pembahasan tidak membahas batas galat yang dijamin; pemeriksaan dibatasi pada perbandingan nilai di sekitar titik.",
        "Subbab ini memakai Subbab B dan nilai fungsi Bab 1.",
        "Menerima hasil iterasi tanpa memeriksa nilai fungsinya, sehingga galat pembulatan lolos.",
        S3,
    ),
    s(
        "Menyusun tabel penelusuran sederhana",
        "Pembaca mampu menyusun tabel penelusuran sederhana, lalu membaca arah pergerakan titiknya.",
        [
            "Kolom titik, gradien, dan nilai fungsi",
            "Pembacaan arah pergerakan dari tabel",
            "Contoh dua langkah penelusuran",
        ],
        "Tabel penelusuran memuat titik, komponen gradien, dan nilai fungsi pada setiap langkah. Arah pergerakan titik "
        "terbaca dari perubahan tandanya.",
        "Pertama susun kolom tabelnya, lalu isi hasil setiap langkah, kemudian baca arah pergerakannya, misalnya gradien "
        "yang mengecil menunjukkan langkah menuju kandidat.",
        "Contoh: tabel dua langkah pada f(x, y) = x² + y² + sin(x y) menunjukkan gradien menurun dari 1,19 di (0,4; 0,4) menjadi 0,75 di (0,25; 0,25). "
        "Latihan: susun tabel tiga langkah untuk fungsi yang sama.",
        "Pembahasan tidak membahas jumlah langkah minimum; tabel hanya dipakai sebagai gambaran proses.",
        "Subbab ini memakai Subbab B dan C serta tabel Buku 01 Bab 1.",
        "Menyusun tabel tanpa kolom nilai fungsi, sehingga arah perbaikannya tidak terbaca.",
        S1,
    ),
    s(
        "Kasus batas: penelusuran yang berputar",
        "Pembaca mampu mengenali penelusuran yang berputar, lalu menjelaskan perlunya pemeriksaan tambahan.",
        [
            "Titik yang bergerak bolak-balik",
            "Perlunya pemeriksaan nilai dan batas",
            "Contoh langkah yang melompati kandidat",
        ],
        "Sebagian penelusuran bergerak bolak-balik tanpa mendekati kandidat, biasanya karena langkahnya terlalu besar. "
        "Keadaan itu dikenali dari nilai fungsi yang tidak menurun setelah beberapa langkah.",
        "Pertama perhatikan nilai fungsi tiap langkah, lalu periksa apakah nilainya menurun, kemudian perbaiki langkahnya, "
        "misalnya langkah diperkecil bila titiknya berbalik arah.",
        "Contoh: penelusuran dengan langkah besar pada f(x, y) = x² + y² dapat berbalik dari (1; 1) ke (−1; −1) tanpa "
        "mendekati asal. Latihan: periksa nilai fungsi pada dua langkah itu.",
        "Pembahasan tidak membahas syarat konvergensi; rinciannya diserahkan ke Buku 33 Bab 19.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar numerik bab ini.",
        "Menerima hasil penelusuran yang berputar sebagai kandidat, padahal gradiennya belum mendekati nol.",
        S2,
    ),
)
