# -*- coding: utf-8 -*-
"""bab06_c17.py — Bab 17 Buku 06: Analisis Kualitatif dengan Bantuan Teknologi."""

from _umum import bab, s

BAB = bab(
    "Analisis Kualitatif dengan Bantuan Teknologi",
    "Bab ini menempatkan perangkat hitung dan penggambar grafik sebagai alat bantu, bukan sebagai "
    "penentu jawaban. Perangkat dipakai untuk mempercepat hitungan dan menampilkan kurva, sedangkan "
    "penetapan ciri tetap berasal dari limit dan turunan, sehingga hasilnya dapat diperiksa kembali "
    "tanpa perangkat.",
    s(
        "Peran perangkat hitung dalam analisis kualitatif",
        "Pembaca mampu menyebutkan pekerjaan yang boleh diserahkan kepada perangkat dan pekerjaan yang "
        "harus tetap dikerjakan sendiri, lalu menyusun urutan kerjanya.",
        [
            "Pekerjaan yang diserahkan: perhitungan nilai, penyelesaian persamaan, dan penggambaran kurva",
            "Pekerjaan yang tetap manual: penetapan domain, tanda turunan, dan pembacaan ciri",
            "Contoh urutan kerja pada f(x) = (x² + 1)/(x − 1)",
        ],
        "Perangkat hitung adalah program yang dapat menghitung nilai, menyelesaikan persamaan, dan "
        "menggambar kurva, misalnya lembar hitung atau kalkulator grafik. Perangkat itu tidak menetapkan "
        "ciri fungsi, melainkan hanya menyajikan bilangan dan gambar.",
        "Pertama tetapkan ciri secara manual, lalu pakai perangkat untuk menghitung nilai di titik "
        "penanda, kemudian bandingkan gambar perangkat dengan ciri yang sudah ditetapkan, misalnya "
        "f(x) = (x² + 1)/(x − 1) dihitung nilainya di x = −1, 0, 2, dan 3.",
        "Contoh: pada f(x) = (x² + 1)/(x − 1) ciri seperti asimtot x = 1 dan garis bantu y = x + 1 "
        "ditetapkan manual, sedangkan nilai di sepuluh titik dihitung perangkat. Latihan: susun urutan "
        "kerja itu untuk f(x) = x e^{−x}.",
        "Pembahasan tidak mengajarkan pemakaian satu perangkat tertentu; semua contoh ditulis dengan "
        "langkah yang sama sehingga dapat dikerjakan pada perangkat apa pun.",
        "Subbab ini merangkum Bab 1 Subbab A dan menjadi bahan Subbab B sampai E.",
        "Menyalin gambar perangkat tanpa menetapkan cirinya lebih dahulu, sehingga gambar yang jendelanya "
        "salah tidak pernah diperiksa.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1 peran perangkat "
        "hitung sebagai alat bantu, bukan pengganti analisis.",
    ),
    s(
        "Memeriksa ketepatan hasil perangkat",
        "Pembaca mampu memeriksa ketepatan hasil perangkat dengan membandingkannya terhadap hasil "
        "hitungan tangan dan terhadap ciri yang sudah ditetapkan.",
        [
            "Pemeriksaan nilai perangkat pada titik yang dapat dihitung tangan",
            "Pembacaan jumlah angka yang layak dipercaya dan pembulatannya",
            "Contoh pemeriksaan nilai e^{−2} dan ln 3",
        ],
        "Ketepatan hasil adalah banyaknya angka yang layak dipercaya pada bilangan yang disajikan "
        "perangkat. Pemeriksaannya dilakukan dengan membandingkan hasil perangkat terhadap hasil yang "
        "dapat dihitung tangan atau terhadap batas galat yang diketahui.",
        "Pertama hitung nilai pembanding secara manual, lalu bandingkan selisihnya dengan perkiraan "
        "galat, kemudian bulatkan hasil sesuai angka yang layak, misalnya e^{−2} ≈ 0,1353 dengan empat "
        "angka di belakang koma.",
        "Contoh: e^{−2} ≈ 0,135335 dan ln 3 ≈ 1,098612; hasil perangkat yang menyebut 0,1353 sudah "
        "memadai untuk sketsa, sedangkan 1,1 untuk ln 3 membulatkan terlalu kasar. Latihan: periksa "
        "ketepatan nilai √2 dan π/4 yang ditampilkan perangkat Anda.",
        "Pembahasan berbatas pada pemeriksaan sederhana; analisis galat yang rinci menjadi bahan Buku 05 "
        "Bab 17 dan tidak diulang.",
        "Subbab ini memakai pengertian galat Buku 05 Bab 17 dan menjadi bahan pemeriksaan gambar Subbab C.",
        "Menyalin semua angka yang ditampilkan perangkat, termasuk angka yang sebenarnya hanya derau "
        "pembulatan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 galat dan angka "
        "yang layak dipercaya.",
    ),
    s(
        "Memilih jendela gambar yang tepat",
        "Pembaca mampu memilih jendela gambar yang memperlihatkan seluruh ciri penting, lalu menjelaskan "
        "mengapa jendela yang salah menyembunyikan ciri itu.",
        [
            "Jendela yang menyembunyikan asimtot tegak karena terlalu sempit",
            "Jendela yang membuat kurva tampak lurus karena terlalu lebar",
            "Contoh pemilihan jendela untuk f(x) = (x² + 1)/(x − 1) dan f(x) = x³ − 3x",
        ],
        "Jendela gambar adalah selang nilai x dan y yang ditampilkan perangkat. Jendela yang terlalu "
        "sempit memotong cabang kurva, sedangkan yang terlalu lebar membuat ciri halus seperti titik "
        "belok lenyap.",
        "Pertama tetapkan ciri yang ingin diperlihatkan, lalu pilih jendela yang memuat semua ciri itu, "
        "kemudian periksa apakah bentuk halusnya masih terlihat, misalnya f(x) = x³ − 3x paling jelas "
        "pada jendela −3 sampai 3.",
        "Contoh: f(x) = (x² + 1)/(x − 1) memerlukan jendela yang memuat x = 1 dan garis y = x + 1, "
        "sedangkan f(x) = x³ − 3x memerlukan jendela −3 sampai 3 agar lengkuknya terlihat. Latihan: "
        "pilih jendela yang tepat untuk f(x) = ln x / x.",
        "Pembahasan tidak membahas penskalaan otomatis perangkat tertentu; contohnya ditulis sebagai "
        "kaidah pemilihan yang berlaku umum.",
        "Subbab ini memakai skala dekat titik terlarang Bab 5 Subbab E dan menjadi bahan Subbab D.",
        "Memakai jendela bawaan perangkat, sehingga asimtot tegak dan titik belok tidak pernah muncul "
        "pada gambar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), Bab 1 catatan pemilihan jendela "
        "gambar.",
    ),
    s(
        "Memperkirakan akar dan titik potong dengan bantuan perangkat",
        "Pembaca mampu memperkirakan akar persamaan dengan perangkat, lalu memastikan perkiraan itu "
        "dengan pemeriksaan tanda pada selang kecil.",
        [
            "Penyempitan selang sampai tanda berubah",
            "Pembacaan jumlah angka yang layak pada perkiraan akar",
            "Contoh perkiraan akar x³ − x − 1 = 0 di antara 1 dan 2",
        ],
        "Perkiraan akar adalah nilai yang membuat fungsi mendekati nol. Perangkat hanya menyempitkan "
        "selang, sedangkan kepastian bahwa akar berada di selang itu berasal dari perubahan tanda fungsi "
        "di kedua ujungnya.",
        "Pertama cari selang yang tandanya berubah, lalu sempitkan selang itu sampai lebar yang "
        "diinginkan, kemudian laporkan akar beserta selangnya, misalnya x³ − x − 1 = 0 berakar di antara "
        "1,3 dan 1,4.",
        "Contoh: x³ − x − 1 = 0 berakar sekitar 1,3247 karena f(1,3) ≈ −0,103 dan f(1,4) ≈ 0,344. "
        "Latihan: perkirakan akar x³ + x − 3 = 0 beserta selangnya.",
        "Pembahasan tidak membahas metode Newton atau sekan yang sudah dibahas pada Buku 05 Bab 17; di "
        "sini perangkat dipakai hanya untuk menyempitkan selang.",
        "Subbab ini memakai pemeriksaan tanda Bab 2 Subbab A dan menyiapkan pemeriksaan sketsa Subbab E.",
        "Melaporkan akar dengan enam angka di belakang koma padahal selang pemeriksaannya hanya selebar "
        "0,1.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §2.1 metode bagidua dan "
        "penyempitan selang akar.",
    ),
    s(
        "Memeriksa sketsa manual terhadap gambar perangkat",
        "Pembaca mampu membandingkan sketsa manual dengan gambar perangkat, lalu menjelaskan perbedaan "
        "yang muncul sebagai akibat skala atau sebagai kesalahan sketsa.",
        [
            "Perbedaan yang berasal dari skala tidak seragam",
            "Perbedaan yang berasal dari kesalahan tanda pada tabel",
            "Contoh pemeriksaan sketsa f(x) = x/(x² − 1)",
        ],
        "Pemeriksaan silang adalah kegiatan membandingkan dua hasil, yaitu sketsa manual dan gambar "
        "perangkat. Perbedaan yang muncul harus dijelaskan sumbernya, apakah skala, ketepatan, atau "
        "kesalahan tanda.",
        "Pertama susun daftar ciri pada kedua gambar, lalu cocokkan ciri itu satu per satu, kemudian "
        "jelaskan setiap perbedaan yang tersisa, misalnya bentuk yang tampak berbeda hanya karena sumbu "
        "y diperkecil.",
        "Contoh: pada f(x) = x/(x² − 1) sketsa manual dan gambar perangkat sama-sama menunjukkan asimtot "
        "x = ±1 dan y = 0, tetapi lengkungnya tampak berbeda karena skala sumbu berbeda. Latihan: "
        "bandingkan sketsa Anda untuk f(x) = (x² + 1)/(x − 1) dengan gambar perangkat.",
        "Pembahasan tidak menjanjikan kedua gambar selalu sama; tujuannya memastikan setiap perbedaan "
        "dapat dijelaskan, bukan menyamakan gambar.",
        "Subbab ini memakai sketsa Bab 14 Subbab D dan menutup rangkaian pemeriksaan Bab 17.",
        "Menganggap gambar perangkat selalu benar, sehingga kesalahan tanda pada tabel manual tidak "
        "pernah ditemukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 perbandingan sketsa manual "
        "dan gambar perangkat.",
    ),
    s(
        "Kasus batas: gambar perangkat yang menyesatkan",
        "Pembaca mampu menunjukkan tiga keadaan tempat gambar perangkat menyesatkan, yaitu skala tidak "
        "seragam, ciri yang lebih halus daripada piksel, dan derau hitungan di dekat titik terlarang.",
        [
            "Contoh skala y yang diperkecil sehingga sudut tajam tampak halus",
            "Contoh ciri di bawah resolusi gambar yang tidak muncul sama sekali",
            "Contoh nilai perangkat di dekat titik terlarang yang tampak sebagai garis sambung",
        ],
        "Gambar menyesatkan adalah gambar yang secara visual memberi kesan berbeda dari sifat fungsi yang "
        "sebenarnya. Penyebabnya tiga, yaitu skala tidak seragam, resolusi gambar yang terbatas, dan "
        "pembulatan hitungan di dekat titik terlarang.",
        "Pertama periksa perbandingan skala kedua sumbu, lalu periksa apakah ciri yang dicari lebih kecil "
        "daripada jarak antar-titik gambar, kemudian periksa nilai di dekat titik terlarang, misalnya "
        "|x| yang tampak halus pada skala y yang sangat kecil.",
        "Contoh: f(x) = |x| tampak halus bila sumbu y diperkecil sepuluh kali, dan f(x) = 1/(x − 1) "
        "tampak tersambung di x = 1 bila perangkat menyambung titik yang berjarak sangat kecil. Latihan: "
        "cari satu contoh gambar menyesatkan pada perangkat yang Anda pakai.",
        "Pembahasan berhenti pada tiga penyebab itu; teori galat pembulatan yang rinci menjadi bahan "
        "Buku 05 Bab 17 dan tidak diulang.",
        "Subbab ini menutup Bab 17 dengan pesan yang sama seperti Bab 1 Subbab A, yaitu gambar bukan "
        "bukti.",
        "Menyimpulkan fungsi kontinu di titik terlarang karena gambar perangkat tampak tersambung di "
        "sana.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 catatan ketelitian "
        "hitungan dan penyajian gambar.",
    ),
)
