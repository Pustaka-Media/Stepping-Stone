# Fungsi Aljabar: Domain, Grafik, Komposisi, dan Invers

## Daftar Bab Buku 06

<details>
<summary><strong>Bab 1: Fungsi dan bahasa pemetaan</strong></summary>

**Catatan:** Buku berangkat dari definisi paling dasar: fungsi adalah aturan yang menugaskan SETIAP unsur domain tepat satu hasil — dan tiga himpunan (domain, kodomain, rentang) serta notasi f(x) dibangun rapi di sini, karena seluruh sisa buku (domain, grafik, komposisi, invers) hanya berbeda cara memeriksa satu kalimat itu.

<details>
<summary><strong>A. Dari relasi ke fungsi</strong></summary>

**Catatan:** Sebelum istilah fungsi, ada relasi: pasangan berpasangan tanpa aturan jumlah hasil; fungsi muncul ketika aturan itu diikat keras — tiap masukan diberi TEPAT SATU keluaran, tanpa tumpang tindih dan tanpa dibiarkan kosong; subbab membedakan dua kegagalan ini lewat senarai dan diagram panah.

**Brief:**
- **Tujuan:** Pembaca menilai sebuah relasi layak disebut fungsi atau tidak berdasarkan definisi.
- **Poin bahasan:** relasi vs fungsi: satu masukan boleh punya satu hasil — bukan dua, bukan nol; kriteria senarai pasangan: setiap masukan domain tercatat dengan tepat satu hasil; diagram panah: setiap anak panah domain berjumlah tepat satu; fungsi tanpa domain: aturan yang belum menyebut masukan mana sah (subbab B mengisinya); kasus masukan tanpa hasil: dinyatakan lewat domain (dihilangkan dari daftar, bukan ditulis kosong); dua kegagalan utama: kembar-hasil dan tanpa-hasil.
- **Definisi & notasi:** relasi; fungsi (aturan satu-hasil); diagram panah.
- **Rumus & prosedur:** rumus: f layak fungsi ⇔ tiap x ∈ domain dipetakan ke tepat satu y; prosedur: baca pasangan (x, y) → urutkan per x → pastikan tiap x berulang paling banyak sekali.
- **Contoh & latihan:** putuskan: senarai x = {1, 2, 3} dengan hasil {4, 5, 6}; diagram dengan anak panah 2 → 5 dan 2 → 7; aturan "pilih satu saudara dari setiap keluarga" (putuskan berdasarkan definisi yang mana).
- **Batas & asumsi:** aturan dinyatakan eksplisit; pemetaan antar himpunan real (lanjutan buku ini).
- **Keterkaitan:** pintu masuk; Bab 11 memakai substitusi berlapis, sedangkan Bab 12–14 membahas syarat dan prosedur invers.

</details>

<details>
<summary><strong>B. Domain, kodomain, rentang</strong></summary>

**Catatan:** Tiga himpunan diberi nama terpisah dan tidak boleh ditukar: domain = siapa yang masuk, kodomain = ruang hasil yang dijanjikan aturan, rentang = himpunan hasil yang benar-benar tercapai — dan karena rentang inilah yang paling sering dihitung keliru, subbab melatih membedakannya lewat potongan gambar dan perhitungan.

**Brief:**
- **Tujuan:** Pembaca menyebutkan ketiga himpunan dengan tepat dan menentukan rentang dari sebuah fungsi.
- **Poin bahasan:** domain (D) vs kodomain (K) vs rentang (R): R ⊆ K; kesalahan menyebut kodomain sebagai rentang padahal sebagian nilai tidak pernah tercapai; menemukan rentang: daftar hasil semua x (fungsi terhingga), atau amati nilai yang mungkin dicapai aturan (fungsi real luas); kasus rentang ≠ kodomain: f(x) = x² dengan K = seluruh real → R = bilangan ≥ 0; rentang pada diagram panah: himpunan ujung anak panah yang kena; menulis ketiganya dalam notasi himpunan.
- **Definisi & notasi:** f : D → K menyatakan fungsi dengan domain D (masukan yang sah), kodomain K (himpunan sasaran), dan rentang R_f = {f(x) : x ∈ D} ⊆ K. Gunakan D_f untuk domain f; ℝ adalah himpunan bilangan real; A ⊆ B berarti setiap anggota A juga anggota B.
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

**Catatan:** Sebuah fungsi boleh tampil dalam empat pakaian — aturan eksplisit, senarai, grafik, dan kalimat — dan tugas pertama sering kali menerjemahkan antar-pakaian itu: membaca nilai dari senarai, menarik aturan dari senarai polinomial sederhana, dan mengambil pasangan titik dari grafik.

**Brief:**
- **Tujuan:** Pembaca menerjemahkan fungsi antar-empat wujud penyajian.
- **Poin bahasan:** wujud: aturan (f(x) = …), senarai (daftar pasangan), grafik (kumpulan titik/kurva), deskripsi ("nilai dua kali umur"); senarai → aturan: pola selisih tetap (linier), selisih berubah tetap (kuadrat) — pengantar ringan; grafik → nilai: cari x di sumbu datar → baca y; aturan → senarai: substitusi beberapa titik; konsistensi wujud: satu fungsi, empat gambar berbeda; kebiasaan: tandai titik penting (potong sumbu) saat menerjemahkan.
- **Definisi & notasi:** wujud penyajian fungsi; senarai pasangan masukan–hasil.
- **Rumus & prosedur:** prosedur: kenali wujud sumber → baca pasangan (x, y) → bentuk ulang di wujud tujuan → cek dua titik silang.
- **Contoh & latihan:** senarai pasangan (0, 2), (1, 4), (2, 6), (3, 8): usulkan aturan linear f(x) = 2x + 2 dan jelaskan bahwa empat titik saja tidak menentukan aturan unik tanpa asumsi linear; f(x) = x² − 1: buat senarai 4 titik; dari grafik yang melalui (1, 3) dan (−1, 3): sebutkan dua pasangan yang sah.
- **Batas & asumsi:** senarai terhingga hanya mewakili fungsi pada titik-titiknya (bukan bukti aturan utuh).
- **Keterkaitan:** wujud grafik dibangun Bab 3; wujud aturan dipakai komposisi Bab 9.

</details>

<details>
<summary><strong>E. Kapan dua fungsi disebut sama</strong></summary>

**Catatan:** Dua fungsi baru "sama" bila dua syarat terpenuhi sekaligus: domainnya sama dan aturannya menghasilkan nilai identik pada tiap titik domain itu — tanpa syarat pertama, ekspresi yang tampak serupa justru menipu, dan subbab memasang kaidah ini sebagai dasar kesetaraan fungsi di seluruh buku.

**Brief:**
- **Tujuan:** Pembaca menilai kesetaraan dua fungsi dan menemukan kasus yang tampak sama tetapi tidak.
- **Poin bahasan:** syarat kesetaraan: domain sama + nilai sama di tiap titik; kasus jebakan: f(x) = x vs g(x) = x²/x dengan domain berbeda — ekspresi menyusut, domain tidak otomatis sama; perbandingan dua aturan: substitusi titik uji (0, 1, −1) untuk menemukan perbedaan; kesetaraan identik: kembangkan kedua sisi dan bandingkan koefisien bila hasilnya berupa polinomial; kesetaraan hanya pada himpunan tertentu (sebutkan lingkupnya); kebiasaan: sertakan domain saat mendeklarasikan fungsi sama.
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
- **Contoh & latihan:** enam butir: (1) untuk domain {0, 1}, periksa apakah pasangan (0, 2), (0, 3), (1, 4) membentuk fungsi; jelaskan dua hasil berbeda untuk masukan 0; (2) f(x) = 5 − x dengan D = {−1, 0, 1}: tulis ketiga himpunan (K = seluruh real); (3) hitung f(f(1)) untuk f(x) = 2x + 1 (komposisi kecil — jalankan berurutan); (4) tulis senarai 4 titik dari g(x) = x² + x; (5) f(x) = x² dan g(x) = |x|·|x| — sama atau tidak, jelaskan alasannya; (6) dari gambar anak panah dengan tiga masukan dua hasil, tulis satu fungsi yang memakai himpunan masukan itu.
- **Batas & asumsi:** butir (3) hanya substitusi bertahap (pembahasan resmi Bab 9).
- **Keterkaitan:** mematangkan alat Bab 1 menuju domain sungguhan (Bab 2).

</details>
</details>

<details>
<summary><strong>Bab 2: Domain dan rentang fungsi aljabar</strong></summary>

**Catatan:** Judul buku dimulai di sini: domain adalah himpunan masukan yang membuat aturan bermakna di atas bilangan real, dan hanya ada dua sumber pembatasan aljabar yang sah — penyebut yang tidak boleh nol dan akar genap yang tidak boleh negatif — sisanya hanyalah irisan dari keduanya; rentang, setara nyatanya, dihitung dari aturan yang sama.

<details>
<summary><strong>A. Domain alami vs domain yang diberikan</strong></summary>

**Catatan:** Bedakan domain alami sebuah ekspresi dari domain fungsi yang ditetapkan soal. Domain fungsi harus terdiri atas masukan yang membuat aturan terdefinisi; pembatasan eksplisit diiris dengan domain alami sebelum menghitung.

**Brief:**
- **Tujuan:** Pembaca menentukan domain alami dan membedakannya dari domain yang diberikan.
- **Poin bahasan:** domain alami: himpunan seluruh x real yang membuat aturan terdefinisi (bermakna); keluarkan titik yang membuat aturan tidak terdefinisi. Bila tidak ada titik yang menggagalkan aturan, domain alami = ℝ; fungsi polinomial: alami seluruh real (tanpa pembatasan); fungsi pecahan: alami = real − akar penyebut; fungsi akar genap: alami = nilai yang radikandnya ≥ 0; domain diberikan: bila soal menulis "untuk x ≥ 0", itu MENANG atas hitungan alami (irisan, bukan ganti); kebiasaan: menyebut domain pada setiap deklarasi; kasus daftar diskrit: domain eksplisit tanpa aturan real.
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
- **Poin bahasan:** aturan: p(x)/q(x) dengan p, q polinomial → D = real − { akar q }; menyelesaikan q(x) = 0 (pemakaian Bab 5 Buku 03); kasus q tanpa akar nyata → D = seluruh real (contoh: x² + 1); kasus penyebut konstanta → tanpa pembatasan; urutan wajib: tulis domain sebelum menyederhanakan pecahan; penyederhanaan dapat menyembunyikan titik terlarang; menulis himpunan dengan tanda sisipan { }.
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
- **Definisi & notasi:** radikand — ekspresi di dalam tanda akar; n genap berarti n = 2k untuk k bulat positif. Untuk h(x) = √u(x)/v(x), D_h = {x ∈ D_u ∩ D_v : u(x) ≥ 0 dan v(x) ≠ 0}; ∩ berarti irisan, yaitu nilai yang memenuhi semua syarat. Akar berindeks ganjil tidak menambah syarat tanda radikand, tetapi syarat keterdefinisian u tetap berlaku.
- **Rumus & prosedur:** untuk √u(x)/v(x), tentukan D_u dan D_v → ambil irisan → tambahkan u(x) ≥ 0 dan v(x) ≠ 0 → selesaikan syarat → tulis domain. Untuk 1/√u(x), gunakan u(x) > 0 pada D_u, karena penyebut tidak boleh nol.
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
- **Definisi & notasi:** ekspresi gabungan — ekspresi yang memuat beberapa operasi dengan syarat masing-masing; D = ∩ᵢ Dᵢ adalah himpunan masukan yang lolos seluruh pembatas Dᵢ. ∅ berarti himpunan kosong; ℝ \ A berarti semua bilangan real yang tidak berada di A. Interval (a, b) mengecualikan kedua ujung, [a, b] memasukkan keduanya; [a, b) dan (a, b] memasukkan hanya ujung bertanda kurung siku. ±∞ selalu memakai kurung biasa.
- **Rumus & prosedur:** rumus: D = ∩_i D_i; prosedur: syarat 1 → syarat 2 → … → plot singkat di garis bilangan → iris → simpulkan.
- **Contoh & latihan:** tentukan domain: (√x)/(x − 4); √(x − 1) + 1/(x − 3), dengan irisan x ≥ 1 dan x ≠ 3; 1/(x² + 1) + √(x − 1); putuskan apakah himpunan {1, 4} memenuhi seluruh syarat pada butir pertama (uji cepat).
- **Batas & asumsi:** seluruh syarat real; ∅ sah sebagai jawaban.
- **Keterkaitan:** merangkum B2A–C; domain hasil komposisi → Bab 9C.

</details>

<details>
<summary><strong>E. Menemukan rentang</strong></summary>

**Catatan:** Bila domain menjawab "masukan mana", rentang menjawab "keluaran mana yang benar-benar tercapai" — dan cara menghitungnya bergantung wujud: dari senarai tinggal mengumpulkan hasil, dari aturan perlu melihat nilai-nilai mana yang mungkin, sementara dari grafik rentang dibaca pada sumbu tegak; subbab menanam kebiasaan memeriksa rentang terhadap kodomain.

**Brief:**
- **Tujuan:** Pembaca menentukan rentang fungsi dari senarai, aturan, dan grafik.
- **Poin bahasan:** dari senarai: kumpulkan hasil unik; dari aturan: amati rentang nilai aturan pada domain (polinomial tertentu — cakupan pangkat; pecahan — hindari nilai penyebut nol; kuadrat — ≥ titik terendah via bentuk kanonik); kasus rentang ≠ kodomain selalu ada bila f: real → real; dari grafik: baca ekstrem vertikal kurva (nilai paling bawah/atas yang tersentuh); menulis rentang dengan himpunan atau interval; kesalahan: menyalin kodomain sebagai rentang tanpa memeriksa tercapai atau tidak.
- **Definisi & notasi:** rentang (image); pemeriksaan tercapai.
- **Rumus & prosedur:** rumus: R = {y : ∃x ∈ D, f(x) = y}; prosedur: tentukan D → cari batas nilai aturan → cocokkan dengan K → tulis R.
- **Contoh & latihan:** tentukan rentang: f(x) = x² (K = real); f(x) = x² (D = {x : x ≥ 0}); f(x) = 1/x pada seluruh real kecuali 0 (nilai apa yang tidak pernah muncul); senarai 5 titik → sebutkan rentangnya.
- **Batas & asumsi:** tanpa turunan — penentuan batas nilai memakai bentuk kanonik/sifat aljabar (Buku 04), bukan analisis turunan.
- **Keterkaitan:** rentang = domain invers (Bab 12–13).

</details>

<details>
<summary><strong>F. Domain dan rentang dari grafik</strong></summary>

**Catatan:** Ketika aturan tertulis dalam bentuk gambar, pembacaan dibalik: domain terbaca dari sebaran horizontal kurva (rentang-nilai x yang tersentuh) dan rentang dari sebaran vertikalnya — subbab menegaskan tiga konvensi baku: garis mulus menyambung (semua titik di antaranya ikut), titik terbuka berarti batas tidak termasuk, dan titik terpisah berarti hanya titik itulah yang sah.

**Brief:**
- **Tujuan:** Pembaca menurunkan domain dan rentang sebuah fungsi hanya dari gambarnya.
- **Poin bahasan:** domain = proyeksi horizontal (kiri-kanan); rentang = proyeksi vertikal (bawah-atas); pada ruas kurva yang digambar menyambung, semua titik di antaranya ikut; bila domain terputus atau memuat titik terlarang, gambar tidak disambung melintasi celah; titik terbuka (lingkaran kosong) = tidak termasuk; titik terisi = termasuk; titik terpisah pada x tertentu = fungsi hanya didefinisikan di situ; perhatikan fungsi tetap: tiap garis tegak memotong grafik tepat satu kali (uji fungsi dari gambar); menulis dalam notasi himpunan atau interval; perangkap: membaca sumbu tegak sebagai domain.
- **Definisi & notasi:** pembacaan grafik; titik terbuka/tertutup; uji garis tegak.
- **Rumus & prosedur:** prosedur: ikuti kurva dari kiri ke kanan → catat rentang x (domain) → ikuti dari bawah ke atas → catat rentang y (rentang) → tandai terbuka/tertutup.
- **Contoh & latihan:** dari gambar (deskripsi): sinar garis lurus menaik yang bermula pada titik terbuka (−1, 2) dan memanjang ke kanan tanpa batas → tulis domain dan rentangnya; grafik terpisah: dua titik (0, 1) dan (2, 3) → apakah ini fungsi (uji tegak) dan berapa domainnya; kurva parabola terbuka atas dengan dasar di (1, −4) → tulis rentangnya.
- **Batas & asumsi:** gambar disediakan/deskripsikan dalam soal; tanpa turunan — hanya membaca apa yang tersurat.
- **Keterkaitan:** menggabungkan Bab 1D dan Bab 2E; grafik mendetail → Bab 3–6.

</details>

<details>
<summary><strong>G. Latihan domain dan rentang</strong></summary>

**Catatan:** Bab ditutup dengan enam butir berjenjang — dari satu pembatas sampai tiga pembatas sekaligus plus pembacaan grafik — semuanya dengan format jawaban yang sama: daftar syarat, irisan, lalu simpulan himpunan domain dan rentang secara terpisah.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir domain-rentang campuran dengan format jawaban seragam.
- **Poin bahasan:** rangkaian: kenali bentuk (pecahan/akar/gabung) → daftar syarat → iris → D; lalu rentang dengan jalur yang sesuai wujud (senarai/aturan/grafik); cek cepat dua titik pada tiap jawaban (satu sah, satu tertolak); kesalahan lazim: mencampur D dan R dalam satu himpunan; menulis ∅ bila irisan habis; verifikasi: rentang ⊆ kodomain.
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

**Catatan:** Menggambar grafik dimulai dari senarai titik: pilih beberapa masukan yang mewakili (nol, angka positif-negatif, akar aturan), hitung hasilnya, tandai pasangannya, lalu sambung hanya bila aturannya menyambung — dan langkah "kapan disambung, kapan dibiarkan terpisah" adalah inti disiplin subbab ini.

**Brief:**
- **Tujuan:** Pembaca menggambar grafik fungsi aljabar dari aturan dengan memilih titik yang mewakili.
- **Poin bahasan:** rencana titik: sertakan x = 0 hanya bila 0 termasuk domain; prioritaskan akar aturan yang termasuk domain, lalu pilih masukan lain yang sah dan mewakili cabang grafik; menandai di bidang kartesius (sumbu datar x, sumbu tegak y); menyambung: grafik polinomial digambar sebagai satu kurva; grafik pecahan dirangkai terpisah pada tiap interval domain dan tidak melewati titik terlarang; fungsi dengan domain diskrit digambar sebagai titik terpisah; verifikasi cepat: dua titik wajib cocok dengan aturan; skala sumbu dibuat sama agar bentuk tidak menyesatkan; kebiasaan menulis titik di dekat titik yang ditandai.
- **Definisi & notasi:** senarai pasangan masukan–hasil; bidang kartesius; kurva menyambung.
- **Rumus & prosedur:** prosedur: pilih 4–6 titik → hitung → plot → sambung sesuai sifat aturan → verifikasi 2 titik.
- **Contoh & latihan:** gambar f(x) = 2x − 1 (cukup dua titik — titik mana); gambar f(x) = x² − 4 (sertakan akarnya); gambar f(x) = 3 pada −1 ≤ x ≤ 1 (di luar rentang itu tidak ada gambar — catat alasannya).
- **Batas & asumsi:** tanpa turunan — bentuk gambar dari titik dan sifat aturan; skala disederhanakan.
- **Keterkaitan:** memakai evaluasi Bab 1C.

</details>

<details>
<summary><strong>B. Garis tegak: memisahkan fungsi dari non-fungsi</strong></summary>

**Catatan:** Uji garis tegak menilai apakah setiap masukan menghasilkan paling banyak satu nilai pada gambar. Domain dibaca dari proyeksi grafik pada sumbu-x kecuali ditetapkan soal; jika domain ditetapkan, setiap anggotanya wajib memiliki tepat satu hasil.

**Brief:**
- **Tujuan:** Pembaca menilai sebuah grafik mewakili fungsi atau tidak memakai uji garis tegak.
- **Poin bahasan:** grafik gagal mewakili fungsi bila suatu garis tegak memotong lebih dari sekali, termasuk dua titik yang sejajar vertikal dengan x sama. Garis tegak tanpa potongan hanya menunjukkan x di luar domain yang dibaca dari grafik, bukan kegagalan fungsi. Jika soal menetapkan x itu sebagai anggota domain, ketiadaan hasil berarti grafik belum mendefinisikan fungsi pada domain tersebut. Uji satu-satu memakai garis datar, bukan garis tegak.
- **Definisi & notasi:** uji garis tegak (vertical line test).
- **Rumus & prosedur:** grafik merupakan fungsi pada domain proyeksinya ⇔ setiap garis tegak memotong paling banyak sekali; pada setiap x di domain ada tepat satu titik. Geser garis tegak → cari potongan ganda → cocokkan domain yang ditetapkan → simpulkan.
- **Contoh & latihan:** lingkaran x² + y² = 4 gagal pada x = 0 karena y = ±2; parabola x = y² gagal pada x = 1 karena y = ±1; {(1, 2), (2, 3), (3, 4)} adalah grafik fungsi pada {1, 2, 3}. Grafik y = 1/x pada ℝ \ {0} tetap fungsi meskipun garis x = 0 tidak memotongnya.
- **Batas & asumsi:** domain dibaca dari gambar (bagian yang benar-benar ada), bukan dari seluruh sumbu.
- **Keterkaitan:** menyambung Bab 1A; persiapan syarat invers Bab 12.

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
- **Kesalahan umum:** menukar urutan pasangan — dari f(2) = 5 menulis titik (5, 2), atau dari titik (5, 2) menyebut f(5) = 2; yang selalu di dalam kurung pada f(a) adalah sumbu datar (x), sehingga f(2) = 5 membentuk titik (2, 5) dan bukan sebaliknya.

</details>

<details>
<summary><strong>D. Potong sumbu dan titik kunci</strong></summary>

**Catatan:** Tiga ciri yang dicari pada grafik: potong sumbu-y bila 0 termasuk domain, potong sumbu-x bila akar f(x)=0 termasuk domain, serta ujung domain bila ada; ketiganya menghubungkan grafik langsung ke persamaan yang sudah dikuasai.

**Brief:**
- **Tujuan:** Pembaca menemukan dan memakai titik potong sumbu sebagai jembatan grafik–persamaan.
- **Poin bahasan:** potong-y ada jika 0∈D_f dan koordinatnya (0,f(0)); potong-x: selesaikan f(x)=0 (Bab 5 Buku 03), lalu buang akar di luar domain; akar yang tersisa menjadi titik potong sumbu-x; kuadrat: nol, satu (D = 0), atau dua titik potong (D > 0) dan D < 0 tanpa potong; fungsi pecahan P/Q: akar pembilang menjadi potong-x hanya jika penyebutnya tidak nol; akar bersama pembilang-penyebut dikeluarkan dari domain dan bukan titik potong; potong asimptot → Bab 6; daerah terbatas: tandai ujung terbuka/tertutup; verifikasi silang: nilai potong-y dibaca dari gambar harus sama dengan f(0) hitungan.
- **Definisi & notasi:** titik potong sumbu; akar sebagai potong-x.
- **Rumus & prosedur:** rumus: potong-y = f(0); potong-x: f(x) = 0; prosedur: hitung f(0) → selesaikan f(x) = 0 → tandai kedua titik pada gambar.
- **Contoh & latihan:** temukan potong kedua sumbu: f(x) = 3x − 12; f(x) = x² − 5x + 6 (dua akar — cocokkan dengan faktorisasi); f(x) = 1/(x − 2) (potong-y: berapa; potong-x: ada atau tidak — putuskan); nyatakan mengapa f(x) = x² + 1 tidak punya potong sumbu-x (bandingkan hitungan dengan gambar).
- **Batas & asumsi:** penyelesaian f(x) = 0 memakai alat Buku 03–05 yang relevan.
- **Keterkaitan:** menyambung ke Buku 05 sebagai fungsi; asimptot → Bab 6.

</details>

<details>
<summary><strong>E. Latihan menggambar dan membaca</strong></summary>

**Catatan:** Bab ditutup dengan enam butir dua-arah — menggambar dari aturan lalu membaca balik, dan menilai gambar yang diberikan — dengan format kerja tetap: senarai titik, tanda terbuka/tertutup, uji tegak, serta pemeriksaan dua titik pada tiap hasil.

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
- **Poin bahasan:** bentuk kemiringan-intersep: m = kemiringan, c = potong-y; tanda m: positif → menaik kiri-kanan, negatif → menurun; |m|: 1 = sudut 45° (skala seragam), 2 = dua kali curam; m = 0 → garis datar (fungsi konstanta); menemukan c: f(0); dua garis nonvertikal sejajar bila m sama; untuk dua garis dengan kemiringan tak nol, tegak lurus bila m₁·m₂ = −1; garis tegak tidak tercakup dalam bentuk y=mx+c; menggambar cepat dari m dan c.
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
- **Keterkaitan:** memakai Bab 4A; meneruskan Bab 1D (wujud senarai → aturan).

</details>

<details>
<summary><strong>C. Parabola: bentuk kanonik dan puncak</strong></summary>

**Catatan:** Menulis kuadrat dalam bentuk f(x) = a(x − h)² + k (melengkapi kuadrat sempurna) sekaligus menyingkapkan seluruh grafiknya: puncak di (h, k), sumbu simetri x = h, dan arah buka mengikuti tanda a — tiga fakta yang dibaca tanpa menghitung titik satu per satu.

**Brief:**
- **Tujuan:** Pembaca mengubah kuadrat ke bentuk kanonik dan menurunkan puncak serta sumbu simetri.
- **Poin bahasan:** bentuk kanonik: f(x) = a(x − h)² + k → puncak (h, k); arah buka: a > 0 naik (puncak minimum), a < 0 turun (puncak maksimum) — disimpulkan dari (x − h)² ≥ 0 dikali a; sumbu simetri: x = h (cermin kiri-kanan); melengkapi kuadrat (Buku 03 Bab 7); titik puncak vs titik potong: dua pekerjaan berbeda; alternatif h = −b/2a (dari koefisien biasa) — sekali pakai langsung dapat h, lalu k = f(h); verifikasi: h berada di tengah dua akar bila akarnya dikenal.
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
- **Poin bahasan:** bentuk akar dari dua titik potong + satu titik lain yang bukan titik potong untuk menentukan a; tiga bentuk ↔ tiga informasi: biasa → koefisien semua, kanonik → puncak, akar → titik potong; rangkaian konversi: akar → kembangkan → lengkapi kuadrat → kanonik; kasus akar berpangkat dua (D = 0) → puncak tepat di sumbu-x; kasus tanpa akar nyata → tetap ada grafik (hanya tidak menyentuh sumbu-x); verifikasi silang: bentuk akar dan kanonik menghasilkan nilai sama pada satu titik.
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
- **Poin bahasan:** senarai D vs potongan: >0 dua, =0 satu (puncak menyentuh, di x = −b/2a), <0 nol; D < 0: parabola tetap ada — seluruh nilainya satu tanda (positif bila a > 0); membaca posisi puncak terhadap sumbu-x: tanda k menentukan di atas/di bawah, D menentukan memotong/tidak — dua informasi melengkapi; D = 0: puncak DI sumbu-x (menyentuh) — bukan "hanya satu titik grafik"; menggambar dengan cepat: tanda a → arah, k → tinggi, D → potongan; kesimpulan selalu disertai alasan D.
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
<details>
<summary><strong>Bab 5: Transformasi grafik</strong></summary>

