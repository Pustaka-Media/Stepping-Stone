# -*- coding: utf-8 -*-
"""bab09_c20.py — Bab 20 Buku 09: Studi Kasus Menyusun Antiturunan Langkah demi Langkah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Menyusun Antiturunan Langkah demi Langkah",
    "Bab terakhir ini menyatukan seluruh isi buku pada satu rangkaian kasus. Setiap kasus disusun dengan urutan "
    "tetap, diperiksa, lalu dilaporkan dalam bentuk yang dapat dibaca orang lain.",
    s(
        "Kasus satu: integran polinomial dengan campuran bentuk",
        "Pembaca mampu menyusun antiturunan polinomial campuran melalui linearitas, lalu melaporkan hasil beserta "
        "pemeriksaannya.",
        [
            "Urutan: sederhanakan, pecah suku, integrasikan, periksa",
            "Penggabungan aturan pangkat dan bentuk akar",
            "Kasus integran 3x⁴ − √x + 2/x",
        ],
        "Integran campuran diselesaikan dengan memecahnya menjadi suku-suku yang masing-masing termasuk bentuk dasar. "
        "Laporan singkat memuat aturan yang dipakai untuk setiap suku.",
        "Pertama tulis ulang setiap suku ke bentuk pangkat, lalu integrasikan suku demi suku, kemudian periksa hasil "
        "dengan penurunan, misalnya √x menjadi x^{1/2}.",
        "Contoh: ∫(3x⁴ − √x + 2/x) dx = 3x⁵/5 − (2/3)x^{3/2} + 2 ln|x| + C. Latihan: kerjakan kasus yang sama tanpa "
        "suku 2/x.",
        "Pembahasan tidak menambah aturan baru; seluruh aturan yang dipakai sudah dibahas pada Bab 3 sampai Bab 9.",
        "Subbab ini memakai Bab 3 Subbab A dan Bab 11 Subbab A dan menjadi kasus pembuka.",
        "Melewatkan satu suku karena bentuknya berbeda, sehingga hasilnya tidak lengkap walaupun setiap suku benar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 latihan terpadu.",
    ),
    s(
        "Kasus dua: integran trigonometri yang memerlukan penulisan ulang",
        "Pembaca mampu memilih identitas yang tepat, menuliskan ulang integran, lalu mengintegrasikan hasilnya.",
        [
            "Pemilihan identitas berdasarkan bentuk integran",
            "Pemeriksaan hasil melalui penurunan",
            "Kasus ∫(sin²x + tan²x) dx",
        ],
        "Integran trigonometri gabungan sering memerlukan dua identitas berbeda dalam satu soal. Pemilihan identitas "
        "dilakukan per suku agar setiap suku berubah menjadi bentuk dasar.",
        "Pertama pilih identitas untuk setiap suku, lalu integrasikan hasilnya, kemudian periksa dengan penurunan, "
        "misalnya sin²x memakai sudut ganda.",
        "Contoh: ∫(sin²x + tan²x) dx = x/2 − sin(2x)/4 + tan x − x + C yang disederhanakan menjadi tan x − x/2 − "
        "sin(2x)/4 + C. Latihan: kerjakan ∫(cos²x + cot²x) dx.",
        "Pembahasan tidak membahas pangkat tiga atau lebih; bentuk itu diserahkan ke Buku 11 Bab 4.",
        "Subbab ini memakai Bab 7 Subbab A dan C dan menjadi kasus kedua.",
        "Memakai identitas yang sama untuk kedua suku, sehingga salah satu suku tidak berubah menjadi bentuk dasar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 latihan terpadu trigonometri.",
    ),
    s(
        "Kasus tiga: nilai awal pada model sederhana",
        "Pembaca mampu menyusun antiturunan dari laju yang diketahui, menetapkan konstanta dari data awal, lalu "
        "menafsirkan hasilnya.",
        [
            "Empat langkah nilai awal pada konteks nyata",
            "Tafsiran konstanta pada hasil",
            "Kasus laju pendinginan sederhana",
        ],
        "Model sederhana memberi laju perubahan sebagai fungsi waktu. Antiturunan laju itu menghasilkan besaran "
        "kumulatif, dan data awal menetapkan titik mulainya.",
        "Pertama integrasikan laju, lalu pakai data awal, kemudian tafsirkan hasilnya, misalnya laju 4t dengan suhu "
        "awal 20.",
        "Contoh: laju perubahan suhu 4t derajat per menit dengan suhu awal 20 derajat memberi T(t) = 2t² + 20. Latihan: "
        "tentukan T bila laju 6t dan suhu awal 15.",
        "Pembahasan tidak membahas model pendinginan eksponensial; model itu memerlukan Buku 35 Bab 2.",
        "Subbab ini memakai Bab 17 Subbab A dan C dan menjadi kasus ketiga.",
        "Mengabaikan satuan data awal, sehingga konstanta hasilnya tidak dapat ditafsirkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 model nilai awal.",
    ),
    s(
        "Kasus empat: antiturunan sepotong yang harus disambung",
        "Pembaca mampu menyusun antiturunan fungsi sepotong, menyambungnya, lalu memeriksa hasilnya per cabang.",
        [
            "Pembukaan nilai mutlak dan penyambungan cabang",
            "Pemeriksaan per cabang dan di titik sambung",
            "Kasus ∫|2x − 4| dx",
        ],
        "Antiturunan sepotong memerlukan penyambungan agar hasilnya kontinu. Pemeriksaan dilakukan per cabang, lalu "
        "diperiksa sekali lagi di titik sambung.",
        "Pertama buka nilai mutlaknya, lalu integrasikan setiap cabang, kemudian sambungkan dan periksa, misalnya "
        "|2x − 4| berganti tanda di x = 2.",
        "Contoh: ∫|2x − 4| dx = (2x − 4)|2x − 4|/4 + C, yang sama dengan −(x − 2)² + 2 pada x < 2 dan (x − 2)² + 2 pada "
        "x ≥ 2. Latihan: kerjakan ∫|x + 3| dx.",
        "Pembahasan tidak membahas nilai mutlak bertingkat; bentuk itu dibuka dari dalam ke luar.",
        "Subbab ini memakai Bab 12 Subbab A dan B dan menjadi kasus keempat.",
        "Menyambung cabang dengan menebak konstanta, sehingga hasilnya meloncat atau tidak memenuhi data.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 latihan antiturunan sepotong.",
    ),
    s(
        "Kasus lima: memeriksa hasil yang tampak berbeda",
        "Pembaca mampu memeriksa dua hasil yang tampak berbeda, lalu menyimpulkan kesetaraannya melalui selisih "
        "konstanta.",
        [
            "Pemeriksaan melalui pengurangan dan penurunan selisih",
            "Penyusunan kalimat kesimpulan yang tepat",
            "Kasus dua antiturunan sin x cos x",
        ],
        "Dua hasil yang berbeda bentuk dapat sama sampai konstanta. Pemeriksaan selisih menunjukkan kesetaraan itu "
        "tanpa perlu menyamakan bentuk keduanya.",
        "Pertama kurangkan kedua hasil, lalu turunkan selisihnya, kemudian simpulkan apakah selisih itu konstanta, "
        "misalnya sin²x/2 dan −cos²x/2.",
        "Contoh: sin²x/2 dan −cos²x/2 berbeda dengan konstanta ½, sehingga keduanya sah. Latihan: periksa kesetaraan "
        "−cos 2x/4 dan sin²x/2 − ¼.",
        "Pembahasan tidak membahas pembuktian identitas; identitas yang dipakai diambil dari buku trigonometri.",
        "Subbab ini memakai Bab 16 Subbab F dan menjadi kasus kelima.",
        "Menyimpulkan salah satu hasil salah karena bentuknya berbeda, sehingga pekerjaan yang benar dibuang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 kesetaraan bentuk "
        "antiturunan.",
    ),
    s(
        "Kasus enam: membaca tabel dengan syarat dan mengembalikan peubah",
        "Pembaca mampu mencocokkan integran dengan tabel, menyesuaikan konstanta, lalu mengembalikan hasil ke peubah "
        "asal.",
        [
            "Urutan: tulis ulang, cocokkan, sesuaikan, kembalikan",
            "Pencatatan syarat yang menyertai baris tabel",
            "Kasus ∫dx/(9x² + 4)",
        ],
        "Pembacaan tabel yang benar memerlukan penulisan ulang, penyesuaian konstanta, dan pengembalian peubah. Syarat "
        "pada baris tabel ikut dicatat sebagai bagian hasil.",
        "Pertama tuliskan integran ke bentuk baku, lalu cocokkan dengan baris tabel, kemudian sesuaikan dan kembalikan, "
        "misalnya 9x² + 4 ditulis 9(x² + 4/9).",
        "Contoh: ∫dx/(9x² + 4) = (1/6) arctan(3x/2) + C. Latihan: kerjakan ∫dx/(16x² + 1).",
        "Pembahasan tidak membahas baris tabel yang memerlukan substitusi trigonometri; baris itu ada pada Buku 11.",
        "Subbab ini memakai Bab 19 Subbab A sampai C dan menjadi kasus keenam.",
        "Melaporkan hasil dalam peubah bantu tanpa dikembalikan, sehingga jawaban tidak menjawab soal.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 latihan tabel terpadu.",
    ),
    s(
        "Laporan akhir dan daftar periksa penyerahan",
        "Pembaca mampu menyusun laporan antiturunan yang lengkap, lalu memeriksanya dengan daftar periksa sebelum "
        "diserahkan.",
        [
            "Enam butir daftar periksa penyerahan",
            "Susunan laporan: soal, langkah, hasil, pemeriksaan, syarat",
            "Kasus laporan lengkap untuk satu soal campuran",
        ],
        "Laporan antiturunan yang lengkap memuat soal, langkah, hasil, pemeriksaan, dan syarat domain. Daftar periksa "
        "membuat penyerahan dapat diperiksa sebelum dibaca orang lain.",
        "Pertama tuliskan soal, lalu langkah dan hasil, kemudian pemeriksaan dan syarat, misalnya laporan untuk "
        "∫(x + 1)³ dx mencantumkan pemeriksaan penurunan.",
        "Contoh: laporan untuk ∫(x + 1)³ dx memuat hasil (x + 1)⁴/4 + C dan pemeriksaan turunannya. Latihan: susun "
        "laporan lengkap untuk ∫3x²(2x³ + 1)⁴ dx.",
        "Pembahasan tidak menetapkan format baku penulisan; susunan yang dianjurkan bersifat praktis.",
        "Subbab ini menutup Bab 20 dan menutup Buku 09 secara keseluruhan.",
        "Menyerahkan laporan tanpa daftar periksa, sehingga syarat domain dan konstanta sering tertinggal.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 pedoman penulisan jawaban antiturunan.",
    ),
)
