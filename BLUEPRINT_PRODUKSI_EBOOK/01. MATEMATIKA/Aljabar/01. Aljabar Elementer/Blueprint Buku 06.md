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
<details>
<summary><strong>Bab 3: Grafik fungsi: membaca dan menggambar</strong></summary>

**Catatan:** Grafik adalah potret seluruh pasangan (x, f(x)) — dan bab ini memasang dua kebiasaan dasar yang dipakai sepanjang buku: menarik gambar dari aturan dengan daftar titik yang dirancang, serta membaca kembali informasi (nilai, domain, kecocokan fungsi) dari gambar tanpa salah menafsirkan arah sumbu.

<details>
<summary><strong>A. Dari aturan ke titik, dari titik ke kurva</strong></summary>

**Catatan:** Menggambar grafik dimulai dari tabel titik: pilih beberapa masukan yang mewakili (nol, angka positif-negatif, akar aturan), hitung hasilnya, tandai pasangannya, lalu sambung hanya bila aturannya menyambung — dan langkah "kapan disambung, kapan dibiarkan terpisah" adalah inti disiplin subbab ini.

**Brief:**
- **Tujuan:** Pembaca menggambar grafik fungsi aljabar dari aturan dengan memilih titik yang mewakili.
- **Poin bahasan:** rencana titik: selalu sertakan x = 0 dan akar aturan (bila ada), lalu pasangan simetris ±1, ±2; menandai di bidang kartesius (sumbu datar x, sumbu tegak y); menyambung: fungsi polinomial/pecahan di domainnya = garis/lengkung menyambung; fungsi berdefinisi terbatas = titik terpisah saja; verifikasi cepat: dua titik wajib cocok dengan aturan; skala sumbu dibuat sama agar bentuk tidak menyesatkan; kebiasaan menulis titik di dekat titik yang ditandai.
- **Definisi & notasi:** tabel nilai; bidang kartesius; kurva menyambung.
- **Rumus & prosedur:** prosedur: pilih 4–6 titik → hitung → plot → sambung sesuai sifat aturan → verifikasi 2 titik.
- **Contoh & latihan:** gambar f(x) = 2x − 1 (cukup dua titik — titik mana); gambar f(x) = x² − 4 (sertakan akarnya); gambar f(x) = 3 pada −1 ≤ x ≤ 1 (di luar rentang itu tidak ada gambar — catat alasannya).
- **Batas & asumsi:** tanpa turunan — bentuk gambar dari titik dan sifat aturan; skala disederhanakan.
- **Keterkaitan:** memakai evaluasi Bab 1C.

</details>

<details>
<summary><strong>B. Garis tegak: memisahkan fungsi dari non-fungsi</strong></summary>

**Catatan:** Pada gambar, sifat "fungsi" diperiksa sekali lihat: satu garis tegak boleh memotong kurva sekali saja — bila ada tegak yang memotong dua kali, gambar itu merepresentasikan relasi, bukan fungsi; subbab melatih uji ini pada gambar lengkung maupun gambar titik-titik.

**Brief:**
- **Tujuan:** Pembaca menilai sebuah grafik mewakili fungsi atau tidak memakai uji garis tegak.
- **Poin bahasan:** uji garis tegak: tiap x pada domain punya tepat satu potongan; tiga kegagalan: tegak memotong dua (kembar hasil), tegak tidak kena (tanpa hasil pada x itu), dan titik vertikal (satu x, banyak y); pada gambar titik: bila dua titik sejajar datar (x sama) → bukan fungsi; hubungan balik: semua grafik fungsi-versi-buku berstatus lulus uji ini; uji dipakai ulang pada Bab 11 (satu-satu = tegak lebih ketat); menuliskan alasan uji secara eksplisit pada jawaban.
- **Definisi & notasi:** uji garis tegak (vertical line test).
- **Rumus & prosedur:** rumus: grafik = fungsi ⇔ tiap garis tegak pada domain memotong tepat satu kali; prosedur: bayangkan tegak bergerak kiri-kanan → catat temuan (dua/tidak kena) → simpulkan.
- **Contoh & latihan:** putuskan: lingkaran x² + y² = 4 (dua hasil pada x = 0); parabola terbuka kanan x = y² (dua hasil pada y = 1); himpunan tiga titik {(1, 2), (2, 3), (3, 4)} — layak fungsi; dua grafik yang sama-sama lengkung tetapi satu lulus satu tidak — jelaskan bedanya.
- **Batas & asumsi:** domain dibaca dari gambar (bagian yang benar-benar ada), bukan dari seluruh sumbu.
- **Keterkaitan:** menyambung Bab 1A; persiapan syarat invers Bab 11.

