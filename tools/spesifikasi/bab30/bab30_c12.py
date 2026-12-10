# -*- coding: utf-8 -*-
"""bab30_c12.py — Bab 12 Buku 30: Membandingkan dan Memilih Uji: Peta Keputusan dan Tinjauan Terpadu."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 strategi menguji deret."
S2 = "Paul's Online Math Notes, *Calculus II — Strategy for Series*, peta keputusan pemilihan uji."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 ringkasan uji konvergensi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh pemilihan uji untuk deret campuran."

BAB = bab(
    "Membandingkan dan Memilih Uji: Peta Keputusan dan Tinjauan Terpadu",
    "Bab ini menghimpun seluruh uji yang telah dibangun menjadi satu peta keputusan, sehingga pemilihan uji dilakukan "
    "berdasarkan bentuk deret, bukan berdasarkan tebakan.",
    "Peta keputusan bersifat praktis dan tidak menambah uji baru. Setiap cabang pada peta merujuk pada bab tempat uji "
    "itu dibangun.",
    s(
        "Urutan pemeriksaan yang hemat",
        "Pembaca mampu menjalankan urutan pemeriksaan deret dari yang paling murah sampai yang paling mahal.",
        ["Uji divergensi lebih dahulu", "Pengenalan bentuk baku", "Uji lanjutan"],
        "Pemeriksaan dimulai dari limit suku umum, lalu pengenalan bentuk baku seperti deret geometri dan deret p, baru "
        "kemudian uji banding, integral, rasio, atau akar.",
        "Hitung limit suku umum, kenali bentuk bakunya, pilih uji yang sesuai, lalu jalankan sampai kesimpulan.",
        "Contoh: ∑ (k+1)/(2k+3) langsung ditolak uji divergensi tanpa perlu uji lain. Latihan: urutkan pemeriksaan untuk "
        "∑ k/2^k.",
        "Pembahasan tidak mengikat urutan ini untuk semua deret; urutan dipilih demi kehematan langkah.",
        "Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi kerangka peta pada Subbab B.",
        "Memulai dari uji rasio padahal deretnya sudah dapat dikenali sebagai deret p.",
        S2,
    ),
    s(
        "Peta keputusan berdasarkan bentuk suku",
        "Pembaca mampu memetakan bentuk suku deret ke uji yang paling sesuai.",
        ["Bentuk pangkat tetap", "Bentuk faktorial atau basis tetap", "Bentuk campuran"],
        "Bentuk deret p mengarah ke uji p, bentuk rasional ke uji banding, bentuk berfaktorial ke uji rasio, bentuk "
        "berpangkat k ke uji akar, dan bentuk menurun mulus ke uji integral.",
        "Kenali bentuknya, ikuti cabang peta, jalankan ujinya, lalu periksa apakah kesimpulannya tegas.",
        "Contoh: ∑ 1/(k ln k) berbentuk menurun mulus sehingga uji integral paling tepat. Latihan: petakan "
        "∑ (k!)/5^k ke ujinya.",
        "Pembahasan tidak memuat bentuk di luar jangkauan uji yang dibahas; deret yang sangat khusus dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi acuan pada latihan Bab 17.",
        "Memilih uji dari kebiasaan, bukan dari bentuk suku deretnya.",
        S1,
    ),
    s(
        "Membaca hasil uji yang tidak tegas",
        "Pembaca mampu melanjutkan pemeriksaan ketika suatu uji tidak memberi kesimpulan.",
        ["Kasus L = 1", "Peralihan uji", "Pencatatan alasan"],
        "Beberapa uji memberi hasil tidak tegas, terutama uji rasio dan uji akar pada L = 1. Pada kasus itu pemeriksaan "
        "dilanjutkan dengan uji lain, dan alasan peralihan dicatat.",
        "Kenali hasil tidak tegas, pilih uji pengganti yang sesuai bentuk, lalu lanjutkan sampai kesimpulan diperoleh.",
        "Contoh: ∑ 1/k² gagal di uji rasio tetapi selesai dengan uji p. Latihan: lanjutkan pemeriksaan ∑ 1/(k² + k) "
        "setelah uji rasio gagal.",
        "Pembahasan tidak membahas uji lanjutan di luar cakupan buku ini; pilihan dibatasi pada uji yang sudah dibahas.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16.",
        "Menyimpulkan konvergensi dari uji yang hasilnya tidak tegas.",
        S3,
    ),
    s(
        "Tinjauan terpadu seluruh uji",
        "Pembaca mampu membandingkan kekuatan dan batas setiap uji dalam satu tabel ringkas.",
        ["Uji divergensi", "Uji banding dan integral", "Uji rasio dan akar"],
        "Setiap uji memiliki jangkauan dan batasnya. Uji divergensi hanya menolak, uji banding memerlukan pembanding, "
        "uji integral memerlukan syarat fungsi, dan uji rasio serta akar gagal pada L = 1.",
        "Susun tabel uji beserta syarat dan batasnya, lalu pakai tabel itu untuk memilih uji pada deret baru.",
        "Contoh: uji rasio cocok untuk faktorial, uji integral untuk fungsi menurun mulus. Latihan: susun tabel serupa "
        "untuk lima uji pilihan sendiri.",
        "Pembahasan tidak menuntut pembuktian ulang setiap uji; tabel hanya merangkum pemakaiannya.",
        "Subbab ini merangkum Bab 5 sampai Bab 11 dalam satu tinjauan.",
        "Menganggap satu uji dapat menangani semua bentuk deret.",
        S4,
    ),
    s(
        "Latihan pemilihan uji pada deret campuran",
        "Pembaca mampu menentukan uji yang tepat untuk deret campuran dan menyebutkan alasannya.",
        ["Deret dengan akar", "Deret dengan logaritma", "Deret dengan dua jenis suku"],
        "Deret campuran sering menuntut penggabungan dua uji, misalnya uji banding untuk memilih pembanding lalu uji p "
        "untuk menetapkan sifat pembanding itu.",
        "Kenali bagian dominan, pilih pembanding, tentukan uji untuk pembanding, lalu simpulkan deret aslinya.",
        "Contoh: ∑ 1/(k√(k+1)) dibandingkan dengan 1/k^{1,5} sehingga konvergen. Latihan: tentukan uji untuk "
        "∑ ln k/k³.",
        "Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.",
        "Subbab ini melanjutkan Subbab B dan menutup peta keputusan Bab 12.",
        "Memilih pembanding yang tidak sejenis sehingga uji bandingnya tidak memberi kesimpulan.",
        S2,
    ),
    s(
        "Menyusun catatan keputusan sendiri",
        "Pembaca mampu membuat catatan keputusan pribadi yang dapat dipakai ulang pada soal baru.",
        ["Catatan bentuk dan uji", "Alasan pemilihan", "Pemeriksaan berkala"],
        "Catatan keputusan yang baik memuat bentuk deret, uji yang dipakai, syaratnya, dan alasan pemilihannya. Catatan "
        "ini diperbarui setiap kali menemukan bentuk baru.",
        "Catat bentuk, uji, syarat, dan alasan; tambahkan baris baru saat menemukan bentuk yang belum tercatat.",
        "Contoh: catatan memuat baris 'faktorial → uji rasio → syarat L ≠ 1'. Latihan: tambahkan tiga baris dari soal "
        "yang sudah dikerjakan.",
        "Pembahasan tidak mengatur format catatan; isi dan kelengkapannya yang menjadi acuan.",
        "Subbab ini menutup Bab 12 dan menjadi bekal latihan terpadu Bab 17.",
        "Mencatat uji tanpa mencatat syarat sehingga catatan tidak dapat dipakai ulang dengan aman.",
        S1,
    ),
)
