# -*- coding: utf-8 -*-
"""bab28_c14.py — Bab 14 Buku 28: Aplikasi Medan Fisika."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 penerapan fisika."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 penerapan medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Physical Applications of Gauss*."

BAB = bab(
    "Aplikasi pada Medan Fisika dan Penyebaran",
    "Bab ini menerapkan teorema pada medan gaya, aliran fluida, dan penyebaran sumber.",
    "Tanpa penurunan hukum fisika dari prinsip pertama; bentuk medan dipakai sebagai titik tolak.",
    s(
        "Aliran fluida keluar dari volume",
        "Pembaca mampu menghitung laju aliran, lalu menafsirkan sumbernya.",
        ["Fluks sebagai laju aliran", "Divergensi sebagai kerapatan sumber", "Contoh sumber merata"],
        "Pada medan kecepatan, fluks total dibaca sebagai laju aliran keluar volume. Divergensi menjadi kerapatan sumber yang "
        "menghasilkan aliran itu.",
        "Pertama hitung fluksnya, lalu tafsirkan laju alirannya, kemudian bandingkan dengan divergensinya, misalnya sumber merata.",
        "Contoh: medan kecepatan ⟨2x, 2y, 2z⟩ memberi fluks 6 kali volume sebagai laju aliran keluar. Latihan: hitung untuk volume 2.",
        "Pembahasan tidak membahas aliran termampatkan; medan pada contoh tetap.",
        "Subbab ini memakai Subbab A Bab 8 dan tafsir divergensi Buku 23 Bab 3.",
        "Membaca fluks sebagai tekanan alih-alih laju aliran.",
        S1,
    ),
    s(
        "Medan listrik dan hukum Gauss",
        "Pembaca mampu menghitung fluks listrik, lalu menjelaskan kaitannya dengan muatan.",
        ["Fluks listrik pada permukaan tertutup", "Muatan sebagai sumber", "Contoh muatan titik"],
        "Fluks medan listrik melalui permukaan tertutup sebanding dengan muatan total di dalamnya. Teorema Gauss menjadi dasar hubungan "
        "itu pada kajian listrik.",
        "Pertama hitung fluks listriknya, lalu kaitkan dengan muatannya, kemudian periksa satuannya, misalnya muatan titik.",
        "Contoh: muatan titik di pusat bola memberi fluks listrik yang sama untuk setiap jari-jari bola pengeliling. Latihan: jelaskan "
        "hasil untuk dua muatan berlawanan di dalam bola.",
        "Pembahasan tidak membahas tetapan listrik secara rinci; tetapan itu diperlakukan sebagai pengali.",
        "Subbab ini memakai Subbab A dan medan kebalikan jarak Buku 23 Bab 8.",
        "Menganggap fluks listrik bergantung jari-jari bola pengeliling.",
        S2,
    ),
    s(
        "Medan gravitasi dan penyebaran massa",
        "Pembaca mampu menghitung fluks gravitasi, lalu menjelaskan arahnya.",
        ["Fluks gravitasi mengarah ke dalam", "Massa sebagai sumber tarik", "Contoh bola bermassa"],
        "Pada medan gravitasi, fluks mengarah ke dalam volume sehingga tandanya negatif bila normal diambil keluar. Massa di dalam "
        "volume menjadi sumber tariknya.",
        "Pertama hitung fluksnya, lalu periksa tandanya, kemudian tafsirkan massanya, misalnya bola bermassa.",
        "Contoh: medan gravitasi bola bermassa memberi fluks negatif sebanding massanya. Latihan: jelaskan tanda fluks untuk rongga di "
        "dalam bola bermassa.",
        "Pembahasan tidak membahas distribusi massa tak seragam; contoh memakai massa terpusat.",
        "Subbab ini memakai Subbab B dan potensial gravitasi Buku 25 Bab 9.",
        "Membuang tanda negatif sehingga arah fluksnya tertukar.",
        S3,
    ),
    s(
        "Penyebaran sumber dan tafsir divergensi",
        "Pembaca mampu menafsirkan sebaran, lalu membedakan sumber terpusat dan merata.",
        ["Sumber terpusat pada satu titik", "Sumber merata di seluruh volume", "Contoh dua medan"],
        "Sebaran sumber dibedakan menjadi terpusat dan merata. Sumber merata memberi divergensi tetap, sedangkan sumber terpusat "
        "memerlukan penanganan singularitas.",
        "Pertama periksa divergensinya, lalu tentukan sebarannya, kemudian tafsirkan hasilnya, misalnya dua medan berbeda.",
        "Contoh: divergensi tetap 3 menandakan sumber merata, sedangkan divergensi nol di luar titik menandakan sumber terpusat. "
        "Latihan: tafsirkan medan dengan divergensi bergantung posisi.",
        "Pembahasan tidak membahas sumber terpusat secara formal; bentuknya dipakai sebagai kasus batas.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Menganggap divergensi nol berarti tidak ada sumber di mana pun.",
        S1,
    ),
    s(
        "Kasus batas: medan fisik dengan singularitas di dalam volume",
        "Pembaca mampu memeriksa singularitas, lalu menyesuaikan perhitungannya.",
        ["Singularitas di pusat bola", "Fluks yang tidak bergantung jari-jari", "Contoh muatan titik"],
        "Medan fisik dengan singularitas di pusat tidak memenuhi syarat teorema di seluruh volume. Fluksnya tetap dapat dihitung "
        "langsung dan hasilnya tidak bergantung jari-jari permukaannya.",
        "Pertama tandai singularitasnya, lalu hitung fluks langsung, kemudian bandingkan dua jari-jari, misalnya muatan titik.",
        "Contoh: fluks medan muatan titik sama untuk bola berjari-jari 1 dan 2. Latihan: jelaskan hasil untuk bola yang tidak berpusat "
        "pada muatan.",
        "Pembahasan tidak membahas bentuk delta Dirac; sumber titik dijelaskan melalui fluks langsung.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi fisika.",
        "Menerapkan teorema pada volume yang memuat titik singular medan.",
        S2,
    ),
)