**Catatan:** Satu fungsi induk bisa memunculkan puluhan gambar hanya dengan menyunting aturannya: menambah di luar menggeser tegak, menambah di dalam menggeser datar, mengalami memperbesar atau membalik — dan bab ini menata seluruh aturan geser-skala-pantul dalam satu urutan kerja, lengkap dengan peringatan tentang kesalahan arah yang paling sering terjadi.

<details>
<summary><strong>A. Geser tegak: f(x) + k</strong></summary>

**Catatan:** Menambah konstanta di LUAR fungsi memindahkan seluruh gambar ke atas (k positif) atau ke bawah (k negatif) tanpa mengubah bentuknya — yang berubah hanya koordinat tegak setiap titik, dan aturan ini justru paling mudah dibuktikan dengan menghitung dua titik sebelum dan sesudah.

**Brief:**
- **Tujuan:** Pembaca menerapkan geser tegak dan memprediksi gambar hasil tanpa menggambar ulang penuh.
- **Poin bahasan:** aturan: y = f(x) + k → titik (a, b) menjadi (a, b + k); k > 0 naik, k < 0 turun; bentuk tidak berubah (lebar, kemiringan relatif tetap); membaca langsung dari aturan: potong-y berpindah k satuan; kasus f(x) − k = f(x) + (−k) — satu aturan saja; verifikasi dua titik (puncak parabola dan satu titik lain); hubungan dengan fungsi konstanta: f(x) + 0 = f(x) (tanpa perpindahan).
- **Definisi & notasi:** translasi tegak; ketinggian baru.
- **Rumus & prosedur:** rumus: (a, b) → (a, b + k); prosedur: tulis aturan baru → pilih dua titik induk → geser tegaknya → gambar.
- **Contoh & latihan:** gambar f(x) = x² lalu f(x) = x² + 3 (puncaknya pindah ke mana); dari f(x) = 2x − 1 ke g(x) = 2x − 1 − 4: arah dan besaran geser; bila potong-y f berada di −2 dan g = f + 7: potong-y g.
- **Batas & asumsi:** k konstanta real; hanya geser tegak (datar → subbab B).
- **Keterkaitan:** memakai puncak Bab 4C sebagai penanda perpindahan.

</details>

<details>
<summary><strong>B. Geser datar: f(x + h)</strong></summary>

**Catatan:** Menambah konstanta di DALAM fungsi memindahkan gambar ke kiri (positif) atau kanan (negatif) — arahnya berkebalikan dari angka yang tertulis, dan karena inilah kesalahan arah paling sering pada seluruh bab, setiap prediksi wajib diuji dengan satu titik konkret.

**Brief:**
- **Tujuan:** Pembaca menerapkan geser datar dengan arah yang tepat dan membuktikannya lewat substitusi.
- **Poin bahasan:** aturan: y = f(x + h) → titik (a, b) menjadi (a − h, b); h > 0 → kiri; h < 0 → kanan (berkebalikan dari tanda yang terbaca); bukti titik: f(2) = 5 → fungsi baru di x = 0 memakai f(2) → titik baru (0, 5) = geser 2 ke kiri; puncak parabola pindah sejauh h ke kiri (untuk f(x + h) dengan h positif); membaca bentuk (x − 3)² sebagai f(x) dengan f diganti x → geser 3 kanan; verifikasi wajib: satu titik diuji setelah menerapkan arah; membedakan dari geser tegak: nilai f-nya yang berubah vs nilai hasilnya.
- **Definisi & notasi:** translasi datar; arah geser.
- **Rumus & prosedur:** rumus: (a, b) → (a − h, b) untuk f(x + h); prosedur: tulis aturan baru → uji satu titik induk → pastikan arah → gambar.
- **Contoh & latihan:** tentukan arah dan besaran: f(x − 2), f(x + 5), f(x + (−3)); dari f(x) = x² ke g(x) = (x − 4)²: puncak pindah ke mana; ubah f(x) = |x| menjadi fungsi yang grafiknya menyentuh sumbu-x di x = −2; uji dua aturan (x + 1)² dan (x − 1)² pada x = 0 untuk memastikan arah tertulis benar.
- **Batas & asumsi:** h konstanta real; geser datar tidak mengubah nilai tegak titik manapun.
- **Keterkaitan:** kaitan langsung ke komposisi f(x + h) sebagai fungsi dalam fungsi (Bab 9).
- **Kesalahan umum:** membaca f(x + h) sebagai geser ke arah tanda yang terlihat — f(x + 3) justru menggeser 3 satuan ke KIRI dan f(x − 3) ke KANAN; patokannya selalu substitusi: nilai f yang lama muncul pada x yang lebih kecil ketika h positif.

</details>

<details>
<summary><strong>C. Skala tegak dan pantulan</strong></summary>

**Catatan:** Mengalikan SELURUH aturan dengan konstanta memperbesar atau memperkecil nilai tegak (skala tegak), dan tanda negatif membalikkan gambar terhadap sumbu datar — dua operasi yang paling cepat terbaca pada parabola dan garis karena hanya mengubah "tinggi" dan "arah", bukan posisi mendatar.

**Brief:**
- **Tujuan:** Pembaca menentukan grafik f(x) → a·f(x) (skala tegak) dan → −f(x) (pantulan).
- **Poin bahasan:** aturan: (a, b) → (a, k·b) untuk y = k·f(x) dengan k > 0; |k| > 1 menjulang, 0 < |k| < 1 mendatar; pantulan: y = −f(x) → (a, −b) — seluruh gambar terlipat di atas/bawah sumbu datar; kasus k < 0 digabung: balik + skala sekaligus (baca sebagai −|k|·f(x) bila perlu); titik pada sumbu-x TIDAK berpindah (tetap di tempatnya saat dipantulkan); potong-y ikut dikalikan; verifikasi: ambil titik puncak lalu cocokkan prediksi.
- **Definisi & notasi:** skala tegak; pantulan terhadap sumbu datar.
- **Rumus & prosedur:** rumus: (a, b) → (a, kb); prosedur: pilih dua titik induk → terapkan k pada koordinat tegak → gambar → cek titik diam (potong-x).
- **Contoh & latihan:** gambar x², 2x², 0,5x² dalam satu bidang (bandingkan); ubah f(x) = x² − 4 menjadi g(x) = −(x² − 4) (titik mana yang tidak berpindah); dari f(x) = 2x + 6: tulis aturan bila grafiknya dipantulkan dulu lalu dinaikkan 1 (dua langkah — urutkan).
- **Batas & asumsi:** k konstanta ≠ 0; skala tegak TIDAK menggeser mendatar.
- **Keterkaitan:** langkah pertama transformasi berurutan (subbab E).

</details>

<details>
<summary><strong>D. Skala datar</strong></summary>

**Catatan:** Mengalikan masukan (f(bx)) mempercepat atau memperlambat langkah horizontal — b > 1 memadatkan (geser menyempit), 0 < b < 1 meregangkan — dan arahnya kembali berkebalikan dari angka; subbab hanya menanam pembacaan kualitatif beserta satu bukti titik, tanpa menuntut analisis lanjutan.

**Brief:**
- **Tujuan:** Pembaca memprediksi efek f(bx) terhadap lebar grafik dan memverifikasinya dengan titik.
- **Poin bahasan:** aturan: (a, b) → (a/k, b) untuk f(kx), k > 0; k > 1 → padat (titik lebih cepat tercapai); 0 < k < 1 → lebar; titik tegak tidak berpindah — hanya datar; bukti: f(2) = 5 → f(2x) = 5 terjadi saat 2x = 2 → x = 1 (padat 2×); kasus k negatif: digabung dengan pantulan datar (cukup disebut); bandingan dengan geser datar: f(x + h) menggeser, f(bx) mengubah lebar; verifikasi: satu titik uji pada aturan baru.
- **Definisi & notasi:** skala datar; faktor padat/lebar.
- **Rumus & prosedur:** rumus: (a, b) → (a/k, b) untuk f(kx); prosedur: pilih titik induk → bagi koordinat datarnya dengan k → gambar → cek titik tegak.
- **Contoh & latihan:** tentukan efek: f(2x), f(x/2), f(−x) (satuan atau dua langkah); dari f(x) = x² dengan titik (4, 16): di mana titik hasil pada f(2x) = x² pada x = 2 bandingkan; ubah |x| menjadi |2x| — apa yang terjadi pada lebar "V"-nya.
- **Batas & asumsi:** k > 0 untuk skala murni (negatif → pantulan datar); kualitatif + satu titik, tanpa analisis lanjutan.
- **Keterkaitan:** pelengkap C untuk empat operasi dasar.

</details>

<details>
<summary><strong>E. Urutan operasi transformasi</strong></summary>

**Catatan:** Ketika beberapa penyuntingan berjalan bersama, urutannya menentukan hasil: penyuntingan yang menempel pada x (dalam kurung) dijalankan menurut aljabar, sementara penambahan/pengalian luar dijalankan setelahnya — dan subbab memasang satu urutan baku plus pemeriksaan akhir yang menangkap urutan terbalik.

**Brief:**
- **Tujuan:** Pembaca menerapkan transformasi majemuk dengan urutan yang benar dan memverifikasi hasilnya.
- **Poin bahasan:** urutan baku: (1) skala/pantul datar pada x (inner); (2) geser datar; (3) skala/pantul tegak (outer); (4) geser tegak; alasan: membaca dari bentuk akhir a·f(b(x − h)) + k; alternatif verifikasi tanpa hafal urutan: uji dua titik induk; kesalahan urutan menghasilkan gambar berbeda meski semua operasi "terpakai"; menerka operasi dari bentuk akhir (kebalikan: baca h, k, a dari aturan); menulis ulang bentuk supaya operasi terbaca (contoh: 2x² + 6 = 2·(x²) + 6).
- **Definisi & notasi:** transformasi majemuk; bentuk baku a·f(b(x − h)) + k.
- **Rumus & prosedur:** rumus: pindahkan dari bentuk akhir: a (tegak), h (datar), k (tegak); prosedur: identifikasi tiap angka → jalankan urutan → uji 2 titik → gambar.
- **Contoh & latihan:** gambar dari x²: (x − 1)² + 2; 2(x + 3)² − 4; −(x − 2)² + 5 (tiga operasi — tulis urutan langkah dulu); baca operasi dari y = 3f(x − 2) + 1 tanpa menghitung; dari gambar hasil: tulis ulang aturan induknya (operasi apa saja yang nampak).
- **Batas & asumsi:** gabungan operasi tetap linear pada aturan (tanpa operasi non-aljabar).
- **Keterkaitan:** menautkan Bab 5A–D dengan komposisi Bab 9.

</details>

<details>
<summary><strong>F. Latihan transformasi</strong></summary>

**Catatan:** Bab ditutup dengan enam butir: menerapkan, membalik (dari gambar ke aturan), dan mencampur dua operasi sekaligus — semuanya dengan format yang sama: sebutkan dulu daftar operasi beserta urutannya, baru gambar, dan tutup dengan verifikasi dua titik.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir transformasi dua arah dengan urutan dan verifikasi.
- **Poin bahasan:** arah maju: aturan → gambar; arah balik: gambar → operasi yang terlihat → aturan; kasus dua operasi (wajib menulis urutan dulu); titik penanda: puncak parabola / potong-y / titik tertentu; verifikasi: dua titik wajib cocok; kesalahan sasaran: menggeser tegak padahal yang diminta datar — baca ulang letak konstanta; menutup dengan kalimat: gambar memuat titik-titik hasil yang telah dihitung.
- **Definisi & notasi:** seluruh perangkat Bab 5; kriteria selesai: urutan tertulis + gambar + 2 titik lolos.
- **Rumus & prosedur:** prosedur: baca bentuk akhir → daftar operasi → urutkan → gambar → verifikasi.
- **Contoh & latihan:** enam butir: (1) dari f(x) = x²: gambar f(x) − 4 dan f(x − 4) dalam satu bidang (bandingkan arah); (2) gambar −x² + 1 (dua operasi — urutkan); (3) dari gambar "V" yang puncaknya ada di (−3, 2): tulis aturan |x| hasil transformasinya; (4) gambar |x − 1| + 2 lalu tandai titik minimum; (5) ubah f(x) = x menjadi f(2x − 2) (tulis dua langkah jelas); (6) fungsi dengan dua operasi diberikan dalam bentuk selesai: 3·f(x + 1) − 5 dengan f(x) = x² — sebutkan h, k, a lalu puncak barunya.
- **Batas & asumsi:** seluruh operasi memakai konstanta real; tanpa turunan.
- **Keterkaitan:** menutup transformasi; Bab 6 menggambar bentuk yang tidak polos (rasional).

</details>
</details>

<details>
<summary><strong>Bab 6: Fungsi rasional</strong></summary>

**Catatan:** Fungsi rasional — hasil bagi dua polinomial — adalah tempat domain (penyebut), grafik (asimptot), dan sifat aljabar bertemu sekaligus: bab ini membangun tiga alat membacanya, yakni titik lepas, asimptot tegak, dan asimptot mendatar/miring, semuanya ditentukan dari koefisien dan derajat tanpa memakai limit.

<details>
<summary><strong>A. Definisi, domain, dan penyederhanaan hati-hati</strong></summary>

**Catatan:** Fungsi rasional f(x) = P(x)/Q(x) didefinisikan pada semua real yang membuat Q(x) ≠ 0 — dan aturan pertama yang dipasang di sini: menyederhanakan pecahan dengan membagi faktor bersama BOLEH untuk mempercepat hitungan nilai, tetapi TIDAK menghapus titik domain yang gugur; dua kegunaan berbeda ini harus dijaga terpisah sepanjang bab.

**Brief:**
- **Tujuan:** Pembaca menentukan domain fungsi rasional dan memakai penyederhanaan tanpa merusak domain.
- **Poin bahasan:** definisi: f = P/Q, P dan Q polinomial, Q ≠ nol; domain = real − akar Q (Bab 2B); penyederhanaan: membagi faktor bersama menghasilkan fungsi EKUIVALEN pada domain baru yang lebih luas — dua fungsi berbeda (Bab 1E); aturan aman: TULIS DOMAIN DULU, baru sederhanakan untuk hitungan; kasus Q tanpa akar nyata → domain seluruh real; kasus faktor bersama memunculkan titik lepas (subbab B); kebiasaan: menyebut titik-titik gugur saat menyajikan penyederhanaan.
- **Definisi & notasi:** fungsi rasional; faktor bersama; fungsi ekuivalen pada domain.
- **Rumus & prosedur:** rumus: D = ℝ \ {akar Q}; prosedur: daftar akar Q → D → (opsional) sederhanakan untuk perhitungan → tetap laporkan titik gugur.
- **Contoh & latihan:** tulis domain lalu sederhanakan (dengan tetap menyebut titik gugurnya): (x² − 9)/(x − 3); (x² + 4x + 4)/(x + 2); tunjukkan f(x) = x (setelah penyederhanaan) dan aturan awalnya tidak sama pada x = 3; sebutkan penyebutan domain pada jawaban akhir butir kedua.
- **Batas & asumsi:** real; penyederhanaan tidak pernah mengubah daftar domain awal.
- **Keterkaitan:** memakai Bab 1E dan Bab 2B.

</details>

<details>
<summary><strong>B. Titik lepas dan asimptot tegak</strong></summary>

**Catatan:** Ketika penyebut nol di c, bandingkan pangkat faktor (x−c) pada pembilang dan penyebut. Pembilang yang juga nol belum cukup untuk menyimpulkan titik lepas: setelah faktor bersama dibatalkan, penyebut yang masih nol menghasilkan asimptot tegak; jika faktor penyebut habis tercoret, fungsi asal tetap berlubang di c.

**Brief:**
- **Tujuan:** Pembaca membedakan titik lepas dari asimptot tegak dan menuliskan masing-masing dengan tepat.
- **Poin bahasan:** untuk akar penyebut c, faktorkan P=(x−c)^mP₁ dan Q=(x−c)^nQ₁ dengan P₁(c),Q₁(c)≠0 (P tidak identik nol): m<n → faktor penyebut tersisa dan ada asimptot tegak x=c; m≥n → setelah penyederhanaan penyebut tidak lagi nol di c, sehingga fungsi asal memiliki titik lepas di (c,R(c)), dengan R=P/Q setelah faktor bersama dibatalkan; bila P≡0, setiap akar Q menjadi titik lepas pada tinggi 0; jumlah garis asimptot tegak berbeda tidak melebihi jumlah akar real Q berbeda yang tersisa setelah pencoretan (paling banyak deg Q); verifikasi: bandingkan domain asli dengan pecahan yang sudah disederhanakan.
- **Definisi & notasi:** titik lepas (hole); asimptot tegak.
- **Rumus & prosedur:** rumus: untuk tiap akar real c dari Q, bandingkan pangkat faktor (x−c) pada P dan Q; pangkat penyebut lebih besar memberi asimptot tegak, sedangkan pangkat pembilang sekurangnya sama memberi titik lepas; prosedur: faktorkan → coret faktor bersama → klasifikasikan → tulis koordinat atau garisnya.
- **Contoh & latihan:** klasifikasi tiap titik: (x − 1)/(x − 4); (x² − 4)/(x − 2) (titik lepas di 2 — koordinat lengkapnya); (x + 3)/(x² − 9) (dua akar penyebut — klasifikasi masing-masing); gambar kasar f(x) = 1/(x + 2) dengan asimptotnya.
- **Batas & asumsi:** tanpa limit analitis — klasifikasi memakai pemfaktoran dan pencoretan; asimptot tegak hanya pada akar penyebut yang masih tersisa setelah penyederhanaan.
- **Keterkaitan:** domain (Bab 2) kini terbaca juga di gambar; lanjut ke asimptot mendatar.

</details>

<details>
<summary><strong>C. Asimptot mendatar: tiga kasus derajat</strong></summary>

**Catatan:** Nilai fungsi rasional pada x yang jauh (besar) ditentukan perbandingan derajat pembilang dan penyebut: derajat penyebut lebih tinggi → mendekati nol, derajat sama → mendekati perbandingan koefisien pimpinan, derajat pembilang lebih tinggi → tidak punya asimptot mendatar (menjauh terus); tiga kasus inilah yang sering tertukar menjadi anggapan "selalu nol".

**Brief:**
- **Tujuan:** Pembaca menentukan asimptot mendatar fungsi rasional dari derajat dan koefisien pimpinan.
- **Poin bahasan:** tiga kasus (deg P = n, deg Q = m): n < m → y = 0; n = m → y = aₙ/bₘ (perbandingan pimpinan); n > m → tidak ada asimptot mendatar (mungkin ada miring — subbab D); alasan informal yang sah: pada x besar, suku pangkat tertinggi mendominasi (tanpa pernyataan limit formal); menulis asimptot sebagai garis y = c; pemeriksaan cepat: derajat dulu, baru koefisien; jangan tertukar dengan asimptot tegak (vertikal vs mendatar); kasus f(x) = 1/x²: mendatar y = 0 dari sisi mana pun.
- **Definisi & notasi:** asimptot mendatar; derajat dominan.
- **Rumus & prosedur:** rumus: n < m → y = 0; n = m → y = a/b; n > m → tidak ada; prosedur: tulis derajat → pilih kasus → tulis garisnya.
- **Contoh & latihan:** sebutkan asimptot mendatar (atau tidak ada): (2x + 1)/(x² − 5); (3x² + 2)/(x² − x − 6); (x³ + 1)/(x + 1); bandingkan (2x + 1)/(x² − 5) dengan (2x² + 1)/(x² − 5) (kasusnya berbeda apa).
- **Batas & asumsi:** tanpa limit formal — penentuan dari koefisien dan derajat; P dan Q polinomial nyata.
- **Keterkaitan:** dibaca bersama tegak saat menggambar (Bab 6E).
- **Kesalahan umum:** menjawab y = 0 untuk semua fungsi rasional — asimptot mendatar ditentukan perbandingan derajat; bila derajat pembilang sama dengan penyebut, garisnya y = perbandingan koefisien pimpinan (contoh (3x² + 2)/(x² − x − 6) → y = 3), dan bila derajat pembilang lebih tinggi, sama sekali tidak ada asimptot mendatar.

</details>

<details>
<summary><strong>D. Asimptot miring (kasus satu langkah)</strong></summary>

**Catatan:** Bila derajat pembilang tepat satu lebih tinggi dari penyebut, gambar menjauh mengikuti garis serong — asimptot miring — yang diperoleh tanpa teknik khusus: pembagian polinomial kasar (atau pembacaan dua koefisien pertama) menghasilkan bentuk y = mx + c; subbab hanya memuat kasus satu langkah ini, cukup untuk membaca grafik buku.

**Brief:**
- **Tujuan:** Pembaca menemukan asimptot miring pada kasus derajat pembilang = penyebut + 1.
- **Poin bahasan:** syarat: n = m + 1; cara 1: bagi P dengan Q → hasil bagi = mx + c (garisnya); cara 2: ekspansi dua suku pertama bila bentuk sederhana; mengapa bisa: sisa pembagian berderajat lebih rendah dari Q, perannya menuju nol di ujung (penjelasan informal, bukan limit); menulis garis y = mx + c; dikombinasikan: satu fungsi boleh punya tegak + mendatar, atau tegak + miring; tidak ada asimptot miring untuk n ≤ m (kembali ke subbab C); verifikasi: uji titik jauh (mis. x = 100) — nilai mendekati garis.
- **Definisi & notasi:** asimptot miring; pembagian polinomial.
- **Rumus & prosedur:** rumus: hasil bagi P ÷ Q = mx + c → asimptot y = mx + c; prosedur: cocokkan syarat derajat → bagi → tulis garis.
- **Contoh & latihan:** cari asimptot miring: (x² + 1)/(x − 1); (2x² − 3x + 1)/(x − 2); tentukan lebih dulu kasus derajatnya lalu sebutkan hasil baginya; sebutkan mengapa (x² + 1)/(x − 1) tidak punya asimptot mendatar.
- **Batas & asumsi:** hanya kasus n = m + 1; kasus selanjutnya tidak dipakai pada gambar buku ini.
- **Keterkaitan:** melengkapi Bab 6C untuk penggambaran.

</details>

<details>
<summary><strong>E. Menggambar kasar fungsi rasional</strong></summary>

**Catatan:** Seluruh alat kini dirangkai menjadi satu resep lima langkah: domain dan titik gugur, potong kedua sumbu, klasifikasi asimptot tegak, asimptot mendatar/miring, lalu satu titik uji pada tiap daerah — gambar kasar yang benar lebih dihargai daripada gambar cantik yang membantah aturannya.

**Brief:**
- **Tujuan:** Pembaca menggambar fungsi rasional kasar yang konsisten dengan seluruh temuannya.
- **Poin bahasan:** resep: (1) domain + titik gugur; (2) potong-y (f(0)) dan potong-x (pembilang = 0); (3) asimptot tegak dari penyebut; (4) mendatar/miring dari derajat; (5) satu titik uji per daerah (sisi kiri-kanan tiap tegak) untuk menentukan di mana kurva berada; konsistensi: kurva tidak boleh menyeberangi asimptot tegak; titik lepas = lingkaran kosong; mengapa titik uji diperlukan: sisi kiri dan kanan tegak bisa berbeda tanda; verifikasi akhir: tiga temuan dicek terhadap gambar.
- **Definisi & notasi:** resep lima langkah; daerah antar-asimptot.
- **Rumus & prosedur:** prosedur: lima langkah berurutan → gambar → cocokkan dengan 2 titik hitung.
- **Contoh & latihan:** gambar kasar: f(x) = (x − 1)/(x − 3) (dua daerah — titik uji mana); f(x) = x/(x² − 4) (dua tegak — berapa daerah); f(x) = (x² + 1)/(x − 1) (miring — uji satu titik); periksa gambar yang sudah ada: temukan satu benturan antara temuan dan kurva (titik lepas yang dijadikan tegak, atau sebaliknya).
- **Batas & asumsi:** gambar kasar tanpa analisis turunan; titik uji cukup satu per daerah.
- **Keterkaitan:** memakai Bab 6A–D penuh; siap untuk komposisi (Bab 9–10).

</details>

<details>
<summary><strong>F. Latihan fungsi rasional</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang mengganti-ganti yang ditanya — domain, klasifikasi titik, asimptot mendatar, asimptot miring, sampai gambar kasar — agar pembaca berlatih memilih alat, bukan menghafal urutan resep.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir rasional campuran dengan alat yang tepat per butir.
- **Poin bahasan:** peta alat: domain → Bab 2; titik gugur vs tegak → uji P(c); mendatar → perbandingan derajat; miring → syarat n = m + 1 + bagi; gambar → resep lima langkah; kebiasaan: tulis dulu derajat P dan Q sebelum memilih jawaban; konsistensi silang: asimptot tegak tidak dilewati kurva; verifikasi: satu titik dihitung vs dibaca dari gambar; setiap jawaban menyebut jenis garis (tegak/mendatar/miring) dengan persamaannya.
- **Definisi & notasi:** seluruh perangkat Bab 6; kriteria selesai: klasifikasi tepat + persamaan garis ditulis + gambar konsisten.
- **Rumus & prosedur:** prosedur per butir: tulis derajat + akar → pilih alat → hitung → verifikasi.
- **Contoh & latihan:** enam butir: (1) domain f(x) = (2x)/(x² − 1) + titik mana yang gugur; (2) klasifikasi tiap akar penyebut: (x² − 4)/(x² − 4x + 4); (3) asimptot mendatar: (x² + 7)/(3x² − 2); (4) asimptot miring: (x² − x)/(x − 3) (cocokkan syarat derajatnya dulu); (5) gambar kasar (x + 1)/(x − 2) lengkap dengan satu titik uji tiap daerah; (6) f(x) = 5/(x − 1) + 2: tulis sebagai satu pecahan lalu sebutkan tegak dan mendatarnya (apakah hasilnya konsisten dengan bentuk aslinya).
- **Batas & asumsi:** seluruh P, Q polinomial nyata; tanpa limit formal; miring hanya kasus satu langkah.
- **Keterkaitan:** menutup rasional; Bab 7 memindahkan pemeriksaan nilai ke fungsi nilai mutlak.

