# Fungsi Aljabar: Domain, Grafik, Komposisi, dan Invers

<details>
<summary><strong>Bab 1: Fungsi dan bahasa pemetaan</strong></summary>

**Catatan:** Buku berangkat dari definisi paling dasar: fungsi adalah aturan yang menugaskan SETIAP unsur domain tepat satu hasil — dan tiga himpunan (domain, kodomain, rentang) serta notasi f(x) dibangun rapi di sini, karena seluruh sisa buku (domain, grafik, komposisi, invers) hanya berbeda cara memeriksa satu kalimat itu.

<details>
<summary><strong>A. Dari relasi ke fungsi</strong></summary>

**Catatan:** Sebelum istilah fungsi, ada relasi: pasangan berpasangan tanpa aturan jumlah hasil; fungsi muncul ketika aturan itu diikat keras — tiap masukan diberi TEPAT SATU keluaran, tanpa tumpang tindih dan tanpa dibiarkan kosong; subbab membedakan dua kegagalan ini lewat tabel dan diagram panah.

**Brief:**
- **Tujuan:** Pembaca menilai sebuah relasi layak disebut fungsi atau tidak berdasarkan definisi.
- **Poin bahasan:** relasi vs fungsi: satu masukan boleh punya satu hasil — bukan dua, bukan nol; kriteria tabel: tidak ada kolom masukan dengan dua hasil berbeda; diagram panah: setiap anak panah domain berjumlah tepat satu; fungsi tanpa domain: aturan yang belum menyebut masukan mana sah (subbab B mengisinya); kasus masukan tanpa hasil: dinyatakan lewat domain (dihilangkan dari daftar, bukan ditulis kosong); dua kegagalan utama: kembar-hasil dan tanpa-hasil.
- **Definisi & notasi:** relasi; fungsi (aturan satu-hasil); diagram panah.
- **Rumus & prosedur:** rumus: f layak fungsi ⇔ tiap x ∈ domain dipetakan ke tepat satu y; prosedur: baca pasangan (x, y) → urutkan per x → pastikan tiap x berulang paling banyak sekali.
- **Contoh & latihan:** putuskan: tabel x = {1, 2, 3} dengan hasil {4, 5, 6}; diagram dengan anak panah 2 → 5 dan 2 → 7; aturan "pilih satu saudara dari setiap keluarga" (putuskan berdasarkan definisi yang mana).
- **Batas & asumsi:** aturan dinyatakan eksplisit; pemetaan antar himpunan real (lanjutan buku ini).
- **Keterkaitan:** pintu masuk; Bab 11–12 memakai sifat khusus fungsi satu-satu.

</details>

<details>
<summary><strong>B. Domain, kodomain, rentang</strong></summary>

**Catatan:** Tiga himpunan diberi nama terpisah dan tidak boleh ditukar: domain = siapa yang masuk, kodomain = ruang hasil yang dijanjikan aturan, rentang = himpunan hasil yang benar-benar tercapai — dan karena rentang inilah yang paling sering dihitung keliru, subbab melatih membedakannya lewat potongan gambar dan perhitungan.

**Brief:**
- **Tujuan:** Pembaca menyebutkan ketiga himpunan dengan tepat dan menentukan rentang dari sebuah fungsi.
- **Poin bahasan:** domain (D) vs kodomain (K) vs rentang (R): R ⊆ K; kesalahan menyebut kodomain sebagai rentang padahal sebagian nilai tidak pernah tercapai; menemukan rentang: daftar hasil semua x (fungsi terhingga), atau amati nilai yang mungkin dicapai aturan (fungsi real luas); kasus rentang ≠ kodomain: f(x) = x² dengan K = seluruh real → R = bilangan ≥ 0; rentang pada diagram panah: himpunan ujung anak panah yang kena; menulis ketiganya dalam notasi himpunan.
- **Definisi & notasi:** domain; kodomain; rentang; f: A → B.
- **Rumus & prosedur:** rumus: R = { f(x) : x ∈ D }; prosedur: tentukan D → substitusi seluruh x → kumpulkan hasil unik → bandingkan dengan K.
- **Contoh & latihan:** tentukan ketiganya: f(x) = 2x + 1 dengan D = {0, 1, 2}; f(x) = x² dengan D = seluruh real dan K = seluruh real; pada gambar anak panah {a→3, b→3, c→5}: sebutkan rentang (3, 5 — bukan {3, 5, 5}).
- **Batas & asumsi:** real; kodomain dinyatakan dalam soal atau disebut "seluruh real" bila tidak ada.
- **Keterkaitan:** rentang kembali muncul sebagai domain invers (Bab 11).

