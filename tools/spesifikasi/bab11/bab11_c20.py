# -*- coding: utf-8 -*-
"""bab11_c20.py — Bab 20 Buku 11: Studi Kasus Menyelesaikan Integral Rumit Bertahap."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Menyelesaikan Integral Rumit Bertahap",
    "Bab ini menutup buku dengan empat kasus utuh. Setiap kasus dikerjakan dari pembacaan bentuk sampai pemeriksaan "
    "hasil, dan setiap keputusan teknik dicatat alasannya.",
    s(
        "Kasus 1: hasil kali polinomial dan logaritma",
        "Pembaca mampu menyelesaikan ∫x² ln x dx secara utuh, lalu mencatat alasan pemilihan setiap langkah.",
        [
            "Pemilihan parsial dengan ln x sebagai u",
            "Penurunan pangkat polinomial setelahnya",
            "Contoh lengkap dari awal sampai pemeriksaan",
        ],
        "Integran hasil kali polinomial dan logaritma dibaca sebagai tanda parsial, karena logaritma tidak memiliki "
        "bentuk dasar yang langsung. Setelah satu tahap, sisanya menjadi pangkat yang mudah.",
        "Pertama tetapkan u = ln x dan dv = x² dx, lalu kerjakan parsialnya, kemudian periksa hasilnya dengan penurunan, "
        "misalnya x² ln x.",
        "Contoh: ∫x² ln x dx = (x³/3) ln x − x³/9 + C. Latihan: kerjakan ∫x ln x dx dengan cara yang sama.",
        "Pembahasan tidak membahas pemilihan u yang lain; pilihan itu memperpanjang pekerjaan tanpa mengubah hasil.",
        "Subbab ini memakai Bab 3 Subbab A dan Bab 14 Subbab A.",
        "Memilih polinomial sebagai u, sehingga logaritma harus diintegrasikan dan tidak memiliki bentuk dasar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 studi kasus "
        "logaritma.",
    ),
    s(
        "Kasus 2: hasil bagi dengan penyebut berfaktor campuran",
        "Pembaca mampu menyelesaikan ∫(x + 1)/((x − 1)(x² + 1)) dx secara utuh melalui penguraian, lalu memeriksa "
        "konstantanya.",
        [
            "Bentuk penguraian dengan suku linear dan suku kuadrat",
            "Penentuan konstanta melalui substitusi titik nol",
            "Contoh lengkap sampai bentuk arctangen",
        ],
        "Penyebut campuran menuntut penguraian dengan dua jenis suku. Penentuan konstanta dimulai dari faktor linear "
        "yang titik nolnya mudah dipakai.",
        "Pertama tuliskan bentuk penguraiannya, lalu tentukan konstantanya, kemudian integrasikan setiap sukunya, "
        "misalnya (x + 1)/((x − 1)(x² + 1)).",
        "Contoh: (x + 1)/((x − 1)(x² + 1)) diuraikan menjadi suku linear dan suku kuadrat, lalu diintegrasikan menjadi "
        "logaritma dan arctangen. Latihan: kerjakan ∫(x − 1)/((x + 1)(x² + 4)) dx.",
        "Pembahasan tidak membahas penyelesaian sistem melalui matriks; substitusi titik nol sudah cukup.",
        "Subbab ini memakai Bab 9 Subbab D dan Bab 14 Subbab C.",
        "Melewatkan suku kuadrat pada penguraian, sehingga sistemnya tidak memiliki cukup konstanta.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.4 studi kasus penyebut campuran.",
    ),
    s(
        "Kasus 3: bentuk berakar dengan pelengkapan kuadrat",
        "Pembaca mampu menyelesaikan ∫√(x² + 4x + 5) dx secara bertahap, lalu menyusun hasil akhirnya.",
        [
            "Pelengkapan kuadrat di dalam akar",
            "Substitusi tangen setelah bentuk baku terlihat",
            "Pengembalian hasil melalui segitiga bantu",
        ],
        "Bentuk berakar dengan suku linear disusun menjadi bentuk baku lebih dahulu. Substitusi trigonometri baru dipilih "
        "setelah bentuk bakunya terlihat jelas.",
        "Pertama lengkapi kuadratnya, lalu pilih substitusi tangen, kemudian kembalikan hasilnya ke x, misalnya "
        "x² + 4x + 5.",
        "Contoh: x² + 4x + 5 = (x + 2)² + 1 sehingga memakai substitusi u = x + 2 dan tangen. Latihan: susun "
        "√(x² − 2x + 2).",
        "Pembahasan tidak membahas hasil akhir secara rinci; bentuk itu panjang dan pola langkahnya sudah lengkap.",
        "Subbab ini memakai Bab 16 Subbab A dan Bab 12 Subbab A.",
        "Memilih substitusi sebelum pelengkapan kuadrat, sehingga akarnya tidak terhapus.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 studi kasus bentuk berakar.",
    ),
    s(
        "Kasus 4: integral tentu dengan dua teknik",
        "Pembaca mampu menyelesaikan integral tentu yang menuntut dua teknik, lalu menilai hasilnya pada batas yang "
        "diberikan.",
        [
            "Urutan teknik pada integral tentu",
            "Penggantian batas pada setiap substitusi",
            "Contoh ∫₀¹ x e^{−x} dx",
        ],
        "Integral tentu dengan dua teknik menuntut pencatatan batas pada setiap substitusi. Penilaian dilakukan pada "
        "tahap terakhir agar tidak ada batas yang tertinggal.",
        "Pertama pilih teknik pertama, lalu sesuaikan batasnya, kemudian nilai hasilnya, misalnya x e^{−x} pada [0, 1].",
        "Contoh: ∫₀¹ x e^{−x} dx = 1 − 2/e, yaitu sekitar 0,2642. Latihan: hitung ∫₀¹ x e^{−2x} dx.",
        "Pembahasan tidak membahas penilaian melalui antiturunan dalam x; kedua cara sah dan hasilnya sama.",
        "Subbab ini memakai Bab 4 Subbab A dan Bab 16 Subbab E.",
        "Menilai hasil pada batas lama setelah peubahnya berganti, sehingga nilainya tidak sesuai selang asli.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 studi kasus integral tentu dua teknik.",
    ),
    s(
        "Pola pemeriksaan pada setiap kasus",
        "Pembaca mampu menerapkan pola pemeriksaan yang sama pada keempat kasus, lalu menyusun catatan pemeriksaan "
        "sendiri.",
        [
            "Pemeriksaan melalui penurunan, nilai, dan domain",
            "Urutan pemeriksaan yang hemat waktu",
            "Contoh penerapan pada Kasus 1",
        ],
        "Keempat kasus diperiksa dengan pola yang sama: turunkan hasilnya, periksa nilai pada satu titik, lalu periksa "
        "domainnya. Pola itu menangkap hampir seluruh kekeliruan yang mungkin.",
        "Pertama turunkan hasilnya, lalu uji satu nilai, kemudian periksa domain, misalnya hasil Kasus 1.",
        "Contoh: hasil (x³/3) ln x − x³/9 diturunkan kembali menjadi x² ln x. Latihan: periksa hasil Kasus 2 pada x = 0.",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Bab 19 Subbab A sampai G dan menjadi penutup.",
        "Melewati pemeriksaan domain, sehingga hasil yang tidak berlaku pada sebagian selang tetap dilaporkan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 pola pemeriksaan.",
    ),
    s(
        "Kasus batas: kasus yang berakhir tanpa antiturunan dasar",
        "Pembaca mampu mengenali kasus yang berakhir tanpa antiturunan dasar, lalu menyatakan hasil akhir yang jujur "
        "beserta jalan pendekatannya.",
        [
            "Contoh ∫e^{−x²} dx dan ∫dx/ln x",
            "Pernyataan batas dan jalan pendekatan",
            "Penutupan rangkaian teknik integrasi",
        ],
        "Tidak setiap integran mencapai antiturunan dalam fungsi dasar, walaupun seluruh teknik sudah dicoba. Menyatakan "
        "batas itu secara jujur adalah bagian dari penguasaan teknik.",
        "Pertama pastikan seluruh tingkat hierarki sudah dicoba, lalu pilih jalan pendekatan, kemudian nyatakan batasnya, "
        "misalnya e^{−x²}.",
        "Contoh: ∫e^{−x²} dx dan ∫dx/ln x tidak tertutup dalam fungsi dasar, tetapi dapat dihitung secara numerik. "
        "Latihan: tentukan status ∫sin(x²) dx.",
        "Pembahasan tidak membahas fungsi khusus secara rinci; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 20 dan seluruh Buku 11 serta mengarahkan ke Buku 12.",
        "Melaporkan antiturunan yang tidak ada, sehingga hasilnya tidak dapat diperiksa dengan penurunan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 penutup batas teknik.",
    ),
)