</details>
</details>
<details>
<summary><strong>Bab 7: Fungsi nilai mutlak dan fungsi bertitik belah</strong></summary>

**Catatan:** Nilai mutlak memaksa aturan menjadi dua cabang tergantung tanda masukannya, dan dari sinilah muncul keluarga fungsi bertitik belah — aturan yang sengaja ditulis per-daerah; bab ini membedah pembacaan dua cabang itu, grafiknya, serta persamaan yang melibatkannya, semuanya dengan menautkannya ke pertidaksamaan nilai mutlak yang sudah dikuasai.

<details>
<summary><strong>A. Nilai mutlak dan dua cabang aturan</strong></summary>

**Catatan:** |x| berarti jarak x dari nol — dan untuk perhitungan ia dipecah menjadi dua aturan: x sendiri bila non-negatif, −x bila negatif; kebiasaan menulis dua cabang inilah yang mengubah ekspresi bermutlak menjadi fungsi aljabar biasa yang siap digambar dan diselesaikan.

**Brief:**
- **Tujuan:** Pembaca memecah nilai mutlak menjadi dua cabang aturan dan memakainya mengevaluasi.
- **Poin bahasan:** definisi jarak: |x| ≥ 0, |0| = 0; definisi pecahan: |x| = x untuk x ≥ 0, = −x untuk x < 0; evaluasi: |−7| = 7 dan |3| = 3 (dua cabang teruji); sifat: |x| = |−x|, |x|² = x², |x·y| = |x|·|y| (dipakai, bukan dihafal); f(x) = |x| sebagai fungsi: domain real, rentang ≥ 0; fungsi |f(x)| dengan f apa pun: cabang mengikuti tanda f(x), bukan tanda x (perhatian khusus); kebiasaan: menghapus mutlak dengan menyebut kondisi cabangnya.
- **Definisi & notasi:** nilai mutlak; definisi dua cabang; jarak di garis bilangan.
- **Rumus & prosedur:** rumus: |u| = u bila u ≥ 0; = −u bila u < 0; prosedur: tentukan tanda isi mutlak → pilih cabang → sederhanakan.
- **Contoh & latihan:** tulis pecahan dua cabang dari f(x) = |x − 3|; hitung f(−1), f(5) untuk f(x) = |2x + 1|; sebutkan isi mana yang tidak pernah negatif pada f(x) = |x| + 4 (apa implikasinya bagi rentang); bandingkan |−2| + |3| dengan |−2 + 3| (kapan jumlah mutlak boleh dibuka satu per satu).
- **Batas & asumsi:** real; pembukaan mutlak pada penjumlahan hanya sah bila tanda isinya diketahui.
- **Keterkaitan:** pertidaksamaan mutlak Buku 04; grafik → subbab B.

</details>

<details>
<summary><strong>B. Grafik nilai mutlak dan transformasinya</strong></summary>

**Catatan:** Grafik f(x) = |x| berbentuk V dengan puncak di asal, dan seluruh transformasi Bab 5 berlaku utuh di atasnya — yang perlu dilatih adalah membaca bentuk V hasil penyuntingan (ke mana puncak, apakah tertukar arah) langsung dari aturan, tanpa menggambar ulang dari senarai.

**Brief:**
- **Tujuan:** Pembaca menggambar dan membaca grafik fungsi mutlak hasil transformasi.
- **Poin bahasan:** bentuk dasar: V, puncak (0, 0), dua lengan menaik simetris; puncak baru dibaca dari nol dalam |x − h| + k: puncak di (h, k); pantulan tegak: −|x| → V terbalik (puncak tetap di tempatnya); skala: a|x| mempercuram kedua lengan; sifat simetri: simetris terhadap x = h (sumbu puncak) — pengantar genap-ganjil (Bab 9); membaca domain/rentang dari bentuk (seluruh real / ≥ k); pemeriksaan: titik puncak wajib memuaskan aturan.
- **Definisi & notasi:** bentuk dasar V; sumbu simetri mutlak.
- **Rumus & prosedur:** rumus: f(x) = a|x − h| + k → puncak (h, k); prosedur: identifikasi a, h, k → tandai puncak → ambil satu titik di tiap lengan → gambar.
- **Contoh & latihan:** gambar dan sebutkan puncak: |x − 2| + 1; −|x + 3| + 5; 2|x| − 4 (potong-x-nya); dari gambar V dengan puncak (4, −1) lalu lengan kanan melewati (5, 0): tulis aturannya; tentukan tanda f(x) = |x| − |x − 6| pada x = 10 (positif atau negatif).
- **Batas & asumsi:** transformasi memakai aturan Bab 5 tanpa perubahan; tanpa turunan.
- **Keterkaitan:** langsung dari Bab 5; simetri → Bab 9.

</details>

<details>
<summary><strong>C. Fungsi bertitik belah</strong></summary>

**Catatan:** Fungsi bertitik belah menulis ATURAN BERBEDA pada tiap daerah masukan — kasus klasiknya dua cabang mutlak, tetapi bentuknya bebas (konstanta di satu daerah, garis di daerah lain); keterampilan utamanya membaca aturan per daerah dengan benar, termasuk menangani batas daerah yang termasuk atau tidak.

**Brief:**
- **Tujuan:** Pembaca membaca, mengevaluasi, dan menggambar fungsi bertitik belah.
- **Poin bahasan:** membaca notasi: syarat di bawah tiap aturan menentukan daerahnya; mengevaluasi: pilih daerah dulu, baru aturan (contoh f(2) pada daerah x < 1 memakai aturan daerah itu, bukan yang terlihat di depan); batas daerah: tanda ≤/< menentukan titik termasuk atau terbuka (kembali ke konvensi grafik); mengevaluasi di titik batas: dua aturan wajib menghasilkan nilai sama agar grafik menyambung (bila beda → langkah terputus: lingkaran terbuka/tertutup); menggambar: tiap daerah digambar pada kotaknya lalu diperiksa kesambungan; hubungan dengan mutlak: f(x) = |x| = dua cabang linear.
- **Definisi & notasi:** fungsi bertitik belah; daerah definisi; titik batas.
- **Rumus & prosedur:** prosedur evaluasi: cocokkan x ke daerah → pakai aturan daerah → hitung; prosedur gambar: gambar tiap cabang di daerahnya → tandai titik batas (buka/tutup) → cek kesambungan.
- **Contoh & latihan:** dari f(x) = { x + 1 bila x < 0; x² + 1 bila x ≥ 0 }: hitung f(−2), f(0), f(3); gambar f(x) = { 2 bila x ≤ 1; x bila x > 1 } (bersambung atau tidak di x = 1 — cek); tulis f(x) = |x − 1| sebagai fungsi bertitik belah (cabangnya apa saja).
- **Batas & asumsi:** daerah disebut eksplisit dalam soal; nilai batas mengikuti tanda yang tertulis.
- **Keterkaitan:** memakai cabang mutlak subbab A; kait grafik Bab 3B.

</details>

<details>
<summary><strong>D. Membaca persamaan nilai mutlak melalui grafik</strong></summary>

**Catatan:** Fokusnya grafik h(x) = |f(x)| dan perpotongannya dengan garis y = c, bukan penurunan ulang algoritme aljabar nilai mutlak.

**Brief:**
- **Tujuan:** Pembaca membaca solusi persamaan dan pertidaksamaan nilai mutlak dari grafik h(x) = |f(x)|.
- **Poin bahasan:** pantulkan bagian grafik f di bawah sumbu-x; potong grafik h dengan y = c; untuk pertidaksamaan baca bagian di bawah/atas garis; c < 0 tidak berpotongan dengan h.
- **Definisi & notasi:** h(x) = |f(x)|; solusi adalah absis titik potong grafik h dengan y = c, bukan titik potong grafik f saja.
- **Rumus & prosedur:** sketsa f → pantulkan bagian negatif → gambar garis y = c → baca absis atau interval → verifikasi pada fungsi asal.
- **Contoh & latihan:** gunakan h(x) = |2x − 6|: garis y = 4 memotong pada x = 1 dan x = 5; y = 0 pada x = 3; y = −2 tidak memotong. Baca h(x) < 4 sebagai 1 < x < 5.
- **Batas & asumsi:** hanya pembacaan grafik fungsi real; prosedur penyelesaian aljabar nilai mutlak dirujuk ke Buku 04 Bab 9–11, tidak diturunkan ulang.
- **Keterkaitan:** memakai transformasi grafik Bab 7; verifikasi aljabar cukup merujuk Buku 04.

</details>

<details>
<summary><strong>E. Latihan mutlak dan bertitik belah</strong></summary>

**Catatan:** Bab ditutup dengan enam butir campuran — memecah cabang, menggambar V hasil transformasi, mengevaluasi bertitik belah, sampai persamaan dua-jalur — dengan format tetap: daftar daerah/aturan dulu, baru eksekusi, tutup dengan cek titik.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir mutlak-bertitik belah dengan disiplin cabang dan cek.
- **Poin bahasan:** rangkaian per butir: kenali wujud (mutlak langsung / bertitik belah / persamaan) → tulis cabang + daerahnya → kerjakan per daerah → gabung hasil → cek titik batas dan domain; kesalahan paling sering: memakai aturan cabang yang salah daerah; menandai lingkaran terbuka pada perpotongan aturan yang tidak menyambung; persamaan: cek ulang seluruh kandidat; gambar: puncak V dulu baru titik pendukung.
- **Definisi & notasi:** seluruh perangkat Bab 7; kriteria selesai: cabang benar + daerah benar + cek lolos.
- **Rumus & prosedur:** prosedur: daftar cabang → eksekusi → saring → cek.
- **Contoh & latihan:** enam butir: (1) tulis dua cabang f(x) = |3x + 6| lalu gambar; (2) dari fungsi bertitik belah tiga daerah (konstanta–linier–konstanta): hitung nilai di tiap daerah dan di dua titik batas; (3) gambar −2|x − 1| + 6 (puncak dan potong-x); (4) selesaikan |x² − 9| = 0 dan |x² − 9| = 16 (bandingkan jumlah akarnya); (5) baca fungsi bertitik belah dari gambar: satu garis datar lalu menaik — tulis aturan per daerahnya; (6) tentukan b agar |x − b| = 3 memiliki penyelesaian x = −1 dan x = 7 (kesesuaian dua jalur).
- **Batas & asumsi:** seluruh real kecuali dinyatakan; tanpa turunan.
- **Keterkaitan:** menutup mutlak; Bab 8 menangani akar sebagai fungsi.

</details>
</details>

<details>
<summary><strong>Bab 8: Fungsi akar</strong></summary>

**Catatan:** Akar kuadrat adalah operasi aljabar terakhir yang belum berbentuk fungsi di buku ini — dan tiga hal dibangun di sini: domainnya (kembali ke radikand), grafiknya (kurva setengah parabola yang dimulai dari titik ujung), serta hubungannya dengan nilai mutlak dan kuadrat yang menjelaskan mengapa fungsinya tidak bisa dibalik utuh.

<details>
<summary><strong>A. Fungsi akar: domain dan bentuk dasar</strong></summary>

**Catatan:** Untuk a≠0, f(x)=√(ax+b) hanya terdefinisi pada sisi yang memenuhi ax+b≥0; grafik bermula pada titik saat radikand nol dan memanjang satu arah, dengan rentang [0,∞) yang tak terbatas ke atas. Jika a=0, fungsi konstan bila b≥0 dan domainnya kosong bila b<0.

**Brief:**
- **Tujuan:** Pembaca menentukan domain, rentang, dan titik ujung fungsi akar kuadrat.
- **Poin bahasan:** untuk a≠0: domain {x: ax+b≥0} (selesaikan di Bab 2C), rentang [0,∞), dan titik ujung terjadi saat ax+b=0; untuk a=0: bila b≥0 fungsi konstan dengan rentang {√b}, sedangkan bila b<0 domain kosong; contoh dasar: f(x) = √(x − 4): domain [4, ∞), titik ujung (4, 0), nilai f(8) = 2; membedakan √x (fungsi, satu hasil) dari y² = x (relasi dua cabang — subbab C); sederhana √(ax + b) dengan memindahkan b lalu a (transformasi bertahap — Bab 5); kebiasaan: tulis domain pada setiap jawaban.
- **Definisi & notasi:** fungsi akar kuadrat; titik ujung (awal).
- **Rumus & prosedur:** rumus: D={x∈ℝ: ax+b≥0}; bila a≠0, R=[0,∞); bila a=0 dan b≥0, R={√b}; bila a=0 dan b<0, D=∅; prosedur: selesaikan syarat → tentukan ujung bila ada → pilih titik pendukung → gambar.
- **Contoh & latihan:** tentukan D, R, titik ujung: √(x + 5); √(3 − x) (arah ketidaksamaannya berubah); hitung f(13) untuk f(x) = √(2x − 5); tunjukkan f(x) = −√x tidak lagi memenuhi kisaran hasil akar (apa yang berubah pada rentangnya).
- **Batas & asumsi:** real; akar kuadrat utama (indeks ganjil cukup disinggung sebagai kelainan).
- **Keterkaitan:** domain Bab 2C; transformasi → Bab 5.

</details>

<details>
<summary><strong>B. √(x²), |x|, dan sifat akar yang menipu</strong></summary>

**Catatan:** Dua kesalahan klasik berpangkal pada rumus yang tampak sepele: √(x²) bukan x melainkan |x|, dan √(a·b) tidak selalu boleh dibelah bebas bila isinya bisa negatif; subbab memasang ketiga peringatan itu dengan contoh yang membuat kesalahannya langsung terlihat.

**Brief:**
- **Tujuan:** Pembaca memakai sifat akar dengan syaratnya dan menghindari pembukaan palsu.
- **Poin bahasan:** √(x²) = |x| (bukan x) — bukti: x = −3 → √9 = 3 ≠ −3; kapan √(x²) = x: bila x ≥ 0 (cabang sesuai Bab 7A); sifat √(a·b) = √a·√b hanya untuk a, b ≥ 0 (bukti kasus gagal: a = b = −1 → sisi kiri √(1) = 1, sedangkan √(−1)·√(−1) tidak terdefinisi real — syarat ini tidak boleh dilepas); √(a²) = |a| untuk bilangan apa pun; √(x² + y²) TIDAK terbelah (ringan sebagai penutup); kaitan: f(x) = √(x²) dan f(x) = |x| adalah fungsi yang sama persis (domain, rentang, nilai) — konfirmasi melalui Bab 1E; kebiasaan: bungkus hasil kuadrat dengan mutlak bila tanda masukan belum diketahui.
- **Definisi & notasi:** identitas √(x²) = |x|; syarat pemisahan akar hasil kali.
- **Rumus & prosedur:** rumus: √(x²) = |x|; √(a·b) = √a·√b ⇔ a, b ≥ 0; prosedur: sebelum memisahkan akar hasil kali, periksa tanda kedua faktornya → bila tidak diketahui, pakai |…|.
- **Contoh & latihan:** sederhanakan: √(x²) untuk x < 0; √((x − 2)²) untuk seluruh real (tulis bentuk akhirnya); hitung √(9)·√(4) dan bandingkan dengan √(36); tunjukkan dengan x = −5 mengapa √(x²) = x gagal; apakah √(x² + 6x + 9) = x + 3 untuk seluruh real (uji dua nilai).
- **Batas & asumsi:** seluruh langkah di atas di atas real; syarat tanda selalu diperiksa sebelum memisahkan akar hasil kali.
- **Keterkaitan:** memakai Bab 7A; menutup lubang pada Bab 4D (bentuk akar kuadrat).

</details>

<details>
<summary><strong>C. Akar sebagai setengah parabola</strong></summary>

**Catatan:** Hubungan fungsi akar dan kuadrat dibedah di sini: y = √u adalah bagian atas dari y² = u — kurva parabola yang dibelah dua pada sumbu-datarnya — sehingga seluruh sifat (titik ujung, simetri parabola yang tersisa) bisa dipinjam, sementara bagian bawah ditolak karena melanggar syarat fungsi.

**Brief:**
- **Tujuan:** Pembaca menggambar √(ax² + bx + c) ringan dan memahami pembagian dua-bagian ini.
- **Poin bahasan:** y = x² (parabola utuh) vs y = √x (hanya kuadran I — titik (a², a) terpetakan balik); mengapa y² = x bukan fungsi (uji tegak — dua hasil untuk x > 0) dan bagaimana √x menyelamatkannya (hanya cabang ≥ 0); √(x²) = |x| memotong parabola menjadi dua lengan — jembatan ke Bab 7B; menggambar √(f(x)) dengan f kuadrat: domain = tempat f ≥ 0, lalu ikuti bentuknya; batas domain terletak pada akar real f bila ada; bila f selalu positif pada seluruh real, tidak ada titik ujung hingga (kait B05); pemeriksaan: nilai hasil tidak pernah negatif pada gambar; hati-hati: √(pembilang/penyebut) tidak otomatis terbelah (syarat ≥ 0 per bagian).
- **Definisi & notasi:** cabang atas parabola; relasi vs fungsi akar.
- **Rumus & prosedur:** rumus: y = √u ⇔ y ≥ 0 dan y² = u; prosedur: tentukan tempat f ≥ 0 → titik ujung (akar f) → beberapa titik → gambar (hanya di atas).
- **Contoh & latihan:** gambar f(x)=√(4−x²) pada daerahnya (setengah lingkaran atas berjari-jari 2; domain diperoleh dari 4−x²≥0, yaitu [−2,2]); gambarkan y = √x lalu tandai titik (9, 3) dan (16, 4); mengapa y = −√x justru menghasilkan setengah parabola bawah; tentukan domain f(x) = √(x² − x) lalu sebutkan titik ujungnya.
- **Batas & asumsi:** hanya akar kuadrat; penggambaran memakai titik dan sifat (tanpa analisis kurva lanjut).
- **Keterkaitan:** menghubungkan B05 (akar polinomial) dengan grafik; invers parsial → Bab 13.

</details>

<details>
<summary><strong>D. Domain, rentang, dan titik kunci dari grafik akar</strong></summary>

**Catatan:** Untuk fungsi akar, ketiga bacaan grafik memakai pola yang sama dan murah: ujung kurva menandai batas domain, kisaran tegak yang tersentuh menandai rentang, dan potong sumbu tetap dihitung dari aturan — subbab melatih ketiganya pada satu gambar sekaligus, termasuk ketika akar membungkus pecahan.

**Brief:**
- **Tujuan:** Pembaca menurunkan D, R, dan titik potong dari grafik fungsi akar.
- **Poin bahasan:** domain: mulai dari titik ujung (ke mana kurva berjalan); rentang: dari tinggi terendah ke tertinggi yang tersentuh (untuk √… utama: mulai 0 ke atas); potong-x: akar pembungkus = 0 (cek juga ke domain); potong-y: f(0) bila 0 di domain; kasus akar membungkus pecahan: domain = irisan (syarat ≥ 0 dan penyebut ≠ 0) — gambar mungkin terputus; titik lepas pada pecahan di bawah akar: hati-hati (nilai mendekati, tidak terdefinisi); verifikasi: dua titik dihitung vs dibaca; menulis simpulan dengan ketiga komponen.
- **Definisi & notasi:** bacaan ujung-kurva; tiga komponen simpulan grafis.
- **Rumus & prosedur:** prosedur: temukan titik ujung → D dari kondisi akar → R dari tegaknya kurva → hitung potong → verifikasi 2 titik.
- **Contoh & latihan:** dari aturan f(x) = √(x + 3) − 1: sebutkan D, R, titik ujung, potong-y; dari gambar akar dengan ujung (2, 0) yang naik ke kanan: tulis D dan R; f(x)=1/√(x−1): tentukan domain dan rentang dengan menyelesaikan y=1/√(x−1) untuk sembarang y>0.
- **Batas & asumsi:** tanpa turunan; gambar dibaca dari sifat akar.
- **Keterkaitan:** merangkum Bab 2 + Bab 8A pada satu gambar.

</details>

<details>
<summary><strong>E. Latihan fungsi akar</strong></summary>

**Catatan:** Bab ditutup dengan enam butir yang bergerak dari perhitungan sampai gambar: menentukan domain-rentang, menyederhanakan sifat akar, menulis relasi-vs-fungsi, dan menggambar titik ujung — semuanya dengan penutup wajib: nilai hasil tidak pernah negatif dan domain selalu disebut.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir fungsi akar dengan dua pemeriksaan wajib (D dan tanda hasil).
- **Poin bahasan:** rangkaian per butir: syarat radikand → D → titik ujung → 1–2 titik → R → gambar bila diminta; sifat √(x²) dipakai saat masukan tidak pasti; kasus pecahan di bawah akar (dua syarat); kasus √(−x) (domain di kiri nol — arah ketidaksamaan terbalik); menolak hasil negatif pada √ … hasil; verifikasi: titik ujung wajib memuaskan aturan.
- **Definisi & notasi:** seluruh perangkat Bab 8; kriteria selesai: syarat + ujung + rentang konsisten.
- **Rumus & prosedur:** prosedur: syarat → ujung → titik → simpulkan → verifikasi.
- **Contoh & latihan:** enam butir: (1) D dan R f(x) = √(x); (2) D dan titik ujung f(x) = √(−x + 9); (3) sederhanakan √((2x − 6)²) untuk seluruh real (hasil dalam |…|); (4) gambar f(x) = √x − 2 pada x ≥ 0 (titik ujung dan potong-y-nya); (5) f(x) = √(x² − 4): domainnya dua rentang — tulis (kait akar polinomial Buku 05); (6) buktikan dengan dua titik bahwa g(x) = √(x) dan h(x) = −√(x) tidak pernah berbagi nilai non-nol (kapan mereka berpotongan).
- **Batas & asumsi:** real; √ = akar kuadrat utama; tanpa turunan.
- **Keterkaitan:** menutup keluarga akar; Bab 9 memeriksa simetri f(−x).

</details>
</details>
<details>
<summary><strong>Bab 9: Sifat genap, ganjil, dan simetri grafik</strong></summary>

**Catatan:** Menyubstitusi −x ke dalam aturan membuka satu pemeriksaan simetri yang murah: bila hasilnya kembali persis seperti semula, grafiknya cermin di sumbu tegak (genap); bila hasilnya berlawanan tanda, grafiknya berputar di titik asal (ganjil); bila keduanya tidak terjadi, tidak ada simetri — dan subbab-subbab berikut membangun ketiga kesimpulan itu beserta kegunaannya menghitung tanpa rumus penuh.

<details>
<summary><strong>A. Uji substitusi −x</strong></summary>

**Catatan:** Uji genap-ganjil dimulai dari satu langkah hitung yang selalu sama: tulis f(−x), sederhanakan, lalu bandingkan dengan f(x) dan −f(x) — bukan dengan melihat gambar, karena gambar hanya menjadi konfirmasi; subbab melatih membaca hasil bandingan itu tanpa tergesa menyimpulkan.

**Brief:**
- **Tujuan:** Pembaca menjalankan uji f(−x) dan menempatkan hasilnya ke salah satu dari tiga kategori.
- **Poin bahasan:** langkah: ganti seluruh x dengan −x → sederhanakan → bandingkan; tiga hasil: = f(x) → genap; = −f(x) → ganjil; = keduanya tidak → tidak genap dan tidak ganjil; contoh paling jujur: f(x) = x + 1 (f(−x) = −x + 1 — tidak sama dengan x + 1 maupun −x − 1); kesalahan membaca: menganggap f(−x) ≠ f(x) otomatis berarti ganjil (bisa saja keduanya tidak); menampilkan bandingan secara berurutan agar tidak tertukar; verifikasi grafis opsional: cocokkan dengan gambar bila ada.
- **Definisi & notasi:** uji genap-ganjil; substitusi −x.
- **Rumus & prosedur:** prosedur: f(−x) → sederhanakan → cocokkan dengan f(x) dan −f(x) → kategorikan.
- **Contoh & latihan:** jalankan uji pada: f(x) = x² + 3; f(x) = x³ − x; f(x) = x² + x; f(x) = 1/x² (sederhanakan dulu — hasilnya apa); nyatakan bahwa fungsi konstanta nol memenuhi kedua syarat sekaligus (fungsi 0 — kategorinya apa).
- **Batas & asumsi:** seluruh x dan −x berada di domain (syarat awal: domain simetris terhadap 0 — subbab D).
- **Keterkaitan:** memakai evaluasi Bab 1C; grafik konfirmasi → Bab 3.

</details>

<details>
<summary><strong>B. Fungsi genap: cermin pada sumbu tegak</strong></summary>

**Catatan:** Fungsi genap memenuhi f(−x) = f(x) — nilainya sama di dua titik yang berselisih tanda — dan konsekuensi grafisnya persis cermin terhadap sumbu-tegak: apa pun yang terjadi di kanan, ada salinan identik di kiri; contoh klasiknya memuat x², |x|, dan fungsi konstan.

**Brief:**
- **Tujuan:** Pembaca mengenali fungsi genap, membuktikannya dengan uji, dan memakai simetri-nya.
- **Poin bahasan:** definisi: f(−x) = f(x) untuk semua x di domain; syarat domain: bila x ada maka −x juga ada (domain simetris); sifat grafis: cermin terhadap sumbu-tegak; contoh: x², |x|, x² + 5, konstan; pemanfaatan hitung: f(−3) = f(3) bila f genap (tanpa substitusi penuh); fungsi genap + ganjil ≠ otomatis genap (penjumlahan tidak dijamin); membaca gambar: bagian kiri adalah bayangan kanan; kasus domain tidak simetris → tidak layak disebut genap (contoh f(x) = x² dengan domain [0, ∞) — hati-hati).
- **Definisi & notasi:** fungsi genap; simetri sumbu-tegak; domain simetris.
- **Rumus & prosedur:** rumus: f(−x) = f(x); prosedur: cek domain simetris → uji substitusi → simpulkan → (opsional) konfirmasi gambar.
- **Contoh & latihan:** buktikan genap: f(x) = 2x² − 1; f(x) = |x| + x²; manfaatkan f genap dengan f(4) = 9: tulis f(−4); tunjukkan f(x) = x² dengan D = [0, 2) tidak memenuhi syarat domain simetris (apa yang hilang).
- **Batas & asumsi:** seluruh klaim disertai syarat domain simetris.
- **Keterkaitan:** konfirmasi visual ada pada sumbu simetri parabola (Bab 4C) dan bentuk V mutlak (Bab 7B).

</details>

<details>
<summary><strong>C. Fungsi ganjil: putaran di titik asal</strong></summary>

