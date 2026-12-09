# -*- coding: utf-8 -*-
"""bab07_c17.py — Bab 17 Buku 07: Identitas Implisit dan Pembuktian Sifat Fungsi Invers."""

from _umum import bab, s

BAB = bab(
    "Identitas Implisit dan Pembuktian Sifat Fungsi Invers",
    "Bab ini memakai diferensiasi implisit untuk membuktikan identitas dan sifat invers tanpa menuliskan "
    "invers secara eksplisit. Caranya tetap dan sederhana: turunkan kedua ruas identitas, lalu periksa apakah "
    "hasilnya berupa pernyataan benar atau nol.",
    s(
        "Membuktikan identitas dengan penurunan kedua ruas",
        "Pembaca mampu membuktikan sebuah identitas dengan menurunkan kedua ruasnya, lalu memeriksa apakah "
        "hasilnya menjadi pernyataan yang selalu benar.",
        [
            "Langkah baku: turunkan kedua ruas, sederhanakan, periksa kesamaan",
            "Pemeriksaan tambahan di satu titik untuk menutup kemungkinan selisih tetapan",
            "Contoh arcsin x + arccos x = π/2",
        ],
        "Pembuktian melalui penurunan adalah cara memastikan dua bentuk selalu bernilai sama dengan "
        "menurunkan keduanya. Bila turunannya sama, kedua bentuk hanya mungkin berbeda oleh tetapan, dan "
        "tetapan itu ditetapkan dengan satu titik uji.",
        "Pertama turunkan ruas kiri dan kanan, lalu periksa apakah hasilnya sama, kemudian tetapkan tetapan "
        "melalui satu titik uji, misalnya arcsin x + arccos x memberi 1/√(1 − x²) − 1/√(1 − x²) = 0.",
        "Contoh: karena turunan arcsin x + arccos x nol, jumlahnya tetapan, dan di x = 0 nilainya π/2 sehingga "
        "identitasnya terbukti. Latihan: buktikan arctan x + arctan(1/x) = π/2 untuk x > 0.",
        "Pembahasan tidak membahas identitas yang ruasnya tidak terturunkan pada sebagian domain; identitas "
        "semacam itu diperiksa per penggal seperti pada Subbab E.",
        "Subbab ini memakai turunan Bab 10 dan menjadi pola Subbab B sampai E.",
        "Menyimpulkan dua bentuk sama hanya karena turunannya sama, padahal keduanya masih dapat berbeda "
        "tetapan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 pembuktian "
        "identitas invers trigonometri.",
    ),
    s(
        "Membuktikan rumus turunan invers tanpa bentuk eksplisit",
        "Pembaca mampu membuktikan rumus turunan invers dengan memakai persamaan f(g(x)) = x dan turunan "
        "implisit, lalu menuliskan langkah pembuktiannya secara utuh.",
        [
            "Langkah pembuktian: turunkan f(g(x)) = x secara implisit",
            "Penyelesaian g′(x) dari persamaan hasil penurunan",
            "Contoh pembuktian untuk f(x) = x³ + x yang sulit dibalik secara eksplisit",
        ],
        "Pembuktian tanpa bentuk eksplisit adalah cara menetapkan rumus turunan invers walaupun inversnya "
        "tidak dapat ditulis sebagai rumus sederhana. Caranya memakai persamaan f(g(x)) = x dan menurunkannya "
        "secara implisit.",
        "Pertama tulis persamaan f(g(x)) = x, lalu turunkan kedua ruas, kemudian selesaikan g′(x), misalnya "
        "f(x) = x³ + x memberi (3g(x)² + 1)g′(x) = 1.",
        "Contoh: untuk f(x) = x³ + x diperoleh g′(x) = 1/(3g(x)² + 1), dan di x = 2 dengan g(2) = 1 hasilnya "
        "1/4. Latihan: buktikan rumus turunan invers f(x) = x⁵ + x³ di x = 2.",
        "Pembahasan tidak mengulang pembuktian rumus umum yang sudah dikerjakan pada Bab 9; di sini langkahnya "
        "dinyatakan utuh sebagai pembuktian.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi contoh penerapan Subbab A.",
        "Menuliskan rumus tanpa menunjukkan langkah penurunannya, sehingga pembaca tidak dapat memeriksa "
        "keberlakuannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 pembuktian rumus turunan invers.",
    ),
    s(
        "Sifat kemiringan pada fungsi naik dan turun",
        "Pembaca mampu membuktikan bahwa invers fungsi naik tegas juga naik tegas, lalu memakai sifat itu untuk "
        "menetapkan tanda turunannya.",
        [
            "Pernyataan sifat: bila f naik tegas maka f⁻¹ naik tegas",
            "Akibatnya turunan invers bernilai positif",
            "Contoh f(x) = x³ + x yang naik tegas di seluruh garis bilangan",
        ],
        "Sifat kemonotonan invers adalah pernyataan bahwa arah fungsi terbawa oleh inversnya. Bila f naik "
        "tegas, maka f⁻¹ juga naik tegas, sehingga turunannya tidak pernah negatif.",
        "Pertama periksa kemonotonan f melalui tanda f′, lalu simpulkan kemonotonan inversnya, kemudian periksa "
        "tanda g′ dari rumus 1/f′(g(x)), misalnya f(x) = x³ + x naik tegas sehingga inversnya juga naik.",
        "Contoh: f(x) = x³ + x naik tegas karena f′(x) = 3x² + 1 > 0, sehingga g′(x) = 1/(3g(x)² + 1) selalu "
        "positif. Latihan: tentukan arah invers f(x) = x + e^x.",
        "Pembahasan tidak membuktikan sifat itu melalui definisi limit; buktinya cukup melalui tanda turunan, "
        "dan pembuktian formal yang lebih ketat menjadi bahan Buku 08.",
        "Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi bahan pemeriksaan Subbab D.",
        "Menyimpulkan invers fungsi naik dapat turun di sebagian domain, padahal arahnya selalu terbawa.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 kemonotonan fungsi invers.",
    ),
    s(
        "Memeriksa identitas melalui titik uji dan grafik",
        "Pembaca mampu memeriksa identitas yang telah dibuktikan dengan titik uji dan grafik, lalu menjelaskan "
        "batas pemeriksaan semacam itu.",
        [
            "Pemeriksaan numerik di beberapa titik sebagai penunjang",
            "Pembacaan grafik dua ruas identitas sebagai penunjang",
            "Contoh pemeriksaan arctan x + arctan(1/x) di x = 1 dan x = 2",
        ],
        "Pemeriksaan identitas adalah kegiatan memastikan hasil pembuktian melalui bilangan dan gambar. "
        "Pemeriksaan ini menunjang, tetapi tidak menggantikan pembuktian.",
        "Pertama hitung kedua ruas di beberapa titik, lalu gambar kedua ruas pada satu bidang, kemudian "
        "simpulkan kesesuaiannya, misalnya arctan 1 + arctan 1 = π/2 ≈ 1,5708.",
        "Contoh: arctan 2 + arctan 0,5 ≈ 1,1071 + 0,4636 = 1,5707, sesuai dengan π/2 sampai pembulatan. "
        "Latihan: periksa arcsin 0,6 + arccos 0,6 di dua titik berbeda.",
        "Pemeriksaan ini hanya menunjang; identitas yang berlaku di seluruh domain tetap harus dibuktikan "
        "melalui penurunan pada Subbab A.",
        "Subbab ini memakai Subbab A dan menjadi kebiasaan yang dipakai pada Bab 21.",
        "Menyimpulkan identitas benar hanya karena cocok di dua titik, padahal dua titik tidak menjamin "
        "kesamaan di seluruh domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 pemeriksaan "
        "numerik identitas invers.",
    ),
    s(
        "Kasus batas: identitas yang hanya berlaku pada sebagian domain",
        "Pembaca mampu menunjukkan identitas yang berubah bentuk pada penggal domain yang berbeda, lalu "
        "menuliskan bentuknya per penggal.",
        [
            "Contoh arctan x + arctan(1/x) yang bernilai π/2 untuk x > 0 dan −π/2 untuk x < 0",
            "Pemeriksaan per penggal melalui titik uji di setiap sisi",
            "Contoh arcsin(sin x) yang berbentuk x hanya pada satu selang",
        ],
        "Identitas berpenggal adalah identitas yang bentuknya berbeda pada penggal domain yang berbeda. "
        "Bentuknya ditetapkan per penggal, dan setiap penggal diperiksa sendiri.",
        "Pertama tentukan titik tempat bentuk identitas berubah, lalu periksa satu titik di setiap penggal, "
        "kemudian tuliskan bentuknya per penggal, misalnya arctan x + arctan(1/x) bernilai π/2 untuk x > 0 dan "
        "−π/2 untuk x < 0.",
        "Contoh: arcsin(sin x) bernilai x pada [−π/2, π/2], tetapi bernilai π − x pada [π/2, 3π/2]. Latihan: "
        "tuliskan bentuk arccos(cos x) pada dua penggal pertama.",
        "Pembahasan berhenti pada dua penggal; identitas dengan lebih banyak penggal diperiksa dengan pola "
        "yang sama dan tidak ditambah di sini.",
        "Subbab ini menutup Bab 17 dan menegaskan pentingnya menyebut domain.",
        "Menuliskan identitas tanpa syarat, sehingga bentuk yang salah dipakai di penggal lain.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 identitas invers yang bergantung pada "
        "cabang.",
    ),
)
