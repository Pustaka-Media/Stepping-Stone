# Polinomial: Akar, Faktorisasi, dan Teorema Dasar Polinomial

<details>
<summary><strong>Bab 1: Polinomial sebagai objek: istilah dan kategori</strong></summary>

**Catatan:** Bab ini menatap polinomial bukan sebagai bahan persamaan (urusan Buku 03) melainkan sebagai objek berdiri sendiri: satu ekspresi dengan pangkat bilangan bulat tidak negatif, aturan penulisan baku, dan seluruh istilah — suku, koefisien, derajat — yang akan dipakai di setiap bab sesudahnya; karena itu definisi dan pembacaan bentuk dipasang dulu, sebelum operasi apa pun diijinkan.

<details>
<summary><strong>A. Definisi dan syarat pangkat</strong></summary>

**Catatan:** Polinomial didefinisikan lewat satu syarat tegas: pangkat variabelnya bilangan bulat tidak negatif — dari syarat inilah bentuk seperti 1/x atau √x langsung tersingkir, dan seluruh cakupan buku (pembagian, teorema sisa, teorema dasar) hanya menyentuh bentuk yang lolos syarat ini.

**Brief:**
- **Tujuan:** Pembaca mengenali polinomial dari syarat pangkatnya dan menyingkirkan bentuk yang bukan polinomial.
- **Poin bahasan:** definisi: aₙxⁿ + … + a₁x + a₀ dengan n bilangan bulat ≥ 0; menyingkirkan 1/x = x⁻¹ (pangkat negatif), √x = x^(1/2) (pecahan), |x| (bukan pangkat sama sekali); istilah: pangkat/derajat, koefisien bilangan (boleh negatif/pecahan); satu variabel pada seluruh buku; peran konstanta sebagai polinomial derajat 0.
- **Definisi & notasi:** polinomial (satu variabel) — jumlah suku aₖxᵏ dengan k bilangan bulat ≥ 0; suku — bagian bertanda satu kali pangkat; koefisien — bilangan di depan variabel.
- **Rumus & prosedur:** bentuk umum: P(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀; prosedur menilai: ganti x dengan bilangan → kerjakan pangkat dulu → kalikan koefisien → jumlahkan.
- **Contoh & latihan:** tentukan mana polinomial: x³ − 2x; 4 − 7x²; 3x^(−2) + x; √(x) + 1; 5. hitung P(−2) untuk P(x) = x³ − 4x + 1.
- **Batas & asumsi:** satu variabel; pangkat bulat ≥ 0; koefisien real.
- **Keterkaitan:** menyambung ekspresi Buku 01 ke objek bernama di buku ini.

</details>

<details>
<summary><strong>B. Suku, koefisien, dan koefisien pimpinan</strong></summary>

**Catatan:** Tiga istilah paling sering tertukar — suku (seluruh bagian bertanda), koefisien (angka di depan variabel), dan suku konstanta (yang tanpa variabel) — dipasang dengan latihan pembacaan langsung dari bentuk belum tersusun, supaya uraian di bawah tiap simbol tidak lagi terbaca sebagai angka acak.

**Brief:**
- **Tujuan:** Pembaca menyebutkan suku-suku, koefisien tiap suku, dan koefisien pimpinan dari bentuk mana pun.
- **Poin bahasan:** suku termasuk tandanya (−3x² adalah suku tersendiri); koefisien suku xᵏ = aₖ; koefisien pimpinan = koefisien suku derajat tertinggi (bisa negatif); suku tanpa variabel = suku konstanta; membaca dari bentuk belum terurut; koefisien 1 dan −1 ditulis tersirat (x³ = 1·x³).
- **Definisi & notasi:** koefisien pimpinan (leading coefficient) — aₙ pada bentuk kanonik; suku konstanta — a₀.
- **Rumus & prosedur:** prosedur baca: kelompokkan tiap pangkat → sebut koefisien bertanda → tandai pimpinan dan konstanta.
- **Contoh & latihan:** untuk 5x − x³ + 7 − 2x²: sebutkan seluruh suku terurut, koefisien tiap suku, pimpinan, dan suku konstanta; ulangi untuk −P(x) bila P(x) = 3x² + x.
- **Batas & asumsi:** pembacaan setelah disusun sederhana dulu bila perlu; tanda suku ikut terbaca.
- **Keterkaitan:** bahan wajib Bab 1C–D.

</details>

<details>
<summary><strong>C. Derajat dan kategori</strong></summary>

**Catatan:** Derajat dipisahkan dari dua penantang yang paling sering menyesatkannya: bukan koefisien terbesar dan bukan jumlah suku — derajat adalah pangkat tertinggi yang koefisiennya tidak nol, dan dari satu angka itu seluruh kategori bernama: linear, kuadrat, kubik, kuartik, serta polinomial konstan.

**Brief:**
- **Tujuan:** Pembaca menentukan derajat dan kategori polinomial serta menangani kasus istimewanya.
- **Poin bahasan:** derajat = pangkat tertinggi ber-koefisien non-nol (suku 0·x⁴ tidak menghitung); kategori: derajat 0 (konstan, kecuali nol sendiri), 1 linear, 2 kuadrat, 3 kubik, 4 kuartik, ≥5 tinggi; polinomial nol: derajat tidak terdefinisi (disepakati ditandai khusus); koefisien pimpinan negatif tetap boleh; mengapa suku tengah bukan penentu derajat.
- **Definisi & notasi:** deg P = derajat P; kategori menurut derajat; polinomial nol — semua koefisien 0.
- **Rumus & prosedur:** prosedur: buang suku koefisien 0 → pangkat terbesar itulah derajat → cocokkan kategori.
- **Contoh & latihan:** tentukan derajat dan kategorinya: 7 − x⁵; 4x³ + 0x⁴ − 2; −9x; 6; nol polinomial; tentukan m dalam 3x^(m−1) + 2x bila derajatnya 4.
- **Batas & asumsi:** derajat dihitung pada bentuk eksplisit; suku bernol tidak disimpan.
- **Keterkaitan:** dasar seluruh teorema buku (jumlah akar, turun-derajat).
- **Kesalahan umum:** menganggap derajat sama dengan koefisien terbesar atau dengan jumlah suku — derajat hanya membaca PANGKAT suku tertinggi yang koefisiennya tidak nol.

</details>

<details>
<summary><strong>D. Bentuk kanonik dan penyusunan ulang</strong></summary>

**Catatan:** Seluruh kerja buku ini mensyaratkan satu bentuk rapi: derajat tertinggi di kiri ke derajat terendah di kanan — penyusunan ulang bukan selera melainkan prasyarat membaca derajat, membandingkan koefisien, dan menjalankan pembagian; subbab menetapkan urutan langkah menyusun ulang sebagai kebiasaan pertama.

**Brief:**
- **Tujuan:** Pembaca menyusun ulang ekspresi polinomial ke bentuk kanonik menurun dan memeriksanya.
- **Poin bahasan:** langkah: kelompokkan suku sejenis → gabungkan koefisiennya → urutkan menurun → tandai bila ada suku hilang di tengah (tulis dengan koefisien 0 bila perlu untuk pembacaan); kesalahan menggabungkan suku beda pangkat; penulisan baku: tanda +/− antar suku; kegunaan: membandingkan dua polinomial (Bab 2) dan persiapan pembagian (Bab 5).
- **Definisi & notasi:** bentuk kanonik (standar) — suku terurut menurun derajat; suku sejenis — sama variabel dan pangkat.
- **Rumus & prosedur:** prosedur: tandai pangkat → kelompokkan → jumlahkan koefisien → urutkan → baca derajat & pimpinan kembali.
- **Contoh & latihan:** susun ke kanonik: 2x² + 7 − x³ + 4x²; (x² − x) − (3x² − 5); 5 − (x + 1)² setelah dibuka (lanjutkan operasi sederhana ini).
- **Batas & asumsi:** pengurangan membuka tanda ke seluruh suku di dalam kurung (kaidah Buku 04 Bab 1A tetap berlaku).
- **Keterkaitan:** operasi pengurangan dirujuk ke Bab 3.

</details>

<details>
<summary><strong>E. Membaca derajat dari bentuk terfaktor</strong></summary>

**Catatan:** Bentuk yang belum dibuka sering datang sebagai hasil kali beberapa faktor — dan derajatnya tetap terbaca tanpa membongkar: jumlah pangkat faktor-faktornya, dengan koefisien pimpinan sebagai hasil kali pimpinan tiap faktor; kecepatan baca ini menghemat banyak pembongkaran di kemudian hari.

**Brief:**
- **Tujuan:** Pembaca menentukan derajat dan koefisien pimpinan polinomial berbentuk hasil kali tanpa mengembangkannya.
- **Poin bahasan:** derajat hasil kali = jumlah derajat faktor (kenapa: pangkat ketika dibuka dijumlahkan); pimpinan hasil kali = kali pimpinan faktor-faktor; kasus faktor berpangkat: (2x³)⁴ → derajat 12; mengapa membongkar dulu memboroskan waktu; kapan membongkar tetap perlu (bila pertanyaan menyangkut suku tertentu).
- **Definisi & notasi:** pembacaan langsung dari hasil kali; faktor berpangkat.
- **Rumus & prosedur:** rumus: deg(F·G) = deg F + deg G; deg(c·F) = deg F; prosedur: baca derajat tiap faktor → jumlahkan → kalikan pimpinan.
- **Contoh & latihan:** tentukan derajat dan pimpinan: x²(x + 5)(2x − 1); (x³ − x)⁵; 3(x − 2)⁴ tanpa membongkar.
- **Batas & asumsi:** seluruh faktor polinomial dalam (bukan pecahan variabel); hasil selalu dalam bentuk hasil kali eksplisit.
- **Keterkaitan:** bekal untuk membaca jumlah akar (Bab 7) dan latihan pembongkaran (Bab 3–4).

</details>

<details>
<summary><strong>F. Latihan rangkap baca polinomial</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang seluruhnya berpusat pada KETERBACAAN: sebut istilah, tentukan derajat, kategorikan, susun kanonik, dan baca dari bentuk terfaktor — satu rangkaian yang memastikan kosakata buku ini sudah mengendap sebelum operasi pertama dikerjakan.

**Brief:**
- **Tujuan:** Pembaca membaca istilah dan struktur enam polinomial dengan akurat dan konsisten.
- **Poin bahasan:** rangkaian per butir: identifikasi → sebut istilah → derajat/kategori → simpulan; kasus suku bernol di tengah; kasus bentuk terfaktor; kasus ekspresi bercampur (sebagian bukan polinomial → buang dan tentukan yang tersisa); penulisan ulang ke kanonik bila diperlukan; pemeriksaan silang: membaca dua kali hasil sama.
- **Definisi & notasi:** seluruh perikata Bab 1A–E; kriteria selesai: istilah tepat + derajat tepat + kategori tepat.
- **Rumus & prosedur:** prosedur: baca → susun → tentukan derajat → kategorikan → catat istilah yang diminta.
- **Contoh & latihan:** enam butir: (1) sebut istilah pada −4x + x⁴; (2) tentukan derajat 7x²(x − 3); (3) kategorikan −2x⁶ + x⁶ (awas suku sejenis!); (4) ekspresi campuran 5 + 1/x − x²: mana yang polinomial; (5) tentukan m agar 2x^(m+1) kuadrat; (6) sebut pimpinan dari −(x − 1)(x + 4).
- **Batas & asumsi:** seluruh bentuk nyata real; istilah asing tidak diperkenalkan di sini.
- **Keterkaitan:** Bab 2 mulai membandingkan dua polinomial.

</details>
</details>

<details>
<summary><strong>Bab 2: Identitas polinomial dan pencocokan koefisien</strong></summary>

**Catatan:** Ada dua cara sebuah kebenaran tentang polinomial diperoleh: persamaan yang berlaku pada titik-titik tertentu, dan identitas yang berlaku pada SEMUA nilai variabel — perbedaan inilah yang melahirkan teknik pencocokan koefisien: bila dua bentuk identik, koefisiennya persis sama, dan konstanta yang tersembunyi bisa langsung diinterogasi tanpa menyelesaikan apa pun.

<details>
<summary><strong>A. Persamaan versus identitas</strong></summary>

**Catatan:** Satu pertanyaan memisahkan keduanya: "benar untuk semua x atau hanya untuk x tertentu?" — 2x + 1 = 5 adalah persamaan (benar saat x = 2 saja), sementara (x + 1)² = x² + 2x + 1 adalah identitas (benar tiap x); kesalahan menyamakan keduanya membuang informasi yang justru paling kuat.

**Brief:**
- **Tujuan:** Pembaca membedakan persamaan polinomial dan identitas polinomial beserta konsekuensinya.
- **Poin bahasan:** persamaan: dicari nilai x yang memenuhi; identitas: berlaku seluruh bilangan → koefisien dua sisi sama; identitas dapat "diuji" dengan tiga nilai uji sebagai PEMERIKSAAN, bukan pembuktian; mengapa satu titik tidak cukup membuktikan identitas; identitas dipakai untuk menyederhanakan sebelum pertanyaan muncul.
- **Definisi & notasi:** identitas polinomial — kebenaran untuk seluruh nilai variabel; nilai uji — pemeriksa cepat.
- **Rumus & prosedur:** aturan: F(x) ≡ G(x) ⇔ semua koefisien F dan G sama; prosedur klasifikasi: baca pertanyaan → tentukan "semua x" atau "x mana" → pilih sikap.
- **Contoh & latihan:** klasifikasikan: x² − 4 = (x − 2)(x + 2); x² − 4 = 0; 3(x + 1) ≡ 3x + 3; sebutkan satu nilai x yang membuat persamaan pertama salah bila dianggap persamaan biasa (pilih titik mana pun — apa artinya).
- **Batas & asumsi:** identitas diperiksa untuk seluruh real; pembuktian formal bukan tugas buku.
- **Keterkaitan:** gerbang teknik Bab 2B–C.
- **Kesalahan umum:** menguji identitas pada satu nilai x saja lalu menyimpulkan ia benar untuk semua x — satu titik hanya membuktikan persamaan di titik itu, bukan identitas.

</details>

<details>
<summary><strong>B. Mengembangkan lalu membandingkan koefisien</strong></summary>

**Catatan:** Teknik utama subbab ini dua langkah saja: kembangkan bentuk di kanan sampai kanonik, lalu samakan koefisiennya dengan sisi kiri — begitu koefisien disamakan, pertanyaan parameter (nilai a dan b yang membuat identitas) terjawab sebagai sistem koefisien, bukan sistem nilai x.

**Brief:**
- **Tujuan:** Pembaca menentukan parameter dalam identitas polinomial melalui pencocokan koefisien.
- **Poin bahasan:** langkah 1: kembangkan/padatkan sisi yang belum kanonik; langkah 2: samakan koefisien tiap pangkat (x³ dengan x³, konstanta dengan konstanta); langkah 3: selesaikan sistem parameter yang muncul; mengapa tidak perlu menyubstitusi x sembarangan (lebih lambat & rawan salah); memeriksa ulang dengan satu substitusi setelah parameter diketahui.
- **Definisi & notasi:** pencocokan koefisien — teknik identitas; parameter — bilangan yang dicari dalam koefisien.
- **Rumus & prosedur:** rumus: aₙxⁿ + … ≡ bₙxⁿ + … ⇔ aₖ = bₖ tiap k; prosedur: kembangkan → samakan → selesaikan parameter → uji titik.
- **Contoh & latihan:** tentukan a dan b: (x + a)(x + 2) ≡ x² + bx + 6; ax² − 3x + 4 ≡ 5x² − 3x + 4; (2x − 1)(x + c) ≡ 2x² + 5x − 3.
- **Batas & asumsi:** identitas benar-benar untuk semua x; bila hanya sebagian nilai → bukan identitas (Bab 2A).
- **Keterkaitan:** memakai kanonik Bab 1D.

</details>

<details>
<summary><strong>C. Menemukan konstanta tersembunyi dari syarat derajat</strong></summary>

**Catatan:** Syarat "polinomial ini berderajat 3" pada ekspresi berparameter adalah alat interogasi yang sama kuatnya dengan pencocokan koefisien: derajat tertinggi BOLEH muncul, sedangkan derajat di atasnya harus mati — dua gerak berlawanan dari satu syarat, dan tiap gerak menghasilkan persamaan parameter tersendiri.

**Brief:**
- **Tujuan:** Pembaca menentukan parameter dari syarat derajat, termasuk kasus suku tertinggi yang gugur.
- **Poin bahasan:** syarat derajat N → koefisien pangkat N ≠ 0 dan pangkat N+1 (bila ada) = 0; dua persamaan dari satu syarat; kasus parameter pada koefisien pimpinan; kasus parameter pada pangkat (pangkat harus bilangan bulat ≥ 0); memeriksa kembali derajat setelah parameter dipasang.
- **Definisi & notasi:** syarat derajat — pembatas parameter; kasus gugur — koefisien nol yang membatalkan derajat.
- **Rumus & prosedur:** prosedur: tulis derajat maksimal dari ekspresi → pasang syarat (pangkat N muncul; lebih dari N tidak ada) → selesaikan → verifikasi derajat akhir.
- **Contoh & latihan:** tentukan nilai yang membuat ekspresi berderajat tepat: (m − 2)x³ + 5x² + x (derajat 3); x^(n) + 4x² (derajat 5); (k + 1)x⁴ − kx⁵ (derajat 4); tentukan derajat akhir bila k dinyatakan dari syarat sebelumnya.
- **Batas & asumsi:** derajat ditentukan pada ekspresi eksplisit; syarat campuran parameter-lain → pencocokan koefisien (Bab 2B).
- **Keterkaitan:** pendalaman Bab 1C–D.

</details>

<details>
<summary><strong>D. Menyusun polinomial dari bentuk hasil kali</strong></summary>

**Catatan:** Untuk bekal penyusunan, dibiasakan bergerak dua arah: membentuk hasil kali → kembangkan (untuk mengetahui koefisiennya), atau memulai dari koefisien → menyusun bentuk hasil kali bila memungkinkan — keduanya memakai kanvas yang sama, kanonik dan identitas.

**Brief:**
- **Tujuan:** Pembaca mengembangkan hasil kali dua polinomial dan mengenali kembali bentuknya.
- **Poin bahasan:** distributif dua suku × dua suku: tiap suku kiri × tiap suku kanan (metode FOIL sebagai kasus); hasil kembalian disusun kanonik; membaca hasil kali sebelum dikembangkan (Bab 1E) sebagai pemeriksaan; kasus hasil kali dengan polinomial tiga suku; kapan menghafal pola (x + a)(x + b) = x² + (a + b)x + ab membantu kecepatan).
- **Definisi & notasi:** perkalian dua polinomial — distributif menyeluruh; pola (x + a)(x + b).
- **Rumus & prosedur:** rumus: (px + q)(rx + s) = pr·x² + (ps + qr)x + qs; prosedur: kali tiap pasang → gabungkan sejenis → kanonik.
- **Contoh & latihan:** kembangkan: (x + 3)(x − 5); (2x − 1)(3x + 4); (x − 1)(x + 1)(x + 2) (dua tahap); periksa dengan membaca derajat & pimpinan sebelum menghitung.
- **Batas & asumsi:** koefisien real; bentuk polos (tanpa parameter) — kasus parameter sudah di Bab 2B.
- **Keterkaitan:** operasi perkalian ini menjadi teknik utama Bab 3–4.

