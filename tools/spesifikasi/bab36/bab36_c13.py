# -*- coding: utf-8 -*-
"""bab36_c13.py — Bab 13 Buku 36: Kestabilan dan Perilaku Jangka Panjang Solusi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Real Eigenvalues*, tanda bagian real akar dan perilaku solusi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 perilaku solusi untuk t besar."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kestabilan solusi linear."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Stability*, kestabilan berdasarkan tanda bagian real akar."

BAB = bab(
    "Kestabilan dan Perilaku Jangka Panjang Solusi",
    "Bab ini membaca tanda bagian real akar karakteristik untuk menilai apakah solusi menuju nol, tumbuh, atau tetap "
    "berdenyut tanpa meluruh.",
    "Pembahasan dibatasi pada persamaan linear koefisien tetap. Kestabilan sistem tak linear dan bidang fase dibahas pada "
    "Buku 37.",
    s(
        "Tiga kemungkinan perilaku jangka panjang",
        "Pembaca mampu membedakan tiga kemungkinan perilaku jangka panjang solusi.",
        ["Menuju nol", "Tumbuh", "Berdenyut tetap"],
        "Solusi menuju nol bila semua bagian real akar negatif, tumbuh bila ada bagian real positif, dan berdenyut tanpa "
        "meluruh bila bagian real terbesar sama dengan nol.",
        "Hitung semua akar, periksa tanda bagian realnya, lalu pilih salah satu dari tiga kemungkinan itu.",
        "Contoh: akar −1 ± 2i memberi solusi yang menuju nol sambil berosilasi. Latihan: tentukan perilaku untuk akar ±3i.",
        "Pembahasan tidak membahas kasus batas dengan akar berulang berbagian real nol; kasus itu disebut sebagai catatan.",
        "Subbab ini melanjutkan akar karakteristik Bab 2 sampai Bab 4 dan membuka pembacaan kestabilan.",
        "Menyimpulkan kestabilan hanya dari satu akar, bukan dari semua akar.",
        S4,
    ),
    s(
        "Kestabilan asimtotik",
        "Pembaca mampu menentukan kestabilan asimtotik dari akar karakteristik.",
        ["Semua bagian real negatif", "Peluruhan", "Tidak bergantung syarat awal"],
        "Solusi disebut stabil asimtotik bila semua bagian real akar negatif, sehingga seluruh solusi menuju nol tanpa "
        "memandang syarat awalnya.",
        "Periksa tanda bagian real semua akar, bila semuanya negatif simpulkan stabil asimtotik, lalu sebutkan laju "
        "peluruhannya.",
        "Contoh: u'' + 2u' + 5u = 0 stabil asimtotik karena akarnya −1 ± 2i. Latihan: periksa u'' + 4u' + 4u = 0.",
        "Pembahasan tidak membahas derajat kestabilan; hanya dua golongan stabil dan tidak stabil yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi golongan pertama.",
        "Menganggap akar berulang berbagian real negatif membuat solusi tidak stabil.",
        S1,
    ),
    s(
        "Ketidakstabilan dan akar positif",
        "Pembaca mampu mengenali ketidakstabilan dari adanya akar berbagian real positif.",
        ["Satu akar positif cukup", "Pertumbuhan eksponensial", "Dominasi suku"],
        "Kehadiran satu akar berbagian real positif sudah cukup membuat solusi tumbuh, karena sukunya mendominasi untuk t "
        "besar. Akar lain yang negatif tidak dapat menahan pertumbuhan itu.",
        "Cari akar berbagian real positif, tandai suku yang tumbuh, lalu simpulkan ketidakstabilannya.",
        "Contoh: akar 0,5 dan −3 memberi solusi yang tumbuh mengikuti e^{0,5t}. Latihan: periksa persamaan dengan akar 0,1 dan "
        "−10.",
        "Pembahasan tidak membahas pembatasan pertumbuhan oleh suku tak linear; model linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi golongan kedua.",
        "Menganggap akar negatif yang lebih besar dapat meniadakan pertumbuhan akar positif.",
        S2,
    ),
    s(
        "Kasus batas: akar berbagian real nol",
        "Pembaca mampu menangani kasus batas ketika bagian real akar sama dengan nol.",
        ["Akar imajiner murni", "Berdenyut tetap", "Akar nol"],
        "Bila bagian real akar sama dengan nol, solusi tidak meluruh dan tidak tumbuh. Akar imajiner murni memberi osilasi "
        "dengan amplitudo tetap, sedangkan akar nol memberi suku konstan.",
        "Periksa apakah ada akar berbagian real nol, tentukan bentuk sukunya, lalu simpulkan perilaku jangka panjangnya.",
        "Contoh: akar ±3i memberi solusi berosilasi dengan amplitudo tetap. Latihan: tentukan perilaku untuk akar 0 dan −2.",
        "Pembahasan tidak membahas gangguan kecil yang dapat menggeser akar dari sumbu imajiner; hal itu disebut sebagai "
        "catatan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi golongan ketiga.",
        "Menganggap akar imajiner murni termasuk stabil asimtotik.",
        S3,
    ),
    s(
        "Membaca kestabilan dari koefisien",
        "Pembaca mampu menilai kestabilan tanpa memfaktorkan seluruh polinomial.",
        ["Semua koefisien positif", "Akar berulang", "Pemeriksaan cepat"],
        "Pada persamaan orde dua, kestabilan asimtotik setara dengan kedua koefisien positif. Pada orde lebih tinggi, syarat "
        "itu perlu tetapi tidak selalu cukup sehingga pemfaktoran tetap diperlukan.",
        "Periksa tanda koefisien lebih dahulu, bila orde dua simpulkan langsung, bila orde lebih tinggi faktorkan untuk "
        "memastikan.",
        "Contoh: u'' + 2u' + 5u = 0 memiliki koefisien positif sehingga stabil asimtotik. Latihan: periksa persamaan orde "
        "tiga dengan koefisien positif yang memiliki akar positif.",
        "Pembahasan tidak membahas kriteria Routh-Hurwitz secara rinci; pemeriksaan sederhana yang dipakai.",
        "Subbab ini melanjutkan Subbab B sampai D dan menjadi jalan pintas.",
        "Menerapkan syarat koefisien positif pada orde tinggi seolah-olah cukup.",
        S1,
    ),
    s(
        "Kestabilan pada model terapan",
        "Pembaca mampu menafsirkan kestabilan pada model getaran dan rangkaian.",
        ["Redaman positif", "Energi mengecil", "Tafsiran fisis"],
        "Pada model getaran dan rangkaian, kestabilan asimtotik setara dengan koefisien redaman positif. Secara fisis, energi "
        "sistem mengecil sampai kesetimbangan tercapai.",
        "Periksa tanda koefisien redaman, simpulkan kestabilannya, lalu tafsirkan dalam bahasa energi.",
        "Contoh: hambatan positif pada rangkaian RLC membuat muatannya menuju nol. Latihan: tafsirkan rangkaian dengan "
        "hambatan nol.",
        "Pembahasan tidak membahas sumber energi luar yang terus bekerja; sistem bebas yang dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke aplikasi teknik Bab 14.",
        "Menganggap redaman negatif tetap menstabilkan karena tetap ada redaman.",
        S4,
    ),
)
