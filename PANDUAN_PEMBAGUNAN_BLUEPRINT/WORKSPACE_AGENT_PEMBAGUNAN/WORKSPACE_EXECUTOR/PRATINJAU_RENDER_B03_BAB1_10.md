# Limit dan Kekontinuan

<details>
<summary><strong>Bab 1: Pengertian limit sebagai pendekatan terukur</strong></summary>

**Catatan:** Gagasan limit dimasuki lewat angka dan gambar lebih dulu, yaitu kemiringan sekan, tabel nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik, sebelum notasi epsilon-delta dipakai. Pembaca dapat menuliskan dugaan limit sebuah fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai yang didekati di sekitarnya, dan memperkirakan nilai itu pada titik yang tidak termasuk domain. Definisi epsilon-delta dan urutan kuantor belum dipakai di bab ini.

<details>
<summary><strong>A. Kemiringan sekan sebagai sumber angka gagasan limit</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu
- **Cakupan:** Kemiringan sekan antara dua titik pada kurva, penyederhanaan hasil bagi selisihnya, dan pembacaan kecenderungan nilai saat titik kedua bergeser menuju titik pertama
- **Kedalaman:** Subbab ini berhenti pada kecenderungan numerik dari tabel kemiringan sekan, sedangkan uji keabsahannya memakai definisi formal yang didefinisikan pada Bab 2 buku ini
- **Istilah dan definisi:** Garis sekan adalah garis yang memotong kurva di dua titik berbeda, dan kemiringan garis singgung di satu titik adalah nilai yang didekati kemiringan sekan ketika titik kedua bergerak menuju titik pertama tanpa pernah berimpit
- **Notasi:** m(x) menyatakan kemiringan sekan dari (2; 4) ke (x; x²), h menyatakan selisih x − 2, dan tanda x → 2 dibaca x mendekati 2 serta bukan x sama dengan 2
- **Persamaan atau metode:** m(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 selama x ≠ 2, lalu substitusikan x = 1,9 yang memberi m = 3,9, kemudian x = 1,99 yang memberi m = 3,99, selanjutnya x = 1,999 yang memberi m = 3,999 sehingga m mendekati 4 = 2 + 2
- **Asumsi dan batas:** Kurva yang dipakai adalah y = x² dengan domain seluruh bilangan real, sedangkan kemiringan garis singgung sebagai objek turunan tidak dibahas di sini karena tuntas di: Buku 01 Bab 23 pada penyederhanaan hasil bagi beda hingga
- **Contoh penerapan:** Contoh pertama memakai sekan dari (2; 4) ke (1,9; 3,61) yang memberi kemiringan 3,9 dan berlaku untuk setiap x ≠ 2, sedangkan contoh kedua memakai sekan ke (2,01; 4,0401) yang memberi kemiringan 4,01 lalu ke (2,1; 4,41) yang memberi 4,1
- **Kesalahan umum:** menyederhanakan (x² − 4)/(x − 2) menjadi x + 2 lalu menyebut kedua fungsi identik padahal domainnya berbeda; membagi dengan x − 2 tanpa menuliskan syarat x ≠ 2; membaca kemiringan sekan tepat di x = 2 sebagai nilai yang terdefinisi
- **Keterkaitan:** Subbab B di bab ini memisahkan nilai di titik dari nilai di sekitar titik, sedangkan penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di Buku 01 Bab 23

</details>

<details>
<summary><strong>B. Nilai fungsi di titik dan nilai yang didekati di sekitar titik</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Membedakan tiga keadaan yang sering tercampur, yaitu nilai f(a), nilai yang didekati f(x) ketika x menuju a, dan ada tidaknya hubungan wajib antara keduanya
- **Cakupan:** Evaluasi tepat di titik, evaluasi di titik sekitar dari dua arah, dan kesimpulan bahwa keberadaan limit tidak menuntut fungsi terdefinisi di titik tersebut
- **Kedalaman:** Pembahasan memakai dua fungsi pembanding yang seluruh angkanya dihitung langsung dari tabel, sedangkan penamaan resmi keadaan ketika nilai di titik berbeda dari nilai sekitar tidak diberikan di subbab ini
- **Istilah dan definisi:** Nilai di titik adalah f(a), yaitu keluaran fungsi ketika masukannya tepat a, sedangkan nilai di sekitar titik adalah kumpulan keluaran f(x) untuk x yang dekat ke a tetapi x ≠ a
- **Notasi:** f(a) dipakai untuk nilai di titik, f(x) dengan x → a untuk nilai sekitar, dan g(x) = (x² − 4)/(x − 2) sebagai contoh fungsi yang tidak memiliki g(2)
- **Persamaan atau metode:** f(x) = 2x + 3 memberi f(1) = 5 dan f(1,04) = 5,08 dengan selisih 0,08, sedangkan g(x) = (x² − 4)/(x − 2) tidak memuat g(2) tetapi g(1,99) = 3,99 dan g(2,01) = 4,01, lalu bandingkan keduanya dan simpulkan nilai sekitar g mendekati 4 = 2 + 2
- **Asumsi dan batas:** Kedua fungsi pembanding dipakai pada domain alaminya masing-masing, sedangkan cara menentukan domain alami dari penyebut dan akar tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada pemetaan dan domain alami
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 yang berlaku untuk setiap x real dengan f(0,96) = 4,92 dan f(1,04) = 5,08, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,9) = 3,9 dan g(2,1) = 4,1
- **Kesalahan umum:** menyamakan limit dengan nilai fungsi tanpa memeriksa lebih dulu apakah f(a) benar-benar ada; menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi; memakai nilai dari satu sisi saja lalu menyebutnya nilai sekitar titik
- **Keterkaitan:** Subbab A di bab ini menyiapkan objek sekan sebagai sumber angkanya, sedangkan perbedaan notasi f(a) dari peubah bebas x dijelaskan di Buku 01 Bab 11

</details>

<details>
<summary><strong>C. Dugaan limit dari tabel dua arah dan dari bacaan kurva</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Melatih pembacaan kecenderungan nilai fungsi dari tabel angka dua arah dan dari bentuk kurva, lalu menuliskan dugaan limit beserta alasan numerik yang mendukungnya
- **Cakupan:** Penyusunan tabel nilai dari kiri dan kanan, pemilihan titik uji yang makin rapat, pembacaan kurva di sekitar titik, dan pengenalan dugaan keliru akibat tabel yang terlalu jarang
- **Kedalaman:** Dugaan dari tabel diperlakukan sebagai dugaan dan bukan kesimpulan akhir, sehingga setiap angka yang muncul diminta untuk ditandai agar dapat diuji ulang pada bagian lain buku ini
- **Istilah dan definisi:** Tabel dua arah adalah daftar nilai f(x) untuk x yang jaraknya mengecil ke a dari kiri dan dari kanan, sedangkan dugaan limit adalah nilai yang tampak dituju oleh kedua lajur tabel itu
- **Notasi:** Lajur kiri ditulis x → a⁻ dengan x < a, lajur kanan ditulis x → a⁺ dengan x > a, dan nilai dugaan ditulis L ≈ angka yang terbaca pada tabel
- **Persamaan atau metode:** pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 memberi 0,99999983 sehingga dugaannya L = 1
- **Asumsi dan batas:** Seluruh sudut dihitung dalam radian dan bukan derajat, sedangkan pengujian dugaan sketsa kurva memakai nilai uji tidak dibahas di sini karena tuntas di: Buku 01 Bab 20 pada perilaku grafik
- **Contoh penerapan:** Contoh pertama memakai sin x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,1 memberi 0,99833417 dan x = 0,0001 memberi 1,00000000, sedangkan contoh kedua memakai 1/x yang berlaku untuk x > 0 dengan x = 10 memberi 0,1 dan x = 1000 memberi 0,001
- **Kesalahan umum:** memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan
- **Keterkaitan:** Subbab B di bab ini menyediakan pemisahan nilai di titik dan nilai sekitar, sedangkan lukisan kurva dari akar dan perilaku ujungnya dibahas di Buku 01 Bab 20

</details>

<details>
<summary><strong>D. Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan
- **Cakupan:** Bentuk pecahan dengan faktor sekutu, pembatalan faktor yang menuntut syarat tambahan, dan penulisan ulang fungsi sederhana beserta domain barunya
- **Kedalaman:** Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini
- **Istilah dan definisi:** Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut, dan titik yang membuat faktor sekutu bernilai nol adalah titik tempat fungsi asal tidak terdefinisi walaupun bentuk sederhananya terdefinisi
- **Notasi:** g(x) = (x² − x − 6)/(x − 3) dengan syarat x ≠ 3, bentuk sederhananya ditulis g*(x) = x + 2, dan tanda ≠ dipakai agar syarat domain tetap terlihat
- **Persamaan atau metode:** faktorkan pembilang menjadi (x − 3)(x + 2), lalu batalkan faktor (x − 3) dengan syarat x ≠ 3, kemudian tulis g*(x) = x + 2, selanjutnya substitusikan x = 2,9 yang memberi 4,9 dan x = 3,1 yang memberi 5,1 sehingga nilai sekitarnya menuju 5 = 3 + 2
- **Asumsi dan batas:** Fungsi yang dipakai berbentuk pecahan polinomial dengan koefisien konstanta, sedangkan koordinat lubang dan bedanya dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional
- **Contoh penerapan:** Contoh pertama memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1, sedangkan contoh kedua memakai h(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan h(1,999) = 3,999 dan h(2,001) = 4,001
- **Kesalahan umum:** membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan bentuk sederhananya sebagai dua objek yang identik
- **Keterkaitan:** Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7

</details>

<details>
<summary><strong>E. Kasus batas: dua fungsi berbeda rumus dengan limit yang sama</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menguji pemahaman bahwa limit hanya merekam perilaku sekitar titik dengan membandingkan dua fungsi yang berbeda rumus dan berbeda nilai di titik tetapi berbagi limit yang sama
- **Cakupan:** Dua fungsi pembanding di sekitar x = 2, perhitungan nilai keduanya tepat di titik itu, dan tabel nilai sekitar yang memperlihatkan kesamaan nilai limit dua fungsi
- **Kedalaman:** Perbandingan dilakukan pada tingkat nilai dan tabel dan bukan pada tingkat pembuktian, sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi limit yang sama
- **Istilah dan definisi:** Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di titik
- **Notasi:** f(x) = x + 2 dengan domain seluruh bilangan real, g(x) = (x² − 4)/(x − 2) dengan domain x ≠ 2, dan keduanya dibandingkan di sekitar a = 2
- **Persamaan atau metode:** pertama hitung f(2) = 4, lalu perhatikan bahwa g(2) tidak ada, kemudian bandingkan nilai sekitarnya yaitu g(1,9) = 3,9 sama dengan f(1,9) = 3,9 dan g(2,1) = 4,1 sama dengan f(2,1) = 4,1, selanjutnya perkirakan kedua fungsi menuju 4 = f(2)
- **Asumsi dan batas:** Kedua fungsi dibandingkan hanya di sekitar x = 2, sedangkan fungsi sepotong yang nilainya diatur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal
- **Contoh penerapan:** Contoh pertama memakai f(x) = x + 2 yang berlaku untuk semua x real dengan f(2) = 4 dan f(1,99) = 3,99, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,99) = 3,99 lalu g(2,01) = 4,01
- **Kesalahan umum:** menyimpulkan dua fungsi identik hanya karena limit keduanya sama di satu titik; memasukkan g(2) ke dalam tabel padahal nilai itu tidak terdefinisi; memakai kesamaan limit sebagai bukti kesamaan nilai di titik
- **Keterkaitan:** Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18

</details>

</details>

<details>
<summary><strong>Bab 2: Definisi epsilon-delta dan urutan kuantornya</strong></summary>

**Catatan:** Kalimat limit formal dibaca sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan. Pembaca mampu menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap epsilon sekaligus. Konstruksi bilangan real dan sifat kelengkapannya tidak diulang di sini.

<details>
<summary><strong>A. Urutan kuantor dan larangan delta bergantung pada x</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut
- **Cakupan:** Urutan untuk-setiap dan terdapat, peran epsilon sebagai penantang, peran delta sebagai jawaban, dan larangan delta bergantung pada x
- **Kedalaman:** Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini
- **Istilah dan definisi:** Epsilon adalah bilangan positif sebarang yang menantang ketelitian, delta adalah bilangan positif jawaban yang menjamin tantangan itu terpenuhi, dan ketaktergantungan berarti satu delta bekerja untuk semua x di lingkungannya
- **Notasi:** ε > 0 dan δ > 0, kalimatnya dibaca untuk setiap ε > 0 terdapat δ > 0 sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε
- **Persamaan atau metode:** pertama tulis tantangan ε > 0, lalu nyatakan jawaban δ > 0 sebagai fungsi epsilon, kemudian uji implikasi 0 < |x − a| < δ maka |f(x) − L| < ε untuk f(x) = 2x + 3, selanjutnya periksa bahwa δ = ε/2 tidak memuat x, dan simpulkan urutan kuantornya sah
- **Asumsi dan batas:** Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02
- **Kesalahan umum:** memilih δ yang masih memuat x sehingga tidak lagi menjadi satu bilangan tetap; menukar urutan kuantor dengan menetapkan δ lebih dulu sebelum ε datang; menuliskan |x − a| < δ tanpa syarat 0 < |x − a| sehingga titik a sendiri ikut teruji
- **Keterkaitan:** Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Mengubah pertidaksamaan bersimbol nilai mutlak menjadi lingkungan berbentuk selang buka di sekitar titik, agar batas delta dapat dibaca langsung sebagai lebar selang
- **Cakupan:** Bentuk |x − a| < δ sebagai selang buka pada sumbu masukan, bentuk |f(x) − L| < ε sebagai pita pada sumbu nilai, dan penerjemahan dua arah antara simbol dan selang
- **Kedalaman:** Setiap pertidaksamaan ditulis ulang sebagai selang dengan ujung yang eksplisit, sedangkan penyelesaian pertidaksamaan nilai mutlak bentuk umum tidak diulang karena sudah menjadi bekal prasyarat
- **Istilah dan definisi:** Lingkungan delta dari a adalah selang buka (a − δ; a + δ) tanpa titik a itu sendiri, dan pita epsilon dari L adalah selang buka (L − ε; L + ε) pada sumbu nilai fungsi
- **Notasi:** 0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε
- **Persamaan atau metode:** pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)
- **Asumsi dan batas:** Selang ditulis dengan pemisah titik koma agar tidak bentrok dengan koma desimal, sedangkan bentuk |ax + b| > c beserta penyelesaiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak
- **Contoh penerapan:** Contoh pertama memakai δ = 0,05 di sekitar a = 1 yang memberi selang (0,95; 1,05) dan berlaku untuk x ≠ 1, sedangkan contoh kedua memakai ε = 0,1 di sekitar L = 5 yang memberi pita (4,9; 5,1) dan berlaku untuk nilai f(x) = 2x + 3 pada selang itu
- **Kesalahan umum:** menuliskan lingkungan delta sebagai selang tutup sehingga titik a ikut terhitung di dalamnya; lupa mengeluarkan x = a padahal definisi memakai syarat 0 < |x − a|; menggambar pita epsilon pada sumbu masukan dan bukan pada sumbu nilai fungsi
- **Keterkaitan:** Subbab A di bab ini menetapkan urutan kuantornya, sedangkan konversi sebuah pertidaksamaan ke notasi interval dikerjakan di Buku 01 Bab 1

</details>

<details>
<summary><strong>C. Delta sebagai fungsi epsilon pada dua keluarga fungsi</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Melatih pencarian delta sebagai fungsi dari epsilon untuk dua keluarga fungsi, yaitu fungsi linear yang langsung terpecahkan dan fungsi kuadratik yang menuntut pembatasan awal
- **Cakupan:** Fungsi linear dengan delta berbanding lurus pada epsilon, fungsi kuadratik dengan delta berupa minimum dari dua syarat, dan alasan mengapa pembatasan awal diperlukan
- **Kedalaman:** Delta dinyatakan secara eksplisit lalu diuji numerik pada satu nilai epsilon, sedangkan pencarian delta untuk fungsi tak rasional dan fungsi trigonometri tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Delta eksplisit adalah rumus δ yang hanya memuat ε beserta konstanta, dan pembatasan awal adalah syarat tambahan seperti δ ≤ 1 yang membuat taksiran koefisien menjadi tetap
- **Notasi:** f(x) = 2x + 3 dengan a = 1 dan L = 5, g(x) = x² dengan a = 2 dan L = 4, serta δ = min(1; ε/5) yang memakai fungsi minimum dua argumen
- **Persamaan atau metode:** untuk f(x) = 2x + 3 tulis |f(x) − 5| = |2x − 2| = 2|x − 1|, lalu pilih δ = ε/2 sehingga 2|x − 1| < 2δ = ε; untuk g(x) = x² batasi δ ≤ 1 agar |x + 2| ≤ 5, kemudian |x² − 4| = |x + 2||x − 2| ≤ 5|x − 2|, selanjutnya pilih δ = min(1; ε/5)
- **Asumsi dan batas:** Fungsi yang diuji memiliki koefisien konstanta pada lingkungan titik, sedangkan pencarian delta untuk fungsi berbentuk akar tidak dibahas di sini karena tuntas di: bab teknik pembuktian limit yang didefinisikan pada Bab 4 buku ini
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih 0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361
- **Kesalahan umum:** memilih δ = ε/5 untuk fungsi kuadratik tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 tidak sah; menghitung δ tanpa pernah menguji ulang implikasinya pada nilai konkret; menulis δ sebagai fungsi dari x padahal justru hal itu dilarang
- **Keterkaitan:** Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2

