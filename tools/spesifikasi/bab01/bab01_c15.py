# -*- coding: utf-8 -*-
"""bab01_c15.py — Bab 15 Buku 01: Trigonometri radian, lingkaran satuan, dan nilai fungsi."""

from _umum import bab, s

BAB = bab(
    "Trigonometri radian, lingkaran satuan, dan nilai fungsi",
    "Radian ditetapkan sebagai bahasa baku kalkulus, lingkaran satuan dijadikan sumber definisi "
    "koordinat x = cos θ dan y = sin θ, dan nilai eksak sudut istimewa dievaluasi di keempat "
    "kuadran, dan pembaca dapat mengonversi derajat ke radian dan sebaliknya, mengevaluasi keenam "
    "fungsi trigonometri pada sudut istimewa, serta menghitung panjang busur dan luas juring, dan "
    "aturan sinus dan kosinus serta penyelesaian segitiga sembarang tidak masuk ke bab ini. Tanpa "
    "aturan sinus dan kosinus serta penyelesaian segitiga sembarang yang milik cabang "
    "Trigonometri; identitas kerja dibahas pada Bab 16.",
    s(
        "Radian, hubungan 2π = 360°, dan konversi dua arah",
        "Pembaca memahami radian sebagai ukuran sudut berbasis perbandingan busur terhadap jari-jari "
        "dan dapat mengonversi sudut antara derajat dan radian pada dua arah.",
        [
            "Definisi satu radian sebagai sudut dengan busur sepanjang jari-jari",
            "Hubungan 2π rad = 360°",
            "Faktor konversi π/180 dan 180/π",
            "Sudut istimewa dalam kedua satuan",
        ],
        "Radian adalah satuan sudut yang besarnya sama dengan perbandingan panjang busur terhadap "
        "jari-jari lingkaran. Satu putaran penuh bernilai 2π radian atau 360 derajat. θ untuk besar "
        "sudut dalam radian; π ≈ 3,14159; konversi derajat ke radian memakai faktor π/180 sedangkan "
        "arah sebaliknya memakai 180/π.",
        "Kalikan besar derajat dengan π/180 untuk memperoleh radian, atau kalikan besar radian dengan "
        "180/π untuk memperoleh derajat, dan biarkan hasilnya dalam bentuk pecahan π.",
        "Contoh: Konversi 150° menjadi 150 · π/180 = 5π/6 radian, dan 7π/4 radian menjadi 7π/4 · "
        "180/π = 315°. Latihan: konversi 240° ke radian dan 5π/6 radian ke derajat.",
        "Penurunan faktor konversi dari perbandingan keliling diikuti enam contoh konversi dua arah "
        "dengan hasil eksak dalam kelipatan π. Seluruh perhitungan kalkulus berikutnya mengandaikan "
        "sudut dalam radian; memakai derajat pada penurunan rumus turunan trigonometri memunculkan "
        "faktor π/180 yang salah tempat.",
        "Bab 16 buku ini memakai sudut radian pada seluruh identitas trigonometri, dan kewajiban "
        "memakai radian saat menurunkan turunan fungsi trigonometri dibahas di Buku 04 Bab 6.",
        "Mengalikan dengan 180/π ketika arah konversinya derajat ke radian; menulis hasil 5π/6 dengan "
        "satuan derajat; membulatkan π terlalu awal sehingga hasilnya tidak eksak.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 faktor kuadrat tak tereduksi.",
    ),
    s(
        "Lingkaran satuan dengan x = cos θ dan y = sin θ",
        "Pembaca dapat mendefinisikan kosinus dan sinus sebagai koordinat titik pada lingkaran satuan "
        "serta membaca nilai keduanya dari kedudukan sisi akhir sudut.",
        [
            "Lingkaran satuan x² + y² = 1",
            "Titik (cos θ, sin θ)",
            "Pengukuran θ berlawanan arah jarum jam dari sumbu x positif",
            "Tanda fungsi per kuadran",
            "Definisi tan θ sebagai sin θ/cos θ",
        ],
        "Lingkaran satuan adalah lingkaran berpusat di titik asal dengan jari-jari satu. Kosinus dan "
        "sinus sebuah sudut adalah absis dan ordinat titik yang dibentuk sisi akhir sudut itu pada "
        "lingkaran satuan. (cos θ, sin θ) sebagai koordinat titik; tan θ = sin θ/cos θ dengan syarat "
        "cos θ ≠ 0; θ diukur dalam radian dari sumbu x positif.",
        "Gambar sudut θ dari sumbu x positif, tentukan titik potong sisi akhirnya dengan lingkaran "
        "satuan, lalu baca absisnya sebagai cos θ dan ordinatnya sebagai sin θ.",
        "Contoh: Pada θ = π titik lingkaran satuannya (−1, 0) sehingga cos π = −1 dan sin π = 0, "
        "sedangkan tan π = 0/(−1) = 0. Latihan: tentukan cos(3π/2) dan sin(3π/2) dari lingkaran "
        "satuan.",
        "Definisi koordinat disertai pembacaan nilai pada empat sudut kuadran dan penjelasan tanda "
        "tiap fungsi berdasarkan letak titiknya. Definisi ini berlaku untuk setiap sudut real "
        "termasuk yang lebih dari satu putaran; pada segitiga siku-siku definisinya setara hanya "
        "untuk sudut di kuadran pertama.",
        "Bab 9 buku ini menyediakan persamaan lingkaran yang menjadi dasar definisi tersebut, dan "
        "evaluasi fungsi pada sudut negatif dipakai saat menurunkan turunan trigonometri di Buku 04 "
        "Bab 6.",
        "Menukar absis dan ordinat sehingga cos dan sin tertukar; menganggap sin θ selalu positif "
        "karena merupakan sebuah panjang; mengukur θ searah jarum jam tanpa memberi tanda negatif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 faktor kuadrat tak tereduksi.",
    ),
    s(
        "Panjang busur s = rθ dan luas juring lingkaran",
        "Pembaca dapat menghitung panjang busur dan luas juring lingkaran dengan sudut dalam radian "
        "serta menjelaskan mengapa rumusnya sederhana hanya pada satuan itu.",
        [
            "Rumus s = rθ",
            "Rumus luas juring L = ½r²θ",
            "Perbandingan busur terhadap keliling penuh",
            "Penerapan pada roda berputar dan kecepatan sudut",
            "Syarat θ dalam radian",
        ],
        "Panjang busur adalah jarak sepanjang lingkaran antara dua titik yang dibatasi sebuah sudut "
        "pusat. Juring adalah daerah lingkaran yang dibatasi dua jari-jari dan satu busur. s untuk "
        "panjang busur; r untuk jari-jari; θ dalam radian; L untuk luas juring dengan rumus L = ½r²θ.",
        "Gunakan s = rθ dan L = ½r²θ setelah sudut diubah ke radian; bila sudut diketahui dalam "
        "derajat, konversi lebih dulu dengan faktor π/180.",
        "Contoh: Juring dengan r = 6 cm dan θ = 2π/3 memiliki panjang busur s = 6 · 2π/3 = 4π cm ≈ "
        "12,57 cm dan luas L = ½ · 36 · 2π/3 = 12π cm² ≈ 37,70 cm². Latihan: tentukan panjang busur "
        "dan luas juring lingkaran berjari-jari 5 cm dengan sudut π/4.",
        "Penurunan kedua rumus dari perbandingan sudut terhadap satu putaran penuh, diikuti tiga "
        "contoh hitung dengan satuan yang dinyatakan secara eksplisit. Kedua rumus hanya sah untuk θ "
        "dalam radian; pada derajat rumusnya memerlukan faktor π/180 sehingga kesederhanaannya hilang "
        "dan galat mudah terjadi.",
        "Bab 8 buku ini menyediakan pengertian jarak yang menjadi dasar panjang busur, dan panjang "
        "busur kurva umum dihitung lewat integral di Buku 13 Bab 5.",
        "Memakai s = rθ dengan θ dalam derajat; menghitung luas juring sebagai ½r² sin θ tanpa alasan "
        "segitiga; lupa menyertakan satuan pada hasil akhir perhitungan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 faktor kuadrat tak tereduksi.",
    ),
    s(
        "Nilai eksak sudut istimewa dan tanda fungsi per kuadran",
        "Pembaca dapat mengevaluasi keenam fungsi trigonometri pada sudut istimewa secara eksak dan "
        "menentukan tanda tiap fungsi di keempat kuadran.",
        [
            "Nilai untuk 0, π/6, π/4, π/3, dan π/2 beserta kelipatannya",
            "Pola segitiga 30-60-90 dan 45-45-90 sebagai sumber nilai",
            "Aturan tanda per kuadran",
            "Sudut negatif dan sudut lebih dari 2π",
        ],
        "Sudut istimewa adalah sudut yang nilai trigonometrinya dapat dinyatakan eksak dalam bentuk "
        "akar, yaitu kelipatan π/6, π/4, dan π/3. Sudut acuan adalah sudut lancip antara sisi akhir "
        "sudut dan sumbu x. sin(π/6) = 1/2; cos(π/4) = √2/2; tan(π/3) = √3; tanda per kuadran "
        "diringkas sebagai semua positif di kuadran I, sinus di II, tangen di III, dan kosinus di IV.",
        "Tentukan sudut acuannya, evaluasi fungsi pada sudut acuan itu memakai nilai istimewa, lalu "
        "beri tanda sesuai kuadran tempat sisi akhir sudut berada.",
        "Contoh: Evaluasi sin(5π/6): sudut acuannya π/6 dan sisi akhirnya di kuadran II sehingga "
        "sin(5π/6) = 1/2, cos(5π/6) = −√3/2, dan tan(5π/6) = −√3/3. Latihan: tentukan nilai eksak "
        "sin(7π/6) dan cos(4π/3).",
        "Penurunan nilai dari dua segitiga istimewa diikuti evaluasi lengkap pada enam sudut, "
        "termasuk sudut yang terletak di kuadran kedua dan ketiga. Nilai eksak hanya tersedia untuk "
        "sudut istimewa; sudut lain memerlukan kalkulator dan hasilnya berupa hampiran yang "
        "ketelitiannya harus dinyatakan.",
        "Bab 2 buku ini menyediakan pengertian jarak yang mendasari nilai mutlak koordinat lingkaran, "
        "dan evaluasi tanda per kuadran dipakai pada identitas di Bab 16 buku ini serta Buku 04 Bab "
        "6.",
        "Memberi tanda positif pada kosinus di kuadran II; memakai sudut acuan yang salah untuk sudut "
        "lebih dari π; menulis tan(π/2) = 0 padahal nilainya tidak terdefinisi.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 faktor kuadrat tak tereduksi.",
    ),
    s(
        "Kasus batas: menurunkan rumus turunan saat sudut masih dalam derajat",
        "Pembaca dapat menjelaskan mengapa seluruh rumus turunan trigonometri mengandaikan radian "
        "serta menunjukkan faktor koreksi yang muncul bila derajat dipakai.",
        [
            "Asal faktor π/180 pada hasil bagi sin h/h bila h dalam derajat",
            "Akibatnya pada rumus turunan sin dan cos",
            "Kebiasaan mengubah satuan sebelum menurunkan",
            "Contoh galat numerik",
        ],
        "Satuan sudut baku kalkulus adalah radian karena hanya pada satuan itu hasil bagi sin h/h "
        "mendekati satu. Faktor koreksi derajat adalah π/180 yang muncul dari konversi satuan. sin "
        "h/h menuju 1 untuk h dalam radian ketika h mengecil; untuk h dalam derajat hasil bagi itu "
        "menuju π/180; turunan sin x dalam derajat menjadi (π/180) cos x.",
        "Ubah seluruh sudut ke radian sebelum menurunkan; bila soal memaksa derajat, kalikan hasil "
        "turunan dengan π/180 dan nyatakan faktor koreksi itu secara eksplisit.",
        "Contoh: Untuk h = 0,01 radian diperoleh sin h/h ≈ 0,99998, sedangkan untuk h = 0,01 derajat "
        "diperoleh sin h/h ≈ 0,01745 yang mendekati π/180 ≈ 0,01745. Latihan: jelaskan mengapa sin "
        "h/h ≈ 0,9998 untuk h = 0,01 radian tetapi berbeda jauh bila h dinyatakan dalam derajat.",
        "Penjelasan intuitif lewat perbandingan nilai sin h/h pada h kecil dalam dua satuan, tanpa "
        "pembuktian limit formal yang menjadi wewenang Buku 03 Bab 6–7. Pembahasan dibatasi pada asal "
        "faktor satuan; penurunan rumus turunan trigonometri secara penuh dikerjakan di Buku 04 dan "
        "tidak diulang di sini.",
        "Bab 23 buku ini memperkenalkan hasil bagi beda hingga yang menjadi tempat faktor satuan itu "
        "muncul, dan penurunan lengkap turunan trigonometri dalam radian dikerjakan di Buku 04 Bab 6.",
        "Menurunkan sin x dalam derajat lalu menulis hasilnya cos x; menganggap satuan sudut tidak "
        "memengaruhi rumus turunan; mengonversi sudut setelah penurunan selesai dilakukan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 faktor kuadrat tak tereduksi.",
    ),
)