</details>

<details>
<summary><strong>C. Membaca nilai: f(a) = b dan titik (a, b)</strong></summary>

**Catatan:** Hubungan aturan, nilai, dan titik ditulis dalam satu bahasa tunggal: f(a) = b berarti titik (a, b) ADA di grafik, dan sebaliknya — karena kesalahan paling mahal pada soal grafik adalah menukar urutan pasangan ini, subbab melatih membaca dua arah dengan disiplin "yang di dalam kurung selalu x".

**Brief:**
- **Tujuan:** Pembaca mengonversi antara f(a) = b, titik (a, b), dan gambarnya tanpa menukar posisi.
- **Poin bahasan:** tiga wujud satu fakta: aturan f(a) = b ↔ titik (a, b) ↔ ada di grafik; membaca f(3) dari gambar: cari 3 di sumbu datar → baca tegaknya; mencari x dengan f(x) = 5: cari 5 di sumbu tegak → baca datarnya (boleh lebih dari satu); PERINGATAN arah: f(2) = 5 → titik (2, 5), bukan (5, 2); grafik memotong sumbu-y tepat di f(0); memakai titik untuk memeriksa kecocokan aturan (substitusi); menutup jawaban dengan kalimat nilai atau pasangan yang ditanya.
- **Definisi & notasi:** korespondensi aturan–nilai–titik; pembacaan dua arah.
- **Rumus & prosedur:** rumus: (a, b) di grafik ⇔ f(a) = b; prosedur: identifikasi yang dicari (x atau y) → cari di sumbu yang tepat → baca pasangannya → tulis dalam wujud yang ditanya.
- **Contoh & latihan:** dari grafik f: baca f(1); cari semua x dengan f(x) = 0; tentukan titik yang dijamin ada bila diketahui f(−2) = 4; dari titik (0, 7) pada grafik g: sebutkan nilai g(0) tanpa perhitungan lain.
- **Batas & asumsi:** grafik akurat dibaca dari yang tersurat (tanpa menebak nilai di antara titik bila bukan kurva menyambung).
- **Keterkaitan:** korespondensi ini dipakai komposisi Bab 9 dan invers Bab 11.

</details>

<details>
<summary><strong>D. Potong sumbu dan titik kunci</strong></summary>

**Catatan:** Tiga titik yang selalu dicari pada setiap grafik: potong sumbu-y (selalu ada, di x = 0), potong sumbu-x (bisa nol, satu, atau banyak — yaitu akar), dan titik awal/akhir daerah bila fungsi berdefinisi terbatas; ketiganya menghubungkan grafik langsung ke persamaan yang sudah dikuasai.

