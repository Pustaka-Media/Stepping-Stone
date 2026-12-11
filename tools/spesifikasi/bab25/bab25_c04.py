# -*- coding: utf-8 -*-
"""bab25_c04.py — Bab 4 Buku 25: Uji Curl Nol."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 uji curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 medan irrotasional konservatif."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl Test in Three Dimensions*."

BAB = bab(
    "Uji Curl Nol sebagai Syarat Konservatif",
    "Bab ini memakai hasil kali vektor nol sebagai uji konservatif tiga dimensi.",
    "Tanpa bukti kecukupan uji; kecukupannya bergantung domain dan dibahas pada Bab 5.",
    s(
        "Uji curl F = 0 pada ruang",
        "Pembaca mampu menjalankan uji, lalu menyimpulkan hasilnya pada satu medan ruang.",
        ["Ketiga komponen curl harus nol", "Hubungan dengan turunan silang", "Contoh F = ⟨y z, x z, x y⟩"],
        "Pada medan ruang, syarat konservatif adalah curl F = 0, yaitu ketiga komponen curlnya nol. Syarat itu memperluas uji dua "
        "dimensi ke tiga komponen.",
        "Pertama hitung curl medannya, lalu periksa ketiga komponennya, kemudian simpulkan hasilnya, misalnya F = ⟨y z, x z, x y⟩.",
        "Contoh: F = ⟨y z, x z, x y⟩ bercurl nol sehingga memenuhi syarat konservatif. Latihan: uji medan ⟨x y, y z, z x⟩.",
        "Pembahasan tidak membahas penurunan ulang rumus curl; rumusnya ada pada Buku 23 Bab 6.",
        "Subbab ini memakai curl Buku 23 Bab 6 dan Subbab A Bab 3.",
        "Memeriksa hanya satu komponen curl lalu menyimpulkan hasilnya.",
        S1,
    ),
    s(
        "Hubungan uji curl dengan uji dua dimensi",
        "Pembaca mampu menyetarakan kedua uji, lalu memakainya pada medan bidang yang ditulis tiga komponen.",
        ["Komponen z yang nol", "Kesetaraan dengan P_y = Q_x", "Contoh medan bidang"],
        "Untuk medan bidang yang ditulis dengan komponen z nol, uji curl F = 0 mengecil menjadi P_y = Q_x pada komponen ketiganya. "
        "Kedua uji karena itu konsisten.",
        "Pertama tuliskan medan bidangnya dalam tiga komponen, lalu hitung curl-nya, kemudian bandingkan dengan uji dua dimensi, "
        "misalnya medan bidang.",
        "Contoh: medan ⟨2x y, x², 0⟩ bercurl nol dan juga lolos uji P_y = Q_x. Latihan: bandingkan kedua uji untuk ⟨x + y, x − y, 0⟩.",
        "Pembahasan tidak membahas medan bidang yang ditulis dengan komponen z bukan nol; bentuk itu jarang muncul.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 3.",
        "Memakai uji dua dimensi pada medan ruang penuh sehingga komponen z terlewat.",
        S2,
    ),
    s(
        "Medan irrotasional yang gagal konservatif",
        "Pembaca mampu menjelaskan kegagalan, lalu menunjuk komponen curl yang bukan nol.",
        ["Komponen curl yang tersisa", "Contoh medan dengan satu komponen gagal", "Tafsir putaran lokal"],
        "Medan dengan satu komponen curl bukan nol bersifat irrotasional gagal sehingga tidak konservatif. Komponen yang tersisa itu "
        "menunjukkan arah sumbu putarnya.",
        "Pertama hitung curl-nya, lalu tandai komponen yang bukan nol, kemudian tafsirkan arah putarnya, misalnya medan dengan satu "
        "komponen gagal.",
        "Contoh: F = ⟨0, x, 0⟩ memiliki curl ⟨0, 0, 1⟩ sehingga tidak konservatif. Latihan: uji medan ⟨−y, 0, 0⟩.",
        "Pembahasan tidak membahas hubungan komponen curl dengan sirkulasi; hubungan itu ada pada Buku 27.",
        "Subbab ini memakai Subbab A dan tafsir putaran Buku 23 Bab 7.",
        "Menganggap medan konservatif karena dua dari tiga komponen curlnya nol.",
        S3,
    ),
    s(
        "Menyusun medan konservatif tiga dimensi",
        "Pembaca mampu menyusun medan, lalu memverifikasinya dengan uji curl.",
        ["Penyusunan dari potensial", "Verifikasi dengan curl", "Contoh ∇(x y z)"],
        "Medan konservatif paling mudah disusun dari sebuah potensial melalui gradiennya. Hasil susunan diverifikasi dengan uji curl "
        "untuk memastikan tidak ada kekeliruan turunan.",
        "Pertama pilih potensialnya, lalu hitung gradiennya, kemudian verifikasi dengan curl, misalnya ∇(x y z).",
        "Contoh: potensial x y z memberi medan ⟨y z, x z, x y⟩ yang bercurl nol. Latihan: susun medan dari potensial x² y + z.",
        "Pembahasan tidak membahas penyusunan medan tanpa potensial; contoh selalu dimulai dari potensial.",
        "Subbab ini memakai Subbab A dan gradien Buku 22 Bab 12.",
        "Menyusun komponen secara bebas lalu kecewa ketika uji curl gagal.",
        S1,
    ),
    s(
        "Kasus batas: curl nol pada medan dengan singularitas",
        "Pembaca mampu membatasi kesimpulan, lalu menyebutkan domain yang dipakai.",
        ["Curl nol di luar singularitas", "Kesimpulan yang berlaku setempat", "Contoh medan kebalikan jarak"],
        "Curl nol pada medan dengan singularitas hanya menjamin potensial setempat, belum potensial menyeluruh. Kesimpulannya harus "
        "dibatasi pada domain yang tidak memuat singularitas itu.",
        "Pertama hitung curl-nya di luar singularitas, lalu periksa domainnya, kemudian batasi kesimpulannya, misalnya medan "
        "kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol di luar titik asal namun tidak memiliki potensial menyeluruh. Latihan: tentukan "
        "domain setempat potensialnya.",
        "Pembahasan tidak membahas potensial setempat secara rinci; rinciannya ada pada Bab 11.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian uji curl.",
        "Menyimpulkan potensial menyeluruh dari curl nol pada daerah berlubang.",
        S2,
    ),
)
