<h1>Relasi Ekuivalen, Partisi, dan Urutan Parsial</h1>

<p><strong>Catatan:</strong> Blueprint ini merancang struktur buku <em>Relasi Ekuivalen, Partisi, dan Urutan Parsial</em> (Bidang 01. MATEMATIKA — Cabang 05. Logika Matematika — Rumpun 05. Relasi dan Fungsi). Cakupan buku meliputi aksioma relasi ekuivalen, kelas ekuivalen dan representan, himpunan hasil bagi A/R, sifat saling lepas dan liputan penuh, korespondensi bijektif dua arah antara relasi ekuivalen dan partisi, kongruensi modulo dan himpunan ℤ_m, aksioma urutan parsial dan poset kanonik, diagram Hasse beserta relasi liputan, elemen minimal/maksimal/terkecil/terbesar, batas atas/bawah/supremum/infimum dan kisi (lattice), urutan total serta pengurutan topologis, diagnosis kesalahan pembuktian, workshop pembuktian, serta studi kasus pengelompokan siswa, kurikulum, dan inventaris barang.</p>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> relasi ekuivalen, kelas ekuivalen, kaitannya dengan partisi, kongruensi modulo dasar, serta relasi urutan parsial beserta diagram Hasse; sifat dasar relasi menjadi milik Buku 26, representasi matriks dan diagram panah menjadi milik Buku 27, partisi himpunan murni menjadi milik Buku 25, fungsi injektif/surjektif/bijektif menjadi milik Buku 29, serta teori urutan dan kisi lanjut menjadi milik jenjang S2.</p>