</details>

<details>
<summary><strong>E. Latihan identitas dan pencocokan</strong></summary>

**Catatan:** Bab ditutup dengan lima butir campuran — klasifikasi persamaan/identitas, pencocokan koefisien parameter, syarat derajat, dan pengembangan — yang disatukan oleh satu kebiasaan: setelah memperoleh parameter, SELALU kembalikan ke identitas asli dan uji satu nilai sebagai pemeriksaan ringan.

**Brief:**
- **Tujuan:** Pembaca memilih teknik identitas yang tepat dan memverifikasi hasil parameter.
- **Poin bahasan:** urutan: klasifikasi (identitas atau persamaan?) → teknik (cocok koefisien / syarat derajat / kembangkan) → selesaikan parameter → uji substitusi ringan ke identitas asli; kasus parameter gugur (nilai yang membuat derajat turun); kasus parameter lebih banyak dari persediaan koefisien (tandai: informasi kurang); penulisan akhir: nilai parameter + polinomial lengkap.
- **Definisi & notasi:** seluruh perangkat Bab 2; kriteria selesai: parameter + verifikasi uji titik.
- **Rumus & prosedur:** prosedur per butir: klasifikasi → pilih teknik → hitung → uji.
- **Contoh & latihan:** lima butir: (1) klasifikasikan lalu selesaikan bila persamaan: x² = 9; (2) tentukan a dan b: (x − a)(2x + b) ≡ 2x² − 7x + 3; (3) ekspresi ax² + bx + 1 derajat 2 dengan pimpinan 5 → a, b; (4) kembangkan dan cocokkan: (x + 1)³ ≡ x³ + 3x² + 3x + 1 (dua jalur: kalikan berurutan, lalu cocok); (5) isi ulang: (x + 4)(x − 4) sebelum membaca hasilnya.
- **Batas & asumsi:** identitas semuanya berlaku seluruh real; parameter real.
- **Keterkaitan:** menutup fondasi identitas; Bab 3 membuka operasi penjumlahan.

