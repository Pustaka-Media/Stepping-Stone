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

<details>
<summary><strong>Bab 5: Pembagian polinomial</strong></summary>

**Catatan:** Pembagian adalah operasi balikan perkalian yang paling gampang didefinisikan tetapi paling rawan salah tulis: dari ingatan pembagian bilangan bulat lahir bentuk "P = D·Q + R", dan dari bentuk itulah seluruh isinya — pembagian panjang, pembagian sintetis, sampai pemeriksaan balik — diturunkan tanpa aturan baru di luar mengurutkan dan mengurangkan pangkat tertinggi berulang-ulang.

<details>
<summary><strong>A. Konsep bagi dan sisa</strong></summary>

**Catatan:** Definisi pembagian polinomial meniru bilangan bulat persis: P(x) = D(x)·Q(x) + R(x) dengan syarat R berderajat lebih rendah dari D — syarat inilah yang membuat Q dan R unik, sekaligus penanda bahwa "hasil bagi" polinomial tidak pernah menyisakan pecahan variabel di dalam sisa.

**Brief:**
- **Tujuan:** Pembaca menulis hubungan bagi-sisa dan menjelaskan syarat keunikan hasil bagi.
- **Poin bahasan:** bagian: pembagi D, hasil bagi Q, sisa R; syarat: deg R < deg D (kalau tidak, Q dan R masih bisa diobrak); analogi bilangan bulat: 17 = 5·3 + 2; hasil bagi boleh pecahan KOEFISIEN tetapi sisa tidak menyimpan variabel bentuk tinggi; kapan sisa 0 (pembagian habis); kenapa bagian ini dulu sebelum teknik menulis.
- **Definisi & notasi:** hubungan pembagian (algoritma bagi): P = D·Q + R; sisa berderajat rendah; pembagian habis — R = 0.
- **Rumus & prosedur:** rumus: P(x) = D(x)·Q(x) + R(x), deg R < deg D; pemeriksaan universal: kembalikan D·Q + R → wajib kembali ke P.
- **Contoh & latihan:** lengkapi bagian yang hilang: x² + 5 = (x + 2)·(x − 2) + …; (2x + 1)(3x − 4) + (x − 5) disusun sebagai pembagian → sebut D, Q, R; mengapa sisa x³ + 1 untuk pembagi x² tidak sah (apa langkah lanjutannya).
- **Batas & asumsi:** satu variabel, koefisien real; keunikan Q dan R hanya dengan syarat derajat.
- **Keterkaitan:** membalik perkalian Bab 4E menjadi struktur pembagian.

</details>

<details>
<summary><strong>B. Pembagian panjang</strong></summary>

**Catatan:** Teknik utama bab ini: tulis kedua polinomial terurut menurun, lalu ulangi satu siklus — bagi pangkat tertinggi, kalikan pembagi, kurangkan, turunkan sisa — sampai derajat sisa lebih rendah dari pembagi; siklusnya sama persis tiap putaran, sehingga yang dibutuhkan hanyalah disiplin menulis tiap baris.

**Brief:**
- **Tujuan:** Pembaca menjalankan pembagian panjang dua polinomial sampai sisa berderajat rendah.
- **Poin bahasan:** penyusunan: kanonik kedua polinomial, ruang untuk baris pengurangan; siklus: bagi pangkat tertinggi → kalikan seluruh pembagi → kurangkan (buka tanda!) → turunkan suku berikutnya; pangkat 0 di tengah ditulis eksplisit agar kolom rapi; kapan berhenti: deg sisa < deg pembagi; sisa 0 = habis; hasil bagi dibaca dari suku-suku yang muncul di atas.
- **Definisi & notasi:** pembagian panjang — algoritma siklis; baris kurang — langkah pengurangan bertanda.
- **Rumus & prosedur:** prosedur: tulis kolom per pangkat → bagi tertinggi → kali & kurang → turunkan → ulangi → baca Q dan R.
- **Contoh & latihan:** kerjakan pembagian panjang: (x² + 7x + 12) ÷ (x + 4); (2x³ − 3x² + x − 5) ÷ (x − 2); (x³ − 1) ÷ (x² + x + 1) (bandingkan dengan identitas beda kuadrat kubik — habis atau tidak).
- **Batas & asumsi:** pembagi bukan 0 dan derajatnya ≥ 0; koefisien real.
- **Keterkaitan:** struktur bersih Bab 1D dan tanda Bab 3B menopang tiap baris.