**Catatan:** Fungsi ganjil memenuhi f(−x) = −f(x): nilai di dua titik berselisih-tanda saling berlawanan — dan pada gambar ini berarti simetri putar 180° terhadap titik asal: kuadran I bertukar dengan kuadran III; x³, x, dan 1/x adalah anggota keluarganya.

**Brief:**
- **Tujuan:** Pembaca membuktikan sifat ganjil dan membaca implikasi grafis dan hitungnya.
- **Poin bahasan:** definisi: f(−x) = −f(x); syarat domain sama: simetris terhadap 0; sifat grafis: simetri pusat di asal (putar setengah lingkaran); contoh: x, x³, 1/x, x + 1/x (terbukti dari −x − 1/x = −(x + 1/x)); pemanfaatan: f(−5) = −f(5); hal yang tertukar: tanda negatif ada di HASIL fungsi, bukan di definisi "ganjil" sebagai bilangan genap-ganjil; fungsi ganjil selalu bernilai 0 di x = 0 bila 0 di domainnya (f(0) = −f(0) → f(0) = 0); implikasi grafis untuk potong asal; bandingkan dengan genap (subbab B) dalam satu senarai perbandingan.
- **Definisi & notasi:** fungsi ganjil; simetri pusat asal.
- **Rumus & prosedur:** rumus: f(−x) = −f(x); prosedur: uji substitusi → pastikan domain simetris → simpulkan → konfirmasi gambar.
- **Contoh & latihan:** buktikan ganjil: f(x) = x³; f(x) = 1/x (domainnya real kecuali 0 — putuskan simetri atau tidak); hitung f(−2) bila f ganjil dan f(2) = 11; jelaskan mengapa f(0) wajib nol bila 0 di domain dan f ganjil; tentukan kategori f(x) = x³ + 1 (genap, ganjil, atau keduanya tidak — jalankan uji).
- **Batas & asumsi:** tanpa menganggap seluruh fungsi ganjil bernilai nol di asal tanpa syarat domain.
- **Keterkaitan:** kontras langsung dengan subbab B.
- **Kesalahan umum:** tertukar definisi genap dan ganjil saat menghafal — genap: f(−x) = f(x) (nilai IDENTIK); ganjil: f(−x) = −f(x) (nilai BERLAWANAN); akibat salah tempel: fungsi x³ disebut genap karena "pangkatnya ganjil", atau x² disebut ganjil — kategori ditentukan hasil uji substitusi, bukan pangkat terlihat.

</details>

<details>
<summary><strong>D. Klasifikasi campuran dan batas-batasnya</strong></summary>

**Catatan:** Sebagian besar fungsi nyata tidak masuk kategori mana pun — dan subbab ini menegaskan tiga hal: bila kedua uji gagal, jawabannya "tidak genap dan tidak ganjil" (bukan salah satu yang tersisa), domain harus simetris lebih dulu, serta penjumlahan/pengalian genap-ganjil punya pola yang terbatas dan jelas batasnya.

**Brief:**
- **Tujuan:** Pembaca mengklasifikasi fungsi campuran dan menilai klaim sifat dengan syarat lengkap.
- **Poin bahasan:** kategori: genap / ganjil / keduanya tidak; pada domain simetris tak kosong, fungsi yang sekaligus genap dan ganjil bernilai 0 di setiap masukan domain; syarat pra: domain simetris terhadap 0 — tanpa itu uji berhenti; operasi terbatas: genap + genap = genap; ganjil + ganjil = ganjil; genap + ganjil = belum tentu (contoh x² + x); perkalian: genap × genap = genap; ganjil × ganjil = genap; genap × ganjil = ganjil (pola tanda); kasus perkalian dengan fungsi yang tidak termasuk keduanya → hasil tidak dijamin; menulis alasan uji pada setiap klasifikasi; menahan diri dari klasifikasi berdasar wujud aturan saja (subbab A).
- **Definisi & notasi:** tiga kategori; pola operasi genap-ganjil.
- **Rumus & prosedur:** rumus: (f·g)(−x) mengikuti perkalian tanda f(−x)·g(−x); prosedur: uji tiap komponen → terapkan pola → simpulkan.
- **Contoh & latihan:** klasifikasi: f(x) = x⁴ + x²; f(x) = x³ + x; f(x) = x² − x (mengapa keduanya tidak terpenuhi); tentukan kategori x²·|x| (pola perkalian mana yang berlaku); tunjukkan bahwa domain D = (−∞, −1) ∪ (1, ∞) memenuhi syarat simetris sementara D = [−2, 3) tidak.
- **Batas & asumsi:** pola operasi hanya untuk fungsi yang sudah dikategorikan; domain selalu diperiksa.
- **Keterkaitan:** menutup teori genap-ganjil; bekal membaca pola grafik.

</details>

<details>
<summary><strong>E. Latihan simetri</strong></summary>

**Catatan:** Bab ditutup dengan enam butir: membuktikan sifat, memanfaatkannya menghitung, membaca simetri dari gambar, sampai mengecek domain — format jawabannya selalu berpasangan: hasil uji substitusi, lalu kalimat simpulan yang menyebut syarat domainnya.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir simetri dengan uji dan syarat lengkap.
- **Poin bahasan:** rangkaian: cek domain simetris → uji f(−x) → cocokkan ke definisi → simpulkan → (bila diminta) konfirmasi gambar; pemanfaatan hitung: f(−a) dari f(a) pada fungsi terkategori; membaca gambar: cermin sumbu-tegak vs putaran asal — uji dua titik; membangun fungsi ganjil dari satu aturan parsial (f(3) = 7 dan f ganjil → f(−3) = −7); kasus 0 tidak di domain → tidak ada kontradiksi pada ganjil; konsistensi: simpulan menyebut kategori DAN syarat.
- **Definisi & notasi:** seluruh perangkat Bab 9; kriteria selesai: uji tertulis + domain dicek + simpulan kategori benar.
- **Rumus & prosedur:** prosedur per butir: domain → substitusi → kategorikan → manfaatkan.
- **Contoh & latihan:** enam butir: (1) buktikan f(x) = x² + 1/x² genap (cek dulu: domainnya simetris atau tidak); (2) klasifikasi: f(x) = x⁵ + x³; (3) dari gambar cermin sumbu-tegak: tulis satu pasangan nilai (f(2) = 5 → f(−2)); (4) bila f adalah fungsi ganjil dengan f(2) = 7, tentukan f(−2) (sifat mana yang dipakai); (5) jelaskan mengapa f(x) = x² + c memenuhi f(−1) = f(1) untuk setiap nilai c (uji substitusi mana yang menjelaskan); (6) f(x)=x² pada D=ℝ\ℤ (semua bilangan real yang bukan bilangan bulat) — buktikan D simetris terhadap 0, lalu klasifikasikan f.
- **Batas & asumsi:** seluruh fungsi pada domain simetris kecuali disebut lain.
- **Keterkaitan:** menutup simetri; Bab 10 memakai fungsi-dalam-fungsi.

</details>
</details>

<details>
<summary><strong>Bab 10: Komposisi fungsi</strong></summary>

**Catatan:** Komposisi adalah pemasangan dua mesin: hasil keluar dari g masuk ke dalam f — dan tiga hal yang paling menentukan keberhasilan adalah membaca urutannya dengan benar, menghitung domain hasil pasangan (bukan sekadar gabungan domain), serta kemampuan membedah bentuk akhir kembali menjadi dua mesin terpisah.

<details>
<summary><strong>A. Definisi dan pembacaan (f ∘ g)(x)</strong></summary>

**Catatan:** Notasi (f ∘ g)(x) berarti f(g(x)) — mesin g dijalankan lebih dulu, hasilnya diserahkan ke f — dan urutan baca inilah yang paling menentukan: salah urutan menghasilkan fungsi berbeda meski pasangan hurufnya sama.

**Brief:**
- **Tujuan:** Pembaca menuliskan dan membaca komposisi dua fungsi dengan urutan yang tepat.
- **Poin bahasan:** definisi: (f ∘ g)(x) = f(g(x)) — g dulu, f kemudian; membaca: "f dari g pada x"; tata nama: f ∘ g ≠ g ∘ f umumnya (subbab B); bentuk bergaya f(g(x)) lebih sering dipakai saat menghitung; fungsi dalam fungsi: g(x) menjadi masukan bagi f; menulis ulang bentuk berlapis: f(2x + 1) = komposisi dari mana-mana (f apa, g apa); kasus tiga lapis (ringan): h(f(g(x))) — urutan baca tetap dari dalam; mengganti fungsi induk: dari aturan f(x) = x² + 1 dan g(x) = 2x → (f ∘ g)(x) = (2x)² + 1.
- **Definisi & notasi:** komposisi f ∘ g; fungsi lapis dalam-luar.
- **Rumus & prosedur:** rumus: (f ∘ g)(x) = f(g(x)); prosedur: identifikasi fungsi dalam → substitusi seluruh masukan f dengan aturan g → sederhanakan.
- **Contoh & latihan:** tulis dalam f(g(x)): f(x) = x + 3, g(x) = x²; hitung (f ∘ g)(2) dan (g ∘ f)(2) untuk f(x) = 2x, g(x) = x + 1 (apakah hasilnya sama — catat); bedah: f(g(x)) = √(3x − 5): tentukan f dan g; tulis (f ∘ g ∘ h)(x) sebagai berlapis untuk f(u) = u², g(v) = v + 1, h(x) = 2x.
- **Batas & asumsi:** seluruh substitusi memakai fungsi yang terdefinisi pada titik yang diminta.
- **Keterkaitan:** transformasi f(x + h) adalah komposisi khusus (Bab 5B).

</details>

<details>
<summary><strong>B. Urutan: mengapa komposisi tidak komutatif</strong></summary>

**Catatan:** Mengganti urutan mesin menghasilkan fungsi lain — dan karena pesan inilah yang paling sering terlewat, subbab membuktikannya lewat contoh hitung paling sederhana, lalu menuliskan konsekuensi praktisnya: tanda baca ∘ selalu dibaca dari dalam.

**Brief:**
- **Tujuan:** Pembaca mendemonstrasikan (f ∘ g) ≠ (g ∘ f) dan membaca urutan dari bentuk akhir.
- **Poin bahasan:** bukti hitung: f(x) = 2x, g(x) = x + 1 → (f ∘ g)(x) = 2x + 2 vs (g ∘ f)(x) = 2x + 1 (dua fungsi berbeda pada titik yang sama); kapan kebetulan sama: pasangan khusus (mis. f dan g sama-sama linier tanpa-intersep tertentu — cukup disebut sebagai kebetulan, bukan aturan); membaca bentuk akhir: f(2x + 3) → urutan: linear dulu baru f; dalam penulisan (f ∘ g) = f ∘ g, yang di dalam kurung terpasang pertama; kebiasaan menulis langkah: "g(x) = … lalu f(nilai itu)"; kaitan transformasi: menambah h di dalam adalah komposisi dengan fungsi geser (Bab 5B) — konsistensi pembacaan arah.
- **Definisi & notasi:** sifat tak-komutatif; bacaan dalam-ke-luar.
- **Rumus & prosedur:** rumus: umumnya (f ∘ g)(x) ≠ (g ∘ f)(x); prosedur: hitung dua arah pada satu titik → bandingkan → bila berbeda, urutan yang diperiksa ulang.
- **Contoh & latihan:** hitung dua arah untuk f(x) = x², g(x) = x − 3 pada x = 5 (hasilnya berbeda apa); tulis ulang h(x) = (3x − 1)² sebagai f ∘ g (mana yang jadi g); sebutkan urutan langkah membaca f(g(2x)) dari dalam; buktikan dengan satu titik bahwa komposisi identitas e(x) = x bersifat netral di kiri dan kanan: (e ∘ f) = f = (f ∘ e).
- **Batas & asumsi:** kebetulan sama pada pasangan tertentu tidak mengubah sifat umumnya.
- **Keterkaitan:** menutup urutan; domain → subbab C.
- **Kesalahan umum:** menganggap komposisi dapat ditukar — (f ∘ g) dan (g ∘ f) adalah dua fungsi berbeda pada umumnya; tanda ∘ dibaca dari dalam (g berjalan lebih dulu), dan kesalahan urutan ini baru terlihat saat diuji pada satu titik: untuk f(x) = 2x dan g(x) = x + 1, (f ∘ g)(0) = 2 sementara (g ∘ f)(0) = 1.

</details>

<details>
<summary><strong>C. Evaluasi bertahap</strong></summary>

**Catatan:** Menghitung nilai komposisi di titik dikerjakan dari dalam ke luar dalam dua langkah terpisah — kerjakan g dulu sampai dapat bilangan, baru masukkan bilangan itu ke f — dan kebiasaan menuliskan langkah pertama secara eksplisit inilah yang menekan kesalahan substitusi langsung.

**Brief:**
- **Tujuan:** Pembaca menghitung (f ∘ g)(a) dengan urutan langkah yang tertib.
- **Poin bahasan:** langkah 1: hitung g(a) → dapat bilangan; langkah 2: hitung f(bilangan itu); alternatif salah: menyubstitusi a ke f dulu (hasil berbeda — buktikan pada contoh); menulis dua baris terpisah setiap kali; kasus tiga lapis: nilai dikerjakan berantai (h → f → g) berurutan; kasus hasil berupa ekspresi (bukan angka): (f ∘ g)(x) dikerjakan sebagai aturan; verifikasi: bandingkan dengan pendekatan (f ∘ g)(x) lalu substitusi (bila cepat).
- **Definisi & notasi:** nilai komposisi; langkah berantai.
- **Rumus & prosedur:** rumus: (f ∘ g)(a) = f(g(a)); prosedur: g(a) = b → f(b) = hasil → catat dua langkah.
- **Contoh & latihan:** hitung dengan menulis dua langkah: f(x) = 3x − 1, g(x) = x²: (f ∘ g)(−2) dan (g ∘ f)(2); tiga lapis: f(x) = x + 1, g(x) = 2x, h(x) = x²: (f ∘ g ∘ h)(3); hitung (g ∘ f)(−2) pada butir pertama (apakah sama dengan (f ∘ g)(−2) — catat selisihnya).
- **Batas & asumsi:** seluruh nilai masuk berada di domain mesin terkait.
- **Keterkaitan:** memakai evaluasi Bab 1C dua tingkat.

</details>

<details>
<summary><strong>D. Domain komposisi</strong></summary>

**Catatan:** Domain (f ∘ g) bukan sekadar "semua x yang sah untuk g": yang dibutuhkan adalah x yang sah untuk g DAN hasilnya masuk ke domain f — irisan dua syarat berlapis inilah yang paling sering terlewat, dan subbab melatih menuliskannya sebagai langkah terpisah sebelum mengevaluasi apa pun.

**Brief:**
- **Tujuan:** Pembaca menentukan domain komposisi dengan dua syarat berlapis.
- **Poin bahasan:** syarat 1: x ∈ domain g; syarat 2: g(x) ∈ domain f; hasil: irisan keduanya; contoh klasik: f(x) = 1/x dan g(x) = x − 3 → semua x kecuali yang membuat g(x) = 0 (x = 3) — domain f tidak menolak x mentah, melainkan hasil g; membandingkan D_g dengan D_{f∘g} (bisa sama, bisa lebih sempit); menulis langkah: daftar D_f dan D_g → syarat g(x) ∈ D_f → selesaikan → gabung; kasus dua syarat dengan akar (g(x) = √…): gabungkan dengan D_g; kebiasaan: domain ditulis SETELAH bentuk akhir disederhanakan, tetapi titik yang gugur tetap dicatat.
- **Definisi & notasi:** domain komposisi; syarat berlapis.
- **Rumus & prosedur:** rumus: D_{f∘g} = { x ∈ D_g : g(x) ∈ D_f }; prosedur: D_g → syarat g(x) ∈ D_f → iriskan → tulis.
- **Contoh & latihan:** tentukan domain: f(x) = 1/x, g(x) = x² − 4; f(x) = √x, g(x) = 3 − x; f(x) = 1/√(x), g(x) = x + 2 (syaratnya menumpuk di mana); tulis beda: domain g(x) = x − 3 dengan domain (f ∘ g) bila f(x) = 1/(x − 3).
- **Batas & asumsi:** real; tanpa menyederhanakan yang menghapus titik gugur.
- **Keterkaitan:** memakai Bab 2 penuh; hati-hati Bab 6A (titik gugur).

</details>

<details>
<summary><strong>E. Membedah kembali bentuk komposisi</strong></summary>

**Catatan:** Arah terbaliknya sama penting: diberi bentuk akhir f(g(x)), tugasnya menemukan pasangan f dan g yang sah — dan karena pemecahannya tidak selalu unik, subbab menanam kebiasaan memverifikasi pasangan pilihan dengan menyusun ulang komposisinya.

**Brief:**
- **Tujuan:** Pembaca menemukan f dan g dari sebuah ekspresi berlapis dan memverifikasi hasilnya.
- **Poin bahasan:** strategi lapis: tandai ekspresi INNER paling dalam sebagai g, sisanya sebagai f (dengan masukan berupa kotak); contoh: (3x − 5)⁴ → g = 3x − 5, f = u⁴; tidak unik: (x²)³ bisa g(x) = x² dengan f(u) = u³, ATAU g(x) = x dengan f(u) = u⁶ — dua-duanya sah (pilihan dibebaskan); verifikasi wajib: susun ulang f ∘ g dan cocokkan bentuk awal; mengapa berguna: transformasi (Bab 5) dan invers (Bab 13) keduanya membaca struktur lapis; kasus mutlak dan akar di lapis dalam: g = fungsi akar/mutlak, f lapis luar; kebiasaan: uji titik sebagai cek ringan.
- **Definisi & notasi:** bedah lapis; keunikan tidak dijamin.
- **Rumus & prosedur:** prosedur: tandai bagian dalam → tulis f(u) dan g(x) → susun ulang → cocokkan → (opsional) uji satu titik.
- **Contoh & latihan:** bedah lapis (pilih satu pasangan sah lalu verifikasi): √(2x + 7); |x² − 1| + 4; (5 − 3x)⁻¹ gaya pecahan: 1/(5 − 3x); (x² + 1)⁵; untuk f yang terdefinisi pada nilai x²+1, nyatakan (f∘g)(x) bila g(x)=x²+1 dan sebutkan urutan kedua fungsi.
- **Batas & asumsi:** seluruh pasangan diverifikasi ulang; jawaban tidak diwajibkan unik.
- **Keterkaitan:** bekal invers fungsi Bab 13 (membaca lapis-lapis dari luar).

</details>

<details>
<summary><strong>F. Latihan komposisi</strong></summary>

**Catatan:** Bab ditutup dengan enam butir penuh — menulis, menghitung, menguji urutan, menentukan domain, sampai membedah — dengan disiplin yang sama pada tiap butir: urutan tertulis dulu, dua langkah hitung terlihat, dan domain dinyatakan pada jawaban yang menuntutnya.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir komposisi dua arah termasuk domain.
- **Poin bahasan:** rangkaian: kenali yang ditanya (tulis/hitung/domain/bedah) → jalankan dari dalam ke luar → catat urutan → simpulkan; kasus (f ∘ g) ≠ (g ∘ f) selalu diuji satu titik; domain dua syarat berlapis; verifikasi bedah dengan menyusun ulang; konsistensi nilai: (f ∘ g)(a) vs substitusi pada (f ∘ g)(x) hasil menyederhanaan harus sama; setiap jawaban akhir menyebut fungsi dan domain bila ditanya.
- **Definisi & notasi:** seluruh perangkat Bab 10; kriteria selesai: urutan benar + hitung dua langkah + domain lengkap.
- **Rumus & prosedur:** prosedur: baca → tentukan g dulu → eksekusi → domain → verifikasi.
- **Contoh & latihan:** enam butir: (1) f(x) = x − 4, g(x) = 3x: tulis (f ∘ g) dan (g ∘ f) lalu bandingkan pada x = 2; (2) hitung (f ∘ g)(5) dengan f(x) = x² + 1, g(x) = √(x − 1); (3) domain (f ∘ g) untuk f(x) = 1/(x + 2), g(x) = x²; (4) bedah h(x) = (x + 1)² + 3 menjadi dua lapis lalu verifikasi; (5) bila (f ∘ g)(x) = 2x + 6 dan g(x) = x + 3, tulis aturan f (bedah bentuk); (6) buktikan dengan satu titik bahwa (f ∘ g) ≠ (g ∘ f) untuk f(x) = x² dan g(x) = x + 2.
- **Batas & asumsi:** seluruh nilai dan domain real; jawaban bedah boleh lebih dari satu selama verifikasi lolos.
- **Keterkaitan:** menutup komposisi; Bab 11 memecah rantai untuk kebutuhan tertentu.

</details>
</details>
<details>
<summary><strong>Bab 11: Substitusi lapis: mempercepat ekspresi dan persamaan</strong></summary>

**Catatan:** Ketika sebuah bentuk kecil muncul berulang di dalam ekspresi, komposisi menawarkan jalan pintas: ganti seluruh kemunculan bentuk itu dengan satu simbol baru, kerjakan sebagai masalah biasa, lalu kembalikan — dan bab ini melatih tiga pemakaian nyata (faktorisasi berlapis, persamaan bentuk kuadratik, dan persamaan komposisi) beserta satu batas yang tidak boleh dilanggar: daerah jangkauan simbol pengganti.

<details>
<summary><strong>A. Pola sub-bentuk berulang</strong></summary>

**Catatan:** Banyak ekspresi kompleks sesungguhnya hanya pola sederhana yang sub-bentuknya diwakili satu simbol: (x² + 1)² + 3(x² + 1) + 2 adalah u² + 3u + 2 dengan u = x² + 1 — dan kemampuan mengenali "sub-bentuk yang berulang" adalah keterampilan utama yang dilatih di sini.

**Brief:**
- **Tujuan:** Pembaca mengenali sub-bentuk berulang dan menyederhanakan ekspresi lewat substitusi.
- **Poin bahasan:** mengenali pola: satu ekspresi muncul dua kali atau lebih dengan bentuk persis; langkah: beri nama u = sub-bentuk → tulis ulang dalam u → kerjakan (faktorkan/sederhanakan) → kembalikan u → sederhanakan hasil akhir bila memungkinkan; mengapa mempercepat: faktor tiga suku dlm u langsung terbaca; kebiasaan: menulis "u = …" eksplisit agar kembalian tidak tertukar; kasus sub-bentuk berbeda bentuk tetapi berkaitan (u dan 1/u) — cukup disinggung; verifikasi: kembalikan ke x dan kembangkan satu suku bila ragu.
- **Definisi & notasi:** sub-bentuk; substitusi simbol pengganti.
- **Rumus & prosedur:** prosedur: tandai sub-bentuk → u = … → tulis ulang → sederhanakan → kembalikan.
- **Contoh & latihan:** sederhanakan dengan substitusi: (2x + 3)² + 5(2x + 3) + 6; (x − 3)⁴ − 4(x − 3)² + 4 (faktorkan sebagai bentuk u² − 4u + 4); tentukan sub-bentuk pada 1/(x + 1) + 2(x + 1) (apakah satu bentuk sama).
- **Batas & asumsi:** penggantian hanya mempercepat — bentuk akhir hasil kembalian wajib diperiksa.
- **Keterkaitan:** memakai faktorisasi Buku 05 dalam bentuk baru.

</details>

<details>
<summary><strong>B. Membaca komposisi dari nilai fungsi luar</strong></summary>

**Catatan:** Pengingat substitusi persamaan cukup satu paragraf dengan rujukan Buku 03 Bab 16C. Materi inti di sini adalah pengangkatan nilai fungsi luar menjadi himpunan prapeta pada domain fungsi dalam.

**Brief:**
- **Tujuan:** Pembaca menentukan prapeta nilai melalui komposisi dengan memanfaatkan informasi fungsi yang sudah tersedia.
- **Poin bahasan:** gunakan himpunan prapeta fungsi luar yang diberikan; iris dengan rentang g; kembalikan ke domain g; simpulkan banyak masukan yang sah tanpa mengulang algoritme kuadrat.
- **Definisi & notasi:** prapeta h⁻¹({k}) berarti himpunan {x : h(x) = k}, bukan klaim bahwa fungsi invers selalu ada; h = F∘g.
- **Rumus & prosedur:** diberikan {u : F(u) = k} → iris dengan R_g → cari {x dalam D_g : g(x) berada dalam himpunan itu} → verifikasi nilai komposisi.
- **Contoh & latihan:** diberikan F⁻¹({0}) = {−2, 1, 4}, g(x) = x + 1 dengan D_g = [0, 2]. Rentang g = [1, 3] menyisakan u = 1, sehingga (F∘g)(x) = 0 hanya pada x = 0; tidak perlu mencari rumus F.
- **Batas & asumsi:** prosedur substitusi persamaan utama: Buku 03 Bab 16C; tidak mengulang contoh kuadrat dalam bentuk linear atau x². Fokus informasi rentang dan prapeta komposisi.
- **Keterkaitan:** memakai komposisi Bab 10; pemeriksaan rentang dilanjutkan pada Bab 11D.

</details>

<details>
<summary><strong>C. Persamaan komposisi: dari luar ke dalam</strong></summary>

**Catatan:** Persamaan (f ∘ g)(x) = c diselesaikan dengan MEMBALIK urutan langkah: dari nilai c di luar, kembalikan ke f lebih dulu (f(u)=c → cari nilai masukan u), baru pecahkan g(x) = nilai itu — urutan balik inilah kebalikan dari evaluasi Bab 10C, dan tertukarnya membuat langkah dikerjakan berputar.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan persamaan komposisi dengan urutan balik yang benar.
- **Poin bahasan:** urutan evaluasi: g dulu → f; urutan penyelesaian: f dulu (dari hasil ke isi) → g; contoh bersih: f(u) = u + 5, g(x) = 3x: f(g(x)) = 11 → g(x) = 6 → x = 2; alternatif salah: menyelesaikan g(x) = 11 lebih dulu (hasil berbeda — buktikan); menulis dua langkah eksplisit seperti kebalikan dari langkah berantai; verifikasi: substitusi balik ke (f ∘ g)(x) = c; kasus f tidak dapat dibalik utuh — tentukan dulu nilai unik yang diizinkan (syarat satu-satu → Bab 12; cukup pakai kasus langsung); kait domain: x hasil akhir wajib di domain g dan nilai tengah di domain f.
- **Definisi & notasi:** urutan balik komposisi; persamaan komposisi.
- **Rumus & prosedur:** rumus: bila c∈R_f dan f satu-satu, f(g(x))=c memberi g(x)=f⁻¹(c); selesaikan persamaan itu untuk semua x∈D_g; prosedur: penggal luar → balik f → pecahkan g → verifikasi + domain.
- **Contoh & latihan:** selesaikan: f(x) = 2x, g(x) = x − 4 dengan (f ∘ g)(x) = 10; f(x) = x² (x ≥ 0), g(x) = x + 3 dengan (f ∘ g)(x) = 16 (dua langkah balik); hitung cepat tanpa membalik: bila g(5) = 2 dan f(2) = 11, berapa (f ∘ g)(5) (latihan urutan maju dulu sebagai pembanding).
- **Batas & asumsi:** penggalaman luar hanya sah bila nilai dijangkau f (kasus langsung pada butir); verifikasi wajib.
- **Keterkaitan:** gerbang langsung ke syarat invers (Bab 12).

