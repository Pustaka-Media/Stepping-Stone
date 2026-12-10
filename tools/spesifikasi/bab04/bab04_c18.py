# -*- coding: utf-8 -*-
"""bab04_c18.py — Bab 18 Buku 04: Kesalahan Umum pada Aturan Diferensiasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum pada Aturan Diferensiasi",
    "Bab ini menyusun galeri kesalahan yang paling sering muncul pada penurunan fungsi, beserta gejala dan cara "
    "memperbaikinya. Setiap kesalahan dipilih karena lolos dari pemeriksaan sepintas dan baru ketahuan ketika hasilnya "
    "dipakai.",
    s(
        "Menurunkan hasil kali dan hasil bagi sebagai penjumlahan atau pembagian turunan",
        "Pembaca mampu mengenali kesalahan distribusi aturan pada hasil kali dan hasil bagi, lalu menuliskan bentuk yang "
        "benar.",
        [
            "Kekeliruan (uv)′ = u′v′ dan (u/v)′ = u′/v′",
            "Gejala: derajat hasil turunan terlalu rendah",
            "Contoh (x²)(x³) yang dihitung 2x · 3x²",
        ],
        "Kesalahan distribusi terjadi ketika aturan hasil kali dan hasil bagi diperlakukan seperti aturan jumlah. Pada "
        "aturan jumlah, penurunan boleh dilakukan suku per suku, sedangkan pada hasil kali dan hasil bagi tidak.",
        "Pertama kenali bentuk hasil kali atau hasil bagi, lalu tuliskan aturan yang berlaku, kemudian periksa derajat "
        "hasilnya, misalnya (x²)(x³) = x⁵ berturunan 5x⁴ dan bukan 6x³.",
        "Contoh: (x²)(x³) yang diturunkan sebagai 2x · 3x² = 6x³ salah, sedangkan hasil benarnya 5x⁴. Latihan: perbaiki "
        "penurunan (x + 1)/(x − 1) yang ditulis 1/1.",
        "Pembahasan tidak mengulang penurunan aturan hasil kali dan hasil bagi; keduanya sudah dibahas pada Bab 3 dan "
        "Bab 5.",
        "Subbab ini memakai Bab 3 Subbab B dan Bab 5 Subbab A dan menjadi kesalahan pertama pada galeri ini.",
        "Menghafal (uv)′ = u′v′ karena bentuknya tampak sejalan dengan aturan jumlah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.2 kesalahan lazim aturan "
        "hasil kali.",
    ),
    s(
        "Melupakan turunan fungsi dalam pada aturan rantai",
        "Pembaca mampu menemukan faktor yang hilang pada aturan rantai, lalu melengkapinya dengan turunan fungsi dalam.",
        [
            "Gejala: hasil terlalu sederhana dan kehilangan faktor konstan",
            "Perbandingan sin(2x) dengan sin x",
            "Contoh e^{3x} dan (2x + 1)⁵",
        ],
        "Kesalahan ini muncul ketika lapisan dalam dianggap turunannya satu. Fungsi dengan koefisien di dalam, seperti "
        "2x atau 3x, selalu menyumbang faktor tambahan.",
        "Pertama tandai lapisan dalam, lalu turunkan lapisan itu, kemudian kalikan hasilnya, misalnya sin(2x) memberi "
        "faktor 2 dari turunan 2x.",
        "Contoh: turunan sin(2x) adalah 2 cos(2x), bukan cos(2x), dan turunan e^{3x} adalah 3e^{3x}. Latihan: lengkapi "
        "turunan (5x − 1)⁴ yang ditulis 4(5x − 1)³.",
        "Pembahasan tidak mengulang aturan rantai berlapis; urutan lapisannya sudah dibahas pada Bab 15 Subbab B.",
        "Subbab ini memakai Bab 15 Subbab A dan menjadi kesalahan kedua pada galeri.",
        "Menurunkan fungsi dalam sebagai satu karena bentuknya hanya satu huruf, misalnya 3x dikira berturunan 1.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 kesalahan lazim aturan rantai.",
    ),
    s(
        "Mencampur aturan pangkat dengan aturan eksponensial",
        "Pembaca mampu membedakan penurunan pangkat peubah dari pangkat konstan, lalu memperbaiki hasil yang tertukar.",
        [
            "Kekeliruan menurunkan x^n sebagai n^x dan sebaliknya",
            "Gejala: hasil memuat ln pada fungsi pangkat atau tidak memuatnya pada fungsi eksponen",
            "Contoh x³, 3^x, dan x^x",
        ],
        "Aturan pangkat berlaku ketika peubah berada di basis, sedangkan aturan eksponensial berlaku ketika peubah "
        "berada di pangkat. Tertukarnya keduanya menghasilkan bentuk yang tidak mungkin benar.",
        "Pertama tentukan letak peubahnya, lalu pilih aturannya, kemudian periksa hasilnya pada satu titik, misalnya x³ "
        "berturunan 3x² tanpa ln, sedangkan 3^x berturunan 3^x ln 3.",
        "Contoh: x³ berturunan 3x², 3^x berturunan 3^x ln 3, dan x^x memerlukan diferensiasi logaritmik. Latihan: "
        "perbaiki turunan x^5 yang ditulis 5^x ln 5.",
        "Pembahasan berhenti pada tiga bentuk itu; bentuk lain yang mirip sudah dibahas pada Bab 15 Subbab E.",
        "Subbab ini memakai Bab 6 Subbab C dan Bab 15 Subbab E dan menjadi kesalahan ketiga pada galeri.",
        "Memakai pola yang sama untuk semua bentuk berpangkat tanpa memeriksa letak peubahnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.9 kesalahan lazim fungsi eksponen.",
    ),
    s(
        "Kesalahan tanda pada penurunan fungsi trigonometri dan hasil bagi",
        "Pembaca mampu menemukan kesalahan tanda pada turunan kosinus, tangen, dan hasil bagi, lalu memperbaikinya.",
        [
            "Kekeliruan tanda pada turunan cos x dan pada pembilang aturan hasil bagi",
            "Gejala: fungsi yang seharusnya turun justru dilaporkan naik",
            "Contoh cos x dan tan x",
        ],
        "Kesalahan tanda sering muncul karena turunan kosinus bertanda negatif dan aturan hasil bagi memuat "
        "pengurangan. Tanda yang hilang membuat arah fungsi terbalik.",
        "Pertama tuliskan bentuk turunan yang benar, lalu periksa tandanya pada satu titik, kemudian bandingkan dengan "
        "arah fungsi, misalnya cos x turun di sekitar nol sehingga turunannya negatif.",
        "Contoh: turunan cos x adalah −sin x, bukan sin x, dan turunan tan x adalah sec²x yang selalu positif. Latihan: "
        "perbaiki turunan 1/x yang ditulis 1/x².",
        "Pembahasan tidak mengulang penurunan aturan hasil bagi; bentuknya sudah dibahas pada Bab 5 Subbab A.",
        "Subbab ini memakai Bab 5 dan Bab 6 dan menjadi kesalahan keempat pada galeri.",
        "Membuang tanda negatif karena dianggap hanya hiasan, sehingga arah fungsi seluruhnya terbalik.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §3.5 kesalahan tanda fungsi trigonometri.",
    ),
    s(
        "Menurunkan fungsi yang tidak terturunkan di suatu titik",
        "Pembaca mampu mengenali titik yang tidak boleh dimasuki ke rumus turunan, lalu memilih cara lain untuk titik "
        "itu.",
        [
            "Titik sudut, titik ujung, dan titik dengan garis singgung tegak",
            "Gejala: hasil di titik itu bertentangan dengan grafik",
            "Contoh |x| di x = 0 dan ∛x di x = 0",
        ],
        "Rumus turunan hanya berlaku di titik yang termasuk daerah terturunkan. Memasukkan titik sudut ke rumus "
        "menghasilkan nilai yang tidak bermakna.",
        "Pertama periksa apakah titik itu berada di daerah terturunkan, lalu pilih cara lain bila tidak, kemudian "
        "laporkan hasilnya secara eksplisit, misalnya |x| tidak terturunkan di x = 0.",
        "Contoh: |x| diturunkan menjadi 1 untuk x > 0 dan −1 untuk x < 0, tetapi tidak ada di x = 0; ∛x mempunyai garis "
        "singgung tegak di x = 0. Latihan: periksa turunan √x di x = 0.",
        "Pembahasan tidak mengulang penggolongan titik tak terturunkan; hal itu sudah dibahas pada Bab 11.",
        "Subbab ini memakai Bab 10 sampai Bab 12 dan menjadi kesalahan kelima pada galeri.",
        "Memakai rumus turunan tanpa memeriksa domainnya, sehingga titik sudut dilaporkan memiliki turunan tertentu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 kesalahan pada titik tak "
        "terturunkan.",
    ),
    s(
        "Menganggap hasil turunan selalu dapat disederhanakan lebih jauh",
        "Pembaca mampu membedakan bentuk yang masih dapat disederhanakan dari bentuk yang sudah final, lalu berhenti "
        "pada waktu yang tepat.",
        [
            "Penyederhanaan berlebihan yang menghilangkan tanda atau domain",
            "Gejala: pekerjaan panjang tanpa perubahan nilai yang berarti",
            "Contoh turunan x/(x² + 1)",
        ],
        "Tidak setiap bentuk hasil turunan perlu disederhanakan lebih jauh. Penyederhanaan yang berlebihan menghabiskan "
        "waktu dan membuka peluang kesalahan baru.",
        "Pertama periksa apakah penyederhanaan mengubah nilai atau domain, lalu berhenti bila tidak ada manfaat, "
        "kemudian tuliskan bentuk akhir yang paling terbaca, misalnya (1 − x²)/(x² + 1)² sudah final.",
        "Contoh: turunan x/(x² + 1) adalah (1 − x²)/(x² + 1)² dan tidak perlu dipecah menjadi dua pecahan. Latihan: "
        "tentukan bentuk akhir turunan x²/(x + 1).",
        "Pembahasan tidak membahas penyederhanaan yang mengubah domain; keadaan itu sudah dibahas pada Bab 16 Subbab E.",
        "Subbab ini memakai Bab 16 Subbab D dan menjadi kesalahan keenam pada galeri.",
        "Memecah pecahan hasil turunan menjadi dua suku yang justru menyulitkan penentuan tanda.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.3 bentuk akhir hasil turunan.",
    ),
    s(
        "Kasus batas: kesalahan yang hanya muncul pada fungsi majemuk panjang",
        "Pembaca mampu menemukan kesalahan yang tersembunyi pada fungsi majemuk panjang, lalu memilih pemeriksaan yang "
        "paling mungkin menangkapnya.",
        [
            "Kesalahan yang tidak muncul pada soal pendek",
            "Pemeriksaan bertahap per lapisan",
            "Contoh y = ln(√(x² + 1)) sin(2x)",
        ],
        "Sebagian kesalahan hanya muncul ketika beberapa aturan dipakai bersamaan. Pada bentuk semacam itu, pemeriksaan "
        "bertahap per lapisan lebih berguna daripada pemeriksaan menyeluruh di akhir.",
        "Pertama pecah fungsi menjadi lapisan, lalu periksa turunan setiap lapisan, kemudian susun kembali, misalnya "
        "ln(√(x² + 1)) disederhanakan menjadi ½ ln(x² + 1) lebih dahulu.",
        "Contoh: y = ln(√(x² + 1)) sin(2x) lebih mudah diperiksa setelah lapisan logaritmanya disederhanakan. Latihan: "
        "tentukan urutan pemeriksaan untuk y = e^{sin(x²)}.",
        "Pembahasan berhenti pada pilihan pemeriksaan; penyusunan laporan pemeriksaan dibahas pada Bab 20.",
        "Subbab ini menutup Bab 18 dan menjadi bahan Bab 19 dan Bab 20.",
        "Memeriksa hasil akhir secara menyeluruh tanpa memeriksa lapisan, sehingga kesalahan kecil sulit dilacak.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §3.6 kesalahan pada fungsi majemuk.",
    ),
)
