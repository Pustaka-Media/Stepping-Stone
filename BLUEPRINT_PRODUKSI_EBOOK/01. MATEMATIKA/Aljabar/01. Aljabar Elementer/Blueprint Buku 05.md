# Polinomial: Akar, Faktorisasi, dan Teorema Dasar Polinomial

## Daftar Bab Buku 05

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

**Catatan:** Ketika dua polinomial berisi banyak suku bertemu, strateginya tetap satu: kalikan tiap suku kiri dengan seluruh suku kanan lalu kumpulkan hasilnya; setiap hasil parsial ditulis sebagai persamaan berurutan agar tidak ada suku terlewat.

**Brief:**
- **Tujuan:** Pembaca mengalikan dua polinomial multi-suku lengkap dengan penyusunan rapi.
- **Poin bahasan:** jalur baris: tiap suku kiri × kanan (hasil per suku ditulis berurutan lalu digabung); jalur persamaan berurutan: tulis hasil parsial menurut derajat, lalu jumlahkan; audit setiap pasangan suku agar tidak ada yang terlewat; pemeriksaan pre-hitung: derajat hasil dan pimpinan = perkalian masing-masing; kemungkinan beberapa pangkat nol di kanonik hasil.
- **Definisi & notasi:** perkalian dua polinomial — dua jalur penulisan; pemeriksaan awal derajat-pimpinan.
- **Rumus & prosedur:** rumus: (Σaᵢxⁱ)(Σbⱼxʲ) = Σₖ (Σᵢ₊ⱼ₌ₖ aᵢbⱼ)xᵏ; prosedur: sebar → tulis per derajat → jumlahkan koefisien per pangkat → kanonik.
- **Contoh & latihan:** kalikan: (x² + 2x + 3)(x − 1); (2x − 3)(x² + x + 4); (x² − x)(x³ + 2) — verifikasi tiap hasil dengan pemeriksaan derajat & pimpinan.
- **Batas & asumsi:** koefisien real; hasil dibiarkan panjang sebentar sebelum dirapikan (jangan buru-buru menghitung silang). Penyajian algoritme berupa langkah bernomor dan persamaan berurutan, bukan susunan kolom. Jika tata letak bersusun dibutuhkan, gunakan gambar dengan teks alternatif yang menjelaskan operasi dan hasilnya.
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
- **Poin bahasan:** urutan kerja per butir: prediksi derajat+pimpinan → jalankan distributif sebagai persamaan berurutan → tangani tanda → kanonik → cocokkan prediksi; kasus rangkaian tiga faktor bertanda; kasus pangkat kuadrat biner dan trinomial; kasus jawaban berupa identitas nol; pemeriksaan dua-jalur untuk butir tersulit.
- **Definisi & notasi:** seluruh perangkat Bab 4; kriteria selesai: kanonik + prediksi derajat-pimpinan cocok.
- **Rumus & prosedur:** prosedur per butir: prediksi → sebar → tanda → rapikan → verifikasi.
- **Contoh & latihan:** enam butir: (x² − 1)(x² + 1); (3x + 2)(2x − 5); −(x − 1)(x + 1)x; (x − 2)³; (x² + 2x)(x − 1) + x³; tentukan s agar (x + s)(2x − 3) hasilnya berkoefisien x sebesar 1 (cocokkan koefisien).
- **Batas & asumsi:** derajat ≤ 4 pada latihan; pembagian → Bab 5. Penyajian algoritme berupa langkah bernomor dan persamaan berurutan, bukan susunan kolom. Jika tata letak bersusun dibutuhkan, gunakan gambar dengan teks alternatif yang menjelaskan operasi dan hasilnya.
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
- **Poin bahasan:** penyusunan: kanonik kedua polinomial, ruang untuk baris pengurangan; siklus: bagi pangkat tertinggi → kalikan seluruh pembagi → kurangkan (buka tanda!) → turunkan suku berikutnya; koefisien nol untuk pangkat yang absen ditulis eksplisit agar urutan derajat terjaga; kapan berhenti: deg sisa < deg pembagi; sisa 0 = habis; hasil bagi dibaca dari suku-suku yang muncul di atas.
- **Definisi & notasi:** pembagian panjang — algoritma siklis; baris kurang — langkah pengurangan bertanda.
- **Rumus & prosedur:** prosedur: tulis koefisien menurut pangkat dalam senarai → bagi tertinggi → kali & kurang → turunkan → ulangi → baca Q dan R.
- **Contoh & latihan:** kerjakan pembagian panjang: (x² + 7x + 12) ÷ (x + 4); (2x³ − 3x² + x − 5) ÷ (x − 2); (x³ − 1) ÷ (x² + x + 1) (bandingkan dengan identitas beda kuadrat kubik — habis atau tidak).
- **Batas & asumsi:** pembagi bukan 0 dan derajatnya ≥ 0; koefisien real.
- **Keterkaitan:** struktur bersih Bab 1D dan tanda Bab 3B menopang tiap baris.

</details>

<details>
<summary><strong>C. Pembagian sintetis</strong></summary>

**Catatan:** Untuk pembagi bentuk (x − c) — yang paling sering muncul — pembagian panjang bisa dipangkas menjadi senarai satu baris angka: tulis hanya koefisiennya, bawa turun, gandakan-simpan, jumlahkan; jalurnya setara dengan panjang tetapi jauh lebih ringkas, asalkan nilai c ditentukan dengan benar dari pembagi.

**Brief:**
- **Tujuan:** Pembaca menjalankan pembagian sintetis untuk pembagi (x − c) dengan penulisan senarai yang benar.
- **Poin bahasan:** syarat: pembagi persis (x − c) → c dicatat sebelum senarai koefisien; koefisien ditulis lengkap termasuk yang nol; siklus: simpan koefisien pertama → kalikan hasil sementara dengan c → tambah koefisien berikutnya → ulangi; entri terakhir = sisa; membaca Q dari entri sebelumnya (derajat satu lebih rendah dari P); hubungan dengan pembagian panjang (hasil identik); kapan sintetis TIDAK langsung boleh: pembagi bukan bentuk (x − c) (mis. 2x − 1 → tulis ulang dulu atau pakai panjang).
- **Definisi & notasi:** pembagian sintetis — senarai ringkas koefisien; c — nilai nol pembagi.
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
- **Poin bahasan:** penulisan: Q(x) dengan sisa R(x), atau notasi fraksi P/D = Q + R/D; membedakan baris hasil bagi dan baris sisa pada kedua teknik; pemeriksaan balik: (D × Q) + R → cocokkan tiap koefisien dengan P; mengapa pemeriksaan ini lebih andal daripada mengulang pembagian; pemeriksaan cepat: cocokkan derajat dan pimpinan; kesalahan umum: membaca seluruh entri sintetis sebagai koefisien hasil bagi padahal entri terakhir adalah sisa.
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
- **Batas & asumsi:** penyederhanaan bentuk pecahan polinomial hanya menyangkut nilai, bukan pembagian polinomial sebagai operasi formal (pembagian formal di gelanggang → rumpun Gelanggang, Lapangan & Galois).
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
- **Contoh & latihan:** enam butir: (x² − 7x + 10) ÷ (x − 2) [sintetis]; (3x³ + 5x − 1) ÷ (x + 2) [panjang; sertakan koefisien nol untuk pangkat yang absen]; (x³ − 8) ÷ (x − 2) [cek habis?]; (4x² − 1) ÷ (2x + 1) [pembagi non-monik]; (x + 3) ÷ (x − 1) [derajat rendah]; hasil sintetis 1, −2, k dengan sisa 7 untuk (x + 1) → tentukan k dan tulis P(x).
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

<details>
<summary><strong>Bab 7: Akar, multiplicitas, dan Vieta umum</strong></summary>

**Catatan:** Bab ini merapikan seluruh pengetahuan tentang akar menjadi satu sistem: akar sebagai nol polinomial, pangkat berulang yang disebut multiplicitas, pembacaan jumlah akar dari bentuk terfaktor, sampai dua rumus Vieta yang mengikat koefisien dengan jumlah dan hasil kali akar — kerangka yang nanti menjadi tulang punggung teorema dasar (Bab 17).

<details>
<summary><strong>A. Akar sebagai nol polinomial</strong></summary>

**Catatan:** Akar didefinisikan dengan satu persyaratan tunggal — nilai yang membuat P bernilai nol — dan karena itu "mencari akar" adalah kebalikan "menyusun P": keduanya memakai objek yang sama; subbab juga merapikan bedanya akar nyata dan akar non-nyata (yang hanya didefinisikan setelah bilangan kompleks tersedia di Bab 15).

**Brief:**
- **Tujuan:** Pembaca menentukan akar sebuah polinomial melalui substitusi dan menautkannya dengan persamaan.
- **Poin bahasan:** definisi: c akar P ⇔ P(c) = 0; mengapa akar = penyelesaian P(x) = 0 (kaitkan dengan persamaan Buku 03 — objeknya sama, sudut pandangnya kini objek); menghitung P(c) substitusi (Buku 05 Bab 1A); akar nyata vs akar yang butuh bilangan lebih luas (Bab 15); menulis daftar akar dengan notasi {…}; akar 0: terjadi saat suku konstanta nol.
- **Definisi & notasi:** akar (nol polinomial) — nilai c dengan P(c) = 0; himpunan akar mencatat setiap nilai berbeda sekali. Multiplicitas akar (pangkat faktor) m berarti P(x) = (x − c)^m Q(x), Q(c) ≠ 0, untuk polinomial P tak nol; m bilangan bulat positif. Penghitungan dengan multiplicitas mengulang c sebanyak m kali; pembahasan rinci pada Bab 7C. Awal pembahasan memakai bilangan real.
- **Rumus & prosedur:** prosedur cari akar: bentuk rapi → substitusikan kandidat → cocokkan nol → daftarkan; atau faktorkan lalu baca dari hasil kali.
- **Contoh & latihan:** tentukan semua akar nyata: P(x) = x² − 9; P(x) = x(x − 2)(x + 5); P(x) = x² + 4 (tanpa akar nyata — tandai dulu, putuskan penuh setelah Bab 17); hitung P(−1) untuk P(x) = 2x³ − x lalu simpulkan akar atau bukan.
- **Batas & asumsi:** nyata lebih dulu; keberadaan akar non-real → Bab 15–17.
- **Keterkaitan:** memakai persamaan Buku 03 sebagai gerbang.

</details>

<details>
<summary><strong>B. Akar dan faktor: dua wajah satu kebenaran</strong></summary>

**Catatan:** Setiap akar menuliskan dirinya sebagai faktor linear dan kebalikannya — relasi dua arah teorema faktor kini dijadikan alat tulis harian: dari daftar akar → bentuk hasil kali; dari bentuk terfaktor → daftar akar; keduanya hanya membalik arah baca.

**Brief:**
- **Tujuan:** Pembaca berpindah bebas antara daftar akar dan bentuk hasil kali faktor linear.
- **Poin bahasan:** c akar ⇔ (x − c) faktor (teorema faktor Bab 6C); dari akar a, b, c → P = k(x − a)(x − b)(x − c) dengan k parameter pimpinan; dari bentuk terfaktor → akar dibaca langsung termasuk akar berulang; kapan k ≠ 1 (infiniti polinomial dengan akar sama); membaca akar dari faktor berpangkat: (x − 3)² memberi akar 3 dengan multiplicitas 2 (Bab 7C); pemeriksaan: derajat hasil kali = jumlah pangkat = derajat.
- **Definisi & notasi:** parameter pimpinan k; translasi akar ⇔ faktor.
- **Rumus & prosedur:** rumus: akar {r₁…rₙ} → P(x) = aₙ(x − r₁)…(x − rₙ); prosedur: pilih arah → tulis → periksa derajat.
- **Contoh & latihan:** tulis polinomial pimpinan 1 dengan akar 2, −1, 5; baca seluruh akar dari P(x) = −2(x + 4)²(x − 1); tentukan k bila k(x − 3)(x + 3) harus berkoefisien x² sebesar 6.
- **Batas & asumsi:** daftar akar lengkap (real dulu); daftar parsial → faktor parsial Bab 6D.
- **Keterkaitan:** memakai Bab 6C–E.

</details>

<details>
<summary><strong>C. Multiplicitas: akar yang berulang</strong></summary>

**Catatan:** Sebuah nilai bisa menjadi nol polinomial lebih dari sekali — tanda persisnya adalah faktornya berpangkat lebih dari satu; dan pangkat itu (multiplicitas) menentukan berapa kali akar dihitung dalam jumlah akar nanti, sehingga kebiasaan "menyebut akar sekali meski berpangkat tiga" segera ditinggalkan.

**Brief:**
- **Tujuan:** Pembaca menentukan multiplicitas suatu akar dari bentuk terfaktor maupun dari pembagian berulang.
- **Poin bahasan:** definisi: akar c berpangkat m bila (x − c)ᵐ membagi P tetapi (x − c)ᵐ⁺¹ tidak; membaca dari bentuk: (x − 2)³ → akar 2 multiplicitas 3; menentukan lewat pembagian bertahap: bagi sekali → hasil bagi masih 0 di c? → bagi lagi (Bab 6D dengan uji ulang); mengapa akar berpangkat genap dan ganjil berbeda perilaku grafiknya (rujuk Buku 06); menjumlahkan akar: tiap akar dihitung sebanyak multiplicitasnya.
- **Definisi & notasi:** multiplicitas akar m — pangkat faktor linear (x − c) setelah seluruh faktor itu dikeluarkan; akar sederhana memiliki m = 1, akar berulang memiliki m ≥ 2, dan akar kembar memiliki m = 2.
- **Rumus & prosedur:** prosedur: baca bentuk terfaktor → ekstrak pangkat faktor → multiplicitas; atau bagi berulang sampai hasil bagi tak lagi nol di c.
- **Contoh & latihan:** sebutkan seluruh akar beserta multiplicitasnya: (x − 1)²(x + 6); x³ − 3x² + 3x − 1 (faktorkan dulu, kenali bentuk hasil kali tiga faktor identik); dari dua pembagian sintetis bersisa nol di c = −1, simpulkan faktor (x + 1)² dan multiplicitas sedikitnya 2; jika hasil bagi terakhir tidak nol di −1, simpulkan multiplicitas tepat 2.
- **Batas & asumsi:** multiplicitas dihitung pada faktor linear polinomial nyata; pembacaan bentuk lain → Bab 11.
- **Keterkaitan:** menyiapkan penghitungan akar Bab 7D dan faktorisasi Bab 12.

</details>

<details>
<summary><strong>D. Membaca jumlah akar dari bentuk terfaktor</strong></summary>

**Catatan:** Dari bentuk hasil kali, jumlah akar tidak perlu dicari — tinggal dibaca: berapa banyak faktor linear (dihitung dengan pengulangan pangkatnya), dan untuk apa bentuk faktor non-linear yang tersisa; subbab mematangkan pembacaan ini termasuk pada kasus faktor tak terfaktor lanjut.

**Brief:**
- **Tujuan:** Pembaca menghitung jumlah akar (dengan pengulangan) dan memilah mana yang nyata dari bentuk terfaktor.
- **Poin bahasan:** tiap (x − c)ᵏ menyumbang k akar (nilai c dihitung k kali); faktor kuadrat tanpa akar real (D < 0) menyumbang 0 akar nyata (rujuk Buku 03 Bab 8C) — total akar seluruhnya tetap dijumlah sesuai derajat setelah Bab 17; memisahkan "jumlah nyata" dan "jumlah penuh"; membaca faktor kuadrat yang terfaktor lagi di real; kaitan: jumlah nyata ≤ derajat.
- **Definisi & notasi:** jumlah akar berpengulangan; akar nyata vs total.
- **Rumus & prosedur:** rumus: deg P = Σ pangkat seluruh faktor (nyata maupun belum); prosedur: identifikasi pangkat tiap faktor → jumlahkan → bandingkan derajat (selalu cocok!).
- **Contoh & latihan:** hitung: jumlah akar nyata dan total dari (x − 2)³(x + 1)(x² + 9); dari x⁴ − 16 (faktorkan penuh dulu — berapa nyata, berapa total); tentukan pangkat k bila (x − 1)ᵏ membagi xᵏ − 1 (uji ringan).
- **Batas & asumsi:** pembacaan "total" memakai kelengkapan akar yang dibuktikan Bab 17 — di sini cukup sebagai konsistensi derajat-faktor.
- **Keterkaitan:** jembatan ke teorema dasar Bab 17.
- **Kesalahan umum:** menghitung akar dari daftar NILAI berbeda saja — (x − 2)³(x + 1) memberi empat akar berpengulangan (2 tiga kali, −1 sekali), bukan dua, dan pembacaan inilah yang menjaga jumlahnya sama dengan derajat.

</details>

<details>
<summary><strong>E. Vieta umum: jumlah dan hasil kali akar</strong></summary>

**Catatan:** Dua rumus Vieta menautkan koefisien dan akar tanpa perlu mencari akarnya satu per satu — dan karena tandanya bergantung pada posisi koefisien maupun ganjil-genap derajat, subbab memasangnya sebagai pola berpola yang dibaca dari bentuk kanonik pimpinan-1, lengkap dengan tiga butir latihan menangkap tanda.

**Brief:**
- **Tujuan:** Pembaca memakai rumus jumlah dan hasil kali akar (Vieta) untuk derajat 2 dan 3 serta memperluas polanya.
- **Poin bahasan:** untuk pimpinan 1: jumlah akar = −koefisien xⁿ⁻¹; hasil kali akar (n genap) = konstanta; hasil kali (n ganjil) = −konstanta; kuadrat: r₁ + r₂ = −b, r₁r₂ = c (dasar dari Buku 03); kubik: r₁+r₂+r₃ = −b; pasangan dua-dua; mengapa tanda bergeser (faktor (x − r) menghasilkan tanda −r saat dibuka); memakai tanpa mencari akar: menyelesaikan pertanyaan r₁² + r₂² dari jumlah dan hasil kali.
- **Definisi & notasi:** relasi Vieta; pertanyaan simetris akar (jumlah kuadrat, hasil kali pasangan).
- **Rumus & prosedur:** rumus: pimpinan 1 derajat n: Σrᵢ = −aₙ₋₁; Πrᵢ = (−1)ⁿ·a₀; prosedur: tulis kanonik → baca koefisien → terapkan → evaluasi bentuk simetris.
- **Contoh & latihan:** untuk P(x) = x² − 5x + 6: baca jumlah & hasil kali (tanpa mencari akar), lalu cocokkan dengan akar nyata; untuk x³ − 4x² + x − 12: baca tiga angka Vieta; jika r₁ + r₂ = 4 dan r₁r₂ = −1 → tulis polinomial kuadratnya (gerbang Bab 8B).
- **Batas & asumsi:** rumus untuk kanonik pimpinan 1; pimpinan aₙ ≠ 1 → bagi dulu dengan aₙ (koefisien menjadi pecahan).
- **Keterkaitan:** merangkum akar sebagai kumpulan terkendali; Bab 8 membalik rumusnya.

</details>

<details>
<summary><strong>F. Latihan rangkap akar dan Vieta</strong></summary>

**Catatan:** Bab ditutup dengan enam butir — baca akar dari bentuk, translasi akar-faktor, multiplicitas lewat pembagian berulang, hitung jumlah akar nyata-vs-total, dan dua butir Vieta berpola tanda — seluruhnya dikerjakan tanpa memfaktorkan berlebihan, karena kemampuan MEMBACA lebih diutamakan daripada menghafal pola faktorisasi.

**Brief:**
- **Tujuan:** Pembaca mengoperasikan seluruh perangkat akar-multiplicitas-Vieta dalam enam situasi.
- **Poin bahasan:** peta: bentuk terfaktor → baca langsung; bentuk kanonik → Vieta; butir berpangkat → pembagian berulang; pemeriksaan silang: cocokkan Vieta dengan akar bila bisa ditemukan; kasus faktor tanpa akar real pada hitungan nyata; menjaga tanda Vieta (ganjil-genap).
- **Definisi & notasi:** seluruh perangkat Bab 7; kriteria selesai: jawaban + konsistensi derajat (jumlah total = deg).
- **Rumus & prosedur:** prosedur per butir: kenali bentuk → pilih alat (baca/Vieta/pembagian) → hitung → cocokkan derajat.
- **Contoh & latihan:** enam butir: (1) akar + multiplicitas dari (x + 2)²(x − 7)³; (2) tulis P pimpinan 3 dengan akar 0, 4; (3) nyatakan kembali akar dari x² + 9x + 20 tanpa rumus kuadrat; (4) jumlah nyata & total untuk (x² + 1)(x − 5)²; (5) Vieta untuk 2x² − 6x + 4 (setelah pimpinan 1); (6) jika akar x² + px + q berjumlah 7 dan berbeda 1 → p dan q (bentuk sistem ringan).
- **Batas & asumsi:** akar non-real nyatakan simbolis bila perlu; penuh baru setelah Bab 17.
- **Keterkaitan:** Bab 8 membalik seluruh alat ini untuk menyusun polinomial.

