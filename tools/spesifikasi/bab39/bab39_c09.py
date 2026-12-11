# -*- coding: utf-8 -*-
"""bab39_c09.py — Bab 9 Buku 39: Turunan Fungsi: Definisi dan Sifat-Sifat Formal."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.1 definisi turunan."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §5.2 sifat turunan."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Differentiation*, definisi turunan dan aturan rantai."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 definisi turunan."

BAB = bab(
    "Turunan Fungsi: Definisi dan Sifat-Sifat Formal",
    "Bab ini menegaskan definisi turunan sebagai limit hasil bagi beda beserta sifat dasarnya secara formal, sebagai landasan bagi "
    "teorema nilai rata-rata.",
    "Pembahasan dibatasi pada turunan di titik dan pada selang terbuka. Turunan orde tinggi hanya dipakai seperlunya pada bab "
    "berikutnya.",
    s(
        "Definisi turunan sebagai limit",
        "Pembaca mampu menyatakan definisi turunan dan menghitungnya langsung dari definisi.",
        ["Hasil bagi beda", "Limit di titik", "Keterdiferensiatan"],
        "Turunan di satu titik adalah limit hasil bagi beda ketika jarak menuju nol. Fungsi disebut terdiferensiasi di titik itu "
        "bila limit tersebut ada dan berhingga.",
        "Susun hasil bagi bedanya, sederhanakan, hitung limitnya, lalu simpulkan keterdiferensiatannya.",
        "Contoh: turunan fungsi kuadrat di titik satu diperoleh dari limit hasil bagi beda yang tereduksi menjadi dua. Latihan: "
        "hitung turunan fungsi pangkat tiga di titik dua dari definisinya.",
        "Pembahasan tidak membahas turunan di titik ujung selang; titik dalam dipakai.",
        "Subbab ini melanjutkan teorema limit Bab 8 dan menjadi definisi pokok.",
        "Menyederhanakan hasil bagi beda dengan membagi jarak yang justru menuju nol tanpa mengambil limitnya.",
        S1,
    ),
    s(
        "Keterdiferensiatan mengimplikasikan kekontinuan",
        "Pembaca mampu membuktikan bahwa fungsi terdiferensiasi kontinu.",
        ["Hasil bagi beda terbatas", "Selisih nilai", "Kesimpulan sepihak"],
        "Fungsi yang terdiferensiasi di satu titik pasti kontinu di titik itu. Kebalikannya tidak berlaku, seperti ditunjukkan "
        "fungsi nilai mutlak di nol.",
        "Tulis selisih nilai fungsinya, nyatakan sebagai hasil bagi beda dikali jarak, lalu gunakan keterbatasan hasil baginya.",
        "Contoh: fungsi nilai mutlak kontinu di nol tetapi tidak terdiferensiasi di sana. Latihan: tunjukkan fungsi tangga tidak "
        "terdiferensiasi di titik lompatannya.",
        "Pembahasan tidak membahas fungsi yang terdiferensiasi di semua titik; contoh pembanding dipakai.",
        "Subbab ini melanjutkan Subbab A dan kekontinuan Bab 5.",
        "Menyimpulkan kekontinuan menjamin keterdiferensiatan sehingga arah implikasinya terbalik.",
        S2,
    ),
    s(
        "Aturan turunan dan pembuktiannya",
        "Pembaca mampu membuktikan aturan jumlah, hasil kali, dan rantai dari definisi.",
        ["Aturan jumlah", "Aturan hasil kali", "Aturan rantai"],
        "Aturan turunan dibuktikan dengan menyusun hasil bagi beda dari bentuk yang bersangkutan, lalu memakai teorema limit. "
        "Aturan rantai menuntut penambahan dan pengurangan suku antara agar hasil bagi bedanya terurai.",
        "Susun hasil bagi bedanya, tambahkan suku antara bila perlu, hitung limitnya, lalu tulis aturannya.",
        "Contoh: aturan hasil kali muncul dari menambahkan dan mengurangi hasil kali antara di pembilangnya. Latihan: buktikan "
        "aturan turunan fungsi kebalikan.",
        "Pembahasan tidak membahas pembuktian aturan turunan fungsi implisit; aturan dasar dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat hitung.",
        "Memakai aturan rantai tanpa memeriksa keterdiferensiatan fungsi dalamnya.",
        S3,
    ),
    s(
        "Turunan dan nilai ekstrem lokal",
        "Pembaca mampu menghubungkan turunan nol dengan nilai ekstrem lokal.",
        ["Titik dalam", "Turunan nol", "Syarat perlu"],
        "Pada titik dalam tempat fungsi mencapai nilai ekstrem lokal dan turunannya ada, turunannya harus nol. Syarat itu hanya "
        "perlu, karena turunan nol juga dapat terjadi tanpa ekstrem.",
        "Periksa bahwa titiknya di dalam selang, periksa turunannya ada, lalu gunakan syarat turunan nol sebagai syarat perlu.",
        "Contoh: fungsi pangkat tiga memiliki turunan nol di nol, tetapi titik itu bukan ekstrem. Latihan: periksa titik dengan "
        "turunan nol pada fungsi pangkat empat.",
        "Pembahasan tidak membahas uji turunan kedua; syarat perlu yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan teorema Rolle Bab 10.",
        "Menyimpulkan adanya ekstrem hanya karena turunannya nol.",
        S4,
    ),
    s(
        "Batas definisi turunan",
        "Pembaca mampu menyebutkan batas definisi turunan yang dipakai.",
        ["Hanya titik dalam", "Turunan tak hingga", "Fungsi nilai mutlak"],
        "Definisi turunan yang dipakai hanya berlaku di titik dalam selang dan hanya memberi nilai berhingga. Turunan tak hingga "
        "dan titik ujung selang tidak tercakup, sehingga keduanya perlu penanganan terpisah bila muncul.",
        "Periksa letak titiknya, periksa keberhinggaan limitnya, lalu catat kasus yang tidak tercakup.",
        "Contoh: fungsi akar memiliki turunan tak hingga di nol sehingga definisi berhingga tidak berlaku di titik itu. Latihan: "
        "sebutkan dua kasus yang tidak tercakup definisi ini.",
        "Pembahasan tidak membahas turunan sepihak secara rinci; kasus tak tercakup hanya ditandai.",
        "Subbab ini menutup Bab 9 dan menyambung ke teorema nilai rata-rata Bab 10.",
        "Memakai definisi turunan di titik ujung selang sehingga limit sepihaknya terlewat.",
        S1,
    ),
)