</details>

<details>
<summary><strong>C. Notasi f(x): membaca dan mengevaluasi</strong></summary>

**Catatan:** Notasi f(x) hanya berarti "hasil dari f pada x" — bukan perkalian f kali x — dan kelihaian membacanya menentukan seluruh pengerjaan buku: substitusi yang rapi, pemisahan nilai tetap, serta kebiasaan menulis daerah definisi setiap kali bentuk akar atau pecahan muncul.

**Brief:**
- **Tujuan:** Pembaca membaca notasi f(x) dan mengevaluasi fungsi pada nilai tertentu dengan langkah yang benar.
- **Poin bahasan:** membaca: f(x) = x² − 3x berarti aturan "kuadratkan lalu kurangi tiga kali"; substitusi: f(2) = 4 − 6 = −2 (tulis kurung saat substitusi negatif: f(−a)); membedakan f(a) (sebuah bilangan) dari f(x) (sebuah ekspresi); kasus dua-argumen ringan: g(x, y) hanya sebagai notasi tambahan — buku ini fokus satu-argumen; kebiasaan: domain menyertai setiap deklarasi fungsi; kasus fungsi konstanta: f(x) = 5 — hasil tak tergantung masukan.
- **Definisi & notasi:** f(x); nilai fungsi; fungsi konstanta.
- **Rumus & prosedur:** rumus: f(c): ganti seluruh x dengan c → sederhanakan; prosedur: substitusi berkurung → hitung berurutan → simpulkan bilangan.
- **Contoh & latihan:** hitung: f(x) = 3x² − 2x dengan f(1), f(−1), f(a); dari f(x) = (x + 4)/(x − 2): tentukan f(0) dan nilai terlarang mana yang ditolak; bila f(x) = c selalu bernilai 7, tulis f(2026).
- **Batas & asumsi:** c harus berada di domain; bila tidak, hasil tidak didefinisikan.
- **Keterkaitan:** evaluasi dipakai terus di Bab 3–16.

</details>

<details>
<summary><strong>D. Fungsi dalam empat wujud</strong></summary>

**Catatan:** Sebuah fungsi boleh tampil dalam empat pakaian — aturan eksplisit, tabel, grafik, dan kalimat — dan tugas pertama sering kali menerjemahkan antar-pakaian itu: membaca nilai dari tabel, menarik aturan dari tabel polinomial sederhana, dan mengambil pasangan titik dari grafik.

**Brief:**
- **Tujuan:** Pembaca menerjemahkan fungsi antar-empat wujud pameran.
- **Poin bahasan:** wujud: aturan (f(x) = …), tabel (daftar pasangan), grafik (kumpulan titik/kurva), deskripsi ("nilai dua kali umur"); tabel → aturan: pola selisih tetap (linier), selisih berubah tetap (kuadrat) — pengantar ringan; grafik → nilai: cari x di sumbu datar → baca y; aturan → tabel: substitusi beberapa titik; konsistensi wujud: satu fungsi, empat gambar berbeda; kebiasaan: tandai titik penting (potong sumbu) saat menerjemahkan.
- **Definisi & notasi:** wujud pameran fungsi; tabel nilai.
- **Rumus & prosedur:** prosedur: kenali wujud sumber → baca pasangan (x, y) → bentuk ulang di wujud tujuan → cek dua titik silang.
- **Contoh & latihan:** tabel x = 0,1,2,3 → nilai 2,4,6,8: tulis aturannya; f(x) = x² − 1: buat tabel 4 titik; dari grafik yang melalui (1, 3) dan (−1, 3): sebutkan dua pasangan yang sah.
- **Batas & asumsi:** tabel terhingga hanya mewakili fungsi pada titik-titiknya (bukan bukti aturan utuh).
- **Keterkaitan:** wujud grafik dibangun Bab 3; wujud aturan dipakai komposisi Bab 9.