</details>
</details>

<details>
<summary><strong>Bab 8: Menyusun polinomial dari syarat</strong></summary>

**Catatan:** Bab ini membalik seluruh kerja sebelumnya: bukan mencari akar dari polinomial, melainkan menyusun polinomial dari akar dan syarat yang diberikan — dengan satu prinsip penentu: pilih bentuk paling rendah yang memenuhi semua syarat, lalu pakai parameter sesedikit mungkin; terlalu banyak parameter berarti syarat belum habis dibaca.

<details>
<summary><strong>A. Dari daftar akar ke bentuk hasil kali</strong></summary>

**Catatan:** Jalan pertama menyusun polinomial sudah dipersiapkan Bab 7B: akar-akar menuliskan faktornya, lalu satu parameter pimpinan menyelesaikan sisanya — subbab mematangkan pemilihan antara "pimpinan ditentukan" dan "pimpinan dibiarkan bebas" sesuai isi pertanyaan.

**Brief:**
- **Tujuan:** Pembaca menyusun polinomial dari daftar akar (lengkap/parsial) dengan parameter yang tepat.
- **Poin bahasan:** akar lengkap → P = aₙ(x − r₁)…(x − rₙ); akar parsial → sisa faktornya dibiarkan berupa f(x) generik derajat tertentu (atau tambahkan faktor bebas); bila derajat total ditentukan → jumlah pangkat faktor wajib cocok; bila pimpinan ditentukan → substitusi syaratnya; bila pertanyaan "semua polinomial …" → parameter dibiarkan; memeriksa: derajat + satu nilai uji.
- **Definisi & notasi:** konstruksi berparameter; penyebut syarat (derajat/pimpinan) vs penyebut bebas.
- **Rumus & prosedur:** prosedur: tulis faktor dari tiap akar → tentukan pangkat dari multiplicitas → pilih parameter → isi syarat → verifikasi derajat & satu titik.
- **Contoh & latihan:** susun: pimpinan 2 dengan akar −1, 3 (multiplicitas 2 untuk 3); derajat 3 dengan akar 0 dan 5, pimpinan bebas; semua polinomial derajat 2 dengan akar 4 dan −4 (apa bentuk paling umumnya).
- **Batas & asumsi:** akar real dulu; akar non-real → konstruksi khusus setelah Bab 18.
- **Keterkaitan:** membalik Bab 7B.

</details>

<details>
<summary><strong>B. Dari Vieta terbalik: jumlah dan hasil kali</strong></summary>

**Catatan:** Ketika yang diketahui bukan akarnya melainkan jumlah dan hasil kalianya, Vieta dibalik: kuadrat dari dua syarat itu langsung menjadi x² − Sx + P, dan kubik dari tiga potongan koefisien — tanpa satu pun akar perlu ditemukan; inilah keuntungan terbesar menyimpan relasi, bukan nilai.

**Brief:**
- **Tujuan:** Pembaca menyusun polinomial (derajat 2–3) dari data jumlah/hasil kali akar lewat pembalikan Vieta.
- **Poin bahasan:** kuadrat: dari S dan P → x² − Sx + P; kubik: x³ − (Σr)x² + (Σ pasangan)x − (Πr) dengan tanda hasil kali bergantung ganjil-genap; bila pimpinan ≠ 1 → kalikan seluruh bentuk dengan aₙ; memeriksa dengan pola Vieta maju (Bab 7E) sebagai verifikasi dua arah; kasus akar tidak nyata namun data nyata → bentuk tetap sama.
- **Definisi & notasi:** pembalikan Vieta; bentuk kanonik dari data simetris.
- **Rumus & prosedur:** rumus: kuadrat: x² − Sx + P; kubik: x³ − Sx² + S₂x − P (S₂ = Σ pasangan); prosedur: identifikasi data → susun koefisien dengan tanda benar → (× aₙ bila perlu) → verifikasi maju.
- **Contoh & latihan:** tulis polinomial: akar berjumlah 5 dan berperkalian 6; kubik dengan Σr = 2, Σ pasangan = −3, Πr = 4; periksa hasil kuadrat Anda dengan mencari akarnya (akar nyata tentu ketemu).
- **Batas & asumsi:** data berupa bilangan nyata; konjugat non-real menghasilkan koefisien nyata (Bab 18 menegaskan).
- **Keterkaitan:** membalik Bab 7E.

</details>

<details>
<summary><strong>C. Dari nilai pada beberapa titik</strong></summary>

**Catatan:** Syarat seperti "P(1) = 3 dan P(−1) = 7" tidak langsung menentukan akar, tetapi tetap menekan koefisien: masukkan bentuk kanonik berparameter lalu substitusikan — tiap titik memberi satu persamaan, dan jumlah persamaan itulah yang mengunci parameter; subbab juga menanam batas: tanpa batasan derajat, jawabannya selalu berpuluh-puluh bentuk.

**Brief:**
- **Tujuan:** Pembaca menentukan koefisien polinomial dari nilai-nilai yang diketahui pada titik-titik tertentu.
- **Poin bahasan:** tulis bentuk paling umum sesuai derajat yang disyaratkan (P(x) = ax² + bx + c) → substitusikan tiap titik → sistem koefisien (Bab 2B); jumlah syarat = jumlah parameter yang bisa dikunci; kasus titik nol (P(2) = 0) → langsung fakta faktor (teorema faktor) — lebih kuat dari substitusi biasa; menandai "derajat tidak dinyatakan" → asumsikan paling rendah lalu tulis catatan.
- **Definisi & notasi:** syarat nilai; sistem koefisien dari substitusi.
- **Rumus & prosedur:** prosedur: pilih bentuk berderajat minimum → substitusikan tiap titik → selesaikan parameter → verifikasi balik ke semua titik.
- **Contoh & latihan:** tentukan P berderajat ≤ 2 dengan P(0) = 1, P(1) = 4, P(−1) = 0; dari P(2) = 0 dan P(3) = 0 serta derajat 2 → bentuknya (dibandingkan dengan Bab 8A); bila hanya P(1) = 5 yang diketahui untuk derajat 2 → berapa kebebasan tersisa (sebutkan bentuk umumnya).
- **Batas & asumsi:** titik sebanyak parameter untuk solusi unik; lebih sedikit → solusi berparameter.
- **Keterkaitan:** memakai pencocokan Bab 2B.

</details>

<details>
<summary><strong>D. Syarat derajat dan keunikan solusi</strong></summary>

**Catatan:** Tidak semua paket syarat mengunci satu polinomial — subbab ini membaca kecukupan: masing-masing syarat menekan berapa parameter, kapan solusi unik, dan kapan masih berparameter; keputusan "bentuk paling rendah yang memenuhi" menjadi hukum pemilihan yang menjaga jawaban tetap ringkas.

**Brief:**
- **Tujuan:** Pembaca menilai kecukupan syarat dan menyusun bentuk unik atau berparameter secara sadar.
- **Poin bahasan:** jumlah parameter bentuk derajat n = n + 1 (koefisien); tiap syarat independen mengurangi satu (bila tidak menggandakan); keunikan: syarat ≥ parameter; kasus kontradiksi antar syarat → tidak ada polinomial yang memenuhi; memilih derajat minimum lebih dulu → baru naik bila tak cukup; menulis simpulan: "P unik" / "P ber-parameter …" / "tidak ada".
- **Definisi & notasi:** parameter kebebasan; syarat independen; bentuk-minimum.
- **Rumus & prosedur:** prosedur: hitung parameter bentuk minimum → cocokkan dengan jumlah syarat → susun sistem → simpulkan status → tulis bentuk akhir.
- **Contoh & latihan:** putuskan status lalu susun: (1) derajat ≤ 1 dengan dua titik berbeda; (2) derajat ≤ 2 dengan dua titik; (3) derajat ≤ 2 dengan P(1) = 2 dan P(1) = 5 (baca pelan-pelan); (4) derajat ≤ 2 dengan tiga titik kolinear — kontradiksi atau ada?
- **Batas & asumsi:** titik diberikan eksplisit; syarat implisit lain (pimpinan dll.) dihitung sebagai syarat tambahan.
- **Keterkaitan:** merangkum Bab 8A–C.

</details>

<details>
<summary><strong>E. Latihan konstruksi rangkap</strong></summary>

**Catatan:** Bab ditutup dengan lima butir konstruksi campuran — dari akar, dari Vieta terbalik, dari nilai titik, dan dua butir kecukupan-syarat — dengan satu bentuk pengecekan universal: setelah menyusun, derajat diperiksa lalu SELURUH syarat asli disubstitusikan kembali satu per satu.

**Brief:**
- **Tujuan:** Pembaca memilih jalur konstruksi yang tepat dan memverifikasi hasil terhadap seluruh syarat.
- **Poin bahasan:** peta: akar → hasil kali; jumlah/hasil-kali → Vieta balik; nilai titik → sistem koefisien; kecukupan → hitung parameter; verifikasi ganda: derajat + substitusi semua syarat; menyederhanakan jawaban akhir (kalikan parameter bila perlu); kasus solusi berparameter → tulis dengan parameter bebasnya.
- **Definisi & notasi:** seluruh perangkat Bab 8; kriteria selesai: semua syarat terpenuhi + bentuk paling ringkas.
- **Rumus & prosedur:** prosedur per butir: baca syarat → pilih jalur → susun → verifikasi → tulis.
- **Contoh & latihan:** lima butir: (1) akar 1, 2, 3 dengan pimpinan −1; (2) Σr = 0, Πr = −8 untuk kuadrat pimpinan 1; (3) P(−1) = 0, P(0) = 0, P(1) = 4 dengan derajat minimum; (4) derajat ≤ 2 dengan tiga titik (0,1), (1,3), (2,7) — kolinear atau tidak (apakah solusi ada?); (5) semua polinomial kuadrat dengan akar berjumlah 6 (berparameter apa saja).
- **Batas & asumsi:** seluruh syarat real; konstruksi kompleks → Bab 18.
- **Keterkaitan:** menutup konstruksi; Bab 9 membuka faktorisasi sebagai alat bongkar.

</details>
</details>
<details>
<summary><strong>Bab 9: Faktorisasi dasar: tinjau dan langkah pertama</strong></summary>

**Catatan:** Faktorisasi adalah kebalikan pengembangan yang sudah dikuasai Bab 4 — hanya kali ini hasil kanonik dipecah kembali menjadi hasil kali — dan karena sebagian besar pola sudah pernah dilihat pada persamaan dan identitas, bab ini menata ulang pengetahuan tersebar itu menjadi urutan langkah: tarik faktor bersama lebih dulu, baru kenali pola di sisanya.

<details>
<summary><strong>A. Faktorisasi sebagai kebalikan pengembangan</strong></summary>

**Catatan:** Hubungan dua arah dipasang ulang secara eksplisit: mengembangkan mengubah hasil kali menjadi jumlah, memfaktorkan mengubah jumlah kembali menjadi hasil kali — dan karena itulah setiap jawaban faktorisasi WAJIB dapat dikembangkan ulang untuk memeriksanya, suatu verifikasi murah yang sering dilewatkan.

**Brief:**
- **Tujuan:** Pembaca menjelaskan faktorisasi sebagai operasi balikan pengembangan dan memeriksanya dua arah.
- **Poin bahasan:** diagram: hasil kali ⇔ jumlah (kembangkan ↔ faktorkan); tujuan faktorisasi: memperlihatkan akar, mempersingkat bentuk, membagi habis; mengapa hasil faktorisasi tidak unik pada parameter (mis. k faktor); verifikasi wajib: kembalikan hasil kali → cocok dengan asli (derajat + pimpinan + satu titik uji); menentukan "selesai": semua faktor sudah berderajat 1 atau tak terfaktor lanjut pada nyata.
- **Definisi & notasi:** faktorisasi (over real); kriteria selesai faktorisasi.
- **Rumus & prosedur:** prosedur: bentuk kanonik → tarik faktor bersama → kenali pola → ulangi pada tiap faktor → kembangkan untuk verifikasi.
- **Contoh & latihan:** tulis kembali sebagai hasil kali lalu verifikasi: x² + 5x + 6; 2x² − 8; tunjukkan (x + 3)(x + 4) dan x² + 7x + 12 adalah dua arah satu bentuk; faktorkan x³ + 2x² + x lalu kembangkan hasilnya.
- **Batas & asumsi:** real; berhenti bila tak terfaktor real (bukan berarti gagal).
- **Keterkaitan:** membalik Bab 4B.

</details>

<details>
<summary><strong>B. Tarik faktor bersama</strong></summary>

**Catatan:** Faktor bersama dikeluarkan dengan membagi setiap suku, bukan menghapus suku. Untuk koefisien bulat, gunakan FPB nilai mutlak koefisien dan pangkat variabel terkecil di antara suku tak nol; hasil diverifikasi dengan distributif.

**Brief:**
- **Tujuan:** Pembaca mengeluarkan faktor bersama koefisien dan variabel dari polinomial berkoefisien bulat, lalu memverifikasinya.
- **Poin bahasan:** gabungkan suku sejenis lebih dulu; pilih g sebagai FPB nilai mutlak semua koefisien tak nol dan m sebagai pangkat terkecil pada suku tak nol; setiap suku harus dibagi g·x^m; suku yang sama dengan faktor menyisakan 1, bukan hilang. Setelah faktor bersama maksimal dikeluarkan, tidak ada faktor koefisien bulat > 1 atau faktor x yang membagi semua suku sisa; faktor polinomial lain masih mungkin ada.
- **Definisi & notasi:** P(x) = Σᵢ aᵢx^{kᵢ} tak nol, aᵢ bulat tak nol dan kᵢ bulat nonnegatif; g = FPB(|a₁|, …, |aₙ|) > 0; m = minᵢ kᵢ; aᵢ′ = aᵢ/g.
- **Rumus & prosedur:** P(x) = g·x^m Σᵢ aᵢ′x^{kᵢ−m}. Gabungkan suku sejenis → tentukan g dan m → bagi setiap suku → tulis faktor di luar kurung → kembangkan balik. Contoh 4x³ − 6x² = 2x²(2x − 3). Menarik −g·x^m juga sah jika semua tanda di dalam dibalik.
- **Contoh & latihan:** faktorkan 4x³ − 6x² = 2x²(2x − 3); x⁴ − 2x³ + x² = x²(x² − 2x + 1), lalu periksa pola sisa; −8x³ + 12x² − 4x = −4x(2x² − 3x + 1); 6x² + 9x − 15 = 3(2x² + 3x − 5). Untuk −x² + 5x − 7, jelaskan pilihan menarik −1 tanpa mengklaim faktor variabel bersama.
- **Batas & asumsi:** polinomial satu variabel berkoefisien bulat, bukan polinomial nol; FPB diterapkan pada koefisien tak nol. Faktor bersama dikeluarkan sebelum pola lain; koefisien rasional dapat dibawa ke bulat dengan penyebut bersama.
- **Keterkaitan:** gerbang seluruh faktorisasi buku.
- **Kesalahan umum:** menarik faktor yang tidak membagi semua suku atau menghilangkan suku yang habis dibagi. Pada 6x² − 9x + 4x, gabungkan dulu menjadi 6x² − 5x = x(6x − 5); faktor koefisien 3 tidak membagi seluruh koefisien.

</details>

<details>
<summary><strong>C. Pola tiga suku: (x + a)(x + b)</strong></summary>

**Catatan:** Trinomial pimpinan-1 langsung terbaca dari pasangan konstanta: yang dijumlah = koefisien tengah, yang diperkalian = konstanta — dan karena tanda konstanta mengunci pilihan pasangan, subbab memasang senarai tanda per selang kecil untuk empat kombinasi (+/−) agar pencarian pasangan tidak lagi trial-and-error tanpa arah.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan trinomial x² + px + q melalui pasangan konstanta bertanda.
- **Poin bahasan:** pola monik x² + (a + b)x + ab = (x + a)(x + b); tanda konstanta menentukan kemungkinan tanda pasangan. Untuk Ax² + Bx + C, A ≠ 0, cari r + s = B dan rs = AC, lalu pecah suku tengah dan kelompokkan; verifikasi dengan pengembangan. Bila pasangan rasional belum ditemukan, jangan menyimpulkan tak terfaktor real.
- **Definisi & notasi:** pasangan konstanta; pola trinomial pimpinan-1.
- **Rumus & prosedur:** monik: x² + px + q = (x + a)(x + b) jika a + b = p dan ab = q. Nonmonik: cari r + s = B, rs = AC → Ax² + rx + sx + C → kelompokkan faktor. Contoh 2x² + 7x + 3: AC = 6, r = 6, s = 1 → 2x² + 6x + x + 3 → 2x(x + 3) + (x + 3) → (2x + 1)(x + 3).
- **Contoh & latihan:** faktorkan x² + 7x + 12; x² − 5x + 6; x² − 9 (pola selisih kuadrat, subbab D); x² − 4x + 4; 2x² + 7x + 3 (gunakan prosedur AC di atas).
- **Batas & asumsi:** akar rasional dulu; tak ketemu pasangan → tandai (Bab 12 menyediakan kandidat sistematis). Tempat utama pemfaktoran polinomial umum dan latihan pemilihan faktor; Buku 02 Bab 19 hanya pola identitas, Buku 03 Bab 6 memakai faktor untuk mencari akar, bukan mengulang katalog faktor.
- **Keterkaitan:** memakai pola Buku 02 dan pengalaman Buku 03 Bab 6.

</details>

<details>
<summary><strong>D. Beda kuadrat dan kuadrat sempurna</strong></summary>

**Catatan:** Dua identitas faktorisasi paling berguna dipisahkan dengan jelas: selisih dua kuadrat yang terbuka menjadi dua faktor linear berlawanan-tanda, dan kuadrat sempurna yang justru menggabungkan kembali menjadi persegi tunggal — yang pertama memperpendek, yang kedua malah menyatukan, dan keduanya sering tertukar dalam latihan terburu-buru.

**Brief:**
- **Tujuan:** Pembaca memakai beda kuadrat dan pengenalan kuadrat sempurna pada trinomial (dan bentuk lain).
- **Poin bahasan:** a² − b² = (a − b)(a + b) — ingat: hanya SELISIH, bukan jumlah; bentuk tak langsung: x⁴ − 9 = (x²)² − 3² → mungkin bisa lagi (cek D sisa!); kuadrat sempurna: a² ± 2ab + b² = (a ± b)² — dikenali dari tanda tengah dan akar konstanta; mengapa a² + b² tidak terfaktor nyata (Bab 17 menegaskan); hubungan dengan diskriminan Buku 03: kuadrat sempurna = D 0.
- **Definisi & notasi:** beda kuadrat (tinjau menyeluruh); kuadrat sempurna.
- **Rumus & prosedur:** rumus: a² − b² = (a − b)(a + b); a² ± 2ab + b² = (a ± b)²; prosedur: tulis sebagai beda dua persegi → faktorkan → cek apakah tiap faktor bisa lagi.
- **Contoh & latihan:** faktorkan: 9x² − 25; x⁴ − 16x² (tarik x² dulu, baru beda kuadrat); x² − 6x + 9; 4x² + 12x + 9; tunjukkan x² + 9 tidak terfaktor nyata dengan memeriksa D.
- **Batas & asumsi:** hanya pola dua langkah; bentuk empat suku → Bab 10A. Tempat utama pemfaktoran polinomial umum dan latihan pemilihan faktor; Buku 02 Bab 19 hanya pola identitas, Buku 03 Bab 6 memakai faktor untuk mencari akar, bukan mengulang katalog faktor.
- **Keterkaitan:** menyempurnakan tinjau Buku 02–03.

</details>

<details>
<summary><strong>E. Rangkaian bertahap: keluarkan lalu kenali pola</strong></summary>