</details>

<details>
<summary><strong>D. Menyusun bukti yang berlaku untuk setiap epsilon</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menyusun alur pembuktian yang berlaku untuk setiap epsilon sekaligus dan bukan memeriksa beberapa epsilon tertentu saja, sehingga klaim limit memiliki dasar yang umum
- **Cakupan:** Strategi kerja mundur dari kesimpulan ke syarat, pemilihan delta dalam bentuk rumus, dan penulisan pembuktian sebagai paragraf deduktif yang runtut
- **Kedalaman:** Pembuktian ditulis lengkap untuk dua fungsi elementer, sedangkan pembuktian yang memerlukan sifat kelengkapan atau supremum tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Kerja mundur adalah memulai dari target |f(x) − L| < ε lalu mencari syarat pada |x − a| yang menjaminnya, dan bukti umum adalah argumen yang berlaku untuk setiap ε > 0 tanpa pengecualian
- **Notasi:** Target ditulis |f(x) − L| < ε, syaratnya ditulis 0 < |x − a| < δ, dan pernyataan akhirnya ditulis δ = φ(ε) untuk menegaskan delta sebagai fungsi epsilon
- **Persamaan atau metode:** pertama tulis target |2x + 3 − 5| < ε, lalu sederhanakan menjadi 2|x − 1| < ε, kemudian bagilah kedua ruas dengan 2 sehingga |x − 1| < ε/2, selanjutnya nyatakan δ = ε/2 = 0,05 saat ε = 0,1, dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan ketat pada |x − 1| yang menahan ketatnya kesimpulan
- **Asumsi dan batas:** Fungsi yang dibuktikan memiliki taksiran aljabar yang dapat dinyatakan tanpa sifat kelengkapan, sedangkan pemakaian supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: Buku 35 Bab 1 sampai Bab 3
- **Contoh penerapan:** Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431
- **Kesalahan umum:** menguji tiga nilai epsilon lalu menyebutnya bukti padahal epsilon bersifat sebarang; menuliskan delta sebelum menuliskan target sehingga alur pembuktiannya terbalik; meninggalkan syarat 0 < |x − a| pada kalimat akhir pembuktian
- **Keterkaitan:** Subbab C di bab ini menyediakan rumus delta untuk dua keluarga fungsi, sedangkan hasil bagi beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di Buku 01 Bab 23

</details>

<details>
<summary><strong>E. Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memperlihatkan bahwa keberhasilan pada satu epsilon tidak membuktikan apa pun, memakai fungsi yang lolos pada epsilon longgar tetapi gagal pada epsilon yang ketat
- **Cakupan:** Satu kandidat delta yang tampak bekerja, pengujian ulang pada epsilon yang lebih kecil, dan perbaikan delta agar berlaku umum untuk setiap epsilon
- **Kedalaman:** Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini
- **Istilah dan definisi:** Delta tak sah adalah pilihan δ yang memenuhi target untuk satu ε tertentu tetapi tidak untuk ε yang lebih kecil, dan kegagalan semacam ini menandakan δ masih dirumuskan secara keliru
- **Notasi:** Kandidatnya ditulis δ₀ = 0,05, epsilon longgar ditulis ε₁ = 0,1, epsilon ketat ditulis ε₂ = 0,01, dan fungsi ujinya adalah g(x) = x² di a = 2
- **Persamaan atau metode:** pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya simpulkan hanya delta yang dirumuskan dari epsilon yang sah
- **Asumsi dan batas:** Fungsi uji adalah g(x) = x² pada lingkungan a = 2 dengan pembatasan δ ≤ 1, sedangkan kegagalan pada fungsi yang tidak kontinu di titik percabangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada evaluasi tepat di titik percabangan
- **Contoh penerapan:** Contoh pertama memakai δ₀ = 0,05 pada g(x) = x² di a = 2 dengan ε₁ = 0,1 yang gagal karena x = 2,049 memberi selisih 0,198401 dan berlaku untuk x pada selang [1; 3]; contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu memenuhi untuk setiap x dengan |x − 2| < δ, karena x = 2,00195 memberi 4,0078038025 dengan selisih 0,0078038 dan berlaku pada selang yang sama
- **Kesalahan umum:** menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan fungsi yang diuji padahal yang keliru adalah pilihan deltanya
- **Keterkaitan:** Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + 2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2

</details>

</details>

<details>
<summary><strong>Bab 3: Limit satu sisi dan syarat keterbatasan limit</strong></summary>

**Catatan:** Pendekatan ke sebuah titik dibelah menjadi wilayah kiri dan wilayah kanan pada selang buka yang tidak memuat titik itu sendiri, lalu syarat bahwa kedua sisi harus tersedia dan bernilai sama ditetapkan sebagai penentu keberadaan limit. Pembaca dapat menuliskan limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah. Titik ujung diperlakukan sebagai batas wilayah dan bukan sebagai kasus khusus limit.

