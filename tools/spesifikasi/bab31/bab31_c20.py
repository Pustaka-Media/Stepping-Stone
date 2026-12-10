# -*- coding: utf-8 -*-
"""bab31_c20.py — Bab 20 Buku 31: Studi Kasus: Menganalisis Deret Pangkat Berbagai Bentuk."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 soal analisis deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, studi kasus radius dan operasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal analisis gabungan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal bertingkat analisis deret pangkat."

BAB = bab(
    "Studi Kasus: Menganalisis Deret Pangkat Berbagai Bentuk",
    "Bab ini menutup Buku 31 dengan lima kasus yang masing-masing menuntut penentuan radius, pemeriksaan titik ujung, "
    "dan pengenalan fungsi atau operasi yang sesuai.",
    "Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; "
    "yang disediakan adalah langkah kerja dan pemeriksaan.",
    s(
        "Kasus koefisien berbentuk rasional",
        "Pembaca mampu menganalisis deret pangkat dengan koefisien berbentuk pecahan rasional.",
        ["Koefisien k/(k+1)", "Radius 1", "Pemeriksaan ujung"],
        "Koefisien berbentuk pecahan rasional biasanya memberi radius 1 karena limit nisbahnya menuju 1. Titik ujungnya "
        "diperiksa dengan uji deret bilangan yang sesuai.",
        "Hitung nisbah koefisiennya, tentukan radius, tulis selang terbuka, lalu periksa kedua titik ujungnya.",
        "Contoh: ∑ k x^k/(k + 1) memiliki radius 1 dan divergen di kedua titik ujung. Latihan: tentukan interval "
        "∑ x^k/(2k + 1).",
        "Pembahasan tidak menuntut perhitungan nilai jumlah; hanya intervalnya.",
        "Subbab ini menggabungkan Bab 2 dan Bab 3 dalam satu kasus.",
        "Menyimpulkan titik ujung konvergen hanya karena koefisiennya menuju 1.",
        S2,
    ),
    s(
        "Kasus koefisien berfaktorial ganda",
        "Pembaca mampu menganalisis deret dengan koefisien yang memuat hasil kali dua faktorial.",
        ["Nisbah faktorial ganda", "Pembatalan berlapis", "Radius"],
        "Koefisien dengan dua faktorial memerlukan pembatalan berlapis pada nisbahnya. Hasilnya biasanya berupa radius "
        "berhingga yang dapat diperiksa dengan batas singular.",
        "Susun nisbahnya, batalkan faktor satu per satu, hitung limitnya, lalu tentukan radiusnya.",
        "Contoh: koefisien 1/(k!(k+1)!) memberi radius tak hingga karena nisbahnya menuju 0. Latihan: tentukan radius "
        "deret dengan koefisien k!/(2k)!.",
        "Pembahasan tidak menuntut penulisan rumus tertutup untuk koefisien; nisbahnya yang dihitung.",
        "Subbab ini menggabungkan Bab 2 Subbab D dan Bab 11 Subbab B.",
        "Membatalkan faktorial yang indeksnya berbeda sehingga koefisien hasilnya salah.",
        S1,
    ),
    s(
        "Kasus fungsi rasional berpusat bukan nol",
        "Pembaca mampu menganalisis fungsi rasional yang deretnya berpusat di titik selain nol.",
        ["Pergeseran pusat", "Radius dari jarak singular", "Titik ujung"],
        "Fungsi rasional berpusat di a memiliki radius sebesar jarak ke titik singularnya. Deretnya diperoleh lewat "
        "substitusi x − a pada bentuk baku.",
        "Tentukan titik singular, hitung jaraknya ke pusat, tulis deretnya lewat substitusi, lalu periksa titik ujungnya.",
        "Contoh: 1/(3 − x) berpusat di 1 memiliki radius 2 dan deret ∑ (x − 1)^k/2^{k+1}. Latihan: tentukan deret dan "
        "radius 1/(4 + x) berpusat di −1.",
        "Pembahasan tidak memakai pusat yang berimpit dengan singularitas; kasus itu tidak terdefinisi.",
        "Subbab ini menggabungkan Bab 8 dan Bab 10 dalam satu kasus.",
        "Menghitung radius dari pusat nol padahal deretnya berpusat di titik lain.",
        S3,
    ),
    s(
        "Kasus deret yang berasal dari integrasi",
        "Pembaca mampu mengenali fungsi asal deret yang diperoleh lewat integrasi.",
        ["Bentuk pembagi k + 1", "Pengenalan logaritma", "Pemeriksaan di pusat"],
        "Deret dengan pembagi k + 1 biasanya berasal dari integrasi deret geometri. Fungsinya sering memuat logaritma, "
        "dan nilainya di pusat menentukan konstanta integrasinya.",
        "Kenali pembagi k + 1, susun turunannya, integrasikan kembali, lalu tentukan konstanta dari nilai di pusat.",
        "Contoh: ∑ x^{k+1}/(k+1) sama dengan −ln(1 − x) untuk |x| < 1. Latihan: kenali fungsi dari ∑ x^{k+1}/((k+1)2^k).",
        "Pembahasan tidak membahas antiturunan yang bukan elementer; contoh dibatasi pada logaritma.",
        "Subbab ini menggabungkan Bab 6 dan Bab 18 dalam satu kasus.",
        "Menentukan konstanta integrasi dari titik selain pusat deret.",
        S4,
    ),
    s(
        "Kasus deret yang menuntut dua operasi",
        "Pembaca mampu menuntaskan deret yang memerlukan substitusi lalu turunan atau integrasi.",
        ["Substitusi lebih dahulu", "Operasi kedua", "Pemeriksaan hasil"],
        "Sebagian deret memerlukan dua operasi berurutan, misalnya substitusi untuk mendapat bentuk baku lalu turunan "
        "untuk menaikkan pangkat penyebutnya.",
        "Tentukan operasi pertama, catat hasilnya, jalankan operasi kedua, lalu periksa hasilnya pada dua suku pertama.",
        "Contoh: 1/(1 − x)² diperoleh lewat turunan, dan 1/(1 − 2x)² lewat substitusi lalu turunan. Latihan: bentuk deret "
        "untuk x/(1 − x)³.",
        "Pembahasan tidak membatasi jumlah operasi selama setiap langkah sah dan hasilnya diperiksa.",
        "Subbab ini menggabungkan Bab 5, Bab 6, dan Bab 8 dalam satu kasus.",
        "Menjalankan operasi kedua tanpa memeriksa hasil operasi pertama.",
        S2,
    ),
    s(
        "Kasus penentuan interval lengkap",
        "Pembaca mampu menyusun jawaban interval lengkap dengan alasan tiap titik ujung.",
        ["Radius", "Dua titik ujung", "Penulisan alasan"],
        "Jawaban interval lengkap memuat radius, selang terbuka, hasil pemeriksaan tiap titik ujung, dan uji yang dipakai. "
        "Tanpa alasan, jawaban tidak dapat diperiksa ulang.",
        "Hitung radius, tulis selang terbuka, periksa tiap ujung dengan uji bilangan, lalu tulis interval beserta alasannya.",
        "Contoh: ∑ (x − 1)^k/(k 2^k) memiliki interval [−1, 3). Latihan: tentukan interval lengkap ∑ (x + 2)^k/k².",
        "Pembahasan tidak menuntut penulisan ulang prosedur; kelengkapan alasan yang dinilai.",
        "Subbab ini menggabungkan Bab 3 dan Bab 11 dalam satu kasus.",
        "Menuliskan interval tanpa menyebut uji yang dipakai di titik ujungnya.",
        S1,
    ),
    s(
        "Kasus pemeriksaan hasil dengan singularitas",
        "Pembaca mampu memakai titik singular sebagai pemeriksaan hasil radius pada kasus fungsi rasional.",
        ["Radius hasil uji", "Jarak singular", "Kesimpulan pemeriksaan"],
        "Pada fungsi rasional, radius hasil uji harus sama dengan jarak ke titik singular terdekat. Ketidaksesuaian "
        "menandakan kekeliruan perhitungan yang harus ditelusuri.",
        "Hitung radius lewat uji, hitung jarak singular, bandingkan, lalu telusuri bila hasilnya berbeda.",
        "Contoh: 1/(5 − x) memberi radius 5 lewat kedua cara. Latihan: periksa radius 1/(2 + 3x) dengan kedua cara.",
        "Pembahasan tidak memakai fungsi nonrasional pada pemeriksaan ini; keterbatasannya ditegaskan.",
        "Subbab ini menggabungkan Bab 10 dan Bab 11 serta menutup Bab 20.",
        "Menerima radius hasil uji tanpa memeriksa kemungkinan kekeliruan hitung.",
        S3,
    ),
)