</details>

<details>
<summary><strong>D. Rentang fungsi dalam sebagai penyaring prapeta</strong></summary>

**Catatan:** Rentang fungsi dalam menentukan nilai antara yang mungkin dicapai. Analisis ini dilakukan sebelum membuka kembali persamaan sehingga keluaran fungsi dan domain tetap menjadi fokus.

**Brief:**
- **Tujuan:** Pembaca menghitung rentang fungsi dalam pada domain yang dinyatakan dan menggunakannya untuk menyaring nilai antara.
- **Poin bahasan:** domain eksplisit mengubah rentang; u = x² − 2x = (x − 1)² − 1; nilai antara di luar rentang tidak mempunyai prapeta; inversi setiap nilai yang lolos harus tetap dalam domain awal.
- **Definisi & notasi:** D_g — domain g; R_g — rentang g; D_u = R_g untuk variabel antara.
- **Rumus & prosedur:** tentukan R_g → terima kandidat u yang termasuk R_g → cari prapeta di D_g → verifikasi komposisi; metode penyelesaian substitusi cukup dirujuk.
- **Contoh & latihan:** untuk g(x) = x² − 2x pada D_g = [0, 3], R_g = [−1, 3]. Pada g(x)² = 4g(x), kandidat antara yang diberikan {0, 4} menyisakan u = 0, sehingga x = 0 atau 2; u = 4 ditolak sebelum pencarian prapeta. Bandingkan jika domain g diperluas menjadi ℝ: u = 4 kini tercapai.
- **Batas & asumsi:** tidak menurunkan ulang prosedur persamaan kuadrat; prosedur lengkap Buku 03 Bab 16B–16C. Bukan contoh kuadratkan persamaan akar Bab 14 Buku 03.
- **Keterkaitan:** menggunakan bentuk puncak Bab 4C dan pengangkatan prapeta Bab 11B.

</details>

<details>
<summary><strong>E. Latihan substitusi lapis</strong></summary>

**Catatan:** Enam tugas menguji representasi fungsi berlapis, informasi yang dapat disimpulkan dari rentang, dan domain yang harus dipertahankan. Metode penyelesaian persamaan tidak diturunkan ulang.

**Brief:**
- **Tujuan:** Pembaca memisahkan dua sub-bentuk, menentukan pembatas komposisi, dan menilai kecukupan informasi fungsi.
- **Poin bahasan:** identifikasi lapisan fungsi; bedakan menyederhanakan ekspresi dan mencari prapeta; gunakan rentang yang diberikan; pertahankan domain ketika ekspresi setara disederhanakan; verifikasi klaim dua fungsi sama pada domain yang dinyatakan.
- **Definisi & notasi:** seluruh perangkat Bab 11; kriteria selesai: u dideklarasikan + rentang disebut + hasil tersaring.
- **Rumus & prosedur:** prosedur per butir: u → sederhanakan/selesaikan → kembalikan → saring → cek.
- **Contoh & latihan:** enam tugas: (1) tulis H(x) = (x² − 2x)² − 3(x² − 2x) + 2 sebagai F∘g tanpa mencari akar; (2) untuk h(x) = √(x + 1) + 1/(x − 2), sebutkan dua sub-bentuk dan domain bersama [−1, ∞) \ {2}; (3) jika R_g = [0, 2] dan F⁻¹({5}) = {−1, 1, 3}, tentukan nilai antara yang mungkin dan jelaskan mengapa rumus/domain g masih diperlukan untuk mendapatkan x; (4) untuk F(u) = 3u + 1 dan g(x) = x² pada x > 0, tentukan rentang H = F∘g dan prapeta {28}; (5) bandingkan H(x) = (x² − 1)/(x − 1) dengan K(x) = x + 1, termasuk domain dan titik lubang; (6) untuk g(x) = (x − 1)² pada [0, 2], jelaskan mengapa nilai antara u = 2 tidak tercapai.
- **Batas & asumsi:** fokus komposisi, domain, rentang, dan prapeta; penyelesaian aljabar dirujuk ke Buku 03, bukan dijelaskan ulang.
- **Keterkaitan:** menutup teknik; Bab 12 membalik pemetaan itu sendiri.

</details>
</details>

<details>
<summary><strong>Bab 12: Invers fungsi: syarat dan sifat</strong></summary>

**Catatan:** Invers berarti membalikkan arah pemetaan — setiap hasil dikembalikan ke masukan asalnya — tetapi balikan itu hanya menjadi FUNGSI bila setiap hasil menunjuk tepat satu masukan; bab ini membangun seluruh teori di atas satu syarat (satu-satu), sepasang konsekuensi (domain-rentang bertukar), dan satu alat bantu visual (cerminan terhadap garis y = x).

<details>
<summary><strong>A. Membalik pemetaan dan notasi f⁻¹</strong></summary>

**Catatan:** Bila f memetakan a ke b, inversnya memetakan b kembali ke a — tukar posisi masukan dan hasil — dan notasi f⁻¹ dibaca "f invers", BUKAN "satu per f": kesalahan bacaan ini begitu mendarah daging sehingga subbab memasangnya di baris pertama sebelum lanjut ke syarat.

**Brief:**
- **Tujuan:** Pembaca memahami pembalikan pemetaan dan membaca notasi f⁻¹ dengan benar.
- **Poin bahasan:** contoh konkret: f memetakan 2 → 7; invers memetakan 7 → 2; pasangan terbalik: (a, b) ↔ (b, a); NOTASI: f⁻¹(x) dibaca "f invers dari x" — bukan 1/f(x); perbedaan nyata: f(x) = 2x → f⁻¹(x) = x/2, sementara 1/f(x) = 1/(2x) (dua fungsi berbeda — buktikan pada satu titik); kapan balikan itu sendiri layak disebut fungsi → subbab B; domain dan rentang bertukar → subbab C; kebiasaan: bila ditanya "invers", selalu sebutkan arah pemetaan yang dibalik.
- **Definisi & notasi:** fungsi invers; pasangan terbalik; pembacaan f⁻¹.
- **Rumus & prosedur:** rumus: f(a) = b ⇔ f⁻¹(b) = a; prosedur: tulis pasangan f → tukar tiap pasangan → periksa apakah hasilnya fungsi (B).
- **Contoh & latihan:** dari himpunan pasangan {(1, 3), (2, 5), (4, 7)}: tulis pemetaan balikannya; bandingkan f⁻¹ dan 1/f untuk f(x) = 3x pada x = 6 (dua angka berbeda — hitung); bila f(10) = 4 dan f mempunyai invers, tulis pernyataan balikannya tanpa menghitung lain.
- **Batas & asumsi:** pembalikan yang diuji "layak fungsi" baru diberi nama f⁻¹ (lanjut B).
- **Keterkaitan:** uji fungsi Bab 3B dipakai ulang dengan syarat lebih ketat.

</details>

<details>
<summary><strong>B. Syarat satu-satu dan mengapa kuadrat gagal</strong></summary>

**Catatan:** Invers menjadi fungsi bila setiap nilai hasil yang tercapai berasal dari paling banyak satu masukan. Pada grafik, uji garis datar (horizontal) memotong kurva paling banyak sekali; secara aljabar, f(x₁)=f(x₂) harus memaksa x₁=x₂. Fungsi kuadrat pada seluruh real gagal karena masukan berbeda dapat memberi hasil sama, dan pembatasan domain menjadi cara menyelamatkannya.

**Brief:**
- **Tujuan:** Pembaca menilai fungsi satu-satu dan mengenali kegagalan umumnya.
- **Poin bahasan:** definisi satu-satu: x₁ ≠ x₂ ⇒ f(x₁) ≠ f(x₂); uji grafis satu-satu: setiap garis datar (horizontal) memotong grafik paling banyak sekali; kegagalan klasik: f(x) = x² pada seluruh real → 3 dan −3 sama-sama memetakan ke 9 (balikannya butuh memilih); juga gagal: fungsi konstan pada domain dengan setidaknya dua masukan (semua masukan menghasilkan nilai sama); cakupan buku cukup pada syarat satu-satu — invers dipakai pada rentang hasil f (domain hasil = rentang f) tanpa syarat tambahan; pengecekan langkah: daftar dua masukan yang diduga "menyatu" lalu hitung; penting: syarat ini soal SIFAT, bukan soal bentuk aturan — x³ satu-satu, x⁴ tidak.
- **Definisi & notasi:** fungsi satu-satu (injektif); pasangan masukan berbeda dengan hasil sama sebagai contoh penyangkal.
- **Rumus & prosedur:** satu-satu ⇔ untuk semua x₁, x₂ dalam domain, f(x₁) = f(x₂) mengakibatkan x₁ = x₂. Buktikan implikasi untuk masukan sembarang secara aljabar, atau gunakan grafik eksak dengan uji garis datar: setiap garis datar memotong paling banyak sekali. Satu pasangan berbeda dengan hasil sama cukup menyangkal; beberapa pasangan numerik tidak membuktikan satu-satu.
- **Contoh & latihan:** putuskan satu-satu: f(x) = 3x − 1; f(x) = x² pada seluruh real; f(x) = x³; f(x) = |x|; f(x) = x² dengan D = {x : x ≥ 0} (pembatasan menyelamatkan — mengapa); tulis dua masukan sebagai bukti gagal untuk fungsi konstan f(x) = 5.
- **Batas & asumsi:** cakupan buku: cukup syarat satu-satu; pemenuhan lain tidak diminta.
- **Keterkaitan:** uji fungsi Bab 3B; penyelamatan kuadrat → Bab 12E dan Bab 13F.
- **Kesalahan umum:** menganggap setiap fungsi memiliki invers — balikan sebuah fungsi hanya menjadi fungsi bila aslinya satu-satu; f(x) = x² pada seluruh real menghasilkan balikan yang menuntut dua masukan untuk 9 (dari 3 dan −3), sehingga f⁻¹ tidak terdefinisi sebagai fungsi tanpa membatasi domain lebih dulu.

</details>

<details>
<summary><strong>C. Domain dan rentang bertukar posisi</strong></summary>

**Catatan:** Bila f:A→B satu-satu, balikannya terdefinisi sebagai fungsi f⁻¹:R_f→A. Rentang f adalah bagian dari B; jika f tidak mencapai seluruh B, nilai di B\R_f bukan domain f⁻¹. Karena pasangan masukan-hasil bertukar, D_{f⁻¹}=R_f dan R_{f⁻¹}=D_f.

**Brief:**
- **Tujuan:** Pembaca menuliskan domain dan rentang f⁻¹ langsung dari f tanpa membalik aturan lebih dulu.
- **Poin bahasan:** kaidah: bila f:A→B satu-satu, f⁻¹:R_f→D_f dengan R_f⊆B; nilai B di luar R_f tidak termasuk domain invers; D_{f⁻¹}=R_f; R_{f⁻¹}=D_f; implikasi: nilai yang mustahil bagi f menjadi masukan mustahil bagi f⁻¹; mengecek kesesuaian: bila ditanya f⁻¹(9) sedangkan 9 di luar R_f → tidak terdefinisi (jawaban tegas, bukan dibiarkan); contoh senarai pasangan: D dibaca dari komponen pertama dan R dari komponen kedua; contoh aturan: rentang f dihitung dulu (Bab 2E) → itulah domain f⁻¹; kesalahan lazim: menyalin D_f sebagai D_{f⁻¹} padahal yang bertukar adalah D dengan R; verifikasi: ketiga himpunan ditulis pada satu lembar sebelum menghitung balikan.
- **Definisi & notasi:** pemetaan balik f: A → B; pertukaran D–R.
- **Rumus & prosedur:** rumus: D_{f⁻¹}=R_f; R_{f⁻¹}=D_f; prosedur: tulis D_f, R_f → tukar → gunakan untuk uji terdefinisi.
- **Contoh & latihan:** dari f: {1, 2, 3} → {4, 5}: putuskan apakah mungkin satu-satu (bandingkan jumlah masukan dan hasil); dari f dengan D = {2, 4, 6}, R = {1, 3, 5} satu-satu: tulis D dan R balikannya; f(x) = 2x + 3 dengan D = seluruh real: apa D dan R f⁻¹ (hitung R lewat sifat linier); tentukan apakah f⁻¹(100) terdefinisi bila f(x) = √(x − 1) (R_f-nya apa).
- **Batas & asumsi:** syarat satu-satu dari subbab B tetap berdiri; pertukaran berlaku sebelum perhitungan.
- **Keterkaitan:** rentang f sudah dibangun Bab 2E.
- **Kesalahan umum:** menyalin domain f sebagai domain f⁻¹ — yang bertukar adalah D dan R: bila f(x) = 2x + 3 didefinisikan pada seluruh real, f⁻¹(x) = (x − 3)/2 juga domainnya seluruh real KARENA rentang f seluruh real; tetapi bila domain f hanya [0, ∞), f⁻¹ hanya terdefinisi pada [3, ∞) (rentang f), bukan di seluruh real.

</details>

<details>
<summary><strong>D. Sifat identitas balikan</strong></summary>

**Catatan:** Pasangan f dan f⁻¹ saling mengembalikan: menerapkan f lalu f⁻¹ membawa kembali ke masukan semula, dan begitu pula sebaliknya — dua pernyataan identitas ini menjadi alat verifikasi paling andal: hasil sebuah perhitungan invers diuji dengan menyusun komposisinya, dan bila identitasnya lulus, hitungannya sah.

**Brief:**
- **Tujuan:** Pembaca memakai f⁻¹(f(x)) = x dan f(f⁻¹(x)) = x sebagai verifikasi dan pemahaman.
- **Poin bahasan:** dua identitas: f⁻¹(f(x)) = x untuk x di D_f; f(f⁻¹(x)) = x untuk x di D_{f⁻¹}; arti: balikan membatalkan langkah (bukan invers aritmetika 1/f); kait urutan balik Bab 11C: f(g(x)) = c diselesaikan dengan f⁻¹ bila f satu-satu di situ; verifikasi wajib: komposisi dua arah + cocokkan aturan, D, dan R; kasus identitas: f(x) = x (inversnya dirinya sendiri); tidak boleh: memeriksa hanya satu arah (kanan saja) — keduanya dilakukan; menuliskan komposisi pada ekspresi, bukan pada nama saja.
- **Definisi & notasi:** identitas balikan; pembatalan komposisi.
- **Rumus & prosedur:** rumus: f⁻¹ ∘ f = id pada D_f; f ∘ f⁻¹ = id pada D_{f⁻¹}; prosedur: hitung balikan → susun dua arah → cocokkan domain → simpulkan.
- **Contoh & latihan:** verifikasi (hitung dua arah) untuk f(x) = 4x − 7 dengan f⁻¹(x) = (x + 7)/4; periksa titik: f(2) = 1 dan f⁻¹(1) = 2 (dua arah kembali); sebutkan mengapa f(x) = x³ dan f⁻¹(x) = ∛x memenuhi kedua identitas pada seluruh real; temukan satu kesalahan klasik: seseorang hanya memeriksa f⁻¹(f(5)) dan menyimpulkan benar — apa yang belum diperiksa.
- **Batas & asumsi:** identitas berlaku pada daerah masing-masing (domain yang tepat disebut).
- **Keterkaitan:** memakai komposisi Bab 10 sepenuhnya.

</details>

<details>
<summary><strong>E. Membatasi domain: menyelamatkan fungsi tak-satu-satu</strong></summary>

**Catatan:** Kuadrat yang tadinya gagal menjadi satu-satu bila domain dibatasi pada salah satu sisi titik puncak. Memilih cabang kiri atau kanan membuat setiap nilai hasil menunjuk satu masukan; subbab menyiapkan prosedur membangun invers pada Bab 13.

**Brief:**
- **Tujuan:** Pembaca menyusun fungsi satu-satu lewat pembatasan domain dan menuliskan balikannya secara konseptual.
- **Poin bahasan:** masalah: x² gagal karena dua cabang bertemu; solusi: potong di sumbu simetri x = h → dua kandidat: [h, ∞) atau (−∞, h]; tiap potongan menjadi fungsi berbeda dengan invers berbeda — sebutkan cabangnya dalam jawaban; kasus mutlak: |x| diselamatkan dengan memotong di puncak (sama prinsip); rentang kuadrat: y≥k bila a>0 dan y≤k bila a<0; memeriksa ulang satu-satu setelah dipotong (dua titik baru mustahil berbagi hasil); konsekuensi: invers memilih ± akar sesuai cabang (ingat √ = cabang non-negatif — kait Bab 8A); penulisan lengkap: sertakan domain/range hasil pemotongan.
- **Definisi & notasi:** domain terpotong; cabang terpilih.
- **Rumus & prosedur:** rumus: f(x) = x² pada [0, ∞) → satu-satu; pada (−∞, 0] → satu-satu; prosedur: tentukan sumbu simetri → pilih cabang → uji satu-satu → (Bab 13 membangun aturannya).
- **Contoh & latihan:** tentukan potongan yang membuat f(x) = x² − 4x + 4 satu-satu (dua pilihan rentang — tulis keduanya); |x − 3| pada x ≥ 3 vs x ≤ 3 (mana yang bernilai murni naik); mengapa f(x) = x³ tidak perlu dipotong (bedakan dari kuadrat); tulis fungsi terpotong dari parabola dengan puncak (−2, 1) yang hanya berada di sisi kiri.
- **Batas & asumsi:** pemilihan cabang selalu dinyatakan eksplisit; tanpa turunan (pemisah = sumbu simetri).
- **Keterkaitan:** masuk ke prosedur membangun Bab 13A dan latihan cabang Bab 13F.

</details>

<details>
<summary><strong>F. Invers pada gambar: cerminan y = x</strong></summary>

**Catatan:** Balikan sebuah fungsi bergambar adalah pantulan terhadap garis y = x — pasangan (a, b) menjadi (b, a) — dan seluruh teori subbab sebelumnya dapat dibaca ulang dari gambar: satu-satu diuji dengan garis datar: tiap garis horizontal memotong kurva paling banyak sekali, cerminan tetap menjadi fungsi hanya bila aslinya sudah satu-satu.

**Brief:**
- **Tujuan:** Pembaca membaca invers dari grafik dan memverifikasi sifatnya secara visual.
- **Poin bahasan:** pantulan y = x: (a, b) → (b, a) (garis ini berupa cermin 45° — sumbu datar dan tegak berskala sama); garis y = x sendiri adalah fungsi yang invers-nya dirinya (titik-titik di garis itu tidak berpindah); membaca domain-rentang dari dua gambar: D hasil = R asli (terkonfirmasi visual); pantulan garis lurus miring (contoh y = 2x + 1 → bayangan menyeberang); memeriksa titik: ambil satu titik asli, tukar koordinatnya, pastikan ada di gambar hasil; kapan pantulan berhenti menjadi fungsi: bila aslinya tak satu-satu (uji tegak pada gambar hasil); menuliskan pasangan titik penting (potong sumbu) sebelum dan sesudah.
- **Definisi & notasi:** cerminan terhadap y = x; grafik balikan.
- **Rumus & prosedur:** rumus: (a, b) ∈ grafik f ⇔ (b, a) ∈ grafik f⁻¹; prosedur: tandai 3 titik asli → tukar koordinat → titik-titik hasil → sambung pantulan → uji tegak.
- **Contoh & latihan:** dari grafik f melalui (0, −2) dan (1, 1): gambar pantulan lalu tulis dua titik hasilnya; tukar koordinat titik (2, −2): hasilnya (−2, 2) — simpulkan bahwa garis y = −x terpantulkan ke dirinya sendiri sebagai garis meski tiap titiknya bertukar pasangan; gambar kasar y = 2x + 1 dan bayangannya; pada gambar hasil, temukan satu garis tegak yang memotong dua kurva dan simpulkan apakah aslinya satu-satu.
- **Batas & asumsi:** skala sumbu sama agar pantulan 45° terjaga; gambar disediakan/digambar sendiri.
- **Keterkaitan:** menutup teori invers; Bab 13 membangun aturannya secara aljabar.

</details>

<details>
<summary><strong>G. Latihan syarat dan sifat invers</strong></summary>

**Catatan:** Bab ditutup dengan enam butir lintas-sifat — menilai balikan layak-fungsi, menukar domain-rentang, memakai identitas, sampai membaca pantulan — dengan format tetap: syarat diperiksa dulu, himpunan disebut, baru balikan ditulis.

**Brief:**
- **Tujuan:** Pembaca menuntaskan enam butir teori invers dengan urutan periksa-syarat yang disiplin.
- **Poin bahasan:** urutan wajib: (1) apakah f fungsi; (2) apakah satu-satu (atau domain dipotong dulu); (3) tulis D dan R balikannya; (4) baru bicara aturan/invers; kasus "balikan tidak terdefinisi sebagai fungsi" → jawaban dijelaskan dengan temuan dua-masukan; identitas dipakai sebagai verifikasi; cerminan dipakai untuk membaca; penulisan pasangan: f(a) = b ⇔ f⁻¹(b) = a pada setiap jawaban; konsistensi: domain selalu ikut tertulis.
- **Definisi & notasi:** seluruh perangkat Bab 12; kriteria selesai: syarat + D/R + aturan (bila ada) lengkap.
- **Rumus & prosedur:** prosedur per butir: periksa satu-satu → tukar D/R → eksekusi → verifikasi identitas.
- **Contoh & latihan:** enam butir: (1) balik pasangan {(0, 1), (1, 3), (3, 8)} — putuskan layak fungsi atau tidak, lalu tulis D/R hasil; (2) f(x) = 5 − 2x: mengapa satu-satu, dan apa D/R f⁻¹ sebelum mencari aturannya; (3) f(x) = x² dengan D = [0, ∞): uji satu-satu lalu tentukan f⁻¹(16) dari pasangan konsep; (4) verifikasi f(x) = (x − 1)/3 dengan f⁻¹(x) = 3x + 1 (dua arah); (5) baca dua titik bayangan dari titik (−2, 5) setelah cerminan y = x; (6) f(x) = |x − 4|: jelaskan mengapa invers gagal, lalu tulis domain potongan yang menyelamatkannya (dua pilihan).
- **Batas & asumsi:** tanpa menyebut istilah di luar buku; seluruh balikan diverifikasi.
- **Keterkaitan:** menutup teori; Bab 13 menurunkan prosedur aljabar.

</details>
</details>

<details>
<summary><strong>Bab 13: Menentukan rumus invers secara aljabar</strong></summary>

**Catatan:** Teori invers sudah menetapkan kapan balikan layak menjadi fungsi; bab ini mengubah syarat itu menjadi prosedur hitung yang dapat diulang: tulis relasi, tukar peran masukan-hasil, selesaikan untuk masukan baru, lalu catat domain dan rentangnya. Tiga keluarga wakil—linier, pecahan sederhana, dan akar—dipilih karena masing-masing memperlihatkan satu langkah khas tanpa keluar dari fungsi aljabar real.

<details>
<summary><strong>A. Prosedur tukar masukan dan hasil</strong></summary>

**Catatan:** Rumus invers dicari dengan memperlakukan y = f(x) sebagai persamaan dua variabel: tukar x dengan y, selesaikan persamaan baru untuk y, lalu tulis hasilnya sebagai f⁻¹(x). Sebelum mulai, pastikan cabang yang dipakai satu-satu; bila penyelesaian memberi dua cabang, fungsi asal perlu dibatasi dahulu.

**Brief:**
- **Tujuan:** Pembaca menerapkan prosedur aljabar untuk menurunkan rumus invers dan menyebutkan syarat cabangnya.
- **Poin bahasan:** langkah berurutan: tulis y = f(x) beserta domain → tukar x dan y → selesaikan untuk y → beri nama hasil f⁻¹(x) → tukar domain dan rentang; periksa bahwa persamaan hasil memberi satu nilai y untuk setiap masukan yang diizinkan; bila muncul tanda ±, tentukan cabang dari rentang fungsi asal; beda antara menukar huruf dalam persamaan dan menukar pasangan (a,b) pada pemetaan; verifikasi singkat dengan dua identitas komposisi Bab 12D.
- **Definisi & notasi:** relasi invers; rumus fungsi invers; domain dan rentang asal.
- **Rumus & prosedur:** jika y = f(x), relasi balik diperoleh dari x = f(y); prosedur: deklarasikan domain → tukar x,y → isolasi y → tulis rumus dan domain invers → verifikasi.
- **Contoh & latihan:** mulai dari y = 3x − 4, tukar variabel dan isolasi y; mulai dari y = √(x + 1) + 2, tukar variabel dan catat syarat pada kedua sisi sebelum menguadratkan; untuk y = x² pada seluruh real, jelaskan mengapa muncul dua cabang dan mengapa itu belum menjadi rumus fungsi invers.
- **Batas & asumsi:** semua fungsi bernilai real; satu-satu dan pemilihan domain mengikuti Bab 12.
- **Keterkaitan:** menurunkan secara aljabar balikan yang syaratnya dibahas di Bab 12.

</details>

<details>
<summary><strong>B. Invers fungsi linier</strong></summary>

**Catatan:** Untuk f(x) = mx + c dengan m ≠ 0, persamaan dapat selalu diisolasi satu langkah: x = (y − c)/m. Bentuk ini memberi invers pada seluruh real ketika domain asal seluruh real; kasus m = 0 justru fungsi konstan dan gagal satu-satu, sehingga tidak boleh dimasukkan ke rumus pembagian.

**Brief:**
- **Tujuan:** Pembaca menghitung invers fungsi linier dan membedakan kasus kemiringan nol.
- **Poin bahasan:** dari y = mx + c, tukar x,y lalu isolasi; rumus hasil f⁻¹(x) = (x − c)/m hanya untuk m ≠ 0; bila m = 0, fungsi konstan pada domain real dan tidak punya invers sebagai fungsi; domain dan rentang saling bertukar—untuk m ≠ 0 pada seluruh real, keduanya tetap seluruh real; memeriksa dengan menyusun f(f⁻¹(x)) dan f⁻¹(f(x)); tanda c berubah saat mengisolasi, bukan dibagi bersama m secara keliru.
- **Definisi & notasi:** fungsi linier berkemiringan tak nol; invers linier.
- **Rumus & prosedur:** y = mx + c → x = my + c setelah pertukaran → y = (x − c)/m; prosedur: cek m ≠ 0 → tukar → isolasi → verifikasi dua komposisi.
- **Contoh & latihan:** cari invers f(x) = 3x − 4 beserta domain dan rentangnya; cari invers g(x) = −2x + 5 lalu uji kedua komposisi; nyatakan apakah h(x) = 7 mempunyai invers fungsi pada domain real dan berikan alasan satu-satu.
- **Batas & asumsi:** domain asal seluruh real, kecuali soal menyatakan pembatasan lain.
- **Keterkaitan:** contoh terbersih untuk prosedur Bab 13A dan identitas Bab 12D.

