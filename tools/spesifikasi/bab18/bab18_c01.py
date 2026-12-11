# -*- coding: utf-8 -*-
"""bab18_c01.py — Bab 1 Buku 18: Ekstrem Fungsi Dua Peubah: Konsep Lokal dan Global."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem lokal dan global."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 ekstrem multivariabel."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 ekstrem lokal."

BAB = bab(
    "Ekstrem Fungsi Dua Peubah: Konsep Lokal dan Global",
    "Bab ini membedakan ekstrem lokal dan global pada permukaan beserta tantangan pembuktiannya.",
    "Tanpa uji turunan kedua dan tanpa pengali Lagrange; kedua alat itu dibangun pada Bab 4 dan Bab 8.",
    s(
        "Ekstrem lokal pada permukaan",
        "Pembaca mampu menentukan ekstrem lokal sebuah permukaan, lalu membedakannya dari nilai ekstrem pada satu arah.",
        [
            "Pembandingan dengan titik di sekitar pada bidang",
            "Ekstrem lokal sebagai titik terendah atau tertinggi setempat",
            "Contoh f(x, y) = x² + y² di titik asal",
        ],
        "Ekstrem lokal adalah nilai terendah atau tertinggi dibandingkan titik-titik di sekitarnya pada bidang domain, "
        "bukan hanya pada satu arah. Karena itu pembandingnya mencakup segala arah.",
        "Pertama tentukan titik yang diperiksa, lalu bandingkan nilainya dengan titik di sekitarnya pada beberapa arah, "
        "kemudian simpulkan, misalnya x² + y² memberi nilai terendah di titik asal.",
        "Contoh: f(x, y) = x² + y² memiliki ekstrem lokal berupa nilai terendah 0 di titik asal. Latihan: periksa apakah "
        "titik (1, 1) merupakan ekstrem lokal f(x, y) = x + y.",
        "Pembahasan tidak membahas ekstrem pada fungsi tiga peubah; bentuk itu disinggung pada Bab 14.",
        "Subbab ini memakai permukaan grafik Bab 5 Buku 15 dan gradien Bab 1 Buku 17.",
        "Membandingkan nilai hanya pada satu arah, sehingga titik pelana disalahartikan sebagai ekstrem.",
        S1,
    ),
    s(
        "Ekstrem global pada daerah tertentu",
        "Pembaca mampu menentukan ekstrem global pada daerah tertentu, lalu menyebutkan cakupan pembandingnya.",
        [
            "Pembandingan dengan seluruh titik daerah",
            "Kemungkinan ekstrem di batas daerah",
            "Contoh f(x, y) = x + y pada cakram x² + y² ≤ 1",
        ],
        "Ekstrem global adalah nilai terendah atau tertinggi dibandingkan seluruh titik pada daerah yang ditetapkan. "
        "Pembandingnya mencakup titik dalam maupun titik batas.",
        "Pertama tentukan daerahnya, lalu periksa titik dalam dan batasnya, kemudian bandingkan nilainya, misalnya "
        "x + y pada cakram mencapai nilai terbesar di batas.",
        "Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 memiliki nilai terkecil −√2 dan terbesar √2, keduanya di batas. "
        "Latihan: tentukan nilai terbesar f(x, y) = x² + y² pada cakram yang sama.",
        "Pembahasan tidak membahas daerah tak terbatas; seluruh contoh memakai daerah tertutup dan terbatas.",
        "Subbab ini memakai Subbab A dan nilai ekstrem pada domain terbatas Bab 5 Buku 15.",
        "Memeriksa titik dalam saja lalu menyimpulkan ekstrem global, padahal nilainya dapat muncul di batas.",
        S2,
    ),
    s(
        "Perbedaan lokal dan global pada satu contoh",
        "Pembaca mampu membedakan ekstrem lokal dari global pada satu contoh, lalu menjelaskan sebab perbedaannya.",
        [
            "Titik lokal yang bukan global",
            "Ekstrem global yang muncul di batas",
            "Contoh f(x, y) = x² + y² pada cakram",
        ],
        "Sebuah titik dapat menjadi ekstrem lokal tetapi bukan ekstrem global pada daerah yang lebih luas. Sebaliknya, "
        "ekstrem global dapat muncul di batas tanpa menjadi ekstrem lokal di dalam.",
        "Pertama cari ekstrem lokalnya, lalu bandingkan dengan nilai di seluruh daerah, kemudian simpulkan, misalnya "
        "x² + y² lokal di titik asal dan global di titik yang sama pada cakram.",
        "Contoh: f(x, y) = x² + y² memiliki ekstrem lokal di titik asal, dan pada cakram x² + y² ≤ 4 titik itu juga menjadi "
        "global terendah. Latihan: periksa kedudukan titik (2, 0) pada cakram yang sama.",
        "Pembahasan tidak membahas daerah dengan beberapa cekungan; seluruh contoh memiliki satu cekungan.",
        "Subbab ini memakai Subbab A dan B serta perbandingan nilai pada beberapa arah.",
        "Menyimpulkan ekstrem lokal pasti global, padahal nilai di tempat lain dapat lebih rendah.",
        S3,
    ),
    s(
        "Tantangan pembuktian ekstrem global",
        "Pembaca mampu menjelaskan tantangan pembuktian ekstrem global, lalu menyebutkan cara mempersempit pemeriksaannya.",
        [
            "Pembandingan dengan seluruh titik daerah",
            "Penyaringan dengan titik kritis dan batas",
            "Contoh f(x, y) = x² − y² pada cakram",
        ],
        "Membuktikan ekstrem global menuntut pembandingan dengan seluruh titik, yang tak terhingga banyaknya. Pemeriksaan "
        "dipersempit dengan menyaring titik kritis di dalam dan titik mencurigakan di batas.",
        "Pertama kumpulkan titik kritis, lalu periksa batas, kemudian bandingkan nilainya, misalnya x² − y² pada cakram "
        "memberi nilai terbesar di batas.",
        "Contoh: f(x, y) = x² − y² pada cakram x² + y² ≤ 1 memiliki titik kritis di titik asal, tetapi nilai terbesarnya "
        "muncul di batas. Latihan: sebutkan dua tempat yang harus diperiksa pada cakram untuk fungsi apa pun.",
        "Pembahasan tidak membahas bukti formal dengan kekompakan daerah; sifat daerah tertutup terbatas hanya disebut "
        "sebagai jaminan keberadaan.",
        "Subbab ini memakai Subbab B dan C serta titik kritis Bab 3.",
        "Memeriksa titik kritis saja tanpa memeriksa batas, sehingga nilai terbesar terlewat.",
        S1,
    ),
    s(
        "Kasus batas: daerah terbuka tanpa ekstrem global",
        "Pembaca mampu menunjukkan daerah terbuka yang tidak memiliki ekstrem global, lalu menjelaskan sebabnya.",
        [
            "Daerah terbuka yang tidak memuat batasnya",
            "Nilai yang didekati tetapi tidak dicapai",
            "Contoh f(x, y) = x pada 0 < x < 1",
        ],
        "Pada daerah terbuka, nilai terbesar atau terkecil dapat didekati tanpa pernah dicapai. Dalam keadaan itu fungsi "
        "tidak memiliki ekstrem global pada daerah tersebut.",
        "Pertama periksa apakah batasnya termasuk, lalu periksa apakah nilai ekstremnya dicapai, kemudian simpulkan, "
        "misalnya x pada 0 < x < 1 tidak mencapai 1.",
        "Contoh: f(x, y) = x pada daerah 0 < x < 1 tidak memiliki nilai terbesar, karena nilai 1 hanya didekati. Latihan: "
        "periksa keberadaan nilai terkecil f(x, y) = x² + y² pada 0 < x² + y² < 1.",
        "Pembahasan tidak membahas penggantian daerah terbuka dengan penutupnya; gagasan itu hanya disebut sebagai cara "
        "praktis.",
        "Subbab ini memakai Subbab B sampai D dan menutup rangkaian konsep ekstrem.",
        "Menyebut nilai batas sebagai nilai ekstrem yang dicapai, padahal batasnya tidak termasuk daerah.",
        S2,
    ),
)
