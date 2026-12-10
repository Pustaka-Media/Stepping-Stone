# -*- coding: utf-8 -*-
"""bab08_c07.py — Bab 7 Buku 08: Ketaksamaan Dasar dari Teorema Nilai Rata-Rata."""

from _umum import bab, s

BAB = bab(
    "Ketaksamaan Dasar dari Teorema Nilai Rata-Rata",
    "Bab ini menurunkan batas atas dan batas bawah nilai fungsi dari besaran turunannya pada sebuah selang. "
    "Hasilnya berupa ketaksamaan yang berlaku menyeluruh, bukan sekadar perkiraan di satu titik, sehingga dapat "
    "dipakai sebagai jaminan.",
    s(
        "Bentuk dasar ketaksamaan dari MVT",
        "Pembaca mampu menurunkan bentuk dasar |f(b) − f(a)| ≤ M |b − a| dari teorema nilai rata-rata, lalu "
        "menjelaskan arti setiap lambangnya.",
        [
            "Batas M sebagai batas |f′| pada selang",
            "Penghilangan titik c melalui pertidaksamaan",
            "Contoh fungsi dengan |f′| ≤ 2 pada selang panjang 0,3",
        ],
        "Ketaksamaan dasar menyatakan bahwa selisih nilai fungsi di dua titik tidak melebihi batas turunannya "
        "dikalikan jarak kedua titik. Bentuknya |f(b) − f(a)| ≤ M|b − a| dengan M batas |f′| pada selang itu.",
        "Pertama tetapkan batas M untuk |f′| pada selang, lalu kalikan dengan jarak kedua titik, kemudian "
        "nyatakan hasilnya sebagai batas selisih nilai fungsi, misalnya |f′| ≤ 2 dan jarak 0,3 memberi batas 0,6.",
        "Contoh: bila |f′| ≤ 2 pada [1; 1,3], maka |f(1,3) − f(1)| ≤ 0,6 tanpa perlu mengetahui nilai c. Latihan: "
        "batasi |sin 0,2 − sin 0| dengan cara ini.",
        "Pembahasan hanya memakai ketaksamaan orde satu; bentuk berorde lebih tinggi yang memuat turunan kedua "
        "dibahas pada Bab 11.",
        "Subbab ini memakai teorema nilai rata-rata Bab 6 Subbab C dan menjadi dasar Subbab B sampai E.",
        "Memakai nilai turunan di satu titik sebagai M, padahal M harus batas pada seluruh selang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 ketaksamaan dari teorema nilai rata-rata.",
    ),
    s(
        "Menetapkan batas M pada selang yang dibahas",
        "Pembaca mampu menetapkan batas M untuk turunan sebuah fungsi pada selang tertentu, lalu menjelaskan "
        "mengapa batas itu harus berlaku di seluruh selang.",
        [
            "Pencarian nilai terbesar |f′| pada selang",
            "Pemeriksaan titik ujung dan titik stasioner turunan",
            "Contoh M untuk f(x) = √x pada [1, 4]",
        ],
        "Batas M adalah bilangan yang tidak dilampaui oleh |f′| di seluruh selang. Nilainya ditetapkan dengan "
        "memeriksa titik ujung dan titik stasioner turunannya.",
        "Pertama turunkan fungsinya, lalu periksa |f′| di titik ujung dan titik tempat f″ = 0, kemudian ambil nilai "
        "terbesarnya sebagai M, misalnya √x pada [1, 4] memberi M = 1/2.",
        "Contoh: f(x) = √x pada [1, 4] mempunyai |f′| = 1/(2√x) yang terbesar di x = 1, sehingga M = 0,5. Latihan: "
        "tentukan M untuk f(x) = ln x pada [1, 2].",
        "Pembahasan tidak membahas fungsi yang turunannya tak terbatas pada selang; keadaan itu sudah disinggung "
        "pada Bab 3 Subbab E dan tidak diulang.",
        "Subbab ini memakai pemeriksaan nilai ekstrem Buku 06 Bab 16 dan menjadi bahan Subbab C.",
        "Mengambil nilai |f′| di titik sentuh sebagai M, sehingga batasnya terlalu kecil dan ketaksamaannya tidak "
        "sah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 batas turunan pada selang.",
    ),
    s(
        "Ketaksamaan untuk fungsi yang naik dan turun",
        "Pembaca mampu menyusun ketaksamaan satu sisi untuk fungsi yang diketahui naik atau turun pada selang, "
        "lalu memakainya untuk membandingkan nilai fungsi.",
        [
            "Ketaksamaan f(b) ≥ f(a) untuk fungsi naik dan b > a",
            "Pemakaian batas turunan untuk memperkuat ketaksamaan",
            "Contoh ln(1 + x) ≤ x untuk x ≥ 0",
        ],
        "Ketaksamaan satu sisi adalah perbandingan yang hanya berlaku pada satu arah karena fungsi naik atau turun "
        "pada selangnya. Arahnya ditetapkan dari tanda turunannya.",
        "Pertama periksa tanda turunan pada selang, lalu tetapkan arah ketaksamaannya, kemudian kuatkan dengan "
        "batas turunan bila perlu, misalnya ln(1 + x) ≤ x untuk x ≥ 0 karena turunannya 1/(1 + t) ≤ 1.",
        "Contoh: ln(1,1) ≈ 0,0953 ≤ 0,1 sehingga ketaksamaan ln(1 + x) ≤ x terpenuhi, dan selisihnya sekitar "
        "0,0047. Latihan: buktikan e^x ≥ 1 + x untuk semua x dengan cara yang sama.",
        "Pembahasan hanya menyusun ketaksamaan dari batas turunan; pembuktian ketaksamaan yang lebih rumit "
        "dilakukan pada Bab 8.",
        "Subbab ini memakai Subbab A dan B serta kemonotonan Buku 06 Bab 3.",
        "Membalik arah ketaksamaan ketika mengalikan dengan bilangan negatif, sehingga hasilnya tidak lagi sah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 ketaksamaan dari "
        "teorema nilai rata-rata.",
    ),
    s(
        "Membaca ketaksamaan sebagai jaminan ketelitian",
        "Pembaca mampu memakai ketaksamaan dari MVT untuk menjamin ketelitian sebuah hampiran, lalu menyatakan "
        "jaminan itu secara kuantitatif.",
        [
            "Penerapan ketaksamaan pada hampiran linear dan pada nilai fungsi",
            "Penyebutan angka jaminan, bukan perkiraan",
            "Contoh jaminan ketelitian hampiran sin x ≈ x",
        ],
        "Jaminan ketelitian adalah pernyataan bahwa hasil sebuah hampiran menyimpang tidak lebih dari angka "
        "tertentu. Ketaksamaan dari teorema nilai rata-rata memberi jaminan semacam itu.",
        "Pertama susun fungsi selisih antara nilai sebenarnya dan hampirannya, lalu batasi turunannya, kemudian "
        "kalikan dengan jarak untuk memperoleh jaminan, misalnya |sin x − x| ≤ x²/2 pada selang kecil.",
        "Contoh: untuk |x| ≤ 0,2 diperoleh |sin x − x| ≤ 0,02 sehingga hampiran sin x ≈ x menyimpang paling besar "
        "0,02. Latihan: jamin ketelitian hampiran e^x ≈ 1 + x untuk |x| ≤ 0,1.",
        "Pembahasan hanya memakai batas orde satu; batas yang lebih tajam untuk hampiran bertingkat memakai Bab "
        "11.",
        "Subbab ini memakai Subbab C dan menjadi bahan Bab 18.",
        "Menyebut jaminan tanpa angka, sehingga ketelitiannya tidak dapat diperiksa.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 jaminan ketelitian melalui "
        "ketaksamaan.",
    ),
    s(
        "Kasus batas: ketaksamaan yang gagal karena selang terlalu lebar",
        "Pembaca mampu menunjukkan ketaksamaan yang tetap sah tetapi menjadi terlalu longgar pada selang lebar, "
        "lalu menjelaskan akibatnya.",
        [
            "Contoh batas |sin x − x| ≤ x²/2 yang menjadi sangat longgar pada x besar",
            "Pembedaan ketaksamaan yang salah dan ketaksamaan yang longgar",
            "Kesimpulan bahwa ketaksamaan longgar tetap sah, tetapi kurang berguna",
        ],
        "Ketaksamaan longgar adalah ketaksamaan yang benar tetapi batasnya jauh lebih besar daripada kenyataan. "
        "Ketaksamaan semacam itu tetap sah dan tetap memberi jaminan, hanya jaminannya lemah.",
        "Pertama periksa kebenaran ketaksamaan, lalu bandingkan batasnya dengan nilai sebenarnya, kemudian "
        "simpulkan kegunaannya, misalnya |sin x − x| ≤ x²/2 memberi batas 0,5 pada x = 1 sedangkan selisih "
        "sebenarnya 0,1585.",
        "Contoh: pada x = 1 batas x²/2 = 0,5 sudah lebih besar daripada nilai |sin x| sendiri, sehingga jaminannya "
        "hampir tidak berguna. Latihan: periksa batas yang sama pada x = 0,5 dan nilai sebenarnya.",
        "Pembahasan berhenti pada satu contoh; pemilihan lebar selang yang wajar menjadi bahan Bab 16.",
        "Subbab ini menutup Bab 7 dan menegaskan bahwa ketaksamaan yang sah belum tentu berguna.",
        "Menyimpulkan ketaksamaan salah karena batasnya jauh dari kenyataan, padahal kesalahannya hanya pada "
        "kegunaan, bukan pada kebenaran.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 ketaksamaan yang longgar pada selang lebar.",
    ),
)