</details>
</details>

<details>
<summary><strong>Bab 3: Penjumlahan dan pengurangan polinomial</strong></summary>

**Catatan:** Operasi pertama pada polinomial terlihat sederhana — hanya mengumpulkan suku sejenis — tetapi di sinilah dua disiplin penulisan dipatenkan: tanda suku ikut berpindah utuh saat pengurangan, dan hasil akhir wajib kembali ke kanonik; keduanya menjadi kebiasaan yang terbawa sampai operasi perkalian dan pembagian.

<details>
<summary><strong>A. Menjumlahkan: kumpulkan yang sejenis</strong></summary>

**Catatan:** Penjumlahan polinomial tidak menyentuh pangkat sama sekali — hanya suku berpangkat sama yang boleh dikumpulkan, dan pangkatnya tidak pernah berubah; subbab memasang kaidah tunggal ini untuk mencegah keinginan keliru "menambahkan" pangkat yang justru urusan perkalian.

**Brief:**
- **Tujuan:** Pembaca menjumlahkan dua polinomial dengan mengumpulkan suku sejenis secara tepat.
- **Poin bahasan:** hanya xᵏ dengan xᵏ yang dikumpulkan; koefisiennya dijumlahkan, pangkat tetap; x² + x³ TIDAK boleh disederhanakan (bukan sejenis); menulis ulang hasil ke kanonik (Bab 1D); kasus suku hilang di kanonik (hasil pengurangan 0); hasil penjumlahan dua polinomial derajat n m → derajat maks(n, m) atau bisa lebih kecil bila pimpinan saling menghapus.
- **Definisi & notasi:** suku sejenis — sama variabel dan pangkat; penjumlahan polinomial — perkoefisien pada pangkat yang sama.
- **Rumus & prosedur:** rumus: (Σaₖxᵏ) + (Σbₖxᵏ) = Σ(aₖ + bₖ)xᵏ; prosedur: sejajarkan kanonik → jumlahkan tiap pangkat → rapikan.
- **Contoh & latihan:** hitung: (3x² − x + 5) + (x² + 4x − 2); (2x³ + 7) + (−x³ + x); (x² + x) + (x³ − x² + 3).
- **Batas & asumsi:** hanya operasi dengan tanda + antar polinomial; pengurangan → subbab B.
- **Keterkaitan:** memakai kanonik Bab 1D.

