# -*- coding: utf-8 -*-
"""bab35_c04.py — Bab 4 Buku 35: Model Pertumbuhan Logistik dan Keterbatasan Lingkungan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 model logistik dan daya tampung."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model pertumbuhan dengan batas daya tampung."
S3 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh populasi dengan batas."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, bentuk logistik dan penyelesaiannya lewat pemisahan peubah."

BAB = bab(
    "Model Pertumbuhan Logistik dan Keterbatasan Lingkungan",
    "Bab ini memperkenalkan model pertumbuhan yang dibatasi daya tampung lingkungan, menyelesaikan persamaannya, dan "
    "menafsirkan bentuk kurva S yang dihasilkan.",
    "Pembahasan dibatasi pada model dengan daya tampung tetap. Daya tampung yang berubah terhadap waktu tidak dibahas di "
    "sini.",
    s(
        "Mengapa pertumbuhan eksponensial tidak bertahan",
        "Pembaca mampu menjelaskan mengapa model eksponensial perlu dibatasi.",
        ["Pertumbuhan tanpa batas", "Keterbatasan sumber daya", "Perbandingan dengan data"],
        "Model eksponensial meramalkan pertumbuhan tanpa batas, sedangkan lingkungan memiliki daya tampung terbatas. Karena "
        "itu laju perlu dikurangi ketika populasi mendekati batas itu.",
        "Periksa perilaku jangka panjang model eksponensial, bandingkan dengan daya tampung, lalu susun bentuk laju yang "
        "mengecil.",
        "Contoh: populasi 10 dengan laju 50 persen per tahun akan melewati 100 dalam waktu sekitar 4,61 tahun menurut "
        "model eksponensial. Latihan: hitung kapan populasi mencapai 1000.",
        "Pembahasan tidak membahas model dengan penundaan waktu; laju dianggap bergantung pada keadaan saat itu.",
        "Subbab ini melanjutkan solusi eksponensial Bab 3 dan menjadi alasan model logistik.",
        "Memakai model eksponensial untuk jangka panjang lalu menyimpulkan populasinya tak terbatas.",
        S3,
    ),
    s(
        "Bentuk persamaan logistik",
        "Pembaca mampu menuliskan persamaan logistik dan menjelaskan arti tiap faktornya.",
        ["Tetapan laju", "Daya tampung K", "Faktor (1 − y/K)"],
        "Persamaan logistik ditulis y' = ry(1 − y/K) dengan K daya tampung. Faktor kurung membuat laju mengecil ketika y "
        "mendekati K dan menjadi nol tepat di K.",
        "Tentukan r dan K dari keterangan soal, tulis persamaannya, lalu periksa nilai laju di y = 0 dan y = K.",
        "Contoh: r = 0,5 dan K = 100 memberi y' = 0,5y(1 − y/100). Latihan: tulis persamaan untuk r = 0,2 dan K = 500.",
        "Pembahasan tidak membahas penaksiran r dan K dari data; keduanya dianggap diketahui.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk baku model.",
        "Menempatkan K di pembilang sehingga faktor pembatasnya berbalik arah.",
        S1,
    ),
    s(
        "Menyelesaikan persamaan logistik",
        "Pembaca mampu menyelesaikan persamaan logistik dengan pemisahan peubah.",
        ["Penguraian pecahan", "Konstanta dari nilai awal", "Bentuk akhir"],
        "Penyelesaian logistik memerlukan penguraian pecahan agar pemisahan peubah dapat diintegralkan. Bentuk akhirnya "
        "memuat eksponensial di penyebut sehingga populasi mendekati K dari bawah.",
        "Pisahkan peubah, uraikan pecahan, integrasikan, tentukan konstanta dari nilai awal, lalu tata ke bentuk akhir.",
        "Contoh: dengan r = 0,5, K = 100, dan y(0) = 10 diperoleh y = 100/(1 + 9e^{−0,5t}). Latihan: hitung y(5) dari "
        "rumus itu.",
        "Pembahasan tidak membahas penyelesaian dengan substitusi Bernoulli; pemisahan peubah dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan bab ini.",
        "Lupa menentukan konstanta dari nilai awal sehingga kurvanya bergeser.",
        S4,
    ),
    s(
        "Menafsirkan kurva S dan titik belok",
        "Pembaca mampu membaca bentuk kurva logistik beserta titik beloknya.",
        ["Pertumbuhan awal cepat", "Titik belok di K/2", "Pendataran menuju K"],
        "Kurva logistik menanjak cepat pada awalnya, lalu melambat setelah melewati titik belok di y = K/2, dan mendatar "
        "menuju K. Titik belok itu menandai laju pertumbuhan terbesar.",
        "Hitung y pada beberapa waktu, tentukan letak laju terbesar, lalu gambar bentuk kurvanya.",
        "Contoh: pada model dengan K = 100, titik belok terjadi di y = 50 yang dicapai sekitar waktu 4,39. Latihan: tentukan "
        "titik belok untuk K = 500.",
        "Pembahasan tidak membahas penaksiran titik belok dari data; nilainya dihitung dari model.",
        "Subbab ini melanjutkan Subbab C dan menjadi tafsiran bentuk.",
        "Menganggap laju terbesar terjadi di awal, padahal terjadi di K/2.",
        S2,
    ),
    s(
        "Membandingkan model eksponensial dan logistik",
        "Pembaca mampu membandingkan kedua model pada data yang sama.",
        ["Perbedaan jangka pendek", "Perbedaan jangka panjang", "Pemilihan model"],
        "Pada jangka pendek kedua model hampir sama karena faktor pembatas masih dekat satu. Pada jangka panjang keduanya "
        "berbeda jauh: eksponensial terus naik, sedangkan logistik mendatar.",
        "Hitung kedua model pada beberapa waktu, bandingkan selisihnya, lalu pilih model yang sesuai keadaan.",
        "Contoh: pada y(0) = 10 dan r = 0,5, model eksponensial memberi 121,8 di t = 5, sedangkan logistik memberi 57,5. "
        "Latihan: bandingkan keduanya di t = 10.",
        "Pembahasan tidak membahas uji kecocokan statistik; perbandingan nilai dipakai.",
        "Subbab ini menutup Bab 4 dan menyambung ke masalah nilai awal Bab 5.",
        "Memilih model logistik untuk data jangka pendek lalu menyimpulkan pertumbuhannya sudah terbatas.",
        S1,
    ),
)