**Catatan:** Sebagian besar soal faktorisasi bukan satu langkah — ada yang perlu tarik dulu baru beda kuadrat, ada yang tarik lalu trinomial — dan kuncinya adalah melatih MEMERIKSA ULANG hasil tiap tahap: sebelum mencari pola berikutnya, lihat lagi isi dalam kurung; kegagalan terbanyak justru berhenti pada tahap yang belum selesai.

**Brief:**
- **Tujuan:** Pembaca menjalankan rangkaian faktorisasi bertahap dengan pemeriksaan per tahap.
- **Poin bahasan:** urutan baku: tarik bersama → cek pola → faktorkan tiap hasil → cek lagi; tahap mana sering berhenti prematur: setelah keluarkan x, isinya masih beda-kuadrat; membedakan "tak terfaktor" dengan "belum selesai"; menulis seluruh tahap (jangan lompat); verifikasi akhir mengembangkan penuh.
- **Definisi & notasi:** faktorisasi bertahap; pemeriksaan per tahap.
- **Rumus & prosedur:** prosedur per butir: tarik → pola → ulangi cek → selesai bila semua faktor final → verifikasi.
- **Contoh & latihan:** faktorkan sampai tuntas: 2x³ − 8x; x⁴ − 5x² + 4; 3x³ − 12x² + 12x; −x⁴ + 16 (arah tanda dulu); x³ − 4x (dua langkah: tarik x dulu, baru pola berikutnya).
- **Batas & asumsi:** berhenti bila faktor tersisa tak terfaktor nyata (tulis demikian); kelanjutan kuadrat tersisa → rumus akar bila perlu.
- **Keterkaitan:** merangkum Bab 9A–D.

</details>

<details>
<summary><strong>F. Latihan rangkap faktorisasi dasar</strong></summary>

**Catatan:** Bab ditutup dengan enam butir campuran yang sengaja berurutan dari mudah ke berlapis — trinomial polos, beda kuadrat tak langsung, penarikan dengan tanda negatif, sampai tiga-tahap — seluruhnya ditutup verifikasi kembalikan-hasil-kali; enam butir ini adalah pemanasan wajib sebelum bentuk-bentuk khas Bab 10.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan enam faktorisasi campuran dengan urutan baku dan verifikasi.
- **Poin bahasan:** urutan baku tetap: kanonik → tarik → pola → cek ulang → verifikasi; kasus tanda negatif di pimpinan (tarik −1 dulu agar pola terbaca); kasus beda kuadrat berlapis; kasus trinomial yang tak terfaktor nyata → tulis apa adanya + alasan D < 0; membandingkan derajat faktor × = derajat asli; penulisan hasil: faktor terurut rapi.
- **Definisi & notasi:** seluruh perangkat Bab 9; kriteria selesai: semua faktor final + verifikasi cocok.
- **Rumus & prosedur:** prosedur per butir: jalur baku → verifikasi.
- **Contoh & latihan:** enam butir: x² + 9x + 20; 49 − x²; 12x³ − 18x²; −2x² + 8; x⁴ − 10x² + 25 (bentuk apa — kelipatan pola); 6x³ + 9x² − 6x.
- **Batas & asumsi:** seluruh bentuk satu variabel nyata; pola khas berderajat tinggi → Bab 10.
- **Keterkaitan:** menutup dasar; Bab 10 naik ke bentuk khas.

</details>
</details>

<details>
<summary><strong>Bab 10: Faktorisasi lanjutan: empat suku dan bentuk pangkat</strong></summary>

**Catatan:** Bab ini membuka tiga wilayah yang tidak tertangani bentuk dasar: empat suku yang harus dikelompokkan, identitas pangkat kubik, serta polinomial pangkat tinggi yang ternyata masih bisa dipecah berkat susunan simetrisnya — semuanya tetap bertumpu pada langkah lama (tarik bersama dan beda kuadrat), hanya ditambah satu keberanian: mengatur ulang atau menambah-mengurangi dengan sadar.

<details>
<summary><strong>A. Empat suku: kelompokkan dua-dua</strong></summary>

**Catatan:** Grouping adalah tarik-faktor bersama yang dijalankan dua kali: empat suku dipecah dua-dua, tiap kelompok menarik faktornya sendiri, lalu faktor kembar di luar ditarik sekali lagi — dan bila langkah terakhir tidak menemukan kembar, berarti pengelompokannya harus diganti (Bab 10B).

**Brief:**
- **Tujuan:** Pembaca memfaktorkan empat suku melalui pengelompokkan dua-dua sampai faktor bersama terakhir ditemukan.
- **Poin bahasan:** langkah: (dua suku pertama) + (dua suku terakhir) → tarik per kelompok → faktor kembar di luar → tarik sekali lagi; syarat berhasil: kelompok menghasilkan faktor identik; mengapa urutan pengelompokan berpengaruh (2+2, 1+3, pengaturan ulang); pemeriksaan: hasil akhir benar-benar hasil kali empat suku atau tiga faktor; verifikasi kembangkan.
- **Definisi & notasi:** grouping (pengelompokkan); faktor kembar luar.
- **Rumus & prosedur:** pola: ac + bc + ad + bd = (a + b)(c + d); prosedur: kelompokkan → tarik per kelompok → tarik kembar → verifikasi.
- **Contoh & latihan:** faktorkan: x³ + x² + 2x + 2; ax + ay + bx + by (bentuk umum); 3x³ − 6x² + 5x − 10; ubah urutan dulu bila perlu: x³ + 3x² + 4x + 12.
- **Batas & asumsi:** pola 2+2 utama; pengelompokan lain boleh dicoba bila 2+2 gagal.
- **Keterkaitan:** kelanjutan tarik bersama Bab 9B.

</details>

<details>
<summary><strong>B. Mengatur ulang dan mengganti bentuk</strong></summary>

**Catatan:** Bila pengelompokan polos gagal, dua koreksi tersedia: mengatur ulang urutan suku agar kelompoknya bersahabat, atau memperkenalkan pengali tambahan (tambah-kurangi satu suku) supaya pola muncul — keduanya gerakan sadar yang menambah dan mengurangi nilai sama, sehingga nilai polinomialnya sendiri tidak berubah.

**Brief:**
- **Tujuan:** Pembaca menyelamatkan faktorisasi empat suku lewat pengaturan ulang atau penambahan pengali.
- **Poin bahasan:** atur ulang: pindah suku (penjumlahan komutatif) lalu kelompokkan pola baru; tambah-kurangi: sisipkan ± k·suku untuk menciptakan pasangan (cukup dikenali bentuknya — nilai total polinomial tidak berubah bila pengali ditambah dan dikurangi pada saat yang sama); kewaspadaan: penambahan pengali hanya sah bila diimbangi pengurangan yang sama; menuliskan tiap tahap transparan; bila dua jalur berbeda muncul → jalur yang lebih pendek menang, hasil wajib sama.
- **Definisi & notasi:** pengelompokan ulang; penyisipan pengali (tambah-kurangi).
- **Rumus & prosedur:** prosedur: gagal 2+2 → coba urutan lain → coba sisip ±kx → kelompokkan → tarik kembar → verifikasi.
- **Contoh & latihan:** faktorkan dengan atur ulang: x³ + 2x² + 3x + 6 (coba geser pasangan suku sebelum dikelompokkan); 2x³ + x² + 6x + 3 (pilih kelompok yang memberi faktor kembar); tulis ulang 4x² + 4x − x − 1 bila suku telah dipisah lalu faktorkan.
- **Batas & asumsi:** sisipan hanya untuk memunculkan pola; bentuk yang tetap gagal → tandai tak terfaktor (mis. cek D bila menyisakan kuadrat).
- **Keterkaitan:** pendalaman Bab 10A.

</details>

<details>
<summary><strong>C. Selisih dan jumlah pangkat kubik</strong></summary>

**Catatan:** Dua identitas kubik diperkenalkan sebagai penambah pola: a³ − b³ terpecah rapi menjadi (a − b)(a² + ab + b²), dan a³ + b³ menjadi (a + b)(a² − ab + b²) — yang terakhir mudah terlewat karena pola penanda "+" justru melahirkan tanda tengah "−" pada faktor kuadratnya.

**Brief:**
- **Tujuan:** Pembaca memakai identitas faktorisasi kubik pada bentuk langsung maupun bersisipan koefisien.
- **Poin bahasan:** a³ − b³ = (a − b)(a² + ab + b²); a³ + b³ = (a + b)(a² − ab + b²); membaca a dan b: dari akar pangkat tiga (9x³ → a = x… perhatikan 9 bukan persegi kubik sempurna — kenali yang bisa); tanda di kuadrat tidak menghasilkan tanda baru (c² + … selalu positif) → faktor kuadrat umumnya tak terfaktor nyata (cek D); berbeda dengan beda kuadrat yang tuntas jadi linear semua; menjaga koefisien a³ mis. 8x³ = (2x)³.
- **Definisi & notasi:** identitas kubik (tinjau identitas Buku 02 dari sudut faktorisasi).
- **Rumus & prosedur:** rumus: a³ ∓ b³ = (a ∓ b)(a² ± ab + b²); prosedur: ekstrak a dan b → pasang identitas → cek sisa kuadratnya D → verifikasi.
- **Contoh & latihan:** faktorkan: x³ − 27; 8x³ + 1; 64x³ − 125; x³ + 8x² + 16x (tarik dulu — bukan identitas kubik polos, uji kemampuan memilih).
- **Batas & asumsi:** pangkat tiga langsung; pangkat lebih tinggi → subbab D.
- **Keterkaitan:** identitas khas Buku 02 dibaca ulang sebagai alat faktorisasi.

</details>

<details>
<summary><strong>D. Selisih pangkat lebih tinggi</strong></summary>

**Catatan:** Pola kubik umum ke bentuk aⁿ − bⁿ: selalu ada faktor (a − b), dan sisanya baru dibaca menurut genap-ganjil n — sementara aⁿ + bⁿ hanya bisa dipecah ketika n ganjil (jadi a + b); subbab menanam pembacaan ini agar "pangkat berapa pun" tidak lagi terasa menakutkan.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan selisih/jumlah pangkat tinggi memakai pola aⁿ − bⁿ dan aⁿ + bⁿ.
- **Poin bahasan:** aⁿ − bⁿ selalu memuat (a − b); aⁿ + bⁿ memuat (a + b) hanya bila n ganjil; n genap pada jumlah → tidak terfaktor nyata (salah satu contoh: a² + b²); faktor sisa ditulis apa adanya bila tak terfaktor lanjut; contoh populer: x⁴ − 16 dua tahap (beda kuadrat dua kali — kaitkan pola ini); pemeriksaan: derajat total.
- **Definisi & notasi:** pola aⁿ ∓ bⁿ; faktor pertama wajib.
- **Rumus & prosedur:** rumus: aⁿ − bⁿ = (a − b)·(…); aⁿ + bⁿ (n ganjil) = (a + b)·(…); prosedur: tulis sebagai pangkat → tarik faktor wajib → sisa: faktorkan lagi bila memungkinkan → verifikasi.
- **Contoh & latihan:** faktorkan: x⁵ − 32; x³ + 64 (64 = 4³ → cocok identitas jumlah); x⁶ − 64 (dua jalur: beda kuadrat dulu atau pola pangkat — bandingkan hasilnya); x⁴ + 4x² + 4 (kenali bentuknya, lalu pastikan faktor sisanya final).
- **Batas & asumsi:** faktor sisa boleh dibiarkan non-linear bila D < 0; faktor sisa kuadrat dengan D ≥ 0 → faktorkan penuh.
- **Keterkaitan:** generalisasi Bab 10C.

</details>

<details>
<summary><strong>E. Bentuk kuadratik-berpangkat: y = x²</strong></summary>

**Catatan:** Trinomial berpangkat 4 seperti ax⁴ + bx² + c ternyata trinomial biasa yang menyamar: dengan substitusi y = x² seluruh bentuk kembali ke pola Bab 9C — asalkan setelah kembali ke x, tiap faktor kuadrat diperiksa lagi kemungkinan terfaktornya; teknik substitusi bentuk ini juga terpakai pada pangkat 6 dan seterusnya.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan polinomial bentuk kuadratik-berpangkat melalui substitusi y = xᵐ.
- **Poin bahasan:** mengenali pola: pangkat 4-2-0 atau kelipatannya; substitusi y = x² (atau y = x³ bila pangkat 6-3-0) → faktorkan sebagai trinomial → kembalikan ke x → lanjutkan (faktor kuadrat mungkin pecah lagi / D < 0); kasus pangkat tengah tidak eksplisit → menulis x⁴ − 5x² + 4; setelah kembali: pangkat y² → x⁴ harus dibaca ulang; verifikasi derajat.
- **Definisi & notasi:** bentuk kuadratik-berpangkat (bentuk dalam y = xᵐ).
- **Rumus & prosedur:** prosedur: tulis ax²ᵐ + bxᵐ + c → y = xᵐ → faktorkan → y-substitusi balik → cek D tiap faktor → verifikasi.
- **Contoh & latihan:** faktorkan: x⁴ − 13x² + 36; x⁴ − 5x² + 4 (butir yang sama pada Bab 9E; sekarang gunakan y = x² dan bandingkan kedua jalan); x⁶ − 7x³ + 10; 16x⁴ − 81 (dua jalur: beda kuadrat dua kali ATAU bentuk y — pilih & jelaskan).
- **Batas & asumsi:** bentuk Ax^{2m} + Bx^m + C untuk m bulat positif; m dapat genap atau ganjil, misalnya m = 2 atau 3. Ini faktorisasi identitas, bukan penyelesaian y yang bebas dari batas rentang saat dikembalikan menjadi x.
- **Keterkaitan:** memakai pola Bab 9C pada bentuk berpangkat.

</details>

<details>
<summary><strong>F. Latihan integratif faktorisasi lanjutan</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang memaksa keputusan bentuk: grouping biasa, atur ulang, kubik, selisih pangkat tinggi, bentuk y = x², dan satu butir rangkap yang bisa dikerjakan dua jalur — ujian pilihan teknik, bukan hafalan.

**Brief:**
- **Tujuan:** Pembaca memilih teknik faktorisasi yang tepat untuk enam bentuk dan menuntaskan sampai faktor final.
- **Poin bahasan:** peta keputusan: 4 suku → grouping (2+2 → atur ulang); pangkat 3 → identitas kubik; pangkat tinggi berselang → y = xᵐ; selisih dua pangkat → pola aⁿ − bⁿ; tiap tahap ditutup cek ulang; berhenti resmi: tak terfaktor nyata → tulis + alasan; verifikasi kembangkan wajib.
- **Definisi & notasi:** seluruh perangkat Bab 10; peta pilihan teknik.
- **Rumus & prosedur:** prosedur per butir: identifikasi bentuk → pilih teknik → jalankan → cek D sisa → verifikasi.
- **Contoh & latihan:** enam butir: 2x³ + 6x² + 4x + 12; x³ − x² − 4x + 4 (kelompokkan dua-dua lalu cek faktor kembar); x³ − 8x² + 16x (tarik dulu, baru pola berikutnya); x⁴ − 81; x³ + 125; x⁴ + 4x² + 4 (dari kuadrat sempurna — pastikan faktor sisanya sudah final).
- **Batas & asumsi:** seluruh bentuk nyata; faktor sisanya yang tak terfaktor ditulis apa adanya.
- **Keterkaitan:** menutup faktorisasi alat; Bab 11 menggabungkan dengan akar.

</details>
</details>
<details>
<summary><strong>Bab 11: Faktorisasi total: temukan, bagi, ulangi</strong></summary>

**Catatan:** Bab ini merangkai teorema faktor dan pembagian menjadi satu alur tunggal untuk memecah polinomial derajat tinggi sampai tuntas: temukan satu akar, buktikan faktornya, turunkan derajatnya, lalu ulangi — sampai tersisa faktor yang benar-benar tak terpecah lagi, dengan aturan berhenti yang jelas supaya "selesai" bukan sekadar dugaan.

<details>
<summary><strong>A. Alur lengkap temu-faktor-ulangi</strong></summary>

**Catatan:** Satu putaran alur hanya tiga langkah: uji kandidat → bagi (hasil bagi lebih kecil) → tulis ulang sebagai hasil kali — dan karena tiap putaran menurunkan derajat, putaran pasti berhenti; subbab melatih menjaga catatan berupa rantai hasil kali, bukan tumpukan pembagian yang terpisah-pisah.

**Brief:**
- **Tujuan:** Pembaca menjalankan faktorisasi rekursif penuh dengan rantai hasil kali yang tertib.
- **Poin bahasan:** urutan putaran: uji c (teorema faktor) → P(c)=0 → sintetis/panjang → P = (x − c)·Q → lanjut pada Q; mencatat rantai: P = (x − c₁)·…·(x − cₖ)·H; berhenti saat deg H ≤ 2 (pakai rumus/diskriminan) atau H tak terfaktor nyata; memilih kandidat berikutnya dari H (bukan dari P lama); verifikasi: derajat total + kembangkan sebagian.
- **Definisi & notasi:** faktorisasi rekursif; rantai hasil kali; sisa akhir H.
- **Rumus & prosedur:** prosedur: (1) cari satu akar nyata; (2) bagi; (3) tulis rantai; (4) ulangi pada hasil bagi; (5) tutup sisa kuadrat/linier.
- **Contoh & latihan:** faktorkan penuh dengan alur ini: x³ − 6x² + 11x − 6 (mulai dari kandidat kecil); x³ + 3x² − 4x − 12 (pola kelompoknya memperlihatkan satu akar nyata).
- **Batas & asumsi:** selalu ada satu kandidat yang ketemu pada latihan buku; kandidat sistematis → Bab 12.
- **Keterkaitan:** merangkai Bab 6D dan Bab 9–10.

</details>

<details>
<summary><strong>B. Akar berulang dan pembagian ganda</strong></summary>

**Catatan:** Akar yang sama bisa muncul berkali-kali — dan cara menangkapnya adalah memeriksa hasil bagi di titik yang sama SETELAH pembagian pertama: bila masih nol, bagi lagi; pangkat berapa kali pembagian dilakukan itulah multiplicitas yang harus ditulis pada faktornya.

**Brief:**
- **Tujuan:** Pembaca menentukan pangkat faktor lewat pembagian berulang dan menuliskannya tepat.
- **Poin bahasan:** alur ganda: bagi sekali → uji c pada hasil bagi → masih 0 → bagi lagi → ulangi; hasil akhir: (x − c)ᵏ·H dengan deg H lebih rendah; mengapa uji cukup pada hasil bagi (teorema faktor berlaku pada polinomial mana pun); menjaga konsistensi: jumlah pangkat faktor + deg H = derajat awal; kasus kubik dengan tiga akar sama (bentuk a(x − c)³).
- **Definisi & notasi:** pembagian ganda (berulang); faktor berpangkat dari hasil ulangan.
- **Rumus & prosedur:** prosedur: bagi P dengan (x − c) → uji hasil bagi di c → bagi lagi bila nol → tulis pangkat dari jumlah pembagian berhasil.
- **Contoh & latihan:** faktorkan dengan pembagian ganda: x³ + 3x² + 3x + 1 (coba c = −1); x⁴ − 4x³ + 6x² − 4x + 1 (uji c = 1, lalu uji hasil bagi di titik yang sama sebelum melanjutkan); sebutkan pangkat (x − 2) pada x⁴ − 8x³ + 24x² − 32x + 16 (hitung berapa kali pembagian ganda dibutuhkan).
- **Batas & asumsi:** hanya akar nyata; multiplicitas akar non-real → Bab 18.
- **Keterkaitan:** pendalaman multiplicitas Bab 7C.

</details>

<details>
<summary><strong>C. Menyusun ulang dari akar: faktor lengkap nyata</strong></summary>

**Catatan:** Bila seluruh akar nyata sudah dikenal, faktorisasi tinggal disusun dari daftar — termasuk akar berulang — dan faktor tersisa berupa kuadrat tanpa akar nyata yang ditulis apa adanya; subbab menetapkan wujud final faktorisasi REAL: seluruh faktor linear nyata terkumpul, sisanya kuadrat dengan D < 0, tanpa menyisakan bentuk belum dicek.

