# -*- coding: utf-8 -*-
"""bab05_c14.py — Bab 14 Buku 05: Optimasi dengan Kendala Satu Variabel (Substitusi)."""

from _umum import bab, s

BAB = bab(
    "Optimasi dengan Kendala Satu Variabel (Substitusi)",
    "Bab ini merumuskan masalah optimasi berkendala secara terbuka, yaitu memaksimumkan atau "
    "meminimumkan f(x, y) dengan syarat g(x, y) = 0, lalu menyelesaikannya dengan menyatakan "
    "satu peubah dari kendala dan menyubstitusikannya. Metode ini berhasil bila kendalanya masih "
    "dapat diselesaikan terhadap salah satu peubah; bila tidak, pembaca diarahkan ke pengali "
    "Lagrange pada Bab 15.",
    s(
        "Bentuk umum masalah optimasi berkendala",
        "Pembaca mampu menuliskan masalah optimasi berkendala dalam bentuk baku, yaitu fungsi "
        "sasaran dua peubah beserta satu persamaan kendala, dan menyebutkan daerah layaknya.",
        [
            "Penulisan bentuk baku: optimumkan f(x, y) dengan syarat g(x, y) = 0",
            "Pembedaan fungsi sasaran dari fungsi kendala pada soal cerita",
            "Penggambaran daerah layak sebagai kurva kendala, bukan sebagai bidang",
        ],
        "Masalah optimasi berkendala adalah masalah mencari nilai terbaik f(x, y) hanya di antara "
        "pasangan (x, y) yang memenuhi g(x, y) = 0. Himpunan pasangan itu disebut kurva kendala "
        "atau daerah layak.",
        "Pertama sebut besaran yang dioptimalkan sebagai f(x, y), lalu tulis syarat yang mengikat "
        "sebagai g(x, y) = 0, kemudian pastikan keduanya tidak tertukar, misalnya luas kotak "
        "L = x·y yang dimaksimumkan dengan kendala keliling 2x + 2y = 40.",
        "Contoh: luas L(x, y) = x·y dengan kendala 2x + 2y = 40 mempunyai daerah layak berupa "
        "ruas garis lurus dari (20, 0) sampai (0, 20). Latihan: tuliskan bentuk baku masalah "
        "memaksimumkan volume kotak beralas persegi dengan bahan 300 cm², yaitu V(s, h) = s²h "
        "dengan kendala s² + 4sh = 300.",
        "Perumusan berhenti pada penulisan bentuk baku; penyelesaiannya dikerjakan pada Subbab B "
        "sampai E, sedangkan kendala yang tidak dapat diselesaikan terhadap satu peubah "
        "diserahkan ke Bab 15.",
        "Bentuk baku ini memakai bahasa Bab 1 Subbab A dan menambahkan satu persamaan pengikat, "
        "sehingga menjadi jembatan ke metode pengali Lagrange.",
        "Menukar fungsi sasaran dengan fungsi kendala, sehingga yang dioptimalkan justru syarat "
        "pengikatnya.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 12 bentuk umum optimasi berkendala.",
    ),
    s(
        "Menyatakan satu peubah dari kendala",
        "Pembaca mampu menyelesaikan persamaan kendala terhadap salah satu peubah dan memilih "
        "peubah yang paling mudah dinyatakan, sehingga fungsi sasaran berubah menjadi satu peubah.",
        [
            "Penyelesaian kendala linear dan kendala kuadrat sederhana terhadap satu peubah",
            "Kriteria pemilihan peubah yang dinyatakan: kemudahan aljabar dan keabsahan tanda",
            "Contoh kendala x² + y² = 25 yang memberi y = ±√(25 − x²) beserta pemilihan cabang",
        ],
        "Menyatakan satu peubah berarti menulis y = φ(x) dari persamaan g(x, y) = 0. Fungsi φ "
        "disebut fungsi yang dinyatakan dari kendala, dan hanya berlaku pada cabang yang dipilih.",
        "Pertama pilih peubah yang paling sederhana untuk dinyatakan, lalu selesaikan kendala "
        "terhadap peubah itu, kemudian tentukan cabang tanda yang sesuai dengan soal, misalnya "
        "2x + 2y = 40 memberi y = 20 − x sedangkan x² + y² = 25 memberi y = √(25 − x²) untuk "
        "y ≥ 0.",
        "Contoh: kendala x² + y² = 25 dengan y ≥ 0 memberi y = √(25 − x²) sehingga fungsi sasaran "
        "f(x, y) = x + y menjadi f(x) = x + √(25 − x²). Latihan: nyatakan y dari kendala "
        "x·y = 12 untuk x > 0 dan tuliskan fungsi sasaran f(x, y) = x + y sebagai fungsi x.",
        "Penyelesaian kendala di sini dibatasi pada kendala yang dapat diselesaikan secara "
        "aljabar; kendala seperti x³ + y³ + xy = 4 tidak dapat diselesaikan dan menjadi contoh "
        "pembuka Bab 15.",
        "Kemampuan menyatakan peubah ini memakai manipulasi aljabar Buku 01 Bab 5 dan cabang "
        "tanda dari Buku 01 Bab 4.",
        "Melupakan cabang tanda negatif pada akar, sehingga jawaban yang sah di kuadran lain "
        "tidak diperiksa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "metode substitusi pada masalah berkendala.",
    ),
    s(
        "Menyelesaikan masalah berkendala dengan turunan satu peubah",
        "Pembaca mampu menentukan titik optimum masalah berkendala dengan menyubstitusikan hasil "
        "Subbab B ke fungsi sasaran, lalu memakai prosedur Bab 4 pada fungsi satu peubah yang "
        "terbentuk.",
        [
            "Susunan f(x) = F(x, φ(x)) sebagai fungsi sasaran satu peubah",
            "Penentuan selang x yang sah dari cabang kendala yang dipilih",
            "Penyelesaian f′(x) = 0 beserta pemeriksaan titik ujung selang",
        ],
        "Fungsi sasaran terbatas adalah fungsi satu peubah yang diperoleh setelah kendala dipakai. "
        "Titik optimum masalah berkendala adalah titik optimum fungsi terbatas itu pada selang "
        "yang sah.",
        "Pertama substitusikan y = φ(x) ke F, lalu tentukan selang sah x dari cabang kendala, "
        "kemudian jalankan prosedur Bab 4 pada fungsi terbatas itu, misalnya memaksimumkan "
        "f = x + y dengan x² + y² = 25 memberi f(x) = x + √(25 − x²) dan f′(x) = 0 pada "
        "x = 5/√2.",
        "Contoh: memaksimumkan x + y dengan kendala x² + y² = 25 memberi x = y = 5/√2 ≈ 3,536 dan "
        "nilai terbesar 5√2 ≈ 7,071. Latihan: maksimumkan x·y dengan kendala x + y = 10 untuk "
        "x, y > 0.",
        "Penyelesaian berbatas pada kendala yang sudah dinyatakan pada Subbab B; bila fungsi "
        "terbatas terlalu rumit untuk diturunkan, penyelesaian alternatif dengan pengali Lagrange "
        "dibahas pada Bab 15.",
        "Subbab ini menerapkan prosedur Bab 4 pada masalah berkendala dan menjadi pembanding "
        "hasil metode Lagrange pada Bab 15.",
        "Menyelesaikan f′(x) = 0 tanpa memeriksa selang sah, sehingga titik di luar cabang "
        "kendala ikut dilaporkan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 langkah metode "
        "substitusi.",
    ),
    s(
        "Pemilihan peubah yang paling murah dinyatakan",
        "Pembaca mampu membandingkan dua pilihan penyataan peubah pada kendala yang sama dan "
        "memilih yang memberi fungsi terbatas paling sederhana, lalu mempertanggungjawabkan "
        "pilihannya.",
        [
            "Perbandingan turunan fungsi terbatas pada dua pilihan penyataan peubah",
            "Contoh kendala x²y = 8 yang lebih murah dinyatakan sebagai y = 8/x²",
            "Kriteria murah: derajat turunan, jumlah suku, dan ada tidaknya akar",
        ],
        "Pilihan murah adalah pilihan yang menghasilkan fungsi terbatas dengan turunan paling "
        "sedikit suku dan tanpa akar. Kedua pilihan selalu memberi nilai optimum yang sama, "
        "tetapi biaya hitungnya berbeda.",
        "Pertama coba nyatakan y sebagai fungsi x, lalu coba sebaliknya, kemudian bandingkan "
        "bentuk turunannya dan pilih yang lebih sederhana, misalnya kendala x²y = 8 memberi "
        "y = 8/x² dengan turunan satu pecahan, sedangkan x = √(8/y) memuat akar.",
        "Contoh: meminimumkan x + y dengan kendala x²y = 8 memberi y = 8/x² sehingga fungsi "
        "terbatasnya x + 8/x² dengan f′(x) = 1 − 16/x³ dan titik kritis x = ∛16 ≈ 2,52. Latihan: "
        "pilih penyataan peubah yang paling murah untuk kendala x + y² = 9 pada y ≥ 0.",
        "Perbandingan ini hanya menyangkut biaya hitung, bukan keabsahan; kedua pilihan tetap sah "
        "selama cabang tandanya diperhatikan, dan pilihan yang keduanya rumit menjadi alasan "
        "memakai Bab 15.",
        "Subbab ini menegaskan bahwa metode substitusi adalah pilihan, bukan keharusan, dan "
        "menyiapkan perbandingan dengan pengali Lagrange.",
        "Memilih penyataan yang menghasilkan akar lalu menghabiskan waktu menurunkan bentuk "
        "berakar, padahal pilihan lain memberi pecahan sederhana.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 12 pemilihan cara substitusi.",
    ),
    s(
        "Kasus batas: kendala yang tidak dapat diselesaikan terhadap satu peubah",
        "Pembaca mampu mengenali kendala yang tidak dapat dinyatakan sebagai y = φ(x) dengan "
        "fungsi elementer, lalu menyatakan bahwa masalahnya harus diselesaikan dengan cara lain.",
        [
            "Contoh kendala x³ + y³ + xy = 4 yang tidak dapat diselesaikan secara elementer",
            "Pengenalan kendala yang hanya dapat diselesaikan secara implisit",
            "Pernyataan bahwa masalah semacam itu menjadi bahan Bab 15 dan Buku 07",
        ],
        "Kendala tak terselesaikan secara elementer adalah persamaan g(x, y) = 0 yang tidak dapat "
        "ditulis sebagai y = φ(x) dengan fungsi elementer. Pada keadaan itu hubungan antara x dan "
        "y tetap ada, tetapi tidak dapat dinyatakan secara eksplisit.",
        "Pertama coba selesaikan kendala terhadap tiap peubah, lalu bila keduanya gagal karena "
        "persamaannya berderajat tinggi atau bercampur, simpulkan bahwa metode substitusi tidak "
        "dapat dipakai, kemudian catat bahwa cara lain diperlukan, misalnya kendala "
        "x³ + y³ + xy = 4 gagal diselesaikan untuk y.",
        "Contoh: kendala x³ + y³ + xy = 4 tidak memberi bentuk y = φ(x) yang elementer, sehingga "
        "memaksimumkan f = x + y dengan kendala itu tidak dapat dikerjakan lewat substitusi. "
        "Latihan: periksa apakah kendala x² + y² + xy = 1 dapat diselesaikan terhadap y, lalu "
        "jelaskan jawabannya.",
        "Pengenalan kegagalan ini menghasilkan jawaban negatif, bukan penyelesaian; cara "
        "menyelesaikannya dengan pengali Lagrange menjadi isi Bab 15, dan turunan implisit yang "
        "dipakai di sana sudah dibangun pada Buku 07 Bab 1.",
        "Subbab ini menutup Bab 14 dengan alasan mengapa Bab 15 diperlukan, dan menghubungkan "
        "kembali jalur baca ke Buku 07.",
        "Memaksakan substitusi dengan mengkuadratkan atau memangkatkan kendala, sehingga "
        "muncul akar asing dan jawaban yang tidak memenuhi kendala asal.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "catatan tentang kendala yang sukar dinyatakan.",
    ),
)
