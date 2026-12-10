# -*- coding: utf-8 -*-
"""bab22_c16.py — Bab 16 Buku 22: Latihan Terpadu Operasi Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.6 latihan vektor."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Vector Operations*."

BAB = bab(
    "Latihan Terpadu Operasi Vektor",
    "Bab ini menggabungkan seluruh operasi vektor dalam satu rangkaian latihan sebelum medan diperkenalkan penuh.",
    "Tanpa medan vektor pada latihan ini; medan dipakai pada Bab 17.",
    s(
        "Latihan panjang, sudut, dan vektor satuan",
        "Pembaca mampu menyelesaikan latihan gabungan vektor, lalu memeriksa hasilnya dengan panjang yang diketahui.",
        ["Gabungan panjang dan sudut", "Vektor satuan dari kombinasi linear", "Contoh u = ⟨2, −1, 2⟩"],
        "Latihan gabungan menuntut pemakaian berurutan operasi panjang, sudut, dan penormalan. Pemeriksaan dilakukan dengan "
        "panjang hasil yang sudah diketahui.",
        "Pertama hitung panjangnya, lalu hitung sudutnya, kemudian normalkan hasilnya, misalnya u = ⟨2, −1, 2⟩.",
        "Contoh: u = ⟨2, −1, 2⟩ berpanjang 3 sehingga vektor satuannya ⟨2/3, −1/3, 2/3⟩. Latihan: hitung sudut u dengan sumbu x.",
        "Pembahasan tidak memakai vektor berdimensi lebih dari tiga; seluruh latihan dibatasi pada ruang tiga dimensi.",
        "Subbab ini memakai Bab 1 dan Bab 2 serta menjadi pemanasan Bab 17.",
        "Menormalkan vektor setelah membulatkan komponennya, sehingga panjang hasilnya tidak tepat satu.",
        S1,
    ),
    s(
        "Latihan hasil kali titik dan proyeksi",
        "Pembaca mampu menyelesaikan latihan proyeksi, lalu memeriksa hasilnya tegak lurus terhadap sisa vektornya.",
        ["Proyeksi pada arah tertentu", "Sisa vektor yang tegak lurus proyeksi", "Contoh proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩"],
        "Sisa vektor setelah dikurangi proyeksinya selalu tegak lurus terhadap arah proyeksi. Pemeriksaan itu menjadi cara cepat "
        "memastikan hasilnya benar.",
        "Pertama hitung proyeksinya, lalu kurangkan dari vektor asal, kemudian periksa hasil kali titik sisanya dengan arah "
        "proyeksi, misalnya proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩.",
        "Contoh: proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩ adalah ⟨0, 3, 0⟩ dengan sisa ⟨1, 0, 2⟩ yang tegak lurus arahnya. Latihan: "
        "proyeksikan ⟨2, 2, 1⟩ pada ⟨1, 0, 0⟩.",
        "Pembahasan tidak membahas proyeksi pada bidang miring; proyeksi dibatasi pada satu arah vektor.",
        "Subbab ini memakai Subbab C Bab 2 dan Subbab A.",
        "Menganggap sisa vektor selalu tegak lurus tanpa memeriksa hasil kali titiknya.",
        S2,
    ),
    s(
        "Latihan hasil kali vektor dan luas",
        "Pembaca mampu menyelesaikan latihan luas, lalu memeriksa hasilnya dengan rumus bangun datar.",
        ["Luas segitiga dari tiga titik", "Luas jajar genjang dari dua vektor", "Contoh segitiga (0, 0, 0), (2, 0, 0), (0, 3, 0)"],
        "Luas segitiga dari tiga titik dihitung dari setengah panjang hasil kali vektor dua sisinya. Pemeriksaannya memakai rumus "
        "luas bangun datar biasa.",
        "Pertama bentuk dua vektor sisinya, lalu hitung hasil kali vektornya, kemudian ambil setengah panjangnya, misalnya "
        "segitiga pada bidang xy.",
        "Contoh: segitiga (0, 0, 0), (2, 0, 0), (0, 3, 0) berluas 3, sesuai rumus setengah alas kali tinggi. Latihan: hitung luas "
        "segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1).",
        "Pembahasan tidak membahas luas permukaan lengkung; latihan dibatasi bangun bersisi lurus.",
        "Subbab ini memakai Subbab C Bab 3 dan Subbab B.",
        "Lupa membagi dua untuk luas segitiga, sehingga hasilnya dua kali lipat.",
        S3,
    ),
    s(
        "Latihan garis dan bidang",
        "Pembaca mampu menyelesaikan latihan garis dan bidang, lalu memeriksa titik potongnya dengan substitusi balik.",
        ["Garis melalui dua titik", "Bidang melalui tiga titik", "Contoh titik tembus garis pada bidang"],
        "Latihan garis dan bidang digabungkan dengan memeriksa titik tembusnya. Substitusi balik ke kedua persamaan memastikan "
        "titik itu benar.",
        "Pertama susun persamaan garisnya, lalu susun bidangnya, kemudian cari titik tembusnya dan periksa, misalnya garis melalui "
        "dua titik pada bidang x + y + z = 1.",
        "Contoh: garis dari (0, 0, 1) ke (1, 0, 0) menembus bidang z = 0 di titik (1, 0, 0). Latihan: cari titik tembus garis "
        "(t, t, 1 − t) pada bidang z = 0.",
        "Pembahasan tidak membahas jarak garis ke bidang; bentuk itu hanya dipakai sebagai pemeriksaan di latihan.",
        "Subbab ini memakai Bab 4 serta hasil Subbab C pada latihan proyeksi.",
        "Memeriksa titik tembus hanya pada persamaan garis, sehingga kekeliruan pada bidangnya lolos.",
        S1,
    ),
    s(
        "Laporan hasil latihan operasi vektor",
        "Pembaca mampu menyusun laporan latihan, lalu melengkapi kelima bagiannya.",
        ["Vektor masukan, operasi, langkah, hasil, pemeriksaan", "Pemeriksaan pada tiap bagian", "Contoh laporan luas segitiga"],
        "Laporan latihan memuat vektor masukan, operasi yang dipakai, langkah hitung, hasil, dan pemeriksaan. Kelima bagian itu "
        "diperiksa satu per satu sebelum laporan ditutup.",
        "Pertama tuliskan masukannya, lalu operasinya, kemudian langkah dan hasilnya, dan terakhir pemeriksaannya, misalnya "
        "laporan luas segitiga.",
        "Contoh: laporan luas segitiga memuat tiga titik, hasil kali vektor, panjangnya, hasil 3, dan pemeriksaan dengan rumus "
        "alas kali tinggi. Latihan: susun laporan untuk latihan proyeksi.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan vektor.",
        "Melaporkan hasil akhir tanpa menyertakan pemeriksaan, sehingga kekeliruan tanda tidak terlihat.",
        S2,
    ),
)
