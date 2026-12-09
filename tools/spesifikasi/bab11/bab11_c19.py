# -*- coding: utf-8 -*-
"""bab11_c19.py — Bab 19 Buku 11: Kesalahan Umum Penerapan Teknik Integrasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Penerapan Teknik Integrasi",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada penerapan teknik. Setiap kekeliruan dikaitkan "
    "dengan pemeriksaan yang dapat menangkapnya.",
    s(
        "Batas substitusi yang tidak diubah",
        "Pembaca mampu mendeteksi batas substitusi yang tidak diubah, lalu memperbaiki cara penulisannya.",
        [
            "Batas lama dipakai pada peubah baru",
            "Dua rute sah dan larangan mencampurnya",
            "Contoh ∫₀¹ 2x(x² + 1)³ dx",
        ],
        "Batas substitusi harus diubah bersama peubahnya atau dikembalikan lebih dahulu ke peubah asal. Mencampur "
        "keduanya adalah kekeliruan yang paling sering terjadi pada integral tentu.",
        "Pertama tentukan rutenya, lalu ubah batas atau kembalikan ke x, kemudian nilai hasilnya, misalnya "
        "2x(x² + 1)³.",
        "Contoh: ∫₀¹ 2x(x² + 1)³ dx dengan u = x² + 1 memakai batas 1 sampai 2 dan bernilai 15/4. Latihan: hitung "
        "∫₀¹ 3x²(x³ + 1)² dx dengan rute yang sama.",
        "Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.",
        "Subbab ini memakai Bab 1 Subbab B dan Buku 10 Bab 10.",
        "Memakai batas lama pada peubah baru, sehingga hasilnya jauh menyimpang dari nilai sebenarnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 batas substitusi.",
    ),
    s(
        "Tanda yang tertukar pada integrasi parsial",
        "Pembaca mampu memeriksa tanda pada integrasi parsial, lalu menunjukkan akibat tanda yang tertukar.",
        [
            "Rumus ∫u dv = uv − ∫v du",
            "Tanda pada suku kedua",
            "Contoh ∫x eˣ dx",
        ],
        "Integrasi parsial memuat tanda kurang pada suku kedua. Tanda yang tertukar menghasilkan antiturunan yang salah "
        "walaupun bentuknya tampak masuk akal.",
        "Pertama tuliskan rumusnya lengkap dengan tanda, lalu kerjakan suku keduanya, kemudian periksa melalui "
        "penurunan, misalnya x eˣ.",
        "Contoh: ∫x eˣ dx = x eˣ − eˣ + C, bukan x eˣ + eˣ + C. Latihan: kerjakan ∫x sin x dx dan periksa tandanya.",
        "Pembahasan tidak membahas pemilihan u dan dv; pemilihan itu sudah dibahas pada Bab 3.",
        "Subbab ini memakai Bab 3 Subbab A dan menjadi pemeriksaan tanda.",
        "Menjumlahkan kedua suku, sehingga hasilnya tidak kembali menjadi integran semula saat diturunkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 tanda pada parsial.",
    ),
    s(
        "Faktor yang hilang pada substitusi terbalik",
        "Pembaca mampu memeriksa kelengkapan faktor pada substitusi, lalu memastikan diferensialnya ikut terganti.",
        [
            "Diferensial yang tidak ikut diganti",
            "Faktor konstanta yang hilang",
            "Contoh ∫x(x² + 1)³ dx",
        ],
        "Substitusi menuntut diferensial ikut diganti. Bila diferensialnya tertinggal, faktor konstanta yang seharusnya "
        "muncul akan hilang.",
        "Pertama tuliskan du, lalu bandingkan dengan sisa integran, kemudian sesuaikan konstantanya, misalnya "
        "x(x² + 1)³.",
        "Contoh: ∫x(x² + 1)³ dx = (x² + 1)⁴/8 + C, dengan faktor ½ dari du = 2x dx. Latihan: kerjakan "
        "∫x²(x³ + 1)⁴ dx.",
        "Pembahasan tidak membahas substitusi yang memerlukan penyelesaian x dalam u; bentuk itu sudah dibahas pada Bab 13.",
        "Subbab ini memakai Bab 1 Subbab C dan menjadi pemeriksaan faktor.",
        "Menghilangkan faktor ½ dari du, sehingga hasilnya dua kali lipat dari yang seharusnya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 faktor pada substitusi.",
    ),
    s(
        "Derajat pembilang yang diabaikan",
        "Pembaca mampu memeriksa derajat pembilang pada pecahan parsial, lalu memperbaiki penguraian yang tidak sah.",
        [
            "Penguraian tanpa pembagian lebih dahulu",
            "Jumlah konstanta yang tidak mencukupi",
            "Contoh (x² + 1)/(x − 1)",
        ],
        "Penguraian pecahan parsial menuntut derajat pembilang lebih kecil. Tanpa pemeriksaan itu, penguraian yang "
        "ditulis tidak dapat memenuhi pembilang aslinya.",
        "Pertama bandingkan derajatnya, lalu bagi bila perlu, kemudian uraikan sisanya, misalnya (x² + 1)/(x − 1).",
        "Contoh: (x² + 1)/(x − 1) = x + 1 + 2/(x − 1), bukan penguraian langsung dua suku. Latihan: periksa "
        "(x³ + 2)/(x² + 1).",
        "Pembahasan tidak membahas penguraian dengan peubah bantu; cara itu tidak menolong pada derajat yang tidak sesuai.",
        "Subbab ini memakai Bab 8 Subbab A dan Bab 10 Subbab A.",
        "Menuliskan penguraian langsung pada pembilang berderajat sama atau lebih tinggi.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 derajat pembilang.",
    ),
    s(
        "Akar yang dibuka tanpa memperhatikan tanda",
        "Pembaca mampu memeriksa tanda saat membuka akar pada substitusi trigonometri, lalu menyatakan batas yang "
        "diperlukan.",
        [
            "Batas θ pada substitusi sinus dan sekan",
            "Akibat tanda yang salah pada hasil",
            "Contoh √(4 − x²) dengan x = 2 sin θ",
        ],
        "Akar yang dibuka dari bentuk kuadrat bergantung pada tanda fungsinya. Tanpa batas θ yang tepat, tanda akarnya "
        "dapat tertukar pada sebagian selang.",
        "Pertama tetapkan batas θ yang membuat fungsi pembuka akar tak negatif, lalu buka akarnya, kemudian lanjutkan, "
        "misalnya 2 sin θ.",
        "Contoh: pada x = 2 sin θ dengan θ di selang tertutup yang sempit, √(4 − x²) = 2 cos θ bukan −2 cos θ. Latihan: "
        "tentukan tanda akar untuk x = 3 sec θ.",
        "Pembahasan tidak membahas pembukaan akar melalui nilai mutlak secara formal.",
        "Subbab ini memakai Bab 11 Subbab E dan Bab 12 Subbab B.",
        "Membuka akar sebagai fungsi positif tanpa memeriksa batasnya, sehingga tanda hasilnya salah di sebagian selang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 tanda akar.",
    ),
    s(
        "Pencampuran peubah pada satu baris pekerjaan",
        "Pembaca mampu mengenali pencampuran peubah pada satu baris, lalu memperbaiki penulisannya agar konsisten.",
        [
            "Peubah lama dan baru pada satu ekspresi",
            "Penulisan yang konsisten sampai akhir",
            "Contoh kesalahan pada hasil antara",
        ],
        "Pencampuran peubah membuat hasil tidak dapat dinilai dan sering menutupi kekeliruan sebelumnya. Setiap tahap "
        "harus ditulis dalam satu peubah saja.",
        "Pertama tentukan peubah yang dipakai, lalu tulis seluruh tahap dalam peubah itu, kemudian kembalikan di akhir, "
        "misalnya hasil antara substitusi.",
        "Contoh: menuliskan u + x pada satu hasil antara adalah kekeliruan penulisan yang menandakan pencampuran peubah. "
        "Latihan: periksa hasil antara pekerjaan sendiri.",
        "Pembahasan tidak membahas pencampuran peubah melalui notasi turunan; prinsipnya sama, yaitu satu peubah per "
        "tahap.",
        "Subbab ini memakai Bab 7 Subbab B dan Bab 11 Subbab B.",
        "Menuliskan hasil antara dalam dua peubah, sehingga hasil akhirnya tidak dapat ditafsirkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 pencampuran peubah.",
    ),
    s(
        "Kasus batas: kekeliruan yang tidak tertangkap penurunan",
        "Pembaca mampu mengenali kekeliruan yang tidak tertangkap oleh penurunan, lalu memilih pemeriksaan tambahan yang "
        "sesuai.",
        [
            "Kekeliruan pada batas integral tentu",
            "Kekeliruan pada daerah asal fungsi",
            "Pemeriksaan nilai dan domain sebagai tambahan",
        ],
        "Sebagian kekeliruan tidak terlihat pada penurunan antiturunan, misalnya kekeliruan batas atau daerah asal. "
        "Pemeriksaan nilai dan domain menangkap kekeliruan semacam itu.",
        "Pertama periksa nilai pada satu titik, lalu periksa domain hasilnya, kemudian bandingkan dengan soal, misalnya "
        "integral tentu pada selang tertentu.",
        "Contoh: antiturunan yang benar tetap menghasilkan nilai salah bila batasnya dipakai keliru. Latihan: periksa "
        "domain hasil ∫dx/x.",
        "Pembahasan tidak membahas pemeriksaan melalui grafik; cara itu menjadi bahan Buku 13 Bab 8.",
        "Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20.",
        "Mengandalkan penurunan sebagai satu-satunya pemeriksaan, sehingga kekeliruan batas dan domain lolos.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 batas pemeriksaan.",
    ),
)