<details>
<summary><strong>A. Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menegaskan bahwa pendekatan ke satu titik berlangsung di dalam selang buka yang tidak memuat titik itu sendiri, terpisah menjadi wilayah kiri dan wilayah kanan
- **Cakupan:** Penulisan selang buka kiri dan kanan dari sebuah delta, penggabungan keduanya sebagai lingkungan titik yang berlubang, dan pembacaan domain fungsi pada tiap wilayah
- **Kedalaman:** Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab ini
- **Istilah dan definisi:** Selang buka kiri dari a adalah himpunan x dengan a − δ < x < a, selang buka kanannya adalah himpunan x dengan a < x < a + δ, dan gabungan keduanya disebut lingkungan berlubang dari a
- **Notasi:** (a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa titik a untuk lingkungan berlubangnya
- **Persamaan atau metode:** pertama tetapkan a = 2 dan δ = 0,1, lalu tulis selang kiri (1,9; 2) dan selang kanan (2; 2,1), kemudian perkecil δ menjadi 0,05 sehingga selangnya menyempit menjadi (1,95; 2) dan (2; 2,05), selanjutnya uji bahwa titik a = 2 sendiri tidak pernah termuat
- **Asumsi dan batas:** Selang memakai pemisah titik koma agar koma desimal tetap terbaca, sedangkan penyelesaian bentuk |ax + b| < c tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak
- **Contoh penerapan:** Contoh pertama memakai a = 2 dengan δ = 0,1 yang berlaku untuk setiap x pada (1,9; 2) dan (2; 2,1), sedangkan contoh kedua memakai a = 2 dengan δ = 0,05 yang berlaku untuk x pada (1,95; 2) dan (2; 2,05) sehingga lebar totalnya menyusut dari 0,2 menjadi 0,1
- **Kesalahan umum:** menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan
- **Keterkaitan:** Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda untuk menentukan wilayah positif dan negatif dikerjakan di Buku 01 Bab 3

</details>

<details>
<summary><strong>B. Definisi limit kiri dan limit kanan beserta notasinya</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memberikan definisi limit kiri dan limit kanan sebagai pembatasan definisi epsilon-delta pada satu wilayah saja, beserta notasi superskrip yang membedakannya
- **Cakupan:** Bentuk x → a⁻ dan x → a⁺, syarat delta yang hanya berlaku pada satu sisi, serta contoh fungsi yang kedua sisinya ada tetapi berbeda nilainya
- **Kedalaman:** Definisi dituliskan lengkap dengan kuantornya lalu dipakai pada fungsi lantai, sedangkan pembuktian sifat aljabar limit satu sisi tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a
- **Notasi:** lim x → a⁻ f(x) = L⁻ untuk limit kiri dan lim x → a⁺ f(x) = L⁺ untuk limit kanan, dengan fungsi lantai ditulis ⌊x⌋
- **Persamaan atau metode:** untuk ⌊x⌋ di a = 1 tulis pendekatan kiri x = 0,99 yang memberi ⌊0,99⌋ = 0, lalu pendekatan kanan x = 1,01 yang memberi ⌊1,01⌋ = 1, kemudian nyatakan L⁻ = 0 dan L⁺ = 1, selanjutnya simpulkan kedua limit satu sisinya ada walaupun nilainya berbeda
- **Asumsi dan batas:** Fungsi yang diuji terdefinisi pada kedua sisi titik kecuali dinyatakan lain, sedangkan lukisan grafiknya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada fungsi lantai dan fungsi atap beserta grafiknya
- **Contoh penerapan:** Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = 0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100
- **Kesalahan umum:** menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu
- **Keterkaitan:** Bab 2 buku ini memberikan definisi dua sisinya, sedangkan cara membaca syarat wilayah pada sebuah fungsi bertingkat dijelaskan di Buku 01 Bab 18

</details>

<details>
<summary><strong>C. Syarat kesamaan dua sisi bagi keberadaan limit</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menetapkan bahwa limit dua sisi ada tepat ketika limit kiri dan limit kanan keduanya ada dan bernilai sama, lalu memakai syarat itu untuk menolak sebuah klaim limit
- **Cakupan:** Pernyataan syarat kesamaan dua sisi, penolakan limit ketika kedua sisi berbeda, dan penolakan limit ketika salah satu sisi tidak tersedia sama sekali
- **Kedalaman:** Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi jenis keterputusan yang muncul tidak diberikan di subbab ini
- **Istilah dan definisi:** Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada sebagai bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, dan kegagalan syarat ini merupakan alasan sah untuk menyatakan limit tidak ada tanpa perlu mencari delta lagi
- **Notasi:** L⁻ = lim x → a⁻ f(x) dan L⁺ = lim x → a⁺ f(x), dengan pernyataan akhir ditulis limit ada bila L⁻ = L⁺ serta tidak ada bila L⁻ ≠ L⁺
- **Persamaan atau metode:** pertama hitung L⁻ dan L⁺ secara terpisah, lalu bandingkan keduanya, kemudian simpulkan; untuk ⌊x⌋ di a = 1 diperoleh L⁻ = 0 dan L⁺ = 1 sehingga L⁻ ≠ L⁺, sedangkan untuk 1/x di a = 0 dari kanan nilainya melampaui setiap batas yang kita tetapkan dan dari kiri nilainya berada di bawah setiap batas yang kita tetapkan sehingga kedua sisinya tidak menuju bilangan yang sama
- **Asumsi dan batas:** Fungsi penguji terdefinisi pada kedua sisi titik kecuali di titik itu sendiri, sedangkan penamaan jenis keterputusannya tidak dibahas di sini karena tuntas di: bab klasifikasi diskontinuitas yang didefinisikan pada Bab 9 buku ini
- **Contoh penerapan:** Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan L⁻ = 0 dan L⁺ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi 10 dan x = −0,1 memberi −10 sehingga kedua contoh menolak keberadaan limit dua sisi
- **Kesalahan umum:** menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi padahal kedua sisinya bisa saja sama; memeriksa satu sisi lalu langsung menyimpulkan limit dua sisi; menuliskan L⁻ = L⁺ tanpa pernah menghitung keduanya secara terpisah
- **Keterkaitan:** Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20

</details>

<details>
<summary><strong>D. Titik ujung domain yang hanya memiliki satu arah pendekatan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menangani titik yang hanya dapat didekati dari satu arah karena domain alami fungsi berhenti di sana, sehingga hanya satu limit satu sisi yang bermakna di titik itu
- **Cakupan:** Domain alami dari akar dan logaritma, pendekatan dari arah yang tersedia, dan penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada
- **Kedalaman:** Dua fungsi titik batas domain dikerjakan dengan tabel numerik, sedangkan cara sistematis menentukan domain alami dari sebuah rumus tidak diulang di subbab ini
- **Istilah dan definisi:** Titik batas domain adalah tepi wilayah terdefinisi sebuah fungsi yang hanya dapat didekati dari satu arah, dan limit di titik batas domain adalah limit satu sisi pada arah yang tersedia itu
- **Notasi:** akar x dengan domain x ≥ 0 didekati lewat x → 0⁺, dan ln x dengan domain x > 0 juga didekati lewat x → 0⁺
- **Persamaan atau metode:** pertama tulis domainnya, lalu susun tabel dari arah yang tersedia, kemudian hitung nilainya; untuk akar x berlaku x = 0,01 memberi 0,1 dan x = 0,0001 memberi 0,01 serta x = 0,000001 memberi 0,001 sehingga limitnya 0, sedangkan untuk ln x berlaku x = 0,1 memberi −2,3026 dan x = 0,001 memberi −6,9078 sehingga nilainya berada di bawah setiap batas yang kita tetapkan
- **Asumsi dan batas:** Fungsi yang dipakai adalah akar kuadrat dan logaritma natural dengan koefisien satuan, sedangkan penentuan domain alami dari penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada domain alami dari penyebut, akar, dan logaritma
- **Contoh penerapan:** Contoh pertama memakai akar x yang berlaku untuk x ≥ 0 dengan x = 0,01 memberi 0,1 dan x = 0,000001 memberi 0,001, sedangkan contoh kedua memakai ln x yang berlaku untuk x > 0 dengan x = 0,01 memberi −4,6052 dan x = 0,001 memberi −6,9078
- **Kesalahan umum:** menuntut limit kiri dari akar x di x = 0 padahal domainnya tidak memuat bilangan negatif; menulis limit ln x di x = 0 sebagai bilangan berhingga padahal nilainya berada di bawah setiap batas yang kita tetapkan; menyamakan titik batas domain dengan titik tempat fungsi tidak terdefinisi
- **Keterkaitan:** Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17

</details>

<details>
<summary><strong>E. Kasus batas: dua aturan yang bertemu di titik percabangan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menerapkan syarat dua sisi pada fungsi yang aturannya berganti tepat di titik percabangan, sehingga pembaca terbiasa memisahkan wilayah sebelum memutuskan limitnya
- **Cakupan:** Satu fungsi sepotong dua aturan, perhitungan limit kiri dan kanan dari aturan yang benar, serta perbandingan keduanya dengan nilai fungsi di titik percabangan
- **Kedalaman:** Seluruh nilai dihitung eksplisit dari kedua aturannya, sedangkan penggolongan keterputusan yang muncul dari selisih kedua sisi tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Titik percabangan adalah titik tempat aturan sebuah fungsi berganti, dan nilai fungsi di titik itu ditentukan oleh aturan yang secara eksplisit memuat titik tersebut
- **Notasi:** f(x) = x + 1 untuk x < 2, f(2) = 4, dan f(x) = 2x untuk x > 2, dengan titik percabangannya a = 2
- **Persamaan atau metode:** pertama ambil aturan kiri f(x) = x + 1 sehingga L⁻ = 2 + 1 = 3, lalu ambil aturan kanan f(x) = 2x sehingga L⁺ = 2 · 2 = 4, kemudian bandingkan dengan f(2) = 4, selanjutnya simpulkan L⁻ ≠ L⁺ sehingga limit dua sisi di a = 2 tidak ada walaupun f(2) terdefinisi
- **Asumsi dan batas:** Kedua aturannya berupa fungsi linear dengan koefisien konstanta, sedangkan cara membaca notasi kurung kurawal tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal
- **Contoh penerapan:** Contoh pertama memakai sisi kiri f(x) = x + 1 yang berlaku untuk x < 2 dengan f(1,9) = 2,9 dan f(1,99) = 2,99, sedangkan contoh kedua memakai sisi kanan f(x) = 2x yang berlaku untuk x > 2 dengan f(2,01) = 4,02 dan f(2,1) = 4,2
- **Kesalahan umum:** memakai aturan x > 2 untuk menghitung limit kiri sehingga hasilnya keliru; menganggap f(2) = 4 otomatis menjadi nilai limit hanya karena fungsinya terdefinisi di sana; melupakan bahwa aturan di titik percabangan berdiri sendiri dan bukan kelanjutan salah satu sisi
- **Keterkaitan:** Subbab C di bab ini menyediakan syarat keputusannya, sedangkan syarat keabsahan pemisahan cabang sebuah kurva dijelaskan di Buku 01 Bab 12

</details>

</details>

<details>
<summary><strong>Bab 4: Teknik pembuktian limit dan penolakannya</strong></summary>

**Catatan:** Satu klaim limit dikerjakan dari dua arah, yaitu menyusun bukti epsilon-delta dengan penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang menghasilkan nilai berbeda. Pembaca mampu membatasi delta lebih dulu agar faktor pengali terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, serta merumuskan penolakan limit tanpa bergantung pada tabel yang terlalu jarang. Fungsi dua peubah dan perambatan galat pembulatan tidak dibahas di bab ini.

<details>
<summary><strong>A. Klaim yang didukung tabel dan kewajiban pembuktian dua arah</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menegaskan bahwa sebuah klaim limit baru sah bila dibuktikan dari definisi dan bukan hanya didukung tabel, sehingga kewajiban berjalan dua arah antara dugaan dan bukti
- **Cakupan:** Struktur bukti dari definisi, kewajiban menunjukkan delta untuk epsilon sebarang, dan perbedaan antara dukungan numerik dengan pembuktian yang sah
- **Kedalaman:** Dua bukti lengkap ditulis untuk fungsi linear dan fungsi kuadratik, sedangkan keabsahan logis definisi yang bersandar pada kelengkapan bilangan real tidak diturunkan di subbab ini
- **Istilah dan definisi:** Bukti dari definisi adalah argumen yang memulai dari epsilon sebarang lalu menghasilkan delta yang menjamin implikasi jarak, sedangkan dukungan numerik hanyalah pemeriksa yang tidak menggantikan argumen itu
- **Notasi:** klaimnya ditulis lim x → a f(x) = L; buktinya dimulai dengan ambil ε > 0 lalu diakhiri dengan δ = φ(ε) sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε
- **Persamaan atau metode:** pertama ambil ε > 0, lalu untuk f(x) = 2x + 3 di a = 1 tulis |f(x) − 5| = 2|x − 1| dan pilih δ = ε/2, kemudian untuk g(x) = x² di a = 2 batasi δ ≤ 1 sehingga |x + 2| ≤ 5 dan pilih δ = min(1; ε/5), selanjutnya uji keduanya pada ε = 0,1 dan simpulkan buktinya selesai
- **Asumsi dan batas:** Fungsi yang dibuktikan elementer dengan koefisien konstanta, sedangkan keabsahan logis definisi epsilon-delta tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama membuktikan limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk semua x real dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05 dan x = 1,04 menghasilkan selisih 0,08; contoh kedua membuktikan limit g(x) = x² menuju 4 di a = 2 yang berlaku untuk x pada selang [1; 3] dengan δ = 0,02 sehingga x = 2,019 menghasilkan selisih 0,076361
- **Kesalahan umum:** menyebut tabel numerik sebagai bukti padahal tabel hanya memeriksa beberapa epsilon; menuliskan delta sebelum mengambil epsilon sehingga urutan kuantornya terbalik; mengklaim sebuah limit tanpa pernah menyatakan delta secara eksplisit
- **Keterkaitan:** Bab 2 buku ini menyediakan rumus delta untuk kedua fungsi itu, sedangkan tafsir pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Penaksiran berjenjang dengan pembatasan delta lebih dulu</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menyusun urutan penaksiran yang tidak melingkar, yaitu membatasi delta lebih dulu agar koefisiennya terkendali baru kemudian menyesuaikan sisanya dengan epsilon
- **Cakupan:** Pembatasan awal pada delta, penaksiran faktor yang bergantung pada x, dan pemilihan angka pembulatan yang tidak merusak ketaksamaan akhir
- **Kedalaman:** Urutan pengendalian diperagakan pada tiga nilai epsilon, sedangkan teori perambatan galat pada perhitungan numerik tidak diturunkan di subbab ini
- **Istilah dan definisi:** Urutan pengendalian adalah susunan langkah yang menetapkan batas tetap bagi faktor yang berubah-ubah sebelum delta disesuaikan pada epsilon, sehingga tidak ada langkah yang memakai kesimpulan yang belum diperoleh
- **Notasi:** pembatasan awalnya ditulis δ ≤ 1; faktor terkendalinya ditulis |x + 2| ≤ 5; penyesuaian akhirnya ditulis δ = min(1; ε/5)
- **Persamaan atau metode:** pertama tetapkan δ ≤ 1 sehingga 1 < x < 3, lalu dari 1 < x < 3 peroleh 1 < x² < 9 sehingga −4 < x² − 4 < 5 dan karenanya |x² − 4| < 5, kemudian tulis |x² − 4| = |x + 2||x − 2| dengan |x + 2| < 5 sehingga |x² − 4| < 5|x − 2|, selanjutnya paksa 5|x − 2| < ε dengan δ = ε/5, dan simpulkan δ = min(1; ε/5) yang pada ε = 0,1 memberi 0,02 lalu pada ε = 4 memberi 0,8 dan pada ε = 10 memberi 1
- **Asumsi dan batas:** Fungsi yang ditaksir berupa polinomial berderajat dua pada selang terbatas, sedangkan perambatan galat pembulatan tidak dibahas di sini karena tuntas di: Buku 29
- **Contoh penerapan:** Contoh pertama memakai δ = min(1; ε/5) dengan ε = 0,1 yang berlaku untuk x pada selang [1; 3] sehingga δ = 0,02 dan x = 2,019 menghasilkan selisih 0,076361; contoh kedua memakai ε = 10 pada selang yang sama sehingga δ = 1 dan pembatasannya yang bekerja, bukan ε/5 = 2
- **Kesalahan umum:** memakai δ = ε/5 tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 kehilangan dasarnya; membulatkan delta ke atas sehingga ketaksamaan akhirnya justru terlampaui; menyusun penaksiran yang melingkar karena memakai kesimpulan yang belum diperoleh
- **Keterkaitan:** Subbab A di bab ini menuntut bukti yang sah, sedangkan penentuan wilayah tempat sebuah faktor bernilai positif dikerjakan di Buku 01 Bab 3

</details>

<details>
<summary><strong>C. Penolakan limit melalui dua himpunan pendekatan bernilai berbeda</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memakai dua himpunan pendekatan argumen yang sama-sama menuju satu titik tetapi memberi nilai fungsi berbeda sebagai alat penolak klaim limit yang paling langsung
- **Cakupan:** Pemilihan dua himpunan pendekatan argumen, perhitungan nilai fungsi pada tiap himpunan pendekatan, dan kesimpulan bahwa limitnya tidak ada karena nilainya tidak tunggal
- **Kedalaman:** Penolakan dikerjakan pada fungsi sinus dari kebalikan x, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dikerjakan di subbab ini, dan kriteria barisan untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik Buku 26 serta Buku 35
- **Istilah dan definisi:** Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a, dan penolakan dua himpunan pendekatan sah karena sebuah limit menuntut nilai yang sama pada setiap himpunan pendekatan yang menuju a
- **Notasi:** himpunan pendekatan pertama x = 1/(2πk) dengan k bilangan bulat positif; himpunan pendekatan kedua x = 1/(π/2 + 2πk); fungsi yang diuji adalah sin(1/x)
- **Persamaan atau metode:** pertama ambil himpunan pendekatan x = 1/(2πk) sehingga 1/x = 2πk dan sin(1/x) = 0 untuk k = 1 lalu 2 lalu 3 dengan x = 0,159155 lalu 0,079577 lalu 0,053052, kemudian ambil himpunan pendekatan x = 1/(π/2 + 2πk) sehingga sin(1/x) = 1 untuk k = 1 lalu 2 lalu 3 dengan x = 0,127324 lalu 0,070736 lalu 0,048971, selanjutnya simpulkan 0 ≠ 1 sehingga limitnya tidak ada
- **Asumsi dan batas:** Seluruh sudut diukur dalam radian dan k berupa bilangan bulat positif, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dibahas di sini karena tuntas di: Buku 15
- **Contoh penerapan:** Contoh pertama memakai himpunan pendekatan x = 1/(2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,159155 dan sin(1/x) = 0; contoh kedua memakai himpunan pendekatan x = 1/(π/2 + 2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,127324 dan sin(1/x) = 1
- **Kesalahan umum:** memilih dua himpunan pendekatan yang memberi nilai sama lalu menyimpulkan limitnya ada; memakai himpunan pendekatan yang tidak benar-benar menuju titik yang sedang diuji; menuliskan penolakan tanpa menghitung nilai fungsi pada tiap himpunan pendekatan
- **Keterkaitan:** Bab 3 buku ini menetapkan syarat kesamaan dua sisinya, sedangkan ukuran radian dan hubungan 2π = 360° dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Pengujian dugaan pada masukan yang ekstrem</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Membiasakan pengujian dugaan limit pada nilai masukan yang ekstrem, baik yang membesar tanpa batas maupun yang mengecil tanpa batas, sebelum sebuah klaim diajukan
- **Cakupan:** Pemilihan masukan ekstrem pada dua arah, pembacaan kecenderungan nilainya, dan pengenalan tanda bahwa yang terjadi bukanlah limit berhingga
- **Kedalaman:** Dua fungsi diuji pada tiga masukan ekstrem masing-masing, sedangkan kepastian bahwa nilai yang membesar tanpa batas bukan sebuah limit diberikan oleh bahasan perilaku tak hingga yang didefinisikan pada Bab 12 buku ini
- **Istilah dan definisi:** Nilai ekstrem adalah masukan yang jauh dari titik uji dalam arti besarnya, dan kecenderungan tanpa batas adalah keadaan ketika nilai fungsi terus membesar atau terus mengecil tanpa mendekati satu bilangan
- **Notasi:** tan x diuji pada x yang mendekati π/2 ≈ 1,570796; eˣ diuji pada x negatif yang besarnya bertambah; keduanya disajikan sebagai tabel nilai dan notasi ilmiah memakai ·10^ dan notasi ilmiah memakai ·10^
- **Persamaan atau metode:** pertama uji tan x pada x = 1,5 lalu 1,57 lalu 1,5707 lalu 1,57079 yang memberi 14,101 lalu 1255,766 lalu 10381,327 lalu 158057,913, kemudian uji eˣ pada x = −5 lalu −10 lalu −20 yang memberi 6,738·10⁻³ lalu 4,540·10⁻⁵ lalu 2,061·10⁻⁹, selanjutnya simpulkan arah kecenderungannya
- **Asumsi dan batas:** Fungsi yang diuji elementer dan seluruh sudut diukur dalam radian, sedangkan penentuan asimtot melalui derajat dan uji formal tidak dibahas di sini karena tuntas di: Buku 06 Bab 6 sampai Bab 8
- **Contoh penerapan:** Contoh pertama memakai tan x yang berlaku untuk x pada selang (0; π/2) dengan x = 1,57 memberi 1255,766 dan x = 1,5707 memberi 10381,327; contoh kedua memakai eˣ yang berlaku untuk semua x real dengan x = −10 memberi 4,540·10⁻⁵ dan x = −20 memberi 2,061·10⁻⁹
- **Kesalahan umum:** menguji dugaan hanya pada masukan yang dekat titik sehingga kecenderungan ekstremnya terlewat; membaca nilai yang membesar sebagai bukti adanya limit berhingga yang besar; menghentikan pengujian setelah tiga nilai pertama tampak teratur
- **Keterkaitan:** Subbab C di bab ini menolak klaim lewat dua himpunan pendekatan, sedangkan fungsi aˣ dengan syarat a > 0 dan a ≠ 1 dijelaskan di Buku 01 Bab 17

</details>

<details>
<summary><strong>E. Kasus batas: fungsi Dirichlet pemisah rasional dan irasional</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memperlihatkan sebuah fungsi yang limitnya ada tepat di satu titik dan tidak ada di titik lain manapun, sehingga pembaca tidak mengira limit selalu tersedia di sebagian besar titik
- **Cakupan:** Definisi fungsi dua aturan berdasarkan kerasionalan masukan, pengujian limit di titik asal, dan penolakan limit di titik selain asal lewat dua himpunan pendekatan
- **Kedalaman:** Pengujian dikerjakan dengan angka eksplisit pada dua titik, sedangkan konstruksi fungsi yang lebih patologis beserta sifat keterukurannya tidak dibahas di subbab ini
- **Istilah dan definisi:** Fungsi pemisah rasional–irasional adalah fungsi yang bernilai x bila masukannya rasional dan bernilai −x bila masukannya irasional, sehingga kedua aturannya bertemu hanya di titik asal
- **Notasi:** f(x) = x untuk x ∈ ℚ dan f(x) = −x untuk x ∉ ℚ; titik yang diuji adalah a = 0 dan a = 1
- **Persamaan atau metode:** pertama uji di a = 0 dengan himpunan pendekatan rasional x = 0,1 lalu 0,01 yang memberi f = 0,1 lalu 0,01, kemudian uji himpunan pendekatan irasional x = 0,141421 lalu 0,014142 yang memberi f = −0,141421 lalu −0,014142, selanjutnya simpulkan keduanya menuju 0 sehingga limitnya ada di a = 0, lalu ulangi di a = 1 dengan x = 1,1 dan x = 1,01 yang memberi 1,1 dan 1,01 sedangkan x = 1,141421 dan x = 1,014142 memberi −1,141421 dan −1,014142 sehingga limitnya tidak ada
- **Asumsi dan batas:** Kerapatan bilangan rasional dan irasional dipakai sebagai fakta yang diterima, sedangkan pembuktiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 1 pada korespondensi bilangan dan titik serta kerapatan ℚ pada ℝ
- **Contoh penerapan:** Contoh pertama memakai a = 0 yang berlaku untuk semua x real dengan x = 0,1 rasional memberi f = 0,1 dan x = 0,141421 irasional memberi f = −0,141421; contoh kedua memakai a = 1 yang berlaku untuk semua x real dengan x = 1,01 memberi f = 1,01 dan x = 1,014142 memberi f = −1,014142
- **Kesalahan umum:** menganggap fungsi dua aturan tidak mungkin memiliki limit di titik manapun; menguji satu himpunan pendekatan rasional saja lalu menyimpulkan limitnya ada; lupa memeriksa bahwa kedua aturannya hanya bertemu di titik asal
- **Keterkaitan:** Subbab C di bab ini menyediakan alat penolakannya, sedangkan uji aljabar fungsi ganjil yang memenuhi f(−x) = −f(x) dijelaskan di Buku 01 Bab 14

</details>

</details>

<details>
<summary><strong>Bab 5: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu</strong></summary>

**Catatan:** Limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan dihitung lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat. Pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar atau fungsi trigonometri, serta menuliskan syarat domain pada setiap hasil pembatalan. Aturan turunan tidak dipakai sebagai alat hitung di bab ini.

<details>
<summary><strong>A. Pembatalan faktor sekutu dan syarat yang wajib menyertainya</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menghitung limit bentuk 0/0 dengan membatalkan faktor sekutu sambil menegaskan bahwa fungsi hasil pembatalan tidak identik dengan fungsi asalnya
- **Cakupan:** Faktorisasi pembilang dan penyebut, pembatalan faktor bersama beserta syaratnya, dan penulisan domain fungsi hasil penyederhanaan
- **Kedalaman:** Dua bentuk pecahan dikerjakan sampai nilainya diperoleh, sedangkan aturan hasil bagi limit yang membenarkan langkah pembatalan tidak diturunkan di subbab ini
- **Istilah dan definisi:** Bentuk tak tentu 0/0 adalah keadaan ketika pembilang dan penyebut sama-sama menuju nol sehingga nilai limitnya belum dapat dibaca langsung dari bentuknya
- **Notasi:** f(x) = (x² − 4)/(x − 2) dengan x ≠ 2; g(x) = (x² − x − 6)/(x − 3) dengan x ≠ 3; bentuk sederhananya dituliskan setelah pembatalan faktor
- **Persamaan atau metode:** pertama faktorkan pembilang menjadi (x − 2)(x + 2), lalu batalkan faktor (x − 2) dengan syarat x ≠ 2 sehingga f(x) = x + 2, kemudian substitusikan x = 2 yang memberi 4, selanjutnya ulangi pada g dengan faktorisasi (x − 3)(x + 2) sehingga g(x) = x + 2 untuk x ≠ 3 dengan g(2,9) = 4,9 lalu g(3,1) = 5,1 yang menuju 5
- **Asumsi dan batas:** Pembilang dan penyebut berupa polinomial yang terfaktorkan atas bilangan real, sedangkan koordinat lubang sebagai objek geometris tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional
- **Contoh penerapan:** Contoh pertama memakai f(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan f(1,999) = 3,999 dan f(2,001) = 4,001; contoh kedua memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1
- **Kesalahan umum:** menuliskan f(2) = 4 setelah pembatalan padahal fungsi asalnya tidak terdefinisi di titik itu; membatalkan suku dan bukan faktor sehingga hasilnya salah; melupakan syarat domain setiap kali sebuah faktor dibatalkan
- **Keterkaitan:** Bab 1 buku ini memperkenalkan kasus fungsi tanpa nilai di titik, sedangkan pembatalan faktor sekutu pada sebuah pecahan aljabar dikerjakan di Buku 01 Bab 7

</details>

<details>
<summary><strong>B. Rasionalisasi konjugat pada selisih akar kuadrat</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menghilangkan bentuk tak tentu yang memuat selisih akar kuadrat dengan mengalikan konjugat, sehingga pembilangnya menjadi polinomial yang dapat difaktorkan
- **Cakupan:** Perkalian konjugat pada pembilang atau penyebut, penyederhanaan selisih kuadrat, dan pembatalan faktor yang muncul setelah rasionalisasi
- **Kedalaman:** Dua bentuk akar dikerjakan penuh sampai nilainya, sedangkan konjugat untuk akar pangkat tiga ditangani pada subbab berikutnya dalam bab ini
- **Istilah dan definisi:** Konjugat kuadrat dari a − b adalah a + b, dan perkalian keduanya menghasilkan selisih kuadrat a² − b² yang menghilangkan tanda akarnya
- **Notasi:** (√x − 2)/(x − 4) dikalikan (√x + 2)/(√x + 2); bentuk (√(1 + x) − 1)/x dikalikan (√(1 + x) + 1)/(√(1 + x) + 1)
- **Persamaan atau metode:** pertama kalikan (√x − 2)/(x − 4) dengan (√x + 2)/(√x + 2), lalu sederhanakan pembilangnya menjadi x − 4, kemudian batalkan faktor (x − 4) dengan syarat x ≠ 4 sehingga bentuknya menjadi 1/(√x + 2), selanjutnya substitusikan x = 4 yang memberi 1/4 = 0,25 dan uji dengan x = 4,01 yang memberi 0,249844
- **Asumsi dan batas:** Basis akar diharuskan nonnegatif sehingga x ≥ 0, sedangkan cara menyederhanakan akar beserta syarat basisnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 4 pada menyederhanakan akar dan syarat basis nonnegatif
- **Contoh penerapan:** Contoh pertama memakai (√x − 2)/(x − 4) yang berlaku untuk x ≥ 0 dan x ≠ 4 dengan x = 4,01 memberi 0,249844 dan x = 3,99 memberi 0,250156; contoh kedua memakai (√(1 + x) − 1)/x yang berlaku untuk x > −1 dan x ≠ 0 dengan x = 0,01 memberi 0,498756 dan x = 0,001 memberi 0,499875
- **Kesalahan umum:** mengalikan konjugat pada pembilang saja sehingga nilai pecahannya berubah; menuliskan √x − 2 sebagai konjugat dari √x − 2 sehingga perkaliannya tidak menghasilkan selisih kuadrat; membagi dengan x − 4 tanpa syarat x ≠ 4 setelah pembatalan
- **Keterkaitan:** Subbab A di bab ini melatih pembatalan faktor sekutunya, sedangkan pola sekawan kuadrat untuk merasionalkan penyebut dijelaskan di Buku 01 Bab 4

</details>

<details>
<summary><strong>C. Faktor sekawan pangkat tiga dan identitas jumlah pangkat</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memperluas teknik rasionalisasi ke selisih akar pangkat tiga memakai identitas jumlah pangkat, sehingga bentuk 0/0 yang memuat akar kubik tetap dapat dihitung
- **Cakupan:** Identitas selisih pangkat tiga beserta faktor pengalinya, penerapannya pada selisih akar pangkat tiga, dan perhitungan nilai limit setelah pembatalan
- **Kedalaman:** Satu bentuk akar kubik dikerjakan penuh dengan verifikasi numerik, sedangkan faktorisasi selisih dan jumlah pangkat yang lebih tinggi tidak diulang di subbab ini
- **Istilah dan definisi:** Faktor pengali akar pangkat tiga dari a − b adalah a² + ab + b², sehingga (a − b)(a² + ab + b²) = a³ − b³ dan tanda akarnya hilang
- **Notasi:** (∛x − 2)/(x − 8) dengan ∛x dibaca akar pangkat tiga dari x; faktor pengalinya ditulis ∛x² + 2∛x + 4
- **Persamaan atau metode:** pertama kalikan (∛x − 2)/(x − 8) dengan (∛x² + 2∛x + 4)/(∛x² + 2∛x + 4), lalu ubah pembilangnya menjadi x − 8, kemudian batalkan dengan syarat x ≠ 8 sehingga bentuknya menjadi 1/(∛x² + 2∛x + 4), selanjutnya substitusikan x = 8 yang memberi 1/12 = 0,083333 dan uji dengan x = 8,01 yang memberi 0,083299
- **Asumsi dan batas:** Akar pangkat tiga terdefinisi untuk semua bilangan real sehingga tidak ada pembatasan tanda, sedangkan pola selisih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 pada pola selisih dan jumlah pangkat tinggi
- **Contoh penerapan:** Contoh pertama memakai (∛x − 2)/(x − 8) yang berlaku untuk x ≠ 8 dengan x = 8,01 memberi 0,083299 dan x = 7,99 memberi 0,083368; contoh kedua memakai rumus 1/(3∛a²) dengan a = 8 yang berlaku untuk setiap a ≠ 0 sehingga hasilnya 1/12 = 0,083333
- **Kesalahan umum:** memakai konjugat kuadrat ∛x + 2 untuk selisih akar pangkat tiga sehingga akarnya tidak hilang; melupakan suku tengah 2∛x pada faktor pengali; membatalkan x − 8 tanpa menuliskan syarat x ≠ 8
- **Keterkaitan:** Subbab B di bab ini menangani akar pangkat dua, sedangkan sekawan akar pangkat tiga dan pola jumlah pangkat dijelaskan di Buku 01 Bab 4

</details>

<details>
<summary><strong>D. Bentuk 0/0 trigonometri tanpa aturan turunan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Mengenali bentuk 0/0 yang memuat fungsi trigonometri lalu mengubahnya menjadi kombinasi dua limit baku, sehingga nilainya dapat dihitung tanpa aturan turunan
- **Cakupan:** Pengenalan bentuk 0/0 trigonometri, penyesuaian koefisien argumen, dan pemakaian identitas sudut rangkap untuk menurunkan pangkatnya
- **Kedalaman:** Tiga bentuk dikerjakan sampai nilainya, sedangkan alasan geometris mengapa kedua limit baku itu benar tidak diturunkan di subbab ini
- **Istilah dan definisi:** Limit baku trigonometri adalah lim x → 0 sin x / x = 1 dan lim x → 0 (1 − cos x)/x² = 1/2, dan keduanya menjadi sasaran bentuk setelah manipulasi aljabar
- **Notasi:** sin 3x / x ditulis ulang sebagai 3 · sin 3x / 3x; bentuk (1 − cos x)/x² ditulis ulang memakai identitas 1 − cos x = 2 sin²(x/2)
- **Persamaan atau metode:** pertama tulis sin 3x / x = 3 · sin 3x / 3x, lalu substitusikan u = 3x sehingga bentuknya menjadi 3 · sin u / u, kemudian terapkan limit baku sehingga hasilnya 3 = 3 · 1, selanjutnya untuk (1 − cos x)/x² uraikan menjadi 2 sin²(x/2)/x² = 1/2 · (sin(x/2)/(x/2))² dan simpulkan hasilnya 1/2
- **Asumsi dan batas:** Seluruh argumen diukur dalam radian dan x menuju nol, sedangkan nilai baku kedua limit itu dinyatakan di sini dan penurunan geometrisnya tidak dibahas di sini karena tuntas di: bab teorema apit dan batas geometris serta bab limit trigonometri khusus yang didefinisikan pada Bab 6 sampai Bab 7 buku ini
- **Contoh penerapan:** Contoh pertama memakai sin 3x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 2,999550 dan x = 0,001 memberi 2,999996; contoh kedua memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 0,49999583 dan x = 0,001 memberi 0,49999996
- **Kesalahan umum:** menerapkan limit baku sin u / u = 1 tanpa menyesuaikan koefisien argumennya; mengganti ukuran sudut ke derajat sehingga nilai tabelnya menyimpang dari 1; menguraikan 1 − cos x menjadi (1 − cos x)(1 + cos x) lalu lupa membagi dengan x² secara benar
- **Keterkaitan:** Subbab A di bab ini melatih pembatalan faktor sekutu, sedangkan bentuk penurunan pangkat untuk kuadrat sinus dijelaskan di Buku 01 Bab 16, dan bentuk baku yang dipakainya didefinisikan pada Bab 7 buku ini

</details>

<details>
<summary><strong>E. Kasus batas: pembatalan faktor yang menyingkirkan dua titik</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menunjukkan bahwa sebuah pecahan dapat kehilangan lebih dari satu titik domain ketika faktor sekutu dibatalkan, sehingga syarat domain harus diperiksa titik demi titik
- **Cakupan:** Pecahan dengan dua titik terhapus, pembatalan satu faktor sekutu, dan perbandingan domain fungsi asal dengan domain bentuk sederhananya
- **Kedalaman:** Domain kedua bentuk dibandingkan secara eksplisit pada dua titik, sedangkan penulisan domain hasil penyederhanaan untuk kasus umum tidak diulang di subbab ini
- **Istilah dan definisi:** Titik terhapus adalah titik yang membuat penyebut bernilai nol tetapi faktornya habis dibatalkan dari pembilang dan penyebut, sehingga fungsi asal tidak terdefinisi di sana sedangkan bentuk sederhananya terdefinisi, dan pembatalan hanya sah pada titik yang faktornya benar-benar hilang
- **Notasi:** p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) dengan penyebut (x − 1)(x + 1)(x − 3); bentuk sederhananya q(x) = (x + 2)/(x − 3) dengan x ≠ 3
- **Persamaan atau metode:** pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor (x² − 1) dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya menolak x = 3, selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan x = −1 yang memberi 1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 lalu x = −1,01 yang memberi −0,246883
- **Asumsi dan batas:** Kedua polinomial terfaktorkan penuh atas bilangan real, sedangkan perbedaan lubang dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada beda lubang dan penyebut nol tanpa faktor sekutu
- **Contoh penerapan:** Contoh pertama memakai p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) yang berlaku untuk x ≠ −1, x ≠ 1, dan x ≠ 3 dengan x = 1,01 memberi −1,512563 dan x = 0,99 memberi −1,487562; contoh kedua memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 dengan x = −1,01 memberi −0,246883 dan x = −0,99 memberi −0,253133 sehingga kedua titik terhapus itu terisi nilai
- **Kesalahan umum:** menyatakan domain q sebagai domain p padahal p menolak dua titik tambahan; menghitung p(1) = −1,5 tanpa menyadari bahwa p tidak terdefinisi di titik itu; membatalkan faktor yang sebenarnya tidak sekutu karena tanda atau pangkatnya berbeda
- **Keterkaitan:** Subbab A di bab ini menangani satu titik terhapus, sedangkan keharusan menuliskan syarat domain saat menyederhanakan dijelaskan di Buku 01 Bab 7

</details>

</details>

<details>
<summary><strong>Bab 6: Teorema apit dan batas geometris</strong></summary>

**Catatan:** Sebuah fungsi dijepit di antara dua fungsi yang limitnya sudah diketahui, dan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan ditelusuri sebagai sumber penjepitnya. Pembaca mampu menyusun dua penjepit yang layak, menolak usulan penjepit yang ketaksamaannya berbalik pada sebagian selang, serta memakai teorema apit pada fungsi yang berosilasi dengan amplitudo meredam. Teorema apit diterima sebagai pernyataan jadi dan penurunannya dari sifat dasar bilangan real tidak dikerjakan di sini.

<details>
<summary><strong>A. Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menyatakan teorema apit beserta syarat ketaksamaannya dan menegaskan bahwa ketaksamaan itu cukup berlaku pada suatu selang sekitar titik, bukan di mana-mana
- **Cakupan:** Bunyi teorema dengan tiga fungsi, syarat ketaksamaan pada selang berlubang, dan kesimpulan limit fungsi tengah dari limit kedua penjepitnya
- **Kedalaman:** Teorema dinyatakan lalu dipakai pada satu fungsi berosilasi, sedangkan pembuktian teorema yang bersandar pada sifat kelengkapan tidak diturunkan di subbab ini
- **Istilah dan definisi:** Teorema apit menyatakan bahwa bila g(x) ≤ f(x) ≤ h(x) pada suatu selang sekitar a kecuali mungkin di a, dan lim g = lim h = L, maka lim f = L juga
- **Notasi:** penjepit bawah g(x) = −x²; penjepit atas h(x) = x²; fungsi tengah f(x) = x² sin(1/x) dengan x ≠ 0
- **Persamaan atau metode:** pertama tulis −x² ≤ x² sin(1/x) ≤ x² untuk x ≠ 0, lalu hitung limit kedua penjepitnya yaitu −0² = 0 dan 0² = 0, kemudian terapkan teoremanya dan simpulkan limit fungsi tengahnya 0, selanjutnya uji pada x = 0,1 yang memberi −0,01 ≤ −0,00544021 ≤ 0,01
- **Asumsi dan batas:** Ketaksamaan penjepit hanya dituntut pada selang sekitar titik, sedangkan pembuktian teorema apit dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama memakai x² sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi −0,00544021 dan x = 0,01 memberi −0,00005064; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,1; 0,1) tanpa titik nol dengan −x² = −0,01 dan x² = 0,01 di ujung selang
- **Kesalahan umum:** menuntut ketaksamaan penjepit berlaku untuk semua x real padahal cukup pada selang sekitar titik; memakai dua penjepit yang limitnya berbeda lalu tetap menyimpulkan limit fungsi tengah; melupakan syarat x ≠ 0 pada fungsi yang memuat 1/x
- **Keterkaitan:** Bab 4 buku ini menyediakan kerangka argumentasi sahnya, sedangkan pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Memilih dua fungsi penjepit yang limitnya sudah diketahui</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Melatih pemilihan dua fungsi penjepit yang limitnya sudah diketahui lebih dulu, karena teorema apit hanya bekerja bila kedua ujungnya menuju bilangan yang sama
- **Cakupan:** Sumber penjepit dari keterbatasan fungsi trigonometri, penjepit berbentuk polinomial, dan pemeriksaan bahwa kedua limit ujungnya benar-benar sama
- **Kedalaman:** Dua pasangan penjepit dibandingkan pada satu fungsi sasaran, sedangkan penentuan limit fungsi rasional di tak hingga tidak diturunkan di subbab ini
- **Istilah dan definisi:** Penjepit sah adalah pasangan fungsi yang limitnya di titik itu sama dan yang ketaksamaannya benar pada suatu selang sekitar titik tersebut
- **Notasi:** |sin(1/x)| ≤ 1 untuk x ≠ 0 sehingga −x² ≤ x² sin(1/x) ≤ x²; pasangan lainnya cos x ≤ sin x / x ≤ 1 untuk 0 < |x| < π/2
- **Persamaan atau metode:** pertama mulai dari −1 ≤ sin(1/x) ≤ 1, lalu kalikan ketiga ruas dengan x² yang tidak negatif sehingga −x² ≤ x² sin(1/x) ≤ x², kemudian hitung limit kedua ujungnya yaitu 0 dan 0, selanjutnya bandingkan dengan pasangan cos x ≤ sin x / x ≤ 1 yang pada x = 0,1 memberi 0,99500417 ≤ 0,99833417 ≤ 1 dan simpulkan kedua ujungnya menuju 1
- **Asumsi dan batas:** Fungsi sasarannya berupa faktor terbatas yang dikalikan faktor menuju nol dengan x² ≥ 0 sehingga tanda tidak berbalik, sedangkan perilaku fungsi rasional di tak hingga tidak dibahas di sini karena tuntas di: bab perilaku tak hingga dua arah yang didefinisikan pada Bab 12 buku ini
- **Contoh penerapan:** Contoh pertama memakai penjepit ±x² yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,0001 ≤ −0,00005064 ≤ 0,0001; contoh kedua memakai penjepit cos x dan 1 yang berlaku untuk 0 < |x| < π/2 dengan x = 0,01 memberi 0,99995000 ≤ 0,99998333 ≤ 1
- **Kesalahan umum:** memilih penjepit yang limitnya tidak sama sehingga teorema apit tidak dapat dipakai; mengalikan ketaksamaan dengan faktor yang bisa negatif tanpa membalik tandanya; memakai |sin(1/x)| ≤ 1 lalu menyimpulkan limit sin(1/x) ada
- **Keterkaitan:** Subbab A di bab ini menyatakan syarat teoremanya, sedangkan suku, koefisien, dan derajat polinomial sebagai sumber penjepit dijelaskan di Buku 01 Bab 5

</details>

<details>
<summary><strong>C. Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menurunkan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan, karena pola inilah yang menjadi sumber penjepit bagi banyak limit trigonometri
- **Cakupan:** Tiga daerah pada lingkaran satuan, perbandingan luasnya, dan perubahan rantai luas menjadi rantai ketaksamaan bagi sinus, x, dan tangen
- **Kedalaman:** Rantai luas diturunkan sampai bentuk cos x ≤ sin x / x ≤ 1, sedangkan pembuktian identitas trigonometri yang lebih luas tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Daerah juring adalah daerah yang dibatasi dua jari-jari dan sebuah busur, dan pada lingkaran satuan berjari-jari 1 luas juring bersudut x radian sama dengan x/2
- **Notasi:** sin x < x < tan x untuk 0 < x < π/2; setelah dibagi sin x diperoleh 1 < x/sin x < 1/cos x; bentuk setaranya cos x < sin x / x < 1
- **Persamaan atau metode:** pertama bandingkan luas segitiga dalam sin x/2 ≤ luas juring x/2 ≤ luas segitiga luar tan x/2, lalu kalikan ketiga ruas dengan 2 sehingga sin x < x < tan x, kemudian bagilah dengan sin x yang positif sehingga 1 < x/sin x < 1/cos x, selanjutnya balikkan pecahannya dan simpulkan cos x < sin x / x < 1 yang pada x = 0,1 memberi 0,99500417 < 0,99833417 < 1
- **Asumsi dan batas:** Sudut diukur dalam radian dan x berada pada selang 0 < x < π/2, sedangkan pembuktian menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: Trigonometri buku 04 sampai 07
- **Contoh penerapan:** Contoh pertama memakai rantai sin x < x < tan x yang berlaku untuk 0 < x < π/2 dengan x = 0,1 memberi 0,09983342 < 0,1 < 0,10033467; contoh kedua memakai rantai cos x < sin x / x < 1 yang berlaku pada selang sama dengan x = 0,001 memberi 0,99999950 < 0,99999983 < 1
- **Kesalahan umum:** memakai rantai luas untuk x negatif tanpa menyesuaikan arah ketaksamaannya; membagi dengan sin x tanpa memastikan sin x positif pada selang yang dipakai; mengukur sudut dalam derajat sehingga luas juring tidak lagi x/2
- **Keterkaitan:** Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Melatih penolakan sebuah usulan penjepit dengan menemukan bagian selang tempat ketaksamaannya berbalik, karena penjepit yang cacat menghasilkan kesimpulan yang cacat
- **Cakupan:** Pengujian arah ketaksamaan pada x positif dan x negatif, pemakaian sifat ganjil sinus, dan penulisan alasan penolakan secara ringkas
- **Kedalaman:** Satu usulan penjepit diuji pada dua titik yang simetris, sedangkan penggolongan lengkap fungsi genap dan fungsi ganjil tidak diulang di subbab ini
- **Istilah dan definisi:** Penjepit cacat adalah pasangan fungsi yang ketaksamaannya benar di sebagian selang tetapi berbalik di bagian lain, sehingga teorema apit tidak berlaku pada selang itu
- **Notasi:** usulan sin x < x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1; sifat ganjilnya ditulis sin(−x) = −sin x
- **Persamaan atau metode:** pertama uji usulan sin x < x untuk x ≠ 0 pada x = 0,1 yang memberi 0,09983342 < 0,1 sehingga benar, lalu uji pada x = −0,1 yang memberi sin(−0,1) = −0,09983342 sedangkan ruas kanannya −0,1, kemudian simpulkan −0,09983342 > −0,1 sehingga ketaksamaannya berbalik, selanjutnya batasi pemakaian usulan itu pada x > 0
- **Asumsi dan batas:** Pengujian dilakukan pada selang simetris sekitar nol, sedangkan pemakaian simetri untuk menyederhanakan lukisan kurva tidak dibahas di sini karena tuntas di: Buku 01 Bab 14 pada kaitan simetri dengan kemudahan melukis kurva
- **Contoh penerapan:** Contoh pertama memakai x = 0,1 yang berlaku untuk x > 0 dengan sin 0,1 = 0,09983342 sehingga usulan penjepit sin x < x benar; contoh kedua memakai x = −0,1 yang berlaku untuk x < 0 dengan sin(−0,1) = −0,09983342 sehingga usulan itu berbalik dan harus ditolak
- **Kesalahan umum:** menguji penjepit hanya pada x positif lalu memakainya pada selang yang memuat x negatif; mengabaikan sifat ganjil sinus sehingga arah ketaksamaannya terlewat; tetap menerapkan teorema apit walaupun salah satu ketaksamaannya gagal
- **Keterkaitan:** Subbab C di bab ini menurunkan rantai yang benar, sedangkan uji aljabar fungsi ganjil yang menjelaskan pembalikan itu dikerjakan di Buku 01 Bab 14

</details>

<details>
<summary><strong>E. Kasus batas: osilasi teredam pada x sin(1/x)</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menerapkan teorema apit pada fungsi yang berosilasi tanpa henti tetapi amplitudonya teredam oleh faktor yang menuju nol, sehingga limitnya tetap ada
- **Cakupan:** Fungsi x sin(1/x) beserta penjepitnya, perhitungan nilai pada tiga masukan yang mengecil, dan pembedaannya dari osilasi yang tidak teredam
- **Kedalaman:** Peredaman orde satu dikerjakan penuh dengan angka, sedangkan osilasi yang tidak teredam beserta ketiadaan limitnya tidak diturunkan di subbab ini
- **Istilah dan definisi:** Osilasi teredam adalah keadaan ketika faktor pembatasnya menuju nol sedangkan faktor berosilasinya tetap terbatas, sehingga hasil kalinya tersapu menuju nol
- **Notasi:** f(x) = x sin(1/x) dengan x ≠ 0; penjepitnya −|x| ≤ x sin(1/x) ≤ |x| yang diperoleh dari |sin(1/x)| ≤ 1
- **Persamaan atau metode:** pertama tulis |sin(1/x)| ≤ 1 untuk x ≠ 0, lalu kalikan dengan |x| yang tidak negatif sehingga −|x| ≤ x sin(1/x) ≤ |x|, kemudian hitung limit kedua penjepitnya yaitu 0 dan 0, selanjutnya uji pada x = 0,1 yang memberi −0,1 ≤ −0,05440211 ≤ 0,1 dan simpulkan limitnya 0
- **Asumsi dan batas:** Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Buku 02 Bab 17
- **Contoh penerapan:** Contoh pertama memakai x sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,00506366 dan x = 0,001 memberi 0,00082688; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,01; 0,01) tanpa titik nol dengan −|x| = −0,01 dan |x| = 0,01 di ujung selang
- **Kesalahan umum:** menyimpulkan limit sin(1/x) ada hanya karena hasil kalinya menuju nol; memakai penjepit −1 ≤ x sin(1/x) ≤ 1 yang kedua ujungnya tidak menuju nol; mengabaikan tanda negatif pada nilai fungsi ketika memeriksa ketaksamaannya
- **Keterkaitan:** Subbab A di bab ini menyatakan teorema yang memayunginya, sedangkan lingkaran satuan sebagai sumber keterbatasan sinus dijelaskan di Buku 01 Bab 15

