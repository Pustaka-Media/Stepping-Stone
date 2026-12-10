# -*- coding: utf-8 -*-
"""bab10_c09.py — Bab 9 Buku 10: Teorema Perubahan Total dan Tafsiran Akumulasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Teorema Perubahan Total dan Tafsiran Akumulasi",
    "Bab ini membaca integral sebagai jumlah perubahan kecil yang terkumpul. Tafsiran akumulasi inilah yang "
    "membuat integral dipakai pada laju, bukan hanya pada luas.",
    s(
        "Perubahan total sebagai integral laju perubahan",
        "Pembaca mampu menyatakan perubahan total sebuah besaran sebagai integral lajunya, lalu memakainya pada satu "
        "contoh.",
        [
            "Rumus perubahan total: F(b) − F(a) = ∫ₐᵇ F′(x) dx",
            "Laju sebagai turunan besaran kumulatif",
            "Contoh perubahan suhu dari laju 4t",
        ],
        "Perubahan total sebuah besaran sama dengan integral laju perubahannya pada selang yang sama. Sifat ini "
        "adalah bentuk lain teorema dasar bagian kedua.",
        "Pertama kenali besarannya, lalu kenali lajunya, kemudian integrasikan laju pada selang, misalnya laju 4t "
        "memberi perubahan 2t².",
        "Contoh: bila T′(t) = 4t derajat per menit, perubahan suhu dari t = 0 ke t = 3 adalah 18 derajat. Latihan: "
        "hitung perubahan bila T′(t) = 6t dari t = 1 ke t = 2.",
        "Pembahasan tidak membahas besaran yang lajunya berganti tanda; tafsiran itu muncul pada Bab 13.",
        "Subbab ini memakai Bab 7 Subbab A dan menjadi pola bagi seluruh bab.",
        "Mengintegrasikan besarannya alih-alih lajunya, sehingga hasilnya bukan perubahan total.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 teorema perubahan "
        "total.",
    ),
    s(
        "Akumulasi laju positif dan negatif",
        "Pembaca mampu memisahkan bagian laju positif dan negatif, lalu menafsirkan hasil bersih dan hasil "
        "keseluruhan.",
        [
            "Hasil bersih sebagai jumlah bertanda",
            "Hasil keseluruhan sebagai jumlah nilai mutlak",
            "Contoh laju air masuk dan keluar",
        ],
        "Akumulasi laju bertanda memberi perubahan bersih, sedangkan akumulasi nilai mutlaknya memberi banyaknya "
        "perubahan keseluruhan. Keduanya menjawab pertanyaan yang berbeda.",
        "Pertama tentukan bagian laju yang positif dan negatif, lalu hitung keduanya, kemudian tafsirkan hasilnya, "
        "misalnya air masuk dan keluar dari tangki.",
        "Contoh: laju bersih 3 liter per menit selama 4 menit memberi perubahan 12 liter, sedangkan bila arahnya "
        "berganti, hasil keseluruhan lebih besar. Latihan: hitung hasil bersih laju 2 lalu −1 pada dua selang sama "
        "panjang.",
        "Pembahasan tidak membahas model tangki yang lebih rumit; model semacam itu menjadi bahan Buku 35.",
        "Subbab ini memakai Subbab A dan Bab 3 Subbab D.",
        "Menganggap hasil bersih sama dengan hasil keseluruhan, sehingga banyaknya perubahan yang sebenarnya hilang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 akumulasi bertanda.",
    ),
    s(
        "Akumulasi dari data laju yang terukur",
        "Pembaca mampu menaksir akumulasi dari data laju pada beberapa waktu, lalu menyatakan ketelitiannya.",
        [
            "Penaksiran akumulasi dari tabel laju",
            "Jumlah kiri dan kanan sebagai pengapit",
            "Contoh laju terukur setiap 2 menit",
        ],
        "Data laju yang terukur pada beberapa waktu hanya memberi informasi terbatas. Penaksiran akumulasi memakai "
        "potongan waktu, dan ketelitiannya dinyatakan melalui pengapit.",
        "Pertama susun data laju, lalu hitung jumlah kiri dan kanan, kemudian apit nilai akumulasinya, misalnya laju "
        "terukur tiap 2 menit.",
        "Contoh: bila laju terukur 2, 3, dan 4 satuan pada t = 0, 2, 4, jumlah kiri 10 dan kanan 14 mengapit "
        "akumulasinya. Latihan: apit akumulasi untuk data empat titik.",
        "Pembahasan tidak membahas penaksiran melalui pencocokan kurva; metode itu menjadi bahan Bab 16.",
        "Subbab ini memakai Subbab A dan Bab 5 Subbab C.",
        "Melaporkan satu angka taksiran tanpa pengapit, sehingga ketelitiannya tidak diketahui pembaca.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.4 akumulasi dari data.",
    ),
    s(
        "Satuan akumulasi dan pemeriksaannya",
        "Pembaca mampu menentukan satuan hasil integral dari satuan integran dan satuan peubahnya, lalu memeriksa "
        "kewajaran hasilnya.",
        [
            "Satuan hasil sebagai hasil kali satuan integran dan peubah",
            "Pemeriksaan kewajaran melalui perkiraan kasar",
            "Contoh laju liter per menit dengan waktu menit",
        ],
        "Satuan hasil integral adalah hasil kali satuan integran dengan satuan peubah integrasinya. Pemeriksaan satuan "
        "menangkap banyak kesalahan sebelum angkanya diperiksa.",
        "Pertama tuliskan satuan integran, lalu kalikan dengan satuan peubah, kemudian cocokkan dengan besaran yang "
        "diminta, misalnya liter per menit dikali menit menghasilkan liter.",
        "Contoh: integran 3 liter per menit pada selang 5 menit menghasilkan akumulasi 15 liter. Latihan: tentukan "
        "satuan hasil integral laju meter per detik pada selang detik.",
        "Pembahasan tidak membahas konversi satuan yang rumit; konversi semacam itu menjadi bahan Buku 08 Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan wajib pada Bab 20.",
        "Mengabaikan satuan sehingga hasil akumulasi dilaporkan dalam satuan laju, bukan satuan besaran.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 satuan akumulasi.",
    ),
    s(
        "Kasus batas: laju yang tidak terukur pada seluruh selang",
        "Pembaca mampu menangani data laju yang tidak lengkap, lalu menyatakan bagian yang tidak dapat ditaksir.",
        [
            "Selang tanpa data sebagai bagian yang tidak diketahui",
            "Pemisahan bagian yang terukur dan tidak terukur",
            "Contoh data yang hilang pada satu selang",
        ],
        "Data yang tidak lengkap tidak dapat menghasilkan taksiran untuk bagian yang hilang. Bagian itu harus "
        "dinyatakan terpisah agar hasil keseluruhan tidak menyesatkan.",
        "Pertama tandai selang yang memiliki data, lalu taksir bagian itu, kemudian nyatakan bagian lainnya tidak "
        "diketahui, misalnya data hilang antara t = 2 dan t = 4.",
        "Contoh: bila data hanya tersedia pada dua selang dari empat, akumulasi hanya dapat ditaksir pada dua selang "
        "itu. Latihan: tentukan bagian yang tidak dapat ditaksir dari tabel yang memuat celah.",
        "Pembahasan tidak membahas pengisian celah melalui interpolasi; metode itu menjadi bahan Buku 08 Bab 2.",
        "Subbab ini menutup Bab 9 dan menjadi peringatan bagi studi kasus Bab 20.",
        "Mengisi celah dengan tebakan lalu melaporkan hasilnya seolah terukur, sehingga ketelitiannya menyesatkan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 data laju yang tidak "
        "lengkap.",
    ),
)
