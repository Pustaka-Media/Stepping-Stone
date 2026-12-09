# -*- coding: utf-8 -*-
"""bab21_c12.py — Bab 12 Buku 21: Orientasi Permukaan dan Pilihan Normal."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 orientasi permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 orientasi permukaan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Oriented Surfaces*."

BAB = bab(
    "Orientasi Permukaan dan Pilihan Normal",
    "Bab ini membahas kebalikan dua sisi permukaan dan keharusan memilih normal yang konsisten.",
    "Tanpa fluks dan tanpa teorema divergensi; keduanya menjadi milik Buku 27 dan Buku 28.",
    s(
        "Dua sisi permukaan dan normal satuan",
        "Pembaca mampu menyebutkan dua sisi permukaan, lalu memilih normal satuan pada salah satunya.",
        [
            "Pasangan normal yang berlawanan",
            "Normal satuan sebagai pembagi panjangnya",
            "Contoh bidang datar",
        ],
        "Setiap permukaan berorientasi memiliki dua sisi dengan normal satuan yang berlawanan arah. Pemilihan salah satu normal "
        "menentukan orientasi yang dipakai.",
        "Pertama hitung vektor normalnya, lalu bagi dengan panjangnya, kemudian pilih arahnya, misalnya bidang datar.",
        "Contoh: bidang z = 2x + 3y memiliki normal satuan ±(−2, −3, 1)/√14. Latihan: tuliskan kedua normal satuan bidang "
        "z = x − y.",
        "Pembahasan tidak membahas permukaan yang hanya memiliki satu sisi seperti pita Möbius; bentuk itu disebut sebagai "
        "catatan.",
        "Subbab ini memakai normal permukaan Bab 8 dan vektor satuan Buku 15 Bab 4.",
        "Memakai vektor normal tanpa membaginya dengan panjangnya, sehingga orientasinya tidak satuan.",
        S1,
    ),
    s(
        "Normal luar pada permukaan tertutup",
        "Pembaca mampu memilih normal luar pada permukaan tertutup, lalu menjelaskan tanda hasilnya.",
        [
            "Normal luar sebagai arah menjauhi isi",
            "Tanda hasil integral yang bergantung orientasi",
            "Contoh bola berjari-jari 2",
        ],
        "Pada permukaan tertutup, normal luar mengarah menjauhi bagian dalamnya. Pada bola berpusat di titik asal, normal luar "
        "sejajar vektor posisinya.",
        "Pertama tentukan bagian dalamnya, lalu pilih arah menjauhinya, kemudian periksa tandanya, misalnya bola berjari-jari 2.",
        "Contoh: bola berjari-jari 2 memiliki normal luar sejajar (x, y, z). Latihan: tentukan normal luar tabung pada sisi "
        "lengkungnya.",
        "Pembahasan tidak membahas permukaan tertutup dengan beberapa bagian terpisah; tiap bagian dipilih normalnya sendiri.",
        "Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8.",
        "Memilih normal ke dalam pada sebagian permukaan, sehingga tandanya tidak konsisten.",
        S2,
    ),
    s(
        "Penulisan arah normal melalui tanda",
        "Pembaca mampu menuliskan tanda arah normal, lalu menjelaskan pengaruhnya pada notasi integralnya.",
        [
            "Tanda plus dan minus pada normal",
            "Notasi permukaan berorientasi",
            "Contoh bidang dengan dua arah",
        ],
        "Arah normal dituliskan sebagai tanda pada notasi permukaannya. Perbedaan tanda itu memisahkan dua orientasi yang "
        "mungkin pada permukaan yang sama.",
        "Pertama pilih arah normalnya, lalu tuliskan tandanya pada notasi, kemudian hitung integralnya, misalnya bidang dengan "
        "dua arah.",
        "Contoh: bidang z = x + y dapat ditulis dengan normal ke atas atau ke bawah, masing-masing dengan tanda berbeda. Latihan: "
        "tuliskan kedua notasi itu untuk bidang z = 2y.",
        "Pembahasan tidak membahas aturan tanda khusus untuk permukaan berpotongan; bentuk itu dibahas pada buku berikutnya.",
        "Subbab ini memakai Subbab A dan notasi permukaan Bab 11.",
        "Menuliskan notasi tanpa tanda, sehingga orientasi yang dipakai tidak jelas.",
        S3,
    ),
    s(
        "Konsistensi normal pada seluruh permukaan",
        "Pembaca mampu memeriksa konsistensi normal, lalu menemukan bagian yang arahnya terbalik.",
        [
            "Pemeriksaan arah pada tiap bagian",
            "Bagian yang terbalik pada parameterisasi",
            "Contoh silinder dengan tutup",
        ],
        "Normal harus konsisten pada seluruh permukaan, termasuk pada bagian yang parameternya berbeda. Bagian yang arahnya "
        "terbalik dikenali dari tanda hasil kali silangnya.",
        "Pertama periksa arah tiap bagiannya, lalu bandingkan dengan bagian lain, kemudian betulkan tanda yang terbalik, misalnya "
        "silinder dengan tutup.",
        "Contoh: silinder dengan tutup atas memiliki normal mendatar pada selimut dan tegak pada tutupnya. Latihan: periksa "
        "konsistensi normal pada tabung dengan dua tutup.",
        "Pembahasan tidak membahas penyesuaian tanda pada permukaan yang terpotong; bentuk itu diperiksa bagian demi bagian.",
        "Subbab ini memakai Subbab B dan C serta parameterisasi silinder Buku 20 Bab 5.",
        "Menggabungkan dua bagian tanpa memeriksa arah normalnya, sehingga hasilnya tidak konsisten.",
        S1,
    ),
    s(
        "Pengaruh orientasi pada integral skalar dan vektor",
        "Pembaca mampu membedakan pengaruh orientasi pada dua jenis integral, lalu menjelaskan alasannya.",
        [
            "Integral skalar yang tidak terpengaruh",
            "Integral medan vektor yang berubah tanda",
            "Contoh luas dan fluks",
        ],
        "Integral skalar memakai panjang hasil kali silang sehingga tidak terpengaruh orientasi. Integral medan vektor memakai "
        "normal berarah sehingga tandanya berubah bila orientasinya dibalik.",
        "Pertama tentukan jenis integralnya, lalu periksa ketergantungan orientasinya, kemudian simpulkan pengaruhnya, misalnya "
        "luas dan fluks.",
        "Contoh: luas bola tidak berubah bila orientasinya dibalik, sedangkan fluksnya berubah tanda. Latihan: tentukan pengaruh "
        "orientasi pada massa selimut.",
        "Pembahasan tidak membahas integral medan vektor secara rinci; pembahasannya ada pada Buku 27.",
        "Subbab ini memakai Subbab A sampai D dan orientasi kurva Bab 5.",
        "Membalik tanda luas karena mengira orientasi memengaruhi integral skalar.",
        S2,
    ),
    s(
        "Kasus batas: permukaan yang tidak dapat diorientasikan",
        "Pembaca mampu mengenali permukaan yang tidak dapat diorientasikan, lalu menjelaskan akibatnya.",
        [
            "Pita yang berpilin sebelum bertemu",
            "Normal yang tidak dapat konsisten",
            "Contoh pita Möbius",
        ],
        "Sebagian permukaan tidak dapat diberi normal yang konsisten pada seluruh permukaannya. Pada permukaan seperti itu "
        "integral berorientasi tidak terdefinisi.",
        "Pertama telusuri normalnya sepanjang permukaan, lalu periksa apakah arahnya kembali terbalik, kemudian simpulkan "
        "orientasinya, misalnya pita Möbius.",
        "Contoh: pita Möbius tidak dapat diorientasikan sehingga integral berorientasi tidak didefinisikan di atasnya. Latihan: "
        "periksa orientasi pita yang dipilin dua kali.",
        "Pembahasan tidak membahas pembuktian ketidakorientasian; pernyataannya dipakai sebagai pengenalan.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian orientasi permukaan.",
        "Menganggap semua permukaan dapat diorientasikan, sehingga muncul normal yang berlompatan.",
        S3,
    ),
)
