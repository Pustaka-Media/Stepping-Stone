# -*- coding: utf-8 -*-
"""terapkan_amar_ronde1.py - menerapkan amar Auditor ronde Buku 03 Bab 1-6 pada 300 field.

Dipakai: python3 terapkan_amar_ronde1.py
Idempoten: bila sebuah suntingan sudah diterapkan, skrip melaporkannya sebagai SUDAH dan
berhenti dengan kode 0, sehingga aman dijalankan ulang sesudah sandbox dibangun kembali.

Setiap suntingan dijaga assert count(lama) == 1 pada berkasnya. Bila teks sasaran tidak
ditemukan persis satu kali, skrip GAGAL dan tidak menulis apa pun, karena penggantian buta
pada teks yang mirip adalah sumber galat yang sudah pernah terjadi pada proyek ini.

TIGA AMAR YANG SENGAJA TIDAK DITERAPKAN PERSIS seperti tertulis, beserta alasannya, dicetak
pada bagian akhir keluaran dan dilaporkan kepada Auditor, bukan diperbaiki diam-diam.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
F12 = os.path.join(HERE, "b03_brief_01_02.py")
F3 = os.path.join(HERE, "b03_brief_03.py")
F46 = os.path.join(HERE, "b03_brief_04_06.py")

# (berkas, amar, lama, baru)
SUNTINGAN = [
    # ---------------- Bab 1
    (F12, "S-4", "memperlihatkan adanya limit bersama",
     "memperlihatkan kesamaan nilai limit dua fungsi"),
    (F12, "1.3", "sehingga pembaca diminta menyimpulkan sendiri bahwa rumus berbeda "
                 "tidak menghalangi limit yang sama",
     "sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi "
     "limit yang sama dan kepastiannya diberikan oleh pembuktian pada Bab 4 buku ini"),
    (F12, "1.3", "selanjutnya simpulkan kedua fungsi menuju 4 = f(2)",
     "selanjutnya perkirakan kedua fungsi menuju 4 = f(2) karena kepastiannya diberikan "
     "oleh pembuktian pada Bab 4 buku ini"),
    # ---------------- Bab 2
    (F12, "1.2(c)", "dan simpulkan pilihan itu menjamin target untuk setiap ε > 0",
     "dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan "
     "ketat pada |x − 1| yang menahan ketatnya kesimpulan",
     "ketat pada |x − 1| yang menahan ketatnya kesimpulan"),
    (F12, "S-1", "Delta semu adalah pilihan δ", "Delta tak sah adalah pilihan δ"),
    (F12, "1.2(d)",
     "contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 yang berhasil karena x = 2,0019 "
     "memberi 4,00760361 dengan selisih 0,00760361 dan berlaku pada selang yang sama",
     "contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu "
     "memenuhi untuk setiap x dengan |x − 2| < δ, karena x = 2,00195 memberi 4,0078038025 "
     "dengan selisih 0,0078038 dan berlaku pada selang yang sama"),
    # ---------------- Bab 3
    (F3, "1.1(a)/1.2(e)",
     "Limit dua sisi ada jika dan hanya jika L⁻ = L⁺, dan kegagalan syarat ini",
     "Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada "
     "sebagai bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, "
     "dan kegagalan syarat ini"),
    (F3, "N-5",
     "sedangkan untuk 1/x di a = 0 nilai kanan membesar tanpa batas dan nilai kiri "
     "mengecil tanpa batas sehingga",
     "sedangkan untuk 1/x di a = 0 dari kanan nilainya melampaui setiap batas yang kita "
     "tetapkan dan dari kiri nilainya berada di bawah setiap batas yang kita tetapkan "
     "sehingga"),
    (F3, "N-5", "sehingga nilainya terus menurun",
     "sehingga nilainya berada di bawah setiap batas yang kita tetapkan"),
    (F3, "N-5", "sebagai bilangan berhingga padahal nilainya terus menurun",
     "sebagai bilangan berhingga padahal nilainya berada di bawah setiap batas yang kita "
     "tetapkan"),
    (F3, "S-3", "Ujung domain adalah titik batas wilayah terdefinisi",
     "Titik batas domain adalah tepi wilayah terdefinisi"),
    (F3, "S-3", "dan limit di ujung domain adalah limit satu sisi",
     "dan limit di titik batas domain adalah limit satu sisi"),
    (F3, "S-3", "penarikan kesimpulan limit pada ujung domain tanpa menuntut",
     "penarikan kesimpulan limit pada titik batas domain tanpa menuntut"),
    (F3, "S-3", "Dua fungsi ujung domain dikerjakan dengan tabel numerik",
     "Dua fungsi titik batas domain dikerjakan dengan tabel numerik"),
    (F3, "S-3", "menyamakan ujung domain dengan titik tempat fungsi tidak terdefinisi",
     "menyamakan titik batas domain dengan titik tempat fungsi tidak terdefinisi"),
    # ---------------- Bab 4
    (F46, "1.2(f)",
     "pertama tetapkan δ ≤ 1 sehingga 1 ≤ x ≤ 3, lalu taksir |x + 2| ≤ 5, kemudian tulis "
     "|x² − 4| = |x + 2||x − 2| ≤ 5|x − 2|,",
     "pertama tetapkan δ ≤ 1 sehingga 1 < x < 3, lalu dari 1 < x < 3 peroleh 1 < x² < 9 "
     "sehingga −4 < x² − 4 < 5 dan karenanya |x² − 4| < 5, kemudian tulis "
     "|x² − 4| = |x + 2||x − 2| dengan |x + 2| < 5 sehingga |x² − 4| < 5|x − 2|,"),
    (F46, "N-3", "penolakan limit fungsi dua peubah lewat lintasan kurva tidak dikerjakan",
     "penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dikerjakan"),
    (F46, "N-3", "penolakan limit fungsi dua peubah lewat lintasan kurva tidak dibahas",
     "penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dibahas"),
    (F46, "N-3", "Memakai dua barisan argumen yang sama-sama menuju satu titik",
     "Memakai dua himpunan pendekatan argumen yang sama-sama menuju satu titik"),
    (F46, "N-3", "Lintasan adalah barisan nilai x yang menuju titik a, dan penolakan dua "
                 "lintasan sah karena sebuah limit menuntut nilai yang sama pada setiap "
                 "lintasan yang menuju a",
     "Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a, dan penolakan dua "
     "himpunan pendekatan sah karena sebuah limit menuntut nilai yang sama pada setiap "
     "himpunan pendekatan yang menuju a"),
    (F46, "N-3", "Pemilihan dua lintasan argumen, perhitungan nilai fungsi pada tiap "
                 "lintasan, dan kesimpulan",
     "Pemilihan dua himpunan pendekatan argumen, perhitungan nilai fungsi pada tiap "
     "himpunan pendekatan, dan kesimpulan"),
    (F46, "N-3", "pertama ambil lintasan x = 1/(2πk)", "pertama ambil himpunan pendekatan x = 1/(2πk)"),
    (F46, "N-3", "kemudian ambil lintasan x = 1/(π/2 + 2πk)",
     "kemudian ambil himpunan pendekatan x = 1/(π/2 + 2πk)"),
    (F46, "N-3", "Contoh pertama memakai lintasan x = 1/(2πk)",
     "Contoh pertama memakai himpunan pendekatan x = 1/(2πk)"),
    (F46, "N-3", "contoh kedua memakai lintasan x = 1/(π/2 + 2πk)",
     "contoh kedua memakai himpunan pendekatan x = 1/(π/2 + 2πk)"),
    (F46, "N-3", "memilih dua lintasan yang memberi nilai sama",
     "memilih dua himpunan pendekatan yang memberi nilai sama"),
    (F46, "N-3", "memakai lintasan yang tidak benar-benar menuju titik",
     "memakai himpunan pendekatan yang tidak benar-benar menuju titik"),
    (F46, "N-3", "menghitung nilai fungsi pada tiap lintasan",
     "menghitung nilai fungsi pada tiap himpunan pendekatan"),
    (F46, "N-3", "lintasan pertama x = 1/(2πk) dengan k bilangan bulat positif; "
                 "lintasan kedua x = 1/(π/2 + 2πk)",
     "himpunan pendekatan pertama x = 1/(2πk) dengan k bilangan bulat positif; himpunan "
     "pendekatan kedua x = 1/(π/2 + 2πk)"),
    (F46, "N-3", "Subbab C di bab ini menolak klaim lewat dua lintasan",
     "Subbab C di bab ini menolak klaim lewat dua himpunan pendekatan"),
    (F46, "N-3", "dan penolakan limit di titik selain asal lewat dua lintasan",
     "dan penolakan limit di titik selain asal lewat dua himpunan pendekatan"),
    (F46, "N-3", "pertama uji di a = 0 dengan lintasan rasional",
     "pertama uji di a = 0 dengan himpunan pendekatan rasional"),
    (F46, "N-3", "kemudian uji lintasan irasional",
     "kemudian uji himpunan pendekatan irasional"),
    (F46, "N-3", "menguji satu lintasan rasional saja",
     "menguji satu himpunan pendekatan rasional saja"),
    (F46, "1.2(g)", "x = 1/(2πk) dengan k bilangan asli", "x = 1/(2πk) dengan k bilangan bulat positif"),
    (F46, "1.2(g)", "k berupa bilangan asli", "k berupa bilangan bulat positif"),
    (F46, "1.2(g)", "untuk k = 0 lalu 1 lalu 2 dengan x = 0,636620 lalu 0,127324 lalu 0,070736",
     "untuk k = 1 lalu 2 lalu 3 dengan x = 0,127324 lalu 0,070736 lalu 0,048971"),
    (F46, "1.1(b)", "Fungsi Dirichlet sederhana adalah fungsi",
     "Fungsi pemisah rasional–irasional adalah fungsi"),
    (F46, "4.5", "keduanya disajikan sebagai tabel nilai",
     "keduanya disajikan sebagai tabel nilai dan notasi ilmiah memakai ·10^"),
    # ---------------- Bab 5
    (F46, "N-4",
     "sedangkan penurunan geometris kedua limit baku tidak dibahas di sini karena tuntas "
     "di: bab limit trigonometri khusus yang didefinisikan pada Bab 7 buku ini",
     "sedangkan nilai baku kedua limit itu dinyatakan di sini dan diturunkan pada Bab 6 "
     "sampai Bab 7 buku ini, sehingga penurunan geometrisnya tidak dibahas di sini karena "
     "tuntas di: bab teorema apit dan batas geometris yang didefinisikan pada Bab 6 buku "
     "ini serta bab limit trigonometri khusus yang didefinisikan pada Bab 7 buku ini",
     "diturunkan pada Bab 6 sampai Bab 7 buku ini"),
    # N-1: penulisan ulang Bab 5 Subbab E, §15 sudah masuk lebih dulu ke tabel acuan
    (F46, "N-1/S-4", "Pecahan dengan dua titik tersingkir,", "Pecahan dengan dua titik terhapus,"),
    (F46, "N-1/S-4",
     "Titik tersingkir adalah titik yang membuat penyebut bernilai nol, dan pembatalan "
     "hanya sah pada titik yang faktornya benar-benar hilang dari penyebut",
     "Titik terhapus adalah titik yang membuat penyebut bernilai nol tetapi faktornya habis "
     "dibatalkan dari pembilang dan penyebut, sehingga fungsi asal tidak terdefinisi di "
     "sana sedangkan bentuk sederhananya terdefinisi, dan pembatalan hanya sah pada titik "
     "yang faktornya benar-benar hilang"),
    (F46, "N-1",
     "p(x) = (x² − 4)/(x² − 5x + 6) dengan penyebut (x − 2)(x − 3); bentuk sederhananya",
     "p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) dengan penyebut (x − 1)(x + 1)(x − 3); "
     "bentuk sederhananya"),
    (F46, "N-1",
     "pertama faktorkan penyebut menjadi (x − 2)(x − 3), lalu batalkan faktor (x − 2) "
     "dengan syarat x ≠ 2 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan domainnya "
     "yaitu p menolak x = 2 dan x = 3 sedangkan q hanya menolak x = 3, selanjutnya "
     "substitusikan x = 2 pada q yang memberi 4/(−1) = −4 dan uji dengan x = 2,01 yang "
     "memberi −4,0505",
     "pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor "
     "(x² − 1) dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian "
     "bandingkan domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya "
     "menolak x = 3, selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan "
     "x = −1 yang memberi 1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 "
     "lalu x = −1,01 yang memberi −0,246883"),
    (F46, "N-1",
     "Contoh pertama memakai p(x) = (x² − 4)/(x² − 5x + 6) yang berlaku untuk x ≠ 2 dan "
     "x ≠ 3 dengan x = 2,01 memberi −4,0505 dan x = 1,99 memberi −3,9505; contoh kedua "
     "memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 dengan x = 2 memberi −4 "
     "sehingga titik x = 2 hilang dari daftar larangan",
     "Contoh pertama memakai p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) yang berlaku untuk "
     "x ≠ −1, x ≠ 1, dan x ≠ 3 dengan x = 1,01 memberi −1,512563 dan x = 0,99 memberi "
     "−1,487562; contoh kedua memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 "
     "dengan x = −1,01 memberi −0,246883 dan x = −0,99 memberi −0,253133 sehingga kedua "
     "titik terhapus itu terisi nilai"),
    (F46, "N-1", "padahal p menolak satu titik tambahan; menghitung p(2) = −4 tanpa",
     "padahal p menolak dua titik tambahan; menghitung p(1) = −1,5 tanpa"),
    (F46, "N-1/S-4", "Subbab A di bab ini menangani satu titik tersingkir,",
     "Subbab A di bab ini menangani satu titik terhapus,"),
    # ---------------- Bab 6
    (F46, "1.2(l)", "Fungsi sasarannya berupa faktor terbatas yang dikalikan faktor menuju nol,",
     "Fungsi sasarannya berupa faktor terbatas yang dikalikan faktor menuju nol dengan "
     "x² ≥ 0 sehingga tanda tidak berbalik,"),
    (F46, "N-2/1.7",
     "Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman yang "
     "membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Buku 02 Bab 17",
     "Faktor peredamnya berupa pangkat satu dari x sehingga dibatasi pada amplitudo menuju "
     "nol, beda dengan kasus amplitudo tidak menuju nol yang disimpulkan pada Bab 12 buku "
     "ini, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas "
     "di sini karena tuntas di: Bab 12 buku ini yang menautkannya ke Buku 02 Bab 17",
     "beda dengan kasus amplitudo tidak menuju nol yang disimpulkan pada Bab 12 buku ini"),
    (F46, "1.2(n)",
     "sin x ≤ x ≤ tan x untuk 0 < x < π/2; setelah dibagi sin x diperoleh "
     "1 ≤ x/sin x ≤ 1/cos x; bentuk setaranya cos x ≤ sin x / x ≤ 1",
     "sin x < x < tan x untuk 0 < x < π/2; setelah dibagi sin x diperoleh "
     "1 < x/sin x < 1/cos x; bentuk setaranya cos x < sin x / x < 1"),
    (F46, "1.2(n)", "sehingga sin x ≤ x ≤ tan x, kemudian bagilah",
     "sehingga sin x < x < tan x, kemudian bagilah"),
    (F46, "1.2(n)", "1 ≤ x/sin x ≤ 1/cos x, selanjutnya balikkan pecahannya",
     "1 < x/sin x < 1/cos x, selanjutnya balikkan pecahannya"),
    (F46, "1.2(n)", "simpulkan cos x ≤ sin x / x ≤ 1 yang pada x = 0,1 memberi "
                    "0,99500417 ≤ 0,99833417 ≤ 1",
     "simpulkan cos x < sin x / x < 1 yang pada x = 0,1 memberi "
     "0,99500417 < 0,99833417 < 1"),
    (F46, "1.2(n)",
     "Contoh pertama memakai rantai sin x ≤ x ≤ tan x yang berlaku untuk 0 < x < π/2 "
     "dengan x = 0,1 memberi 0,09983342 ≤ 0,1 ≤ 0,10033467; contoh kedua memakai rantai "
     "cos x ≤ sin x / x ≤ 1 yang berlaku pada selang sama dengan x = 0,001 memberi "
     "0,99999950 ≤ 0,99999983 ≤ 1",
     "Contoh pertama memakai rantai sin x < x < tan x yang berlaku untuk 0 < x < π/2 "
     "dengan x = 0,1 memberi 0,09983342 < 0,1 < 0,10033467; contoh kedua memakai rantai "
     "cos x < sin x / x < 1 yang berlaku pada selang sama dengan x = 0,001 memberi "
     "0,99999950 < 0,99999983 < 1"),
    (F46, "1.2(n)", "usulan sin x ≤ x diuji pada x = 0,1 dan pada x = −0,1",
     "usulan sin x < x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1"),
    (F46, "1.2(n)", "pertama uji usulan sin x ≤ x pada x = 0,1 yang memberi "
                    "0,09983342 ≤ 0,1 sehingga benar",
     "pertama uji usulan sin x < x untuk x ≠ 0 pada x = 0,1 yang memberi "
     "0,09983342 < 0,1 sehingga benar"),
    (F46, "1.2(n)", "sehingga usulan penjepit sin x ≤ x benar",
     "sehingga usulan penjepit sin x < x benar"),
    # Urutan klausa diubah, BUKAN katanya, agar frasa wajib amar tetap verbatim sekaligus
    # memenuhi amar 3.1 yang menuntut frasa delegasi mendahului rujukan majunya.
    (F46, "3.1",
     "sedangkan nilai baku kedua limit itu dinyatakan di sini dan diturunkan pada Bab 6 "
     "sampai Bab 7 buku ini, sehingga penurunan geometrisnya tidak dibahas di sini karena "
     "tuntas di: bab teorema apit dan batas geometris yang didefinisikan pada Bab 6 buku "
     "ini serta bab limit trigonometri khusus yang didefinisikan pada Bab 7 buku ini",
     "sedangkan penurunan geometris kedua limit baku tidak dibahas di sini karena tuntas "
     "di: bab teorema apit dan batas geometris yang didefinisikan pada Bab 6 buku ini serta "
     "bab limit trigonometri khusus yang didefinisikan pada Bab 7 buku ini, dan nilai baku "
     "keduanya dinyatakan di sini dan diturunkan pada Bab 6 sampai Bab 7 buku ini"),
    (F46, "3.1",
     "sehingga dibatasi pada amplitudo menuju nol, beda dengan kasus amplitudo tidak menuju "
     "nol yang disimpulkan pada Bab 12 buku ini, sedangkan osilasi tanpa peredaman yang "
     "membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Bab 12 buku ini "
     "yang menautkannya ke Buku 02 Bab 17",
     "sehingga dibatasi pada amplitudo menuju nol, sedangkan osilasi tanpa peredaman yang "
     "membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Bab 12 buku ini "
     "yang menautkannya ke Buku 02 Bab 17, beda dengan kasus amplitudo tidak menuju nol "
     "yang disimpulkan pada Bab 12 buku ini"),
]

LARANGAN_SETELAH = [
    ("Dirichlet", (4, 5), "amar 1.1(b)"),
    ("titik tersingkir", (5,), "amar S-4"),
    ("ujung domain", (3,), "amar S-3"),
    ("Delta semu", (2,), "amar S-1"),
    ("terus menurun", (3,), "amar N-5"),
    ("membesar tanpa batas", (3,), "amar N-5"),
    ("lintasan", (4, 5), "amar N-3"),
    ("barisan", (4, 5), "amar N-3"),
    ("n → ∞", (4, 5), "amar N-3"),
    ("tak hingga", (3,), "amar N-5"),
    ("1 ≤ x ≤ 3", (4,), "amar 1.2(f)"),
    ("x = 2,0019 ", (2,), "amar 1.2(d)"),
    ("(x² − 4)/(x² − 5x + 6)", (5,), "amar N-1"),
]

TIDAK_DITERAPKAN = [
    ("3.3", "Amar memerintahkan mengganti `Buku 01 Bab 6` menjadi `Buku 01 Bab 5` pada 6B "
            "untuk topik perbandingan derajat. TIDAK DITERAPKAN. Buktinya dari calc_b1.json: "
            "6B `Keterkaitan` sudah menunjuk `Buku 01 Bab 5` untuk suku, koefisien, dan "
            "derajat polinomial, dan satu-satunya `Buku 01 Bab 6` berada di 5C dengan topik "
            "pola selisih dan jumlah pangkat tinggi. Buku 01 Bab 6 berjudul Faktorisasi "
            "lanjut dan akar kompleks konjugat dengan fokus memuat selisih dan jumlah "
            "pangkat, jadi R3 sudah benar. Menggantinya ke Bab 5 justru merusak rujukan sah, "
            "karena Bab 5 adalah Struktur polinomial, pembagian, dan teorema sisa."),
    ("2.6", "Amar menyatakan 5D menunjuk berkas luar `Trigonometri buku 04 sampai 07`. "
            "LOKASINYA KELIRU. String itu berada di 6C `Asumsi dan batas` untuk delegasi "
            "pembuktian menyeluruh identitas trigonometri, dan amar 3.4 sendiri mengesahkan "
            "bentuk rentang berhuruf kecil itu. 5D tidak memuat string tersebut. Substansi "
            "N-4 tetap diterapkan pada 5D."),
    ("N-2", "Teks verbatim amar tidak memuat frasa `tidak dibahas di sini karena tuntas di:` "
            "yang diwajibkan Q8j pada ambang §2 milik Auditor sendiri, sehingga bila disalin "
            "apa adanya akan gagal Q8j. Substansinya diterapkan utuh, termasuk `tuntas di: "
            "Bab 12 buku ini` dan tautan ke `Buku 02 Bab 17`, dengan frasa Q8j dipertahankan."),
    ("1.3", "Amar memerintahkan perubahan pada `Capaian` dan `Keterkaitan` 1E. `Capaian` "
            "adalah field tingkat bab pada baris indeks yang hilang, jadi tidak dapat "
            "disunting sekarang dan dicatat sebagai tertunda. `Keterkaitan` 1E sudah memuat "
            "tepat dua rujukan sesuai Q8i (satu internal `Subbab D di bab ini` dan satu "
            "keluar `Buku 01 Bab 18`); menambah `Bab 4 buku ini` di sana akan membuatnya "
            "tiga rujukan dan melanggar Q8i pada ambang §2 Auditor sendiri. Karena itu "
            "perubahan ditempatkan di `Kedalaman` dan `Persamaan atau metode`."),
    ("N-1", "Amar menulis Q(0,99) = 2,99/(−4,01). Penyebut yang benar −2,01 karena "
            "0,99 − 3 = −2,01. Nilai akhirnya −1,487562 tetap benar, jadi yang keliru hanya "
            "langkah antaranya. §15 memakai penyebut yang benar."),
    ("1.2(d)", "Amar menulis galat x = 2,00195 sebesar 0,0078003 dan menyebut supremum "
               "2δ = 0,004. Hitung ulang dengan Decimal presisi 40: 2,00195² = 4,0078038025 "
               "sehingga galatnya 0,0078038, dan supremum |x² − 4| pada |x − 2| < δ = 0,002 "
               "mendekati 4δ = 0,008, bukan 2δ = 0,004. Saksi tetap diganti sesuai amar, "
               "dengan angka yang benar."),
    ("3.1", "Dua frasa wajib amar menimbulkan benturan dengan amar 3.1 sendiri bila ditulis "
            "pada urutan aslinya: `diturunkan pada Bab 6 sampai Bab 7 buku ini` (N-4) dan "
            "`yang disimpulkan pada Bab 12 buku ini` (1.7) mendahului frasa delegasi "
            "`tuntas di:`, sehingga rujukan majunya tampak tanpa frasa delegasi. "
            "Diselesaikan dengan MENGUBAH URUTAN KLAUSA, bukan mengubah katanya, sehingga "
            "kedua frasa wajib tetap verbatim dan amar 3.1 tetap terpenuhi."),
    ("1.2(n)", "Penggantian ≤ menjadi < diterapkan pada 6C dan 6D, tempat ketaksamaan "
               "sin x < x memang ketat untuk x ≠ 0. TIDAK diterapkan pada penjepit "
               "−x² ≤ x² sin(1/x) ≤ x² di 6A, 6B, dan 6E, karena sin(1/x) dapat mencapai "
               "tepat ±1 sehingga kesamaan memang mungkin terjadi dan tanda ≤ wajib "
               "dipertahankan. Pasangan cos x ≤ sin x / x ≤ 1 pada 6B juga dibiarkan sebagai "
               "batas yang lebih lemah tetapi sah."),
    ("6.6", "`kekontrasan` tidak ditemukan pada 300 field; istilah itu ada pada teks indeks "
            "yang hilang. Dicatat untuk diterapkan saat indeks diterima: pakai "
            "`kekonvergenan`, jangan `kekontraksian`."),
    ("6.5", "Teks `batas` Bab 5 adalah field tingkat bab pada baris indeks yang hilang, jadi "
            "tidak dapat ditulis sekarang. Dicatat untuk diterapkan saat indeks diterima."),
    ("1.7", "Sisi 12E belum dapat dikerjakan karena Bab 12 belum ditulis dan baris indeksnya "
            "hilang. Sisi 6E sudah diterapkan."),
    ("2.5", "`Batas bab` 10A belum dapat dikerjakan karena Bab 10 belum ditulis."),
    ("6.2", "Enam field perpanjangan `batas` Bab 3/5/10/14/15/16 yang diminta untuk disahkan "
            "tidak dapat dikirim: field itu ikut hilang bersama baris indeks. Hanya Bab 13 "
            "yang teksnya tersedia, yaitu pada §3.2 amar ini."),
    ("6.1", "Pernyataan di kepala spec belum dapat ditulis karena `calc_b3.json` tidak dapat "
            "dibangun sebelum indeks diterima."),
]


def terapkan():
    isi = {p: open(p, encoding="utf-8").read() for p in (F12, F3, F46)}
    asli = dict(isi)
    log, sudah = [], []
    for entri in SUNTINGAN:
        path, amar, lama, baru = entri[:4]
        # Penanda idempotensi WAJIB berbeda dari `baru` bila `baru` memuat `lama`,
        # karena bila tidak, suntingan itu diterapkan lagi setiap kali skrip dijalankan.
        penanda = entri[4] if len(entri) > 4 else baru
        nama = os.path.basename(path)
        if penanda in isi[path]:
            sudah.append(f"  SUDAH   [{amar:<11}] {nama}: {lama[:52]}...")
            continue
        n = isi[path].count(lama)
        if n != 1:
            print(f"GAGAL: teks sasaran muncul {n} kali (harus 1) pada {nama} untuk amar {amar}")
            print(f"       dicari: {lama[:110]}...")
            return 1, None, None
        isi[path] = isi[path].replace(lama, baru, 1)
        log.append(f"  DITERAPKAN [{amar:<11}] {nama}: {lama[:44]}...")
    for path, teks in isi.items():
        if teks != asli[path]:
            open(path, "w", encoding="utf-8").write(teks)
    return 0, log, sudah


def verifikasi():
    import glob
    import importlib.util
    B = {}
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        for nb, sm in m.BRIEF.items():
            for h, f in sm.items():
                B[(nb, h)] = f
    gagal = []
    for kata, babs, amar in LARANGAN_SETELAH:
        for (nb, h), f in sorted(B.items()):
            if nb not in babs:
                continue
            for lab, t in f.items():
                if kata in t:
                    gagal.append(f"  MELANGGAR [{amar}] {nb}{h}[{lab}] masih memuat '{kata}'")
    return gagal, B


def checksum(B):
    n = kar = 0
    per = {}
    panjang = []
    for (nb, h), f in sorted(B.items()):
        for lab, v in f.items():
            n += 1
            kar += len(v)
            panjang.append(len(v))
            per[nb] = per.get(nb, 0) + len(v)
    return n, kar, min(panjang), max(panjang), round(kar / n), int(kar / n), dict(sorted(per.items()))


def main():
    kode, log, sudah = terapkan()
    if kode:
        print("\nTIDAK ADA BERKAS YANG DITULIS.")
        return 1
    print(f"Suntingan diterapkan: {len(log)}")
    for x in log:
        print(x)
    if sudah:
        print(f"\nSudah diterapkan sebelumnya (idempoten): {len(sudah)}")
        for x in sudah:
            print(x)
    gagal, B = verifikasi()
    print(f"\nVerifikasi larangan pasca-suntingan: {len(gagal)} pelanggaran")
    for x in gagal:
        print(x)
    n, kar, mn, mx, bulat, potong, per = checksum(B)
    print("\nChecksum 300 field SESUDAH amar diterapkan (baseline lama sudah tidak berlaku):")
    print(f"  field        = {n}   (sebelumnya 300)")
    print(f"  karakter     = {kar}   (sebelumnya 57157)")
    print(f"  min/maks     = {mn}/{mx}   (sebelumnya 87/444)")
    print(f"  rata-rata    = int({kar}/{n}) = {potong}   (sebelumnya 190)")
    print(f"  per bab      = {per}")
    print(f"  sebelumnya   = {{1: 9586, 2: 9898, 3: 9460, 4: 9737, 5: 9308, 6: 9168}}")
    print(f"\nAmar yang TIDAK diterapkan persis seperti tertulis: {len(TIDAK_DITERAPKAN)}")
    for amar, alasan in TIDAK_DITERAPKAN:
        print(f"\n  [{amar}] {alasan}")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
