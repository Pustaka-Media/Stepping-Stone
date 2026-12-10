# -*- coding: utf-8 -*-
"""bab07_c07.py — Bab 7 Buku 07: Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru."""

from _umum import bab, s

BAB = bab(
    "Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru",
    "Bab ini mengaudit relasi implisit yang cabangnya tidak tunggal, yaitu memilih cabang melalui titik "
    "uji, menandai singularitas, dan menyusun keluaran pemeriksaan yang tidak berhenti pada contoh dasar. "
    "Bentuk keluarannya tetap, sehingga hasil pekerjaan dapat diperiksa orang lain tanpa bertanya.",
    s(
        "Menyusun daftar cabang dari sebuah relasi implisit",
        "Pembaca mampu menyusun daftar cabang sebuah relasi implisit beserta batas keberlakuannya, lalu "
        "menuliskannya dalam bentuk tabel.",
        [
            "Pemecahan relasi menjadi cabang melalui penyelesaian akar",
            "Batas keberlakuan setiap cabang, misalnya syarat di bawah akar tak negatif",
            "Contoh relasi x² + y² = 25 yang menghasilkan dua cabang",
        ],
        "Daftar cabang adalah tabel yang memuat setiap cabang sebuah relasi beserta rumusnya dan batas "
        "keberlakuannya. Daftar itu menjadi rujukan ketika satu cabang dipilih untuk keperluan tertentu.",
        "Pertama selesaikan relasi untuk y, lalu catat setiap cabang beserta syaratnya, kemudian susun "
        "tabelnya, misalnya x² + y² = 25 memberi y = ±√(25 − x²) dengan syarat |x| ≤ 5.",
        "Contoh: x² + y² = 25 memberi dua cabang dengan batas |x| ≤ 5, sedangkan y² = x³ memberi dua cabang "
        "dengan batas x ≥ 0. Latihan: susun daftar cabang untuk relasi y² = x² − 9.",
        "Pembahasan tidak membahas relasi yang tidak dapat diselesaikan menjadi cabang eksplisit; relasi "
        "semacam itu diaudit melalui uji titik seperti pada Subbab D.",
        "Subbab ini memakai Bab 2 Subbab B dan Bab 3 Subbab C, lalu menjadi rujukan Subbab B sampai F.",
        "Menuliskan kedua cabang dengan tanda ± tanpa menyebut syaratnya, sehingga cabang yang tidak sah "
        "ikut dipakai pada nilai x tertentu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 cabang "
        "eksplisit dari relasi implisit.",
    ),
    s(
        "Memilih cabang melalui titik uji",
        "Pembaca mampu memilih cabang yang sesuai dengan sebuah titik uji, lalu menghitung kemiringan di "
        "titik itu pada cabang tersebut.",
        [
            "Pemasukan titik uji ke setiap cabang sebagai penentu pilihan",
            "Penghitungan kemiringan pada cabang terpilih",
            "Contoh titik (3, 4) yang memilih cabang atas lingkaran",
        ],
        "Titik uji adalah pasangan (x, y) yang diketahui terletak pada kurva. Cabang yang memuat titik itu "
        "dipilih dengan memasukkannya, dan kemiringan di titik itu dihitung dari cabang tersebut.",
        "Pertama masukkan titik uji ke setiap cabang, lalu pilih cabang yang memenuhinya, kemudian hitung "
        "kemiringannya, misalnya (3, 4) memenuhi cabang atas lingkaran sehingga kemiringannya −x/y = −0,75.",
        "Contoh: titik (3, −4) memilih cabang bawah x² + y² = 25 dengan kemiringan 0,75, berbeda tanda dari "
        "titik (3, 4). Latihan: pilih cabang dan hitung kemiringan di titik (4, −3) pada x² + y² = 25.",
        "Pemilihan cabang di sini hanya memakai titik uji tunggal; bila dua titik uji memberi cabang "
        "berbeda, berarti keduanya terletak pada cabang yang berbeda dan diperiksa terpisah.",
        "Subbab ini memakai Subbab A dan menjadi bahan pencatatan Subbab C.",
        "Memilih cabang dari tanda pada rumus dy/dx tanpa memasukkan titik uji, sehingga tanda kemiringan "
        "dapat terbalik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemilihan cabang melalui titik "
        "uji.",
    ),
    s(
        "Menandai singularitas pada daftar cabang",
        "Pembaca mampu menandai titik singular dan titik bergaris singgung tegak pada daftar cabang, lalu "
        "menjelaskan akibat penandaan itu pada pemakaian dy/dx.",
        [
            "Penandaan titik ujung cabang tempat akar menjadi nol",
            "Penandaan titik singular sebagai titik yang rumusnya gagal",
            "Contoh penandaan pada lingkaran dan pada y² = x³",
        ],
        "Penandaan singularitas adalah pencatatan titik pada daftar cabang yang tidak dapat ditangani rumus "
        "turunan biasa. Ada dua jenis yang perlu ditandai, yaitu titik ujung cabang dan titik singular.",
        "Pertama cari titik ujung dari syarat akar, lalu cari titik singular dari bentuk 0/0, kemudian "
        "tandai keduanya dengan keterangan berbeda, misalnya pada lingkaran titik (±5, 0) bertanda ujung dan "
        "(0, ±5) bertanda garis singgung tegak.",
        "Contoh: pada x² + y² = 25 titik (±5, 0) adalah ujung cabang dengan garis singgung tegak, sedangkan "
        "pada y² = x³ titik (0, 0) adalah titik singular berpuncak tajam. Latihan: tandai semua titik khusus "
        "pada y² = x²(1 − x).",
        "Pembahasan tidak mengulang definisi titik singular yang sudah ditetapkan pada Bab 6; di sini "
        "penandaan itu ditempatkan dalam daftar kerja.",
        "Subbab ini memakai Bab 6 Subbab A dan Bab 3 Subbab A untuk menandai titik khusus.",
        "Menandai titik ujung cabang sebagai titik singular, sehingga laporan memuat istilah yang keliru "
        "walaupun gambarnya benar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 titik khusus pada kurva implisit.",
    ),
    s(
        "Audit relasi yang tidak dapat diselesaikan",
        "Pembaca mampu mengaudit relasi implisit yang tidak dapat diselesaikan menjadi cabang eksplisit "
        "dengan memakai titik-titik terpilih pada kurvanya.",
        [
            "Pemilihan titik pada kurva melalui pencarian jawaban numerik",
            "Penyusunan tabel kemiringan di titik-titik terpilih",
            "Contoh audit pada x³ + y³ = 6xy",
        ],
        "Audit tanpa penyelesaian adalah cara memeriksa relasi yang tidak dapat diubah menjadi y = f(x) "
        "dengan memilih beberapa titik pada kurvanya, lalu menghitung kemiringan di titik itu secara "
        "implisit.",
        "Pertama cari beberapa titik yang memenuhi relasi, lalu hitung dy/dx di setiap titik, kemudian susun "
        "tabelnya, misalnya x³ + y³ = 6xy memberi y′ = (2y − x²)/(y² − 2x).",
        "Contoh: pada x³ + y³ = 6xy titik (3, 3) memenuhi relasi dan memberi y′ = (6 − 9)/(9 − 6) = −1. "
        "Latihan: hitung y′ di titik (0, 0) pada relasi itu dan jelaskan hasilnya.",
        "Pembahasan berbatas pada beberapa titik terpilih; pemeriksaan menyeluruh seluruh kurva memerlukan "
        "alat hitung dan diserahkan ke Bab 21.",
        "Subbab ini memakai Bab 1 Subbab E dan menjadi bahan penyusunan keluaran pada Subbab E.",
        "Menyimpulkan bentuk seluruh kurva dari satu titik terpilih, padahal titik lain dapat memberi "
        "kemiringan yang sama sekali berbeda.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 audit relasi "
        "tanpa bentuk eksplisit.",
    ),
    s(
        "Keluaran pemeriksaan yang harus diserahkan",
        "Pembaca mampu menyusun keluaran pemeriksaan empat bagian untuk satu relasi implisit, yaitu daftar "
        "cabang, penandaan titik khusus, tabel kemiringan, dan kesimpulan.",
        [
            "Empat bagian keluaran: daftar cabang, penandaan, tabel kemiringan, kesimpulan",
            "Aturan penulisan kesimpulan yang menyebut cabang dan titiknya",
            "Contoh keluaran lengkap untuk x² + y² = 25",
        ],
        "Keluaran pemeriksaan adalah dokumen ringkas hasil audit relasi implisit. Isinya empat bagian tetap, "
        "sehingga hasil kerja dapat diperiksa tanpa melihat prosesnya.",
        "Pertama susun daftar cabang, lalu tandai titik khusus, kemudian isi tabel kemiringan di titik-titik "
        "terpilih, dan tutup dengan kesimpulan, misalnya untuk lingkaran kesimpulannya menyebut dua cabang "
        "dan empat titik khusus.",
        "Contoh: keluaran untuk x² + y² = 25 memuat dua cabang, empat titik khusus, dan tabel kemiringan di "
        "(3, 4), (3, −4), (0, 5), (5, 0). Latihan: susun keluaran lengkap untuk y² = x³ − x.",
        "Pembahasan tidak mengatur format tipografi keluaran; yang ditetapkan hanya empat bagian dan aturan "
        "penyebutan cabang pada kesimpulan.",
        "Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk kerja Bab 20 serta Bab 21.",
        "Menuliskan kesimpulan tanpa menyebut cabangnya, sehingga pernyataan tentang kemiringan menjadi "
        "ambigu ketika kurvanya bercabang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penyajian hasil audit kurva "
        "implisit.",
    ),
    s(
        "Kasus batas: relasi dengan cabang yang berpotongan di luar titik singular",
        "Pembaca mampu menunjukkan relasi yang cabangnya berpotongan pada titik teratur, lalu menjelaskan "
        "mengapa perpotongan itu bukan titik singular.",
        [
            "Contoh relasi yang terfaktor menjadi dua lengkung berbeda",
            "Perpotongan dua cabang pada titik teratur dengan dua kemiringan berbeda",
            "Pembedaan perpotongan cabang dari simpul satu kurva",
        ],
        "Perpotongan cabang di luar titik singular terjadi ketika relasi implisit terfaktor menjadi dua "
        "lengkung yang berbeda. Di titik potongnya, setiap lengkung tetap teratur dengan kemiringannya "
        "sendiri.",
        "Pertama faktorkan relasi menjadi dua bagian, lalu tentukan titik potong kedua bagian itu, kemudian "
        "hitung kemiringan masing-masing di titik itu, misalnya (y − x²)(y + x² − 4) = 0 berpotongan di "
        "x = ±√2.",
        "Contoh: relasi (y − x²)(y + x² − 4) = 0 memuat parabola dan parabola terbalik yang berpotongan di "
        "(±√2, 2), dengan kemiringan berbeda di titik itu sehingga bentuknya menyilang. Latihan: tentukan "
        "titik potong cabang relasi (y − x)(y − x²) = 0.",
        "Pembahasan berhenti pada dua lengkung; relasi hasil kali tiga faktor diperiksa dengan pola yang "
        "sama dan tidak ditambah di sini.",
        "Subbab ini menutup Bab 7 dan menjadi bahan pemeriksaan Bab 21.",
        "Menyebut titik potong dua cabang sebagai titik singular, padahal rumus turunan di titik itu tetap "
        "memberi jawaban yang sah untuk setiap cabang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 relasi terfaktor dan perpotongan "
        "cabang.",
    ),
)
