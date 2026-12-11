# -*- coding: utf-8 -*-
"""bab11_c14.py — Bab 14 Buku 11: Strategi Memilih Teknik Integrasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Strategi Memilih Teknik Integrasi",
    "Bab ini menyusun hierarki pemilihan teknik. Teknik yang sudah dibahas tidak dipakai sembarang, melainkan dipilih "
    "berdasarkan bentuk integran dan biaya pekerjaannya.",
    s(
        "Hierarki: sederhanakan, substitusi, parsial, baru khusus",
        "Pembaca mampu menerapkan hierarki pemilihan teknik pada integran yang belum dikenal, lalu menjelaskan alasan "
        "setiap langkah.",
        [
            "Urutan empat tingkat pemilihan",
            "Alasan menunda teknik khusus",
            "Contoh 2x/(x² + 1) dan x eˣ",
        ],
        "Hierarki pemilihan menyusun teknik dari yang paling murah ke yang paling mahal. Teknik khusus baru dipakai "
        "setelah tingkat sebelumnya gagal.",
        "Pertama sederhanakan integrannya, lalu coba substitusi, kemudian parsial, baru teknik khusus, misalnya "
        "2x/(x² + 1).",
        "Contoh: 2x/(x² + 1) selesai dengan substitusi, sedangkan x eˣ memerlukan parsial. Latihan: pilih tingkat pertama "
        "untuk x²/(x³ + 1).",
        "Pembahasan tidak membahas pemilihan melalui perangkat lunak; hierarki ini dipakai untuk perhitungan tangan.",
        "Subbab ini merangkum Bab 1 sampai Bab 13.",
        "Melompat ke teknik khusus, sehingga pekerjaan menjadi panjang padahal substitusi biasa sudah cukup.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 hierarki pemilihan.",
    ),
    s(
        "Mengenali bentuk dasar yang sudah selesai",
        "Pembaca mampu memilah integran yang langsung termasuk bentuk dasar, lalu menyelesaikannya tanpa teknik tambahan.",
        [
            "Bentuk pangkat, eksponen, dan trigonometri dasar",
            "Bahaya mencari teknik pada bentuk yang sudah selesai",
            "Contoh ∫x³ dx dan ∫cos x dx",
        ],
        "Sebagian integran sudah termasuk bentuk dasar dan tidak memerlukan teknik khusus. Menambahkan teknik pada "
        "bentuk semacam itu hanya memperpanjang pekerjaan.",
        "Pertama periksa bentuk dasarnya, lalu integrasikan langsung, kemudian periksa hasilnya, misalnya x³ dan cos x.",
        "Contoh: x³ selesai dengan aturan pangkat, dan cos x selesai dengan bentuk dasar trigonometri. Latihan: "
        "tentukan bentuk dasar untuk 1/x.",
        "Pembahasan tidak membahas integran yang tampak rumit tetapi sebenarnya bentuk dasar setelah disederhanakan.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan pertama.",
        "Memakai parsial pada bentuk dasar, sehingga hasilnya benar tetapi jalannya tidak efisien.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 pemeriksaan bentuk dasar.",
    ),
    s(
        "Membedakan integran yang menuntut beberapa teknik",
        "Pembaca mampu mengenali integran yang menuntut lebih dari satu teknik, lalu menyusun urutan pemakaiannya.",
        [
            "Contoh x arctan x dan ln x/x²",
            "Urutan teknik pada satu integran",
            "Pemeriksaan di antara langkah",
        ],
        "Sebagian integran menuntut dua teknik berurutan. Urutan pemakaiannya menentukan panjang pekerjaan, dan "
        "pemeriksaan di antara langkah mencegah kesalahan menumpuk.",
        "Pertama tentukan teknik pertama, lalu periksa hasil antara, kemudian terapkan teknik kedua, misalnya x arctan x.",
        "Contoh: x arctan x diselesaikan dengan parsial lebih dahulu, lalu sisa integrannya memerlukan pecahan parsial. "
        "Latihan: susun urutan untuk ln x/x².",
        "Pembahasan tidak membahas urutan yang lebih dari tiga teknik; prinsipnya sama, yaitu periksa di setiap langkah.",
        "Subbab ini memakai Subbab A dan menjadi latihan urutan.",
        "Menunda pemeriksaan hasil antara, sehingga kesalahan pada langkah pertama terbawa ke hasil akhir.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 beberapa teknik berurutan.",
    ),
    s(
        "Tabel keputusan berdasarkan bentuk integran",
        "Pembaca mampu memakai tabel keputusan untuk memilih teknik, lalu mencatat alasan pemilihannya.",
        [
            "Bentuk integran sebagai pintu masuk tabel",
            "Alasan pencatatan pilihan teknik",
            "Contoh empat integran yang berbeda",
        ],
        "Tabel keputusan memetakan bentuk integran ke teknik yang paling mungkin berhasil. Pencatatan alasan pilihan "
        "membantu pembaca meninjau kembali keputusannya.",
        "Pertama golongkan bentuk integrannya, lalu pilih teknik dari tabel, kemudian catat alasannya, misalnya empat "
        "integran berbeda.",
        "Contoh: hasil kali polinomial dan eksponen masuk parsial, sedangkan hasil bagi polinomial masuk pecahan parsial. "
        "Latihan: golongkan sin x/x dan x sin x.",
        "Pembahasan tidak memuat tabel sebagai hafalan; tabel dipakai sebagai alat bantu berpikir.",
        "Subbab ini memakai Subbab A sampai C dan menjadi ringkasan.",
        "Memakai tabel tanpa memeriksa bentuk integrannya, sehingga pilihan tekniknya tidak sesuai.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 tabel keputusan.",
    ),
    s(
        "Kasus batas: integran yang tidak tertutup sama sekali",
        "Pembaca mampu mengenali integran yang tidak memiliki antiturunan dasar, lalu memilih jalan pendekatan atau "
        "menyatakan batasnya.",
        [
            "Contoh e^{−x²} dan sin x/x",
            "Perbedaan tidak tertutup dan tidak terintegralkan",
            "Pilihan: deret, numerik, atau fungsi khusus",
        ],
        "Sebagian integran tidak memiliki antiturunan dalam fungsi dasar. Pengenalan dini terhadap keadaan itu mencegah "
        "pekerjaan tanpa akhir, dan jalan pendekatan menjadi pilihan yang jujur.",
        "Pertama periksa apakah bentuknya termasuk yang dikenal tidak tertutup, lalu pilih jalan pendekatan, kemudian "
        "nyatakan batasnya, misalnya e^{−x²}.",
        "Contoh: e^{−x²} dan sin x/x tidak tertutup, tetapi tetap dapat dihitung secara numerik. Latihan: tentukan status "
        "∫e^{−x}² dx.",
        "Pembahasan tidak membahas deret pangkat secara rinci; bentuk itu menjadi bahan Buku 32 Bab 4.",
        "Subbab ini menutup Bab 14 dan menjadi jembatan ke Bab 15.",
        "Menganggap integran yang tidak tertutup sebagai salah hitung, sehingga pekerjaan diulang tanpa hasil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 integran tak tertutup.",
    ),
)