</details>

<details>
<summary><strong>C. Pembagian sintetis</strong></summary>

**Catatan:** Untuk pembagi bentuk (x − c) — yang paling sering muncul — pembagian panjang bisa dipangkas menjadi tabel satu baris angka: tulis hanya koefisiennya, bawa turun, gandakan-simpan, jumlahkan; jalurnya setara dengan panjang tetapi jauh lebih ringkas, asalkan nilai c ditentukan dengan benar dari pembagi.

**Brief:**
- **Tujuan:** Pembaca menjalankan pembagian sintetis untuk pembagi (x − c) dengan penulisan tabel yang benar.
- **Poin bahasan:** syarat: pembagi persis (x − c) → c ada di kiri tabel; koefisien ditulis lengkap termasuk yang nol; siklus: bawa turun → kali c → tulis di bawah berikutnya → jumlahkan; kolom terakhir = sisa; membaca Q dari baris hasil (derajat satu lebih rendah dari P); hubungan dengan pembagian panjang (hasil identik); kapan sintetis TIDAK langsung boleh: pembagi bukan bentuk (x − c) (mis. 2x − 1 → tulis ulang dulu atau pakai panjang).
- **Definisi & notasi:** pembagian sintetis — tabel ringkas koefisien; c — nilai nol pembagi.
- **Rumus & prosedur:** rumus: P(x) = (x − c)·Q(x) + R; prosedur: ekstrak c → tulis koefisien → siklus gandakan-jumlahkan → baca Q dan R.
- **Contoh & latihan:** gunakan sintetis: bagi x³ + 2x² − 5x + 6 dengan (x − 3); bagi x⁴ − 16 dengan (x − 2) (ingat koefisien nol di tengah bila perlu); bagi 2x² − 7x + 3 dengan (x − ½) — apa c-nya.
- **Batas & asumsi:** pembagi linear monik (koefisien x = 1); pembagi non-monik → tulis (ax − b) = a(x − b/a) lalu sintetis dengan c = b/a, atau pakai panjang.
- **Keterkaitan:** pemangkasan pembagian panjang Bab 5B.

</details>

<details>
<summary><strong>D. Membaca hasil dan memeriksa balik</strong></summary>

**Catatan:** Setiap pembagian diakhiri tiga pembacaan — siapa hasil baginya, berapa sisanya, dan apakah hasilnya benar — pembacaan terakhir memakai hubungan Bab 5A secara harfiah: kembalikan D·Q + R dan cocokkan dengan P asli; kebiasaan ini menutup celah paling umum pada pembagian: salah letak baris hasil dan salah baca sisa.

**Brief:**
- **Tujuan:** Pembaca menuliskan hasil bagi dan sisa dengan notasi benar serta memeriksanya lewat perhitungan balik.
- **Poin bahasan:** penulisan: Q(x) dengan sisa R(x), atau notasi fraksi P/D = Q + R/D; membedakan baris hasil bagi dan baris sisa pada kedua teknik; pemeriksaan balik: (D × Q) + R → cocokkan tiap koefisien dengan P; mengapa pemeriksaan ini lebih andal daripada mengulang pembagian; pemeriksaan cepat: cocokkan derajat dan pimpinan; kesalahan umum: membaca baris bawah tabel sintetis sebagai hasil bagi (padahal baris bawah = Q + sisa di kolom akhir).
- **Definisi & notasi:** penulisan hasil pembagian; pemeriksaan balik (verifikasi balikan).
- **Rumus & prosedur:** prosedur: baca Q dan R → hitung D·Q + R → cocokkan dengan P → cocokkan deg dan pimpinan sebagai skors cepat.
- **Contoh & latihan:** dari hasil (x² + 3x + 2) ÷ (x + 1): tulis Q dan R, lalu periksa balik; dari hasil sintetis 4, 9, 23 dengan sisa 45 untuk pembagian oleh (x − 2): rekonstruksi P(x) lengkap lewat D·Q + R dan sebut derajat serta pimpinannya.
- **Batas & asumsi:** verifikasi wajib untuk butir latihan berderajat ≥ 3; tanpa verifikasi, hasil dianggap belum final.
- **Keterkaitan:** mengesahkan seluruh Bab 5.

