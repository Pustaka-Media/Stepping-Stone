<h1>Aturan Inferensi Proposisional</h1>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Hakikat Aturan Inferensi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan aturan inferensi proposisional sebagai cetakan argumen valid yang menjadi balok penyusun pembuktian deduktif tanpa harus menyusun tabel kebenaran raksasa.</p>
  <details>
  <summary><h3>A. Langkah sah dari premis menuju kesimpulan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa aturan inferensi menjamin pelestarian nilai kebenaran dari baris premis ke baris kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan aturan inferensi deduktif yang valid dari tebakan heuristik maupun generalisasi induktif.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep pelestarian kebenaran (truth preservation); efisiensi dibanding tabel kebenaran 2ⁿ baris; perbedaan validitas dan kesahihan (soundness).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan inferensi valid adalah bentuk argumen φ₁, …, φₖ ⊢ ψ sedemikian hingga tautologi (φ₁ ∧ … ∧ φₖ) → ψ selalu bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi daftar premis aktif. 2. Pastikan bentuk rumus premis cocok persis dengan pola aturan. 3. Tarik kesimpulan baru hanya bila tidak ada baris penugasan yang membuat premis B tetapi kesimpulan S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 6 variabel proposisi, tabel kebenaran butuh 2⁶ = 64 baris, sedangkan rangkaian aturan inferensi cukup 4–5 baris terarah. Latihan: Hitung jumlah baris tabel kebenaran yang dihemat ketika membuktikan argumen ber-8 variabel melalui 6 langkah aturan inferensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian ulang tabel kebenaran dasar (Buku 07) maupun aturan berkuantor (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kajian validitas argumen dari Buku 07 menuju sistem deduksi formal (Rosen, 2019; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap argumen valid otomatis memiliki premis yang benar secara faktual di dunia nyata.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk baku argumen dan notasi garis pemisah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan tata letak vertikal baku untuk menuliskan aturan inferensi agar premis dan kesimpulan langsung terbaca jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan membaca aturan inferensi dalam format vertikal bertanda ∴ maupun format horizontal bertanda ⊢.</p>
  <h4>Poin bahasan</h4>
  <p>Susunan premis di atas garis horizontal; simbol 'jadi/oleh sebab itu' (∴); substitusi seragam variabel skema (p, q, r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format vertikal menulis premis berbaris diikuti garis dan '∴ ψ', setara dengan notasi horizontal φ₁, φ₂ ⊢ ψ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis premis satu baris per rumus. 2. Tarik garis pemisah di bawah premis terakhir. 3. Cantumkan kesimpulan dengan tanda ∴ di depannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bentuk {p → q, p} ⊢ q dibaca 'jika p maka q; p; maka q'. Latihan: Ubah tiga bentuk argumen horizontal menjadi format vertikal baku dan identifikasi premis mayor, premis minor, serta kesimpulannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penggantian dua arah (rules of replacement) secara menyeluruh di luar kebutuhan pembuktian dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi penulisan seragam untuk seluruh aturan pada Bab 2–9 (Copi, Cohen, &amp; Rodych, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda ∴ di belakang premis atau menukar posisi premis dan kesimpulan.</p>
  </details>
  <details>
  <summary><h3>C. Lambang turunan sintaktis versus implikasi logis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan simbol turnstile ⊢ (keterbuktian langkah), tanda ⊨ (konsekuensi semantik), dan perangkai → (kondisional dalam rumus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan simbol ⊢, ⊨, dan → secara tepat sesuai tingkat bahasa objek dan metabahasa.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasa objek (rumus dengan →) vs metabahasa (klaim tentang rumus dengan ⊢ dan ⊨); risiko mencampuradukkan tingkat simbol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>→ adalah perangkai di dalam rumus; ⊢ menyatakan kesimpulan diturunkan secara aturan; ⊨ menyatakan konsekuensi semantik tabel kebenaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah simbol berada di dalam satu rumus tunggal (gunakan →). 2. Periksa apakah simbol memisahkan daftar premis dari kesimpulan (gunakan ⊢ atau ⊨). 3. Hindari menumpuk p ⊢ q → r tanpa kejelasan batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'p → q, p ⊢ q' tepat, sedangkan '(p ⊢ q) ∧ p' cacat notasi karena ⊢ bukan perangkai Boolean. Latihan: Koreksi empat ekspresi yang menukar →, ⊢, dan ⊨.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema kelengkapan (completeness) dan ketepatan (soundness) tingkat metalogika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian simbol sebelum menyusun pembuktian dua kolom di Bab 12 (Klenk, 2008; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda → pada premis otomatis dapat diganti dengan tanda ⊢ di sembarang tempat.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi seragam pada aturan inferensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penerapan aturan yang ditulis memakai huruf tunggal (p, q) terhadap rumus majemuk yang rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola aturan inferensi tersembunyi ketika p atau q digantikan oleh rumus majemuk seperti (A ∧ B) atau ¬C.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep variabel skema; syarat substitusi seragam di seluruh kemunculan huruf yang sama; pengutamaan perangkai utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p → q, p ⊢ q valid, maka α → β, α ⊢ β juga valid untuk sembarang rumus majemuk α dan β.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan perangkai utama pada premis majemuk. 2. Petakan subrumus kiri ke α dan kanan ke β. 3. Pastikan premis kedua tepat identik dengan α sebelum menulis β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari (A ∨ B) → ¬C dan (A ∨ B), kita petakan α = (A ∨ B) dan β = ¬C sehingga sah menyimpulkan ¬C. Latihan: Terapkan substitusi seragam untuk memetakan α dan β pada tiga pasang premis majemuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk mencocokkan subrumus yang terkubur di dalam konjungsi atau disjungsi tanpa langkah pemecahan dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan kunci bagi pembuktian berantai di Bab 12–13 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memetakan huruf tunggal sehingga gagal mengenali modus ponens atas rumus panjang.</p>
  </details>
  <details>
  <summary><h3>E. Uji saringan awal: membedakan langkah valid dari sesat pikir</h3></summary>
  <p><strong>Catatan:</strong> Latihan diagnostik membantu pembaca menajamkan intuisi terhadap bentuk aturan sah sebelum mempelajari tiap aturan secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring enam contoh langkah singkat menjadi sah atau tidak sah menggunakan uji baris tandingan.</p>
  <h4>Poin bahasan</h4>
  <p>Metode mencari satu penugasan pembuat-premis-benar-kesimpulan-salah; pembedaan kemiripan visual dari kesahihan logis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu baris tandingan cukup untuk menggugurkan suatu calon aturan inferensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan kesimpulan bernilai S. 2. Coba buat seluruh premis bernilai B dengan penugasan konsisten. 3. Jika berhasil, calon aturan ditolak; jika mentok kontradiksi, aturan valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: {p → q, q} ⊢ p gagal karena saat p = S dan q = B, kedua premis B tetapi kesimpulan S. Latihan: Lakukan uji baris tandingan pada empat kandidat aturan sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman sesat pikir khusus mengafirmasi konsekuen dan menegasi anteseden dibahas penuh pada Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantarkan pembaca langsung menuju aturan paling fundamental: Modus Ponens di Bab 2 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima langkah inferensi hanya karena terlihat mirip atau sering dipakai dalam percakapan sehari-hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Modus Ponens</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara mendalam aturan Modus Ponens (MP), mulai dari pola dasar, penerapan berantai pada rumus majemuk, hingga pengenalan syarat kecocokan anteseden.</p>
  <details>
  <summary><h3>A. Struktur premis implikasi dan penegasan anteseden</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan peran dua premis Modus Ponens: premis kondisional p → q dan premis penegas anteseden p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi premis kondisional, anteseden, dan konsekuen pada urutan baris yang acak.</p>
  <h4>Poin bahasan</h4>
  <p>Asal istilah Latin modus ponendo ponens; sifat komutatif urutan penulisan premis (p dulu atau p → q dulu sama-sama sah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema MP: (p → q), p ⊢ q. Tautologi pendukung: ((p → q) ∧ p) → q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari satu baris premis dengan perangkai utama →. 2. Salin bagian kiri (anteseden) sebagai target pencocokan. 3. Temukan baris lain yang tepat sama dengan anteseden tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris 1: Hujan → Basah; Baris 2: Hujan; maka Baris 3: Basah (MP 1, 2). Latihan: Identifikasi mana dari empat pasangan baris acak berikut yang memenuhi pola MP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eliminasi kondisional dengan asumsi sementara (conditional proof).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep skema aturan Bab 1D ke aturan pertama (Hurley &amp; Watson, 2018; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencocokkan premis kedua dengan bagian kanan (konsekuen) alih-alih anteseden.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Modus Ponens bertingkat pada rumus majemuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menjalankan MP ketika anteseden atau konsekuen berisi negasi, konjungsi, atau disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak konsekuen utuh tanpa merusak tanda kurung maupun negasi yang menyertainya.</p>
  <h4>Poin bahasan</h4>
  <p>Menangani ¬A → (B ∧ C) dengan ¬A; penanganan (P ∨ Q) → R dengan (P ∨ Q); kewajiban mencocokkan bentuk secara eksak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika premis berbentuk ¬A → (B ∧ C) dan ¬A, kesimpulan sahnya adalah (B ∧ C), bukan B saja sebelum disederhanakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lindungi subrumus anteseden dan konsekuen dengan tanda kurung. 2. Periksa kecocokan karakter demi karakter antara anteseden dan premis penegas. 3. Turunkan seluruh konsekuen utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Premis 1: (K ∧ L) → ¬M; Premis 2: K ∧ L; Kesimpulan: ¬M (MP 1, 2). Latihan: Terapkan MP pada tiga pasang premis majemuk berisi negasi ganda dan disjungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan penyederhanaan lanjutan atas B ∧ C sampai Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keterampilan substitusi seragam Bab 1D sebelum masuk ke contoh verbal (Klenk, 2008; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negasi di depan konsekuen saat menyalin hasil MP.</p>
  </details>
  <details>
  <summary><h3>C. Membedah argumen verbal berpola Modus Ponens</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penerjemahan teks kebijakan, aturan sekolah, dan klaim ilmiah singkat ke dalam pola MP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator kata 'jika', 'apabila', 'kalau', dan 'setiap kali' untuk merumuskan langkah MP yang bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi proposisi anteseden dan konsekuen dari Bahasa Indonesia; penanganan kalimat terbalik ('q jika p'); pengabaian kata pengisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat 'Q terjadi apabila P terjadi' ditulis P → Q, bukan Q → P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan klausa syarat sesudah kata 'jika/apabila' sebagai p. 2. Jadikan klausa akibat sebagai q. 3. Periksa apakah fakta p ditegaskan sebagai premis kedua, lalu simpulkan q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kran otomatis menutup apabila tangki penuh. Tangki sekarang penuh.' → P → T, P ⊢ T (kran menutup). Latihan: Ekstrak dan simpulkan tiga argumen kebijakan perpustakaan dan keselamatan kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalimat 'hanya jika' yang memiliki arah implikasi khusus (ditinjau terpisah pada Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani bahasa alami (Buku 11) ke aturan inferensi formal (Epp, 2020; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah implikasi pada kalimat 'Lulus jika nilai ≥ 75' sehingga salah mengira Lulus → Nilai≥75.</p>
  </details>
  <details>
  <summary><h3>D. Uji keabsahan penerapan MP pada langkah tunggal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih verifikasi ketat agar tidak ada langkah keliru yang mengklaim label 'MP' padahal antesedennya tidak cocok persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sebuah langkah berlabel MP dan membuktikan kesahihan atau kesalahannya.</p>
  <h4>Poin bahasan</h4>
  <p>Cek kesamaan eksak antara anteseden dan baris rujukan; cek apakah premis implikasi terkubur dalam rumus lebih besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MP dilarang diterapkan pada subrumus bagian dalam seperti ((p → q) ∨ r), p ⊢ q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buka dua baris yang dirujuk label MP. 2. Pastikan baris pertama berbentuk α → β (perangkai utama →). 3. Pastikan baris kedua persis α dan baris hasil persis β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris 1: (A → B) ∨ C; Baris 2: A; Klaim: B (MP 1, 2) DITOLAK karena perangkai utama baris 1 adalah ∨, bukan →. Latihan: Audit empat langkah berlabel MP untuk menemukan mana yang sah dan mana yang cacat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan perbaikan melalui aturan lain (baru dikerjakan di Bab 12–13).</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan disiplin audit baris yang akan dipakai pada seluruh bab berikutnya (Klenk, 2008; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan MP menembus perangkai konjungsi atau disjungsi tanpa memecahnya lebih dulu.</p>
  </details>
  <details>
  <summary><h3>E. Rantai Modus Ponens dua hingga tiga tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab melatih penggunaan hasil MP pertama sebagai bahan bakar untuk memicu MP kedua dan ketiga secara beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan derivasi linier pendek berisi 2–3 kali penerapan MP secara bernomor dan beralasan.</p>
  <h4>Poin bahasan</h4>
  <p>Menghubungkan keluaran baris baru sebagai anteseden baris implikasi berikutnya; pelabelan nomor baris yang dirujuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil MP pada baris k dapat dipakai ulang sebagai premis penegas pada baris k + 1, k + 2, dst.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari fakta atom yang sudah tersedia. 2. Cocokkan dengan premis implikasi yang memuat fakta itu di sisi kiri. 3. Ulangi hingga target kesimpulan tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. A → B; 2. B → C; 3. A; 4. B (MP 1,3); 5. C (MP 2,4). Latihan: Susun derivasi MP 3-tahap untuk argumen pemrosesan pesanan daring berisi 4 premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai aturan Silogisme Hipotetis untuk menyingkat rantai implikasi (dibahas di Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mempersiapkan pasangan negasinya, Modus Tollens, di Bab 3 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati baris antara (langsung menulis C dari A → B, B → C, A dengan label MP).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Modus Tollens</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan Modus Tollens (MT) sebagai penarikan kesimpulan mundur melalui penyangkalan konsekuen, termasuk kepekaan terhadap tanda negasi ganda.</p>
  <details>
  <summary><h3>A. Pola dasar penyangkalan konsekuen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan bentuk baku Modus Tollens dan alasan semantiknya bahwa akibat yang salah mustahil berasal dari sebab yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pasangan premis kondisional dan negasi konsekuen serta menurunkan negasi anteseden secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Asal istilah modus tollendo tollens; kaitan erat dengan kontraposisi (p → q ≡ ¬q → ¬p); posisi tautologi pendukung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema MT: (p → q), ¬q ⊢ ¬p. Tautologi pendukung: ((p → q) ∧ ¬q) → ¬p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan baris implikasi α → β. 2. Cari baris yang merupakan negasi dari β (yaitu ¬β). 3. Turunkan negasi dari α (yaitu ¬α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. Lampu → Listrik; 2. ¬Listrik; 3. ¬Lampu (MT 1, 2). Latihan: Tentukan kesimpulan sah dari tiga pasang premis MT sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan hukum kontraposisi sebagai aturan penggantian terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan simetris dengan Modus Ponens Bab 2 (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p atau q positif padahal MT selalu menambahkan satu lapisan negasi di depan anteseden.</p>
  </details>
  <details>
  <summary><h3>B. Menangani negasi pada anteseden dan konsekuen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedah kasus rawan salah saat premis implikasi sudah memuat tanda negasi, seperti ¬p → q atau p → ¬q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan MT tanpa kehilangan tanda negasi atau salah menghapus negasi ganda secara terburu-buru.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk p → ¬q dengan q (atau ¬¬q); bentuk ¬p → q dengan ¬q menghasilkan ¬¬p; penggunaan notasi negasi ganda yang jernih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara sintaktis ketat: dari p → ¬q dan ¬¬q diperoleh ¬p; dari ¬p → q dan ¬q diperoleh ¬¬p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempelkan satu simbol ¬ secara mekanis di depan seluruh α dan β tanpa menyederhanakan dulu. 2. Periksa tanda kurung pada rumus majemuk. 3. Bila menyederhanakan ¬¬p → p, tulis langkah terpisah atau catat aturan negasi ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. ¬Suhu → Beku; 2. ¬Beku; 3. ¬¬Suhu (MT 1, 2). Latihan: Terapkan MT secara ketat pada (A → ¬B), B (dengan catatan B ≡ ¬¬B) serta (¬A → ¬B), B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus deduksi intuisionistik yang menolak eliminasi negasi ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah error tanda negasi ganda yang sering merusak derivasi di Bab 12 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ¬(A ∧ B) dan ¬A ∧ ¬B sama saat mencocokkan negasi konsekuen.</p>
  </details>
  <details>
  <summary><h3>C. Penerjemahan dan penalaran mundur pada argumen faktual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menemukan penerapan Modus Tollens dalam pemecahan masalah medis, forensik, dan pemeliharaan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah gejala negatif ('mesin tidak menyala') menjadi premis MT untuk mengeliminasi dugaan penyebab.</p>
  <h4>Poin bahasan</h4>
  <p>Pola penalaran eliminasi diagnosis; indikator penyangkalan ('tidak terjadi', 'gagal', 'nihil'); verifikasi ulang implikasi awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostik MT: jika kondisi C pasti menghasilkan gejala G (C → G) dan G tidak muncul (¬G), maka C tidak terjadi (¬C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Formalkan hubungan sebab-akibat pasti sebagai C → G. 2. Catat hasil pengamatan negatif ¬G. 3. Tarik kesimpulan eliminasi ¬C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika baterai penuh maka indikator hijau menyala. Indikator hijau tidak menyala.' → B → H, ¬H ⊢ ¬B (baterai tidak penuh). Latihan: Susun langkah MT untuk tiga kasus troubleshooting jaringan komputer dan analisis uji laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan diagnosis probabilistik (Bayes) ketika implikasi hanya 'kemungkinan besar'.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi verbal Bab 2C ke arah penalaran mundur (Epp, 2020; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan MT pada aturan yang bukan sebab pasti (misalnya 'biasanya menyala').</p>
  </details>
  <details>
  <summary><h3>D. Membedakan Modus Tollens dari sesat pikir menegasi anteseden</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengontraskan langkah sah MT terhadap jebakan kembarannya ¬p dari p → q yang sering disangka sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan pola {p → q, ¬q} ⊢ ¬p dari pola sesat {p → q, ¬p} ⊢ ¬q hanya dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan posisi negasi (konsekuen vs anteseden); uji baris tandingan cepat pada p = S, q = B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MT menyangkal sisi KANAN (¬q ⊢ ¬p); menegasi anteseden menyangkal sisi KIRI (¬p ⊬ ¬q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sorot sisi mana yang disangkal oleh premis kedua. 2. Jika sisi kanan → sah (MT). 3. Jika sisi kiri → tidak sah (tolak dan buat baris tandingan p=S, q=B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika lulus maka senang; tidak lulus' tidak sah menyimpulkan 'tidak senang' karena bisa saja senang karena sebab lain (p=S, q=B). Latihan: Pisahkan enam argumen campuran ke kelompok MT sah atau sesat pikir.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam sesat pikir menegasi anteseden akan dirampungkan pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan preventif penting sebelum Bab 4 dan Bab 11 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda negasi di premis kedua otomatis mengaktifkan MT tanpa mengecek sisinya.</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan MP dan MT dalam pembuktian beralasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab melatih penulisan bukti pendek yang memadukan satu langkah maju (MP) dan satu langkah mundur (MT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara tepat apakah langkah berikutnya membutuhkan MP atau MT lalu menuliskan alasan bernomornya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan arah alur: fakta positif menggerakkan MP maju; fakta negatif menggerakkan MT mundur; verifikasi kelengkapan alasan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format alasan baris: `k. rumus_baru (MP i, j)` atau `(MT i, j)` dengan i, j &lt; k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa seluruh fakta non-implikasi yang tersedia. 2. Gunakan fakta positif pada anteseden (MP) dan fakta negatif pada konsekuen (MT). 3. Periksa kembali apakah target sudah tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. Q → R; 3. ¬R; 4. ¬Q (MT 2,3); 5. ¬P (MT 1,4). Latihan: Selesaikan dua pembuktian 5–6 baris yang mencampur MP dan MT.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggabungkan aturan disjungsi maupun konjungsi (Bab 5–6).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka jalan menuju perangkaian implikasi pada Silogisme Hipotetis di Bab 4 (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis alasan MT 2, 3 padahal yang disangkal adalah anteseden baris 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Silogisme Hipotetis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan Silogisme Hipotetis (HS) yang menyambungkan dua atau lebih pernyataan implikasi secara transitif dari ujung awal hingga ujung akhir.</p>
  <details>
  <summary><h3>A. Rantai implikasi transitif dua premis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan pola Silogisme Hipotetis (HS) dan memperlihatkan mekanisme penghapusan suku jembatan tengah q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi suku perantara yang sama di sisi konsekuen satu premis dan anteseden premis lain.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat transitivitas implikasi; penamaan lain 'aturan rantai' (chain rule); perbedaan hasil implikasi (p → r) dari fakta tunggal r.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema HS: (p → q), (q → r) ⊢ (p → r). Tautologi pendukung: ((p → q) ∧ (q → r)) → (p → r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari dua premis implikasi. 2. Cocokkan konsekuen premis pertama dengan anteseden premis kedua sebagai jembatan. 3. Sambungkan anteseden pertama langsung ke konsekuen kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. Rajin → Paham; 2. Paham → SiapUjian; 3. Rajin → SiapUjian (HS 1, 2). Latihan: Temukan pasangan premis yang membentuk HS sah dari daftar lima implikasi acak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan hubungan ekuivalensi dua arah (bikondisional) sampai pembahasan terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi trio aturan kondisional bersama MP (Bab 2) dan MT (Bab 3) (Hurley &amp; Watson, 2018; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil HS adalah r (fakta mutlak) padahal hasilnya tetap berupa implikasi p → r.</p>
  </details>
  <details>
  <summary><h3>B. Urutan premis acak dan pencocokan arah panah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menyusun ulang rantai HS ketika premis kedua (q → r) tertulis lebih dahulu daripada premis pertama (p → q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata rantai implikasi berdasarkan arah panah, bukan urutan nomor baris.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat simetris urutan premis HS; deteksi jembatan palsu (dua anteseden sama atau dua konsekuen sama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (q → r), (p → q) tetap sah menghasilkan p → r; sebaliknya (p → q), (p → r) tidak membentuk HS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar panah kecil di kertas buram untuk tiap premis (mis. p → q). 2. Rangkai panah searah dari kepala ke ekor. 3. Tolak pasangan yang kepalanya atau ekornya bertabrakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. C → D; 2. A → C menghasilkan 3. A → D (HS 2, 1), sedangkan 1. A → B; 2. C → B tidak menghasilkan A → C. Latihan: Susun ulang empat premis acak menjadi satu rantai HS valid dan tandai satu premis pengecoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi graf berarah DFS untuk ratusan implikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan ketelitian arah panah sebelum masuk ke rantai panjang pada subbab C (Klenk, 2008; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus dua anteseden yang sama (p → q dan p → r) seakan menjadi q → r.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun rantai HS tiga hingga empat langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mempraktikkan perangkaian beruntun untuk menyambungkan empat sampai lima pernyataan kondisional menjadi satu aturan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kesimpulan ujung-ke-ujung dengan mencatat setiap langkah perantara secara bernomor.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi penyambungan bertahap kiri-ke-kanan vs berpasangan; pencatatan rujukan baris akurat; pencegahan lompatan ilegal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari rantai p → q, q → r, r → s, s → t, diperlukan 3 penerapan HS berpasangan untuk menghasilkan p → t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan pasangan pertama (p → q dan q → r) menjadi p → r. 2. Sambungkan hasil itu dengan r → s menjadi p → s. 3. Sambungkan lagi dengan s → t menjadi p → t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. Q → R; 3. R → S; 4. P → R (HS 1,2); 5. P → S (HS 4,3). Latihan: Buat rantai 4-premis bertema alur proses produksi pabrik hingga menghasilkan implikasi ujung awal → ujung akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum pemangkasan siklus implikasi (p → q → p) sebagai pembuktian bikondisional penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin langkah demi langkah yang diperiksa ketat di Bab 12 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati baris antara dengan langsung menulis p → t dari empat premis tanpa langkah perantara.</p>
  </details>
  <details>
  <summary><h3>D. Menguji perbedaan HS dari rantai fakta MP dan MT</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca memilih secara strategis apakah akan merangkai implikasi dulu (HS) atau langsung memicu fakta (MP/MT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua jalur pembuktian valid (jalur HS + MP vs jalur MP beruntun) dan menilai mana yang lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan hasil akhir: target berbentuk p → t menuntut HS, target berbentuk fakta t menuntut MP/MT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tidak ada fakta atom awal p, maka satu-satunya aturan yang bisa memadukan p → q dan q → r adalah HS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lihat bentuk target kesimpulan: bila kondisional, prioritaskan HS. 2. Bila fakta tunggal, periksa apakah premis atom sudah tersedia untuk MP/MT. 3. Tulis bukti dengan langkah paling bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target 'p → s' dari p→q, q→r, r→s diselesaikan lewat HS; target 's' bila ditambah premis 'p' dapat diselesaikan lewat 3× MP atau 2× HS + 1× MP. Latihan: Tulis kedua jalur pembuktian untuk argumen 4 premis dan bandingkan panjang barisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi heuristik theorem prover otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2, 3, dan 4 ke strategi pemilihan aturan di Bab 13 (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Terjebak menunggu fakta p yang memang tidak disediakan padahal targetnya cukup implikasi p → s.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi HS pada analisis kebijakan dan efek domino</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan penggunaan HS dalam mengevaluasi klaim berantai di artikel ekonomi, lingkungan, maupun debat publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu rantai argumen kebijakan memiliki jembatan yang utuh atau ada satu mata rantai yang meleset.</p>
  <h4>Poin bahasan</h4>
  <p>Pencarian keselarasan makna suku jembatan (pencegahan equivocation); pembedaan rantai ketat dari rantai spekulatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai HS sah secara logika hanya jika arti proposisi jembatan q pada premis 1 identik dengan arti q pada premis 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Formalkan setiap kalimat sebab-akibat sebagai panah. 2. Periksa setiap titik sambungan: apakah konsekuen kiri tepat sama dengan anteseden kanan? 3. Tandai mata rantai yang terputus bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika tarif naik maka harga barang naik; jika biaya impor naik maka laba turun.' — rantai terputus karena 'harga barang naik' ≠ 'biaya impor naik'. Latihan: Audit dua paragraf argumen efek domino kebijakan transportasi kota.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai kebenaran empiris prediksi ekonomi di balik masing-masing premis.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk analisis teks iklan dan editorial pada Bab 15 (Copi, Cohen, &amp; Rodych, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan dua frasa yang terdengar mirip tetapi bermakna berbeda sebagai jembatan HS.</p>
  </details>
  <details>
  <summary><h3>F. Menyaring kesalahan fatal dalam penerapan Silogisme Hipotetis</h3></summary>
  <p><strong>Catatan:</strong> Latihan verifikasi terfokus pada empat kekeliruan khas HS: membalik hasil (r → p), membuang panah, jembatan tak cocok, dan memakai disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki empat jenis cacat penerapan HS pada cuplikan pembuktian simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Audit arah panah hasil; audit perangkai utama; uji baris tandingan untuk r → p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HS dari p → q dan q → r menghasilkan p → r, BUKAN r → p (kesalahan konversi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kedua premis memakai → sebagai perangkai utama. 2. Cocokkan ekor dan kepala jembatan. 3. Pastikan hasil akhir tetap memuat → dengan urutan awal → akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. P → Q; 2. Q → R; mengklaim 3. R → P (HS 1, 2) salah; buktikan gagal dengan P=S, Q=S, R=B. Latihan: Perbaiki tiga cuplikan bukti HS cacat beserta penjelasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian kontraposisi r → p menjadi ¬r → ¬p secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok aturan kondisional dan mengantar ke Silogisme Disjungtif di Bab 5 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim HS menghasilkan r → p karena merasa panah dapat dibalik sesuka hati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Silogisme Disjungtif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan Silogisme Disjungtif (DS) untuk memilih satu alternatif sah saat alternatif lainnya disangkal, termasuk kejelasan sifat disjungsi inklusif.</p>
  <details>
  <summary><h3>A. Pola dasar p ∨ q dengan penyangkalan salah satu sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip dasar eliminasi alternatif pada disjungsi inklusif p ∨ q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan DS baik ketika premis kedua menyangkal sisi kiri (¬p) maupun sisi kanan (¬q).</p>
  <h4>Poin bahasan</h4>
  <p>Kesimetrisan disjungsi inklusif; alasan semantik minimal satu cabang wajib bernilai B; pembedaan dari disjungsi eksklusif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema DS: (p ∨ q), ¬p ⊢ q dan secara simetris (p ∨ q), ¬q ⊢ p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari premis berangkai utama ∨. 2. Cari premis kedua berupa negasi dari salah satu cabangnya. 3. Turunkan cabang yang tersisa secara utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. KirimEmail ∨ Telepon; 2. ¬KirimEmail; 3. Telepon (DS 1, 2). Latihan: Terapkan DS pada tiga pasang premis, termasuk satu kasus dengan cabang majemuk (A ∧ B) ∨ C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjadikan penegasan satu sisi sebagai aturan eliminasi (karena p ∨ q inklusif).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan inferensi utama di luar implikasi (Hurley &amp; Watson, 2018; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap DS hanya boleh menyangkal sisi kiri dan menolak menyangkal sisi kanan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus penyangkalan cabang yang sudah bernilai negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mencegah kesalahan tanda saat premis disjungsi memuat bentuk ¬p ∨ q dan premis keduanya berupa p (atau ¬¬p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan negasi terhadap cabang negatif secara cermat agar tidak tersesat saat mereduksi negasi ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan (¬p ∨ q) dengan p (p ≡ ¬¬p); pasangan (p ∨ ¬q) dengan q; penulisan negasi eksplisit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari ¬p ∨ q dan p dapat disimpulkan q (karena p menyangkal ¬p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang kedua cabang secara terpisah. 2. Periksa apakah premis kedua berlawanan nilai persis dengan salah satu cabang. 3. Turunkan cabang pasangan lainnya tanpa mengubah tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. ¬ServerAktif ∨ ModeCadangan; 2. ServerAktif; 3. ModeCadangan (DS 1, 2). Latihan: Terapkan DS pada (¬A ∨ ¬B), A serta (C ∨ ¬D), D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eliminasi disjungsi umum berbasis asumsi kasus (proof by cases).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi negasi seperti pada Bab 3B (Klenk, 2008; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari ¬¬A secara kaku lalu bingung saat premis yang tersedia tertulis langsung A.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya sesat pikir afirmasi disjungtif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan mengapa dari p ∨ q dan p tidak sah menyimpulkan ¬q pada disjungsi inklusif logika standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan disjungsi inklusif ('atau') dari eksklusif ('atau ... tetapi tidak keduanya') dalam argumen verbal.</p>
  <h4>Poin bahasan</h4>
  <p>Uji baris tandingan p = B, q = B; kata penanda eksklusivitas ('pilih tepat satu', 'saling lepas'); risiko salah tafsir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada logika standar, {p ∨ q, p} ⊬ ¬q karena penugasan p = B, q = B membuat premis B tetapi kesimpulan S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kata 'atau' di soal bersifat inklusif atau dinyatakan eksklusif secara eksplisit. 2. Jika inklusif, tolak penarikan kesimpulan ¬q dari p. 3. Sertakan baris tandingan p=B, q=B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Syarat diskon: punya kartu anggota atau belanja ≥ Rp200.000. Budi punya kartu anggota.' Tidak sah menyimpulkan Budi belanja &lt; Rp200.000. Latihan: Nilai tiga argumen pilihan 'atau' apakah sah memakai DS atau termasuk afirmasi disjungtif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator XOR secara mendalam di luar perbandingan inklusif vs eksklusif.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin batas disjungsi yang dipakai lagi pada resolusi di Bab 9 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Secara otomatis memperlakukan setiap kata 'atau' dalam soal logika sebagai eksklusif (XOR).</p>
  </details>
  <details>
  <summary><h3>D. Penerapan DS dalam argumen eliminasi sehari-hari</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan DS untuk mempersempit pilihan jadwal, rute perjalanan, atau penyebab gangguan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan argumen eliminasi multi-pilihan menjadi kombinasi disjungsi dan penyangkalan beruntun.</p>
  <h4>Poin bahasan</h4>
  <p>Eliminasi bertahap dari 3 pilihan (A ∨ B ∨ C) ke 2 pilihan hingga 1 pilihan tunggal; penataan tanda kurung asosiatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ((A ∨ B) ∨ C) dan ¬C, satu langkah DS menghasilkan (A ∨ B); tambahan ¬A menghasilkan B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh kemungkinan yang diketahui sebagai disjungsi. 2. Catat bukti penyangkalan untuk tiap opsi yang gugur. 3. Terapkan DS satu per satu sampai tersisa satu kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Gangguan berasal dari modem, kabel, atau penyedia layanan. Kabel normal dan modem normal.' → ((M ∨ K) ∨ L), ¬K, ¬M ⊢ L. Latihan: Selesaikan teka-teki penentuan lokasi rapat dari 4 kemungkinan ruangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode eliminasi Sudoku besar yang membutuhkan pencabangan rekursif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami ke soal cerita berantai di Bab 17 (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret dua opsi sekaligus dalam satu langkah tanpa menulis pengelompokan tanda kurung yang jelas.</p>
  </details>
  <details>
  <summary><h3>E. Mengintegrasikan DS dengan MP dan MT dalam satu bukti</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memadukan tiga aturan inti (MP, MT, DS) dalam pembuktian deduktif 5–7 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan urutan optimal penerapan MT, MP, dan DS untuk membuka kesimpulan tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Pola klasik: MT menghasilkan ¬p → membuka DS atas (p ∨ q) → menghasilkan q → memicu MP atas (q → r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesimpulan negatif dari MT langsung dapat dipakai sebagai premis penyangkal bagi DS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai fakta awal yang bisa memicu MP atau MT. 2. Gunakan hasil negatif untuk memicu DS. 3. Catat setiap nomor baris rujukan di samping nama aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. ¬Q; 3. P ∨ R; 4. R → S; 5. ¬P (MT 1,2); 6. R (DS 3,5); 7. S (MP 4,6). Latihan: Selesaikan dua pembuktian integratif 6–7 baris yang memadukan MP, MT, dan DS.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai aturan Konjungsi/Penyederhanaan (dibahas pada Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan aturan pasangan ∧ di Bab 6 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah merujuk urutan nomor baris pada alasan DS saat bukti sudah lebih dari lima baris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konjungsi dan Penyederhanaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pasangan aturan untuk perangkai ∧: Konjungsi (Conj) untuk merakit dua fakta terpisah, dan Penyederhanaan (Simp) untuk memecah konjungsi menjadi komponen tunggal.</p>
  <details>
  <summary><h3>A. Aturan Konjungsi (Conj) untuk menggabungkan dua baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara membentuk satu rumus majemuk p ∧ q dari dua baris terpisah yang sama-sama sudah terbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Conj guna menyusun target kesimpulan berbentuk konjungsi maupun menyediakan anteseden majemuk bagi MP.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kedua komponen sudah ada pada baris terpisah sebelumnya; urutan gabungan (p ∧ q vs q ∧ p) sesuai kebutuhan langkah berikut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema Conj: p, q ⊢ p ∧ q. Tautologi pendukung: (p ∧ q) → (p ∧ q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan komponen p sudah terbukti pada baris i. 2. Pastikan komponen q sudah terbukti pada baris j. 3. Tulis p ∧ q dengan tanda kurung pelindung bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. A; 2. B; 3. A ∧ B (Conj 1, 2). Jika ada premis 4. (A ∧ B) → C, maka 5. C (MP 4, 3). Latihan: Gunakan Conj untuk memicu MP pada tiga pasang premis majemuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengizinkan penggabungan baris di luar lingkup asumsi aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat perakit utama yang sebelumnya belum tersedia pada Bab 2–5 (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap A dan B di dalam satu baris terpisah otomatis bisa langsung memicu (A ∧ B) → C tanpa langkah Conj eksplisit.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Penyederhanaan (Simp) untuk mengekstrak bagian konjungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedah cara memecah premis berbentuk p ∧ q menjadi p saja atau q saja agar komponennya bisa dipakai aturan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak sisi kiri maupun sisi kanan dari konjungsi majemuk dengan aman.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat simetris Simp (pada logika klasik modern); kewajiban perangkai utama wajib ∧; perbedaan dari pemecahan ilegal disjungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema Simp: (p ∧ q) ⊢ p dan (p ∧ q) ⊢ q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan baris yang dipecah memiliki perangkai utama ∧. 2. Pilih cabang kiri atau kanan yang dibutuhkan langkah berikutnya. 3. Salin cabang terpilih utuh beserta tanda kurungnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (A → B) ∧ ¬C; 2. A → B (Simp 1); 3. ¬C (Simp 1). Latihan: Ekstrak komponen relevan dari empat premis konjungsi bertingkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan konvensi: beberapa buku lama (seperti edisi awal Copi) hanya mengizinkan Simp sisi kiri sebelum komutasi; buku ini mengikuti konvensi modern Rosen &amp; Hurley kedua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembuka premis yang terkunci di dalam konjungsi (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Simp pada rumus disjungsi (p ∨ q ⊢ p) atau pada subrumus di dalam implikasi ((p ∧ q) → r ⊢ p).</p>
  </details>
  <details>
  <summary><h3>C. Menganalisis argumen verbal berkonjungsi dalam laporan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca mengekstrak bagian fakta penting dari kalimat majemuk bertanda 'dan', 'serta', 'tetapi', dan 'sementara'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat laporan padat menjadi konjungsi lalu menyederhanakannya untuk menguji kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kata 'tetapi/meskipun/namun' ke ∧; pemecahan klaim ganda dalam satu kalimat panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baik 'A dan B' maupun 'A tetapi B' keduanya dimodelkan sebagai A ∧ B sehingga mengizinkan Simp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah kalimat majemuk menjadi proposisi atom A dan B. 2. Tulis sebagai A ∧ B. 3. Terapkan Simp untuk memperoleh fakta yang relevan bagi aturan MP, MT, atau DS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Stok cukup tetapi kurir terlambat. Jika stok cukup maka pesanan dikemas.' → (S ∧ T), (S → K) ⊢ K (Simp 1, MP 2,3). Latihan: Analisis tiga pernyataan laporan proyek berisi 'meskipun' dan 'serta'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas nuansa pragmatis pertentangan emosi di balik kata 'tetapi'.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan bahasa alami ke penggunaan Simp (Epp, 2020; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata 'tetapi' tidak bisa disederhanakan karena terasa seperti negasi.</p>
  </details>
  <details>
  <summary><h3>D. Mendeteksi kesalahan penggunaan Conj dan Simp</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti tiga kesalahan klasik: menyederhanakan disjungsi, menyederhanakan anteseden implikasi, dan menggabungkan variabel asing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap dan menolak langkah Simp atau Conj ilegal di dalam sebuah draf pembuktian.</p>
  <h4>Poin bahasan</h4>
  <p>Audit perangkai utama ∧; uji baris tandingan untuk p ∨ q ⊢ p; verifikasi kedua baris sumber Conj memang sudah diturunkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simp HANYA berlaku bila perangkai utama adalah ∧; p ∨ q ⊬ p (gagal saat p = S, q = B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek label Simp: pastikan simbol utama baris rujukan adalah ∧. 2. Cek label Conj: pastikan kedua baris rujukan ada dan tidak memakai huruf di luar premis. 3. Tolak jika melanggar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. (P ∧ Q) → R menyimpulkan 2. P → R (Simp 1) SALAH secara fatal karena perangkai utama baris 1 adalah →. Latihan: Audit empat baris pembuktian yang menyelipkan Simp/Conj ilegal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan pelemahan kondisional di luar daftar delapan aturan baku.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi pemeriksaan deret bukti ketat pada Bab 12 dan Bab 16 (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan bagian dalam tanda kurung anteseden seakan berdiri sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian multi-aturan: MP, MT, HS, DS, Conj, dan Simp</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab menguji sintesis keenam aturan dasar yang telah dipelajari dalam satu pembuktian 7–8 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah premis konjungsi, menjalankan rantai MP/MT/DS, lalu merakit kembali hasil dengan Conj.</p>
  <h4>Poin bahasan</h4>
  <p>Pola sandwich bukti: Simp di awal → deduksi inti (MP/MT/HS/DS) di tengah → Conj di akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah wajib menyertakan nomor baris, rumus hasil, nama aturan, dan daftar nomor baris rujukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Simp untuk membongkar seluruh premis konjungsi di awal. 2. Jalankan MP/MT/HS/DS hingga komponen target terkumpul. 3. Rakit komponen target dengan Conj.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (P ∧ Q) ∧ (P → R); 2. R → S; Target: S ∧ Q. Bukti: 3. P ∧ Q (Simp 1); 4. P → R (Simp 1); 5. P (Simp 3); 6. Q (Simp 3); 7. R (MP 4, 5); 8. S (MP 2, 7); 9. S ∧ Q (Conj 8, 6). Latihan: Kerjakan dua pembuktian 7–9 baris dengan pola Simp–Inti–Conj yang terverifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai aturan Penambahan Disjungsi (Bab 7), Dilema Konstruktif (Bab 8), atau Resolusi (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar pembaca pada aturan Penambahan Disjungsi (Add) yang unik di Bab 7 (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan Simp berulang pada konjungsi bersarang (P ∧ Q) ∧ R untuk memperoleh Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aturan Penambahan Disjungsi (Addition)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah aturan Penambahan Disjungsi (Add) yang sekilas tampak mengherankan karena mengizinkan kita menyambungkan sembarang proposisi baru melalui perangkai ∨.</p>
  <details>
  <summary><h3>A. Mengapa p ⊢ p ∨ q sah secara deduktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan alasan semantis dan tabel kebenaran di balik sahnya penambahan disjungsi inklusif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara semantis bahwa setiap kali p bernilai benar, p ∨ q pasti benar apa pun nilai q.</p>
  <h4>Poin bahasan</h4>
  <p>Disjungsi inklusif (∨) cukup membutuhkan satu disjung benar; pelestarian kebenaran Add; kontras dengan disjungsi eksklusif (⊕).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema Add: p ⊢ p ∨ q (atau p ⊢ q ∨ p). Tautologi pendukung: p → (p ∨ q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi bahwa rumus sumber p sudah terbukti pada baris i. 2. Pilih disjung q yang dibutuhkan target atau aturan berikutnya. 3. Tulis p ∨ q dengan alasan Add i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. H ('Hari ini hujan') sah menyimpulkan 2. H ∨ P ('Hari ini hujan atau pasar tutup') karena nilai benar H menjamin seluruh disjungsi benar. Latihan: Tunjukkan dengan tabel 4 baris bahwa p → (p ∨ q) adalah tautologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk disjungsi eksklusif (XOR): p ⊬ p ⊕ q saat p = B dan q = B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan penambahan pertama yang memperkenalkan variabel baru ke dalam bukti (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Add menghasilkan informasi faktual baru tentang q, padahal Add justru melemahkan kekuatan klaim.</p>
  </details>
  <details>
  <summary><h3>B. Peran Add sebagai jembatan menuju MP dan DS</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan nilai strategis Add untuk membentuk anteseden berbentuk disjungsi yang dibutuhkan premis implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan sebuah target atau premis (A ∨ B) → C menuntut penggunaan Add.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi kerja mundur (working backward) mencari disjungsi; pemasangan Add bersama MP, MT, dan DS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola jembatan Add–MP: dari p dan (p ∨ q) → r, turunkan p ∨ q (Add), lalu simpulkan r (MP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada implikasi beranteseden disjungsi (p ∨ q) → r. 2. Cek apakah salah satu cabangnya (p atau q) sudah terbukti. 3. Bentuk p ∨ q lewat Add lalu jalankan MP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. A; 2. (A ∨ B) → C; 3. A ∨ B (Add 1); 4. C (MP 2, 3). Tanpa Add, premis 2 tidak dapat dipicu. Latihan: Selesaikan tiga bukti 4–5 baris yang membutuhkan Add untuk membuka premis implikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggabungkan Add dengan Dilema Konstruktif yang dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan Add dengan keterampilan strategi pemilihan aturan di Bab 14 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di tengah bukti karena menganggap huruf B pada (A ∨ B) → C wajib dibuktikan secara terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Add untuk membentuk target kesimpulan disjungtif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menyusun kesimpulan akhir berbentuk p ∨ q bahkan ketika q tidak pernah muncul di premis mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong jalur bukti menjadi cukup membuktikan satu sisi target lalu menutupnya dengan Add.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan Add pada baris terakhir bukti; urutan kiri/kanan disjung; pembatasan hanya menambah proposisi yang relevan dengan target.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika target akhir adalah X ∨ Y, cukup buktikan X lalu terapkan Add untuk memperoleh X ∨ Y (atau buktikan Y lalu terapkan Add).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati bentuk target akhir. 2. Jika target berbentuk disjungsi X ∨ Y, periksa cabang mana yang lebih mudah diturunkan dari premis. 3. Setelah memperoleh satu cabang, tulis X ∨ Y dengan Add.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. P; Target: Q ∨ R. Bukti: 3. Q (MP 1, 2); 4. Q ∨ R (Add 3). Latihan: Buktikan dua argumen ber-target disjungsi dengan variabel baru yang tidak tercantum di premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum De Morgan untuk membongkar negasi disjungsi (aturan ekuivalensi di luar delapan aturan inferensi dasar).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya keluwesan pembuktian langsung sebelum memasuki sistem lengkap Bab 12 (Copi, Cohen, &amp; Rodych, 2019; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari cara menurunkan variabel R dari premis yang sama sekali tidak menyebut R.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan umum: menyalahartikan Add sebagai konjungsi atau XOR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti miskonsepsi bahwa menambahkan proposisi dengan 'atau' sama berbahayanya dengan menambahkannya dengan 'dan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tegas Add (sah untuk ∨) dari langkah ilegal penambahan ∧ maupun ⊕.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan p ⊢ p ∨ q (valid) terhadap p ⊬ p ∧ q (tidak valid) dan p ⊬ p ⊕ q (tidak valid); uji baris tandingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris tandingan untuk p ⊬ p ∧ q: p = B, q = S membuat premis B tetapi konjungsi S. Baris tandingan untuk p ⊬ p ⊕ q: p = B, q = B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa perangkai pada baris berlabel Add. 2. Pastikan perangkai utama adalah ∨ inklusif. 3. Pastikan salah satu disjung persis sama dengan baris rujukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Langkah '1. A; 2. A ∧ B (Add 1)' tidak sah karena kebenaran A tidak menjamin kebenaran B. Latihan: Evaluasi lima draf langkah Add dan tandai yang melanggar jenis perangkai atau tanda kurung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika modal atau relevansi non-klasik yang menolak prinsip pelemahan disjungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi deteksi kesalahan bukti pada Bab 16 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda kurung ketika menerapkan Add pada rumus majemuk, misalnya dari P → Q menulis P → Q ∨ R alih-alih (P → Q) ∨ R.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Add dalam bukti ber-7 hingga 8 baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memadukan Add dengan MP, MT, HS, DS, Conj, dan Simp pada pembuktian menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pembuktian lengkap yang memerlukan Add di tengah maupun di akhir deret.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi dua fungsi Add (pembuka premis dan penutup target); pelacakan baris rujukan yang rapi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah Add wajib menuliskan satu nomor baris rujukan dan rumus baru dalam tanda kurung pelindung bila berisi perangkai lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak fakta tunggal dengan Simp. 2. Gunakan Add untuk memicu premis implikasi berdisjungsi. 3. Lanjutkan MP/MT/DS/Conj hingga target tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P ∧ Q; 2. (P ∨ R) → S; Target: S ∧ (Q ∨ T). Bukti: 3. P (Simp 1); 4. Q (Simp 1); 5. P ∨ R (Add 3); 6. S (MP 2, 5); 7. Q ∨ T (Add 4); 8. S ∧ (Q ∨ T) (Conj 6, 7). Latihan: Selesaikan dua pembuktian 7–8 baris berpola serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai Dilema Konstruktif (Bab 8) maupun Resolusi (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka jalan menuju percabangan implikasi pada Bab 8 (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cabang Q dari baris 1 sehingga gagal membentuk konjungsi target di baris akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dilema Konstruktif (Constructive Dilemma)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Dilema Konstruktif (CD), yaitu aturan inferensi bercabang yang menggabungkan dua implikasi dengan satu disjungsi atas kedua antesedennya.</p>
  <details>
  <summary><h3>A. Struktur dan tautologi pendukung Dilema Konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme CD sebagai versi ganda dari Modus Ponens yang bekerja atas dua kemungkinan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk baku CD dan memverifikasi validitasnya melalui tautologi maupun analisis kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Premis konjungsi dua implikasi (p → q) ∧ (r → s) dan premis disjungsi anteseden p ∨ r; kesimpulan disjungsi konsekuen q ∨ s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema CD: (p → q) ∧ (r → s), p ∨ r ⊢ q ∨ s. Varian dua premis terpisah: p → q, r → s, p ∨ r ⊢ q ∨ s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi dua implikasi p → q dan r → s. 2. Pastikan disjungsi p ∨ r memuat kedua anteseden. 3. Simpulkan disjungsi kedua konsekuen q ∨ s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (A → B) ∧ (C → D); 2. A ∨ C; 3. B ∨ D (CD 1, 2). Jika A benar maka B benar; jika C benar maka D benar; karena salah satunya benar, B ∨ D pasti benar. Latihan: Tulis skema CD untuk tiga pasang implikasi dengan rumus negasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas Dilema Destruktif (DD) sebagai aturan wajib terpisah, karena dapat diturunkan dari MT dan CD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pola MP (Bab 2) dan disjungsi (Bab 5) menjadi penalaran kasus ganda (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan konsekuen pada premis disjungsi lalu menyimpulkan disjungsi anteseden (kesalahan afirmasi konsekuen ganda).</p>
  </details>
  <details>
  <summary><h3>B. Varian CD sederhana (dua implikasi berkonsekuen sama)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus khusus ketika kedua cabang implikasi mengarah pada satu kesimpulan yang sama (p → q dan r → q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola 'bagaimanapun pilihannya, hasilnya tetap q' yang sering muncul dalam debat dan kebijakan.</p>
  <h4>Poin bahasan</h4>
  <p>Dari (p → q) ∧ (r → q) dan p ∨ r diperoleh q ∨ q yang ekuivalen dengan q (atau langsung dipakai pada kasus nyata).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola sederhana: p → q, r → q, p ∨ r ⊢ q ∨ q (idempoten setara q). Dalam standar Copi/Hurley, tulis q ∨ q pada aturan CD murni sebelum reduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kedua implikasi memiliki konsekuen identik q. 2. Terapkan CD untuk memperoleh q ∨ q. 3. Reduksi menjadi q bila sistem mengizinkan aturan idempoten (atau tandai konvensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (H → T) ∧ (M → T); 2. H ∨ M; 3. T ∨ T (CD 1, 2). Secara makna, T pasti terjadi baik saat H maupun saat M benar. Latihan: Formulasikan dua dilema sehari-hari yang selalu bermuara pada satu konsekuensi sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas pembahasan ke aturan ekuivalensi Tautologi (Taut: p ∨ p ⇔ p) secara mendalam karena fokus buku ini adalah aturan inferensi satu arah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kaitan CD dengan bukti berdasarkan kasus (proof by cases) pada diskret (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat dari p → q, r → q, p ∨ r ke q dalam sistem ketat yang mewajibkan langkah CD tertulis q ∨ q.</p>
  </details>
  <details>
  <summary><h3>C. Menganalisis dilema retoris dalam diskusi dan kebijakan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca membedah argumen bercabang di pidato, rapat, atau artikel opini menggunakan CD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan argumen 'jika A maka B, jika C maka D, padahal A atau C' menjadi kerangka CD yang teruji.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan antara validitas struktur CD dan kebenaran premis disjungtif (apakah opsi ketiga disembunyikan / false dilemma).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dilema semu (false dilemma) terjadi secara informal ketika premis p ∨ r ternyata salah karena masih ada alternatif ketiga t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak kedua pernyataan kondisional. 2. Ekstrak pernyataan pilihan disjungtif. 3. Uji apakah struktur cocok CD (validitas), lalu periksa secara kritis apakah premis p ∨ r mencakup seluruh kenyataan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika naikkan harga, pembeli turun; jika tahan harga, margin tipis. Kita harus naikkan atau tahan harga. Jadi pembeli turun atau margin tipis.' Struktur valid secara CD, tetapi premis disjungtif dapat diuji terhadap opsi ketiga (efisiensi biaya). Latihan: Bedah dua kutipan dilema kebijakan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas taksonomi lengkap sesat pikir informal di luar dilema semu yang berkaitan langsung dengan premis CD.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan penalaran formal ke evaluasi argumen nyata pada Bab 15 dan Bab 18 (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak struktur logis CD hanya karena tidak menyukai pilihan di dalam premis disjungtifnya.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan premis CD dengan Konjungsi (Conj)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengajarkan cara merakit dua baris implikasi terpisah menggunakan Conj agar cocok dengan format baku CD satu-baris konjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah dua implikasi terpisah (baris i dan baris j) menjadi konjungsi sebelum memanggil CD.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan konvensi Hurley (CD memakai 2 premis: (p → q) ∧ (r → s) dan p ∨ r) dibanding Rosen/Epp (CD sering ditulis 3 premis terpisah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola perakitan: 1. p → q; 2. r → s; 3. p ∨ r; 4. (p → q) ∧ (r → s) (Conj 1, 2); 5. q ∨ s (CD 4, 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari dua implikasi yang dibutuhkan. 2. Gabungkan keduanya dengan Conj bila format guru mensyaratkan satu premis konjungsi. 3. Panggil CD dengan rujukan baris konjungsi dan baris disjungsi anteseden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. R → S; 3. P ∨ R; 4. (P → Q) ∧ (R → S) (Conj 1, 2); 5. Q ∨ S (CD 4, 3). Latihan: Tulis ulang tiga bukti CD gaya 3-premis menjadi gaya ketat 2-premis dengan langkah Conj.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan satu notasi penulis tunggal; buku ini secara transparan mencatat konvensi 2-premis Hurley/Copi dan menyebut padanan 3-premis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan Conj (Bab 6) dengan ketertiban penulisan bukti formal (Bab 12) (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membungkus kedua implikasi dengan tanda kurung saat menggabungkannya: P → Q ∧ R → S tidak sah dan ambigu.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi CD dengan DS, MT, dan Add</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memadukan Dilema Konstruktif dengan aturan lain untuk menuntaskan bukti 6–8 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi CD lalu memanfaatkan hasil q ∨ s sebagai bahan bakar Silogisme Disjungtif (DS).</p>
  <h4>Poin bahasan</h4>
  <p>Pola CD diikuti DS (CD menghasilkan q ∨ s, negasi ¬q memicu s); pola Add membentuk premis p ∨ r bagi CD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi khas: CD (menghasilkan q ∨ s) + ¬q (dari MT atau premis) ⊢ s (DS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk konjungsi implikasi bila belum tersedia. 2. Terapkan CD untuk mendapatkan disjungsi konsekuen q ∨ s. 3. Hilangkan salah satu cabang memakai DS jika negasinya tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (P → Q) ∧ (R → S); 2. P ∨ R; 3. ¬Q; 4. S → T; Target: T. Bukti: 5. Q ∨ S (CD 1, 2); 6. S (DS 5, 3); 7. T (MP 4, 6). Latihan: Selesaikan dua pembuktian integratif 7–8 baris yang memakai CD dan DS.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai Aturan Resolusi yang akan dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantar pembaca pada aturan penting ilmu komputer, Resolusi, di Bab 9 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil CD (Q ∨ S) tidak bisa dipecah lebih lanjut meskipun ¬Q atau ¬S sudah terbukti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aturan Resolusi (Resolution)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas Aturan Resolusi, fondasi penalaran otomatis dan pembuktian teorema pada ilmu komputer yang menyederhanakan dua klausa disjungtif dengan literal yang saling bertentangan.</p>
  <details>
  <summary><h3>A. Bentuk baku Resolusi dan cara kerjanya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedah bagaimana dua disjungsi yang memuat literal p dan ¬p saling meniadakan sehingga menyisakan gabungan literal sisanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pasangan literal komplementer (p dan ¬p) dan menulis resolven q ∨ r secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi literal (variabel atau negasinya), klausa disjungtif, literal komplementer, dan resolven; tautologi pendukung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema Resolusi: p ∨ q, ¬p ∨ r ⊢ q ∨ r. Tautologi pendukung: ((p ∨ q) ∧ (¬p ∨ r)) → (q ∨ r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kedua premis berbentuk disjungsi. 2. Temukan tepat satu pasang literal yang saling meniadakan (p dan ¬p). 3. Hapus pasangan tersebut dan gabungkan seluruh literal sisanya dengan ∨.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. A ∨ B; 2. ¬A ∨ C; 3. B ∨ C (Res 1, 2). Jika A benar maka C benar; jika A salah maka B benar; jadi B ∨ C pasti benar. Latihan: Tentukan resolven dari empat pasang klausa disjungtif sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma DPLL penuh atau resolusi predikat (unifikasi Skolem).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan aturan utama ilmu komputer dari sistem Rosen setelah aturan klasik Hurley (Rosen, 2019; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus dua pasang literal komplementer sekaligus dalam satu langkah (misal A ∨ B dan ¬A ∨ ¬B menghasilkan kontradiksi palsu alih-alih tautologi B ∨ ¬B atau A ∨ ¬A).</p>
  </details>
  <details>
  <summary><h3>B. Resolusi sebagai generalisasi DS dan HS</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan keanggunan Resolusi karena dapat menyatukan Silogisme Disjungtif dan Silogisme Hipotetis dalam satu pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa DS dan HS adalah kasus khusus dari aturan Resolusi.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan DS: (p ∨ q) dan ¬p (dilihat sebagai ¬p ∨ ⊥) menghasilkan q; hubungan HS: (¬p ∨ q) dan (¬q ∨ r) menghasilkan (¬p ∨ r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena implikasi x → y setara dengan ¬x ∨ y, maka (p → q) ∧ (q → r) menjadi (¬p ∨ q) ∧ (¬q ∨ r) ⊢ ¬p ∨ r ≡ p → r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah implikasi ke bentuk disjungsi ¬x ∨ y. 2. Terapkan Resolusi pada literal komplementer q dan ¬q. 3. Kembalikan hasil ¬p ∨ r menjadi p → r bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. ¬P ∨ Q (ekuivalen P → Q); 2. ¬Q ∨ R (ekuivalen Q → R); 3. ¬P ∨ R (Res 1, 2), ekuivalen P → R. Latihan: Tulis ulang satu argumen HS dan satu argumen DS ke bentuk Resolusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan hafalan aturan ekuivalensi penuh di luar konversi implikasi x → y ≡ ¬x ∨ y.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (HS) dan Bab 5 (DS) ke kerangka penyederhanaan komputasional Bab 9 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Resolusi dan Silogisme Disjungtif menghasilkan nilai kesimpulan berbeda pada pasangan klausa yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya menghapus dua pasang literal sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti jebakan paling fatal dalam Resolusi: menyingkirkan p/¬p DAN q/¬q dalam satu langkah tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan menghindari resolusi ganda ilegal yang dapat melahirkan kontradiksi palsu.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis kasus (A ∨ B) dan (¬A ∨ ¬B): resolusi pada A menghasilkan B ∨ ¬B (tautologi); resolusi pada B menghasilkan A ∨ ¬A (tautologi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ketat: tepat SATU pasang literal komplementer dihapus per langkah Resolusi; klausa B ∨ ¬B bernilai selalu benar, bukan klausa kosong (□).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek berapa pasang literal komplementer yang ada di antara dua klausa. 2. Jika ada lebih dari satu pasang, pilih hanya satu pasang untuk diresolusi. 3. Sisa literal lainnya tetap wajib ditulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. P ∨ Q dan 2. ¬P ∨ ¬Q, hasil benar hanyalah Q ∨ ¬Q (atau P ∨ ¬P), BUKAN klausa kosong (kontradiksi). Uji saat P = B, Q = S: kedua premis benar! Latihan: Uji dua pasangan klausa jebakan yang memiliki dua literal komplementer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penghapusan klausa tautologis dalam optimasi solver SAT industri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat ketelitian teknis sebelum membahas kesalahan umum pembuktian pada Bab 16 (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus P/¬P dan Q/¬Q serentak sehingga keliru mengklaim dua premis yang konsisten ternyata saling bertentangan.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Resolusi pada pemeriksaan konsistensi aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan cara Resolusi mendeteksi konflik logis di antara sekumpulan syarat sistem atau aturan bisnis berbentuk klausa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rantai Resolusi untuk membuktikan bahwa seperangkat aturan tidak saling bertentangan atau justru memicu klausa kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep klausa unit (satu literal); penurunan klausa kosong (□) dari p dan ¬p; pemodelan aturan sederhana sebagai klausa disjungtif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sekelompok premis dapat diresolusi hingga menurunkan dua literal berlawanan x dan ¬x, maka himpunan premis tersebut tidak konsisten (kontradiktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis setiap aturan ke bentuk klausa disjungtif. 2. Cari resolusi yang melibatkan klausa unit terlebih dahulu. 3. Lanjutkan hingga mencapai target atau menemukan x dan ¬x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan 1. ¬A ∨ B (Jika admin, boleh hapus); 2. ¬B (Tidak boleh hapus); 3. A (Pengguna admin). Res(1,2) → ¬A. Bertemu baris 3 (A): konflik! Sistem aturan tidak konsisten untuk pengguna tersebut. Latihan: Audit konsistensi 4 klausa aturan izin akses sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas resolusi berbasis kode Prolog atau SAT solver modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori logika proposisional dengan penalaran otomatis dan kasus organisasi Bab 18 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan klausa unit sehingga terjebak menghasilkan klausa disjungtif panjang yang tidak menyempit.</p>
  </details>
  <details>
  <summary><h3>E. Menyelesaikan pembuktian pendek dengan Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab melatih penerapan Resolusi bersama aturan lain dalam pembuktian 5–7 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan Resolusi lebih ringkas daripada kombinasi DS, HS, dan CD.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan panjang bukti menggunakan Resolusi dibanding rute konvensional; kombinasi Resolusi + Add/Conj.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi valid langsung pada dua klausa disjungtif: p ∨ q, ¬p ∨ r ⊢ q ∨ r (serta urutan bebas di dalam disjungsi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi dua premis disjungsi yang berbagi variabel dengan tanda negasi berlawanan. 2. Terapkan Resolusi untuk memendekkan rantai. 3. Lanjutkan dengan MP/MT/DS/Conj/Add.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P ∨ Q; 2. ¬P ∨ R; 3. ¬Q; 4. R → S; Target: S. Bukti: 5. Q ∨ R (Res 1, 2); 6. R (DS 5, 3); 7. S (MP 4, 6). Latihan: Bandingkan dua cara pembuktian (dengan Resolusi vs tanpa Resolusi) untuk soal 4 premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Setelah Bab 9, seluruh delapan/sembilan aturan inferensi inti selesai; Bab 10–11 beralih ke analisis kesalahan formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok aturan valid (Bab 2–9) dan mengantar pembaca pada kesalahan formal (Bab 10–11) (Rosen, 2019; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Resolusi pada rumus konjungsi p ∧ q dan ¬p ∧ r padahal perangkai utamanya bukan disjungsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Mengafirmasi Konsekuen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sesat pikir formal paling sering terjadi dalam penalaran kondisional: Affirming the Consequent (p → q, q ⊬ p), beserta cara membuktikannya tidak valid.</p>
  <details>
  <summary><h3>A. Pola formal dan bukti ketidakvalidan dengan baris tandingan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa membenarkan akibat q tidak pernah menjamin sebab p dalam implikasi satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola mengafirmasi konsekuen dan membuktikan ketidakvalidannya lewat satu baris penugasan nilai kebenaran.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur salah p → q, q ⊢ p; perbandingan langsung dengan MP (sah) dan MT (sah); bukti baris tandingan tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris tandingan baku: p = S, q = B. Hasil: p → q bernilai S → B = B, premis q bernilai B, tetapi kesimpulan p bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan argumen dengan skema p → q, q ⊢ p. 2. Tetapkan nilai S pada kesimpulan p dan B pada premis q. 3. Periksa bahwa p → q tetap bernilai B sehingga argumen terbukti tidak valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika lampu mati maka ruangan gelap. Ruangan gelap. Jadi lampu mati.' Tidak valid karena bisa saja lampu hidup tetapi gorden ditutup dan listrik lemah (atau lampu memang belum dinyalakan—bukan hanya mati listrik). Latihan: Susun baris tandingan untuk tiga argumen berbentuk p → q, q ⊢ p.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaran abduktif/ilmiah secara filosofis sebagai metode hipotesis probabilistik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengontraskan langsung dengan Modus Ponens (Bab 2) dan menyiapkan kontras dengan Bab 11 (Epp, 2020; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai argumen valid semata-mata karena kesimpulannya kebetulan terdengar masuk akal atau benar secara faktual.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa implikasi satu arah tidak sama dengan bikondisional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengungkap akar psikologis kesalahan mengafirmasi konsekuen, yakni kebiasaan manusia membaca 'jika' seolah 'jika dan hanya jika'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan p → q (satu arah) dari p ↔ q (dua arah) dalam pernyataan sebab-akibat.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat cukup (sufficient condition) vs syarat perlu (necessary condition); kapan pembalikan sah (hanya jika premis memang p ↔ q).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada p → q: p cukup untuk q, q perlu untuk p. Argumen p ↔ q, q ⊢ p VALID karena p ↔ q mengandung q → p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah premis menggunakan 'jika' (→) atau 'jika dan hanya jika' (↔). 2. Jika hanya →, jangan membalik arah panah. 3. Jika ada penyebab alternatif lain selain p, maka implikasi pasti satu arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika seseorang lulus ujian akhir dengan nilai A, ia lulus mata kuliah' (→), tidak berarti yang lulus mata kuliah pasti bernilai A. Bandingkan dengan definisi bilangan genap (↔). Latihan: Klasifikasikan empat aturan kampus sebagai satu arah atau bikondisional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manipulasi aljabar bikondisional penuh dari Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep syarat cukup/perlu dengan kemampuan menilai argumen sehari-hari di Bab 15 (Copi, Cohen, &amp; Rodych, 2019; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan aturan yang disebut 'definisi kebijakan' otomatis berlaku dua arah padahal teksnya hanya menyebut 'jika... maka...'.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali mengafirmasi konsekuen di berita, iklan, dan laporan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih kepekaan pembaca menangkap penyamaran kesalahan mengafirmasi konsekuen dalam bahasa alami sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak pola tersembunyi p → q, q ⊬ p dari klaim medis ringan, pemasaran, atau laporan kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab alternatif (alternative causes); penanda kalimat seperti 'terbukti', 'pasti karena', dan 'satu-satunya alasan'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat penyamar: 'Kalau produk asli, kemasannya rapi. Kemasan ini rapi, jadi pasti asli.' → A → R, R ⊬ A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kalimat 'jika p maka q' dari klaim umum. 2. Identifikasi fakta pengamatan q. 3. Uji apakah penulis menyimpulkan p tanpa menutup kemungkinan penyebab alternatif lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika server diretas, trafik melonjak. Trafik pagi ini melonjak. Jadi server pasti diretas.' Salah karena lonjakan trafik bisa dipicu promosi viral. Latihan: Temukan dan beri label penyebab alternatif pada tiga klaim berita/iklan fiktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kausal statistik (korelasi vs kausalitas) di luar struktur logika proposisional.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi audit argumen kompleks di Bab 15 dan Bab 18 (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Terjebak berdebat tentang kebenaran fakta premis q, padahal kelemahan utama terletak pada struktur inferensinya.</p>
  </details>
  <details>
  <summary><h3>D. Menyamarkan mengafirmasi konsekuen dengan negasi dan 'hanya jika'</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji ketelitian saat anteseden atau konsekuen mengandung negasi atau frasa 'hanya jika'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola ¬p → ¬q, ¬q ⊬ ¬p maupun variasi urutan premis terbalik sebagai kesalahan yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan 'q dulu baru p → q'; identifikasi bentuk negasi ganda atau negatif pada konsekuen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema tersamar: (¬A → ¬B), ¬B ⊬ ¬A tetap merupakan Affirming the Consequent (baris tandingan: A = B, B = S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi frasa 'p hanya jika q' menjadi p → q. 2. Lingkari literal utuh konsekuennya. 3. Jika premis kedua persis sama dengan konsekuen lalu kesimpulan mengklaim anteseden, tandai tidak valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Proyek disetujui hanya jika anggaran lolos. Anggaran lolos. Jadi proyek disetujui.' Normalisasi: S → L, L ⊢ S (salah! Lolos anggaran adalah syarat perlu, bukan syarat cukup). Latihan: Audit tiga argumen berisi 'hanya jika' dan negasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang aturan penerjemahan predikat Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan pembaca terhadap jebakan 'hanya jika' dari Bab 2 dan Bab 3 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda negasi di depan konsekuen otomatis membuat argumen menjadi Modus Tollens.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit AC: urutan premis terbalik dan syarat cukup vs perlu</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memfokuskan latihan pada dua penyamaran khas Affirming the Consequent: fakta konsekuen yang diletakkan di depan aturan serta salah baca syarat cukup menjadi syarat perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membongkar klaim AC yang urutan premisnya dibalik dan menjelaskan letak kekeliruannya lewat uji syarat cukup versus syarat perlu.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi urutan premis (fakta dulu lalu implikasi); identifikasi syarat cukup (anteseden) dibanding syarat perlu (konsekuen); uji penyebab alternatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan terbalik q, p → q ⊬ p identik secara logis dengan p → q, q ⊬ p (AC). Pada p → q, p cukup untuk q tetapi q bukan syarat cukup bagi p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan implikasi p → q di baris pertama dan fakta q di baris kedua. 2. Identifikasi apakah p hanya satu dari beberapa penyebab yang mungkin menghasilkan q. 3. Tolak kesimpulan p dengan menyusun satu contoh penyebab alternatif r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Nilai proyek naik. Memang, jika manajer mengganti vendor, nilai proyek naik. Jadi manajer pasti mengganti vendor.' Normalisasi: 1. V → N; 2. N; ∴ V (AC, salah — kenaikan bisa dipicu inflasi bahan atau perluasan cakupan). Latihan: Normalisasi dan sanggah empat argumen AC berurutan terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks penuh 4 pola implikasi (termasuk Denying the Antecedent) dirangkum utuh pada Bab 11E.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan melengkapi matriks 4 kombinasi implikasi bersama Bab 11 (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai pola A− dan K+ sebagai valid hanya karena terlihat simetris dengan MP dan MT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Menegasi Anteseden</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sesat pikir formal pasangan mengafirmasi konsekuen, yaitu Denying the Antecedent (p → q, ¬p ⊬ ¬q), serta melengkapi matriks empat pola implikasi.</p>
  <details>
  <summary><h3>A. Pola formal dan bukti ketidakvalidan dengan baris tandingan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa gagalnya syarat p tidak otomatis menggagalkan hasil q dalam implikasi satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan skema Menegasi Anteseden (DA) dan membuktikan ketidakvalidannya dengan satu baris tandingan.</p>
  <h4>Poin bahasan</h4>
  <p>Skema salah p → q, ¬p ⊢ ¬q; perbandingan dengan MT (valid); makna baris tandingan p = S, q = B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris tandingan baku DA: p = S, q = B. Premis p → q bernilai B, premis ¬p bernilai B, tetapi kesimpulan ¬q bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan argumen dengan pola p → q, ¬p ⊢ ¬q. 2. Tetapkan p = S agar ¬p bernilai B, dan q = B agar ¬q bernilai S. 3. Konfirmasi bahwa p → q tetap B sehingga argumen tidak valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika seseorang warga Aceh, ia warga Indonesia. Budi bukan warga Aceh. Jadi Budi bukan warga Indonesia.' Tidak valid karena Budi bisa saja warga provinsi lain. Latihan: Buat dua baris tandingan untuk argumen DA yang mengandung negasi pada p atau q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sesat pikir kausal di luar implikasi proposisional.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan kesalahan formal dari Bab 10 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena anteseden tidak terjadi, maka seluruh jalur menuju konsekuen pasti tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan dalam penalaran aturan dan syarat alternatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengulas bagaimana DA muncul ketika seseorang menganggap satu jalur yang disebutkan adalah satu-satunya jalan yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelemahan DA dalam konteks aturan beasiswa, tiket diskon, dan izin kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Multiple sufficient paths (jalur alternatif menuju q); perbedaan antara 'jika' dan 'satu-satunya syarat'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara logis, ((p ∨ r) → q) ∧ ¬p ⊬ ¬q karena jalur alternatif r masih mungkin benar dan menghasilkan q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi syarat p yang gagal dipenuhi. 2. Cari apakah ada jalur alternatif r yang juga dapat memicu q. 3. Gunakan keberadaan r sebagai sanggahan konkret atas kesimpulan ¬q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika Anda membayar tunai, Anda mendapat struk. Anda tidak membayar tunai. Jadi Anda tidak mendapat struk.' Salah karena pembayaran nontunai juga menghasilkan struk. Latihan: Temukan jalur alternatif penyanggah pada tiga aturan layanan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi bikondisional lengkap yang sudah diulas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori syarat cukup dengan evaluasi teks kebijakan pada Bab 18 (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kalimat syarat 'Jika lulus tes tertulis, kandidat dipanggil wawancara' seolah menolak jalur prestasi atau undangan.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan antara Mengafirmasi Konsekuen dan Menegasi Anteseden</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bahwa AC dan DA sebenarnya adalah dua wajah dari satu kesalahan yang sama: mengira invers (¬p → ¬q) atau konvers (q → p) setara dengan p → q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa invers dan konvers saling setara tetapi tidak setara dengan implikasi asal.</p>
  <h4>Poin bahasan</h4>
  <p>Ekuivalensi konvers (q → p) dengan invers (¬p → ¬q) sebagai kontraposisi satu sama lain; kontras dengan p → q ≡ ¬q → ¬p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga implikasi: Asal (p → q) ≡ Kontraposisi (¬q → ¬p) [SAH]. Konvers (q → p) ≡ Invers (¬p → ¬q) [TIDAK setara dengan asal].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang kesalahan AC memakai konvers q → p lalu MP. 2. Tulis ulang kesalahan DA memakai invers ¬p → ¬q lalu MP. 3. Tunjukkan keduanya melanggar sifat satu arah dari p → q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p → q ('Jika hujan maka basah'), konversnya ('basah → hujan') dan inversnya ('tidak hujan → tidak basah') sama-sama gagal pada baris p = S, q = B. Latihan: Tulis keempat bentuk untuk dua kalimat implikasi sehari-hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manipulasi aljabar ekuivalensi penuh (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman Bab 2, 3, 10, dan 11 dalam satu peta konsep terpadu (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kontraposisi (¬q → ¬p) sama salahnya dengan invers (¬p → ¬q).</p>
  </details>
  <details>
  <summary><h3>D. Deteksi DA dalam rantai argumen multi-premis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menangkap kesalahan DA yang tersembunyi di baris tengah pembuktian panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit deret bukti dan menghentikan rantai langkah begitu satu langkah DA ilegal muncul.</p>
  <h4>Poin bahasan</h4>
  <p>Audit per baris; mengapa satu langkah tidak valid merusak jaminan deduktif seluruh baris setelahnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika baris k ditarik lewat DA dari baris i (p → q) dan j (¬p), maka seluruh klaim keturunan baris k kehilangan jaminan validitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap implikasi yang dipakai bersama negasi. 2. Pastikan negasi menyerang konsekuen (untuk MT), bukan anteseden. 3. Jika negasi menyerang anteseden, tandai DA ilegal dan hentikan audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. A → B; 2. B → C; 3. ¬A; 4. ¬B (SALAH — DA dari 1, 3); 5. ¬C (tercemar oleh baris 4). Meski tampak seperti efek domino rapi, baris 4 tidak valid. Latihan: Temukan baris penyusup DA di dalam dua draf bukti 5–6 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menyeluruh audit kesalahan berbagai aturan dibahas lengkap di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi pemeriksaan formal Bab 12 dan Bab 16 (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan baris 5 ('MT' atau 'MP') dianggap benar padahal salah satu premis rujukannya hasil DA.</p>
  </details>
  <details>
  <summary><h3>E. Matriks lengkap 4 pola kondisional: MP, MT, AC, DA</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab merangkum keempat pola dasar kondisional dalam satu kerangka diagnostik cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sembarang argumen implikasi tunggal ke salah satu dari 4 kuadran beserta status validitas dan baris tandingannya.</p>
  <h4>Poin bahasan</h4>
  <p>Kuadran A+ (MP, valid), K− (MT, valid), K+ (AC, tidak valid), A− (DA, tidak valid).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan baku: valid hanya A+ dan K−; tidak valid K+ dan A− (keduanya digagalkan baris p = S, q = B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi premis implikasi menjadi p → q. 2. Cocokkan premis kedua ke A+, A−, K+, atau K−. 3. Tulis keputusan valid atau tidak valid disertai alasan nama aturan/kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat variasi dari 'Jika baterai penuh, indikator hijau': A+ (penuh → hijau, MP), K− (tidak hijau → tidak penuh, MT), K+ (hijau → penuh, AC), A− (tidak penuh → tidak hijau, DA). Latihan: Kerjakan 10 soal klasifikasi cepat tanpa melihat catatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan formal silogisme kategoris atau kuantor (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis kesalahan formal (Bab 10–11) dan menyiapkan transisi penuh menuju Deret Pembuktian Formal di Bab 12 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menulis nama DA saat yang terjadi sebenarnya adalah AC ketika kalimat mengandung banyak kata 'tidak'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Deret Pembuktian Formal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan standar penulisan pembuktian formal dua kolom: nomor baris, rumus, label aturan, daftar rujukan, dan disiplin menjaga lingkup bukti tetap ketat.</p>
  <details>
  <summary><h3>A. Anatomi bukti dua kolom: baris, rumus, dan alasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan tata letak baku pembuktian deduktif agar setiap langkah dapat diverifikasi secara objektif oleh siapa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pembuktian formal dua kolom lengkap dengan penanda premis (P) dan target kesimpulan (∴ atau /).</p>
  <h4>Poin bahasan</h4>
  <p>Kolom kiri (nomor baris + rumus proposisional); kolom kanan (nama aturan + nomor baris rujukan berurutan); penanda akhir premis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format baris sah: k. φ    [Nama Aturan i, j] dengan syarat setiap indeks i, j &lt; k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis seluruh premis pada baris 1 sampai m dengan keterangan Premis. 2. Catat target kesimpulan setelah tanda /. 3. Tambahkan baris baru m+1, m+2, ... dengan tepat satu aturan valid dan rujukan baris sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q (Premis); 2. Q → R (Premis); 3. P (Premis) / R; 4. Q (MP 1, 3); 5. R (MP 2, 4). Latihan: Rapikan dua sketsa argumen paragraf menjadi bukti dua kolom berformat baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperkenalkan sub-bukti asumsi sementara (Conditional Proof / Indirect Proof) karena buku ini fokus pada bukti langsung aturan inferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh aturan Bab 2–9 ke dalam standar notasi formal (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua langkah aturan sekaligus dalam satu nomor baris sehingga menyulitkan verifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Syarat keabsahan setiap baris dan urutan rujukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedah aturan disiplin penomoran: tidak boleh merujuk baris yang belum muncul, tidak boleh melompati baris, dan urutan rujukan sesuai skema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keabsahan mekanis sebuah bukti layaknya seorang pemeriksa otomatis.</p>
  <h4>Poin bahasan</h4>
  <p>Larangan rujukan maju (forward reference) dan rujukan sirkular (self-reference); konsistensi penulisan urutan baris pada MP, MT, DS, dan HS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat validitas mekanis baris k: (a) seluruh rujukan r memenuhi 1 ≤ r &lt; k; (b) pola rumus rujukan cocok tepat dengan skema aturan; (c) hasil persis sesuai luaran skema.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa angka rujukan lebih kecil dari nomor baris sekarang. 2. Cocokkan bentuk baris rujukan terhadap template aturan. 3. Pastikan tidak ada perangkai atau tanda kurung yang hilang/berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 4 menulis 'Q (MP 4, 3)' adalah rujukan sirkular ilegal. Menulis 'MP 3, 1' pada 1. P → Q dan 3. P sebaiknya ditulis konsisten 'MP 1, 3' (baris implikasi dahulu, lalu anteseden). Latihan: Audit mekanis sebuah bukti 6 baris berisi 2 pelanggaran rujukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian otomatis berbasis pohon tableau atau sequent calculus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi aturan audit ketat pada Bab 13 dan Bab 16 (Klenk, 2008; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dengan menghapus tanda kurung pelindung sehingga mengubah perangkai utama.</p>
  </details>
  <details>
  <summary><h3>C. Pola pembuktian pada satu baris utuh vs subrumus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan hukum paling keras dalam aturan inferensi: aturan inferensi (satu arah) HANYA boleh diterapkan pada seluruh baris, bukan pada potongan di dalam tanda kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penerapan aturan inferensi yang sah (tingkat baris utama) dari substitusi subrumus yang ilegal.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian perangkai utama (main connective); larangan memanggil MP/MT/DS/Simp di dalam anteseden atau konsekuen sebuah implikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ilegal: 1. (A ∧ B) → C ⊢ A → C (Simp 1) SALAH. Baris 1 memiliki perangkai utama →, bukan ∧.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan perangkai utama setiap baris yang akan dirujuk. 2. Pastikan perangkai utama tersebut persis sama dengan yang disyaratkan aturan (→ untuk MP/MT/HS, ∨ untuk DS/Res, ∧ untuk Simp). 3. Jangan pernah masuk ke dalam tanda kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. P → (Q ∧ R) dan 2. P, Anda TIDAK boleh langsung menulis 3. Q (Simp 1). Anda harus menulis 3. Q ∧ R (MP 1, 2) dulu, lalu 4. Q (Simp 3). Latihan: Koreksi tiga langkah yang menerapkan aturan pada subrumus.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan pada subrumus hanya berlaku pada aturan ekuivalensi (replacement rules), yang di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin formal sebelum rangkaian latihan intensif Bab 13–14 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Tergoda menerapkan Simp pada P ∧ Q yang masih terkurung di dalam ¬(P ∧ Q).</p>
  </details>
  <details>
  <summary><h3>D. Menyusun justifikasi ringkas untuk pembaca nonteknis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menerjemahkan kembali bukti formal dua kolom yang kaku menjadi penjelasan prosa yang mengalir dan meyakinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan alur logis bukti formal kepada manajer, klien, atau penguji lisan tanpa membingungkan mereka dengan simbol.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi baris demi baris menjadi paragraf transisi ('karena...', 'akibatnya...', 'sehingga...'); menjaga kesetiaan logika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kalimat kesimpulan prosa wajib berkorespondensi 1-ke-1 dengan baris deduksi di bukti formal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bukti dua kolom terlebih dahulu hingga tuntas. 2. Kelompokkan baris premis dasar sebagai fakta pembuka. 3. Narasikan setiap baris turunan dengan kata penghubung kausal yang tepat tanpa melompati langkah penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti formal MP(1,3) → MT(2,4) dinarasikan: 'Karena P berlaku dan aturan 1 menyatakan P memicu Q, kita tahu Q benar. Padahal aturan 2 melarang Q terjadi jika R terjadi, sehingga dapat disimpulkan R tidak terjadi.' Latihan: Ubah satu bukti formal 6 baris menjadi ringkasan eksekutif 3 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik presentasi visual atau penulisan retoris persuasif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani notasi simbolik Bab 12 menuju analisis argumen sehari-hari (Bab 15) dan kajian kasus organisasi (Bab 18) (Epp, 2020; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Meringkas terlalu agresif hingga menyelipkan asumsi baru yang tidak pernah ada di bukti formal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa (checklist) kelayakan sebuah bukti formal</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab menyajikan daftar periksa 6 butir untuk memastikan setiap pembuktian selesai, rapi, dan 100% bebas cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan swa-audit mandiri sebelum menyerahkan atau menggunakan suatu pembuktian formal.</p>
  <h4>Poin bahasan</h4>
  <p>Enam kriteria: (1) seluruh premis tercantum benar; (2) perangkai utama cocok aturan; (3) rujukan mundur valid; (4) tanda kurung utuh; (5) satu aturan per baris; (6) baris terakhir identik dengan target.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti dianggap selesai HANYA bila baris terakhir persis sama secara sintaksis dengan target kesimpulan yang diminta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca target dari atas lalu bandingkan karakter demi karakter dengan baris akhir. 2. Lakukan audit mundur dari baris akhir ke premis untuk membuang baris mati jika diperlukan. 3. Tandai setiap baris yang lolos cek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target adalah Q ∧ P, tetapi baris terakhir Anda P ∧ Q. Secara ketat dalam sistem tanpa Komutasi, Anda wajib membentuk Q ∧ P dengan Conj langsung dari baris Q dan baris P. Latihan: Gunakan checklist 6 butir untuk menilai dua sampel bukti lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi panjang bukti minimum secara algoritmis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi standar evaluasi wajib bagi seluruh latihan Bab 13–18 (Klenk, 2008; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis baris terakhir sebagai sinonim atau urutan terbalik dari target lalu menganggap bukti sudah tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pembuktian dengan Aturan Inferensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bengkel pembuktian bertingkat dari 4 baris hingga 12 baris, memadukan kesembilan aturan inferensi inti secara terstruktur.</p>
  <details>
  <summary><h3>A. Pembuktian pendek 4–5 baris (MP, MT, dan DS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun refleks dasar melalui pembuktian pendek yang masing-masing hanya membutuhkan 2–3 langkah deduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan pembuktian pendek secara cepat tanpa ragu memilih antara MP, MT, dan DS.</p>
  <h4>Poin bahasan</h4>
  <p>Pengenalan cepat pola premis tunggal (atom/negasi) yang langsung memicu implikasi atau disjungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai pendek: premis pemantik + aturan primer ⊢ kesimpulan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari baris premis terpendek (satu huruf atau negasinya). 2. Cocokkan baris tersebut dengan implikasi atau disjungsi. 3. Lanjutkan sampai baris target muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. ¬A → B; 2. B → C; 3. ¬C; Target: A? (Catatan: butuh ¬¬A → A atau gunakan target ¬¬A: 4. ¬B (MT 2, 3); 5. ¬¬A (MT 1, 4)). Contoh tanpa DN: 1. A → B; 2. ¬B; 3. A ∨ C; Target: C. Bukti: 4. ¬A (MT 1, 2); 5. C (DS 3, 4). Latihan: Kerjakan empat bukti pendek 4–5 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan aturan Double Negation (DN) pada latihan inti agar tetap murni memakai aturan inferensi satu arah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin dua kolom dari Bab 12 pada tingkat kesulitan awal (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu cepat merasa buntu hanya karena belum memeriksa seluruh pasangan baris premis.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian menengah 6–8 baris (HS, Simp, dan Conj)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menaikkan kompleksitas dengan premis konjungsi yang harus dipecah terlebih dahulu sebelum merantai HS, MP, atau MT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membongkar struktur konjungsi bersarang lalu menyusun ulang target berbentuk konjungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi bongkar-awal (Simp), rantai-tengah (HS/MP/MT), rakit-akhir (Conj).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola target konjungsi X ∧ Y: pisahkan menjadi dua subtujuan independen X dan Y, buktikan keduanya, lalu tutup dengan Conj.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Simp pada semua premis ber-perangkai utama ∧. 2. Identifikasi komponen X dan Y dari target. 3. Buktikan masing-masing komponen lalu gabungkan dengan Conj.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (A → B) ∧ (B → C); 2. A ∧ D; Target: C ∧ D. Bukti: 3. A → B (Simp 1); 4. B → C (Simp 1); 5. A (Simp 2); 6. D (Simp 2); 7. A → C (HS 3, 4); 8. C (MP 7, 5); 9. C ∧ D (Conj 8, 6). Latihan: Selesaikan tiga bukti 7–9 baris berpola sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai Add, CD, atau Resolusi secara bersamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4 (HS) dan Bab 6 (Conj/Simp) dalam satu alur kerja sistematis (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyimpan komponen D dari premis 2 yang sebenarnya hanya menunggu dirakit di baris terakhir.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian dengan Add dan Dilema Konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pengenalan situasi ketika sebuah bukti tampak macet dan hanya dapat dibuka dengan Add atau CD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan target disjungtif atau dua implikasi paralel mengisyaratkan pemakaian Add dan CD.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal Add (target mengandung huruf baru / premis ber-anteseden disjungsi); sinyal CD (dua implikasi + disjungsi anteseden).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika huruf Q tidak ada di premis tetapi target memuat P ∨ Q, maka hampir pasti P diturunkan lalu ditutup dengan Add.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai target untuk huruf baru yang tidak ada di premis. 2. Jika ada, fokus buktikan bagian yang ada di premis lalu pakai Add. 3. Jika ada dua implikasi dan satu disjungsi anteseden, jalankan CD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (P → Q) ∧ (R → S); 2. P; Target: Q ∨ S. Bukti jalur cepat: 3. P → Q (Simp 1); 4. Q (MP 3, 2); 5. Q ∨ S (Add 4). Bandingkan dengan jalur CD bila premis kedua P ∨ R. Latihan: Tuntaskan tiga bukti yang memakai Add dan CD.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan ekuivalensi distribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 7 (Add) dan Bab 8 (CD) dalam pembuktian ber-6–9 baris (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan CD padahal satu cabang anteseden sudah tersedia sendiri sehingga langkah jauh lebih panjang.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian panjang 9–12 baris dengan semua aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji ketahanan penalaran pada argumen kompleks yang memadukan MP, MT, HS, DS, Conj, Simp, Add, CD, dan Resolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola 4–5 premis sekaligus tanpa kehilangan arah tujuan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Pencatatan subtujuan di kertas coretan; penomoran rapi; pemangkasan baris yang tidak terpakai setelah bukti selesai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti panjang tetap mematuhi syarat sama: setiap baris memakai tepat satu aturan pada perangkai utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bongkar premis konjungsi dengan Simp. 2. Turunkan seluruh fakta atom/negasi yang murah terlebih dahulu. 3. Cocokkan fakta tersebut terhadap target dengan bekerja mundur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. (A → B) ∧ (C → D); 2. A ∨ C; 3. ¬B; 4. D → (E ∧ F); Target: E ∨ G. Bukti: 5. B ∨ D (CD 1, 2); 6. D (DS 5, 3); 7. E ∧ F (MP 4, 6); 8. E (Simp 7); 9. E ∨ G (Add 8). Latihan: Selesaikan dua pembuktian 9–12 baris dengan 4–5 premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan pembuktian kondisional (CP) atau reduktio ad absurdum (IP).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penguasaan seluruh aturan inferensi sebelum beralih ke strategi memilih aturan di Bab 14 (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti sebelum mengekstrak E dari E ∧ F dan menambahkan G melalui Add.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian alternatif: membandingkan dua jalur sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bahwa satu argumen valid sering memiliki lebih dari satu pembuktian formal yang sama-sama sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai efisiensi dan kejelasan di antara dua bukti berbeda untuk target yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaktunggalan bukti (non-uniqueness of proofs); perbandingan jalur Resolusi vs jalur DS/HS; metrik kesederhanaan (jumlah baris).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bukti berbeda untuk himpunan premis dan target yang sama keduanya 100% sah asalkan setiap baris valid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan satu soal menggunakan rute yang paling intuitif bagi Anda. 2. Cari rute alternatif (misal memakai HS atau Resolusi). 3. Bandingkan jumlah baris dan kemudahan pembacaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. P → Q; 2. Q → R; 3. P; Target: R. Jalur A (MP–MP): 4. Q (MP 1, 3); 5. R (MP 2, 4). Jalur B (HS–MP): 4. P → R (HS 1, 2); 5. R (MP 4, 3). Keduanya sama panjang (5 baris) dan valid! Latihan: Buat dua bukti berbeda untuk satu argumen 4 premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema kelengkapan atau pembuktian metateori panjang optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih fleksibilitas berpikir sebelum sesi taktis Bab 14 (Magnus et al., 2025; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti yang berbeda dari kunci jawaban guru otomatis salah padahal seluruh langkahnya valid.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi balik hasil pembuktian dengan pemeriksaan nilai</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab mengajarkan cara menguji hasil bukti formal dengan uji konsistensi cepat agar terhindar dari salah salin tanda atau huruf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemeriksaan kilat untuk memastikan tidak ada kesalahan tersembunyi di dalam deret pembuktian panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kewajaran baris akhir; pemeriksaan silang setiap rujukan nomor baris; pelacakan ketergantungan (proof tree mental).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika semua baris premis benar di bawah suatu penugasan, maka setiap baris turunan dalam bukti Anda juga wajib bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu penugasan yang membuat semua premis bernilai B (jika ada). 2. Evaluasi apakah setiap baris turunan Anda tetap B. 3. Jika ada baris yang mendadak bernilai S, di situlah letak cacat bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris akhir menunjukkan ¬P, sementara penugasan (P = B, Q = B, ...) ternyata membuat seluruh premis B, berarti ada langkah ilegal tersembunyi di tengah bukti. Latihan: Audit balik satu bukti 9 baris dengan melacak asal setiap baris dari target ke premis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan semantis hanya berfungsi sebagai pengecek cepat dan tidak menggantikan verifikasi sintaksis tiap baris aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar pembaca menuju strategi taktis memilih aturan di Bab 14 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek baris terakhir tanpa memastikan rujukan nomor baris pada langkah perantara sudah tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Memilih Aturan (Strategi Pembuktian)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan heuristic kerja maju dan kerja mundur sehingga pembaca tidak menebak-nebak aturan saat menghadapi premis padat.</p>
  <details>
  <summary><h3>A. Strategi kerja maju (forward chaining) dari premis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas teknik menggali seluruh kesimpulan otomatis yang murah dari premis yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pemindaian maju yang terstruktur untuk menghasilkan fakta baru dari premis tunggal maupun konjungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan prioritas maju: (1) Simp pada semua konjungsi; (2) MP/MT/DS yang memakai fakta tunggal; (3) HS/CD/Res jika belum ada fakta tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fakta atom atau negasi tunggal (literal) adalah pemantik paling kuat dalam forward chaining.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lingkari seluruh premis berbentuk konjungsi lalu pecah dengan Simp. 2. Gunakan setiap literal tunggal untuk memicu MP, MT, atau DS. 3. Tandai premis yang sudah dipakai agar tidak berputar di tempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. P ∧ Q; 2. P → R; 3. ¬R ∨ S; kerja maju otomatis memberi P, Q (Simp), R (MP), lalu S (DS) dalam hitungan detik. Latihan: Terapkan prioritas kerja maju pada tiga kumpulan premis acak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi mesin forward chaining pada perangkat lunak berbasis aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun metode pencarian sistematis di atas penguasaan teknis Bab 13 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang waktu merakit Conj acak sebelum memecah premis konjungsi dan implikasi yang ada.</p>
  </details>
  <details>
  <summary><h3>B. Strategi kerja mundur (backward chaining) dari target</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih cara membaca bentuk target kesimpulan terlebih dahulu untuk menentukan aturan terakhir yang paling mungkin menghasilkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan bentuk target (∧, ∨, →, atau atom) menjadi daftar subtujuan yang terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan target ke aturan penutup: target X ∧ Y → cari X dan Y (Conj); target X ∨ Y → cari X atau Y (Add) atau pola CD/Res; target X → Y → cari rantai HS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan kunci kerja mundur: 'Baris apa saja yang saya butuhkan supaya aturan X bisa mengeluarkan target saya di baris terakhir?'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati perangkai utama target kesimpulan. 2. Tentukan aturan kandidat terakhir. 3. Mundur satu lapis: jadikan bahan aturan tersebut sebagai subtujuan baru hingga bertemu premis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target ¬A ∧ C. Anda otomatis tahu harus mencari ¬A dan C secara terpisah. Lihat di premis di mana A muncul di anteseden implikasi (target MT) dan di mana C muncul di konsekuen/disjungsi (target MP/DS). Latihan: Buat pohon subtujuan mundur untuk tiga target majemuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas cabang sub-bukti asumsi untuk target implikasi yang tidak dapat dicapai lewat HS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pelengkap forward chaining dari Subbab A (Klenk, 2008; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menulis baris bukti acak tanpa sekali pun melirik lokasi huruf target di dalam premis.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan kerja maju dan kerja mundur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengajarkan metode pertemuan di tengah (meet-in-the-middle), yaitu menggali dari atas sambil menarik subtujuan dari bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan jembatan penghubung di antara fakta hasil kerja maju dan subtujuan hasil kerja mundur.</p>
  <h4>Poin bahasan</h4>
  <p>Visualisasi dua arah; tanda panah pertemuan; pemanfaatan huruf yang muncul sekali (singleton) sebagai petunjuk arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu variabel hanya muncul di target dan tidak ada di premis mana pun, maka huruf tersebut pasti masuk melalui Add.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan 2–3 langkah maju termurah dari premis. 2. Catat 1–2 lapis mundur dari target. 3. Begitu satu rumus muncul di kedua daftar, sambungkan menjadi bukti formal berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Premis memberi P dan Q; target menuntut S ∨ Z (Z tidak ada di premis). Kerja mundur menyederhanakan target menjadi S. Kerja maju mengejar S dari P, Q; begitu bertemu, tutup dengan Add Z. Latihan: Tuntaskan dua soal 8–10 baris memakai peta meet-in-the-middle.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas heuristik pencarian pohon A* atau solver SAT.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum strategi inti pembuktian manusiawi dalam logika formal (Hurley &amp; Watson, 2018; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan baris hasil kerja mundur saat menuliskannya kembali menjadi bukti dua kolom maju.</p>
  </details>
  <details>
  <summary><h3>D. Tabel penunjuk cepat: lihat pola premis, pilih aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun panduan diagnostik satu halaman yang menghubungkan gejala visual premis dengan aturan inferensi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aturan kandidat pertama dengan tepat tanpa membolak-balik seluruh definisi aturan.</p>
  <h4>Poin bahasan</h4>
  <p>Pencocokan pola visual: punya p &amp; p → q (MP); punya ¬q &amp; p → q (MT); punya p → q &amp; q → r (HS); punya p ∨ q &amp; ¬p (DS); punya p ∧ q (Simp); punya dua klausa p/¬p (Res).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima pertanyaan cepat pemilih aturan: (1) Ada ∧ utama? (Simp) (2) Ada literal cocok anteseden/konsekuen/disjungsi? (MP/MT/DS) (3) Ada dua implikasi berantai? (HS) (4) Ada dua implikasi + disjungsi anteseden? (CD) (5) Ada dua disjungsi berlawanan literal? (Res).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca premis dengan lima pertanyaan berurutan. 2. Eksekusi aturan pertama yang langsung membuka jalan menuju target. 3. Ulangi sampai baris target terbentuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melihat premis 1. ¬Q ∨ R dan 2. Q ∨ S langsung memicu pertanyaan 5 → Resolusi (R ∨ S). Latihan: Kerjakan kuis cepat 10 pasangan premis untuk menyebut nama aturan yang tepat tanpa menyelesaikan seluruh bukti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perlunya pemahaman alasan semantis tiap aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kartu contekan mental bagi latihan soal cerita (Bab 17) dan kasus organisasi (Bab 18) (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan hafalan bentuk visual tanpa memeriksa kesesuaian tanda kurung dan perangkai utama.</p>
  </details>
  <details>
  <summary><h3>E. Mengatasi kebuntuan saat pembuktian terasa macet</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memberikan empat protokol penyelamatan ketika Anda sudah menatap soal beberapa menit tanpa ide langkah berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu keluar dari kebuntuan secara terukur alih-alih menyerah atau menebak langkah ilegal.</p>
  <h4>Poin bahasan</h4>
  <p>Empat cek kebuntuan: (1) cek apakah ada premis yang belum pernah dipakai; (2) cek apakah Add bisa membuka anteseden disjungtif; (3) cek apakah Conj bisa merakit anteseden konjungtif; (4) periksa ulang apakah premis memang mengandung kesalahan salin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap premis relevan pada soal latihan standar umumnya digunakan minimal satu kali; premis 'menganggur' sering kali adalah kunci pembuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai centang di samping setiap baris premis yang sudah terpakai. 2. Fokuskan mata hanya pada baris yang belum tercentang. 3. Uji apakah Conj atau Add dapat menyesuaikan bentuk baris tersebut dengan implikasi yang ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Premis 1. (A ∧ B) → C; 2. A; 3. B; tampak tidak bisa memicu MP karena A dan B terpisah. Cek 3 (Conj) langsung membuka kebuntuan: 4. A ∧ B (Conj 2, 3); 5. C (MP 1, 4). Latihan: Buka kebuntuan pada dua soal sengaja dirancang ber-anteseden majemuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus argumen yang memang tidak valid (harus disanggah dengan baris tandingan, bukan dipaksa terbukti).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menjembatani pembaca menuju penerapan pada argumen sehari-hari di Bab 15 (Klenk, 2008; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa mencari bukti sah untuk argumen yang sebenarnya tidak valid tanpa pernah mengecek kemungkinan baris tandingan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aturan Inferensi dan Argumen Sehari-hari</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa seluruh aturan inferensi proposisional ke ruang nyata: artikel opini, diskusi keluarga, aturan layanan, dan pernyataan publik berbahasa Indonesia.</p>
  <details>
  <summary><h3>A. Mengekstrak premis dan kesimpulan dari paragraf alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menyaring kalimat fakta, syarat, dan penanda kesimpulan dari sebuah paragraf yang padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan premis inti, kalimat penyedap (fluff), dan kesimpulan utama sebelum memberi simbol huruf.</p>
  <h4>Poin bahasan</h4>
  <p>Penanda premis ('karena', 'sebab', 'mengingat', 'jika'); penanda kesimpulan ('jadi', 'oleh karena itu', 'maka', 'akibatnya'); pembuangan kalimat pengulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standarisasi argumen: daftar bernomor premis (1, 2, ..., m) diikuti garis pemisah dan kesimpulan (∴).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan kesimpulan utama paragraf terlebih dahulu. 2. Cari kalimat yang memberi alasan bagi kesimpulan tersebut. 3. Buang retorika emosional dan tulis ulang premis dalam kalimat baku yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paragraf: 'Jika tarif parkir naik (T), jumlah mobil turun (M). Saat ini tarif parkir naik. Jika jumlah mobil turun, ruang trotoar lebih lega (L). Jadi ruang trotoar lebih lega.' Standarisasi: 1. T → M; 2. T; 3. M → L; ∴ L. Bukti verifikasi: 4. M (MP 1, 2); 5. L (MP 3, 4). Latihan: Standarisasi dua paragraf opini pendek berbahasa Indonesia lengkap dengan kamus variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penerjemahan ke rumus kuantor predikat (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan analisis bahasa alami dengan kerangka pembuktian Bab 12–14 (Copi, Cohen, &amp; Rodych, 2019; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh kalimat latar belakang sebagai premis tambahan yang tidak pernah terhubung ke kesimpulan.</p>
  </details>
  <details>
  <summary><h3>B. Mengungkap premis tersirat (entimem) yang disembunyikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa argumen sehari-hari sering tampak melompat: karena salah satu premisnya dianggap 'sudah jelas' dan tidak diucapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi premis tersirat yang dibutuhkan agar sebuah argumen alami berubah menjadi valid secara formal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi entimem (argumen dengan premis tersembunyi); prinsip kemurahan hati (principle of charity) dalam rekonstruksi argumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entimem 'Hujan deras, jadi jalanan macet' menyembunyikan premis kondisional 'Jika hujan deras, maka jalanan macet' (H → M).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simbolkan premis dan kesimpulan yang tertulis. 2. Cek apakah ada celah aturan yang membuat bukti gagal. 3. Rumuskan satu premis minimal yang paling masuk akal untuk menutup celah tersebut, lalu uji apakah premis tersirat itu benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Dia tidak membawa kartu anggota, jadi tidak bisa masuk.' Premis tersirat: 'Jika tidak membawa kartu anggota, maka tidak bisa masuk' (atau versi positif dengan MT: 'Jika bisa masuk, maka membawa kartu anggota'). Latihan: Temukan premis tersirat pada tiga kutipan pernyataan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membenarkan asumsi liar yang merugikan pembicara; rekonstruksi tetap mengikuti prinsip kemurahan hati yang wajar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan kritis utama saat mengaudit dokumen nyata di Bab 18 (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencap sebuah kalimat singkat sebagai sesat pikir tanpa mengecek apakah ada premis umum yang memang disepakati bersama.</p>
  </details>
  <details>
  <summary><h3>C. Menguji validitas argumen alami dengan bukti formal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mempraktikkan alur lengkap: paragraf → simbolisasi → pembuktian dua kolom → penilaian valid/tidak valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan secara tegas apakah sebuah argumen verbal benar-benar mengikuti premisnya secara deduktif.</p>
  <h4>Poin bahasan</h4>
  <p>Kamus variabel yang konsisten; terjemahan perangkai ('kecuali', 'hanya jika', 'tidak kedua-duanya'); penyusunan bukti atau baris tandingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan baku 'p kecuali q' umumnya dimodelkan sebagai ¬q → p (ekuivalen p ∨ q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kamus proposisi lengkap (misal P = ..., Q = ...). 2. Terjemahkan setiap premis dan kesimpulan ke simbol. 3. Coba buktikan kesimpulan dengan aturan inferensi; jika gagal, cari baris tandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Aplikasi akan rilis kecuali tim menemukan bug kritis. Tim menemukan bug kritis, jadi aplikasi tidak rilis.' Hati-hati! ¬K → R hanya menjamin R saat ¬K, bukan ¬R saat K (potensi DA kecuali bermakna bikondisional). Latihan: Uji validitas dua argumen verbal yang mengandung 'kecuali' dan 'hanya jika'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas nuansa pragmatis 'kecuali' di luar konteks logika proposisional standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kewaspadaan AC/DA dari Bab 10–11 untuk kasus berbahasa alami (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembuatan kamus variabel sehingga makna huruf P berubah-ubah di tengah pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan argumen valid dengan argumen meyakinkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan kembali pembedaan antara kekuatan logis (validitas dan kesahihan) dan daya tarik emosional (retorika).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu tetap kritis terhadap argumen yang nadanya tegas atau memakai istilah teknis tetapi strukturnya melanggar aturan inferensi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan validitas (bentuk), soundness (bentuk valid + premis benar), dan persuasi emosional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen dapat terdengar sangat masuk akal namun tidak valid (contoh: Affirming the Consequent dengan kesimpulan kebetulan benar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan gaya bahasa pembicara dari isi proposisinya. 2. Uji struktur argumen terlebih dahulu (validitas). 3. Setelah valid, barulah periksa bukti faktual untuk setiap premisnya (soundness).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'Jika ekonomi membaik, penjualan naik. Penjualan kuartal ini naik, jadi ekonomi membaik' terasa meyakinkan, tetapi gagal secara struktur (AC). Latihan: Nilai dua kutipan pendek berdasarkan sumbu validitas dan kebenaran premis secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi fakta statistik atau jurnalisme investigatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fondasi Bab 1 (valid vs sound) dengan aplikasi nyata di masyarakat (Hurley &amp; Watson, 2018; Copi, Cohen, &amp; Rodych, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai argumen 'sahih' hanya karena Anda setuju dengan pendapat akhir pembicara.</p>
  </details>
  <details>
  <summary><h3>E. Studi ringkas: membedah dua utas diskusi singkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab mengaplikasikan seluruh prosedur Subbab A–D pada dua contoh dialog argumentatif singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak, menguji, dan memberi umpan balik logis yang konstruktif atas sebuah percakapan sehari-hari.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan klaim tiap pembicara; identifikasi titik potong ketidaksepakatan (apakah beda premis atau beda langkah inferensi?).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pihak yang berbeda kesimpulan bisa berbeda karena (a) menolak premis lawan, atau (b) menemukan langkah tidak valid pada lawan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar premis dan kesimpulan untuk Pembicara 1 dan Pembicara 2. 2. Uji validitas masing-masing secara terpisah. 3. Tunjukkan dengan sopan di baris mana perbedaan atau cacat logika berada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diskusi dua staf tentang jadwal pengiriman yang satu memakai MT valid, yang lain memakai DA tersamar. Latihan: Bedah satu dialog tim singkat lalu tulis tanggapan korektif 3 kalimat yang jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus organisasi berskala penuh dengan banyak premis dan notulen rapat dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan transisi menuju audit kesalahan pembuktian Bab 16 (Epp, 2020; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan premis dari dua pembicara yang saling bertentangan ke dalam satu pembuktian yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Deret Pembuktian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan klinik audit yang membedah seluruh kesalahan teknis paling sering muncul saat mahasiswa dan praktisi menulis pembuktian formal dua kolom.</p>
  <details>
  <summary><h3>A. Kesalahan perangkai utama dan penerapan di dalam tanda kurung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengulas pelanggaran nomor satu dalam pembuktian formal: memakai aturan inferensi satu arah pada bagian dalam rumus majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki setiap langkah ilegal yang memotong masuk ke dalam tanda kurung.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan Simp pada (A ∧ B) → C; penerapan MP di dalam konsekuen R → (P → Q); penerapan DS di dalam ¬(P ∨ Q).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan besi: setiap aturan inferensi HANYA membaca perangkai terluar (utama) dari baris rujukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan perangkai utama baris rujukan dengan menghitung kedalaman tanda kurung. 2. Bandingkan perangkai utama tersebut dengan syarat aturan. 3. Jika tidak cocok, tolak langkah tersebut dan cari cara membongkarnya lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. R → (P → Q); 2. P; 3. R → Q (MP 1, 2) SALAH karena perangkai utama baris 1 adalah R → (...), bukan P → Q. Latihan: Identifikasi dan perbaiki tiga pelanggaran perangkai utama dalam satu draf bukti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan substitusi ekuivalensi yang memang diizinkan pada subrumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan peringatan dari Bab 2–9 dan Bab 12 dalam satu sesi audit khusus (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda kurung hanya hiasan visual yang boleh diabaikan demi mencapai target lebih cepat.</p>
  </details>
  <details>
  <summary><h3>B. Tertukar pasangan aturan: MP/AC, MT/DA, Simp/Disjungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit kekeliruan akibat kemiripan visual antaraturan yang memiliki akibat logis berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap pertukaran halus antara aturan valid dan pola ilegal yang sering lolos saat tergesa-gesa.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar pasangan tertukar: MP vs AC, MT vs DA, Simp (∧) vs pemecahan ∨, Add (∨) vs penambahan ∧, HS vs rantai terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu langkah tertukar di tengah bukti otomatis membatalkan jaminan validitas seluruh baris setelahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang skema baku aturan yang tertulis di kolom alasan. 2. Letakkan baris rujukan persis di bawah skema baku tersebut. 3. Periksa setiap simbol dan negasi apakah cocok 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1. ¬P → Q; 2. ¬Q; 3. ¬P (MT 1, 2) SALAH — seharusnya ¬¬P karena negasi dari ¬P adalah ¬¬P, bukan ¬P. Contoh lain: 1. A ∨ B; 2. A (Simp 1) SALAH. Latihan: Audit 6 baris tunggal dan beri tanda LULUS atau GAGAL beserta alasan singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sesat pikir informal di luar skema aturan formal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi sebelum menghadapi soal cerita panjang di Bab 17 (Klenk, 2008; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa nama aturan tanpa membandingkan tanda negasi di dalam anteseden dan konsekuen.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan tanda negasi ganda dan lingkup negasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti bahaya menghilangkan ¬¬ secara diam-diam atau membaca ¬(P ∧ Q) sebagai ¬P ∧ ¬Q saat menjalankan MP, MT, atau DS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga keutuhan tanda negasi pada setiap langkah pembuktian ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan ¬(P ∨ Q) vs ¬P ∨ ¬Q; penghapusan negasi ganda diam-diam dalam MT dan DS tanpa aturan DN.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem murni tanpa DN: dari ¬P dan P ∨ Q, DS menghasilkan Q; tetapi dari ¬P dan ¬P ∨ Q, DS TIDAK berlaku (butuh ¬¬P untuk menegasikan ¬P).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perlakukan negasi dari rumus X sebagai ¬X secara utuh tanpa disederhanakan sepihak. 2. Jika X sendiri diawali negasi (misal ¬A), negasinya adalah ¬(¬A) atau ¬¬A. 3. Pastikan ruang lingkup ¬ mencakup seluruh tanda kurung yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1. ¬(A ∧ B) dan 2. A, Anda TIDAK bisa menyimpulkan ¬B dengan DS karena perangkai utama baris 1 adalah ¬, bukan ∨. Latihan: Koreksi tiga kesalahan lingkup negasi di dalam bukti pendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum De Morgan sebagai aturan resmi buku ini; cukup menegaskan bahwa ¬(A ∧ B) bukan konjungsi biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ketelitian negasi Bab 3 (MT) dan Bab 5 (DS) dengan audit Bab 16 (Rosen, 2019; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca ¬P → Q sebagai ¬(P → Q) akibat kurangnya kebiasaan memeriksa prioritas operator.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan rujukan baris, lompatan langkah, dan klaim tanpa alasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa disiplin prosedural: lupa menulis nomor baris rujukan, menggabung 2–3 aturan sekaligus, atau menulis 'jelas dari atas'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan draf bukti yang melompat-lompat menjadi deret formal lengkap yang dapat diaudit baris demi baris.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis cacat prosedural: (1) rujukan hilang; (2) rujukan nomor salah; (3) rujukan maju; (4) langkah gabungan (misal Simp + MP sekaligus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar ketat: setiap baris turunan wajib memuat tepat satu nama aturan dan jumlah rujukan yang sesuai (1 untuk Simp/Add; 2 untuk MP/MT/HS/DS/Conj/CD/Res).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah angka rujukan pada setiap label aturan. 2. Verifikasi setiap angka &lt; nomor baris sekarang. 3. Pecah setiap baris yang menggabungkan lebih dari satu aturan menjadi baris-baris terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris '3. R (Simp + MP 1, 2)' wajib dipecah menjadi '3. P (Simp 1)' dan '4. R (MP 2, 3)'. Latihan: Rapikan satu draf bukti 5 baris yang penuh lompatan menjadi 8 baris formal sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyingkatan bukti pada makalah riset matematika tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan kembali checklist formal Bab 12 (Hurley &amp; Watson, 2018; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lompatan langkah 'sepele' aman padahal sering menyembunyikan kekeliruan yang tidak disadari.</p>
  </details>
  <details>
  <summary><h3>E. Klinik perbaikan menyeluruh: dari draf cacat ke bukti sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab memberikan satu paket studi audit penuh: pembaca memperbaiki sebuah draf pembuktian 10 baris yang disisipi 4 jenis kesalahan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi seluruh cacat sintaksis dan logis sekaligus dalam satu bukti panjang lalu menulis ulang versi bersihnya.</p>
  <h4>Poin bahasan</h4>
  <p>Protokol audit 3 lapis: (1) lapis aturan/perangkai utama; (2) lapis negasi/tanda kurung; (3) lapis rujukan/target akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan perbaikan dilakukan dari atas ke bawah karena memperbaiki baris k sering mengubah seluruh langkah keturunan di bawahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap baris dari atas ke bawah memakai protokol 3 lapis. 2. Jika ditemukan baris cacat, perbaiki baris tersebut dahulu (atau hapus jika tidak perlu). 3. Bangun ulang langkah hingga baris akhir cocok persis dengan target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Draf 10 baris berisi satu Simp di dalam kurung, satu DA tersembunyi, satu rujukan terbalik, dan satu langkah Add tanpa kurung pelindung diperbaiki menjadi bukti 9 baris yang 100% sah. Latihan: Audit dan tulis ulang satu draf bukti 8 baris bercacat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit argumen kuantor (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan memperkuat ketelitian penuh sebelum masuk ke soal cerita berantai Bab 17 (Klenk, 2008; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoreksi satu kesalahan mencolok di baris akhir lalu berhenti tanpa memeriksa baris perantara yang sebenarnya juga cacat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal Cerita Berantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan seluruh aturan inferensi pada teka-teki logika dan soal cerita multi-tahap dengan 5 hingga 8 pernyataan terhubung.</p>
  <details>
  <summary><h3>A. Membangun kamus proposisi dan menjaga konsistensi nama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan langkah persiapan terpenting pada soal cerita panjang: merancang kode huruf yang unik, jelas, dan mudah diingat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 6–8 klaim berbeda dalam soal cerita tanpa mencampuradukkan negasi atau dua peristiwa yang hampir sama.</p>
  <h4>Poin bahasan</h4>
  <p>Penamaan huruf mnemonik (misal H = hujan, M = macet); larangan memakai huruf berbeda untuk klaim yang sama atau negasinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap huruf mewakili kalimat deklaratif positif; kalimat negatif ditulis memakai simbol ¬ di depan huruf positifnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca seluruh soal cerita sekali tanpa menyimbolkan apa pun. 2. Daftarkan setiap proposisi atom positif dengan satu huruf kapital unik. 3. Tulis kembali seluruh kalimat soal memakai kamus tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jangan buat A = 'server hidup' dan B = 'server mati'; cukup buat H = 'server hidup', lalu tulis 'server mati' sebagai ¬H agar aturan MP/MT/DS bisa langsung bekerja. Latihan: Susun kamus variabel dan terjemahan untuk soal cerita 6 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal cerita berkuantor 'semua/beberapa' yang menuntut predikat (Buku 11 &amp; 13).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan ketertiban simbolisasi dengan kesuksesan pembuktian berantai Bab 13–14 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat variabel terpisah untuk kalimat positif dan negatif sehingga mata tidak melihat pasangan komplementer p dan ¬p.</p>
  </details>
  <details>
  <summary><h3>B. Rantai kondisional 5–7 premis (mode misteri/detektif)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penyelesaian teka-teki kriminal ringan atau investigasi teknis berbentuk rantai implikasi, disjungsi, dan fakta bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak alur eliminasi tersangka atau penyebab kerusakan sistem melalui deret formal yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan MT dan DS untuk eliminasi kemungkinan; penyatuan dua petunjuk melalui Conj untuk memicu aturan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur khas teka-teki: kumpulan aturan bersyarat + fakta pengamatan terbaru ⊢ fakta tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terjemahkan semua pernyataan aturan menjadi implikasi/disjungsi. 2. Masukkan fakta pengamatan lapangan sebagai premis literal. 3. Jalankan rantai deduksi MT/DS/MP/Conj hingga tersangka atau penyebab pasti tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teka-teki 'Siapa mematikan alarm?' dengan 5 petunjuk (A = akses pintu dibuka, B = catatan log muncul, C = kamera lorong aktif, D = sakelar utama putus, E = kabel panel dicabut): 1. A → B; 2. B → C; 3. C → (D ∨ E); 4. ¬D; 5. A; Target: E. Bukti: 6. B (MP 1, 5); 7. C (MP 2, 6); 8. D ∨ E (MP 3, 7); 9. E (DS 8, 4). Latihan: Selesaikan dua soal cerita detektif 6 premis tanpa memakai aturan DN lengkap dengan bukti dua kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Teka-teki Knights and Knaves yang menuntut bikondisional penuh atau bukti kasus panjang hanya disinggung sebagai pengayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan inferensi Bab 2–9 dengan pemecahan masalah kreatif (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak jawaban dari intuisi cerita tanpa membuktikan bahwa setiap kemungkinan lain memang gugur.</p>
  </details>
  <details>
  <summary><h3>C. Soal cerita jadwal, logistik, dan prioritas tugas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan ketergantungan jadwal dan aturan penugasan menggunakan aturan inferensi proposisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu rangkaian syarat pengiriman, rapat, atau pengerjaan tugas memaksa hasil tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan 'hanya boleh dilaksanakan jika...' menjadi →; penanganan syarat ganda 'jika A dan B maka C' menjadi (A ∧ B) → C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ketergantungan ganda: (A ∧ B) → C tidak dapat dipicu sebelum kedua syarat A dan B tersedia dan digabung lewat Conj.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah seluruh syarat ketergantungan menjadi implikasi/disjungsi. 2. Daftar ketersediaan sumber daya sebagai fakta. 3. Uji konsekuensi logis untuk melihat tugas mana yang pasti jalan atau pasti tertunda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengiriman paket ekspres (K = kurir tersedia, V = pembayaran terverifikasi, B = paket berangkat hari ini, H = hujan deras, T = pengiriman ditunda, A = rute dialihkan): 1. (K ∧ V) → B; 2. H → T; 3. K ∧ V; 4. B → (T → A); 5. H; Target: A. Bukti: 6. B (MP 1, 3); 7. T (MP 2, 5); 8. T → A (MP 4, 6); 9. A (MP 8, 7). Latihan: Selesaikan dua kasus penjadwalan logistik 5–7 premis dengan bukti dua kolom ketat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penjadwalan CPM/PERT numerik atau optimasi waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani soal cerita teoretis ke skenario kerja nyata di Bab 18 (Hurley &amp; Watson, 2018; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah 'tugas X hanya dapat dimulai jika tugas Y selesai' menjadi Y → X (salah; seharusnya X → Y).</p>
  </details>
  <details>
  <summary><h3>D. Mendeteksi kontradiksi dan ketidakmungkinan di dalam soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengajarkan cara mengenali kapan kesaksian atau aturan dalam suatu cerita saling bertentangan sehingga tidak mungkin semuanya benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan aturan inferensi (termasuk Resolusi) untuk menurunkan sepasang pernyataan berlawanan p dan ¬p.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep himpunan premis tidak konsisten; cara membuktikan salah satu saksi berbohong atau salah satu aturan tidak dapat diterapkan bersamaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika deret langkah valid dari premis cerita menghasilkan baik X maupun ¬X, maka himpunan pernyataan tersebut terbukti kontradiktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simbolkan seluruh kesaksian/aturan sebagai premis. 2. Jalankan deduksi terarah untuk melihat apakah muncul X di satu jalur dan ¬X di jalur lain. 3. Nyatakan kontradiksi yang ditemukan beserta dua baris sumbernya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga aturan proyek (M = tenggat mendesak, L = lembur diizinkan, B = anggaran cukup): 1. M → L; 2. M → ¬B; 3. ¬B → ¬L; 4. M. Bukti kontradiksi: 5. L (MP 1, 4); 6. ¬B (MP 2, 4); 7. ¬L (MP 3, 6). Muncul baik L (baris 5) maupun ¬L (baris 7) sehingga keempat pernyataan tidak konsisten! Latihan: Temukan dan buktikan kontradiksi tersembunyi pada satu cerita 5 kesaksian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode reductio ad absurdum penuh dengan sub-bukti asumsi.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan aturan Resolusi Bab 9 dalam analisis konsistensi cerita (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan soalnya 'salah ketik' padahal memang dirancang untuk menemukan pernyataan yang saling bertentangan.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun soal cerita berantai sendiri dan kunci buktinya</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup bab mengajak pembaca beralih dari pemecah soal menjadi perancang argumen berantai yang valid dan bebas ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis satu soal cerita 5–6 kalimat yang dapat dipecahkan secara unik dengan minimal 4 aturan inferensi berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip perancangan terbalik: bangun rangka bukti formal dahulu → cek validitas setiap baris → terjemahkan menjadi cerita alami.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rancangan terbalik menjamin soal cerita pasti memiliki solusi yang sah dan tidak mengandung celah logika tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bukti formal valid sepanjang 5–6 baris menggunakan minimal 4 aturan berbeda. 2. Beri makna kontekstual yang realistis pada setiap huruf. 3. Ubah setiap baris premis menjadi kalimat cerita natural lalu uji pada teman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangka bukti (P = proyektor siap, S = sound system siap, G = gedung penuh, R = acara dimulai tepat waktu): 1. P ∧ S; 2. P → (G ∨ R); 3. ¬G; Target: R ∧ S. Bukti: 4. P (Simp 1); 5. S (Simp 1); 6. G ∨ R (MP 2, 4); 7. R (DS 6, 3); 8. R ∧ S (Conj 7, 5). Terjemahan cerita: 'Proyektor dan sound system sudah siap. Jika proyektor siap, gedung penuh atau acara dimulai tepat waktu. Ternyata gedung tidak penuh. Buktikan bahwa acara dimulai tepat waktu dan sound system siap.' Latihan: Rancang satu soal cerita orisinal bertema lokal beserta kunci bukti dua kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penulisan soal pilihan ganda psikometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan kematangan analisis untuk kajian kasus utama di Bab 18 (Epp, 2020; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis cerita panjang terlebih dahulu lalu baru menyadari kalimatnya mengandung ambiguitas sehingga sulit dibuktikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Keputusan Organisasi (Notulen Rapat)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh perangkat aturan inferensi proposisional untuk mengaudit konsistensi, keabsahan usulan, dan keputusan di dalam sebuah notulen rapat organisasi.</p>
  <details>
  <summary><h3>A. Konteks kasus: membaca dan menormalisasi notulen rapat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan dokumen kasus utama—notulen rapat evaluasi kebijakan tim—serta langkah mengubah paragraf keputusan menjadi daftar klaim terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi aturan kebijakan, fakta lapangan, dan rekomendasi tindakan dari notulen rapat yang padat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan fakta yang disepakati, aturan bersyarat manajemen, opsi dilema, dan kesimpulan akhir rapat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pernyataan keputusan rapat diberi ID unik (K1, K2, ..., Km) dan dipetakan ke kamus variabel proposisional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca notulen secara utuh untuk memahami tujuan rapat. 2. Tandai setiap pernyataan syarat ('jika', 'hanya jika', 'kecuali') dan fakta lapangan. 3. Susun tabel kamus variabel dan daftar premis ber-ID.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Notulen rapat fiktif perusahaan logistik yang membahas pembukaan cabang baru, anggaran server, lembur staf, dan tenggat kontrak utama (8–10 klaim utama). Latihan: Buat kamus variabel lengkap dari bagian lampiran notulen rapat kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis keuangan kuantitatif atau manajemen risiko hukum di luar struktur logika keputusannya.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan ekstraksi Bab 15 dan kamus Bab 17 pada dokumen kerja nyata (Copi, Cohen, &amp; Rodych, 2019; Hurley &amp; Watson, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan komentar santai peserta rapat sebagai premis resmi kebijakan organisasi.</p>
  </details>
  <details>
  <summary><h3>B. Menguji rantai keputusan dengan bukti formal dua kolom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan konsekuensi logis dari aturan-aturan yang telah disepakati pada notulen rapat menggunakan deret formal lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kesimpulan wajib organisasi (apakah proyek berjalan, ditunda, atau dialihkan) secara transparan dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan MP, MT, HS, DS, Conj, Simp, Add, CD, dan Resolusi atas daftar premis ber-ID K1–Km.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesimpulan operasional wajib memiliki jejak baris bukti yang jelas sehingga dapat diperiksa ulang oleh seluruh peserta rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun premis K1–Km sebagai baris awal bukti dua kolom. 2. Uji apakah rekomendasi tertulis rapat benar-benar dapat diturunkan. 3. Catat setiap aturan inferensi yang digunakan pada tiap langkah keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kesepakatan 'Jika kontrak A lolos, anggaran server naik' (K1), 'Anggaran server tidak naik atau rekrutmen dibekukan' (K2), dan 'Kontrak A lolos' (K3), bukti formal 2 langkah (MP lalu DS) menurunkan 'Rekrutmen dibekukan' secara tak terelakkan. Latihan: Turunkan dua rekomendasi operasional lain dari notulen kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan pemodelan kuantor untuk ratusan data karyawan individual (diulas pada Buku 11 &amp; 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan puncak seluruh aturan inferensi Bab 2–9 dan format Bab 12–13 (Rosen, 2019; Klenk, 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima kesimpulan akhir notulen begitu saja tanpa memverifikasi apakah ia benar-benar mengikuti kesepakatan sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi sesat pikir AC/DA dan konflik aturan di notulen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit titik rawan notulen rapat: rekomendasi yang diam-diam memakai Affirming the Consequent, Denying the Antecedent, atau aturan yang saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan minimal satu cacat inferensi dan satu konflik aturan di dalam draf notulen rapat sebelum disahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan silang setiap rekomendasi terhadap pola AC/DA (Bab 10–11); pemeriksaan konsistensi menggunakan Resolusi (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua klausa kebijakan saling meniadakan (menghasilkan X dan ¬X), maka organisasi menghadapi kebuntuan keputusan yang harus direvisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap kalimat 'karena X tidak terjadi, maka Y batal' terhadap risiko DA. 2. Periksa setiap kalimat 'Y tercapai, jadi pasti karena X' terhadap risiko AC. 3. Jalankan cek Resolusi untuk menguji konsistensi dua divisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catatan rapat 'Jika pakai vendor luar maka biaya melebihi pagu (V → P). Tim tidak memakai vendor luar (¬V). Jadi biaya aman (¬P)' adalah DA ilegal. Konflik dua divisi pada syarat libur akhir pekan (W = staf wajib masuk akhir pekan, K = kontrak dipercepat): 1. K ∨ W (Divisi Operasi: kontrak dipercepat atau staf wajib masuk); 2. ¬K ∨ W (Divisi Layanan: jika kontrak tidak dipercepat, staf tetap wajib masuk untuk inventaris); 3. ¬W (Kebijakan HR: staf tidak wajib masuk akhir pekan). Bukti konflik via Resolusi: 4. W ∨ W (Res 1, 2) yang menuntut W, bertentangan langsung dengan baris 3 (¬W)! Latihan: Audit satu halaman draf notulen kedua untuk mencari cacat AC/DA atau kontradiksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik negosiasi atau mediasi politik antarmanajer.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 9 (Resolusi), Bab 10 (AC), Bab 11 (DA), dan Bab 16 (Audit Bukti) dalam kasus nyata (Hurley &amp; Watson, 2018; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan peserta rapat secara personal alih-alih menunjukkan secara objektif garis inferensi yang cacat.</p>
  </details>
  <details>
  <summary><h3>D. Merumuskan ulang keputusan organisasi secara jelas dan valid</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penulisan ulang butir keputusan notulen rapat agar setiap syarat, pengecualian, dan akibat tidak lagi ambigu atau bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kembali kalimat kebijakan yang tahan uji logika sekaligus mudah dipahami seluruh tim.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan bahasa tegas 'jika dan hanya jika' saat memang dua arah; penghapusan dilema semu; eksplisitasi opsi alternatif ketiga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat keputusan ideal: jelas syarat cukupnya, jelas syarat perlunya, tidak bertentangan dengan keputusan lain, dan memiliki bukti jejak ke tujuan rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil setiap butir notulen yang terbukti cacat atau ambigu pada Subbab C. 2. Tulis ulang dengan menyatakan syarat eksplisit ('jika... maka...' atau 'hanya jika...'). 3. Verifikasi ulang himpunan kalimat revisi agar konsisten dan valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat kabur 'Biaya aman kecuali ada kejadian tak terduga' direvisi menjadi syarat operasional terukur sehingga seluruh tim sepakat atas pemicu evaluasi ulang anggaran. Latihan: Revisi tiga butir keputusan rapat yang sebelumnya memicu tafsir ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan hukum formal (kontrak/perjanjian kerja).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan analisis formal dengan keterampilan komunikasi profesional Bab 12D (Copi, Cohen, &amp; Rodych, 2019; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kalimat kebijakan semakin berbelit-belit demi terlihat 'formal' padahal justru memunculkan ambiguitas baru.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman sintesis dan jembatan ke aturan inferensi predikat</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup seluruh buku merangkum sembilan aturan inferensi valid, dua sesat pikir formal utama, serta protokol pembuktian dan audit; lalu membuka pintu menuju Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh materi Buku 12 secara utuh dan menjelaskan mengapa langkah berikutnya membutuhkan kuantor predikat.</p>
  <h4>Poin bahasan</h4>
  <p>Peta konsep 9 aturan valid + 2 kesalahan formal + 2 strategi (maju/mundur); batas ekspresif logika proposisional saat berhadapan dengan 'semua' dan 'beberapa'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Logika proposisional hanya memanipulasi kalimat utuh (P, Q, R); argumen seperti 'Semua auditor memeriksa log. Rina adalah auditor. Maka Rina memeriksa log.' membutuhkan aturan kuantor (UI, UG, EI, EG) di Buku 13.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi diri menggunakan checklist akhir (dapatkah Anda menulis bukti 8–10 baris dengan 9 aturan, mendeteksi AC/DA, dan mengaudit notulen?). 2. Identifikasi aturan yang masih perlu dilatih ulang. 3. Lanjutkan ke Buku 13 untuk inferensi berkuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan satu argumen valid proposisional (MP: R → L, R ⊢ L) dengan satu argumen yang menuntut struktur internal predikat (∀x(A(x) → L(x)), A(r) ⊢ L(r)) sebagai jembatan mulus ke Buku 13. Latihan: Kerjakan refleksi evaluasi akhir 5 butir untuk memetakan kesiapan masuk ke Buku 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan UI, UG, EI, dan EG tidak diajarkan di buku ini dan menjadi pokok bahasan penuh Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 12 secara tuntas dan menyambungkannya secara presisi ke Buku 13 (Aturan Inferensi Predikat dan Argumen Berkuantor) (Magnus et al., 2025; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan argumen berkuantor 'semua/beberapa' hanya dengan aturan MP/MT tanpa membuka struktur predikatnya terlebih dahulu.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Copi, I. M., Cohen, C., &amp; Rodych, V. (2019). <em>Introduction to Logic</em> (15th ed., Chapters 8–9: Symbolic Logic &amp; Methods of Deduction). New York: Routledge. ISBN 978-1-138-50086-0.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed., Section 2.3: Valid and Invalid Arguments). Boston: Cengage Learning. ISBN 978-1-337-69419-3.</li>
  <li>Hurley, P. J., &amp; Watson, L. (2018). <em>A Concise Introduction to Logic</em> (13th ed., Sections 7.1–7.2: Rules of Implication I &amp; II). Boston: Cengage Learning. ISBN 978-1-305-95809-8.</li>
  <li>Klenk, V. (2008). <em>Understanding Symbolic Logic</em> (5th ed., Chapter 7: The Proof Method). Upper Saddle River: Pearson Prentice Hall. ISBN 978-0-13-205152-1.</li>
  <li>Magnus, P. D., Button, T., Thomas-Bolduc, A., &amp; Zach, R. (2025). <em>forall x: Calgary — An Introduction to Formal Logic</em>. Open Logic Project (CC BY 4.0). https://forallx.openlogicproject.org/</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Section 1.6: Rules of Inference). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
</ul>
