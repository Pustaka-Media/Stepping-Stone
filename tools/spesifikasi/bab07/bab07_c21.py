# -*- coding: utf-8 -*-
"""bab07_c21.py — Bab 21 Buku 07: Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik."""

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik",
    "Bab ini memeriksa hasil turunan implisit dan invers terhadap tampilan grafik untuk memastikan kebenaran "
    "tiap langkah. Spesifikasi kasusnya ditetapkan lebih dahulu, yaitu satu kurva implisit tertentu beserta "
    "titik uji dan hasil periksa yang harus diserahkan, sehingga penutup buku ini berakhir pada satu dokumen "
    "yang dapat diperiksa butir demi butir.",
    s(
        "Spesifikasi kasus: kurva x² + 4y² = 16",
        "Pembaca mampu menetapkan spesifikasi kasus verifikasi untuk x² + 4y² = 16, yaitu daftar titik uji dan "
        "keluaran yang harus diserahkan.",
        [
            "Penetapan empat titik uji: dua pada cabang atas dan dua pada cabang bawah",
            "Daftar keluaran: turunan, kemiringan, garis singgung, dan gambar",
            "Pemeriksaan bahwa setiap titik uji benar-benar terletak pada kurva",
        ],
        "Spesifikasi kasus adalah penetapan lebih dahulu apa yang akan diperiksa dan apa yang akan diserahkan. "
        "Tanpa spesifikasi, verifikasi mudah menyimpang menjadi pemeriksaan gambar secara umum.",
        "Pertama pilih titik uji yang memenuhi persamaan, lalu tetapkan keluaran yang diminta, kemudian periksa "
        "kelengkapan titiknya, misalnya (2, √3) dan (0, 2) pada cabang atas serta (2, −√3) dan (0, −2) pada "
        "cabang bawah.",
        "Contoh: titik (2, √3) memenuhi x² + 4y² = 4 + 12 = 16, dan titik (0, 2) memenuhi 0 + 16 = 16 sehingga "
        "keduanya sah sebagai titik uji. Latihan: periksa apakah (3, 1) terletak pada kurva itu.",
        "Pembahasan hanya pada satu kurva; kurva lain diperiksa dengan pola yang sama dan tidak ditambah di "
        "sini.",
        "Subbab ini memakai Bab 7 Subbab E dan menjadi dasar Subbab B sampai F.",
        "Memilih titik uji tanpa memasukkannya ke persamaan, sehingga titik yang tidak terletak pada kurva ikut "
        "diperiksa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 verifikasi hasil "
        "pada kurva implisit.",
    ),
    s(
        "Menurunkan dan menghitung kemiringan di titik uji",
        "Pembaca mampu menurunkan x² + 4y² = 16, lalu menghitung kemiringan di keempat titik uji beserta "
        "tandanya.",
        [
            "Hasil turunan y′ = −x/(4y)",
            "Kemiringan di empat titik uji beserta tandanya",
            "Pemeriksaan tanda terhadap arah cabang pada gambar",
        ],
        "Kemiringan di titik uji adalah nilai dy/dx pada titik itu. Tandanya harus sesuai dengan arah cabang, "
        "yaitu negatif pada cabang atas di kuadran pertama dan positif pada cabang bawah di kuadran yang sama.",
        "Pertama turunkan persamaannya secara implisit, lalu masukkan koordinat setiap titik uji, kemudian "
        "periksa tandanya, misalnya y′ = −x/(4y) memberi −1/(2√3) ≈ −0,2887 di (2, √3).",
        "Contoh: di (2, √3) kemiringannya ≈ −0,2887, di (0, 2) kemiringannya 0, di (2, −√3) kemiringannya ≈ "
        "0,2887, dan di (0, −2) kemiringannya 0. Latihan: hitung kemiringan di titik (4, 0) dan jelaskan "
        "hasilnya.",
        "Pembahasan tidak mengulang penurunan implisit yang sudah dibahas pada Bab 1; di sini hasilnya dipakai "
        "sebagai bahan verifikasi.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi bahan Subbab C.",
        "Menghitung kemiringan tanpa memperhatikan tanda y, sehingga kemiringan di cabang bawah bertanda salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan pada titik uji kurva elips.",
    ),
    s(
        "Menuliskan garis singgung dan memeriksanya pada gambar",
        "Pembaca mampu menuliskan garis singgung di setiap titik uji, lalu memeriksanya terhadap gambar kurva "
        "dan garis bantunya.",
        [
            "Penulisan persamaan garis singgung di empat titik uji",
            "Pemeriksaan bahwa garis singgung menyentuh kurva hanya di titik itu secara lokal",
            "Contoh garis singgung tegak di titik (4, 0)",
        ],
        "Pemeriksaan garis singgung adalah kegiatan mencocokkan persamaan garis dengan gambar kurva di sekitar "
        "titik singgung. Garis yang benar akan tampak menyinggung kurva dan tidak memotongnya di sekitar titik "
        "itu.",
        "Pertama tulis persamaan garis singgung dengan kemiringan hasil Subbab B, lalu gambar garis itu bersama "
        "kurvanya, kemudian periksa persentuhannya, misalnya di (2, √3) garisnya y − √3 = −0,2887(x − 2).",
        "Contoh: di (4, 0) garis singgungnya x = 4 karena kemiringannya tidak berhingga, dan garis itu tegak "
        "menyinggung ujung kanan elips. Latihan: tuliskan garis singgung di (0, 2) dan periksa gambarnya.",
        "Pembahasan tidak menuntut ketepatan gambar; yang diperiksa hanya kesesuaian arah garis dengan arah "
        "kurva di titik itu.",
        "Subbab ini memakai Subbab B dan Bab 3 Subbab D, lalu menjadi bahan Subbab D.",
        "Menggambar garis singgung yang memotong kurva di titik lain, sehingga arahnya tidak sesuai dengan "
        "kemiringan yang dihitung.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan garis singgung pada "
        "kurva implisit.",
    ),
    s(
        "Memeriksa hasil invers melalui pencerminan",
        "Pembaca mampu memverifikasi hasil turunan invers dengan mencerminkan gambar dan membandingkan "
        "kemiringannya pada titik pasangan.",
        [
            "Pencerminan kurva terhadap garis y = x sebagai pemeriksaan",
            "Perbandingan kemiringan pada titik pasangan yang saling berkebalikan",
            "Contoh pemeriksaan pada f(x) = √(4 − x²) dan inversnya",
        ],
        "Pemeriksaan pencerminan adalah cara memastikan hasil turunan invers dengan melihat gambar cerminnya. "
        "Kemiringan pada titik pasangan harus saling berkebalikan.",
        "Pertama pilih satu cabang yang satu-satu, lalu cerminkan kurvanya terhadap y = x, kemudian bandingkan "
        "kemiringan di titik pasangan, misalnya cabang atas elips yang dibatasi pada [0, 4] memberi fungsi "
        "y = 2√(1 − x²/16).",
        "Contoh: fungsi y = 2√(1 − x²/16) pada [0, 4] mempunyai invers yang berkemiringan kebalikan di setiap "
        "titik pasangan. Latihan: periksa kemiringan invers di titik pasangan (2, √3).",
        "Pembahasan berbatas pada satu cabang; pencerminan seluruh elips tidak menghasilkan fungsi sehingga "
        "tidak dipakai sebagai pemeriksaan.",
        "Subbab ini memakai Bab 19 Subbab D dan menjadi bahan Subbab E.",
        "Mencerminkan seluruh kurva tertutup, sehingga hasilnya bukan grafik fungsi dan tidak dapat dibandingkan "
        "kemiringannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 pemeriksaan "
        "invers melalui pencerminan.",
    ),
    s(
        "Keluaran periksa yang harus diserahkan",
        "Pembaca mampu menyusun keluaran periksa lima bagian untuk kasus ini, yaitu titik uji, turunan, "
        "kemiringan, garis singgung, dan catatan pemeriksaan.",
        [
            "Lima bagian keluaran beserta isi setiap bagian",
            "Aturan penulisan catatan pemeriksaan yang menyebut sumber setiap ciri",
            "Contoh keluaran lengkap untuk kasus x² + 4y² = 16",
        ],
        "Keluaran periksa adalah dokumen hasil verifikasi yang memuat lima bagian tetap. Setiap bagian merujuk "
        "satu langkah kerja yang sudah dibahas pada subbab sebelumnya.",
        "Pertama susun tabel titik uji, lalu tulis turunan dan kemiringannya, kemudian garis singgung, dan tutup "
        "dengan catatan pemeriksaan, misalnya catatan yang menyebut bahwa tanda kemiringan sesuai dengan arah "
        "cabang pada gambar.",
        "Contoh: keluaran kasus ini memuat empat titik uji, turunan y′ = −x/(4y), empat kemiringan, empat garis "
        "singgung, dan catatan kesesuaian dengan gambar. Latihan: susun keluaran untuk kurva x² − y² = 4 dengan "
        "pola yang sama.",
        "Pembahasan tidak mengatur format tipografi; yang ditetapkan hanya lima bagian dan aturan penyebutan "
        "sumber ciri.",
        "Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk akhir pekerjaan buku ini.",
        "Menuliskan catatan pemeriksaan tanpa menyebut sumber ciri, sehingga kesesuaiannya tidak dapat diperiksa "
        "ulang.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 pemeriksaan hasil terhadap asal "
        "hitungannya.",
    ),
    s(
        "Kasus batas: hasil periksa yang gagal dan perbaikannya",
        "Pembaca mampu menemukan kegagalan pada hasil periksa, lalu memperbaikinya dengan mengulang hanya langkah "
        "yang salah.",
        [
            "Tiga kegagalan lazim: titik uji tidak sah, tanda kemiringan salah, dan garis singgung salah tempat",
            "Perbaikan terarah tanpa mengulang seluruh pekerjaan",
            "Contoh perbaikan pada kasus x² + 4y² = 16",
        ],
        "Kegagalan hasil periksa adalah keadaan ketika satu bagian keluaran tidak sesuai dengan gambar atau "
        "dengan hitungan lain. Perbaikannya terarah, yaitu mengulang hanya langkah yang menghasilkan bagian itu.",
        "Pertama catat bagian yang gagal, lalu lacak ke subbab penghasilnya, kemudian ulangi langkah itu, "
        "misalnya tanda kemiringan yang salah diperbaiki dengan memeriksa tanda y pada Subbab B.",
        "Contoh: keluaran yang menempatkan garis singgung tegak di (0, 2) gagal karena di titik itu "
        "kemiringannya 0, bukan tegak, dan perbaikannya cukup memindahkan garis tegak ke (4, 0). Latihan: "
        "perbaiki keluaran yang memakai titik (3, 1) sebagai titik uji.",
        "Pembahasan berhenti pada tiga jenis kegagalan; kegagalan yang berasal dari kesalahan aturan turunan "
        "sudah dibahas pada Bab 18.",
        "Subbab ini menutup buku dengan menegaskan bahwa verifikasi adalah bagian pekerjaan, bukan tambahan di "
        "akhir.",
        "Mengulang seluruh keluaran setiap kali satu bagian gagal, sehingga waktunya habis dan kesalahan yang "
        "sama mudah muncul lagi.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1 pemeriksaan hasil dan "
        "perbaikan terarah.",
    ),
)
