# -*- coding: utf-8 -*-
"""bab09_c03.py — Bab 3 Buku 09: Linearitas: Penjumlahan dan Pengeluaran Konstanta."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Linearitas: Penjumlahan dan Pengeluaran Konstanta",
    "Bab ini menurunkan dua sifat yang membuat perhitungan antiturunan menjadi ringan: penjumlahan suku "
    "demi suku dan pengeluaran faktor konstan. Keduanya berlaku karena turunan memiliki sifat yang sama.",
    s(
        "Antiturunan jumlah sebagai jumlah antiturunan",
        "Pembaca mampu memecah integran yang berupa jumlah atau selisih menjadi suku-suku, lalu mengintegrasikan "
        "setiap suku secara terpisah.",
        [
            "Pemecahan jumlah dan selisih suku demi suku",
            "Satu konstanta untuk seluruh hasil, bukan satu konstanta per suku",
            "Contoh ∫(3x² − 4x + 5) dx",
        ],
        "Antiturunan jumlah dua fungsi sama dengan jumlah antiturunan masing-masing, dan aturan yang sama "
        "berlaku untuk selisih. Sifat ini mewarisi linearitas turunan pada Buku 04 Bab 3.",
        "Pertama pecah integran menjadi suku, lalu integrasikan setiap suku, kemudian gabungkan dan tulis satu "
        "konstanta, misalnya 3x² − 4x + 5 menghasilkan x³ − 2x² + 5x + C.",
        "Contoh: ∫(3x² − 4x + 5) dx = x³ − 2x² + 5x + C, dan turunannya kembali 3x² − 4x + 5. Latihan: "
        "hitung ∫(6x + 1) dx.",
        "Pembahasan tidak berlaku untuk hasil kali dan hasil bagi, karena keduanya tidak dapat dipecah dengan "
        "cara yang sama.",
        "Subbab ini memakai linearitas turunan Buku 04 Bab 3 dan menjadi dasar seluruh perhitungan berikutnya.",
        "Menuliskan konstanta pada setiap suku lalu menjumlahkannya, sehingga hasil memuat beberapa konstanta "
        "yang tidak diperlukan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 aturan jumlah.",
    ),
    s(
        "Mengeluarkan faktor konstanta dari tanda integral",
        "Pembaca mampu mengeluarkan faktor konstan dari integran, lalu menjelaskan mengapa faktor yang memuat "
        "peubah tidak boleh diperlakukan sama.",
        [
            "Konstanta boleh keluar dari tanda integral",
            "Faktor yang memuat peubah tidak boleh keluar",
            "Contoh ∫7x³ dx dan pembandingnya ∫x·x² dx",
        ],
        "Faktor yang tidak bergantung pada peubah integrasi bersifat konstan terhadap integrasi, sehingga boleh "
        "dipindahkan ke luar tanda integral. Faktor yang memuat peubah ikut berubah dan tidak boleh keluar.",
        "Pertama periksa apakah faktor memuat peubah integrasi, lalu keluarkan bila konstan, kemudian "
        "integrasikan sisanya, misalnya 7x³ menjadi 7 · x⁴/4.",
        "Contoh: ∫7x³ dx = 7x⁴/4 + C, sedangkan ∫x·x² dx tidak boleh ditulis x∫x² dx. Latihan: hitung "
        "∫(2/3)x⁵ dx.",
        "Pembahasan tidak membahas pengeluaran konstanta dari integran yang memuat parameter lain; perlakuan "
        "parameter itu sudah dibahas pada Bab 2 Subbab B.",
        "Subbab ini memakai Bab 2 Subbab B dan menjadi alat utama Bab 4 sampai Bab 9.",
        "Mengeluarkan x dari integral karena bentuknya menyerupai koefisien, sehingga hasilnya salah secara "
        "mendasar.",
        "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 aturan konstanta berganda.",
    ),
    s(
        "Menggabungkan linearitas dengan penulisan ulang bentuk",
        "Pembaca mampu menyusun ulang integran hasil bagi atau akar menjadi jumlah suku, lalu memakai "
        "linearitas untuk mengintegrasikannya.",
        [
            "Pembagian suku per suku pada pembilang",
            "Penulisan akar sebagai pangkat sebelum diintegrasikan",
            "Contoh ∫(x³ + 2x)/x dx dan ∫(√x + 1) dx",
        ],
        "Banyak integran yang tampak rumit sebenarnya berupa jumlah setelah ditulis ulang. Penulisan ulang itu "
        "membuka jalan bagi linearitas tanpa memerlukan teknik khusus.",
        "Pertama tulis ulang integran sebagai jumlah suku, lalu integrasikan suku demi suku, kemudian "
        "sederhanakan, misalnya (x³ + 2x)/x menjadi x² + 2.",
        "Contoh: ∫(x³ + 2x)/x dx = x³/3 + 2x + C, dan ∫(√x + 1) dx = 2x^{3/2}/3 + x + C. Latihan: hitung "
        "∫(x² − √x)/x dx.",
        "Pembahasan hanya membolehkan pembagian suku per suku pada pembilang; pembagian pada penyebut jumlah "
        "tidak sah dan dibahas sebagai kekeliruan pada Subbab E.",
        "Subbab ini memakai Subbab A dan B serta penulisan pangkat Bab 4 Subbab C.",
        "Membagi penyebut jumlah menjadi suku terpisah, misalnya menulis 1/(x + 1) sebagai 1/x + 1, padahal "
        "bentuk itu tidak sama.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.2 penulisan ulang sebelum integrasi.",
    ),
    s(
        "Perlakuan koefisien pecahan dan penulisan hasil akhir",
        "Pembaca mampu mengintegrasikan integran berkoefisien pecahan tanpa mengubah nilainya, lalu menuliskan "
        "hasil dalam bentuk yang paling terbaca.",
        [
            "Koefisien pecahan dikeluarkan sebelum integrasi",
            "Bentuk hasil: pecahan tunggal atau koefisien terpisah",
            "Contoh ∫(3/4)x² dx dan ∫(2x/5) dx",
        ],
        "Koefisien pecahan diperlakukan sebagai konstanta biasa. Kesalahan yang sering muncul bukan pada "
        "integrasinya, melainkan pada penggabungan pecahan di akhir.",
        "Pertama keluarkan koefisien, lalu integrasikan pangkatnya, kemudian gabungkan pecahan dengan "
        "penyebut yang tepat, misalnya (3/4)x² menjadi (3/4)(x³/3).",
        "Contoh: ∫(3/4)x² dx = x³/4 + C, dan ∫(2x/5) dx = x²/5 + C. Latihan: hitung ∫(5/6)x⁴ dx.",
        "Pembahasan tidak membahas koefisien irasional yang menuntut penulisan ulang; contoh serupa muncul "
        "pada Bab 14.",
        "Subbab ini memakai Subbab B dan menjadi latihan ketelitian bagi Bab 18.",
        "Mengalikan penyebut dua kali saat menggabungkan pecahan, sehingga koefisien hasilnya menjadi terlalu "
        "kecil.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 koefisien pecahan pada "
        "antiturunan.",
    ),
    s(
        "Kasus batas: linearitas yang tidak berlaku pada hasil kali dan hasil bagi",
        "Pembaca mampu menunjukkan dengan contoh konkret bahwa antiturunan hasil kali bukan hasil kali "
        "antiturunan, lalu menjelaskan akibatnya pada penyusunan langkah.",
        [
            "Penyangkalan aturan yang keliru: ∫fg tidak sama dengan (∫f)(∫g)",
            "Pemeriksaan melalui contoh angka sederhana",
            "Contoh ∫x·x dx yang benar dan yang salah",
        ],
        "Linearitas hanya menjamin perlakuan terhadap jumlah dan selisih. Pada hasil kali dan hasil bagi, "
        "antiturunan harus dicari dengan penulisan ulang atau teknik lain, bukan dengan memecah faktor.",
        "Pertama kenali bentuk hasil kali atau hasil bagi, lalu pilih penulisan ulang yang mungkin, kemudian "
        "periksa hasil dengan penurunan, misalnya x·x ditulis x² lebih dahulu.",
        "Contoh: ∫x·x dx = x³/3 + C, bukan (x²/2)(x²/2) yang bernilai x⁴/4. Latihan: tunjukkan bahwa "
        "∫(x + 1)² dx tidak sama dengan (x²/2 + x)².",
        "Pembahasan tidak memberi teknik untuk hasil kali yang rumit; teknik itu baru tersedia pada Buku 11.",
        "Subbab ini menutup Bab 3 dan menandai batas linearitas bagi seluruh buku.",
        "Memecah hasil kali menjadi dua integral terpisah karena bentuknya menyerupai penjumlahan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 batas aturan "
        "linearitas.",
    ),
)