**Brief:**
- **Tujuan:** Pembaca menuliskan faktorisasi real lengkap dari daftar akar dan sisa faktor non-linear.
- **Poin bahasan:** dari daftar akar berpengulangan → faktor linear berpangkat; faktor sisa: periksa D — ≥ 0 → pecah lagi; < 0 → biarkan (sudah final real); pemeriksaan: derajat + pimpinan; kasus pimpinan ≠ 1 → sisipkan koefisien pimpinan; menahan diri dari menulis akar non-real sebagai "tidak ada" — faktor tetap ada sebagai kuadrat (Bab 16–17 memberi namanya).
- **Definisi & notasi:** faktorisasi real lengkap; sisa kuadrat final.
- **Rumus & prosedur:** prosedur: daftar akar + multiplicitas → tulis linear berpangkat → sisa kuadrat → cek D → kalikan pimpinan → verifikasi.
- **Contoh & latihan:** tulis faktorisasi real penuh: P berderajat 4 dengan akar 1, 1, −3, −3 dan pimpinan 2; x³ − x² − x + 1 (akar 1 muncul dua kali — buktikan lewat pembagian ganda); P(x) = (x − 4)(x² + 9) — lanjutkan sampai kriteria berhenti terpenuhi.
- **Batas & asumsi:** real; notasi akar non-real ditunda ke Bab 15–17.
- **Keterkaitan:** menutup jalur daftar-akar; Bab 12 menyediakan kandidat bila daftar tak tersedia.

</details>

<details>
<summary><strong>D. Kriteria berhenti yang tegas</strong></summary>

**Catatan:** "Faktorkan sampai selesai" punya makna teknis yang tegas, dan subbab ini menetapkannya: berhenti ketika seluruh faktor berderajat 1, atau ketika faktor sisa berderajat 2 dengan diskriminan negatif — dua syarat yang menjawab keraguan klasik tentang kapan sebuah faktorisasi boleh dinyatakan tuntas.

**Brief:**
- **Tujuan:** Pembaca menentukan kapan faktorisasi dinyatakan tuntas dan menuliskan alasan berhenti.
- **Poin bahasan:** kriteria real: semua faktor linear, atau sisa kuadrat D < 0 (plus konstanta); mengapa faktor kuadrat D < 0 tidak bisa dipecah lagi di real (kait diskriminan Buku 03); berhenti prematur (lupa cek D sisa) vs berlebihan (mencari akar non-real di luar real); menuliskan simpulan berhenti eksplisit pada catatan kerja; kaitan teorema dasar: pecahan terakhir akan bisa dipecah setelah Bab 14 — tetapi real, cukup sampai sini.
- **Definisi & notasi:** kriteria faktorisasi-real selesai; simpulan berhenti.
- **Rumus & prosedur:** prosedur: periksa derajat tiap faktor → untuk tiap sisa kuadrat: hitung D → D ≥ 0: lanjut; D < 0: berhenti + catat.
- **Contoh & latihan:** putuskan sudah tuntas atau belum: (x − 2)²(x² + 5); (x − 2)²(x² − 5); (x + 1)(x² + x + 1) (hitung D-nya dulu, baru simpulkan); perbaiki faktorisasi setengah jadi: (x³ − x) ditulis (x − 1)(x² + x + 1) — cek apakah hasil kalinya kembali persis.
- **Batas & asumsi:** kriteria berlaku untuk faktorisasi di atas bilangan real.
- **Keterkaitan:** memakai diskriminan Buku 03 sebagai penanda.

</details>

<details>
<summary><strong>E. Latihan integratif faktorisasi total</strong></summary>

**Catatan:** Bab ditutup dengan lima butir faktorisasi penuh berderajat 3–4 yang masing-masing membutuhkan keputusan nyata: kandidat awal mana yang diuji, perlu pembagian ganda atau tidak, dan kapan berhenti dengan sisa kuadrat negatif — rangkaian yang menutup seluruh jalur faktorisasi buku sebelum kandidat sistematis dibuka.

**Brief:**
- **Tujuan:** Pembaca menuntaskan lima faktorisasi total dengan alur, keputusan, dan kriteria berhenti yang tepat.
- **Poin bahasan:** alur penuh tiap butir: (opsional grouping/cari kandidat kecil) → sintetis → cek ganda → sisa kuadrat → D → kriteria berhenti; membandingkan dua jalur pada butir yang memungkinkan; konsistensi akhir: derajat faktor × = derajat asli, pimpinan cocok; menuliskan alasan berhenti bila menyisakan kuadrat.
- **Definisi & notasi:** seluruh perangkat Bab 11; kriteria selesai ganda: tuntas + terverifikasi.
- **Rumus & prosedur:** prosedur per butir: pilih pintu masuk → putaran temu-bagi → tutup D → verifikasi.
- **Contoh & latihan:** lima butir: x³ − 2x² − x + 2 (grouping kecil dulu boleh); x³ − 3x² − 4x + 12 (±1 keduanya gagal — lanjut ke kandidat berikutnya); x⁴ − 5x² + 4 (empat akar nyata — faktorkan total); x³ + 2x² + 2x + 1 (tentukan titik berhentinya); x³ − 9x² + 27x − 27 (kenali bentuknya sekali lihat).
- **Batas & asumsi:** kandidat kecil (±1, ±2, pembilang-penyebut) cukup; kandidat sistematis penuh → Bab 12.
- **Keterkaitan:** menutup alur; Bab 12 memberi daftar kandidat yang dijamin.

</details>
</details>

<details>
<summary><strong>Bab 12: Teorema akar rasional</strong></summary>

**Catatan:** Uji coba kandidat memang bisa dilakukan, tetapi asal-usul kandidat selalu menjadi titik lemahnya — teorema akar rasional menjawabnya dengan pembatas keras: bila polinomial berkoefisien bilangan bulat memiliki akar rasional, akar itu HARUS berbentuk pecahan yang pembilangnya membagi konstanta dan penyebutnya membagi pimpinan; dari aturan itu daftar kandidat terbit, dan pencarian berhenti menjadi keberuntungan.

<details>
<summary><strong>A. Masalah kandidat: dari mana harus mulai</strong></summary>

**Catatan:** Sebelum teorema dinyatakan, masalahnya dipertajam: P(x) = 6x³ − 19x² + 8x − 3 tidak memberi petunjuk akar sama sekali, dan menguji semua rasional adalah mustahil — yang dibutuhkan adalah himpunan kandidat terhingga yang dijamin memuat semua kemungkinan; teorema berikutnya hanyalah jawaban atas kekurangan ini.

**Brief:**
- **Tujuan:** Pembaca merumuskan kebutuhan daftar kandidat dan mengenali mengapa tanpa itu faktorisasi derajat tinggi macet.
- **Poin bahasan:** kebutuhan: daftar terhingga dari koefisien saja; pengamatan kasar dulu (uji ±1 cepat) tidak menjamin cukup; mengapa akar rasional tidak bebas: disangkutkan pada pembagian koefisien bulat; menyiapkan bentuk baku: koefisien bilangan bulat bulat (kalikan penyebut bila ada pecahan); prasyarat: pimpinan ≠ 0 dan konstanta ≠ 0 (bila 0 → 0 langsung faktor — Bab 11).
- **Definisi & notasi:** daftar kandidat; bentuk baku berkoefisien bulat.
- **Rumus & prosedur:** prosedur persiapan: pindahkan semua suku ke satu sisi → kalikan KPK penyebut (bila perlu) → pastikan pimpinan & konstanta non-nol → lanjut ke teorema.
- **Contoh & latihan:** susun bentuk baku: ½x² − ⅓x + ¼ = 0 (kalikan berapa); mengapa x³ − 2x² + ½x − 1 belum layak masuk teorema; sebutkan dua alasan cepat bila konstanta = 0 (langsung saja apa).
- **Batas & asumsi:** koefisien bulat setelah normalisasi; akar rasional nyata (real).
- **Keterkaitan:** memakai kandidat kecil Bab 11 sebagai kasus khusus.

</details>

<details>
<summary><strong>B. Teorema akar rasional</strong></summary>

**Catatan:** Teorema dinyatakan lengkap: akar rasional p/q (terpotong) harus berpembilang faktor konstanta dan berpenyebut faktor pimpinan — dan kata "harus" itulah seluruh gunanya: gagal di daftar ini berarti bukan rasional, sehingga daftar kandidat boleh dideklarasikan lengkap.

**Brief:**
- **Tujuan:** Pembaca menyatakan teorema akar rasional dan menyusun daftar kandidat lengkap dari koefisien.
- **Poin bahasan:** pernyataan: bila p/q (terpotong) akar dari polinomial berkoefisien bulat, maka p | konstanta dan q | pimpinan; daftar kandidat = ± semua p/q dari pasangan pembagi; prasyarat saling terpotong (agar tak ada kandidat ganda); pernyataan sebagian: kandidat TERLEWAT tidak ada — tetapi kandidat yang ada belum tentu akar (tetap diuji); bentuk dengan pimpinan 1 → q = 1 → kandidat hanya pembilang faktor konstanta.
- **Definisi & notasi:** teorema akar rasional; himpunan kandidat; p/q terpotong.
- **Rumus & prosedur:** rumus: akar rasional ⇒ p ∈ faktor(a₀), q ∈ faktor(aₙ); prosedur: daftar faktor a₀ → daftar faktor aₙ → bentuk ± p/q terpotong → uji satu per satu (Bab 12C).
- **Contoh & latihan:** tulis daftar kandidat untuk: x³ − 6x² + 11x − 6; 2x³ + 3x² − 11x − 6; 6x² − 5x − 6 (daftar lengkapnya, lalu faktorkan penuh); mengapa 3/2 bukan kandidat untuk x³ − 4x² + 5x − 6 (penyebut 2 tidak membagi pimpinan 1).
- **Batas & asumsi:** koefisien bulat; teorema tidak menjamin keberadaan akar rasional (bisa nol kandidatnya).
- **Keterkaitan:** menjawab Bab 12A.
- **Kesalahan umum:** mengambil kandidat hanya dari pembilang faktor konstanta (lupa penyebut faktor pimpinan) — untuk 2x³ + 3x² − 11x − 6 setengah kandidatnya justru berpenyebut 2, dan melewatkannya membuat faktorisasi terlihat mustahil.

</details>

<details>
<summary><strong>C. Menggunakan daftar: uji sintetis berantai</strong></summary>

**Catatan:** Daftar kandidat dijadwalkan pengujian secara sistematis: paling mudah dulu (±1), lalu bertambah besar, tiap kegagalan tercatat — dan setiap keberhasilan langsung memangkas derajat lewat sintetis, sehingga daftar yang tersisa untuk putaran berikutnya ikut menyusut.

**Brief:**
- **Tujuan:** Pembaca menguji kandidat secara terjadwal dan melanjutkan faktorisasi setelah keberhasilan pertama.
- **Poin bahasan:** urutan uji yang hemat: ±1 → faktor kecil → kombinasi pecahan; sintetis: suku bawah pertama = hasil uji (0 berarti akar); sekali ketemu → pakai hasil bagi → daftar ulangi pada hasil bagi (lebih kecil!); kegagalan dicatat agar tidak diulang; batas pengujian: sisa kuadrat → rumus langsung (lebih cepat daripada terus menguji).
- **Definisi & notasi:** uji sintetis berantai; pemangkasan daftar.
- **Rumus & prosedur:** prosedur: buat daftar → uji dari yang mudah → sintetis → 0: lanjut faktorkan hasil bagi; ≠0: catat gagal → kandidat berikutnya → saat sisa kuadrat: pakai rumus.
- **Contoh & latihan:** faktorkan dengan daftar: 2x³ + 3x² − 11x − 6 sepenuhnya (mulai dari ±1 — keduanya gagal, catat lalu lanjutkan); x³ − 2x² − 5x + 6 (tiga akar nyata — habiskan daftar).
- **Batas & asumsi:** daftar dibuat ulang untuk hasil bagi tiap putaran; menguji tidak perlu berurutan mutlak, hanya tercatat.
- **Keterkaitan:** mengoperasikan Bab 12B.

</details>

<details>
<summary><strong>D. Kasus istimewa: pimpinan 1 dan akar bilangan bulat</strong></summary>

**Catatan:** Dua penyederhanaan terjadi pada kasus paling sering: koefisien pimpinan 1 menghapus penyebut dari kandidat (semua kandidatnya bilangan bulat), sementara bila seluruh koefisien berjumlah nol, x = 1 pasti akar — dan pola-pola kecil seperti ini memotong separuh pekerjaan uji.

**Brief:**
- **Tujuan:** Pembaca memanfaatkan kasus pimpinan 1 dan pola jumlah-koefisien untuk mempersingkat pencarian.
- **Poin bahasan:** untuk polinomial monik berkoefisien bulat, akar rasional harus bulat dan membagi konstanta tak nol; bila konstanta nol, keluarkan faktor x dahulu. Jumlah koefisien nol berarti P(1) = 0. Aturan Descartes: abaikan koefisien nol, hitung perubahan tanda V; banyak akar positif, dihitung dengan multiplicitas, adalah V dikurangi bilangan genap tak negatif. Tanda berselang-seling tidak menutup akar positif; V = 0 menutup semuanya. Pengamatan menentukan urutan uji, bukan alasan melewati kandidat tanpa bukti.
- **Definisi & notasi:** monik — koefisien utama 1; V — banyak perubahan tanda setelah koefisien nol diabaikan; multiplicitas — banyak pengulangan akar.
- **Rumus & prosedur:** prosedur: cek jumlah koefisien → cek pimpinan → susun daftar sesuai kasus → uji.
- **Contoh & latihan:** manfaatkan pola: x³ + 2x² − 5x + 2 (jumlahkan koefisiennya — bila nol, x = 1 langsung teruji); 2x³ − x² + 6x − 3 (coba kelompokkan dulu, bandingkan kecepatannya dengan daftar penuh); kubik pimpinan 1 dengan konstanta 6 → tulis daftar kandidatnya saja, lalu uji dua yang paling mungkin. Bantah klaim "tanda berselang-seling menutup akar positif" dengan P(x) = x³ − 4x² + 5x − 2 = (x − 1)²(x − 2): P(1) = 0, V = 3 dan ada tiga akar positif bila dihitung dengan multiplicitas. Bandingkan x³ + 2x² + 5x + 2 dengan V = 0.
- **Batas & asumsi:** teorema akar rasional berlaku untuk koefisien bulat dan kandidat pecahan paling sederhana; aturan Descartes hanya membatasi banyak akar positif, bukan menentukan nilainya. Tidak ada kandidat positif yang dilewati hanya karena tanda berselang-seling.
- **Keterkaitan:** pemangkasan atas Bab 12B–C.

</details>

<details>
<summary><strong>E. Bila tidak ada kandidat yang bekerja</strong></summary>

**Catatan:** Daftar habis tanpa satu pun keberhasilan — dan itu bukan kegagalan teorema melainkan informasi: polinomial itu tidak berakar rasional, sementara teorema dasar tetap menjamin akarnya ada (nyata maupun tidak); subbab mengajarkan menutup butir dengan simpulan yang benar, bukan memaksakan sisa kuadrat dari pembagian tanpa dasar.

**Brief:**
- **Tujuan:** Pembaca menyimpulkan ketiadaan akar rasional dengan benar dan menutup faktorisasi sesuai kriteria.
- **Poin bahasan:** arti "daftar habis tanpa hasil": tanpa akar rasional (bukan tanpa akar!); konsekuensi faktorisasi real: bisa jadi sisa kuadrat D < 0 (atau akar nyata irasional yang lolos daftar — hati-hati: uji sintetis tidak bisa memastikan irasional; yang pasti hanya "tidak rasional"); kesimpulan aman: setelah semua kandidat gagal, tulis "tidak ada akar rasional" dan faktorkan sampai kriteria berhenti yang bisa dipenuhi; jangan mengarang akar dari hasil bagi parsial; meneruskan ke non-real → Bab 17.
- **Definisi & notasi:** simpulan tanpa-akar-rasional; batas informasi teorema.
- **Rumus & prosedur:** prosedur: uji seluruh kandidat → catat hasilnya → simpulkan → faktorkan apa yang sah → tulis alasan.
- **Contoh & latihan:** untuk x³ − 3x + 1 (kandidat: ±1 — keduanya gagal): tulis simpulan yang benar; bandingkan dengan x³ − x + 1; tentukan langkah terakhir sah: x⁴ + 1 (semua kandidat ±1 gagal — apa yang bisa ditulis, apa yang tidak).
- **Batas & asumsi:** setelah seluruh kandidat rasional diuji dan gagal, simpulan hanya tidak ada akar rasional. Rumus diskriminan b² − 4ac yang dipakai di sini hanya untuk faktor kuadrat; teorema dasar polinomial menjamin akar di ℂ bagi polinomial nonkonstan, bukan akar real. Jangan menyimpulkan keberadaan akar real irasional dari kegagalan kandidat saja.
- **Keterkaitan:** menutup teorema kandidat; menyambung ke Bab 16–17.

</details>

<details>
<summary><strong>F. Latihan rangkap daftar kandidat</strong></summary>

**Catatan:** Bab ditutup dengan enam butir — menyusun daftar, menerapkan pola, memfaktorkan penuh, dan menutup kasus tanpa kandidat — seluruhnya dengan tata tulis yang sama: daftar ditulis lengkap dulu, pengujian berantai tercatat, dan simpulan ditulis setelah daftar benar-benar habis.

**Brief:**
- **Tujuan:** Pembaca menyusun dan memakai daftar kandidat pada enam situasi, termasuk kasus tanpa hasil.
- **Poin bahasan:** rangkaian kriteria: daftar lengkap → uji tercatat → faktorkan bila ada yang bekerja → simpulan tanpa-rasional bila habis; kasus pimpinan 1; kasus pecahan awal (normalisasi dulu); kasus derajat 4 dengan dua kandidat awal (lanjutkan ke hasil bagi); menutup dengan kriteria berhenti Bab 11D; verifikasi derajat total.
- **Definisi & notasi:** seluruh perangkat Bab 12; kriteria selesai: daftar + uji + simpulan.
- **Rumus & prosedur:** prosedur per butir: bentuk baku → daftar → uji → lanjut → verifikasi.
- **Contoh & latihan:** enam butir: (1) daftar kandidat 4x³ − 8x² − x + 2; (2) faktorkan penuh 2x³ − x² − 13x − 6 (kandidat 3 pernah bekerja di Bab 6F — ulangi jalurnya); (3) 3x² − 4x + 1 tanpa metode rumus — daftar lalu uji; (4) x³ + x + 1 — tulis daftarnya lalu simpulkan setelah habis; (5) normalisasi ½x³ − x + ½ lalu daftar; (6) tulis langkah lengkap memfaktorkan x³ − x² − 4x + 4 lewat daftar (cocokkan dengan grouping Bab 10).
- **Batas & asumsi:** seluruh koefisien setelah normalisasi bilangan bulat; akar irasional tidak dicari eksplisit.
- **Keterkaitan:** menutup kandidat; Bab 13 menggabungkan seluruh strategi mencari akar.

</details>
</details>
<details>
<summary><strong>Bab 13: Strategi menemukan akar: uji, turun derajat, data parsial</strong></summary>

**Catatan:** Semua alat pencari-akar kini berbaris dalam satu bab strategi: ketika soal tidak menyodorkan akar siap pakai, yang menentukan keberhasilan adalah PEMILIHAN pintu masuk — pola koefisien, kandidat kecil, data akar parsial, atau syarat parameter — dan subbab-subbab berikut mengelompokkan keempat pintu itu beserta urutan penyelesaiannya masing-masing.

<details>
<summary><strong>A. Membaca soal: memilih pintu masuk</strong></summary>

**Catatan:** Sebelum menguji satu angka pun, bentuk soal dibaca ke dalam empat pintu masuk: ada pola koefisien (jumlah nol, tanda berselang) → uji cepat; ada daftar kandidat wajib → teorema akar rasional; ada data akar parsial → pembagian langsung; ada parameter → P(c) = 0; pilihan yang tepat memangkas separuh kerja, pilihan yang salah membuat butir sederhana terasa berputar-putar.