<details>
<summary><h2>Bab 1: Konsep dan Aksioma Relasi Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan tiga sifat dasar dari Buku 26 (refleksif, simetris, transitif) menjadi konsep relasi ekuivalen serta melatih verifikasi aksiomatik pada beragam semesta bilangan dan himpunan.</p>

  <details>
  <summary><h3>A. Tiga syarat wajib: refleksif, simetris, dan transitif</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan definisi formal relasi ekuivalen di atas himpunan A tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan tiga aksioma relasi ekuivalen dalam notasi kuantor dan memverifikasi ketiga syarat secara berurutan tanpa melangkahi salah satu sifat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma refleksif: ∀a ∈ A, (a, a) ∈ R.</li>
    <li>Aksioma simetris: ∀a, b ∈ A, (a, b) ∈ R → (b, a) ∈ R.</li>
    <li>Aksioma transitif: ∀a, b, c ∈ A, [(a, b) ∈ R ∧ (b, c) ∈ R] → (a, c) ∈ R.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi biner R ⊆ A × A disebut relasi ekuivalen (sering ditulis a ~ b) apabila memenuhi sifat refleksif, simetris, dan transitif secara serentak pada himpunan A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji (a, a) ∈ R untuk sembarang a ∈ A. 2. Asumsikan (a, b) ∈ R lalu turunkan (b, a) ∈ R. 3. Asumsikan (a, b) ∈ R dan (b, c) ∈ R lalu turunkan (a, c) ∈ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ, relasi a ~ b ⇔ |a| = |b| bersifat refleksif (|a|=|a|), simetris (|a|=|b| ⇒ |b|=|a|), dan transitif (|a|=|b| ∧ |b|=|c| ⇒ |a|=|c|). Latihan: Periksa apakah R pada ℝ dengan x R y ⇔ xy ≥ 0 adalah relasi ekuivalen. Kunci: Gagal transitif; ambil x=1, y=0, z=−1: 1·0 ≥ 0 dan 0·(−1) ≥ 0, tetapi 1·(−1) = −1 &lt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang taksonomi umum seluruh sifat relasi biner (termasuk asimetris/irrefleksif) yang menjadi cakupan Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat dasar Buku 26 ke studi khusus pengelompokan pada Bab 2–5. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan relasi telah ekuivalen setelah memeriksa simetris dan transitif saja tanpa mengecek refleksif.</p>
  </details>

  <details>
  <summary><h3>B. Contoh standar pada bilangan: kesamaan, paritas, dan jarak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana relasi ekuivalen mengabstraksikan gagasan 'sama dalam suatu aspek'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat ekuivalen bagi relasi paritas pada ℤ, kesamaan nilai mutlak, dan bagian pecahan sama pada ℝ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi identitas Δ_A = {(a, a) : a ∈ A} sebagai relasi ekuivalen terkecil.</li>
    <li>Relasi paritas a ~ b ⇔ 2 | (a − b) pada himpunan bilangan bulat ℤ.</li>
    <li>Relasi kesamaan bagian pecahan x ~ y ⇔ (x − y) ∈ ℤ pada ℝ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi universal U_A = A × A merupakan relasi ekuivalen terbesar pada A; sedangkan relasi identitas Δ_A merupakan yang terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis definisi selisih a − b ∈ H (dengan H subgrup aditif seperti 2ℤ atau ℤ). 2. Refleksif: a−a = 0 ∈ H. 3. Simetris: jika a−b ∈ H maka b−a = −(a−b) ∈ H. 4. Transitif: a−c = (a−b)+(b−c) ∈ H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, 3,7 ~ 1,7 karena 3,7 − 1,7 = 2 ∈ ℤ; namun 3,7 ≁ 2,2 karena 1,5 ∉ ℤ. Latihan: Tunjukkan bahwa pada ℤ^+, relasi a R b ⇔ log_2(a/b) ∈ ℤ adalah relasi ekuivalen. Kunci: Refleksif: log_2(1)=0∈ℤ; simetris: log_2(b/a)=−log_2(a/b)∈ℤ; transitif: log_2(a/c)=log_2(a/b)+log_2(b/c)∈ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau contoh bilangan elementer; struktur gelanggang hasil bagi dan kongruensi penuh dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung tiga aksioma (1.A) ke konstruksi berbasis fungsi (1.D). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mendefinisikan relasi kesamaan pada ℝ sebagai |x − y| &lt; 1 dan menyangkanya transitif.</p>
  </details>

  <details>
  <summary><h3>C. Contoh non-numerik: kesejajaran garis, kesebangunan, dan panjang string</h3></summary>
  <p><strong>Catatan:</strong> Memperluas intuisi relasi ekuivalen ke objek geometri, graf, dan bahasa formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah suatu relasi atas objek geometris atau string memenuhi ketiga aksioma ekuivalen dengan memperhatikan konvensi titik batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesejajaran garis di bidang (dengan konvensi garis sejajar dirinya sendiri).</li>
    <li>Kesebangunan dan kekongruenan segitiga pada geometri Euklid.</li>
    <li>Kesamaan panjang string |u| = |v| pada himpunan Σ*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua garis L_1, L_2 di ℝ² berelasi L_1 ∥ L_2 jika dan hanya jika L_1 = L_2 atau L_1 ∩ L_2 = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan konvensi L ∥ L dimasukkan agar sifat refleksif sah. 2. Gunakan fakta bahwa dua garis yang sejajar garis ketiga saling berimpit atau lepas. 3. Untuk string, bandingkan fungsi panjang |·| : Σ* → ℕ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan string biner {0,1}*, '101' ~ '000' karena keduanya berpanjang 3. Latihan: Mengapa relasi ketegaklurusan (⊥) antar garis di bidang gagal menjadi relasi ekuivalen? Kunci: Gagal refleksif (garis tak tegak lurus dirinya) dan gagal transitif (bila L_1 ⊥ L_2 dan L_2 ⊥ L_3 maka L_1 ∥ L_3, bukan ⊥).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hubungan isomorfisma graf maupun kesebangunan aljabar matriks secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung contoh bilangan (1.B) ke pola kernel fungsi (1.D). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan kesejajaran semata sebagai 'tidak pernah berpotongan' sehingga sifat refleksif gagal.</p>
  </details>

  <details>
  <summary><h3>D. Relasi ekuivalen yang diinduksi oleh fungsi (kernel fungsi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara sistematis menghasilkan relasi ekuivalen dari sembarang pemetaan f : A → B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap fungsi f : A → B, relasi a ~_f b ⇔ f(a) = f(b) selalu merupakan relasi ekuivalen pada A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kernel relasi: Ker(f) = {(a, b) ∈ A × A : f(a) = f(b)}.</li>
    <li>Pengurangan beban pembuktian: cukup nyatakan rumus fungsi f tanpa uji ulang panjang.</li>
    <li>Pengenalan awal kelas serat (fiber) f^{-1}(y) sebagai calon kelas ekuivalen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi f : A → B, relasi kernel ~_f pada A didefinisikan oleh a ~_f b ⇔ f(a) = f(b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: f(a) = f(a) (sifat kesamaan di B). 2. Simetris: f(a)=f(b) ⇒ f(b)=f(a). 3. Transitif: f(a)=f(b) dan f(b)=f(c) ⇒ f(a)=f(c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = x² pada ℝ menginduksi relasi x ~ y ⇔ x² = y² ⇔ x = ±y. Latihan: Tentukan fungsi f : ℤ → ℤ yang menginduksi relasi digit satuan sama (dalam basis 10) pada bilangan bulat nonnegatif. Kunci: f(n) = n mod 10 dengan kodomain {0, 1, …, 9}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian sifat injektif, surjektif, dan bijektif dari fungsi kanonik dikerjakan pada Buku 29.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua contoh Subbab 1.B dan 1.C di bawah satu teorema; menjadi jembatan ke Buku 29. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai relasi 'f(a) ≤ f(b)' sebagai kernel fungsi (padahal ≤ tidak simetris sehingga menghasilkan preorder, bukan ekuivalen).</p>
  </details>

  <details>
  <summary><h3>E. Contoh bukan relasi ekuivalen dan strategi contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman menolak klaim relasi ekuivalen cukup dengan satu contoh tandingan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan contoh tandingan eksplisit (satu elemen, satu pasangan, atau satu tripel) untuk membuktikan suatu relasi gagal refleksif, simetris, atau transitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan refleksif: cari 1 elemen a sehingga (a, a) ∉ R.</li>
    <li>Kegagalan simetris: cari 2 elemen (a, b) ∈ R dengan (b, a) ∉ R.</li>
    <li>Kegagalan transitif: cari 3 elemen dengan (a, b), (b, c) ∈ R tetapi (a, c) ∉ R.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh tandingan (counterexample) adalah instansiasi variabel konkret di dalam domain A yang menyangkal salah satu kuantor universal pada aksioma ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Negasikan kuantor yang dicurigai gagal. 2. Pilih nilai angka/objek sesederhana mungkin di domain A. 3. Verifikasi eksplisit semua premis benar dan kesimpulannya salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, relasi x R y ⇔ |x − y| ≤ 2 bersifat refleksif dan simetris, tetapi gagal transitif: ambil x=0, y=2, z=4 ⇒ |0−2|=2≤2 dan |2−4|=2≤2, tetapi |0−4|=4 &gt; 2. Latihan: Cari contoh tandingan untuk R pada himpunan {1,2,3} dengan R = {(1,1),(2,2),(3,3),(1,2),(2,3)}. Kunci: Gagal simetris karena (1,2)∈R namun (2,1)∉R; juga gagal transitif karena (1,2),(2,3)∈R namun (1,3)∉R.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode umum contoh tandingan sudah dibahas di Buku 17; di sini dikhususkan pada verifikasi tiga aksioma relasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mendasari diagnosis kesalahan di Bab 13. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'relasi tidak transitif karena x=1, y=2, z=5 tidak memenuhi x R y' padahal premis harus benar terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kelas Ekuivalen dan Representan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan himpunan bagian [a]_R yang menghimpun seluruh elemen setara terhadap a beserta sifat dasar perubahan representan.</p>

  <details>
  <summary><h3>A. Definisi formal kelas ekuivalen [a]_R</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan notasi baku untuk satu blok kesetaraan yang berpusat di elemen a ∈ A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi pembangun himpunan [a]_R dan mendaftarkan seluruh anggota kelas ekuivalen pada himpunan berhingga maupun tak berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi [a]_R = {x ∈ A : (a, x) ∈ R} (atau {x ∈ A : x ~ a} karena sifat simetris).</li>
    <li>Sifat tidak kosong: berkat refleksif, selalu berlaku a ∈ [a]_R.</li>
    <li>Perbedaan penulisan kelas sebagai himpunan elemen (bukan pasangan terurut).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk relasi ekuivalen R pada A dan elemen a ∈ A, kelas ekuivalen dari a adalah subhimpunan [a]_R = {x ∈ A : a R x} ⊆ A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu benih a ∈ A. 2. Uji setiap x ∈ A terhadap syarat a R x. 3. Kumpulkan seluruh x yang lolos ke dalam satu kurung kurawal {…}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada A = {−3, −2, −1, 0, 1, 2, 3} dengan a ~ b ⇔ a² = b², diperoleh [2] = {−2, 2} dan [0] = {0}. Latihan: Pada A = {1, 2, 3, 4, 5, 6} dengan a ~ b ⇔ (a + b) genap, tulis [1] dan [4]. Kunci: [1] = {1, 3, 5} dan [4] = {2, 4, 6}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan satu kelas tunggal; pengumpulan seluruh kelas ke himpunan hasil bagi A/R dibahas pada Subbab 2.E.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung melanjutkan aksioma Bab 1 menuju sifat lepas kelas pada Bab 3. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis [a]_R sebagai angka tunggal atau pasangan terurut alih-alih himpunan bagian dari A.</p>
  </details>

  <details>
  <summary><h3>B. Konsep representan dan sifat [a]_R = [b]_R jika dan hanya jika a R b</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lema terpenting bahwa sebarang anggota di dalam satu kelas dapat menjadi nama resmi kelas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan biimplikasi a R b ⇔ [a]_R = [b]_R dengan melibatkan sifat refleksif, simetris, dan transitif secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah (⇒): asumsikan a R b, buktikan dua inklusi [a]_R ⊆ [b]_R dan [b]_R ⊆ [a]_R.</li>
    <li>Arah (⇐): asumsikan [a]_R = [b]_R, gunakan refleksif b ∈ [b]_R = [a]_R sehingga a R b.</li>
    <li>Makna praktis: satu kelas memiliki banyak nama (representan) yang setara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebarang elemen b ∈ [a]_R disebut wakil atau representan dari kelas [a]_R. Mengganti nama [a]_R menjadi [b]_R tidak mengubah isi himpunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. (⇒) Ambil x ∈ [a]_R ⇒ a R x; karena a R b, simetris memberi b R a; transitif memberi b R x ⇒ x ∈ [b]_R. Lakukan hal serupa sebaliknya. 2. (⇐) Karena refleksif, b ∈ [b]_R; karena [a]_R=[b]_R, maka b ∈ [a]_R, sehingga a R b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paritas ℤ, [2] = [−6] = [100] = {…, −2, 0, 2, 4, …}. Elemen 0 sering dipilih sebagai representan kanonik. Latihan: Jika R pada ℤ adalah a ~ b ⇔ 4 | (a − b), periksa apakah [−3] = [13]. Kunci: 13 − (−3) = 16, habis dibagi 4; jadi benar [−3] = [13].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan representan kanonik pada ruang vektor hasil bagi atau grup kuosien.</p>
  <h4>Keterkaitan</h4>
  <p>menjadi landasan langsung pembuktian disjoinness kelas di Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika [2] = [6] maka elemen 2 dan 6 harus sama secara numerik (yang sama adalah himpunan kelasnya).</p>
  </details>

  <details>
  <summary><h3>C. Himpunan kelas ekuivalen pada contoh terhingga dan tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penghitungan banyak kelas berbeda pada semesta diskrit dan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan banyaknya kelas ekuivalen berbeda (indeks relasi) beserta contoh deskripsi parametrik untuk tiap kelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks berhingga: paritas di ℤ (2 kelas), modulo m di ℤ (m kelas).</li>
    <li>Indeks tak terhingga terhitung: jumlah digit atau bagian pecahan pada ℚ.</li>
    <li>Geometri kelas: garis sejajar miring-tetap di ℝ² berbentuk garis y = mx + c.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya kelas ekuivalen berbeda dalam A/R disebut indeks dari relasi R (ditulis |A/R|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari satu elemen a_1, tulis seluruh isi [a_1]. 2. Ambil elemen baru a_2 ∉ [a_1] untuk membentuk kelas baru. 3. Ulangi sampai seluruh A terliput tanpa sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ², relasi (x_1, y_1) ~ (x_2, y_2) ⇔ x_1² + y_1² = x_2² + y_2² menghasilkan kelas ekuivalen berupa lingkaran berpusat di (0, 0) berjari-jari r ≥ 0. Latihan: Berapa banyak kelas ekuivalen berbeda pada himpunan kuasa P({a, b, c}) dengan relasi X ~ Y ⇔ |X| = |Y|? Kunci: 4 kelas, masing-masing berpadanan dengan kardinalitas {0, 1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kardinalitas tak terhitung dari ℝ/ℚ (himpunan Vitali) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat representan (2.B) ke konstruksi himpunan hasil bagi (2.E). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ukuran kelas (misal |[0]| = 1) sebagai banyaknya kelas berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Keterdefinisian baik fungsi pada kelas ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin operasi atau fungsi yang dihitung lewat representan tidak berubah saat representan diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah suatu rumus F([a]) = h(a) terdefinisi baik (well-defined) pada himpunan kelas ekuivalen A/R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib: a R b ⇒ h(a) = h(b).</li>
    <li>Contoh fungsi gagal: memilih pembilang pecahan F([p/q]) = p.</li>
    <li>Contoh fungsi sah: tanda atau kelipatan bulat dalam modulo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F : A/R → Y terdefinisi baik bila nilai keluarannya bebas dari pilihan representan: ∀a, b ∈ A, [a] = [b] ⇒ F([a]) = F([b]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan [a] = [b] (yaitu a R b). 2. Evaluasi h(a) dan h(b). 3. Buktikan keduanya sama untuk setiap pasangan, atau cari satu pasangan setara dengan keluaran berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan kelas pecahan ℚ, aturan F([p/q]) = p + q gagal karena [1/2] = [2/4] tetapi 1+2 = 3 ≠ 2+4 = 6. Latihan: Periksa apakah G([x]_6) = x mod 3 terdefinisi baik pada ℤ_6. Kunci: Sah; jika [a]_6 = [b]_6 maka 6 | (a−b), otomatis 3 | (a−b), sehingga a mod 3 = b mod 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema isomorfisma pertama pada aljabar abstrak (cakupan cabang Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat representan (2.B) dan menyiapkan aritmetika modulo (Bab 6–7). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji rumus hanya dengan satu representan kanonik sehingga gagal mendeteksi ambiguitas saat representan lain dipakai.</p>
  </details>

  <details>
  <summary><h3>E. Himpunan hasil bagi (quotient set) A/R dan proyeksi kanonik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan himpunan dari semua kelas ekuivalen beserta pemetaan alami π : A → A/R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan himpunan hasil bagi A/R secara tepat (elemennya berupa himpunan!) dan menentukan nilai proyeksi kanonik π(a) = [a]_R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A/R = {[a]_R : a ∈ A} adalah himpunan bagian dari himpunan kuasa P(A).</li>
    <li>Pemetaan proyeksi kanonik π : A → A/R dengan π(a) = [a]_R selalu bersifat surjektif.</li>
    <li>Penggunaan A/R untuk membangun ℤ_m dan bilangan rasional ℚ dari pasangan (p, q).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan hasil bagi (quotient set) A/R adalah kumpulan semua kelas ekuivalen berbeda yang dihasilkan R pada A. Peta π : A → A/R dengan π(a) = [a]_R disebut proyeksi kanonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua kelas berbeda tanpa pengulangan. 2. Bungkus seluruh kelas tersebut dalam satu kurung kurawal luar: A/R = {C_1, C_2, …}. 3. Pastikan ∀a ∈ A, π(a) ∈ A/R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A = {1,2,3,4} dan paritas R membagi menjadi {1,3} dan {2,4}, maka A/R = {{1,3}, {2,4}} dan |A/R| = 2. Latihan: Jika A/R hanya berisi satu elemen tunggal, relasi ekuivalen R manakah yang pasti membentuknya? Kunci: Relasi universal U_A = A × A, sehingga [a] = A untuk setiap a ∈ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang topologi hasil bagi (quotient topology) yang merupakan cakupan bidang Topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mempersiapkan pembuktian partisi di Bab 3–4. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis A/R = {1, 2} alih-alih A/R = {{1, 3}, {2, 4}} (tertukar antara elemen A dengan kelasnya).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Saling Lepas dan Liputan Kelas Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dikotomi tegas bahwa dua kelas ekuivalen selalu identik atau saling lepas sempurna tanpa irisan parsial.</p>

  <details>
  <summary><h3>A. Dikotomi fundamental: [a]_R = [b]_R atau [a]_R ∩ [b]_R = ∅</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat kunci yang melarang dua kelas ekuivalen tumpang tindih sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara formal bahwa bila [a]_R ∩ [b]_R ≠ ∅ maka pasti [a]_R = [b]_R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pembuktian kasus: anggap irisan tak kosong, lalu ambil saksi c ∈ [a]_R ∩ [b]_R.</li>
    <li>Penurunan a R c dan b R c, lalu simetris dan transitif menghasilkan a R b.</li>
    <li>Pemanggilan lema Subbab 2.B untuk menyimpulkan [a]_R = [b]_R.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan X dan Y saling lepas (disjoint) bila X ∩ Y = ∅. Koleksi kelas disebut saling lepas berpasangan bila ∀i ≠ j, C_i ∩ C_j = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Andaikan [a]_R ∩ [b]_R ≠ ∅. 2. Pilih c ∈ [a]_R ∩ [b]_R. 3. Maka a R c dan b R c. 4. Dengan simetris diperoleh c R b, dan transitif memberi a R b. 5. Oleh lema 2.B, [a]_R = [b]_R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi x R y ⇔ |x − y| ≤ 1 pada ℝ bukan ekuivalen; terlihat himpunan tetangganya [0]=[−1,1] dan [1]=[0,2] beririsan di [0,1] namun tidak sama! Latihan: Jika suatu relasi ekuivalen memiliki [3] = {1, 3, 5} dan 5 ∈ [b], apa isi pasti dari [b]? Kunci: Karena 5 ∈ [3] ∩ [b], irisan tak kosong memaksa [b] = [3] = {1, 3, 5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas relasi toleransi (refleksif dan simetris saja) yang memang mengizinkan irisan parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan lema representan (2.B) untuk menyusun teorema partisi Bab 4. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa jika [a] ∩ [b] ≠ ∅ maka a = b (seharusnya [a] = [b], bukan elemen a = b).</p>
  </details>

  <details>
  <summary><h3>B. Sifat liputan penuh gabungan seluruh kelas ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tidak ada satu pun elemen domain A yang tercecer di luar gabungan kelas-kelasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan himpunan ⋃_{a ∈ A} [a]_R = A menggunakan sifat refleksif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inklusi ⋃_{a∈A} [a]_R ⊆ A karena setiap [a]_R adalah subhimpunan A.</li>
    <li>Inklusi A ⊆ ⋃_{a∈A} [a]_R karena setiap x ∈ A berada di dalam kelasnya sendiri [x]_R.</li>
    <li>Penggunaan satu kelas per blok dalam gabungan tanpa mengulang kelas identik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi subhimpunan {C_i} melapisi (covers) himpunan A apabila ⋃_i C_i = A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang x ∈ A. 2. Karena R refleksif, x R x sehingga x ∈ [x]_R. 3. Maka x ∈ ⋃_{a∈A} [a]_R. 4. Sebaliknya, setiap anggota [a]_R adalah anggota A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ dengan modulo 3, [0] ∪ [1] ∪ [2] = ℤ; tidak ada bilangan bulat yang tak memiliki sisa 0, 1, atau 2. Latihan: Mengapa relasi tak refleksif R = {(1,1)} pada A = {1, 2} gagal melapisi A? Kunci: Elemen 2 tidak memiliki pasangan (2, 2) sehingga 2 ∉ [2]_R dan ⋃ [a]_R = {1} ≠ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau liputan penuh pada domain A itu sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat saling lepas (3.A) untuk melengkapi syarat partisi (Bab 4). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka liputan terjamin oleh simetris dan transitif saja (elemen terisolasi tanpa loop gagal masuk kelas mana pun).</p>
  </details>

  <details>
  <summary><h3>C. Ketiadaan kelas kosong pada koleksi kelas ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap elemen A/R benar-benar mengandung minimal satu anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ∀a ∈ A, [a]_R ≠ ∅ dan menjelaskan peranan syarat non-kosong pada definisi partisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti satu baris: a ∈ [a]_R ⇒ |[a]_R| ≥ 1.</li>
    <li>Implikasi bagi perhitungan kardinalitas: bila tiap kelas berukuran sama k, maka |A| = k · |A/R|.</li>
    <li>Pencegahan elemen hampa ∅ masuk ke dalam partisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Subhimpunan C ⊆ A tak kosong apabila ∃x ∈ A sehingga x ∈ C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang kelas C ∈ A/R. 2. Menurut definisi A/R, ∃a ∈ A sehingga C = [a]_R. 3. Karena refleksif, a ∈ [a]_R = C, jadi C ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 24 siswa dibagi ke kelas ekuivalen beranggotakan tepat 4 orang per kelompok, pasti terdapat tepat 24/4 = 6 kelompok tak kosong. Latihan: Berapa banyak elemen di dalam A jika |A/R| = 5 dan kelima kelas berukuran berturut-turut 2, 3, 4, 1, 5? Kunci: Karena saling lepas dan melapisi A, |A| = 2+3+4+1+5 = 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus |A| = k·|A/R| hanya berlaku ketika seluruh kelas seragam berukuran k (seperti koset grup berhingga).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung liputan (3.B) menuju prinsip penghitungan partisi (3.D). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan himpunan kosong ∅ ke dalam daftar A/R sehingga menghitung jumlah kelas kelebihan satu.</p>
  </details>

  <details>
  <summary><h3>D. Aturan penjumlahan kardinalitas di atas kelas ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat saling lepas untuk menghitung ukuran himpunan berhingga secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung |A| dari daftar ukuran kelas berbeda atau menentukan ukuran tiap kelas jika diketahui aturan simetrisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus penjumlahan: |A| = ∑_{C ∈ A/R} |C|.</li>
    <li>Contoh klasifikasi pasangan terurut dan bilangan Stirling jenis kedua S(n, k) sebagai wawasan.</li>
    <li>Hubungan dengan pembagian himpunan berhingga seragam (rule of quotient).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk relasi ekuivalen R pada himpunan berhingga A, berlaku prinsip penjumlahan disjoin |A| = ∑_{C ∈ A/R} |C|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan himpunan A berhingga dan seluruh kelas di A/R saling lepas. 2. Hitung ukuran tiap kelas |C_i|. 3. Jumlahkan seluruh |C_i| untuk mendapatkan |A|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan bilangan bulat {1, 2, …, 100}, relasi kongruensi mod 4 membagi menjadi 4 kelas yang masing-masing tepat berisi 25 bilangan (4 × 25 = 100). Latihan: Pada himpunan permutasi 4 huruf {a,b,c,d} (total 24 permutasi), jika dua permutasi ekuivalen bila memiliki huruf pertama sama, berapa jumlah kelas dan ukuran tiap kelas? Kunci: 4 kelas berbeda (berawal a, b, c, atau d), masing-masing berukuran 24/4 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan Stirling dan bilangan Bell penuh dibahas mendalam di cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat tak kosong (3.C) dengan aplikasi penghitungan di Bab 16–18. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan ukuran kelas ganda dari dua representan berbeda (misal menjumlahkan |[1]| dan |[3]| ketika 1 ~ 3).</p>
  </details>

  <details>
  <summary><h3>E. Visualisasi graf berarah relasi ekuivalen sebagai gabungan klik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat kelas saling lepas dengan komponen terhubung graf tanpa mengulang detail representasi matriks Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali bahwa diagram panah suatu relasi ekuivalen selalu terpecah menjadi komponen-komponen lengkap (klik ber-loop) yang saling terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelas berukuran k membentuk subgraf lengkap K_k dengan k self-loop.</li>
    <li>Tidak ada satu pun anak panah yang menyeberang antar-komponen berbeda.</li>
    <li>Jumlah komponen terhubung graf sama persis dengan indeks |A/R|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen klik lengkap ber-loop pada subhimpunan C ⊆ A memuat tepat |C|² pasangan berarah: (x, y) ∈ R untuk seluruh x, y ∈ C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah pasangan dalam satu kelas berukuran k: tepat k². 2. Total pasangan dalam relasi ekuivalen |R| = ∑_{i=1}^{m} |C_i|².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A berukuran 5 terpecah menjadi dua kelas berukuran 2 dan 3, maka |R| = 2² + 3² = 4 + 9 = 13 pasangan berurutan. Latihan: Mungkinkah sebuah relasi ekuivalen pada himpunan 4 elemen mempunyai tepat 7 pasangan? Kunci: Periksa semua partisi angka 4: 4→16, 3+1→10, 2+2→8, 2+1+1→6, 1+1+1+1→4. Tidak ada yang bernilai 7; jadi mustahil!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada penghitungan pasangan kelas; konversi matriks biner 0-1 penuh tetap menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menjembatani Buku 27 ke Teorema Partisi Bab 4. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah pasangan di kelas berukuran k sebagai k(k−1)/2 (lupa sifat arah bolak-balik dan self-loop).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Teorema Fundamental: Relasi Ekuivalen Membentuk Partisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tiga hasil Bab 3 menjadi arah pertama Teorema Fundamental Relasi Ekuivalen serta merinci konversinya pada berbagai himpunan.</p>

  <details>
  <summary><h3>A. Ulasan singkat tiga syarat partisi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan terminologi partisi dengan Buku 25 tanpa mengulang seluruh operasi teori himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan kembali tiga syarat koleksi blok P ⊆ P(A) agar sah disebut partisi dari himpunan A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1 (tak kosong): ∀B ∈ P, B ≠ ∅.</li>
    <li>Syarat 2 (saling lepas): ∀B_1, B_2 ∈ P, B_1 ≠ B_2 ⇒ B_1 ∩ B_2 = ∅.</li>
    <li>Syarat 3 (melapisi): ⋃_{B ∈ P} B = A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi (partition) himpunan A adalah koleksi P dari subhimpunan tak kosong A yang saling lepas berpasangan dan gabungannya sama dengan A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tidak ada ∅ di dalam P. 2. Cek irisan setiap dua blok berbeda bernilai ∅. 3. Cek gabungan seluruh blok tepat sama dengan A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = {{1, 3}, {2}, {4, 5}} adalah partisi sah dari {1, 2, 3, 4, 5}. Sebaliknya, Q = {{1, 2}, {2, 3}, {4, 5}} gagal karena {1, 2} ∩ {2, 3} = {2} ≠ ∅. Latihan: Periksa apakah koleksi interval {[n, n+1) : n ∈ ℤ} merupakan partisi dari ℝ. Kunci: Ya; tiap interval tak kosong, saling lepas (ujung kiri tertutup dan kanan terbuka), dan gabungannya mencakup seluruh ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan murni sifat partisi himpunan tanpa relasi sudah dituntaskan di Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 25 ke pembuktian utama Subbab 4.B. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan interval tertutup [n, n+1] sebagai partisi ℝ tanpa menyadari titik bulat n termuat di dua blok sekaligus.</p>
  </details>

  <details>
  <summary><h3>B. Bukti formal bahwa himpunan hasil bagi A/R adalah partisi A</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan bukti tiga lema Bab 3 dalam satu teorema terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pembuktian lengkap bahwa untuk setiap relasi ekuivalen R pada himpunan A tak kosong, A/R memenuhi ketiga syarat partisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sub-bukti 1: setiap elemen [a]_R ∈ A/R tak kosong.</li>
    <li>Sub-bukti 2: bila [a]_R ≠ [b]_R maka [a]_R ∩ [b]_R = ∅ (kontraposisi dari 3.A).</li>
    <li>Sub-bukti 3: ⋃_{C ∈ A/R} C = A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema (R ⇒ Partisi): Jika R adalah relasi ekuivalen pada A, maka koleksi A/R = {[a]_R : a ∈ A} membentuk sebuah partisi pada A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 'Misalkan C ∈ A/R, maka ∃a ∈ A dengan C=[a]_R; oleh refleksif a∈C ⇒ C≠∅'. 2. Tulis 'Ambil [a]_R, [b]_R ∈ A/R dengan [a]_R ≠ [b]_R; andaikan beririsan di c, maka a R c ∧ b R c ⇒ a R b ⇒ [a]_R=[b]_R, kontradiksi'. 3. Tulis bukti kedua inklusi gabungan sama dengan A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ, relasi a ~ b ⇔ a² ≡ b² (mod 5) menghasilkan 3 blok partisi: sisa kuadrat 0 ({5k}), sisa 1 ({5k±1}), dan sisa 4 ({5k±2}). Latihan: Tunjukkan bahwa ketiga blok tersebut memenuhi semua syarat partisi pada ℤ. Kunci: Tak ada yang kosong (0, 1, 2 mewakili masing-masing); saling lepas karena nilai a² mod 5 tunggal; melapisi semua ℤ sebab setiap a memiliki a² mod 5 ∈ {0, 1, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Arah sebaliknya (dari partisi ke relasi ekuivalen) disajikan terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3 menjadi teorema sentral pertama buku ini. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebut penggunaan bentuk kontraposisi saat menghubungkan pernyataan '[a] ∩ [b] ≠ ∅ ⇒ [a] = [b]' ke syarat saling lepas.</p>
  </details>

  <details>
  <summary><h3>C. Contoh ekstraksi partisi dari relasi pada pasangan bilangan dan matriks</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menurunkan partisi secara eksplisit dari rumus relasi yang sedikit lebih kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh blok partisi dari suatu relasi ekuivalen pada ℤ × ℤ dan pada himpunan matriks 2×2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi selisih koordinat (a, b) ~ (c, d) ⇔ a − b = c − d pada ℤ².</li>
    <li>Relasi kesamaan jumlah baris atau determinan pada matriks.</li>
    <li>Penamaan setiap blok partisi memakai parameter indeks tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok berparameter C_k = {(a, b) ∈ ℤ² : a − b = k} memetakan setiap bilangan bulat k ∈ ℤ ke satu garis titik kisi sejajar diagonal utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi ekspresi invarian I(x) yang sama di kedua ruas relasi. 2. Tentukan himpunan jelajah nilai k = I(x). 3. Tulis tiap blok sebagai C_k = {x ∈ A : I(x) = k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada A = {1,2,3}×{1,2,3}, relasi (a,b) ~ (c,d) ⇔ a+b = c+d menghasilkan 5 blok: C_2={(1,1)}, C_3={(1,2),(2,1)}, C_4={(1,3),(2,2),(3,1)}, C_5={(2,3),(3,2)}, C_6={(3,3)}. Latihan: Hitung jumlah blok partisi jika domain diperluas menjadi {1,2,3,4}×{1,2,3,4} dengan aturan a+b = c+d. Kunci: Nilai minimum 1+1=2 dan maksimum 4+4=8, sehingga terdapat 8−2+1 = 7 blok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi formal bilangan bulat ℤ dari ℕ × ℕ (dicatat sekilas pada Subbab 4.F).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teorema 4.B pada produk Cartesius; terkait dengan kernel fungsi (1.D). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan jumlah pasangan di blok C_4 pada {1,2,3}² sehingga tidak berjumlah total 9.</p>
  </details>

  <details>
  <summary><h3>D. Penghalusan (refinement) partisi dan kaitannya dengan inklusi relasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua relasi ekuivalen R_1 dan R_2 pada himpunan A yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa R_1 ⊆ R_2 jika dan hanya jika setiap blok partisi A/R_1 termuat di dalam tepat satu blok partisi A/R_2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi penghalusan: P_1 menghaluskan P_2 (P_1 ≼ P_2) bila ∀B ∈ P_1, ∃C ∈ P_2 sehingga B ⊆ C.</li>
    <li>Contoh konkret: kongruensi mod 6 menghaluskan kongruensi mod 3 (dan mod 2).</li>
    <li>Tafsir penggabungan blok saat melonggarkan relasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi ekuivalen R_1 disebut lebih halus (finer) dari R_2 apabila R_1 ⊆ R_2, yakni ∀a, b ∈ A, (a R_1 b ⇒ a R_2 b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. (⇒) Ambil [a]_{R_1} ∈ A/R_1 dan sembarang x ∈ [a]_{R_1}; maka a R_1 x ⇒ a R_2 x ⇒ x ∈ [a]_{R_2}, jadi [a]_{R_1} ⊆ [a]_{R_2}. 2. (⇐) Bila a R_1 b, keduanya di satu blok B ∈ A/R_1 yang termuat di satu blok C ∈ A/R_2, jadi a R_2 b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partisi mod 4 pada {0..7} yaitu {{0,4},{1,5},{2,6},{3,7}} menghaluskan partisi mod 2 yaitu {{0,2,4,6},{1,3,5,7}}. Latihan: Apakah partisi mod 6 menghaluskan partisi mod 4 pada ℤ? Kunci: Tidak; blok [0]_6 = {0, 6, 12, …} memuat 0 (sisa 0 mod 4) dan 6 (sisa 2 mod 4), sehingga tidak termuat dalam satu blok mod 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur kisi lengkap (lattice) seluruh partisi himpunan Π_n secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung partisi (4.B) ke gagasan urutan parsial himpunan partisi di Bab 8. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'lebih halus' berarti memiliki lebih sedikit blok (justru kebalikannya: makin halus makin banyak blok kecil).</p>
  </details>

  <details>
  <summary><h3>E. Irisan dua relasi ekuivalen sebagai relasi ekuivalen baru</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah operasi himpunan (irisan lawan gabungan) melestarikan sifat ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa irisan R_1 ∩ R_2 selalu relasi ekuivalen, sedangkan gabungan R_1 ∪ R_2 belum tentu transitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti singkat R_1 ∩ R_2 refleksif, simetris, dan transitif.</li>
    <li>Bentuk blok partisi dari R_1 ∩ R_2 yaitu irisan tak kosong [a]_{R_1} ∩ [a]_{R_2}.</li>
    <li>Contoh tandingan gabungan R_1 ∪ R_2 yang gagal transitif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua relasi ekuivalen R_1, R_2 pada A, irisan R_1 ∩ R_2 memuat pasangan yang sekaligus memenuhi R_1 dan R_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: (a,a)∈R_1 ∧ (a,a)∈R_2 ⇒ (a,a)∈R_1∩R_2. 2. Simetris: (a,b)∈R_1∩R_2 ⇒ (b,a)∈R_1 ∧ (b,a)∈R_2. 3. Transitif: berlaku serupa di kedua relasi. 4. Blok kelas: [a]_{R_1∩R_2} = [a]_{R_1} ∩ [a]_{R_2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Irisan dari kongruensi mod 2 dan mod 3 pada ℤ tepat menghasilkan kongruensi mod 6 (sebab KPK(2,3)=6). Sebaliknya, pada gabungan (mod 2) ∪ (mod 3): 0 ~ 3 (via mod 3) dan 3 ~ 5 (via mod 2), tetapi 0 dan 5 tidak kongruen mod 2 maupun mod 3! Latihan: Apa hasil irisan kongruensi mod 4 dan kongruensi mod 6 pada ℤ? Kunci: Kongruensi mod KPK(4, 6) = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutupan transitif dari gabungan (R_1 ∪ R_2)^+ sebagai relasi ekuivalen terkecil yang memuat keduanya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung penghalusan (4.D) ke pembentukan partisi majemuk di Bab 16. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa gabungan dua relasi ekuivalen otomatis menjadi relasi ekuivalen baru.</p>
  </details>

  <details>
  <summary><h3>F. Konstruksi himpunan bilangan rasional ℚ lewat kelas ekuivalen pasangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan salah satu aplikasi terbesar himpunan hasil bagi dalam konstruksi sistem bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa relasi perkalian silang (a, b) ~ (c, d) ⇔ ad = bc pada ℤ × (ℤ \ {0}) adalah relasi ekuivalen yang menghasilkan pecahan ℚ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan syarat penyebut b ≠ 0 mutlak diperlukan agar sifat transitif tidak runtuh.</li>
    <li>Penggunaan pembatalan bilangan tak nol saat membuktikan ad = bc ∧ cf = de ⇒ af = be.</li>
    <li>Penafsiran kelas [(a, b)] sebagai pecahan a/b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada H = ℤ × (ℤ \ {0}), relasi ~ didefinisikan oleh (a, b) ~ (c, d) ⇔ ad = bc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: ab = ba. 2. Simetris: ad = bc ⇒ cb = da. 3. Transitif: misalkan ad = bc dan cf = de. Kalikan persamaan pertama dengan f: adf = bcf; substitusi cf = de memberi adf = bde. Karena d ≠ 0, bagi kedua ruas dengan d sehingga af = be.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan (1, 2), (2, 4), dan (−3, −6) seluruhnya menghuni kelas ekuivalen yang sama yaitu pecahan 1/2. Jika d = 0 diizinkan, maka (1, 2) ~ (0, 0) dan (0, 0) ~ (3, 5) padahal 5 ≠ 6! Latihan: Tentukan pasangan berpenyebut positif terkecil yang mewakili kelas [(−18, 24)]. Kunci: FPB(18, 24) = 6, sehingga (−3, 4) mewakili −3/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan sifat aksioma lapangan terurut lengkap pada ℚ dan ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan aplikasi monumental relasi ekuivalen pada fondasi matematika. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa d ≠ 0 sebelum mencoret faktor d pada langkah pembuktian transitif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Arah Sebaliknya: Partisi Memberi Relasi Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan arah konversi kedua sehingga korespondensi satu-ke-satu antara seluruh relasi ekuivalen dan seluruh partisi pada himpunan A benar-benar lengkap.</p>

  <details>
  <summary><h3>A. Mendefinisikan relasi R_P dari sebuah partisi P</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus eksplisit relasi berdasarkan kesamaan blok hunian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi pasangan terurut lengkap R_P = {(a, b) ∈ A² : ∃B ∈ P sehingga a ∈ B ∧ b ∈ B} dari sebarang partisi P.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk setara: R_P = ⋃_{B ∈ P} (B × B).</li>
    <li>Daftar seluruh pasangan untuk partisi berhingga berukuran kecil.</li>
    <li>Peran masing-masing syarat partisi dalam menjaga keabsahan R_P.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan partisi P dari himpunan A, relasi yang diinduksi P didefinisikan oleh a R_P b ⇔ terdapat blok B ∈ P sedemikian sehingga a ∈ B dan b ∈ B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap blok B ∈ P, hitung produk Cartesius B × B. 2. Gabungkan seluruh himpunan B × B menjadi R_P. 3. Periksa total pasangan |R_P| = ∑ |B|².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari partisi P = {{1, 2}, {3}} pada A = {1, 2, 3}, diperoleh R_P = {(1,1), (1,2), (2,1), (2,2), (3,3)} (total 2² + 1² = 5 pasangan). Latihan: Tulis himpunan R_P dan jumlah pasangannya untuk partisi P = {{a, b, c}, {d, e}}. Kunci: |R_P| = 3² + 2² = 13 pasangan (semua 9 pasangan pada {a,b,c}² ditambah 4 pasangan pada {d,e}²).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau relasi biner atas satu himpunan A.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti arah R ⇒ P (Bab 4) menuju bukti P ⇒ R (5.B). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pasangan silang antar blok berbeda seperti (1, 3) saat menyusun B × B.</p>
  </details>

  <details>
  <summary><h3>B. Bukti formal bahwa R_P bersifat refleksif, simetris, dan transitif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan tepat syarat partisi mana yang dipakai pada masing-masing aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan R_P adalah relasi ekuivalen dan memetakan peran liputan penuh (refleksif) serta sifat saling lepas (transitif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksif memakai liputan penuh (⋃ P = A).</li>
    <li>Simetris memakai sifat komutatif konjungsi (a ∈ B ∧ b ∈ B ⇔ b ∈ B ∧ a ∈ B).</li>
    <li>Transitif memakai sifat saling lepas (jika b ∈ B_1 ∩ B_2 maka B_1 = B_2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketergantungan aksioma: liputan penuh menjamin refleksif; saling lepas menjamin transitif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: ambil a ∈ A; karena ⋃ P = A, ∃B∈P dengan a∈B, jadi a∈B ∧ a∈B ⇒ a R_P a. 2. Simetris: jelas dari definisi. 3. Transitif: misal a,b ∈ B_1 dan b,c ∈ B_2; maka b ∈ B_1 ∩ B_2 ≠ ∅. Karena blok saling lepas, B_1 = B_2, sehingga a,c ∈ B_1 ⇒ a R_P c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Q = {{1,2}, {2,3}} melanggar sifat saling lepas, maka 1 R_Q 2 dan 2 R_Q 3 tetapi tidak ada satu blok yang memuat {1, 3}, sehingga transitif runtuh! Latihan: Syarat partisi mana yang gagal jika R_P tidak refleksif? Kunci: Syarat liputan penuh ⋃_{B∈P} B = A gagal karena ada elemen x ∈ A yang tak berada di blok mana pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meninjau generalisasi ke hipergraf atau penutup tak saling lepas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung definisi R_P (5.A) ke pembuktian bijeksi (5.C). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transitif pada R_P langsung terbukti tanpa menggunakan fakta bahwa kedua blok B_1 dan B_2 wajib sama.</p>
  </details>

  <details>
  <summary><h3>C. Bijeksi penuh antara himpunan relasi ekuivalen dan himpunan partisi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dua komposisi bolak-balik Φ(Ψ(P)) = P dan Ψ(Φ(R)) = R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan korespondensi satu-ke-satu antara Eq(A) (semua relasi ekuivalen pada A) dan Part(A) (semua partisi A).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta Φ : Eq(A) → Part(A) didefinisikan oleh Φ(R) = A/R.</li>
    <li>Peta Ψ : Part(A) → Eq(A) didefinisikan oleh Ψ(P) = R_P.</li>
    <li>Pembuktian Φ(Ψ(P)) = P dan Ψ(Φ(R)) = R.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bijeksi Eq(A) ≅ Part(A) menyatakan bahwa relasi ekuivalen dan partisi hanyalah dua sudut pandang setara dari objek matematika yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan A/R_P = P: untuk tiap a ∈ A, jika B adalah blok tunggal memuat a, maka x ∈ [a]_{R_P} ⇔ a R_P x ⇔ x ∈ B, sehingga [a]_{R_P} = B. 2. Tunjukkan R_{A/R} = R: (a, b) ∈ R_{A/R} ⇔ ∃c, a,b ∈ [c]_R ⇔ a R b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan A = {1, 2, 3}, terdapat tepat 5 partisi berbeda (bilangan Bell B_3 = 5), sehingga pasti terdapat tepat 5 relasi ekuivalen berbeda pada A. Latihan: Berapa banyak relasi ekuivalen berbeda pada himpunan A = {a, b}? Kunci: B_2 = 2, yaitu Δ_A (berpadanan {{a},{b}}) dan A × A (berpadanan {{a,b}}).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian rumus rekursif bilangan Bell B_n secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan Teorema Fundamental dari Bab 4 dan 5. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan R ⇒ P dan P ⇒ R tanpa memverifikasi bahwa proses bolak-baliknya kembali ke objek asal.</p>
  </details>

  <details>
  <summary><h3>D. Rekonstruksi blok dan perhitungan indeks pada masalah pengelompokan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan arah P ⇒ R untuk memverifikasi keabsahan rancangan tabel pengelompokan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah suatu sistem kategori (usia, divisi, atau kode wilayah) benar-benar membentuk relasi ekuivalen pada daftar data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan irisan antar-kategori (tidak ada anggota ganda).</li>
    <li>Pengecekan kelengkapan kategori (tidak ada data tanpa label).</li>
    <li>Penggunaan label 'Lainnya' untuk menutup liputan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori saling eksklusif dan kolektif menyeluruh (MECE — Mutually Exclusive, Collectively Exhaustive) merupakan istilah terapan bagi partisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua kategori P. 2. Pastikan setiap entitas jatuh ke minimal satu kategori (refleksif/liputan). 3. Pastikan tak ada entitas di dua kategori berbeda (transitif/saling lepas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kelompok usia [0–17], [18–64], [≥65] pada data penduduk adalah partisi MECE. Sebaliknya, kategori minat ('olahraga', 'musik', 'baca') bukan partisi karena satu orang bisa memilih dua minat. Latihan: Suatu sistem kode pos memetakan tiap rumah ke tepat satu kelurahan. Apakah relasi 'satu kelurahan' merupakan relasi ekuivalen? Kunci: Ya, karena kode kelurahan mendefinisikan partisi MECE (atau kernel fungsi f : Rumah → Kelurahan).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan terpadu pada pengelompokan siswa dan barang dilanjutkan secara penuh pada Bab 16–18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori formal Bab 5 dengan pemodelan praktis Bab 16–18. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap label 'pelajar' dan 'pekerja' selalu membentuk partisi tanpa memikirkan mahasiswa yang bekerja paruh waktu.</p>
  </details>

  <details>
  <summary><h3>E. Transisi dua bahasa: menerjemahkan bukti relasi menjadi bukti partisi dan sebaliknya</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 5 dengan keterampilan bilingual dalam memilih bahasa paling singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih representasi terbaik (relasi vs partisi vs fungsi) untuk membuktikan suatu klaim ekuivalen dan menerjemahkannya secara sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai bahasa fungsi (paling cepat bila ada rumus pemetaan f).</li>
    <li>Kapan memakai bahasa aksioma relasi (saat tidak ada rumus eksplisit).</li>
    <li>Kapan memakai bahasa partisi (saat blok sudah dikelompokkan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip translasi menyatakan bahwa setiap pernyataan tentang A/R dapat diterjemahkan tanpa kehilangan ketepatan ke dalam pernyataan tentang blok partisi P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah soal menyebut 'f(a) = f(b)' → pakai kernel fungsi. 2. Cek apakah soal memberi daftar blok → pakai P ⇒ R. 3. Jika hanya syarat abstrak antar dua objek → verifikasi tiga aksioma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menunjukkan 'memiliki tanggal lahir sama' adalah relasi ekuivalen pada daftar warga, paling singkat nyatakan sebagai kernel fungsi b : Warga → Kalender. Latihan: Terjemahkan klaim 'jumlah anggota blok B_1 dan B_2 sama' ke bahasa kelas ekuivalen. Kunci: Terdapat x, y ∈ A sehingga |[x]_R| = |[y]_R|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pengelompokan pada topologi atau geometri diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup paruh pertama tentang teori ekuivalen umum sebelum masuk ke studi mendalam kongruensi (Bab 6–7). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menulis bukti refleksif-simetris-transitif yang panjang untuk kasus kernel fungsi f(a)=f(b) padahal jauh lebih bersih lewat teorema kernel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Relasi Kongruensi Modulo</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji contoh relasi ekuivalen paling berpengaruh dalam teori bilangan dan kriptografi dasar: kongruensi modulo bilangan bulat positif m.</p>

  <details>
  <summary><h3>A. Definisi a ≡ b (mod m) dan bukti sebagai relasi ekuivalen pada ℤ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tiga aksioma ekuivalen untuk keterbagian selisih m | (a − b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara formal bahwa relasi kongruensi modulo m (untuk m ∈ ℤ^+) adalah relasi ekuivalen pada ℤ serta membedakannya dari operator sisa mod.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: a ≡ b (mod m) ⇔ m | (a − b) ⇔ ∃k ∈ ℤ sehingga a − b = km.</li>
    <li>Pembuktian refleksif (0 = m·0), simetris (b−a = m(−k)), transitif (a−c = m(k_1+k_2)).</li>
    <li>Perbedaan relasi biner ≡ (mod m) dengan operasi bilangan a mod m ∈ {0,…,m−1}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat positif tetap m ≥ 1, dua bilangan bulat a, b kongruen modulo m (ditulis a ≡ b (mod m)) jika dan hanya jika m membagi habis selisih a − b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis a − b = km untuk suatu k ∈ ℤ. 2. Refleksif: a−a = 0 = m·0. 3. Simetris: b−a = m(−k) dengan −k ∈ ℤ. 4. Transitif: jika a−b=mk_1 dan b−c=mk_2, maka a−c = m(k_1+k_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: −3 ≡ 17 (mod 5) karena −3 − 17 = −20 = 5(−4). Namun −3 mod 5 = 2 dan 17 mod 5 = 2. Latihan: Tentukan apakah −14 ≡ 22 (mod 9). Kunci: −14 − 22 = −36 = 9(−4); jadi benar −14 ≡ 22 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau modulus bilangan bulat positif m ∈ ℤ^+; teori aritmetika modular lanjut (CRT, Euler-Fermat) dibahas di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan penerapan langsung teorema relasi ekuivalen (Bab 1) pada ℤ. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.1 &amp; §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira −3 ≡ 17 (mod 5) salah karena −3 negatif dan 17 positif, padahal selisihnya habis dibagi 5.</p>
  </details>

  <details>
  <summary><h3>B. Ekuivalensi dengan kesamaan sisa pembagian oleh m</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi keterbagian selisih dengan Algoritma Pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan a ≡ b (mod m) jika dan hanya jika a mod m = b mod m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan a = mq_1 + r_1 dan b = mq_2 + r_2 dengan 0 ≤ r_1, r_2 &lt; m.</li>
    <li>Selisih a − b = m(q_1 − q_2) + (r_1 − r_2).</li>
    <li>Pembuktian |r_1 − r_2| &lt; m memaksa r_1 − r_2 = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa kanonik r = a mod m adalah bilangan bulat tunggal di {0, 1, …, m−1} sehingga m | (a − r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. (⇐) Jika r_1 = r_2, maka a − b = m(q_1 − q_2) sehingga m | (a − b). 2. (⇒) Jika m | (a − b), maka m | (r_1 − r_2); karena −m &lt; r_1 − r_2 &lt; m, satu-satunya kelipatan m di rentang itu adalah 0, sehingga r_1 = r_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 7, 100 = 7(14) + 2 dan −5 = 7(−1) + 2; keduanya bersisa 2 sehingga 100 ≡ −5 (mod 7). Latihan: Cari sisa kanonik dari −41 modulo 6 dan buktikan −41 ≡ 1 (mod 6). Kunci: −41 = 6(−7) + 1, jadi sisa kanonik = 1; selisih −41 − 1 = −42 = 6(−7).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan sisa pembagian selalu tak negatif di {0, …, m−1} (berbeda dari sebagian bahasa pemrograman yang memberi sisa negatif).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung definisi 6.A dengan representasi kelas kongruensi di Bab 7. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis −41 mod 6 = −5 tanpa menambahkan 6 untuk mengembalikan sisa ke rentang [0, 5].</p>
  </details>

  <details>
  <summary><h3>C. Sifat kompatibilitas penjumlahan dan perkalian pada kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kongruensi dapat dijumlahkan, dikurangkan, dan dikalikan seperti persamaan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika a ≡ b (mod m) dan c ≡ d (mod m), maka a+c ≡ b+d (mod m) dan ac ≡ bd (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti penjumlahan: (a+c) − (b+d) = (a−b) + (c−d).</li>
    <li>Bukti perkalian lewat suku antara bc: ac − bd = c(a−b) + b(c−d).</li>
    <li>Akibat perpangkatan: a^n ≡ b^n (mod m) untuk semua n ∈ ℕ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi kongruensi yang kompatibel dengan operasi + dan × disebut relasi kongruensi aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis a−b = mk_1 dan c−d = mk_2. 2. Jumlah: (a+c)−(b+d) = m(k_1+k_2). 3. Kali: ac−bd = a(c−d)+d(a−b) = m(ak_2+dk_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena 17 ≡ 2 (mod 5) dan 23 ≡ 3 (mod 5), maka 17·23 ≡ 2·3 = 6 ≡ 1 (mod 5); uji langsung 391 mod 5 = 1. Latihan: Hitung 7^4 mod 10 tanpa menghitung 2401. Kunci: 7² = 49 ≡ −1 (mod 10) ⇒ 7^4 = (7²)² ≡ (−1)² = 1 (mod 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatalan (pembagian) pada kongruensi tidak berlaku bebas; dibahas syarat koprimanya pada Subbab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar aritmetika kelas ℤ_m di Bab 7. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mereduksi pangkat a^b menjadi a^(b mod m) modulo m (pangkat mengikuti φ(m), bukan m).</p>
  </details>

  <details>
  <summary><h3>D. Batas hukum pembatalan dan syarat koprima</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan faktor bersama c boleh dicoret dari ac ≡ bc (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hukum pembatalan umum: jika ac ≡ bc (mod m), maka a ≡ b (mod m/FPB(c, m)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kegagalan pencoretan polos: 2·3 ≡ 2·0 (mod 6) tetapi 3 ≢ 0 (mod 6).</li>
    <li>Kasus khusus koprima: jika FPB(c, m) = 1, maka ac ≡ bc (mod m) ⇒ a ≡ b (mod m).</li>
    <li>Penyederhanaan modulus ke m/d.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pembatalan kongruensi (cancellation law) mereduksi modulus sesuai faktor persekutuan d = FPB(c, m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis m | c(a−b). 2. Bagi dengan d = FPB(c, m): (m/d) | (c/d)(a−b). 3. Karena FPB(c/d, m/d) = 1, oleh lema Euclid (m/d) | (a−b), jadi a ≡ b (mod m/d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 4x ≡ 12 (mod 10), FPB(4, 10) = 2, sehingga bagi kedua sisi dengan 4 dan bagi modulus dengan 2: x ≡ 3 (mod 5) (memberi dua solusi di ℤ_10: x=3 dan x=8). Latihan: Selesaikan 3x ≡ 6 (mod 9) untuk x ∈ {0, 1, …, 8}. Kunci: FPB(3,9)=3 ⇒ x ≡ 2 (mod 3), sehingga x ∈ {2, 5, 8}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invers modular lewat algoritma Euclid diperluas secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat perkalian (6.C) dengan pencegahan kesalahan Bab 13. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret 2 dari 2x ≡ 4 (mod 6) menjadi x ≡ 2 (mod 6) dan kehilangan solusi x = 5.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi kongruensi pada aritmetika jam, hari, dan digit cek dasar</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemakaian langsung partisi kelas kongruensi dalam kehidupan sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan soal penentuan hari/jam periodik serta verifikasi digit cek ISBN-10 atau UPC memakai kongruensi modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus jam (mod 12 atau mod 24) dan hari dalam pekan (mod 7).</li>
    <li>Uji keterbagian bilangan desimal oleh 9 dan 11 memakai 10 ≡ 1 (mod 9) dan 10 ≡ −1 (mod 11).</li>
    <li>Ringkasan verifikasi checksum UPC mod 10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji keterbagian berbasis kongruensi memanfaatkan sisa pangkat basis 10 terhadap modulus kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bilangan desimal sebagai ∑ d_i 10^i. 2. Ganti setiap 10^i dengan sisa mod m (1 untuk mod 9; (−1)^i untuk mod 11). 3. Periksa apakah jumlah mod m bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek apakah 52891 habis dibagi 11: selang-seling dari kanan 1 − 9 + 8 − 2 + 5 = 3 ≢ 0 (mod 11), sehingga tidak habis dibagi 11 (sisa 3). Latihan: Jika hari ini Rabu, hari apakah 100 hari lagi? Kunci: 100 mod 7 = 2; Rabu + 2 hari = Jumat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema kriptografi kunci publik RSA secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan konstruksi himpunan kelas ℤ_m pada Bab 7. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung urutan tanda (+/−) uji habis dibagi 11 dari kiri pada bilangan berdigit genap tanpa menyadari pangkat tertinggi adalah ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kelas Kongruensi dan Himpunan ℤ_m</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep himpunan hasil bagi A/R dari Bab 2 ke kongruensi modulo m untuk membangun kelas residu dan operasi aritmetika pada ℤ_m.</p>

  <details>
  <summary><h3>A. Struktur kelas kongruensi [a]_m sebagai subhimpunan tak berhingga ℤ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa tiap elemen ℤ_m sesungguhnya adalah barisan aritmetika berjarak m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan isi kelas kongruensi [r]_m = {mk + r : k ∈ ℤ} untuk sebarang modulus m ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk parametrik [a]_m = {a + km : k ∈ ℤ}.</li>
    <li>Penggunaan sistem residu lengkap {0, 1, …, m−1} sebagai daftar nama baku.</li>
    <li>Jumlah tepat m kelas kongruensi berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m ∈ ℤ^+ dan a ∈ ℤ, kelas kongruensi modulo m adalah [a]_m = {x ∈ ℤ : x ≡ a (mod m)}. Himpunan hasil bagi ditulis ℤ_m = {[0]_m, [1]_m, …, [m−1]_m}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r = a mod m ∈ {0,…,m−1}. 2. Tulis beberapa anggota negatif, nol/positif di sekitar r dengan selisih ±m. 3. Nyatakan [a]_m = {r + km : k ∈ ℤ}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 4, [3]_4 = [−1]_4 = {…, −5, −1, 3, 7, 11, …}. Latihan: Daftar 5 anggota berurutan (dua negatif, tiga positif) dari [−2]_5. Kunci: −7, −2, 3, 8, 13 (representan kanonik [3]_5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ℤ_m sebagai himpunan kelas; aksioma gelanggang/lapangan formal dibahas di cabang Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 6 dan konsep A/R (2.E). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap [3]_4 hanya terdiri atas angka 3 saja, bukan seluruh barisan {4k + 3 : k ∈ ℤ}.</p>
  </details>

  <details>
  <summary><h3>B. Sistem residu lengkap dan sistem residu minimal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ragam pilihan representan berbeda untuk mewakili seluruh m kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sistem residu lengkap terkecil tak negatif {0,…,m−1} dari sistem residu mutlak terkecil serta memeriksa apakah suatu daftar m angka membentuk sistem residu lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sistem residu lengkap: tepat satu wakil dari setiap kelas di ℤ_m.</li>
    <li>Sistem residu mutlak terkecil (contoh mod 5: {−2, −1, 0, 1, 2}).</li>
    <li>Uji cepat: dua elemen berbeda dalam daftar tak boleh berselisih kelipatan m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S ⊆ ℤ berukuran m adalah sistem residu lengkap (complete residue system) modulo m bila elemen-elemennya berpasangan tidak kongruen modulo m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan |S| = m. 2. Hitung s mod m untuk setiap s ∈ S. 3. Pastikan himpunan sisa yang diperoleh tepat sama dengan {0, 1, …, m−1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan {−4, 2, 13, 15, 24} adalah sistem residu lengkap mod 5 karena sisanya {1, 2, 3, 0, 4} lengkap tanpa ulang; sebaliknya {−4, 2, 13, 18, 24} gagal karena 13 dan 18 sama-sama bersisa 3. Latihan: Apakah {0, 3, 6, 9, 12} sistem residu lengkap mod 5? Kunci: Sisanya {0, 3, 1, 4, 2}, semua berbeda; jadi ya (karena FPB(3,5)=1).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem residu tereduksi (hanya kelas koprima dengan m) dibahas pada cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat representan (2.B) ke klasifikasi ℤ_m (7.A). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan 5 angka berurutan yang mengandung dua angka sama mod 5 tetap sah mewakili ℤ_5.</p>
  </details>

  <details>
  <summary><h3>C. Operasi penjumlahan dan perkalian kelas pada ℤ_m</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keterdefinisian baik dua operasi biner di ℤ_m memakai kompatibilitas Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel Cayley penjumlahan dan perkalian pada ℤ_4 atau ℤ_6 serta membuktikan operasinya bebas dari pilihan representan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi [a]_m + [b]_m = [a + b]_m dan [a]_m · [b]_m = [a · b]_m.</li>
    <li>Pembuktian well-definedness memakai Subbab 6.C.</li>
    <li>Kemunculan pembagi nol pada modulus komposit (misal [2]_6 · [3]_6 = [0]_6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen tak nol [a]_m ∈ ℤ_m disebut pembagi nol (zero divisor) bila ada [b]_m ≠ [0]_m sehingga [a]_m · [b]_m = [0]_m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap pasangan (i, j) ∈ {0,…,m−1}², hitung (i + j) mod m untuk tabel jumlah. 2. Hitung (i · j) mod m untuk tabel kali. 3. Tandai baris/kolom yang menghasilkan [0]_m dari elemen tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ_6, [2]_6 · [3]_6 = [6]_6 = [0]_6 meskipun baik [2]_6 maupun [3]_6 tidak sama dengan [0]_6. Sebaliknya, pada ℤ_5 tak ada pembagi nol. Latihan: Tentukan seluruh pasangan pembagi nol pada ℤ_8. Kunci: [2]·[4]=[0], [4]·[4]=[0], [6]·[4]=[0] (elemen pembagi nol: {[2], [4], [6]}).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan struktur gelanggang ℤ_m dan ideal diserahkan ke cabang Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat kompatibilitas (6.C) dan fungsi well-defined (2.D). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan ab = 0 ⇒ a = 0 atau b = 0 pada ℤ_m ketika m bilangan komposit.</p>
  </details>

  <details>
  <summary><h3>D. Pencarian invers aditif dan invers perkalian di ℤ_m</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi elemen mana saja di ℤ_m yang memiliki kebalikan terhadap penjumlahan dan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan invers aditif bagi tiap kelas [a]_m dan menguji eksistensi invers perkalian lewat syarat FPB(a, m) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap [a]_m selalu punya invers aditif tunggal [m − a]_m.</li>
    <li>Invers perkalian [a]_m^{-1} ada jika dan hanya jika FPB(a, m) = 1.</li>
    <li>Daftar unit (elemen berinvers kali) untuk m kecil (m = 5, 6, 8, 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas [x]_m adalah invers perkalian dari [a]_m pada ℤ_m bila [a]_m · [x]_m = [1]_m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = FPB(a, m). 2. Jika d &gt; 1, invers kali tidak ada. 3. Jika d = 1, cari x ∈ {1,…,m−1} sehingga ax ≡ 1 (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℤ_7, invers kali dari [3]_7 adalah [5]_7 karena 3·5 = 15 ≡ 1 (mod 7). Di ℤ_6, hanya [1]_6 dan [5]_6 yang punya invers kali. Latihan: Cari invers aditif dan invers perkalian (jika ada) dari [4]_9 di ℤ_9. Kunci: Invers aditif = [5]_9 (4+5=9≡0); karena FPB(4,9)=1, invers kali ada yaitu [7]_9 (4·7=28≡1 mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Euclid diperluas untuk modulus besar dipelajari pada cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti tabel operasi (7.C) dan hukum pembatalan (6.D). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung [a]_m^{-1} sebagai pecahan 1/a di bilangan real alih-alih mencari kelas bulat di ℤ_m.</p>
  </details>

  <details>
  <summary><h3>E. Transisi konseptual dari kesetaraan (ekuivalen) menuju perbandingan (urutan)</h3></summary>
  <p><strong>Catatan:</strong> Jembatan utama yang membelah paruh pertama buku (ekuivalen) menuju paruh kedua buku (urutan parsial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tabel aksioma relasi ekuivalen dan relasi urutan parsial serta mengenali pergeseran tepat satu aksioma: simetris menjadi antisimetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma bersama: refleksif dan transitif (membentuk preorder).</li>
    <li>Aksioma pembeda: simetris (mengelompokkan) vs antisimetris (mengurutkan tanpa siklus).</li>
    <li>Contoh dua relasi kembar: a ~ b (|a|=|b|) vs a ≤ b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Preorder (quasi-order) adalah relasi yang hanya menuntut refleksif dan transitif. Menambah simetris menghasilkan ekuivalen; menambah antisimetris menghasilkan urutan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek refleksif dan transitif. 2. Bila (a, b) ∈ R dan (b, a) ∈ R selalu memberi a = b ⇒ urutan parsial. 3. Bila (a, b) ∈ R selalu memberi (b, a) ∈ R ⇒ ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi identitas Δ_A adalah satu-satunya relasi yang sekaligus merupakan relasi ekuivalen DAN urutan parsial pada A! Latihan: Tunjukkan mengapa relasi keterbagian a | b pada ℤ bukan urutan parsial, tetapi menjadi urutan parsial pada ℤ^+. Kunci: Di ℤ, 2 | (−2) dan (−2) | 2 padahal 2 ≠ −2 (gagal antisimetris); di ℤ^+, semua bilangan positif sehingga saling membagi memaksa a = b.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam antisimetris dan diagram urutan dikerjakan mulai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian ekuivalen Bab 1–7 dan membuka kajian urutan Bab 8–12. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'tidak simetris' otomatis berarti 'antisimetris' (satu relasi bisa sekaligus gagal keduanya).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Urutan Parsial dan Himpunan Terurut Parsial (Poset)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi formal urutan parsial (refleksif, antisimetris, transitif) serta contoh-contoh kanoniknya pada bilangan, himpunan kuasa, keterbagian, dan string.</p>

  <details>
  <summary><h3>A. Tiga aksioma urutan parsial: refleksif, antisimetris, dan transitif</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan notasi baku (S, ≼) beserta bentuk ketat (≺) tanpa self-loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan suatu relasi merupakan urutan parsial (atau urutan parsial ketat) berdasarkan verifikasi tiga aksioma formalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksif: ∀a ∈ S, a ≼ a.</li>
    <li>Antisimetris: ∀a, b ∈ S, (a ≼ b ∧ b ≼ a) → a = b.</li>
    <li>Transitif: ∀a, b, c ∈ S, (a ≼ b ∧ b ≼ c) → a ≼ c.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S bersama relasi urutan parsial ≼ disebut poset (partially ordered set), ditulis (S, ≼). Pasangan a, b ∈ S disebut dapat dibandingkan (comparable) jika a ≼ b atau b ≼ a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji a ≼ a untuk semua a ∈ S. 2. Asumsikan a ≼ b dan b ≼ a, lalu buktikan a = b. 3. Asumsikan a ≼ b dan b ≼ c, lalu buktikan a ≼ c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ^+, (ℤ^+, |) adalah poset sebab a | a, jika a | b ∧ b | a (a,b&gt;0) maka a = b, dan jika a | b ∧ b | c maka a | c. Latihan: Periksa apakah urutan 'lebih besar' (&gt;) pada ℝ merupakan urutan parsial. Kunci: Bukan urutan parsial tak-ketat karena gagal refleksif (a &gt; a salah); ia adalah urutan parsial ketat (strict partial order: irrefleksif, asimetris, transitif).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan parsial lemah (weak order) dalam teori keputusan ekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung transisi (7.E) dan sifat dasar relasi Buku 26. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira dua elemen a ≠ b dalam poset selalu harus dapat dibandingkan (padahal 2 dan 3 dalam (ℤ^+, |) tak dapat dibandingkan).</p>
  </details>

  <details>
  <summary><h3>B. Poset kanonik: urutan biasa ≤, keterbagian |, dan inklusi himpunan ⊆</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga keluarga poset terpenting yang terus dipakai hingga Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sifat keterbandingan dan contoh pasangan tak-sebanding pada (ℝ, ≤), (D_n, |), dan (P(X), ⊆).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Poset linear (ℝ, ≤): setiap dua elemen selalu dapat dibandingkan.</li>
    <li>Poset pembagi (D_n, |) berisi semua pembagi positif dari n.</li>
    <li>Poset inklusi (P(X), ⊆) dengan banyak pasangan saling lepas tak-sebanding.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ∈ ℤ^+, D_n = {d ∈ ℤ^+ : d | n}. Dua elemen a, b disebut tak dapat dibandingkan (incomparable, ditulis a ∥ b) bila a ⋠ b dan b ⋠ a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk D_n, faktorkan n menjadi prima lalu daftar seluruh pembagi positifnya. 2. Untuk P(X), daftar ke-2^|X| subhimpunan. 3. Uji keberadaan pasangan a ∥ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (D_12, |) = {1, 2, 3, 4, 6, 12}, pasangan 4 dan 6 tak dapat dibandingkan (4 ∤ 6 dan 6 ∤ 4). Pada (P({a,b}), ⊆), {a} dan {b} tak dapat dibandingkan. Latihan: Tentukan berapa banyak elemen dalam D_30 dan sebutkan satu pasangan tak-sebanding. Kunci: 30 = 2·3·5 ⇒ |D_30| = (1+1)³ = 8 elemen; pasangan tak-sebanding contohnya (6, 10) atau (2, 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Möbius pada poset lokal berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan katalog contoh untuk menggambar diagram Hasse Bab 9. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan elemen 0 atau negatif ke dalam D_n padahal pembagi D_n dibatasi positif.</p>
  </details>

  <details>
  <summary><h3>C. Urutan produk dan urutan leksikografis pada pasangan terurut</h3></summary>
  <p><strong>Catatan:</strong> Membangun poset baru di atas produk Cartesius A × B dari dua poset (A, ≼_1) dan (B, ≼_2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua pasangan terurut menggunakan urutan produk (koordinat-demi-koordinat) maupun urutan leksikografis (urutan kamus).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan produk: (a_1, b_1) ≼_prod (a_2, b_2) ⇔ (a_1 ≼_1 a_2 ∧ b_1 ≼_2 b_2).</li>
    <li>Urutan leksikografis: (a_1, b_1) ≺_lex (a_2, b_2) ⇔ a_1 ≺_1 a_2 ∨ (a_1 = a_2 ∧ b_1 ≺_2 b_2).</li>
    <li>Aplikasi urutan leksikografis pada pengurutan kata dalam kamus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada A × B, urutan leksikografis memprioritaskan koordinat pertama lalu memakai koordinat kedua hanya saat koordinat pertama sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan koordinat pertama a_1 vs a_2. 2. Pada urutan produk, kedua koordinat wajib ≤ agar terbandingkan. 3. Pada urutan leksikografis, bila a_1 &lt; a_2 langsung selesai tanpa melihat b_1, b_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan (2, 9) dan (3, 1) pada ℤ × ℤ: pada urutan produk keduanya tak dapat dibandingkan (2&lt;3 tetapi 9&gt;1); pada urutan leksikografis berlaku (2, 9) ≺_lex (3, 1) karena 2 &lt; 3. Latihan: Urutkan string {'ab', 'aba', 'b', 'aa', 'a'} secara leksikografis. Kunci: 'a' ≺ 'aa' ≺ 'ab' ≺ 'aba' ≺ 'b'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan leksikografis terpanjang (shortlex) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung produk Cartesius Buku 24 dan contoh urutan string. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan urutan produk dengan urutan leksikografis sehingga menyangka (2, 9) ≤ (3, 1) pada urutan koordinat.</p>
  </details>

  <details>
  <summary><h3>D. Urutan parsial ganda (dual poset) dan prinsip dualitas</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan simetri pembalikan panah pada setiap poset (S, ≼).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi dual poset (S, ≽) dan menerapkan prinsip dualitas untuk menurunkan sifat simetris tanpa pembuktian ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi relasi invers: a ≽ b ⇔ b ≼ a.</li>
    <li>Bukti (S, ≽) selalu memenuhi refleksif, antisimetris, dan transitif.</li>
    <li>Pasangan konsep dual: minimal ↔ maksimal, terkecil ↔ terbesar, batas atas ↔ batas bawah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual dari poset P = (S, ≼) adalah poset P^d = (S, ≽) yang membalik seluruh relasi urutan pada S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Balik setiap tanda ≼ menjadi ≽ pada definisi. 2. Gunakan fakta bahwa setiap teorema universal atas semua poset otomatis berlaku pula untuk P^d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dual dari (P(X), ⊆) adalah (P(X), ⊇), di mana ∅ berganti peran dari elemen terkecil menjadi elemen terbesar. Latihan: Apa dual dari pernyataan 'setiap poset berhingga tak kosong memiliki elemen minimal'? Kunci: 'Setiap poset berhingga tak kosong memiliki elemen maksimal'.</p>
  <h4>Batas Cakupan</h4>
  <p>Dualitas urutan tidak sama dengan negasi relasi (komplemen ⋠ bukan urutan parsial karena gagal refleksif).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan pembuktian pasangan konsep di Bab 10 dan Bab 11. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komplemen relasi (a ⋠ b) adalah dual dari (a ≼ b).</p>
  </details>

  <details>
  <summary><h3>E. Subposet dan urutan parsial induksi pada himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membatasi suatu urutan parsial besar ke himpunan bagian T ⊆ S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi subposet terinduksi (T, ≼|_T) dan memeriksa apakah sifat tertentu (seperti keterbandingan penuh) ikut terwarisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan relasi: ≼|_T = ≼ ∩ (T × T).</li>
    <li>Sifat terwarisi (hereditary): refleksif, antisimetris, dan transitif selalu tetap berlaku di T.</li>
    <li>Sifat tak selalu terwarisi: elemen terkecil/terbesar atau struktur kisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (S, ≼) poset dan T ⊆ S, maka (T, ≼|_T) disebut subposet terinduksi dari S oleh T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan hanya pasangan (a, b) ∈ ≼ dengan kedua komponen a, b ∈ T. 2. Ingat bahwa hubungan tak langsung melalui elemen di luar T tetap dipertahankan!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam (D_12, |), subposet T = {2, 3, 6, 12} tetap memiliki hubungan 2 | 12 dan 3 | 12 meskipun 4 tidak masuk T. Sebaliknya, subposet {2, 3, 4, 6} kehilangan elemen terbesar 12. Latihan: Ambil subposet {2, 3, 5, 7} dari (D_210, |). Bagaimana struktur urutannya? Kunci: Keempatnya bilangan prima berbeda sehingga tak ada dua elemen yang saling membagi (rantai-anti/antichain).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas embedding orde atau isomorfisma poset penuh secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mempersiapkan penggambaran subposet pada Bab 9–11. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutus hubungan a ≼ c pada subposet T hanya karena elemen perantara b tidak berada di dalam T.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Diagram Hasse dan Relasi Liputan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun cara menggambar dan membaca diagram Hasse sebagai versi paling ringkas dari graf berarah urutan parsial dengan membuang loop dan sisi transitif.</p>

  <details>
  <summary><h3>A. Relasi liputan (cover relation) a ⋖ b</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hubungan 'tepat satu langkah di atas' yang menjadi satu-satunya rusuk pada diagram Hasse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh pasangan relasi liputan a ⋖ b pada suatu poset berhingga dengan menyaring elemen perantara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: a ⋖ b ⇔ (a ≺ b dan ∄c ∈ S sehingga a ≺ c ≺ b).</li>
    <li>Contoh pada (D_12, |): 2 ⋖ 4 dan 2 ⋖ 6, tetapi 2 bukan penutup 12 (terhalang 4 dan 6).</li>
    <li>Peran relasi liputan sebagai reduksi transitif graf asiklik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset (S, ≼), elemen b menutupi (covers) elemen a (ditulis a ⋖ b) apabila a ≺ b dan tidak ada elemen c ∈ S di antara keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil pasangan dengan a ≺ b. 2. Cari apakah ada c ∈ S berbeda dari a, b sehingga a ≺ c dan c ≺ b. 3. Jika tidak ada, catat a ⋖ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (P({a,b,c}), ⊆), {a} ditutupi oleh {a,b} dan {a,c}, tetapi TIDAK oleh {a,b,c}. Latihan: Sebutkan seluruh elemen yang menutupi 1 pada poset (D_30, |). Kunci: Hanya faktor prima dari 30, yaitu 2, 3, dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada poset tak berhingga padat seperti (ℚ, ≤), relasi liputan selalu kosong karena selalu ada (a+b)/2 di antara a dan b.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung poset Bab 8 ke aturan gambar diagram Hasse (9.B). Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 2 ⋖ 12 pada (D_12, |) karena lupa bahwa 2 | 4 | 12 (dan 2 | 6 | 12).</p>
  </details>

  <details>
  <summary><h3>B. Prosedur tiga langkah membangun diagram Hasse dari graf berarah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum algoritma visual membuang informasi redundan dari digraf poset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah suatu graf berarah urutan parsial berhingga menjadi diagram Hasse yang bersih dan mudah dibaca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hapus seluruh self-loop (dijamin refleksif).</li>
    <li>Langkah 2: Hapus seluruh sisi transitif (cukup pertahankan relasi liputan).</li>
    <li>Langkah 3: Atur titik agar bila a ⋖ b maka b di atas a, lalu buang mata panah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Hasse dari poset berhingga (S, ≼) adalah representasi graf tak berarah berarah-implisit (bawah ke atas) dari relasi liputannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari digraf lengkap (S, ≼). 2. Buang (a, a) untuk semua a. 3. Buang (a, c) bila ada b sehingga (a, b) dan (b, c) ada. 4. Orientasikan naik dan hilangkan tanda panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Digraf rantai 1 ≤ 2 ≤ 3 ≤ 4 punya 10 sisi (4 loop + 3 liputan + 3 transitif); diagram Hasse-nya hanya berupa 3 segmen garis vertikal berurutan. Latihan: Berapa banyak segmen garis dalam diagram Hasse (P({a, b, c}), ⊆)? Kunci: Tiap himpunan ukuran k ditutupi oleh 3−k himpunan: 1×3 + 3×2 + 3×1 = 12 garis (kerangka kubus 3D).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dirancang untuk poset berhingga; poset tak berhingga seperti (ℕ, ≤) hanya dapat digambar dengan penanda elipsis '…'.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung relasi liputan (9.A) ke pembacaan diagram (9.C) serta melengkapi diagram panah Buku 27. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh elemen yang lebih kecil di posisi vertikal lebih tinggi atau menggambar garis melompat langsung melewati elemen tengah.</p>
  </details>

  <details>
  <summary><h3>C. Membaca kembali hubungan ≼ dan ketidakterbandingan dari diagram Hasse</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi apakah dua simpul terhubung lewat jalur naik monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh elemen yang lebih besar, lebih kecil, atau tak dapat dibandingkan terhadap satu simpul tertentu langsung dari diagram Hasse.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jalur naik: a ≼ b ⇔ terdapat lintasan monoton naik dari a ke b (termasuk lintasan panjang 0).</li>
    <li>Pencegahan lintasan zig-zag naik-turun yang menyesatkan.</li>
    <li>Pengenalan ketinggian (rank/level) bila poset berjenjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan naik (upward path) dari a ke b adalah barisan simpul a = x_0, x_1, …, x_k = b (k ≥ 0) dengan x_i ⋖ x_{i+1} untuk setiap i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan jari di simpul awal a. 2. Bergerak hanya ke atas sepanjang garis yang terhubung. 3. Seluruh simpul yang terjangkau adalah {b : a ≼ b}; sisanya tidak ≥ a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada diagram Hasse (D_18, |) = {1,2,3,6,9,18}, dari 2 bisa naik ke 6 → 18, sehingga 2 | 18. Dari 2 tidak bisa naik ke 9 tanpa turun ke 1 dulu, jadi 2 ∤ 9. Latihan: Pada kubus (P({a,b,c}), ⊆), apakah {a, b} dapat dibandingkan dengan {a, c}? Kunci: Tidak; keduanya berada pada tingkat ketinggian 2 yang sama tanpa lintasan naik di antara keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Posisi vertikal hanya mencerminkan arah garis; dua simpul di baris horizontal sama belum tentu selalu tak-sebanding pada gambar yang kurang rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pembuatan (9.B) dengan pembacaan batas atas/bawah di Bab 10–11. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca jalur {a, b} → {a} → {a, c} (turun lalu naik) sebagai bukti {a, b} ⊆ {a, c}.</p>
  </details>

  <details>
  <summary><h3>D. Contoh gambar diagram Hasse bagi (D_12, |), (D_30, |), dan (P({1,2,3}), ⊆)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk geometris klasik: persegi panjang, kubus 3D, dan berlian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola isomorfisma visual antara poset pembagi bilangan bebas kuadrat (D_30) dan poset himpunan kuasa P({2, 3, 5}).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur (D_12, |): kisi 3×2 (6 simpul, 7 rusuk).</li>
    <li>Struktur (D_30, |): kubus 3D (8 simpul, 12 rusuk) isomorfis terhadap (P({2,3,5}), ⊆).</li>
    <li>Penggunaan faktorisasi prima untuk memetakan pangkat ke koordinat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua poset (A, ≼_A) dan (B, ≼_B) isomorfis secara urutan (order-isomorphic) jika ada bijeksi f : A → B sehingga x ≼_A y ⇔ f(x) ≼_B f(y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk n = p_1^{e_1} … p_k^{e_k}, jumlah simpul D_n adalah ∏(e_i + 1). 2. Petakan tiap pembagi d = p_1^{a_1}…p_k^{a_k} ke tupel (a_1,…,a_k) dengan urutan produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D_12 = 2²·3¹, koordinat (a_1, a_2) membentang di {0,1,2} × {0,1}: (0,0)=1, (1,0)=2, (2,0)=4, (0,1)=3, (1,1)=6, (2,1)=12. Latihan: Tunjukkan jumlah simpul dan rusuk pada diagram Hasse (D_36, |). Kunci: 36 = 2²·3² ⇒ 3×3 = 9 simpul dan 2×3 + 3×2 = 12 rusuk (kisi 3×3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap kisi Boolean B_n untuk n besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan poset pembagi dan inklusi (8.B) melalui geometri diagram Hasse. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar (D_12, |) sebagai kubus padahal 12 bukan hasil kali tiga prima berbeda (2²·3 bukan pqr).</p>
  </details>

  <details>
  <summary><h3>E. Membuktikan suatu diagram Hasse sah dan bebas siklus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gambar buatan sendiri tidak menyisipkan sisi transitif maupun siklus terlarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit suatu diagram Hasse kandidat untuk mendeteksi dua kesalahan gambar: sisi transitif terselip dan pembalikan orientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan ketiadaan garis segitiga (a—b—c dan a—c sekaligus).</li>
    <li>Pemeriksaan apakah relasi hasil rekonstruksi memang antisimetris.</li>
    <li>Verifikasi bahwa jumlah garis sepadan dengan relasi liputan sebenarnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Hasse valid bila setiap rusuk tepat merupakan pasangan relasi liputan tanpa ada dua simpul berbeda yang saling di atas satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari semua jalur naik panjang ≥ 2 dari simpul u ke v. 2. Pastikan tidak ada garis langsung antara u dan v. 3. Pastikan tak ada pasangan simpul di mana kedua garis menuju atas saling melingkar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika diagram (D_6, |) memuat garis 1—2, 2—6, 1—3, 3—6, dan garis diagonal 1—6, maka garis 1—6 tidak sah karena merupakan sisi transitif. Latihan: Pada poset A={a,b,c,d} dengan relasi a⋖b, b⋖d, a⋖c, c⋖d, apakah garis tambahan b—c boleh ditambahkan? Kunci: Tidak, kecuali memang ada hubungan baru b⋖c; jika b⋖c ditambahkan, maka garis a—c atau b—d (tergantung urutan) berubah menjadi transitif dan wajib dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas algoritma reduksi transitif graf umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup subbab konstruksi diagram sebelum masuk ke analisis elemen ekstrem Bab 10. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sisi segitiga (a ⋖ b, b ⋖ c, dan garis langsung a—c) pada satu diagram Hasse.</p>
  </details>

  <details>
  <summary><h3>F. Rekonstruksi matriks relasi dan daftar pasangan dari diagram Hasse</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi dua arah antara diagram Hasse ringkas dan himpunan pasangan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memulihkan seluruh himpunan pasangan (a, b) ∈ ≼ (termasuk refleksif dan transitif) dari sebuah diagram Hasse berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan kembali seluruh pasangan refleksif (a, a).</li>
    <li>Penutupan transitif atas semua lintasan naik berpanjang ≥ 1.</li>
    <li>Pengujian konsistensi total jumlah pasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonstruksi poset dari relasi liputan C adalah penutupan refleksif-transitif C* = (C ∪ Δ_S)^+.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari daftar pasangan refleksif {(x, x) : x ∈ S}. 2. Tambahkan semua rusuk liputan (u, v). 3. Tambahkan semua pasangan (u, w) di mana ada jalur naik dari u ke w.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari diagram berlian (a⋖b, a⋖c, b⋖d, c⋖d), pasangan lengkapnya adalah 4 loop + 4 liputan + 1 transitif (a, d) = 9 pasangan. Latihan: Berapa total pasangan dalam poset (P({a, b}), ⊆) setelah rekonstruksi dari diagram Hasse? Kunci: 4 loop ({∅},{a},{b},{a,b}) + 4 liputan + 1 transitif (∅, {a,b}) = 9 pasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Warshall secara mendalam (dibahas pada Buku 27 dan cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali Bab 9 ke representasi matriks Buku 27. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali pasangan refleksif (a, a) saat menulis ulang relasi dari diagram Hasse.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Elemen Minimal, Maksimal, Terkecil, dan Terbesar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan elemen-elemen ekstrem pada suatu poset dan membuktikan ketunggalan elemen terkecil (least) serta terbesar (greatest).</p>

  <details>
  <summary><h3>A. Definisi dan identifikasi elemen minimal serta elemen maksimal</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pembedaan definisi negatif ('tidak ada yang di bawah/atasnya') dari definisi perbandingan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh elemen minimal dan maksimal dari daftar pasangan maupun diagram Hasse suatu poset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a minimal ⇔ ∄x ∈ S sehingga x ≺ a.</li>
    <li>a maksimal ⇔ ∄x ∈ S sehingga a ≺ x.</li>
    <li>Pada diagram Hasse: puncak-puncak tanpa garis naik (maksimal) dan dasar-dasar tanpa garis turun (minimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset (S, ≼), elemen m disebut minimal bila ∀x ∈ S (x ≼ m ⇒ x = m); elemen M disebut maksimal bila ∀x ∈ S (M ≼ x ⇒ x = M).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek setiap simpul u pada diagram Hasse. 2. Bila tidak ada garis keluar ke atas, u maksimal. 3. Bila tidak ada garis keluar ke bawah, u minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset S = {2, 3, 4, 6, 9, 12} dengan keterbagian |: elemen minimal adalah {2, 3} dan elemen maksimal adalah {9, 12}. Latihan: Tentukan elemen minimal dan maksimal pada ({2, 3, 5, 6, 10, 15, 30}, |). Kunci: Minimal = {2, 3, 5} (tidak ada pembagi sejati di himpunan); maksimal = {30} (tunggal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma pencarian elemen minimal Pareto multi-objektif secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pembacaan diagram Hasse (Bab 9) menuju konsep ekstrem global (10.B). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa suatu poset hanya boleh memiliki satu elemen minimal dan satu elemen maksimal.</p>
  </details>

  <details>
  <summary><h3>B. Definisi elemen terkecil (minimum) dan terbesar (maximum)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan elemen ekstrem yang dibandingkan dengan SELURUH elemen lain di S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tegas antara elemen minimal dengan terkecil (least) serta maksimal dengan terbesar (greatest).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a terkecil (⊥) ⇔ ∀x ∈ S, a ≼ x.</li>
    <li>a terbesar (⊤) ⇔ ∀x ∈ S, x ≼ a.</li>
    <li>Contoh poset dengan tepat satu minimal namun tidak terkecil pada poset tak berhingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen a ∈ S disebut elemen terkecil (least/minimum) jika a ≼ x untuk seluruh x ∈ S; disebut elemen terbesar (greatest/maximum) jika x ≼ a untuk seluruh x ∈ S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila suatu poset berhingga punya tepat satu minimal, maka ia juga elemen terkecil. 2. Bila punya ≥ 2 minimal, maka elemen terkecil tidak ada. 3. Prinsip serupa berlaku bagi maksimal dan terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset ({2, 3, 4, 6, 9, 12}, |), tidak ada elemen terkecil (sebab 2 ∤ 3) dan tidak ada elemen terbesar (sebab 9 ∤ 12). Pada (P(X), ⊆), ∅ terkecil dan X terbesar. Latihan: Pada poset tak berhingga (S, ≼) dengan S = {−1, 0, 1, 2, …} dan urutan biasa, apa elemen terkecil dan terbesarnya? Kunci: Terkecil = −1; elemen terbesar maupun maksimal tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Implikasi 'minimal tunggal ⇒ terkecil' hanya selalu benar untuk poset berhingga, TIDAK untuk poset tak berhingga!</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung elemen minimal/maksimal (10.A) ke pembuktian ketunggalan (10.C). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'minimal tunggal berarti selalu terkecil' pada poset tak berhingga (counterexample: satu rantai tak berujung ke atas ditambah satu titik terisolasi).</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian ketunggalan elemen terkecil dan terbesar lewat antisimetris</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jika ada dua elemen terkecil maka keduanya pasti sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti singkat ketunggalan elemen terkecil dan terbesar menggunakan sifat antisimetris urutan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsikan a_1 dan a_2 keduanya elemen terkecil di S.</li>
    <li>Gunakan definisi untuk memperoleh a_1 ≼ a_2 dan a_2 ≼ a_1.</li>
    <li>Tutup dengan antisimetris: a_1 = a_2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan (uniqueness) menyatakan apabila suatu poset memiliki elemen terkecil (atau terbesar), maka elemen tersebut tepat satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan a_1, a_2 adalah elemen terkecil di S. 2. Karena a_1 terkecil dan a_2 ∈ S, maka a_1 ≼ a_2. 3. Karena a_2 terkecil dan a_1 ∈ S, maka a_2 ≼ a_1. 4. Oleh antisimetris, a_1 = a_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di (P(X), ⊆), jika E_1 dan E_2 keduanya termuat di semua subhimpunan X, maka E_1 ⊆ E_2 dan E_2 ⊆ E_1, sehingga E_1 = E_2 = ∅. Latihan: Gunakan prinsip dualitas untuk membuktikan ketunggalan elemen terbesar. Kunci: Ganti ≼ dengan ≽ pada bukti di atas: x_1 terbesar ∧ x_2 terbesar ⇒ x_2 ≼ x_1 ∧ x_1 ≼ x_2 ⇒ x_1 = x_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini tidak menjamin eksistensi elemen terkecil; hanya menjamin ketunggalan jika ada.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan prinsip dualitas (8.D) dan aksioma antisimetris (8.A). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa ketunggalan juga berlaku bagi elemen minimal (padahal satu poset dapat punya banyak minimal).</p>
  </details>

  <details>
  <summary><h3>D. Eksistensi elemen minimal dan maksimal pada poset berhingga tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan induksi kuat atau rantai maksimum bahwa setiap poset berhingga tak kosong punya minimal dan maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan minimal/maksimal pada poset berhingga tak kosong serta memberi contoh tandingan pada poset tak berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dengan langkah turun: mulai dari a_0 ∈ S; selama belum minimal pilih a_{i+1} ≺ a_i.</li>
    <li>Penggunaan sifat asiklik dan berhingga: rantai tidak mungkin memutar ulang simpul.</li>
    <li>Contoh tandingan tak berhingga: (ℤ, ≤) tidak punya minimal maupun maksimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai (chain) dalam poset adalah subhimpunan yang setiap dua elemennya saling dapat dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih sebarang a_0 ∈ S. 2. Jika a_i bukan minimal, pilih a_{i+1} ∈ S dengan a_{i+1} ≺ a_i. 3. Karena transitif dan antisimetris, seluruh a_0, a_1, … berbeda satu sama lain. 4. Karena S berhingga, proses wajib berhenti di suatu elemen minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset tugas kuliah berjumlah 5 mata kuliah dengan prasyarat asiklik, pasti ada minimal 1 mata kuliah tanpa prasyarat yang bisa diambil pertama. Latihan: Mengapa himpunan interval terbuka (0, 1) dengan urutan ≤ tak punya minimal? Kunci: Karena (0, 1) tak berhingga; untuk setiap x ∈ (0, 1), selalu ada x/2 ∈ (0, 1) dengan x/2 &lt; x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian Lema Zorn untuk poset tak berhingga berbatas rantai dibahas pada cabang Teori Himpunan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat berhingga dengan algoritma Topological Sort di Subbab 12.D. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebut mengapa seluruh elemen a_0, a_1, … yang dikunjungi pasti berbeda (dijamin oleh transitif + antisimetris).</p>
  </details>

  <details>
  <summary><h3>E. Contoh perbandingan pada poset tugas, jadwal, dan pembagi</h3></summary>
  <p><strong>Catatan:</strong> Membedah soal kontekstual untuk membedakan elemen ekstrem lokal dan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi elemen minimal, maksimal, terkecil, dan terbesar pada tiga kasus nyata berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus jadwal proyek (DAG): tugas pembuka = minimal, tugas penutup = maksimal.</li>
    <li>Kasus pembagi (D_n \ {1}, |): bilangan prima pembagi n = minimal; n = terbesar.</li>
    <li>Kasus subhimpunan tak kosong P(X) \ {∅}: himpunan tunggal {x} = minimal; X = terbesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen atom pada poset ber-elemen terkecil ⊥ adalah elemen yang menutupi ⊥ secara langsung (⊥ ⋖ a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar atau susun daftar ketergantungan. 2. Daftar seluruh simpul tanpa panah masuk (minimal) dan tanpa panah keluar (maksimal). 3. Cek apakah masing-masing berjumlah tunggal dan menjangkau seluruh simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D_24 \ {1} = {2, 3, 4, 6, 8, 12, 24}, minimal = {2, 3} (tidak ada terkecil), sedangkan maksimal = terbesar = 24. Latihan: Tentukan elemen minimal dan maksimal dari P({a, b, c}) \ {∅, {a,b,c}}. Kunci: Minimal = {{a}, {b}, {c}}; maksimal = {{a,b}, {a,c}, {b,c}}; tidak ada terkecil maupun terbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan jalur kritis (Critical Path Method) berbobot durasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum masuk ke batas atas/bawah subhimpunan di Bab 11. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut simpul {a, b} sebagai elemen terbesar pada subposet tanpa {a, b, c}.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Batas Atas, Batas Bawah, Supremum, dan Infimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perbandingan suatu subhimpunan B ⊆ S terhadap elemen di S secara menyeluruh serta memperkenalkan konsep kisi (lattice).</p>

  <details>
  <summary><h3>A. Definisi batas atas (upper bound) dan batas bawah (lower bound) subhimpunan B</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa batas atas/bawah diambil dari semesta S (boleh berada di luar B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh himpunan batas atas UB(B) dan batas bawah LB(B) dari subhimpunan B ⊆ S pada suatu poset (S, ≼).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>u ∈ S batas atas B ⇔ ∀b ∈ B, b ≼ u.</li>
    <li>ℓ ∈ S batas bawah B ⇔ ∀b ∈ B, ℓ ≼ b.</li>
    <li>Perbedaan kritis: batas boleh di luar B, sedangkan elemen terbesar/terkecil wajib di dalam B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk poset (S, ≼) dan B ⊆ S: UB(B) = {u ∈ S : ∀b ∈ B, b ≼ u} dan LB(B) = {ℓ ∈ S : ∀b ∈ B, ℓ ≼ b}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap u ∈ S, cek apakah u berada di atas (lintasan naik dari) semua anggota B. 2. Untuk tiap ℓ ∈ S, cek apakah ℓ berada di bawah semua anggota B. 3. Kumpulkan dalam UB(B) dan LB(B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (D_24, |) untuk B = {4, 6}: UB(B) = {12, 24} (kelipatan persekutuan di D_24) dan LB(B) = {1, 2} (pembagi persekutuan). Latihan: Tentukan UB({2, 3}) dan LB({2, 3}) pada ({1, 2, 3, 4, 6, 8, 12}, |). Kunci: UB({2, 3}) = {6, 12} (8 bukan kelipatan 3); LB({2, 3}) = {1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada B = ∅, secara hampa UB(∅) = S dan LB(∅) = S; diskusi terfokus pada subhimpunan tak kosong.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas perbandingan elemen tunggal (Bab 10) ke subhimpunan B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencari batas atas di dalam anggota B sendiri sehingga keliru menyimpulkan UB({4, 6}) kosong.</p>
  </details>

  <details>
  <summary><h3>B. Batas atas terkecil (supremum / LUB) dan batas bawah terbesar (infimum / GLB)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan konsep batas (11.A) dan elemen terkecil/terbesar (10.B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sup(B) dan inf(B) sebagai elemen terkecil dari UB(B) dan elemen terbesar dari LB(B).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sup(B) = LUB(B) = elemen terkecil dari subposet UB(B).</li>
    <li>inf(B) = GLB(B) = elemen terbesar dari subposet LB(B).</li>
    <li>Ketunggalan sup dan inf (bila ada) langsung dijamin oleh Subbab 10.C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen u ∈ S adalah supremum (least upper bound) dari B bila (1) u ∈ UB(B) dan (2) ∀v ∈ UB(B), u ≼ v. Infimum (greatest lower bound) didefinisikan secara dual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar UB(B). 2. Cari apakah ada tepat satu elemen terkecil u di UB(B) (berada di bawah semua batas atas lain). 3. Bila ya, sup(B) = u; bila ada ≥ 2 minimal di UB(B), sup(B) tak ada. Lakukan dual untuk inf(B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (D_24, |) untuk B = {4, 6}, UB(B) = {12, 24} ⇒ sup = 12 = KPK(4, 6); LB(B) = {1, 2} ⇒ inf = 2 = FPB(4, 6). Latihan: Pada poset (ℝ, ≤), tentukan sup dan inf dari interval terbuka (0, 5). Kunci: sup((0,5)) = 5 (∉ (0,5)) dan inf((0,5)) = 0 (∉ (0,5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan aksioma kelengkapan supremum pada bilangan real ℝ menjadi cakupan bidang Analisis Real.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 10.B–C dan 11.A. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sup(B) wajib termasuk di dalam B (counterexample: sup((0, 5)) = 5 ∉ (0, 5)).</p>
  </details>

  <details>
  <summary><h3>C. Contoh poset di mana supremum atau infimum gagal ada</h3></summary>
  <p><strong>Catatan:</strong> Membedakan 'tak punya batas' dari 'punya batas minimal ganda sehingga tak punya batas terkecil'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola diagram berbentuk huruf X atau kupu-kupu di mana dua elemen punya dua batas atas minimal yang saling tak terbandingkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: UB(B) = ∅ (tidak ada batas di atas semua anggota B).</li>
    <li>Kasus 2: UB(B) memiliki ≥ 2 elemen minimal tak-sebanding (gagal memiliki terkecil).</li>
    <li>Kasus klasik pada (ℚ, ≤) untuk B = {q ∈ ℚ : q² &lt; 2}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan supremum terjadi bila subposet UB(B) tidak mempunyai elemen terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh UB(B). 2. Periksa elemen minimal di dalam UB(B). 3. Bila kosong atau berjumlah ≥ 2 (pada poset berhingga), nyatakan sup(B) tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset S = {a, b, c, d} dengan a ⋖ c, a ⋖ d, b ⋖ c, b ⋖ d (diagram kupu-kupu), untuk B = {a, b}, UB(B) = {c, d} namun c ∥ d, sehingga sup({a, b}) tidak ada! Latihan: Pada poset (D_12 \ {12}, |), apakah sup({4, 6}) ada? Kunci: Tidak ada karena 12 dibuang sehingga UB({4, 6}) = ∅.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian Dedekind-MacNeille untuk melengkapi poset menjadi kisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung definisi sup/inf (11.B) ke definisi kisi (11.D). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa sup({a, b}) pada diagram kupu-kupu adalah '{c, d}' (supremum harus berupa satu elemen tunggal, bukan himpunan).</p>
  </details>

  <details>
  <summary><h3>D. Pengenalan kisi (lattice): join (∨) dan meet (∧)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan poset istimewa tempat setiap pasangan dua elemen selalu memiliki sup dan inf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah suatu poset berhingga merupakan kisi (lattice) dan menginterpretasikan operasi join/meet pada (D_n, |) serta (P(X), ⊆).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Join: a ∨ b = sup({a, b}); meet: a ∧ b = inf({a, b}).</li>
    <li>Pada (P(X), ⊆): A ∨ B = A ∪ B dan A ∧ B = A ∩ B.</li>
    <li>Pada (ℤ^+, |): a ∨ b = KPK(a, b) dan a ∧ b = FPB(a, b).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poset (L, ≼) disebut kisi (lattice) apabila untuk setiap pasangan elemen a, b ∈ L, baik sup({a, b}) maupun inf({a, b}) keduanya ada di dalam L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji seluruh pasangan tak terbandingkan (a, b) pada poset berhingga. 2. Pastikan UB({a, b}) punya elemen terkecil tunggal dan LB({a, b}) punya elemen terbesar tunggal. 3. Jika satu pasangan saja gagal, bukan kisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (D_30, |) adalah kisi dengan 6 ∨ 10 = KPK(6,10) = 30 dan 6 ∧ 10 = FPB(6,10) = 2. Sebaliknya, diagram kupu-kupu {a,b,c,d} bukan kisi. Latihan: Apakah poset D_12 \ {1} = {2, 3, 4, 6, 12} adalah kisi? Kunci: Bukan kisi, karena inf({2, 3}) = FPB(2, 3) = 1 tidak berada di dalam himpunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kisi distributif, kisi modular, atau aljabar Boole penuh (cakupan Matematika Diskrit dan Logika lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sup/inf (11.B–C) ke contoh klasik paling terkenal dalam teori urutan. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji eksistensi supremum lalu menyebut poset sebagai kisi tanpa memeriksa infimum.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung supremum dan infimum pada diagram Hasse kompleks</h3></summary>
  <p><strong>Catatan:</strong> Melatih penelusuran visual UB/LB dan ekstraksi join/meet pada diagram bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sup dan inf bagi beberapa pasangan simpul sekaligus pada satu diagram Hasse 8–10 elemen tanpa salah membaca lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi warna/tanda: beri tanda atas bagi semua anggota ≥ a, lalu iriskan dengan ≥ b untuk mendapat UB({a, b}).</li>
    <li>Identifikasi simpul terendah tunggal di dalam irisan atas.</li>
    <li>Verifikasi ulang apakah simpul hasil berada di bawah semua anggota UB lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode irisan kerucut atas: UB({a, b}) = ↑a ∩ ↑b, di mana ↑a = {x ∈ S : a ≼ x}. Secara dual, LB({a, b}) = ↓a ∩ ↓b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis himpunan kerucut atas ↑a dan ↑b. 2. Hitung irisannya U = ↑a ∩ ↑b. 3. Cari elemen minimal di U; jika tunggal, itulah a ∨ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (P({1,2,3}), ⊆), untuk A={1} dan B={2}: ↑A={{1},{1,2},{1,3},{1,2,3}}, ↑B={{2},{1,2},{2,3},{1,2,3}}, irisannya {{1,2},{1,2,3}}, elemen terkecilnya {1,2}. Latihan: Gunakan metode irisan kerucut untuk menghitung 4 ∧ 6 dan 4 ∨ 6 di (D_36, |). Kunci: ↓4={1,2,4}, ↓6={1,2,3,6} ⇒ LB={1,2} ⇒ inf=2. ↑4={4,12,36}, ↑6={6,12,18,36} ⇒ UB={12,36} ⇒ sup=12.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk poset berhingga dengan ukuran terjangkau secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum perbandingan urutan total vs parsial di Bab 12. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih elemen pertama yang terlihat berada di dekat tengah diagram tanpa memastikan seluruh anggota UB lain benar-benar di atasnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Urutan Total, Rantai, dan Pengurutan Topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan urutan total (linear) dari urutan parsial umum serta memperagakan cara memperluas sembarang poset berhingga menjadi urutan total (Topological Sorting).</p>

  <details>
  <summary><h3>A. Definisi urutan total (linear order) dan contoh kanoniknya</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan aksioma keempat (keterbandingan total) ke poset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah sebuah poset merupakan urutan total (chain) serta membuktikan ciri khas diagram Hasse-nya yang lurus satu jalur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat totalitas: ∀a, b ∈ S, (a ≼ b ∨ b ≼ a).</li>
    <li>Contoh total: (ℤ, ≤), (ℝ, ≤), dan urutan leksikografis atas dua urutan total.</li>
    <li>Diagram Hasse urutan total berhingga selalu berupa satu garis vertikal tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poset (S, ≼) disebut terurut total (totally ordered / linearly ordered / chain) apabila setiap dua elemen di S saling dapat dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan S sudah poset. 2. Uji setiap pasangan berbeda (a, b): apakah a ≼ b atau b ≼ a. 3. Bila ditemukan tepat satu pasangan a ∥ b, maka urutan hanya parsial (tidak total).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poset ({1, 2, 4, 8, 16}, |) adalah urutan total sebab semua anggotanya pangkat dari 2 sehingga selalu saling membagi. Latihan: Tentukan apakah (D_10, |) = {1, 2, 5, 10} adalah urutan total. Kunci: Bukan; pasangan (2, 5) tak dapat dibandingkan (2 ∤ 5 dan 5 ∤ 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi urutan padat (Cantor's theorem untuk (ℚ, ≤)).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat urutan parsial (Bab 8) ke urutan total (12.A–B). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'urutan parsial' berarti 'bukan urutan total' (secara definisi, setiap urutan total juga merupakan urutan parsial).</p>
  </details>

  <details>
  <summary><h3>B. Rantai (chain), anti-rantai (antichain), dan panjang maksimum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ukuran struktur dalam poset menggunakan dua jenis subposet ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rantai terpanjang (tinggi poset) dan anti-rantai terbesar (lebar poset) pada suatu diagram Hasse berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai: seluruh pasangan dalam subhimpunan saling dapat dibandingkan.</li>
    <li>Anti-rantai: tidak ada dua elemen berbeda dalam subhimpunan yang saling dapat dibandingkan.</li>
    <li>Prinsip batas: ukuran rantai terbesar × ukuran anti-rantai ≥ |S| (pengantar singkat Mirsky/Dilworth).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi (height) poset adalah kardinalitas rantai terpanjang; lebar (width) poset adalah kardinalitas anti-rantai terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri lintasan naik terpanjang di diagram Hasse untuk mencari tinggi. 2. Cari himpunan simpul saling tak terhubung jalur naik terbesar untuk lebar. 3. Uji irisan tiap rantai dengan anti-rantai (maksimal 1 elemen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (P({a,b,c}), ⊆): satu rantai terpanjang adalah ∅ ⊂ {a} ⊂ {a,b} ⊂ {a,b,c} (tinggi = 4); satu anti-rantai terbesar adalah {{a},{b},{c}} (lebar = 3, sesuai C(3,1)). Latihan: Tentukan tinggi dan lebar dari poset (D_30, |). Kunci: Tinggi = 4 (misal 1 | 2 | 6 | 30); lebar = 3 (misal {2, 3, 5} atau {6, 10, 15}).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Dilworth maupun Teorema Sperner secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung urutan total (12.A) ke analisis ukuran poset. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tinggi poset sebagai jumlah elemen di satu tingkat horizontal (itu justru lebar/anti-rantai).</p>
  </details>

  <details>
  <summary><h3>C. Urutan terurut baik (well-order) sebagai urutan total khusus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori urutan parsial kembali ke Prinsip Terurut Baik dari Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan urutan total biasa (seperti ℤ dan ℝ) dari urutan terurut baik (seperti ℕ) berdasarkan keberadaan minimum pada tiap subhimpunan tak kosong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: urutan total (S, ≼) terurut baik bila ∀T ⊆ S (T ≠ ∅ ⇒ T punya elemen terkecil).</li>
    <li>Setiap urutan terurut baik berhingga pasti setara dengan urutan total berhingga biasa.</li>
    <li>Contoh tak berhingga: (ℕ, ≤) terurut baik, tetapi (ℤ, ≤) dan (ℝ_{≥0}, ≤) tidak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poset terurut baik (well-ordered set) adalah urutan total yang tidak memuat barisan turun tak berhingga x_1 ≻ x_2 ≻ x_3 ≻ ….</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan relasi adalah urutan total. 2. Uji apakah mungkin membentuk subhimpunan tak kosong tanpa minimum (misal barisan turun tanpa henti). 3. Bila tak mungkin, himpunan terurut baik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan pasangan (ℕ × ℕ, ≼_lex) bersifat terurut baik (dipakai pada terminasi fungsi Ackermann!). Sebaliknya, (ℤ_{≤0}, ≤) tidak terurut baik. Latihan: Tunjukkan bahwa pada (ℤ, ≤), subhimpunan bilangan genap negatif tak punya elemen terkecil. Kunci: Untuk setiap −2k ∈ T, selalu ada −2(k+1) ∈ T yang lebih kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika ordinal transfinit ω + 1 atau ε_0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani urutan total (12.A) ke konsep terminasi Buku 19. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan yang punya batas bawah nol (seperti ℝ_{≥0}) otomatis terurut baik (counterexample: (0, 1) tidak punya minimum).</p>
  </details>

  <details>
  <summary><h3>D. Ekstensi linear dan algoritma Pengurutan Topologis (Topological Sorting)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan algoritma penjadwalan tugas yang mengubah poset menjadi urutan total konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan algoritma pemilihan elemen minimal berulang (Kahn) pada suatu poset berhingga untuk menghasilkan minimal dua urutan topologis berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekstensi linear: urutan total ≼* pada S sehingga a ≼ b ⇒ a ≼* b.</li>
    <li>Algoritma: ulangi pilih satu elemen minimal dari S tersisa, catat, lalu hapus dari S.</li>
    <li>Dijamin berhasil oleh Subbab 10.D (setiap poset berhingga tak kosong punya minimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurutan topologis dari poset berhingga (S, ≼) adalah enumerasi a_1, a_2, …, a_n dari S sedemikian sehingga a_i ≺ a_j ⇒ i &lt; j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel T = S dan daftar hasil L = []. 2. Selama T ≠ ∅: pilih satu elemen minimal m di T. 3. Tambahkan m ke akhir L dan hapus m dari T beserta semua garis keluarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset (D_12, |) = {1,2,3,4,6,12}, urutan topologis valid meliputi (1, 2, 3, 4, 6, 12) dan (1, 3, 2, 6, 4, 12). Latihan: Buat satu urutan topologis valid untuk tugas {A, B, C, D, E} dengan syarat A≺C, B≺C, C≺D, dan B≺E. Kunci: Salah satu urutan valid adalah (A, B, C, E, D) atau (B, A, E, C, D).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas struktur data antrean berprioritas O(V + E) (cakupan Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan eksistensi minimal (10.D) dalam algoritma penjadwalan nyata. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa pengurutan topologis dari suatu poset tak-linear harus tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Studi perbandingan urutan parsial dan total dalam pemodelan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 12 dengan contoh nyata mengapa urutan parsial lebih jujur dibanding pemaksaan urutan total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan situasi di mana urutan parsial mempertahankan informasi multi-kriteria (seperti dominansi Pareto) yang hilang bila dipaksa menjadi skor total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kandidat dua kriteria (harga murah, performa tinggi) memakai urutan produk.</li>
    <li>Elemen maksimal Pareto sebagai himpunan pilihan tak-terdominasi.</li>
    <li>Keterbatasan bobot tunggal linear terhadap preferensi non-komparabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik u mendominasi v (secara Pareto) bila u lebih baik atau sama di semua kriteria dan unggul ketat pada minimal satu kriteria.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Standarkan arah semua kriteria (makin besar makin baik). 2. Bentuk urutan produk pada vektor skor. 3. Himpun seluruh elemen maksimal sebagai front Pareto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laptop A (skor baterai 9, ringan 6) dan Laptop B (baterai 6, ringan 9) tak dapat dibandingkan; keduanya mengalahkan Laptop C (baterai 5, ringan 5). Jadi front Pareto = {A, B}. Latihan: Tentukan elemen maksimal (front Pareto) dari {(4,2), (3,3), (2,4), (2,1), (3,1)}. Kunci: {(4,2), (3,3), (2,4)} karena ketiganya saling tak-terdominasi dan mendominasi dua titik lainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pemilihan sosial Arrow tentang agregasi preferensi kelompok.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teori Bab 8–12 sebelum masuk ke diagnosis kesalahan (Bab 13) dan workshop (Bab 14–18). Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua opsi yang tak-sebanding pasti 'sama nilai/ekuivalen' (padahal tidak ekuivalen, hanya tidak terdominasi).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Diagnosis Kesalahan Umum pada Relasi Ekuivalen dan Urutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima jebakan pembuktian tersering pada relasi ekuivalen, partisi, dan poset agar pembaca mampu mendeteksi serta memperbaikinya sendiri.</p>

  <details>
  <summary><h3>A. Bukti palsu sifat refleksif dari simetris dan transitif</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kekeliruan klasik yang menganggap dua aksioma cukup menurunkan aksioma refleksif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan celah kuantor eksistensial pada 'bukti palsu' (a R b ⇒ b R a ⇒ a R a) dan memberikan contoh tandingan relasi tak refleksif yang simetris sekaligus transitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan bukti palsu: membutuhkan syarat tambahan ∃b ∈ A sehingga a R b (tidak ada elemen terisolasi).</li>
    <li>Contoh tandingan konkret: relasi kosong R = ∅ pada A = {1, 2}.</li>
    <li>Contoh tandingan kedua: R = {(1, 1)} pada A = {1, 2} (elemen 2 terisolasi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen terisolasi a ∈ A terhadap relasi R adalah elemen yang tidak mempunyai pasangan (a, b) ∈ R untuk b ∈ A mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek langkah 'ambil sembarang b sehingga a R b'. 2. Tanyakan: apakah b tersebut dijamin ada untuk setiap a ∈ A? 3. Jika tidak ada jaminan, bukti refleksif gagal dan harus diuji langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada A = {1, 2}, relasi R = {(1, 1)} bersifat simetris dan transitif (semua premis pada elemen 2 hampa!), tetapi gagal refleksif karena (2, 2) ∉ R. Latihan: Tentukan syarat minimal yang harus ditambahkan agar relasi simetris dan transitif pada A pasti refleksif. Kunci: Setiap elemen a ∈ A wajib berelasi dengan sekurang-kurangnya satu elemen b ∈ A (serial/total di kiri).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian aksioma penuh sudah dibahas di Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti aksioma dasar (1.A) dan strategi contoh tandingan (1.E). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'ambil b dengan a R b, maka b R a dan transitif memberi a R a' tanpa membuktikan bahwa b tersebut selalu ada.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan asumsi variabel berbeda pada pembuktian transitif dan antisimetris</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jebakan ketika pembaca lupa bahwa kuantor ∀a, b, c mengizinkan a = c atau a = b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kasus degenerasi (a = b, b = c, a = c) pada pengujian sifat transitif dan antisimetris suatu relasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transitif, a = c tetap harus menghasilkan (a, a) ∈ R.</li>
    <li>Relasi simetris dan irrefleksif seperti ≠ pada ℤ selalu gagal transitif karena 1 ≠ 2 ∧ 2 ≠ 1 tetapi 1 ≠ 1 salah.</li>
    <li>Pada antisimetris, bila a ≠ b tidak ada pasangan bolak-balik; kasus a = b otomatis terpenuhi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor universal ∀a, b, c ∈ A mencakup seluruh kemungkinan identitas antar variabel (bukan hanya elemen yang berbeda).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji semua tripel dengan a = c terlebih dahulu: bila (a, b) ∈ R dan (b, a) ∈ R, cek apakah (a, a) ∈ R. 2. Gunakan variabel berbeda secara bebas namun tetap perbolehkan keduanya bernilai sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi R = {(1, 2), (2, 1)} pada {1, 2} bersifat simetris, tetapi gagal transitif karena (1, 2) ∈ R dan (2, 1) ∈ R menuntut (1, 1) ∈ R yang tidak ada! Latihan: Mengapa relasi pada {1, 2, 3} dengan {(1, 2), (2, 1), (1, 1), (2, 2)} tidak antisimetris? Kunci: Karena (1, 2) ∈ R dan (2, 1) ∈ R padahal 1 ≠ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan sifat irrefleksif dari tak-refleksif secara luas (cakupan Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung transisi (7.E) dan aksioma poset (8.A). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat transitif hanya berlaku pada tiga elemen berbeda a ≠ b ≠ c.</p>
  </details>

  <details>
  <summary><h3>C. Kekeliruan mencampuradukkan relasi tak-sebanding dengan ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kesalahpahaman bahwa dua elemen yang tak punya garis penghubung di Hasse berarti 'sama derajat/setara'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan makna a ∥ b (tak dapat dibandingkan di poset) dari makna a ~ b (setara di relasi ekuivalen).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada urutan parsial, tak dapat dibandingkan berarti a ⋠ b DAN b ⋠ a.</li>
    <li>Pada diagram Hasse, tinggi baris yang sama tidak membentuk kelas ekuivalen terhadap urutan.</li>
    <li>Sifat ketidakterbandingan ∥ pada umumnya tidak transitif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi ketidakterbandingan a ∥ b didefinisikan oleh ¬(a ≼ b) ∧ ¬(b ≼ a). Ia bersifat simetris dan irrefleksif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah ∥ transitif pada poset tertentu dengan mencari rantai a ≺ c dan titik b dengan b ∥ a serta b ∥ c. 2. Jangan pernah menggantikan a ∥ b dengan a = b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (D_12, |), berlaku 3 ∥ 4 dan 4 ∥ 6, tetapi 3 | 6 sehingga 3 dan 6 dapat dibandingkan; artinya relasi ∥ tidak transitif. Latihan: Dalam pemeringkatan produk dengan urutan produk (harga, kualitas), apakah dua produk tak-sebanding pasti sama baiknya? Kunci: Tidak; satu unggul di harga sedangkan yang lain unggul di kualitas sehingga keduanya saling tak-terdominasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan lemah (weak order) di mana ketidakterbandingan memang dibuat transitif.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti studi urutan produk/Pareto (12.E). Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa pada poset berhingga dua elemen minimal berbeda saling ekuivalen satu sama lain.</p>
  </details>

  <details>
  <summary><h3>D. Salah membaca diagram Hasse dan menyamakan minimal dengan terkecil</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis dua kekeliruan visual tersering pada ujian poset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi pembacaan diagram Hasse yang keliru akibat jalur zig-zag atau mengira simpul paling bawah di kertas pasti elemen terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur valid wajib monoton naik atau monoton turun penuh.</li>
    <li>Bila terdapat dua puncak terpisah tanpa jembatan di atasnya, elemen terbesar tidak ada.</li>
    <li>Posisi koordinat y kertas bukan bukti keterbandingan tanpa garis terhubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterhubungan visual valid hanya mengikuti rantai terarah bawah-ke-atas yang tidak berbalik arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum menjawab 'apakah a ≼ b', telusuri lintasan naik dari a. 2. Untuk mencari terkecil, pastikan satu simpul punya lintasan naik ke seluruh simpul lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset ({1, 2, 3, 6}, |) dengan simpul 2 digambar sedikit lebih rendah daripada 3, tetap berlaku 2 ∤ 3 karena tidak ada garis naik dari 2 menuju 3. Latihan: Seorang mahasiswa mengklaim poset berbentuk huruf 'M' memiliki elemen terkecil karena titik tengahnya di bawah. Mengapa salah? Kunci: Diagram huruf M punya 3 titik minimal (kiri, tengah, kanan bawah) yang tak saling terhubung di bawah, sehingga tidak ada elemen terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak graf planar otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 9 (diagram Hasse) dan Bab 10 (elemen ekstrem). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat ketinggian sumbu-y gambar sebagai urutan langsung tanpa mengikuti rusuk liputan.</p>
  </details>

  <details>
  <summary><h3>E. Audit perbaikan bukti cacat relasi ekuivalen, partisi, dan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan protokol koreksi mandiri untuk tiga draf bukti yang mengandung kekeliruan halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan dan memperbaiki kesalahan pada draf pembuktian ekuivalen, keterdefinisian baik ℤ_m, serta pembatalan kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit 1: bukti transitif yang memakai simbol variabel sama untuk dua persamaan berbeda.</li>
    <li>Audit 2: bukti pembatalan modulo yang lupa membagi modulus dengan FPB.</li>
    <li>Audit 3: bukti partisi yang melewatkan pengecekan blok tak kosong.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit bukti relasi memeriksa empat hal: kecukupan domain/kuantor, independensi variabel eksistensial (k_1 vs k_2), syarat koprima/tak-nol, dan kelengkapan ketiga aksioma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap variabel eksistensial (seperti a − b = mk): wajib beri indeks berbeda k_1, k_2 pada transitif! 2. Periksa pembagian nol dan modulus. 3. Tulis ulang bagian yang cacat secara lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Draf cacat membuktikan transitif modulo: 'a−b=mk dan b−c=mk ⇒ a−c=2mk'. Salah memakai satu k yang sama untuk dua pasangan berbeda! Perbaikan: pakai k_1 dan k_2 ⇒ a−c = m(k_1 + k_2). Latihan: Koreksi draf 'jika 6x ≡ 12 (mod 9) maka x ≡ 2 (mod 9)'. Kunci: FPB(6, 9) = 3, sehingga pembagian menghasilkan x ≡ 2 (mod 3), memberi tiga solusi di ℤ_9: {2, 5, 8}.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan spesifik relasi ekuivalen, partisi, dan urutan; tata bahasa bukti umum dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan menjadi standar verifikasi bagi workshop Bab 14–15. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dua konstanta kelipatan k_1 dan k_2 menjadi satu huruf k saat membuktikan sifat transitif keterbagian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Workshop Pembuktian Relasi Ekuivalen dan Partisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bengkel kerja pemecahan masalah nyata seputar pembuktian relasi ekuivalen, ekstraksi partisi, dan konstruksi himpunan hasil bagi.</p>

  <details>
  <summary><h3>A. Latihan pembuktian ekuivalen pada pasangan bilangan dan selisih terukur</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi tiga aksioma pada definisi relasi aljabar dua variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan relasi seperti (a, b) ~ (c, d) ⇔ a + d = b + c (konstruksi ℤ dari ℕ²) beserta deskripsi kelasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi bilangan bulat ℤ dari ℕ × ℕ melalui relasi (a, b) ~ (c, d) ⇔ a + d = b + c.</li>
    <li>Penggunaan pembatalan penjumlahan di ℕ untuk membuktikan transitif tanpa bilangan negatif.</li>
    <li>Identifikasi representan kanonik (n, 0) atau (0, n).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℕ × ℕ, pasangan (a, b) mewakili selisih konseptual 'a − b'; dua pasangan setara bila a + d = b + c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: a + b = b + a. 2. Simetris: a+d = b+c ⇒ c+b = d+a. 3. Transitif: dari a+d = b+c dan c+f = d+e, jumlahkan keduanya ⇒ a+d+c+f = b+c+d+e; batalkan (c+d) ⇒ a+f = b+e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan (5, 2), (3, 0), dan (7, 4) seluruhnya berada di kelas bilangan bulat +3 (karena 5+0=2+3 dan 3+4=0+7). Latihan: Sebutkan pasangan kanonik ber-komponen nol yang mewakili kelas [(4, 11)]. Kunci: (0, 7) mewakili −7 (karena 4 + 7 = 11 + 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian aksioma gelanggang komutatif pada ℤ dibahas di cabang Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan konstruksi bilangan rasional ℚ (4.F). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis a − b = c − d di dalam pembuktian konstruksi ℤ padahal pengurangan belum terdefinisi di ℕ.</p>
  </details>

  <details>
  <summary><h3>B. Latihan menentukan kelas ekuivalen dan indeks pada fungsi serta string</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kernel fungsi (1.D) untuk menemukan struktur blok partisi dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan isi kelas ekuivalen dan banyaknya kelas berbeda dari relasi atas string, polinomial, dan titik bidang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi dua string biner memiliki jumlah bit '1' sama (Bobot Hamming).</li>
    <li>Relasi dua polinomial di ℝ[x] memiliki turunan pertama sama (f'(x) = g'(x)).</li>
    <li>Relasi dua titik ℝ² terletak pada garis y − 2x sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bobot Hamming w_H(s) adalah banyaknya digit '1' dalam string biner s ∈ {0, 1}^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan fungsi invarian f yang mendefinisikan relasi. 2. Hitung ukuran kodomain efektif (citra f) untuk memperoleh indeks |A/R|. 3. Rumuskan isi tiap kelas f^{-1}(y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada {0,1}^4 dengan kesamaan bobot Hamming, terdapat 5 kelas (bobot 0,1,2,3,4) berukuran berturut-turut C(4,0)=1, C(4,1)=4, C(4,2)=6, C(4,3)=4, C(4,4)=1 (total 16). Latihan: Deskripsikan kelas ekuivalen [x² + 3x] di bawah relasi f ~ g ⇔ f'(x) = g'(x) pada ℝ[x]. Kunci: {x² + 3x + C : C ∈ ℝ} (seluruh polinomial yang berbeda konstanta saja).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas koset dalam ruang vektor fungsional berdimensi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kernel fungsi (1.D) dan penghitungan kelas (3.D). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis jumlah kelas bobot Hamming pada string panjang n sebagai n (seharusnya n + 1 karena bobot 0 ikut dihitung).</p>
  </details>

  <details>
  <summary><h3>C. Latihan kongruensi modulo dan uji keterdefinisian baik fungsi pada ℤ_m</h3></summary>
  <p><strong>Catatan:</strong> Memperdalam kecermatan aritmetika pada ℤ_m termasuk sistem persamaan linear modular sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji well-definedness fungsi antarkelas ℤ_m → ℤ_k dan menyelesaikan kongruensi linear tunggal ax ≡ b (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat well-definedness F([x]_m) = [x]_k: wajib k | m.</li>
    <li>Pengujian fungsi kuadrat F([x]_m) = [x²]_k.</li>
    <li>Penyelesaian kongruensi linear melalui penyederhanaan FPB(a, m).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta reduksi modulus φ : ℤ_m → ℤ_k terdefinisi oleh φ([x]_m) = [x]_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menguji φ well-defined, cek apakah m | (a−b) ⇒ k | (a−b) (terjadi ⇔ k | m). 2. Untuk ax ≡ b (mod m), cek apakah d = FPB(a, m) membagi b; bila tidak, tak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta φ : ℤ_12 → ℤ_4 dengan φ([x]_12) = [x]_4 terdefinisi baik karena 4 | 12. Sebaliknya, ψ : ℤ_12 → ℤ_5 gagal karena [0]_12 = [12]_12 tetapi [0]_5 ≠ [12]_5 = [2]_5. Latihan: Tentukan apakah 6x ≡ 10 (mod 15) memiliki solusi bulat. Kunci: FPB(6, 15) = 3; karena 3 ∤ 10, tidak ada solusi bulat sama sekali!</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem banyak kongruensi (Teorema Sisa Cina) berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.D, 6.D, dan 7.C–D ke latihan terpadu. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari solusi kongruensi ax ≡ b (mod m) tanpa memeriksa syarat perlu FPB(a, m) | b.</p>
  </details>

  <details>
  <summary><h3>D. Latihan penghalusan partisi dan irisan dua relasi ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua kriteria klasifikasi sekaligus menjadi satu partisi majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung partisi irisan A/(R_1 ∩ R_2) dan memeriksa hubungan penghalusan antara beberapa partisi pada himpunan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan kriteria: dua siswa sekelas dan lahir di bulan sama.</li>
    <li>Penghitungan jumlah blok maksimum |A/(R_1 ∩ R_2)| ≤ |A/R_1| · |A/R_2|.</li>
    <li>Pengujian berantai penghalusan P_1 ≼ P_2 ≼ P_3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk partisi P_1 ∧ P_2 adalah koleksi seluruh irisan tak kosong {B ∩ C : B ∈ P_1, C ∈ P_2, B ∩ C ≠ ∅}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua blok B_i ∈ P_1 dan C_j ∈ P_2. 2. Hitung setiap irisan B_i ∩ C_j. 3. Buang semua hasil kosong ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada {1..6}, P_1 (mod 2) = {{1,3,5},{2,4,6}} dan P_2 (mod 3) = {{1,4},{2,5},{3,6}}; irisannya menghasilkan 6 blok tunggal {{1},{2},{3},{4},{5},{6}} (= mod 6). Latihan: Jika P_1 = {{1,2,3},{4,5,6}} dan P_2 = {{1,2},{3,4},{5,6}}, tentukan partisi irisan P_1 ∧ P_2. Kunci: {{1,2}, {3}, {4}, {5,6}} (4 blok tak kosong).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghitungan distribusi rata-rata ukuran blok partisi acak.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 4.D–E dalam latihan terukur. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan himpunan kosong hasil irisan ke dalam daftar partisi irisan.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri bukti ekuivalen dan partisi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tolok ukur biner untuk memastikan seluruh latihan Bab 14 sah secara formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit draf pembuktian ekuivalen buatan sendiri dengan lima kriteria kelengkapan (skema 5/5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain A dan rumus relasi/partisi dinyatakan eksplisit.</li>
    <li>Refleksif diuji untuk seluruh a ∈ A (tanpa mengasumsikan ∃b).</li>
    <li>Simetris dan transitif memakai variabel independen (k_1, k_2 berbeda) serta contoh tandingan valid saat menolak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik validasi bukti ekuivalen menuntut skor penuh pada kelima kriteria aksiomatik tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri skor 1 untuk tiap butir yang terverifikasi utuh. 2. Bila ada satu pun skor 0, perbaiki baris tersebut sebelum menutup latihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti 'x ~ y ⇔ x − y ∈ ℤ' pada ℝ mendapat 4/5 bila penulis lupa menyatakan bahwa selisih dua bilangan bulat tetap bulat pada langkah transitif. Latihan: Mengapa pemeriksaan 0 ∈ H, −h ∈ H, dan h_1 + h_2 ∈ H sekaligus membuktikan ketiga aksioma? Kunci: Ketiganya berturut-turut menurunkan a−a=0∈H (refleksif), b−a=−(a−b)∈H (simetris), dan a−c=(a−b)+(b−c)∈H (transitif).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menilai ketepatan logis; keindahan gaya penulisan dinilai lewat panduan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Workshop Bab 14 dan sejajar dengan rubrik Workshop Urutan Parsial di Bab 15. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan bukti yang hanya menguji contoh angka tertentu alih-alih membuktikan untuk variabel sembarang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Workshop Urutan Parsial, Diagram Hasse, dan Kisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menganalisis poset dari daftar pasangan hingga diagram Hasse, elemen ekstrem, supremum/infimum, dan pengurutan topologis.</p>

  <details>
  <summary><h3>A. Latihan verifikasi poset dan penggambaran diagram Hasse berhingga</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi daftar relasi/syarat menjadi diagram Hasse rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan suatu relasi adalah urutan parsial lalu menggambar diagram Hasse bersih tanpa loop maupun sisi transitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Poset pembagi khusus: ({1, 2, 3, 4, 6, 8, 12}, |) (bukan seluruh D_24).</li>
    <li>Poset awalan (prefix) pada himpunan string {λ, 0, 1, 00, 01, 10, 11}.</li>
    <li>Pengujian ketiadaan sisi segitiga di gambar akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi awalan u ≼_pref v berlaku bila terdapat string w ∈ Σ* sehingga v = uw (pohon biner berakar λ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan refleksif, antisimetris, transitif. 2. Identifikasi seluruh relasi liputan. 3. Tata simpul menurut level panjang atau jumlah faktor prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset awalan {λ, 0, 1, 00, 01, 10, 11}, λ ditutupi oleh 0 dan 1; 0 ditutupi oleh 00 dan 01; 1 ditutupi oleh 10 dan 11. Bentuk diagramnya tepat berupa pohon biner ber-tinggi 2. Latihan: Sebutkan semua pasangan tak-sebanding terhadap string '01' di poset tersebut. Kunci: {'1', '00', '10', '11'} (karena 'λ' dan '0' di bawahnya, sedangkan ia maksimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penggambaran pohon graf berorientasi pada layar komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8–9 dalam latihan gambar terstruktur. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis λ ⋖ 00 langsung tanpa melewati 0.</p>
  </details>

  <details>
  <summary><h3>B. Latihan menentukan minimal, maksimal, terkecil, dan terbesar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara presisi keempat jenis elemen ekstrem pada poset tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh elemen ekstrem pada tiga poset berhingga dan satu poset tak berhingga tanpa tertukar definisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian diagram berbentuk huruf Y terbalik, huruf W, dan menara ganda.</li>
    <li>Analisis poset S = {(x, y) ∈ ℤ^+ × ℤ^+ : x + y ≤ 5} dengan urutan produk.</li>
    <li>Verifikasi ketiadaan terkecil/terbesar pada poset tak terhubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poset tak terhubung adalah gabungan disjoin beberapa komponen diagram Hasse tanpa garis penghubung antar komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek setiap komponen terhubung secara terpisah untuk menemukan minimal dan maksimal lokal. 2. Gabungkan seluruh daftar. 3. Hanya bila jumlah minimal = 1 (pada poset berhingga), tetapkan sebagai elemen terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S = {1,2,3,4,5}² dengan syarat x+y ≤ 5 (urutan produk): minimal = terkecil = (1,1); maksimal = {(1,4), (2,3), (3,2), (4,1)}; tidak ada terbesar. Latihan: Tentukan elemen minimal dan maksimal dari poset ({2, 3, 4, 6, 8, 12, 18, 36}, |). Kunci: Minimal = {2, 3}; maksimal = {8, 36} (karena 8 ∤ 36 dan 12 | 36 serta 18 | 36).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau urutan tak-ketat ≼.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam latihan identifikasi Bab 10. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 18 ikut sebagai elemen maksimal pada contoh latihan di atas padahal 18 | 36.</p>
  </details>

  <details>
  <summary><h3>C. Latihan batas atas, batas bawah, supremum, infimum, dan uji kisi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan membedakan poset yang merupakan kisi dari yang bukan kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung UB, LB, sup, dan inf untuk beberapa subhimpunan B serta memutuskan apakah suatu poset adalah kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian kisi berlian M_3 dan kisi segilima N_5.</li>
    <li>Uji kegagalan kisi saat satu elemen atas atau bawah dihapus dari D_30.</li>
    <li>Perhitungan join/meet pasangan pada poset inklusi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kisi M_3 memiliki ⊥, ⊤, dan 3 elemen tengah saling tak-sebanding; kisi N_5 memiliki ⊥, ⊤, serta cabang kiri panjang 2 dan cabang kanan panjang 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil setiap pasangan elemen tak-sebanding {x, y}. 2. Cari x ∨ y = sup({x, y}) dan x ∧ y = inf({x, y}). 3. Nyatakan bukan kisi segera saat satu pasangan gagal memiliki sup atau inf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset ({1, 2, 3, 4, 6, 12, 24, 36}, |), untuk {4, 6} diperoleh UB = {12, 24, 36} sehingga sup = 12 (sebab 12 | 24 dan 12 | 36). Namun untuk {24, 36}, UB = ∅ sehingga poset ini bukan kisi. Latihan: Tentukan sup dan inf dari {{a}, {b}} di dalam poset P({a, b, c}) \ {{a, b}}. Kunci: UB = {{a, b, c}} (tunggal) ⇒ sup = {a, b, c}; LB = {∅} ⇒ inf = ∅.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema karakterisasi Birkhoff tentang kisi distributif bebas M_3 dan N_5.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 11 dengan dua contoh klasik teori kisi (M_3 dan N_5). Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan poset ({1, 2, 3, 4, 6, 12, 24, 36}, |) sebagai kisi karena lupa mengecek batas atas dari dua elemen maksimal {24, 36}.</p>
  </details>

  <details>
  <summary><h3>D. Latihan pengurutan topologis dan penghitungan rantai/anti-rantai</h3></summary>
  <p><strong>Catatan:</strong> Melatih penjadwalan tugas berprasyarat dan pengukuran tinggi/lebar poset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun seluruh urutan topologis valid bagi poset kecil 5–6 elemen serta menentukan pasangan rantai-terpanjang dan anti-rantai-terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencabutan simpul minimal satu per satu dengan penelusuran percabangan.</li>
    <li>Penghitungan tinggi (panjang rantai maksimum) dan lebar (anti-rantai maksimum).</li>
    <li>Pemisahan poset menjadi himpunan anti-rantai minimum (= tinggi poset, Teorema Mirsky).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi level (rank) mengelompokkan simpul menurut jarak maksimum dari elemen minimal; setiap level otomatis merupakan anti-rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hapus semua simpul minimal sekarang → itu Level 1. 2. Ulangi pada sisa poset → Level 2, dst. 3. Total level sama dengan tinggi poset (Teorema Mirsky).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset D_18 = {1, 2, 3, 6, 9, 18}: Level 1={1}, Level 2={2, 3}, Level 3={6, 9}, Level 4={18}. Tinggi = 4; lebar = 2. Latihan: Tentukan berapa banyak urutan topologis berbeda yang ada pada poset (D_6, |) = {1, 2, 3, 6}. Kunci: Tepat 2 urutan: (1, 2, 3, 6) dan (1, 3, 2, 6), sebab 1 harus pertama dan 6 harus terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penghitungan tepat jumlah ekstensi linear (#P-complete untuk poset umum).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 12 dalam latihan langsung. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan simpul 6 ke Level 2 pada (D_18, |) padahal 2 dan 3 masih belum dicabut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan dua poset melalui fungsi monoton dan isomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah dua poset berwujud beda sebenarnya memiliki struktur diagram Hasse identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dua poset isomorfis dengan merancang bijeksi pelestari urutan, atau menyangkalnya memakai invarian (tinggi, lebar, jumlah minimal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi peta monoton: x ≼_1 y ⇒ f(x) ≼_2 f(y).</li>
    <li>Syarat tambahan isomorfisma: f bijektif dan inversnya juga monoton (x ≼_1 y ⇔ f(x) ≼_2 f(y)).</li>
    <li>Contoh tandingan: bijeksi monoton belum tentu isomorfisma (contoh Δ_A → (A, ≤)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua poset isomorfis (P ≅ Q) bila mempunyai tepat satu struktur urutan yang sama (diagram Hasse sama setelah penggantian nama simpul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek invarian cepat: |P|=|Q|, jumlah minimal/maksimal, tinggi, lebar, dan jumlah rusuk Hasse. 2. Bila semua cocok, bangun bijeksi eksplisit dan uji semua pasangan liputan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poset (D_6, |) = {1,2,3,6} isomorfis dengan (P({x,y}), ⊆) via f(1)=∅, f(2)={x}, f(3)={y}, f(6)={x,y}. Sebaliknya, (D_8, |) (rantai 4) TIDAK isomorfis dengan (D_6, |) (berlian 4). Latihan: Apakah (D_12, |) isomorfis dengan (D_18, |)? Kunci: Ya! Karena 12 = 2²·3¹ dan 18 = 2¹·3² sama-sama berbentuk kisi 3×2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema representasi Birkhoff untuk kisi distributif berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pengamatan (9.D) dan menutup Workshop Bab 15. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua poset dengan jumlah simpul dan tinggi sama pasti isomorfis tanpa mengecek jumlah rusuk liputan maupun derajat simpul.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Relasi Ekuivalen dalam Pengelompokan dan Klasifikasi Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori relasi ekuivalen dan partisi ke arsitektur pengelompokan nyata: deduplikasi data, skema pelabelan, dan normalisasi atribut.</p>

  <details>
  <summary><h3>A. Merancang kunci klasifikasi agar bebas tumpang tindih dan celah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip kernel fungsi (1.D) untuk menjamin rancangan tabel selalu berpartisi rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang fungsi pemetaan kategori k : Data → Label sehingga pengelompokan data secara otomatis memenuhi sifat MECE (partisi sah).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan fungsi deterministik tunggal (satu record → tepat satu nilai kunci).</li>
    <li>Pemisahan atribut tunggal (partisi) dari tag majemuk (bukan partisi).</li>
    <li>Penanganan nilai kosong (NULL/lainnya) sebagai kelas khusus tersendiri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci klasifikasi (partition key) adalah fungsi total k : D → L yang menginduksi partisi serat {k^{-1}(ℓ) : ℓ ∈ Im(k)} pada himpunan data D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan k terdefinisi untuk setiap anggota D (tidak ada data tanpa kelas). 2. Pastikan k hanya mengembalikan tepat satu label (tidak ada data ganda). 3. Bentuk blok D_ℓ = {x ∈ D : k(x) = ℓ}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengelompokkan pelanggan berdasarkan 3 digit pertama kode pos membentuk partisi sah. Sebaliknya, mengelompokkan berdasarkan 'produk yang pernah dibeli' gagal karena satu pelanggan membeli banyak produk. Latihan: Mengapa fitur GROUP BY pada basis data relasional pada intinya membangun himpunan hasil bagi D/R? Kunci: Setiap nilai unik kolom pengelompokan mewakili satu kelas ekuivalen yang saling lepas dan melapisi seluruh baris tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perintah SQL lanjutan maupun optimasi indeks basis data (cakupan Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kernel fungsi (1.D) dan kategori MECE (5.D). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kolom bernilai majemuk (multi-tag) lalu menjumlahkan total baris per kategori dan heran mengapa hasilnya melebihi populasi asli.</p>
  </details>

  <details>
  <summary><h3>B. Deduplikasi data dan pemilihan representan kanonik (record linkage)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat representan (2.B) dengan penyatuan entri ganda pada daftar kontak atau katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan proses normalisasi string (huruf kecil, hapus spasi ganda) sebagai pembentuk relasi ekuivalen dan memilih satu representan bersih per kelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi f(s) = strip(lower(s)) sebelum membandingkan kesamaan.</li>
    <li>Penetapan aturan pemilihan representan kanonik (misal entri terbaru atau terlengkap).</li>
    <li>Risiko aturan kesamaan hampiran (fuzzy matching) yang tidak transitif!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi kanonik adalah fungsi f : S → S yang mengubah semua variasi penulisan setara menjadi satu bentuk baku tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan fungsi normalisasi f pada seluruh entri. 2. Kelompokkan entri berdasarkan kesamaan f(x) = f(y). 3. Pilih tepat satu representan kanonik dari tiap kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga baris {'Budi Santoso', 'budi santoso ', 'BUDI  SANTOSO'} seluruhnya dipetakan ke 'budi santoso' oleh fungsi normalisasi sehingga menyatu menjadi satu kelas tunggal. Latihan: Mengapa mencocokkan dua nama berdasarkan 'maksimal berbeda 1 huruf' (jarak Levenshtein ≤ 1) berbahaya untuk deduplikasi? Kunci: Relasi tersebut tidak transitif ('ani' ~ 'ali' ~ 'adi' ~ 'abi'), sehingga dapat menyatukan entri yang sebenarnya sangat berbeda (efek chaining).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma clustering hierarkis maupun pembelajaran mesin untuk resolusi entitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat representan (2.B) dan kegagalan transitif jarak (1.E). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan aturan 'mirip' yang tak transitif seolah-olah pasti menghasilkan pengelompokan independen urutan.</p>
  </details>

  <details>
  <summary><h3>C. Partisi berjenjang (hierarkis) melalui rantai penghalusan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep penghalusan partisi (4.D) pada taksonomi wilayah maupun struktur organisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rantai penghalusan 3 tingkat (contoh: Negara → Provinsi → Kabupaten) dan membuktikan sifat inklusi blok berjenjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan P_kabupaten ≼ P_provinsi ≼ P_negara.</li>
    <li>Agregasi metrik dari blok halus ke blok kasar (roll-up) dengan aman tanpa hitung ganda.</li>
    <li>Kapan agregasi berjenjang gagal (contoh: batas wilayah lintas provinsi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki klasifikasi valid membentuk rantai terurut pada himpunan partisi P_1 ≼ P_2 ≼ … ≼ P_k di mana setiap blok halus berada sepenuhnya di dalam tepat satu blok kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tiap elemen level bawah tepat punya satu induk di level atas. 2. Hitung agregasi level atas cukup dengan menjumlahkan agregasi blok anak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah penduduk suatu provinsi tepat sama dengan jumlah penduduk seluruh kabupaten/kota di dalamnya karena batas kabupaten membentuk penghalusan batas provinsi. Latihan: Jika suatu perusahaan memiliki staf yang melapor ke dua divisi sekaligus, mengapa penjumlahan jumlah staf antar-divisi tidak sama dengan total karyawan perusahaan? Kunci: Irisan kedua divisi tak kosong, melanggar syarat saling lepas partisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan gudang data OLAP secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep penghalusan (4.D) ke organisasi data bertingkat. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan penjumlahan rata-rata (mean of means) tanpa membobot ukuran tiap blok partisi.</p>
  </details>

  <details>
  <summary><h3>D. Menggabungkan dua kriteria pengelompokan dengan irisan relasi</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan bagaimana dua sistem pengelompokan independen diiriskan menjadi klasifikasi silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah segmen maksimum dan segmen aktual dari tabel silang (cross-tabulation) berbasis P_1 ∧ P_2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas jumlah sel tabel silang |P_1| × |P_2|.</li>
    <li>Pemisahan sel terisi (kelas aktual) dari sel kosong (kombinasi tak muncul).</li>
    <li>Analogi dengan irisan dua relasi ekuivalen R_1 ∩ R_2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel silang dua atribut merupakan perwujudan matriks dari partisi irisan P_1 ∧ P_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk pasangan label (ℓ_1, ℓ_2) untuk tiap objek x. 2. Kelompokkan objek berpasangan sama. 3. Hitung jumlah sel tak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyilang 3 tingkat pendidikan × 4 wilayah menghasilkan paling banyak 12 segmen. Bila tidak ada responden berpendidikan tinggi di wilayah D, maka indeks relasi aktualnya hanya 11. Latihan: Jika |P_1| = 5 dan |P_2| = 3 pada himpunan 10 objek, berapa batas atas jumlah blok di P_1 ∧ P_2? Kunci: min(5×3, 10) = 10 blok (tidak bisa melebihi jumlah objek asli).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji statistik independensi chi-square pada tabel kontingensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung irisan relasi (4.E) dan latihan (14.D). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan |P_1| × |P_2| sebagai jumlah blok aktual tanpa mengecek kemungkinan sel kosong maupun batas |A|.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi integritas pengelompokan memakai hukum penjumlahan disjoin</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan persamaan |A| = ∑ |C_i| sebagai pemeriksaan mutu (checksum) bagi laporan rekapitulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi adanya data tercecer atau hitung ganda dengan membandingkan ∑ |C_i| terhadap total populasi |A|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika ∑ |C_i| &lt; |A| ⇒ syarat liputan penuh dilanggar (ada data hilang/tak terklasifikasi).</li>
    <li>Jika ∑ |C_i| &gt; |A| ⇒ syarat saling lepas dilanggar (ada data terhitung ganda).</li>
    <li>Keseimbangan tepat ∑ |C_i| = |A| adalah syarat perlu (belum cukup) validitas partisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji checksum kardinalitas membandingkan jumlah ukuran seluruh blok terhadap ukuran himpunan semesta |A|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih Δ = (∑ |C_i|) − |A|. 2. Jika Δ ≠ 0, partisi pasti cacat. 3. Jika Δ = 0, lanjutkan uji cepat tak ada elemen ganda dan tak ada elemen hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah survei berjumlah 500 responden menampilkan rekap 4 kategori: 180 + 140 + 120 + 70 = 510. Karena Δ = +10 &gt; 0, pasti ada responden yang masuk lebih dari satu kategori. Latihan: Mengapa Δ = 0 saja belum menjamin bahwa partisi sah? Kunci: Bisa saja 1 responden tercecer (−1) dan 1 responden lain masuk dua kali (+1), sehingga totalnya kebetulan tetap |A|.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya mencakup penghitungan baris berhingga; tidak menggantikan audit kunci unik per elemen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum dua studi kasus lengkap di Bab 17 dan 18. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap total tabel sama dengan jumlah responden otomatis membuktikan tidak ada kategori yang tumpang tindih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Pengelompokan Siswa dan Penjadwalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan dua tema buku (ekuivalen dan urutan parsial) dalam skenario kampus dan sekolah: pembagian kelompok siswa serta urutan pengambilan mata kuliah.</p>

  <details>
  <summary><h3>A. Pembagian kelompok praktikum berbasis kesamaan kelas dan sesi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembagian 60 siswa ke beberapa kelompok praktikum menggunakan relasi ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah aturan pembagian kelompok siswa membentuk partisi sah dan menghitung indeks serta sisa pembagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan berbasis nomor absen modulo k (saling lepas dan merata).</li>
    <li>Analisis ketika dua kelas digabung dengan aturan 'sesi lab sama'.</li>
    <li>Penanganan sisa siswa ketika k tidak membagi habis total siswa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan absen mod k memetakan nomor urut siswa i ∈ {1, …, N} ke kelompok [(i−1) mod k] + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung q = ⌊N/k⌋ dan r = N mod k. 2. Sebanyak r kelompok berisi q+1 siswa dan k−r kelompok berisi q siswa. 3. Verifikasi r(q+1) + (k−r)q = N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 47 siswa dibagi menurut nomor absen mod 5, maka q = 9 dan r = 2; terdapat 2 kelompok berisi 10 siswa dan 3 kelompok berisi 9 siswa (20+27 = 47). Latihan: Jika dua siswa berelasi bila 'mengambil minimal satu mata kuliah sama', apakah ini relasi ekuivalen? Kunci: Tidak transitif; siswa A (Mat, Fis) ~ B (Fis, Kim) ~ C (Kim, Bio), tetapi A dan C tak punya mata kuliah bersama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penugasan optimal berdasar preferensi siswa (algoritma stable matching).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kongruensi modulo (Bab 6–7) dan aturan MECE (16.A). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis aturan 'punya satu teman/hobi/kelas bersama' sebagai relasi ekuivalen padahal gagal transitif.</p>
  </details>

  <details>
  <summary><h3>B. Pengelompokan nilai ujian menjadi rentang huruf mutu (A–E)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas interval kontinu agar tidak ada nilai desimal yang jatuh di celah antar huruf mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki tabel batas nilai huruf mutu yang tumpang tindih atau bercelah menjadi partisi sah dari interval [0, 100].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah desimal umum antara [70, 79] dan [80, 100] pada nilai 79,5.</li>
    <li>Perbaikan dengan interval setengah terbuka: [0,50), [50,60), [60,70), [70,85), [85,100].</li>
    <li>Konversi skor kontinu ke nilai indeks mutu (kernel fungsi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval setengah terbuka [a, b) = {x ∈ ℝ : a ≤ x &lt; b} menjamin titik batas b hanya masuk tepat satu kelas berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh titik batas 0 = t_0 &lt; t_1 &lt; … &lt; t_k = 100. 2. Gunakan [t_i, t_{i+1}) untuk semua blok awal dan [t_{k-1}, 100] untuk blok terakhir. 3. Uji nilai tepat pada setiap titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan batas A:[85,100], B:[70,85), C:[60,70), D:[50,60), E:[0,50), nilai 85,0 masuk tepat ke A; 84,99 masuk B. Latihan: Temukan kelemahan pada tabel skor bulat E:0–59, D:60–69, C:70–79, B:80–89, A:90–100 bila dosen memberi nilai 79,6. Kunci: Nilai 79,6 berada di celah terbuka (79, 80) sehingga melanggar syarat liputan penuh partisi [0, 100].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan kurva nilai normal (grading on a curve).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung contoh partisi interval (4.A) ke soal cerita pendidikan. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas tertutup ganda seperti [70, 85] dan [85, 100] sehingga nilai 85 terhitung pada dua huruf mutu sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Diagram Hasse dan urutan prasyarat mata kuliah (poset kurikulum)</h3></summary>
  <p><strong>Catatan:</strong> Membangun poset kurikulum dan menentukan mata kuliah pembuka, penutup, serta semester minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar diagram Hasse prasyarat 6–8 mata kuliah, menghitung tinggi rantai (jumlah semester minimum), dan merancang jadwal valid via Topological Sort.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi prasyarat langsung membentuk relasi liputan; prasyarat tak langsung mengikuti transitif.</li>
    <li>Jumlah semester minimum sama dengan tinggi poset (Teorema Mirsky).</li>
    <li>Identifikasi mata kuliah prasyarat dasar (elemen minimal) dan tugas akhir (maksimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat mata kuliah valid wajib membentuk DAG (graf berarah asiklik); bila ada siklus A≺B≺A maka kurikulum mustahil diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar semua panah prasyarat langsung. 2. Buang sisi transitif untuk diagram Hasse. 3. Bagi ke level semester dengan menghapus semua mata kuliah minimal berulang kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Kalkulus 1 ≺ Kalkulus 2 ≺ Persamaan Diferensial, Aljabar Linier ≺ Persamaan Diferensial, dan Logika ≺ Matematika Diskrit, maka tinggi poset = 3 semester minimum. Latihan: Jika ada syarat tambahan bahwa Mata Kuliah X dan Y saling menjadi prasyarat satu sama lain, aksioma poset mana yang dilanggar? Kunci: Aksioma antisimetris (X ≺ Y dan Y ≺ X padahal X ≠ Y).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan mahasiswa dapat mengambil tak terbatas mata kuliah paralel tiap semester (tanpa batas SKS).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan diagram Hasse (Bab 9), ekstrem (Bab 10), dan Topological Sort (12.D). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan prasyarat tak langsung ke diagram Hasse sehingga tampak membingungkan bagi penyusun jadwal.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan capaian siswa multibidang menggunakan dominansi Pareto</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan relasi ekuivalen (skor identik) dan urutan parsial (keunggulan di semua mapel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan peringkat non-dominasi (front Pareto) pada sekumpulan vektor nilai ujian 2–3 mata pelajaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siswa A mendominasi B bila nilai A ≥ B di semua mapel dan unggul ketat di minimal 1 mapel.</li>
    <li>Siswa dengan skor identik membentuk kelas ekuivalen dalam preorder.</li>
    <li>Siswa yang tak saling mendominasi membentuk anti-rantai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kumpulan vektor nilai ℝ^k, urutan produk memberi perbandingan jujur tanpa menimbang bobot subjektif antar pelajaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk tupel (nilai_1, nilai_2, nilai_3) untuk tiap siswa. 2. Eliminasi siswa yang terdominasi ketat oleh siswa lain. 3. Sisanya merupakan elemen maksimal (front Pareto).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Andi (90, 75), Budi (75, 90), Citra (80, 70), Dini (70, 70). Andi mendominasi Citra dan Dini; Budi mendominasi Dini (tidak Citra karena 75&lt;80). Front Pareto = {Andi, Budi}. Latihan: Tambahkan Eko (85, 85) ke daftar di atas. Bagaimana front Pareto berubah? Kunci: Eko tidak mendominasi Andi (85&lt;90) maupun Budi (85&lt;90), namun mengalahkan Citra dan Dini; front Pareto menjadi {Andi, Budi, Eko}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pembobotan AHP atau TOPSIS untuk memaksa peringkat tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung urutan produk (8.C) dan keputusan Pareto (12.E). Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan skor mentah (misal 90+75=165 vs 85+85=170) lalu menyimpulkan 170 mendominasi 165 secara Pareto.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi ekuivalen dan urutan: preorder kelas nilai menjadi urutan total</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana hasil bagi preorder P/~ selalu menghasilkan poset asli (hasil bagi kanonik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara menyatukan siswa bernilai sama menjadi satu kelas lalu mengurutkan antarkelas menjadi urutan total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi preorder: siswa A ≼ B ⇔ total_nilai(A) ≤ total_nilai(B).</li>
    <li>Ekstraksi bagian ekuivalen: A ~ B ⇔ (A ≼ B ∧ B ≼ A) ⇔ total_nilai(A) = total_nilai(B).</li>
    <li>Pembentukan urutan parsial ketat di atas himpunan hasil bagi S/~.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang preorder (S, ≼), relasi ~ didefinisikan oleh a ~ b ⇔ (a ≼ b ∧ b ≼ a) adalah relasi ekuivalen, dan relasi induksi [a] ≼* [b] ⇔ a ≼ b adalah urutan parsial pada S/~.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan semua elemen yang saling memenuhi a ≼ b dan b ≼ a ke satu kelas [a]. 2. Urutkan antar kelas memakai perwakilan mana pun (terdefinisi baik berkat transitif). 3. Sifat antisimetris otomatis berlaku di S/~.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 4 siswa memiliki skor {80, 90, 80, 95}, preorder skor berubah menjadi rantai total 3 kelas: [{A,C}:80] ≺ [{B}:90] ≺ [{D}:95]. Latihan: Buktikan sifat antisimetris [a] ≼* [b] ∧ [b] ≼* [a] ⇒ [a] = [b] pada S/~. Kunci: Dari definisi, a ≼ b dan b ≼ a, yang tepat merupakan definisi a ~ b sehingga [a] = [b].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan lanjut tentang topologi preorder (Alexandrov topology) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi ekuivalen (Bab 1–7) dan urutan (Bab 8–12) dalam satu teorema agung. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba langsung memaksa preorder ber-nilai kembar menjadi poset tanpa melewati proses pengkelasan S/~.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menyeluruh — Pengelompokan dan Pengurutan Barang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh piranti buku pada sistem inventaris gudang nyata: klasifikasi SKU berpartisi, urutan prioritas pemesanan, kisi atribut produk, dan validasi akhir.</p>

  <details>
  <summary><h3>A. Pemetaan inventaris SKU menggunakan partisi kategori bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Membangun skema partisi bersih untuk kode stok gudang (SKU) dari level besar hingga subkategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang struktur tiga tingkat SKU (Divisi → Kategori → Subkategori) dan memverifikasi ketiga syarat partisi pada katalog barang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap barang fisik unik memperoleh tepat satu kode SKU kanonik.</li>
    <li>Penghalusan hierarki: P_subkategori ≼ P_kategori ≼ P_divisi.</li>
    <li>Pencegahan SKU ganda untuk barang identik beda pemasok (deduplikasi 16.B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SKU (Stock Keeping Unit) merupakan representan kanonik bagi satu kelas barang identik di dalam gudang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar atribut pembeda wajib (merek, ukuran, warna). 2. Tetapkan fungsi pembentuk SKU k : Barang → Kode. 3. Pastikan semua barang masuk tepat satu blok SKU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 120 produk terbagi ke 3 divisi (Elektronik 50, Rumah 40, Kantor 30), maka 50+40+30 = 120 memenuhi uji checksum; tiap divisi selanjutnya dihaluskan lagi ke subkategori saling lepas. Latihan: Mengapa label promosi 'Diskon' dan 'Produk Baru' bukan partisi inventaris? Kunci: Satu barang bisa sekaligus 'Diskon' dan 'Produk Baru' (gagal saling lepas), serta banyak barang tidak termasuk keduanya (gagal liputan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem manajemen gudang perangkat lunak ERP secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep partisi (Bab 4–5) dan pengelompokan hierarkis (16.C). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan label kampanye musiman sebagai bagian dari kode SKU permanen.</p>
  </details>

  <details>
  <summary><h3>B. Partisi lokasi rak dan kongruensi kode slot penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sistem kode modular untuk membagi lorong dan nomor rak secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan daftar slot penyimpanan ke zona pengambilan menggunakan pembagian modulo dan memverifikasi keseimbangan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penomoran slot 0 s.d. M−1 dibagi ke k pekerja menggunakan aturan nomor mod k.</li>
    <li>Sifat saling lepas menjamin tidak ada dua pekerja berebut satu slot.</li>
    <li>Penggunaan irisan partisi (lorong × lantai) sebagai alamat unik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penugasan modular slot i ∈ {0, …, M−1} ke tim j = i mod k membentuk k kelas residu seimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran tiap blok residu mod k. 2. Gunakan irisan partisi (zona, tipe_suhu) untuk memisahkan barang beku dan kering. 3. Cek selisih ukuran maksimum-minimum antar tim ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 38 slot diberi nomor 0..37 dibagi ke 4 tim (mod 4): Tim 0 &amp; 1 masing-masing 10 slot, Tim 2 &amp; 3 masing-masing 9 slot (total 38). Latihan: Jika gudang memiliki 3 zona lantai dan 2 tipe suhu (kering, dingin), berapa banyak blok maksimum pada partisi irisan? Kunci: 3 × 2 = 6 blok (masing-masing berpeluang lebih kecil bila suatu lantai tak punya ruang dingin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi rute perjalanan pengambilan barang (Traveling Salesman Problem).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kongruensi modulo (Bab 6–7) dengan irisan partisi (16.D). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembagian mod k otomatis seimbang tanpa menghitung selisih bila jumlah slot tiap lorong berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Urutan parsial prioritas pengadaan dan ketergantungan perakitan barang</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan Bill of Materials (BOM) perakitan produk sebagai poset dan diagram Hasse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun diagram Hasse ketergantungan komponen barang rakitan, mengenali komponen dasar (minimal), produk jadi (maksimal), dan urutan perakitan valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi u ≺ v berarti komponen u wajib selesai sebelum v dapat dirakit.</li>
    <li>Elemen minimal = bahan baku mentah tanpa sub-komponen.</li>
    <li>Elemen maksimal = produk akhir siap kirim; jalur terpanjang = waktu tunggu minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bill of Materials (BOM) asiklik merupakan poset komponen (C, ≼) yang diurutkan dari bahan mentah ke produk akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua relasi 'bagian langsung dari'. 2. Buang semua hubungan transitif untuk menggambar diagram Hasse. 3. Jalankan Topological Sort untuk merancang urutan stasiun perakitan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada perakitan sepeda sederhana: Baut, Pelek, Ban → Roda; Roda, Rangka, Stang → Sepeda. Tinggi poset = 3 tahap; urutan topologis menempatkan semua bahan mentah sebelum sub-rakitan Roda, lalu Sepeda terakhir. Latihan: Apa konsekuensi jika diagram BOM memiliki siklus A ≺ B ≺ C ≺ A? Kunci: Melanggar antisimetris sehingga perakitan buntu (deadlock) dan mustahil dimulai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengali kuantitas komponen atau kalkulasi biaya BOM secara akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan diagram Hasse (Bab 9) dan Topological Sort (12.D) ke manufaktur. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan ketergantungan tidak langsung (bahan baku memengaruhi produk akhir) saat menganalisis dampak keterlambatan.</p>
  </details>

  <details>
  <summary><h3>D. Kisi spesifikasi barang berdasarkan bundel fitur (P(Fitur), ⊆)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tingkatan paket produk (dasar, menengah, lengkap) sebagai subposet dari himpunan kuasa fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan paket gabungan minimal (join = supremum) dan fitur bersama (meet = infimum) dari dua bundel spesifikasi barang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model inklusi: paket A ≼ B bila semua fitur A termuat di B.</li>
    <li>Join (A ∨ B = A ∪ B): bundel terkecil yang memenuhi kebutuhan kedua pengguna.</li>
    <li>Meet (A ∧ B = A ∩ B): fitur inti bersama pada kedua paket.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bundel fitur membentuk kisi inklusi apabila setiap gabungan dan irisan fitur juga tersedia sebagai varian produk sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Representasikan tiap paket sebagai subhimpunan dari F = {f_1, …, f_k}. 2. Hitung A ∨ B dan A ∧ B di dalam katalog tersedia. 3. Identifikasi paket minimal (dasar) dan maksimal (flagship).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan fitur F = {GPS, Kamera, 5G}: Paket A = {GPS, Kamera} dan B = {Kamera, 5G} mempunyai fitur inti bersama A ∧ B = {Kamera} dan paket lengkap terkecil A ∨ B = {GPS, Kamera, 5G}. Latihan: Jika varian {Kamera} dihapus dari P(F) sehingga katalog menjadi {∅, {GPS}, {5G}, {GPS,Kamera}, {Kamera,5G}, {GPS,Kamera,5G}}, apakah katalog tetap membentuk kisi? Kunci: Ya; LB({{GPS,Kamera}, {Kamera,5G}}) = {∅} (tunggal, sebab {GPS} ⊈ {Kamera,5G} dan {5G} ⊈ {GPS,Kamera}), sehingga inf = ∅ tetap ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan harga optimal bundel produk secara mikroekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan struktur kisi dan join/meet (11.D) ke perancangan katalog produk. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu himpunan bagian dari P(F) langsung gagal menjadi kisi hanya karena satu irisan tidak ada tanpa mengecek elemen terbesar LB di dalam katalog.</p>
  </details>

  <details>
  <summary><h3>E. Preorder skor kualitas pemasok dan penyederhanaan menjadi poset hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh teknik buku: relasi ekuivalen, hasil bagi, urutan parsial, dan seleksi Pareto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi preorder kualitas pemasok barang, mengelompokkan pemasok bernilai sama menjadi kelas ekuivalen, dan menentukan urutan tier teratas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi vektor (ketepatan waktu, harga kompetitif, retur rendah).</li>
    <li>Pemisahan tier melalui pengkelasan nilai sama (A ~ B).</li>
    <li>Penentuan pemasok prioritas utama dari elemen maksimal poset hasil bagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi multi-kriteria pemasok menghasilkan preorder produk yang direduksi menjadi poset hasil bagi S/~ dengan kelas ekuivalen berisi pemasok berkualifikasi identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Skor tiap pemasok pada kriteria baku. 2. Satukan pemasok bervektor identik ke satu kelas [p]. 3. Tentukan seluruh kelas maksimal sebagai daftar pendek (shortlist) pemasok unggulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok P1(9,8), P2(9,8), P3(8,9), P4(7,7). Kelas [P1]={P1,P2} dan [P3]={P3} keduanya mendominasi [P4]={P4}, namun saling tak-sebanding; keduanya masuk tier teratas. Latihan: Jika P5(9,9) masuk ke daftar di atas, bagaimana struktur elemen terbesar berubah? Kunci: Muncul satu elemen terbesar tunggal yaitu [P5]={P5} yang mendominasi seluruh pemasok lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan faktor risiko geopolitik maupun kontrak hukum ke dalam model urutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung reduksi preorder (17.E) dalam konteks manajemen barang nyata. Sumber: Davey, B. A., &amp; Priestley, H. A. (2002), Introduction to Lattices and Order, ed. 2, Cambridge University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa peringkat tunggal di antara pemasok yang tak saling mendominasi tanpa menjelaskan bobot trade-off yang dipilih.</p>
  </details>

  <details>
  <summary><h3>F. Audit menyeluruh studi kasus dan daftar periksa validasi model</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh buku dengan satu protokol audit akhir atas rancangan pengelompokan dan pengurutan barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan akhir suatu sistem katalog barang dengan memeriksa empat gerbang: partisi SKU, kongruensi lokasi, asiklik BOM, dan konsistensi kisi/Pareto.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerbang 1: Uji MECE &amp; checksum ∑|SKU| = total jenis barang.</li>
    <li>Gerbang 2: Uji seimbang slot penyimpanan mod k dan bebas konflik zona.</li>
    <li>Gerbang 3–4: Uji bebas siklus pada urutan perakitan dan transparansi kriteria peringkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit integritas model relasional memastikan setiap keputusan klasifikasi maupun pengurutan pada sistem nyata mematuhi aksioma matematika yang mendasarinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tiga syarat partisi pada SKU. 2. Periksa sisa pembagian pada alokasi slot. 3. Periksa antisimetris/transitif pada BOM. 4. Periksa kembali pasangan tak-sebanding pada evaluasi pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah katalog 500 barang lulus semua gerbang bila tak ada kode duplikat (500 blok unik), alokasi rak mod 5 seimbang (100 per tim), BOM punya urutan topologis valid tanpa siklus, dan shortlist pemasok dihitung dari front Pareto sejati. Latihan: Jika audit menemukan satu siklus pada BOM sekaligus 3 barang belum berkode SKU, aksioma mana saja yang dilanggar? Kunci: Siklus melanggar antisimetris urutan parsial; 3 barang tanpa SKU melanggar liputan penuh partisi (dan refleksif relasi pengelompokan).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan 18 bab Buku 28; pengembangan ke fungsi injektif/surjektif/bijektif dilanjutkan di Buku 29.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1–18 dan mengantarkan pembaca langsung ke Buku 29 (Fungsi: Injektif, Surjektif, dan Bijektif). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §9.5–9.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup audit model hanya setelah memeriksa penjumlahan kategori (checksum) tanpa memverifikasi sifat bebas siklus pada urutan ketergantungan.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Davey, B. A., &amp; Priestley, H. A. (2002). <em>Introduction to Lattices and Order</em>, ed. 2. Cambridge University Press. ISBN 978-0-521-78451-1.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em>, ed. 5. Cengage Learning. ISBN 978-93-5573-102-9.</li>
  <li>Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em>. MIT OpenCourseWare (CC BY-NC-SA 3.0). https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em>, ed. 8. McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Velleman, D. J. (2019). <em>How to Prove It: A Structured Approach</em>, ed. 3. Cambridge University Press. ISBN 978-1-108-42418-9.</li>
</ul>
