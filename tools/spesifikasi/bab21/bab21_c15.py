# -*- coding: utf-8 -*-
"""bab21_c15.py — Bab 15 Buku 21: Pendahuluan Aliran Permukaan sebagai Persiapan Teorema."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 aliran."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 gagasan aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Flux as Motivation*."

BAB = bab(
    "Pendahuluan Aliran Permukaan sebagai Persiapan Teorema",
    "Bab ini mengantar gagasan aliran melalui permukaan yang dirampungkan pada teorema Green, Stokes, dan Gauss.",
    "Tanpa perhitungan fluks dan tanpa teorema Green, Stokes, maupun Gauss; ketiganya menjadi milik Buku 27 dan Buku 28.",
    s(
        "Gagasan aliran melalui potongan permukaan",
        "Pembaca mampu menjelaskan gagasan aliran, lalu menyebutkan besaran yang menentukan besarnya.",
        [
            "Aliran sebagai banyaknya zat yang melewati permukaan",
            "Pengaruh besar medan dan sudutnya",
            "Contoh aliran air melalui jaring",
        ],
        "Aliran melalui permukaan menyatakan banyaknya zat yang melewatinya per satuan waktu. Besarnya bergantung pada besar "
        "medan, luas permukaan, dan sudut antara medan dengan normalnya.",
        "Pertama bayangkan zat yang melewati permukaan, lalu perhatikan arah medannya, kemudian hubungkan dengan sudutnya, "
        "misalnya aliran air melalui jaring.",
        "Contoh: aliran air paling besar bila arahnya tegak lurus permukaan jaring. Latihan: jelaskan aliran air yang sejajar "
        "permukaan jaring.",
        "Pembahasan tidak membahas perhitungan aliran; perhitungannya ada pada Buku 27.",
        "Subbab ini memakai medan vektor Bab 7 dan permukaan berorientasi Bab 12.",
        "Menganggap aliran hanya bergantung pada besar medan, sehingga sudutnya terlewat.",
        S1,
    ),
    s(
        "Sudut antara medan dan normal",
        "Pembaca mampu menghitung pengaruh sudut, lalu memakai kosinus sudutnya pada aliran.",
        [
            "Faktor kosinus sudut",
            "Aliran nol pada arah sejajar permukaan",
            "Contoh medan tegak dan miring",
        ],
        "Bagian medan yang melewati permukaan adalah komponennya sepanjang normal, yaitu besar medan dikali kosinus sudutnya. "
        "Komponen sejajar permukaan tidak melewatinya.",
        "Pertama tentukan sudutnya, lalu hitung kosinusnya, kemudian kalikan dengan besar medannya, misalnya medan tegak dan "
        "miring.",
        "Contoh: medan berkekuatan 5 dengan sudut 60° terhadap normal memberi komponen 2,5. Latihan: hitung komponen medan "
        "berkekuatan 8 dengan sudut 45°.",
        "Pembahasan tidak membahas aliran pada permukaan yang melengkung tajam; bentuk itu dijumlahkan per potongan kecil.",
        "Subbab ini memakai Subbab A dan hasil kali titik Buku 15 Bab 4.",
        "Memakai besar medan tanpa kosinus sudut, sehingga aliran yang sejajar permukaan ikut terhitung.",
        S2,
    ),
    s(
        "Aliran pada permukaan tertutup",
        "Pembaca mampu menjelaskan aliran pada permukaan tertutup, lalu menafsirkan tandanya.",
        [
            "Aliran keluar sebagai nilai positif",
            "Aliran masuk sebagai nilai negatif",
            "Contoh balon yang mengembang",
        ],
        "Pada permukaan tertutup dengan normal luar, aliran positif berarti zat keluar dan aliran negatif berarti zat masuk. "
        "Tafsiran itu menjadi dasar teorema divergensi di buku berikutnya.",
        "Pertama pilih normal luarnya, lalu hitung aliran bersihnya, kemudian tafsirkan tandanya, misalnya balon yang mengembang.",
        "Contoh: balon yang mengembang memiliki aliran keluar positif, sedangkan yang mengempis bernilai negatif. Latihan: "
        "tafsirkan aliran nol pada permukaan tertutup.",
        "Pembahasan tidak membahas perhitungan aliran bersih dengan teorema; teoremanya ada pada Buku 28.",
        "Subbab ini memakai Subbab B dan normal luar Bab 12.",
        "Memilih normal ke dalam, sehingga tanda aliran keluar dan masuk tertukar.",
        S3,
    ),
    s(
        "Aliran dan sumber di dalam permukaan",
        "Pembaca mampu menghubungkan aliran dengan sumber di dalamnya, lalu menjelaskan aliran nol.",
        [
            "Sumber yang menambah zat",
            "Aliran nol tanpa sumber dan tanpa bocor",
            "Contoh pancuran di dalam kotak",
        ],
        "Aliran bersih melalui permukaan tertutup ditentukan oleh sumber atau bocoran di dalamnya. Tanpa keduanya, aliran "
        "bersihnya nol meskipun zat bergerak di dalam.",
        "Pertama periksa sumber di dalamnya, lalu hitung aliran bersihnya, kemudian simpulkan tanda atau nolnya, misalnya "
        "pancuran di dalam kotak.",
        "Contoh: kotak tertutup dengan pancuran di dalamnya memiliki aliran bersih nol bila airnya tidak menumpuk. Latihan: "
        "jelaskan aliran bersih pada kotak yang bocor.",
        "Pembahasan tidak membahas pembuktian hubungan itu; hubungannya dinyatakan sebagai gambaran.",
        "Subbab ini memakai Subbab C dan gagasan sumber Buku 24 Bab 2.",
        "Menganggap zat yang bergerak di dalam selalu menghasilkan aliran bersih bukan nol.",
        S1,
    ),
    s(
        "Pembagian tugas dengan Buku 27 dan Buku 28",
        "Pembaca mampu menyebutkan pembagian tugas, lalu menempatkan topik aliran pada buku yang tepat.",
        [
            "Aliran sebagai pengantar di buku ini",
            "Fluks dan teoremanya di Buku 27 dan Buku 28",
            "Contoh fluks dan divergensi",
        ],
        "Buku ini hanya mengantar gagasan aliran secara kualitatif. Perhitungan fluks, teorema Stokes, dan teorema divergensi "
        "menjadi milik Buku 27 dan Buku 28.",
        "Pertama kenali topiknya, lalu periksa apakah memerlukan perhitungan integral medan, kemudian tempatkan pada buku yang "
        "sesuai, misalnya fluks dan divergensi.",
        "Contoh: perhitungan fluks medan melalui bola ada di Buku 27, sedangkan teorema divergensinya di Buku 28. Latihan: "
        "tempatkan topik sirkulasi medan pada buku yang tepat.",
        "Pembahasan tidak membahas isi Buku 27 dan Buku 28 secara rinci; pembagian tugasnya disebut satu per satu.",
        "Subbab ini memakai Subbab A sampai D dan batas berkas Buku 21.",
        "Menghitung fluks di buku ini, sehingga muncul rumus yang belum siap dipakai.",
        S2,
    ),
    s(
        "Kasus batas: aliran yang tampak bukan nol",
        "Pembaca mampu mengenali aliran yang tampak bukan nol, lalu menjelaskan mengapa aliran bersihnya nol.",
        [
            "Zat yang berputar di dalam permukaan",
            "Aliran masuk dan keluar yang saling menghapus",
            "Contoh pusaran air",
        ],
        "Zat yang berputar di dalam permukaan tertutup dapat menghasilkan aliran masuk dan keluar yang sama besar sehingga aliran "
        "bersihnya nol. Keadaan itu dikenali dari tidak adanya sumber maupun bocoran.",
        "Pertama periksa arah putarannya, lalu hitung aliran masuk dan keluarnya, kemudian jumlahkan keduanya, misalnya pusaran "
        "air.",
        "Contoh: pusaran air di dalam kotak tertutup memberi aliran bersih nol meskipun airnya bergerak cepat. Latihan: jelaskan "
        "aliran bersih pada pusaran yang disertai bocoran.",
        "Pembahasan tidak membahas perhitungan pusaran secara kuantitatif; contohnya hanya bersifat gambaran.",
        "Subbab ini memakai Subbab C dan D serta menutup pendahuluan aliran.",
        "Menganggap gerakan cepat selalu berarti aliran bersih besar, padahal arah masuk dan keluarnya dapat saling menghapus.",
        S3,
    ),
)