**Brief:**
- **Tujuan:** Pembaca menemukan dan memakai titik potong sumbu sebagai jembatan grafik–persamaan.
- **Poin bahasan:** potong y: substitusi x = 0 (lewat satu); potong x: selesaikan f(x) = 0 — kembali ke Bab 5 Buku 03 (persamaan), bukan menebak dari gambar; hubungan: akar = titik potong x; kuadrat: nol, satu (D = 0), atau dua titik potong (D > 0) dan D < 0 tanpa potong; fungsi pecahan: potong x dari pembilang (penyebut tidak menghasilkan potong, ia menjauh); potong asimptot → Bab 6; daerah terbatas: tandai ujung terbuka/tertutup; verifikasi silang: nilai potong-y dibaca dari gambar harus sama dengan f(0) hitungan.
- **Definisi & notasi:** titik potong sumbu; akar sebagai potong-x.
- **Rumus & prosedur:** rumus: potong-y = f(0); potong-x: f(x) = 0; prosedur: hitung f(0) → selesaikan f(x) = 0 → tandai kedua titik pada gambar.
- **Contoh & latihan:** temukan potong kedua sumbu: f(x) = 3x − 12; f(x) = x² − 5x + 6 (dua akar — cocokkan dengan faktorisasi); f(x) = 1/(x − 2) (potong-y: berapa; potong-x: ada atau tidak — putuskan); nyatakan mengapa f(x) = x² + 1 tidak punya potong sumbu-x (bandingkan hitungan dengan gambar).
- **Batas & asumsi:** penyelesaian f(x) = 0 memakai alat Buku 03–05 yang relevan.
- **Keterkaitan:** menyambung ke Buku 05 sebagai fungsi; asimptot → Bab 6.

</details>

<details>
<summary><strong>E. Latihan menggambar dan membaca</strong></summary>

**Catatan:** Bab ditutup dengan enam butir dua-arah — menggambar dari aturan lalu membaca balik, dan menilai gambar yang diberikan — dengan format kerja tetap: tabel titik, tanda terbuka/tertutup, uji tegak, serta pemeriksaan dua titik pada tiap hasil.

**Brief:**
- **Tujuan:** Pembaca bergantian menggambar dan membaca grafik pada enam butir campuran.
- **Poin bahasan:** rangkaian menggambar: rencana titik → plot → sambung/biar terpisah → tandai potong sumbu → verifikasi; rangkaian membaca: uji fungsi → domain/rentang → nilai tertentu → titik potong; kasus daerah terbatas (ujung terbuka); kasus grafik non-fungsi (uji tegak gagal); konsistensi aturan vs gambar: bila benturan, gambar diperiksa ulang terhadap dua titik; menulis temuan dalam kalimat lengkap.
- **Definisi & notasi:** seluruh perangkat Bab 3; kriteria selesai: gambar terverifikasi 2 titik / bacaan lengkap empat komponen.
- **Rumus & prosedur:** prosedur: kenali arah soal → jalankan rencana → verifikasi.
- **Contoh & latihan:** enam butir: (1) gambar f(x) = −x² + 4 (sertakan akar dan potong y); (2) gambar f(x) = x untuk −1 ≤ x < 2; (3) dari gambar lingkaran: sebutkan dua alasan ia bukan fungsi; (4) baca dari grafik: f(0), semua x dengan f(x) = 3, domain, rentang; (5) nilai titik (−1, 4) ada di grafik g — apa artinya g(−1); (6) gambar fungsi yang domainnya {−1, 0, 1} dengan hasil {2, 2, 5} (grafiknya berapa titik).
- **Batas & asumsi:** gambar yang diberikan digambar/deskripsikan dalam soal; tanpa analisis turunan.
- **Keterkaitan:** bekal grafik bentuk dasar (Bab 4) dan transformasi (Bab 5).

</details>
</details>

<details>
<summary><strong>Bab 4: Fungsi linier dan kuadrat</strong></summary>

**Catatan:** Dua keluarga paling sering muncul — garis lurus dan parabola — diberi perlakuan penuh di sini: membaca aturan dari bentuknya, menemukan aturan dari titik, sampai membaca puncak, sumbu simetri, dan jumlah titik potong langsung dari koefisien; seluruhnya dengan aljabar murni, tanpa analisis turunan.

<details>
<summary><strong>A. Garis: kemiringan dan intersep</strong></summary>

**Catatan:** Bentuk f(x) = mx + c menyimpan dua informasi grafis langsung: c adalah titik potong sumbu-y dan m adalah laju perubahan — naik bila m positif, turun bila m negatif, makin curam makin besar |m| — sehingga aturan dan gambar bisa saling diprediksi tanpa menghitung titik banyak-banyak.

