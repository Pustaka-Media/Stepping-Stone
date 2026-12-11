# -*- coding: utf-8 -*-
"""bab10_c18.py — Bab 18 Buku 10: Kesalahan Umum Penilaian Integral Tentu."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Penilaian Integral Tentu",
    "Bab ini mengumpulkan kesalahan yang paling sering muncul pada penilaian integral tentu, dari yang paling sepele "
    "sampai yang membuat hasil salah tanda. Setiap butir disertai cara memperbaikinya.",
    s(
        "Kesalahan notasi dan penulisan batas",
        "Pembaca mampu menemukan kesalahan penulisan batas dan diferensial, lalu memperbaikinya tanpa mengubah nilai.",
        [
            "Batas yang tidak tertulis atau tertukar letaknya",
            "Diferensial yang diganti peubahnya tanpa mengganti batasnya",
            "Contoh ∫₀¹ x² dy yang tidak bermakna",
        ],
        "Notasi integral tentu wajib memuat batas dan diferensial yang sesuai dengan peubah integrasinya. Kesalahan "
        "notasi membuat nilai integral tidak tertentu atau tidak bermakna.",
        "Pertama periksa batasnya, lalu periksa diferensialnya, kemudian cocokkan dengan integrannya, misalnya x² dengan "
        "dx pada [0, 1].",
        "Contoh: ∫₀¹ x² dy bukan integral terhadap x sehingga hasilnya tidak sesuai maksud penulisnya. Latihan: perbaiki "
        "penulisan ∫ x² dari nol sampai satu.",
        "Pembahasan tidak membahas notasi integral lipat; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 3 Subbab A dan menjadi kesalahan pertama galeri.",
        "Mengganti peubah integrasi tanpa mengganti diferensialnya, sehingga lambang integralnya tidak konsisten.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 kesalahan notasi.",
    ),
    s(
        "Kesalahan menambahkan konstanta pada integral tentu",
        "Pembaca mampu menunjukkan bahwa hasil integral tentu berupa bilangan, lalu memperbaiki hasil yang memuat "
        "konstanta.",
        [
            "Integral tentu tidak memuat konstanta",
            "Konstanta saling menghapus pada penilaian batas",
            "Contoh hasil 1/3 + C yang keliru",
        ],
        "Integral tentu menghasilkan bilangan tunggal, sehingga penulisan konstanta pada hasilnya salah. Konstanta "
        "memang muncul di antiturunan, tetapi hilang saat batas dinilai.",
        "Pertama hitung selisih antiturunan di kedua batas, lalu pastikan tidak ada konstanta tersisa, kemudian tulis "
        "hasilnya sebagai bilangan, misalnya 1/3 tanpa C.",
        "Contoh: ∫₀¹ x² dx = 1/3, bukan 1/3 + C. Latihan: perbaiki hasil ∫₁² x dx = 1,5 + C.",
        "Pembahasan tidak mengulang penjelasan konstanta pada antiturunan; hal itu ada pada Buku 09 Bab 16.",
        "Subbab ini memakai Bab 7 Subbab C dan menjadi kesalahan kedua galeri.",
        "Membawa kebiasaan integral tak tentu ke integral tentu, sehingga hasilnya tidak lagi berupa bilangan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 kesalahan konstanta.",
    ),
    s(
        "Kesalahan menerapkan teorema pada selang yang memuat titik tak kontinu",
        "Pembaca mampu menemukan penilaian yang melintasi titik tak kontinu, lalu memperbaikinya dengan memecah selang.",
        [
            "Gejala: hasil bertanda berlawanan dengan tanda integran",
            "Penyebab: antiturunan tidak kontinu pada selang",
            "Contoh 1/x² pada [−1, 1]",
        ],
        "Penilaian langsung pada selang yang memuat titik tak kontinu memberi hasil menyesatkan. Pemecahan selang atau "
        "penanganan sebagai integral tak wajar adalah perbaikannya.",
        "Pertama cari titik tak kontinu, lalu periksa apakah titik itu di dalam selang, kemudian pecah atau tandai tak "
        "wajar, misalnya 1/x² di nol.",
        "Contoh: penilaian 1/x² pada [−1, 1] memberi −2, padahal integrannya positif sehingga hasil itu pasti salah. "
        "Latihan: perbaiki penilaian 1/x pada [−1, 1].",
        "Pembahasan tidak menghitung nilai integral tak wajar; bentuk itu menjadi bahan Buku 12 Bab 7.",
        "Subbab ini memakai Bab 7 Subbab E dan menjadi kesalahan ketiga galeri.",
        "Memakai teorema tanpa memeriksa syaratnya, sehingga hasil yang mustahil tetap dilaporkan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.4 syarat teorema dasar.",
    ),
    s(
        "Kesalahan pada penggantian batas substitusi",
        "Pembaca mampu menemukan campuran batas lama dan peubah baru, lalu memperbaikinya dengan memilih satu rute.",
        [
            "Gejala: integran dalam u dengan batas dalam x",
            "Dua perbaikan yang sah",
            "Contoh ∫₀¹ 2x(x² + 1)³ dx",
        ],
        "Mencampur batas lama dengan peubah baru menghasilkan bilangan yang salah walaupun antiturunannya benar. "
        "Perbaikannya adalah memilih satu rute dan menyelesaikannya.",
        "Pertama periksa peubah integran, lalu periksa peubah batas, kemudian samakan keduanya, misalnya batas 0 dan 1 "
        "berubah menjadi 1 dan 2.",
        "Contoh: ∫₀¹ 2x(x² + 1)³ dx harus dinilai dengan batas u = 1 dan u = 2, bukan 0 dan 1. Latihan: perbaiki "
        "penilaian serupa pada u = 3x + 1.",
        "Pembahasan tidak mengulang kedua rute; keduanya sudah dibahas pada Bab 10 Subbab A.",
        "Subbab ini memakai Bab 10 Subbab B dan menjadi kesalahan keempat galeri.",
        "Memakai batas lama setelah peubah diganti, sehingga hasilnya salah walaupun langkah lainnya benar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 kesalahan batas "
        "substitusi.",
    ),
    s(
        "Kesalahan tanda pada penilaian batas",
        "Pembaca mampu menemukan penilaian yang tertukar atau salah tanda, lalu memperbaikinya melalui pemeriksaan tanda.",
        [
            "Urutan pengurangan batas atas dan bawah",
            "Tanda negatif yang hilang pada antiturunan bertanda negatif",
            "Contoh penilaian −cos x di kedua batas",
        ],
        "Kesalahan tanda muncul dari dua sumber: urutan pengurangan yang tertukar dan tanda negatif pada antiturunan. "
        "Pemeriksaan tanda hasil menangkap keduanya.",
        "Pertama tuliskan antiturunannya beserta tandanya, lalu nilai di batas atas dan bawah, kemudian kurangkan dengan "
        "urutan benar, misalnya −cos x di 0 dan π.",
        "Contoh: ∫₀^π sin x dx = −cos π + cos 0 = 2, dan hasil negatif menandakan urutan yang tertukar. Latihan: hitung "
        "∫₀^{π/2} cos x dx.",
        "Pembahasan tidak membahas tanda pada antiturunan sepotong; hal itu ada pada Buku 09 Bab 12.",
        "Subbab ini memakai Bab 7 Subbab B dan menjadi kesalahan kelima galeri.",
        "Mengurangkan nilai bawah dari nilai atas secara tertukar, sehingga hasilnya negatif tanpa alasan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.3 kesalahan tanda penilaian.",
    ),
    s(
        "Kesalahan menilai luas geometri sama dengan integral",
        "Pembaca mampu membedakan luas geometri dari nilai integral, lalu menghitung keduanya dengan benar.",
        [
            "Integral menjumlahkan luas bertanda",
            "Luas geometri memakai nilai mutlak bagian",
            "Contoh y = x pada [−1, 1]",
        ],
        "Nilai integral dan luas geometri hanya sama bila integran tak negatif. Pada integran yang berganti tanda, luas "
        "geometri dihitung dari jumlah nilai mutlak bagian-bagiannya.",
        "Pertama cari titik nol integran, lalu hitung integral setiap bagian, kemudian jumlahkan nilai mutlaknya jika "
        "yang diminta luas, misalnya y = x pada [−1, 1].",
        "Contoh: ∫₋₁¹ x dx = 0, tetapi luas geometri daerahnya 1. Latihan: hitung keduanya untuk y = x² − 1 pada "
        "[−1, 1].",
        "Pembahasan tidak membahas luas antara dua kurva; bentuk itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Bab 4 Subbab D dan menjadi kesalahan keenam galeri.",
        "Melaporkan luas geometri sama dengan nilai integral, sehingga luas yang sebenarnya hilang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 luas bertanda dan luas geometri.",
    ),
    s(
        "Kesalahan memilih aturan numerik",
        "Pembaca mampu menemukan aturan numerik yang dipakai di luar syaratnya, lalu memilih aturan yang sesuai.",
        [
            "Aturan Simpson menuntut banyak potongan genap",
            "Lebar tidak sama membatalkan rumus baku",
            "Contoh data berjarak tidak sama",
        ],
        "Setiap aturan numerik memiliki syarat: banyak potongan genap, lebar sama, dan turunan yang diperlukan ada. "
        "Pemakaian di luar syarat itu membatalkan jaminan galatnya.",
        "Pertama periksa syaratnya, lalu sesuaikan aturan atau data, kemudian hitung galatnya, misalnya data dengan "
        "lebar tidak sama.",
        "Contoh: aturan Simpson pada banyak potongan ganjil tidak dapat diterapkan sampai ujung selang. Latihan: "
        "tentukan aturan yang sesuai untuk data berjarak tidak sama.",
        "Pembahasan tidak membahas aturan adaptif; bentuk itu menjadi bahan analisis numerik lanjut.",
        "Subbab ini menutup Bab 18 dan menjadi peringatan bagi Bab 20.",
        "Memakai rumus baku pada data yang tidak memenuhi syaratnya, sehingga jaminan galatnya tidak berlaku.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.4 syarat aturan numerik.",
    ),
)
