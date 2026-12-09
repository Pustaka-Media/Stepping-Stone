# -*- coding: utf-8 -*-
"""bab07_c08.py — Bab 8 Buku 07: Cabang Utama Invers Trigonometri dan Pemilihannya."""

from _umum import bab, s

BAB = bab(
    "Cabang Utama Invers Trigonometri dan Pemilihannya",
    "Bab ini menetapkan cabang utama arcsin, arccos, dan arctan dengan logika pemisahan cabang yang sama "
    "seperti fungsi invers lain, yaitu memilih satu selang tempat fungsi asalnya satu-satu. Pemilihan itu "
    "bukan kesepakatan sewenang-wenang, melainkan akibat dari kebutuhan agar nilai inversnya tunggal.",
    s(
        "Masalah banyak nilai pada invers trigonometri",
        "Pembaca mampu menjelaskan mengapa sin, cos, dan tan tidak memiliki invers pada seluruh domainnya, "
        "lalu menyebut akibatnya pada penulisan nilai invers.",
        [
            "Sifat periodik yang membuat setiap keluaran muncul berkali-kali",
            "Contoh sin(π/6) = sin(5π/6) = 0,5 sebagai sumber banyak nilai",
            "Kebutuhan memilih satu jawaban agar invers menjadi fungsi",
        ],
        "Banyak nilai adalah keadaan ketika satu keluaran fungsi trigonometri berasal dari tak hingga "
        "banyak masukan. Akibatnya inversnya tidak dapat ditulis sebagai fungsi tanpa pembatasan.",
        "Pertama tunjukkan dua masukan berbeda yang menghasilkan keluaran sama, lalu jelaskan bahwa invers "
        "harus memilih satu di antaranya, kemudian tetapkan perlunya pembatasan domain, misalnya sin(π/6) = "
        "sin(5π/6) = 0,5.",
        "Contoh: sin x = 0,5 dipenuhi x = π/6, 5π/6, 13π/6, dan seterusnya, sehingga penulisan arcsin(0,5) "
        "harus menunjuk satu nilai saja. Latihan: sebutkan tiga nilai x yang memenuhi cos x = 0,5.",
        "Pembahasan tidak mengulang sifat periodik yang sudah dibahas pada Buku 02 Bab 14; di sini yang "
        "ditekankan adalah akibatnya pada invers.",
        "Subbab ini memakai Bab 2 Subbab E dan menjadi dasar Subbab B sampai E.",
        "Menuliskan arcsin(0,5) = π/6 + 2kπ sebagai jawaban tunggal, padahal bentuk itu memuat tak hingga "
        "nilai sehingga bukan fungsi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 masalah "
        "banyak nilai pada invers trigonometri.",
    ),
    s(
        "Selang cabang utama arcsin dan arccos",
        "Pembaca mampu menyebut selang cabang utama arcsin dan arccos beserta daerah hasilnya, lalu "
        "memakainya untuk menghitung nilai invers.",
        [
            "Cabang utama arcsin pada [−π/2, π/2] dengan daerah hasil yang sama",
            "Cabang utama arccos pada [0, π] dengan daerah hasil [0, π]",
            "Contoh arcsin(0,5) = π/6 dan arccos(0,5) = π/3",
        ],
        "Cabang utama adalah selang pilihan tempat fungsi trigonometri satu-satunya yang dipakai untuk "
        "mendefinisikan inversnya. Untuk arcsin selangnya [−π/2, π/2], dan untuk arccos selangnya [0, π].",
        "Pertama tentukan nilai sinus atau kosinus yang diberikan, lalu cari sudut di dalam selang cabang "
        "utama yang menghasilkan nilai itu, kemudian tuliskan hasilnya, misalnya arcsin(0,5) = π/6 karena "
        "π/6 berada di [−π/2, π/2].",
        "Contoh: arcsin(−0,5) = −π/6 sedangkan arccos(−0,5) = 2π/3, karena masing-masing dipilih di dalam "
        "selang cabang utamanya. Latihan: hitung arcsin(√2/2) dan arccos(−1).",
        "Pembahasan tidak menurunkan sifat-sifat lanjut fungsi invers trigonometri seperti identitas jumlah; "
        "identitas itu dibahas sejauh diperlukan pada Bab 13.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D.",
        "Menjawab arccos(0,5) dengan −π/3 karena itu juga bernilai kosinus 0,5, padahal nilai itu di luar "
        "selang cabang utama.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 selang cabang utama invers "
        "trigonometri.",
    ),
    s(
        "Selang cabang utama arctan dan batasnya",
        "Pembaca mampu menyebut cabang utama arctan beserta batas nilai di kejauhan, lalu menjelaskan "
        "mengapa batas itu berupa asimtot.",
        [
            "Cabang utama arctan pada (−π/2, π/2) dengan daerah hasil yang sama",
            "Batas arctan menuju ±π/2 ketika x menuju ±∞",
            "Contoh arctan(1) = π/4 dan arctan(−√3) = −π/3",
        ],
        "Cabang utama arctan adalah selang (−π/2, π/2), yaitu selang tempat tangen naik tegas dari −∞ ke ∞. "
        "Karena tangen tidak pernah mencapai ±π/2, nilai arctan hanya mendekati kedua batas itu.",
        "Pertama cari sudut di dalam (−π/2, π/2) yang tangennya sama dengan nilai yang diberikan, lalu "
        "tuliskan hasilnya, kemudian periksa tanda hasilnya sesuai tanda masukannya, misalnya arctan(1) = "
        "π/4.",
        "Contoh: arctan(1000) ≈ 1,5698 yang sangat dekat ke π/2 ≈ 1,5708 tetapi tidak pernah mencapainya. "
        "Latihan: hitung arctan(0) dan arctan(−1).",
        "Pembahasan tidak mengulang sifat asimtot fungsi tangen yang sudah dibahas pada Buku 02 Bab 14; "
        "batas nilai arctan di sini dipakai sebagai bahan pemeriksaan grafik pada Bab 19.",
        "Subbab ini memakai Subbab B sebagai pembanding dan menjadi bahan Subbab D.",
        "Menyimpulkan arctan(∞) = π/2 sebagai nilai yang dicapai, padahal nilai itu hanya didekati sehingga "
        "grafiknya berasimtot.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.4 cabang utama arctan dan "
        "batasnya.",
    ),
    s(
        "Membaca nilai invers trigonometri pada segitiga dan lingkaran satuan",
        "Pembaca mampu membaca nilai invers trigonometri melalui segitiga siku-siku dan lingkaran satuan, "
        "lalu memeriksa kesesuaiannya dengan selang cabang utama.",
        [
            "Pembacaan arcsin sebagai sudut dalam segitiga siku-siku",
            "Pemeriksaan melalui lingkaran satuan untuk tanda sudut negatif",
            "Contoh arcsin(3/5) sebagai sudut dengan sisi depan 3 dan sisi miring 5",
        ],
        "Pembacaan geometri adalah cara menafsirkan nilai invers trigonometri sebagai sudut pada segitiga "
        "siku-siku atau pada lingkaran satuan. Cara ini memudahkan pemeriksaan tanda dan letak kuadran.",
        "Pertama gambar segitiga atau lingkaran satuan yang sesuai nilainya, lalu tandai sudutnya, kemudian "
        "periksa apakah sudut itu berada di selang cabang utama, misalnya arcsin(3/5) adalah sudut lancar "
        "dengan sin = 3/5.",
        "Contoh: arcsin(3/5) ≈ 0,6435 rad ≈ 36,87 derajat, dan arccos(−3/5) ≈ 2,2143 rad ≈ 126,87 derajat "
        "karena berada di kuadran kedua. Latihan: baca arctan(3/4) melalui segitiga dan nyatakan dalam "
        "derajat.",
        "Pembacaan ini hanya sebagai alat bantu; nilai tepatnya tetap ditulis dalam bentuk π atau dinyatakan "
        "sebagai perbandingan sisi, bukan sebagai desimal panjang.",
        "Subbab ini memakai perbandingan trigonometri Buku 02 Bab 14 dan menjadi bahan Bab 10.",
        "Membaca arcsin(3/5) sebagai sudut di kuadran kedua, sehingga tandanya menjadi salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 penafsiran "
        "geometri nilai invers trigonometri.",
    ),
    s(
        "Kasus batas: nilai di luar daerah hasil fungsi asal",
        "Pembaca mampu menjelaskan mengapa arcsin(2) dan arccos(−1,5) tidak terdefinisi, lalu membedakannya "
        "dari nilai yang terdefinisi tetapi tidak lazim.",
        [
            "Daerah hasil sin dan cos yang terbatas pada [−1, 1]",
            "Contoh arcsin(2) yang tidak terdefinisi pada bilangan nyata",
            "Pembedaan nilai tak terdefinisi dari nilai yang hanya sukar dihitung",
        ],
        "Nilai di luar daerah hasil adalah masukan yang tidak pernah dihasilkan fungsi asalnya. Karena sin "
        "dan cos hanya bernilai antara −1 dan 1, inversnya tidak terdefinisi untuk masukan di luar selang "
        "itu.",
        "Pertama periksa apakah masukan berada di dalam daerah hasil fungsi asal, lalu bila tidak nyatakan "
        "tidak terdefinisi, kemudian bila ya hitung seperti biasa, misalnya arcsin(2) tidak terdefinisi "
        "karena 2 > 1.",
        "Contoh: arcsin(2) dan arccos(−1,5) tidak terdefinisi pada bilangan nyata, sedangkan arctan(2) "
        "terdefinisi karena daerah hasil tangen mencakup semua bilangan. Latihan: tentukan mana yang "
        "terdefinisi antara arccos(1,01) dan arctan(100).",
        "Pembahasan tidak memasukkan bilangan kompleks sebagai jawaban alternatif; seluruh pembahasan "
        "dibatasi pada bilangan nyata.",
        "Subbab ini menutup Bab 8 dan menyiapkan turunan fungsi invers pada Bab 9.",
        "Memaksakan nilai arcsin(2) dengan membalik rumus, sehingga muncul sudut yang sinusnya tidak "
        "mungkin 2.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 daerah hasil dan batas nilai invers "
        "trigonometri.",
    ),
)
