# -*- coding: utf-8 -*-
"""bab37_c12.py — Bab 12 Buku 37: Model Penyebaran Penyakit (Pendahuluan SIR)."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Modeling*, catatan model penyebaran tiga kelompok."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan model populasi terbagi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model tiga kelompok."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Epidemic Models*, model SIR dan ambang penyebaran."

BAB = bab(
    "Model Penyebaran Penyakit (Pendahuluan SIR)",
    "Bab ini memformulasikan tiga kelompok populasi pada model penyebaran penyakit sederhana dan membaca titik keseimbangan "
    "serta ambang penyebarannya.",
    "Pembahasan dibatasi pada model SIR tanpa kelahiran, kematian, dan vaksinasi. Model dengan struktur umur dan model "
    "stokastik tidak dibahas.",
    s(
        "Tiga kelompok dan aliran antar kelompok",
        "Pembaca mampu menjelaskan tiga kelompok pada model SIR beserta aliran di antaranya.",
        ["Rentan", "Terinfeksi", "Sembuh"],
        "Model SIR membagi populasi menjadi kelompok rentan, terinfeksi, dan sembuh. Aliran bergerak dari rentan ke terinfeksi "
        "melalui kontak, lalu dari terinfeksi ke sembuh melalui kesembuhan.",
        "Tetapkan ketiga kelompoknya, gambarkan aliran antar kelompok, lalu tuliskan laju tiap aliran.",
        "Contoh: kelompok rentan berkurang sebanding hasil kali kelompok rentan dan terinfeksi. Latihan: gambarkan aliran untuk "
        "model dengan kelompok rentan yang bertambah karena kelahiran.",
        "Pembahasan tidak membahas kelahiran dan kematian; populasi total dianggap tetap.",
        "Subbab ini melanjutkan formulasi sistem Bab 3 dan menjadi kerangka model bab ini.",
        "Mengalirkan kesembuhan kembali ke kelompok rentan sehingga penyakitnya tidak pernah hilang.",
        S4,
    ),
    s(
        "Menyusun persamaan SIR",
        "Pembaca mampu menyusun ketiga persamaan model SIR.",
        ["Laju kontak", "Laju kesembuhan", "Jumlah populasi tetap"],
        "Persamaan SIR memuat laju kontak yang mengurangi kelompok rentan dan menambah kelompok terinfeksi, serta laju "
        "kesembuhan yang mengurangi kelompok terinfeksi dan menambah kelompok sembuh. Jumlah ketiga kelompok tetap.",
        "Tetapkan laju kontaknya, tulis ketiga persamaannya, lalu periksa apakah jumlahnya tetap.",
        "Contoh: dengan laju kontak 0,3 dan laju kesembuhan 0,1 diperoleh tiga persamaan yang jumlahnya tetap. Latihan: susun "
        "persamaan bila laju kontaknya 0,5.",
        "Pembahasan tidak membahas satuan laju kontak secara rinci; nilainya dianggap tetap.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti formulasi.",
        "Menuliskan tanda positif pada suku kontak bagi kelompok rentan sehingga jumlahnya tidak lagi tetap.",
        S1,
    ),
    s(
        "Titik keseimbangan bebas penyakit",
        "Pembaca mampu menentukan titik keseimbangan bebas penyakit.",
        ["Kelompok terinfeksi nol", "Kesetimbangan", "Tafsiran"],
        "Titik keseimbangan bebas penyakit terjadi ketika kelompok terinfeksi nol dan seluruh populasi berada pada kelompok "
        "rentan atau sembuh. Pada model tanpa kelahiran, titik itu bergantung pada keadaan awalnya.",
        "Tetapkan kelompok terinfeksi nol, selesaikan persamaannya, lalu tafsirkan keadaan yang diperoleh.",
        "Contoh: bila tidak ada individu terinfeksi mula-mula, penyakitnya tidak menyebar dan kelompok rentan tetap. Latihan: "
        "tentukan titik bebas penyakit bila sebagian populasi sudah sembuh.",
        "Pembahasan tidak membahas kemunculan kembali penyakit dari luar; populasi dianggap tertutup.",
        "Subbab ini melanjutkan Subbab B dan titik keseimbangan Bab 6.",
        "Menganggap titik bebas penyakit selalu berarti seluruh populasi rentan.",
        S3,
    ),
    s(
        "Ambang penyebaran",
        "Pembaca mampu menghitung ambang penyebaran dan menafsirkan artinya.",
        ["Nisbah laju", "Ambang lebih dari satu", "Tafsiran"],
        "Ambang penyebaran dihitung sebagai nisbah laju kontak terhadap laju kesembuhan. Bila nisbah itu lebih dari satu, "
        "penyakit menyebar; bila kurang dari satu, penyakit mereda.",
        "Hitung nisbahnya, bandingkan dengan satu, lalu tafsirkan apakah penyebaran berlangsung.",
        "Contoh: laju kontak 0,3 dan laju kesembuhan 0,1 memberi nisbah 3 sehingga penyakit menyebar. Latihan: tentukan nisbah "
        "bila laju kesembuhan dinaikkan menjadi 0,4.",
        "Pembahasan tidak membahas penurunan rumus ambang secara panjang; hasilnya dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi besaran khas model.",
        "Membalik nisbahnya sehingga kesimpulan penyebarannya terbalik.",
        S2,
    ),
    s(
        "Pembacaan kualitatif dan batas model",
        "Pembaca mampu membaca perilaku model SIR secara kualitatif dan menyebut batasnya.",
        ["Puncak terinfeksi", "Kelompok sembuh bertambah", "Batas model"],
        "Pada model SIR, kelompok terinfeksi naik sampai puncak lalu turun, sedangkan kelompok sembuh bertambah terus. Model ini "
        "mengabaikan kelahiran, kematian, vaksinasi, dan perubahan perilaku sehingga hanya memberi gambaran awal.",
        "Baca urutan perubahan ketiga kelompok, periksa puncaknya, lalu sebutkan keadaan nyata yang tidak tercakup.",
        "Contoh: puncak kelompok terinfeksi terjadi ketika kelompok rentan turun sampai ambang tertentu. Latihan: sebutkan tiga "
        "keadaan nyata yang tidak tercakup model ini.",
        "Pembahasan tidak membahas puncak secara kuantitatif; pembacaan kualitatif dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke model kompetisi Bab 13.",
        "Menyimpulkan jumlah penderita dari model tanpa menyebut asumsi yang diabaikan.",
        S4,
    ),
)
