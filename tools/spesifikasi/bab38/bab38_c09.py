# -*- coding: utf-8 -*-
"""bab38_c09.py — Bab 9 Buku 38: Kendala Integral dan Masalah Isoperimetrik."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Isoperimetric Problems*, kendala integral dan pengali Lagrange."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan kendala berbentuk integral."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 pengali Lagrange."
S4 = "Paul's Online Math Notes, *Calculus III — Lagrange Multipliers*, gagasan pengali Lagrange."

BAB = bab(
    "Kendala Integral dan Masalah Isoperimetrik",
    "Bab ini memasukkan kendala berbentuk integral melalui pengali Lagrange versi fungsi, lalu menerapkannya pada masalah "
    "isoperimetrik.",
    "Pembahasan dibatasi pada satu kendala integral dengan ujung terikat. Kendala yang memuat turunan fungsi dan beberapa kendala "
    "sekaligus tidak dibahas.",
    s(
        "Bentuk masalah dengan kendala integral",
        "Pembaca mampu menuliskan masalah variasi dengan kendala integral.",
        ["Fungsional utama", "Fungsional kendala", "Nilai kendala tetap"],
        "Masalah dengan kendala integral menuntut fungsional utama dioptimalkan sambil menjaga fungsional kendalanya bernilai "
        "tetap. Kedua fungsional itu disusun dari pembobot yang berbeda.",
        "Tulis fungsional utamanya, tulis fungsional kendalanya, tetapkan nilai kendalanya, lalu nyatakan masalahnya lengkap.",
        "Contoh: memaksimumkan luas dengan keliling tetap menuntut kendala berupa fungsional panjang busur bernilai tetap. "
        "Latihan: tulis masalah memaksimumkan volume dengan luas permukaan tetap.",
        "Pembahasan tidak membahas kendala berupa pertaksamaan; kendala kesamaan dipakai.",
        "Subbab ini melanjutkan masalah dasar Bab 3 dan membuka kendala.",
        "Menuliskan kendala sebagai nilai fungsi di satu titik, bukan sebagai integral.",
        S1,
    ),
    s(
        "Pengali Lagrange versi fungsi",
        "Pembaca mampu menyusun fungsional gabungan dengan pengali Lagrange.",
        ["Fungsional gabungan", "Pengali tetap", "Persamaan Euler-Lagrange"],
        "Kendala integral ditangani dengan menggabungkan kedua fungsional memakai satu pengali yang belum diketahui. Fungsional "
        "gabungan itu lalu ditundukkan pada persamaan Euler-Lagrange seperti biasa.",
        "Susun fungsional gabungannya, terapkan persamaan Euler-Lagrange, selesaikan, lalu tentukan pengalinya dari kendalanya.",
        "Contoh: masalah isoperimetrik diselesaikan dari fungsional gabungan luas dan keliling. Latihan: susun fungsional gabungan "
        "untuk masalah volume dan luas permukaan.",
        "Pembahasan tidak membahas penurunan syarat pengali Lagrange; pemakaiannya yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan pengali Lagrange Buku 18.",
        "Memperlakukan pengali sebagai fungsi peubah, padahal nilainya tetap.",
        S3,
    ),
    s(
        "Menyelesaikan masalah isoperimetrik",
        "Pembaca mampu menyelesaikan satu masalah isoperimetrik secara lengkap.",
        ["Persamaan hasil", "Bentuk lingkaran", "Penentuan jari-jari"],
        "Penyelesaian masalah isoperimetrik dengan kendala keliling tetap menuntun pada persamaan yang jawabannya berupa "
        "lingkaran. Jari-jarinya ditentukan oleh nilai keliling yang ditetapkan.",
        "Terapkan persamaan Euler-Lagrange pada fungsional gabungan, kenali bentuk jawabannya, lalu tentukan ukurannya dari "
        "kendalanya.",
        "Contoh: keliling 2π memberi jari-jari 1 dan luas π ≈ 3,1416, lebih besar daripada luas bujur sangkar berkeliling sama. "
        "Latihan: hitung luas untuk keliling 4π.",
        "Pembahasan tidak membahas bukti bahwa lingkaran memang memberikan luas terbesar secara menyeluruh; hasilnya dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi contoh klasik.",
        "Menentukan jari-jari dari syarat batas, bukan dari nilai kendalanya.",
        S2,
    ),
    s(
        "Menafsirkan pengali Lagrange",
        "Pembaca mampu menafsirkan arti pengali Lagrange pada masalah isoperimetrik.",
        ["Perubahan nilai optimum", "Laju terhadap kendala", "Satuan"],
        "Pengali Lagrange menyatakan seberapa cepat nilai optimum berubah bila nilai kendalanya diubah sedikit. Satuannya adalah "
        "satuan fungsional utama dibagi satuan kendalanya.",
        "Hitung nilai optimum untuk dua nilai kendala, bandingkan perubahannya, lalu tafsirkan pengalinya.",
        "Contoh: pada masalah luas dan keliling, pengalinya menyatakan tambahan luas per tambahan satuan keliling. Latihan: "
        "tafsirkan pengali pada masalah volume dan luas permukaan.",
        "Pembahasan tidak membahas kasus pengali bernilai nol; tafsiran umum dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran tambahan.",
        "Menganggap pengali hanya alat hitung tanpa arti.",
        S4,
    ),
    s(
        "Batas penanganan kendala",
        "Pembaca mampu menyebutkan batas penanganan kendala pada bab ini.",
        ["Satu kendala", "Kendala kesamaan", "Kendala lain"],
        "Bab ini hanya menangani satu kendala kesamaan berbentuk integral. Kendala pertaksamaan dan beberapa kendala sekaligus "
        "menuntut teori tambahan di luar batas buku ini.",
        "Hitung jumlah kendalanya, periksa jenisnya, lalu tentukan apakah masalahnya masih tercakup.",
        "Contoh: masalah dengan dua kendala integral sekaligus berada di luar batas bab ini. Latihan: tentukan apakah kendala "
        "berupa pertaksamaan tercakup.",
        "Pembahasan tidak membahas teori kendali dengan kendala pertaksamaan; batasnya yang ditandai.",
        "Subbab ini menutup Bab 9 dan menyambung ke fungsi dua peubah Bab 10.",
        "Memaksakan pengali Lagrange pada kendala pertaksamaan sehingga syaratnya tidak berlaku.",
        S1,
    ),
)