**Brief:**
- **Tujuan:** Pembaca membaca kemiringan dan intersep dari aturan linier serta membalikkannya.
- **Poin bahasan:** bentuk kemiringan-intersep: m = kemiringan, c = potong-y; tanda m: positif → menaik kiri-kanan, negatif → menurun; |m|: 1 = sudut 45° (skala seragam), 2 = dua kali curam; m = 0 → garis datar (fungsi konstanta); menemukan c: f(0); dua garis sejajar (m sama, c beda) vs tegak lurus (m₁·m₂ = −1 — hanya untuk pengenalan perbandingan); menggambar cepat dari m dan c.
- **Definisi & notasi:** kemiringan m; intersep y; bentuk f(x) = mx + c.
- **Rumus & prosedur:** rumus: m = (y₂ − y₁)/(x₂ − x₁); prosedur: kenali m, c → tandai (0, c) → pakai m untuk titik kedua → gambar.
- **Contoh & latihan:** dari f(x) = −2x + 5: sebutkan m, c, dan titik kedua; dari kemiringan 3 melalui (0, −1): tulis aturannya; bandingkan mana yang lebih curam: f(x) = 0,5x + 2 atau g(x) = −0,5x + 2 (dan apa beda arah).
- **Batas & asumsi:** sumbu berskala sama untuk istilah curam; rumus kemiringan hanya untuk dua titik nyata.
- **Keterkaitan:** dua titik → aturan (subbab B).

</details>

<details>
<summary><strong>B. Dua titik menjadi aturan</strong></summary>

**Catatan:** Masalah kebalikannya dikerjakan langkah demi langkah: diberi dua titik, hitung kemiringan, lalu kembalikan satu titik ke aturan untuk menemukan intersep — dan karena kelurusan dua titik bersifat unik, jawaban berupa SATU garis; subbab juga menutup kasus dua titik yang ternyata satu sumbu tegak (bukan fungsi).

**Brief:**
- **Tujuan:** Pembaca menurunkan aturan linier dari dua titik dan mengecek hasilnya.
- **Poin bahasan:** langkah: m dari rumus selisih → substitusi satu titik → cari c → tulis f(x) = mx + c; verifikasi: titik KEDUA wajib masuk; kasus x sama di dua titik → bukan fungsi (tegak) — simpulkan tanpa memaksa rumus; kasus titik potong-y diberikan langsung (0, c) → langkah memendek; kecepatan: dua titik dengan selisih rapi (integer) diselesaikan hitungan lisan; menulis simpulan berupa aturan lengkap.
- **Definisi & notasi:** interpolasi dua titik; garis unik dua titik.
- **Rumus & prosedur:** rumus: m = (y₂ − y₁)/(x₂ − x₁); c = y₁ − m·x₁; prosedur: m → c → f(x) → uji titik kedua.
- **Contoh & latihan:** tulis aturan garis melalui (1, 5) dan (3, 11); melalui (−2, 3) dan (4, 3) (m-nya berapa — apa bentuk grafiknya); melalui (2, 1) dan (2, 7) — mengapa aturan linier tidak mungkin (uji tegak); melalui (0, −4) dan (3, 2).
- **Batas & asumsi:** dua titik berbeda x (kecuali butir khusus yang menuntut simpulan non-fungsi).
- **Keterkaitan:** memakai Bab 4A; meneruskan Bab 1D (wujud tabel → aturan).

</details>

<details>
<summary><strong>C. Parabola: bentuk kanonik dan puncak</strong></summary>

**Catatan:** Menulis kuadrat dalam bentuk f(x) = a(x − h)² + k (melengkapi kuadrat sempurna) sekaligus menyingkapkan seluruh grafiknya: puncak di (h, k), sumbu simetri x = h, dan arah buka mengikuti tanda a — tiga fakta yang dibaca tanpa menghitung titik satu per satu.

