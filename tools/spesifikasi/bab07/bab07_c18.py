# -*- coding: utf-8 -*-
"""bab07_c18.py — Bab 18 Buku 07: Kesalahan Umum Diferensiasi Implisit dan Turunan Invers."""

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Diferensiasi Implisit dan Turunan Invers",
    "Bab ini menghimpun kesalahan lazim seperti lupa menurunkan faktor peubah kedua dan salah memilih cabang "
    "invers. Setiap kesalahan dibahas sebagai kebiasaan kerja yang dapat dicegah dengan satu pemeriksaan "
    "tertentu, bukan sebagai kecelakaan yang sulit dilacak.",
    s(
        "Lupa menyertakan faktor dy/dx dan cara mendeteksinya",
        "Pembaca mampu mendeteksi kekurangan faktor dy/dx pada hasil penurunan dengan memeriksa jumlah suku "
        "yang memuat peubah terikat.",
        [
            "Gejala: persamaan hasil penurunan tidak memuat dy/dx sama sekali",
            "Penyebab: peubah terikat diperlakukan sebagai tetapan",
            "Contoh penurunan x² + y² = 25 yang keliru menjadi 2x + 2y = 0",
        ],
        "Faktor yang hilang adalah faktor dy/dx yang seharusnya muncul setiap kali fungsi yang memuat y "
        "diturunkan terhadap x. Tanpa faktor itu, persamaan hasilnya tidak dapat diselesaikan untuk kemiringan.",
        "Pertama hitung banyaknya suku yang memuat y pada persamaan asal, lalu pastikan setiap suku itu "
        "menyumbang satu faktor dy/dx, kemudian periksa hasilnya, misalnya x² + y² = 25 harus memberi "
        "2x + 2y·dy/dx = 0.",
        "Contoh: penurunan x² + y² = 25 yang menghasilkan 2x + 2y = 0 langsung ketahuan keliru karena tidak ada "
        "faktor dy/dx. Latihan: periksa hasil penurunan x³ + xy = 4 dan tandai suku yang kurang faktornya.",
        "Pembahasan tidak mengulang alasan aturan rantai yang sudah dibahas pada Buku 04 Bab 3; di sini yang "
        "dibahas cara mendeteksi kekurangannya.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi butir pertama daftar periksa Subbab E.",
        "Menyelesaikan persamaan hasil penurunan yang tidak memuat dy/dx, sehingga jawabannya hanya memberi "
        "satu titik, bukan kemiringan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kekeliruan "
        "lazim pada diferensiasi implisit.",
    ),
    s(
        "Salah memilih cabang invers dan akibatnya",
        "Pembaca mampu menunjukkan akibat salah memilih cabang invers, lalu memakai pemeriksaan selang untuk "
        "mencegahnya.",
        [
            "Gejala: nilai invers berada di luar selang cabang utama",
            "Penyebab: rumus dibalik tanpa memeriksa selang",
            "Contoh arccos(−0,5) yang dijawab −π/3 padahal seharusnya 2π/3",
        ],
        "Salah cabang adalah keadaan ketika nilai invers diambil dari selang yang bukan cabang utamanya. "
        "Akibatnya nilainya benar sebagai sudut, tetapi salah sebagai nilai fungsi invers.",
        "Pertama hitung nilai sudut yang mungkin, lalu periksa mana yang berada di selang cabang utama, "
        "kemudian ambil nilai itu, misalnya arccos(−0,5) harus 2π/3 karena −π/3 berada di luar [0, π].",
        "Contoh: arccos(−0,5) = 2π/3 ≈ 2,0944, bukan −π/3, dan arcsin(−0,5) = −π/6, bukan 7π/6. Latihan: "
        "tentukan arctan(−1) pada cabang utama dan jelaskan pilihan Anda.",
        "Pembahasan berhenti pada pemilihan cabang utama; pemakaian cabang lain yang disengaja tetap sah asal "
        "disebutkan.",
        "Subbab ini memakai cabang utama Bab 8 dan menjadi butir kedua daftar periksa Subbab E.",
        "Menjawab nilai invers dari kuadran yang salah, sehingga hasilnya menyimpang sebesar satu periode.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 kekeliruan pemilihan cabang.",
    ),
    s(
        "Menurunkan peubah terikat sebagai tetapan pada suku campuran",
        "Pembaca mampu menemukan kesalahan pada suku campuran yang diturunkan seolah-olah salah satu peubahnya "
        "tetapan, lalu memperbaikinya.",
        [
            "Gejala: suku campuran memberi turunan yang jauh lebih sederhana daripada seharusnya",
            "Penyebab: aturan hasil kali tidak dipakai",
            "Contoh penurunan xy yang keliru menjadi y saja",
        ],
        "Kesalahan suku campuran terjadi ketika suku berbentuk perkalian dua peubah diturunkan dengan "
        "memperlakukan salah satunya sebagai tetapan. Akibatnya satu suku hilang dan hasilnya tidak lengkap.",
        "Pertama tandai semua suku campuran pada persamaan, lalu turunkan masing-masing dengan aturan hasil "
        "kali, kemudian periksa jumlah sukunya, misalnya xy harus memberi y + x y′.",
        "Contoh: penurunan x² + xy = 6 yang keliru memberi 2x + y = 0, padahal seharusnya 2x + y + x y′ = 0. "
        "Latihan: perbaiki penurunan x y² + y = 3 yang menghasilkan 2xy + 1 = 0.",
        "Pembahasan tidak mengulang aturan hasil kali Buku 04 Bab 5; yang ditambahkan hanya cara mengenali "
        "gejalanya.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi butir ketiga daftar periksa Subbab E.",
        "Menyelesaikan persamaan yang kehilangan satu suku, sehingga hasilnya tampak rapi tetapi salah "
        "seluruhnya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 kekeliruan pada suku campuran.",
    ),
    s(
        "Menganggap turunan implisit menghasilkan fungsi tunggal",
        "Pembaca mampu menjelaskan mengapa hasil turunan implisit selalu bergantung pada cabang, lalu memakai "
        "titik uji untuk menetapkan tandanya.",
        [
            "Gejala: hasil turunan dipakai tanpa menyebut titik atau cabang",
            "Penyebab: kurva implisit umumnya bercabang",
            "Contoh kemiringan lingkaran di x = 3 yang berbeda tanda pada dua cabang",
        ],
        "Anggapan fungsi tunggal adalah kebiasaan memperlakukan hasil turunan implisit sebagai satu rumus yang "
        "berlaku sama di seluruh kurva. Pada kurva bercabang rumus yang sama memberi tanda berbeda di cabang "
        "berbeda.",
        "Pertama tentukan cabang melalui titik uji, lalu hitung kemiringan pada cabang itu, kemudian sebut "
        "cabangnya pada hasil, misalnya di x = 3 kemiringan lingkaran −0,75 pada cabang atas dan 0,75 pada "
        "cabang bawah.",
        "Contoh: pada x² + y² = 25 di x = 3 terdapat dua kemiringan berbeda, yaitu −0,75 dan 0,75, sehingga "
        "jawaban tanpa sebutan cabang tidak lengkap. Latihan: sebutkan kedua kemiringan pada x = 4 untuk kurva "
        "x² + y² = 25.",
        "Pembahasan berhenti pada penetapan cabang melalui titik uji; pembahasan tuntas cabang menjadi isi "
        "Bab 7.",
        "Subbab ini memakai Bab 7 Subbab B dan menjadi butir keempat daftar periksa Subbab E.",
        "Melaporkan satu kemiringan untuk satu nilai x, padahal di x itu kurva dapat mempunyai dua titik "
        "dengan kemiringan berlawanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kemiringan "
        "pada kurva bercabang.",
    ),
    s(
        "Daftar periksa dan latihan menemukan kesalahan",
        "Pembaca mampu menjalankan daftar periksa lima butir sebelum hasil penurunan dipakai, lalu memakainya "
        "untuk menemukan kesalahan pada pekerjaan orang lain.",
        [
            "Lima butir periksa: faktor dy/dx, cabang, suku campuran, domain, dan tanda",
            "Latihan menemukan kesalahan pada lembar kerja yang sengaja dibuat salah",
            "Pencatatan kesalahan yang paling sering muncul pada pekerjaan sendiri",
        ],
        "Daftar periksa akhir adalah rangkaian lima pertanyaan yang dijawab sebelum hasil penurunan dipakai. "
        "Setiap butir merujuk satu kesalahan lazim yang sudah dibahas pada subbab sebelumnya.",
        "Pertama jawab kelima butir secara tertulis, lalu cocokkan dengan hasil penurunan, kemudian perbaiki "
        "ketidakcocokan yang ditemukan, misalnya butir domain menuntut penyebutan |x| < 1 pada arcsin.",
        "Contoh: hasil turunan arcsin(x²) lolos daftar periksa bila memuat faktor dy/dx yang lengkap, domain "
        "|x| < 1, dan tanda yang sesuai. Latihan: temukan tiga kesalahan pada lembar kerja yang memuat "
        "penurunan x² + y² = 25 menjadi 2x + 2y = 0 dan arccos(−0,5) = −π/3.",
        "Pembahasan berbatas pada kesalahan diferensiasi; kesalahan aritmetika dasar tidak dibahas karena "
        "sudah menjadi bahan Buku 01.",
        "Subbab ini menutup Bab 18 dan menjadi bekal pemeriksaan Bab 21.",
        "Menjalankan daftar periksa secara lisan tanpa menuliskan jawaban, sehingga butir yang terlewat tidak "
        "pernah ketahuan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 daftar "
        "kekeliruan dan pemeriksaan hasil.",
    ),
)
