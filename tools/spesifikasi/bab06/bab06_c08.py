# -*- coding: utf-8 -*-
"""bab06_c08.py — Bab 8 Buku 06: Asimtot Tegak dan Perilaku Ujung Kurva."""

from _umum import bab, s

BAB = bab(
    "Asimtot Tegak dan Perilaku Ujung Kurva",
    "Bab ini membaca perilaku kurva di dekat titik terlarang, yaitu apakah nilainya membesar atau "
    "mengecil tanpa batas dan dari sisi mana. Perilakunya ditetapkan dengan limit satu sisi, "
    "sehingga tidak bergantung pada tebakan dari gambar.",
    s(
        "Limit satu sisi dan asimtot tegak",
        "Pembaca mampu menentukan asimtot tegak sebuah fungsi dengan menghitung limit satu sisi di "
        "titik terlarangnya.",
        [
            "Definisi asimtot tegak melalui limit satu sisi yang menuju tak hingga",
            "Pembedaan asimtot tegak dari titik lubang yang juga berasal dari penyebut nol",
            "Contoh f(x) = 1/(x − 2) dengan asimtot tegak x = 2",
        ],
        "Asimtot tegak adalah garis x = a tempat nilai f membesar atau mengecil tanpa batas ketika x "
        "mendekati a dari salah satu sisi. Syaratnya salah satu limit satu sisi di a bernilai tak "
        "hingga.",
        "Pertama cari titik dengan penyebut nol, lalu hitung limit satu sisi di titik itu, kemudian "
        "tetapkan asimtot tegak bila salah satu limitnya tak hingga, misalnya f(x) = 1/(x − 2) memberi "
        "limit −∞ dari kiri dan ∞ dari kanan sehingga x = 2 asimtot tegak.",
        "Contoh: f(x) = (x + 1)/(x² − 1) = 1/(x − 1) untuk x ≠ −1 mempunyai asimtot tegak x = 1, "
        "sedangkan x = −1 hanya titik lubang. Latihan: tentukan seluruh asimtot tegak "
        "f(x) = (x² + 1)/(x² − 4).",
        "Penetapan asimtot tegak di sini memakai limit satu sisi; perlakuan titik lubang yang muncul "
        "dari faktor sekutu sudah dibahas pada Buku 01 Bab 21 dan tidak diulang.",
        "Limit satu sisi sudah dibangun pada Buku 03 Bab 3, dan hasilnya menjadi garis bantu pada "
        "sketsa Bab 5.",
        "Menyebut setiap titik penyebut nol sebagai asimtot tegak, padahal faktor sekutu hanya "
        "menghasilkan titik lubang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 "
        "penentuan asimtot tegak dengan limit satu sisi.",
    ),
    s(
        "Arah nilai di sekitar asimtot tegak",
        "Pembaca mampu menetapkan tanda nilai fungsi di kiri dan kanan asimtot tegak, lalu "
        "menggambarkan empat kemungkinan arah datangnya kurva.",
        [
            "Empat kemungkinan pasangan arah: naik di kedua sisi, turun di kedua sisi, atau berlawanan",
            "Pembacaan tanda pembilang dan penyebut di dekat titik asimtot",
            "Contoh f(x) = 1/(x − 2)² yang menuju tak hingga di kedua sisi",
        ],
        "Arah di sekitar asimtot tegak adalah kecenderungan nilai f ketika x mendekati titik itu, "
        "yaitu menuju ∞ atau −∞ dari kiri dan dari kanan. Arahnya dibaca dari tanda pembilang dan "
        "penyebut pada sisi itu.",
        "Pertama faktorkan pembilang dan penyebut, lalu periksa tanda masing-masing di kiri dan kanan "
        "titik asimtot, kemudian simpulkan arah nilainya, misalnya f(x) = 1/(x − 2)² menuju ∞ dari "
        "kedua sisi karena penyebutnya selalu positif.",
        "Contoh: f(x) = 1/(x − 2) menuju −∞ dari kiri dan ∞ dari kanan, sedangkan f(x) = 1/(x − 2)² "
        "menuju ∞ dari kedua sisi. Latihan: tentukan arah nilai f(x) = (x + 1)/(x² − 1) di sekitar "
        "x = 1.",
        "Pembacaan arah ini hanya melengkapi gambar; penentuan asimtot tegak itu sendiri sudah "
        "dikerjakan pada Subbab A, dan perilaku di kejauhan dibahas pada Bab 6 serta Bab 7.",
        "Subbab ini melengkapi Subbab A dan menjadi bahan gambar Bab 5 Subbab E.",
        "Menganggap asimtot tegak selalu didekati dari atas, padahal fungsi dengan penyebut "
        "berpangkat ganjil didekati dari dua arah berlawanan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 perilaku fungsi di dekat "
        "asimtot tegak.",
    ),
    s(
        "Perilaku ujung kurva secara utuh",
        "Pembaca mampu merangkum perilaku kurva di keempat arah jauh, yaitu kiri, kanan, atas, dan "
        "bawah, lalu menyatakannya sebagai kalimat yang dapat diperiksa.",
        [
            "Pemeriksaan ujung kiri dan kanan melalui limit di tak hingga",
            "Pemeriksaan ujung atas dan bawah melalui arah nilai di dekat asimtot tegak",
            "Penyusunan empat kalimat ujung sebagai ringkasan perilaku kurva",
        ],
        "Perilaku ujung kurva adalah ringkasan kecenderungan kurva di keempat arah jauh. Keempatnya "
        "ditetapkan oleh limit di tak hingga dan limit satu sisi di titik asimtot tegak.",
        "Pertama hitung limit di ∞ dan −∞, lalu hitung limit satu sisi di setiap asimtot tegak, "
        "kemudian susun empat kalimat ringkasannya, misalnya f(x) = (x² + 1)/(x − 1) menuju ∞ di kedua "
        "ujung mendatar dan berlawanan arah di dekat x = 1.",
        "Contoh: f(x) = (x² + 1)/(x − 1) menuju ∞ ketika x → ∞ dan x → −∞, serta menuju −∞ dari kiri "
        "x = 1 dan ∞ dari kanannya. Latihan: susun perilaku ujung f(x) = x/(x² − 1) secara lengkap.",
        "Ringkasan ini hanya menyebut kecenderungan; gambar akhirnya tetap disusun pada Bab 5, dan "
        "perbandingan laju pertumbuhan antar-fungsi menjadi isi Bab 13.",
        "Subbab ini menggabungkan Bab 6 dan Bab 7 ke dalam satu ringkasan yang dipakai pada Bab 14.",
        "Menuliskan perilaku ujung hanya untuk sisi kanan, sehingga bagian kiri kurva tidak pernah "
        "diperiksa.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 perilaku ujung fungsi "
        "rasional.",
    ),
    s(
        "Hubungan asimtot dengan titik kritis dan kemonotonan",
        "Pembaca mampu memadukan hasil Bab 3 dengan asimtot tegak, lalu menjelaskan bahwa arah kurva "
        "harus dibaca per penggal di antara asimtot.",
        [
            "Pemecahan domain oleh asimtot tegak sebelum penentuan kemonotonan",
            "Kemungkinan fungsi tetap monoton pada satu penggal tanpa titik kritis",
            "Contoh f(x) = 1/x yang turun pada kedua penggal secara terpisah",
        ],
        "Penggal domain adalah bagian domain yang dipisahkan oleh asimtot tegak. Arah kurva ditetapkan "
        "per penggal, dan kesimpulan satu penggal tidak boleh digabungkan dengan penggal lain.",
        "Pertama pecah domain pada semua asimtot tegak, lalu tentukan tanda f′ pada tiap penggal, "
        "kemudian simpulkan arah masing-masing, misalnya f(x) = 1/x memberi f′(x) = −1/x² yang selalu "
        "negatif sehingga f turun pada (−∞, 0) dan pada (0, ∞) secara terpisah.",
        "Contoh: f(x) = 1/x tidak mempunyai titik kritis dan turun pada kedua penggalnya, tetapi tidak "
        "dapat dikatakan turun pada seluruh domainnya karena f(−1) < f(1). Latihan: tentukan arah "
        "f(x) = (x² + 1)/(x − 1) pada setiap penggalnya.",
        "Pembahasan berhenti pada pemecahan penggal; pembacaan kemonotonan fungsi rasional lengkap "
        "beserta seluruh penandanya menjadi isi Bab 14.",
        "Subbab ini menyatukan Bab 3 dengan Bab 8, dan menjadi contoh bahwa penggal domain adalah "
        "satuan kerja analisis kualitatif.",
        "Menggabungkan kesimpulan dua penggal menjadi satu, sehingga fungsi 1/x dikira turun pada "
        "seluruh domainnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "kemonotonan pada penggal domain.",
    ),
    s(
        "Kasus batas: asimtot tegak yang berimpit dengan titik ujung domain",
        "Pembaca mampu menangani fungsi yang asimtot tegaknya sekaligus menjadi titik ujung domain, "
        "misalnya pada fungsi logaritma.",
        [
            "Contoh f(x) = ln x yang berasimtot tegak di x = 0 sekaligus berdomain x > 0",
            "Pembedaan asimtot tegak dari titik ujung yang nilainya berhingga",
            "Penyusunan kalimat kesimpulan yang menyebut kedua sifat itu sekaligus",
        ],
        "Asimtot tegak di titik ujung domain terjadi ketika titik terlarang sekaligus menjadi batas "
        "domain, sehingga kurva hanya mendekatinya dari satu sisi. Pada keadaan itu kalimat "
        "kesimpulan harus menyebut kedua sifatnya.",
        "Pertama tetapkan domain, lalu periksa limit satu sisi di ujung domain itu, kemudian nyatakan "
        "garisnya sebagai asimtot sekaligus batas domain, misalnya f(x) = ln x berdomain x > 0 dan "
        "menuju −∞ ketika x → 0⁺.",
        "Contoh: f(x) = ln x mempunyai asimtot tegak x = 0 sekaligus batas domain, dan f(x) = log(x − "
        "2) mempunyai asimtot tegak x = 2 dengan domain x > 2. Latihan: tentukan asimtot tegak dan "
        "domain f(x) = ln(x² − 4).",
        "Pembahasan berhenti pada pengenalan keadaan itu; bentuk kurva fungsi logaritma secara rinci "
        "dibahas pada Bab 11, dan perilaku ujungnya pada Bab 13.",
        "Subbab ini menutup Bab 8 dan menyiapkan Bab 9 yang membahas fungsi non-polinomial secara "
        "lebih luas.",
        "Menyebut asimtot tegak sebagai titik yang termasuk domain, sehingga fungsi logaritma dikira "
        "terdefinisi di nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 "
        "asimtot tegak pada fungsi logaritma.",
    ),
)
