# -*- coding: utf-8 -*-
"""bab30_c15.py — Bab 15 Buku 30: Uji Perbandingan pada Nilai Mutlak Deret."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 perbandingan pada nilai mutlak."
S2 = "Paul's Online Math Notes, *Calculus II — Absolute Convergence*, perbandingan nilai mutlak pada deret campuran."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 uji perbandingan nilai mutlak."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret berayun yang dibandingkan lewat nilai mutlak."

BAB = bab(
    "Uji Perbandingan pada Nilai Mutlak Deret",
    "Bab ini memakai perbandingan pada deret nilai mutlak untuk membuktikan konvergensi mutlak deret yang sukunya "
    "berayun karena trigonometri atau tanda berganti.",
    "Perbandingan hanya sah bila ketaksamaan berlaku untuk nilai mutlak suku. Batas bawah tidak diperlukan di sini, "
    "sehingga uji ini hanya cocok untuk membuktikan konvergensi.",
    s(
        "Membentuk deret nilai mutlak pembanding",
        "Pembaca mampu menyusun deret nilai mutlak yang lebih besar dari deret aslinya.",
        ["Sifat |sin k| ≤ 1", "Sifat |cos k| ≤ 1", "Pembanding tanpa faktor berayun"],
        "Faktor berayun seperti sin k, cos k, atau (−1)^k memiliki nilai mutlak paling besar 1. Menggantinya dengan 1 "
        "menghasilkan deret pembanding yang lebih besar.",
        "Pisahkan faktor berayun, ganti dengan batas nilainya, tulis pembandingnya, lalu periksa sifatnya.",
        "Contoh: |sin k|/k² ≤ 1/k² sehingga ∑ sin k/k² konvergen mutlak. Latihan: susun pembanding untuk "
        "∑ cos(3k)/k³.",
        "Pembahasan tidak memakai taksiran yang lebih tajam; penggantian dengan 1 sudah cukup untuk konvergensi.",
        "Subbab ini melanjutkan konvergensi mutlak Bab 14 dan menjadi langkah pertama Subbab B sampai E.",
        "Mengganti faktor berayun dengan 0 sehingga pembandingnya menjadi nol.",
        S2,
    ),
    s(
        "Perbandingan dengan deret p",
        "Pembaca mampu memakai deret p sebagai pembanding nilai mutlak dan menentukan batas pangkatnya.",
        ["Pangkat minimum", "Syarat p > 1", "Kesimpulan mutlak"],
        "Bila nilai mutlak suku deret tidak melebihi 1/k^p dengan p > 1, deretnya konvergen mutlak. Nilai p menjadi "
        "penentu utama pada deret yang memuat pangkat.",
        "Tentukan pangkat pada penyebut, susun pembanding 1/k^p, periksa p > 1, lalu simpulkan konvergensi mutlaknya.",
        "Contoh: ∑ (−1)^k/(k^{1,5} + 1) konvergen mutlak karena p = 1,5 > 1. Latihan: periksa ∑ sin k/k^{0,5}.",
        "Pembahasan tidak membahas deret yang pangkatnya bergantung pada k; kasus itu diuji pada Bab 11.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar kesimpulan pada deret trigonometri.",
        "Mengabaikan syarat p > 1 sehingga deret dengan p = 0,5 disebut konvergen mutlak.",
        S3,
    ),
    s(
        "Perbandingan dengan deret geometri",
        "Pembaca mampu memakai deret geometri sebagai pembanding nilai mutlak pada deret berpangkatan k.",
        ["Bentuk r^k", "Syarat r < 1", "Kesimpulan mutlak"],
        "Deret dengan nilai mutlak suku tidak melebihi suatu r^k dengan r < 1 pasti konvergen mutlak. Pembanding "
        "geometri dipakai bila suku deret memuat pangkat k.",
        "Cari pangkat dominan, susun pembanding r^k, periksa r < 1, lalu simpulkan.",
        "Contoh: ∑ (−2/3)^k k konvergen mutlak karena |a_k| ≤ (2/3)^k untuk k yang cukup besar. Latihan: periksa "
        "∑ (−3/4)^k/k.",
        "Pembahasan tidak menuntut pembuktian ketaksamaan untuk semua k; cukup untuk k yang cukup besar.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal uji rasio pada nilai mutlak.",
        "Memakai basis lebih besar dari 1 sebagai pembanding geometri sehingga kesimpulannya terbalik.",
        S4,
    ),
    s(
        "Ketika perbandingan mutlak gagal",
        "Pembaca mampu menangani deret yang perbandingan nilai mutlaknya gagal tetapi deret aslinya tetap konvergen.",
        ["Perbandingan mutlak gagal", "Uji kebergantian", "Konvergensi bersyarat"],
        "Bila deret nilai mutlaknya divergen, deret aslinya belum tentu divergen. Deret berganti tanda dapat diperiksa "
        "dengan uji kebergantian dan menghasilkan konvergensi bersyarat.",
        "Periksa nilai mutlak, bila gagal lanjutkan dengan uji kebergantian, lalu simpulkan jenis konvergensinya.",
        "Contoh: ∑ (−1)^k/k gagal di perbandingan mutlak tetapi konvergen bersyarat. Latihan: periksa "
        "∑ (−1)^k sin(k)/k.",
        "Pembahasan tidak memakai uji lain di luar cakupan; pilihan dibatasi uji yang sudah dibahas.",
        "Subbab ini melanjutkan Subbab A dan memakai urutan pemeriksaan Bab 14 Subbab D.",
        "Menyimpulkan divergensi deret asli karena perbandingan nilainya gagal.",
        S2,
    ),
    s(
        "Menuliskan bukti konvergensi mutlak",
        "Pembaca mampu menuliskan bukti konvergensi mutlak dalam tiga sampai lima baris.",
        ["Ketaksamaan nilai mutlak", "Pembanding baku", "Kesimpulan mutlak"],
        "Bukti konvergensi mutlak cukup memuat ketaksamaan nilai mutlak, pembanding baku yang konvergen, dan kesimpulan. "
        "Ketiga bagian itu harus tampak berurutan.",
        "Tulis ketaksamaannya, sebut pembandingnya beserta sifatnya, lalu tutup dengan kesimpulan konvergensi mutlak.",
        "Contoh: |sin k|/k² ≤ 1/k² dan ∑ 1/k² konvergen sehingga ∑ sin k/k² konvergen mutlak. Latihan: tulis bukti untuk "
        "∑ cos k/k⁴.",
        "Pembahasan tidak menuntut penulisan kuantor; urutan dan kelengkapan alasan menjadi acuan.",
        "Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16.",
        "Menuliskan kesimpulan mutlak tanpa menyebut sifat pembandingnya.",
        S1,
    ),
)
