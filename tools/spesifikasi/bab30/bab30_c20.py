# -*- coding: utf-8 -*-
"""bab30_c20.py — Bab 20 Buku 30: Studi Kasus: Menentukan Kekonvergenan Berbagai Deret."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.9 soal analisis deret gabungan."
S2 = "Paul's Online Math Notes, *Calculus II — Strategy for Series*, soal studi kasus pemilihan uji."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 soal terapan deret."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Series*, soal bertingkat pemilihan uji dan taksiran."

BAB = bab(
    "Studi Kasus: Menentukan Kekonvergenan Berbagai Deret",
    "Bab ini menutup Buku 30 dengan lima kasus yang masing-masing menuntut pemilihan uji, penetapan jenis konvergensi, "
    "dan penulisan alasan secara utuh.",
    "Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; "
    "yang disediakan adalah langkah kerja dan pemeriksaan.",
    s(
        "Kasus deret rasional berpangkat campuran",
        "Pembaca mampu menganalisis deret rasional dari pemeriksaan suku umum sampai kesimpulan.",
        ["Pemeriksaan suku umum", "Pembanding deret p", "Kesimpulan"],
        "Deret rasional dengan pangkat campuran diselesaikan dengan uji banding batas terhadap deret p. Pangkat "
        "pembandingnya adalah selisih pangkat tertinggi pembilang dan penyebut.",
        "Periksa suku umum, tentukan selisih pangkat, pilih pembanding, jalankan uji batas, lalu simpulkan.",
        "Contoh: ∑ (2k² + 3)/(k⁴ + k) memakai pembanding 1/k² sehingga konvergen. Latihan: selidiki "
        "∑ (k³ + 1)/(k⁵ + 2k).",
        "Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.",
        "Subbab ini menggabungkan Bab 5, Bab 8, dan Bab 9 dalam satu kasus.",
        "Menentukan pembanding dari pangkat tertinggi yang hanya muncul pada pembilang.",
        S1,
    ),
    s(
        "Kasus deret berfaktorial dan berpangkatan",
        "Pembaca mampu memilih uji rasio atau uji akar dan menafsirkan nilai L.",
        ["Bentuk faktorial", "Bentuk pangkat k", "Penafsiran L"],
        "Deret berfaktorial diselesaikan dengan uji rasio, sedangkan deret berpangkatan k dengan uji akar. Nilai L yang "
        "diperoleh menunjukkan pemenang pertumbuhan dan menentukan konvergensinya.",
        "Kenali bentuknya, pilih uji, hitung L, lalu simpulkan beserta penafsirannya.",
        "Contoh: ∑ (k!)/k^k konvergen karena uji rasio memberi L = 0. Latihan: selidiki ∑ (2k)^k/k!.",
        "Pembahasan tidak memakai aproksimasi Stirling; pembatalan faktor sudah cukup.",
        "Subbab ini menggabungkan Bab 10 dan Bab 11 serta tangga pertumbuhan Buku 29 Bab 8.",
        "Menyimpulkan divergensi dari L = 0 karena mengira nisbah kecil berarti deret membesar.",
        S2,
    ),
    s(
        "Kasus deret berganti tanda berpangkat pecahan",
        "Pembaca mampu menetapkan jenis konvergensi deret berganti tanda dengan pangkat pecahan.",
        ["Nilai mutlak dengan p < 1", "Uji kebergantian", "Kesimpulan bersyarat"],
        "Deret berganti tanda dengan pangkat pecahan sering konvergen bersyarat: deret aslinya konvergen lewat uji "
        "kebergantian, sedangkan deret nilai mutlaknya divergen karena p < 1.",
        "Periksa nilai mutlak, periksa deret aslinya, lalu tulis kesimpulan jenis konvergensinya beserta alasan.",
        "Contoh: ∑ (−1)^{k−1}/k^{0,5} konvergen bersyarat. Latihan: klasifikasikan ∑ (−1)^k/k^{2/3}.",
        "Pembahasan tidak membahas penataan ulang suku pada deret bersyarat; cukup jenis konvergensinya.",
        "Subbab ini menggabungkan Bab 13, Bab 14, dan Bab 15.",
        "Menyebut deret konvergen mutlak karena pangkat pecahannya dianggap cukup besar.",
        S3,
    ),
    s(
        "Kasus deret trigonometri dengan faktor berayun",
        "Pembaca mampu menangani deret yang sukunya memuat sin atau cos beserta pembanding nilai mutlaknya.",
        ["Batas 1 pada fungsi trigonometri", "Pembanding deret p", "Kesimpulan mutlak"],
        "Deret dengan faktor trigonometri dibatasi lewat nilai mutlak fungsi itu. Bila pembanding nilai mutlaknya "
        "konvergen, deret aslinya konvergen mutlak.",
        "Ambil nilai mutlak, ganti faktor trigonometri dengan 1, tentukan pembanding, lalu simpulkan.",
        "Contoh: ∑ sin(k)/k³ konvergen mutlak karena pembandingnya 1/k³. Latihan: selidiki ∑ cos(k)/√k.",
        "Pembahasan tidak memakai taksiran yang lebih tajam; batas 1 dianggap cukup.",
        "Subbab ini menggabungkan Bab 15 dengan uji p Bab 9.",
        "Menyimpulkan divergensi deret trigonometri hanya karena sukunya berayun.",
        S4,
    ),
    s(
        "Kasus taksiran jumlah dengan batas galat",
        "Pembaca mampu menaksir jumlah deret yang konvergen dan menyertakan batas galatnya.",
        ["Pemilihan N", "Batas galat", "Pemeriksaan hasil"],
        "Taksiran jumlah deret menuntut pemilihan N dan batas galat yang sah. Batas itu berbeda menurut jenis deret: "
        "eksak untuk geometri, lewat suku berikutnya untuk deret berganti, dan lewat integral untuk deret p.",
        "Pilih jenis batas yang sesuai, tentukan N, hitung jumlah parsialnya, lalu tulis hasil beserta batas galatnya.",
        "Contoh: taksiran ∑ 1/k² dengan N = 100 memberi 1,6350 dengan galat di bawah 0,01. Latihan: taksir "
        "∑ (−1)^k/k² dengan N = 5 dan sebutkan batas galatnya.",
        "Pembahasan tidak menuntut nilai acuan konstanta; perbandingan cukup dengan nilai S_N sebelumnya.",
        "Subbab ini menggabungkan Bab 4, Bab 6, dan Bab 19.",
        "Menuliskan hasil taksiran tanpa menyebut jenis batas galat yang dipakai.",
        S2,
    ),
    s(
        "Kasus deret yang menuntut dua uji",
        "Pembaca mampu menuntaskan deret yang uji pertamanya tidak memberi kesimpulan.",
        ["Uji pertama gagal", "Peralihan uji", "Pencatatan kedua langkah"],
        "Sebagian deret menuntut dua uji berurutan, misalnya uji rasio yang gagal lalu uji banding yang menuntaskan. "
        "Kedua langkah harus dicatat agar kesimpulannya dapat diperiksa.",
        "Jalankan uji pertama, catat hasilnya, pilih uji kedua, lalu tutup dengan kesimpulan beserta kedua alasan.",
        "Contoh: ∑ 1/(k² + k) gagal di uji rasio lalu selesai di uji banding. Latihan: tuntaskan "
        "∑ (k + 1)/(k³ + k + 1) dengan dua uji bila perlu.",
        "Pembahasan tidak membatasi jumlah uji selama setiap langkah sah dan alasannya dicatat.",
        "Subbab ini menggabungkan Bab 12 dan Bab 17 dalam satu kasus.",
        "Menyebut uji kedua tanpa menyebutkan mengapa uji pertama gagal.",
        S1,
    ),
    s(
        "Menyusun laporan analisis deret",
        "Pembaca mampu menuliskan hasil analisis satu deret dalam laporan singkat yang dapat diperiksa.",
        ["Struktur laporan", "Alasan tiap langkah", "Kesimpulan dan batasnya"],
        "Laporan analisis memuat bentuk deret, uji yang dipakai, alasan pemilihan, hasil, dan pemeriksaan. Struktur ini "
        "membuat kesalahan mudah ditemukan.",
        "Tulis bentuk deret, uji dan alasannya, hasilnya, pemeriksaan numerik, lalu kesimpulan yang sesuai.",
        "Contoh: laporan untuk ∑ (k + 1)/(k³ + 2) memuat pembanding 1/k², uji batas, dan kesimpulan konvergen. Latihan: "
        "susun laporan untuk deret pilihan sendiri.",
        "Pembahasan tidak mengatur format baku; urutan isi yang menjadi acuan.",
        "Subbab ini menutup Bab 20 dan merangkum seluruh Buku 30.",
        "Menuliskan hasil tanpa menyebut uji dan alasannya sehingga laporan tidak dapat diperiksa ulang.",
        S3,
    ),
)
