# -*- coding: utf-8 -*-
"""bab11_c03.py — Bab 3 Buku 11: Integrasi Parsial Dasar dan Pemilihan u serta dv."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integrasi Parsial: Dasar dan Pemilihan u serta dv",
    "Bab ini menurunkan rumus integrasi parsial dari aturan hasil kali, lalu melatih pemilihan bagian yang diturunkan "
    "dan bagian yang diintegrasikan. Pemilihan itulah yang menentukan berhasil atau tidaknya cara ini.",
    s(
        "Rumus integrasi parsial dari aturan hasil kali",
        "Pembaca mampu menurunkan rumus integrasi parsial dari aturan hasil kali, lalu menuliskannya dalam bentuk yang "
        "siap dipakai.",
        [
            "Aturan hasil kali sebagai asal rumus",
            "Bentuk ∫u dv = uv − ∫v du",
            "Contoh ∫x e^x dx",
        ],
        "Integrasi parsial berasal dari aturan hasil kali yang diintegrasikan pada kedua ruas. Rumusnya memindahkan "
        "kesulitan dari satu integral ke integral lain yang diharapkan lebih sederhana.",
        "Pertama pilih u dan dv, lalu hitung du dan v, kemudian susun hasilnya, misalnya u = x dan dv = e^x dx.",
        "Contoh: ∫x e^x dx = x e^x − e^x + C. Latihan: kerjakan ∫x cos x dx dengan rumus yang sama.",
        "Pembahasan tidak membuktikan rumus secara formal; penurunannya menjadi bahan Buku 39.",
        "Subbab ini memakai aturan hasil kali Buku 04 Bab 3 dan menjadi dasar seluruh bab.",
        "Menukar peran u dan dv, sehingga integral baru menjadi lebih rumit daripada aslinya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 rumus integrasi "
        "parsial.",
    ),
    s(
        "Memilih u dengan patokan LIATE",
        "Pembaca mampu memilih u menurut urutan logaritma, invers trigonometri, aljabar, trigonometri, dan eksponensial, "
        "lalu menjelaskan alasan urutan itu.",
        [
            "Urutan LIATE dan alasan pemilihannya",
            "Fungsi yang turunannya menjadi lebih sederhana diletakkan sebagai u",
            "Contoh ∫x ln x dx dan ∫x² e^x dx",
        ],
        "Patokan LIATE memilih u dari jenis fungsi yang turunannya paling menyederhana. Urutan itu bukan aturan mutlak, "
        "tetapi mempersingkat percobaan.",
        "Pertama tentukan jenis kedua fungsi, lalu pilih u menurut urutan LIATE, kemudian periksa apakah integral baru "
        "lebih sederhana, misalnya x ln x.",
        "Contoh: pada ∫x ln x dx dipilih u = ln x sehingga hasilnya x² ln x/2 − x²/4 + C. Latihan: pilih u untuk "
        "∫x sin x dx.",
        "Pembahasan tidak membahas bentuk yang tidak mengikuti LIATE; pada bentuk itu pemilihan dilakukan dengan "
        "mencoba.",
        "Subbab ini memakai Subbab A dan menjadi patokan kerja.",
        "Memilih u dari jenis eksponensial, sehingga turunannya tidak menyederhanakan bentuk integral baru.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 pemilihan u.",
    ),
    s(
        "Bentuk yang memerlukan parsial sekali dan berhenti",
        "Pembaca mampu mengenali bentuk yang selesai setelah satu kali parsial, lalu memeriksa hasilnya.",
        [
            "Ciri: integral baru termasuk bentuk dasar",
            "Pemeriksaan hasil dengan penurunan",
            "Contoh ∫ln x dx dan ∫x e^{2x} dx",
        ],
        "Sebagian bentuk selesai setelah satu kali integrasi parsial karena integral baru yang muncul sudah termasuk "
        "bentuk dasar. Pengenalan ciri ini menghemat langkah.",
        "Pertama lakukan satu kali parsial, lalu periksa bentuk integral barunya, kemudian selesaikan bila sudah "
        "sederhana, misalnya ln x.",
        "Contoh: ∫ln x dx = x ln x − x + C. Latihan: kerjakan ∫x e^{2x} dx.",
        "Pembahasan tidak membahas bentuk yang memerlukan parsial berulang; bentuk itu dibahas pada Bab 4.",
        "Subbab ini memakai Subbab B dan menjadi penerapan pertama.",
        "Mengulang parsial pada integral yang sudah termasuk bentuk dasar, sehingga pekerjaan berputar tanpa hasil.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.4 parsial sekali.",
    ),
    s(
        "Parsial pada integral dengan batas",
        "Pembaca mampu menerapkan integrasi parsial pada integral tentu, lalu menilai batasnya dengan benar.",
        [
            "Rumus parsial dengan batas pada kedua suku",
            "Penilaian uv di batas dan integral sisanya",
            "Contoh ∫₀¹ x e^x dx",
        ],
        "Pada integral tentu, suku uv ikut dinilai di batas, sedangkan integral sisanya masih memuat batas yang sama. "
        "Keduanya harus diselesaikan sebelum hasilnya ditulis.",
        "Pertama tentukan u dan dv, lalu nilai uv di batas, kemudian hitung integral sisanya pada batas yang sama, "
        "misalnya x e^x pada [0, 1].",
        "Contoh: ∫₀¹ x e^x dx = 1. Latihan: hitung ∫₁^e ln x dx.",
        "Pembahasan tidak membahas pemilihan mana yang lebih murah antara parsial dan substitusi pada integral tentu; "
        "perbandingan itu dibahas pada Bab 15.",
        "Subbab ini memakai Bab 10 Bab 7 dan Subbab A.",
        "Menilai batas hanya pada suku uv tanpa menilai integral sisanya, sehingga hasilnya tidak lengkap.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 parsial pada integral tentu.",
    ),
    s(
        "Kasus batas: pemilihan yang membuat integral berputar",
        "Pembaca mampu mengenali pemilihan u dan dv yang menghasilkan bentuk berputar, lalu memperbaikinya dengan "
        "menukar peran keduanya.",
        [
            "Gejala: integral baru menyerupai integral awal dengan peran tertukar",
            "Perbaikan: tukar pilihan u dan dv",
            "Contoh ∫e^x cos x dx",
        ],
        "Sebagian pemilihan menghasilkan integral baru yang menyerupai aslinya. Menukar peran u dan dv biasanya "
        "memperbaiki keadaan itu, dan bentuk sikliknya diselesaikan pada Bab 4.",
        "Pertama periksa bentuk integral baru, lalu tukar pilihan bila perlu, kemudian periksa apakah integralnya "
        "menjadi lebih sederhana, misalnya e^x cos x.",
        "Contoh: pada ∫e^x cos x dx pemilihan u = e^x membuat bentuk berputar, sehingga urutan LIATE perlu diikuti. "
        "Latihan: tentukan pilihan u untuk ∫e^x sin x dx.",
        "Pembahasan tidak menyelesaikan bentuk siklik di sini; penyelesaiannya ada pada Bab 4.",
        "Subbab ini menutup Bab 3 dan menjadi jembatan ke Bab 4.",
        "Mempertahankan pilihan yang membuat bentuk berputar, sehingga integralnya tidak pernah selesai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 kesalahan pemilihan u.",
    ),
)
