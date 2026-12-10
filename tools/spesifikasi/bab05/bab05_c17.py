# -*- coding: utf-8 -*-
"""bab05_c17.py — Bab 17 Buku 05: Optimasi Numerik: Metode Newton dan Sekan."""

from _umum import bab, s

BAB = bab(
    "Optimasi Numerik: Metode Newton dan Sekan",
    "Bab ini berpindah dari penyelesaian eksak ke hampiran berulang: titik kritis yang tidak dapat "
    "diselesaikan secara aljabar dicari dengan pendekatan garis singgung (Newton) atau dengan "
    "pendekatan garis potong (sekan). Penekanannya pada susunan langkah, kriteria berhenti, dan "
    "cara mengenali kegagalan, bukan pada pembuktian laju konvergensi yang menjadi bahan analisis "
    "numerik lanjut.",
    s(
        "Masalah yang menuntut penyelesaian numerik",
        "Pembaca mampu mengenali keadaan ketika titik kritis tidak dapat dicari secara eksak, "
        "lalu memutuskan bahwa pendekatan berulang diperlukan beserta alasannya.",
        [
            "Ciri fungsi yang titik kritisnya tidak dapat dinyatakan dalam bentuk tertutup",
            "Contoh f′(x) = x⁵ − x − 1 yang akarnya tidak dapat ditulis dengan akar sederhana",
            "Pernyataan bahwa jawaban numerik selalu disertai batas ketelitian",
        ],
        "Penyelesaian numerik adalah hampiran nilai yang dicari melalui langkah berulang sampai "
        "memenuhi batas ketelitian. Hasilnya selalu berupa nilai hampiran dengan galat yang dapat "
        "diperkirakan, bukan nilai eksak.",
        "Pertama coba selesaikan persamaannya secara aljabar, lalu bila bentuknya tidak dapat "
        "dipecahkan dengan cara elementer, tentukan batas ketelitian yang diminta, kemudian pilih "
        "metode berulang yang sesuai, misalnya akar x⁵ − x − 1 = 0 dicari dengan batas 10⁻⁶.",
        "Contoh: persamaan x⁵ − x − 1 = 0 tidak dapat diselesaikan dengan rumus akar sederhana, "
        "sehingga pendekatan berulang diperlukan dan jawabannya dilaporkan sebagai "
        "x ≈ 1,167304 dengan galat. Latihan: sebutkan mengapa x³ − 2x − 5 = 0 juga menuntut "
        "pendekatan serupa.",
        "Pengenalan keadaan ini tidak menyelesaikan apa pun; metodenya disusun pada Subbab B "
        "sampai D, dan pembahasan galat secara formal menjadi bahan analisis numerik lanjut.",
        "Subbab ini melanjutkan Subbab D Bab 4 yang sudah menyebut penyelesaian tanpa bentuk "
        "tertutup, dan memakai bahan persamaan polinomial dari Buku 01 Bab 6.",
        "Melaporkan hasil pendekatan sebagai nilai eksak tanpa menyebutkan batas ketelitiannya, "
        "sehingga angka yang dilaporkan terkesan lebih tepat daripada kenyataannya.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2 pengantar "
        "penyelesaian persamaan tak linear.",
    ),
    s(
        "Metode Newton berdasarkan garis singgung",
        "Pembaca mampu menjalankan metode Newton pada sebuah fungsi dan menyusun rumus "
        "perulangannya dari persamaan garis singgung di titik tebakan.",
        [
            "Penurunan rumus perulangan xn+1 = xn − f(xn)/f′(xn) dari garis singgung",
            "Pengerjaan tiga langkah pertama pada contoh f(x) = x² − 2 dengan tebakan awal 1",
            "Pemeriksaan hasil dengan menghitung f(xn) pada langkah terakhir",
        ],
        "Metode Newton memakai perulangan xn+1 = xn − f(xn)/f′(xn), yaitu titik potong garis "
        "singgung di xn dengan sumbu x. Metode ini dipakai mencari titik kritis dengan "
        "menerapkannya pada f′.",
        "Pertama tetapkan tebakan awal x₀, lalu hitung f(xn) dan f′(xn), kemudian susun xn+1 "
        "dengan rumus perulangan dan ulangi sampai selisih dua langkah kecil, misalnya f(x) = x² − "
        "2 memberi x₁ = 1,5 dan x₂ ≈ 1,4167.",
        "Contoh: mencari akar f(x) = x² − 2 dari x₀ = 1 memberi x₁ = 1,5, x₂ ≈ 1,41667, dan "
        "x₃ ≈ 1,41422 yang sudah dekat √2 ≈ 1,414214. Latihan: jalankan tiga langkah metode Newton "
        "untuk f(x) = x³ − 2 dari x₀ = 1.",
        "Metode ini dipakai sebagai alat hitung tanpa pembahasan laju konvergensinya; bukti "
        "konvergensi kuadratik dan penanganan akar berganda menjadi bahan Burden Bab 2.4 yang "
        "tidak disalin di sini.",
        "Subbab ini memakai aturan turunan dari Buku 04 Bab 2 dan garis singgung dari Buku 04 "
        "Bab 4, lalu hasilnya dipakai Subbab C sampai E.",
        "Lupa membagi dengan f′(xn) sehingga perulangannya berhenti di nilai yang sama, atau "
        "memakai f alih-alih f′ pada pembaginya.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 metode "
        "Newton.",
    ),
    s(
        "Metode sekan sebagai pengganti turunan",
        "Pembaca mampu menjalankan metode sekan pada fungsi yang turunannya mahal atau tidak "
        "tersedia, dan menjelaskan perbedaannya dengan metode Newton.",
        [
            "Rumus perulangan sekan xn+1 = xn − f(xn)(xn − xn−1)/(f(xn) − f(xn−1))",
            "Kebutuhan dua tebakan awal, berbeda dari Newton yang cukup satu",
            "Pengerjaan pada contoh yang sama dengan Subbab B agar dapat dibandingkan",
        ],
        "Metode sekan menghampiri turunan dengan hasil bagi beda hingga antara dua titik terakhir, "
        "sehingga tidak memerlukan f′. Rumusnya memakai dua nilai awal x₀ dan x₁.",
        "Pertama tetapkan dua tebakan awal, lalu hitung f di keduanya, kemudian susun xn+1 dengan "
        "rumus sekan dan ulangi, misalnya f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi "
        "x₂ ≈ 1,3333.",
        "Contoh: akar f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi x₂ ≈ 1,33333, x₃ ≈ 1,40000, "
        "dan x₄ ≈ 1,41463, lebih lambat daripada Newton tetapi tanpa memerlukan turunan. Latihan: "
        "jalankan dua langkah metode sekan untuk f(x) = x³ − 2 dari x₀ = 1 dan x₁ = 2.",
        "Perbandingan laju kedua metode hanya disebut secara kualitatif; orde konvergensi "
        "1,618 pada sekan dan 2 pada Newton tidak dibuktikan di sini dan menjadi bahan Burden "
        "Bab 2.4.",
        "Subbab ini memberi alternatif ketika f′ sukar dihitung, melanjutkan Subbab B dan "
        "memakai hasil bagi beda hingga dari Buku 01 Bab 23.",
        "Memakai satu tebakan awal saja pada metode sekan sehingga rumusnya tidak dapat dijalankan, "
        "atau menukar urutan pengurangan pada pembilang sehingga tandanya terbalik.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 metode "
        "sekan.",
    ),
    s(
        "Kriteria berhenti dan tafsiran galat",
        "Pembaca mampu menetapkan kriteria berhenti sebuah perulangan dan melaporkan hasil "
        "hampiran beserta galat yang menyertainya.",
        [
            "Tiga kriteria berhenti: selisih dua langkah, besar f(xn), dan jumlah langkah maksimum",
            "Hubungan selisih dua langkah dengan galat sebenarnya yang tidak diketahui",
            "Penulisan hasil akhir beserta batas ketelitiannya",
        ],
        "Kriteria berhenti adalah syarat yang dipakai menghentikan perulangan, misalnya "
        "|xn+1 − xn| < ε dengan ε batas ketelitian. Selisih dua langkah itu bukan galat sebenarnya, "
        "melainkan perkiraan galat.",
        "Pertama tetapkan ε dan jumlah langkah maksimum, lalu jalankan perulangan sampai salah "
        "satu syarat terpenuhi, kemudian laporkan hasil bersama banyaknya langkah, misalnya "
        "mencari akar x² − 2 dengan ε = 10⁻⁶ berhenti setelah empat langkah pada x ≈ 1,414214.",
        "Contoh: pada pencarian akar x² − 2 dengan ε = 10⁻⁶, perulangan berhenti di x₄ ≈ 1,414214 "
        "dengan selisih langkah terakhir sekitar 4 × 10⁻⁷, dan galat terhadap √2 hanya sekitar "
        "3 × 10⁻⁷. Latihan: tentukan banyaknya langkah yang diperlukan bila ε = 10⁻³ pada soal "
        "yang sama.",
        "Pembahasan galat dibatasi pada perkiraan praktis; batas galat yang dibuktikan secara "
        "formal dan analisis orde konvergensi menjadi bahan analisis numerik lanjut, sedangkan "
        "galat pembulatan pada hitungan desimal dibahas pada Buku 08 Bab 14.",
        "Subbab ini menutup rangkaian metode Subbab B dan C dengan syarat praktis yang dipakai "
        "pada setiap perhitungan berulang, termasuk metode gradien Bab 18.",
        "Menghentikan perulangan karena dua langkah berturut-turut sama padahal fungsinya belum "
        "mendekati nol, sehingga kegagalan metode dilaporkan sebagai keberhasilan.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 kriteria berhenti "
        "pada algoritme iteratif.",
    ),
    s(
        "Kasus batas: kegagalan metode Newton pada turunan nol dan tebakan jauh",
        "Pembaca mampu mengenali dua penyebab kegagalan metode Newton, yaitu f′(xn) = 0 dan "
        "tebakan awal yang terlalu jauh, lalu menyatakan tindakan yang harus diambil.",
        [
            "Kegagalan berupa pembagian oleh nol ketika f′(xn) = 0",
            "Contoh f(x) = x³ − 2x + 1 dari tebakan 1 yang berakhir di titik kritis f′",
            "Tindakan: ganti tebakan awal atau beralih ke metode yang lebih aman",
        ],
        "Kegagalan metode Newton terjadi ketika f′(xn) = 0 sehingga pembaginya nol, atau ketika "
        "perulangannya berayun jauh dari akar karena tebakan awal tidak cukup dekat. Metode ini "
        "tidak dijamin konvergen untuk sembarang tebakan awal.",
        "Pertama periksa f′ di sekitar tebakan awal, lalu bila ada titik dengan f′ = 0 di dekatnya "
        "pilih tebakan lain, kemudian pantau nilai f(xn) pada setiap langkah dan hentikan bila "
        "nilainya membesar, misalnya f(x) = x³ − 2x + 1 dari x₀ = 1 memberi f′(1) = 1 sehingga "
        "aman, tetapi dari x₀ = 0,577 hampir gagal.",
        "Contoh: f(x) = x³ − 2x + 1 mempunyai akar dekat 1,618; tebakan awal 1 memberi deretan "
        "yang konvergen, sedangkan tebakan awal 0,577 membuat f′ hampir nol sehingga langkahnya "
        "melompat jauh. Latihan: jelaskan mengapa tebakan awal 0 pada f(x) = x³ − 3x gagal dipakai "
        "pada metode Newton.",
        "Pembahasan berhenti pada pengenalan dua penyebab kegagalan; syarat cukup konvergensi dan "
        "metode yang dijamin konvergen seperti bagi dua menjadi bahan Burden Bab 2.1 dan Bab 2.4.",
        "Subbab ini menutup Bab 17 dan memberi alasan mengapa Bab 18 memakai metode yang berbeda, "
        "yaitu metode gradien yang tidak memerlukan turunan kedua.",
        "Memakai hasil perulangan yang berayun sebagai jawaban, padahal nilainya belum menuju akar "
        "dan selisih dua langkahnya hanya kebetulan kecil.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 kasus "
        "kegagalan metode Newton.",
    ),
)
