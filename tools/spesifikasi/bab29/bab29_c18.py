# -*- coding: utf-8 -*-
"""bab29_c18.py — Bab 18 Buku 29: Pendahuluan Aproksimasi Numerik Batas Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 taksiran numerik limit barisan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 perhitungan numerik barisan dan peringatan pembulatan."
S3 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh pembuatan tabel nilai untuk menduga limit."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, pendekatan numerik dan batas ketelitian."

BAB = bab(
    "Pendahuluan Aproksimasi Numerik Batas Barisan",
    "Bab ini melatih pembacaan nilai limit lewat tabel dan grafik, sekaligus menunjukkan batas ketelitian yang dapat "
    "diharapkan dari pendekatan numerik.",
    "Aproksimasi numerik hanya dipakai untuk menduga nilai, bukan untuk membuktikan. Pembuktian tetap menuntut "
    "aritmetika limit, apitan, atau teorema keberadaan.",
    s(
        "Menyusun tabel nilai menuju limit",
        "Pembaca mampu menyusun tabel nilai pada indeks yang membesar dan membaca arahnya dengan hati-hati.",
        ["Pemilihan indeks", "Angka signifikan", "Arah nilai"],
        "Tabel nilai membantu melihat arah barisan, tetapi hanya pada indeks yang dipilih. Ketelitian angka harus cukup "
        "agar arahnya terlihat, tanpa dibanjiri angka yang tidak bermakna.",
        "Pilih indeks berlipat, hitung suku dengan ketelitian tetap, susun tabelnya, lalu baca arah nilai akhirnya.",
        "Contoh: a_n = 1 − 1/n memberi 0,9; 0,99; 0,999; 0,9999 pada n = 10; 100; 1000; 10000 sehingga arahnya ke 1. "
        "Latihan: susun tabel serupa untuk (2n + 1)/(n + 1).",
        "Pembahasan tidak memakai perangkat lunak; perhitungan dilakukan manual atau dengan kalkulator sederhana.",
        "Subbab ini melanjutkan pembacaan tabel Bab 1 dan menjadi bekal verifikasi pada Bab 24.",
        "Menghentikan tabel pada indeks kecil sehingga arah barisan belum tampak.",
        S3,
    ),
    s(
        "Membaca grafik barisan",
        "Pembaca mampu menafsirkan grafik titik barisan dan menarik kesimpulan sementara yang sah.",
        ["Titik pada bidang n-a_n", "Garis bantu calon limit", "Kesimpulan sementara"],
        "Grafik barisan memperlihatkan arah dan penyebaran suku. Kesimpulan dari grafik bersifat sementara dan harus "
        "dikuatkan dengan perhitungan atau alasan bentuk suku umumnya.",
        "Gambarkan titik, tambahkan garis bantu calon limit, amati penyebarannya, lalu tuliskan kesimpulan sementara.",
        "Contoh: grafik a_n = 3 + (−1)^n/n memperlihatkan penyebaran yang menyempit ke garis 3. Latihan: tafsirkan "
        "grafik b_n = 2 − 1/n².",
        "Pembahasan tidak memakai perangkat grafik; grafik digambar tangan dengan skala sederhana.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal pembacaan data pada Bab 22.",
        "Menyimpulkan konvergensi dari grafik tanpa memeriksa kemungkinan penyimpangan pada indeks besar.",
        S2,
    ),
    s(
        "Galat pendekatan numerik",
        "Pembaca mampu menaksir selisih antara nilai suku ke-n dan calon limitnya.",
        ["Selisih ke calon limit", "Penurunan selisih", "Batas ketelitian"],
        "Galat pendekatan adalah selisih antara suku ke-n dan calon limit. Galat ini dapat dihitung bila calon limit "
        "sudah ditetapkan, dan dapat dipakai untuk menaksir indeks yang diperlukan.",
        "Tetapkan calon limit, hitung selisihnya, periksa penurunannya saat n berlipat, lalu taksir indeks yang dibutuhkan.",
        "Contoh: untuk a_n = 1 − 1/n galatnya 1/n sehingga n = 1000 memberi galat 0,001. Latihan: taksir indeks agar "
        "galat b_n = 1/n² kurang dari 10⁻⁶.",
        "Pembahasan tidak membahas galat pembulatan mesin; hal itu menjadi isi Buku 33 Bab 8.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan analisis galat di Buku 33.",
        "Menghitung galat terhadap nilai suku sebelumnya, bukan terhadap calon limit.",
        S4,
    ),
    s(
        "Bahaya pembulatan dini",
        "Pembaca mampu menunjukkan bagaimana pembulatan terlalu awal menyesatkan pembacaan limit.",
        ["Pembulatan menutupi selisih", "Contoh pembulatan tiga angka", "Pemilihan ketelitian"],
        "Pembulatan terlalu awal menutupi selisih kecil antar suku sehingga barisan tampak berhenti bergerak. "
        "Ketelitian harus dipilih sesuai besar selisih yang ingin diamati.",
        "Hitung dengan angka secukupnya, bandingkan hasil pada dua ketelitian berbeda, lalu putuskan ketelitian yang dipakai.",
        "Contoh: (1 + 1/n)^n pada n = 1000 bernilai 2,7169; dibulatkan ke dua desimal menjadi 2,72 sehingga selisih "
        "dengan e hilang. Latihan: hitung dengan empat desimal dan bandingkan.",
        "Pembahasan tidak membahas galat relatif secara rinci; cukup ditunjukkan akibat pembulatan dini.",
        "Subbab ini melanjutkan Subbab C dan menjadi peringatan pada Bab 22 serta Buku 33 Bab 14.",
        "Menyimpulkan barisan konvergen karena semua nilai pada tabel sudah sama setelah dibulatkan.",
        S1,
    ),
    s(
        "Kapan numerik tidak meyakinkan",
        "Pembaca mampu menilai keandalan dugaan numerik dan memilih cara pembuktian yang tepat.",
        ["Indeks terlalu kecil", "Barisan menurun sangat lambat", "Perlu bukti bentuk"],
        "Dugaan numerik tidak meyakinkan bila penurunan barisan sangat lambat atau bila indeks yang dihitung masih "
        "kecil. Pada kasus itu nilai limit harus ditetapkan lewat bentuk suku umumnya.",
        "Periksa kecepatan penurunan, tentukan apakah tabel sudah cukup, bila belum kembali ke bentuk suku umum, lalu "
        "tetapkan limit secara analitis.",
        "Contoh: (ln n)/n menurun sangat lambat sehingga tabel pada n = 100 belum meyakinkan. Latihan: jelaskan mengapa "
        "1/n^{0,1} sulit dibaca secara numerik.",
        "Pembahasan tidak memakai taksiran asimtotik; penegasan tetap lewat limit fungsi pada Bab 10.",
        "Subbab ini menutup Bab 18 dan menjadi bekal verifikasi numerik pada Bab 24 serta Buku 33.",
        "Menyimpulkan limit dari tabel yang belum menunjukkan arah yang stabil.",
        S2,
    ),
)