</details>

<details>
<summary><strong>B. Mengurangkan: tanda menyebar utuh</strong></summary>

**Catatan:** Pengurangan polinomial adalah penjumlahan dengan tandanya terbalik — dan yang terbalik haruslah SELURUH suku polinomial di belakang tanda minus, bukan suku pertamanya saja; subbab menjadikan pembukaan tanda negatif sebagai langkah tersendiri yang ditulis terpisah sebelum pengumpulan dimulai.

**Brief:**
- **Tujuan:** Pembaca mengurangkan polinomial dengan menyebar tanda negatif ke semua suku.
- **Poin bahasan:** P − Q = P + (−Q); −(aₖxᵏ) = −aₖxᵏ (tanda tiap suku terbalik); kesalahan klasik: hanya suku pertama yang ditandai minus; langkah dua tahap: buka tanda dulu → kumpulkan sejenis; kasus tanda rangkap −(−(…)) pada ekspresi bersusun; pemeriksaan: hitung jumlah suku sebelum dan sesudah (jumlah suku berubah sesuai operasi).
- **Definisi & notasi:** pembalikan tanda polinomial — −P; pengurangan sebagai penjumlahan bertanda.
- **Rumus & prosedur:** rumus: (Σaₖxᵏ) − (Σbₖxᵏ) = Σ(aₖ − bₖ)xᵏ; prosedur: ubah ke penjumlahan −Q → buka tanda tiap suku → kumpulkan → kanonik.
- **Contoh & latihan:** kerjakan: (5x² + 2x − 1) − (3x² − 4x + 6); (x³ + x) − (x³ + x − 9); −(2x − x²) − (x² + 3) + 4.
- **Batas & asumsi:** tanda − hanya pada satu polinomial di sini; tanda negatif di depan hasil kali → Bab 4D.
- **Keterkaitan:** aturan sebar tanda Buku 04 Bab 1A berlaku penuh.

