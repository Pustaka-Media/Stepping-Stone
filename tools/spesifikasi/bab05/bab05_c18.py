# -*- coding: utf-8 -*-
"""bab05_c18.py — Bab 18 Buku 05: Optimasi Numerik: Metode Gradien."""

from _umum import bab, s

BAB = bab(
    "Optimasi Numerik: Metode Gradien",
    "Bab ini memperkenalkan cara mencari nilai terbaik dengan bergerak ke arah turun atau naik "
    "yang paling curam, yaitu metode gradien. Perlakuan di sini berupa pratinjau: rumus langkah, "
    "pemilihan besar langkah, dan kondisi penghentian dibahas sampai dapat dijalankan dengan "
    "tangan; analisis konvergensi, pemilihan laju belajar yang adaptif, dan penerapan pada jaringan "
    "syaraf menjadi milik Ilmu Komputer Buku 33 Bab 19.",
    s(
        "Gagasan langkah menurun berdasarkan tanda turunan",
        "Pembaca mampu menjelaskan logika metode gradien, yaitu bergerak ke arah yang menurunkan "
        "nilai fungsi, beserta aturan tanda yang dipakai.",
        [
            "Aturan tanda: bila f′ > 0 bergerak ke kiri, bila f′ < 0 bergerak ke kanan",
            "Rumus langkah xn+1 = xn − α f′(xn) dengan α besar langkah",
            "Penerapan tiga langkah pada f(x) = x² dengan α = 0,1 dari x₀ = 4",
        ],
        "Metode gradien menurun memakai perulangan xn+1 = xn − α f′(xn), dengan α > 0 disebut laju "
        "belajar atau besar langkah. Pada fungsi dua peubah, f′ diganti gradien ∇f.",
        "Pertama tetapkan titik awal dan besar langkah, lalu hitung f′ di titik itu, kemudian "
        "terapkan rumus langkah dan ulangi sampai perubahan nilai fungsi kecil, misalnya "
        "f(x) = x² memberi f′(x) = 2x sehingga dengan α = 0,1 dari x₀ = 4 diperoleh x₁ = 3,2.",
        "Contoh: f(x) = x² dengan α = 0,1 dari x₀ = 4 memberi x₁ = 3,2, x₂ = 2,56, dan "
        "x₃ = 2,048, sehingga nilainya mengecil menuju nol. Latihan: jalankan tiga langkah pada "
        "f(x) = x² dari x₀ = 2 dengan α = 0,25.",
        "Rumus langkah di sini berlaku untuk fungsi satu peubah; bentuk dua peubah hanya disebut, "
        "dan penerapan berskala besar dengan data banyak menjadi bahan Ilmu Komputer Buku 33.",
        "Subbab ini melanjutkan gagasan uji turunan pertama Bab 2 sebagai penentu arah gerak, dan "
        "menyiapkan Subbab B sampai E.",
        "Membalik tanda langkah sehingga gerakannya justru menaikkan nilai fungsi, misalnya "
        "memakai xn+1 = xn + αf′(xn) pada pencarian minimum.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 metode penurunan "
        "tercuram.",
    ),
    s(
        "Pengaruh besar langkah terhadap gerak perulangan",
        "Pembaca mampu membandingkan beberapa nilai besar langkah pada fungsi yang sama dan "
        "menjelaskan akibat besar langkah terlalu kecil, tepat, dan terlalu besar.",
        [
            "Contoh α = 0,1 yang menurun perlahan tetapi pasti",
            "Contoh α = 1 pada f(x) = x² yang berayun antara dua nilai",
            "Contoh α = 1,1 yang menjauh dari titik minimum",
        ],
        "Besar langkah adalah bilangan α pada rumus perulangan. Nilai α yang terlalu kecil membuat "
        "perulangan lambat, nilai yang terlalu besar membuatnya berayun atau menjauh, dan nilai "
        "yang tepat membuatnya menurun cepat menuju titik minimum.",
        "Pertama pilih beberapa nilai α, lalu jalankan perulangan tiga langkah untuk tiap nilai, "
        "kemudian bandingkan deret hasilnya, misalnya f(x) = x² dari x₀ = 4 memberi deret "
        "menurun pada α = 0,1, berayun 4 dan −4 pada α = 1, dan makin besar pada α = 1,1.",
        "Contoh: pada f(x) = x² dari x₀ = 4, α = 1 menghasilkan 4, −4, 4, −4 yang tidak pernah "
        "menuju nol, sedangkan α = 1,1 menghasilkan 4, −4,8, 5,76 yang makin besar. Latihan: "
        "tentukan nilai α terbesar pada f(x) = x² dari x₀ = 4 yang masih membuat perulangannya "
        "menuju nol.",
        "Pembahasan batas α di sini hanya dicoba secara berangka; penurunan syarat batas α secara "
        "analitis dan pemilihan α adaptif menjadi bahan Ilmu Komputer Buku 33 Bab 19.",
        "Subbab ini menunjukkan bahwa metode gradien tidak otomatis berhasil, pesan yang sama "
        "seperti kegagalan Newton pada Bab 17 Subbab E.",
        "Menaikkan besar langkah untuk mempercepat perulangan tanpa memeriksa hasilnya, sehingga "
        "perulangannya menjauh dari jawaban.",
        "Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 9 "
        "pemilihan besar langkah pada metode gradien.",
    ),
    s(
        "Metode gradien pada fungsi dua peubah",
        "Pembaca mampu menjalankan satu langkah metode gradien pada fungsi dua peubah dengan "
        "menggerakkan kedua koordinat sekaligus menurut komponen gradiennya.",
        [
            "Penulisan langkah vektor (x, y) menjadi (x − α fx, y − α fy)",
            "Pengerjaan dua langkah pada f(x, y) = x² + y² dari titik (3, 4)",
            "Pembacaan arah gerak sebagai tegak lurus garis kontur",
        ],
        "Gradien fungsi dua peubah adalah vektor (fx, fy). Metode gradien menurun memakai "
        "perulangan (x, y) menjadi (x − α fx, y − α fy), sehingga kedua koordinat bergerak "
        "sekaligus.",
        "Pertama hitung fx dan fy di titik berjalan, lalu susun titik baru dengan mengurangkan α "
        "kali komponen gradien, kemudian ulangi, misalnya f = x² + y² dari (3, 4) dengan α = 0,1 "
        "memberi (3 − 0,6; 4 − 0,8) = (2,4; 3,2).",
        "Contoh: f(x, y) = x² + y² dari (3, 4) dengan α = 0,1 memberi (2,4; 3,2) lalu "
        "(1,92; 2,56), dan panjang gradien awalnya 10 karena √(6² + 8²) = 10. Latihan: jalankan "
        "dua langkah metode gradien pada f(x, y) = x² + 4y² dari titik (2, 1) dengan α = 0,1.",
        "Pembahasan berhenti pada dua langkah tangan; penggolongan titik kritis dua peubah tetap "
        "memakai pratinjau Bab 16 dan pembahasan tuntasnya menjadi milik Buku 18 Bab 8.",
        "Subbab ini memperluas Subbab A ke dua peubah dan memakai turunan parsial yang dibangun "
        "pada Buku 16 Bab 2.",
        "Menggerakkan hanya satu koordinat per langkah, sehingga perulangannya tidak mengikuti "
        "arah gradien yang sebenarnya.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 metode gradien "
        "pada beberapa peubah.",
    ),
    s(
        "Kondisi penghentian dan pemantauan penurunan nilai",
        "Pembaca mampu menetapkan kapan perulangan gradien dihentikan dengan memantau penurunan "
        "nilai fungsi dan besar gradien, lalu melaporkan hasilnya dengan jujur.",
        [
            "Tiga penanda berhenti: besar gradien, penurunan nilai fungsi, dan jumlah langkah",
            "Pencatatan nilai fungsi setiap langkah sebagai bukti penurunan",
            "Pelaporan hasil beserta banyaknya langkah dan sisa besar gradien",
        ],
        "Kondisi penghentian metode gradien adalah syarat yang dipakai mengakhiri perulangan, "
        "misalnya |f′| < ε atau selisih nilai fungsi antar-langkah < ε. Sisa besar gradien "
        "menunjukkan seberapa dekat titik berjalan ke titik kritis.",
        "Pertama tentukan ε, lalu catat besar gradien dan nilai fungsi setiap langkah, kemudian "
        "hentikan bila salah satu syarat terpenuhi, misalnya f(x) = x² dengan α = 0,5 dari x₀ = 4 "
        "memberi |f′| berturut-turut 8; 4; 2; 1 sehingga syarat |f′| < 0,5 terpenuhi pada langkah "
        "keempat.",
        "Contoh: f(x) = x² dengan α = 0,5 dari x₀ = 4 memberi deret 4 → 0 → 0 sehingga berhenti "
        "pada langkah kedua dengan sisa besar gradien nol. Latihan: tentukan langkah berhenti bila "
        "ε = 0,1 pada f(x) = x² dengan α = 0,25 dari x₀ = 2.",
        "Pembahasan kondisi berhenti di sini bersifat praktis; syarat yang menjamin galat akhir "
        "terbatas dan analisis laju penurunannya menjadi bahan Ilmu Komputer Buku 33 Bab 19.",
        "Subbab ini memakai gagasan kriteria berhenti Bab 17 Subbab D dan menutup rangkaian metode "
        "numerik pada buku ini.",
        "Menghentikan perulangan setelah jumlah langkah tetap tanpa memeriksa besar gradien, "
        "sehingga titik yang dilaporkan belum tentu dekat ke titik kritis.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.4 kriteria "
        "penghentian dan tafsiran galat.",
    ),
    s(
        "Kasus batas: perulangan yang berhenti di titik pelana",
        "Pembaca mampu menunjukkan bahwa metode gradien dapat berhenti di titik pelana karena "
        "gradiennya nol di sana, lalu menjelaskan mengapa hal itu terjadi.",
        [
            "Contoh f(x, y) = x² − y² yang gradiennya nol di (0, 0) padahal titik itu bukan optimum",
            "Pergerakan sepanjang arah yang justru menaikkan nilai fungsi",
            "Kesimpulan bahwa gradien nol hanya syarat perlu, bukan syarat cukup",
        ],
        "Titik pelana adalah titik dengan gradien nol yang bukan maksimum maupun minimum. Metode "
        "gradien berhenti di titik semacam itu karena tidak ada arah menurun yang terdeteksi, "
        "walaupun nilainya bukan nilai terbaik.",
        "Pertama periksa besar gradien di titik berhenti, lalu bila nol periksa jenis titiknya "
        "dengan uji turunan kedua, kemudian bila ternyata titik pelana ubah titik awal, misalnya "
        "f(x, y) = x² − y² dari (0,1; 0,1) bergerak menjauh dari sumbu y tetapi tetap mendekati "
        "titik pelana pada arah x.",
        "Contoh: f(x, y) = x² − y² mempunyai gradien nol di (0, 0) sehingga perulangan berhenti di "
        "sana, padahal titik itu bukan optimum karena nilainya dapat dibesarkan dengan menambah y. "
        "Latihan: jelaskan mengapa titik awal (0, 0) pada fungsi itu membuat metode gradien "
        "berhenti seketika.",
        "Pembahasan berhenti pada pengenalan keadaan berhenti palsu; penggolongan titik kritis "
        "secara lengkap dan teknik keluar dari titik pelana menjadi bahan Ilmu Komputer Buku 33 "
        "serta Buku 18 Bab 8.",
        "Subbab ini menutup Bab 18 dan menyatukan pesan Bab 16 Subbab E dengan metode numerik, "
        "yaitu gradien nol belum tentu optimum.",
        "Menyimpulkan titik berhenti metode gradien sebagai jawaban akhir hanya karena gradiennya "
        "nol, tanpa memeriksa jenis titiknya.",
        "Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 4 "
        "syarat titik stasioner dan perangkap titik pelana.",
    ),
)
