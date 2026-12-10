# -*- coding: utf-8 -*-
"""bab21_c06.py — Bab 6 Buku 21: Aplikasi: Massa Kawat dengan Kepadatan Linier."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 massa kawat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 aplikasi massa kawat."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Applications of Line Integrals*, bagian massa kawat."

BAB = bab(
    "Aplikasi: Massa Kawat dengan Kepadatan Linier",
    "Bab ini menghitung massa kawat lengkung dengan kepadatan yang bervariasi sepanjangnya.",
    "Tanpa pusat massa kawat dan tanpa momen inersia; kedua besaran itu tidak dibahas pada buku ini.",
    s(
        "Massa kawat sebagai integral kepadatan linier",
        "Pembaca mampu menghitung massa kawat, lalu menafsirkan satuan kepadatan liniernya.",
        [
            "Kepadatan bersatuan massa per panjang",
            "Integral kepadatan sepanjang kurva",
            "Contoh kawat lurus panjang 2 dengan kepadatan 3",
        ],
        "Massa kawat sama dengan integral garis kepadatan liniernya. Kepadatan bersatuan massa per panjang, sehingga hasilnya "
        "bersatuan massa.",
        "Pertama parameterisasi kawatnya, lalu tuliskan kepadatannya, kemudian integralkan sepanjang kurva, misalnya kawat "
        "lurus panjang 2 dengan kepadatan 3.",
        "Contoh: kawat lurus panjang 2 berkepadatan tetap 3 memiliki massa 6 satuan massa. Latihan: hitung massa kawat lurus "
        "panjang 5 berkepadatan tetap 2.",
        "Pembahasan tidak membahas kawat yang kepadatannya tidak kontinu; kepadatan selalu dianggap kontinu.",
        "Subbab ini memakai integral garis skalar Bab 2 dan kepadatan Buku 16 Bab 14.",
        "Mengalikan kepadatan dengan luas penampang, padahal yang dipakai adalah panjang kawat.",
        S1,
    ),
    s(
        "Kepadatan yang berubah sepanjang kawat",
        "Pembaca mampu menangani kepadatan yang berubah, lalu menghitungnya lewat parameter kawat.",
        [
            "Kepadatan sebagai fungsi posisi",
            "Penggantian posisi dengan parameternya",
            "Contoh kepadatan 1 + x pada ruas satuan",
        ],
        "Kepadatan yang berubah sepanjang kawat dinyatakan sebagai fungsi posisi. Fungsi itu diubah ke parameter kurvanya "
        "sebelum diintegralkan.",
        "Pertama tuliskan kepadatannya, lalu ganti posisinya dengan parameter, kemudian integralkan, misalnya kepadatan 1 + x "
        "pada ruas satuan.",
        "Contoh: kawat pada ruas (0, 0) ke (1, 0) berkepadatan 1 + x memiliki massa 1,5. Latihan: hitung massa kawat itu bila "
        "kepadatan 1 + 2x.",
        "Pembahasan tidak membahas kepadatan yang bergantung pada bahan kawat; kepadatan hanya bergantung posisi.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 2.",
        "Menghitung rata-rata kepadatan di kedua ujung saja, sehingga kepadatan di tengah kawat terlewat.",
        S2,
    ),
    s(
        "Massa kawat berbentuk lingkaran",
        "Pembaca mampu menghitung massa kawat melingkar, lalu memakai simetri untuk memeriksa hasilnya.",
        [
            "Parameterisasi lingkaran",
            "Integran sudut yang memerlukan identitas",
            "Contoh kepadatan x² pada lingkaran satuan",
        ],
        "Kawat melingkar dihitung dengan parameterisasi sudut. Integran yang memuat kuadrat sinus atau kosinus diselesaikan "
        "dengan identitas sudut ganda.",
        "Pertama parameterisasi lingkarannya, lalu ubah kepadatannya, kemudian integralkan, misalnya kepadatan x² pada "
        "lingkaran satuan.",
        "Contoh: kawat lingkaran satuan berkepadatan x² memiliki massa π. Latihan: hitung massa kawat itu bila kepadatan y².",
        "Pembahasan tidak membahas kawat melingkar dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.",
        "Subbab ini memakai Subbab B dan Subbab C Bab 3.",
        "Mengintegralkan x² sepanjang lingkaran sebagai nol karena menganggapnya ganjil.",
        S3,
    ),
    s(
        "Massa kawat pada kurva ruang",
        "Pembaca mampu menghitung massa kawat pada kurva ruang, lalu memeriksa panjang turunannya.",
        [
            "Tiga komponen parameter",
            "Kepadatan sebagai fungsi tiga peubah",
            "Contoh heliks dengan kepadatan tetap",
        ],
        "Kawat pada kurva ruang memakai parameter dengan tiga komponen. Kepadatannya boleh bergantung pada ketiga peubah, "
        "sedangkan unsurnya tetap ds.",
        "Pertama parameterisasi kurvanya, lalu tuliskan kepadatannya, kemudian integralkan dengan unsur ds ruang, misalnya "
        "heliks berkepadatan tetap.",
        "Contoh: heliks r(t) = (cos t, sin t, t) dengan 0 ≤ t ≤ 2π dan kepadatan tetap 1 memiliki massa 2√2π ≈ 8,89. Latihan: "
        "hitung massa heliks itu bila kepadatan z.",
        "Pembahasan tidak membahas kawat ruang dengan kepadatan yang bergantung pada panjang busurnya sendiri; bentuk itu "
        "memerlukan parameterisasi panjang busur.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 2.",
        "Memakai parameter t sebagai panjang busur, sehingga massanya terlalu kecil.",
        S1,
    ),
    s(
        "Pemeriksaan massa dengan taksiran",
        "Pembaca mampu memeriksa massa dengan taksiran, lalu menolak hasil di luar selang kepadatannya.",
        [
            "Taksiran dari kepadatan terkecil dan terbesar",
            "Perkalian dengan panjang kawat",
            "Contoh kepadatan 1 sampai 2 pada kawat panjang 3",
        ],
        "Massa kawat terletak di antara kepadatan terkecil dan terbesarnya dikali panjang kawat. Hasil di luar selang itu pasti "
        "keliru.",
        "Pertama hitung panjang kawatnya, lalu tentukan selang kepadatannya, kemudian apit hasilnya, misalnya kepadatan 1 "
        "sampai 2.",
        "Contoh: kawat panjang 3 berkepadatan antara 1 dan 2 bermassa antara 3 dan 6 satuan massa. Latihan: apit massa kawat "
        "panjang 4 berkepadatan antara 2 dan 5.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.",
        "Subbab ini memakai taksiran Bab 2 dan Subbab A sampai D.",
        "Membandingkan massa dengan panjang kawat tanpa mengalikan kepadatannya.",
        S2,
    ),
    s(
        "Kasus batas: kawat dengan kepadatan nol di sebagian lintasan",
        "Pembaca mampu menangani kepadatan nol di sebagian lintasan, lalu menjelaskan sumbangannya.",
        [
            "Kepadatan nol pada sebagian ruas",
            "Bagian yang tidak menyumbang massa",
            "Contoh kepadatan x pada ruas dari (−1, 0) ke (1, 0)",
        ],
        "Bagian kawat yang kepadatannya nol tidak menyumbang massa meskipun panjangnya positif. Sumbangan itu hilang dengan "
        "sendirinya pada integral.",
        "Pertama periksa tanda kepadatannya, lalu cari bagian yang nol, kemudian integralkan pada seluruh lintasan, misalnya "
        "kepadatan x.",
        "Contoh: kawat pada ruas dari (−1, 0) ke (1, 0) berkepadatan x memiliki massa 0 karena kedua bagiannya saling "
        "menghapus. Latihan: hitung massa kawat itu bila kepadatan |x|.",
        "Pembahasan tidak membahas kepadatan negatif; kepadatan selalu tak negatif pada contoh.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian massa kawat.",
        "Menganggap bagian berkepadatan nol tetap menyumbang massa karena panjangnya positif.",
        S3,
    ),
)