</details>

<details>
<summary><strong>C. Invers pecahan sederhana</strong></summary>

**Catatan:** Pada f(x) = a + b/(x − h) dengan b ≠ 0, pembalikan memerlukan dua catatan domain: x = h dilarang bagi fungsi asal, sedangkan nilai a tidak pernah tercapai dan karena itu dilarang bagi masukan invers. Menukar variabel tanpa ikut menukar kedua batas ini menghasilkan rumus yang tampak benar tetapi domainnya salah.

**Brief:**
- **Tujuan:** Pembaca menemukan invers pecahan sederhana sambil menukar nilai terlarang dan rentang secara tepat.
- **Poin bahasan:** fungsi asal terdefinisi untuk x ≠ h dan hasilnya tidak pernah a; susun y = a + b/(x − h), pindahkan a, balik pecahan, lalu isolasi x; rumus invers f⁻¹(x) = h + b/(x − a), dengan domain x ≠ a dan rentang keluaran ≠ h; b ≠ 0 menjamin satu-satu; nilai terlarang asal menjadi batas rentang invers; nilai yang tak tercapai asal menjadi batas domain invers; verifikasi pada dua nilai yang sah, bukan pada titik terlarang.
- **Definisi & notasi:** pecahan sederhana; nilai terlarang; nilai yang tidak tercapai.
- **Rumus & prosedur:** f(x) = a + b/(x − h), b ≠ 0 → f⁻¹(x) = h + b/(x − a); prosedur: nyatakan D_f dan R_f → tukar variabel → isolasi → tulis D dan R invers → cek.
- **Contoh & latihan:** cari invers f(x) = 2 + 1/(x − 3), lalu tulis domain dan rentang f serta f⁻¹; verifikasi kedua komposisi untuk nilai selain x = 3 dan x = 2; bila b = 0, jelaskan mengapa rumus tersebut tidak berlaku sebagai invers fungsi.
- **Batas & asumsi:** b ≠ 0; penyederhanaan tidak memasukkan kembali titik yang dilarang oleh fungsi asal.
- **Keterkaitan:** memanfaatkan domain pecahan Bab 2 dan pembedaan titik lepas/asimptot Bab 6.

</details>

<details>
<summary><strong>D. Invers fungsi akar</strong></summary>

**Catatan:** Fungsi f(x) = √(x + 1) + 2 sudah satu-satu pada domain alaminya; setelah pertukaran variabel, syarat y − 2 ≥ 0 harus dipertahankan sebelum dikuadratkan. Hasilnya merupakan cabang kuadrat yang hanya menerima masukan ≥ 2—tepat rentang fungsi asal.

**Brief:**
- **Tujuan:** Pembaca mencari invers fungsi akar dengan menjaga syarat sebelum menguadratkan.
- **Poin bahasan:** domain asal x ≥ −1 dan rentang y ≥ 2; tulis y = √(x + 1) + 2, tukar x,y, lalu syarat x ≥ 2 muncul dari akar; isolasi akar sebelum menguadratkan; invers f⁻¹(x) = (x − 2)² − 1 dengan domain x ≥ 2 dan rentang x ≥ −1; memeriksa f(f⁻¹(x)) pada domain invers dan f⁻¹(f(x)) pada domain asal; syarat rentang menjaga agar rumus kuadrat hanya memakai cabang yang sesuai.
- **Definisi & notasi:** invers fungsi akar; syarat penguadratan; cabang kuadrat.
- **Rumus & prosedur:** y = √(x + 1) + 2 → setelah x,y ditukar, x − 2 = √(y + 1) dengan x ≥ 2 → y = (x − 2)² − 1; prosedur: tukar → catat syarat akar → isolasi → kuadratkan → cantumkan domain invers → verifikasi.
- **Contoh & latihan:** turunkan invers f(x) = √(3x − 6) (domain asal dan rentang asal ikut ditulis); untuk g(x) = √(x − 4) + 1, tentukan domain invers dan rumusnya; uji satu nilai pada kedua komposisi setelah rumus ditemukan.
- **Batas & asumsi:** akar kuadrat utama pada bilangan real; syarat setelah pertukaran tidak boleh dihapus.
- **Keterkaitan:** menggunakan domain-rentang Bab 8 dan pertukaran Bab 12C.

</details>

<details>
<summary><strong>E. Verifikasi rumus, domain, dan rentang invers</strong></summary>

**Catatan:** Sebuah jawaban invers belum lengkap ketika rumusnya saja benar: pasangan domain-rentang harus ikut bertukar, dan kedua komposisi mesti menghasilkan identitas pada daerahnya masing-masing. Pemeriksaan tiga bagian ini menangkap kesalahan paling umum—rumus benar dengan cabang atau daerah masukan yang salah.

**Brief:**
- **Tujuan:** Pembaca memeriksa rumus invers sekaligus domain, rentang, dan identitas komposisinya.
- **Poin bahasan:** daftar pemeriksaan: rumus membalik pasangan; D_{f⁻¹} = R_f; R_{f⁻¹} = D_f; f⁻¹(f(x)) = x untuk x di D_f; f(f⁻¹(y)) = y untuk y di R_f; satu komposisi saja belum menguji kedua daerah; pengujian dilakukan hanya pada masukan yang sah; menulis pasangan nilai f(a)=b ↔ f⁻¹(b)=a sebagai cek cepat tambahan.
- **Definisi & notasi:** identitas komposisi; domain dan rentang invers.
- **Rumus & prosedur:** prosedur: tukar D/R → hitung dua komposisi → uji satu masukan sah pada masing-masing arah → simpulkan.
- **Contoh & latihan:** audit klaim f(x)=3x−4 dan g(x)=(x+4)/3 dengan dua komposisi; audit f(x)=√(x+1)+2 dan g(x)=(x−2)²−1 dengan domain g yang dibatasi x≥2; tunjukkan kesalahan pada klaim g(x)=1/(x−2) sebagai invers f(x)=2+1/(x−3) dengan memasukkan batas domain yang benar.
- **Batas & asumsi:** fungsi asal harus satu-satu pada domain yang dinyatakan.
- **Keterkaitan:** merangkum prosedur Bab 13A–D dan sifat Bab 12D.

</details>

<details>
<summary><strong>F. Latihan menentukan invers</strong></summary>

**Catatan:** Enam butir akhir menguji pemilihan metode, bukan hanya manipulasi: linier, pecahan sederhana, akar, serta satu fungsi yang gagal satu-satu. Jawaban lengkap memuat rumus invers atau alasan mengapa ia belum menjadi fungsi, disertai domain dan rentang setelah pertukaran.

**Brief:**
- **Tujuan:** Pembaca menentukan atau menolak rumus invers pada enam fungsi dengan syarat lengkap.
- **Poin bahasan:** per butir: cek satu-satu/domain → tukar variabel → isolasi → catat syarat → verifikasi; kasus m=0 menolak pembagian nol; kasus pecahan menukar nilai terlarang dan nilai tak-tercapai; kasus akar mempertahankan syarat non-negatif; seluruh komposisi diuji hanya pada domain yang berlaku.
- **Definisi & notasi:** seluruh perangkat Bab 13; kriteria selesai: rumus atau penolakan beralasan + D/R invers + satu verifikasi.
- **Rumus & prosedur:** alur: cek syarat → tukar x,y → selesaikan → tukar D/R → uji komposisi.
- **Contoh & latihan:** enam butir: (1) f(x)=5x+10; (2) g(x)=4−3x; (3) h(x)=1+2/(x−5); (4) p(x)=√(2x+6)−3; (5) q(x)=x² pada domain x≥0; (6) r(x)=x² pada seluruh real—tuliskan relasi balik dan jelaskan mengapa hasilnya bukan fungsi invers sebelum domain dipotong.
- **Batas & asumsi:** semua fungsi real; domain eksplisit pada tiap butir mengendalikan jawabannya.
- **Keterkaitan:** menutup penentuan invers satu fungsi; Bab 14 mengolah invers komposisi dan transformasi.

</details>
</details>

<details>
<summary><strong>Bab 14: Invers komposisi dan transformasi fungsi</strong></summary>

**Catatan:** Setelah invers fungsi tunggal dapat dihitung, hubungan itu diterapkan pada fungsi yang disusun atau digeser. Komposisi membalik urutan mesinnya, sedangkan geser-skala dibatalkan dengan operasi kebalikan; setiap aturan hanya sah jika fungsi asal satu-satu dan domain-rentang hasilnya dicatat.

<details>
<summary><strong>A. Invers dari komposisi membalik urutan</strong></summary>

**Catatan:** Jika g dijalankan lebih dulu lalu f, proses balik harus membatalkan f lebih dulu dan g sesudahnya: (f∘g)⁻¹ = g⁻¹∘f⁻¹. Rumus ini memerlukan invers kedua fungsi pada daerah yang dipakai serta nilai antara yang memang berada di domain fungsi berikutnya.

**Brief:**
- **Tujuan:** Pembaca menentukan invers komposisi dan menjelaskan mengapa urutan invers dibalik.
- **Poin bahasan:** definisi h=f∘g: masukan melalui g, hasilnya melalui f; urutan pembatalan: f⁻¹ lebih dulu, kemudian g⁻¹; rumus (f∘g)⁻¹=g⁻¹∘f⁻¹ berlaku pada domain hasil komposisi yang sah; syarat: f dan g satu-satu pada daerah masing-masing serta komposisi terdefinisi; pemeriksaan: susun h⁻¹(h(x)) dan h(h⁻¹(y)) dengan urutan penuh; contoh numerik linier membuktikan urutan; pertukaran urutan umumnya mengubah hasil.
- **Definisi & notasi:** invers komposisi; urutan pembatalan.
- **Rumus & prosedur:** (f∘g)⁻¹ = g⁻¹∘f⁻¹; prosedur: tulis mesin dalam urutan maju → balik mesin terluar → balik mesin dalam → cek domain.
- **Contoh & latihan:** f(u)=2u+1 dan g(x)=x−3: hitung (f∘g)⁻¹ lewat dua jalur—rumus langsung dan g⁻¹∘f⁻¹; untuk f(x)=x² pada seluruh real, jelaskan mengapa rumus tidak bisa dipakai sebelum memilih cabang; bandingkan urutan g⁻¹∘f⁻¹ dengan f⁻¹∘g⁻¹ pada contoh linier yang sama.
- **Batas & asumsi:** identitas hanya dipakai pada daerah tempat invers masing-masing terdefinisi.
- **Keterkaitan:** memakai komposisi Bab 10 dan identitas Bab 12D.

</details>

<details>
<summary><strong>B. Invers setelah skala dan geser tegak</strong></summary>

**Catatan:** Transformasi luar h(x)=a·f(x)+k dengan a≠0 mengubah nilai keluaran, bukan masukan; untuk membaliknya, kurangi k dan bagi a terlebih dahulu, baru terapkan f⁻¹. Syarat a≠0 mencegah runtuhnya seluruh rentang menjadi satu nilai.

**Brief:**
- **Tujuan:** Pembaca menurunkan invers fungsi yang hasilnya diskalakan dan digeser.
- **Poin bahasan:** tulis y=a f(x)+k; isolasi f(x)=(y−k)/a sebelum membalik f; rumus h⁻¹(y)=f⁻¹((y−k)/a), a≠0; domain h⁻¹ adalah rentang h yang diperoleh dari a·R_f+k, dengan urutan batas ikut berubah jika a negatif; rentang h⁻¹ adalah domain h; bila a=0, h konstan sehingga tidak satu-satu pada domain yang memuat lebih dari satu masukan; verifikasi dengan dua komposisi pada daerah yang sah.
- **Definisi & notasi:** skala keluaran; geser keluaran; invers transformasi luar.
- **Rumus & prosedur:** h(x)=a f(x)+k → h⁻¹(y)=f⁻¹((y−k)/a); prosedur: isolasi keluaran f → pakai invers f → catat daerah → cek.
- **Contoh & latihan:** f(x)=x² pada x≥0, h(x)=3f(x)+2: tentukan h⁻¹ dan domainnya; f(x)=√x, p(x)=−2f(x)+5: tentukan rentang p lalu domain p⁻¹; sebutkan mengapa rumus gagal untuk h(x)=0·f(x)+4.
- **Batas & asumsi:** f harus satu-satu pada domain yang dipilih; a≠0 untuk transformasi yang dapat dibalik.
- **Keterkaitan:** membalik operasi tegak Bab 5C dan syarat invers Bab 12.

</details>

<details>
<summary><strong>C. Invers setelah perubahan masukan</strong></summary>

**Catatan:** Untuk h(x)=f(bx+c) dengan b≠0, yang dibatalkan pertama adalah perubahan masukan: cari f⁻¹(y), lalu selesaikan bx+c=f⁻¹(y). Bentuk akhir ini menegaskan kembali arah geser datar Bab 5: konstanta di dalam kurung tidak dibalik dengan tanda yang sama.

**Brief:**
- **Tujuan:** Pembaca mencari invers fungsi yang masukannya mengalami skala dan geser.
- **Poin bahasan:** tulis y=f(bx+c); karena f satu-satu, f⁻¹(y)=bx+c; isolasi x=(f⁻¹(y)−c)/b; rumus h⁻¹(y)=(f⁻¹(y)−c)/b, b≠0; jika domain h memuat semua x dengan bx+c∈D_f, rentang h sama dengan R_f sehingga menjadi domain h⁻¹; tanda c ditentukan oleh isolasi, bukan hafalan; b=0 menjadikan h konstan dan tidak memiliki invers fungsi pada domain lebih dari satu titik.
- **Definisi & notasi:** skala masukan; geser masukan; invers transformasi dalam.
- **Rumus & prosedur:** h(x)=f(bx+c) → h⁻¹(y)=(f⁻¹(y)−c)/b; prosedur: terapkan f⁻¹ → isolasi masukan → cantumkan domain/rentang.
- **Contoh & latihan:** f(x)=x² pada x≥0 dan h(x)=f(2x−4) dengan domain x≥2: tentukan h⁻¹; f(x)=√x dan p(x)=f(3x+6) dengan domain x≥−2: tulis invers dan domainnya; uji hasil untuk satu nilai positif agar tanda geser terverifikasi.
- **Batas & asumsi:** b≠0; domain dipilih agar bx+c berada pada domain f dan f satu-satu.
- **Keterkaitan:** memperdalam skala datar Bab 5D dan prosedur Bab 13.

</details>

<details>
<summary><strong>D. Invers tidak tersebar pada penjumlahan atau perkalian</strong></summary>

**Catatan:** Aturan pembalikan komposisi memiliki urutan khusus dan tidak boleh dipindahkan begitu saja ke penjumlahan atau perkalian fungsi. Rumus (f+g)⁻¹=f⁻¹+g⁻¹ dan (fg)⁻¹=f⁻¹g⁻¹ bukan identitas umum; pemeriksaan dengan fungsi identitas sudah cukup untuk menggugurkan kedua klaim.

**Brief:**
- **Tujuan:** Pembaca menolak aturan invers yang keliru dengan satu contoh tandingan yang sah.
- **Poin bahasan:** ambil f(x)=x dan g(x)=x pada domain real; f+g=2x sehingga inversnya x/2, sedangkan f⁻¹+g⁻¹=2x; untuk hasil kali, batasi domain x≥0 agar fg=x² satu-satu, lalu (fg)⁻¹(x)=√x, bukan f⁻¹(x)g⁻¹(x)=x²; beda struktur: komposisi membalik urutan mesin, operasi titik demi titik tidak mempunyai aturan pembatalan sejenis; sebelum menulis rumus invers operasi, uji dengan contoh sederhana dan periksa domain.
- **Definisi & notasi:** contoh tandingan; invers operasi titik demi titik.
- **Rumus & prosedur:** prosedur uji klaim: pilih fungsi sederhana → hitung invers kedua sisi → samakan domain → cari masukan yang membuat hasil berbeda.
- **Contoh & latihan:** hitung kedua sisi klaim untuk f=g=id pada penjumlahan; hitung kedua sisi klaim hasil kali setelah domain x≥0; jelaskan mengapa contoh tandingan cukup membuktikan bahwa aturan tersebut tidak berlaku umum.
- **Batas & asumsi:** contoh tandingan membantah klaim universal, bukan menyatakan kesetaraan mustahil pada pasangan khusus.
- **Keterkaitan:** kontras dengan rumus invers komposisi Bab 14A.
- **Kesalahan umum:** membalik setiap operasi fungsi seolah-olah semua mengikuti aturan komposisi; untuk f=g=id, invers f+g adalah x/2 sedangkan jumlah inversnya 2x, sehingga persamaan tersebut gagal meski kedua fungsi asal satu-satu.

</details>

<details>
<summary><strong>E. Latihan invers komposisi dan transformasi</strong></summary>

**Catatan:** Bab ditutup dengan lima butir yang meminta pembaca memilih aturan pembalikan sesuai bentuk: komposisi, skala/geser keluaran, atau skala/geser masukan. Setiap hasil disertai daerah berlakunya; butir terakhir meminta contoh tandingan, bukan menebak sebuah rumus.

**Brief:**
- **Tujuan:** Pembaca menerapkan aturan invers komposisi dan transformasi tanpa mencampur urutan.
- **Poin bahasan:** kenali bentuk akhir → tentukan operasi terluar → batalkan dalam urutan terbalik → catat D/R → verifikasi; komposisi memerlukan invers setiap tahap; skala perlu faktor tak nol; domain transformasi dipilih agar fungsi induk satu-satu; klaim tentang jumlah/hasil kali diuji dengan contoh tandingan.
- **Definisi & notasi:** seluruh perangkat Bab 14; kriteria selesai: aturan tepat + syarat + domain invers + verifikasi.
- **Rumus & prosedur:** pilih salah satu jalur: komposisi → balik urutan; luar → isolasi nilai keluaran; dalam → isolasi masukan.
- **Contoh & latihan:** lima butir: (1) gunakan f(x)=x+4 dan g(x)=2x untuk menentukan invers f∘g; (2) f(x)=x² pada x≥0, h(x)=5f(x)−3: tentukan h⁻¹ beserta domainnya; (3) f(x)=√x dan p(x)=f(2x+6) pada x≥−3: tentukan p⁻¹; (4) verifikasi rumus invers komposisi pada satu masukan sah dari tiap arah; (5) buat contoh tandingan untuk klaim invers jumlah fungsi sama dengan jumlah inversnya.
- **Batas & asumsi:** fungsi dan domain real; seluruh invers memakai cabang yang dinyatakan.
- **Keterkaitan:** menutup invers; Bab 15 beralih ke operasi titik demi titik pada fungsi.

</details>
</details>

<details>
<summary><strong>Bab 15: Operasi aljabar pada fungsi</strong></summary>

**Catatan:** Fungsi dapat dijumlahkan, dikurangkan, dikalikan, dan dibagi titik demi titik, tetapi setiap operasi mewarisi syarat dari kedua fungsi penyusunnya; pembagian menambah larangan baru ketika penyebut bernilai nol. Bab ini menata aturan domain tersebut dan menegaskan bahwa penyederhanaan ekspresi tidak menghapus batas domain yang sudah ditetapkan.

<details>
<summary><strong>A. Jumlah dan selisih fungsi</strong></summary>

**Catatan:** Untuk menjumlahkan atau mengurangkan f dan g, kedua nilai harus tersedia pada masukan yang sama; domain hasilnya adalah irisan domain f dan domain g. Rumus dapat disederhanakan setelah irisan dinyatakan, bukan sebagai cara untuk memperluas domain.

**Brief:**
- **Tujuan:** Pembaca membentuk f+g dan f−g serta menentukan domain hasilnya.
- **Poin bahasan:** definisi titik demi titik: (f+g)(x)=f(x)+g(x), (f−g)(x)=f(x)−g(x); domain keduanya D_f∩D_g; urutan kerja: tentukan irisan domain → operasikan aturan → sederhanakan hasil; selisih tidak komutatif secara umum; bila salah satu fungsi tidak terdefinisi, hasil operasi juga tidak terdefinisi; rentang hasil tidak otomatis menjadi jumlah atau selisih rentang—pasangan nilai pada x yang sama harus diperhitungkan.
- **Definisi & notasi:** jumlah fungsi (f + g)(x) = f(x) + g(x) dan selisih fungsi (f − g)(x) = f(x) − g(x), keduanya pada D_{f±g} = D_f ∩ D_g. D_f ∩ D_g adalah irisan domain, yakni masukan yang sah untuk kedua fungsi.
- **Rumus & prosedur:** D_{f±g}=D_f∩D_g; prosedur: tulis kedua domain → iris → hitung f(x)±g(x) pada irisan.
- **Contoh & latihan:** f(x)=√x dan g(x)=x−2: bentuk f+g dan sebutkan domainnya; p(x)=1/(x−1) dan q(x)=√(x+2): tentukan domain (p+q)(x) sebelum menyederhanakan; tunjukkan pada f(x)=x dan g(x)=2x bahwa f−g tidak sama dengan g−f.
- **Batas & asumsi:** fungsi real; domain asal dianggap sudah dinyatakan atau ditentukan menurut Bab 2.
- **Keterkaitan:** memakai irisan domain Bab 2 dan notasi pemetaan Bab 1.

</details>

<details>
<summary><strong>B. Hasil kali fungsi</strong></summary>

**Catatan:** Perkalian fungsi juga dilakukan pada masukan yang sama, (fg)(x)=f(x)g(x), sehingga domainnya tetap irisan kedua domain. Nilai nol hasil kali dapat berasal dari salah satu faktor yang nol, tetapi hanya akar yang berada di irisan domain yang sah.

**Brief:**
- **Tujuan:** Pembaca membentuk hasil kali fungsi dan mengidentifikasi domain serta nol hasilnya.
- **Poin bahasan:** definisi (fg)(x)=f(x)g(x); D_{fg}=D_f∩D_g—tidak ada larangan tambahan khusus dari perkalian; jika f(x)=0 atau g(x)=0 di irisan, hasil kali bernilai nol; akar faktor di luar domain irisan tidak menjadi akar fungsi hasil; perkalian komutatif untuk nilai pada domain bersama; distribusi terhadap jumlah berlaku titik demi titik pada domain yang sama; jangan menyamakan rentang hasil kali dengan hasil kali rentang tanpa memeriksa pasangan masukan.
- **Definisi & notasi:** hasil kali fungsi (fg)(x) = f(x)g(x) pada D_{fg} = D_f ∩ D_g; fg bukan komposisi f∘g. Akar fungsi hasil adalah x pada irisan domain dengan f(x)g(x) = 0.
- **Rumus & prosedur:** (fg)(x)=f(x)g(x), D_{fg}=D_f∩D_g; prosedur: iris domain → kalikan aturan → cari nol faktor → saring terhadap irisan.
- **Contoh & latihan:** f(x)=√x dan g(x)=x−1: tentukan domain dan akar (fg)(x); p(x)=1/(x−2) dan q(x)=x²−4: tentukan domain hasil kali dan jelaskan status x=2; kembangkan (x+1)(x−3) sebagai hasil kali dua fungsi dan tentukan nolnya.
- **Batas & asumsi:** kedua fungsi harus terdefinisi pada masukan yang dipakai.
- **Keterkaitan:** menghubungkan faktorisasi polinomial Buku 05 dengan nilai nol fungsi.

</details>

<details>
<summary><strong>C. Hasil bagi dan domain baru</strong></summary>

**Catatan:** Hasil bagi f/g memerlukan kedua fungsi terdefinisi dan g(x)≠0; domainnya adalah irisan D_f∩D_g setelah semua nol g di irisan dikeluarkan. Syarat terakhir ini merupakan pembatas tambahan yang tidak muncul pada jumlah, selisih, atau hasil kali.

**Brief:**
- **Tujuan:** Pembaca menentukan domain hasil bagi dengan memasukkan larangan penyebut nol.
- **Poin bahasan:** definisi (f/g)(x)=f(x)/g(x); domain: x∈D_f∩D_g dan g(x)≠0; nol g di luar D_g tidak perlu dihitung sebagai larangan baru karena sejak awal bukan masukan; jika f dan g mempunyai faktor sama, pencoretan tidak mengembalikan masukan yang sudah dilarang; prosedur: cari irisan → selesaikan g(x)=0 di irisan → keluarkan akar tersebut → tulis domain final; hasil bagi dapat memiliki domain kosong bila seluruh irisan dilarang.
- **Definisi & notasi:** hasil bagi fungsi; nol penyebut; domain hasil bagi.
- **Rumus & prosedur:** D_{f/g}={x∈D_f∩D_g:g(x)≠0}; prosedur sesuai urutan irisan-lalu-saring.
- **Contoh & latihan:** f(x)=x−1 dan g(x)=√x−1: tentukan domain (f/g)(x), termasuk akar penyebutnya; f(x)=1/x dan g(x)=x−2: tentukan irisan domain dan larangan tambahan; bandingkan domain (x²−1)/(x−1) dengan domain hasil setelah bentuknya disederhanakan.
- **Batas & asumsi:** penyebut fungsi tidak boleh nol; seluruh larangan domain asal tetap berlaku.
- **Keterkaitan:** menerapkan aturan penyebut Bab 2B pada operasi dua fungsi.
- **Kesalahan umum:** mencoret faktor yang sama lalu memasukkan kembali titik yang membuat penyebut asal nol; untuk (x²−1)/(x−1), rumus sederhananya x+1 hanya mewakili fungsi asal pada x≠1, sehingga x=1 tetap dikeluarkan dari domain hasil bagi.

</details>

<details>
<summary><strong>D. Menyederhanakan operasi tanpa memperluas domain</strong></summary>

**Catatan:** Ekspresi operasi sering dapat ditulis lebih ringkas setelah pemfaktoran atau penyamaan penyebut, tetapi domain fungsi tetap diturunkan dari bentuk operasi asal. Subbab membedakan kesamaan nilai pada daerah yang sah dari kesamaan fungsi yang menuntut domain identik.

