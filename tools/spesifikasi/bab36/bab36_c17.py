# -*- coding: utf-8 -*-
"""bab36_c17.py — Bab 17 Buku 36: Latihan Aplikasi Fisika dan Teknik."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, soal terapan getaran."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 soal terapan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 soal terapan model orde dua."
S4 = "MIT OpenCourseWare 18.03SC, *Problem Sets*, soal aplikasi mekanis dan listrik."

BAB = bab(
    "Latihan Aplikasi Fisika dan Teknik",
    "Bab ini menyelesaikan beberapa sistem fisika dan teknik dari penulisan persamaan sampai tafsir solusinya, dengan "
    "penekanan pada pemeriksaan hasil.",
    "Pembahasan dibatasi pada model satu derajat kebebasan dan rangkaian seri sederhana. Sistem berderajat banyak tidak "
    "dibahas.",
    s(
        "Soal getaran tanpa redaman",
        "Pembaca mampu menyelesaikan soal getaran tanpa redaman sampai tafsirannya.",
        ["Model pegas-massa", "Syarat awal simpangan", "Amplitudo dan periode"],
        "Soal getaran tanpa redaman menuntut penentuan frekuensi alami dari massa dan kekakuan, lalu penentuan amplitudo dari "
        "syarat awal. Jawabannya ditafsirkan sebagai gerak berulang dengan periode tertentu.",
        "Tulis persamaan geraknya, tentukan frekuensi, terapkan syarat awal, lalu tafsirkan amplitudo dan periodenya.",
        "Contoh: model u'' + 4u = 0 dengan u(0) = 1 dan u'(0) = 0 memberi u = cos 2t dengan periode π. Latihan: kerjakan "
        "untuk u'(0) = 2.",
        "Pembahasan tidak membahas gesekan kecil yang selalu ada pada sistem nyata; model ideal dipakai.",
        "Subbab ini melanjutkan model getaran Bab 9 dan menjadi soal aplikasi pertama.",
        "Menghitung amplitudo tanpa menggabungkan kedua konstanta dari syarat awal.",
        S1,
    ),
    s(
        "Soal getaran teredam",
        "Pembaca mampu menyelesaikan soal getaran teredam dan menafsirkan jenis peredamannya.",
        ["Klasifikasi akar", "Selubung peluruhan", "Waktu menuju nol"],
        "Soal teredam menuntut klasifikasi akar lebih dahulu, karena klasifikasi itu menentukan bentuk solusinya. Setelah itu "
        "amplitudo atau waktu peluruhannya ditafsirkan sesuai jenis peredaman.",
        "Hitung akar karakteristiknya, klasifikasikan peredamannya, susun solusinya, lalu tafsirkan peluruhannya.",
        "Contoh: u'' + 2u' + 5u = 0 dengan u(0) = 1 dan u'(0) = 0 memberi osilasi yang meluruh dengan selubung e^{−t}. "
        "Latihan: tentukan waktu agar amplitudo tinggal 1/10.",
        "Pembahasan tidak membahas redaman yang berubah terhadap waktu; redaman dianggap tetap.",
        "Subbab ini melanjutkan getaran teredam Bab 10 dan menjadi soal aplikasi kedua.",
        "Mengklasifikasikan peredaman dari bentuk persamaan tanpa menghitung akarnya.",
        S2,
    ),
    s(
        "Soal rangkaian RLC",
        "Pembaca mampu menyelesaikan soal rangkaian RLC dengan sumber tetap.",
        ["Persamaan muatan", "Klasifikasi tanggapan", "Nilai akhir muatan"],
        "Soal rangkaian menuntut penyusunan persamaan muatan dari nilai komponen, lalu klasifikasi tanggapannya. Untuk sumber "
        "tetap, muatan akhirnya dapat ditentukan tanpa menyelesaikan persamaan.",
        "Susun persamaannya, klasifikasikan akarnya, selesaikan bila perlu, lalu tentukan nilai akhir muatannya.",
        "Contoh: rangkaian dengan L = 1, R = 2, dan C = 1/5 memberi Q'' + 2Q' + 5Q = E(t) dengan tanggapan berosilasi. "
        "Latihan: tentukan nilai akhir Q untuk E = 10.",
        "Pembahasan tidak membahas sumber bolak-balik berfrekuensi berubah; sumber tetap dipakai.",
        "Subbab ini melanjutkan rangkaian RLC Bab 12 dan menjadi soal aplikasi ketiga.",
        "Menentukan nilai akhir muatan tanpa memeriksa apakah sistemnya stabil.",
        S3,
    ),
    s(
        "Soal balok dan syarat batas",
        "Pembaca mampu menyusun soal lendutan balok beserta syarat batasnya.",
        ["Orde empat", "Syarat batas", "Beban terbagi"],
        "Soal lendutan balok menuntut empat syarat batas, bukan syarat awal. Syarat itu menyatakan lendutan atau turunannya di "
        "kedua ujung balok.",
        "Tulis persamaan lendutannya, tetapkan syarat di kedua ujung, lalu integrasikan bertahap.",
        "Contoh: balok dengan kedua ujung ditumpu sederhana memiliki lendutan nol di kedua ujung. Latihan: sebutkan syarat "
        "untuk ujung terjepit pada satu sisi.",
        "Pembahasan tidak menyelesaikan lendutan secara penuh; penyusunan syarat batas yang dilatih.",
        "Subbab ini melanjutkan aplikasi teknik Bab 14 dan menjadi soal aplikasi keempat.",
        "Memberikan syarat awal pada masalah balok sehingga jumlah syaratnya tidak sesuai.",
        S4,
    ),
    s(
        "Soal resonansi pada sistem nyata",
        "Pembaca mampu menyelesaikan soal resonansi dan menafsirkan risikonya.",
        ["Frekuensi alami", "Frekuensi gaya", "Peringatan perancangan"],
        "Soal resonansi pada sistem nyata menuntut perbandingan frekuensi gaya dengan frekuensi alami. Bila keduanya sama, "
        "amplitudonya tumbuh dan perancangan perlu diubah.",
        "Hitung frekuensi alami, bandingkan dengan frekuensi gaya, selesaikan bila berbeda, lalu beri peringatan bila sama.",
        "Contoh: sistem dengan frekuensi alami 2 yang didorong gaya berfrekuensi 2 mengalami resonansi. Latihan: tentukan "
        "frekuensi aman terdekat.",
        "Pembahasan tidak membahas redaman nyata yang membatasi amplitudo; kasus tanpa redaman dipakai sebagai batas.",
        "Subbab ini melanjutkan resonansi Bab 11 dan Subbab A sampai D.",
        "Menganggap frekuensi gaya sedikit berbeda sudah cukup aman tanpa memperkirakan amplitudonya.",
        S1,
    ),
)
