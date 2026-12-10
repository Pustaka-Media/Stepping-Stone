# -*- coding: utf-8 -*-
"""bab39_c14.py — Bab 14 Buku 39: Integrabilitas Riemann dan Syarat Keterintegralkan."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.1 integral Riemann."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §7.2 kriteria keterintegralkan."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Riemann Integration*, jumlah atas dan bawah."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 jumlah Riemann."

BAB = bab(
    "Integrabilitas Riemann dan Syarat Keterintegralkan",
    "Bab ini menetapkan syarat keterintegralkan Riemann beserta sifat integralnya secara formal, dengan daftar definisi dan "
    "kriteria yang dinyatakan tepat pada bab ini.",
    "Pembahasan dibatasi pada fungsi terbatas di selang tertutup. Integral tak wajar dan integral fungsi tak terbatas tidak "
    "dibahas.",
    s(
        "Partisi dan jumlah atas bawah",
        "Pembaca mampu menyusun partisi serta jumlah atas dan bawah.",
        ["Partisi selang", "Supremum dan infimum tiap bagian", "Jumlah"],
        "Partisi membagi selang menjadi bagian-bagian. Jumlah bawah memakai infimum tiap bagian, sedangkan jumlah atas memakai "
        "supremumnya, sehingga jumlah bawah tidak pernah melebihi jumlah atas.",
        "Susun partisinya, tentukan infimum dan supremum tiap bagian, lalu hitung kedua jumlahnya.",
        "Contoh: fungsi identitas pada selang nol sampai satu dengan empat bagian memberi jumlah bawah 0,375 dan jumlah atas 0,625. "
        "Latihan: hitung kedua jumlah itu untuk fungsi kuadrat dengan empat bagian.",
        "Pembahasan tidak membahas partisi tak berhingga; partisi berhingga dipakai.",
        "Subbab ini melanjutkan kekontinuan Bab 5 dan menjadi definisi pokok.",
        "Memakai nilai fungsi di titik ujung, bukan infimum dan supremum bagian, sehingga jumlahnya keliru.",
        S3,
    ),
    s(
        "Definisi integral Riemann",
        "Pembaca mampu menyatakan definisi integral Riemann melalui supremum dan infimum jumlah.",
        ["Integral bawah", "Integral atas", "Kesamaan keduanya"],
        "Integral bawah adalah supremum semua jumlah bawah, sedangkan integral atas adalah infimum semua jumlah atas. Fungsi "
        "terintegralkan bila kedua nilai itu sama, dan nilai bersamanya menjadi integralnya.",
        "Hitung integral bawah dan atasnya, bandingkan, lalu simpulkan keterintegralkannya beserta nilainya.",
        "Contoh: fungsi konstan bernilai dua pada selang nol sampai satu memiliki kedua nilai sama dengan dua. Latihan: tentukan "
        "integral bawah dan atas fungsi tangga sederhana.",
        "Pembahasan tidak membahas integral yang nilainya tak hingga; fungsi terbatas dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi definisi utama.",
        "Menyimpulkan keterintegralkan dari satu partisi saja tanpa membandingkan kedua integralnya.",
        S1,
    ),
    s(
        "Kriteria keterintegralkan",
        "Pembaca mampu memakai kriteria keterintegralkan Riemann.",
        ["Selisih jumlah", "Kurang dari epsilon", "Partisi yang sesuai"],
        "Fungsi terbatas terintegralkan bila untuk setiap epsilon positif ada partisi yang membuat selisih jumlah atas dan bawahnya "
        "kurang dari epsilon. Kriteria itu dipakai sebagai alat bukti utama.",
        "Ambil epsilon, pilih partisi yang membuat selisihnya kecil, lalu simpulkan keterintegralkannya.",
        "Contoh: fungsi kontinu pada selang tertutup memenuhi kriteria itu karena selisihnya dapat dibuat kecil dengan partisi "
        "cukup halus. Latihan: periksa kriteria untuk fungsi yang melompat di satu titik.",
        "Pembahasan tidak membahas bukti bahwa kekontinuan cukup secara panjang; kriteria dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi alat bukti.",
        "Memilih partisi untuk satu epsilon saja lalu menyimpulkan berlaku untuk semua epsilon.",
        S2,
    ),
    s(
        "Kelas fungsi yang terintegralkan",
        "Pembaca mampu menyebutkan kelas fungsi yang terintegralkan Riemann.",
        ["Fungsi kontinu", "Fungsi monoton", "Fungsi dengan banyak lompatan"],
        "Fungsi kontinu pada selang tertutup terintegralkan, demikian pula fungsi monoton. Fungsi dengan sejumlah hingga lompatan "
        "juga terintegralkan, sedangkan fungsi dengan lompatan tak hingga banyaknya perlu pemeriksaan tambahan.",
        "Periksa kelas fungsinya, tentukan apakah kriteria terpenuhi, lalu simpulkan keterintegralkannya.",
        "Contoh: fungsi tangga dengan dua nilai terintegralkan meskipun tidak kontinu. Latihan: periksa keterintegralkan fungsi yang "
        "melompat di setiap bilangan rasional.",
        "Pembahasan tidak membahas karakterisasi lengkap himpunan titik ketidakkontinuan; kelas fungsi dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi penerapan kriteria.",
        "Menyimpulkan fungsi tidak terintegralkan hanya karena fungsi itu tidak kontinu.",
        S4,
    ),
    s(
        "Sifat integral dan statusnya",
        "Pembaca mampu menyebutkan sifat integral beserta status pembuktiannya.",
        ["Kelinearan", "Keterbatasan", "Keterbandingan"],
        "Integral bersifat linear, terbatas oleh panjang selang dikali batas fungsinya, dan mempertahankan ketaksamaan. Sifat-sifat "
        "itu dibuktikan dari definisi jumlah atas dan bawah.",
        "Daftar sifatnya, tandai status pembuktiannya, lalu pakai sifat yang sudah terbukti.",
        "Contoh: keterbatasan integral fungsi bernilai paling besar dua pada selang panjang satu memberi nilai paling besar dua. "
        "Latihan: buktikan sifat kelinearan untuk fungsi konstan.",
        "Pembahasan tidak membahas sifat pada selang tak terbatas; selang tertutup dipakai.",
        "Subbab ini menutup Bab 14 dan menyambung ke teorema dasar kalkulus Bab 15.",
        "Memakai sifat keterbandingan tanpa memeriksa tanda fungsinya.",
        S1,
    ),
)