**Brief:**
- **Tujuan:** Pembaca memilih pintu masuk yang tepat untuk menemukan akar berdasarkan ciri soal.
- **Poin bahasan:** ciri → pintu: jumlah koefisien nol → x = 1; tanda berselang → tanpa akar positif (pemandu urutan); tanpa pola → daftar kandidat (Bab 12); keterangan "akar 2 diketahui" → sintetis langsung; parameter → teorema faktor; gabungan pintu: pola untuk memangkas daftar; mencatat pintu yang dipakai pada catatan kerja (bila macet, ganti pintu).
- **Definisi & notasi:** pintu masuk pencarian akar; peta keputusan (versi akar).
- **Rumus & prosedur:** prosedur: baca ciri → cocokkan ke empat pintu → jalankan → bila gagal → pindah pintu berikutnya → tutup dengan kriteria berhenti Bab 11D.
- **Contoh & latihan:** tentukan pintu masuk (belum menyelesaikan penuh): x³ + 2x² − 5x + 6 (perhatikan jumlah koefisiennya); 4x³ − 4x² − 7x − 3 (mulai dari daftar kandidat); x³ − 5x² + 10x − 8 dengan keterangan (x − 2)² faktor; x³ + ax² − 4x + b dengan dua akar diketahui.
- **Batas & asumsi:** seluruh pintu sudah diajarkan di Bab 6–12; kunci memilih ada di ciri soal, bukan di hafalan.
- **Keterkaitan:** merangkum Bab 6–12 menjadi satu peta.

</details>

<details>
<summary><strong>B. Masalah parameter: menjadikan akar sebagai syarat</strong></summary>

**Catatan:** Ketika pertanyaannya parameter dan pemberitahuannya "x = c adalah akar", seluruh masalah langsung menyusut menjadi satu substitusi: P(c) = 0 — dan karena di sisi lain c muncul sebagai faktor yang diketahui, subbab melatih dua jalur penulisan syarat yang sama-sama sah: substitusi nilai, atau ekstraksi faktor.

**Brief:**
- **Tujuan:** Pembaca menentukan parameter polinomial dari syarat keberadaan akar tertentu.
- **Poin bahasan:** syarat "c akar P" ⇔ P(c) = 0 (teorema faktor); substitusi langsung → persamaan parameter → selesaikan; jalur alternatif: bagi P dengan (x − c) → parameter diidentifikasi dari hasil bagi; kasus dua syarat → dua persamaan (sistem parameter Bab 2B); memverifikasi: substitusikan kembali parameter hasil; kasus parameter pada pangkat (kaitkan syarat derajat Bab 2C).
- **Definisi & notasi:** syarat keberadaan akar; parameter penyeimbang.
- **Rumus & prosedur:** prosedur: tulis P(c) = 0 → masukkan c → kumpulkan parameter → selesaikan → verifikasi substitusi ulang.
- **Contoh & latihan:** tentukan parameter: P(x) = x³ + kx² − 4x + 6 dengan P(−1) = 0; P(x) = ax² − 3x + 4 memiliki akar x = 2; P(x) = x³ − 4x + m dengan (x − 2) faktor; bila (x − 1) dan (x + 3) keduanya faktor dari x³ + ax² + bx − 3, cari a dan b.
- **Batas & asumsi:** "merupakan akar" selalu berarti P(c) = 0 (bukan P(c) ≠ 0); parameter real.
- **Keterkaitan:** memakai Bab 6A–C dan Bab 2B.

</details>

<details>
<summary><strong>C. Data akar parsial: bagi, lalu tangani sisa</strong></summary>

**Catatan:** Soal sering memberi sebagian akar saja — dan kuncinya jumlah akar: derajat n berarti n pengulangan akar (Bab 7D), sehingga k faktor yang diketahui memakan k slot, dan sisanya diserahkan pada pembagian bertahap sampai tersisa faktor yang bisa dibaca langsung.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan faktorisasi dari sebagian akar yang diketahui dan menghitung sisa akar yang belum.
- **Poin bahasan:** siapkan daftar: total slot = derajat; k faktor diketahui → k slot terpakai; bagi satu per satu (hasil bagi menyusut) → sisa akhir berderajat kecil; sisa kuadrat → rumus/diskriminan; jumlah sisa akar = derajat − k − (berpengulangan dihitung sesuai pangkat); konsistensi wajib: pangkat faktor + sisa = derajat awal; menutup butir: semua akar nyata terdaftar atau sisa dinyatakan tak terfaktor.
- **Definisi & notasi:** data akar parsial; slot akar; pembagian bertahap.
- **Rumus & prosedur:** prosedur: daftar slot → sintetis tiap akar diketahui → tangani sisa → rekap jumlah → cocokkan derajat.
- **Contoh & latihan:** lengkapi: derajat 4 dengan (x − 1) dan (x + 2) faktor → faktorkan penuh; derajat 3 dengan dua akar nyata 1 dan 3 → akar ketiganya tanpa kandidat ulang (pakai Vieta atau bagi); P(x) = x⁴ − 3x³ + … dengan dua akar diberikan — jalankan langkah pertama.
- **Batas & asumsi:** data benar (konsisten derajat); bila data melampaui derajat → kontradiksi, tandai.
- **Keterkaitan:** memakai Bab 6E dan Bab 7D.

</details>

<details>
<summary><strong>D. Akar ganda dalam data: menghitung pangkat dengan benar</strong></summary>

**Catatan:** Data "x = 2 adalah akar" tidak menyatakan pangkatnya — dan kesimpulan pangkat ganda hanya sah setelah pembagian ganda membuktikannya; subbab memisahkan tiga lapis pengetahuan: akar ada (satu uji), pangkat berapa (uji ulang pada hasil bagi), dan sisa akar tersisa (slot total dikurangi seluruh pengulangan).

**Brief:**
- **Tujuan:** Pembaca menentukan multiplicitas akar dari data parsial dan menghitung sisa akar konsisten.
- **Poin bahasan:** satu uji sukses hanya menjamin pangkat ≥ 1; pembagian ganda menentukan pangkat tepat (Bab 11B); perhitungan slot: derajat = Σ multiplicitas akar real + akar sisa; kesalahan menghitung akar berpangkat sebagai satu; menutup dengan daftar lengkap beserta multiplicitasnya; kasus pangkat maksimal: derajat k dengan k akar sama → bentuk a(x − c)ᵏ (cocokkan dengan Vieta bila perlu).
- **Definisi & notasi:** pangkat terbukti vs pangkat dugaan; rekap akhir berpengulangan.
- **Rumus & prosedur:** prosedur: uji akar → bagi → uji hasil bagi → ulangi sampai gagal → hitung pangkat → sisakan slot → tutup sisa.
- **Contoh & latihan:** dari data "x = 2 akar" pada x⁴ − 6x³ + 12x² − 8x: buktikan pangkatnya dan tulis faktorisasi penuh; derajat 5 dengan akar −1 berpangkat 2 dan akar 4 → berapa slot tersisa dan apa bentuk faktor terakhir.
- **Batas & asumsi:** hanya klaim pangkat yang terbukti pembagian yang ditulis.
- **Keterkaitan:** menggabungkan Bab 11B dengan Bab 13C.

</details>

<details>
<summary><strong>E. Trik urutan dan penghematan uji</strong></summary>

**Catatan:** Pencarian yang rapi menyimpan waktu lewat tiga kebiasaan kecil: mulai dari kandidat dengan pembilang/penyebut terkecil, memanfaatkan pola tanda untuk melewatkan setengah daftar secara sah, dan SEGERA beralih ke rumus ketika tersisa kuadrat — bukan terus menguji kandidat yang mustahil menolong.

**Brief:**
- **Tujuan:** Pembaca mengefisienkan pencarian akar dengan urutan uji dan pengamatan pola yang sah.
- **Poin bahasan:** urutan uji yang disarankan: ±1 → ±2 → sisanya menurut besar; pola tanda berselang → kandidat positif boleh ditunda (bukan dihapus); jumlah koefisien nol → uji x = 1 lebih dulu; deteksi sisa-kuadrat → berhenti uji, pakai rumus; menghitung berapa kandidat tersisa sebelum mulai (untuk memastikan daftar habis = simpulan); menjaga catatan uji agar tidak mengulang.
- **Definisi & notasi:** urutan uji efisien; titik alih ke rumus.
- **Rumus & prosedur:** prosedur: susun daftar → terapkan pola tanda → uji berurutan → alih ke rumus bila sisa kuadrat → simpulkan.
- **Contoh & latihan:** hematkan pencarian: x³ − 2x² − 5x + 6 (pola mana yang menolong lebih dulu); 3x³ − 4x² + 6x − 8 (kelompokkan dulu boleh — bandingkan jumlah uji); 2x³ + 9x² + 12x + 5 (semua tanda positif — apa artinya untuk urutan uji).
- **Batas & asumsi:** penghematan hanya mempercepat; daftar tetap dinyatakan habis untuk simpulan tanpa-akar-rasional.
- **Keterkaitan:** pendalaman Bab 12C–D.

</details>

<details>
<summary><strong>F. Latihan strategi rangkap</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang seluruhnya dimulai dari pertanyaan yang sama — "pintu mana yang kau pakai" — lalu dikerjakan sampai daftar akar lengkap: enam butir ini adalah latihan memilih, bukan sekadar mengerjakan.

**Brief:**
- **Tujuan:** Pembaca memilih pintu masuk dan menuntaskan enam soal akar dengan langkah paling pendek.
- **Poin bahasan:** tiap butir wajib dibuka dengan sebutan pintu masuk + alasannya; rangkaian kerja: pintu → temuan awal → putaran bagi → sisa kuadrat/rumus → rekap derajat → verifikasi; kasus parameter di tengah; kasus data parsial dengan pangkat ganda; kasus tanpa akar rasional (tulis simpulan amannya); verifikasi akhir: kembalikan hasil kali (derajat + pimpinan + satu titik).
- **Definisi & notasi:** seluruh peta Bab 13; kriteria selesai: pintu tepat + rekap derajat cocok + verifikasi.
- **Rumus & prosedur:** prosedur per butir: pilih pintu → jalankan alur → rekap → verifikasi.
- **Contoh & latihan:** enam butir: (1) x³ + 6x² + 11x + 6 (kenali pola koefisiennya lebih dulu); (2) x³ + ax² + bx + 5 dengan −1 akar ganda → tentukan a dan b; (3) derajat 4, akar 1 dan −1 berpangkat masing-masing 1, sisanya dua akar sama → bentuk akarnya; (4) 2x³ − x² − 10x + 5 (grouping atau daftar kandidat — pilih satu); (5) x⁴ − 2x³ − 7x² + 4x + 12 (mulai dari ±1, lalu lanjutkan kandidat berikutnya); (6) dengan (x + 1)² faktor dari x⁴ + 2x³ − 5x² + kx + m dan satu data tambahan → k dan m.
- **Batas & asumsi:** seluruh butir dapat diselesaikan dengan alat Bab 6–13; non-real ditunda ke Bab 16–17.
- **Keterkaitan:** menutup pencarian akar nyata; Bab 14 membangun tempat tinggal bagi akar yang tersisa.

</details>
</details>

<details>
<summary><strong>Bab 14: Bilangan kompleks: konstruksi dan operasi</strong></summary>

**Catatan:** Sampai di sini, x² + 1 = 0 selalu ditutup dengan "tanpa akar nyata" — bab ini membukanya: satu benda baru diperkenalkan, i dengan sifat i² = −1, lalu seluruh operasi aritmetika dibangun di atasnya sampai bentuk a + bi bisa dijumlahkan, dikurangkan, dan dikalikan seperti bilangan biasa; inilah panggung tempat teorema dasar polinomial akan berdiri.

<details>
<summary><strong>A. Mengapa real tidak cukup</strong></summary>

**Catatan:** Kebutuhan diperluas dimulai dari kenyataan paling sederhana: tidak ada bilangan nyata yang jika dikuadratkan menjadi −1, tetapi persamaan x² + 1 = 0 tetap ditulis sah — dan ketika satu bilangan baru didefinisikan sebagai solusinya, seluruh aritmetika harus dibangun ulang di atas definisi itu, bukan diimpor begitu saja.

**Brief:**
- **Tujuan:** Pembaca menjelaskan asal usul bilangan kompleks dari persamaan yang tak terpecah di real.
- **Poin bahasan:** bukti singkat tak-mungkin di real: kuadrat real ≥ 0; definisi yang diusulkan: satu benda i dengan i² = −1; kehati-hatian: i bukan akar real, dan x² + 1 = 0 di atas real tetap tanpa penyelesaian — i menambah DOMAIN, bukan menemukan akar real; lingkup pembangunan baru: a + bi dengan a, b real; batas yang dijaga: bilangan kompleks TIDAK punya urutan lebih besar-kurang (Bab 14C menegaskan).
- **Definisi & notasi:** unit imajiner i (i² = −1); perluasan bilangan real.
- **Rumus & prosedur:** rumus: i² = −1; i³ = −i; i⁴ = 1 (siklus dipakai berulang); prosedur penulisan: semua bentuk akhir → a + bi.
- **Contoh & latihan:** sebutkan mengapa tak ada real dengan kuadrat −1; hitung: i⁵, i⁷, i^(10) (pakai siklus empat); tentukan mana yang terdefinisi sebagai bilangan baru: 3 + 2i, √−4 (tulis dalam bentuk baru).
- **Batas & asumsi:** a dan b selalu real; kuadrat akar negatif ditulis 2i (bukan +2i salah tanda).
- **Keterkaitan:** memenuhi syarat teorema dasar Bab 16.

</details>

<details>
<summary><strong>B. Bentuk a + bi dan bagian-bagiannya</strong></summary>

**Catatan:** Setiap bilangan kompleks ditulis dalam satu bentuk baku a + bi — dengan nama bagian yang tidak boleh tertukar: a bagian real dan b bagian imaginer murni (b, bukan bi) — dan seluruh operasi berikutnya hanyalah permainan menata dua bagian ini.

**Brief:**
- **Tujuan:** Pembaca menulis bilangan kompleks dalam bentuk standar dan menyebutkan bagiannya.
- **Poin bahasan:** bentuk: z = a + bi; bagian real Re z = a; bagian imaginer Im z = b (sebuah bilangan real, bukan bi); kasus murni: bi (a = 0), real (b = 0); menyederhanakan √−9 menjadi 3i; menata ekspresi menjadi a + bi (langkah dasar seluruh bab); bilangan kompleks identik bila kedua bagiannya sama (subbab C).
- **Definisi & notasi:** bentuk standar a + bi; bagian real / bagian imaginer.
- **Rumus & prosedur:** prosedur: keluarkan i dari semua akar negatif → kelompokkan bagian real dan imaginer → tulis a + bi.
- **Contoh & latihan:** tulis dalam bentuk a + bi: 4 − √−25; (3i)(2i); −7 + √−16; sebutkan Re dan Im dari z = −5 + 2i; ubah (2 + 3i) + (6 − i) menjadi satu bentuk.
- **Batas & asumsi:** akar negatif hanya di bawah radikal konstanta; bentuk akhir selalu a + bi.
- **Keterkaitan:** bekal operasi Bab 14D–E.
- **Kesalahan umum:** menyebut bagian imaginer bilangan z = a + bi sebagai "bi" — yang benar Im z = b (bilangan real itu sendiri); saat mencari parameter dari kesetaraan, 2yi = 4i dibandingkan lewat b = 4 → y = 2, bukan membandingkan 2y dengan 4i.

</details>

<details>
<summary><strong>C. Kesetaraan dan sifat tidak-urut</strong></summary>

**Catatan:** Dua aturan dasar dipasang di sini supaya tidak salah di kemudian hari: dua bilangan kompleks sama KALAU DAN HANYA KALAU bagian real dan imaginer masing-masing sama; dan bilangan kompleks TIDAK bisa dibandingkan lebih besar-kurangnya — "5 + 2i lebih besar dari 3 + 4i" bukan pernyataan yang sah, hanya nilai mutlaknya yang masih bisa dibandingkan (Bab 15).

**Brief:**
- **Tujuan:** Pembaca menentukan kesetaraan bilangan kompleks dan menghindari perbandingan urutan yang tak sah.
- **Poin bahasan:** aturan kesetaraan: a + bi = c + di ⇔ a = c dan b = d; menemukan parameter dari kesetaraan (pencocokan koefisien versi kompleks — lanjutan Bab 2B); mengapa urutan tidak bisa didefinisikan konsisten dengan aritmetikanya (ringan, sebagai fakta baku); akibat: tidak ada "x > 5" pada variabel kompleks — pertidaksamaan buku ini tetap nyata; memakai |z| bila pembanding justru diperlukan.
- **Definisi & notasi:** kesetaraan kompleks; sifat tidak-urut; domain pertidaksamaan tetap real.
- **Rumus & prosedur:** rumus: a + bi = c + di ⇔ (a = c ∧ b = d); prosedur: samakan bagian real dengan real, imaginer dengan imaginer → parameter.
- **Contoh & latihan:** tentukan x dan y: (3x − 1) + 2yi = 7 + 4i; sebutkan mengapa 3 + 4i tidak dapat dinyatakan lebih besar dari 2 + 5i; cari seluruh bilangan z = a + bi dengan sifat z = −z.
- **Batas & asumsi:** kesetaraan hanya alat yang sah di sini; pembanding besar-kecil → lewat modulus.
- **Keterkaitan:** menutup fondasi sebelum operasi.

</details>

<details>
<summary><strong>D. Penjumlahan dan pengurangan</strong></summary>

**Catatan:** Operasi pertama pada bilangan kompleks tidak menyentuh i sama sekali: bagian real dijumlah dengan bagian real, bagian imaginer dengan bagian imaginer — pengelompokan dua komponen ini membuat kompleks terasa persis seperti menata pasangan bilangan biasa, asalkan penulisan selalu berbentuk a + bi terlebih dulu.

**Brief:**
- **Tujuan:** Pembaca menjumlahkan dan mengurangkan bilangan kompleks dengan mengelompokkan per bagian.
- **Poin bahasan:** (a + bi) ± (c + di) = (a ± c) + (b ± d)i; syarat: kedua suku sudah bentuk a + bi; pengurangan: sebar minus ke seluruh suku kanan (kaidah lama tetap!); kasus suku imaginer habis → hasil real; komutatif dan asosiatif tetap berlaku; menyederhanakan bentuk yang belum rapi lebih dulu.
- **Definisi & notasi:** penjumlahan kompleks — penjumlahan komponen real dan imajiner secara terpisah.
- **Rumus & prosedur:** rumus: (a + bi) + (c + di) = (a + c) + (b + d)i; prosedur: tulis bentuk standar → kelompokkan real dan imaginer → susun hasil a + bi.
- **Contoh & latihan:** hitung: (3 + 2i) + (5 − 7i); (4 − i) − (2 + 3i); (6 + i) − 6 − i (hasilnya apa — uji kelengkapan); (2 + i) + (3 − i) + (−5 + 4i).
- **Batas & asumsi:** belum ada perkalian di sini; seluruh bentuk akhir a + bi.
- **Keterkaitan:** operasi dasar Bab 3 diterapkan terpisah pada komponen real dan imajiner.

</details>

<details>
<summary><strong>E. Perkalian dan kuadrat unit imajiner</strong></summary>

**Catatan:** Perkalian kompleks memakai distributif lama, tetapi seluruh keunikannya berpusat pada satu langkah: setiap kali i × i muncul, ia berubah menjadi −1 — dan begitu disadari, (a + bi)(c + di) selalu runtuh ke bentuk real + imaginer yang rapi tanpa aturan tambahan apa pun.

**Brief:**
- **Tujuan:** Pembaca mengalikan dua bilangan kompleks sampai bentuk a + bi yang benar.
- **Poin bahasan:** distributif empat suku; substitusi i² = −1 pada langkah akhir; rumus lengkap: (a + bi)(c + di) = (ac − bd) + (ad + bc)i; kasus murni: (bi)(di) = −bd real; kasus (a + bi)(a − bi) → nyata (pengantar konjugat Bab 15); kuadrat bentuk: (a + bi)² = (a² − b²) + 2abi; pemeriksaan: perkalian dua bagian dulu dengan jalur distributif.
- **Definisi & notasi:** perkalian kompleks; substitusi i² = −1.
- **Rumus & prosedur:** rumus: (a + bi)(c + di) = (ac − bd) + (ad + bc)i; prosedur: sebar empat suku → gabungkan i² jadi −1 → kelompokkan dua bagian → a + bi.
- **Contoh & latihan:** hitung: (2 + 3i)(4 − i); (3i)(−2i); (1 + i)²; (5 − 2i)(5 + 2i) (hasilnya nyata — catat sifatnya); cari bentuk z = a + bi dengan z² bernilai real (bagian imaginer mana yang harus hilang).
- **Batas & asumsi:** koefisien real; pembagian → Bab 15.
- **Keterkaitan:** memakai distributif Bab 4B.