</details>

</details>

<details>
<summary><strong>Bab 7: Limit trigonometri khusus dan syarat radian</strong></summary>

**Catatan:** Tiga limit baku pada fungsi trigonometri di titik nol diturunkan, yaitu bentuk sinus per x, kosinus, dan tangen, lengkap dengan penyesuaian argumen dan koefisiennya, serta keharusan mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah. Pembaca dapat memperoleh nilai ketiganya pada argumen yang sudah disetel dan menjelaskan mengapa bentuk baku itu gagal ketika derajat yang dipakai. Identitas trigonometri tidak diturunkan di bab ini.

<details>
<summary><strong>A. Limit sinus x per x dari rantai luas dan teorema apit</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menurunkan nilai limit sinus x per x di titik nol dengan memasang rantai luas ke dalam teorema apit, sekaligus menegaskan bahwa kesimpulannya berupa limit dua sisi karena fungsinya genap
- **Cakupan:** Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya, penerapan teorema apit pada fungsi tengah, dan perluasan hasilnya ke x negatif lewat kegenapan
- **Kedalaman:** Penurunan dikerjakan sampai nilai limitnya berupa angka pasti, sedangkan pembuktian rantai luas dari perbandingan tiga daerah pada lingkaran tidak diulang di subbab ini
- **Istilah dan definisi:** Bentuk baku pertama adalah pernyataan lim x menuju 0 dari sin x / x = 1 yang hanya sah pada argumen radian dan hanya boleh dipakai bila pembilang serta penyebutnya sama-sama menuju nol
- **Notasi:** penjepitnya cos x < sin x / x < 1 untuk 0 < |x| < π/2; bentuk bakunya ditulis lim sin x / x = 1 ketika x menuju 0; kegenapannya sin(−x)/(−x) = sin x / x
- **Persamaan atau metode:** pertama ambil rantai cos x < sin x / x < 1 yang sah untuk 0 < x < π/2, lalu hitung limit kedua ujungnya yaitu lim cos x = 1 dan lim 1 = 1, kemudian terapkan teorema apit sehingga lim sin x / x = 1 dari arah kanan, selanjutnya pakai kegenapan sin(−x)/(−x) = sin x / x untuk memperluas hasilnya ke arah kiri, dan uji pada x = 0,05 yang memberi 0,99875026 < 0,99958339 < 1
- **Asumsi dan batas:** Seluruh sudut diukur dalam radian karena luas juring x/2 hanya berlaku pada satuan itu, sedangkan penentuan nilai fungsi trigonometri dari lingkaran satuan tidak dibahas di sini karena tuntas di: Buku 01 Bab 15
- **Contoh penerapan:** Contoh pertama memakai penjepit cos x < sin x / x < 1 yang berlaku untuk 0 < x < π/2 dengan x = 0,05 sehingga 0,99875026 < 0,99958339 < 1 dan kedua ujungnya berjarak 0,00124974; contoh kedua memakai x = −0,2 yang berlaku pada wilayah negatif sehingga sin(−0,2)/(−0,2) = 0,99334665 sama persis dengan nilainya di x = 0,2
- **Kesalahan umum:** memakai bentuk baku sinus x per x pada argumen yang tidak menuju nol sehingga hasilnya bukan satu; melupakan bahwa rantai penjepit hanya sah ketika sudutnya dinyatakan dalam radian; menyimpulkan limitnya hanya satu arah padahal kegenapan fungsinya menjamin kedua arah
- **Keterkaitan:** Rantai ketaksamaan yang menjadi sumber penjepitnya diturunkan di Bab 6 buku ini, sedangkan sifat genap dan ganjil yang memperluas limitnya ke arah kiri dijelaskan di Buku 01 Bab 14

