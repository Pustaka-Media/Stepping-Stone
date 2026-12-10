# -*- coding: utf-8 -*-
"""bab40_c01.py — Bab 1 Buku 40: Proses Pemodelan: Dari Masalah ke Persamaan dan Kembali."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 catatan pemodelan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penerapan kalkulus."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Mathematical Modeling*, siklus pemodelan."
S4 = "Paul's Online Math Notes, *Calculus — Modeling*, contoh penyusunan model."

BAB = bab(
    "Proses Pemodelan: Dari Masalah ke Persamaan dan Kembali",
    "Bab ini memetakan siklus pemodelan lengkap, yaitu observasi, asumsi, formulasi, penyelesaian, validasi, dan iterasi, lalu "
    "menempatkan tiap alat kalkulus pada tempatnya di dalam siklus itu.",
    "Pembahasan bersifat metodologis. Alat kalkulus yang dipakai hanya dirujuk beserta buku asalnya, bukan diturunkan ulang.",
    s(
        "Enam langkah siklus pemodelan",
        "Pembaca mampu menyebutkan enam langkah siklus pemodelan dan urutannya.",
        ["Observasi", "Asumsi dan formulasi", "Validasi dan iterasi"],
        "Siklus pemodelan berjalan dari observasi menuju asumsi, formulasi, penyelesaian, validasi, lalu iterasi. Langkah "
        "validasi dapat mengembalikan pekerjaan ke langkah asumsi bila hasilnya menyimpang.",
        "Daftar keenam langkahnya, tetapkan keluaran tiap langkah, lalu tandai kemungkinan kembalinya siklus.",
        "Contoh: pengukuran pertumbuhan tanaman memberi data yang menuntun asumsi laju sebanding ukuran tanaman. Latihan: susun "
        "keenam langkah untuk masalah antrean layanan.",
        "Pembahasan tidak membahas siklus pemodelan pada bidang ekonomi secara khusus; contoh lintas bidang dipakai.",
        "Subbab ini membuka buku dan menjadi kerangka seluruh bab.",
        "Melewati langkah validasi sehingga model dipakai tanpa pemeriksaan.",
        S3,
    ),
    s(
        "Keluaran tiap langkah",
        "Pembaca mampu menyebutkan keluaran yang harus dihasilkan tiap langkah.",
        ["Data", "Asumsi tertulis", "Model dan hasil uji"],
        "Tiap langkah menghasilkan keluaran yang dapat diperiksa: data terukur, daftar asumsi tertulis, persamaan model, nilai "
        "parameter, dan hasil uji terhadap data. Keluaran itu mencegah pekerjaan berjalan tanpa jejak.",
        "Tetapkan keluaran tiap langkahnya, periksa keberadaannya, lalu lanjutkan hanya bila keluarannya tersedia.",
        "Contoh: langkah asumsi harus menghasilkan daftar asumsi tertulis, bukan kesepakatan lisan. Latihan: susun daftar keluaran "
        "untuk masalah biaya produksi.",
        "Pembahasan tidak membahas format dokumen resmi; keluaran sederhana yang dapat diperiksa dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kendali mutu.",
        "Berpindah langkah tanpa keluaran sehingga asumsinya tidak dapat ditelusuri.",
        S1,
    ),
    s(
        "Contoh siklus pada satu masalah",
        "Pembaca mampu menjalankan siklus pemodelan pada satu masalah sederhana.",
        ["Masalah konkret", "Model awal", "Pemeriksaan hasil"],
        "Siklus dijalankan pada satu masalah konkret agar keterkaitan antar langkah terlihat. Model awal yang sederhana dipilih agar "
        "seluruh siklus dapat diselesaikan dalam satu putaran.",
        "Pilih masalahnya, jalankan keenam langkah, lalu catat hasil tiap langkah beserta kendalanya.",
        "Contoh: masalah biaya listrik rumah tangga dimodelkan sebagai biaya tetap ditambah tarif per satuan pemakaian. Latihan: "
        "jalankan siklus pada masalah biaya perjalanan.",
        "Pembahasan tidak membahas model dengan banyak parameter; model satu parameter dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi contoh utuh.",
        "Memilih masalah yang terlalu rumit sehingga siklusnya tidak selesai dalam satu putaran.",
        S4,
    ),
    s(
        "Tempat alat kalkulus dalam siklus",
        "Pembaca mampu menempatkan alat kalkulus pada langkah siklus yang sesuai.",
        ["Turunan untuk laju", "Integral untuk akumulasi", "Optimasi untuk keputusan"],
        "Turunan dipakai pada langkah formulasi dan penyelesaian ketika model memuat laju, integral dipakai ketika model memuat "
        "akumulasi, dan optimasi dipakai ketika keputusan menuntut nilai terbaik.",
        "Kenali bentuk persoalannya, tentukan alat yang sesuai, lalu rujuk buku asal alat itu.",
        "Contoh: memilih jumlah produksi terbaik memakai optimasi Buku 05, sedangkan menghitung total biaya memakai integral. "
        "Latihan: tentukan alat untuk menghitung waktu tempuh total.",
        "Pembahasan tidak menurunkan alat itu; penempatannya di dalam siklus yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A dan menjadi peta alat.",
        "Memakai optimasi untuk persoalan yang sebenarnya hanya menuntut perhitungan nilai.",
        S2,
    ),
    s(
        "Kapan siklus dinyatakan selesai",
        "Pembaca mampu menetapkan kapan siklus pemodelan dinyatakan selesai.",
        ["Kecocokan dengan data", "Tujuan terjawab", "Batas dinyatakan"],
        "Siklus dinyatakan selesai ketika model menjawab pertanyaan yang diajukan dengan kecocokan yang memadai terhadap data dan "
        "batasnya dinyatakan. Kecocokan sempurna tidak dituntut.",
        "Periksa tujuan awal, periksa kecocokan hasil, periksa pernyataan batasnya, lalu simpulkan penyelesaian siklus.",
        "Contoh: model biaya yang menyimpang kurang dari sepuluh persen dapat dianggap memadai untuk keperluan anggaran. Latihan: "
        "tetapkan kriteria selesai untuk masalah yang Anda pilih.",
        "Pembahasan tidak membahas ambang kecocokan menurut bidang; kriteria dinyatakan sendiri.",
        "Subbab ini menutup Bab 1 dan menyambung ke pemilihan variabel Bab 2.",
        "Menyatakan siklus selesai hanya karena persamaannya berhasil diselesaikan.",
        S3,
    ),
)
