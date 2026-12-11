# -*- coding: utf-8 -*-
"""bab19_c19.py — Bab 19 Buku 19: Tinjauan: Dua Dimensi dan Tiga Dimensi dalam Satu Kerangka."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.7 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.4 ringkasan."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, ringkasan *Multiple Integrals*."

BAB = bab(
    "Tinjauan: Dua Dimensi dan Tiga Dimensi dalam Satu Kerangka",
    "Bab ini membandingkan konsep dan teknik integral lipat dua dan tiga berdampingan.",
    "Tanpa materi baru; setiap subbab hanya merangkum gagasan dari Bab 1 sampai Bab 18.",
    s(
        "Akumulasi: luas dan volume sebagai satu gagasan",
        "Pembaca mampu menjelaskan akumulasi dua dan tiga dimensi sebagai satu gagasan, lalu menempatkannya pada contoh.",
        [
            "Unsur luas dan unsur volume",
            "Peran integran sebagai kerapatan besaran",
            "Contoh luas dan volume dari integran tetap 1",
        ],
        "Integral lipat dua dan tiga sama-sama menjumlahkan kerapatan besaran pada potongan wilayah. Bedanya hanya dimensi "
        "potongan itu: luas pada dua dimensi dan volume pada tiga dimensi.",
        "Pertama tentukan dimensi wilayahnya, lalu pilih unsur luas atau volumenya, kemudian kalikan dengan integrannya, "
        "misalnya integran tetap 1 memberi luas atau volume.",
        "Contoh: integran tetap 1 pada cakram satuan memberi luas π, sedangkan pada bola satuan memberi volume 4π/3. Latihan: "
        "sebutkan unsur yang dipakai untuk massa pelat dan massa benda.",
        "Pembahasan tidak membahas akumulasi pada dimensi lebih tinggi; kerangkanya berhenti pada tiga dimensi.",
        "Subbab ini meninjau Bab 1, Bab 7, dan Bab 11.",
        "Menukar unsur luas dengan unsur volume, sehingga satuannya tidak sesuai besaran yang dicari.",
        S1,
    ),
    s(
        "Batas: satu pasang, dua pasang, dan tiga pasang",
        "Pembaca mampu membandingkan penulisan batas pada kedua dimensi, lalu menyebutkan aturan yang sama.",
        [
            "Batas terluar selalu konstan",
            "Batas dalam boleh bergantung peubah luar",
            "Contoh tetrahedron dan segitiga",
        ],
        "Aturan penulisan batas sama pada kedua dimensi: batas terluar konstan dan batas dalam boleh bergantung peubah di "
        "luarnya. Jumlah pasang batas mengikuti banyaknya peubah integrasi.",
        "Pertama periksa batas terluarnya, lalu susun batas dalamnya, kemudian cocokkan dengan gambar wilayahnya, misalnya "
        "segitiga dan tetrahedron.",
        "Contoh: segitiga 0 ≤ y ≤ 1 − x dengan x dari 0 sampai 1 menjadi tetrahedron bila ditambah z dari 0 sampai 1 − x − y. "
        "Latihan: tambahkan batas z untuk segitiga 0 ≤ y ≤ x dengan x dari 0 sampai 1.",
        "Pembahasan tidak membahas wilayah yang batasnya tidak dapat ditulis dengan satu pasang; bentuk itu dipecah.",
        "Subbab ini meninjau Bab 3, Bab 4, dan Bab 10.",
        "Membiarkan batas terluar memuat peubah, sehingga hasil akhirnya bukan bilangan.",
        S2,
    ),
    s(
        "Pertukaran urutan dan biayanya",
        "Pembaca mampu membandingkan pertukaran urutan pada kedua dimensi, lalu menyebutkan biaya hitungnya.",
        [
            "Dua urutan pada dua dimensi",
            "Enam urutan pada tiga dimensi",
            "Contoh nilai yang tetap sama",
        ],
        "Pertukaran urutan pada tiga dimensi memiliki enam kemungkinan, bukan dua. Biaya pemeriksaannya bertambah, tetapi "
        "syariatnya sama: wilayahnya harus dibaca ulang.",
        "Pertama daftar urutan yang mungkin, lalu periksa batas tiap urutan, kemudian pilih yang paling sederhana, misalnya "
        "kotak satuan dengan enam urutan.",
        "Contoh: pada kotak satuan, keenam urutan memberi nilai 1/8 untuk integran x y z. Latihan: sebutkan dua urutan pada "
        "segitiga 0 ≤ y ≤ x ≤ 1.",
        "Pembahasan tidak membahas pemilihan urutan secara otomatis; pilihan dilakukan dengan membandingkan batasnya.",
        "Subbab ini meninjau pertukaran urutan pada Bab 5 dan pada Bab 13.",
        "Menganggap pertukaran urutan tidak mengubah batas, sehingga wilayahnya ikut berubah.",
        S3,
    ),
    s(
        "Kepadatan dan besaran terakumulasi",
        "Pembaca mampu membandingkan kepadatan bidang dan kepadatan ruang, lalu menafsirkan hasilnya.",
        [
            "Kepadatan per luas dan per volume",
            "Massa serta pusat massa pada kedua dimensi",
            "Contoh kepadatan tetap pada cakram dan bola",
        ],
        "Kepadatan bidang bersatuan massa per luas, sedangkan kepadatan ruang bersatuan massa per volume. Pola perhitungan "
        "massa dan pusat massanya sama, hanya jumlah momennya berbeda.",
        "Pertama tentukan jenis kepadatannya, lalu hitung massa dan momennya, kemudian bagi momen dengan massanya, misalnya "
        "kepadatan tetap pada cakram dan bola.",
        "Contoh: kepadatan tetap pada cakram berjari-jari 1 memberi massa π, sedangkan pada bola berjari-jari 1 memberi massa "
        "4π/3. Latihan: sebutkan banyaknya momen pada pelat dan pada benda ruang.",
        "Pembahasan tidak membahas momen inersia; kerangkanya berhenti pada pusat massa.",
        "Subbab ini meninjau pusat massa bidang Bab 9 dan pusat massa ruang Bab 12.",
        "Memakai momen dua dimensi untuk benda ruang, sehingga koordinat pusat massanya kurang satu.",
        S1,
    ),
    s(
        "Peta ringkas seluruh buku",
        "Pembaca mampu menyusun peta ringkas seluruh buku, lalu menunjukkan hubungan antarbabnya.",
        [
            "Alur dari akumulasi ke aplikasi",
            "Tempat perubahan peubah dalam alur itu",
            "Contoh penempatan tiga soal pada peta",
        ],
        "Peta buku ini bergerak dari akumulasi, ke penulisan batas, ke evaluasi, lalu ke aplikasi luas, volume, dan massa. "
        "Perubahan peubah serta pemecahan wilayah menjadi alat bantu di sepanjang alur itu.",
        "Pertama letakkan soalnya pada alur, lalu pilih alat bantunya, kemudian periksa hasilnya, misalnya soal bervolume "
        "dengan batas miring.",
        "Contoh: soal luas wilayah melengkung berada di awal alur, soal volume bersisi miring di tengah, dan soal massa ruang "
        "di akhir. Latihan: letakkan soal perubahan peubah pada peta itu.",
        "Pembahasan tidak membahas kaitan dengan buku lain selain penunjukan batasnya; peta dibatasi pada isi buku ini.",
        "Subbab ini meninjau Bab 17 dan Bab 18 serta menutup rangkaian tinjauan.",
        "Menempatkan soal perubahan peubah di awal alur, sehingga alat yang dipilih tidak sesuai.",
        S2,
    ),
)
