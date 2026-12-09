# -*- coding: utf-8 -*-
"""bab15_c19.py — Bab 19 Buku 15: Tinjauan Terpadu Geometri Ruang."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 tinjauan koordinat."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 tinjauan permukaan."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 tinjauan bidang."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 tinjauan domain dan permukaan level."
S_05 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 tinjauan terpadu."

BAB = bab(
    "Tinjauan Terpadu Geometri Ruang",
    "Bab ini menyatukan seluruh alat bab sebelumnya dalam satu urutan kerja: membaca titik, mengenali permukaan, "
    "menghitung jarak, lalu memeriksa hasil. Tekanannya adalah pemilihan alat yang tepat, bukan penambahan rumus baru.",
    "Tanpa rumus baru pada bab ini; seluruh perhitungan memakai rumus yang sudah dibangun pada Bab 1 sampai Bab 18.",
    s(
        "Urutan kerja membaca soal geometri ruang",
        "Pembaca mampu memilih urutan kerja yang tepat untuk soal geometri ruang, lalu menyebutkan alat yang dipakai "
        "pada tiap langkah.",
        [
            "Langkah mengenali objek soal",
            "Langkah memilih rumus yang sesuai",
            "Langkah memeriksa hasil",
        ],
        "Urutan kerja geometri ruang selalu sama: kenali objeknya, pilih rumus yang sesuai, hitung, lalu periksa. Urutan "
        "itu mencegah pemakaian rumus jarak pada soal permukaan atau sebaliknya.",
        "Pertama tentukan apakah soal berbicara tentang titik, permukaan, atau daerah, lalu pilih alat yang sesuai, "
        "kemudian periksa hasilnya, misalnya soal jarak memakai rumus jarak Bab 3 atau Bab 14.",
        "Contoh: soal jarak titik ke bidang memakai rumus Bab 14, sedangkan soal jenis permukaan memakai klasifikasi "
        "Bab 10. Latihan: sebutkan alat yang dipakai menentukan jari-jari potong bola.",
        "Pembahasan tidak menambah rumus baru; seluruh langkah memakai hasil bab sebelumnya.",
        "Subbab ini merangkum Bab 1 sampai Bab 18.",
        "Memilih rumus jarak ruang untuk soal jarak titik ke bidang, sehingga hasilnya terlalu besar.",
        S_01,
    ),
    s(
        "Membaca satu soal dari tiga sudut",
        "Pembaca mampu membaca satu soal permukaan dari tiga sudut, yaitu persamaan, penampang, dan daerah, lalu "
        "menyatukan hasilnya.",
        [
            "Sudut persamaan: jenis dan bentuk baku",
            "Sudut penampang: bentuk potongan pada tiap arah",
            "Sudut daerah: bagian ruang yang memenuhi",
        ],
        "Satu permukaan dapat dibaca dari persamaannya, dari penampangnya, dan dari daerah yang dibatasinya. Ketiga "
        "sudut itu saling memeriksa dan bersama-sama memberi gambaran lengkap.",
        "Pertama baca persamaannya, lalu potong pada dua arah, kemudian tentukan daerah yang dibatasinya, misalnya "
        "z = x² + y² adalah paraboloid yang membatasi daerah z ≥ x² + y².",
        "Contoh: z = x² + y² adalah paraboloid elips dengan penampang lingkaran dan membatasi daerah z ≥ x² + y². "
        "Latihan: baca x² + y² = 9 dari ketiga sudut itu.",
        "Pembahasan tidak membahas permukaan yang tidak dapat ditulis sebagai z = f(x, y); bentuk itu dibaca dari "
        "penampangnya.",
        "Subbab ini memakai Bab 5, Bab 6, dan Bab 16.",
        "Membaca persamaan saja lalu melaporkan jenis permukaan tanpa memeriksa penampangnya.",
        S_02,
    ),
    s(
        "Menyusun rencana penyelesaian bertahap",
        "Pembaca mampu menyusun rencana penyelesaian bertahap untuk soal gabungan, lalu menandai langkah yang menjadi "
        "pemeriksa.",
        [
            "Pemecahan soal menjadi dua atau tiga langkah",
            "Penandaan langkah pemeriksa",
            "Contoh soal jarak titik ke bidang melalui dua titik",
        ],
        "Soal gabungan dipecah menjadi dua atau tiga langkah kecil, dan satu langkah ditandai sebagai pemeriksa. Rencana "
        "bertahap membuat kekeliruan mudah dilacak.",
        "Pertama pecah soal menjadi langkah, lalu kerjakan berurutan, kemudian periksa dengan langkah yang ditandai, "
        "misalnya soal jarak dipecah menjadi penentuan bidang lalu penerapan rumus jarak.",
        "Contoh: soal jarak titik ke bidang yang dibentuk tiga titik dipecah menjadi penentuan bidang (Bab 13) dan "
        "penerapan rumus jarak (Bab 14). Latihan: susun rencana untuk soal jari-jari lingkaran potong bola.",
        "Pembahasan tidak membahas soal dengan lebih dari empat langkah; soal panjang seperti itu dipecah menjadi "
        "beberapa soal kecil.",
        "Subbab ini memakai Bab 13 dan Bab 14.",
        "Mengerjakan seluruh soal dalam satu langkah besar, sehingga kekeliruan di tengah sukar dilacak.",
        S_03,
    ),
    s(
        "Memeriksa kesesuaian satuan dan bentuk jawaban",
        "Pembaca mampu memeriksa kesesuaian satuan dan bentuk jawaban, lalu memilih bentuk akhir yang paling sesuai.",
        [
            "Satuan panjang untuk jarak dan jari-jari",
            "Satuan luas untuk luas penampang",
            "Bentuk akar atau pecahan sebagai jawaban akhir",
        ],
        "Setiap besaran memiliki satuan yang sesuai: jarak dan jari-jari bersatuan panjang, luas bersatuan panjang "
        "kuadrat. Bentuk akhir dipilih yang paling ringkas, yaitu akar atau pecahan sederhana.",
        "Pertama tentukan besaran yang ditanyakan, lalu periksa satuannya, kemudian pilih bentuk akhirnya, misalnya "
        "jarak √29 tetap ditulis sebagai akar.",
        "Contoh: jari-jari potong 4 bersatuan panjang, sedangkan luas potong 16π bersatuan panjang kuadrat. Latihan: "
        "tentukan satuan hasil jarak titik ke bidang dan hasil luas penampang.",
        "Pembahasan tidak membahas konversi satuan; seluruh besaran dianggap memakai satuan yang sama.",
        "Subbab ini memakai Bab 8 dan Bab 15.",
        "Melaporkan luas dengan satuan panjang karena rumus luas dihafal tanpa satuannya.",
        S_04,
    ),
    s(
        "Meninjau kembali hasil yang mencurigakan",
        "Pembaca mampu menandai hasil yang mencurigakan, lalu menelusuri penyebabnya dengan pemeriksaan berurutan.",
        [
            "Ciri hasil mencurigakan: tanda, besar, atau bentuk",
            "Penelusuran dari langkah terakhir ke langkah pertama",
            "Contoh jarak negatif dan jari-jari nol",
        ],
        "Hasil yang mencurigakan memiliki ciri yang mudah dikenali: tanda negatif pada besaran tak negatif, besar yang "
        "jauh dari taksiran, atau bentuk yang tidak sederhana. Penelusuran dilakukan dari langkah terakhir ke belakang.",
        "Pertama tandai ciri yang mencurigakan, lalu periksa langkah terakhir, kemudian mundur ke langkah sebelumnya, "
        "misalnya jarak negatif menandakan nilai mutlak yang terlupa.",
        "Contoh: jarak −1 pada bidang menandakan nilai mutlak yang terlewat, sedangkan jari-jari potong 0 menandakan "
        "bidang singgung. Latihan: telusuri penyebab luas potong yang lebih besar daripada 25π pada bola berjari-jari 5.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak pada subbab ini; pemeriksaan dikerjakan dengan "
        "tangan lebih dahulu.",
        "Subbab ini memakai Bab 18 dan menutup rangkaian tinjauan.",
        "Menerima hasil mencurigakan karena sudah ditulis rapi, tanpa menelusuri penyebabnya.",
        S_05,
    ),
)