</details>

<details>
<summary><strong>E. Kasus khusus dan variasi</strong></summary>

**Catatan:** Beberapa pembagian berjalan tanpa siklus penuh — pembagian monomial langsung, pembagi berderajat lebih tinggi dari polinomial yang dibagi, dan pembagian yang hasilnya berupa identitas — subbab mengelompokkan keempat variasi ini beserta keputusan cepat masing-masing, supaya teknik tidak dipaksakan pada soal yang tidak membutuhkannya.

**Brief:**
- **Tujuan:** Pembaca memilih cara tepat untuk variasi pembagian non-konvensional.
- **Poin bahasan:** monomial ÷ monomial: bagi koefisien dan kurangkan pangkat (Buku 02); polinomial ÷ monomial: bagi tiap suku; deg P < deg D → Q = 0 dan R = P (tanpa siklus!); sisa 0 dengan pembagi linear → ketemu faktor (gerbang teorema faktor Bab 6); pembagian berkebalikan pada identitas: (x² − 4)/(x − 2) di luar titik x = 2 boleh disederhanakan — tetapi sebagai pembagian polinomial, (x−2) bukan penyebut variabel yang dilarang (hati-hati membaca notasi).
- **Definisi & notasi:** variasi pembagian; pembagian habis sebagai penanda faktor.
- **Rumus & prosedur:** prosedur keputusan: cocokkan derajat → pilih: langsung sederhanakan (monomial), Q = 0 (derajat rendah), atau siklus (panjang/sintetis).
- **Contoh & latihan:** kerjakan: (6x⁴ − 3x²) ÷ 3x²; (x + 5) ÷ (x² + 1) → Q dan R-nya; tentukan apakah habis: (x² − 9) ÷ (x − 3) dan (x² − 9) ÷ (x + 4) — dua hasil berbeda, jelaskan sikapnya.
- **Batas & asumsi:** penyederhanaan bentuk pecahan polinomial hanya menyangkut nilai, bukan pembagian polinomial sebagai operasi formal (pembagian formal di gelanggang → Buku 17–18).
- **Keterkaitan:** mempersiapkan deteksi faktor di Bab 6.

</details>

<details>
<summary><strong>F. Latihan rangkap pembagian</strong></summary>

**Catatan:** Bab ditutup dengan enam butir pembagian berjenjang — sintetis pendek, panjang berderajat tinggi, pembagi non-monik, sampai pembagian dengan sisa berparameter — seluruhnya diakhiri pemeriksaan balik Bab 5D; enam butir ini adalah kebiasaan teknis terbesar buku, karena teorema sisa berikutnya hanya membutuhkan angka dari ujungnya.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan enam bentuk pembagian dengan teknik yang tepat dan verifikasi balik.
- **Poin bahasan:** peta pemilihan: (x − c) → sintetis; pembagi panjang → panjang; monomial → bagi suku demi suku; derajat rendah → putuskan cepat; menangani pembagi non-monik; pemeriksaan balik wajib; menulis akhir: Q(x) + R(x)/D(x) bila diminta.
- **Definisi & notasi:** seluruh perangkat Bab 5; kriteria selesai: Q dan R benar + verifikasi cocok.
- **Rumus & prosedur:** prosedur per butir: putuskan teknik → jalankan → tulis hasil → verifikasi balik.
- **Contoh & latihan:** enam butir: (x² − 7x + 10) ÷ (x − 2) [sintetis]; (3x³ + 5x − 1) ÷ (x + 2) [panjang; awas kolom kosong]; (x³ − 8) ÷ (x − 2) [cek habis?]; (4x² − 1) ÷ (2x + 1) [pembagi non-monik]; (x + 3) ÷ (x − 1) [derajat rendah]; hasil sintetis 1, −2, k dengan sisa 7 untuk (x + 1) → tentukan k dan tulis P(x).
- **Batas & asumsi:** seluruh pembagian dengan pembagi linear/kuadrat nyata; parameter real.
- **Keterkaitan:** Bab 6 mengubah angka sisa menjadi teorema.