</details>

<details>
<summary><strong>B. Limit kosinus dan bentuk selisih satu kurang kosinus</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menetapkan nilai limit kosinus di titik nol lalu menurunkan dua bentuk selisih satu kurang kosinus yang sering tampil sebagai pembilang, yaitu yang dibagi x dan yang dibagi x kuadrat
- **Cakupan:** Limit kosinus dari ujung kiri penjepit, pengubahan selisih menjadi kuadrat sinus sudut paruh, pembagian dengan x dan dengan x kuadrat, serta orde kecilnya selisih itu terhadap x
- **Kedalaman:** Kedua bentuk selisih diturunkan sampai nilainya berupa pecahan pasti, sedangkan penaksiran orde yang lebih tinggi tidak disinggung di subbab ini
- **Istilah dan definisi:** Selisih satu kurang kosinus adalah ungkapan 1 − cos x yang menuju nol dari arah positif, dan sebutan orde dua baginya berarti selisih itu sebanding dengan x²/2 ketika x mengecil
- **Notasi:** lim cos x = 1 ketika x menuju 0; identitasnya 1 − cos x = 2 sin²(x/2); kedua bentuknya lim (1 − cos x)/x = 0 dan lim (1 − cos x)/x² = 1/2
- **Persamaan atau metode:** pertama tulis 1 − cos x = 2 sin²(x/2), lalu bagi kedua ruas dengan x² sehingga (1 − cos x)/x² = 2 sin²(x/2)/x², kemudian susun ulang ruas kanannya menjadi setengah dari kuadrat sin(x/2) dibagi (x/2), selanjutnya terapkan bentuk baku pertama pada argumen x/2 yang juga menuju nol dan simpulkan limitnya 1/2, terakhir uji pada x = 0,1 yang memberi (1 − cos 0,1)/0,01 = 0,49958347
- **Asumsi dan batas:** Identitas sudut paruh dipakai sebagai alat yang sudah terbukti kebenarannya, sedangkan penurunan menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: berkas Trigonometri buku 04 sampai buku 07
- **Contoh penerapan:** Contoh pertama memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,1 sehingga hasilnya 0,49958347 dan sudah berjarak 0,00041653 dari 1/2; contoh kedua memperkecil masukan menjadi x = 0,02 yang berlaku pada syarat yang sama sehingga hasilnya 0,49998333
- **Kesalahan umum:** membagi selisih satu kurang kosinus dengan x lalu mengharapkan hasilnya setengah padahal bentuk itu menuju nol; mengganti 1 − cos x dengan x²/2 pada masukan yang besar sehingga taksirannya meleset jauh; lupa menuliskan syarat x ≠ 0 pada kedua bentuk selisih itu
- **Keterkaitan:** Bentuk baku pertama yang menjadi bahan penyusunnya ditetapkan di Subbab A di bab ini, sedangkan identitas kerja kalkulus yang memuat sudut paruh dijelaskan di Buku 01 Bab 16

</details>