**Brief:**
- **Tujuan:** Pembaca menyederhanakan operasi fungsi sambil mempertahankan domain asalnya.
- **Poin bahasan:** langkah wajib: tulis domain operasi sebelum aljabar → sederhanakan aturan → lampirkan domain lama; penyebut bersama dapat menyatukan dua pecahan, tetapi akar penyebut kedua bentuk tetap dipertimbangkan; pencoretan faktor berlaku hanya pada titik tempat faktor tidak nol; bentuk hasil yang dapat dievaluasi di titik tambahan tidak berarti fungsi asal juga terdefinisi di sana; kesetaraan fungsi memerlukan domain sama sesuai Bab 1E; cek akhir: uji titik yang dikeluarkan terhadap bentuk operasi asal.
- **Definisi & notasi:** penyederhanaan pada domain; kesamaan aturan dan kesamaan fungsi.
- **Rumus & prosedur:** jika H(x) disederhanakan menjadi R(x), nyatakan H(x)=R(x) hanya untuk x∈D_H; prosedur: D_H → sederhanakan → tulis R dengan D_H → uji titik terlarang.
- **Contoh & latihan:** sederhanakan (x²−1)/(x−1) sambil mencantumkan domainnya; gabungkan 1/x + 1/(x+1) dan tentukan domain sebelum serta sesudah penyamaan penyebut; jelaskan mengapa hasil ringkas yang terdefinisi di x=0 tidak mengubah larangan pada bentuk asal 1/x.
- **Batas & asumsi:** semua operasi dilakukan pada domain tempat ekspresi asal terdefinisi.
- **Keterkaitan:** menggabungkan domain pecahan Bab 6A dengan kriteria kesamaan fungsi Bab 1E.

</details>

<details>
<summary><strong>E. Latihan operasi fungsi dan domain</strong></summary>

**Catatan:** Lima soal rangkuman meminta pembaca memilih operasi, menyatakan domain hasil, lalu melakukan hitungan. Penekanan berada pada penyaringan domain dan pelaporan titik terlarang—bukan sekadar menemukan bentuk ekspresi akhir.

**Brief:**
- **Tujuan:** Pembaca menerapkan jumlah, selisih, hasil kali, dan hasil bagi dengan domain yang konsisten.
- **Poin bahasan:** identifikasi operasi → gabungkan domain sesuai jenisnya → tambahkan syarat penyebut bila pembagian → sederhanakan → pertahankan domain; akar hasil kali berasal dari faktor yang nol dan lolos domain; hasil bagi ditolak pada semua nol penyebut; verifikasi dengan substitusi satu masukan sah dan satu masukan terlarang; simpulan memisahkan rumus hasil dari domainnya.
- **Definisi & notasi:** seluruh perangkat Bab 15; kriteria selesai: rumus operasi dan domain final ditulis bersama.
- **Rumus & prosedur:** jumlah/selisih/hasil kali memakai irisan; hasil bagi memakai irisan dikurangi nol penyebut.
- **Contoh & latihan:** lima butir: (1) domain dan bentuk f+g untuk f(x)=√(x+2), g(x)=1/(x−1); (2) domain dan nol hasil kali (x−3)√(x+1); (3) domain (x²−4)/(√(x+2)−2) tanpa memperluasnya setelah penyederhanaan; (4) sederhanakan 1/x−1/(x+1) beserta domain; (5) tentukan apakah fungsi hasil (x²−1)/(x−1) sama dengan x+1 pada domain real penuh, lalu jelaskan peran domain.
- **Batas & asumsi:** seluruh fungsi real; domain alami dipakai kecuali dinyatakan berbeda.
- **Keterkaitan:** menutup operasi fungsi; Bab 16 membandingkan dua fungsi pada masukan yang sama.

</details>
</details>

<details>
<summary><strong>Bab 16: Persamaan fungsi dan titik potong grafik</strong></summary>

**Catatan:** Dua grafik berpotongan tepat ketika kedua fungsi memberi keluaran sama pada masukan yang sama; persamaan f(x)=g(x) karena itu dapat dibaca sebagai titik nol fungsi selisih f−g. Bab ini menjembatani penyelesaian aljabar dan pembacaan grafik, dengan domain sebagai penyaring wajib pada setiap tahap.

<details>
<summary><strong>A. Kesamaan fungsi dan persamaan nilai</strong></summary>

**Catatan:** Pernyataan f=g sebagai fungsi menuntut domain sama dan nilai sama untuk setiap masukan domain, sedangkan f(a)=g(a) hanya menuntut satu kesamaan nilai pada masukan a. Membedakan dua arti ini mencegah sebuah titik potong disalahartikan sebagai dua fungsi yang identik.

**Brief:**
- **Tujuan:** Pembaca membedakan identitas dua fungsi dari persamaan nilai pada masukan tertentu.
- **Poin bahasan:** f=g sebagai fungsi: domain identik dan f(x)=g(x) untuk semua x domain; f(a)=g(a): satu masukan menghasilkan nilai sama dan titik (a,f(a)) berada pada kedua grafik; dua grafik dapat berpotongan tanpa menjadi fungsi identik; bentuk aljabar yang sama dengan domain berbeda tetap bukan fungsi yang sama (Bab 1E); menguji ketaksamaan fungsi dengan mencari satu titik tandingan cukup untuk menolak identitas; bila semua titik hendak dibuktikan, substitusi sampel saja tidak membuktikan kesamaan universal.
- **Definisi & notasi:** identitas fungsi; persamaan nilai; titik potong.
- **Rumus & prosedur:** f=g ⇔ D_f=D_g dan f(x)=g(x) untuk setiap x∈D_f; f(a)=g(a) hanya menguji masukan a.
- **Contoh & latihan:** bandingkan f(x)=x² dan g(x)=x pada seluruh real: cari masukan yang memberi nilai sama dan simpulkan apakah f=g; bandingkan x dan x²/x dengan domain alaminya; berikan satu masukan tandingan untuk menolak klaim x²+1=x²−1 sebagai identitas.
- **Batas & asumsi:** identitas diperiksa pada domain bersama yang dinyatakan.
- **Keterkaitan:** memakai kriteria kesamaan Bab 1E dan menjadi awal penyelesaian f(x)=g(x).

</details>

<details>
<summary><strong>B. Menyelesaikan f(x)=g(x) lewat selisih</strong></summary>

**Catatan:** Persamaan dua fungsi dapat dipindahkan menjadi (f−g)(x)=0; akar fungsi selisih adalah masukan titik potong. Transformasi ini memberi satu prosedur yang sama untuk fungsi polinomial, pecahan, akar, dan mutlak, asalkan setiap kandidat diperiksa terhadap domain kedua sisi.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan persamaan f(x)=g(x) dengan membangun fungsi selisih dan menyaring kandidat.
- **Poin bahasan:** bentuk setara: f(x)=g(x) ⇔ (f−g)(x)=0 pada irisan domain; prosedur: tentukan D_f∩D_g → bentuk selisih → selesaikan nol → saring kandidat → substitusi balik; untuk pecahan, kalikan penyebut hanya setelah nol penyebut dikeluarkan; untuk akar, penguadratan dapat menambah kandidat sehingga cek ke persamaan awal; jumlah solusi adalah banyaknya masukan sah, bukan banyak titik yang tampak berdekatan pada gambar.
- **Definisi & notasi:** fungsi selisih; akar selisih; kandidat solusi.
- **Rumus & prosedur:** S={x∈D_f∩D_g:f(x)−g(x)=0}; prosedur lima tahap seperti pada Poin bahasan.
- **Contoh & latihan:** untuk x² = 2x, tentukan titik potong (0, 0) dan (2, 4). Untuk f(x) = √(x + 2) dan g(x) = x, domain bersama [−2, ∞); penguadratan memberi kandidat 2 dan −1, tetapi −1 gugur karena f(−1) = 1 ≠ −1 = g(−1), bukan karena di luar domain bersama. Titik potong yang sah (2, 2). Jelaskan mengapa 1/(x − 1) = 0 tidak menghasilkan titik potong dengan sumbu-x.
- **Batas & asumsi:** metode persamaan berakar dirujuk ke Buku 03 Bab 14B–14C, tanpa penurunan ulang; keluaran khas subbab ini adalah koordinat titik potong dan verifikasi dua nilai y.
- **Keterkaitan:** menggabungkan domain Bab 2, persamaan Buku 03, dan grafik Bab 3.

</details>

<details>
<summary><strong>C. Koordinat titik potong dari aturan dan gambar</strong></summary>

**Catatan:** Penyelesaian x dari f(x)=g(x) memberi koordinat mendatar titik potong; koordinat tegaknya diperoleh dengan memasukkan x tersebut ke salah satu fungsi. Bila kedua fungsi terdefinisi, keduanya harus menghasilkan nilai y yang sama—itulah pemeriksaan akhir pasangan koordinat.

**Brief:**
- **Tujuan:** Pembaca menuliskan titik potong lengkap (x,y), bukan hanya masukan penyelesaiannya.
- **Poin bahasan:** tahap 1: cari x dari f(x)=g(x); tahap 2: hitung y=f(x) atau g(x); uji silang: kedua nilai y harus sama; pasangan yang gagal domain salah satu fungsi bukan titik potong; grafik memberi perkiraan lokasi, sedangkan hitungan aljabar menentukan koordinat tepat; jika akar persamaan berulang, satu nilai x tetap menghasilkan satu titik geometris.
- **Definisi & notasi:** koordinat titik potong; masukan solusi; keluaran bersama.
- **Rumus & prosedur:** bila x=a memenuhi f(a)=g(a), titik potongnya (a,f(a)); prosedur: selesaikan → substitusi → cocokkan kedua keluaran.
- **Contoh & latihan:** cari titik potong y=x² dan y=2x (tulis seluruh pasangan); cari titik potong y=|x| dan y=2; untuk f(x)=1/(x−1) dan g(x)=0, nyatakan apakah ada titik potong dan gunakan domain sebagai alasan.
- **Batas & asumsi:** gambar dibaca dengan skala yang dinyatakan; koordinat eksak diperoleh dari aturan.
- **Keterkaitan:** melanjutkan titik potong sumbu Bab 3D menjadi perpotongan dua grafik.

</details>

<details>
<summary><strong>D. Banyak titik potong dan pemeriksaan aljabar</strong></summary>

**Catatan:** Bentuk persamaan selisih dapat menunjukkan bahwa dua grafik berpotongan nol, satu, atau beberapa kali, tetapi bentuk gambar kasar bukan bukti jumlah solusi. Pemfaktoran, diskriminan kuadrat, dan penyaringan domain menjadi pemeriksaan yang dapat dipertanggungjawabkan.

**Brief:**
- **Tujuan:** Pembaca menentukan jumlah titik potong dari penyelesaian aljabar dan membandingkannya dengan sketsa.
- **Poin bahasan:** tidak ada solusi sah → grafik tidak berpotongan pada domain bersama; satu atau lebih solusi berbeda → satu titik potong per masukan; akar berulang dihitung sekali sebagai koordinat x; diskriminan memberi jumlah akar nyata hanya pada persamaan kuadrat selisih; domain terlarang dapat mengurangi jumlah kandidat; sketsa dipakai memperkirakan lokasi dan memeriksa kewajaran, bukan menggantikan pembuktian aljabar.
- **Definisi & notasi:** jumlah solusi; akar berbeda; domain bersama.
- **Rumus & prosedur:** selesaikan f−g=0 pada D_f∩D_g → hitung akar berbeda yang lolos → jumlah titik potong sama dengan jumlah masukan sah tersebut.
- **Contoh & latihan:** bandingkan jumlah titik potong y=x² dan y=4; y=x²+1 dan y=0; serta y=(x²−1)/(x−1) dan y=x+1 dengan domain bentuk pertama tetap; jelaskan peran akar ganda pada y=(x−1)² dan y=0.
- **Batas & asumsi:** diskriminan hanya digunakan ketika selisihnya benar-benar kuadrat; grafik tidak dipakai untuk menyimpulkan nilai eksak.
- **Keterkaitan:** memakai diskriminan Bab 4E dan menjaga domain pecahan Bab 6.

</details>

<details>
<summary><strong>E. Latihan persamaan dan titik potong</strong></summary>

**Catatan:** Lima butir penutup meminta pembaca beralih antara aturan, persamaan, dan grafik. Setiap jawaban memuat domain bersama, masukan solusi yang lolos, dan koordinat titik potong; jika tidak ada, alasan domain atau aljabarnya harus disebut.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan persamaan dua fungsi dan melaporkan semua titik potong yang sah.
- **Poin bahasan:** tentukan irisan domain sebelum mengalikan atau menguadratkan; bentuk selisih f−g; selesaikan dan saring; hitung y pada setiap masukan; cocokkan hasil dengan sketsa tanpa mengandalkan perkiraan skala; bedakan titik potong berulang dari titik geometris berbeda.
- **Definisi & notasi:** seluruh perangkat Bab 16; kriteria selesai: domain + daftar solusi + koordinat atau alasan tidak berpotongan.
- **Rumus & prosedur:** domain bersama → f−g=0 → solusi sah → y → titik potong → cek grafik.
- **Contoh & latihan:** lima butir: (1) titik potong y=3x−1 dan y=x+5; (2) titik potong y=x²−1 dan y=2x+2; (3) solusi √(x+3)=x dengan pemeriksaan domain; (4) titik potong y=|x−1| dan y=3; (5) tentukan apakah y=(x²−1)/(x−1) dan y=x+1 berimpit pada seluruh domain real atau hanya pada domain fungsi pecahan, lalu nyatakan titik yang dikecualikan.
- **Batas & asumsi:** seluruh soal bernilai real; domain alami dipakai kecuali disebutkan lain.
- **Keterkaitan:** menutup perbandingan fungsi; Bab 17 menafsirkan tanda dan pertidaksamaan melalui grafik.

</details>
</details>

<details>
<summary><strong>Bab 17: Tanda fungsi dan pertidaksamaan melalui grafik</strong></summary>

**Catatan:** Tanda sebuah fungsi langsung terlihat dari letak grafiknya terhadap sumbu-x: di atas berarti positif, di bawah berarti negatif, dan titik sumbu adalah nol. Dengan menggabungkan nol, titik domain terlarang, dan uji satu nilai di tiap selang, pembaca dapat menyelesaikan pertidaksamaan fungsi tanpa mencampur akar dengan kutub.

<details>
<summary><strong>A. Tanda fungsi dan daerah grafik</strong></summary>

**Catatan:** Pernyataan f(x)>0 tidak meminta satu nilai tertentu, melainkan seluruh masukan yang membuat keluaran positif; pada grafik, itulah bagian kurva di atas sumbu-x. Kesetaraan f(x)=0 menandai batas-batas daerah tanda, kecuali titik itu tidak termasuk domain.

**Brief:**
- **Tujuan:** Pembaca menghubungkan tanda keluaran fungsi dengan posisi grafik dan menuliskan himpunan masukan yang diminta.
- **Poin bahasan:** f(x)>0 ↔ grafik di atas sumbu-x; f(x)<0 ↔ grafik di bawah sumbu-x; f(x)=0 ↔ titik potong-x yang termasuk domain; tanda berubah hanya pada selang yang dipisahkan oleh nol atau titik domain terlarang; satu nilai uji menentukan tanda di seluruh selang bila faktor tidak nol di dalam selang; untuk ≥ atau ≤, masukkan akar yang sah tetapi jangan masukkan titik domain terlarang.
- **Definisi & notasi:** daerah positif; daerah negatif; himpunan nol fungsi.
- **Rumus & prosedur:** cari akar f dan titik domain terlarang → urutkan di garis bilangan → uji satu masukan per selang → pilih selang sesuai tanda → periksa ujung.
- **Contoh & latihan:** dari grafik y=x²−4, tulis daerah f>0, f<0, dan f=0; dari grafik y=1/(x−2), tentukan tanda di kiri dan kanan x=2; untuk f(x)=x²+1, jelaskan dari aturan mengapa grafik tidak berada di bawah sumbu-x.
- **Batas & asumsi:** grafik perkiraan dipakai untuk membaca daerah, sedangkan batas eksak ditentukan dari aturan.
- **Keterkaitan:** menerapkan potong sumbu Bab 3D dan domain Bab 2.

</details>

<details>
<summary><strong>B. Membaca daerah tanda polinomial dari data grafik</strong></summary>

**Catatan:** Data tanda sudah diberikan sebagai senarai; pembaca menerjemahkannya menjadi posisi grafik dan interval, bukan membangun ulang tanda faktor.

**Brief:**
- **Tujuan:** Pembaca membaca interval positif/negatif dan menyusun sketsa konsisten dari data tanda yang diberikan.
- **Poin bahasan:** di atas sumbu-x berarti f > 0; di bawah berarti f < 0; akar memberi nol; sentuhan dan perpotongan harus cocok dengan tanda di kedua sisi.
- **Definisi & notasi:** nol fungsi — r pada domain dengan f(r) = 0; interval positif — selang tempat f(x) > 0. Untuk polinomial tak nol, multiplicitas m pada faktor (x − r)^m mensyaratkan faktor sisa tidak nol di r. Notasi ∪ menyatakan gabungan himpunan; sketsa konsisten memenuhi data tanda dan akar, tetapi tidak harus unik.
- **Rumus & prosedur:** baca senarai tanda yang diberikan → tulis interval → tandai akar → sketsa posisi relatif terhadap sumbu-x.
- **Contoh & latihan:** diberikan f nol pada −2 dan 1, negatif pada (−∞, −2), positif pada (−2, 1) dan (1, ∞). Tulis {x : f(x) ≤ 0} = (−∞, −2] ∪ {1}; sketsa yang memotong pada −2 dan menyentuh pada 1, tanpa mengarang ordinat atau puncak.
- **Batas & asumsi:** tidak menyusun ulang senarai tanda dari faktor; aturan paritas pangkat: Buku 04 Bab 7D. Data tanda tidak menentukan lokasi ekstrem atau satu grafik unik.
- **Keterkaitan:** memakai pembacaan grafik Bab 3; konstruksi tanda utama berada pada Buku 04 Bab 7C–7D.

</details>

<details>
<summary><strong>C. Titik terlarang pada grafik fungsi rasional</strong></summary>

**Catatan:** Data tanda fungsi rasional dipakai bersama domain untuk membedakan akar dan lubang. Tujuan utamanya menjaga titik terlarang tetap terbuka pada grafik dan interval.

**Brief:**
- **Tujuan:** Pembaca membedakan titik nol dan titik terlarang pada grafik serta mempertahankan larangan bentuk asal.
- **Poin bahasan:** nol penyebut tidak pernah menjadi titik grafik; faktor tercoret meninggalkan lubang; akar pembilang hanya nol fungsi jika termasuk domain; data tanda dibaca tanpa menurunkan ulang metode konstruksinya.
- **Definisi & notasi:** titik nol; titik terlarang; senarai tanda per selang rasional.
- **Rumus & prosedur:** catat D = {x : Q(x) ≠ 0} → gunakan data tanda yang tersedia → tandai titik grafik yang sah → beri titik terbuka untuk larangan → tulis interval.
- **Contoh & latihan:** untuk h(x) = (x² − 1)/(x − 1), gunakan h(x) = x + 1 hanya pada x ≠ 1: grafik garis berlubang di (1, 2), akar (−1, 0), dan {x : h(x) ≥ 0} = [−1, 1) ∪ (1, ∞). Untuk k(x) = 1/(x² − 4), diberikan tanda positif pada (−∞, −2) dan (2, ∞), negatif pada (−2, 2); jelaskan mengapa ±2 tidak menjadi nol fungsi.
- **Batas & asumsi:** konstruksi tanda pecahan dirujuk ke Buku 04 Bab 8; di sini hanya pembacaan grafik/domain, tanpa limit atau pembuktian asimtot.
- **Keterkaitan:** memakai klasifikasi domain dan penyederhanaan Bab 6 serta operasi hasil bagi Bab 15.

</details>

<details>
<summary><strong>D. Pertidaksamaan dua fungsi</strong></summary>

**Catatan:** Untuk mengetahui di mana f berada di atas g, bentuk selisih h=f−g dan cari daerah h>0; prosedur ini menggunakan domain bersama, sama seperti pencarian titik potong Bab 16, tetapi sekarang setiap selang di antara titik potong diperiksa tandanya.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan f(x)>g(x) atau f(x)≥g(x) dengan fungsi selisih dan domain bersama.
- **Poin bahasan:** ubah f>g menjadi f−g>0 dan f≥g menjadi f−g≥0; tentukan domain D_f∩D_g sebelum membentuk selisih; akar selisih adalah batas kandidat; titik larangan dari salah satu fungsi tetap terbuka; titik potong dimasukkan hanya pada pertidaksamaan tidak ketat dan bila kedua fungsi terdefinisi; tanda tiap selang diperiksa dengan substitusi; gambarnya: kurva f berada lebih tinggi daripada g tepat pada daerah h positif.
- **Definisi & notasi:** daerah f lebih besar dari g; fungsi selisih h=f−g.
- **Rumus & prosedur:** f(x)>g(x) ⇔ h(x)=f(x)−g(x)>0 pada D_f∩D_g; prosedur: domain bersama → h → batas → senarai tanda per selang → interval solusi.
- **Contoh & latihan:** selesaikan x²−1>x−1; tentukan x saat x²≤2x; selesaikan √(x+2)≥x−1 dengan memeriksa domain dan tanda sebelum menguadratkan; dari dua grafik yang berpotongan di x=0 dan x=2, tentukan selang tempat grafik pertama berada di atas grafik kedua dengan uji titik.
- **Batas & asumsi:** pertidaksamaan berlaku pada domain bersama saja; sketsa tanpa skala tidak menentukan batas eksak.
- **Keterkaitan:** memakai titik potong Bab 16 dan aturan pertidaksamaan Buku 04.

</details>

<details>
<summary><strong>E. Latihan daerah tanda dan pertidaksamaan</strong></summary>

**Catatan:** Latihan campuran menerjemahkan data tanda dan posisi grafik menjadi interval; seluruh keputusan titik batas harus cocok dengan domain.

**Brief:**
- **Tujuan:** Pembaca menulis interval dari data tanda/grafik dan menjelaskan status ujungnya.
- **Poin bahasan:** baca letak grafik terhadap sumbu-x atau grafik pembanding; cocokkan titik nol dan larangan; periksa tanda ketat/tidak ketat tanpa menurunkan ulang konstruksi tanda.
- **Definisi & notasi:** seluruh perangkat Bab 17; kriteria selesai: himpunan solusi berinterval dan alasan ujungnya jelas.
- **Rumus & prosedur:** baca data grafik/tanda → tentukan daerah yang diminta → cocokkan domain dan ujung → tulis interval → periksa satu titik.
- **Contoh & latihan:** lima butir: (1) parabola x² − 5x + 6 diberikan memotong sumbu-x pada 2 dan 3 serta berada di bawah di antaranya: baca f ≤ 0; (2) gunakan data tanda Bab 17B untuk f > 0; (3) grafik h Bab 17C untuk h ≥ 0, pertahankan lubang; (4) grafik √(x + 3) memotong y = 1 pada x = −2 dan naik pada domainnya: baca daerah y ≥ 1; (5) parabola x² − 4x diberikan berada di bawah sumbu-x pada (0, 4): jelaskan status 0 dan 4 untuk tanda < dan ≤.
- **Batas & asumsi:** data tanda atau grafik disediakan; konstruksi dari faktor merupakan materi Buku 04, tidak diulang.
- **Keterkaitan:** menutup penggunaan tanda; Bab 18 memakai akar polinomial untuk menyusun sketsa grafik.

</details>
</details>

<details>
<summary><strong>Bab 18: Grafik fungsi polinomial dari akar dan derajat</strong></summary>

**Catatan:** Polinomial berderajat lebih tinggi tetap dapat dibuat sketsa yang beralasan tanpa turunan: suku pangkat tertinggi menentukan arah kedua ujung, akar dan pangkatnya menentukan potong atau sentuh sumbu-x, sementara satu nilai tambahan mengunci tinggi kurva pada titik yang diketahui. Sketsa ini merangkum sifat fungsi, bukan mengklaim lokasi semua puncak.

<details>
<summary><strong>A. Arah ujung dari derajat dan koefisien utama</strong></summary>

**Catatan:** Untuk nilai |x| besar, suku berderajat tertinggi menguasai bentuk polinomial; paritas derajat dan tanda koefisien utamanya menentukan arah ujung kiri dan kanan. Aturan ini memberi bingkai sketsa sebelum akar dan titik tambahan ditempatkan.

**Brief:**
- **Tujuan:** Pembaca menentukan arah kedua ujung grafik polinomial dari derajat dan koefisien utama.
- **Poin bahasan:** derajat genap dan koefisien utama positif: kedua ujung mengarah naik; genap dan negatif: kedua ujung turun; derajat ganjil dan positif: kiri turun, kanan naik; ganjil dan negatif: kiri naik, kanan turun; aturan berlaku pada polinomial tak-konstan; konstanta digambar sebagai garis datar; alasan aljabar: suku utama tumbuh lebih dominan daripada suku berderajat lebih rendah saat |x| membesar, tanpa memakai definisi limit.
- **Definisi & notasi:** derajat polinomial; koefisien utama; perilaku ujung grafik.
- **Rumus & prosedur:** baca n dan tanda a pada axⁿ → tentukan paritas n → pasangkan arah kiri/kanan sesuai tanda a.
- **Contoh & latihan:** prediksi ujung y=2x³−x; prediksi ujung y=−x⁴+3x²; bandingkan y=−3x⁵+x dan y=4x⁶−x²; jelaskan mengapa suku berderajat rendah tidak membalik arah ujung pada nilai |x| yang cukup besar.
- **Batas & asumsi:** sketsa ujung bersifat kualitatif; tidak menentukan koordinat puncak atau nilai ekstrem.
- **Keterkaitan:** memakai derajat dan koefisien utama Buku 05.

</details>

<details>
<summary><strong>B. Akar berulang: memotong atau menyentuh</strong></summary>

**Catatan:** Di sekitar akar real r, faktor (x−r)^m menentukan perilaku tanda: jika m ganjil, tanda fungsi berubah dan grafik melintasi sumbu-x; jika m genap, tanda tidak berubah dan grafik menyentuh lalu kembali ke sisi semula. Perkalian faktor lain yang tidak nol di r dapat mengubah sisi atas/bawah, tetapi tidak mengubah aturan potong-versus-sentuh.

**Brief:**
- **Tujuan:** Pembaca memprediksi perilaku grafik pada akar polinomial berdasarkan multiplicitasnya.
- **Poin bahasan:** tulis polinomial dalam faktor di sekitar r; m ganjil → tanda berbeda di kedua sisi, grafik memotong sumbu-x; m genap → tanda sama di kedua sisi, grafik menyentuh atau menyinggung lalu berbalik; besar pangkat memengaruhi kerataan lokal tetapi tidak memberi koordinat puncak tepat; faktor lain bernilai tak nol di sekitar r sehingga tanda lokalnya tetap; akar berulang dihitung satu titik potong, bukan beberapa titik.
- **Definisi & notasi:** akar real r memenuhi f(r) = 0; multiplicitas m berarti f(x) = (x − r)^m q(x) dengan q(r) ≠ 0. Potong berarti grafik berpindah sisi sumbu-x; sentuh berarti grafik tetap pada sisi yang sama di kedua sisi r.
- **Rumus & prosedur:** f(x)=(x−r)^m q(x), q(r)≠0; paritas m menentukan perubahan tanda di r; prosedur: baca m → uji tanda di kiri/kanan → tandai potong atau sentuh.
- **Contoh & latihan:** klasifikasikan akar untuk f(x)=(x−1)²(x+2); klasifikasikan g(x)=−(x+1)³(x−2)²; dari f(x)=(x−3)^4(x+1), tentukan akar yang grafiknya memotong dan yang menyentuh sumbu-x.
- **Batas & asumsi:** akar dibahas pada faktor linear real; bentuk kurva dekat akar digambar kualitatif tanpa turunan.
- **Keterkaitan:** menyambung multiplicitas akar Buku 05 dengan senarai tanda per selang Bab 17B.

