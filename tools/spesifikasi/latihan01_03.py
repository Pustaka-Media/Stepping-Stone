# -*- coding: utf-8 -*-
"""latihan01_03.py — Soal latihan per subbab untuk Buku 01–03.

Satu kalimat soal untuk setiap subbab; soal dipasang pada label
"Contoh & latihan" oleh tools/konversi_buku01_03.py. Angka pada soal
dipilih supaya jawabannya sederhana dan dapat diperiksa tangan.
"""

SUMBER = {
    "01": {
        1: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 hierarki himpunan bilangan.",
        2: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis "
           "bilangan real dan kerapatan rasional.",
        3: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 notasi interval.",
        4: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
           "kelengkapan garis real.",
        5: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 bilangan "
           "rasional dan irasional.",
        6: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.5 pertidaksamaan linear.",
        7: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 nilai "
           "mutlak sebagai jarak.",
        8: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan "
           "nilai mutlak.",
        9: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 pertidaksamaan segitiga.",
        10: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
            "aturan tanda pada pertidaksamaan.",
        11: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.5 tabel tanda.",
        12: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
            "titik partisi garis bilangan.",
        13: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan "
            "kuadrat sederhana.",
        14: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.5 penyebut nol dan domain.",
        15: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
            "faktor kuadrat tak tereduksi.",
        16: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §10.2 hukum "
            "eksponen bilangan bulat.",
        17: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.2 eksponen rasional.",
        18: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), "
            "§1.1 merasionalkan penyebut.",
        19: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.5 sekawan pangkat tiga.",
        20: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat "
            "dan nilai mutlak.",
        21: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.2 suku dan derajat polinomial.",
        22: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
            "pembagian polinomial.",
        23: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.5 teorema sisa.",
        24: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar "
            "rasional.",
    },
    "02": {
        1: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 grafik fungsi.",
        2: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala "
           "sumbu koordinat.",
        3: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 domain dan range dari grafik.",
        4: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat "
           "representasi fungsi.",
        5: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.1 fungsi sepotong.",
        6: "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
        7: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.3 pergeseran tegak.",
        8: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 "
           "pergeseran mendatar.",
        9: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §1.3 peregangan tegak.",
        10: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 "
            "peregangan mendatar.",
        11: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.3 gabungan transformasi.",
        12: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 "
            "komposisi fungsi.",
        13: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.3 pencerminan dan nilai mutlak.",
        14: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 "
            "amplitudo dan periode.",
        15: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.3 membangun persamaan dari grafik.",
        16: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 "
            "penjumlahan grafik.",
        17: "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 "
            "grafik fungsi berosilasi.",
        18: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §2.2 lubang dan loncatan.",
        19: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 "
            "sketsa dari rumus.",
        20: "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 "
            "grafik sebagai alat periksa.",
        21: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.2 pencocokan kurva pada sebaran titik.",
        22: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 "
            "sintesis transformasi.",
        23: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §1.4 grafik eksponen dan logaritma.",
        24: "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), "
            "§1.1 membaca grafik hasil pengukuran.",
    },
    "03": {
        1: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §2.2 gagasan limit.",
        2: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 "
           "definisi epsilon-delta.",
        3: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §2.3 limit satu sisi.",
        4: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 "
           "pembuktian limit.",
        5: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §2.3 bentuk tak tentu.",
        6: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 "
           "teorema apit.",
        7: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §2.4 limit trigonometri.",
        8: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 "
           "teorema nilai antara.",
        9: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
           "Cengage (2021), §2.5 kekontinuan.",
        10: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 "
            "klasifikasi diskontinuitas.",
        11: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §2.3 hukum limit.",
        12: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 "
            "limit tak hingga dan asimtot tegak.",
        13: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §2.5 kekontinuan fungsi elementer.",
        14: "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 "
            "limit melalui kemonotonan.",
        15: "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 "
            "bentuk rekursif.",
        16: "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, "
            "Cengage (2021), §2.5 teorema nilai ekstrem.",
        17: "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 "
            "sintesis penilaian klaim limit.",
    },
}