</details>

<details>
<summary><strong>E. Kapan dua fungsi disebut sama</strong></summary>

**Catatan:** Dua fungsi baru "sama" bila dua syarat terpenuhi sekaligus: domainnya sama dan aturannya menghasilkan nilai identik pada tiap titik domain itu — tanpa syarat pertama, ekspresi yang tampak serupa justru menipu, dan subbab memasang kaidah ini sebagai dasar kesetaraan fungsi di seluruh buku.

**Brief:**
- **Tujuan:** Pembaca menilai kesetaraan dua fungsi dan menemukan kasus yang tampak sama tetapi tidak.
- **Poin bahasan:** syarat kesetaraan: domain sama + nilai sama di tiap titik; kasus jebakan: f(x) = x vs g(x) = x²/x dengan domain berbeda — ekspersi menyusut, domain tidak otomatis sama; perbandingan dua aturan: substitusi titik uji (0, 1, −1) untuk menemukan perbedaan; kesetaraan identik: kembangkan kedua sisi (kaidah koefisien — Bab 14 memakainya); kesetaraan hanya pada himpunan tertentu (sebutkan lingkupnya); kebiasaan: sertakan domain saat mendeklarasikan fungsi sama.
- **Definisi & notasi:** kesetaraan fungsi; identitas pada domain.
- **Rumus & prosedur:** rumus: f = g ⇔ D_f = D_g dan f(x) = g(x) ∀x ∈ D; prosedur: cocokkan domain dulu → cocokkan aturan (kembangkan/ uji titik) → simpulkan.
- **Contoh & latihan:** putuskan: f(x) = x + 2 dan g(x) = (x² − 4)/(x − 2) (domain masing-masing); f(x) = |x| dan g(x) = √(x²) (seluruh real — cocokkan langkah); buktikan f(x) = (x + 1)² dan g(x) = x² + 2x + 1 sama pada seluruh real.
- **Batas & asumsi:** kesetaraan tanpa domain dinyatakan lengkap hanya bila keduanya default real.
- **Keterkaitan:** dasar Bab 14 (parameter kesetaraan) dan Bab 6B (penyederhanaan berbahaya).

</details>

<details>
<summary><strong>F. Latihan dasar fungsi</strong></summary>

**Catatan:** Bab ditutup dengan enam butir campuran yang seluruhnya berpusat pada definisi: menilai relasi, memisahkan domain-kodomain-rentang, mengevaluasi notasi, menerjemahkan wujud, dan menimbang kesetaraan — rangkaian pemanasan yang menentukan apakah pembaca layak berjalan ke Bab 2.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir dasar fungsi dengan definisi sebagai satu-satunya rujukan.
- **Poin bahasan:** rangkaian per butir: kenali yang ditanya (fungsi-atau-tidak, ketiga himpunan, nilai, wujud, atau kesetaraan) → pakai definisi terkait → tulis jawaban lengkap; kesalahan paling lazim: tertukar domain-rentang dan menulis rentang dengan unsur berulang; verifikasi: substitusi balik pada butir evaluasi; menulis domain pada setiap kesimpulan fungsi.
- **Definisi & notasi:** seluruh perangkat Bab 1; kriteria selesai: setiap jawaban punya dasar definisi yang disebut.
- **Rumus & prosedur:** prosedur: baca soal → petakan ke A–E → eksekusi → cek kembali tiga himpunan.
- **Contoh & latihan:** enam butir: (1) tentukan apakah aturan "pilih pasangan terbesar dari setiap baris" pada tabel layak fungsi; (2) f(x) = 5 − x dengan D = {−1, 0, 1}: tulis ketiga himpunan (K = seluruh real); (3) hitung f(f(1)) untuk f(x) = 2x + 1 (komposisi kecil — jalankan berurutan); (4) tulis tabel 4 titik dari g(x) = x² + x; (5) f(x) = x² dan g(x) = |x|·|x| — sama atau tidak, alaskan; (6) dari gambar anak panah dengan tiga masukan dua hasil, tulis satu fungsi yang memakai himpunan masukan itu.
- **Batas & asumsi:** butir (3) hanya substitusi bertahap (pembahasan resmi Bab 9).
- **Keterkaitan:** mematangkan alat Bab 1 menuju domain sungguhan (Bab 2).

