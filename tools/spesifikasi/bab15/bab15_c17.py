# -*- coding: utf-8 -*-
"""bab15_c17.py — Bab 17 Buku 15: Membaca Permukaan dari Persamaan dan Tampilan Teknologi."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 pemeriksaan dengan "
S_01 += "perangkat lunak grafik."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 tabel nilai sebagai pemeriksa."
S_03 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 pemeriksaan hasil gambar."
S_04 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 batas perangkat lunak."
S_05 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 urutan pemeriksaan hasil."

BAB = bab(
    "Membaca Permukaan dari Persamaan dan Tampilan Teknologi",
    "Bab ini menempatkan perangkat lunak grafik sebagai alat pemeriksa, bukan sebagai pengganti alasan. Hasil hitung "
    "tangan diperiksa dengan tabel nilai dan gambar, lalu kekeliruan dilacak dari selisihnya.",
    "Tanpa pembahasan perintah khusus satu merek perangkat lunak; seluruh pemeriksaan dijelaskan sebagai langkah umum "
    "yang dapat dikerjakan alat mana pun.",
    s(
        "Perangkat lunak sebagai pemeriksa, bukan pengganti alasan",
        "Pembaca mampu menempatkan perangkat lunak grafik sebagai pemeriksa hasil hitung tangan, lalu menyebutkan "
        "batas pemakaiannya.",
        [
            "Hasil hitung tangan sebagai jawaban utama",
            "Gambar perangkat lunak sebagai pembanding",
            "Contoh pemeriksaan jari-jari potong bola",
        ],
        "Perangkat lunak grafik dipakai memeriksa hasil yang sudah dihitung tangan. Gambar yang tidak sesuai menandakan "
        "kekeliruan hitung atau salah membaca rumus, bukan hasil baru yang menggantikan hitungan.",
        "Pertama hitung jawaban tangan, lalu bandingkan dengan gambar atau nilai dari perangkat lunak, kemudian telusuri "
        "selisihnya, misalnya jari-jari potong 3 yang tergambar 5 menandakan salah jarak pusat.",
        "Contoh: jari-jari potong bola berjari-jari 5 oleh bidang berjarak 4 dari pusat adalah 3, dan gambar perangkat "
        "lunak harus menunjukkan lingkaran berjari-jari 3. Latihan: periksa hasil jari-jari potong pada bidang berjarak "
        "3 dari pusat.",
        "Pembahasan tidak membahas pemilihan skala gambar; skala yang tidak seragam dapat membuat bentuk tampak berbeda.",
        "Subbab ini memakai seluruh pemeriksaan bab sebelumnya.",
        "Menerima gambar perangkat lunak sebagai bukti jawaban tanpa memeriksa alasan hitungnya.",
        S_01,
    ),
    s(
        "Tabel nilai sebagai pemeriksa cepat",
        "Pembaca mampu menyusun tabel nilai sebagai pemeriksa hasil, lalu menentukan baris yang tidak sesuai.",
        [
            "Tabel pasangan masukan dan keluaran",
            "Pembandingan dengan hasil hitung tangan",
            "Contoh f(x, y) = x² + y² pada tiga pasangan",
        ],
        "Tabel nilai memuat beberapa pasangan masukan beserta keluarannya. Baris yang tidak sesuai dengan hasil hitung "
        "tangan menandakan kekeliruan pada salah satu perhitungan.",
        "Pertama susun beberapa pasangan masukan, lalu hitung keluarannya dengan tangan, kemudian bandingkan dengan "
        "keluaran perangkat lunak, misalnya (1, 2) memberi 5.",
        "Contoh: f(x, y) = x² + y² memberi 0, 1, dan 5 pada (0, 0), (1, 0), dan (1, 2). Latihan: susun tabel empat baris "
        "untuk f(x, y) = x + 2y.",
        "Pembahasan tidak memakai tabel besar; empat sampai lima baris sudah cukup untuk memeriksa satu rumus.",
        "Subbab ini memakai Subbab A dan tabel nilai Buku 01 Bab 11.",
        "Memilih pasangan masukan yang semuanya bernilai nol, sehingga kekeliruan pada suku lain tidak terlihat.",
        S_02,
    ),
    s(
        "Memeriksa gambar permukaan dengan penampang",
        "Pembaca mampu memeriksa gambar permukaan dengan membandingkan penampangnya terhadap hasil hitung tangan.",
        [
            "Penampang pada gambar sebagai pembanding",
            "Bentuk potongan yang seharusnya muncul",
            "Contoh z = x² + y² yang dipotong z = 4",
        ],
        "Gambar permukaan diperiksa dengan memotongnya pada satu ketinggian dan membandingkan bentuk potongannya "
        "terhadap hasil hitung. Potongan yang tidak sesuai menandakan salah rumus atau salah skala.",
        "Pertama tentukan bentuk potongan yang seharusnya, lalu bandingkan dengan potongan pada gambar, kemudian "
        "telusuri selisihnya, misalnya potongan z = 4 seharusnya lingkaran berjari-jari 2.",
        "Contoh: permukaan z = x² + y² pada z = 4 seharusnya memberi lingkaran berjari-jari 2, sehingga gambar dengan "
        "potongan berjari-jari 4 menandakan sumbu yang salah. Latihan: tentukan potongan yang seharusnya muncul pada "
        "z = 4 untuk z = 9 − x² − y².",
        "Pembahasan tidak membahas gambar tiga dimensi yang diputar; pembacaan gambar selalu dibantu potongan datar.",
        "Subbab ini memakai Subbab A dan penampang potong Bab 6.",
        "Membandingkan gambar secara keseluruhan tanpa memotong, sehingga kemiripan bentuk menutupi kekeliruan rumus.",
        S_03,
    ),
    s(
        "Batas perangkat lunak: daerah di luar jendela gambar",
        "Pembaca mampu mengenali batas jendela gambar perangkat lunak, lalu menjelaskan mengapa sebagian permukaan tidak "
        "tampak.",
        [
            "Jendela gambar yang terbatas",
            "Permukaan yang tampak terpotong di tepi jendela",
            "Contoh z = x² + y² di luar jendela 0 ≤ z ≤ 4",
        ],
        "Perangkat lunak menggambar permukaan hanya dalam jendela yang ditetapkan. Permukaan yang keluar dari jendela "
        "itu tampak terpotong, dan pemotongan itu bukan sifat permukaannya.",
        "Pertama periksa batas jendela gambarnya, lalu bandingkan dengan jangkauan nilai fungsi, kemudian perlebar "
        "jendela bila perlu, misalnya z = x² + y² tampak datar di luar jendela 0 ≤ z ≤ 4.",
        "Contoh: z = x² + y² tampak terpotong pada jendela 0 ≤ z ≤ 4 padahal permukaannya naik tanpa batas. Latihan: "
        "sebutkan jendela gambar yang cukup untuk menampilkan z = x² + y² sampai z = 16.",
        "Pembahasan tidak membahas pengaturan resolusi gambar; seluruh pemeriksaan memakai jendela yang cukup lebar.",
        "Subbab ini memakai Subbab A dan C serta permukaan Bab 5.",
        "Menyimpulkan permukaan berhenti naik karena gambarnya terpotong di tepi jendela.",
        S_04,
    ),
    s(
        "Urutan pemeriksaan hasil yang tetap",
        "Pembaca mampu menjalankan urutan pemeriksaan hasil yang tetap, lalu mencatat langkah yang menemukan kekeliruan.",
        [
            "Urutan: hitung tangan, taksiran, tabel, lalu gambar",
            "Pencatatan langkah yang menemukan kekeliruan",
            "Contoh pemeriksaan jarak titik ke bidang",
        ],
        "Pemeriksaan hasil mengikuti urutan tetap: hitung tangan, taksiran kasar, tabel nilai, lalu gambar. Urutan itu "
        "membuat kekeliruan ditemukan pada langkah paling murah lebih dahulu.",
        "Pertama periksa hasil hitung tangan, lalu bandingkan dengan taksiran, kemudian lanjutkan ke tabel dan gambar "
        "hanya bila dua langkah pertama sudah sesuai, misalnya jarak 1 pada bidang berskala 3 masih wajar.",
        "Contoh: jarak (1, 2, 3) ke 2x + 2y + z = 6 adalah 1, dan taksiran kasar 6/3 = 2 menunjukkan bahwa hasil 1 masih "
        "wajar. Latihan: periksa hasil jarak titik asal ke x + 2y + 2z = 9 dengan urutan yang sama.",
        "Pembahasan tidak membahas penggunaan perangkat lunak untuk menghitung jawaban dari nol; alat dipakai setelah "
        "jawaban tangan tersedia.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Melompat langsung ke gambar tanpa memeriksa taksiran, sehingga kekeliruan besar tidak terdeteksi.",
        S_05,
    ),
)