</details>

<details>
<summary><strong>F. Ekspresi campuran dan siklus pangkat</strong></summary>

**Catatan:** Sebelum bab ditutup, ekspresi campuran dikumpulkan: perkalian disusul penjumlahan, pangkat kuadrat pada bentuk kompleks, dan pangkat tinggi unit imajiner yang berputar dalam siklus empat — tiga keterampilan yang membuat operasi kompleks terasa setara dengan keterampilan aritmetika biasa.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan rangkaian operasi campuran kompleks dengan urutan langkah yang benar.
- **Poin bahasan:** urutan beda pangkat lebih dulu (kuadrat) baru kalikan/tambah; siklus i: i, −1, −i, 1 berulang tiap 4 (dipakai untuk i^n apa pun); menyusun ulang hasil ke a + bi; pemeriksaan: untuk pangkat besar, tulis sisa bagi 4; menahan diri: tanpa konjugat, bentuk pecahan belum bisa disederhanakan (Bab 15 menutupnya).
- **Definisi & notasi:** siklus pangkat i; ekspresi campuran kompleks.
- **Rumus & prosedur:** prosedur: kuadratkan → sebar → i² → kelompokkan → (opsional) i^n via sisa 4 → a + bi.
- **Contoh & latihan:** hitung: (2 + i)² − 3(1 − i); (1 + i)(1 − i) + 2i³; i²⁰²⁶ (gunakan sisa bagi 4); (3 − 2i)(1 + i) + (4 + i)(2 − i).
- **Batas & asumsi:** semua bentuk diakhiri a + bi; pembagian bertanda pecahan → Bab 15C.
- **Keterkaitan:** menutup aritmetika; Bab 15 menambahkan konjugat, modulus, dan pembagian.

</details>

<details>
<summary><strong>G. Latihan operasi rangkap</strong></summary>

**Catatan:** Bab ditutup dengan enam butir latihan campuran yang menjalankan seluruh perangkat — penjumlahan, pengurangan, perkalian, kuadrat, dan siklus pangkat — dalam satu baris kerja yang rapi: setiap butir dibuka dengan menata bentuk standar, diakhiri dengan bentuk a + bi, dan diverifikasi pada satu titik bilangan asli.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir latihan operasi kompleks tanpa kehilangan langkah di tengah rangkaian.
- **Poin bahasan:** urutan kerja: (1) tulis semua suku a + bi; (2) kuadrat lebih dulu bila ada pangkat; (3) sebar perkalian; (4) kelompokkan real dan imaginer; (5) i² → −1, i^n → siklus; verifikasi: substitusi bilangan real sederhana (misalnya 0) ke ekspresi awal dan hasil akhir harus selaras; menemukan kesalahan tanda pada pengurangan sebagai titik rawan utama.
- **Definisi & notasi:** seluruh perangkat Bab 14A–F; kriteria selesai: bentuk a + bi rapi + verifikasi selaras.
- **Rumus & prosedur:** prosedur: baca urutan → eksekusi per langkah → kelompokkan → verifikasi titik.
- **Contoh & latihan:** enam butir: (1) (7 − 3i) + (−2 + 9i) − (4 − i); (2) (2 − i)(3 + 2i) − (5 + i); (3) (1 − i)³; (4) −3(2 − 4i) + (6 + 2i)(1 + i); (5) i⁴⁷ + i⁴⁸ + i⁴⁹; (6) bila (2 + i)(x + yi) = 5 + 5i, cari pasangan (x, y) lewat kesetaraan bagian.
- **Batas & asumsi:** tanpa pembagian pecahan; kesetaraan butir (6) memakai Bab 14C.
- **Keterkaitan:** gerbang terakhir sebelum modulus dan pembagian (Bab 15).

</details>
</details>
<details>
<summary><strong>Bab 15: Konjugat, modulus, dan pembagian bilangan kompleks</strong></summary>

**Catatan:** Pembagian adalah satu-satunya operasi aritmetika yang belum dimiliki bilangan kompleks — dan pintasannya adalah benda simetris bernama konjugat: mengalikan pembilang dan penyebut dengan konjugat penyebut mengubah penyebut yang tadinya kompleks menjadi real murni (a² + b²), sehingga pembagian selalu berakhir sebagai bentuk a + bi biasa; modulus pun ikut terbangun dari keluarga yang sama.

<details>
<summary><strong>A. Konjugat dan identitas z·z̄</strong></summary>

**Catatan:** Konjugat z = a + bi didefinisikan dengan membalik tanda bagian imaginer saja menjadi a − bi — dan seluruh kekuatannya terkumpul pada satu identitas: hasil kali sebuah bilangan dengan konjugatnya selalu real dan tidak negatif (a² + b²), inilah "penyihir" yang akan menetralkan bagian imaginer di setiap penyebut.

**Brief:**
- **Tujuan:** Pembaca menuliskan konjugat dan memakai identitas hasil-kali-konjugat.
- **Poin bahasan:** definisi: z = a + bi → z̄ = a − bi; sifat simetris: konjugat konjugat kembali z; (z̄)‾ = z; hasil kali: z·z̄ = a² + b² (bagian imaginer saling meniadakan, i² → −1); hasil selalu real dan ≥ 0; konjugat penjumlahan dan perkalian (ringan): (z₁ + z₂)‾ = z₁‾ + z₂‾; konjugat bilangan real = dirinya sendiri; kasus bilangan murni: (bi)‾ = −bi → hasil kali = b².
- **Definisi & notasi:** konjugat bilangan kompleks (z̄); identitas norma-z.
- **Rumus & prosedur:** rumus: z·z̄ = (a + bi)(a − bi) = a² + b²; prosedur tulis konjugat: ganti tanda bi (bukan a!).
- **Contoh & latihan:** tulis konjugat: 4 − 7i; −2i; 3; hitung z·z̄ untuk z = 1 + i; buktikan langkah demi langkah: (2 + 3i)(2 − 3i) = 13; tunjukkan lebih dulu konjugat dari −5 + i, baru kalikan.
- **Batas & asumsi:** a dan b real; konjugat hanya membalik tanda bagian imaginer.
- **Keterkaitan:** memakai perkalian Bab 14E; berlanjut ke pembagian Bab 15C.

</details>

<details>
<summary><strong>B. Modulus sebagai jarak</strong></summary>

**Catatan:** Modulus |z| = √(a² + b²) adalah bentuk real dari sebuah bilangan kompleks — jika z dipandang sebagai titik (a, b) di bidang, modulusnya adalah jaraknya ke titik asal; dari definisi itu memancar sifat-sifat pembanding yang menggantikan perbandingan urutan yang tidak dimiliki bilangan kompleks.

**Brief:**
- **Tujuan:** Pembaca menghitung modulus dan memakainya sebagai pembanding alih-alih urutan.
- **Poin bahasan:** definisi: |z| = √(a² + b²); sifat: |z| ≥ 0; |z| = 0 ⇔ z = 0; |z̄| = |z|; modulus real = nilai mutlak biasa (konsistensi!); sifat hasil kali: |z₁·z₂| = |z₁|·|z₂| (dibuktikan via (z₁z₂)(z₁z₂)‾ = z₁z₁‾·z₂z₂‾ — cukup dipakai); membandingkan dua kompleks lewat modulus (bukan lewat "lebih besar"); akar: |2 + 3i| = √13 (bukan 2 + 3).
- **Definisi & notasi:** modulus bilangan kompleks; jarak ke asal.
- **Rumus & prosedur:** rumus: |a + bi| = √(a² + b²); |z₁z₂| = |z₁||z₂|; prosedur: kotak bagian real + kotak bagian imaginer → jumlah → akar → sederhanakan.
- **Contoh & latihan:** hitung: |3 − 4i|; |−5i|; |1 − i|; tentukan pasangan dengan modulus sama: 3 + 4i dan manakah −3 − 4i (bandingkan); selesaikan |z| = 5 dengan z = x + 3i (cari x real, awas tanda).
- **Batas & asumsi:** perbandingan hanya pada nilai modulus; akar kuadrat real non-negatif.
- **Keterkaitan:** menjawab kebutuhan pembanding Bab 14C; dasar rumus divisi (Bab 15C).

</details>

<details>
<summary><strong>C. Pembagian lewat konjugat penyebut</strong></summary>

**Catatan:** Seluruh teknik pembagian kompleks berdiri di atas satu kalimat: kalikan pembilang DAN penyebut dengan konjugat penyebut — penyebutnya berubah menjadi a² + b² yang real, lalu pecahan tinggal dibagi per bagian; tidak ada aturan lain, hanya ketelitian membagi dua suku bagian real dan bagian imaginer.

**Brief:**
- **Tujuan:** Pembaca membagi dua bilangan kompleks sampai bentuk a + bi yang rapi.
- **Poin bahasan:** prosedur: (a + bi)/(c + di) → × (c − di)/(c − di) → penyebut jadi c² + d²; membagi SELURUH pembilang oleh penyebut real (dua-duanya!); kasus penyebut real murni → langsung tanpa konjugat; kasus hasil bagi berupa bilangan real (bagian imaginer bernilai nol) — sering muncul pada soal tertentu; pemeriksaan: hasil × penyebut asli = pembilang asli.
- **Definisi & notasi:** pembagian kompleks; normalisasi penyebut.
- **Rumus & prosedur:** rumus: (a + bi)/(c + di) = [(a + bi)(c − di)]/(c² + d²); prosedur: kali konjugat → ekspansi → bagikan per bagian → a + bi.
- **Contoh & latihan:** hitung: (3 + 2i)/(1 − i); (5 − i)/(2i) (penyebut murni — konjugatnya); buktikan hasil bagi (4 + 2i)/(2 − 2i) berupa bilangan real; pemeriksaan balik: hasil kali ulang dengan penyebut awal.
- **Batas & asumsi:** penyebut ≠ 0 (bila 0 → pecahan tak terdefinisi); seluruh hasil akhir a + bi.
- **Keterkaitan:** memakai Bab 15A dan operasi Bab 14.

</details>

<details>
<summary><strong>D. Sifat terpadu konjugat dan modulus</strong></summary>

**Catatan:** Sebelum bab ditutup, sifat-sifat dikumpulkan dalam satu tempat — konjugat menyebar ke jumlah dan hasil kali, modulus berpindah lewat hasil kali, dan z dengan |z| = 1 memenuhi z̄ = 1/z — semuanya dipakai bersama pada latihan akhir yang mencampur definisi, identitas, dan pembagian.

**Brief:**
- **Tujuan:** Pembaca memadukan konjugat, modulus, dan pembagian pada soal campuran.
- **Poin bahasan:** ringkasan sifat: (z₁ + z₂)‾ = z₁‾ + z₂‾; (z₁z₂)‾ = z₁‾z₂‾; |z₁z₂| = |z₁||z₂|; kasus |z| = 1 → z·z̄ = 1 → z̄ = 1/z (dipakai, bukan dihafal); menebak sifat hasil sebelum dihitung penuh (real atau imaginer); verifikasi selalu: hasil × penyebut; menutup butir dengan bentuk a + bi atau simpulan real.
- **Definisi & notasi:** kumpulan sifat konjugat-modulus; kasus satu-modulus.
- **Rumus & prosedur:** rumus: (z₁ + z₂)‾ = z₁‾ + z₂‾; (z₁z₂)‾ = z₁‾z₂‾; |z| = 1 ⇔ z·z̄ = 1; prosedur soal campuran: kenali sifat → pilih jalan terpendek → eksekusi → verifikasi.
- **Contoh & latihan:** tanpa hitung penuh: tebak bagian real/imaginer dari (1 + i)²/(2i)² — lalu buktikan; buktikan: (z₁/z₂)‾ = z₁‾/z₂‾ untuk satu contoh bilangan; hitung penuh: (1 + 2i)/(3 − i) + (2 − i)‾; selesaikan: z·z̄ = 13 dengan Im z = −2 (ada dua solusi — catat keduanya).
- **Batas & asumsi:** seluruh sifat berlaku untuk bilangan kompleks mana pun; pembagian butir divalidasi ulang.
- **Keterkaitan:** menutup alat; Bab 16 memakai seluruh ini pada teorema dasar.

</details>

<details>
<summary><strong>E. Latihan konjugat, modulus, pembagian</strong></summary>

**Catatan:** Bab ditutup dengan enam butir latihan yang menuntut seluruh alat sekaligus — menulis konjugat, menghitung modulus, membagi lewat konjugat, dan menyimpulkan sifat hasil — dengan satu kebiasaan yang tidak boleh dilepas pada tiap butir: menata bentuk akhir sebagai a + bi atau real, lalu memeriksa kembali lewat hasil-kali-balik.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir campuran konjugat-modulus-pembagian dengan verifikasi.
- **Poin bahasan:** urutan per butir: kenali apa yang ditanya (konjugat, modulus, bagi, atau sifat) → jalankan alatnya → tulis bentuk akhir → verifikasi bila ada pembagian; titik rawan: membagi hanya satu suku pembilang; lupa bahwa penyebut hasil bagi harus real; membandingkan kompleks langsung tanpa modulus; menyiapkan jawaban: a + bi, real, atau nilai √ — sesuai butir.
- **Definisi & notasi:** seluruh perangkat Bab 15; kriteria selesai: bentuk akhir tepat + verifikasi lulus.
- **Rumus & prosedur:** prosedur: pilih alat → eksekusi → bentuk akhir → verifikasi hasil × penyebut.
- **Contoh & latihan:** enam butir: (1) tulis konjugat dan modulus dari −7 + 24i (modulusnya bernilai bulat — buktikan lewat hitungan); (2) hitung (8 + 6i)/(3 − i) sampai a + bi; (3) buktikan (1 + i)/(1 − i) bernilai imajiner murni; (4) bila z = 2 − i, hitung z̄ + 1/z; (5) bandingkan mana yang lebih besar: |3 − 4i| atau |1 + 7i| (tentukan lewat nilai modulusnya); (6) cari bilangan z yang memenuhi z‾ = 3 − 2i, lalu hitung konjugat dari hasilnya.
- **Batas & asumsi:** penyebut ≠ 0; perbandingan besar-kecil hanya lewat modulus.
- **Keterkaitan:** menutup alat kompleks; Bab 16 memakai konsep ini pada teorema dasar.

</details>
</details>

<details>
<summary><strong>Bab 16: Teorema dasar polinomial</strong></summary>

**Catatan:** Inilah janji yang sudah lama disiapkan: setiap persamaan polinomial derajat minimal 1 SELALU memiliki penyelesaian di bilangan kompleks — teorema dasar polinomial mengubah "mencari akar" dari perburuan yang bisa gagal menjadi kepastian jumlah: derajat n berarti tepat n akar di kompleks, dihitung dengan pengulangan; seluruh buku kini berdiri di atas pernyataan ini.

<details>
<summary><strong>A. Pernyataan teorema dan maknanya</strong></summary>

**Catatan:** Teorema dasar dinyatakan apa adanya — P(x) berkoefisien kompleks, derajat minimal 1, maka minimal ada satu akar kompleks — beserta tiga pembacaan yang sering tertukar: yang dijamin adalah keberadaan (bukan kelengkapan daftar), akarnya kompleks (bukan tentu nyata), dan berlaku tanpa syarat tambahan apa pun pada koefisiennya.

**Brief:**
- **Tujuan:** Pembaca menyatakan teorema dasar polinomial dan menafsirkannya tanpa menambah-nambah.
- **Poin bahasan:** pernyataan: setiap polinomial derajat ≥ 1 atas kompleks memiliki setidaknya satu akar kompleks; "minimal satu" → kelengkapan lewat pengulangan (Bab 16B); domain: koefisien boleh apa pun (real maupun kompleks) — sepanjang derajat ≥ 1; contoh penutup: x² + 1 = 0 kini punya penyelesaian; contoh di luar syarat teorema: konstanta non-nol (derajat 0) tidak punya akar, dan konstanta nol — keduanya di luar klausul derajat ≥ 1; teorema tidak menyediakan rumus mencari — hanya menjamin (Bab 17–18 mengisi jalannya).
- **Definisi & notasi:** teorema dasar polinomial; jaminan keberadaan vs prosedur pencarian.
- **Rumus & prosedur:** rumus: deg P ≥ 1 (atas ℂ) ⇒ ∃ r ∈ ℂ : P(r) = 0; prosedur pemakaian: identifikasi derajat → pastikan ≥ 1 → simpulkan keberadaan minimal satu akar.
- **Contoh & latihan:** nyatakan keberadaan akar untuk: x⁵ − 3x² + 7x − 1; x² + 16; (x² + 4)³; sebutkan contoh polinomial yang di luar syarat teorema (deg 0) dan alasan pengecualiannya.
- **Batas & asumsi:** teorema memberi KEBERADAAN, bukan lokasi; penyelesaian yang dimaksud di bilangan kompleks.
- **Keterkaitan:** memenuhi tuntutan FTA yang dibangkitkan Bab 14A.

</details>

<details>
<summary><strong>B. Bentuk hasil kali penuh di atas C</strong></summary>

**Catatan:** Dari "minimal satu akar", keseluruhan bentuk polinomial terungkap dengan memutar ulang: keluarkan faktor linear (x − r₁), sisanya derajat lebih rendah yang juga berakar, ulangi — dan setelah n kali, terbit bentuk kanonik P(x) = a(x − r₁)…(x − rₙ): satu identitas tunggal yang menyimpan seluruh informasi tentang P, dari koefisien sampai akar.

**Brief:**
- **Tujuan:** Pembaca menurunkan bentuk hasil-kali-penuh dan membaca kembali data P dari bentuk itu.
- **Poin bahasan:** penurunan berputar: akar → bagi → sisanya juga berakar → sampai konstanta; bentuk akhir: P(x) = a(x − r₁)(x − r₂)…(x − rₙ), n = derajat, a = koefisien pimpinan; membaca ulang: Σ akar = −koefisien xⁿ⁻¹/a (Vieta Bab 7 kini untuk SEMUA polinomial); pengulangan diijinkan: r boleh sama (faktor berpangkat); pemeriksaan: n faktor linear × derajat n, konstanta a·(−r₁)… cocok.
- **Definisi & notasi:** bentuk kanonik kompleks; akar berpengulangan.
- **Rumus & prosedur:** rumus: P(x) = a·∏(x − rᵢ), i = 1…n; rumus Vieta: Σrᵢ = −aₙ₋₁/aₙ; prosedur: tulis bentuk → samakan pimpinan → (opsional) tarik koefisien via Vieta.
- **Contoh & latihan:** tulis P berderajat 3 dengan pimpinan 2 dan akar 1, −3, −3; dari P = −(x − 1)(x − 2)² tulis koefisien x-nya tanpa mengembangkan penuh; selesaikan: akar-akar x³ − 6x² + 11x − 6 (kini dijamin lengkap — cocokkan daftar kandidat Bab 12).
- **Batas & asumsi:** seluruh akar dihitung di atas ℂ; real adalah bagian khususnya.
- **Keterkaitan:** memakai pembagian Bab 6 dan Vieta Bab 7 pada domain luas.

</details>

<details>
<summary><strong>C. Jumlah akar sama dengan derajat (dengan pengulangan)</strong></summary>

**Catatan:** Konsekuensi yang paling sering dipakai: derajat n menghitung akar di atas kompleks TEPAT n kali — pengulangan ikut terhitung — sehingga "sisa akar" selalu bisa dihitung bahkan ketika sebagian akarnya belum terlihat bentuknya; bab ini melatih aritmetika sisa-akar itu.

