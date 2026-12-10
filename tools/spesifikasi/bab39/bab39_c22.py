# -*- coding: utf-8 -*-
"""bab39_c22.py — Bab 22 Buku 39: Peta Kepemilikan: Landasan Formal dan Batas Cakupannya."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan cakupan analisis real."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), catatan batas buku pengantar."
S3 = "MIT OpenCourseWare 18.100A, *Syllabus Notes*, cakupan dan batas mata kuliah."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan hubungan kalkulus dan analisis."

BAB = bab(
    "Peta Kepemilikan: Landasan Formal dan Batas Cakupannya",
    "Bab ini memetakan teorema mana yang menjadi wewenang buku ini dan mana yang diserahkan ke buku teknik, sehingga tidak ada "
    "teorema yang dipakai tanpa pemilik yang jelas.",
    "Pembahasan bersifat pemetaan. Teorema yang diserahkan ke buku lain hanya disebut namanya, bukan dibuktikan di sini.",
    s(
        "Teorema yang dibuktikan di buku ini",
        "Pembaca mampu menyebutkan teorema yang dibuktikan di buku ini.",
        ["Kelengkapan", "Teorema kekontinuan", "Teorema dasar kalkulus"],
        "Buku ini membuktikan kelengkapan sebagai hasil konstruksi, teorema kekontinuan, teorema nilai rata-rata, kekonvergenan "
        "seragam, kriteria keterintegralkan, dan teorema dasar kalkulus.",
        "Daftar teoremanya, tandai yang dibuktikan, lalu hubungkan dengan bab pembuktiannya.",
        "Contoh: teorema nilai antara dan teorema dasar kalkulus termasuk yang dibuktikan penuh. Latihan: sebutkan dua teorema lain "
        "yang termasuk daftar ini.",
        "Pembahasan tidak membahas teorema yang dibuktikan sebagian; daftar tegas dipakai.",
        "Subbab ini melanjutkan rantai Bab 21 dan menjadi sisi pertama peta.",
        "Menyebut teorema yang sebenarnya diterima sebagai teorema yang dibuktikan.",
        S3,
    ),
    s(
        "Hasil yang diterima dari buku lain",
        "Pembaca mampu menyebutkan hasil yang diterima dari buku lain tanpa dibuktikan ulang.",
        ["Aksioma lapangan", "Sifat eksponensial", "Rumus turunan elementer"],
        "Buku ini menerima aksioma lapangan dan urutan dari buku aljabar, sifat fungsi eksponensial dan logaritma dari buku "
        "kalkulus, serta rumus turunan fungsi elementer setelah keberadaannya dijamin.",
        "Daftar hasil yang diterima, sebutkan asal buku atau rumpunnya, lalu tandai bahwa hasil itu tidak dibuktikan di sini.",
        "Contoh: rumus turunan fungsi sinus dipakai tanpa diturunkan dari definisi pada buku ini. Latihan: sebutkan dua hasil lain "
        "yang diterima dari buku kalkulus.",
        "Pembahasan tidak membahas isi buku lain; asal hasilnya yang dicatat.",
        "Subbab ini melanjutkan Subbab A dan menjadi sisi kedua peta.",
        "Menganggap hasil yang diterima sudah dibuktikan pada buku ini.",
        S1,
    ),
    s(
        "Hasil yang diserahkan ke buku teknik",
        "Pembaca mampu menyebutkan hasil yang diserahkan ke buku teknik.",
        ["Teorema Taylor", "Persamaan diferensial", "Analisis kompleks"],
        "Buku ini tidak membuktikan teorema Taylor secara penuh, tidak membahas persamaan diferensial, dan tidak membahas analisis "
        "fungsi kompleks. Ketiganya diserahkan pada buku teknik atau rumpun lain.",
        "Daftar hasil yang diserahkan, sebutkan penerimanya, lalu tandai bahwa buku ini tidak menjanjikannya.",
        "Contoh: penggunaan deret Taylor di buku teknik tidak disertai bukti sisa di buku ini. Latihan: sebutkan dua hasil lain yang "
        "diserahkan ke rumpun lain.",
        "Pembahasan tidak membahas alasan pemilihan cakupan; batasnya yang dicatat.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi sisi ketiga peta.",
        "Menganggap buku ini membuktikan seluruh teorema yang dipakai buku teknik.",
        S2,
    ),
    s(
        "Mengapa batas cakupan perlu tegas",
        "Pembaca mampu menjelaskan pentingnya batas cakupan yang tegas.",
        ["Menghindari klaim berlebih", "Menghindari celah", "Rujukan yang jelas"],
        "Batas cakupan yang tegas mencegah klaim berlebih dan mencegah celah pembuktian yang tidak disadari. Setiap teorema yang "
        "dipakai harus punya pemilik yang jelas beserta tempat pembuktiannya.",
        "Periksa satu teorema yang dipakai, telusuri pemiliknya, lalu pastikan tempat pembuktiannya tercatat.",
        "Contoh: memakai teorema Taylor tanpa menandai bahwa buktinya di buku lain membuat rantainya tampak lengkap padahal tidak. "
        "Latihan: telusuri pemilik dua teorema yang Anda pakai.",
        "Pembahasan tidak membahas tata kelola rujukan secara formal; pencatatan pemilik yang ditekankan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi alasan pemetaan.",
        "Memakai hasil tanpa menyebut asalnya sehingga batas cakupannya kabur.",
        S4,
    ),
    s(
        "Ringkasan kepemilikan",
        "Pembaca mampu menyusun ringkasan kepemilikan dalam satu tabel.",
        ["Tiga golongan", "Tempat pembuktian", "Pemakaian"],
        "Ringkasan kepemilikan memuat tiga golongan: yang dibuktikan di buku ini, yang diterima dari buku lain, dan yang diserahkan "
        "ke buku lain. Tiap golongan disertai tempat pembuktiannya dan bentuk pemakaiannya.",
        "Susun tabelnya, isi tiap golongan, lalu periksa tidak ada teorema yang tidak tergolong.",
        "Contoh: teorema nilai ekstrem tergolong golongan pertama dengan pembuktian pada Bab 5. Latihan: lengkapi tabel untuk lima "
        "teorema yang Anda pilih.",
        "Pembahasan tidak membahas seluruh teorema; contoh pengisian tabel dipakai.",
        "Subbab ini menutup Bab 22 dan menyambung ke jembatan intuisi Bab 23.",
        "Membiarkan satu teorema tanpa golongan sehingga asalnya tidak jelas.",
        S1,
    ),
)