</details>
</details>

<details>
<summary><strong>Bab 6: Teorema sisa dan teorema faktor</strong></summary>

**Catatan:** Dua temuan kecil dari Bab 5 kini dipisahkan menjadi teorema: sisa pembagian oleh (x − c) ternyata hanya butuh substitusi c, dan sisa nol berarti faktor — dari keduanya lahir alat pencari-faktor tercepat di buku ini, sekaligus konsekuensi berantai yang mengikat jumlah akar pada derajat polinomial.

<details>
<summary><strong>A. Teorema sisa</strong></summary>

**Catatan:** Teorema sisa menyatakan bahwa sisa bagi P(x) terhadap (x − c) sama dengan P(c) — angka yang bisa dihitung tanpa pembagian sama sekali; kesederhanaan ini justru yang paling sering menimbulkan keraguan, karena itu nyataannya didahului contoh angka yang mudah diverifikasi dengan pembagian panjang.

**Brief:**
- **Tujuan:** Pembaca memakai teorema sisa untuk menghitung sisa pembagian tanpa melakukan pembagian.
- **Poin bahasan:** pernyataan teorema: sisa P ÷ (x − c) = P(c); membaca c dari pembagi (x + 3) → c = −3 (bukan 3!); menghitung P(c) substitusi langsung; membandingkan dengan hasil pembagian panjang pada contoh yang sama; kapan teorema dipakai: butir "berapa sisanya" tanpa diminta Q; membaca pertanyaan "sisa ketika dibagi (x − c)".
- **Definisi & notasi:** teorema sisa; nilai substitusi P(c) sebagai sisa.
- **Rumus & prosedur:** rumus: sisa bagi P(x) oleh (x − c) = P(c); prosedur: tulis pembagi = x − c → ekstrak c → substitusikan → hasil itulah sisa.
- **Contoh & latihan:** cari sisa: P(x) = x³ − 4x + 1 dibagi (x − 2) dan (x + 3); P(x) = 2x² + 3x − 5 dibagi (x − ½); verifikasi butir pertama dengan pembagian panjang (cocokkan angkanya).
- **Batas & asumsi:** pembagi bentuk (x − c) persis; pembagi non-linear → tidak langsung (Bab 14B).
- **Keterkaitan:** memanfaatkan hasil sintetis Bab 5C.
- **Kesalahan umum:** pada pembagian dengan (x + 3), langsung memasukkan P(3) — nilai c diambil dari nol pembagi, sehingga x + 3 memberi c = −3, dan P(3) adalah sisa pembagian oleh (x − 3).

</details>

<details>
<summary><strong>B. Mengapa teorema itu benar</strong></summary>

**Catatan:** Bukti teorema sisa hanya dua baris: tulis P = (x − c)·Q + R (R konstan karena pembagi linear), lalu substitusikan x = c — suku pertama mati dan tersisa R = P(c); subbab melatih membaca bukti ini sebagai konsekuensi langsung algoritma bagi, bukan sebagai keajaiban yang dihafal.

**Brief:**
- **Tujuan:** Pembaca menjelaskan asal teorema sisa dari hubungan P = D·Q + R dan memakainya kembali untuk kasus lain.
- **Poin bahasan:** langkah bukti: (1) pembagi linear → sisa berderajat < 1 → konstan; (2) substitusikan x = c → (c − c)·Q(c) + R = P(c); (3) hasil: R = P(c); konsekuensi: sisa tidak bergantung Q sama sekali; membuktikan ulang sisa contoh A dengan bukti dua baris; struktur yang sama persis berlaku pada pembagian bilangan bulat.
- **Definisi & notasi:** sisa konstan pada pembagi linear; bukti substitusi.
- **Rumus & prosedur:** prosedur bukti: tulis hubungan bagi → tentukan bentuk R → sub x = c → baca R.
- **Contoh & latihan:** ikuti bukti: tunjukkan sisa bagi x³ + 1 oleh (x + 1) = P(−1); selesaikan pembuktian pada P(x) = 5x⁴ − 2x + 7 dengan (x − 10): apa P(10) dan mengapa Q tidak muncul di jawaban.
- **Batas & asumsi:** pembagi linear monik; bukti ditulis sebagai urutan alasan singkat (bukan formalisme gelanggang).
- **Keterkaitan:** menghubungkan Bab 5A dengan Bab 6A.

