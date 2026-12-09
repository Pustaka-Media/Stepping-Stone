# -*- coding: utf-8 -*-
"""bab08_c16.py — Bab 16 Buku 08: Keterbatasan Aproksimasi Linear dan Titik Gagalnya."""

from _umum import bab, s

BAB = bab(
    "Keterbatasan Aproksimasi Linear dan Titik Gagalnya",
    "Bab ini menganalisis kapan pendekatan linear kehilangan akurasinya: linearisasi di titik datar atau titik "
    "belok tetap sah bagi fungsi terdiferensialkan, sementara yang bisa gagal adalah target akurasi, galat relatif, "
    "atau radius pemakaian yang terlalu jauh dari titik sentuh.",
    s(
        "Membedakan keabsahan hampiran dari ketelitiannya",
        "Pembaca mampu membedakan hampiran yang sah tetapi tidak teliti dari hampiran yang tidak sah, lalu memberi "
        "contoh masing-masing.",
        [
            "Keabsahan: hampiran linear selalu ada bila turunannya ada",
            "Ketelitian: bergantung pada jarak, kelengkungan, dan target akurasi",
            "Contoh linearisasi di titik belok yang sah tetapi sangat kasar",
        ],
        "Keabsahan hampiran adalah sifat bahwa garis singgung memang ada di titik sentuh, sedangkan ketelitiannya "
        "adalah seberapa dekat hampiran itu dengan fungsi pada jarak tertentu. Keduanya dinilai terpisah.",
        "Pertama periksa keberadaan turunan di titik sentuh untuk menetapkan keabsahan, lalu hitung galat pada jarak "
        "yang dipakai, kemudian nilai ketelitiannya, misalnya linearisasi x³ di 0 sah tetapi galatnya x³ pada jarak "
        "x.",
        "Contoh: linearisasi f(x) = x³ di a = 0 sah karena turunannya ada, tetapi galat pada x = 0,5 mencapai 0,125 "
        "sehingga tidak teliti. Latihan: periksa keabsahan dan ketelitian linearisasi x⁴ di a = 0 pada x = 0,3.",
        "Pembahasan hanya membedakan kedua penilaian itu; pembahasan bentuk kurva di titik belok sudah ada pada Buku "
        "06 Bab 4 dan tidak diulang.",
        "Subbab ini memakai Bab 2 Subbab E dan menjadi kerangka Subbab B sampai E.",
        "Menyimpulkan hampiran tidak sah karena galatnya besar, padahal yang gagal hanyalah target ketelitiannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 keterbatasan "
        "hampiran linear.",
    ),
    s(
        "Titik datar: hampiran linear tidak memberi arah perubahan",
        "Pembaca mampu menjelaskan mengapa hampiran linear di titik dengan kemiringan nol tidak mampu memperkirakan "
        "arah perubahan, lalu menentukan apa yang masih dapat disimpulkan.",
        [
            "Hampiran linear yang berupa tetapan di titik datar",
            "Arah perubahan yang ditentukan oleh turunan kedua, bukan turunan pertama",
            "Contoh f(x) = x² di a = 0 dan f(x) = x³ di a = 0",
        ],
        "Titik datar adalah titik dengan f′ = 0, sehingga hampiran linearnya berupa tetapan. Pada keadaan itu arah "
        "perubahan tidak terbaca dari hampiran linear, tetapi dapat dibaca dari turunan kedua atau dari bentuk "
        "kurvanya.",
        "Pertama hitung f′, lalu periksa apakah nol di titik sentuh, kemudian periksa f″ untuk menetapkan arah, "
        "misalnya x² di 0 memberi L(x) = 0 dengan f″ = 2 > 0 sehingga kurvanya naik di kedua sisi.",
        "Contoh: x² di a = 0 memberi hampiran 0 dan galat x², sedangkan x³ di a = 0 memberi hampiran 0 dan fungsi "
        "yang naik di kedua sisi dengan titik belok. Latihan: tentukan hampiran linear x⁴ di a = 0 dan jelaskan "
        "bentuk galatnya.",
        "Pembahasan tidak menuntun pembaca ke hampiran kuadrat secara rinci; hampiran itu sudah dibahas pada Bab 11 "
        "dan hanya disebut sebagai jalan keluar.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menyimpulkan fungsi tidak berubah karena hampirannya tetapan, padahal fungsinya berubah dengan orde lebih "
        "tinggi.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 hampiran linear di titik stasioner.",
    ),
    s(
        "Radius pemakaian hampiran dan cara menetapkannya",
        "Pembaca mampu menetapkan radius pemakaian sebuah hampiran linear berdasarkan target akurasi, lalu "
        "memeriksanya dengan batas galat.",
        [
            "Arti radius pemakaian: jarak terjauh yang masih memenuhi target",
            "Penetapan melalui batas galat (M/2)(x − a)²",
            "Contoh radius untuk √(1 + x) dengan target galat 10⁻³",
        ],
        "Radius pemakaian adalah jarak terjauh dari titik sentuh tempat hampiran masih memenuhi target akurasi. "
        "Nilainya ditetapkan dengan menyelesaikan ketaksamaan batas galat terhadap jarak.",
        "Pertama tetapkan target galat, lalu susun batas galat sebagai fungsi jarak, kemudian selesaikan "
        "ketaksamaannya, misalnya batas (1/8)x² ≤ 10⁻³ memberi |x| ≤ 0,089.",
        "Contoh: untuk √(1 + x) dengan target 10⁻³ radiusnya sekitar 0,089, sehingga x = 0,1 sudah di luar radius itu. "
        "Latihan: tentukan radius pemakaian hampiran ln(1 + x) ≈ x dengan target 10⁻².",
        "Pembahasan hanya memakai batas galat orde dua; penentuan radius untuk hampiran orde tinggi memakai Bab 11 "
        "dengan pola yang sama.",
        "Subbab ini memakai batas galat Bab 3 Subbab B dan menjadi hasil utama bab ini.",
        "Menetapkan radius dari selisih yang tampak kecil pada gambar, padahal radius harus berasal dari target "
        "akurasi yang dinyatakan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 radius pemakaian hampiran.",
    ),
    s(
        "Target akurasi, galat relatif, dan pemilihan ukuran galat",
        "Pembaca mampu memilih ukuran galat yang sesuai dengan target akurasi, lalu menjelaskan akibat pemilihan "
        "yang keliru.",
        [
            "Target akurasi mutlak versus target akurasi relatif",
            "Kasus ketika galat absolut kecil tetapi galat relatif besar",
            "Contoh nilai fungsi yang sangat kecil",
        ],
        "Ukuran galat yang dipilih menentukan cara menilai keberhasilan hampiran. Untuk besaran yang nilainya besar, "
        "galat absolut lebih bermakna; untuk besaran yang nilainya kecil, galat relatif lebih bermakna.",
        "Pertama periksa besarnya nilai yang dihampiri, lalu pilih ukuran galat yang sesuai, kemudian nilai "
        "hasilnya, misalnya sin(0,001) dengan galat absolut 10⁻⁹ tetap bergalat relatif 10⁻⁶.",
        "Contoh: hampiran sin x ≈ x di x = 0,001 memberi galat absolut sekitar 1,7 × 10⁻¹⁰, yaitu galat relatif "
        "sekitar 1,7 × 10⁻⁷ yang jauh lebih kecil. Latihan: tentukan ukuran galat yang sesuai untuk menghampiri "
        "ln(1,0001).",
        "Pembahasan tidak membahas target akurasi statistika; yang dipakai hanya ukuran galat absolut dan relatif "
        "seperti pada Bab 1.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi bahan Subbab E.",
        "Memakai galat absolut untuk besaran kecil, sehingga hampiran yang sebenarnya sangat teliti dinilai buruk.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 ukuran galat pada "
        "hampiran.",
    ),
    s(
        "Kasus batas: hampiran linear pada fungsi dengan turunan tak terbatas",
        "Pembaca mampu menunjukkan keadaan ketika hampiran linear tidak dapat disusun karena turunannya tak "
        "terbatas, lalu menentukan langkah pengganti.",
        [
            "Contoh f(x) = x^{2/3} di a = 0 yang turunannya tak terbatas",
            "Kesimpulan bahwa hampiran linear tidak ada di titik itu",
            "Langkah pengganti: memilih titik sentuh lain atau memakai pendekatan berorde pecahan",
        ],
        "Turunan tak terbatas di titik sentuh membuat hampiran linear tidak dapat disusun, karena kemiringannya tidak "
        "berhingga. Pada keadaan itu titik sentuh harus digeser, atau hampiran diganti dengan bentuk lain.",
        "Pertama periksa apakah turunan terbatas di titik sentuh, lalu bila tidak geser titiknya, kemudian susun "
        "hampirannya, misalnya x^{2/3} harus dihampiri dari a = 1 dan bukan dari 0.",
        "Contoh: hampiran x^{2/3} di a = 1 memberi L(x) = 1 + (2/3)(x − 1), yang tidak dapat dipakai untuk x di "
        "dekat nol. Latihan: periksa apakah √x dapat dihampiri secara linear di a = 0.",
        "Pembahasan berhenti pada penggeseran titik sentuh; hampiran berorde pecahan tidak dibahas karena berada di "
        "luar cakupan buku ini.",
        "Subbab ini menutup Bab 16 dan menegaskan bahwa keabsahan hampiran menuntut keberadaan turunan yang "
        "berhingga.",
        "Memaksa menyusun hampiran linear di titik dengan turunan tak terbatas, sehingga kemiringannya ditulis "
        "sebagai bilangan besar yang tidak bermakna.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 hampiran di titik dengan turunan tak "
        "terbatas.",
    ),
)
