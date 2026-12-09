# -*- coding: utf-8 -*-
"""bab08_c02.py — Bab 2 Buku 08: Aproksimasi Linear dan Diferensial."""

from _umum import bab, s

BAB = bab(
    "Aproksimasi Linear dan Diferensial",
    "Bab ini membangun pendekatan f(x) di sekitar titik sentuh serta menafsirkan diferensial sebagai "
    "perubahan kecil nilai fungsi. Batasnya jelas: pembangunan hanya sejauh teorema nilai rata-rata orde "
    "satu, tanpa deret umum yang menjadi milik buku lanjutan.",
    s(
        "Garis singgung sebagai hampiran terbaik di sekitar titik sentuh",
        "Pembaca mampu menyusun hampiran linear sebuah fungsi di titik sentuh, lalu menjelaskan mengapa garis "
        "singgung dipakai sebagai pengganti kurva.",
        [
            "Bentuk hampiran f(x) ≈ f(a) + f′(a)(x − a)",
            "Sifat hampiran: nilai dan kemiringannya sama dengan kurva di titik sentuh",
            "Contoh √(1 + x) ≈ 1 + x/2 di titik sentuh x = 0",
        ],
        "Hampiran linear adalah hampiran yang memakai garis singgung di titik sentuh a, yaitu "
        "L(x) = f(a) + f′(a)(x − a). Disebut terbaik karena di titik sentuh nilai dan kemiringannya sama dengan "
        "fungsi aslinya.",
        "Pertama pilih titik sentuh a yang dekat dengan titik hitung, lalu hitung f(a) dan f′(a), kemudian "
        "susun L(x), misalnya √(1 + x) di a = 0 memberi L(x) = 1 + x/2.",
        "Contoh: √(4,1) dihampiri dengan mengambil a = 4 sehingga L(x) = 2 + (x − 4)/4 dan L(4,1) = 2,025, "
        "sedangkan nilai sebenarnya 2,02485. Latihan: hampiri √(9,2) dengan cara yang sama.",
        "Pembahasan hanya sampai hampiran orde satu; hampiran kuadrat dan kubik menjadi isi Bab 11, dan deret "
        "umum beserta sisanya menjadi milik Buku 32.",
        "Subbab ini memakai garis singgung Buku 04 Bab 13 dan menjadi dasar Subbab B sampai E.",
        "Memakai titik sentuh yang jauh dari titik hitung, sehingga selisihnya besar dan hampirannya tidak "
        "lagi memadai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 hampiran "
        "linear.",
    ),
    s(
        "Diferensial sebagai perubahan kecil nilai fungsi",
        "Pembaca mampu menuliskan diferensial dx dan dy, lalu menafsirkan dy sebagai taksiran perubahan nilai "
        "fungsi ketika masukan berubah sedikit.",
        [
            "Definisi diferensial: dy = f′(x) dx",
            "Pembedaan dy (taksiran perubahan) dari Δy (perubahan sebenarnya)",
            "Contoh y = x² di x = 3 dengan dx = 0,02",
        ],
        "Diferensial adalah perubahan kecil pada peubah, ditulis dx, beserta perubahan kecil yang bersesuaian "
        "pada fungsi, ditulis dy = f′(x) dx. Nilai dy adalah taksiran bagi perubahan sebenarnya Δy.",
        "Pertama tentukan f′, lalu kalikan dengan dx yang diberikan, kemudian bandingkan hasilnya dengan "
        "perubahan sebenarnya, misalnya y = x² di x = 3 dengan dx = 0,02 memberi dy = 6 · 0,02 = 0,12.",
        "Contoh: pada y = x² dari x = 3 ke x = 3,02 diperoleh Δy = 0,1204 sedangkan dy = 0,12, sehingga "
        "selisihnya 0,0004 yang berorde dx². Latihan: hitung dy untuk y = x³ di x = 2 dengan dx = 0,01.",
        "Pembahasan tidak membahas diferensial sebagai bentuk dalam integral; pemakaiannya di sini hanya "
        "sebagai taksiran perubahan, dan penerapan pada integral menjadi bahan buku lanjutan.",
        "Subbab ini memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan Subbab C sampai E.",
        "Menyamakan dy dengan Δy, sehingga galat hampirannya tidak pernah diperhitungkan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 diferensial dan taksiran perubahan.",
    ),
    s(
        "Hampiran perubahan dan penerapannya pada pengukuran",
        "Pembaca mampu memakai diferensial untuk menaksir perubahan besaran turunan ketika besaran ukurnya "
        "berubah sedikit, lalu menyatakan hasilnya dengan satuan.",
        [
            "Penerapan dy = f′(x) dx pada besaran geometri",
            "Penyebutan satuan hasil dan artinya dalam pengukuran",
            "Contoh perubahan isi kubus ketika sisinya bertambah 0,02 cm",
        ],
        "Hampiran perubahan adalah pemakaian diferensial untuk menaksir besar perubahan satu besaran ketika "
        "besaran lain berubah sedikit. Hasilnya selalu disertai satuan besaran yang ditaksir.",
        "Pertama tulis besaran sebagai fungsi besaran ukur, lalu turunkan, kemudian kalikan dengan perubahan "
        "kecilnya, misalnya isi kubus V = s³ memberi dV = 3s² ds.",
        "Contoh: kubus bersisi 5 cm yang sisinya bertambah 0,02 cm menambah isinya sekitar 3 · 25 · 0,02 = "
        "1,5 cm³. Latihan: taksir tambahan luas lingkaran berjari-jari 10 cm bila jari-jarinya bertambah "
        "0,05 cm.",
        "Pembahasan tidak membahas ketidakpastian pengukuran secara statistika; yang dipakai hanya satu nilai "
        "perubahan kecil seperti pada Bab 14.",
        "Subbab ini memakai Subbab B dan menjadi contoh penerapan Bab 14.",
        "Menuliskan hasil tanpa satuan, sehingga angkanya tidak dapat dibaca sebagai perubahan besaran nyata.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 taksiran "
        "perubahan dengan diferensial.",
    ),
    s(
        "Pemeriksaan hampiran melalui nilai galat",
        "Pembaca mampu memeriksa kualitas hampiran linear dengan menghitung galatnya pada beberapa titik, lalu "
        "menjelaskan pola penyusutan galatnya.",
        [
            "Penghitungan galat hampiran pada beberapa selisih",
            "Pola penyusutan galat yang sebanding dengan kuadrat selisih",
            "Contoh pemeriksaan √(1 + x) pada x = 0,1 dan x = 0,01",
        ],
        "Pemeriksaan hampiran adalah kegiatan menghitung galat hampiran linear pada beberapa titik untuk melihat "
        "polanya. Galat itu menyusut secepat kuadrat selisih, sehingga selisih yang diperkecil sepuluh kali "
        "memperkecil galat sekitar seratus kali.",
        "Pertama hitung nilai hampiran dan nilai sebenarnya, lalu hitung selisihnya, kemudian bandingkan "
        "selisih itu dengan kuadrat jarak titiknya, misalnya √(1 + 0,01) memberi galat sekitar 1,25 × 10⁻⁵.",
        "Contoh: galat hampiran √(1 + x) pada x = 0,1 sekitar 1,19 × 10⁻³, dan pada x = 0,01 sekitar 1,25 × "
        "10⁻⁵, yaitu menyusut sekitar seratus kali. Latihan: periksa pola galat hampiran (1 + x)^{1/3} pada x = "
        "0,1 dan x = 0,01.",
        "Pembahasan hanya menunjukkan pola galat melalui hitungan; jaminan formal atas pola itu memakai teorema "
        "nilai rata-rata pada Bab 7 dan bentuk sisa Taylor pada Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 4 serta Bab 3.",
        "Menyimpulkan hampiran salah karena galatnya tidak nol, padahal setiap hampiran mempunyai galat dan "
        "yang dinilai adalah besarnya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan galat hampiran linear.",
    ),
    s(
        "Kasus batas: hampiran linear di titik dengan kemiringan nol",
        "Pembaca mampu menunjukkan bahwa hampiran linear di titik dengan kemiringan nol tetap sah, lalu "
        "menjelaskan mengapa hampirannya hanya memberi nilai tetap.",
        [
            "Contoh f(x) = x² di titik sentuh 0 yang memberi L(x) = 0",
            "Alasan hampiran tetap sah: nilai dan kemiringan sama di titik sentuh",
            "Kesimpulan bahwa yang gagal adalah ketelitiannya, bukan keabsahannya",
        ],
        "Hampiran di titik dengan kemiringan nol adalah hampiran yang garis singgungnya mendatar. Bentuknya "
        "menjadi tetapan, sehingga perkiraan perubahan nilainya nol walaupun fungsi sebenarnya berubah.",
        "Pertama hitung f′(a), lalu periksa apakah nilainya nol, kemudian susun hampirannya sebagai tetapan, "
        "misalnya x² di a = 0 memberi L(x) = 0 dan galat x² pada jarak x.",
        "Contoh: hampiran x² di sekitar 0 memberi L(0,1) = 0 sedangkan nilai sebenarnya 0,01, sehingga galatnya "
        "0,01; hampiran tetap sah tetapi tidak teliti. Latihan: susun hampiran x³ di sekitar 0 dan hitung "
        "galatnya di x = 0,1.",
        "Pembahasan berhenti pada satu keadaan; kegagalan yang berasal dari jarak yang terlalu jauh dibahas pada "
        "Bab 16.",
        "Subbab ini menutup Bab 2 dan menjadi peringatan agar ketelitian tidak disamakan dengan keabsahan.",
        "Menyimpulkan hampiran tidak sah karena kemiringannya nol, padahal yang kurang hanyalah ketelitiannya.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §3.1 hampiran di titik stasioner.",
    ),
)