</details>
</details>

<details>
<summary><strong>Bab 2: Domain dan rentang fungsi aljabar</strong></summary>

**Catatan:** Judul buku dimulai di sini: domain adalah himpunan masukan yang membuat aturan bermakna di atas bilangan real, dan hanya ada dua sumber pembatasan aljabar yang sah — penyebut yang tidak boleh nol dan akar genap yang tidak boleh negatif — sisanya hanyalah irisan dari keduanya; rentang, setara nyatanya, dihitung dari aturan yang sama.

<details>
<summary><strong>A. Domain alami vs domain yang diberikan</strong></summary>

**Catatan:** Setiap fungsi punya dua jenis domain: domain alami (semua real yang membuat aturan bermakna) dan domain yang sengaja diberikan penyusun soal (sebagian, kadang berupa daftar) — keduanya harus dibedakan sebelum menghitung, karena jawaban "semua real" sekaligus menjadi hipotesis yang harus diuji terhadap dua sumber pembatasan.

**Brief:**
- **Tujuan:** Pembaca menentukan domain alami dan membedakannya dari domain yang diberikan.
- **Poin bahasan:** domain alami: baku seluruh real kecuali yang membuat aturan bermakna; fungsi polinomial: alami seluruh real (tanpa pembatasan); fungsi pecahan: alami = real − akar penyebut; fungsi akar genap: alami = nilai yang radikandnya ≥ 0; domain diberikan: bila soal menulis "untuk x ≥ 0", itu MENANG atas hitungan alami (irisan, bukan ganti); kebiasaan: menyebut domain pada setiap deklarasi; kasus daftar diskrit: domain eksplisit tanpa aturan real.
- **Definisi & notasi:** domain alami (implicit); domain eksplisit diberikan.
- **Rumus & prosedur:** rumus: D = { x ∈ ℝ : aturan bermakna } (alami) atau D = D_baku ∩ D_diberikan; prosedur: identifikasi jenis aturan → daftar pembatas → sebutkan himpunan.
- **Contoh & latihan:** tentukan domain alami: f(x) = x³ − 4x; g(x) = 1/(x − 3); h(x) = √(x − 5); bila soal menulis k(x) = x² dengan "untuk x ≤ 1", sebutkan domainnya (bedakan dari alami).
- **Batas & asumsi:** lingkup real; istilah "fungsi aljabar" buku ini = polinomial, pecahan, akar, dan gabungannya.
- **Keterkaitan:** aturan pendukung detail → Bab 2B–C.

</details>

<details>
<summary><strong>B. Penyebut yang dilarang nol</strong></summary>

**Catatan:** Aturan pertama dan paling sering terpakai: pecahan hanya bermakna bila penyebutnya tidak nol — jadi domain diperoleh dengan MENYEBUT seluruh akar penyebut, lalu mengeluarkannya dari bilangan real; sifat ini juga yang membuat tiga fungsi berikut serupa di layar tetapi berbeda domain.

