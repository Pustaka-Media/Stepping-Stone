# -*- coding: utf-8 -*-
"""bab39_c24.py — Bab 24 Buku 39: Studi Kasus: Membangun Satu Rantai Bukti Lengkap dari Awal."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), contoh rantai bukti lengkap."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), contoh bukti berantai."
S3 = "MIT OpenCourseWare 18.100A, *Case Studies*, rantai bukti dari aksioma ke teorema."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan teorema dasar kalkulus."

BAB = bab(
    "Studi Kasus: Membangun Satu Rantai Bukti Lengkap dari Awal",
    "Bab ini menuntun pembangunan satu rantai teorema lengkap dari kelengkapan sampai teorema dasar kalkulus, dengan seluruh "
    "ketergantungan yang didaftarkan.",
    "Pembahasan dibatasi pada satu rantai dengan mata rantai terpilih. Cabang akibat yang tidak dipakai pada rantai itu hanya "
    "disebut namanya.",
    s(
        "Menetapkan klaim akhir dan daftar mata rantai",
        "Pembaca mampu menetapkan klaim akhir rantai beserta daftar mata rantainya.",
        ["Klaim akhir", "Mata rantai terpilih", "Ketergantungan"],
        "Klaim akhir rantai ini adalah teorema dasar kalkulus dari sifat kelengkapan. Daftar mata rantainya memuat supremum, jaminan "
        "selang bersarang, teorema nilai ekstrem, dan kriteria keterintegralkan.",
        "Tetapkan klaim akhirnya, susun daftar mata rantainya, lalu periksa tiap ketergantungannya.",
        "Contoh: rantai memuat kelengkapan, supremum, teorema nilai ekstrem, kriteria keterintegralkan, dan teorema dasar kalkulus. "
        "Latihan: susun daftar mata rantai untuk klaim akhir berupa teorema nilai rata-rata.",
        "Pembahasan tidak membahas cabang yang tidak dipakai; mata rantai terpilih dipakai.",
        "Subbab ini melanjutkan rantai Bab 21 dan menjadi langkah pertama studi kasus.",
        "Menyusun daftar mata rantai tanpa memeriksa urutan ketergantungannya.",
        S3,
    ),
    s(
        "Membuktikan mata rantai pertama",
        "Pembaca mampu membuktikan mata rantai pertama dari aksioma kelengkapan.",
        ["Supremum", "Sifat epsilon", "Bukti dua langkah"],
        "Mata rantai pertama membuktikan keberadaan supremum bagi himpunan terbatas atas. Pembuktiannya memakai kelengkapan dan "
        "pola dua langkah yang baku.",
        "Nyatakan klaimnya, gunakan kelengkapan, lalu jalankan pola dua langkah supremum.",
        "Contoh: himpunan bilangan berbentuk satu dikurangi satu per n memiliki supremum satu dengan bukti dua langkah. Latihan: "
        "buktikan supremum himpunan satu per n.",
        "Pembahasan tidak membahas supremum himpunan tak terbatas; himpunan terbatas dipakai.",
        "Subbab ini melanjutkan Subbab A dan pola supremum Bab 17.",
        "Melewati langkah kedua sehingga supremumnya belum terbukti.",
        S1,
    ),
    s(
        "Menyambung ke teorema kekontinuan",
        "Pembaca mampu menyambung mata rantai supremum ke teorema kekontinuan.",
        ["Jaminan selang", "Teorema nilai ekstrem", "Kesimpulan antara"],
        "Supremum memberi jaminan selang bersarang, yang lalu dipakai membuktikan teorema nilai antara. Teorema nilai ekstrem "
        "diperoleh dari kelengkapan melalui himpunan nilai fungsi.",
        "Sambungkan supremum ke jaminan selang, gunakan jaminan itu untuk teorema nilai antara, lalu catat ketergantungannya.",
        "Contoh: keberadaan akar polinomial pangkat tiga dikurangi fungsi dikurangi satu mengikuti teorema nilai antara. Latihan: "
        "sambungkan rantai itu ke teorema nilai rata-rata.",
        "Pembahasan tidak membahas seluruh teorema kekontinuan; dua teorema utama dipakai.",
        "Subbab ini melanjutkan Subbab B dan Bab 4 serta Bab 5.",
        "Memakai teorema nilai antara untuk membuktikan jaminan selang sehingga rantainya melingkar.",
        S2,
    ),
    s(
        "Menyambung ke integrabilitas dan teorema dasar",
        "Pembaca mampu menyambung rantai sampai teorema dasar kalkulus.",
        ["Kekontinuan", "Kriteria keterintegralkan", "Teorema dasar"],
        "Kekontinuan yang sudah diperoleh dipakai membuktikan kriteria keterintegralkan, yang lalu dipakai membuktikan kedua bagian "
        "teorema dasar kalkulus.",
        "Sambungkan kekontinuan ke kriteria, gunakan kriteria untuk teorema dasar, lalu periksa kelengkapan rantainya.",
        "Contoh: integral fungsi kuadrat dari nol sampai satu bernilai sepertiga, diperoleh lewat antiturunan yang keabsahannya "
        "berasal dari teorema dasar. Latihan: hitung integral fungsi identitas dengan rantai yang sama.",
        "Pembahasan tidak membahas perluasan teorema dasar; kasus fungsi kontinu dipakai.",
        "Subbab ini melanjutkan Subbab C dan Bab 14 serta Bab 15.",
        "Memakai teorema dasar tanpa menyebut kriteria keterintegralkan sebagai dasarnya.",
        S4,
    ),
    s(
        "Memeriksa kelengkapan rantai",
        "Pembaca mampu memeriksa kelengkapan rantai beserta titik yang masih diterima.",
        ["Tidak ada mata rantai hilang", "Titik yang diterima", "Klaim akhir tercapai"],
        "Pemeriksaan menelusuri rantai dari klaim akhir ke akar untuk memastikan tidak ada mata rantai yang hilang. Titik yang "
        "masih diterima tanpa bukti rinci, seperti kelengkapan sebagai hasil konstruksi, harus disebut.",
        "Telusuri rantai dari akhir ke akar, tandai mata rantai yang hilang, lalu sebutkan titik yang masih diterima.",
        "Contoh: rantai ini utuh asalkan kelengkapan diterima dari konstruksi potongan Dedekind. Latihan: periksa rantai Anda "
        "sendiri dengan cara yang sama.",
        "Pembahasan tidak membahas pembuktian konstruksi secara rinci; kelengkapan diterima sebagai hasilnya.",
        "Subbab ini menutup Bab 24 dan seluruh Buku 39.",
        "Menyebut rantai lengkap padahal satu mata rantainya hanya diterima tanpa bukti.",
        S1,
    ),
)