</details>

<details>
<summary><strong>C. Rangkaian bertanda panjang</strong></summary>

**Catatan:** Ketika tiga polinomial atau lebih disambung tanda campuran, bahaya terbesar adalah langkah buka-tanda yang tertukar di tengah — subbab menetapkan urutan kerja dua jalur: buka SEMUA tanda lebih dulu lalu kumpulkan, atau kelompokkan per sisi; keduanya menghasilkan kanonik yang sama bila ditulis rapi.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan rangkaian penjumlahan-pengurangan tiga polinomial dengan catatan tertib.
- **Poin bahasan:** jalur 1: buka semua tanda → satu penjumlahan besar; jalur 2: kelompokkan positif-negatif dulu; kesalahan menumpuk buka-tanda tanpa urutan (rawan salah satu suku); menulis tiap baris terbuka pada catatan kerja; pemeriksaan derajat & pimpinan hasil; kasus tanda ganda di tengah rangkaian.
- **Definisi & notasi:** rangkaian bertanda — operasi campuran + dan − antar polinomial.
- **Rumus & prosedur:** prosedur: tulis ulang semua tanda di depan tiap polinomial → buka (sebar) → kelompokkan sejenis → jumlahkan → kanonik.
- **Contoh & latihan:** hitung: (x³ − 2x) − (x² + x) + (2x³ + 5); (a − b) − (a + b) + (b − a) dengan a, b polinomial x (pilih bebas); 4 − (x² − 1) − (2 − x²).
- **Batas & asumsi:** seluruh unsur satu variabel; tanpa perkalian di tengah.
- **Keterkaitan:** pendalaman Bab 3A–B.