**Brief:**
- **Tujuan:** Pembaca menghitung sisa jumlah-akar dengan memakai derajat sebagai anggaran.
- **Poin bahasan:** anggaran: total akar ℂ = derajat (dengan multiplicitas); dikurangi: yang sudah ditemukan (dihitung sesuai pangkatnya) → sisanya jumlah akar belum diketahui; mengapa "belum ditemukan" ≠ "tidak ada" (kebalikan bacaan keliru); kasus kubik: satu akar nyata ditemukan → dua sisanya masih terjamin di ℂ; menghitung berpasangan untuk non-real (BAB 17 memberi buktinya — di sini hanya anggaran); menutup: penulisan jumlah akar selalu dengan kalimat "di atas kompleks, berpengulangan".
- **Definisi & notasi:** anggaran akar; sisa akar; multiplicitas ikut terhitung.
- **Rumus & prosedur:** rumus: n = Σ pangkat seluruh akar; sisa = n − Σ yang sudah diketahui; prosedur: derajat → daftar yang diketahui + pangkatnya → hitung sisa.
- **Contoh & latihan:** derajat 5 dengan akar 2 dan −1 (masing-masing pangkat 1) diketahui → berapa akar tersisa di ℂ; kubik dengan satu pangkat ganda (x − 3)² → bagaimana anggaran tiga slot terpakai; dari bentuk kanonik P = 4(x − i)(x + i)(x − 1)(x + 2) → sebutkan derajat dan jumlah seluruh akarnya.
- **Batas & asumsi:** hitungan di atas ℂ; klaim "berapa yang NYATA" → Bab 17 (pasangan).
- **Keterkaitan:** menutup aritmetika derajat-akar Bab 7D ke domain kompleks.
- **Kesalahan umum:** membaca anggaran derajat sebagai jumlah akar nyata — derajat 5 menghitung 5 akar di atas kompleks berpengulangan, dan kuadrat dengan D < 0 ikut mengisi dua slot-nya; "sisa 3 akar" berarti tiga slot di ℂ, bukan tiga akar nyata yang tersembunyi.

</details>

<details>
<summary><strong>D. "Tanpa akar nyata" bukan "tanpa akar"</strong></summary>

**Catatan:** Selama tujuh bab terakhir, simpulan "x² + 1 = 0 tidak punya penyelesaian" selalu dipahami dalam lingkup nyata — teorema dasar memaksa simpulan itu ditulis ulang: penyelesaiannya ADA, hanya tidak real; subbab membedakan dua kalimat simpulan yang sering tertukar itu beserta konsekuensinya pada bentuk faktorisasi.

**Brief:**
- **Tujuan:** Pembaca menulis simpulan akar dengan lingkup yang tepat: nyata vs kompleks.
- **Poin bahasan:** dua kalimat: "tanpa akar nyata" (saat D < 0 atau kuadrat real tidak bernilai 0) vs "tanpa akar" (satu-satunya yang mustahil bagi deg ≥ 1 di ℂ); konsekuensi faktor: kuadrat D < 0 tetap terfaktor di ℂ menjadi dua faktor linear (Bab 17 memberi wujudnya); membandingkan: x² + 1 = 0 (ℂ: dua akar) vs 0 = 0 derajat di luar syarat; menyesuaikan kesimpulan buku: kriteria berhenti faktorisasi REAL Bab 11D tidak berubah — hanya makna "akhir" yang kini diketahui punya lanjutan; menjaga kalimat: "faktor tak terfaktor" selalu dilanjutkan "di real".
- **Definisi & notasi:** simpulan lingkup-nyata; simpulan lingkup-kompleks.
- **Rumus & prosedur:** rumus: D < 0 (kuadrat real) ⇒ 0 akar real, 2 akar kompleks (pengulangan menurut pangkat); prosedur: tentukan domain dulu → pilih simpulan → tulis lingkupnya.
- **Contoh & latihan:** tulis simpulan yang benar untuk: x² + 9 = 0 (dua versi); (x² + 4)² = 0 (berapa akar kompleks berpengulangan — berapa real); x⁴ + 5x² + 6 = 0 (faktorkan kuadratik lebih dulu — berapa total akar, berapa yang real).
- **Batas & asumsi:** pernyataan "tanpa akar" saja tidak pernah ditulis untuk deg ≥ 1 di ℂ.
- **Keterkaitan:** menyambung Bab 11D dengan Bab 17.

</details>

<details>
<summary><strong>E. Penggunaan langsung: membaca soal teorema</strong></summary>

**Catatan:** Latihan teorema dasar rata-rata tidak meminta bukti, melainkan pembacaan: dari data derajat dan sebagian akar yang tersurat, berapa slot masih kosong, kapan keberadaan akar dapat langsung dinyatakan, dan kapan soal menuntut fakta pasangan (non-real) yang baru dibuktikan berikutnya — kemampuan membedakan tiga hal itulah isi subbab ini.

**Brief:**
- **Tujuan:** Pembaca menjawab soal-soal pembacaan teorema dengan pernyataan yang lingkupnya tepat.
- **Poin bahasan:** soal "buktikan akar ada" → derajat ≥ 1 → selesai dengan pernyataan teorema; soal "jumlah akar tersisa" → anggaran Bab 16C; soal "berapa real" → menahan diri sampai Bab 17 (atau gunakan keterangan eksplisit); soal bentuk kanonik → Bab 16B; perangkap: menjawab "nol akar" untuk D < 0 (bacaan lingkup nyata-keliru); mengecek tiga komponen jawaban: lingkup, jumlah, pengulangan.
- **Definisi & notasi:** soal pembacaan teorema; komponen jawaban: lingkup + jumlah + pengulangan.
- **Rumus & prosedur:** rumus: jawaban = (lingkup) + (jumlah akar) + (pengulangan bila ada); prosedur: identifikasi yang ditanyakan → cocokkan ke A/B/C/D → tulis dengan lingkup eksplisit.
- **Contoh & latihan:** jawablah: (1) x⁷ − 4x³ + x − 9 = 0 — berapa penyelesaian di ℂ; (2) berapa yang pasti nyata (dari data: tidak ada) — tulis jawaban amannya; (3) dengan (x − 2)³ membagi P derajat 6 → berapa akar tersisa; (4) nyatakan bahwa (x² + 1)¹⁰ tetap punya akar meski tiap faktor D-nya negatif.
- **Batas & asumsi:** jawaban soal (2) memakai bahasa "dijamin ada di ℂ, jumlah nyata menunggu Bab 17".
- **Keterkaitan:** gerbang menuju kaitan pasangan konjugat.

</details>

<details>
<summary><strong>F. Latihan teorema dasar</strong></summary>

**Catatan:** Bab ditutup dengan enam butir latihan — menyatakan keberadaan, menurunkan bentuk kanonik, menghitung anggaran akar, dan menulis simpulan lingkup yang tepat — semuanya dengan disiplin yang sama: setiap jawaban menyebut lingkupnya (real atau kompleks) dan setiap pengulangan dihitung.

**Brief:**
- **Tujuan:** Pembaca memakai teorema dasar pada enam situasi campuran tanpa tertukar lingkup.
- **Poin bahasan:** rangkaian per butir: pastikan deg ≥ 1 → nyatakan keberadaan → (bila perlu) bentuk kanonik → anggaran derajat → lingkup simpulan; konsistensi derajat vs jumlah akar pada tiap butir; verifikasi bentuk kanonik lewat konstanta dan pimpinan; simpulan "tanpa akar nyata" selalu dengan tanda kutip lingkup; menahan klaim pasangan non-real sampai buktinya (Bab 17).
- **Definisi & notasi:** seluruh perangkat Bab 16; kriteria selesai: lingkup jelas + anggaran cocok + bentuk konsisten.
- **Rumus & prosedur:** prosedur per butir: syarat teorema → eksekusi (bentuk/anggaran) → tulis simpulan → verifikasi.
- **Contoh & latihan:** enam butir: (1) nyatakan keberadaan akar untuk x⁴⁰ + 2x + 1; (2) tulis bentuk kanonik berderajat 4 dengan pimpinan −2 dan akar 0, 1, i, −i (cocokkan Vieta singkat); (3) derajat 6, tiga akar nyata diketahui berpangkat 1 → jumlah tersisa di ℂ; (4) benar atau salah: "persamaan derajat 2 selalu punya akar nyata" — koreksi lingkupnya; (5) hitung anggaran dari (x − 1)⁴ membagi P derajat 7; (6) untuk P = 3(x + 2)(x² + 9): sebutkan seluruh akar di ℂ beserta pangkatnya lalu tutup dengan jumlah = derajat.
- **Batas & asumsi:** seluruh jawaban atas ℂ kecuali dinyatakan lain; belum memakai kaitan pasangan (Bab 17).
- **Keterkaitan:** menutup teorema; Bab 17 memberi struktur akar non-real.

</details>
</details>
<details>
<summary><strong>Bab 17: Pasangan konjugat akar dan faktorisasi penuh atas C</strong></summary>

**Catatan:** Bab ini menutup lingkar terakhir teka-teki: pada polinomial berkoefisien NYATA, akar non-real tidak pernah datang sendirian — konjugatnya ikut menjadi akar — sehingga kelompok dua-dua pasangan itu kembali melahirkan faktor berkoefisien real, sementara di sisi lain, atas bilangan kompleks faktorisasi dapat dilanjutkan sampai seluruh faktornya linear; dua pandangan inilah yang membuat "faktor terakhir" bisa dibaca dari kedua ujung.

<details>
<summary><strong>A. Teorema pasangan konjugat</strong></summary>

**Catatan:** Teorema pasangan konjugat dinyatakan dengan syarat yang tidak boleh lepas: koefisien polinomial harus SEMUA real — bila z adalah akarnya, maka konjugat z̄ juga akar dengan pangkat yang sama; dari syarat koefisien-real itulah seluruh konskuensi berikutnya tumbuh, termasuk fakta bahwa kuadrat D < 0 bukan "akhir cerita" melainkan gerbang ke pasangan.

**Brief:**
- **Tujuan:** Pembaca menyatakan teorema pasangan konjugat beserta syarat sahnya dan menemukan pasangan akar.
- **Poin bahasan:** pernyataan: P berkoefisien real, z akar ⇒ z̄ akar (pangkat sama); SYARAT: koefisien real — bila ada satu koefisien pun yang kompleks, teorema tidak otomatis (kontracontoh singkat: P = x − (1 + i) punya akar 1 + i tanpa konjugatnya); alasan teorema: untuk koefisien real, P(z̄) = overline{P(z)}, sehingga P(z) = 0 mengakibatkan P(z̄) = 0; jumlah akar yang real dari Vieta hanya pemeriksaan konsistensi, bukan bukti pasangan konjugat; jumlah akar genap untuk non-real; contoh cepat: akar 2 + 3i pada kubik real → langsung ada 2 − 3i.
- **Definisi & notasi:** teorema pasangan konjugat; pasangan akar non-real.
- **Rumus & prosedur:** rumus: P(x) ∈ ℝ[x], P(z) = 0 ⇒ P(z̄) = 0; prosedur temukan pasangan: ambil bagian imaginer akar → balik tandanya → daftarkan sebagai akar berikutnya.
- **Contoh & latihan:** untuk polinomial real, tulis pasangan dari akar: −5i; 1 − i√2; 3 + 0i (apa pasangannya); untuk kubik berkoefisien real dengan dua akar 4 + i dan 4 − i, simpulkan akar ketiga real; jelaskan bahwa nilainya belum dapat ditentukan tanpa data tambahan seperti jumlah akar.
- **Batas & asumsi:** koefisien real (tanpa kecuali); pangkat pasangan sama; akar real berpasangan dengan dirinya sendiri (tidak dihitung ganda).
- **Keterkaitan:** menyelesaikan teka-teki anggaran Bab 16C.
- **Kesalahan umum:** menerapkan pasangan konjugat tanpa memeriksa koefisien polinomial — teorema hanya sah untuk koefisien real; pada x − (1 + i), akar 1 + i tidak memiliki pasangan konjugat — satu-satunya akar tetap 1 + i, tanpa memaksa kehadiran 1 − i.

</details>

<details>
<summary><strong>B. Pasangan melahirkan faktor berkoefisien real</strong></summary>

**Catatan:** Dua faktor linear dari pasangan akar selalu dapat digabung balik menjadi satu kuadrat berkoefisien real — (x − z)(x − z̄) = x² − 2·Re(z)·x + |z|² — dan inilah jembatan dua arah: faktor nyata-tertulis di real melahirkan pasangan kompleks, pasangan kompleks melahirkan kuadrat yang kini jelas mengapa diskriminannya negatif.

**Brief:**
- **Tujuan:** Pembaca menggabungkan pasangan akar menjadi kuadrat real dan membalikkannya.
- **Poin bahasan:** rumus gabung: (x − z)(x − z̄) = x² − 2Re(z)x + z·z̄ = x² − 2Re(z)x + |z|²; koefisien selalu real (pasangan meniadakan bagian imaginer); mengapa hasilnya D < 0: 4Re(z)² − 4|z|² = −4(Im z)² ≤ 0 (nol hanya bila Im z = 0); arah sebaliknya: kuadrat real dengan D < 0 → pecah di ℂ menjadi dua faktor konjugat; menerka akar dari kuadrat: Re = −b/2a, |Im| = √(−D)/(2a); menjaga catatan: kedua arah memakai koefisien yang real.
- **Definisi & notasi:** faktor gabung pasangan; kuadrat induk.
- **Rumus & prosedur:** rumus: x² − 2Re(z)x + |z|²; invers: a(x² + px + q) dengan D < 0 → a(x − z)(x − z̄); prosedur: pasangan → hitung Re dan |z| → susun kuadrat → verifikasi D < 0.
- **Contoh & latihan:** gabungkan: (x − (2 + 3i))(x − (2 − 3i)) menjadi kuadrat real; dari x² + 6x + 13 (diskriminannya negatif) tulis dua faktor di ℂ; buktikan langkah: D dari kuadrat pasangan z = 1 − i selalu negatif.
- **Batas & asumsi:** penggabungan hanya sah untuk pasangan konjugat; koefisien hasil selalu real.
- **Keterkaitan:** membalik Bab 11D (kuadrat D < 0) ke sisi kompleks.

</details>

<details>
<summary><strong>C. Mengapa kubik nyata selalu berakar nyata</strong></summary>

**Catatan:** Kombinasi dua teorema menghasilkan karya keras yang sering ditanyakan: kubik berkoefisien real PASTI memiliki akar nyata — pasangan non-real menghabiskan dua slot dengan koefisien imajinernya yang saling meniadakan, dan derajat ganjil menyisakan tepat satu slot yang tidak bisa diisi pasangan; penutup simpulan ini adalah kontrapositif yang paling berguna di seluruh buku.

**Brief:**
- **Tujuan:** Pembaca membuktikan kelengkapan akar nyata kubik nyata dan memperluasnya ke derajat ganjil.
- **Poin bahasan:** rantai: Σ akar = koefisien (real) → akar non-real datang berpasangan (kontribusi imajinernya nol) → pada derajat ganjil, sisa jumlah slot ganjil → minimal satu akar real; implikasi: setiap derajat ganjil nyata punya akar nyata → faktor linear nyata tersedia → faktorisasi real berjalan (Bab 11 selalu punya kandidat pertama); kebalikannya TIDAK: derajat genap nyata boleh tanpa akar real (x² + 1) — kapan punnya dan kapan tidak; kait uji nyata: satu kandidat nyata terjamin ADA, meski kandidat kecil belum tentu menemukannya (bagian dalam rahasianya); menutup simpulan dengan syaratnya: "koefisien real, derajat ganjil".
- **Definisi & notasi:** jaminan akar-nyata derajat-ganjil; kontrapositif pasangan.
- **Rumus & prosedur:** rumus: P ∈ ℝ[x], deg P ganjil ⇒ ∃ akar nyata; prosedur penutupan: pisahkan pasangan non-real → sisa slot = derajat − 2k → ganjil ⇒ ≥ 1.
- **Contoh & latihan:** nyatakan keberadaan akar nyata untuk: x³ − 7x + 14; x⁵ + 2x³ − x + 1; mengapa derajat genap tidak termasuk jaminan ini — tunjukkan bahwa x⁴ + 4 memang tanpa akar nyata; tunjukkan bahwa x³ + 3x + 1 punya jaminan (setelah itu boleh mencari kandidatnya).
- **Batas & asumsi:** kubik/derajat ganjil + koefisien real; jaminan keberadaan, bukan jumlah akar nyata (boleh tiga).
- **Keterkaitan:** sintesis A + B pada Bab 16C.

</details>

<details>
<summary><strong>D. Faktorisasi penuh di atas C</strong></summary>

**Catatan:** Di atas real, faktorisasi berhenti pada kuadrat D < 0; di atas kompleks, hal yang sama justru TERUS dipecah sampai semua faktornya linear — teorema dasar menjamin tiap sisa kuadrat punya dua akar, dan bab ini menuliskan kriteria penyelesaian versi kompleks berdampingan dengan versi real yang sudah dimiliki.

**Brief:**
- **Tujuan:** Pembaca menuntaskan faktorisasi sampai linear di ℂ dan membandingkan dua kriteria berhenti.
- **Poin bahasan:** kriteria ℂ: semua faktor (x − r) linear + pimpinan → selesai; prosedur: faktorkan real dulu (pintas hemat) → tiap sisa D < 0 dipecah via rumus akar atau pasangan → linear; alternatif tunggal: langsung dari daftar akar lengkap (Bab 16B) — dua jalur konvergen; membandingkan real vs ℂ pada soal yang sama: x⁴ + 1 real = 2 kuadrat, ℂ = 4 linear; verifikasi: derajat total + pimpinan + (bila perlu) satu substitusi.
- **Definisi & notasi:** faktorisasi atas ℂ; kriteria berhenti ℂ vs real.
- **Rumus & prosedur:** rumus: P(x) = a·(x − r₁)(x − r₂)…(x − rₙ), seluruh rᵢ di ℂ; prosedur: faktor real → pecah kuadrat sisa (−b ± √D)/(2a) → tulis linear penuh → verifikasi.
- **Contoh & latihan:** faktorkan penuh di ℂ: x² + 4; x² − 2x + 5; x⁴ + 4 (faktorkan real dulu — baru pecah yang tersisa); bandingkan: ditulis real vs ℂ untuk x² + x + 1.
- **Batas & asumsi:** seluruh akar dihitung di ℂ; representasi akar non-real memakai akar kuadrat + i.
- **Keterkaitan:** memakai Bab 16B dan Bab 17B.

</details>

<details>
<summary><strong>E. Rekonstruksi: dari akar kompleks ke polinomial</strong></summary>

**Catatan:** Arah terbalik dilatih di sini: diberi daftar akar — nyata maupun kompleks — tugasnya adalah menulis kembali polinomialnya, dan kunci tetap sama seperti rekonstruksi di Bab 6: kalikan seluruh (x − rᵢ), lalu paksa pimpinannya; yang berbeda hanya lingkup daftarnya, dan langkah penggabungan pasangan membuat hasil akhir dapat dipilih real atau kompleks sesuai kebutuhan.

