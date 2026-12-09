# -*- coding: utf-8 -*-
"""bab06_c04.py — Bab 4 Buku 06: Ekstrem Lokal, Titik Belok, dan Uji Turunan Kedua."""

from _umum import bab, s

BAB = bab(
    "Ekstrem Lokal, Titik Belok, dan Uji Turunan Kedua",
    "Bab ini menetapkan bentuk lengkung kurva di sekitar titik penanda, yaitu cekung ke atas atau "
    "ke bawah beserta tempat lengkung itu berganti. Titik tempat lengkung berganti disebut titik "
    "belok, dan penentuannya memerlukan pemeriksaan perubahan tanda f″, bukan hanya penyelesaian "
    "f″ = 0.",
    s(
        "Kecekungan sebagai sifat arah lengkung",
        "Pembaca mampu menetapkan selang cekung ke atas dan cekung ke bawah sebuah fungsi serta "
        "membaca artinya pada gambar.",
        [
            "Definisi cekung ke atas dan ke bawah melalui letak kurva terhadap garis singgungnya",
            "Penetapan selang kecekungan dari tanda f″ yang sudah difaktorkan",
            "Pembacaan kecekungan pada gambar sebagai arah membukanya lengkung",
        ],
        "Kurva cekung ke atas bila terletak di atas setiap garis singgungnya, dan f″ > 0 di sana. "
        "Kurva cekung ke bawah bila terletak di bawah garis singgungnya, dan f″ < 0 di sana.",
        "Pertama hitung f″, lalu faktorkan dan tentukan titik tempat f″ = 0 atau tidak ada, kemudian "
        "periksa tanda f″ di tiap selang, misalnya f(x) = x³ − 3x memberi f″(x) = 6x sehingga cekung "
        "ke bawah pada x < 0 dan cekung ke atas pada x > 0.",
        "Contoh: f(x) = x⁴ − 4x² memberi f″(x) = 12x² − 8 sehingga cekung ke atas pada |x| > √(2/3) "
        "dan cekung ke bawah pada |x| < √(2/3). Latihan: tentukan selang kecekungan f(x) = x³ − 6x².",
        "Penetapan selang di sini dipakai sebagai bahan gambar; kecekungan fungsi transenden yang "
        "lebih rumit dibahas pada Bab 12, dan tafsiran fisisnya menjadi bahan cabang Fisika.",
        "Subbab ini memakai turunan kedua Buku 04 Bab 8 dan menjadi bahan Subbab B serta C.",
        "Menukar arti cekung ke atas dengan cekung ke bawah, sehingga gambar membuka ke arah yang "
        "berlawanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "definisi kecekungan dan uji kecekungan.",
    ),
    s(
        "Titik belok dan syarat perpindahan kecekungan",
        "Pembaca mampu menentukan titik belok sebuah fungsi dengan memeriksa perpindahan tanda f″, "
        "lalu menjelaskan mengapa f″ = 0 saja belum cukup.",
        [
            "Syarat perlu f″ = 0 atau f″ tidak ada di titik belok",
            "Syarat cukup berupa perpindahan tanda f″ di sekitar titik itu",
            "Contoh f(x) = x⁴ yang f″(0) = 0 tetapi bukan titik belok",
        ],
        "Titik belok adalah titik pada kurva tempat kecekungan berganti dari atas ke bawah atau "
        "sebaliknya. Di titik itu f″ = 0 atau tidak ada, dan tanda f″ berbeda di kedua sisinya.",
        "Pertama cari titik dengan f″ = 0 atau tidak ada, lalu periksa tanda f″ di kiri dan kanannya, "
        "kemudian tetapkan titik belok hanya bila tandanya berbeda, misalnya f(x) = x³ memberi "
        "f″(0) = 0 dengan tanda berbeda di kedua sisi sehingga (0, 0) titik belok.",
        "Contoh: f(x) = x⁴ mempunyai f″(0) = 0 tetapi f″ positif di kedua sisi sehingga (0, 0) bukan "
        "titik belok, sedangkan f(x) = x³ mempunyai titik belok di (0, 0). Latihan: tentukan titik "
        "belok f(x) = x⁴ − 4x².",
        "Pembahasan titik belok di sini memakai turunan kedua; titik belok fungsi implisit menjadi "
        "isi Buku 07 Bab 15, dan titik belok fungsi transenden rumit dibahas pada Bab 12.",
        "Subbab ini melanjutkan Subbab A dan menjadi bahan Subbab C serta tabel gabungan Bab 1 "
        "Subbab D.",
        "Menyimpulkan titik belok hanya dari f″ = 0, sehingga titik seperti x = 0 pada x⁴ ikut "
        "dilaporkan sebagai titik belok.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 definisi titik belok.",
    ),
    s(
        "Uji turunan kedua untuk jenis ekstrem",
        "Pembaca mampu memakai tanda f″ di titik kritis untuk menetapkan jenis ekstrem lokal, dan "
        "menyebutkan keadaan ketika uji ini tidak dapat dipakai.",
        [
            "Aturan f″ > 0 berarti minimum lokal dan f″ < 0 berarti maksimum lokal",
            "Kasus f″ = 0 yang memaksa pemeriksaan perubahan tanda f′",
            "Pemilihan uji yang lebih murah untuk fungsi yang f″-nya rumit",
        ],
        "Uji turunan kedua menyatakan bahwa bila f′(c) = 0 dan f″(c) > 0 maka f(c) minimum lokal; "
        "bila f″(c) < 0 maka f(c) maksimum lokal; bila f″(c) = 0 uji tidak menentukan.",
        "Pertama cari titik kritis, lalu hitung f″ di tiap titik kritis, kemudian terapkan aturan "
        "tanda dan hitung nilai fungsinya, misalnya f(x) = x³ − 3x memberi f″(−1) = −6 sehingga "
        "x = −1 maksimum lokal.",
        "Contoh: f(x) = x⁴ − 4x² memberi titik kritis x = 0 dan x = ±√2, dengan f″(0) = −8 dan "
        "f″(±√2) = 16, sehingga x = 0 maksimum lokal dan x = ±√2 minimum lokal. Latihan: tetapkan "
        "jenis ekstrem f(x) = x³ − 6x² + 9x dengan uji turunan kedua.",
        "Uji ini hanya berlaku bila f″ terdefinisi dan tidak nol; penggolongan lengkap titik kritis "
        "merosot tetap memakai uji turunan pertama, dan prosedur optimasi dengan uji ini sudah "
        "dibahas pada Buku 05 Bab 3.",
        "Subbab ini memakai bahan Buku 05 Bab 3 tanpa mengulang prosedur optimasinya, dan menjadi "
        "bahan gambar pada Bab 5.",
        "Menyimpulkan bukan ekstrem ketika f″(c) = 0, padahal uji itu hanya tidak memberi keputusan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 uji turunan kedua.",
    ),
    s(
        "Bentuk kurva di sekitar ekstrem dan titik belok",
        "Pembaca mampu membedakan empat bentuk ruas kurva di sekitar titik penanda, lalu memakai "
        "perbedaan itu untuk menggambar ruas yang berdekatan dengan benar.",
        [
            "Empat bentuk: puncak membulat, lembah membulat, belok mendatar, dan belok miring",
            "Penentuan bentuk dari pasangan tanda f′ dan f″",
            "Contoh puncak membulat pada x = −1 dan belok mendatar pada x = 0 untuk f(x) = x³ − 3x",
        ],
        "Bentuk ruas kurva adalah gabungan arah dan kecekungan pada satu selang. Puncak membulat "
        "terjadi ketika arah berubah dari naik ke turun pada keadaan cekung ke bawah, sedangkan "
        "belok mendatar terjadi ketika f′ = 0 tanpa perubahan arah.",
        "Pertama tentukan tanda f′ dan f″ di sekitar titik penanda, lalu padukan keduanya, kemudian "
        "gambarkan ruas yang sesuai, misalnya f(x) = x³ − 3x mempunyai puncak membulat di (−1, 2) "
        "dan belok miring di (0, 0) karena f″(0) = 0 disertai perubahan kecekungan.",
        "Contoh: f(x) = x³ mempunyai belok mendatar di (0, 0) karena f′(0) = 0 dan f″(0) = 0, "
        "sedangkan f(x) = x³ − 3x mempunyai puncak membulat di (−1, 2) dan lembah membulat di (1, −2). "
        "Latihan: sebutkan bentuk kurva di sekitar setiap titik penanda f(x) = x⁴ − 4x².",
        "Pembahasan bentuk ruas di sini masih terpisah-pisah; penggabungannya menjadi satu kurva utuh "
        "beserta pemeriksaan hasilnya dikerjakan pada Bab 5 dan Bab 20.",
        "Subbab ini memadukan hasil Bab 3 dan Bab 4, dan menjadi bahan langsung Bab 5.",
        "Menggambar puncak lancip pada titik kritis yang sebenarnya membulat, karena bentuk ruas "
        "ditebak tanpa memeriksa tanda f″.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 bentuk ruas kurva dari "
        "tanda turunan.",
    ),
    s(
        "Kasus batas: titik belok dengan garis singgung tegak",
        "Pembaca mampu menunjukkan titik belok yang terjadi pada titik tak terturunkan, tempat "
        "f″ tidak terdefinisi dan garis singgungnya tegak.",
        [
            "Contoh f(x) = ∛x yang titik beloknya di x = 0 dengan garis singgung tegak",
            "Pemeriksaan perpindahan kecekungan tanpa memakai nilai f″",
            "Kesimpulan bahwa titik belok tidak selalu tempat f″ = 0",
        ],
        "Titik belok dengan garis singgung tegak terjadi pada titik tempat f tidak terturunkan "
        "hingga tak berhingga, misalnya pada akar pangkat tiga. Di titik itu f″ tidak terdefinisi, "
        "sehingga pemeriksaan dilakukan dengan membandingkan kecekungan di kedua sisi.",
        "Pertama periksa keterdiferensialan di titik penanda, lalu bila f″ tidak ada bandingkan "
        "kecekungan di kiri dan kanan titik, kemudian tetapkan titik beloknya, misalnya f(x) = ∛x "
        "cekung ke bawah untuk x < 0 dan cekung ke atas untuk x > 0.",
        "Contoh: f(x) = ∛x mempunyai titik belok di (0, 0) dengan garis singgung tegak, dan f(x) = "
        "x^{1/3} + x naik tegas di seluruh garis bilangan. Latihan: periksa apakah x = 0 pada "
        "f(x) = x^{5/3} merupakan titik belok.",
        "Pembahasan berhenti pada satu keluarga fungsi berakar; penggolongan tuntas titik tak "
        "terturunkan sudah dibahas pada Buku 04 Bab 12, dan pembacaan grafiknya menjadi bahan Bab 9.",
        "Subbab ini menutup Bab 4 dengan menunjukkan bahwa titik belok dapat muncul tanpa f″ = 0, "
        "pesan yang dipakai pada Bab 12.",
        "Menghapus titik tak terturunkan dari daftar calon titik belok karena f″ tidak terdefinisi, "
        "sehingga titik belok pada akar pangkat tiga terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "titik belok pada titik tak terturunkan.",
    ),
)