</details>

<details>
<summary><strong>C. Teorema faktor</strong></summary>

**Catatan:** Kasus sisa nol memperoleh namanya sendiri: bila P(c) = 0, maka (x − c) membagi P tanpa sisa, dan kebalikannya juga benar — dua arah ini menjadikan teorema faktor alat tes faktor yang beroperasi hanya dengan substitusi, tanpa membongkar bentuk.

**Brief:**
- **Tujuan:** Pembaca memakai teorema faktor untuk menguji dan menyatakan faktor suatu polinomial.
- **Poin bahasan:** pernyataan dua arah: (x − c) faktor P ⇔ P(c) = 0; alur tes: substitusikan c → 0 berarti faktor → bukan 0 berarti bukan faktor; perbedaan tes faktor dengan pembagian penuh (jauh lebih murah); kasus bertanda: (2x − 1) faktor ⇔ P(½) = 0; menulis simpulan dalam kalimat faktor.
- **Definisi & notasi:** teorema faktor (dua arah); tes substitusi faktor.
- **Rumus & prosedur:** rumus: P(c) = 0 ⇔ (x − c) | P(x); prosedur: ekstrak c → hitung P(c) → simpulkan faktor / bukan.
- **Contoh & latihan:** uji apakah faktor: (x − 2) untuk x³ − 4x² + 4x; (x + 1) untuk x³ + 2x² + x; (x − 5) untuk x² − 3x − 10; tentukan c lalu hitung: apakah (x + ½) faktor dari 4x³ + 6x² + x − 1.
- **Batas & asumsi:** faktor linear bentuk (x − c); faktor non-linear → bukti berantai (Bab 6E).
- **Keterkaitan:** langsung di atas teorema sisa.

</details>

<details>
<summary><strong>D. Faktor parsial: membagi lalu menyusun ulang</strong></summary>

**Catatan:** Begitu satu faktor ditemukan, kerja sebenarnya baru dimulai: polinomial dibagi oleh faktor itu sehingga derajatnya turun satu, dan hasilnya menjadi lebih kecil untuk dicari faktornya lagi — subbab menetapkan putaran "temukan, bagi, ulangi" sebagai strategi utama menurunkan derajat, lengkap dengan penulisan P sebagai hasil kali penuh pada akhir putaran.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan polinomial bertahap memakai teorema faktor + pembagian.
- **Poin bahasan:** putaran: uji c → P(c) = 0 → bagi (teorema sisa → pembagian bertahap) → hasil lebih kecil → ulangi; menulis kembali P = (x − c)·(hasil bagi) pada tiap putaran; berhenti: derajat 2 → faktor biasa / rumus; kapan henti mencegah pusaran: hasil bagi tidak lagi linear; peran simpulan: hasil akhir = hasil kali seluruh faktor yang ditemukan.
- **Definisi & notasi:** faktor parsial bertahap; penurunan derajat per putaran.
- **Rumus & prosedur:** prosedur: uji kandidat c → sintetis → tulis P = (x − c)·Q → lanjutkan pada Q → hasil akhir: hasil kali.
- **Contoh & latihan:** faktorkan bertahap: x³ − 4x² + x + 6 (diketahui (x − 2) faktor); x³ − 3x² − 4x + 12 (diketahui x = 2 dan x = −2 keduanya memenuhi — apa artinya); 2x³ − x² − 13x − 6 dengan kandidat c = 3.
- **Batas & asumsi:** kandidat akar diberikan atau diuji ringan; kandidat sistematis → Bab 13.
- **Keterkaitan:** menyatukan Bab 5–6.

</details>

<details>
<summary><strong>E. Konsekuensi berantai: akar mengunci faktor</strong></summary>

