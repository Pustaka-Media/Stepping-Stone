# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 1 dan Bab 2.

Struktur: BRIEF[nomor_bab][huruf_subbab][label] = nilai satu baris.
Seluruh angka diambil dari angka_acuan_b03.md tabel 1, 3, dan 11.

RIWAYAT PEMULIHAN: berkas ini aslinya berada di /home/user/kerja_blueprint/ (di luar
repo, Pasal 38.5 lama). Sandbox di-re-clone pada 2026-10-15 dan seluruh direktori
scratch lenyap. Berkas ini ditulis ulang byte-per-byte dari salinan yang telah
diverifikasi lolos cek_sendiri (0 temuan Q8/R1/R3/Q8h) dan validate (0 ERROR selain
"label kosong"), lalu dipindahkan ke dalam repo sesuai aturan baru Operator.
"""

L = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
     "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
     "Kesalahan umum", "Keterkaitan")

BRIEF = {
1: {
"A": {
 "Tujuan": "Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu",
 "Cakupan": "Kemiringan sekan antara dua titik pada kurva, penyederhanaan hasil bagi selisihnya, dan pembacaan kecenderungan nilai saat titik kedua bergeser menuju titik pertama",
 "Kedalaman": "Subbab ini berhenti pada kecenderungan numerik dari tabel kemiringan sekan, sedangkan uji keabsahannya memakai definisi formal yang didefinisikan pada Bab 2 buku ini",
 "Istilah dan definisi": "Garis sekan adalah garis yang memotong kurva di dua titik berbeda, dan kemiringan garis singgung di satu titik adalah nilai yang didekati kemiringan sekan ketika titik kedua bergerak menuju titik pertama tanpa pernah berimpit",
 "Notasi": "m(x) menyatakan kemiringan sekan dari (2; 4) ke (x; x²), h menyatakan selisih x − 2, dan tanda x → 2 dibaca x mendekati 2 serta bukan x sama dengan 2",
 "Persamaan atau metode": "m(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 selama x ≠ 2, lalu substitusikan x = 1,9 yang memberi m = 3,9, kemudian x = 1,99 yang memberi m = 3,99, selanjutnya x = 1,999 yang memberi m = 3,999 sehingga m mendekati 4 = 2 + 2",
 "Asumsi dan batas": "Kurva yang dipakai adalah y = x² dengan domain seluruh bilangan real, sedangkan kemiringan garis singgung sebagai objek turunan tidak dibahas di sini karena tuntas di: Buku 01 Bab 23 pada penyederhanaan hasil bagi beda hingga",
 "Contoh penerapan": "Contoh pertama memakai sekan dari (2; 4) ke (1,9; 3,61) yang memberi kemiringan 3,9 dan berlaku untuk setiap x ≠ 2, sedangkan contoh kedua memakai sekan ke (2,01; 4,0401) yang memberi kemiringan 4,01 lalu ke (2,1; 4,41) yang memberi 4,1",
 "Kesalahan umum": "menyederhanakan (x² − 4)/(x − 2) menjadi x + 2 lalu menyebut kedua fungsi identik padahal domainnya berbeda; membagi dengan x − 2 tanpa menuliskan syarat x ≠ 2; membaca kemiringan sekan tepat di x = 2 sebagai nilai yang terdefinisi",
 "Keterkaitan": "Subbab B di bab ini memisahkan nilai di titik dari nilai di sekitar titik, sedangkan penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di Buku 01 Bab 23",
},
"B": {
 "Tujuan": "Membedakan tiga keadaan yang sering tercampur, yaitu nilai f(a), nilai yang didekati f(x) ketika x menuju a, dan ada tidaknya hubungan wajib antara keduanya",
 "Cakupan": "Evaluasi tepat di titik, evaluasi di titik sekitar dari dua arah, dan kesimpulan bahwa keberadaan limit tidak menuntut fungsi terdefinisi di titik tersebut",
 "Kedalaman": "Pembahasan memakai dua fungsi pembanding yang seluruh angkanya dihitung langsung dari tabel, sedangkan penamaan resmi keadaan ketika nilai di titik berbeda dari nilai sekitar tidak diberikan di subbab ini",
 "Istilah dan definisi": "Nilai di titik adalah f(a), yaitu keluaran fungsi ketika masukannya tepat a, sedangkan nilai di sekitar titik adalah kumpulan keluaran f(x) untuk x yang dekat ke a tetapi x ≠ a",
 "Notasi": "f(a) dipakai untuk nilai di titik, f(x) dengan x → a untuk nilai sekitar, dan g(x) = (x² − 4)/(x − 2) sebagai contoh fungsi yang tidak memiliki g(2)",
 "Persamaan atau metode": "f(x) = 2x + 3 memberi f(1) = 5 dan f(1,04) = 5,08 dengan selisih 0,08, sedangkan g(x) = (x² − 4)/(x − 2) tidak memuat g(2) tetapi g(1,99) = 3,99 dan g(2,01) = 4,01, lalu bandingkan keduanya dan simpulkan nilai sekitar g mendekati 4 = 2 + 2",
 "Asumsi dan batas": "Kedua fungsi pembanding dipakai pada domain alaminya masing-masing, sedangkan cara menentukan domain alami dari penyebut dan akar tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada pemetaan dan domain alami",
 "Contoh penerapan": "Contoh pertama memakai f(x) = 2x + 3 yang berlaku untuk setiap x real dengan f(0,96) = 4,92 dan f(1,04) = 5,08, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,9) = 3,9 dan g(2,1) = 4,1",
 "Kesalahan umum": "menyamakan limit dengan nilai fungsi tanpa memeriksa lebih dulu apakah f(a) benar-benar ada; menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi; memakai nilai dari satu sisi saja lalu menyebutnya nilai sekitar titik",
 "Keterkaitan": "Subbab A di bab ini menyiapkan objek sekan sebagai sumber angkanya, sedangkan perbedaan notasi f(a) dari peubah bebas x dijelaskan di Buku 01 Bab 11",
},
"C": {
 "Tujuan": "Melatih pembacaan kecenderungan nilai fungsi dari tabel angka dua arah dan dari bentuk kurva, lalu menuliskan dugaan limit beserta alasan numerik yang mendukungnya",
 "Cakupan": "Penyusunan tabel nilai dari kiri dan kanan, pemilihan titik uji yang makin rapat, pembacaan kurva di sekitar titik, dan pengenalan dugaan keliru akibat tabel yang terlalu jarang",
 "Kedalaman": "Dugaan dari tabel diperlakukan sebagai dugaan dan bukan kesimpulan akhir, sehingga setiap angka yang muncul diminta untuk ditandai agar dapat diuji ulang pada bagian lain buku ini",
 "Istilah dan definisi": "Tabel dua arah adalah daftar nilai f(x) untuk x yang jaraknya mengecil ke a dari kiri dan dari kanan, sedangkan dugaan limit adalah nilai yang tampak dituju oleh kedua lajur tabel itu",
 "Notasi": "Lajur kiri ditulis x → a⁻ dengan x < a, lajur kanan ditulis x → a⁺ dengan x > a, dan nilai dugaan ditulis L ≈ angka yang terbaca pada tabel",
 "Persamaan atau metode": "pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 memberi 0,99999983 sehingga dugaannya L = 1",
 "Asumsi dan batas": "Seluruh sudut dihitung dalam radian dan bukan derajat, sedangkan pengujian dugaan sketsa kurva memakai nilai uji tidak dibahas di sini karena tuntas di: Buku 01 Bab 20 pada perilaku grafik",
 "Contoh penerapan": "Contoh pertama memakai sin x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,1 memberi 0,99833417 dan x = 0,0001 memberi 1,00000000, sedangkan contoh kedua memakai 1/x yang berlaku untuk x > 0 dengan x = 10 memberi 0,1 dan x = 1000 memberi 0,001",
 "Kesalahan umum": "memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan",
 "Keterkaitan": "Subbab B di bab ini menyediakan pemisahan nilai di titik dan nilai sekitar, sedangkan lukisan kurva dari akar dan perilaku ujungnya dibahas di Buku 01 Bab 20",
},
"D": {
 "Tujuan": "Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan",
 "Cakupan": "Bentuk pecahan dengan faktor sekutu, pembatalan faktor yang menuntut syarat tambahan, dan penulisan ulang fungsi sederhana beserta domain barunya",
 "Kedalaman": "Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini",
 "Istilah dan definisi": "Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut, dan titik yang membuat faktor sekutu bernilai nol adalah titik tempat fungsi asal tidak terdefinisi walaupun bentuk sederhananya terdefinisi",
 "Notasi": "g(x) = (x² − x − 6)/(x − 3) dengan syarat x ≠ 3, bentuk sederhananya ditulis g*(x) = x + 2, dan tanda ≠ dipakai agar syarat domain tetap terlihat",
 "Persamaan atau metode": "faktorkan pembilang menjadi (x − 3)(x + 2), lalu batalkan faktor (x − 3) dengan syarat x ≠ 3, kemudian tulis g*(x) = x + 2, selanjutnya substitusikan x = 2,9 yang memberi 4,9 dan x = 3,1 yang memberi 5,1 sehingga nilai sekitarnya menuju 5 = 3 + 2",
 "Asumsi dan batas": "Fungsi yang dipakai berbentuk pecahan polinomial dengan koefisien konstanta, sedangkan koordinat lubang dan bedanya dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional",
 "Contoh penerapan": "Contoh pertama memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1, sedangkan contoh kedua memakai h(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan h(1,999) = 3,999 dan h(2,001) = 4,001",
 "Kesalahan umum": "membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan bentuk sederhananya sebagai dua objek yang identik",
 "Keterkaitan": "Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7",
},
"E": {
 "Tujuan": "Menguji pemahaman bahwa limit hanya merekam perilaku sekitar titik dengan membandingkan dua fungsi yang berbeda rumus dan berbeda nilai di titik tetapi berbagi limit yang sama",
 "Cakupan": "Dua fungsi pembanding di sekitar x = 2, perhitungan nilai keduanya tepat di titik itu, dan tabel nilai sekitar yang memperlihatkan kesamaan nilai limit dua fungsi",
 "Kedalaman": "Perbandingan dilakukan pada tingkat nilai dan tabel dan bukan pada tingkat pembuktian, sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi limit yang sama",
 "Istilah dan definisi": "Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di titik",
 "Notasi": "f(x) = x + 2 dengan domain seluruh bilangan real, g(x) = (x² − 4)/(x − 2) dengan domain x ≠ 2, dan keduanya dibandingkan di sekitar a = 2",
 "Persamaan atau metode": "pertama hitung f(2) = 4, lalu perhatikan bahwa g(2) tidak ada, kemudian bandingkan nilai sekitarnya yaitu g(1,9) = 3,9 sama dengan f(1,9) = 3,9 dan g(2,1) = 4,1 sama dengan f(2,1) = 4,1, selanjutnya perkirakan kedua fungsi menuju 4 = f(2)",
 "Asumsi dan batas": "Kedua fungsi dibandingkan hanya di sekitar x = 2, sedangkan fungsi sepotong yang nilainya diatur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal",
 "Contoh penerapan": "Contoh pertama memakai f(x) = x + 2 yang berlaku untuk semua x real dengan f(2) = 4 dan f(1,99) = 3,99, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,99) = 3,99 lalu g(2,01) = 4,01",
 "Kesalahan umum": "menyimpulkan dua fungsi identik hanya karena limit keduanya sama di satu titik; memasukkan g(2) ke dalam tabel padahal nilai itu tidak terdefinisi; memakai kesamaan limit sebagai bukti kesamaan nilai di titik",
 "Keterkaitan": "Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18",
},
},
2: {
"A": {
 "Tujuan": "Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut",
 "Cakupan": "Urutan untuk-setiap dan terdapat, peran epsilon sebagai penantang, peran delta sebagai jawaban, dan larangan delta bergantung pada x",
 "Kedalaman": "Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini",
 "Istilah dan definisi": "Epsilon adalah bilangan positif sebarang yang menantang ketelitian, delta adalah bilangan positif jawaban yang menjamin tantangan itu terpenuhi, dan ketaktergantungan berarti satu delta bekerja untuk semua x di lingkungannya",
 "Notasi": "ε > 0 dan δ > 0, kalimatnya dibaca untuk setiap ε > 0 terdapat δ > 0 sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε",
 "Persamaan atau metode": "pertama tulis tantangan ε > 0, lalu nyatakan jawaban δ > 0 sebagai fungsi epsilon, kemudian uji implikasi 0 < |x − a| < δ maka |f(x) − L| < ε untuk f(x) = 2x + 3, selanjutnya periksa bahwa δ = ε/2 tidak memuat x, dan simpulkan urutan kuantornya sah",
 "Asumsi dan batas": "Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 1",
 "Contoh penerapan": "Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02",
 "Kesalahan umum": "memilih δ yang masih memuat x sehingga tidak lagi menjadi satu bilangan tetap; menukar urutan kuantor dengan menetapkan δ lebih dulu sebelum ε datang; menuliskan |x − a| < δ tanpa syarat 0 < |x − a| sehingga titik a sendiri ikut teruji",
 "Keterkaitan": "Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2",
},
"B": {
 "Tujuan": "Mengubah pertidaksamaan bersimbol nilai mutlak menjadi lingkungan berbentuk selang buka di sekitar titik, agar batas delta dapat dibaca langsung sebagai lebar selang",
 "Cakupan": "Bentuk |x − a| < δ sebagai selang buka pada sumbu masukan, bentuk |f(x) − L| < ε sebagai pita pada sumbu nilai, dan penerjemahan dua arah antara simbol dan selang",
 "Kedalaman": "Setiap pertidaksamaan ditulis ulang sebagai selang dengan ujung yang eksplisit, sedangkan penyelesaian pertidaksamaan nilai mutlak bentuk umum tidak diulang karena sudah menjadi bekal prasyarat",
 "Istilah dan definisi": "Lingkungan delta dari a adalah selang buka (a − δ; a + δ) tanpa titik a itu sendiri, dan pita epsilon dari L adalah selang buka (L − ε; L + ε) pada sumbu nilai fungsi",
 "Notasi": "0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε",
 "Persamaan atau metode": "pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)",
 "Asumsi dan batas": "Selang ditulis dengan pemisah titik koma agar tidak bentrok dengan koma desimal, sedangkan bentuk |ax + b| > c beserta penyelesaiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak",
 "Contoh penerapan": "Contoh pertama memakai δ = 0,05 di sekitar a = 1 yang memberi selang (0,95; 1,05) dan berlaku untuk x ≠ 1, sedangkan contoh kedua memakai ε = 0,1 di sekitar L = 5 yang memberi pita (4,9; 5,1) dan berlaku untuk nilai f(x) = 2x + 3 pada selang itu",
 "Kesalahan umum": "menuliskan lingkungan delta sebagai selang tutup sehingga titik a ikut terhitung di dalamnya; lupa mengeluarkan x = a padahal definisi memakai syarat 0 < |x − a|; menggambar pita epsilon pada sumbu masukan dan bukan pada sumbu nilai fungsi",
 "Keterkaitan": "Subbab A di bab ini menetapkan urutan kuantornya, sedangkan konversi sebuah pertidaksamaan ke notasi interval dikerjakan di Buku 01 Bab 1",
},
"C": {
 "Tujuan": "Melatih pencarian delta sebagai fungsi dari epsilon untuk dua keluarga fungsi, yaitu fungsi linear yang langsung terpecahkan dan fungsi kuadratik yang menuntut pembatasan awal",
 "Cakupan": "Fungsi linear dengan delta berbanding lurus pada epsilon, fungsi kuadratik dengan delta berupa minimum dari dua syarat, dan alasan mengapa pembatasan awal diperlukan",
 "Kedalaman": "Delta dinyatakan secara eksplisit lalu diuji numerik pada satu nilai epsilon, sedangkan pencarian delta untuk fungsi tak rasional dan fungsi trigonometri tidak dikerjakan di subbab ini",
 "Istilah dan definisi": "Delta eksplisit adalah rumus δ yang hanya memuat ε beserta konstanta, dan pembatasan awal adalah syarat tambahan seperti δ ≤ 1 yang membuat taksiran koefisien menjadi tetap",
 "Notasi": "f(x) = 2x + 3 dengan a = 1 dan L = 5, g(x) = x² dengan a = 2 dan L = 4, serta δ = min(1; ε/5) yang memakai fungsi minimum dua argumen",
 "Persamaan atau metode": "untuk f(x) = 2x + 3 tulis |f(x) − 5| = |2x − 2| = 2|x − 1|, lalu pilih δ = ε/2 sehingga 2|x − 1| < 2δ = ε; untuk g(x) = x² batasi δ ≤ 1 agar |x + 2| ≤ 5, kemudian |x² − 4| = |x + 2||x − 2| ≤ 5|x − 2|, selanjutnya pilih δ = min(1; ε/5)",
 "Asumsi dan batas": "Fungsi yang diuji memiliki koefisien konstanta pada lingkungan titik, sedangkan pencarian delta untuk fungsi berbentuk akar tidak dibahas di sini karena tuntas di: bab teknik pembuktian limit yang didefinisikan pada Bab 4 buku ini",
 "Contoh penerapan": "Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih 0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361",
 "Kesalahan umum": "memilih δ = ε/5 untuk fungsi kuadratik tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 tidak sah; menghitung δ tanpa pernah menguji ulang implikasinya pada nilai konkret; menulis δ sebagai fungsi dari x padahal justru hal itu dilarang",
 "Keterkaitan": "Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2",
},
"D": {
 "Tujuan": "Menyusun alur pembuktian yang berlaku untuk setiap epsilon sekaligus dan bukan memeriksa beberapa epsilon tertentu saja, sehingga klaim limit memiliki dasar yang umum",
 "Cakupan": "Strategi kerja mundur dari kesimpulan ke syarat, pemilihan delta dalam bentuk rumus, dan penulisan pembuktian sebagai paragraf deduktif yang runtut",
 "Kedalaman": "Pembuktian ditulis lengkap untuk dua fungsi elementer, sedangkan pembuktian yang memerlukan sifat kelengkapan atau supremum tidak dikerjakan di subbab ini",
 "Istilah dan definisi": "Kerja mundur adalah memulai dari target |f(x) − L| < ε lalu mencari syarat pada |x − a| yang menjaminnya, dan bukti umum adalah argumen yang berlaku untuk setiap ε > 0 tanpa pengecualian",
 "Notasi": "Target ditulis |f(x) − L| < ε, syaratnya ditulis 0 < |x − a| < δ, dan pernyataan akhirnya ditulis δ = φ(ε) untuk menegaskan delta sebagai fungsi epsilon",
 "Persamaan atau metode": "pertama tulis target |2x + 3 − 5| < ε, lalu sederhanakan menjadi 2|x − 1| < ε, kemudian bagilah kedua ruas dengan 2 sehingga |x − 1| < ε/2, selanjutnya nyatakan δ = ε/2 = 0,05 saat ε = 0,1, dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan ketat pada |x − 1| yang menahan ketatnya kesimpulan",
 "Asumsi dan batas": "Fungsi yang dibuktikan memiliki taksiran aljabar yang dapat dinyatakan tanpa sifat kelengkapan, sedangkan pemakaian supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: Buku 35 Bab 1 sampai Bab 3",
 "Contoh penerapan": "Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431",
 "Kesalahan umum": "menguji tiga nilai epsilon lalu menyebutnya bukti padahal epsilon bersifat sebarang; menuliskan delta sebelum menuliskan target sehingga alur pembuktiannya terbalik; meninggalkan syarat 0 < |x − a| pada kalimat akhir pembuktian",
 "Keterkaitan": "Subbab C di bab ini menyediakan rumus delta untuk dua keluarga fungsi, sedangkan hasil bagi beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di Buku 01 Bab 23",
},
"E": {
 "Tujuan": "Memperlihatkan bahwa keberhasilan pada satu epsilon tidak membuktikan apa pun, memakai fungsi yang lolos pada epsilon longgar tetapi gagal pada epsilon yang ketat",
 "Cakupan": "Satu kandidat delta yang tampak bekerja, pengujian ulang pada epsilon yang lebih kecil, dan perbaikan delta agar berlaku umum untuk setiap epsilon",
 "Kedalaman": "Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini",
 "Istilah dan definisi": "Delta tak sah adalah pilihan δ yang memenuhi target untuk satu ε tertentu tetapi tidak untuk ε yang lebih kecil, dan kegagalan semacam ini menandakan δ masih dirumuskan secara keliru",
 "Notasi": "Kandidatnya ditulis δ₀ = 0,05, epsilon longgar ditulis ε₁ = 0,1, epsilon ketat ditulis ε₂ = 0,01, dan fungsi ujinya adalah g(x) = x² di a = 2",
 "Persamaan atau metode": "pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya tegaskan jaminannya seragam karena |x² − 4| = |x − 2||x + 2| < δ(4 + δ) sehingga batas atasnya 4δ + δ² = 0,008004 < 0,01 untuk setiap x dengan |x − 2| < δ, dan simpulkan hanya delta yang dirumuskan dari epsilon yang sah",
 "Asumsi dan batas": "Fungsi uji adalah g(x) = x² pada lingkungan a = 2 dengan pembatasan δ ≤ 1, sedangkan kegagalan pada fungsi yang tidak kontinu di titik percabangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada evaluasi tepat di titik percabangan",
 "Contoh penerapan": "Contoh pertama memakai δ₀ = 0,05 pada g(x) = x² di a = 2 dengan ε₁ = 0,1 yang gagal karena x = 2,049 memberi selisih 0,198401 dan berlaku untuk x pada selang [1; 3]; contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu memenuhi untuk setiap x dengan |x − 2| < δ, karena batas seragam 4δ + δ² = 0,008004 < 0,01 tidak tercapai pada selang terbuka sehingga x = 2,00195 dipakai sebagai saksi dekat ujung dengan |x − 2| = 0,00195 yang memberi 4,0078038025 dan selisih 0,0078038, berlaku pada selang yang sama",
 "Kesalahan umum": "menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan fungsi yang diuji padahal yang keliru adalah pilihan deltanya",
 "Keterkaitan": "Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + 2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2",
},
},
}
