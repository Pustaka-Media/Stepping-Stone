# -*- coding: utf-8 -*-
"""bab06_c09.py — Bab 9 Buku 06: Kemonotonan Fungsi Non-Polinomial (Nilai Mutlak dan Pangkat Pecah)."""

from _umum import bab, s

BAB = bab(
    "Kemonotonan Fungsi Non-Polinomial (Nilai Mutlak dan Pangkat Pecah)",
    "Bab ini membaca arah kurva fungsi yang turunannya tidak selalu ada: nilai mutlak, pangkat "
    "pecah, dan gabungannya. Kerjanya memecah domain pada titik tak terturunkan, lalu menetapkan arah "
    "pada setiap penggal tanpa menghapus titik itu dari gambar.",
    s(
        "Memecah domain pada titik nol nilai mutlak",
        "Pembaca mampu memecah domain fungsi bermuatan nilai mutlak pada titik nolnya, lalu menuliskan "
        "rumus tanpa tanda mutlak pada setiap penggal.",
        [
            "Penulisan nilai mutlak sebagai dua aturan tanpa tanda mutlak",
            "Penetapan titik nol sebagai titik pemecah selang",
            "Contoh f(x) = |x − 2| yang terpecah di x = 2",
        ],
        "Titik nol nilai mutlak adalah bilangan yang membuat isi nilai mutlak sama dengan nol. Di "
        "kiri titik itu isinya negatif sehingga tanda mutlak diganti tanda kurang, dan di kanan "
        "isinya positif sehingga tanda mutlak dapat dihilangkan.",
        "Pertama cari titik nol isi nilai mutlak, lalu tulis rumus fungsi tanpa tanda mutlak pada tiap "
        "sisi titik itu, kemudian turunkan setiap rumus penggal, misalnya f(x) = |x − 2| menjadi "
        "−x + 2 untuk x < 2 dan x − 2 untuk x ≥ 2.",
        "Contoh: f(x) = |x² − 4| terpecah di x = −2 dan x = 2 sehingga menjadi x² − 4 di luar selang "
        "itu dan −x² + 4 di dalamnya. Latihan: tulis f(x) = |2x + 6| tanpa tanda mutlak pada kedua "
        "penggalnya.",
        "Pemecahan ini hanya menyiapkan penurunan; penggolongan tuntas titik tak terturunkan sudah "
        "dibahas pada Buku 04 Bab 12 dan penggambaran bentuk sudutnya pada Buku 02 Bab 13.",
        "Subbab ini memakai penulisan sepotong dari Buku 01 Bab 18 dan menjadi bahan Subbab B sampai D.",
        "Menurunkan fungsi tanpa memecah tanda mutlak lebih dahulu, sehingga tanda turunannya hilang "
        "dan arah kurva di salah satu penggal terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), lampiran "
        "nilai mutlak dan penggunaannya pada turunan.",
    ),
    s(
        "Kemonotonan fungsi berpangkat pecah",
        "Pembaca mampu menetapkan selang naik dan turun fungsi berpangkat pecah, termasuk penggal "
        "tempat turunannya tidak terdefinisi.",
        [
            "Penurunan fungsi berpangkat pecah seperti x^{2/3} dan x^{3/2}",
            "Titik ujung domain yang menjadi titik pemecah selang",
            "Contoh f(x) = x^{2/3} yang turun di kiri nol dan naik di kanannya",
        ],
        "Pangkat pecah adalah pangkat berbentuk p/q. Turunannya memuat pangkat negatif, sehingga di "
        "titik nol fungsi itu turunannya tidak terdefinisi walaupun fungsinya tetap kontinu.",
        "Pertama tetapkan domain fungsi, lalu turunkan dan tulis titik tempat turunannya tidak "
        "terdefinisi, kemudian tentukan tanda turunan pada tiap penggal, misalnya f(x) = x^{2/3} "
        "memberi f′(x) = (2/3)x^{−1/3} yang negatif untuk x < 0 dan positif untuk x > 0.",
        "Contoh: f(x) = x^{2/3} turun pada (−∞, 0] dan naik pada [0, ∞) sehingga titik nolnya adalah "
        "minimum, sedangkan f(x) = x^{1/3} naik di kedua penggal. Latihan: tentukan selang naik dan "
        "turun f(x) = (x − 1)^{2/3}.",
        "Pembahasan berbatas pada pangkat pecah dengan penyebut kecil; penggolongan titik tak "
        "terturunkan sudah dibahas pada Buku 04 Bab 12, dan titik beloknya pada Bab 4 Subbab E.",
        "Subbab ini memakai aturan pangkat dari Buku 04 Bab 2 dan menjadi bahan Subbab C.",
        "Menghapus titik nol dari domain karena turunannya tidak ada di sana, sehingga minimumnya "
        "hilang dari gambar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 kemonotonan fungsi berpangkat "
        "pecah.",
    ),
    s(
        "Gabungan nilai mutlak dengan fungsi lain",
        "Pembaca mampu menentukan arah kurva fungsi yang memuat nilai mutlak dikali, dibagi, atau "
        "ditambah fungsi lain, dengan memecah dan memeriksa tiap penggal.",
        [
            "Contoh f(x) = |x| + x² dan f(x) = |x| e^x",
            "Penurunan tiap penggal secara terpisah beserta pemeriksaan titik sambungnya",
            "Kesimpulan arah kurva yang dapat berbeda di kedua penggal",
        ],
        "Gabungan nilai mutlak adalah fungsi yang memuat tanda mutlak bersama fungsi lain. Arahnya "
        "ditetapkan per penggal, dan titik sambungnya diperiksa secara sepihak.",
        "Pertama pecah fungsi pada titik nol isi nilai mutlak, lalu turunkan setiap penggal dengan "
        "aturan yang sesuai, kemudian bandingkan kemiringan sepihak di titik sambung, misalnya "
        "f(x) = |x| + x² menurun di kiri nol dan menaik di kanannya.",
        "Contoh: f(x) = |x| + x² mempunyai minimum di x = 0 dengan kedua penggal naik menjauh dari "
        "titik itu; f(x) = |x| e^x mempunyai kemiringan −1 dari kiri dan 1 dari kanan di x = 0. "
        "Latihan: tentukan arah f(x) = |x − 1| (x + 2) pada kedua penggalnya.",
        "Pembahasan berhenti pada dua penggal; gabungan dengan lebih dari satu tanda mutlak dipecah "
        "berulang dengan pola yang sama, dan bentuk grafiknya dipinjamkan ke Buku 02 Bab 13.",
        "Subbab ini melanjutkan Subbab A dan B dan menjadi bahan pemeriksaan titik sambung pada "
        "Subbab D.",
        "Menurunkan gabungan tanpa memecah tanda mutlak, sehingga hanya satu penggal yang terwakili "
        "dan kesimpulannya salah untuk penggal lain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 fungsi dengan titik "
        "sambung tajam pada sketsa.",
    ),
    s(
        "Pemeriksaan titik sambung tanpa turunan",
        "Pembaca mampu memeriksa perilaku fungsi di titik sambung yang tidak terturunkan dengan "
        "membandingkan kemiringan sepihak dan nilai fungsi di sekitarnya.",
        [
            "Perhitungan kemiringan sepihak kiri dan kanan di titik sambung",
            "Pembedaan sudut tajam dari sambungan halus dan dari loncatan",
            "Contoh f(x) = |x| yang bersambung tetapi bersudut tajam",
        ],
        "Titik sambung adalah titik tempat rumus fungsi berganti. Di titik itu fungsi dapat bersambung "
        "tetapi bersudut tajam, sehingga turunannya tidak ada dan pemeriksaan memakai kemiringan "
        "sepihak.",
        "Pertama hitung nilai fungsi dari kedua rumus di titik sambung untuk memeriksa kesambungan, "
        "lalu hitung kemiringan sepihak kiri dan kanan, kemudian bandingkan hasilnya, misalnya "
        "f(x) = |x| bersambung di x = 0 dengan kemiringan −1 dan 1 sehingga membentuk sudut tajam.",
        "Contoh: f(x) = |x| bersambung di x = 0 tetapi kemiringan sepihaknya berbeda, sedangkan "
        "f(x) = x² bersambung dan halus karena kedua kemiringan sepihaknya nol. Latihan: periksa "
        "kesambungan dan kemiringan sepihak f(x) = |x| + x di x = 0.",
        "Pemeriksaan ini hanya menetapkan sifat di titik sambung; penggolongan tuntas ketakterturunan "
        "menjadi isi Buku 04 Bab 12, dan pemeriksaan kekontinuan secara umum pada Buku 03 Bab 9.",
        "Subbab ini menutup pemeriksaan titik tak terturunkan dan menyiapkan gambar ruas pada Bab 5.",
        "Menyimpulkan fungsi tidak kontinu hanya karena turunannya tidak ada di titik sambung, "
        "padahal fungsi seperti nilai mutlak tetap kontinu di sana.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 titik "
        "tempat turunan tidak ada.",
    ),
    s(
        "Kasus batas: fungsi yang naik di kedua penggal tetapi tidak naik di seluruh domainnya",
        "Pembaca mampu menunjukkan fungsi yang naik pada setiap penggal namun tetap tidak naik pada "
        "gabungan penggalnya karena ada loncatan turun.",
        [
            "Contoh fungsi sepotong dengan loncatan turun di titik sambung",
            "Perbandingan nilai fungsi di sekitar titik sambung",
            "Kesimpulan bahwa kesimpulan kemonotonan berlaku per penggal",
        ],
        "Naik per penggal berarti pada setiap penggal fungsi naik, sedangkan kesimpulan seluruh domain "
        "menuntut perbandingan semua pasangan titik, termasuk pasangan yang terpisah titik sambung.",
        "Pertama tetapkan penggal dan arahnya masing-masing, lalu bandingkan nilai fungsi tepat di "
        "kiri dan kanan titik sambung, kemudian simpulkan keseluruhan, misalnya fungsi yang naik "
        "landai lalu meloncat turun pada x = 1.",
        "Contoh: fungsi yang bernilai x untuk x < 1 dan x + 2 untuk x ≥ 1 naik pada setiap penggal dan "
        "juga naik pada seluruh domain, berbeda dari fungsi dengan loncatan turun yang bernilai x "
        "untuk x < 1 dan x − 3 untuk x ≥ 1. Latihan: susun satu contoh yang naik per penggal tetapi "
        "tidak naik pada seluruh domainnya.",
        "Pembahasan berhenti pada contoh penyangkal; perlakuan fungsi sepotong secara umum sudah "
        "dibahas pada Buku 02 Bab 5, dan pembuktian teorema kemonotonan menjadi bahan Buku 08 Bab 8.",
        "Subbab ini menutup Bab 9 dengan pesan Bab 3 Subbab E dalam bentuk yang lebih konkret.",
        "Menggabungkan kesimpulan dua penggal menjadi satu, sehingga fungsi dengan loncatan turun "
        "disebut naik pada seluruh domainnya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 kemonotonan pada fungsi "
        "sepotong.",
    ),
)
