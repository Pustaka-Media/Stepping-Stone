# -*- coding: utf-8 -*-
"""bab30_c17.py — Bab 17 Buku 30: Latihan Terpadu Uji Konvergensi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.7 soal latihan deret."
S2 = "Paul's Online Math Notes, *Calculus II — Strategy for Series*, himpunan latihan campuran."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 soal latihan gabungan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Series*, soal bertingkat pemilihan uji."

BAB = bab(
    "Latihan Terpadu Uji Konvergensi",
    "Bab ini menghimpun latihan yang menuntut pemilihan uji dari beberapa kemungkinan, bukan pemakaian satu uji yang "
    "baru saja diajarkan.",
    "Seluruh uji yang dipakai sudah dibahas pada Bab 5 sampai Bab 15. Tidak ada materi baru, dan setiap jawaban "
    "dituntut menyebut uji beserta alasannya.",
    s(
        "Latihan deret rasional dan akar",
        "Pembaca mampu menyelesaikan deret rasional dan berakar dengan uji yang paling hemat.",
        ["Uji divergensi lebih dahulu", "Uji banding batas", "Uji p untuk pembanding"],
        "Deret rasional biasanya diselesaikan dengan uji banding batas terhadap deret p. Deret berakar menuntut "
        "penulisan ulang akar menjadi pangkat sebelum pembandingnya ditentukan.",
        "Periksa suku umum, ubah akar menjadi pangkat, pilih pembanding, jalankan uji batas, lalu simpulkan.",
        "Contoh: ∑ (k + 1)/(k³ + 2) konvergen karena pembandingnya 1/k². Latihan: selidiki ∑ √k/(k² + 3).",
        "Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.",
        "Subbab ini merangkum Bab 8 dan Bab 9 dalam bentuk soal.",
        "Memilih pembanding dari pangkat yang salah setelah akar diubah menjadi pangkat.",
        S2,
    ),
    s(
        "Latihan deret dengan faktorial dan pangkat",
        "Pembaca mampu memilih uji rasio atau uji akar pada deret berfaktorial dan berpangkatan.",
        ["Uji rasio untuk faktorial", "Uji akar untuk pangkat k", "Penafsiran L"],
        "Uji rasio lebih mudah pada deret berfaktorial karena faktor dapat dibatalkan, sedangkan uji akar lebih mudah "
        "pada deret yang seluruh sukunya berpangkat k.",
        "Kenali bentuknya, pilih uji, sederhanakan, hitung L, lalu simpulkan beserta alasannya.",
        "Contoh: ∑ k!/10^k divergen karena L = ∞ pada uji rasio. Latihan: selidiki ∑ (k/4)^k dengan uji akar.",
        "Pembahasan tidak mempermasalahkan pemakaian uji alternatif selama kesimpulannya sahih.",
        "Subbab ini merangkum Bab 10 dan Bab 11 dalam bentuk soal.",
        "Membatalkan faktorial secara keliru sehingga nilai L-nya salah.",
        S3,
    ),
    s(
        "Latihan deret berganti tanda",
        "Pembaca mampu menentukan jenis konvergensi deret berganti tanda secara lengkap.",
        ["Pemeriksaan nilai mutlak", "Uji kebergantian", "Kesimpulan tiga jenis"],
        "Deret berganti tanda diperiksa dari nilai mutlaknya lebih dahulu, lalu dari deret aslinya. Kesimpulannya harus "
        "menyebut mutlak, bersyarat, atau divergen.",
        "Uji nilai mutlak, bila gagal uji kebergantian, lalu tulis kesimpulan beserta alasannya.",
        "Contoh: ∑ (−1)^k/(k + 2) konvergen bersyarat. Latihan: klasifikasikan ∑ (−1)^k k/(k³ + 1).",
        "Pembahasan tidak membahas penataan ulang suku; hanya jenis konvergensinya.",
        "Subbab ini merangkum Bab 13 dan Bab 14 dalam bentuk soal.",
        "Menyimpulkan mutlak hanya karena uji kebergantian berhasil.",
        S1,
    ),
    s(
        "Latihan deret trigonometri dan logaritma",
        "Pembaca mampu menangani deret yang memuat sin, cos, atau logaritma dengan perbandingan nilai mutlak.",
        ["Batas fungsi trigonometri", "Perbandingan logaritma", "Uji integral untuk logaritma"],
        "Fungsi trigonometri dibatasi oleh 1 sehingga perbandingan nilai mutlak mudah disusun. Logaritma memerlukan uji "
        "integral karena pertumbuhannya lambat.",
        "Kenali fungsi yang muncul, pilih batas atau uji integral, jalankan, lalu simpulkan.",
        "Contoh: ∑ sin k/k² konvergen mutlak, sedangkan ∑ 1/(k ln k) divergen menurut uji integral. Latihan: selidiki "
        "∑ cos k/k^{1,5}.",
        "Pembahasan tidak menuntut integral yang rumit; hanya integral dasar yang muncul pada uji.",
        "Subbab ini merangkum Bab 6 dan Bab 15 dalam bentuk soal.",
        "Menganggap deret dengan suku berayun selalu divergen.",
        S4,
    ),
    s(
        "Latihan menuliskan alasan pemilihan uji",
        "Pembaca mampu menuliskan alasan pemilihan uji dalam satu kalimat yang dapat diperiksa.",
        ["Alasan berbasis bentuk", "Sebutan syarat", "Kesimpulan ringkas"],
        "Alasan pemilihan uji harus berbasis bentuk deret dan syarat uji, bukan kebiasaan. Alasan yang baik dapat "
        "diperiksa ulang oleh pembaca lain.",
        "Sebut bentuk deretnya, sebut uji dan syaratnya, lalu tutup dengan kesimpulan.",
        "Contoh: 'deret berfaktorial, uji rasio dengan L = 0 < 1, konvergen mutlak'. Latihan: tulis alasan untuk tiga "
        "deret pilihan sendiri.",
        "Pembahasan tidak menuntut panjang tertentu; kejelasan alasannya yang dinilai.",
        "Subbab ini melanjutkan Subbab A sampai D dan menutup latihan terpadu.",
        "Menuliskan nama uji tanpa menyebut alasan pemilihannya.",
        S2,
    ),
    s(
        "Latihan memeriksa jawaban sendiri",
        "Pembaca mampu menilai kembali jawaban uji konvergensi yang telah ditulis dan menemukan langkah yang tidak sah.",
        ["Pemeriksaan syarat uji", "Pemeriksaan arah kesimpulan", "Perbaikan jawaban"],
        "Jawaban uji konvergensi diperiksa dari tiga sisi: syarat ujinya terpenuhi, arah kesimpulannya sesuai, dan tidak "
        "ada langkah yang melompat. Ketiga pemeriksaan ini menangkap sebagian besar kekeliruan.",
        "Baca jawaban baris demi baris, tandai uji yang dipakai, periksa syaratnya, lalu perbaiki langkah yang tidak sah.",
        "Contoh: jawaban yang menyimpulkan konvergensi dari uji rasio dengan L = 1 perlu diganti uji banding. Latihan: "
        "periksa tiga jawaban yang sudah dikerjakan pada Subbab A sampai D.",
        "Pembahasan tidak menilai kerapian tulisan; yang dinilai kesahihan langkah dan kelengkapan syarat.",
        "Subbab ini menutup Bab 17 dan menjadi bekal pemeriksaan diri sebelum studi kasus Bab 20.",
        "Melewatkan pemeriksaan syarat karena bentuk deretnya tampak sudah dikenal.",
        S1,
    ),
)
