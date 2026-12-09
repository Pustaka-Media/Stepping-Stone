# -*- coding: utf-8 -*-
"""bab13_c07.py — Bab 7 Buku 13: Panjang Busur Kurva Kartesius."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Panjang Busur Kurva Kartesius",
    "Bab ini memindahkan gagasan potongan dari luas ke panjang. Potongan kecil kurva lurus didekati oleh segitiga kecil, "
    "dan unsur panjangnya itu dijumlahkan sepanjang kurva.",
    s(
        "Unsur panjang ds dan segitiga kecil",
        "Pembaca mampu menurunkan unsur panjang busur dari segitiga kecil, lalu menuliskannya dalam bentuk diferensial.",
        [
            "Potongan dx dan dy pada kurva",
            "Hubungan ds² = dx² + dy²",
            "Contoh y = x pada [0, 1]",
        ],
        "Potongan kecil kurva mendekati garis lurus, sehingga unsurnya membentuk segitiga siku-siku dengan sisi dx dan "
        "dy. Unsur panjang busur adalah sisi miring segitiga itu.",
        "Pertama ambil potongan kecil, lalu susun segitiganya, kemudian tuliskan unsur panjangnya, misalnya y = x.",
        "Contoh: pada y = x berlaku ds = √2 dx sehingga panjang pada [0, 1] adalah √2. Latihan: susun ds untuk y = 2x.",
        "Pembahasan tidak membahas pembuktian melalui jumlahan Riemann; gagasannya dipakai sebagai pendekatan.",
        "Subbab ini memakai Buku 10 Bab 1 dan menjadi dasar bab ini.",
        "Menjumlahkan dx saja tanpa unsur dy, sehingga panjangnya selalu sama dengan lebar selang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 unsur panjang busur.",
    ),
    s(
        "Rumus panjang busur dan penerapannya",
        "Pembaca mampu menerapkan rumus panjang busur pada kurva kartesius, lalu menghitung panjangnya.",
        [
            "L = ∫√(1 + (y′)²) dx",
            "Penurunan y terhadap x sebagai langkah pertama",
            "Contoh y = x^{3/2} pada [0, 1]",
        ],
        "Panjang busur dihitung dari integral akar satu ditambah kuadrat turunan. Turunan itu harus dicari lebih dahulu, "
        "dan hasilnya sering menuntut penyederhanaan sebelum diintegralkan.",
        "Pertama cari turunannya, lalu susun akarnya, kemudian integralkan, misalnya y = x^{3/2}.",
        "Contoh: panjang y = x^{3/2} pada [0, 1] adalah sekitar 1,4397. Latihan: hitung panjang y = x² pada [0, 1].",
        "Pembahasan tidak membahas bentuk yang menuntut substitusi trigonometri; teknik itu sudah dibahas pada Buku 11.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Menghilangkan akar pada rumus, sehingga panjangnya dihitung dari integral turunan saja.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 rumus panjang busur.",
    ),
    s(
        "Integran yang memerlukan penyederhanaan",
        "Pembaca mampu menyederhanakan integran panjang busur sebelum mengintegralkan, lalu memilih teknik yang tepat.",
        [
            "Bentuk akar yang menjadi kuadrat sempurna",
            "Penyederhanaan sebelum integrasi",
            "Contoh kurva yang integran akarnya sederhana",
        ],
        "Integran panjang busur sering tampak rumit tetapi menyederhana menjadi bentuk kuadrat sempurna. Penyederhanaan "
        "lebih dahulu mengubahnya menjadi bentuk dasar yang mudah.",
        "Pertama susun akarnya, lalu sederhanakan isinya, kemudian integrasikan, misalnya kurva dengan turunan linear.",
        "Contoh: isi akar yang berbentuk kuadrat sempurna membuat akarnya hilang sehingga integralnya menjadi polinomial. "
        "Latihan: sederhanakan isi akar untuk y = (2/3)x^{3/2}.",
        "Pembahasan tidak membahas penyederhanaan melalui substitusi; substitusi dipakai setelah penyederhanaan gagal.",
        "Subbab ini memakai Subbab B dan menjadi keterampilan aljabar.",
        "Mengintegralkan akar tanpa menyederhanakan isinya, sehingga bentuknya menjadi lebih rumit.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 penyederhanaan integran busur.",
    ),
    s(
        "Panjang busur yang ditulis terhadap y",
        "Pembaca mampu menyusun panjang busur terhadap y, lalu memilih peubah yang lebih sederhana.",
        [
            "L = ∫√(1 + (x′)²) dy",
            "Pemilihan peubah berdasarkan kemudahan",
            "Contoh x = y² pada [0, 1]",
        ],
        "Bila kurvanya lebih mudah ditulis sebagai x fungsi y, integral panjangnya disusun terhadap y. Pemilihan peubah "
        "tidak mengubah panjangnya, hanya panjang pekerjaannya.",
        "Pertama tuliskan kurvanya terhadap y, lalu susun integralnya, kemudian hitung, misalnya x = y².",
        "Contoh: panjang x = y² pada [0, 1] adalah sekitar 1,4789. Latihan: hitung panjang x = y³ pada [0, 1].",
        "Pembahasan tidak membahas kurva yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang "
        "lebih sederhana.",
        "Subbab ini memakai Subbab B dan menjadi pilihan peubah.",
        "Memakai rumus terhadap x pada kurva yang turunannya menuju tak hingga, sehingga integralnya tidak sah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 panjang busur terhadap y.",
    ),
    s(
        "Pendekatan numerik ketika integral tidak tertutup",
        "Pembaca mampu menaksir panjang busur melalui integrasi numerik, lalu menyatakan ketelitian taksirannya.",
        [
            "Integran yang tidak memiliki antiturunan dasar",
            "Aturan trapesium atau Simpson sebagai alat",
            "Contoh y = x² pada [0, 1]",
        ],
        "Sebagian integran panjang busur tidak memiliki antiturunan dasar. Pada keadaan itu, panjang busurnya ditaksir "
        "melalui integrasi numerik dengan ketelitian yang dinyatakan.",
        "Pertama periksa ketersediaan antiturunannya, lalu pilih aturan numeriknya, kemudian nyatakan taksirannya, "
        "misalnya y = x².",
        "Contoh: panjang y = x² pada [0, 1] sekitar 1,4789 dan ditaksir dengan aturan Simpson beberapa subselang. Latihan: "
        "taksir panjang y = x³ pada [0, 1].",
        "Pembahasan tidak membahas batas galat secara rinci; batas itu sudah dibahas pada Buku 10 Bab 16.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 16.",
        "Melaporkan taksiran tanpa menyebut ketelitiannya, sehingga angkanya tidak dapat dinilai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur numerik.",
    ),
    s(
        "Kasus batas: kurva dengan ujung yang tidak mulus",
        "Pembaca mampu memecah kurva di titik yang tidak mulus, lalu menghitung panjang setiap bagiannya.",
        [
            "Titik sudut pada kurva",
            "Pemecahan pada titik itu",
            "Contoh kurva bernilai mutlak",
        ],
        "Kurva yang memiliki titik sudut tidak memiliki turunan di titik itu, sehingga integralnya harus dipecah. Panjang "
        "keseluruhan adalah jumlah panjang setiap bagian yang mulus.",
        "Pertama cari titik sudutnya, lalu pecah integralnya, kemudian jumlahkan bagiannya, misalnya kurva bernilai mutlak.",
        "Contoh: panjang y = |x| pada [−1, 1] adalah 2√2, dihitung dari dua bagian lurus. Latihan: hitung panjang kurva "
        "yang terdiri atas dua segmen lurus.",
        "Pembahasan tidak membahas titik sudut yang tak terhingga jumlahnya; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 16.",
        "Mengintegralkan melewati titik sudut, sehingga turunan di titik itu dianggap ada padahal tidak.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 kurva tidak mulus.",
    ),
)