**Brief:**
- **Tujuan:** Pembaca menentukan domain fungsi pecahan dengan mengecualikan akar penyebut.
- **Poin bahasan:** aturan: p(x)/q(x) dengan p, q polinomial → D = real − { akar q }; menyelesaikan q(x) = 0 (pemakaian Bab 5 Buku 03); kasus q tanpa akar nyata → D = seluruh real (contoh: x² + 1); kasus penyebut konstanta → tanpa pembatasan; PEKERJAAN EKSTRA: jangan menyederhanakan pecahan sebelum menulis domain — penyederhanaan menyembunyikan titik terlarang; menulis himpunan dengan tanda sisipan { }.
- **Definisi & notasi:** akar penyebut; himpunan dikeluarkan (setminus).
- **Rumus & prosedur:** rumus: D = ℝ \ {x : q(x) = 0}; prosedur: tulis q(x) → cari seluruh akarnya → D = real kecuali akar-akar itu.
- **Contoh & latihan:** tentukan domain: 1/(x + 4); (2x − 1)/(x² − 9); 1/(x² + 5) (penyebutnya punya akar nyata atau tidak — tentukan); tulis domain f(x) = 1/x pada notasi interval lalu pada himpunan.
- **Batas & asumsi:** real; penyebut nol selalu mengeluarkan titik (bukan membuat fungsi terdefinisi nol di sana).
- **Keterkaitan:** irisan dengan pembatas akar → Bab 2C.
- **Kesalahan umum:** menyederhanakan (x² − 1)/(x − 1) menjadi x + 1 lalu menyimpulkan domain seluruh real — penyederhanaan tidak menghapus titik terlarang x = 1; domain yang benar tetap real kecuali 1, dan fungsi memakai nilai bukan di situ.

</details>

<details>
<summary><strong>C. Akar genap dan radikand non-negatif</strong></summary>

**Catatan:** Aturan kedua: akar kuadrat (dan akar berindeks genap) hanya bernilai real bila isinya tidak negatif — jadi domain diperoleh dengan menyelesaikan ketidaksamaan radikand ≥ 0, persis keterampilan yang sudah dibangun di Buku 04; ketika aturan memuat dua syarat sekaligus, jawabannya adalah IRISAN, bukan gabungan.

**Brief:**
- **Tujuan:** Pembaca menentukan domain fungsi akar dan menggabungkan beberapa pembatasan.
- **Poin bahasan:** aturan: √u terdefinisi ⇔ u ≥ 0 (indeks ganjil: tanpa pembatasan signifikan); menyelesaikan ketidaksamaan satu variabel (Buku 04); gabungan: √u / (v) → irisankan {u ≥ 0} ∩ {v ≠ 0} — LIHAT INTERSEKSI; kesalahan umum: menjumlahkan kedua syarat sebagai keadaan terpisah tanpa memotong; kasus lebih dari satu akar: tiap akar menyumbang syaratnya sendiri; domain akar kuadrat negatif di luar real → keluar himpunan; menulis hasil akhir dalam satu kalimat himpunan.
- **Definisi & notasi:** radikand; indeks genap; irisan pembatas.
- **Rumus & prosedur:** rumus: D = ℝ ∩ {f(x) ≥ 0} ∩ {g(x) ≠ 0}; prosedur: daftar syarat → selesaikan satu per satu → iris → tulis himpunan.
- **Contoh & latihan:** tentukan domain: √(3x + 6); √(x − 1)/(x − 4); 1/√(x + 2) (dua syarat — irisannya); √(x² + 1) (isinya selalu ≥ 0 — domainnya alami).
- **Batas & asumsi:** real; akar indeks ganjil terdefinisi pada semua real (cukup disebut, tidak dipakai berulang).
- **Keterkaitan:** memakai ketidaksamaan Buku 04 sebagai alat.

</details>

<details>
<summary><strong>D. Domain bentuk gabungan</strong></summary>

**Catatan:** Bentuk nyata sering memadukan pecahan, akar, dan kuadrat dalam satu ekspresi — dan disiplinnya tetap sama: daftar SEMUA sumber pembatas, selesaikan tiap syarat, lalu ambil titik yang lulus semuanya; subbab melatih ketelitian menghitung irisan yang tumpang tindih tanpa salah menambah atau mengurangi.