<details>
<summary><strong>C. Limit tangen dan batas tempatnya terdefinisi</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menurunkan nilai limit tangen x per x di titik nol dari dua bentuk yang sudah ada, sekaligus menandai tempat fungsi tangen tidak terdefinisi agar bentuk itu tidak dipakai di luar wilayahnya
- **Cakupan:** Penguraian tangen menjadi hasil bagi sinus dan kosinus, pemakaian bentuk baku pertama bersama limit kosinus, dan pendaftaran titik yang mengeluarkan tangen dari domainnya
- **Kedalaman:** Limitnya diturunkan sampai angka pasti dan wilayah pakainya ditandai, sedangkan perilaku tangen yang membesar tanpa batas di dekat titik luar domainnya tidak ditelaah di subbab ini
- **Istilah dan definisi:** Titik luar domain adalah nilai masukan yang membuat penyebut sebuah hasil bagi lenyap, dan bagi fungsi tangen titik itu berupa π/2 ditambah kelipatan bilangan bulat dari π
- **Notasi:** tan x = sin x / cos x; bentuk bakunya lim tan x / x = 1 ketika x menuju 0; domainnya x ≠ π/2 + kπ dengan k bilangan bulat
- **Persamaan atau metode:** pertama uraikan tan x / x = (sin x / x)(1 / cos x) untuk x ≠ 0 dan cos x ≠ 0, lalu pakai bentuk baku pertama sehingga sin x / x menuju 1, kemudian pakai limit kosinus di titik nol sehingga 1 / cos x juga menuju 1, selanjutnya kalikan kedua hasilnya dan simpulkan limit tangen x per x sama dengan satu, terakhir uji pada x = 0,05 yang memberi sin x / x = 0,99958339 dan 1 / cos x = 1,00125130 sehingga hasil kalinya = 1,00083417
- **Asumsi dan batas:** Fungsi tangen hanya dipakai pada selang yang memuat nol tetapi tidak memuat π/2, sedangkan penentuan domain alami sebuah hasil bagi fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 11
- **Contoh penerapan:** Contoh pertama memakai tan x / x yang berlaku untuk 0 < |x| < π/2 dengan x = 0,05 sehingga tan 0,05 = 0,05004171 dan hasil baginya 1,00083417; contoh kedua mengambil x = 1,57 yang berlaku sangat dekat dengan titik luar domain karena π/2 = 1,57079633 sehingga tan 1,57 = 1255,7656 dan bentuk bakunya jelas tidak berlaku di situ
- **Kesalahan umum:** memakai bentuk baku tangen x per x di dekat π/2 padahal fungsinya membesar tanpa batas di sana; mengurai tangen lalu membaginya dengan kosinus yang sedang bernilai nol; menganggap domain tangen seluruh bilangan real hanya karena sinus dan kosinus terdefinisi di mana-mana
- **Keterkaitan:** Limit kosinus yang menjadi bahan penyusunnya ditetapkan di Subbab B di bab ini, sedangkan nilai fungsi trigonometri yang dibaca dari lingkaran satuan dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Penyesuaian argumen dan koefisien pada ketiga bentuk baku</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Melatih penyetelan argumen dan koefisien agar sebuah bentuk yang tampak berbeda dapat dikembalikan ke salah satu dari tiga bentuk baku, termasuk mengenali kegagalannya ketika sudut diukur dalam derajat
- **Cakupan:** Penggantian peubah pada argumen berkelipatan, penyesuaian koefisien pembilang dan penyebut, penerapan pada ketiga bentuk baku, dan perbandingan hasilnya ketika satuan derajat yang dipakai
- **Kedalaman:** Tiga keluarga bentuk berkelipatan dikerjakan sampai nilainya berupa pecahan pasti, sedangkan penurunan syarat sah sebuah penggantian peubah pada limit tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Argumen berkelipatan adalah susunan seperti sin kx atau tan kx dengan k sebuah konstanta, dan penyetelannya berarti mengalikan lalu membagi dengan k agar bentuk bakunya muncul utuh
- **Notasi:** penggantiannya u = kx sehingga u menuju nol ketika x menuju nol; ketiga hasilnya lim sin kx / x = k, lim tan kx / x = k, dan lim (1 − cos kx)/x² = k²/2
- **Persamaan atau metode:** pertama misalkan u = kx sehingga u menuju nol bersama x, lalu tulis sin kx / x = k sin u / u dan simpulkan limitnya k, kemudian terapkan pola yang sama pada tan kx / x = k, selanjutnya untuk (1 − cos kx)/x² keluarkan faktor k² dan peroleh k²/2, terakhir uji sin 3x / (2x) pada x = 0,1 yang memberi 1,47760103 menuju 3/2 = 1,5
- **Asumsi dan batas:** Penggantian peubah pada limit dipakai sebagai alat yang sah tanpa dibuktikan di sini, sedangkan keabsahan limit fungsi komposisi beserta syarat pada fungsi luarnya tidak dibahas di sini karena tuntas di: bab hukum aljabar limit yang didefinisikan pada Bab 11 buku ini
- **Contoh penerapan:** Contoh pertama memakai (1 − cos 4x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,05 sehingga hasilnya 7,97336886 dan menuju 8; contoh kedua memakai sudut dalam derajat yaitu sin x° / x yang berlaku pada satuan derajat dengan x = 0,1 sehingga hasilnya 0,01745328 menuju π/180 = 0,01745329 dan bukan menuju satu
- **Kesalahan umum:** menyetel pembilang tanpa menyetel penyebut sehingga faktor k hilang dari hasil akhir; mengganti peubah lalu lupa bahwa batas pendekatannya ikut berubah; tetap mengharapkan nilai satu ketika sudutnya dinyatakan dalam derajat padahal hasilnya π/180
- **Keterkaitan:** Bentuk tak tentu trigonometri yang memakai ketiga hasil ini dikerjakan di Bab 5 buku ini, sedangkan penguraian sebuah fungsi menjadi komposisi dua fungsi yang lebih sederhana dijelaskan di Buku 01 Bab 13

</details>

<details>
<summary><strong>E. Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menelaah fungsi sinc yang tidak memiliki nilai di titik nol walaupun limitnya ada, lalu menetapkan nilai pengganti yang menutup lubang pada kurva fungsi itu
- **Cakupan:** Bentuk tak tentu pada fungsi sinc, nilai limit yang menjadi calon pengganti, galat antara nilai fungsi dan nilai pengganti itu, serta letak nol-nol fungsi sinc yang lain
- **Kedalaman:** Penelaahan berhenti pada penetapan satu nilai pengganti di titik nol, sedangkan penggolongan kecacatan kurva secara menyeluruh tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Fungsi sinc adalah hasil bagi sin x / x yang domain aslinya menyingkirkan nol, dan nilai yang harus didefinisikan ulang adalah nilai di titik itu yang dipilih sama dengan limitnya
- **Notasi:** sinc(x) = sin x / x untuk x ≠ 0; bentuk tak tentunya di titik nol berupa sin 0 dibagi 0; nilai pengganti yang dipilih sinc(0) = 1; nol-nolnya di x = ±π dan x = ±2π
- **Persamaan atau metode:** pertama periksa sinc(0) yang memberi sin 0 dibagi 0 sehingga tidak terdefinisi, lalu hitung limitnya memakai bentuk baku pertama dan peroleh 1, kemudian tetapkan sinc(0) = 1 sebagai nilai pengganti, selanjutnya ukur galatnya pada x = 0,2 yang memberi 1 − 0,99334665 = 0,00665335, dan simpulkan galat itu mengecil menjadi 0,00006667 ketika x = 0,02
- **Asumsi dan batas:** Fungsi sinc hanya ditelaah dalam bentuk tidak ternormalisasi di sekitar titik nol, sedangkan penggolongan diskontinuitas terhapuskan beserta cara pengisian lubangnya tidak dibahas di sini karena tuntas di: bab kekontinuan satu titik yang didefinisikan pada Bab 9 buku ini
- **Contoh penerapan:** Contoh pertama memakai sinc(x) yang berlaku untuk x ≠ 0 dengan x = 0,02 sehingga nilainya 0,99993333 dan hanya berbeda 0,00006667 dari nilai pengganti; contoh kedua mengambil x = π yang berlaku pada nol pertama fungsi dengan sin π = 0 sehingga sinc(π) = 0 padahal π = 3,14159265 bukan titik lubang
- **Kesalahan umum:** menyebut sinc(0) = 1 sebagai nilai asli fungsi padahal nilai itu hasil sebuah penetapan ulang; mengira lubang di titik nol membuat limit fungsi sinc tidak ada; menyamakan fungsi sinc dengan fungsi sinus sehingga nol-nolnya dianggap berada di tempat yang sama
- **Keterkaitan:** Nilai pengganti di titik nol seluruhnya bergantung pada bentuk baku yang diturunkan di Subbab A di bab ini, sedangkan titik lubang terhapuskan pada fungsi rasional sebagai pembanding aljabarnya dijelaskan di Buku 01 Bab 21

</details>

</details>

<details>
<summary><strong>Bab 8: Teorema nilai antara dan keberadaan akar</strong></summary>

**Catatan:** Sifat nilai antara pada fungsi yang kontinu di selang tertutup dipakai untuk memastikan keberadaan akar, mempersempit letaknya lewat tabel tanda, dan membuktikan adanya akar real bagi polinomial berderajat ganjil. Pembaca dapat memutuskan bahwa sebuah akar real ada di dalam selang yang ditentukan, memperkecil selang itu, dan menjelaskan mengapa teorema tidak berbicara apa pun di luar syaratnya. Kekontinuan diterima lebih dulu sebagai syarat, dan teorema tidak berlaku ketika syarat itu terputus di tengah selang.

<details>
<summary><strong>A. Bunyi teorema nilai antara dan syarat selang tertutup</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menyatakan teorema nilai antara sebagai jaminan keberadaan akar bagi fungsi kontinu yang berganti tanda di ujung selang tertutup, sekaligus menegaskan bahwa yang dijamin hanyalah keberadaan dan bukan jumlahnya
- **Cakupan:** Bunyi teorema beserta ketiga syaratnya, peran selang tertutup dan kekontinuan di seluruh bagiannya, arti pergantian tanda pada kedua ujung, serta pernyataan tegas tentang apa yang tidak dijanjikan teorema
- **Kedalaman:** Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan sebuah akar, sedangkan penurunannya dari sifat kelengkapan bilangan real tidak dikerjakan pada subbab ini
- **Istilah dan definisi:** Akar adalah nilai c yang membuat f(c) = 0; selang tertutup memuat kedua ujungnya; pergantian tanda berarti nilai fungsi di kedua ujung berlainan tanda sehingga hasil kalinya negatif
- **Notasi:** selang tertutup ditulis [a; b] dengan a < b; pergantian tanda ditulis f(a) × f(b) < 0; kesimpulan keberadaannya ditulis ada c di dalam (a; b) sehingga f(c) = 0
- **Persamaan atau metode:** pertama periksa bahwa fungsinya kontinu pada [a; b], lalu hitung f(a) dan f(b), kemudian uji tanda hasil kalinya yaitu f(a) × f(b) < 0, selanjutnya simpulkan ada satu c di dalam (a; b) dengan f(c) = 0, dan terakhir catat bahwa teorema tidak memberi nilai c melainkan hanya keberadaannya
- **Asumsi dan batas:** Kekontinuan pada seluruh selang diterima sebagai syarat yang sudah dipenuhi lebih dulu, dan penurunan teorema ini dari sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 2
- **Contoh penerapan:** Contoh pertama memakai f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1) = −1 dan f(2) = 2 sehingga hasil kalinya −2 dan teorema menjamin satu akar di antara keduanya, yaitu 1,41421356; contoh kedua memakai g(x) = 1/x pada selang yang sama dan menunjukkan syaratnya gagal karena g tidak terdefinisi di x = 0
- **Kesalahan umum:** menerapkan teorema pada selang buka sehingga jaminan keberadaannya hilang; menganggap pergantian tanda sebagai jaminan bahwa akarnya tunggal padahal teorema tidak mengatakan itu; memeriksa kekontinuan hanya pada kedua ujung selang lalu melewatkan seluruh bagian dalamnya
- **Keterkaitan:** Lingkungan berlubang dan selang buka yang menjadi tempat pendekatan nilainya didefinisikan pada Bab 3 buku ini, sedangkan sifat kelengkapan yang menjamin kebenaran teorema ini dituntaskan di Buku 35 Bab 1

</details>

<details>
<summary><strong>B. Pemisahan letak akar melalui tabel tanda pada ujung subselang</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Mengubah jaminan keberadaan akar menjadi perkiraan letak yang makin sempit dengan membagi selang berulang kali dan mempertahankan subselang yang kedua ujungnya masih berganti tanda
- **Cakupan:** Pembagian selang pada titik tengahnya, penyusunan tabel tanda dari nilai kedua ujung, aturan pemilihan subselang yang dipertahankan, dan penghentian ketika lebarnya sudah cukup kecil
- **Kedalaman:** Metode bagi dua dikerjakan sampai lebar selangnya berada di bawah batas yang ditetapkan pembaca, sedangkan jaminan konvergensinya sebagai proses tak berhingga tidak dibuktikan di sini
- **Istilah dan definisi:** Titik tengah adalah rata-rata kedua ujung selang; tabel tanda adalah daftar nilai fungsi pada ujung tiap subselang beserta tandanya; lebar selang adalah selisih ujung kanan dan ujung kirinya
- **Notasi:** titik tengah ditulis m = (a + b)/2; lebar selang sesudah n langkah adalah lebar awalnya dibagi 2 sebanyak n kali; syarat subselang yang dipertahankan ditulis f(a) × f(m) < 0 atau f(m) × f(b) < 0
- **Persamaan atau metode:** pertama hitung titik tengah m = (a + b)/2, lalu evaluasi f(m), kemudian uji tanda hasil kali f(a) × f(m); bila negatif maka akarnya berada di [a; m], selanjutnya ganti ujung kanan dengan m dan ulangi langkah itu, lalu hentikan bila lebar selangnya sudah di bawah toleransi yang diminta
- **Asumsi dan batas:** Fungsi yang dipisah letak akarnya diasumsikan kontinu pada seluruh selang yang dikerjakan, dan penyederhanaan bentuk pecahan yang sering diperlukan sebelum tabel tanda disusun tidak dibahas di sini karena tuntas di: Buku 01 Bab 7
- **Contoh penerapan:** Contoh pertama memisahkan akar f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1,5) = 0,25 sehingga hasil kali f(1) × f(1,5) = −0,25 dan akarnya pindah ke [1; 1,5], lalu f(1,25) = −0,4375 memindahkannya lagi ke [1,25; 1,5]; contoh kedua melanjutkan sampai f(1,4375) = 0,06640625 sehingga untuk toleransi 0,0625 selangnya tinggal [1,375; 1,4375]
- **Kesalahan umum:** mengganti kedua ujung selang sekaligus sehingga akar yang sudah terkurung hilang; berhenti membagi sebelum lebar selangnya mencapai toleransi yang ditetapkan; memakai titik tengah yang nilai fungsinya tidak dievaluasi sehingga tabel tandanya kosong
- **Keterkaitan:** Dugaan numerik dari tabel nilai dua arah yang menjadi pendahulu metode ini disusun pada Bab 1 buku ini, sedangkan pembacaan akar beserta multiplisitasnya dari bentuk kurva polinomial dijelaskan di Buku 01 Bab 20

</details>

<details>
<summary><strong>C. Keberadaan akar real bagi polinomial berderajat ganjil</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menunjukkan bahwa setiap polinomial berderajat ganjil dengan koefisien real pasti memiliki sekurang-kurangnya satu akar real, karena tanda nilainya di kedua ujung yang jauh selalu berlawanan
- **Cakupan:** Perilaku suku berderajat tertinggi di kedua arah, pemilihan selang yang cukup lebar agar tandanya berlawanan, penerapan teorema nilai antara pada selang itu, dan arti kesimpulannya bagi jumlah akar
- **Kedalaman:** Argumen dikerjakan sampai jaminan satu akar real diperoleh, sedangkan penghitungan seluruh akar dan faktorisasi tuntas polinomialnya tidak dikerjakan pada subbab ini
- **Istilah dan definisi:** Derajat polinomial adalah pangkat tertinggi di antara suku-sukunya; suku utama adalah suku berderajat tertinggi itu; akar real adalah bilangan real c yang membuat p(c) = 0
- **Notasi:** polinomialnya ditulis p(x) berderajat n dengan n ganjil; pernyataan keberadaannya ditulis ada c ∈ ℝ sehingga p(c) = 0; tanda kedua ujungnya ditulis p(M) > 0 dan p(−M) < 0 untuk M yang cukup besar
- **Persamaan atau metode:** pertama ambil polinomial p(x) berderajat ganjil, lalu pilih M yang cukup besar sehingga p(M) > 0 dan p(−M) < 0, kemudian uji tanda hasil kalinya yaitu p(−M) × p(M) < 0, selanjutnya terapkan teorema pada selang [−M; M], dan simpulkan ada c dengan p(c) = 0
- **Asumsi dan batas:** Koefisien polinomialnya real dan derajatnya ganjil, sedangkan faktorisasi tuntas atas bilangan real beserta peran pasangan akar kompleks konjugat tidak dibahas di sini karena tuntas di: Buku 01 Bab 6
- **Contoh penerapan:** Contoh pertama memakai p(x) = x³ + 2x + 1 dengan p(−1) = −2 dan p(0) = 1 sehingga akarnya ada di dalam selang tutup [−1; 0], lalu pengecilan memberi p(−0,5) = −0,125 dan p(−0,4) = 0,136 sehingga akarnya berada di [−0,5; −0,4]; contoh kedua memakai q(x) = x³ − 3x + 1 dengan q(0) = 1 dan q(1) = −1 untuk selang [0; 1]
- **Kesalahan umum:** menyimpulkan bahwa akar realnya tepat satu padahal teorema hanya menjamin sekurang-kurangnya satu; memakai polinomial berderajat genap lalu mengharap tanda kedua ujungnya berlawanan; memilih selang yang terlalu sempit sehingga kedua ujungnya bertanda sama dan teoremanya tidak dapat dipakai
- **Keterkaitan:** Syarat selang tertutup dan arti pergantian tanda yang dipakai di sini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan pengertian derajat, suku, dan koefisien polinomial dijelaskan di Buku 01 Bab 5

</details>

<details>
<summary><strong>D. Kegagalan teorema ketika kekontinuan terputus di tengah selang</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menunjukkan bahwa pergantian tanda saja tidak cukup, karena tanpa kekontinuan di dalam selang kesimpulan teorema dapat gagal total walaupun kedua ujungnya bertanda lawan
- **Cakupan:** Dua contoh penyangkal berupa fungsi yang tidak terdefinisi di tengah selang dan fungsi yang aturannya meloncat, lalu penelusuran syarat mana yang gagal pada masing-masing contoh itu
- **Kedalaman:** Kegagalan ditunjukkan dengan menghitung nilai kedua ujung dan memeriksa keabsahan fungsi di antara keduanya, tanpa penggolongan lengkap seluruh jenis kecacatan yang mungkin
- **Istilah dan definisi:** Penyangkal adalah contoh yang memenuhi sebagian syarat tetapi tidak menghasilkan kesimpulan teorema; terputus di tengah selang berarti ada titik di dalam (a; b) tempat fungsi tidak kontinu atau tidak terdefinisi
- **Notasi:** selang yang dipakai tetap [a; b] dengan a < b; kegagalannya ditandai oleh tidak adanya c di dalam (a; b) dengan f(c) = 0 walaupun f(a) × f(b) < 0 tetap terpenuhi
- **Persamaan atau metode:** pertama tulis fungsi penyangkalnya beserta selangnya, lalu hitung f(a) dan f(b) dan pastikan hasil kalinya negatif, kemudian cari titik di dalam selang tempat fungsi itu tidak terdefinisi atau meloncat, selanjutnya uji apakah ada c dengan f(c) = 0, dan simpulkan syarat mana yang tidak dipenuhi
- **Asumsi dan batas:** Kedua contoh penyangkalnya memakai fungsi yang sudah dikenal pembaca, dan kepastian selang bersarang yang menjadi landasan teorema ini tidak dibahas di sini karena tuntas di: Buku 35 Bab 3
- **Contoh penerapan:** Contoh pertama memakai g(x) = 1/x pada selang tutup [−1; 1] dengan g(−1) = −1 dan g(1) = 1 sehingga hasil kalinya −1, tetapi g tidak terdefinisi di x = 0 dan karenanya tidak punya akar; contoh kedua memakai fungsi yang bernilai −1 untuk x < 0 dan bernilai 1 untuk x ≥ 0 pada selang yang sama
- **Kesalahan umum:** memakai pergantian tanda sebagai satu-satunya pemeriksaan lalu menyimpulkan akarnya pasti ada; memilih contoh penyangkal yang ternyata kontinu sehingga kegagalannya tidak tampak; lupa memeriksa apakah fungsinya terdefinisi di setiap titik dalam selang yang diuji
- **Keterkaitan:** Pola menolak sebuah klaim dengan menunjukkan syarat yang gagal dipenuhi mengikuti cara kerja Bab 4 buku ini, sedangkan notasi kurung kurawal untuk fungsi yang aturannya berganti dijelaskan di Buku 01 Bab 18

