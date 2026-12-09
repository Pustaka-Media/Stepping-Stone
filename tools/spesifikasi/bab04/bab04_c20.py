# -*- coding: utf-8 -*-
"""bab04_c20.py — Bab 20 Buku 04: Studi Kasus Terpadu Fungsi Majemuk dan Pelaporan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus Terpadu: Fungsi Majemuk dan Pelaporan",
    "Bab terakhir ini menyatukan seluruh isi buku pada satu rangkaian kasus. Setiap kasus diturunkan, diperiksa, "
    "ditafsirkan, lalu dilaporkan dengan bentuk yang dapat dibaca orang lain.",
    s(
        "Kasus satu: pemilihan aturan pada fungsi berlapis empat",
        "Pembaca mampu menurunkan fungsi dengan empat lapisan secara berurutan, lalu menuliskan laporan singkat berisi "
        "aturan yang dipakai.",
        [
            "Penandaan lapisan dan urutan aturan pada satu fungsi panjang",
            "Penulisan alasan pemilihan setiap aturan dalam laporan",
            "Kasus y = ln(sin²(3x + 1))",
        ],
        "Fungsi berlapis empat menuntut pemilihan aturan yang sadar pada setiap lapisan. Laporan singkat berisi urutan "
        "aturan membuat pekerjaan dapat diperiksa ulang oleh pembaca lain.",
        "Pertama tandai keempat lapisan, lalu turunkan dari luar ke dalam sambil menulis aturannya, kemudian kalikan dan "
        "sederhanakan, misalnya ln(sin²(3x + 1)) memuat logaritma, pangkat, sinus, dan linear.",
        "Contoh: y = ln(sin²(3x + 1)) menghasilkan y′ = 6 cos(3x + 1)/sin(3x + 1). Latihan: turunkan "
        "y = √(e^{2x} + 1) dan tuliskan urutan aturannya.",
        "Pembahasan tidak memperkenalkan aturan baru; seluruh aturan yang dipakai sudah dibahas pada Bab 3, Bab 6, dan "
        "Bab 15.",
        "Subbab ini memakai Bab 15 Subbab B dan Bab 16 Subbab C dan menjadi kasus pembuka rangkaian ini.",
        "Menuliskan hasil akhir tanpa urutan aturan, sehingga kesalahan pada satu lapisan tidak dapat dilacak.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 latihan terpadu aturan "
        "rantai.",
    ),
    s(
        "Kasus dua: verifikasi hasil dengan tiga pemeriksaan",
        "Pembaca mampu menjalankan pemeriksaan tanda, titik, dan bentuk pada satu hasil turunan, lalu menyimpulkan "
        "kewajarannya.",
        [
            "Tiga pemeriksaan berurutan pada satu hasil",
            "Pencatatan hasil setiap pemeriksaan",
            "Kasus y = x² e^{−x}",
        ],
        "Verifikasi tidak menuntut perhitungan ulang penuh. Tiga pemeriksaan murah yang dijalankan berurutan sudah cukup "
        "untuk menangkap sebagian besar kesalahan.",
        "Pertama periksa tanda pada satu titik, lalu bandingkan dengan hasil bagi selisih, kemudian periksa bentuk dan "
        "jumlah sukunya, misalnya x² e^{−x} berturunan (2x − x²)e^{−x}.",
        "Contoh: y = x² e^{−x} mempunyai y′ = (2x − x²)e^{−x} yang bernilai nol di x = 0 dan x = 2, sesuai perkiraan "
        "bentuknya. Latihan: verifikasi y′ dari y = x e^{−x²}.",
        "Pembahasan tidak membahas taksiran galat kuantitatif; batas galat dibahas pada Buku 08 Bab 3.",
        "Subbab ini memakai Bab 17 Subbab A sampai D dan menjadi kasus kedua.",
        "Menjalankan pemeriksaan hanya pada satu titik lalu menyimpulkan seluruh fungsi benar, padahal kesalahannya lokal.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 verifikasi hasil turunan.",
    ),
    s(
        "Kasus tiga: menafsirkan turunan pada soal nyata",
        "Pembaca mampu menafsirkan nilai turunan sebagai laju beserta satuannya, lalu menuliskannya dalam kalimat yang "
        "utuh.",
        [
            "Pembacaan satuan turunan pada konteks nyata",
            "Penerjemahan nilai turunan menjadi kalimat",
            "Kasus biaya marginal dan laju pendinginan",
        ],
        "Tafsiran adalah jembatan antara hasil hitung dan pertanyaan pemakai. Nilai turunan tanpa satuan dan tanpa "
        "kalimat penjelas belum menjawab pertanyaan apa pun.",
        "Pertama tentukan satuan masukan dan keluaran, lalu bentuk satuan turunannya, kemudian susun kalimat dengan "
        "satuan itu, misalnya C′(x) dalam rupiah per unit.",
        "Contoh: bila C(x) menyatakan biaya dalam ribu rupiah untuk x unit, maka C′(50) = 8 berarti biaya unit ke-51 "
        "sekitar 8 ribu rupiah. Latihan: tafsirkan T′(10) = −2,5 pada suhu dalam °C dan waktu dalam menit.",
        "Pembahasan tidak membahas model ekonomi lanjutan; penerapan pada ekonomi dibahas pada Buku 05 Bab 16.",
        "Subbab ini memakai Bab 8 Subbab C dan menjadi kasus ketiga.",
        "Melaporkan angka turunan tanpa satuan, sehingga pembaca tidak mengetahui laju terhadap besaran apa.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §2.4 contoh penafsiran turunan.",
    ),
    s(
        "Kasus empat: melaporkan titik tak terturunkan dalam laporan",
        "Pembaca mampu menyusun laporan yang mencantumkan titik tak terturunkan secara eksplisit beserta alasannya.",
        [
            "Pencantuman titik khusus sebagai bagian hasil",
            "Alasan penggolongan: sudut, garis tegak, atau ketakkontinuan",
            "Kasus f(x) = |x² − 4|",
        ],
        "Laporan yang lengkap menyebut bukan hanya rumus turunan, tetapi juga titik tempat rumus itu tidak berlaku. "
        "Tanpa keterangan itu, pembaca dapat memakai rumus di luar daerah sahnya.",
        "Pertama cari titik yang mencurigakan, lalu golongkan alasannya, kemudian tuliskan rumus turunan per selang, "
        "misalnya |x² − 4| mempunyai dua titik sudut di x = ±2.",
        "Contoh: f(x) = |x² − 4| terturunkan di semua titik kecuali x = −2 dan x = 2, dengan f′ = 2x untuk |x| > 2 dan "
        "−2x untuk |x| < 2. Latihan: laporkan titik tak terturunkan g(x) = |x + 1|.",
        "Pembahasan tidak mengulang penggolongan lengkap titik tak terturunkan; hal itu sudah dibahas pada Bab 10 sampai "
        "Bab 12.",
        "Subbab ini memakai Bab 11 Subbab D dan Bab 12 Subbab C dan menjadi kasus keempat.",
        "Menuliskan satu rumus tunggal untuk fungsi bernilai mutlak tanpa menyebut titik tempat rumus itu gagal.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 laporan turunan fungsi sepotong.",
    ),
    s(
        "Kasus lima: memilih antara menurunkan langsung dan menyederhanakan",
        "Pembaca mampu membandingkan dua jalur penurunan pada satu fungsi, lalu memilih jalur yang lebih pendek disertai "
        "alasannya.",
        [
            "Perbandingan panjang pekerjaan dua jalur",
            "Penulisan alasan pemilihan jalur",
            "Kasus y = (x² − 1)/(x − 1) dan y = ln(x²/√x)",
        ],
        "Pemilihan jalur adalah keputusan yang dapat dipertanggungjawabkan. Laporan yang baik menyebut jalur yang "
        "dipakai beserta alasan singkat mengapa jalur itu lebih murah.",
        "Pertama perkirakan panjang kedua jalur, lalu pilih yang lebih pendek, kemudian tuliskan alasannya dalam satu "
        "kalimat, misalnya (x² − 1)/(x − 1) disederhanakan menjadi x + 1.",
        "Contoh: y = (x² − 1)/(x − 1) lebih singkat disederhanakan menjadi x + 1 dengan catatan x ≠ 1, sedangkan "
        "ln(x²/√x) disederhanakan menjadi 1,5 ln x. Latihan: pilih jalur untuk y = (x³ + x)/x.",
        "Pembahasan tidak membahas penyederhanaan yang mengubah domain secara mendalam; hal itu sudah dibahas pada Bab 16 "
        "Subbab E.",
        "Subbab ini memakai Bab 16 Subbab A sampai D dan menjadi kasus kelima.",
        "Memilih jalur yang lebih panjang tanpa alasan, lalu kehabisan waktu dan menambah peluang kesalahan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.8 keputusan strategi penurunan.",
    ),
    s(
        "Kasus enam: laporan akhir dan daftar periksa penyerahan",
        "Pembaca mampu menyusun laporan akhir penurunan fungsi yang memuat hasil, pemeriksaan, tafsiran, dan titik "
        "khusus, lalu memeriksanya dengan daftar periksa.",
        [
            "Enam butir daftar periksa penyerahan laporan",
            "Susunan laporan: fungsi, turunan, pemeriksaan, tafsiran, titik khusus",
            "Kasus laporan lengkap untuk y = x² ln(3x)",
        ],
        "Laporan akhir adalah bentuk jadi pekerjaan diferensiasi. Daftar periksa membuat penyerahan dapat diperiksa "
        "sebelum dikirim, bukan setelah kesalahannya ditemukan pembaca.",
        "Pertama tuliskan fungsinya, lalu turunannya, kemudian pemeriksaan dan tafsirannya, dan terakhir titik khusus, "
        "misalnya laporan x² ln(3x) memuat pemberitahuan domain x > 0.",
        "Contoh: laporan untuk y = x² ln(3x) memuat y′ = 2x ln(3x) + x, pemeriksaan pada x = 1, dan catatan domain x > 0. "
        "Latihan: susun laporan lengkap untuk y = x e^{−x}.",
        "Pembahasan tidak menetapkan format baku penulisan; susunan yang dianjurkan bersifat praktis dan dapat "
        "disesuaikan.",
        "Subbab ini menutup Bab 20 dan menutup Buku 04 secara keseluruhan.",
        "Menyerahkan laporan tanpa memeriksa daftar periksa, sehingga domain dan satuan sering tertinggal.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.11 pedoman penulisan "
        "jawaban turunan.",
    ),
    s(
        "Penutup: apa yang sudah dikuasai setelah Buku 04",
        "Pembaca mampu menilai kesiapan dirinya untuk buku lanjutan berdasarkan daftar kemampuan yang sudah dilatih.",
        [
            "Delapan kemampuan yang menjadi hasil belajar Buku 04",
            "Tanda kesiapan sebelum masuk Buku 05 sampai Buku 08",
            "Latihan mandiri sebagai penutup",
        ],
        "Bagian penutup menegaskan hasil belajar yang nyata. Pembaca yang dapat melakukan delapan hal berikut sudah siap "
        "memakai turunan pada buku lanjutan.",
        "Pertama periksa setiap kemampuan pada daftar, lalu tandai yang belum mantap, kemudian kerjakan latihan tambahan "
        "pada topik itu, misalnya menurunkan fungsi majemuk tanpa melihat contoh.",
        "Contoh: pembaca yang dapat menurunkan fungsi berlapis tiga, memeriksa hasilnya, dan menafsirkan satuannya sudah "
        "siap masuk ke Buku 05. Latihan: tandai satu topik yang perlu diulang dan kerjakan tiga soal tambahan.",
        "Pembahasan tidak memberi ujian akhir; penilaian dilakukan melalui latihan mandiri dan pemeriksaan diri sendiri.",
        "Subbab ini menutup Buku 04 dan menyerahkan pembaca ke Buku 05 sampai Buku 08.",
        "Merasa sudah menguasai seluruh isi karena pernah membacanya, padahal belum pernah menurunkan fungsi majemuk tanpa "
        "contoh.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), penutup bab pengantar turunan.",
    ),
)