LATIHAN = {
    "01": {
        "1A": "klasifikasikan 0,5; −3; √7; dan 0 ke himpunan terkecil yang memuatnya.",
        "1B": "tentukan bilangan rasional di antara 1/3 dan 1/2 dengan titik tengahnya.",
        "1C": "tuliskan himpunan 1 ≤ x < 6 dalam notasi interval dan gambarkan pada garis bilangan.",
        "1D": "apit √5 dengan dua bilangan rasional berpenyebut 10, lalu periksa kuadratnya.",
        "1E": "jelaskan mengapa √(x²) = −x keliru untuk x = 4.",
        "2A": "selesaikan −4x + 3 > 11 dan sebutkan aturan pembalikan tanda yang dipakai.",
        "2B": "tuliskan |x − 2| < 3 sebagai pertidaksamaan tanpa nilai mutlak lalu sebutkan selangnya.",
        "2C": "selesaikan |3x + 1| ≥ 7.",
        "2D": "taksir |x + 5| bila diketahui |x| ≤ 3.",
        "2E": "selesaikan 2 − 5x ≤ 3x + 10 dan sebutkan kekeliruan yang sering terjadi saat membagi "
              "dengan bilangan negatif.",
        "3A": "tentukan titik partisi (x + 3)(x − 1)/(x − 2) > 0.",
        "3B": "susun tabel tanda (x + 3)(x − 1)/(x − 2) dengan nilai uji −4, 0, 1,5, dan 3.",
        "3C": "selesaikan x² − 16 ≥ 0 dengan pola selisih kuadrat.",
        "3D": "selesaikan (x − 1)/(x + 2) < 0 dan sebutkan titik yang dikecualikan.",
        "3E": "selesaikan x² + 9 > 0 lalu jelaskan mengapa semua bilangan real menjadi penyelesaian.",
        "4A": "sederhanakan 27^(2/3) dan 25^(−1/2).",
        "4B": "sederhanakan √(72x⁵) dengan menuliskan syarat tanda.",
        "4C": "rasionalkan 4/(2 − √2).",
        "4D": "rasionalkan 1/(³√2 − 1) dengan pengali jumlah kuadrat tiga suku.",
        "4E": "jelaskan mengapa √((−5)²) = 5 dan bukan −5.",
        "5A": "sebutkan derajat, koefisien utama, dan koefisien x² pada 3x⁴ − x² + 5.",
        "5B": "bagi 2x³ + x² − 4x + 1 oleh x − 1 dengan pembagian sintetik.",
        "5C": "tentukan sisa pembagian x³ − 2x + 4 oleh x + 2 memakai teorema sisa.",
        "5D": "sebutkan kandidat akar rasional 3x³ − 2x² − 7x + 2.",
        "5E": "tentukan banyaknya akar positif paling banyak pada x³ − 3x² + 4 memakai aturan tanda "
              "Descartes.",
        "6A": "faktorkan x³ + 3x² + 2x + 6 dengan pengelompokan.",
        "6B": "faktorkan x⁴ − 81 dan x³ + 8.",
        "6C": "susun faktor kuadrat dari akar 2 ± i.",
        "6D": "sebutkan banyaknya akar kompleks polinomial derajat 5 menurut teorema dasar aljabar.",
        "6E": "susun polinomial berderajat 3 dari akar 1 dan 2 + i.",
        "7A": "tentukan domain (x + 2)/(x² − 16).",
        "7B": "jumlahkan 1/(x + 1) + 3/(x² − 1).",
        "7C": "sederhanakan (x² − 9)/(x² + x − 12) beserta syarat domainnya.",
        "7D": "sederhanakan (1 − 1/x)/(1 + 1/x).",
        "7E": "tuliskan syarat domain (x² − 25)/(x − 5) sesudah disederhanakan.",
        "8A": "tentukan jarak dan titik tengah A(−1, 2) dan B(3, 5).",
        "8B": "tentukan kemiringan garis melalui (2, −1) dan (5, 8).",
        "8C": "tuliskan persamaan garis melalui (2, 1) dengan kemiringan −3 dalam tiga bentuk.",
        "8D": "tentukan persamaan garis melalui (1, 2) yang sejajar dan yang tegak lurus y = 3x − 1.",
        "8E": "jelaskan mengapa kemiringan garis x = 4 tidak terdefinisi.",
        "9A": "sebutkan pusat dan jari-jari (x + 1)² + (y − 4)² = 9.",
        "9B": "ubah x² + y² + 4x − 6y − 3 = 0 menjadi bentuk standar.",
        "9C": "tentukan syarat c agar y = x + c menyinggung x² + y² = 16.",
        "9D": "tentukan puncak dan arah bukaan y = x² − 6x + 5.",
        "9E": "temukan kekeliruan pada x² + y² + 2x = 4 yang ditulis sebagai (x + 1)² + y² = 4.",
        "10A": "sebutkan puncak dan ujung minor elips x²/36 + y²/16 = 1.",
        "10B": "tentukan fokus dan eksentrisitas elips x²/25 + y²/16 = 1.",
        "10C": "sebutkan puncak dan fokus hiperbola x²/16 − y²/9 = 1.",
        "10D": "tentukan garis bantu hiperbola x²/16 − y²/9 = 1.",
        "10E": "sebutkan sumbu utama elips x²/9 + y²/36 = 1 dan jelaskan kekeliruan bila a² dan b² "
               "ditukar.",
        "11A": "jelaskan mengapa aturan y² = x bukan fungsi y atas x.",
        "11B": "tentukan f(3) dan f(x + h) untuk f(x) = x² − 2x.",
        "11C": "tentukan domain f(x) = √(x + 2)/(x − 1).",
        "11D": "tentukan range f(x) = 3/(x + 1) dengan pemetaan balik.",
        "11E": "periksa klaim bahwa range f(x) = x² − 5 adalah ℝ.",
        "12A": "tunjukkan dengan satu masukan bahwa x² + y² = 16 bukan fungsi y atas x.",
        "12B": "uji dengan garis vertikal apakah y² = x + 1 fungsi y atas x.",
        "12C": "tuliskan dua cabang fungsi dari lingkaran x² + y² = 25 beserta domainnya.",
        "12D": "tuliskan cabang atas dan bawah lingkaran (x − 2)² + (y + 1)² = 9.",
        "12E": "jelaskan mengapa x = y² − 1 bukan fungsi y atas x.",
        "13A": "tentukan (f − g)(x) beserta domainnya bila f(x) = √x dan g(x) = x − 4.",
        "13B": "tentukan (f ∘ g)(x) dan (g ∘ f)(x) untuk f(x) = x + 2 dan g(x) = x².",
        "13C": "uraikan h(x) = √(x² + 4) menjadi fungsi dalam dan fungsi luar.",
        "13D": "tentukan domain (f ∘ g)(x) bila f(u) = √u dan g(x) = x − 5.",
        "13E": "hitung (f ∘ g)(2) dan (g ∘ f)(2) untuk f(x) = x² dan g(x) = x + 1.",
        "14A": "uji genap atau ganjil f(x) = x⁴ − 3x² dan g(x) = x³ + x.",
        "14B": "tentukan periode fundamental y = cos(4x).",
        "14C": "jelaskan mengapa cukup melukis separuh kurva y = x⁶ − 1.",
        "14D": "tentukan apakah f(x) = x² cos(2x) genap, ganjil, atau tidak keduanya.",
        "14E": "bandingkan f(−x) dan −f(x) untuk f(x) = x² + x.",
        "15A": "konversi 240° ke radian dan 5π/6 radian ke derajat.",
        "15B": "tentukan cos(3π/2) dan sin(3π/2) dari lingkaran satuan.",
        "15C": "tentukan panjang busur dan luas juring lingkaran berjari-jari 5 cm dengan sudut π/4.",
        "15D": "tentukan nilai eksak sin(7π/6) dan cos(4π/3).",
        "15E": "jelaskan mengapa sin h/h ≈ 0,9998 untuk h = 0,01 radian tetapi berbeda jauh bila h "
               "dinyatakan dalam derajat.",
        "16A": "tentukan sin x bila cos x = 5/13 pada kuadran IV.",
        "16B": "tentukan sin 2x dan cos 2x bila sin x = 3/5 dan cos x = 4/5.",
        "16C": "turunkan bentuk pangkat rendah cos²x dengan identitas sudut rangkap.",
        "16D": "hitung cos 75° memakai jumlah sudut.",
        "16E": "tunjukkan kekeliruan sin 2x = 2 sin x pada x = π/4.",
        "17A": "tentukan f(2), f(−1), dan f(0) untuk f(x) = 3ˣ.",
        "17B": "hitung (1 + 1/100)¹⁰⁰ secara kasar dan bandingkan dengan e ≈ 2,71828.",
        "17C": "selesaikan e^x = 10 lalu periksa hasilnya.",
        "17D": "hitung log₃ 7 dan periksa dengan 3 pangkat hasilnya.",
        "17E": "jelaskan mengapa ln(x²) = 2 ln x gagal pada x = −3.",
        "18A": "hitung f(0), f(2), dan f(5) untuk f(x) = x + 1 bila x < 2 dan f(x) = 3x bila x ≥ 2.",
        "18B": "tentukan f(1) pada f(x) = x² bila x < 1, f(x) = 4 bila x = 1, dan f(x) = 2x bila x > 1.",
        "18C": "hitung ⌊3,9⌋, ⌊−2,1⌋, dan ⌈−0,3⌉.",
        "18D": "tuliskan |3x − 6| sebagai fungsi sepotong.",
        "18E": "jelaskan mengapa f(x) = x + 1 untuk x ≤ 2 dan f(x) = 2x untuk x ≥ 2 bukan fungsi.",
        "19A": "uji apakah f(x) = 3x − 7 satu-ke-satu.",
        "19B": "tentukan invers f(x) = (2x + 5)/3.",
        "19C": "tentukan invers f(x) = x² pada domain [0, ∞).",
        "19D": "tentukan arcsin(1/2) beserta alasan pemilihan cabang utamanya.",
        "19E": "bandingkan f⁻¹(4) dengan 1/f(4) untuk f(x) = 2x.",
        "20A": "sebutkan titik potong sumbu x dan multiplisitasnya pada P(x) = (x − 1)²(x + 2).",
        "20B": "jelaskan perilaku grafik P(x) = x³(x − 2)² di x = 0 dan x = 2.",
        "20C": "tentukan perilaku ujung kurva P(x) = −3x⁵ + 2x².",
        "20D": "uji sketsa P(x) = (x + 3)(x − 1)(x − 2) dengan nilai uji x = −4, 0, dan 1,5.",
        "20E": "jelaskan mengapa x⁴ + 4 tidak mempunyai akar real walaupun berderajat 4.",
        "21A": "tentukan letak lubang f(x) = (x² − 16)/(x − 4).",
        "21B": "tentukan koordinat lubang f(x) = (x² + x − 6)/(x − 2).",
        "21C": "bedakan lubang dan asimtot tegak pada f(x) = (x + 1)/(x² − 1).",
        "21D": "tuliskan domain f(x) = (x − 3)/((x − 3)(x + 5)) sesudah disederhanakan.",
        "21E": "jelaskan mengapa grafik f tidak identik dengan grafik bentuk sederhananya.",
        "22A": "tentukan pasangan (x, y) untuk x = t + 1 dan y = t² pada t = 0, 1, dan 2.",
        "22B": "eliminasi parameter x = t − 2 dan y = t² dengan syarat t ≥ 0.",
        "22C": "ubah r = 6 sin θ menjadi persamaan Cartesius.",
        "22D": "sebutkan bentuk kurva r = 5 untuk 0 ≤ θ ≤ 2π.",
        "22E": "jelaskan mengapa eliminasi parameter dapat melebarkan domain kurva.",
        "23A": "tentukan laju perubahan rata-rata f(x) = x² pada [2, 5].",
        "23B": "susun hasil bagi beda hingga f(x) = 2x² + 3.",
        "23C": "sederhanakan hasil bagi beda hingga f(x) = √x dengan perkalian konjugat.",
        "23D": "tentukan laju rata-rata benda dengan s(t) = 3t² pada [1, 4].",
        "23E": "jelaskan mengapa pembatalan h menuntut syarat h ≠ 0.",
        "24A": "tuliskan relasi awal untuk pagar persegi panjang berkawat 60 m dengan lebar x.",
        "24B": "eliminasi peubah kedua pada kotak tanpa tutup bervolume 27 m³ beralas persegi.",
        "24C": "tentukan batas domain fisis model pagar berkawat 60 m.",
        "24D": "uji dimensi model V(x) = x(30 − 2x) untuk kotak dari karton persegi.",
        "24E": "jelaskan mengapa domain aljabar model luas tidak semuanya bermakna fisis.",
    },
    "02": {
        "1A": "tentukan pasangan titik f(x) = 3x − 2 untuk x = −1, 0, 1, dan 2 lalu letakkan pada bidang.",
        "1B": "gambar f(x) = x² + 1 pada selang [−2, 2] dengan lima masukan bulat dan sebutkan bentuk kurvanya.",
        "1C": "baca dari gambar y = x² − 4 pada [−3, 3] selang tempat kurva turun dan titik terendahnya.",
        "1D": "tunjukkan dengan satu masukan bahwa x² + y² = 9 gagal menjadi fungsi y atas x.",
        "1E": "jelaskan mengapa garis x = 2 beserta seluruh titiknya bukan grafik fungsi y atas x.",
        "2A": "tentukan skala per bagian sumbu yang menandai 0 dan 4 dengan sepuluh bagian kisi di antaranya.",
        "2B": "perkirakan nilai kurva linear di x = 3,5 bila gambar menandai (3, 5) dan (4, 7).",
        "2C": "sebuah grafik berlabel sumbu tegak dalam meter menunjukkan angka 3; sebutkan nilainya dalam sentimeter.",
        "2D": "sebutkan batas ketelitian gambar yang satu bagian kisinya mewakili 0,5 satuan.",
        "2E": "jelaskan mengapa sumbu yang bagian pertamanya mewakili 1 dan bagian keduanya mewakili 10 tidak dapat dipakai membaca nilai.",
        "3A": "tentukan domain kurva yang titik paling kirinya (−3, 1) dan paling kanannya (5, 2) dengan kedua ujung termasuk.",
        "3B": "tentukan range kurva f(x) = x² + 2 pada selang [−1, 3].",
        "3C": "bandingkan range f(x) = x² pada [0, 3] dengan range-nya pada [−3, 3].",
        "3D": "tentukan range f(x) = 2/x untuk x pada selang [1, 4].",
        "3E": "tentukan domain dan range f(x) = √(x² − 9).",
        "4A": "ubah rumus f(x) = x² + 1 menjadi tabel pada x = −2, −1, 0, 1, dan 2.",
        "4B": "susun sketsa dari tabel (0, 1), (1, 3), (2, 5) lalu sebut informasi yang hilang di antara titik-titik itu.",
        "4C": "terjemahkan uraian jarak sebuah titik dari angka 5 pada garis bilangan menjadi rumus, lalu gambarkan.",
        "4D": "tentukan representasi paling hemat untuk menjawab banyaknya titik potong grafik f(x) = x² − 4 dengan sumbu x.",
        "4E": "jelaskan mengapa tabel (0, 1), (1, 0), (2, 1) dapat diwakili lebih dari satu rumus.",
        "5A": "hitung f(−1) dan f(2) untuk f(x) = x + 1 bila x < 1 dan f(x) = 2x untuk x ≥ 1.",
        "5B": "gambar f(x) = x + 1 untuk x < 0 dan f(x) = x² untuk x ≥ 0 pada satu bidang.",
        "5C": "tentukan f(0) pada fungsi yang bernilai x + 1 untuk x < 0, 2 untuk x = 0, dan x² untuk x > 0.",
        "5D": "tuliskan aturan sepotong dari gambar yang bernilai −1 untuk x < 1, 0 untuk 1 ≤ x < 3, dan 2 untuk x ≥ 3.",
        "5E": "hitung ⌊2,7⌋, ⌊−0,5⌋, dan ⌈2,1⌉ lalu jelaskan arti tiap hasil.",
        "6A": "uji apakah y = x⁴ − 2x² simetris terhadap sumbu tegak dengan memeriksa y(−x).",
        "6B": "uji apakah y = x⁵ − x simetris terhadap titik asal dengan memeriksa y(−x).",
        "6C": "lukis separuh kanan y = x² − 9 pada [0, 3] lalu cerminkan untuk memperoleh seluruh kurvanya.",
        "6D": "baca nilai grafik lantai pada x = 1,5, x = 2, dan x = 2,9.",
        "6E": "tentukan garis lipat grafik y = (x − 3)² dari pasangan (2, 1) dan (4, 1).",
        "7A": "geser y = x² naik 2 satuan lalu sebutkan titik terendah yang baru.",
        "7B": "sebutkan arah dan besar pergeseran y = |x| + 3 dari grafik y = |x|.",
        "7C": "gambar y = x² − 4 dengan memindahkan titik terendahnya, bukan menghitung ulang setiap titik.",
        "7D": "dua parabola bertitik terendah (0, 1) dan (0, −3); sebutkan besar pergeserannya.",
        "7E": "sebutkan range y = cos x + 2 sesudah pergeseran tegak.",
        "8A": "geser y = x² ke kiri 3 satuan lalu sebutkan titik terendah yang baru.",
        "8B": "jelaskan mengapa y = (x + 2)² bergeser ke kiri dan bukan ke kanan.",
        "8C": "gambar y = (x − 3)² dari grafik dasar y = x² dengan satu titik acuan.",
        "8D": "gambar y = (x + 1)² − 2 lalu sebutkan titik terendahnya.",
        "8E": "tentukan domain y = √(x − 3) beserta titik awalnya.",
        "9A": "terapkan faktor 3 pada y = x² lalu bandingkan jarak titik (1, 1) sebelum dan sesudahnya.",
        "9B": "sebutkan range y = 2x² untuk seluruh x real dan bandingkan dengan range y = x².",
        "9C": "gambar y = 0,5x² dengan memakai tiga titik acuan.",
        "9D": "sebutkan faktor peregangan yang mengubah y = x² menjadi y = 4x².",
        "9E": "jelaskan mengapa y = −x² bukan peregangan melainkan pencerminan.",
        "10A": "terapkan faktor 1/2 pada masukan y = x² sehingga menjadi y = (2x)², lalu sebutkan efeknya pada titik (2, 4).",
        "10B": "jelaskan mengapa y = (3x)² memampatkan grafik mendatar dan bukan meregangkannya.",
        "10C": "gambar y = (0,5x)² pada selang [−4, 4] dengan tiga titik acuan.",
        "10D": "sebutkan perubahan lebar grafik y = x² bila diganti menjadi y = (4x)².",
        "10E": "sebutkan domain y = √(2x) dan bandingkan dengan domain y = √x.",
        "11A": "uraikan transformasi y = 2(x − 1)² + 3 menurut urutan pengerjaannya.",
        "11B": "jelaskan mengapa urutan geser lalu renggang berbeda hasilnya dari renggang lalu geser.",
        "11C": "gambar y = −(x + 2)² + 1 lalu sebutkan titik puncaknya.",
        "11D": "tentukan rumus grafik yang diperoleh dari y = x² setelah digeser kanan 2 dan diperbesar 3 kali secara tegak.",
        "11E": "jelaskan kekeliruan pada pernyataan bahwa y = 2(x − 1)² digeser dengan urutan yang bebas.",
        "12A": "tentukan (f ∘ g)(2) bila f(x) = x² + 1 dan g(x) = 3x.",
        "12B": "tentukan (f ∘ g)(x) dan (g ∘ f)(x) untuk f(x) = x + 1 dan g(x) = x², lalu bandingkan.",
        "12C": "uraikan h(x) = (2x + 1)³ menjadi fungsi dalam dan fungsi luar.",
        "12D": "tentukan domain (f ∘ g)(x) bila f(u) = √u dan g(x) = 9 − x².",
        "12E": "hitung (f ∘ g)(1) dan (g ∘ f)(1) untuk f(x) = 2x dan g(x) = x − 3.",
        "13A": "tentukan pencerminan grafik y = x² − 2 terhadap sumbu x.",
        "13B": "gambar y = |x − 1| lalu sebutkan titik sudutnya.",
        "13C": "tentukan rumus grafik yang merupakan cermin y = x³ terhadap sumbu y.",
        "13D": "jelaskan mengapa |x| tidak dapat diganti dengan x tanpa memeriksa tanda.",
        "13E": "gambar y = −|x| + 2 lalu sebutkan titik sudut dan arah bukaannya.",
        "14A": "sebutkan amplitudo dan periode y = 4 sin(3x).",
        "14B": "sebutkan garis tengah y = 2 cos x − 1.",
        "14C": "gambar y = 3 sin(2x) pada satu periode penuh dengan lima titik acuan.",
        "14D": "sebutkan amplitudo, periode, dan garis tengah y = −2 sin(0,5x) + 3.",
        "14E": "jelaskan mengapa y = sin(2x) menyelesaikan dua periode pada selang [0, 2π].",
        "15A": "pilih fungsi dasar untuk gambar yang berbentuk V dengan titik sudut (1, −2).",
        "15B": "tentukan besar pergeseran dan skala dari titik (2, −1) dan titik (0, 7) pada parabola.",
        "15C": "susun rumus parabola berpuncak (1, −2) yang melalui (0, 1).",
        "15D": "uji rumus y = 3(x − 1)² − 2 pada x = 3 lalu bandingkan dengan gambar.",
        "15E": "jelaskan mengapa dua aturan berbeda dapat menghasilkan gambar yang sama pada selang terbatas.",
        "16A": "jumlahkan f(x) = 2x dan g(x) = x² pada x = 3.",
        "16B": "tentukan titik nol hasil kali (x − 2)(x + 3).",
        "16C": "tentukan domain jumlah f(x) = √x dan g(x) = √(4 − x).",
        "16D": "sketsa jumlah f(x) = x dan g(x) = −x² pada tiga titik acuan.",
        "16E": "hitung hasil kali (x − 1)(x − 1) pada x = 1,1 dan x = 0,9.",
        "17A": "sebutkan puncak, lembah, dan jarak antar-puncak y = sin x.",
        "17B": "sebutkan amplitudo tiap puncak pada gelombang berpuncak 4, 3, 2 lalu simpulkan arah perubahannya.",
        "17C": "hitung kekerapan gelombang yang memuat 8 puncak pada selang 16.",
        "17D": "sebutkan satu kesimpulan yang tidak boleh ditarik dari gelombang yang baru tampak tiga kali pengulangan.",
        "17E": "jelaskan mengapa osilasi yang makin rapat tidak dapat dibaca puncaknya dari gambar berskala kasar.",
        "18A": "tandai lubang grafik f(x) = (x² − 9)/(x − 3) beserta koordinatnya.",
        "18B": "tentukan nilai fungsi di x = 2 pada aturan yang bernilai 5 untuk x ≠ 2 dan 3 untuk x = 2.",
        "18C": "ukur besar loncatan fungsi yang bernilai −1 untuk x < 2 dan 4 untuk x ≥ 2.",
        "18D": "periksa sketsa yang menandai loncatan tetapi tidak menandai lubang, lalu sebut cacatnya.",
        "18E": "sebutkan cacat yang tampak pada fungsi yang berlubang di x = 1 dan meloncat di x = 3.",
        "19A": "kenali fungsi dasar pada y = 3|x + 2| − 1 lalu sebut titik sudutnya.",
        "19B": "susun urutan transformasi y = −(x − 2)² + 4.",
        "19C": "tandai tiga titik kunci y = 2(x + 1)² − 3 sebelum melukisnya.",
        "19D": "uji sketsa y = 2(x + 1)² − 3 pada x = 0 dan bandingkan dengan hitungan.",
        "19E": "sketsa f(x) = (x² − 4)/(x − 2) beserta lubangnya.",
        "20A": "ramalkan bentuk grafik y = −(x + 1)² + 4 sebelum menghitung titik-titiknya.",
        "20B": "perkirakan nilai y = (x − 1)² + 2 pada x = 3 dari sketsanya lalu periksa dengan hitungan.",
        "20C": "temukan galat penyederhanaan (x² − 16)/(x − 4) = x + 4 yang menghapus lubang.",
        "20D": "jelaskan kapan sketsa berskala 2 satuan per petak tidak cukup memutuskan hasil 11,0 atau 11,2.",
        "20E": "jelaskan mengapa grafik bersumbu mulai 10 menyesatkan pembaca.",
        "21A": "pilih bentuk dasar yang paling mungkin untuk titik (0, 1), (1, 2), dan (2, 5).",
        "21B": "tentukan rumus garis melalui (0, 2) dan (2, 6) dari sebaran titik.",
        "21C": "nilai sisa calon garis y = 2x terhadap titik (1, 3).",
        "21D": "sebutkan batas keberlakuan kecocokan yang datanya hanya sampai x = 3.",
        "21E": "jelaskan mengapa kecocokan pada satu rentang tidak menjamin kecocokan di luar rentang itu.",
        "22A": "jalankan peta keputusan pada gambar berbentuk V bertitik sudut (2, 1) lalu tuliskan rumusnya.",
        "22B": "tuliskan aturan grafik garis melalui (0, 1) dan (2, 5) beserta syarat keberlakuannya.",
        "22C": "telaah gambar parabola berpuncak (1, 2) sampai rumus lalu kembali ke gambar.",
        "22D": "sebutkan titik kegagalan sketsa yang menghapus lubang pada x = 2.",
        "22E": "jelaskan mengapa gabungan geser kanan 2 dan kiri 2 menghasilkan aturan asal.",
    },
    "03": {
        "1A": "tentukan kemiringan sekan y = x² dari (2, 4) ke titik x = 2,5 dan "
              "ke titik x = 2,1.",
        "1B": "tentukan nilai f(2) dan nilai yang didekati f(x) di sekitar 2 bila "
              "f(x) = (x² − 4)/(x − 2).",
        "1C": "susun tabel nilai f(x) = x/(x + 1) pada x = 0,9; 0,99; 1,01; dan "
              "1,1 lalu sebut dugaan limitnya di x = 1.",
        "1D": "tentukan dugaan limit f(x) = (√x − 2)/(x − 4) di x = 4 memakai "
              "tabel dari kiri dan kanan.",
        "1E": "tentukan tabel nilai f(x) = x² di x = 1,9; 1,99; 2,1; dan 2,01, "
              "lalu jelaskan mengapa tabel itu tidak menunjukkan perilaku dekat 2.",
        "2A": "tuliskan bentuk epsilon-delta untuk membuktikan lim x→3 (2x + 1) = 7 "
              "dan tentukan delta untuk epsilon = 0,02.",
        "2B": "tentukan delta terbesar yang memenuhi |(3x − 2) − 4| < 0,3 bila "
              "0 < |x − 2| < delta.",
        "2C": "susun bukti epsilon-delta untuk lim x→1 (5x − 3) = 2.",
        "2D": "tentukan delta untuk membuktikan lim x→2 x² = 4 dengan epsilon = "
              "0,05 memakai batas |x + 2| ≤ 5.",
        "2E": "jelaskan mengapa memilih delta = epsilon/2 gagal membuktikan "
              "lim x→0 1/x = 0.",
        "3A": "tentukan lim x→2⁻ dan lim x→2⁺ dari f(x) = x + 1 untuk x < 2 dan "
              "f(x) = 3x − 3 untuk x ≥ 2.",
        "3B": "tentukan limit kiri dan kanan f(x) = |x − 3|/(x − 3) di x = 3.",
        "3C": "tentukan limit kiri dan kanan fungsi lantai ⌊x⌋ di x = 2.",
        "3D": "tentukan syarat pada a dan b agar f(x) = ax + 1 untuk x < 1 dan "
              "f(x) = bx² + 2 untuk x ≥ 1 mempunyai limit di x = 1.",
        "3E": "tentukan lim x→0 f(x) bila f(x) = x untuk x < 0 dan f(x) = x + 1 "
              "untuk x ≥ 0, lalu jelaskan sebab limitnya tidak ada.",
        "4A": "buktikan lim x→1 (4x + 3) = 7 dan tuliskan pilihan delta-nya.",
        "4B": "tunjukkan dengan epsilon-delta bahwa lim x→0 x² = 0.",
        "4C": "tunjukkan dengan dua barisan nilai bahwa lim x→0 sin(1/x) tidak ada.",
        "4D": "buktikan lim x→2 (x² − 4)/(x − 2) = 4 dengan memakai penyederhanaan "
              "lebih dahulu.",
        "4E": "jelaskan mengapa penetapan delta = 0 tidak sah pada definisi limit.",
        "5A": "tentukan lim x→3 (x² − 9)/(x − 3).",
        "5B": "tentukan lim x→2 (x³ − 8)/(x − 2).",
        "5C": "tentukan lim x→1 (√x − 1)/(x − 1) dengan mengalikan sekawan.",
        "5D": "tentukan lim h→0 ((2 + h)³ − 8)/h.",
        "5E": "tentukan lim x→0 (√(x + 4) − 2)/x dan jelaskan bentuk tak tentu yang "
              "muncul sebelum disederhanakan.",
        "6A": "tentukan lim x→0 x² sin(1/x) memakai teorema apit.",
        "6B": "tentukan lim x→0 x cos(1/x) dan sebutkan kedua fungsi pengapitnya.",
        "6C": "tentukan lim x→0 (1 − cos x)/x² dengan mengalikan sekawan 1 + cos x.",
        "6D": "tentukan lim x→0 x sin(1/x²) dan jelaskan mengapa batasnya nol.",
        "6E": "jelaskan mengapa teorema apit gagal diterapkan pada f(x) = 1/x di "
              "sekitar x = 0.",
        "7A": "tentukan lim x→0 sin 3x/x.",
        "7B": "tentukan lim x→1 sin(x − 1)/(x − 1).",
        "7C": "tentukan lim x→0 tan 2x/(5x).",
        "7D": "tentukan lim x→0 (sin 2x · sin 3x)/x².",
        "7E": "jelaskan mengapa lim x→0 sin x°/x tidak sama dengan 1 bila sudut "
              "dinyatakan dalam derajat.",
        "8A": "tunjukkan bahwa x³ − 2x − 5 = 0 mempunyai akar di antara 2 dan 3.",
        "8B": "tentukan selang yang memuat akar x³ + x − 1 = 0 memakai teorema "
              "nilai antara.",
        "8C": "tunjukkan bahwa f(x) = x² − 4x + 1 bernilai nol di antara 0 dan 1.",
        "8D": "tentukan nilai c yang dijamin teorema nilai antara untuk f(x) = x² "
              "pada [0, 4] dengan nilai antara 9.",
        "8E": "jelaskan mengapa teorema nilai antara tidak menjamin akar f(x) = 1/x "
              "pada [−1, 1].",
        "9A": "tentukan titik ketakkontinuan f(x) = (x² − 1)/(x − 1) dan jenisnya.",
        "9B": "tentukan nilai k agar f(x) = (x² − 4)/(x − 2) untuk x ≠ 2 dan "
              "f(2) = k kontinu di x = 2.",
        "9C": "tentukan apakah f(x) = |x| kontinu di x = 0 beserta alasannya.",
        "9D": "tentukan titik ketakkontinuan f(x) = 1/(x² − 9).",
        "9E": "jelaskan mengapa f(x) = 1/(x − 1) tidak dapat dibuat kontinu di "
              "x = 1 dengan menetapkan satu nilai.",
        "10A": "klasifikasikan ketakkontinuan f(x) = (x² − 1)/(x − 1) di x = 1.",
        "10B": "klasifikasikan ketakkontinuan fungsi lantai di x = 3.",
        "10C": "klasifikasikan ketakkontinuan f(x) = 1/x² di x = 0.",
        "10D": "tentukan jenis ketakkontinuan f(x) = (x + 1)/(x² − 1) di x = −1 "
               "dan di x = 1.",
        "10E": "jelaskan mengapa ketakkontinuan tak hingga tidak dapat diperbaiki "
               "dengan menetapkan satu nilai fungsi.",
        "11A": "tentukan lim x→3 (2x² − 5x + 1) dengan hukum aljabar limit.",
        "11B": "tentukan lim x→2 √(x² + 5) dan sebutkan hukum yang dipakai.",
        "11C": "tentukan lim x→1 (x² + 3x)/(2x − 1).",
        "11D": "tentukan lim x→4 (x² − 16)/(x² − 3x − 4).",
        "11E": "jelaskan mengapa hukum hasil bagi limit tidak dapat dipakai "
               "langsung pada lim x→2 (x − 2)/(x² − 4).",
        "12A": "tentukan lim x→2⁺ 1/(x − 2) dan lim x→2⁻ 1/(x − 2).",
        "12B": "tentukan lim x→0⁻ 1/x² dan lim x→∞ 1/x².",
        "12C": "tentukan asimtot tegak f(x) = (x + 1)/(x² − 1).",
        "12D": "tentukan lim x→3⁻ (x + 2)/(x − 3)².",
        "12E": "jelaskan mengapa lim x→0 1/x tidak sama dengan tak hingga.",
        "13A": "tentukan selang kekontinuan f(x) = (x + 1)/(x² − 4).",
        "13B": "tentukan selang kekontinuan f(x) = √(x − 3).",
        "13C": "tentukan selang kekontinuan f(x) = ln(x − 1).",
        "13D": "tentukan selang kekontinuan f(x) = (√(x + 2))/(x − 1).",
        "13E": "jelaskan mengapa f(x) = √(x² − 1) tidak kontinu pada (−1, 1).",
        "14A": "tunjukkan bahwa barisan aₙ = 1 − 1/n naik dan terbatas, lalu "
               "sebutkan limitnya.",
        "14B": "tunjukkan bahwa barisan aₙ = 2 + 1/n² turun dan terbatas di bawah.",
        "14C": "tentukan limit barisan aₙ = 3 − 2/n memakai kemonotonan dan "
               "keterbatasan.",
        "14D": "tunjukkan bahwa barisan aₙ = n/(n + 1) naik dan terbatas di atas "
               "oleh 1.",
        "14E": "jelaskan mengapa kemonotonan saja tidak cukup menjamin "
               "kekonvergenan tanpa keterbatasan.",
        "15A": "tentukan tiga suku pertama barisan a₁ = 1 dan aₙ₊₁ = (aₙ + 2)/2, "
               "lalu sebut dugaan limitnya.",
        "15B": "tentukan limit barisan bersarang aₙ₊₁ = √(2aₙ) dengan a₁ = 1.",
        "15C": "tentukan limit aₙ₊₁ = 1 + 1/aₙ dengan a₁ = 1 bila limitnya ada.",
        "15D": "tentukan dua suku pertama aₙ₊₁ = 3 − aₙ/2 dengan a₁ = 1, lalu "
               "tentukan limitnya.",
        "15E": "jelaskan mengapa barisan aₙ₊₁ = 2aₙ dengan a₁ = 1 tidak mempunyai "
               "limit berhingga.",
        "16A": "tentukan nilai maksimum dan minimum f(x) = x² − 4x pada [0, 3] "
               "beserta titiknya.",
        "16B": "tentukan nilai maksimum dan minimum f(x) = x³ − 3x pada [−2, 2].",
        "16C": "tentukan nilai ekstrem f(x) = |x − 1| pada [0, 2] dan jelaskan "
               "mengapa titik x = 1 ikut diperiksa.",
        "16D": "tentukan nilai maksimum f(x) = 1/(x + 1) pada [0, 2].",
        "16E": "jelaskan mengapa f(x) = 1/x tidak memenuhi syarat teorema nilai "
               "ekstrem pada [−1, 1].",
        "17A": "tentukan nilai a dan b agar lim x→1 f(x) ada bila f(x) = x² + a "
               "untuk x < 1 dan f(x) = bx + 2 untuk x ≥ 1, dengan f kontinu di 1.",
        "17B": "tentukan lim x→0 (√(1 + x) − 1)/x dan sebutkan dua cara "
               "penyelesaiannya.",
        "17C": "tentukan lim x→2 (x³ − 8)/(x² − 4) dan jelaskan pilihan "
               "penyederhanaannya.",
        "17D": "tentukan apakah f(x) = (x² − 4)/(x − 2) kontinu di x = 2 dan apa "
               "yang harus diubah.",
        "17E": "nilai lim x→0 x² sin(1/x) dengan teorema apit, lalu jelaskan "
               "mengapa hasilnya bukan 0/0.",
    },
}
