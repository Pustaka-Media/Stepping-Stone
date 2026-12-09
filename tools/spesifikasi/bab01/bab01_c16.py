# -*- coding: utf-8 -*-
"""bab01_c16.py — Bab 16 Buku 01: Identitas trigonometri kerja kalkulus."""

from _umum import bab, s

BAB = bab(
    "Identitas trigonometri kerja kalkulus",
    "Kumpulan identitas trigonometri yang benar-benar dipakai pada kerja kalkulus diturunkan dan "
    "dilatihkan, yaitu tiga bentuk identitas Pythagoras, identitas sudut rangkap, bentuk "
    "penurunan pangkat, serta jumlah dan selisih sudut sebagai alat ubah bentuk, dan pembaca "
    "mampu mengubah sebuah ekspresi trigonometri menjadi bentuk yang perhitungannya lebih "
    "sederhana, dan pembuktian menyeluruh atas seluruh identitas tidak dikerjakan, karena yang "
    "diambil hanyalah yang muncul pada diferensiasi dan integrasi. Tanpa pembuktian menyeluruh "
    "identitas di luar yang dipakai kerja kalkulus; hanya identitas yang muncul pada kerja "
    "kalkulus yang diturunkan di sini.",
    s(
        "Identitas Pythagoras dan tiga bentuk turunannya",
        "Pembaca dapat menurunkan identitas Pythagoras dari lingkaran satuan lalu memperoleh dua "
        "bentuk turunannya dengan membagi seluruh suku oleh kuadrat fungsi.",
        [
            "Kesamaan sin²x + cos²x = 1",
            "Bentuk 1 + tan²x = sec²x",
            "Bentuk 1 + cot²x = csc²x",
            "Pemakaian untuk menukar kuadrat sinus dengan kosinus dan sebaliknya",
        ],
        "Identitas Pythagoras adalah kesamaan yang berasal dari persamaan lingkaran satuan dan "
        "berlaku untuk setiap sudut yang membuat kedua ruasnya terdefinisi. sin²x berarti (sin x)²; "
        "tan x = sin x/cos x; sec x = 1/cos x; csc x = 1/sin x; dan cot x = cos x/sin x.",
        "Dari x² + y² = 1 dengan x = cos t dan y = sin t diperoleh sin²t + cos²t = 1; bagi dengan "
        "cos²t untuk mendapat 1 + tan²t = sec²t dan dengan sin²t untuk 1 + cot²t = csc²t.",
        "Contoh: Bila cos x = 3/5 pada kuadran I maka sin²x = 1 − 9/25 = 16/25 sehingga sin x = 4/5, "
        "dan identitas tangennya memberi 1 + (4/3)² = 1 + 16/9 = 25/9 = sec²x. Latihan: tentukan sin "
        "x bila cos x = 5/13 pada kuadran IV.",
        "Penurunan dari koordinat lingkaran satuan diikuti pembagian oleh cos²x dan sin²x, lalu dua "
        "contoh penggantian bentuk pada ekspresi. Bentuk turunan hanya sah ketika pembaginya tak nol, "
        "yaitu cos t ≠ 0 untuk identitas tangen dan sin t ≠ 0 untuk identitas kotangen.",
        "Bab 15 buku ini menyediakan lingkaran satuan sebagai sumber identitas tersebut, dan bentuk "
        "kuadrat sinus yang diturunkan pada subbab C dipakai mengintegralkan pangkat trigonometri di "
        "Buku 11 Bab 4.",
        "Menulis sin²x + cos²x = 2; membagi identitas tanpa menyatakan syarat pembagi tak nol; "
        "memakai identitas tangen pada x = π/2 tempat cos x bernilai nol.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum eksponen bilangan bulat.",
    ),
    s(
        "Identitas sudut rangkap untuk sinus dan kosinus",
        "Pembaca dapat menyatakan sinus dan kosinus sudut rangkap melalui fungsi sudut tunggal serta "
        "memilih bentuk cos 2x yang sesuai dengan data yang tersedia.",
        [
            "Kesamaan sin 2x = 2 sin x cos x",
            "Tiga bentuk cos 2x yaitu cos²x − sin²x, 2cos²x − 1, dan 1 − 2sin²x",
            "Pemilihan bentuk berdasarkan fungsi yang diketahui",
            "Penyederhanaan hasil kali",
        ],
        "Identitas sudut rangkap menyatakan fungsi trigonometri dari 2x melalui fungsi trigonometri "
        "dari x. Bentuk setara adalah beberapa penulisan berbeda yang nilainya sama untuk setiap x. "
        "sin 2x dan cos 2x sebagai sudut rangkap; substitusi sin²x = 1 − cos²x serta cos²x = 1 − "
        "sin²x sebagai alat penukar bentuk.",
        "Mulai dari cos 2x = cos²x − sin²x, ganti sin²x dengan 1 − cos²x untuk memperoleh 2cos²x − 1, "
        "atau ganti cos²x dengan 1 − sin²x untuk memperoleh 1 − 2sin²x.",
        "Contoh: Bila sin x = 3/5 dan cos x = 4/5 maka sin 2x = 2 · 3/5 · 4/5 = 24/25 dan cos 2x = "
        "16/25 − 9/25 = 7/25, cocok dengan 2cos²x − 1 = 32/25 − 1 = 7/25. Latihan: tentukan sin 2x "
        "dan cos 2x bila sin x = 3/5 dan cos x = 4/5.",
        "Ketiga bentuk cos 2x diturunkan satu dari yang lain memakai identitas Pythagoras, diikuti "
        "tiga contoh penggantian bentuk. Ketiga bentuk setara tanpa syarat tambahan karena sinus dan "
        "kosinus terdefinisi untuk setiap x real, tetapi pemilihan bentuk memengaruhi kerumitan "
        "langkah berikutnya.",
        "Bab 14 buku ini memakai sifat genap kosinus saat memeriksa tanda identitas, dan hasil kali "
        "sinus dengan kosinus yang muncul di sini diintegralkan langsung di Buku 11 Bab 5.",
        "Menulis sin 2x = 2 sin x tanpa faktor cos x; memakai bentuk 2cos²x − 1 padahal yang "
        "diketahui nilai sinus; mengira cos 2x sama dengan 2 cos x.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum eksponen bilangan bulat.",
    ),
    s(
        "Bentuk penurunan pangkat untuk kuadrat sinus dan kosinus",
        "Pembaca dapat menurunkan identitas penurunan pangkat dari cos 2x lalu memakainya untuk "
        "menghapus kuadrat pada sebuah ekspresi trigonometri.",
        [
            "Bentuk sin²x = (1 − cos 2x)/2",
            "Bentuk cos²x = (1 + cos 2x)/2",
            "Penurunannya dari 1 − 2sin²x",
            "Pemakaian berulang untuk pangkat empat",
            "Penghapusan hasil kali dua kuadrat",
        ],
        "Identitas penurunan pangkat mengubah kuadrat fungsi trigonometri menjadi kombinasi fungsi "
        "bersudut ganda berpangkat satu sehingga pangkat ekspresinya turun. sin²x = (1 − cos 2x)/2 "
        "dan cos²x = (1 + cos 2x)/2 ditulis sebagai pecahan sejajar baris tanpa garis pecahan "
        "bertingkat.",
        "Dari cos 2x = 1 − 2sin²x selesaikan sin²x = (1 − cos 2x)/2, dan dari cos 2x = 2cos²x − 1 "
        "selesaikan cos²x = (1 + cos 2x)/2.",
        "Contoh: Turunkan sin⁴x = ((1 − cos 2x)/2)² = (1 − 2cos 2x + cos²2x)/4 = (1 − 2cos 2x + (1 + "
        "cos 4x)/2)/4 = 3/8 − (1/2)cos 2x + (1/8)cos 4x. Latihan: turunkan bentuk pangkat rendah "
        "cos²x dengan identitas sudut rangkap.",
        "Penurunan aljabar dua langkah diikuti tiga contoh, termasuk penghitungan sin⁴x sebagai "
        "kuadrat dari bentuk penurunan pangkat. Identitas berlaku untuk setiap x real; pada pangkat "
        "lebih tinggi penerapannya diulang sehingga muncul sudut 4x yang harus ditangani dengan "
        "identitas yang sama.",
        "Bab 7 buku ini melatih penataan pecahan yang muncul pada bentuk tersebut, dan pangkat sinus "
        "serta kosinus yang sudah turun menjadi langsung terintegralkan di Buku 11 Bab 4.",
        "Menukar tanda pada cos²x menjadi (1 − cos 2x)/2; melupakan pembagian seluruh suku dengan 2; "
        "berhenti pada pangkat dua ketika soal meminta pangkat empat.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum eksponen bilangan bulat.",
    ),
    s(
        "Jumlah dan selisih sudut sebagai alat ubah bentuk",
        "Pembaca dapat memakai identitas jumlah dan selisih sudut untuk mengubah hasil kali fungsi "
        "trigonometri menjadi jumlah atau sebaliknya.",
        [
            "Bentuk sin(a ± b) = sin a cos b ± cos a sin b",
            "Bentuk cos(a ± b) = cos a cos b ∓ sin a sin b",
            "Penurunan identitas hasil kali ke jumlah",
            "Evaluasi sudut yang tidak istimewa",
        ],
        "Identitas jumlah sudut menguraikan fungsi trigonometri dari jumlah dua sudut menjadi "
        "kombinasi hasil kali fungsi tiap sudut. Identitas hasil kali ke jumlah adalah kebalikannya. "
        "sin(a + b) dan cos(a + b) dengan a, b ∈ ℝ; bentuk 2 sin a cos b = sin(a + b) + sin(a − b) "
        "sebagai identitas hasil kali ke jumlah.",
        "Jumlahkan sin(a + b) dengan sin(a − b) untuk memperoleh 2 sin a cos b, kurangkan keduanya "
        "untuk memperoleh 2 cos a sin b, dan gunakan cara serupa pada pasangan kosinus.",
        "Contoh: Hitung sin 75° = sin(45° + 30°) = (√2/2)(√3/2) + (√2/2)(1/2) = (√6 + √2)/4 ≈ 0,966 "
        "yang cocok dengan nilai tabel empat desimal. Latihan: hitung cos 75° memakai jumlah sudut.",
        "Kedua identitas dinyatakan lalu dipakai menurunkan tiga bentuk hasil kali, disertai satu "
        "contoh evaluasi sudut 75° melalui 45° + 30°. Identitas berlaku untuk setiap sudut real; pada "
        "penerapan numerik satuan sudut harus seragam karena Bab 15 menetapkan radian sebagai satuan "
        "baku kalkulus.",
        "Bab 13 buku ini menyediakan logika substitusi berurutan yang serupa dengan penguraian sudut "
        "bersusun, dan identitas hasil kali ke jumlah menjadi alat utama integrasi trigonometri di "
        "Buku 11 Bab 5.",
        "Menulis sin(a + b) = sin a + sin b; menukar tanda pada cos(a + b) menjadi cos a cos b + sin "
        "a sin b; mencampur satuan derajat dan radian dalam satu perhitungan.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum eksponen bilangan bulat.",
    ),
    s(
        "Kasus batas: memakai identitas pada sudut yang tidak sepadan",
        "Pembaca dapat mendeteksi pemakaian identitas pada sudut yang tidak sepadan, misalnya "
        "menyamakan sin 2x dengan 2 sin x, lalu memperbaiki langkah lewat substitusi sudut.",
        [
            "Galat sin 2x = 2 sin x pada x = π/6",
            "Galat menguraikan sin(x²) dengan identitas sudut rangkap",
            "Pembedaan argumen 2x dari argumen x²",
            "Pemeriksaan identitas memakai satu nilai numerik",
        ],
        "Sudut yang tidak sepadan adalah keadaan ketika argumen pada kedua ruas identitas tidak sama "
        "sehingga identitas tidak dapat diterapkan secara langsung. sin 2x dengan x = π/6 memberi "
        "sin(π/3) = √3/2 sedangkan 2 sin x = 1; bentuk sin(x²) bukan sinus sudut rangkap karena "
        "argumennya kuadrat peubah.",
        "Sebelum memakai identitas, samakan argumen kedua ruas melalui substitusi peubah misalnya u = "
        "2x, lalu periksa hasilnya dengan satu nilai numerik eksak.",
        "Contoh: Klaim sin 2x = 2 sin x gagal pada x = π/6 karena ruas kiri √3/2 ≈ 0,866 sedangkan "
        "ruas kanan 1, dan bentuk benar 2 sin x cos x = 2 · 1/2 · √3/2 = √3/2. Latihan: tunjukkan "
        "kekeliruan sin 2x = 2 sin x pada x = π/4.",
        "Tiga galat didiagnosis memakai nilai numerik eksak, ditutup prosedur periksa dua langkah "
        "yang berlaku untuk identitas trigonometri mana pun. Pemeriksaan satu nilai tidak membuktikan "
        "identitas tetapi cukup untuk menyangkalnya; pembuktian penuh menuntut manipulasi yang "
        "berlaku bagi setiap nilai sudut.",
        "Bab 15 buku ini menetapkan nilai eksak yang dipakai menyangkal klaim pada subbab ini, dan "
        "kehati-hatian terhadap argumen fungsi yang sama diperlukan saat menerapkan aturan rantai di "
        "Buku 04 Bab 3.",
        "Menerapkan identitas sudut rangkap pada sin(x²); menyimpulkan identitas benar karena cocok "
        "pada x = 0; menghapus faktor cos x tanpa memeriksa apakah nilainya nol.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum eksponen bilangan bulat.",
    ),
)