**Brief:**
- **Tujuan:** Pembaca mengubah kuadrat ke bentuk kanonik dan menurunkan puncak serta sumbu simetri.
- **Poin bahasan:** bentuk kanonik: f(x) = a(x − h)² + k → puncak (h, k); arah buka: a > 0 naik (puncak minimum), a < 0 turun (puncak maksimum) — disimpulkan dari (x − h)² ≥ 0 dikali a; sumbu simetri: x = h (cermin kiri-kanan); melengkapi kuadrat (Buku 04); titik puncak vs titik potong: dua pekerjaan berbeda; alternatif h = −b/2a (dari koefisien biasa) — sekali pakai langsung dapat h, lalu k = f(h); verifikasi: h berada di tengah dua akar bila akarnya dikenal.
- **Definisi & notasi:** bentuk kanonik; puncak; sumbu simetri.
- **Rumus & prosedur:** rumus: h = −b/2a; k = f(h); prosedur: lengkapi kuadrat (atau pakai h) → tulis kanonik → sebutkan puncak, sumbu, arah buka.
- **Contoh & latihan:** tulis bentuk kanonik lalu sebutkan puncak: f(x) = x² − 6x + 5; f(x) = −2x² + 8x − 3; dari puncak (2, −3) dan melewati (0, 1): tentukan a dan tulis aturannya; mengapa puncak f(x) = x² + 4x + 8 tidak pernah menyentuh sumbu-x (hubungkan dengan diskriminan).
- **Batas & asumsi:** puncak ditentukan lewat aljabar (bentuk kanonik), bukan analisis turunan; daftar "min/maks" hanya pada konteks bentuk kuadrat ini.
- **Keterkaitan:** kelengkapan kuadrat Buku 04; sumbu simetri dipakai Bab 5.

</details>

<details>
<summary><strong>D. Bentuk akar dan jumlah titik potong</strong></summary>

**Catatan:** Bila dua titik potong x sudah dikenal, kuadrat ditulis dalam bentuk f(x) = a(x − r₁)(x − r₂) — bentuk ini langsung menunjukkan akar, sementara puncaknya tetap diperoleh dari bentuk kanonik; subbab menautkan tiga wujud kuadrat (biasa, kanonik, akar) sebagai satu fungsi yang sama.

**Brief:**
- **Tujuan:** Pembaca berpindah di antara tiga bentuk kuadrat dan mengambil informasi dari masing-masing.
- **Poin bahasan:** bentuk akar dari dua titik potong + satu titik lain untuk menentukan a; tiga bentuk ↔ tiga informasi: biasa → koefisien semua, kanonik → puncak, akar → titik potong; rangkaian konversi: akar → kembangkan → lengkapi kuadrat → kanonik; kasus akar berpangkat dua (D = 0) → puncak tepat di sumbu-x; kasus tanpa akar nyata → tetap ada grafik (hanya tidak menyentuh sumbu-x); verifikasi silang: bentuk akar dan kanonik menghasilkan nilai sama pada satu titik.
- **Definisi & notasi:** bentuk akar kuadrat; tiga-bentuk setara.
- **Rumus & prosedur:** rumus: f(x) = a(x − r₁)(x − r₂); prosedur: temukan a (dari data) → tulis bentuk akar → kembangkan → (bila perlu) lengkapi → cocokkan titik.
- **Contoh & latihan:** tulis kuadrat berpotong di x = 1 dan x = 5 dengan melewati (0, 15); dari f(x) = −(x + 2)(x − 4): sebutkan titik potong dan puncaknya; dari f(x) = 2(x − 3)²: titik potongnya berapa (dan mengapa); cocokkan: kembangkan (x + 1)(x + 3) lalu lengkapi kuadrat — puncaknya sama.
- **Batas & asumsi:** kuadrat real; data konsisten (dua titik potong ≠ satu titik).
- **Keterkaitan:** memakai faktorisasi Buku 05 sekaligus menutupnya sebagai fungsi.

</details>

<details>
<summary><strong>E. Diskriminan membaca grafik</strong></summary>

**Catatan:** Diskriminan adalah termometer jumlah titik potong: D > 0 → dua potongan, D = 0 → tepat satu (menyentuh), D < 0 → tidak ada — dan kasus terakhir justru yang paling sering disalahpahami: tidak ada potongan sumbu-x sama sekali BUKAN berarti tidak ada grafik.

