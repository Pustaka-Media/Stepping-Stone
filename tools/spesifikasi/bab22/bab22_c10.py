# -*- coding: utf-8 -*-
"""bab22_c10.py — Bab 10 Buku 22: Medan Seragam dan Nonseragam."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 medan tetap."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 medan konstan dan berubah."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Uniform versus Nonuniform Fields*."

BAB = bab(
    "Medan Seragam dan Medan Nonseragam",
    "Bab ini membedakan medan konstan dengan medan yang besaran dan arahnya berubah dari titik ke titik.",
    "Tanpa ukuran ketaksamaan medan; perubahannya dibaca dari bentuk komponennya.",
    s(
        "Medan seragam dan ciri komponen tetap",
        "Pembaca mampu mengenali medan seragam, lalu memeriksa komponennya bebas peubah.",
        ["Komponen yang tidak memuat x, y, z", "Panah yang sama di seluruh titik", "Contoh F = ⟨2, −1, 3⟩"],
        "Medan seragam memiliki komponen berupa konstanta sehingga vektornya sama di setiap titik. Panah medan seragam "
        "seluruhnya sejajar dan sama panjang.",
        "Pertama periksa peubah pada setiap komponennya, lalu bandingkan vektor di dua titik, kemudian simpulkan keseragamannya, "
        "misalnya F = ⟨2, −1, 3⟩.",
        "Contoh: F = ⟨2, −1, 3⟩ bernilai sama di (0, 0, 0) dan di (5, −2, 1). Latihan: periksa keseragaman F = ⟨2x, −1, 3⟩.",
        "Pembahasan tidak membahas medan yang hampir seragam dan taksiran galatnya; pemeriksaan bersifat tepat.",
        "Subbab ini memakai komponen medan Bab 5 dan konstanta Buku 01 Bab 1.",
        "Menganggap medan seragam bila salah satu komponennya saja yang konstan.",
        S1,
    ),
    s(
        "Medan nonseragam dengan besar berubah",
        "Pembaca mampu membedakan medan yang besarnya berubah, lalu menunjukkan titik tempat perubahannya terbesar.",
        ["Besar yang bergantung posisi", "Arah yang tetap", "Contoh F = ⟨x, 0⟩"],
        "Sebagian medan nonseragam hanya berubah besarnya dengan arah tetap. Perubahan itu terbaca dari komponen yang memuat "
        "peubah searah dengan arah medan.",
        "Pertama hitung besar medan di dua titik, lalu bandingkan arahnya, kemudian simpulkan jenis perubahannya, misalnya "
        "F = ⟨x, 0⟩.",
        "Contoh: F = ⟨x, 0⟩ berarah tetap ke sumbu x, tetapi besarnya berubah dari 1 pada x = 1 menjadi 3 pada x = 3. Latihan: "
        "periksa perubahan besar F = ⟨0, y²⟩.",
        "Pembahasan tidak membahas laju perubahan besar medan secara diferensial; perubahannya dibandingkan antar titik.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Menganggap arah yang tetap berarti medan seragam, padahal besarnya dapat berubah.",
        S2,
    ),
    s(
        "Medan nonseragam dengan arah berubah",
        "Pembaca mampu mengenali medan yang arahnya berubah, lalu menentukan titik tempat arahnya berbalik.",
        ["Arah yang bergantung posisi", "Titik tempat komponen berganti tanda", "Contoh F = ⟨y, 0⟩"],
        "Medan nonseragam dapat berubah arah meskipun besarnya sama. Perubahan arah terjadi pada titik tempat salah satu "
        "komponennya berganti tanda.",
        "Pertama periksa tanda komponen pada tiap kuadran, lalu cari garis tempat tandanya berganti, kemudian gambar arahnya, "
        "misalnya F = ⟨y, 0⟩.",
        "Contoh: F = ⟨y, 0⟩ mengarah ke kanan pada y positif dan ke kiri pada y negatif sehingga arahnya berbalik di sumbu x. "
        "Latihan: cari garis pembalik arah F = ⟨x, 0⟩.",
        "Pembahasan tidak membahas medan yang arahnya berputar kontinu tanpa pembalikan tanda; contohnya memakai komponen "
        "polinomial.",
        "Subbab ini memakai Subbab B dan pembacaan tanda Bab 8.",
        "Menganggap arah berubah hanya bila besar medan juga berubah.",
        S3,
    ),
    s(
        "Pemeriksaan keseragaman melalui beda vektor",
        "Pembaca mampu memeriksa keseragaman, lalu memakai beda vektor di dua titik sebagai bukti.",
        ["Beda vektor di dua titik", "Beda nol sebagai tanda keseragaman", "Contoh F = ⟨x, y⟩"],
        "Medan seragam tepat ketika beda vektornya di sembarang dua titik sama dengan vektor nol. Pemeriksaan itu lebih cepat "
        "daripada memeriksa seluruh komponen.",
        "Pertama pilih dua titik berbeda, lalu hitung beda vektornya, kemudian simpulkan keseragamannya, misalnya F = ⟨x, y⟩.",
        "Contoh: F = ⟨x, y⟩ pada (1, 0) dan (2, 0) berbedde ⟨1, 0⟩ sehingga tidak seragam. Latihan: periksa F = ⟨0, 3⟩ dengan cara "
        "yang sama.",
        "Pembahasan tidak membahas uji keseragaman dengan turunan; beda vektor sudah memadai pada contoh.",
        "Subbab ini memakai Subbab A dan pengurangan vektor Bab 1.",
        "Menguji keseragaman hanya pada satu pasangan titik yang kebetulan memberi beda nol.",
        S1,
    ),
    s(
        "Kasus batas: medan yang seragam pada satu garis",
        "Pembaca mampu mengenali keseragaman terbatas, lalu membedakannya dari keseragaman menyeluruh.",
        ["Keseragaman pada garis tertentu", "Perbedaan dengan keseragaman menyeluruh", "Contoh F = ⟨y, 0⟩ pada garis y = 2"],
        "Sebagian medan seragam hanya pada satu garis atau bidang, tetapi berubah di luar garis itu. Keadaan tersebut disebut "
        "keseragaman terbatas dan tidak boleh disamakan dengan medan seragam.",
        "Pertama pilih garis atau bidangnya, lalu periksa nilai medan di sepanjangnya, kemudian bandingkan dengan titik di "
        "luarnya, misalnya F = ⟨y, 0⟩ pada y = 2.",
        "Contoh: F = ⟨y, 0⟩ seragam pada garis y = 2 dengan nilai ⟨2, 0⟩, tetapi tidak seragam di seluruh bidang. Latihan: periksa "
        "keseragaman F = ⟨0, x⟩ pada garis x = 1.",
        "Pembahasan tidak membahas keseragaman pada himpunan yang lebih rumit; contoh dibatasi garis dan bidang koordinat.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian keseragaman.",
        "Menyimpulkan medan seragam menyeluruh dari keseragaman pada satu garis saja.",
        S2,
    ),
)