</details>

<details>
<summary><strong>E. Kasus batas: akar ganda dan tabel tanda yang tidak berubah</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menyadarkan pembaca bahwa teorema nilai antara bekerja satu arah saja, sehingga tidak adanya pergantian tanda belum berarti tidak ada akar di dalam selang yang diperiksa
- **Cakupan:** Akar bermultiplisitas genap sebagai sumber kegagalan pembacaan tanda, bentuk kurva yang menyinggung sumbu tanpa memotongnya, dan cara lain yang harus dipakai untuk menemukan akar semacam itu
- **Kedalaman:** Kasus ini dikerjakan sampai pembaca mengenali tandanya pada tabel dan menyadari batas metode bagi dua, tanpa penurunan rumus umum multiplisitas sebuah akar polinomial
- **Istilah dan definisi:** Akar ganda adalah akar yang faktornya muncul lebih dari sekali pada faktorisasi; multiplisitas genap membuat kurva menyinggung sumbu; tabel tanda yang tidak berubah berarti kedua ujung subselang bertanda sama
- **Notasi:** akar ganda ditulis dari faktor (x − c)² sehingga fungsinya h(x) = (x − c)²; kedua ujung selangnya memberi h(a) > 0 dan h(b) > 0 walaupun di tengahnya h(c) = 0
- **Persamaan atau metode:** pertama tulis fungsinya sebagai kuadrat sempurna h(x) = (x − c)², lalu hitung nilai kedua ujung selangnya, kemudian perhatikan bahwa keduanya positif sehingga hasil kalinya tidak negatif, selanjutnya uji titik di tengahnya yaitu h(c) = 0, dan simpulkan bahwa metode bagi dua tidak akan pernah menemukan akar itu
- **Asumsi dan batas:** Fungsi yang dipakai tetap kontinu sehingga teoremanya tidak dilanggar sama sekali, dan uji akar rasional untuk menemukan akar semacam itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 5
- **Contoh penerapan:** Contoh pertama memakai h(x) = (x − 1)² pada selang tutup [0; 2] dengan h(0) = 1 dan h(2) = 1 sehingga hasil kalinya 1 dan positif, padahal h(1) = 0 tepat di tengahnya; contoh kedua memeriksa h(0,5) = 0,25 dan h(1,5) = 0,25 untuk menunjukkan bahwa setiap subselang yang memuat akar ganda tetap bertanda sama
- **Kesalahan umum:** menyimpulkan tidak ada akar hanya karena tabel tandanya tidak berubah; menghapus akar ganda dari daftar penyelesaian karena tidak terlihat pada pemisahan letak; mengira metode bagi dua selalu menemukan setiap akar yang benar-benar ada di dalam selang
- **Keterkaitan:** Tabel tanda pada ujung subselang yang tidak berubah ini adalah tabel yang sama dengan yang disusun di Subbab B di bab ini, sedangkan arti multiplisitas genap terhadap bentuk kurva dijelaskan di Buku 01 Bab 20

</details>

</details>

<details>
<summary><strong>Bab 9: Kekontinuan satu titik dan klasifikasi diskontinuitas</strong></summary>

**Catatan:** Kekontinuan di sebuah titik ditegaskan sebagai kesamaan antara limit dan nilai fungsi, lalu kecacatan digolongkan menurut syarat mana dari tiga syarat itu yang gagal dipenuhi. Pembaca mampu menguji tiga syarat kekontinuan pada titik yang diberikan, memisahkan kecacatan yang dapat dihapus dari yang tidak dapat dihapus, serta membaca keduanya pada kurva maupun pada rumus. Kekontinuan per operasi fungsi dan kekontinuan keluarga fungsi elementer belum dikerjakan di bab ini.

<details>
<summary><strong>A. Tiga syarat kekontinuan di satu titik dan cara mengujinya</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menetapkan kekontinuan di satu titik sebagai kesamaan antara limit fungsi dan nilai fungsinya di titik itu, lalu memberi urutan pengujian tiga syarat yang dapat dijalankan pada rumus apa pun
- **Cakupan:** Ketiga syarat itu satu per satu, urutan pemeriksaannya yang paling hemat, contoh kegagalan tiap syarat, dan penegasan bahwa kekontinuan selalu bersifat setempat pada satu titik
- **Kedalaman:** Pengujian dikerjakan sampai keputusan kontinu atau tidak kontinu diperoleh beserta syarat yang gagal, sedangkan pembuktian kekontinuan langsung dari definisi epsilon-delta tidak diulang
- **Istilah dan definisi:** Kontinu di titik a berarti ketiga syarat terpenuhi; nilai fungsi di a ditulis f(a); limit dua sisinya adalah nilai yang didekati dari kiri dan dari kanan; kecacatan adalah kegagalan salah satu syarat
- **Notasi:** ketiga syaratnya ditulis f(a) terdefinisi, lalu limit dua sisinya ada dan bernilai L, kemudian L = f(a); kegagalan syarat terakhirnya ditulis limit dua sisi ≠ f(a)
- **Persamaan atau metode:** pertama periksa apakah f(a) terdefinisi, lalu hitung limit dua sisinya dengan mendekati a dari kiri dan dari kanan, kemudian bandingkan keduanya yaitu apakah limit itu = f(a), selanjutnya uji tiap syarat satu per satu bila hasilnya tidak sama, dan simpulkan syarat mana yang gagal dipenuhi
- **Asumsi dan batas:** Fungsi yang diuji adalah fungsi satu peubah real bernilai real, dan penentuan domain keabsahan tempat fungsi semacam itu terdefinisi tidak dibahas di sini karena tuntas di: Buku 01 Bab 7
- **Contoh penerapan:** Contoh pertama menguji f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1,1) = 2,1 dan f(0,9) = 1,9 sehingga limitnya 2 tetapi f(1) tidak terdefinisi dan syarat pertama gagal; contoh kedua menguji g(x) = x² di a = 2 untuk fungsi yang memenuhi ketiganya karena g(2) = 4 dan limitnya juga 4
- **Kesalahan umum:** menghitung limitnya lebih dulu tanpa memeriksa apakah nilai fungsinya di titik itu terdefinisi; menganggap kekontinuan di satu titik sebagai kekontinuan pada seluruh selang; menyamakan keberadaan limit dengan kekontinuan padahal syarat ketiganya bisa gagal
- **Keterkaitan:** Limit dua sisi yang menjadi bahan syarat kedua diperoleh dari limit kiri dan limit kanan yang ditetapkan pada Bab 3 buku ini, sedangkan penentuan domain alami sebuah fungsi dari penyebut dan akarnya dijelaskan di Buku 01 Bab 11

</details>

<details>
<summary><strong>B. Diskontinuitas terhapuskan dan pengisian lubang pada kurva</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Mengenali kecacatan yang masih dapat diperbaiki, yaitu lubang pada kurva yang timbul dari faktor sekutu, lalu menunjukkan cara mengisinya agar fungsinya menjadi kontinu di titik itu
- **Cakupan:** Ciri aljabar lubang pada fungsi pecahan, koordinat titik yang hilang, pengisian nilai fungsi agar syarat terakhir terpenuhi, dan perubahan bentuk kurva sesudah pengisian itu
- **Kedalaman:** Pengisian lubang dikerjakan sampai fungsi barunya kontinu di titik itu, sedangkan pembahasan apakah fungsi baru tersebut sama dengan fungsi asalnya di luar titik itu tidak dikerjakan
- **Istilah dan definisi:** Diskontinuitas terhapuskan adalah kecacatan yang hilang begitu nilai fungsi di satu titik ditentukan ulang; lubang adalah titik yang koordinatnya muncul pada bentuk tersederhana tetapi tidak pada fungsi asal
- **Notasi:** lubang di x = a ditulis sebagai titik (a; L) dengan L adalah limit f(x) ketika x menuju a; fungsi hasil pengisian dinyatakan dengan syarat tambahan f(a) = L
- **Persamaan atau metode:** pertama sederhanakan fungsinya dengan membatalkan faktor sekutu, lalu hitung limit bentuk tersederhana itu di titik lubangnya, kemudian tetapkan nilai baru f(a) = L, selanjutnya uji ketiga syarat kekontinuan pada fungsi yang sudah diisi, dan simpulkan bahwa kecacatannya terhapus
- **Asumsi dan batas:** Pembatalan faktor sekutu hanya sah bila disertai syarat domain yang dicatat, dan pola faktorisasi yang dipakai untuk menemukan faktor sekutu itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 6
- **Contoh penerapan:** Contoh pertama mengisi lubang f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1) = 2 sehingga fungsi barunya kontinu dan cocok dengan f(1,01) = 2,01 serta f(0,9) = 1,9; contoh kedua memakai h(x) = (x² − 4)/(x − 2) untuk lubang di x = 2 yang koordinatnya (2; 4) karena h(2,1) = 4,1 dan h(1,9) = 3,9
- **Kesalahan umum:** mengisi lubang dengan nilai sembarang yang tidak sama dengan limitnya sehingga kecacatannya berpindah jenis; menyatakan fungsi hasil pengisian sama dengan fungsi asal di seluruh domain; membatalkan faktor sekutu tanpa menuliskan syarat domain yang menyertainya
- **Keterkaitan:** Bentuk 0/0 yang menjadi sumber lubang ini diselesaikan dengan teknik yang dibangun pada Bab 5 buku ini, sedangkan titik lubang terhapuskan pada fungsi rasional dibahas tersendiri di Buku 01 Bab 21

</details>

<details>
<summary><strong>C. Kekontinuan dari kiri dan dari kanan sebagai syarat terpisah</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memisahkan kekontinuan menjadi dua arah sehingga pembaca dapat memutuskan fungsi yang hanya kontinu dari kiri atau hanya dari kanan pada sebuah titik, terutama di ujung domain
- **Cakupan:** Pengertian kontinu kiri dan kontinu kanan, hubungan keduanya dengan kekontinuan dua sisi, penerapannya pada titik ujung domain, dan contoh fungsi yang memenuhi satu arah saja
- **Kedalaman:** Kedua arah diuji sampai keputusan diperoleh untuk satu titik, sedangkan penggabungan hasilnya menjadi domain kekontinuan sebuah fungsi tidak dikerjakan pada subbab ini
- **Istilah dan definisi:** Kontinu dari kiri di a berarti limit kiri sama dengan f(a); kontinu dari kanan berarti limit kanan sama dengan f(a); titik ujung domain hanya dapat didekati dari satu arah
- **Notasi:** limit kiri dan limit kanan ditulis terpisah sebagai dua nilai; syarat kontinu kiri ditulis limit kiri = f(a); syarat kontinu dua sisi ditulis limit kiri = limit kanan = f(a)
- **Persamaan atau metode:** pertama tentukan arah pendekatan yang tersedia di titik itu, lalu hitung limit dari arah kiri dan dari arah kanan secara terpisah, kemudian bandingkan masing-masing dengan f(a), selanjutnya uji apakah kedua kesamaan itu terpenuhi sekaligus, dan simpulkan fungsi itu kontinu kiri, kontinu kanan, atau kontinu dua sisi
- **Asumsi dan batas:** Nilai mutlak dan selang dipakai sebagai bahasa wilayah pendekatan, dan penafsiran nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2
- **Contoh penerapan:** Contoh pertama memakai fungsi yang bernilai x² untuk x < 1 dan 3 − x untuk x ≥ 1 di titik a = 1 dengan limit kiri 1, limit kanan 2, dan f(1) = 2 sehingga fungsi itu kontinu dari kanan saja; contoh kedua memeriksa f(0,9) = 0,81 dan f(1,1) = 1,9 untuk menunjukkan kedua sisinya mendekati nilai yang berbeda
- **Kesalahan umum:** menyebut sebuah fungsi kontinu di titik ujung domain tanpa memeriksa arah pendekatan yang tersedia; memakai limit dua sisi pada titik yang hanya dapat didekati dari satu arah; menganggap kecocokan satu sisi saja sudah cukup untuk menyatakan kekontinuan
- **Keterkaitan:** Ketiga syarat yang dipecah menjadi dua arah ini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan evaluasi fungsi sepotong tepat di titik percabangannya dijelaskan di Buku 01 Bab 18

</details>

<details>
<summary><strong>D. Klasifikasi kecacatan pada fungsi yang aturannya berubah</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memberi penggolongan yang dapat dipakai atas kecacatan sebuah fungsi yang aturannya berubah di satu titik, sehingga pembaca dapat menyebut jenisnya dan bukan hanya menyatakan tidak kontinu
- **Cakupan:** Dua keluarga besar kecacatan yaitu yang dapat dihapus dan yang tidak dapat dihapus, ciri pembedanya pada limit satu sisi, contoh dari fungsi bercabang, dan cara melaporkan jenisnya
- **Kedalaman:** Penggolongan dikerjakan pada fungsi yang aturannya berubah di satu titik saja, tanpa pendaftaran seluruh jenis kecacatan yang mungkin muncul pada fungsi sembarang
- **Istilah dan definisi:** Kecacatan yang dapat dihapus adalah kegagalan syarat pertama atau ketiga ketika limitnya tetap ada; kecacatan yang tidak dapat dihapus adalah kegagalan syarat kedua karena kedua limit satu sisinya berbeda
- **Notasi:** jenis kecacatannya diputuskan dari pasangan limit satu sisi; keduanya ada dan sama menandakan lubang, keduanya ada dan berbeda menandakan loncatan, dan salah satunya tidak ada menandakan perilaku tanpa batas
- **Persamaan atau metode:** pertama tulis aturan tiap wilayah beserta syaratnya, lalu hitung limit kiri dan limit kanan di titik pergantian, kemudian bandingkan keduanya dengan nilai f(a), selanjutnya uji apakah limit dua sisinya ada, dan simpulkan jenis kecacatannya menurut hasil perbandingan itu
- **Asumsi dan batas:** Notasi kurung kurawal dan aturan per wilayah diterima sebagai bahan baca yang sudah dikenal, dan cara membaca notasi itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 18
- **Contoh penerapan:** Contoh pertama menggolongkan f(x) = (x² − 4)/(x − 2) di a = 2 sebagai kecacatan yang dapat dihapus karena limitnya 4 sesuai f(2,1) = 4,1 dan f(1,9) = 3,9 tetapi f(2) tidak ada karena domain fungsinya mengecualikan x = 2; contoh kedua menggolongkan fungsi lantai di a = 1 sebagai loncatan karena limit kirinya 0, limit kanannya 1, dan f(1) = 1
- **Kesalahan umum:** menyatakan sebuah fungsi tidak kontinu tanpa menyebut jenis kecacatannya sehingga informasinya tidak dapat dipakai; menggolongkan lubang sebagai loncatan karena keduanya sama-sama tampak terputus pada gambar; memeriksa nilai fungsi saja tanpa menghitung kedua limit satu sisinya
- **Keterkaitan:** Pemisahan kekontinuan menjadi dua arah yang menjadi alat penggolongan ini dibangun di Subbab C di bab ini, sedangkan perbedaan antara lubang dan penyebut yang nol tanpa faktor sekutu dijelaskan di Buku 01 Bab 21

</details>

