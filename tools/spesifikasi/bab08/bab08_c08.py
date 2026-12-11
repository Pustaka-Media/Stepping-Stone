# -*- coding: utf-8 -*-
"""bab08_c08.py — Bab 8 Buku 08: Membuktikan Ketaksamaan dan Kemonotonan dengan MVT."""

from _umum import bab, s

BAB = bab(
    "Membuktikan Ketaksamaan dan Kemonotonan dengan MVT",
    "Bab ini memakai teorema nilai rata-rata untuk membuktikan ketaksamaan dan sifat naik-turun yang lazim "
    "muncul dalam analisis. Bab ini khusus membahas pembuktian ketaksamaan konkret dengan teorema nilai "
    "rata-rata, sedangkan bukti monoton tidak diulang di sini karena sudah ditetapkan pada bab berikutnya.",
    s(
        "Pola pembuktian ketaksamaan dengan fungsi bantu",
        "Pembaca mampu menyusun fungsi bantu untuk membuktikan sebuah ketaksamaan, lalu memakai turunannya untuk "
        "menetapkan tandanya.",
        [
            "Penyusunan fungsi bantu sebagai selisih kedua ruas",
            "Pemeriksaan nilai fungsi bantu di titik awal selang",
            "Contoh pembuktian e^x ≥ 1 + x melalui f(x) = e^x − 1 − x",
        ],
        "Fungsi bantu adalah fungsi yang dibentuk dari selisih kedua ruas ketaksamaan. Bila fungsi bantu bernilai "
        "nol di titik awal dan turunannya tidak negatif sesudahnya, ketaksamaannya terbukti.",
        "Pertama susun fungsi bantu sebagai selisih ruas kiri dan ruas kanan, lalu hitung nilainya di titik awal, "
        "kemudian periksa tanda turunannya, misalnya e^x − 1 − x bernilai 0 di x = 0 dengan turunan e^x − 1 ≥ 0.",
        "Contoh: f(x) = e^x − 1 − x bernilai 0 di x = 0 dan naik sesudahnya karena f′(x) = e^x − 1 ≥ 0, sehingga "
        "e^x ≥ 1 + x untuk x ≥ 0. Latihan: buktikan ln(1 + x) ≤ x dengan pola yang sama.",
        "Pembahasan tidak membahas ketaksamaan yang menuntut lebih dari satu fungsi bantu; pola dasarnya sama dan "
        "tidak ditambah di sini.",
        "Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi pola Subbab B sampai E.",
        "Menyusun fungsi bantu dengan urutan terbalik, sehingga tanda turunannya menjadi berlawanan dan "
        "kesimpulannya terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 pembuktian "
        "ketaksamaan dengan turunan.",
    ),
    s(
        "Pembuktian ketaksamaan melalui nilai rata-rata",
        "Pembaca mampu membuktikan ketaksamaan dengan menerapkan teorema nilai rata-rata pada dua titik, lalu "
        "membatasi turunannya.",
        [
            "Penerapan MVT pada [0, x] atau [1, 1 + x]",
            "Pembatasan turunan pada titik c yang dijamin ada",
            "Contoh pembuktian √(1 + x) ≤ 1 + x/2 untuk x ≥ 0",
        ],
        "Pembuktian melalui nilai rata-rata adalah cara menyimpulkan ketaksamaan dari hubungan f(x) − f(0) = "
        "f′(c)x. Karena c hanya dijamin ada, kesimpulannya diperoleh dengan membatasi f′(c).",
        "Pertama terapkan MVT pada selang yang sesuai, lalu batasi f′(c) dengan nilai terbesarnya, kemudian "
        "susun ketaksamaannya, misalnya √(1 + x) memberi 1/(2√(1 + c)) ≤ 1/2.",
        "Contoh: dari MVT pada √(1 + x) diperoleh √(1 + x) − 1 = x/(2√(1 + c)) ≤ x/2 sehingga √(1 + x) ≤ 1 + x/2. "
        "Latihan: buktikan sin x ≤ x untuk x ≥ 0 dengan cara ini.",
        "Pembahasan hanya memakai MVT sekali; ketaksamaan yang menuntut penerapan berulang tidak dibahas karena "
        "jarang dipakai pada tingkat ini.",
        "Subbab ini memakai Bab 7 Subbab A dan menjadi bahan Subbab C.",
        "Memakai nilai f′ di titik ujung sebagai batas, padahal c berada di dalam selang dan batas harus berlaku "
        "untuk semua kemungkinan c.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 pembuktian ketaksamaan melalui nilai "
        "rata-rata.",
    ),
    s(
        "Ketaksamaan yang membandingkan dua fungsi berbeda",
        "Pembaca mampu membandingkan dua fungsi berbeda pada satu selang melalui fungsi bantu, lalu menetapkan "
        "fungsi mana yang lebih besar.",
        [
            "Penyusunan fungsi bantu dari selisih dua fungsi berbeda",
            "Pemeriksaan titik potong kedua fungsi sebagai titik awal",
            "Contoh perbandingan x dan sin x pada [0, π/2]",
        ],
        "Perbandingan dua fungsi adalah penetapan fungsi mana yang lebih besar pada suatu selang. Caranya sama "
        "dengan pembuktian ketaksamaan, hanya saja kedua ruasnya berupa fungsi yang berbeda.",
        "Pertama cari titik potong kedua fungsi, lalu susun fungsi bantu dari selisihnya, kemudian periksa tanda "
        "turunannya, misalnya sin x ≤ x pada [0, π/2] karena turunan x − sin x adalah 1 − cos x ≥ 0.",
        "Contoh: pada [0, π/2] berlaku sin x ≤ x dengan kesamaan hanya di x = 0, dan pada selang yang sama x ≤ tan "
        "x. Latihan: bandingkan ln x dan √x pada [1, 4].",
        "Pembahasan berbatas pada dua fungsi yang berpapasan di satu titik; perbandingan yang berpapasan di "
        "beberapa titik diperiksa per penggal dan tidak dirinci di sini.",
        "Subbab ini memakai Subbab A dan B dan menjadi bahan Subbab D.",
        "Menyimpulkan satu fungsi selalu lebih besar setelah memeriksa satu titik, padahal urutannya dapat "
        "berbalik di tempat lain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 perbandingan dua fungsi dengan "
        "turunan.",
    ),
    s(
        "Kemonotonan sebagai akibat langsung teorema nilai rata-rata",
        "Pembaca mampu memakai teorema nilai rata-rata untuk menjelaskan mengapa tanda turunan menentukan arah "
        "fungsi, lalu menuliskannya sebagai alasan yang singkat.",
        [
            "Alasan: f(b) − f(a) = f′(c)(b − a) dengan c di antara a dan b",
            "Akibat tanda turunan positif pada kenaikan fungsi",
            "Contoh f(x) = x + sin x yang naik tegas",
        ],
        "Kemonotonan sebagai akibat MVT adalah hubungan langsung antara tanda turunan dan arah fungsi. Bila f′ > 0 "
        "di seluruh selang, maka f(b) − f(a) selalu positif untuk b > a.",
        "Pertama periksa tanda f′ pada selang, lalu pakai MVT untuk menyimpulkan arah fungsi, kemudian periksa "
        "kasus khusus ketika f′ nol di beberapa titik, misalnya x + sin x naik tegas walaupun f′ nol di titik "
        "tertentu.",
        "Contoh: f(x) = x + sin x mempunyai f′(x) = 1 + cos x ≥ 0 yang nol hanya di titik terpisah, sehingga f naik "
        "tegas. Latihan: jelaskan mengapa x³ naik tegas walaupun f′(0) = 0.",
        "Pembuktian monoton secara menyeluruh sudah ditetapkan pada Bab 10; di sini teorema nilai rata-rata hanya "
        "dipakai sebagai alasan singkat, dan pembahasan tuntasnya tidak diulang.",
        "Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menyerahkan pembahasan tuntasnya kepada Bab 10.",
        "Menyimpulkan fungsi tidak naik karena turunannya nol di satu titik, padahal fungsi dapat tetap naik "
        "tegas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 kemonotonan "
        "melalui teorema nilai rata-rata.",
    ),
    s(
        "Kasus batas: ketaksamaan yang hanya berlaku pada satu sisi titik",
        "Pembaca mampu menunjukkan ketaksamaan yang berlaku hanya untuk x ≥ 0 atau hanya untuk x ≤ 0, lalu "
        "menjelaskan sebabnya.",
        [
            "Contoh e^x ≥ 1 + x yang berlaku di semua x tetapi pembuktiannya berbeda per sisi",
            "Contoh ln(1 + x) ≤ x yang hanya berlaku untuk x > −1",
            "Peran titik awal selang pada arah ketaksamaan",
        ],
        "Ketaksamaan satu sisi adalah ketaksamaan yang arah dan keberlakuannya bergantung pada sisi titik awal. "
        "Sebabnya, fungsi bantu hanya bernilai nol di satu titik dan arah naiknya berbeda di kedua sisi.",
        "Pertama tentukan titik awal yang menjadi tempat kesamaan, lalu periksa tanda turunan di setiap sisi, "
        "kemudian nyatakan keberlakuan ketaksamaannya per sisi, misalnya ln(1 + x) ≤ x hanya untuk x > −1 karena "
        "domainnya.",
        "Contoh: ln(1 + x) ≤ x berlaku untuk x > −1 dan kesamaannya hanya di x = 0, sedangkan e^x ≥ 1 + x berlaku "
        "untuk semua x. Latihan: tentukan selang keberlakuan sin x ≤ x dan jelaskan.",
        "Pembahasan berhenti pada penentuan selang; penggambaran daerah keberlakuannya memakai kaidah Buku 06 dan "
        "tidak diulang.",
        "Subbab ini menutup Bab 8 dan menyiapkan Bab 9.",
        "Menuliskan ketaksamaan tanpa selang keberlakuannya, sehingga pernyataannya menjadi salah di luar selang "
        "itu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 keberlakuan ketaksamaan per sisi.",
    ),
)