</details>

<details>
<summary><strong>D. Sifat dasar operasi tambah-kurang</strong></summary>

**Catatan:** Penjumlahan polinomial mematuhi aturan yang tidak berubah dari bilangan: boleh dibalik, boleh dikelompokkan, nol sebagai penambahan identik — dan pengurangan didefinisikan melalui penjumlahan kebalikan, sehingga P − P = 0 berlaku untuk polinomial sekalipun; sifat-sifat ini disinggung bukan sebagai formalisme melainkan sebagai alat pemeriksaan.

**Brief:**
- **Tujuan:** Pembaca memakai sifat komutatif, asosiatif, dan identitas untuk memeriksa hasil operasi tambah-kurang.
- **Poin bahasan:** komutatif: P + Q = Q + P (hasil sama); asosiatif: pengelompokan bebas; identitas: P + 0 = P; kebalikan: P + (−P) = 0 → dasar pengurangan; konsekuensi: urutan mengerjakan rangkaian tidak mengubah hasil — bila beda, ada kesalahan langkah; memakai sifat sebagai skors cepat saat hasil dua jalur beda.
- **Definisi & notasi:** identitas penjumlahan polinomial (nol polinomial); polinomial kebalikan.
- **Rumus & prosedur:** aturan: P + Q = Q + P; (P + Q) + R = P + (Q + R); P + 0 = P; P − P = 0; prosedur pemeriksaan: uji jalur kedua dengan pengelompokan berbeda → cocokkan hasil.
- **Contoh & latihan:** buktikan dengan langkah (bukan hanya menyebut): (x + 1) + 0 = x + 1; (x + 2) − (x + 2) = 0; hitung dua jalur berbeda untuk (P − Q) + R lalu cocokkan hasilnya.
- **Batas & asumsi:** sifat ditinjau pada operasi + dan − saja; sifat perkalian → Bab 4.
- **Keterkaitan:** bekal struktural untuk sifat perkalian Bab 4E.

</details>

<details>
<summary><strong>E. Latihan rangkap tambah-kurang</strong></summary>

**Catatan:** Bab ditutup dengan lima butir campuran — penjumlahan polos, pengurangan bertanda, rangkaian campuran, dan satu butir berparameter — seluruhnya diakhiri dua kebiasaan yang sama: hasil disusun kanonik, lalu derajat dan koefisien pimpinannya dibaca kembali sebagai pemeriksaan.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan rangkaian tambah-kurang dengan kanonik akhir dan pemeriksaan derajat.
- **Poin bahasan:** urutan tetap: buka tanda → kumpulkan sejenis → kanonik → baca derajat/pimpinan; kasus rangkaian tiga polinomial; kasus hasil identitas nol; kasus parameter (kembalikan ke pencocokan Bab 2B); membandingkan hasil dua jalur pengelompokan; penulisan lengkap tiap baris.
- **Definisi & notasi:** seluruh perangkat Bab 3; kriteria selesai: kanonik + derajat + pimpinan terbaca.
- **Rumus & prosedur:** prosedur per butir: tulis bertahap → buka → kumpulkan → kanonik → pemeriksaan derajat.
- **Contoh & latihan:** lima butir: (2x⁴ − x) + (x⁴ + 3x − 4); (7 − x) − (7 + x); (x² + 1) − 2(x² − 1) (distribusikan 2 ke dalam kurung dulu); (P + Q) − (P − Q) untuk P = x², Q = x; tentukan a agar (ax + 3) + (5 − x) = 4x + 8.
- **Batas & asumsi:** perkalian di dalam kurung dipakai sejauh distributif biasa (Bab 4 memperdalam); parameter real.
- **Keterkaitan:** menutup operasi dasar; Bab 4 membuka perkalian.

</details>
</details>

<details>
<summary><strong>Bab 4: Perkalian dan pangkat polinomial</strong></summary>

**Catatan:** Perkalian polinomial adalah operasi yang bekerja pada SETIAP pasang suku — karena itu ukurannya bisa diprediksi (derajat dan pimpinan diketahui sebelum menghitung) dan hasilnya wajib disaring kembali ke kanonik; seluruh bab berputar pada tiga hal: distributif yang disiplin, pembacaan pemeriksaan sebelum-hitung, dan pangkat polinomial sebagai perkalian berulang.

<details>
<summary><strong>A. Distributif satu suku ke banyak suku</strong></summary>

**Catatan:** Bata paling dasar: satu suku dikalikan ke seluruh isi kurung — yang dikalikan adalah satuannya, sedangkan pangkat VARIABEL dijumlahkan sesuai aturan eksponen Buku 02; dari bata ini seluruh perkalian besar dibangun tanpa langkah baru.

