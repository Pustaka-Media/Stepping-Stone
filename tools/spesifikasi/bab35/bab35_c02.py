# -*- coding: utf-8 -*-
"""bab35_c02.py — Bab 2 Buku 35: Formulasi PDB dari Masalah Nyata."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pemodelan dengan persamaan diferensial."
S2 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, langkah menyusun model laju masuk dan keluar."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 pemodelan pertumbuhan dan peluruhan."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, formulasi model tangki dan populasi."

BAB = bab(
    "Formulasi PDB dari Masalah Nyata",
    "Bab ini melatih langkah mengubah keterangan nyata menjadi persamaan diferensial: memilih peubah, menulis laju "
    "perubahan, lalu menetapkan nilai awal.",
    "Model yang dibahas dibatasi pada besaran yang berubah terhadap waktu dengan laju yang dapat ditulis sebagai fungsi "
    "besaran itu. Ketergantungan pada ruang tidak dibahas.",
    s(
        "Langkah baku memformulasikan model",
        "Pembaca mampu mengikuti urutan langkah memformulasikan model PDB.",
        ["Penetapan besaran", "Penulisan laju", "Nilai awal dan satuan"],
        "Formulasi dimulai dengan menetapkan besaran yang berubah beserta satuannya, lalu menuliskan lajunya sebagai selisih "
        "masukan dan keluaran, dan ditutup dengan nilai awal.",
        "Tetapkan besaran dan satuan, tuliskan laju sebagai masukan dikurangi keluaran, lalu pasang nilai awal beserta "
        "satuannya.",
        "Contoh: pada tangki, besaran Q berupa massa garam dalam gram dan lajunya ditulis Q' = masuk − keluar. Latihan: "
        "formulasikan model untuk suhu minuman yang didinginkan.",
        "Pembahasan tidak membahas model dengan lebih dari satu besaran yang saling terkait; model satu besaran dipakai.",
        "Subbab ini melanjutkan istilah PDB Bab 1 dan menjadi prosedur seluruh bab.",
        "Menuliskan persamaan sebelum menetapkan satuan sehingga suku-sukunya tidak sepadan.",
        S2,
    ),
    s(
        "Model tangki: laju masuk dan laju keluar",
        "Pembaca mampu memformulasikan model pencampuran pada tangki.",
        ["Laju aliran masuk", "Konsentrasi keluar", "Volume yang berubah"],
        "Pada tangki berpengaduk, laju perubahan massa zat terlarut sama dengan laju masuk dikurangi laju keluar. Laju keluar "
        "memakai konsentrasi di dalam tangki, yaitu massa dibagi volume pada saat itu.",
        "Tulis laju masuk dari aliran dan konsentrasinya, tulis laju keluar dari massa dibagi volume, lalu susun selisihnya.",
        "Contoh: aliran masuk 3 liter per menit berkonsentrasi 2 gram per liter dan aliran keluar 3 liter per menit dari "
        "tangki bervolume tetap 100 liter memberi Q' = 6 − 0,03Q. Latihan: susun model bila aliran keluar lebih besar.",
        "Pembahasan tidak membahas tangki yang tidak teraduk sempurna; pengadukan sempurna dianggap asumsi wajib.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh baku model laju.",
        "Memakai konsentrasi aliran masuk untuk laju keluar sehingga modelnya menjadi terlalu sederhana.",
        S4,
    ),
    s(
        "Memilih peubah yang tepat",
        "Pembaca mampu memilih peubah yang membuat model paling sederhana.",
        ["Peubah besaran atau selisih", "Peubah waktu", "Pengaruh pilihan pada bentuk persamaan"],
        "Pemilihan peubah mempengaruhi bentuk persamaan. Memakai selisih terhadap nilai keseimbangan sering menyederhanakan "
        "persamaan menjadi bentuk peluruhan biasa.",
        "Periksa besaran yang berubah, coba peubah asli dan peubah selisih, lalu pilih yang memberi bentuk paling sederhana.",
        "Contoh: suhu T dapat diganti peubah u = T − 20 sehingga model pendinginan menjadi u' = −ku. Latihan: pilih peubah "
        "untuk model tangki yang menuju keseimbangan.",
        "Pembahasan tidak membahas penggantian peubah yang mengubah satuan; satuan tetap dipertahankan.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan formulasi.",
        "Mengganti peubah tanpa menyebutkan hubungannya dengan besaran asal sehingga hasilnya sulit ditafsirkan.",
        S1,
    ),
    s(
        "Menyertakan asumsi secara tertulis",
        "Pembaca mampu menuliskan asumsi model secara terbuka.",
        ["Asumsi pengadukan", "Asumsi laju tetap", "Batas keberlakuan"],
        "Setiap model memuat asumsi yang menyederhanakan kenyataan. Asumsi itu perlu ditulis karena menentukan batas "
        "keberlakuan hasil model.",
        "Daftar asumsi yang dipakai, tuliskan bersama persamaannya, lalu tandai keadaan yang melanggarnya.",
        "Contoh: model tangki mengasumsikan pengadukan sempurna dan laju aliran tetap. Latihan: tuliskan asumsi model "
        "pendinginan.",
        "Pembahasan tidak membahas model yang memasukkan gangguan acak; asumsi dianggap pasti.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi kebiasaan wajib.",
        "Menyembunyikan asumsi lalu memakai hasil model di luar keadaan yang diandaikan.",
        S3,
    ),
    s(
        "Memeriksa kesesuaian satuan",
        "Pembaca mampu memeriksa kesepadanan satuan pada kedua ruas model.",
        ["Satuan laju", "Satuan suku", "Penemuan kekeliruan"],
        "Satuan pada kedua ruas harus sama. Pemeriksaan satuan menangkap kekeliruan yang tidak terlihat dari bentuk aljabar, "
        "misalnya laju yang tertukar dengan besaran.",
        "Tulis satuan tiap suku, bandingkan kedua ruas, lalu perbaiki suku yang satuannya tidak sepadan.",
        "Contoh: pada Q' = 6 − 0,03Q, suku 6 bersatuan gram per menit dan 0,03Q juga gram per menit. Latihan: periksa satuan "
        "model pendinginan.",
        "Pembahasan tidak membahas analisis dimensi yang lebih rinci; pemeriksaan satuan dasar dianggap cukup.",
        "Subbab ini menutup Bab 2 dan menyambung ke solusi eksponensial Bab 3.",
        "Mengabaikan satuan karena angkanya tampak masuk akal.",
        S2,
    ),
)