</details>

<details>
<summary><strong>C. Menyusun sketsa polinomial dari tanda yang diberikan</strong></summary>

**Catatan:** Senarai tanda, multiplicitas, dan koefisien utama menjadi data sketsa; tugasnya memeriksa konsistensi grafik, bukan menghasilkan senarai tanda baru.

**Brief:**
- **Tujuan:** Pembaca menyusun sketsa kualitatif yang konsisten dengan akar, tanda, dan arah ujung yang diberikan.
- **Poin bahasan:** tanda menentukan atas/bawah sumbu; paritas multiplicitas menentukan potong/sentuh; arah ujung dari derajat dan koefisien utama; informasi tidak cukup untuk menentukan ekstrem.
- **Definisi & notasi:** sketsa kualitatif — gambar yang menunjukkan fitur yang dijamin data, bukan koordinat ekstrem rekaan; multiplicitas m adalah pangkat faktor (x − r) dengan faktor sisa tak nol di r; arah ujung menyatakan arah grafik saat x menuju kiri/kanan jauh.
- **Rumus & prosedur:** baca data tanda → tandai akar → pilih potong/sentuh → pasang arah ujung → audit terhadap setiap selang.
- **Contoh & latihan:** untuk f(x) = −(x + 1)³(x − 2)² diberikan f > 0 pada (−∞, −1), f < 0 pada (−1, 2) dan (2, ∞), nol pada −1 dan 2. Sketsa dengan potong pada −1, sentuh pada 2, ujung kiri ke atas dan ujung kanan ke bawah; jangan menetapkan koordinat ekstrem tanpa data tambahan.
- **Batas & asumsi:** senarai tanda telah diberikan; aturan paritas: Buku 04 Bab 7D. Tanpa konstruksi ulang tanda, turunan, atau klaim sketsa unik.
- **Keterkaitan:** menggunakan pembacaan tanda Bab 17B dan arah ujung Bab 18A–18B.

</details>

<details>
<summary><strong>D. Sketsa polinomial tanpa turunan</strong></summary>

**Catatan:** Bingkai ujung, akar, perilaku potong-sentuh, dan satu-dua nilai fungsi memberi cukup informasi untuk sketsa kualitatif yang konsisten. Data itu tidak selalu menentukan seluruh bentuk secara unik, sehingga lokasi puncak yang tidak diketahui tidak boleh dikarang dari beberapa titik contoh.

**Brief:**
- **Tujuan:** Pembaca membuat sketsa polinomial yang memenuhi arah ujung, akar, tanda, dan titik nilai yang diketahui.
- **Poin bahasan:** urutan sketsa: arah ujung → akar dan multiplicitas → tanda tiap selang → titik potong-y atau titik data → sambungkan tanpa melanggar tanda; akar ganjil dilintasi, akar genap disentuh; nilai tambahan membatasi posisi kurva tetapi belum tentu menentukan semua lengkungan; tidak menyimpulkan jumlah puncak atau koordinat ekstrem dari informasi yang kurang; cocokkan kembali sketsa dengan senarai tanda per selang.
- **Definisi & notasi:** sketsa kualitatif; titik data; konsistensi tanda.
- **Rumus & prosedur:** gabungkan arah ujung, akar, tanda selang, dan nilai f(a) → gambar kurva yang memenuhi semuanya → tandai bagian yang masih tidak diketahui.
- **Contoh & latihan:** sketsa f(x)=−(x+2)(x−1)² dengan arah ujung, akar, dan f(0); sketsa g(x)=(x−1)²(x+2) dari faktor dan tanda; untuk h(x)=x⁴−4x², nyatakan informasi mana yang cukup untuk sketsa dan mana yang belum menentukan puncak secara eksak.
- **Batas & asumsi:** tidak memakai turunan, limit, atau klaim ekstrem yang tidak didukung data.
- **Keterkaitan:** mengintegrasikan grafik dasar Bab 3, akar Bab 4, dan polinomial Buku 05.

</details>

<details>
<summary><strong>E. Latihan grafik polinomial</strong></summary>

**Catatan:** Lima butir terakhir meminta sketsa dari data yang berbeda: faktorisasi, derajat, tanda, atau titik nilai. Pembaca harus memisahkan hal yang dapat dipastikan dari hal yang hanya dapat diperkirakan agar sketsa tidak memberi kesan ketepatan yang tidak dimiliki.

**Brief:**
- **Tujuan:** Pembaca menyusun dan mengaudit sketsa polinomial dari informasi aljabar yang tersedia.
- **Poin bahasan:** tentukan derajat dan tanda koefisien utama; tandai akar berbeda serta multiplicitas; susun tanda pada selang; gunakan titik nilai untuk posisi relatif; tandai dengan jelas bila letak puncak belum ditentukan; audit bahwa kurva tidak melanggar tanda pada selang mana pun.
- **Definisi & notasi:** seluruh perangkat Bab 18; kriteria selesai: arah ujung, akar, tanda, dan batas informasi tertulis.
- **Rumus & prosedur:** derajat/koefisien → akar/pangkat → tanda → titik diketahui → sketsa → audit.
- **Contoh & latihan:** lima butir: (1) sketsa y=(x−1)²(x+2); (2) sketsa y=−(x+1)³(x−2)²; (3) tentukan tanda y=2x⁴−8x² pada selang yang dipisahkan akar; (4) gunakan f(0)=−2 untuk melengkapi sketsa f(x)=−(x+2)(x−1)²; (5) dari derajat dan akar saja, tulis dua informasi grafik yang pasti dan satu hal yang belum dapat dipastikan.
- **Batas & asumsi:** seluruh fungsi polinomial real; tidak diminta lokasi ekstrem eksak.
- **Keterkaitan:** menutup grafik polinomial; Bab 19 menggabungkan domain dan grafik akar-rasional.

</details>
</details>

<details>
<summary><strong>Bab 19: Domain dan grafik fungsi akar-rasional</strong></summary>

**Catatan:** Fungsi yang menempatkan pecahan di dalam akar—atau akar di penyebut—menggabungkan dua aturan domain sekaligus: penyebut tidak boleh nol dan radikand akar genap harus memenuhi tanda yang tepat. Cara aman adalah menyusun garis tanda untuk pecahannya dahulu, lalu menerapkan syarat tambahan bila akar berada di penyebut.

<details>
<summary><strong>A. Radikand berupa pecahan</strong></summary>

**Catatan:** Untuk √(P(x)/Q(x)), syaratnya P/Q≥0 dan Q≠0; tanda pecahan ditentukan dari akar real P dan Q. Akar pembilang boleh menjadi ujung domain karena radikand nol menghasilkan keluaran nol, sedangkan akar penyebut tetap dikeluarkan.

**Brief:**
- **Tujuan:** Pembaca menentukan domain akar kuadrat yang radikandnya merupakan fungsi rasional.
- **Poin bahasan:** tulis dua syarat: Q(x)≠0 dan P(x)/Q(x)≥0; faktorkan P dan Q; urutkan akar real pembilang dan penyebut; uji tanda pada tiap selang; akar P masuk bila Q tidak nol di sana; akar Q tidak pernah masuk; irisan syarat eksplisit dengan domain soal tetap berlaku.
- **Definisi & notasi:** radikand rasional; syarat nonnegatif; akar pembilang dan penyebut.
- **Rumus & prosedur:** D = {x ∈ ℝ : Q(x) ≠ 0 dan P(x)/Q(x) ≥ 0}; gunakan konstruksi tanda rasional Buku 04 Bab 8, lalu terjemahkan hasilnya menjadi domain fungsi akar dan status tiap ujung.
- **Contoh & latihan:** tentukan domain f(x)=√((x−1)/(x+2)); tentukan domain g(x)=√((x+3)/(x−2)); pada kedua contoh, tandai terpisah ujung yang termasuk dan titik penyebut yang dikecualikan.
- **Batas & asumsi:** lokasi utama contoh akar dengan radikan pecahan; tidak menurunkan ulang konstruksi tanda rasional. Akar kuadrat utama, seluruh masukan real.
- **Keterkaitan:** menggabungkan domain akar Bab 2C dan senarai tanda per selang rasional Bab 17C.

</details>

<details>
<summary><strong>B. Akar pada penyebut: syarat ketat</strong></summary>

**Catatan:** Pada 1/√R(x), radikand harus positif ketat: R(x)>0. Syarat R≥0 saja belum cukup karena nilai R=0 membuat seluruh penyebut nol; contoh-contoh subbab membedakan akar di pembilang dari akar di penyebut.

**Brief:**
- **Tujuan:** Pembaca menentukan domain fungsi dengan akar kuadrat di penyebut dan membedakan syarat ≥0 dari >0.
- **Poin bahasan:** 1/√R(x) terdefinisi bila R(x)>0; √R(x)/Q(x) memerlukan R(x)≥0 serta Q(x)≠0; jika akar dan penyebut lain hadir bersamaan, semua syarat diiris; titik R=0 boleh untuk akar di pembilang, tetapi tidak boleh untuk akar yang menjadi penyebut; bila R berupa pecahan, Q_R(x)≠0 tetap menjadi syarat; tulis batas interval terbuka atau tertutup mengikuti syarat.
- **Definisi & notasi:** radikand positif; penyebut berakar; interval terbuka/tertutup.
- **Rumus & prosedur:** 1/√R: R>0; √R/Q: R≥0 dan Q≠0; prosedur: tandai posisi akar → tetapkan ≥ atau > → keluarkan nol penyebut lain → gabungkan interval.
- **Contoh & latihan:** tentukan domain 1/√(x²−4); tentukan domain √(x−1)/(x−3); tentukan domain 1/√((x−1)/(x+2)) dan bandingkan dengan subbab A; tandai hasil pada garis bilangan dan jelaskan mengapa radikand nol ditolak pada penyebut berakar.

- **Batas & asumsi:** real; penyebut seluruh ekspresi wajib tak nol.
- **Keterkaitan:** melanjutkan aturan akar Bab 8 dan hasil bagi Bab 15.
- **Kesalahan umum:** memperlakukan 1/√R seperti √R dengan cukup mensyaratkan R≥0; nilai R=0 memang sah untuk akar di pembilang, tetapi membuat penyebut √R bernilai nol, sehingga pecahan 1/√R tidak terdefinisi dan domain yang benar mensyaratkan R>0.

</details>

<details>
<summary><strong>C. Komposisi akar dan pecahan</strong></summary>

**Catatan:** Bila satu fungsi aljabar ditempatkan di dalam akar atau penyebut fungsi lain, domain komposisi ditentukan dari dalam ke luar: pastikan masukan fungsi luar sah, lalu pastikan fungsi dalam sendiri terdefinisi. Menggabungkan semua syarat menjadi satu pertidaksamaan tanpa mencatat titik larangan mudah menghilangkan celah domain.

**Brief:**
- **Tujuan:** Pembaca menentukan domain komposisi yang melibatkan akar dan pecahan dengan menuliskan setiap syaratnya.
- **Poin bahasan:** tahap 1: domain g(x) sebagai fungsi dalam; tahap 2: syarat g(x) berada di domain f; tahap 3: iriskan kedua himpunan; contoh f(u)=√u dan g(x)=(x−1)/(x+2) kembali ke syarat pada subbab A; bila fungsi luar 1/√u, syarat dalam menjadi g(x)>0; bila ada penyebut tambahan, akarnya juga dikeluarkan; domain final boleh terdiri atas beberapa interval terpisah.
- **Definisi & notasi:** domain komposisi akar-rasional; fungsi komposisi bagian dalam dan luar; syarat berlapis.
- **Rumus & prosedur:** D_{f∘g}={x∈D_g:g(x)∈D_f}; prosedur: D_g → syarat keluaran g → irisan → urutkan interval → cek satu nilai di tiap interval.
- **Contoh & latihan:** tentukan domain √((x−1)/(x+2)) dengan menyebut D_g dan syarat luar secara terpisah; tentukan domain 1/√(1/(x−2)); tentukan domain 1/(√(x−2)−1), dengan syarat akar dan nol penyebut ditulis terpisah.

- **Batas & asumsi:** semua fungsi dan masukan real; tidak memakai analisis limit.
- **Keterkaitan:** menggunakan domain komposisi Bab 10D serta syarat invers akar Bab 13D.

</details>

<details>
<summary><strong>D. Sketsa dari interval domain dan titik batas</strong></summary>

**Catatan:** Setelah domain fungsi akar-rasional diketahui, sketsa harus mencerminkan interval yang benar-benar ada: titik radikand nol dapat menjadi ujung tertutup, akar di penyebut menjadi titik terbuka, dan interval yang terpisah tidak boleh disambungkan. Aturan aljabar menentukan letak batas tanpa perlu menaksir melalui turunan.

**Brief:**
- **Tujuan:** Pembaca membuat sketsa awal fungsi akar-rasional yang konsisten dengan domain dan batasnya.
- **Poin bahasan:** tandai setiap interval domain lebih dulu; ujung radikand nol termasuk bila tidak ada penyebut yang turut nol; titik penyebut nol selalu terbuka; grafik tidak ditarik melintasi interval yang tidak termasuk domain; hitung satu atau dua nilai sah pada tiap komponen untuk menentukan bagian kurva; titik yang tidak terdefinisi tidak diisi hanya karena bentuk yang disederhanakan memiliki nilai di sana; sketsa menunjukkan informasi yang diketahui dan tidak menyatakan bentuk yang belum dibuktikan.
- **Definisi & notasi:** komponen interval domain; ujung tertutup; titik terlarang.
- **Rumus & prosedur:** domain → batas terbuka/tertutup → titik nilai sah → sketsa tiap komponen terpisah → cek tanda radikand.
- **Contoh & latihan:** sketsa domain f(x)=√((x−1)/(x+2)) dengan x=1 tertutup dan x=−2 terlarang; sketsa domain 1/√(x²−4) pada dua interval; tandai mengapa grafik tidak mengisi x=2 pada 1/(√(x−2)−1).
- **Batas & asumsi:** sketsa kualitatif tanpa turunan atau limit; titik tambahan dihitung hanya di domain.
- **Keterkaitan:** menerapkan konvensi grafik Bab 3 dan klasifikasi titik domain Bab 6.

</details>

<details>
<summary><strong>E. Latihan domain dan sketsa akar-rasional</strong></summary>

**Catatan:** Lima soal terakhir memaksa pemilihan syarat yang tepat untuk akar di pembilang, akar di penyebut, serta komposisi bertingkat. Solusi lengkap menyebut interval dan alasan setiap ujung terbuka atau tertutup sebelum dibuat sketsa.

**Brief:**
- **Tujuan:** Pembaca menggabungkan analisis domain, senarai tanda per selang, dan sketsa untuk fungsi akar-rasional.
- **Poin bahasan:** tulis syarat radikand dan penyebut; buat senarai tanda per selang untuk radikand pecahan; tentukan interval domain; tandai ujung termasuk atau terlarang; ambil nilai uji hanya di domain; sketsa komponen satu per satu tanpa menyambung celah.
- **Definisi & notasi:** seluruh perangkat Bab 19; kriteria selesai: domain final dan status batas tercantum.
- **Rumus & prosedur:** klasifikasikan bentuk → tetapkan syarat ≥0 atau >0 → senarai tanda per selang → interval → batas → sketsa.
- **Contoh & latihan:** lima butir: (1) domain √((x−2)/(x+1)); (2) domain 1/√(x²−9); (3) domain √(1/(x−4)); (4) domain 1/(√x−2); (5) buat sketsa domain dan titik ujung fungsi pada butir pertama tanpa menghubungkan dua komponennya.
- **Batas & asumsi:** semua fungsi real; tidak ada perluasan domain setelah penyederhanaan.
- **Keterkaitan:** menutup keluarga akar-rasional dan merangkum domain Buku 06.

</details>
</details>

<details>
<summary><strong>Bab 20: Sintesis fungsi aljabar</strong></summary>

**Catatan:** Bab terakhir merangkai pertanyaan yang selalu datang bersama saat sebuah fungsi dianalisis: di mana ia terdefinisi, bagaimana bentuk gambarnya, bagaimana ia disusun atau dibalik, dan apa yang terjadi ketika dibandingkan dengan fungsi lain. Tujuannya bukan memperkenalkan operasi baru, melainkan menunjukkan urutan kerja yang konsisten dan batas kesimpulan yang dapat dibuat dari data.

<details>
<summary><strong>A. Menetapkan domain sebelum menghitung</strong></summary>

**Catatan:** Setiap analisis dimulai dengan domain, bukan setelah rumus selesai dimanipulasi. Aturan pecahan, akar, domain eksplisit, dan komposisi menghasilkan syarat yang berbeda; daftar dan irisan syarat mencegah solusi palsu serta membuat setiap nilai fungsi yang dihitung sah.

**Brief:**
- **Tujuan:** Pembaca menyusun domain fungsi aljabar gabungan sebelum mengevaluasi, menggambar, atau membaliknya.
- **Poin bahasan:** polinomial tidak menambah larangan alami; pecahan mengeluarkan nol penyebut; akar genap mensyaratkan radikand ≥0; akar di penyebut mengubah syarat menjadi >0; komposisi menambah syarat bahwa keluaran fungsi dalam berada di domain fungsi luar; domain eksplisit diiris dengan domain alami; pencoretan tidak memulihkan titik yang sudah dilarang.
- **Definisi & notasi:** domain alami; domain eksplisit; irisan syarat.
- **Rumus & prosedur:** daftar semua pembatas → selesaikan masing-masing → ambil irisan → tulis domain final sebelum substitusi.
- **Contoh & latihan:** tentukan domain p(x) = √(x² − 4)/(x − 3) + 1/(x + 1), yang menggabungkan syarat akar dan penyebut Bab 19A–19C; tentukan domain q(x)=1/(√(x−2)−1); untuk r(x)=√(x²−4) dengan syarat soal x≤3, tulis irisan domain dan jangan menghapus batas eksplisit.
- **Batas & asumsi:** bilangan real; semua pembatas yang dinyatakan soal tetap berlaku.
- **Keterkaitan:** merangkum Bab 2, 10D, 15C, dan 19.

</details>

<details>
<summary><strong>B. Membaca grafik dari aturan dan data</strong></summary>

**Catatan:** Grafik dibangun dengan informasi yang memang tersedia: domain dan rentang, titik potong, arah ujung untuk polinomial, transformasi, serta batas akar atau pecahan. Bila data tidak cukup untuk menentukan titik ekstrem atau bentuk di seluruh daerah, sketsa harus menandai ketidakpastian itu alih-alih menambahkan fitur rekaan.

**Brief:**
- **Tujuan:** Pembaca menyusun sketsa dan simpulan grafik dengan membedakan informasi pasti dari perkiraan.
- **Poin bahasan:** plot titik yang sah dalam domain; tandai akar, potong-y bila 0 di domain, titik terbuka, dan interval terpisah; gunakan transformasi untuk menggeser atau memantulkan grafik induk; untuk polinomial, sertakan arah ujung dan multiplicitas akar; untuk radikal, pertahankan daerah radikand yang sah; uji grafik dengan beberapa nilai yang dihitung; jangan menyimpulkan lokasi puncak dari data yang belum memadai.
- **Definisi & notasi:** titik kunci; sketsa terikat data; informasi yang belum ditentukan.
- **Rumus & prosedur:** domain → titik batas dan nol → arah/transformasi → nilai pendukung → sketsa → audit terhadap aturan.
- **Contoh & latihan:** sketsa y=(x−2)²−3 dengan puncak dan potong sumbu; sketsa y=−(x+1)³(x−2)² dengan arah ujung dan perilaku akar; sketsa y=√((x−1)/(x+2)) dengan dua komponen domain; tulis satu simpulan yang dapat dipastikan dari tiap sketsa dan satu yang belum dapat dipastikan.
- **Batas & asumsi:** tanpa limit, turunan, atau analisis fungsi kompleks; skala gambar dinyatakan.
- **Keterkaitan:** menggabungkan Bab 3–9 dan Bab 18–19.

</details>

<details>
<summary><strong>C. Komposisi dan invers pada satu rangkaian</strong></summary>

**Catatan:** Rangkaian komposisi dapat dianalisis dan dibalik dengan urutan yang jelas: tentukan domain komposisi, hitung aturan gabungan, periksa satu-satu pada domain yang dipilih, lalu tukar masukan-hasil untuk mencari invers. Invers hanya berlaku pada rentang komposisi dan seluruh pemeriksaan dilakukan pada daerah tersebut.

**Brief:**
- **Tujuan:** Pembaca menentukan domain, rumus, dan invers dari komposisi fungsi aljabar satu-satu.
- **Poin bahasan:** untuk h=f∘g, D_h={x∈D_g:g(x)∈D_f}; jika f dan g satu-satu pada daerahnya, h juga satu-satu; (f∘g)⁻¹=g⁻¹∘f⁻¹ pada rentang h; domain invers adalah rentang h; verifikasi dengan dua komposisi pada domain masing-masing; bila salah satu fungsi tidak satu-satu, pilih pembatasan domain sebelum menggunakan rumus invers komposisi.
- **Definisi & notasi:** komposisi satu-satu; domain komposisi; invers komposisi.
- **Rumus & prosedur:** tetapkan D_h → bentuk h → uji satu-satu → balik urutan mesin → tukar domain/rentang → verifikasi.
- **Contoh & latihan:** f(u)=√u dan g(x)=3x−1: tentukan domain h=f∘g, rumus h, rentang, dan inversnya; periksa bahwa h⁻¹(h(x))=x pada domain h; jelaskan mengapa pembatasan x≥1/3 menentukan domain invers.
- **Batas & asumsi:** fungsi real; akar utama; syarat satu-satu dinyatakan sebelum invers.
- **Keterkaitan:** merangkum Bab 10, 12–14, dan 19C.

</details>

<details>
<summary><strong>D. Membandingkan fungsi dan mengaudit solusi</strong></summary>

**Catatan:** Sebelum jawaban akhir diterima, masukan solusi harus lolos domain kedua fungsi, nilai kedua sisi harus sama untuk titik potong, dan interval pertidaksamaan harus sesuai senarai tanda per selang. Audit balik ini menangkap kandidat yang muncul karena penguadratan, penyebut yang dicoret, atau titik batas yang keliru ditutup.

**Brief:**
- **Tujuan:** Pembaca mengaudit penyelesaian persamaan atau pertidaksamaan fungsi dengan pemeriksaan domain dan substitusi balik.
- **Poin bahasan:** persamaan f=g: substitusi setiap kandidat ke kedua sisi; pertidaksamaan: periksa tanda pada setiap komponen selang; akar hasil penguadratan harus memenuhi persamaan awal; titik penyebut nol tidak boleh menjadi solusi; titik sama pada grafik harus menghasilkan y yang sama; interval tertutup hanya pada akar yang termasuk domain dan dibolehkan oleh tanda tidak ketat.
- **Definisi & notasi:** kandidat; solusi sah; audit substitusi balik.
- **Rumus & prosedur:** calon solusi → cek domain → substitusi pada persamaan awal → cek titik batas → tulis himpunan solusi.
- **Contoh & latihan:** audit klaim x = 2 untuk |x − 1| = x − 3: kedua fungsi berdomain ℝ tetapi nilai ruasnya 1 dan −1, jadi klaim salah; tunjukkan persamaan tidak memiliki titik potong karena x < 3 membuat ruas kanan negatif dan x ≥ 3 menghasilkan x − 1 ≠ x − 3; audit domain dan jawaban (x²−1)/(x−1)=x+1; untuk x/(x−2)>0, pastikan x=0 dikeluarkan oleh pertidaksamaan ketat dan x=2 oleh domain.
- **Batas & asumsi:** pemeriksaan dilakukan pada fungsi asal, bukan hanya bentuk yang sudah disederhanakan.
- **Keterkaitan:** mengikat domain Bab 2, akar Bab 8, titik potong Bab 16, dan tanda Bab 17.

</details>

<details>
<summary><strong>E. Latihan integratif penutup</strong></summary>

**Catatan:** Lima tugas akhir menguji apakah pembaca dapat memilih alat yang sesuai untuk satu fungsi atau sepasang fungsi, lalu menjelaskan mengapa setiap langkah sah. Jawaban yang lengkap menggabungkan rumus, domain, representasi grafik, dan verifikasi tanpa keluar ke analisis transenden atau kalkulus.

**Brief:**
- **Tujuan:** Pembaca menyelesaikan rangkaian tugas fungsi aljabar dengan domain, grafik, komposisi, invers, dan perbandingan yang konsisten.
- **Poin bahasan:** mulai dari domain; tentukan representasi yang diminta; gunakan operasi fungsi atau komposisi sesuai susunan; periksa satu-satu sebelum invers; cari persamaan selisih untuk titik potong atau tanda; verifikasi seluruh kandidat pada fungsi asal; simpulkan hanya hal yang ditentukan oleh data.
- **Definisi & notasi:** seluruh perangkat Buku 06; kriteria selesai: setiap klaim memiliki syarat dan pemeriksaan yang sesuai.
- **Rumus & prosedur:** domain → aturan/nilai → grafik atau komposisi → invers/perbandingan → audit → simpulan.
- **Contoh & latihan:** lima tugas: (1) untuk f(x)=√(3x−1), tulis domain, rentang, invers, dan domain invers; (2) untuk g(x)=x²−4x, ubah ke bentuk puncak dan tentukan akar serta daerah g≤0; (3) untuk h(x)=√((x−1)/(x+2)), tentukan domain, nilai h(1), dan apakah h(x)=1 mempunyai solusi; (4) untuk p(x)=1/(x−2) dan q(x)=0, tentukan titik potong atau buktikan tidak ada; (5) untuk F(x)=√(3x−1), G(x)=2x+1, tentukan domain F∘G dan rumusnya; buktikan komposisi satu-satu, lalu cari inversnya beserta domain invers.
- **Batas & asumsi:** seluruh fungsi bernilai real; eksponen-logaritma transenden, kalkulus, dan analisis fungsi kompleks tidak termasuk.
- **Keterkaitan:** menutup Buku 06 dan Rumpun 01 Aljabar Elementer.

</details>
</details>
