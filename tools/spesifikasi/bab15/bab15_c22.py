# -*- coding: utf-8 -*-
"""bab15_c22.py — Bab 22 Buku 15: Jembatan ke Turunan Parsial: Pertanyaan Laju pada Permukaan."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 laju perubahan."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial sebagai jembatan."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 fungsi dua peubah "
S_03 += "sebagai persiapan laju."
S_04 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.2 laju pada satu arah."
S_05 = "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.3 kemiringan pada satu arah."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 pertanyaan laju tanpa "
S_06 += "jawaban."

BAB = bab(
    "Jembatan ke Turunan Parsial: Pertanyaan Laju pada Permukaan",
    "Bab ini menutup buku dengan pertanyaan yang belum dijawab: seberapa cepat nilai fungsi dua peubah berubah ketika "
    "satu peubahnya bergerak. Pertanyaan itu disiapkan dengan taksiran selisih, lalu diserahkan ke Buku 16.",
    "Tanpa rumus turunan parsial dan tanpa aturan rantai; bab ini hanya menyiapkan pertanyaan dan taksiran selisih yang "
    "menjadi jawabannya di Buku 16.",
    s(
        "Pertanyaan laju pada satu arah",
        "Pembaca mampu merumuskan pertanyaan laju perubahan nilai fungsi dua peubah ketika satu peubahnya berubah, lalu "
        "menyebutkan alat yang akan menjawabnya.",
        [
            "Perubahan nilai saat x bergerak dengan y tetap",
            "Perubahan nilai saat y bergerak dengan x tetap",
            "Alat penjawab: turunan parsial pada Buku 16",
        ],
        "Nilai fungsi dua peubah dapat berubah karena x bergerak, karena y bergerak, atau karena keduanya bergerak. "
        "Pertanyaan laju pada satu arah karena itu perlu menyebut arah mana yang bergerak.",
        "Pertama tetapkan peubah yang bergerak, lalu hitung perubahan nilainya, kemudian bandingkan dengan perubahan pada "
        "arah lain, misalnya f(x, y) = x² + y² berubah 5 satuan saat x bergerak dari 1 ke 3 dengan y = 0.",
        "Contoh: f(x, y) = x² + y² berubah dari 1 ke 9 ketika x bergerak dari 1 ke 3 dengan y = 0, yaitu 8 satuan. "
        "Latihan: hitung perubahan f(x, y) = x² + y² ketika y bergerak dari 1 ke 3 dengan x = 0.",
        "Pembahasan tidak memakai notasi turunan; seluruh pertanyaan laju dinyatakan sebagai perubahan nilai pada "
        "selang tertentu.",
        "Subbab ini memakai fungsi dua peubah Bab 4 dan grafik permukaan Bab 5.",
        "Menghitung perubahan dengan kedua peubah bergerak sekaligus, padahal pertanyaannya hanya tentang satu arah.",
        S_01,
    ),
    s(
        "Taksiran selisih sebagai jawaban sementara",
        "Pembaca mampu menaksir laju perubahan dengan selisih dua nilai fungsi, lalu menyebutkan batas ketelitiannya.",
        [
            "Selisih nilai dibagi selisih masukan",
            "Ketergantungan taksiran pada lebar selang",
            "Contoh f(x, y) = x² pada selang 1 sampai 2 dan 1 sampai 1,5",
        ],
        "Taksiran laju perubahan dihitung sebagai selisih nilai fungsi dibagi selisih masukannya. Taksiran itu bergantung "
        "pada lebar selang, sehingga dua selang berbeda dapat memberi hasil berbeda.",
        "Pertama hitung dua nilai fungsi, lalu bagi selisihnya dengan selisih masukannya, kemudian bandingkan dua lebar "
        "selang, misalnya x² pada 1 sampai 2 memberi 3 dan pada 1 sampai 1,5 memberi 2,5.",
        "Contoh: f(x, y) = x² berubah dengan taksiran 3 pada selang 1 sampai 2 dan 2,5 pada selang 1 sampai 1,5 dengan "
        "y tetap. Latihan: taksir laju f(x, y) = x² pada selang 2 sampai 3.",
        "Pembahasan tidak membahas limit selisih; limit itu menjadi cara membangun turunan parsial pada Buku 16.",
        "Subbab ini memakai Subbab A dan selisih fungsi Buku 01 Bab 11.",
        "Menyimpulkan laju dari satu selang lebar lalu menganggapnya berlaku untuk semua selang.",
        S_02,
    ),
    s(
        "Arah dengan perubahan tercepat yang belum terjawab",
        "Pembaca mampu menunjukkan bahwa laju perubahan berbeda menurut arah, lalu menyebutkan pertanyaan yang belum "
        "dijawab buku ini.",
        [
            "Perbandingan laju pada beberapa arah",
            "Arah dengan perubahan tercepat",
            "Pertanyaan terbuka: arah tercepat dijawab gradien pada Buku 17",
        ],
        "Laju perubahan fungsi dua peubah berbeda menurut arah geraknya. Arah dengan perubahan tercepat belum dapat "
        "ditentukan dengan alat bab ini, dan pertanyaan itu dijawab oleh gradien pada Buku 17.",
        "Pertama hitung laju pada dua arah berbeda, lalu bandingkan, kemudian catat arah yang perubahannya lebih cepat, "
        "misalnya f(x, y) = x² + 4y² berubah lebih cepat pada arah y.",
        "Contoh: f(x, y) = x² + 4y² berubah 1 satuan per satuan pada arah x dan 4 satuan per satuan pada arah y di "
        "sekitar titik asal. Latihan: bandingkan laju f(x, y) = 9x² + y² pada kedua arah di sekitar titik asal.",
        "Pembahasan tidak menentukan arah tercepat secara umum; penentuan itu memerlukan gradien dan menjadi bahan "
        "Buku 17.",
        "Subbab ini memakai Subbab A dan B serta menyiapkan Buku 17.",
        "Menganggap laju pada arah x selalu sama dengan laju pada arah y karena rumusnya tampak serupa.",
        S_03,
    ),
    s(
        "Membaca pertanyaan laju dari soal cerita",
        "Pembaca mampu menerjemahkan soal cerita menjadi pertanyaan laju pada satu arah, lalu memilih data yang "
        "diperlukan.",
        [
            "Penetapan besaran yang bergerak",
            "Penetapan besaran yang dianggap tetap",
            "Contoh biaya produksi dua jenis barang",
        ],
        "Soal cerita tentang laju memuat besaran yang bergerak dan besaran yang dianggap tetap. Pertanyaan lajunya "
        "dinyatakan sebagai perubahan satu besaran terhadap besaran lain dengan sisanya tetap.",
        "Pertama tandai besaran yang bergerak, lalu tandai yang tetap, kemudian rumuskan pertanyaannya, misalnya biaya "
        "C(x, y) yang berubah terhadap x dengan y tetap.",
        "Contoh: biaya C(x, y) = 3x + 5y berubah 3 satuan untuk setiap tambahan satu satuan x bila y tetap. Latihan: "
        "tentukan perubahan C(x, y) = 2x + 7y bila y bertambah satu satuan.",
        "Pembahasan tidak membahas soal dengan lebih dari dua besaran bergerak; bentuk itu dipecah menjadi beberapa "
        "pertanyaan satu arah.",
        "Subbab ini memakai Subbab A sampai C dan fungsi dua peubah Bab 4.",
        "Mengubah kedua besaran sekaligus sehingga perubahan yang dilaporkan bukan laju pada satu arah.",
        S_04,
    ),
    s(
        "Menyiapkan notasi untuk Buku 16",
        "Pembaca mampu menuliskan pertanyaan laju dalam bentuk notasi yang akan dipakai Buku 16, lalu menjelaskan arti "
        "tiap lambangnya.",
        [
            "Lambang laju terhadap x dan terhadap y",
            "Arti peubah yang dianggap tetap",
            "Contoh penulisan laju f(x, y) = x² + y²",
        ],
        "Pertanyaan laju pada satu arah ditulis dengan lambang turunan terhadap peubah yang bergerak. Peubah lain "
        "dianggap tetap selama perubahan itu berlangsung.",
        "Pertama tentukan peubah yang bergerak, lalu tulis lambangnya, kemudian jelaskan peubah yang tetap, misalnya laju "
        "terhadap x ditulis dengan lambang turunan terhadap x dan y dianggap tetap.",
        "Contoh: laju f(x, y) = x² + y² terhadap x ditulis sebagai turunan terhadap x dengan y tetap, dan nilainya 2x. "
        "Latihan: tuliskan laju f(x, y) = x² + y² terhadap y dengan x tetap.",
        "Pembahasan tidak membahas aturan turunan secara rinci; aturan itu dibangun penuh pada Buku 16.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian jembatan.",
        "Menuliskan lambang turunan tanpa menyebut peubah yang tetap, sehingga artinya menjadi kabur.",
        S_05,
    ),
    s(
        "Daftar pertanyaan terbuka yang dijawab buku berikutnya",
        "Pembaca mampu menyusun daftar pertanyaan terbuka dari bab ini, lalu menyebutkan buku yang menjawab tiap "
        "pertanyaan.",
        [
            "Pertanyaan tentang laju pada satu arah",
            "Pertanyaan tentang arah perubahan tercepat",
            "Pertanyaan tentang nilai terbesar dan terkecil",
        ],
        "Bab ini meninggalkan tiga pertanyaan terbuka: laju pada satu arah, arah perubahan tercepat, dan nilai terbesar "
        "serta terkecil. Ketiganya dijawab berurutan pada Buku 16, Buku 17, dan Buku 18.",
        "Pertama kumpulkan pertanyaan yang belum terjawab, lalu kelompokkan menurut jenisnya, kemudian pasangkan dengan "
        "buku penjawabnya, misalnya arah tercepat dijawab Buku 17.",
        "Contoh: pertanyaan laju pada satu arah dijawab Buku 16, arah tercepat dijawab Buku 17, dan nilai terbesar "
        "dijawab Buku 18. Latihan: sebutkan buku yang menjawab pertanyaan luas daerah di bawah permukaan.",
        "Pembahasan tidak menjawab pertanyaan itu di bab ini; seluruhnya hanya dicatat sebagai persiapan.",
        "Subbab ini memakai seluruh bab dan menutup Buku 15.",
        "Menganggap pertanyaan laju sudah terjawab oleh taksiran selisih, sehingga jawaban Buku 16 terasa berlebihan.",
        S_06,
    ),
)
