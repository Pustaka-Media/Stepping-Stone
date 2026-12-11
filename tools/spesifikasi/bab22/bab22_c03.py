# -*- coding: utf-8 -*-
"""bab22_c03.py — Bab 3 Buku 22: Hasil Kali Vektor dan Luas Paralelogram."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 hasil kali vektor."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 hasil kali silang."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Cross Products*."

BAB = bab(
    "Hasil Kali Vektor dan Luas Paralelogram",
    "Bab ini menghitung hasil kali vektor dan menafsirkannya sebagai luas dan arah tegak lurus dua vektor.",
    "Tanpa penerapan pada momen gaya dan torsi; penerapannya diserahkan ke cabang Fisika.",
    s(
        "Definisi hasil kali vektor melalui determinan",
        "Pembaca mampu menghitung hasil kali vektor, lalu memeriksa arahnya dengan aturan tangan kanan.",
        ["Determinan tiga baris", "Urutan i, j, k yang tetap", "Contoh ⟨1, 2, 3⟩ × ⟨0, 1, 4⟩"],
        "Hasil kali vektor u × v adalah vektor yang komponennya berasal dari determinan tiga kali tiga. Urutan komponen i, j, k "
        "tidak boleh bertukar.",
        "Pertama susun determinan dengan baris i, j, k, lalu baris komponen u, kemudian baris komponen v, misalnya "
        "⟨1, 2, 3⟩ × ⟨0, 1, 4⟩.",
        "Contoh: ⟨1, 2, 3⟩ × ⟨0, 1, 4⟩ = ⟨8 − 3, 0 − 4, 1 − 0⟩ = ⟨5, −4, 1⟩. Latihan: hitung ⟨2, 0, 1⟩ × ⟨1, 1, 0⟩.",
        "Pembahasan tidak membahas hasil kali vektor pada ruang berdimensi lebih dari tiga; hasilnya hanya terdefinisi di ruang "
        "tiga dimensi.",
        "Subbab ini memakai determinan Buku 15 Bab 4 dan hasil kali titik Bab 2.",
        "Mengalikan komponen sejenis seperti hasil kali titik, sehingga hasilnya berupa vektor yang salah.",
        S1,
    ),
    s(
        "Sifat antisimetri dan hasil kali dengan diri sendiri",
        "Pembaca mampu memakai sifat antisimetri, lalu menjelaskan akibatnya pada urutan operan.",
        ["Pertukaran operan membalik tanda", "Hasil kali vektor dengan dirinya nol", "Contoh v × u"],
        "Hasil kali vektor bersifat antisimetri sehingga v × u = −(u × v). Vektor yang dikalikan dengan dirinya sendiri memberi "
        "vektor nol.",
        "Pertama hitung u × v, lalu tukar urutannya, kemudian periksa tandanya, misalnya v × u untuk pasangan pada Subbab A.",
        "Contoh: ⟨0, 1, 4⟩ × ⟨1, 2, 3⟩ = ⟨−5, 4, −1⟩, yaitu negatif hasil Subbab A. Latihan: hitung ⟨1, 1, 0⟩ × ⟨2, 0, 1⟩ dan "
        "bandingkan dengan Subbab A.",
        "Pembahasan tidak membahas geometri aljabar luar secara umum; sifat yang dipakai hanya pada ruang tiga dimensi.",
        "Subbab ini memakai Subbab A dan sifat komutatif yang tidak berlaku di sini.",
        "Menganggap hasilnya sama saat urutan operan ditukar, sehingga arah normalnya terbalik.",
        S2,
    ),
    s(
        "Luas paralelogram dan segitiga",
        "Pembaca mampu menghitung luas dari panjang hasil kali vektor, lalu memakainya untuk luas segitiga.",
        ["Panjang hasil kali vektor sebagai luas", "Luas segitiga setengah luas paralelogram", "Contoh luas ⟨1, 2, 0⟩ dan ⟨0, 1, 2⟩"],
        "Panjang hasil kali vektor dua vektor sama dengan luas paralelogram yang dibentuknya. Luas segitiga dengan dua sisi "
        "vektor itu setengah dari luas paralelogram.",
        "Pertama hitung hasil kali vektornya, lalu hitung panjangnya, kemudian bagi dua bila yang dicari segitiga, misalnya "
        "⟨1, 2, 0⟩ dan ⟨0, 1, 2⟩.",
        "Contoh: ⟨1, 2, 0⟩ × ⟨0, 1, 2⟩ = ⟨4, −2, 1⟩ berpanjang 4,58 sehingga luas segitiganya 2,29. Latihan: hitung luas "
        "paralelogram ⟨2, 1, 0⟩ dan ⟨0, 1, 3⟩.",
        "Pembahasan tidak membahas luas bidang lengkung; luas di sini hanya untuk bangun datar bersisi lurus.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Memakai hasil kali titik sebagai pengganti panjang hasil kali vektor, sehingga luasnya salah satuan.",
        S3,
    ),
    s(
        "Hubungan tegak lurus dengan kedua vektor asal",
        "Pembaca mampu memeriksa ketegaklurusan hasil, lalu menjelaskan mengapa hasilnya tegak lurus kedua operan.",
        ["Hasil kali titik dengan operan bernilai nol", "Arah normal bidang", "Contoh pemeriksaan ⟨5, −4, 1⟩"],
        "Hasil kali vektor selalu tegak lurus terhadap kedua vektor asalnya. Pemeriksaannya dilakukan dengan hasil kali titik "
        "yang harus bernilai nol.",
        "Pertama hitung hasil kali vektornya, lalu hitung hasil kali titiknya dengan masing-masing operan, kemudian periksa "
        "nilainya nol, misalnya ⟨5, −4, 1⟩.",
        "Contoh: ⟨5, −4, 1⟩·⟨1, 2, 3⟩ = 5 − 8 + 3 = 0 dan ⟨5, −4, 1⟩·⟨0, 1, 4⟩ = 0 − 4 + 4 = 0. Latihan: periksa hasil Subbab A "
        "untuk pasangan kedua.",
        "Pembahasan tidak membahas pemilihan arah normal luar dan dalam; arah itu dipilih pada bab permukaan.",
        "Subbab ini memakai Subbab A dan uji tegak lurus Bab 2.",
        "Menerima hasil yang tidak tegak lurus karena tidak memeriksa hasil kali titiknya.",
        S1,
    ),
    s(
        "Kasus batas: vektor sejajar dan hasil nol",
        "Pembaca mampu mengenali vektor sejajar, lalu menjelaskan hasil kali vektor yang lenyap.",
        ["Vektor sejajar memberi hasil nol", "Kelipatan skalar sebagai penanda kesejajaran", "Contoh ⟨2, 4, 6⟩ dan ⟨1, 2, 3⟩"],
        "Dua vektor sejajar bila salah satunya kelipatan skalar yang lain, dan hasil kali vektornya adalah vektor nol. Keadaan "
        "itu menandakan luas paralelogramnya nol.",
        "Pertama periksa apakah komponennya berkelipatan sama, lalu hitung hasil kali vektornya, kemudian tafsirkan hasil nol "
        "sebagai kesejajaran, misalnya ⟨2, 4, 6⟩ dan ⟨1, 2, 3⟩.",
        "Contoh: ⟨2, 4, 6⟩ × ⟨1, 2, 3⟩ = ⟨0, 0, 0⟩ sehingga keduanya sejajar dan luas paralelogramnya nol. Latihan: periksa "
        "kesejajaran ⟨1, 0, 2⟩ dengan ⟨3, 0, 6⟩.",
        "Pembahasan tidak membahas hampir sejajar dan galat pembulatan; contoh memakai bilangan bulat yang tepat.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian hasil kali vektor.",
        "Menganggap hasil nol sebagai kesalahan hitung, padahal operannya memang sejajar.",
        S2,
    ),
)