**Brief:**
- **Tujuan:** Pembaca menentukan domain ekspresi gabungan multi-pembatas.
- **Poin bahasan:** prosedur tiga langkah: identifikasi semua bentuk bermasalah → daftar syarat masing-masing → iriskan; kasus akar di penyebut: syarat radikand > 0 (tidak pernah nol — penyebut juga menolak 0); irisan yang menyusut sampai satu titik atau habis (kotak-kotak antar titik); kasus irisan habis: domain kosong — dinyatakan sebagai ∅, bukan "salah"; mengecek dua nilai contoh (satu lulus, satu gagal) setiap kali; jangan menuliskan syarat sebagian sebagai jawaban.
- **Definisi & notasi:** ekspresi gabungan; irisan multi-syarat; himpunan kosong.
- **Rumus & prosedur:** rumus: D = ∩_i D_i; prosedur: syarat 1 → syarat 2 → … → plot singkat di garis bilangan → iris → simpulkan.
- **Contoh & latihan:** tentukan domain: (√x)/(x − 4); √((x − 1)/(x + 2)) (syarat pecahan ≥ 0 — pakai sign chart Buku 04); 1/(x² + 1) + √(x − 1); putuskan apakah himpunan {1, 4} memenuhi seluruh syarat pada butir pertama (uji cepat).
- **Batas & asumsi:** seluruh syarat real; ∅ sah sebagai jawaban.
- **Keterkaitan:** merangkum B2A–C; domain hasil komposisi → Bab 9C.

</details>

<details>
<summary><strong>E. Menemukan rentang</strong></summary>

**Catatan:** Bila domain menjawab "masukan mana", rentang menjawab "keluaran mana yang benar-benar tercapai" — dan cara menghitungnya bergantung wujud: dari tabel tinggal mengumpulkan hasil, dari aturan perlu melihat nilai-nilai mana yang mungkin, sementara dari grafik rentang dibaca pada sumbu tegak; subbab menanam kebiasaan memeriksa rentang terhadap kodomain.

**Brief:**
- **Tujuan:** Pembaca menentukan rentang fungsi dari tabel, aturan, dan grafik.
- **Poin bahasan:** dari tabel: kumpulkan hasil unik; dari aturan: amati rentang nilai aturan pada domain (polinomial tertentu — cakupan pangkat; pecahan — hindari nilai penyebut nol; kuadrat — ≥ titik terendah via bentuk kanonik); kasus rentang ≠ kodomain selalu ada bila f: real → real; dari grafik: baca ekstrem vertikal kurva (nilai paling bawah/atas yang tersentuh); menulis rentang dengan himpunan atau interval; kesalahan: menyalin kodomain sebagai rentang tanpa memeriksa tercapai atau tidak.
- **Definisi & notasi:** rentang (image); pemeriksaan tercapai.
- **Rumus & prosedur:** rumus: R = {y : ∃x ∈ D, f(x) = y}; prosedur: tentukan D → cari batas nilai aturan → cocokkan dengan K → tulis R.
- **Contoh & latihan:** tentukan rentang: f(x) = x² (K = real); f(x) = x² (D = {x : x ≥ 0}); f(x) = 1/x pada seluruh real kecuali 0 (nilai apa yang tidak pernah muncul); tabel 5 titik → sebutkan rentangnya.
- **Batas & asumsi:** tanpa turunan — penentuan batas nilai memakai bentuk kanonik/sifat aljabar (Buku 04), bukan analisis turunan.
- **Keterkaitan:** rentang = domain invers (Bab 11–12).

</details>

<details>
<summary><strong>F. Domain dan rentang dari grafik</strong></summary>