<details>
<summary><strong>E. Kasus batas: fungsi Thomae dan kekontinuan di titik irasional</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menguji seluruh pengertian kekontinuan pada satu fungsi yang perilakunya berlawanan dengan intuisi, yaitu kontinu di setiap titik irasional dan terputus di setiap titik rasional
- **Cakupan:** Aturan fungsi Thomae pada pecahan bentuk paling sederhana, nilainya di titik rasional dan di titik irasional, alasan kekontinuannya di titik irasional, dan sebab kegagalannya di titik rasional
- **Kedalaman:** Kasus ini dikerjakan sampai pembaca dapat menjelaskan alasan kedua perilaku itu dengan bahasa lingkungan dan epsilon, tanpa penulisan bukti epsilon-delta yang lengkap
- **Istilah dan definisi:** Fungsi Thomae bernilai satu dibagi q pada x = p/q yang sudah paling sederhana dan bernilai 0 pada x irasional; bentuk paling sederhana berarti p dan q tidak punya faktor sekutu
- **Notasi:** aturannya ditulis f(x) = 1/q untuk x = p/q paling sederhana dan f(x) = 0 untuk x irasional; nilai di bilangan bulat ditulis f(n) = 1 karena penyebutnya tinggal q = 1
- **Persamaan atau metode:** pertama sederhanakan pecahan yang menjadi masukan, lalu tetapkan penyebut q dari bentuk paling sederhananya, kemudian hitung f(x) = 1/q untuk masukan rasional dan f(x) = 0 untuk masukan irasional, selanjutnya uji nilai di sekitar titik yang diperiksa, dan simpulkan perilakunya dari mengecilnya nilai yang mungkin
- **Asumsi dan batas:** Penyederhanaan pecahan ke bentuk paling sederhana dianggap sudah dapat dilakukan, dan teknik penyederhanaannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7
- **Contoh penerapan:** Contoh pertama menghitung f(3/4) = 0,25 dan f(7/12) = 0,08333333 untuk masukan rasional, lalu f(2/4) = 0,5 karena pecahan itu wajib disederhanakan lebih dulu menjadi 1/2; contoh kedua membandingkan f(9/3) = 1 karena penyebutnya tinggal satu dengan nilai 0 yang berlaku untuk masukan irasional misalnya pada 1 dibagi √2 yang hampiran desimalnya 0,70710678
- **Kesalahan umum:** menghitung nilai fungsi Thomae dari pecahan yang belum disederhanakan sehingga penyebutnya keliru; mengira fungsi yang terputus di banyak titik tidak mungkin kontinu di titik mana pun; menyamakan nilai 0 di titik irasional dengan ketiadaan nilai fungsi di titik itu
- **Keterkaitan:** Bahasa lingkungan dan epsilon yang dipakai untuk menjelaskan perilaku fungsi ini adalah bahasa yang ditetapkan pada Bab 2 buku ini, sedangkan kerapatan bilangan rasional di antara bilangan real dijelaskan di Buku 35 Bab 1

</details>

</details>

<details>
<summary><strong>Bab 10: Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak</strong></summary>

**Catatan:** Kecacatan yang lahir ketika aturan fungsi berganti di sebuah titik diperiksa satu per satu, yaitu besarnya loncatan antara dua sisi, fungsi sepotong bersyarat, dan sudut pada grafik nilai mutlak. Pembaca dapat menghitung besar loncatan dari dua limit satu sisi, menuliskan aturan tiap wilayah dengan syarat yang tepat, serta memutuskan apakah sebuah titik sudut masih kontinu meskipun limit kemiringannya tidak ada. Notasi kurung kurawal dan grafik fungsi lantai maupun fungsi atap diterima sebagai bahan baca yang sudah tersedia.

<details>
<summary><strong>A. Besar loncatan dan cara menghitungnya dari dua limit satu sisi</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memberi ukuran tunggal bagi kecacatan yang tidak dapat dihapus, yaitu selisih antara limit kanan dan limit kiri, sehingga pembaca dapat menyatakan besarnya loncatan sebagai sebuah bilangan
- **Cakupan:** Pengertian besar loncatan sebagai selisih dua limit satu sisi, cara menghitungnya, tafsiran tandanya sebagai arah loncatan, dan pembedaannya dari titik yang tidak meloncat sama sekali
- **Kedalaman:** Perhitungan dikerjakan sampai besarnya loncatan berupa angka, sedangkan penggolongan kecacatannya sendiri tidak diulang karena sudah ditetapkan pada subbab terdahulu di bab ini
- **Istilah dan definisi:** Loncatan adalah kecacatan yang kedua limit satu sisinya ada tetapi tidak sama; besar loncatan adalah selisih limit kanan dikurangi limit kiri; titik tanpa loncatan memberi selisih nol
- **Notasi:** limit kiri dan limit kanan ditulis terpisah di titik a; besar loncatannya ditulis sebagai selisih keduanya dan diberi tanda; loncatan yang naik bernilai positif dan yang turun bernilai negatif
- **Persamaan atau metode:** pertama hitung limit kiri di titik yang diperiksa, lalu hitung limit kanannya, kemudian kurangkan keduanya yaitu besar loncatan = limit kanan − limit kiri, selanjutnya uji tanda selisih itu untuk menentukan arah loncatannya, dan simpulkan apakah titiknya meloncat atau tidak dari besar yang diperoleh
- **Asumsi dan batas:** Kedua limit satu sisi dianggap berhingga, dan notasi serta grafik fungsi lantai yang menjadi contoh utamanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18
- **Contoh penerapan:** Contoh pertama menghitung besar loncatan fungsi lantai di x = 2 dengan limit kiri 1 dan limit kanan 2 sehingga selisihnya 1 untuk loncatan yang naik; contoh kedua memeriksa titik x = 2,5 pada fungsi yang sama dan memperoleh limit kiri 2 serta limit kanan 2 sehingga selisihnya 0 dan titiknya tidak meloncat
- **Kesalahan umum:** menghitung besar loncatan sebagai selisih nilai fungsi dan bukan sebagai selisih kedua limit satu sisinya; melupakan tanda selisihnya sehingga arah loncatan tidak terbaca; menyatakan sebuah titik meloncat padahal kedua limit satu sisinya sama
- **Keterkaitan:** Limit kiri dan limit kanan yang menjadi bahan perhitungannya ditetapkan pada Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai sebuah jarak dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Fungsi sepotong dua aturan pada titik pergantian</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menerapkan perhitungan loncatan pada fungsi yang aturannya berganti di satu titik, sehingga pembaca dapat memutuskan kekontinuannya dan menyebutkan besar ketidakcocokan kedua sisinya
- **Cakupan:** Pembacaan notasi dua aturan beserta syarat wilayahnya, evaluasi tepat di titik pergantian, perhitungan kedua limit satu sisi dari aturan yang berbeda, dan keputusan akhirnya
- **Kedalaman:** Pemeriksaan dikerjakan pada fungsi dengan dua aturan saja, sedangkan keluarga fungsi yang aturannya berganti lebih dari sekali tidak dikerjakan pada subbab ini
- **Istilah dan definisi:** Fungsi sepotong adalah fungsi yang aturannya bergantung pada wilayah masukan; titik pergantian adalah batas antara dua wilayah itu; aturan yang memuat titik pergantian menentukan nilai fungsinya
- **Notasi:** kedua aturannya ditulis dengan syarat wilayah masing-masing; titik pergantiannya ditulis x = a; nilai fungsinya di titik itu diambil dari aturan yang syaratnya memuat titik tersebut
- **Persamaan atau metode:** pertama tulis kedua aturan beserta syarat wilayahnya, lalu tentukan aturan mana yang berlaku tepat di titik pergantian, kemudian hitung limit kiri dari aturan sebelah kiri dan limit kanan dari aturan sebelah kanan, selanjutnya uji kesamaannya dengan nilai f(a), dan simpulkan kontinu atau meloncat beserta besarnya
- **Asumsi dan batas:** Tiap aturan hanya berlaku pada wilayahnya sendiri, dan cara menetapkan wilayah itu dari sebuah pertidaksamaan tidak dibahas di sini karena tuntas di: Buku 01 Bab 3
- **Contoh penerapan:** Contoh pertama memakai fungsi bernilai x + 1 untuk x < 2 dan 7 − x untuk x ≥ 2 dengan limit kiri 3, limit kanan 5, dan f(2) = 5 sehingga loncatannya 2 dan fungsinya kontinu dari kanan saja; contoh kedua memeriksa f(1,9) = 2,9 dan f(2,1) = 4,9 untuk menunjukkan kedua sisi mendekati nilai yang berlainan
- **Kesalahan umum:** mengevaluasi titik pergantian dengan aturan wilayah sebelah kiri padahal syaratnya memuat wilayah kanan; menghitung kedua limit satu sisi dari aturan yang sama sehingga loncatannya tampak nol; menuliskan syarat wilayah yang tumpang tindih sehingga nilai fungsinya menjadi ganda
- **Keterkaitan:** Tiga syarat yang diuji pada titik pergantian ini adalah syarat yang sama dengan yang dipakai pada Bab 9 buku ini, sedangkan notasi kurung kurawal untuk aturan per wilayah dijelaskan di Buku 01 Bab 18

</details>

<details>
<summary><strong>C. Nilai mutlak sebagai sumber sudut dan loncatan kemiringan</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Membedakan dua perkara yang sering tertukar, yaitu fungsi yang tetap kontinu di sebuah titik tetapi kemiringannya meloncat di titik itu sehingga grafiknya membentuk sudut
- **Cakupan:** Nilai mutlak sebagai fungsi sepotong, titik sudut pada grafiknya, kekontinuan yang tetap terpenuhi di titik itu, dan loncatan kemiringan yang membuat turunannya tidak ada
- **Kedalaman:** Pemeriksaan dikerjakan sampai pembaca dapat menyatakan titik sudutnya kontinu tetapi tidak mulus, sedangkan pengertian turunan sebagai sebuah limit tidak diturunkan di sini
- **Istilah dan definisi:** Titik sudut adalah titik tempat grafik berbelok tajam karena kemiringan kedua sisinya berbeda; nilai mutlak mengubah setiap masukan negatif menjadi positif; kemiringan adalah rasio perubahan nilai terhadap perubahan masukan
- **Notasi:** nilai mutlak ditulis |x| dengan dua aturan yaitu −x untuk x < 0 dan x untuk x ≥ 0; kemiringan kiri dan kemiringan kanan di titik sudut ditulis sebagai dua bilangan yang berlawanan tanda
- **Persamaan atau metode:** pertama tulis nilai mutlak sebagai fungsi sepotong dengan dua aturan, lalu hitung nilai fungsinya di titik sudut yaitu |0| = 0, kemudian bandingkan dengan kedua limit satu sisinya yang keduanya juga 0, selanjutnya uji kemiringan kiri dan kanan di titik itu, dan simpulkan bahwa fungsinya kontinu tetapi kemiringannya meloncat
- **Asumsi dan batas:** Pengertian kemiringan sebagai rasio perubahan diterima sebagai bahan yang sudah dikenal, dan penurunannya dari dua titik pada sebuah garis tidak dibahas di sini karena tuntas di: Buku 01 Bab 8
- **Contoh penerapan:** Contoh pertama memeriksa |x| di x = 0 dengan nilai fungsi 0, limit kiri 0, dan limit kanan 0 sehingga kontinu, tetapi kemiringan kirinya −1 dan kemiringan kanannya 1 untuk selisih 2; contoh kedua memeriksa |x − 2| di x = 2 yang juga bersudut di titik itu karena kemiringannya berpindah dari −1 ke 1
- **Kesalahan umum:** menyatakan fungsi nilai mutlak tidak kontinu di titik sudut karena gambarnya tampak patah; menyamakan loncatan kemiringan dengan loncatan nilai fungsi; mengira setiap fungsi yang bersudut pasti gagal memenuhi syarat kekontinuan
- **Keterkaitan:** Perhitungan selisih dua nilai satu sisi yang dipakai untuk menyatakan loncatan kemiringan ini mengikuti cara Subbab A di bab ini, sedangkan ketiadaan turunan di sebuah titik sudut dijelaskan di Buku 04 Bab 1

</details>

<details>
<summary><strong>D. Fungsi tangga dan keluarga loncatan yang berulang</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Memperlihatkan bahwa loncatan tidak selalu tunggal, karena ada fungsi yang meloncat berulang kali dengan ukuran yang sama sehingga kecacatannya membentuk sebuah keluarga
- **Cakupan:** Fungsi tangga sebagai pengulangan loncatan pada jarak yang teratur, cara menentukan letak tiap titik loncatannya, ukuran loncatannya, dan akibatnya terhadap kekontinuan di titik lain
- **Kedalaman:** Pemeriksaan dikerjakan pada satu keluarga fungsi tangga dengan jarak loncatan yang tetap, sedangkan keluarga yang jarak loncatannya mengecil tidak dikerjakan pada subbab ini
- **Istilah dan definisi:** Fungsi tangga adalah fungsi yang nilainya tetap pada tiap wilayah lalu meloncat di batas wilayah itu; jarak antar loncatan adalah selisih dua titik loncatan yang berurutan; ukuran tiap loncatannya sama
- **Notasi:** letak loncatan fungsi lantai dari 2x ditulis pada kelipatan 0,5; ukuran tiap loncatannya ditulis sebagai selisih dua nilai utuh yang berurutan yaitu 1
- **Persamaan atau metode:** pertama tulis aturan fungsi tangganya, lalu tentukan himpunan titik tempat aturannya berganti, kemudian hitung limit kiri dan limit kanan di salah satu titik itu sehingga selisihnya = 1, selanjutnya uji apakah selisih yang sama muncul di setiap titik loncatan, dan simpulkan ukuran serta jarak yang berlaku bagi seluruh keluarganya
- **Asumsi dan batas:** Loncatan yang berulang ini dianggap teratur dengan jarak yang tetap, dan sifat keteraturan yang membuat polanya berulang tidak dibahas di sini karena tuntas di: Buku 01 Bab 14
- **Contoh penerapan:** Contoh pertama memakai fungsi lantai dari 2x yang meloncat di x = 0,5 lalu 1 lalu 1,5 lalu 2 dengan ukuran 1 di tiap titiknya, dan di x = 1 limit kirinya 1 serta limit kanannya 2 untuk selisih 1; contoh kedua membandingkannya dengan fungsi lantai biasa yang meloncat hanya di bilangan bulat sehingga jaraknya 1
- **Kesalahan umum:** menganggap fungsi tangga hanya punya satu titik loncatan karena gambar yang tersedia terlalu sempit; menghitung ukuran loncatan dari nilai fungsi dan bukan dari selisih kedua limit satu sisinya; menyatakan fungsi tangga tidak kontinu di setiap titik padahal ia kontinu di dalam tiap wilayahnya
- **Keterkaitan:** Pemeriksaan di satu titik pergantian yang kemudian diulang pada seluruh keluarga ini mengikuti cara Subbab B di bab ini, sedangkan alat yang memastikan sebuah fungsi selalu naik sehingga tiap loncatannya positif dijelaskan di Buku 06 Bab 3

</details>

<details>
<summary><strong>E. Kasus batas: fungsi signum di titik nol</strong></summary>

**Catatan:**

**Brief:**
- **Tujuan:** Menguji sebuah fungsi yang loncatannya sebesar mungkin untuk nilainya yang terbatas, dan menunjukkan bahwa memberi nilai di titik nol tidak menghapus kecacatannya
- **Cakupan:** Aturan fungsi signum pada tiga wilayah, kedua limit satu sisinya di titik nol, nilai yang ditetapkan di titik itu, dan alasan kecacatannya tetap tidak dapat dihapus
- **Kedalaman:** Kasus ini dikerjakan sampai pembaca dapat memutuskan jenis kecacatannya dan menyadari bahwa pengisian nilai tidak menolong, tanpa pembahasan fungsi tanda pada bentuk lain
- **Istilah dan definisi:** Fungsi signum bernilai −1 untuk masukan negatif, bernilai 0 di titik nol, dan bernilai 1 untuk masukan positif; ia disebut juga fungsi tanda; loncatannya di titik nol berukuran 2
- **Notasi:** aturannya ditulis tiga baris dengan syarat wilayah x < 0, x = 0, dan x > 0; untuk x ≠ 0 fungsinya dapat ditulis sebagai nilai mutlak x dibagi x; kedua limit satu sisinya ditulis −1 dan 1
- **Persamaan atau metode:** pertama tulis ketiga aturan fungsi signum beserta syarat wilayahnya, lalu hitung limit kiri di titik nol yang bernilai −1, kemudian hitung limit kanan yang bernilai 1, selanjutnya uji selisih keduanya yaitu 1 − (−1) = 2, dan simpulkan bahwa kecacatannya berupa loncatan yang tidak dapat dihapus
- **Asumsi dan batas:** Nilai mutlak dipakai untuk menuliskan fungsi ini dalam satu rumus, dan sifat nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2
- **Contoh penerapan:** Contoh pertama memeriksa fungsi signum di x = 0 dengan limit kiri −1, limit kanan 1, dan nilai fungsi 0 sehingga selisih kedua sisinya 2 untuk loncatan yang tidak terhapus; contoh kedua memeriksa x = 2,5 dan x = −2,5 yang masing-masing memberi nilai 1 dan −1 sehingga fungsinya tetap di dalam tiap wilayahnya
- **Kesalahan umum:** mengira penetapan nilai 0 di titik nol sudah membuat fungsi signum kontinu di sana; menyebut loncatan berukuran 2 sebagai kecacatan yang dapat dihapus karena nilainya terbatas; menulis fungsi signum sebagai nilai mutlak dibagi x tanpa mengecualikan titik nol dari domainnya
- **Keterkaitan:** Penggolongan kecacatan yang menempatkan kasus ini sebagai sebuah loncatan mengikuti penggolongan pada Bab 9 buku ini, sedangkan sifat fungsi signum sebagai fungsi ganjil dijelaskan di Buku 01 Bab 14

</details>

</details>

