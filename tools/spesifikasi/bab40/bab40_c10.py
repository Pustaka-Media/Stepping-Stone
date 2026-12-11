# -*- coding: utf-8 -*-
"""bab40_c10.py — Bab 10 Buku 40: Model Ekonomi Sederhana: Biaya, Pendapatan, dan Permintaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 optimasi penerapan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penerapan ekonomi."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Economics Applications*, biaya dan pendapatan."
S4 = "Paul's Online Math Notes, *Calculus — Business Applications*, contoh penerapan ekonomi."

BAB = bab(
    "Model Ekonomi Sederhana: Biaya, Pendapatan, dan Permintaan",
    "Bab ini menyusun hubungan biaya, pendapatan, dan permintaan sebagai model kuantitatif dasar, lalu memakai alat kalkulus untuk "
    "menjawab pertanyaan laba.",
    "Pembahasan dibatasi pada satu jenis barang dengan hubungan permintaan linear. Model persaingan dan model dinamis tidak "
    "dibahas.",
    s(
        "Fungsi biaya dan biaya marginal",
        "Pembaca mampu menyusun fungsi biaya dan menafsirkan biaya marginalnya.",
        ["Biaya tetap", "Biaya per satuan", "Turunan biaya"],
        "Fungsi biaya memuat biaya tetap dan biaya yang bergantung jumlah produksi. Turunannya, yaitu biaya marginal, menyatakan "
        "tambahan biaya untuk satu satuan tambahan.",
        "Tentukan biaya tetapnya, tentukan biaya per satuannya, lalu turunkan fungsinya untuk memperoleh biaya marginal.",
        "Contoh: biaya 50 ditambah 3 per satuan memberi biaya 350 untuk seratus satuan dengan biaya marginal 3. Latihan: hitung "
        "biaya untuk dua ratus satuan.",
        "Pembahasan tidak membahas biaya bertingkat; biaya linear dipakai pada bab ini.",
        "Subbab ini melanjutkan kalibrasi Bab 9 dan menjadi fungsi pertama bab.",
        "Menganggap biaya marginal sama dengan biaya rata-rata per satuan.",
        S3,
    ),
    s(
        "Fungsi permintaan dan pendapatan",
        "Pembaca mampu menyusun fungsi pendapatan dari fungsi permintaan.",
        ["Harga bergantung jumlah", "Pendapatan sebagai hasil kali", "Bentuk kuadratik"],
        "Fungsi permintaan menyatakan harga yang bersedia dibayar pada setiap jumlah. Pendapatan adalah harga dikali jumlah "
        "sehingga menjadi fungsi kuadratik bila permintaannya linear.",
        "Tulis fungsi permintaannya, kalikan dengan jumlahnya, lalu susun fungsi pendapatannya.",
        "Contoh: permintaan dengan harga 50 dikurangi dua kali jumlah memberi pendapatan terbesar pada dua belas setengah satuan "
        "dengan nilai 312,5. Latihan: hitung pendapatan pada sepuluh satuan.",
        "Pembahasan tidak membahas permintaan tak linear; permintaan linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi fungsi kedua.",
        "Mengalikan harga dengan harga, bukan dengan jumlah, sehingga pendapatannya keliru.",
        S1,
    ),
    s(
        "Laba dan titik pulang pokok",
        "Pembaca mampu menghitung laba serta titik pulang pokoknya.",
        ["Laba sebagai selisih", "Titik pulang pokok", "Daerah untung"],
        "Laba adalah pendapatan dikurangi biaya. Titik pulang pokok terjadi ketika labanya nol, dan daerah di antaranya "
        "menghasilkan laba positif.",
        "Susun fungsi labanya, cari akar persamaan laba nol, lalu tentukan daerah yang memberi laba positif.",
        "Contoh: pendapatan kuadratik dan biaya linear memberi dua titik pulang pokok yang membatasi daerah untung. Latihan: cari "
        "titik pulang pokok untuk permintaan yang berbeda.",
        "Pembahasan tidak membahas pajak dan biaya tak terduga; model dasar dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi besaran keputusan.",
        "Menganggap laba positif di semua jumlah produksi.",
        S4,
    ),
    s(
        "Menentukan jumlah terbaik",
        "Pembaca mampu menentukan jumlah produksi yang memberi laba terbesar.",
        ["Turunan laba", "Turunan nol", "Pemeriksaan tanda"],
        "Laba terbesar dicari pada titik dengan turunan nol. Pemeriksaan tanda turunan di sekitarnya memastikan titik itu benar-"
        "benar maksimum, bukan minimum.",
        "Turunkan fungsi labanya, cari titik turunan nolnya, lalu periksa tanda turunannya di kedua sisinya.",
        "Contoh: laba dari permintaan linear dan biaya linear mencapai puncaknya pada jumlah tertentu yang dapat dihitung dari "
        "parameternya. Latihan: tentukan jumlah terbaik untuk parameter pilihan Anda.",
        "Pembahasan tidak membahas kendala kapasitas; jumlah dianggap bebas.",
        "Subbab ini melanjutkan Subbab C dan optimasi Buku 05.",
        "Menerima titik turunan nol tanpa memeriksa apakah titik itu maksimum.",
        S2,
    ),
    s(
        "Batas model ekonomi sederhana",
        "Pembaca mampu menyebutkan batas model ekonomi sederhana ini.",
        ["Satu barang", "Permintaan linear", "Tanpa persaingan"],
        "Model ini hanya membahas satu barang dengan permintaan linear dan tanpa pesaing. Keadaan nyata dengan beberapa barang, "
        "perubahan selera, dan persaingan menuntut model yang lebih kaya.",
        "Periksa jumlah barangnya, periksa bentuk permintaannya, lalu tentukan apakah modelnya memadai.",
        "Contoh: potongan harga pesaing menggeser fungsi permintaan sehingga model ini tidak lagi berlaku. Latihan: sebutkan dua "
        "keadaan yang membuat model ini tidak memadai.",
        "Pembahasan tidak membahas model persaingan; batasnya yang ditandai.",
        "Subbab ini menutup Bab 10 dan menyambung ke model aliran Bab 11.",
        "Memakai hasil model untuk keputusan nyata tanpa menyebut batasnya.",
        S3,
    ),
)