**Brief:**
- **Tujuan:** Pembaca menyusun polinomial dari daftar akar kompleks, dengan pimpinan terkendali.
- **Poin bahasan:** rumus dasar: P = a·∏(x − rᵢ) (kembali ke bentuk kanonik); pasangan → gabung dulu (Bab 17B) bila hasil real diinginkan; hasil vs permintaan: bila soal meminta berkoefisien real, WAJIB menggabungkan pasangan; verifikasi: derajat = jumlah slot; pimpinan = a; konstanta = a·(−1)ⁿ·∏rᵢ; kasus pangkat: akar berulang → faktor berpangkat; kasus campuran: 2 real + 1 pasangan → bentuk a(x − p)(x − q)(x² + px + q') format bebas.
- **Definisi & notasi:** rekonstruksi dari daftar akar; pemaksaan pimpinan.
- **Rumus & prosedur:** rumus: P(x) = a·∏(x − rᵢ); prosedur: daftar → kelompokkan pasangan → gabung jadi kuadrat real → kalikan linear sisanya → tentukan a (dari data tambahan).
- **Contoh & latihan:** tulis polinomial berkoefisien real berderajat 3 dengan pimpinan 1 dan akar 2, i, −i; tulis polinomial P berderajat 2 dengan akar 3 + 4i dan pimpinan 2 (bandingkan dengan kuadratnya); dari akar 0, 1 + i, 1 − i (pimpinan −1) tulis bentuk kanoniknya.
- **Batas & asumsi:** permintaan "koefisien real" mewajibkan pasangan lengkap; data tambahan untuk menentukan a.
- **Keterkaitan:** lanjutan Bab 6B pada domain ℂ.

</details>

<details>
<summary><strong>F. Latihan pasangan dan faktorisasi C</strong></summary>

**Catatan:** Bab ditutup dengan enam butir latihan yang bergerak di dua arah — menemukan pasangan, menggabungkan ke kuadrat, membuktikan jaminan kubik, sampai faktorisasi linear penuh — semuanya dengan satu disiplin: lingkup faktorisasi (real atau ℂ) dan syarat koefisien-real dinyatakan terbuka sebelum mengerjakan.

**Brief:**
- **Tujuan:** Pembaca memakai teorema pasangan pada enam situasi campuran dengan lingkup yang konsisten.
- **Poin bahasan:** rangkaian: kenali lingkup + koefisien → tentukan ada pasangan atau tidak → gabung/pecah → faktorkan → verifikasi derajat dan pimpinan; kasus kubik ganjil (jaminan nyata); kasus kuartik dengan dua pasangan; kasus rekonstruksi dari akar non-real; kasus "bedakan real vs ℂ" pada kuadrat D < 0; audit penutup: tiap jawaban menyebut lingkupnya.
- **Definisi & notasi:** seluruh perangkat Bab 17; kriteria selesai: lingkup + derajat + pimpinan.
- **Rumus & prosedur:** prosedur per butir: baca lingkup → pilih alat (pasangan/gabung/pecah) → eksekusi → verifikasi.
- **Contoh & latihan:** enam butir: (1) pasangan dari −3 − 7i (koefisien real) lalu kuadratnya; (2) buktikan 2 − i adalah akar dari x³ − 3x² + x + 5 bila 2 + i akar (cukup lewat konjugat) — cek dulu koefisiennya real; (3) faktorkan real dulu lalu ℂ: x² + 6x + 11; (4) tulis kubik nyata dengan akar 1 dan pasangan ±i (pimpinan 2); (5) hitung sisa akar di ℂ untuk derajat 5 dengan satu pasangan 1 ± 2i dan satu akar nyata ganda; (6) polinomial nyata dengan akar 3 + 4i dan −5 → tulis faktor real berkuadratnya, baru pecah di ℂ.
- **Batas & asumsi:** seluruh klaim memuat lingkup (real/ℂ) dan syarat koefisien; pengulangan dihitung sesuai pangkat.
- **Keterkaitan:** menutup teori akar; Bab 18 mengaudit kesalahan lintas-bab.

</details>
</details>

<details>
<summary><strong>Bab 18: Kesalahan umum lintas-bab</strong></summary>

**Catatan:** Buku kini lengkap, dan yang paling sering menggugurkan nilai bukan ketidakmampuan melainkan kecelakaan bahasa: tertukarnya "akar" dengan "faktor", "penyelesaian" dengan "identitas", luputnya tanda pada pembagian bersarang, serta simpulan yang lingkupnya melebihi bukti yang dimiliki; bab ini menyaring seluruh polinomial-buku dalam enam butir pemeriksaan berantai.

<details>
<summary><strong>A. Tertukar istilah: akar, faktor, derajat</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** pasangan terminologi rawan; kalimat hampir-benar.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** perbaiki kalimat: "faktor dari x³ − 8 adalah 2"; "derajat dari (x² + 1)³ adalah 2"; "persamaan x + 1 = x + 1 memiliki penyelesaian x = 3"; tulis sendiri satu kalimat benar yang memuat keempat istilah akar/faktor/derajat/pimpinan.
- **Batas & asumsi:** kalimat diperbaiki tanpa mengubah angka soal aslinya. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** mengaudit istilah seluruh Bab 1–17.

</details>

<details>
<summary><strong>B. Kesalahan tanda pada operasi bersarang</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** perangkap tanda bersarang; verifikasi titik mudah.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** temukan kesalahan (perbaiki sendiri seluruhnya): (x² − (3x − 4)) disederhanakan jadi x² − 3x − 4; i⁶ = 1; (5 − 3i) − (2 − 5i) = 3 − 2i; 6x² + x − 12 ditulis (3x + 4)(2x − 3); −(x³ − 2x + 1) = −x³ − 2x + 1.
- **Batas & asumsi:** kesalahan selalu berupa salah tanda, bukan salah konsep. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** mengaudit Bab 4, 5, 11, 14.

</details>

<details>
<summary><strong>C. Latihan memilih metode: soal ringkas: pilih metode yang tepat</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** katalog metode buku; turnamen ringkas.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** lima butir (pilih metode lalu selesaikan): x⁴ − 16; 2x³ − 18x; x³ − 4x² + x + 6 (tanpa keterangan akar); 6x² + x − 2 (bentuk umum); P(x) = (x + 1)(x² + 4) − 2x(x + 1) (struktur apa yang terlihat lebih dulu).
- **Batas & asumsi:** seluruh bentuk sudah diajarkan; nilai penuh hanya untuk metode terpendek yang benar. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** merangkum Bab 9–13.

</details>

<details>
<summary><strong>D. Latihan menilai keabsahan langkah: asumsi tersembunyi</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** langkah terputus; syarat sah langkah; audit simpulan.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** nilai tiap kalimat putus (lalu lengkapi): "Faktorisasi saya berhenti di (x² + 6x + 13) karena sudah kuadrat"; "Dari daftar kandidat habis, simpulannya: tanpa akar"; "Karena x³ ganjil, semua akarnya nyata"; tulis ulang satu kalimat agar sah.
- **Batas & asumsi:** penilaian hanya memakai syarat yang tertulis di buku ini. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** mengaudit Bab 11D, 12E, 16C, 17A.

</details>

<details>
<summary><strong>E. Latihan memilih metode: berpindah bentuk: berpindah bentuk</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** peta perpindahan bentuk; faktor pimpinan sebagai kunci kehilangan.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** empat kali berpindah: (1) kubik dengan akar 1, 2, 3 dan pimpinan 2 → tulis Σ dan hasil kali tanpa mengembangkan; (2) dari 2x² − 7x − 4 → daftar akar lengkap; (3) dari x² + 10x + 26 → dua faktor di ℂ; (4) dari (x − 1)⁴ → koefisien x³-nya.
- **Batas & asumsi:** tiap perpindahan wajib mempertahankan pimpinan; informasi yang tidak ditanya tidak perlu dihitung. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** menghubungkan Bab 7, 12, 16, 17.

</details>

<details>
<summary><strong>F. Studi kasus simpulan</strong></summary>

**Catatan:** Latihan diagnosis menggunakan hasil kerja yang sengaja keliru. Pembaca menunjuk langkah pertama yang tidak sah, memperbaikinya, dan memverifikasi hasil; aturan tidak dijelaskan ulang sebagai katalog.

**Brief:**
- **Tujuan:** Pembaca mendiagnosis kesalahan pada kasus subbab ini, memperbaiki langkah pertama yang salah, dan memverifikasi hasilnya.
- **Poin bahasan:** gunakan kasus konkret pada Contoh & latihan sebagai hasil kerja untuk diaudit; tunjuk langkah pertama yang salah atau pemeriksaan yang belum dilakukan; sebutkan syarat yang dilanggar; perbaiki dan verifikasi jawaban. Jangan menyatakan jawaban yang benar sebagai salah hanya karena pemeriksaannya belum ditulis.
- **Definisi & notasi:** audit simpulan; tiga komponen simpulan.
- **Rumus & prosedur:** periksa data dan syarat → temukan langkah pertama yang salah → sebutkan aturan yang dilanggar → lanjutkan langkah yang benar → verifikasi hasil.
- **Contoh & latihan:** audit: (1) "Maka persamaannya tidak memiliki penyelesaian" (tentukan lingkup yang hilang); (2) "Akarnya adalah 1 dan dua akar lainnya" (sebutkan komponen kelengkapan yang belum terpasang); (3) "Faktorisasi final adalah (x − 2)(x² + 8)" (pastikan lingkup tertulis di depan simpulan); (4) "Karena derajat 4, ada 4 akar" (lengkapi lingkup dan pengulangannya); tulis satu paragraf penutup butir latihan sendiri yang memuat tiga komponen lengkap.
- **Batas & asumsi:** perbaikan hanya pada bahasa simpulan; angka hitungan tetap yang semula. Hanya latihan diagnosis, bukan penjelasan ulang aturan atau katalog kesalahan; gunakan prasyarat pada label Keterkaitan bila memerlukan pengingat.
- **Keterkaitan:** menutup buku; daftar periksa penutup → Bab 19.

</details>
</details>
<details>
<summary><strong>Bab 19: Batas materi, strategi akhir, dan daftar periksa penutup</strong></summary>

**Catatan:** Bab penutup bekerja dua arah: ke belakang merangkum seluruh perangkat buku — apa yang sudah dimiliki dan apa yang sengaja tidak dimasukkan — serta ke depan mempersiapkan kebiasaan kerja yang dibawa ke buku berikutnya: peta batas yang tegas, empat titik verifikasi yang tidak boleh dilepas, dan daftar periksa satu halaman untuk semua soal polinomial.

<details>
<summary><strong>A. Peta cakupan: apa yang menjadi urusan buku ini</strong></summary>

**Catatan:** Kekuatan sebuah buku juga terletak pada batas yang dijaga: buku ini mengurusi polinomial sebagai OBJEK — akar, faktorisasi, dan teorema yang mengaturnya — sementara topik-topik yang sering berdekatan didudukkan pada tempatnya lewat peta batas berikut ini, agar pembaca tahu persis ke mana harus pergi ketika soalnya melangkahi halaman.

**Brief:**
- **Tujuan:** Pembaca memetakan isi buku dan mengenali batas yang memisahkannya dari buku lain.
- **Poin bahasan:** isi buku: akar real/kompleks, faktorisasi, teorema faktor dan sisa, Vieta, teorema akar rasional, teorema dasar polinomial dan pasangan konjugat. Persamaan polinomial, sistem, persamaan dengan akar atau pecahan → Buku 03; fungsi dan grafik → Buku 06. Gelanggang dan hasil bagi abstrak → rumpun Gelanggang, Lapangan & Galois; algoritme faktorisasi lanjut → rumpun Terapan & Komputasi, sesuai judul buku yang relevan. Sisa x^N modulo pembagi polinomial tetap dapat dihitung di sini lewat identitas pembagian, tanpa mengajarkan gelanggang hasil bagi.
- **Definisi & notasi:** cakupan polinomial sebagai objek; persamaan sebagai tugas mencari nilai variabel; kongruensi polinomial hanya disebut sebagai arah teori lanjut.
- **Rumus & prosedur:** prosedur pemakaian peta: kenali tiga kata kunci soal (persamaan sistem, pangkat-n, atau objek polinomial) → bila objek polinomial → seluruh alat buku ini sah → bila tidak → rujuk buku sesuai peta.
- **Contoh & latihan:** faktorkan x⁴ − 10x² + 9 dengan alat buku ini; untuk x⁵⁰ dibagi x² − 1, gunakan x⁵⁰ − 1 = (x² − 1)(1 + x² + … + x⁴⁸), sehingga sisa 1. Bedakan perhitungan sisa konkret ini dari definisi gelanggang hasil bagi yang berada di rumpun Gelanggang, Lapangan & Galois.
- **Batas & asumsi:** peta lengkap rumpun ada pada Buku 01 Bab 19E; di sini hanya batas yang diperlukan oleh contoh konkret. Jangan memakai nomor buku lintas rumpun tanpa judul dan lokasi yang terverifikasi.
- **Keterkaitan:** penutup peta; Batas tiap bab sepanjang buku adalah versi rinci dari hal ini.

</details>

<details>
<summary><strong>B. Strategi akhir: memilih jalur dalam hitungan detik</strong></summary>

**Catatan:** Seluruh bab metode kini masuk ke satu keputusan tunggal — soal masuk, jalur dipilih — dan subbab ini menyusun ulang seluruh peta jalur menjadi tiga pertanyaan berurutan: apa yang ditanya (akar, faktorisasi, atau simpulan), apa yang diberi (daftar, koefisien, parameter, atau tanpa data), lalu jalur mana yang paling pendek dari keduanya; kecepatan memilih inilah beda pengerjaan level tinggi dengan level biasa.

**Brief:**
- **Tujuan:** Pembaca memilih jalur penyelesaian tuntas dalam hitungan detik berdasarkan struktur soal.
- **Poin bahasan:** tiga pertanyaan berurutan: (1) apa yang ditanya; (2) apa yang diberi; (3) alat mana dari Bab 9–17 yang bersinggungan langsung; peta ringkas: tanpa data → pola koefisien/daftar kandidat; daftar akar → bentuk kanonik; keterangan akar → sintetis/parameter; non-real → pasangan; pangkat-n → memang bukan urusan (peta A); PERINGATAN: Vieta hanya memberi jumlah dan hasil kali — dari keduanya TIDAK bisa langsung menuliskan daftar akar; kunci menutup: jalur dipilih dicatat di awal, bukan setelah macet; verifikasi empat titik (Bab 19C).
- **Definisi & notasi:** tiga pertanyaan pemilihan jalur; batas informasi Vieta.
- **Rumus & prosedur:** rumus: Vieta → Σrᵢ dan hasil-kali rᵢ saja; prosedur: baca → tiga pertanyaan → pilih jalur → catat → kerjakan → verifikasi.
- **Contoh & latihan:** pilih jalur (jangan kerjakan penuh): x³ − 6x² + 11x − 6 (lihat apa yang diberi); kubik dengan Σ akar 5 dan hasil kali −6 pimpinan 1 (apa yang bisa disimpulkan — dan batasnya apa); daftar akar 1, −1, i → polinomial nyata (dari mana mulainya); sisa pangkat besar x⁵⁰ bagi (x − 2) (jalur mana yang dipakai).
- **Batas & asumsi:** pemilihan jalur tidak menggantikan pengerjaan penuh; Vieta tidak mengungkap daftar akar per elemen.
- **Keterkaitan:** merangkum Bab 9–18 menjadi satu peta.
- **Kesalahan umum:** menganggap jumlah dan hasil-kali akar (Vieta) cukup untuk menuliskan daftar akar — dua angka itu membatasi himpunan solusi (misalnya untuk kubik masih menyisakan himpunan satu-parameter), dan daftar akar baru sah setelah ditemukan lewat kandidat, pembagian, atau data akar eksplisit.

</details>

<details>
<summary><strong>C. Empat titik verifikasi</strong></summary>

**Catatan:** Setiap jawaban polinomial — apa pun jalurnya — melewati empat pemeriksaan yang sama dan murah: derajat konsisten, koefisien pimpinan cocok, satu titik substitusi selaras, dan lingkup simpulan tertulis; empat titik ini menangkap hampir semua kesalahan yang terjadi pada tahap penulisan akhir tanpa harus mengulang kerja dari awal.

**Brief:**
- **Tujuan:** Pembaca menjalankan empat verifikasi wajib pada setiap jawaban akhir.
- **Poin bahasan:** titik 1 — derajat: jumlah pangkat faktor = derajat soal; titik 2 — pimpinan: hasil kali koefisien depan = pimpinan asli; titik 3 — substitusi: masukkan 0 (atau 1) ke jawaban dan ke soal, keduanya harus selaras; titik 4 — lingkup: simpulan menyebut real/ℂ/rasional sesuai jalur; urutan hafal: derajat-pimpinan-titik-lingkup (bisa disingkat DPT-L); menahan diri: empat titik tidak menggantikan pengerjaan benar — mereka menangkap kesalahan tulis; kebiasaan: catat tanda centang di tepi lembar.
- **Definisi & notasi:** empat titik verifikasi; singkatan DPT-L.
- **Rumus & prosedur:** rumus: Σ pangkat = n; ∏ pimpinan faktor = aₙ; P(t) jawaban = P(t) soal; prosedur: selesai menulis → jalankan DPT-L berurutan → perbaiki pada titik yang gagal.
- **Contoh & latihan:** jalankan DPT-L pada jawaban: (x − 1)²(x + 3) untuk soal derajat 3 pimpinan 2 (apa yang gagal — perbaiki); 3x³ + 6x² − 9x + 7 ditulis 3(x + 3)(x − 1)(x + 2) + 1 (titik uji t = 0 periksa); simpulan "tanpa akar" untuk x² + 4 = 0 (komponen keempat hilang — tulis ulang).
- **Batas & asumsi:** empat titik untuk jawaban AKHIR; pekerjaan tengah tetap diperiksa langkah demi langkah.
- **Keterkaitan:** mengaudit Bab 11, 16, 17, 18 dengan satu rangkaian.

</details>

<details>
<summary><strong>D. Daftar periksa penutup</strong></summary>

**Catatan:** Daftar periksa setinggi satu halaman disusun di sini: sepuluh baris yang merangkum disiplin seluruh buku — dari menata bentuk awal sampai menyebut lingkup simpulan — untuk dipakai saat ujian atau menyelesaikan latihan akhir, bukan untuk dihafal melainkan untuk DITINJAU sebelum lembar dianggap selesai.

**Brief:**
- **Tujuan:** Pembaca memakai daftar periksa 10 baris pada setiap penyelesaian tuntas.
- **Poin bahasan:** daftar: (1) bentuk awal ditata (baku/kanonik); (2) pintu masuk dipilih & dicatat; (3) tiap pembagian disusun rapi; (4) akar ganda diverifikasi pembagian ganda; (5) kuadrat sisa dicek D-nya; (6) lingkup nyata vs ℂ ditentukan dini; (7) kandidat/daftar dinyatakan habis sebelum simpulan tanpa-akar; (8) pangkat & multiplicitas ikut dihitung; (9) DPT-L dijalankan; (10) simpulan ditulis dengan tiga komponen; urutan pakai: sekali baca → centang berurutan → perbaiki yang gagal → angkat lembar.
- **Definisi & notasi:** daftar periksa 10 baris; simpulan tiga komponen (Bab 18F).
- **Rumus & prosedur:** prosedur: baca sepuluh baris → centang → kembalikan ke baris gagal → tutup.
- **Contoh & latihan:** pakai daftar pada: faktorisasi penuh x³ − 4x² + x + 6 (baris mana yang bekerja — mana yang terlewat); uji butir tanpa jawaban: x⁴ − 5x² + 4 dan x² − 4x + 5 (bandingkan baris yang dipakai kedua soal).
- **Batas & asumsi:** daftar disusun dari isi buku; tidak ada baris yang merujuk materi di luar.
- **Keterkaitan:** merangkum Bab 1–18 menjadi instrumen tunggal.

</details>

<details>
<summary><strong>E. Arsip latihan penutup dan pintu ke Buku 06</strong></summary>

**Catatan:** Buku ditutup dengan lima butir arsip berlapis — tiap butir sengaja membutuhkan dua atau lebih bab sekaligus — sebagai pengukur akhir kesiapan, lalu satu kalimat jembatan: polinomial yang tuntas difaktorkan dan diakarkan kini berubah peran menjadi FUNGSI yang nilai dan grafiknya menuntut buku berikutnya, membawa seluruh perangkat buku ini tanpa kehilangan apa pun.

**Brief:**
- **Tujuan:** Pembaca menuntaskan lima butir arsip lapis dan memahami kelanjutan alat buku ke Buku 06.
- **Poin bahasan:** lima butir, tiap butir menandai minimal dua bab sumbernya; rangkaian lapis biasa: kandidat → sintetis → ganda → sisa D → pasangan kompleks; kasus parameter + Vieta bersama; kasus "tentukan lingkup simpulan" tanpa perhitungan ulang; verifikasi DPT-L wajib di tiap butir; jembatan: dari P(x) sebagai ekspresi → y = P(x) sebagai pemetaan (Buku 06 menerima seluruh identitas, Vieta, dan teorema buku ini utuh); menutup dengan daftar periksa (Bab 19D) tetap di tangan.
- **Definisi & notasi:** arsip lapis; jembatan ke Buku 06.
- **Rumus & prosedur:** prosedur: kerjakan penuh → tandai bab sumber → DPT-L → cocokkan simpulan tiga komponen.
- **Contoh & latihan:** lima butir arsip: (1) faktorkan penuh di ℂ: x³ − 8x² + 25x − 26 (ada satu akar nyata — sisanya pasangan); (2) kubik nyata dengan akar 1 ± i√3 dan pimpinan 2 → tulis kanonik dan bentuk hasil kembangnya; (3) tentukan a dan b agar (x + 2)² menjadi faktor dari x⁴ + 2x³ + ax² + 8x + b (dua syarat, dua variabel); (4) tanpa menghitung penuh: dari P = 2(x − 3)(x² + 1)² — sebutkan jumlah seluruh akar di ℂ lalu jumlah akar NYATAnya saja; (5) audit: "Karena semua kandidat habis, persamaannya tidak punya penyelesaian" — tulis ulang tiga komponen lengkapnya.
- **Batas & asumsi:** seluruh butir memakai alat buku ini saja; kelanjutan grafik/fungsi → Buku 06.
- **Keterkaitan:** penutup buku; pintu langsung ke Buku 06 Fungsi Aljabar.

</details>
</details>