**Catatan:** Ketika beberapa nilai berbeda semuanya mematikan P(x), masing-masing menyumbang satu faktor linear yang saling bebas — dan karena hasil kali k faktor linear berderajat k, jumlah titik nol yang berbeda tidak pernah melebihi derajat; inilah jembatan pertama buku menuju hubungan derajat–jumlah akar yang dikejar di Bab 7.

**Brief:**
- **Tujuan:** Pembaca menyimpulkan sejumlah faktor linear dari daftar nilai nol dan menautkannya pada derajat.
- **Poin bahasan:** bila P(a) = P(b) = … = 0 dengan nilai berbeda → (x − a), (x − b), … semuanya faktor; hasil kali k faktor → derajat ≥ k → k ≤ derajat P (pembatas pertama); kasus nilai berulang (a sama muncul dua kali) → satu faktor yang sama, perlu pembagian ganda untuk bilangan pangkatnya (Bab 7); menulis P minimal berderajat n dengan n titik nol: P = a(x − r₁)…(x − rₙ); memeriksa dengan mengembangkan sebagian (derajat dan pimpinan).
- **Definisi & notasi:** faktor-faktor bebas dari nilai nol berbeda; pembatas jumlah-nol.
- **Rumus & prosedur:** rumus: n titik nol berbeda → P(x) = (x − r₁)…(x − rₙ)·(faktor sisa) … → deg ≥ n; prosedur: daftar nilai nol → tulis faktornya → derajat total → cocokkan dengan derajat P.
- **Contoh & latihan:** dari data: P(1) = P(−2) = P(3) = 0 dan derajat 4 → tulis bentuk hasil kali paling umum dengan satu parameter pimpinan; tunjukkan polinomial derajat 3 TIDAK bisa punya empat titik nol berbeda; bila P(2) = 0 lalu hasil bagi setelah pembagian pertama juga bernilai 0 di x = 2 → apa artinya bagi faktor itu.
- **Batas & asumsi:** nilai nol berbeda dihitung sekali tiap nilai; jumlah akar tepat (dengan pengulangan) → Bab 7 dan Bab 17.
- **Keterkaitan:** menanam benih teorema dasar polinomial (Bab 17).

</details>

<details>
<summary><strong>F. Latihan rangkap sisa dan faktor</strong></summary>

**Catatan:** Bab ditutup dengan enam butir campuran — hitung sisa tanpa bagi, uji faktor, faktorkan bertahap, dan satu butir parameter — seluruhnya dikerjakan tanpa pembagian panjang penuh kecuali bila diminta; latihan ini menutup jarak antara angka substitusi dan struktur hasil kali.

**Brief:**
- **Tujuan:** Pembaca menerapkan teorema sisa-faktor dalam enam situasi berbeda dengan hasil tervalidasi.
- **Poin bahasan:** peta: "berapa sisa" → teorema sisa; "apakah faktor" → teorema faktor; "faktorkan" → putaran temu-bagi; parameter → pencocokan Bab 2B; membaca c dari pembagi non-monik; pemeriksaan akhir: hasil kali dikembangkan parsial (derajat + pimpinan + satu titik uji); kasus sisa non-nol yang harus dibaca sebagai "bukan faktor".
- **Definisi & notasi:** seluruh perangkat Bab 6; kriteria selesai: alur tepat + hasil faktor/derajat cocok.
- **Rumus & prosedur:** prosedur per butir: baca pertanyaan → pilih alur → hitung → verifikasi (kembalikan hasil kali).
- **Contoh & latihan:** enam butir: (1) sisa x⁴ − 5x + 3 bagi (x + 2); (2) (x − 7) faktor dari x³ − 9x² + 23x − 15?; (3) faktorkan x³ + 6x² + 11x + 6 sepenuhnya (tiga kandidat kecil); (4) bila (x − 1) dan (x + 2) faktor dari x³ + ax² − 4x + b, tentukan a dan b; (5) P(x) = (x − 3)·Q(x) + 7 → berapa P(3); (6) sebutkan tanpa menghitung: maksimal berapa titik nol berbeda untuk derajat 5.
- **Batas & asumsi:** seluruh koefisien real; kandidat sistematis disimpan untuk Bab 13.
- **Keterkaitan:** menutup bagian pembagian; Bab 7 merapikan akar & multiplicitas.

</details>
</details>
