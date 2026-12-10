# -*- coding: utf-8 -*-
"""bab07_c13.py — Bab 13 Buku 07: Aplikasi Turunan Invers dalam Persamaan Transenden."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Turunan Invers dalam Persamaan Transenden",
    "Bab ini memakai turunan invers untuk menganalisis persamaan yang memuat logaritma, arktangen, dan "
    "eksponen. Bentuk persamaan semacam itu jarang dapat diselesaikan secara eksplisit, sehingga yang "
    "ditetapkan adalah keberadaan jawaban, letaknya, dan kemiringan kurva di titik jawabannya.",
    s(
        "Menetapkan keberadaan jawaban melalui kemonotonan",
        "Pembaca mampu memutuskan bahwa sebuah persamaan transenden mempunyai tepat satu jawaban dengan "
        "memeriksa kemonotonan dan nilai di kedua ujung selang.",
        [
            "Pemeriksaan tanda fungsi di kedua ujung selang",
            "Kemonotonan sebagai jaminan ketunggalan jawaban",
            "Contoh persamaan x = e^{−x} yang mempunyai satu jawaban",
        ],
        "Keberadaan jawaban ditetapkan oleh perubahan tanda fungsi pada sebuah selang, sedangkan "
        "ketunggalannya ditetapkan oleh kemonotonan fungsi pada selang itu.",
        "Pertama susun fungsi selisih kedua ruas, lalu periksa tandanya di kedua ujung selang, kemudian "
        "periksa turunannya untuk memastikan kemonotonan, misalnya f(x) = x − e^{−x} berubah tanda dari "
        "negatif ke positif pada [0, 1] dan naik tegas.",
        "Contoh: x = e^{−x} mempunyai tepat satu jawaban sekitar 0,5671 karena f(x) = x − e^{−x} naik tegas "
        "dengan f(0) = −1 dan f(1) ≈ 0,632. Latihan: tunjukkan x = cos x mempunyai satu jawaban di [0, 1].",
        "Pembahasan tidak membahas metode penghitungan jawaban secara rinci; metode Newton dan sekan sudah "
        "dibahas pada Buku 05 Bab 17 dan tidak diulang.",
        "Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan jawaban tunggal hanya dari perubahan tanda, tanpa memeriksa kemonotonan yang menjamin "
        "ketunggalannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 keberadaan "
        "dan ketunggalan jawaban persamaan transenden.",
    ),
    s(
        "Kemiringan kurva invers di titik jawaban",
        "Pembaca mampu menentukan kemiringan kurva invers di titik jawaban sebuah persamaan transenden dengan "
        "memakai rumus turunan invers.",
        [
            "Penerapan rumus 1/f′(g(x)) pada titik jawaban",
            "Pembacaan kemiringan sebagai laju perubahan di sekitar jawaban",
            "Contoh kemiringan invers e^x di titik x = 1",
        ],
        "Kemiringan kurva invers di titik jawaban adalah kebalikan kemiringan fungsi asal di titik "
        "pasangannya. Nilainya menunjukkan seberapa cepat perubahan kecil pada keluaran menggeser jawaban.",
        "Pertama tentukan titik jawaban pada fungsi asal, lalu hitung turunan fungsi asal di titik itu, "
        "kemudian ambil kebalikannya, misalnya invers e^x mempunyai kemiringan 1/e^y = 1/x di titik x.",
        "Contoh: invers e^x, yaitu ln x, berkemiringan 1 di x = 1 karena e^x berkemiringan e di titik "
        "pasangannya; invers arctan berkemiringan 1 + x² di titik x. Latihan: tentukan kemiringan invers "
        "fungsi x + e^x di titik jawaban x = 0.",
        "Pembahasan hanya memakai rumus invers yang sudah dibuktikan pada Bab 9; penurunan ulang rumus tidak "
        "dilakukan.",
        "Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi bahan tafsiran pada Subbab C.",
        "Mengambil kemiringan fungsi asal tanpa membalikkannya, sehingga laju perubahannya terbalik arah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan kurva invers.",
    ),
    s(
        "Menyelesaikan persamaan melalui fungsi invers",
        "Pembaca mampu menyelesaikan persamaan transenden dengan menerapkan fungsi invers pada kedua ruas, "
        "lalu memeriksa kesahihan jawabannya terhadap domain.",
        [
            "Penerapan ln pada kedua ruas persamaan eksponensial",
            "Penerapan arctan pada persamaan yang memuat tangen",
            "Contoh 2^{x} = 5 dan tan x = 3 dengan x di cabang utama",
        ],
        "Penyelesaian melalui invers adalah cara mengubah persamaan transenden menjadi bentuk aljabar dengan "
        "menerapkan fungsi invers pada kedua ruas. Cara ini hanya sah bila jawabannya berada di dalam selang "
        "cabang utama.",
        "Pertama isolasi bentuk transendennya, lalu terapkan invers yang sesuai pada kedua ruas, kemudian "
        "periksa jawabannya, misalnya 2^x = 5 memberi x = ln 5/ln 2 ≈ 2,3219.",
        "Contoh: 2^x = 5 memberi x ≈ 2,3219, dan tan x = 3 pada cabang utama memberi x = arctan 3 ≈ 1,2490. "
        "Latihan: selesaikan e^{2x} = 7 dan arcsin x = 0,3.",
        "Pembahasan tidak membahas penyelesaian yang menuntut lebih dari satu cabang; jawaban pada cabang "
        "lain ditulis dengan menambahkan kelipatan periode dan tidak dirinci di sini.",
        "Subbab ini memakai cabang utama Bab 8 dan menjadi bahan pemeriksaan Subbab D.",
        "Menerapkan invers tanpa memeriksa cabang, sehingga jawaban yang diperoleh berada di luar selang yang "
        "diminta.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.4 penyelesaian persamaan transenden "
        "melalui invers.",
    ),
    s(
        "Menaksir jawaban dan memeriksa ketelitiannya",
        "Pembaca mampu menaksir jawaban persamaan transenden melalui beberapa langkah pendekatan, lalu "
        "melaporkan ketelitian taksirannya.",
        [
            "Penyempitan selang melalui beberapa nilai uji",
            "Pelaporan jawaban beserta lebar selang pemeriksanya",
            "Contoh penaksiran jawaban x = cos x di [0, 1]",
        ],
        "Taksiran jawaban adalah nilai pendekatan yang diperoleh dengan menyempitkan selang. Ketelitiannya "
        "dinyatakan oleh lebar selang terakhir, bukan oleh banyaknya angka yang ditulis.",
        "Pertama pilih dua nilai yang tandanya berbeda, lalu sempitkan selang secara bertahap, kemudian "
        "laporkan jawaban beserta selangnya, misalnya x = cos x berjawaban di antara 0,73 dan 0,74.",
        "Contoh: x = cos x memberi f(0,73) ≈ 0,0156 dan f(0,74) ≈ −0,0009 sehingga jawabannya sekitar "
        "0,7391 ± 0,0001. Latihan: taksir jawaban x = e^{−x} sampai lebar selang 0,01.",
        "Pembahasan hanya memakai penyempitan selang sederhana; penerapan metode Newton untuk ketelitian "
        "tinggi sudah dibahas pada Buku 05 Bab 17.",
        "Subbab ini memakai pemeriksaan tanda Subbab A dan menjadi bahan verifikasi Bab 21.",
        "Melaporkan jawaban dengan banyak angka tanpa menyebut lebar selang, sehingga ketelitiannya tidak "
        "dapat diperiksa.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §2.1 penyempitan selang dan "
        "pelaporan ketelitian.",
    ),
    s(
        "Kasus batas: persamaan dengan lebih dari satu jawaban",
        "Pembaca mampu menunjukkan persamaan transenden yang mempunyai lebih dari satu jawaban, lalu "
        "menjelaskan mengapa kemonotonan tidak lagi menjamin ketunggalan.",
        [
            "Contoh persamaan yang memotong dua kali karena fungsinya tidak monoton",
            "Penetapan jumlah jawaban melalui pemeriksaan tanda pada beberapa selang",
            "Contoh e^{−x} = x² yang mempunyai dua jawaban positif",
        ],
        "Persamaan dengan lebih dari satu jawaban terjadi ketika fungsi selisihnya tidak monoton pada selang "
        "yang diperiksa. Pada keadaan itu setiap selang perubahan tanda harus diperiksa terpisah.",
        "Pertama periksa kemonotonan fungsi selisih, lalu bila tidak monoton pecah selang pada titik "
        "stasionernya, kemudian periksa tanda di setiap penggal, misalnya e^{−x} = x² mempunyai dua jawaban "
        "positif.",
        "Contoh: e^{−x} = x² berjawaban sekitar 0,7035 dan tidak berjawaban negatif karena kedua ruas "
        "bertanda berbeda di sana. Latihan: tentukan jumlah jawaban ln x = x/4.",
        "Pembahasan berhenti pada penetapan jumlah jawaban; penghitungan setiap jawaban sampai ketelitian "
        "tinggi memakai alat bantu dan diserahkan ke Bab 21.",
        "Subbab ini menutup Bab 13 dan menyiapkan aplikasi pada Bab 14.",
        "Menyimpulkan hanya ada satu jawaban karena grafiknya tampak memotong sekali pada jendela yang "
        "terlalu sempit.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 persamaan "
        "transenden dengan beberapa jawaban.",
    ),
)
