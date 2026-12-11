# -*- coding: utf-8 -*-
"""bab40_c06.py — Bab 6 Buku 40: Fungsi Periodik dan Model Gejala Berulang."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 fungsi trigonometri."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan gejala berulang."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Periodic Models*, amplitudo, periode, dan fase."
S4 = "Paul's Online Math Notes, *Calculus — Trigonometry Review*, bentuk amplitudo-fase."

BAB = bab(
    "Fungsi Periodik dan Model Gejala Berulang",
    "Bab ini memodelkan gejala berulang dengan fungsi periodik beserta amplitudo, periode, dan fasenya, lalu menentukan "
    "parameternya dari data pengamatan.",
    "Pembahasan dibatasi pada gejala dengan satu frekuensi dominan. Gejala dengan beberapa frekuensi hanya disinggung sebagai "
    "batas.",
    s(
        "Bentuk umum fungsi periodik",
        "Pembaca mampu menuliskan bentuk umum fungsi periodik beserta parameternya.",
        ["Amplitudo", "Periode", "Fase dan nilai tengah"],
        "Fungsi periodik dengan satu frekuensi ditulis sebagai nilai tengah ditambah amplitudo dikali kosinus dari frekuensi waktu "
        "dikurangi fase. Keempat parameter itu menentukan seluruh bentuknya.",
        "Tentukan nilai tengahnya, tentukan amplitudonya, tentukan periodenya, lalu tetapkan fasenya.",
        "Contoh: fungsi tiga sinus dari dua t dikurangi seperempat pi memiliki amplitudo 3 dan periode pi. Latihan: tentukan "
        "amplitudo dan periode fungsi empat kosinus dari tiga t.",
        "Pembahasan tidak membahas gejala dengan dua frekuensi; satu frekuensi dipakai.",
        "Subbab ini melanjutkan fungsi tangga Bab 5 dan menjadi bentuk umum bab ini.",
        "Menukar amplitudo dengan nilai tengah sehingga grafiknya bergeser.",
        S3,
    ),
    s(
        "Menentukan parameter dari data",
        "Pembaca mampu menentukan parameter fungsi periodik dari data pengamatan.",
        ["Nilai terbesar dan terkecil", "Jarak puncak", "Pergeseran"],
        "Amplitudo diperoleh dari selisih nilai terbesar dan terkecil dibagi dua, sedangkan nilai tengahnya adalah rata-rata "
        "keduanya. Periode diperoleh dari jarak antara dua puncak berurutan.",
        "Cari nilai terbesar dan terkecil, hitung amplitudo dan nilai tengahnya, lalu tentukan periodenya dari jarak puncak.",
        "Contoh: data suhu harian dengan nilai terbesar 32 dan terkecil 24 memberi amplitudo 4 dan nilai tengah 28. Latihan: "
        "tentukan periode dari puncak pada pukul 14 dan pukul 38.",
        "Pembahasan tidak membahas data yang berderau; data yang cukup teratur dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah kalibrasi.",
        "Menghitung amplitudo sebagai selisih nilai terbesar dan terkecil tanpa membaginya dua.",
        S1,
    ),
    s(
        "Fase dan pergeseran waktu",
        "Pembaca mampu menetapkan fase dan menafsirkan pergeseran waktunya.",
        ["Puncak pertama", "Pergeseran", "Tafsiran"],
        "Fase menetapkan letak puncak pertama terhadap titik awal pengamatan. Pergeseran waktunya sebanding dengan fase dibagi "
        "frekuensinya.",
        "Tentukan letak puncak pertamanya, hitung fasenya, lalu tafsirkan pergeseran waktunya.",
        "Contoh: fungsi kosinus yang memuncak pada waktu 2 dengan periode 24 memiliki fase sebesar seperduabelas putaran. Latihan: "
        "tentukan fase untuk puncak pada waktu 6 dengan periode 24.",
        "Pembahasan tidak membahas penulisan fase di luar satu putaran; fase dibatasi satu putaran.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi penyesuaian akhir.",
        "Mengabaikan fase sehingga puncaknya diletakkan di titik awal pengamatan.",
        S4,
    ),
    s(
        "Rata-rata dan nilai sesaat",
        "Pembaca mampu membedakan rata-rata satu periode dari nilai sesaat.",
        ["Rata-rata periode", "Nilai puncak", "Pemakaian"],
        "Rata-rata fungsi periodik pada satu periode penuh sama dengan nilai tengahnya, bukan puncaknya. Nilai sesaat berubah "
        "sepanjang periode sehingga pemakaian harus menyebut waktu yang dimaksud.",
        "Hitung rata-rata satu periodenya, bandingkan dengan puncaknya, lalu tentukan besaran yang dipakai.",
        "Contoh: suhu dengan nilai tengah 28 dan amplitudo 4 memiliki rata-rata 28 meskipun puncaknya 32. Latihan: hitung rata-rata "
        "satu periode untuk fungsi dengan nilai tengah 15 dan amplitudo 5.",
        "Pembahasan tidak membahas rata-rata pada selang tidak penuh; satu periode penuh dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting.",
        "Memakai nilai puncak sebagai rata-rata sehingga perkiraan menjadi terlalu tinggi.",
        S2,
    ),
    s(
        "Batas model satu frekuensi",
        "Pembaca mampu menyebutkan batas model dengan satu frekuensi.",
        ["Ketidakseragaman", "Frekuensi campuran", "Arah lanjutan"],
        "Model satu frekuensi gagal ketika gejalanya memuat beberapa frekuensi sekaligus, misalnya pola harian yang berbeda pada "
        "hari kerja dan akhir pekan. Penanganannya menuntut penjumlahan beberapa fungsi periodik.",
        "Periksa keteraturan gejalanya, periksa kemungkinan frekuensi campuran, lalu tentukan apakah modelnya memadai.",
        "Contoh: pola lalu lintas yang berbeda pada hari kerja dan akhir pekan tidak dapat diwakili satu frekuensi. Latihan: "
        "sebutkan dua gejala berulang yang memuat frekuensi campuran.",
        "Pembahasan tidak membahas penjumlahan beberapa frekuensi secara rinci; batasnya yang ditandai.",
        "Subbab ini menutup Bab 6 dan menyambung ke verifikasi model Bab 7.",
        "Memaksakan satu frekuensi pada gejala yang jelas memuat dua pola.",
        S3,
    ),
)