**Brief:**
- **Tujuan:** Pembaca mengalikan monomial ke polinomial dan ke polinomial bertanda dengan tepat.
- **Poin bahasan:** c·(isi) → tiap suku dikalikan c (termasuk tandanya); variabel: xᵃ·xᵇ = xᵃ⁺ᵇ (rujuk aturan pangkat); −3x·(2x² − x) menyebar ke dua suku; perhatikan koefisien bilangan biasa ikut terkalikan; hasil kembali kanonik; pemeriksaan: derajat hasil = derajat faktor 1 + derajat faktor 2.
- **Definisi & notasi:** distributif c(F + G) = cF + cG; monomial — polinomial satu suku.
- **Rumus & prosedur:** rumus: (c xᵏ)(a xᵐ) = ca·xᵏ⁺ᵐ; prosedur: kalikan koefisien → jumlah pangkat → sebar ke tiap suku → kanonik.
- **Contoh & latihan:** kalikan: 3x(2x² − 4x + 1); −x²(x³ + x − 5); 2a·(a − b) untuk a = x², b = 3.
- **Batas & asumsi:** aturan pangkat bulat ≥ 0 berlaku; pecahan pangkat tidak masuk.
- **Keterkaitan:** langsung memakai Buku 02 dan pendahuluan Bab 2D.

</details>

<details>
<summary><strong>B. Dua polinomial: tiap pasang suku</strong></summary>

**Catatan:** Ketika dua polinomial berisi banyak suku bertemu, strateginya tetap satu: kalikan tiap suku kiri dengan SELURUH kanan, kumpulkan hasilnya — dan karena barisannya bisa panjang, subbab memperkenalkan penyusunan kolom sebagai alternatif yang mengurangi suku terlewat.

**Brief:**
- **Tujuan:** Pembaca mengalikan dua polinomial multi-suku lengkap dengan penyusunan rapi.
- **Poin bahasan:** jalur baris: tiap suku kiri × kanan (hasil per suku ditulis berurutan lalu digabung); jalur kolom: sejajarkan menurut derajat lalu jumlahkan; mengapa suku terlewat jarang terjadi pada jalur kolom; pemeriksaan pre-hitung: derajat hasil dan pimpinan = perkalian masing-masing; kemungkinan beberapa pangkat nol di kanonik hasil.
- **Definisi & notasi:** perkalian dua polinomial — dua jalur penulisan; pemeriksaan awal derajat-pimpinan.
- **Rumus & prosedur:** rumus: (Σaᵢxⁱ)(Σbⱼxʲ) = Σₖ (Σᵢ₊ⱼ₌ₖ aᵢbⱼ)xᵏ; prosedur: sebar → tulis per derajat → jumlahkan koefisien per pangkat → kanonik.
- **Contoh & latihan:** kalikan: (x² + 2x + 3)(x − 1); (2x − 3)(x² + x + 4); (x² − x)(x³ + 2) — verifikasi tiap hasil dengan pemeriksaan derajat & pimpinan.
- **Batas & asumsi:** koefisien real; hasil dibiarkan panjang sebentar sebelum dirapikan (jangan buru-buru menghitung silang).
- **Keterkaitan:** pendalaman Bab 2D dua arah.

</details>

<details>
<summary><strong>C. Pangkat polinomial</strong></summary>

**Catatan:** P(x)ⁿ bukan koefisien yang dipangkatkan melainkan seluruh isi polinomial — p(N) bekerja seperti perkalian berulang, dan pada binomial kecil pola binomial muncul kembali sebagai pemercepat; subbab juga memasang kebiasaan menentukan derajat dulu: deg(Pⁿ) = n·deg P, pemeriksaan yang menangkap banyak salah hitung.

**Brief:**
- **Tujuan:** Pembaca mengeksponen polinomial (n ≥ 2) dengan perkalian bertahap dan pola yang tepat.
- **Poin bahasan:** P² = P·P (bukan mengkuadratkan tiap suku! — kesalahan klasik); jalur bertahap: hitung P² dulu lalu kalikan P lagi untuk P³; derajat hasil = n × derajat P (pemeriksaan awal); pola (x + a)² dan (x + a)³ sebagai pemercepat bila tersedia; koefisien pimpinan hasil = (pimpinan P)ⁿ.
- **Definisi & notasi:** pangkat polinomial — perkalian berulang; pemeriksaan derajat-luar.
- **Rumus & prosedur:** rumus: deg(Pⁿ) = n·deg P; (aₙxⁿ)ⁿ … pimpinan: (aₙ)ⁿ; prosedur: tentukan derajat & pimpinan hasil → hitung bertahap → kanonik → cocokkan pemeriksaan.
- **Contoh & latihan:** hitung: (x + 1)²; (x + 1)³ (kalikan hasil kuadrat dengan (x + 1)); (2x − 1)²; (x² + x)² — sebutkan derajat hasil SEBELUM menghitung tiap butir.
- **Batas & asumsi:** pangkat bulat ≥ 2; ekspansi binomial besar (n tinggi) tidak diwajibkan.
- **Keterkaitan:** pola (x + a)ⁿ dirujuk ke identitas Buku 02.

</details>

<details>
<summary><strong>D. Perkalian dengan tanda dan rantai tanda</strong></summary>