**Catatan:** Ketika aturan tertulis dalam bentuk gambar, pembacaan dibalik: domain terbaca dari sebaran horizontal kurva (rentang-nilai x yang tersentuh) dan rentang dari sebaran vertikalnya — subbab menegaskan tiga konvensi baku: garis mulus menyambung (semua titik di antaranya ikut), titik terbuka berarti batas tidak termasuk, dan titik terpisah berarti hanya titik itulah yang sah.

**Brief:**
- **Tujuan:** Pembaca menurunkan domain dan rentang sebuah fungsi hanya dari gambarnya.
- **Poin bahasan:** domain = proyeksi horizontal (kiri-kanan); rentang = proyeksi vertikal (bawah-atas); konvensi: kurva kontinu menyambung semua x di rentangnya; titik terbuka (lingkaran kosong) = tidak termasuk; titik terisi = termasuk; titik terpisah pada x tertentu = fungsi hanya didefinisikan di situ; perhatikan fungsi tetap: tiap garis tegak memotong grafik tepat satu kali (uji fungsi dari gambar); menulis dalam notasi himpunan atau interval; perangkap: membaca sumbu tegak sebagai domain.
- **Definisi & notasi:** pembacaan grafik; titik terbuka/tertutup; uji garis tegak.
- **Rumus & prosedur:** prosedur: ikuti kurva dari kiri ke kanan → catat rentang x (domain) → ikuti dari bawah ke atas → catat rentang y (rentang) → tandai terbuka/tertutup.
- **Contoh & latihan:** dari gambar (deskripsi): garis dari titik terbuka (−1, 2) menyambung ke kanan tanpa batas → tulis domain dan rentangnya; grafik terpisah: dua titik (0, 1) dan (2, 3) → apakah ini fungsi (uji tegak) dan berapa domainnya; kurva parabola terbuka atas dengan dasar di (1, −4) → tulis rentangnya.
- **Batas & asumsi:** gambar disediakan/deskripsikan dalam soal; tanpa turunan — hanya membaca apa yang tersurat.
- **Keterkaitan:** menggabungkan Bab 1D dan Bab 2E; grafik mendetail → Bab 3–6.

</details>

<details>
<summary><strong>G. Latihan domain dan rentang</strong></summary>

**Catatan:** Bab ditutup dengan enam butir berjenjang — dari satu pembatas sampai tiga pembatas sekaligus plus pembacaan grafik — semuanya dengan format jawaban yang sama: daftar syarat, irisan, lalu simpulan himpunan domain dan rentang secara terpisah.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir domain-rentang campuran dengan format jawaban seragam.
- **Poin bahasan:** rangkaian: kenali bentuk (pecahan/akar/gabung) → daftar syarat → iris → D; lalu rentang dengan jalur yang sesuai wujud (tabel/aturan/grafik); cek cepat dua titik pada tiap jawaban (satu sah, satu tertolak); kesalahan lazim: mencampur D dan R dalam satu himpunan; menulis ∅ bila irisan habis; verifikasi: rentang ⊆ kodomain.
- **Definisi & notasi:** seluruh perangkat Bab 2; kriteria selesai: syarat lengkap + iris benar + D dan R terpisah.
- **Rumus & prosedur:** prosedur per butir: syarat → iris → D → R → uji titik.
- **Contoh & latihan:** enam butir: (1) f(x) = √(5 − x); (2) f(x) = x/(x² − 4x); (3) f(x) = √(x + 3)/(x − 1) (dua syarat); (4) f(x) = 1/(x² + 4x + 4) (penyebut berakar ganda — keluarkan berapa titik); (5) dari aturan f(x) = −x² + 4x: tulis D alami lalu R lewat bentuk kanonik; (6) baca D dan R dari garis lurus yang dimulai dari titik terbuka (−2, 0) dan berakhir di titik tertutup (5, 9).
- **Batas & asumsi:** seluruh real sebagai default; interval boleh dipakai bila buku memperkenankannya di sini sebagai penulisan himpunan.
- **Keterkaitan:** menutup pembatasan; Bab 3 membangun grafik pertama.

</details>
</details>