**Brief:**
- **Tujuan:** Pembaca memprediksi potongan sumbu-x dari D dan memverifikasi lewat gambar.
- **Poin bahasan:** tabel D vs potongan: >0 dua, =0 satu (puncak menyentuh, di x = −b/2a), <0 nol; D < 0: parabola tetap ada — seluruh nilainya satu tanda (positif bila a > 0); membaca posisi puncak terhadap sumbu-x: tanda k menentukan di atas/di bawah, D menentukan memotong/tidak — dua informasi melengkapi; D = 0: puncak DI sumbu-x (menyentuh) — bukan "hanya satu titik grafik"; menggambar dengan cepat: tanda a → arah, k → tinggi, D → potongan; kesimpulan selalu disertai alasan D.
- **Definisi & notasi:** diskriminan; status potong-sumbu.
- **Rumus & prosedur:** rumus: D = b² − 4ac; prosedur: hitung D → baca status → tentukan arah a → gambar kasar → verifikasi puncak.
- **Contoh & latihan:** tanpa menggambar penuh, nyatakan status potong-x: x² − 4x + 4; x² − 4x + 8; −x² + 6x − 5; untuk yang D < 0: tulis satu kalimat simpulan grafis yang benar (tanpa menghilangkan grafiknya); gambar kasar ketiganya dan cocokkan dengan status.
- **Batas & asumsi:** interpretasi D hanya pada kuadrat; simpulan "tanpa potong x" ≠ "tanpa grafik".
- **Keterkaitan:** diskriminan Buku 03 kini dibaca lewat grafik.
- **Kesalahan umum:** menyimpulkan kuadrat dengan D < 0 "tidak punya grafik" atau "tidak ada nilainya" — grafiknya tetap utuh seluruh real, hanya tidak menyentuh sumbu-x; pada gambar, seluruh kurva berada di satu sisi sumbu (atas bila a > 0, bawah bila a < 0).

</details>

<details>
<summary><strong>F. Latihan linier-kuadrat</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang menggabungkan seluruh jalur — dari aturan ke gambar, dari gambar ke aturan, dari dua titik ke aturan, dan dari akar/puncak ke lengkung — semuanya berpaku pada satu pemeriksaan akhir: gambar dan aturan menyebutkan hal yang sama.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir linier-kuadrat dengan konversi dua arah.
- **Poin bahasan:** pilihan jalur per butir: bentuk mana yang diberi vs mana yang ditanya (kanonik untuk puncak, akar untuk potong, biasa untuk kebutuhan umum); konversi antar-bentuk tanpa kehilangan titik; verifikasi: satu titik diuji pada aturan hasil; menandai puncak dan potong-x pada gambar; D dipakai bila butir menuntut status potongan; menulis simpulan lengkap (puncak, arah, potong) sesuai yang diminta butir.
- **Definisi & notasi:** seluruh perangkat Bab 4; kriteria selesai: bentuk tepat + titik kunci terpasang + verifikasi lolos.
- **Rumus & prosedur:** prosedur: baca yang diberi → pilih bentuk → konversi → hitung titik kunci → verifikasi.
- **Contoh & latihan:** enam butir: (1) gambar f(x) = 0,5x − 3 dan tentukan nilai x saat f(x) = 6; (2) dari puncak (−1, 4) dan potong-y 3: tulis kuadratnya; (3) f(x) = 2x² + 8x + 5: kanonik, puncak, status D; (4) dari gambar garis yang melewati (1, 4) dan (−1, 0): tulis aturannya; (5) dua kuadrat dengan a berlawanan tanda dan puncak sama-sama di (2, 5): bedakan grafiknya; (6) tentukan c agar f(x) = x² − 4x + c menyentuh sumbu-x (D-nya harus berapa).
- **Batas & asumsi:** tanpa turunan; puncak hanya lewat kanonik.
- **Keterkaitan:** menutup bentuk dasar; Bab 5 memindahkan seluruh ini lewat transformasi.

</details>
</details>