**Catatan:** Ketika tanda negatif hadir di antara perkalian — (−P)·Q, −(P·Q), atau tiga faktor bertanda — yang berperilaku adalah aturan tanda bilangan biasa pada TINGKAT hasil kali: satu negatif = negatif, dua = positif; subbab memisahkan mana yang menyebar (di dalam faktor) dan mana yang membalik satu-satunya tanda di depan.

**Brief:**
- **Tujuan:** Pembaca menjaga tanda pada perkalian polinomial bertanda dan rantai faktor negatif.
- **Poin bahasan:** −(P·Q) = (−P)·Q — tanda di depan menyebar ke seluruh hasil; jumlah negatif ganjil → hasil bertanda minus; tetap sebar tanda ke suku SEBELUM mengalihkan sebagai langkah aman; kasus (−P)·(−Q) = P·Q; kasus tiga faktor: hitung jumlah tanda negatifnya; pemeriksaan: pimpinan hasil tandanya = produk pimpinan faktor.
- **Definisi & notasi:** rantai tanda faktor; pemeriksaan pimpinan-bertanda.
- **Rumus & prosedur:** rumus: (−1)ᵏ pada k faktor bernegatif; prosedur: tandai tanda tiap faktor → kerjakan perkalian nilai/polinomial → pasang tanda akhir → verifikasi dari pimpinan.
- **Contoh & latihan:** hitung dengan tanda benar: −x(2x − 3)(x + 1); (−2x²)(3x)(−x); −(x − 2)(x + 2) (dua cara: buka dulu atau tanda di depan — cocokkan).
- **Batas & asumsi:** tanda konstan bebas di mana pun; tanda variabel tidak dipindah-pindah.
- **Keterkaitan:** aturan tanda Buku 04 Bab 17B dipakai ulang.

</details>

<details>
<summary><strong>E. Sifat perkalian dan pemeriksaan hasil</strong></summary>

**Catatan:** Perkalian polinomial juga berkelakuan tertib: komutatif, asosiatif, dan distributif atas penjumlahan — dan sifat distributif justru paling berguna sebagai alat PEMERIKSAAN: kembangkan hasil perkalian dua cara, lalu bandingkan; bila beda, suatu baris pasti ada yang terlewat.

**Brief:**
- **Tujuan:** Pembaca memakai sifat perkalian (terutama distributif) untuk memverifikasi hasil kalinya sendiri.
- **Poin bahasan:** komutatif: P·Q = Q·P (kecepatan menentukan jalur terpendek); asosiatif: kelompokkan faktor bebas; distributif: P·(Q + R) = P·Q + P·R sebagai pemeriksaan dua-jalur; konsekuensi P·0 = 0 dan P·1 = P; memakai distributif balik: faktor bersama ditarik keluar (persiapan Bab 10); verifikasi silang: salah satu jalur dikembangkan terpisah.
- **Definisi & notasi:** sifat perkalian polinomial; pemeriksaan dua-jalur.
- **Rumus & prosedur:** aturan: PQ = QP; P(Q + R) = PQ + PR; prosedur pemeriksaan: hitung jalur A → hitung jalur B (pengelompokan berbeda) → cocokkan kanonik keduanya.
- **Contoh & latihan:** hitung dua jalur lalu cocokkan: (x + 1)(x + 2)(x + 3) (dua cara pengelompokan); periksa hasil (2x + 1)(x − 3) dengan distributif terbalik; tarik faktor bersama: x³ + x² → bentuk hasil kali.
- **Batas & asumsi:** sifat berlaku untuk seluruh polinomial satu variabel; pembagian polinomial baru Bab 5.
- **Keterkaitan:** menutup operasi perkalian; Bab 5 membuka pembagian.

</details>

<details>
<summary><strong>F. Latihan rangkap perkalian dan pangkat</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang mewajibkan seluruh disiplin perkalian berjalan sekaligus — distributif menyeluruh, rantai tanda, pangkat polinomial, dan pemeriksaan derajat-pimpinan — karena pada perkalian, kesalahan paling sering lahir dari langkah yang terburu-buru, bukan dari ketidaktahuan aturan.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan rangkaian perkalian-pangkat kompleks dengan pemeriksaan terpasang.
- **Poin bahasan:** urutan kerja per butir: prediksi derajat+pimpinan → jalankan distributif (baris/kolom) → tangani tanda → kanonik → cocokkan prediksi; kasus rangkaian tiga faktor bertanda; kasus pangkat kuadrat biner dan trinomial; kasus jawaban berupa identitas nol; pemeriksaan dua-jalur untuk butir tersulit.
- **Definisi & notasi:** seluruh perangkat Bab 4; kriteria selesai: kanonik + prediksi derajat-pimpinan cocok.
- **Rumus & prosedur:** prosedur per butir: prediksi → sebar → tanda → rapikan → verifikasi.
- **Contoh & latihan:** enam butir: (x² − 1)(x² + 1); (3x + 2)(2x − 5); −(x − 1)(x + 1)x; (x − 2)³; (x² + 2x)(x − 1) + x³; tentukan s agar (x + s)(2x − 3) hasilnya berkoefisien x sebesar 1 (cocokkan koefisien).
- **Batas & asumsi:** derajat ≤ 4 pada latihan; pembagian → Bab 5.
- **Keterkaitan:** menutup operasi; mempersiapkan pembagian (operasi balikan perkalian) di Bab 5.

</details>
</details>
