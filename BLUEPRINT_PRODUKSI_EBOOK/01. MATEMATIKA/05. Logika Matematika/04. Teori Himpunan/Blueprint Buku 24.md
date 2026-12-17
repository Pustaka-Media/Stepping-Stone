<h1>Pasangan Kartesian, Himpunan Kuasa, dan Kardinalitas</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> pasangan kartesian, himpunan kuasa, dan kardinalitas termasuk pengantar himpunan tak hingga; operasi himpunan menjadi milik Buku 22–23, fungsi sebagai relasi kartesian menjadi milik Buku 29–30, teori kardinalitas lanjut menjadi milik jenjang S2.</p>
<p><strong>Identitas &amp; Kedudukan Buku:</strong> Bidang 01. Matematika | Cabang 05. Logika Matematika | Rumpun 04. Teori Himpunan | Nomor Buku: 24. Sasaran pembaca ialah mahasiswa tahun pertama dan pembelajar mandiri yang telah menguasai notasi himpunan (Buku 20), diagram Venn (Buku 21), serta operasi dan identitas dasar himpunan (Buku 22–23).</p>

<details>
<summary><h2>Bab 1: Pasangan berurutan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun fondasi pasangan berurutan (a, b) dari intuisi posisi hingga pengkodean Kuratowski dan uji kesamaan dua pasangan. Pembahasan dibatasi pada dua komponen; tiga komponen dan perkalian antar-himpunan menunggu Bab 2 dan Bab 3.</p>
  <details>
  <summary><h3>A. Urutan komponen dan sensitivitas posisi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan mengapa pertukaran posisi pertama dan kedua mengubah objek matematis pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara eksplisit bahwa (a, b) berbeda dari (b, a) kapan pun a ≠ b, serta menafsirkan peran koordinat pertama dan kedua dalam struktur data biner. [S4]</p>
  <h4>Poin bahasan</h4><p>Konsep posisi terindeks; makna pasangan asimetris seperti pasangan (kota, suhu) atau (masukan, keluaran); pembedaan pasangan identitas (x, x) dari pasangan berbeda. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan berurutan ditulis (a, b) dengan a disebut koordinat pertama (absis) dan b koordinat kedua (ordinat). Persyaratan aksiomatis: (a, b) = (c, d) ⇔ (a = c ∧ b = d). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketaksamaan urutan: (1) periksa apakah a = b; (2) jika a ≠ b, bandingkan posisi pertama; (3) karena a ≠ b, maka (a, b) ≠ (b, a). Khusus a = b, berlaku (a, a) = (a, a). Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik P(3, −2) dan Q(−2, 3) menempati kuadran berbeda (IV vs II). Latihan: tentukan nilai t agar (2t − 1, 5) = (7, 5) sekaligus buktikan (t, 5) ≠ (5, t) untuk t = 4. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada makna urutan dan aksioma kesamaan dua komponen; belum membahas representasi himpunan Kuratowski maupun produk Kartesian A × B. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi utama sebelum subbab lambang kurung serta seluruh perkalian Kartesian pada Bab 2. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Banyak pemula mengira (a, b) = (b, a) karena terbiasa dengan sifat komutatif penjumlahan a + b = b + a atau himpunan {a, b} = {b, a}. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Lambang kurung lengkung dan konvensi penulisan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan notasi pasangan berurutan (a, b) dari kurung kurawal {a, b}, interval terbuka (a, b), dan pengelompokan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali konteks semantik tanda kurung lengkung dalam teks matematika sehingga tidak mencampuradukkan pasangan terurut dengan interval real atau faktorisasi aljabar. [S3]</p>
  <h4>Poin bahasan</h4><p>Konvensi delimiter dalam teori himpunan; penggunaan tanda koma vs titik koma di buku Eropa; disambiguasi antara (2, 5) sebagai titik bidang dan (2, 5) = {x ∈ ℝ : 2 < x < 5}. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi standar Anglo-Amerika memakai (a, b) untuk pasangan dan ⟨a, b⟩ bila ada risiko tabrakan dengan interval terbuka; di bahasa Indonesia sering dipakai tanda koma atau titik koma (a; b) untuk bilangan desimal. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur disambiguasi: (1) baca domain deklarasi sebelum simbol (mis. ∈ ℝ² atau ⊆ ℝ); (2) periksa kata kerja penghubung (titik, vektor, vs selang); (3) ubah ke ⟨a, b⟩ bila satu paragraf memuat titik dan interval sekaligus. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kalimat "ambil (1, 3) ∈ ℝ²" jelas menyatakan titik; pada "f kontinu pada (1, 3)" menyatakan interval terbuka. Latihan: tulis ulang soal berisi selang (0,5; 1,5) dan titik (0,5; 1,5) memakai notasi ⟨·,·⟩ agar bebas tafsir ganda. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tata tulis dan disambiguasi tanda kurung pada pasangan dua elemen; konvensi notasi himpunan umum telah tuntas di Buku 20. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Memperkuat subbab A dengan standar tipografi yang dipakai konsisten saat menggambar titik pada subbab C. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menganggap (1, 2) otomatis selalu himpunan titik atau menulis (1,5, 2,3) tanpa titik koma sehingga terbaca sebagai tripel atau kuadrupel. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Koordinat bidang dan pemodelan situasi nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan pasangan berurutan dengan bidang Kartesius ℝ² dan tabel berpasangan pada konteks sains serta basis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fenomena berdimensi dua ke pasangan berurutan yang konsisten serta membaca kembali koordinat pertama dan kedua dengan satuan yang benar. [S4]</p>
  <h4>Poin bahasan</h4><p>Sistem sumbu ortogonal x–y; kuadran I sampai IV; pasangan non-numerik seperti (kode_matkul, nilai_huruf); pembacaan pasangan sebagai baris dua kolom dalam tabel relasional. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Titik P ∈ ℝ² dinyatakan P = (x, y) dengan x jarak berarah dari sumbu-y dan y jarak berarah dari sumbu-x; komponen dapat berasal dari domain berbeda (mis. String × ℕ). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) tetapkan arti posisi pertama beserta satuannya; (2) tetapkan arti posisi kedua; (3) tulis himpunan pasangan hasil pengamatan; (4) validasi tidak ada pertukaran posisi antarbaris. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jadwal suhu di Banda Aceh dicatat (jam, °C) = (06, 25), (12, 32), (18, 28); membalik menjadi (25, 06) merusak makna fisik. Latihan: buat model pasangan untuk (nomor_loker, pemilik) dari 4 loker dan tentukan mana yang sah. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi y = f(x), grafik turunan, atau transformasi geometri; fokus berhenti pada pasangan sebagai objek penyimpanan dua komponen. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi abstrak subbab B ke intuisi geometris sebelum masuk pembedaan formal dengan himpunan pada subbab D. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan pada posisi yang sama (mis. satu baris (jam, °C) lalu baris berikut (°C, jam)) sehingga grafik menjadi salah tafsir. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>D. Pembedaan tegas pasangan (a, b) terhadap himpunan {a, b}</h3></summary>
  <p><strong>Catatan:</strong> Mengkontraskan tiga sifat inti yang memisahkan pasangan berurutan dari himpunan dua elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pasangan berurutan dan himpunan berdasarkan kepekaan urutan, pengulangan anggota, dan ukuran komponen menggunakan contoh penyangkal nyata. [S1]</p>
  <h4>Poin bahasan</h4><p>Aksioma ekstensionalitas pada {a, b} = {b, a}; penyusutan {a, a} = {a} vs (a, a) tetap dua posisi; perbandingan jumlah objek pada pasangan berulang vs singleton. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan berlaku {a, b} = {b, a} dan |{a, a}| = 1; untuk pasangan berurutan (a, a) tetap memiliki indeks 1 dan indeks 2 yang bernilai a, sedangkan (a, b) = (b, a) ⇔ a = b. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks uji 3 pertanyaan: (1) Apakah pertukaran elemen mengubah identitas? (2) Apakah pengulangan elemen dihilangkan? (3) Apakah dua elemen sama tetap tercatat dua kali? Jawab Ya–Tidak–Ya → pasangan; Tidak–Ya–Tidak → himpunan. Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {3, 3} = {3} beranggota 1, tetapi (3, 3) memiliki dua koordinat sama. Latihan: evaluasi kebenaran (i) {2, 5} = {5, 2}, (ii) (2, 5) = (5, 2), (iii) (2, 2) = {2}, lalu beri bukti satu kalimat tiap butir. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Operasi dasar himpunan seperti gabungan dan irisan sudah tuntas di Buku 22; di sini hanya membandingkan struktur pasangan dengan himpunan biasa. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke konstruksi formal Kuratowski pada subbab E yang menanamkan pasangan ke dalam bahasa himpunan murni. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Menulis {2, 5} = (2, 5) atau menyatakan pasangan (4, 4) hanya punya satu elemen seperti himpunan {4, 4}. Sumber: [S2]</p>
  </details>
  <details>
  <summary><h3>E. Definisi Kuratowski dan pembuktian sifat karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pasangan berurutan dibangun murni dari himpunan melalui konstruksi Kazimierz Kuratowski (1921).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sifat fundamental (a, b) = (c, d) ⇔ (a = c ∧ b = d) langsung dari definisi himpunan {{a}, {a, b}} tanpa mengasumsikan pasangan sebagai konsep primitif. [S7]</p>
  <h4>Poin bahasan</h4><p>Latar belakang historis Kuratowski (1921) dan penyederhanaan dibanding Wiener (1914); definisi (a, b)_K := {{a}, {a, b}}; analisis kasus a = b dan a ≠ b dalam pembuktian kesamaan. Sumber: [S7]</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi Kuratowski: (a, b) := {{a}, {a, b}} ∈ 𝒫(𝒫(A ∪ B)). Jika a = b, maka (a, a) = {{a}, {a, a}} = {{a}}. Sumber: [S2][S7]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti arah maju (⇒): asumsikan {{a}, {a, b}} = {{c}, {c, d}}. Kasus 1: a = b ⇒ {{a}} = {{c}, {c, d}} ⇒ {c} = {a} = {c, d} ⇒ a = c = d = b. Kasus 2: a ≠ b ⇒ {a} elemen tunggal satu-satunya sehingga {a} = {c} ⇒ a = c, lalu {a, b} = {a, d} ⇒ b = d. Sumber: [S2][S7]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konstruksi (1, 2) = {{1}, {1, 2}} sedangkan (2, 1) = {{2}, {1, 2}}, tampak jelas berbeda karena {1} ≠ {2}. Latihan: tuliskan bentuk Kuratowski untuk (0, ∅) dan (∅, 0) dengan 0 = ∅, lalu periksa mengapa keduanya berbeda bila 0 ≠ 1 = {∅}. Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pembuktian dasar di teori himpunan naif/ZF; aksioma pasangan formal dan peringkat von Neumann dibahas di teori himpunan lanjut jenjang S2. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menyediakan landasan formal bahwa seluruh pasangan berurutan, produk Kartesian, dan relasi dapat direduksi menjadi himpunan. Sumber: [S7]</p>
  <h4>Kesalahan umum</h4><p>Mengira definisi {{a}, {b}} cukup untuk pasangan berurutan; padahal {{a}, {b}} = {{b}, {a}} gagal menangkap urutan! Sumber: [S1]</p>
  </details>
  <details>
  <summary><h3>F. Uji kesamaan pasangan aljabar dan penyelesaian sistem</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan persamaan dua komponen berbentuk (f(x, y), g(x, y)) = (p, q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan persamaan satu pasangan berurutan menjadi sistem dua persamaan serentak, menyelesaikannya, dan melakukan substitusi balik untuk memverifikasi keabsahan solusi. [S4]</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi (x + y, x − y) = (10, 4) menjadi sistem linier dua peubah; kasus nonlinier sederhana seperti (x², y + 1) = (9, 5); solusi jamak atau tanpa solusi pada domain terbatas. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat dasar: (E₁, E₂) = (F₁, F₂) ⇔ E₁ = F₁ ∧ E₂ = F₂. Konjungsi (∧) mewajibkan kedua komponen terpenuhi bersamaan oleh nilai peubah yang sama. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pecah menjadi dua persamaan skalar; (2) selesaikan sistem dengan substitusi atau eliminasi; (3) periksa syarat domain peubah (mis. x ∈ ℕ); (4) substitusi kembali tiap pasangan akar ke kedua koordinat awal. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (2x + y, 3x − y) = (11, 9) ⇒ 5x = 20 ⇒ x = 4, y = 3; uji balik: (2(4)+3, 3(4)−3) = (11, 9). Latihan: cari seluruh pasangan (x, y) ∈ ℤ × ℤ yang memenuhi (x² − 1, x + y) = (8, 5). Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian sistem linier n peubah memakai matriks atau eliminasi Gauss; fokus murni pada aplikasi aksioma kesamaan pasangan. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dengan kesiapan aljabar penuh untuk membangun himpunan seluruh pasangan (A × B) pada Bab 2. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai x dari komponen pertama tanpa mencocokkan apakah x yang sama juga memenuhi komponen kedua, sehingga menghasilkan solusi semu. Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perkalian Kartesian dua himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas gagasan pasangan tunggal menjadi himpunan seluruh pasangan berurutan A × B, lengkap dengan metode daftar, kisi/tabel, sifat terhadap himpunan kosong, dan pengujian keanggotaan.</p>
  <details>
  <summary><h3>A. Definisi formal A × B dalam notasi pembentuk himpunan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan perkalian Kartesian dua himpunan sebarang A dan B secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi set-builder A × B dan menentukan nilai kebenaran keanggotaan (x, y) ∈ A × B untuk himpunan hingga maupun tak hingga. [S1]</p>
  <h4>Poin bahasan</h4><p>Pengantar historis René Descartes dan sistem koordinat; pembentuk himpunan {(a, b) : a ∈ A ∧ b ∈ B}; perbedaan domain A (faktor kiri) dan B (faktor kanan). Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>A × B := {(a, b) | a ∈ A dan b ∈ B}. Notasi keanggotaan: p ∈ A × B ⇔ ∃a ∈ A, ∃b ∈ B sedemikian hingga p = (a, b). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keanggotaan elemen (u, v) ∈ A × B: (1) periksa u ∈ A; (2) periksa v ∈ B; (3) hanya jika keduanya benar, simpulkan (u, v) ∈ A × B; jika salah satu gagal, (u, v) ∉ A × B. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {p, q} dan B = {1, 2, 3} menghasilkan A × B = {(p,1), (p,2), (p,3), (q,1), (q,2), (q,3)}. Latihan: untuk A = {x ∈ ℤ : 0 ≤ x ≤ 2} dan B = {y ∈ ℤ : y ganjil, 1 ≤ y ≤ 5}, daftar seluruh anggota A × B dan uji (2, 4) ∈ A × B. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi atau relasi khusus sebagai himpunan bagian dari A × B (bagian Buku 29–30). Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep pasangan berurutan Bab 1 sebagai elemen pembangun seluruh objek pada bab ini. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menulis A × B dengan elemen skalar {a, b} alih-alih pasangan terurut {(a, b)}, atau menukar posisi faktor kiri dan kanan. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Pendaftaran sistematis dengan metode leksikografis dan pohon</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada pasangan yang terlewat atau tertulis ganda saat mendaftar A × B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan daftar lengkap A × B secara deterministik memakai pengurutan tetap atau diagram pohon dua tingkat. [S5]</p>
  <h4>Poin bahasan</h4><p>Penelusuran bersarang (for a in A, for b in B); struktur cabang pohon keputusan dua lapis; pemeriksaan kelengkapan melalui jumlah cabang daun. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A = {a₁, …, aₘ} dan B = {b₁, …, bₙ}, baris ke-i memuat pasangan (aᵢ, b₁), …, (aᵢ, bₙ) sehingga tepat ada m blok masing-masing berisi n pasangan. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma leksikografis: (1) urutkan elemen A dan B; (2) fiksasi a₁ lalu pasangkan dengan seluruh bⱼ; (3) ulangi sampai aₘ; (4) verifikasi jumlah pasangan sama dengan m × n dan tidak ada duplikat. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {M, K} (baju), B = {H, P, C} (celana) → 2 tingkat pohon memberi 6 daun: (M,H), (M,P), (M,C), (K,H), (K,P), (K,C). Latihan: susun diagram pohon untuk {α, β, γ} × {10, 20} dan cocokkan daftar daunnya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada daftar berhingga berukuran kecil hingga sedang; perkalian tiga himpunan dipindahkan ke Bab 3. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi perkalian untuk pembuktian rumus |A × B| = |A|·|B| pada Bab 10. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Melakukan pencacahan acak tanpa mengunci elemen pertama sehingga pasangan seperti (M, P) terlewat atau tertulis dua kali. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Visualisasi kisi tabel dan bidang koordinat Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan A × B sebagai kisi titik dua dimensi, matriks baris-kolom, serta daerah persegi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan A × B ke representasi geometris titik diskrit, tabel silang, dan persegi panjang [a, b] × [c, d] pada ℝ². [S3]</p>
  <h4>Poin bahasan</h4><p>Kisi titik (lattice) untuk ℤ × ℤ; representasi tabel silang (baris = A, kolom = B); daerah kontinu hasil kali dua interval tertutup/terbuka. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ², produk [a, b] × [c, d] = {(x, y) ∈ ℝ² : a ≤ x ≤ b ∧ c ≤ y ≤ d} membentuk persegi panjang tertutup dengan sisi batas tegas. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara menggambar: (1) tempatkan himpunan A pada sumbu mendatar; (2) tempatkan himpunan B pada sumbu tegak; (3) tarik garis panduan tegak dari titik A dan mendatar dari titik B; (4) beri titik penuh atau arsiran pada perpotongan (garis putus-putus untuk batas interval terbuka). Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [1, 4] × [2, 3] adalah persegi panjang berlebar 3 dan bertinggi 1 dengan luas 3. Latihan: sketsakan {1, 2, 3} × [0, 2] pada ℝ² dan jelaskan mengapa hasilnya berupa tiga ruas garis sejajar sumbu-y. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integral lipat dua atau geometri analitik kurva; gambar hanya bertujuan memperjelas struktur Cartesian product. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan koordinat Bab 1.C dengan ruang sampel kontinu di cabang Probabilitas dan Kalkulus multipeubah. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menggambar [1, 4] × {2, 3} sebagai persegi panjang penuh berisi titik interior, padahal hanya dua ruas garis mendatar! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Kasus degenerasi: perkalian dengan himpunan kosong dan kuadrat A²</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua kasus khusus penting yaitu A × ∅ = ∅ × A = ∅ dan notasi pangkat A² = A × A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara logis mengapa perkalian dengan himpunan kosong selalu kosong dan membedakan A² dari kuadrat aritmatika bilangan. [S2]</p>
  <h4>Poin bahasan</h4><p>Pembuktian melalui kontradiksi untuk A × ∅ = ∅; sifat penyerap himpunan kosong; definisi A² = A × A dan makna diagonal Δ_A = {(a, a) : a ∈ A}. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema penyerapan: ∀A, A × ∅ = ∅ × A = ∅. Notasi kuadrat Kartesian: A² := A × A = {(a₁, a₂) : a₁, a₂ ∈ A}. Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti A × ∅ = ∅: andaikan ∃p ∈ A × ∅, maka p = (a, b) dengan a ∈ A dan b ∈ ∅. Ini kontradiksi karena ∅ tidak memiliki anggota. Jadi A × ∅ = ∅. Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika B = {0, 1}, maka B² = {(0,0), (0,1), (1,0), (1,1)} berisi 4 string biner panjang 2, sedangkan B × ∅ = ∅. Latihan: buktikan bahwa jika A × B = ∅, maka A = ∅ atau B = ∅ (konvers teorema). Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Konsep ∅ sebagai anggota himpunan kuasa 𝒫(∅) = {∅} dibedakan di Bab 5; tidak dibahas sebagai produk di sini. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus batas penting saat memverifikasi hukum distributif dan sifat non-komutatif pada Bab 4. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira A × ∅ = A (seperti sifat identitas A ∪ ∅ = A) atau menulis {∅} sebagai hasil dari A × ∅. Sumber: [S2]</p>
  </details>
  <details>
  <summary><h3>E. Pengenalan subhimpunan A × B dan uji himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan produk Kartesian utuh dari sekadar himpunan bagian sebarang R ⊆ A × B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu himpunan pasangan berurutan merupakan produk Kartesian utuh berbentuk X × Y atau hanya subhimpunan tak-faktorable dari A × B. [S1]</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup agar R = X × Y (sifat persegi panjang / cross-product property); proyeksi π₁(R) dan π₂(R); contoh subhimpunan diagonal {(1,1), (2,2)} yang bukan produk dua himpunan. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan R ⊆ A × B. Proyeksi pertama π₁(R) = {a : ∃b, (a, b) ∈ R} dan proyeksi kedua π₂(R) = {b : ∃a, (a, b) ∈ R}. Selalu R ⊆ π₁(R) × π₂(R). Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji faktorisasi R: (1) hitung X = π₁(R) dan Y = π₂(R); (2) bentuk produk X × Y; (3) jika setiap (x, y) ∈ X × Y ada dalam R, maka R = X × Y; jika ada minimal satu pasangan absen, R bukan produk Kartesian. Sumber: [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = {(1,1), (2,2)} memiliki π₁(R) = {1,2} dan π₂(R) = {1,2}, namun (1,2) ∉ R sehingga R ≠ X × Y. Latihan: uji apakah S = {(1,a), (1,b), (3,a), (3,b)} dapat ditulis sebagai hasil kali Kartesian. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Definisi relasi biner, sifat refleksif/simetris/transitif, dan kelas ekuivalensi menjadi hak milik Buku 28–29. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Memberi fondasi struktural untuk memahami batas antara produk Kartesian penuh dan subhimpunan umum sebelum beralih ke 3 dimensi pada Bab 3. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap himpunan pasangan berurutan otomatis dapat dipecah kembali menjadi A × B tanpa mengecek kelengkapan kisi. Sumber: [S1]</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perkalian Kartesian tiga himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pasangan berurutan ke tripel berurutan (a, b, c) dan produk tiga faktor A × B × C, sekaligus menyoroti perbedaan halus antara pengelompokan bersarang ((A × B) × C) dan tripel datar.</p>
  <details>
  <summary><h3>A. Tripel berurutan dan generalisasi n-tupel</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tripel berurutan (a, b, c) serta aturan kesamaan tiga komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat kesamaan dua tripel berurutan dan membedakan seluruh 3! = 6 permutasi urutan dari tiga elemen berbeda. [S4]</p>
  <h4>Poin bahasan</h4><p>Perluasan dari pasangan ke tripel dan tupel-n secara umum; posisi indeks 1, 2, 3; konvensi penamaan (x, y, z) dalam ruang tiga dimensi. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>(a₁, a₂, a₃) = (b₁, b₂, b₃) ⇔ a₁ = b₁ ∧ a₂ = b₂ ∧ a₃ = b₃. Secara rekursif dapat dikonstruksi sebagai ((a₁, a₂), a₃). Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesamaan tripel: periksa komponen ke-1, ke-2, dan ke-3 satu per satu; jika satu saja berbeda, kedua tripel tidak sama. Untuk menghitung variasi urutan tiga elemen berbeda, gunakan 3 × 2 × 1 = 6 permutasi. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1, 2, 3) ≠ (1, 3, 2) karena komponen kedua berbeda. Latihan: tentukan nilai (x, y, z) agar (x + y, y + z, z + x) = (7, 9, 8) dengan langkah eliminasi lengkap. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Aljabar vektor 3D (dot product, cross product) menjadi ranah Aljabar Linier; di sini hanya fokus pada struktur tupel. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pasangan Bab 1–2 ke ruang berdimensi tiga sebelum membandingkan kurung bersarang pada subbab C. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan hanya berlaku pada dua komponen awal dan posisi kedua-ketiga boleh dipertukarkan. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Perkalian A × B × C dan pohon tiga tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh tripel pada A × B × C secara sistematis menggunakan pohon tiga cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar anggota A × B × C tanpa duplikasi atau kehilangan elemen menggunakan diagram pohon tiga lapis dan notasi pembentuk himpunan. [S5]</p>
  <h4>Poin bahasan</h4><p>Definisi A × B × C = {(a, b, c) : a ∈ A, b ∈ B, c ∈ C}; pelipatan cabang pohon tingkat 1 (A), tingkat 2 (B), tingkat 3 (C); pengurutan leksikografis tiga kunci. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>A × B × C := {(a, b, c) | a ∈ A ∧ b ∈ B ∧ c ∈ C}. Bila A, B, C berhingga dengan ukuran m, n, k maka total daun pohon adalah m·n·k. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah daftar: (1) urutkan A, B, C; (2) pilih satu aᵢ sebagai akar cabang; (3) perluas tiap aᵢ ke semua bⱼ; (4) perluas tiap (aᵢ, bⱼ) ke semua cᵣ; (5) baca setiap lintasan akar-ke-daun sebagai satu tripel. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {0, 1} × {a, b} × {x, y} memuat 2×2×2 = 8 tripel: (0,a,x), (0,a,y), ..., (1,b,y). Latihan: buat pohon dan daftar lengkap untuk {Merah, Biru} × {S, M} × {Katun, Linen}. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas probabilitas bersyarat pada diagram pohon peluang (ranah cabang Probabilitas). Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Mengembangkan metode pohon dua tingkat Bab 2.B ke tiga faktor sekaligus mempersiapkan pemodelan menu Bab 17. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan setelah mengalikan dua faktor pertama atau menggabung cabang secara salah sehingga jumlah daun bukan m·n·k. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Non-asosiatif ketat: (A × B) × C vs A × (B × C)</h3></summary>
  <p><strong>Catatan:</strong> Membongkar perbedaan himpunan-teoretis antara pasangan bersarang kiri dan kanan dibanding tripel datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa (A × B) × C ≠ A × (B × C) secara ketat menurut aksioma ekstensionalitas, sekaligus merumuskan bijeksi kanonik di antara keduanya. [S2]</p>
  <h4>Poin bahasan</h4><p>Bentuk elemen ((a, b), c) vs (a, (b, c)) vs (a, b, c); penggunaan definisi Kuratowski untuk membuktikan ketaksamaan himpunan; konsep identifikasi kanonik/isomorfisme struktural. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen (A × B) × C bertipe ((a, b), c), sedangkan elemen A × (B × C) bertipe (a, (b, c)). Pemetaan kanonik φ(((a, b), c)) = (a, (b, c)) bersifat bijektif. Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketaksamaan: (1) ambil a ∈ A, b ∈ B, c ∈ C; (2) tunjukkan koordinat pertama ((a, b), c) adalah pasangan (a, b) sedangkan koordinat pertama (a, (b, c)) adalah elemen a; (3) karena (a, b) ≠ a (pada sistem himpunan teratur), maka ((a, b), c) ≠ (a, (b, c)). Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1}, B = {2}, C = {3} memberi ((1,2),3) ≠ (1,(2,3)), namun keduanya berjumlah 1 elemen dan berkorespondensi 1-1. Latihan: tuliskan anggota ({0} × {1}) × {2} dan {0} × ({1} × {2}) lalu tunjukkan mengapa koordinat pertamanya tidak identik. Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Kategori monoidal dan associator abstrak berada di luar jenjang buku ini (ranah teori kategori S2). Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat perkalian Kartesian yang ditelaah lebih mendalam pada Bab 4. Sumber: [S2]</p>
  <h4>Kesalahan umum</h4><p>Menulis (A × B) × C = A × (B × C) tanpa menyebutkan bahwa kesamaan itu hanya bermakna secara kanonik (up to bijection). Sumber: [S2]</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi ruang tiga dimensi ℝ³ dan balok tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan produk tiga interval [a, b] × [c, d] × [e, f] dengan geometri balok ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan tripel real (x, y, z) sebagai titik ruang tiga dimensi dan menentukan dimensi serta volume balok hasil kali tiga interval tertutup. [S3]</p>
  <h4>Poin bahasan</h4><p>Sistem sumbu ortogonal x–y–z kaidah tangan kanan; delapan oktan ruang; produk tiga interval tertutup menjadi balok persegi panjang; batas bidang sisi untuk interval setengah terbuka. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>ℝ³ = ℝ × ℝ × ℝ. Balok B = [a, b] × [c, d] × [e, f] memiliki panjang (b − a), lebar (d − c), tinggi (f − e), serta volume (b − a)(d − c)(f − e). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan letak: (1) bergerak sejauh x sepanjang sumbu-x; (2) sejajar sumbu-y sejauh y; (3) naik/turun sejajar sumbu-z sejauh z; (4) cek apakah x ∈ [a, b], y ∈ [c, d], z ∈ [e, f] terpenuhi bersamaan. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [0, 2] × [1, 4] × [−1, 1] adalah balok berukuran 2 × 3 × 2 dengan volume 12. Latihan: tentukan koordinat 8 titik sudut dari [1, 3] × [0, 2] × [2, 5] dan cek apakah (2, 1, 6) berada di dalamnya. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Kalkulus vektor dan integral lipat tiga berada di cabang Kalkulus; di sini hanya fokus pada tafsiran ruang himpunan produk. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Meneruskan visualisasi bidang ℝ² Bab 2.C ke satu dimensi lebih tinggi. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan salah satu batas sumbu (mis. hanya mengecek x dan y) saat menguji apakah titik berada di dalam balok. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pencatatan multi-atribut (RGB, jadwal, dan logistik)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kegunaan nyata produk tiga himpunan pada pemodelan atribut digital dan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ruang kode tiga atribut menggunakan A × B × C dan memfilter kombinasi terlarang secara terstruktur. [S4]</p>
  <h4>Poin bahasan</h4><p>Model warna RGB {0, …, 255}³; kode barang (kategori, ukuran, warna); penjadwalan (hari, sesi, ruang); pemahaman ukuran ruang keadaan. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k = 256 intensitas per kanal warna, ruang RGB = {0, 1, …, 255}³ berisi tepat 256³ = 16.777.216 tripel warna berbeda. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) identifikasi tiga atribut independen A, B, C; (2) tentukan himpunan nilai sah tiap atribut; (3) hitung total ruang A × B × C; (4) identifikasi apakah semua tripel valid atau ada subhimpunan kendala R ⊂ A × B × C. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (hari, ruang, sesi) dengan 5 hari, 4 ruang, 3 sesi membentuk 60 slot jadwal. Latihan: rancang ruang kode buku (bidang, ukuran, jilid) dengan minimal 3, 4, dan 2 nilai, lalu daftar 10 tripel pertama. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi penjadwalan integer atau kompresi gambar JPEG; fokus pada pemodelan ruang tripel. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi studi kasus terapan pada Bab 17 dan Bab 18. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan banyaknya nilai atribut (5 + 4 + 3 = 12) alih-alih mengalikannya (5 × 4 × 3 = 60) untuk total ruang tripel. Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sifat perkalian Kartesian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara formal bagaimana perkalian Kartesian berinteraksi dengan urutan (non-komutatif), operasi himpunan (gabungan, irisan, selisih), serta relasi himpunan bagian.</p>
  <details>
  <summary><h3>A. Sifat non-komutatif A × B ≠ B × A dan syarat kesamaan</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kapan pertukaran faktor Kartesian mengubah himpunan dan syarat tepat terjadinya kesamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dengan contoh penyangkal bahwa perkalian Kartesian tidak komutatif secara umum, serta membuktikan kriteria tepat A × B = B × A. [S3]</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup A × B = B × A ⇔ (A = B ∨ A = ∅ ∨ B = ∅); pembuktian implikasi dua arah; peran posisi elemen dalam penyangkal. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema: A × B = B × A jika dan hanya jika A = B, atau A = ∅, atau B = ∅. Jika A, B ≠ ∅ dan A ≠ B, pasti A × B ≠ B × A. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti (⇒) secara kontraposisi: andaikan A ≠ ∅, B ≠ ∅, dan A ≠ B. Tanpa mengurangi perumuman, ∃x ∈ A \ B dan pilih y ∈ B. Maka (x, y) ∈ A × B, tetapi (x, y) ∉ B × A karena x ∉ B. Jadi A × B ≠ B × A. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {1, 2} × {3} = {(1,3), (2,3)} ≠ {(3,1), (3,2)} = {3} × {1, 2}. Latihan: buktikan kasus khusus A × B = B × A ketika B = ∅ dan berikan contoh penyangkal ketika A = {1, 2}, B = {2, 3}. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat komutatif operasi bilangan atau grup abstrak; pembuktian murni berbasis definisi pasangan Bab 1. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi A × ∅ = ∅ dari Bab 2.D sebagai salah satu dari tiga cabang kondisi kesamaan. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat A = ∅ atau B = ∅ saat menyatakan bahwa A × B = B × A pasti memaksa A = B! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Distributivitas terhadap gabungan: A × (B ∪ C) = (A × B) ∪ (A × C)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hukum distributif kiri dan kanan perkalian Kartesian atas gabungan himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bukti dua arah inklusi himpunan untuk distributivitas Kartesian terhadap gabungan secara lengkap menggunakan ekuivalensi logika. [S1]</p>
  <h4>Poin bahasan</h4><p>Strategi pembuktian dua inklusi (⊆ dan ⊇); pemakaian hukum distributif konjungsi atas disjungsi p ∧ (q ∨ r) ⇔ (p ∧ q) ∨ (p ∧ r); varian distributif kanan (A ∪ B) × C. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas: A × (B ∪ C) = (A × B) ∪ (A × C) dan (A ∪ B) × C = (A × C) ∪ (B × C) untuk semua himpunan A, B, C. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai bukti: (x, y) ∈ A × (B ∪ C) ⇔ x ∈ A ∧ (y ∈ B ∨ y ∈ C) ⇔ (x ∈ A ∧ y ∈ B) ∨ (x ∈ A ∧ y ∈ C) ⇔ (x, y) ∈ A × B ∨ (x, y) ∈ A × C ⇔ (x, y) ∈ (A × B) ∪ (A × C). Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1}, B = {2, 3}, C = {3, 4} memberi A × (B ∪ C) = {(1,2),(1,3),(1,4)} = (A × B) ∪ (A × C). Latihan: verifikasi identitas secara eksplisit untuk A = {a, b}, B = {1}, C = {2}, lalu buktikan versi distributif kanan. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Hukum dasar gabungan himpunan tanpa Kartesian merupakan cakupan Buku 23 dan dipakai di sini sebagai alat bantu. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi distributivitas atas irisan (subbab C) dan selisih (subbab D). Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Mengira A ∪ (B × C) = (A ∪ B) × (A ∪ C) berlaku seperti aljabar biasa; ini salah karena mencampur skalar dan pasangan! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>C. Distributivitas terhadap irisan: A × (B ∩ C) = (A × B) ∩ (A × C)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas perkalian Kartesian atas irisan serta bentuk simetris (A ∩ B) × (C ∩ D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat distributif atas irisan serta menggeneralisasikannya menjadi (A × C) ∩ (B × D) = (A ∩ B) × (C ∩ D). [S3]</p>
  <h4>Poin bahasan</h4><p>Pembuktian inklusi ganda; asosiatif dan komutatif konjungsi p ∧ (q ∧ r) ⇔ (p ∧ q) ∧ (p ∧ r); interpretasi geometris perpotongan dua persegi panjang di ℝ². Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema: A × (B ∩ C) = (A × B) ∩ (A × C) dan (A × C) ∩ (B × D) = (A ∩ B) × (C ∩ D). Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti bentuk umum: (x, y) ∈ (A × C) ∩ (B × D) ⇔ (x ∈ A ∧ y ∈ C) ∧ (x ∈ B ∧ y ∈ D) ⇔ (x ∈ A ∧ x ∈ B) ∧ (y ∈ C ∧ y ∈ D) ⇔ x ∈ (A ∩ B) ∧ y ∈ (C ∩ D) ⇔ (x, y) ∈ (A ∩ B) × (C ∩ D). Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh geometris: ([0,3] × [0,4]) ∩ ([2,5] × [1,3]) = [2,3] × [1,3] (persegi panjang luas 2). Latihan: uji rumus pada A = {1,2}, B = {2,3}, C = {a,b}, D = {b,c} dengan mendaftar setiap himpunan pasangan. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi produk atau irisan tak terhitung (bagian Analisis Real/Topologi). Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan logika irisan Buku 22 dengan sifat aljabar kisi Cartesian product. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menduga bahwa (A × C) ∪ (B × D) juga selalu sama dengan (A ∪ B) × (C ∪ D); padahal gabungan dua persegi panjang umumnya bukan persegi panjang! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Interaksi dengan selisih himpunan dan contoh penyangkal gabungan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas A × (B \ C) = (A × B) \ (A × C) dan memeriksa kapan komplemen gagal terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat distributif terhadap selisih himpunan sekaligus membangun contoh penyangkal bagi (A ∪ B) × (C ∪ D) ≠ (A × C) ∪ (B × D). [S1]</p>
  <h4>Poin bahasan</h4><p>Bukti selisih Kartesian; alasan mengapa pasangan (a, d) dan (b, c) muncul sebagai selisih antara (A ∪ B) × (C ∪ D) dan (A × C) ∪ (B × D); sifat monoton terhadap selisih. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas benar: A × (B \ C) = (A × B) \ (A × C). Identitas gagal: (A ∪ B) × (C ∪ D) ⊇ (A × C) ∪ (B × D) (kesamaan tidak berlaku umum). Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bukti selisih: (x, y) ∈ A × (B \ C) ⇔ x ∈ A ∧ (y ∈ B ∧ y ∉ C) ⇔ (x ∈ A ∧ y ∈ B) ∧ ¬(x ∈ A ∧ y ∈ C) ⇔ (x, y) ∈ (A × B) \ (A × C). Langkah tengah sah karena x ∈ A sudah diasumsikan benar. Sumber: [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penyangkal: A={1}, B={2}, C={a}, D={b}; (A∪B)×(C∪D) punya 4 elemen, sedangkan (A×C)∪(B×D) = {(1,a),(2,b)} hanya 2 elemen (hilang (1,b) dan (2,a)). Latihan: buktikan pula (A \ B) × C = (A × C) \ (B × C). Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Komplemen terhadap semesta U × V tidak sama dengan Uᶜ × Vᶜ; penekanan hanya pada selisih relatif di dalam ruang produk. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan pembuktian dan penyangkalan dari Bab 4.B–C sebelum masuk sifat monoton himpunan bagian. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan komplemen (A × B)ᶜ = Aᶜ × Bᶜ padahal yang benar adalah (Aᶜ × U) ∪ (U × Bᶜ) = (Aᶜ × Bᶜ) ∪ (Aᶜ × B) ∪ (A × Bᶜ). Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>E. Sifat monoton himpunan bagian dan hukum pembatalan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan implikasi A ⊆ C ∧ B ⊆ D ⇒ A × B ⊆ C × D dan kapan konversnya sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat monoton perkalian Kartesian serta menerapkan syarat tak-kosong agar pembatalan A × B ⊆ C × D ⇒ A ⊆ C valid. [S2]</p>
  <h4>Poin bahasan</h4><p>Implikasi maju selalu benar; konvers membutuhkan A ≠ ∅ dan B ≠ ∅; hubungan ke penyusutan persegi panjang di bidang Kartesius. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A ⊆ C dan B ⊆ D, maka A × B ⊆ C × D. Sebaliknya, jika A × B ⊆ C × D dan A × B ≠ ∅, maka A ⊆ C dan B ⊆ D. Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti konvers: karena A × B ≠ ∅, terdapat a₀ ∈ A dan b₀ ∈ B. Ambil sebarang a ∈ A; maka (a, b₀) ∈ A × B ⊆ C × D sehingga a ∈ C. Jadi A ⊆ C. Simetris untuk B ⊆ D. Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kegagalan bila kosong: A = ∅, B = {1,2}, C = {3}, D = {4}; jelas A × B = ∅ ⊆ C × D, namun B ⊈ D! Latihan: buktikan bahwa untuk A ≠ ∅, A × B = A × C ⇒ B = C. Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Hukum kanselasi di sini khusus pada himpunan produk, bukan pembatalan perkalian di gelanggang atau lapangan aljabar. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Menutup aspek urutan inklusi dari produk Kartesian dan mempersiapkan penataan himpunan bagian di Bab 5. Sumber: [S2]</p>
  <h4>Kesalahan umum</h4><p>Membatalkan faktor A pada A × B ⊆ A × C tanpa memastikan A ≠ ∅ terlebih dahulu (padahal ∅ × {1} = ∅ × {2}). Sumber: [S2]</p>
  </details>
  <details>
  <summary><h3>F. Rangkuman sifat dan uji kebenaran pernyataan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh identitas dan ketaksamaan Bab 4 dalam evaluasi pernyataan aljabar himpunan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi atau menyangkal pernyataan campuran yang melibatkan ×, ∪, ∩, \, dan ⊆ secara mandiri dengan bukti formal atau contoh penyangkal minimal. [S4]</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan sifat Kartesian vs aritmatika bilangan; strategi cepat memilih bukti langsung vs contoh penyangkal; pola jebakan soal ujian pembuktian teori himpunan. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Katalog uji cepat: A × (B ∪ C) = (A × B) ∪ (A × C) [Benar]; A × (B ∩ C) = (A × B) ∩ (A × C) [Benar]; A × B = B × A [Salah umum]; A × (B \ C) = (A × B) \ (A × C) [Benar]. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan evaluasi klaim: (1) uji pada himpunan kecil {1}, {2}, atau ∅ untuk mencari penyangkal; (2) jika gagal menemukan penyangkal, tulis bukti inklusi ganda menggunakan definisi (x, y) ∈ A × B; (3) periksa syarat tak-kosong di setiap langkah. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji klaim "jika A × B ⊆ C × D maka A ⊆ C". Uji A = {1,2}, B = ∅, C = {5}, D = {6} → gagal! Latihan: buktikan atau sangkal (i) (A ∩ B) × C = (A × C) ∩ (B × C), (ii) A × B ⊆ B × A ⇒ A ⊆ B. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang daftar latihan panjang Bab 14; fokus pada penguasaan strategis sifat-sifat Kartesian. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menutup blok perkalian Kartesian (Bab 1–4) dan menandai transisi ke konstruksi himpunan kuasa (Bab 5). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengujian berhasil pada dua contoh himpunan berhingga sudah cukup untuk membuktikan kebenaran suatu identitas bagi seluruh himpunan. Sumber: [S3]</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Himpunan kuasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan himpunan kuasa 𝒫(A) sebagai himpunan seluruh himpunan bagian dari A, termasuk keberadaan himpunan kosong dan himpunan itu sendiri, serta keterkaitannya dengan himpunan bersarang.</p>
  <details>
  <summary><h3>A. Definisi himpunan kuasa 𝒫(A) dan notasi 2^A</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan konsep himpunan kuasa sebagai objek tingkat-lebih-tinggi yang anggotanya berupa himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi formal 𝒫(A) dan membedakan secara tepat pernyataan ∈ terhadap ⊆ ketika bekerja pada level himpunan kuasa. [S1]</p>
  <h4>Poin bahasan</h4><p>Aksioma himpunan kuasa dalam teori himpunan; notasi alternatif 𝒫(A), P(A), dan 2^A; perbedaan tingkat tipe objek (elemen vs himpunan elemen vs himpunan dari himpunan). Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>𝒫(A) := {S | S ⊆ A}. Jadi S ∈ 𝒫(A) ⇔ S ⊆ A. Khususnya a ∈ A ⇔ {a} ∈ 𝒫(A). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mendaftar 𝒫(A): (1) kelompokkan subhimpunan menurut ukurannya k = 0, 1, …, |A|; (2) pastikan setiap anggota 𝒫(A) ditulis memakai kurung kurawal {…}; (3) bungkus seluruh daftar dalam kurung kurawal terluar. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {x, y} ⇒ 𝒫(A) = {∅, {x}, {y}, {x, y}}. Perhatikan {x} ∈ 𝒫(A), namun x ∉ 𝒫(A) (kecuali kasus khusus himpunan transitif). Latihan: tuliskan 𝒫({2, 5}) dan uji kebenaran 2 ∈ 𝒫({2, 5}), {2} ∈ 𝒫({2, 5}), {2} ⊆ 𝒫({2, 5}). Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kombinasi umum C(n, k) untuk ukuran tiap tingkat dibahas pada Bab 6 dan tidak dibuktikan di sini. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Berpijak pada definisi ⊆ Buku 20 dan membuka seluruh Bab 5–6 serta teorema Cantor pada Bab 11. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Menulis x ∈ 𝒫(A) alih-alih {x} ∈ 𝒫(A), atau lupa menuliskan kurung kurawal ganda saat membungkus daftar subhimpunan. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Anggota wajib: himpunan kosong ∅ dan dirinya sendiri A</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa setiap himpunan kuasa 𝒫(A) selalu tak kosong dan minimal memuat ∅ serta A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa ∅ ∈ 𝒫(A) dan A ∈ 𝒫(A) untuk setiap himpunan A, termasuk kasus batas A = ∅. [S2]</p>
  <h4>Poin bahasan</h4><p>Pembuktian hampa (vacuous truth) bahwa ∅ ⊆ A; sifat refleksif A ⊆ A; konsekuensi 𝒫(∅) = {∅} dan 𝒫({∅}) = {∅, {∅}}. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap himpunan A berlaku ∅ ∈ 𝒫(A) dan A ∈ 𝒫(A). Khusus A = ∅, diperoleh 𝒫(∅) = {∅} dengan |𝒫(∅)| = 1. Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tingkat bersarang: (1) hitung kurung kurawal pembungkus; (2) ingat bahwa ∅ adalah himpunan tanpa anggota (ukuran 0), sedangkan {∅} adalah himpunan berisi satu anggota yaitu ∅ (ukuran 1); (3) periksa 𝒫(𝒫(∅)) = {∅, {∅}}. Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {1}, 𝒫(A) = {∅, {1}} beranggota 2; untuk A = ∅, 𝒫(∅) = {∅} bukan ∅! Latihan: tentukan secara eksplisit 𝒫(𝒫(𝒫(∅))) dan hitung banyak anggotanya. Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Konstruksi bilangan ordinal von Neumann penuh melampaui ruang lingkup buku ini dan dirujuk ke teori himpunan lanjut. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus dasar induksi pembuktian |𝒫(A)| = 2ⁿ pada Bab 6. Sumber: [S2]</p>
  <h4>Kesalahan umum</h4><p>Menyatakan 𝒫(∅) = ∅ (salah, seharusnya {∅} karena ∅ ⊆ ∅) atau mencampur {∅} dengan ∅. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>C. Mendaftar 𝒫(A) untuk himpunan berhingga berukuran 1 sampai 4</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian penulisan seluruh subhimpunan tanpa ada yang terlewat pada ukuran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar lengkap himpunan kuasa untuk |A| ≤ 4 dengan pengelompokan tingkat ukuran k yang sistematis. [S4]</p>
  <h4>Poin bahasan</h4><p>Pengelompokan ukuran k = 0, 1, 2, 3, 4; urutan leksikografis dalam tiap ukuran; korespondensi satu-satu dengan barisan bit biner panjang n. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A = {a₁, …, aₙ}, setiap subhimpunan S ⊆ A direpresentasikan vektor bit b = (b₁, …, bₙ) ∈ {0, 1}ⁿ dengan bᵢ = 1 ⇔ aᵢ ∈ S. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur biner: (1) urutkan anggota A; (2) tulis semua bilangan biner 0 sampai 2ⁿ − 1 dalam n bit; (3) untuk setiap string bit, kumpulkan elemen A yang posisi bitnya bernilai 1; (4) verifikasi jumlah total himpunan sama dengan 2ⁿ. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {a, b, c}; bit 101 bersesuaian dengan {a, c}, bit 000 bersesuaian dengan ∅, total 8 subhimpunan. Latihan: gunakan metode bit biner untuk mendaftar seluruh 16 anggota 𝒫({1, 2, 3, 4}) secara lengkap. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Daftar eksplisit dibatasi n ≤ 4 agar tidak memicu beban tulis eksponensial; untuk n ≥ 5 cukup sebutkan struktur dan kardinalitasnya. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung struktur 𝒫(A) ke rumus kardinalitas 2ⁿ pada Bab 6. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Kehilangan satu atau dua subhimpunan berukuran 2 saat mendaftar himpunan 4 anggota secara acak tanpa bantuan tabel bit atau pengelompokan ukuran. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Hubungan himpunan kuasa dengan inklusi dan operasi dasar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan interaksi 𝒫(·) terhadap ⊆, ∩, dan ∪ termasuk contoh penyangkal gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan A ⊆ B ⇔ 𝒫(A) ⊆ 𝒫(B) serta 𝒫(A ∩ B) = 𝒫(A) ∩ 𝒫(B), sekaligus menyangkal kesamaan 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B). [S3]</p>
  <h4>Poin bahasan</h4><p>Monotonisitas himpunan kuasa; ekuivalensi dua arah inklusi; identitas irisan kuasa; alasan munculnya subhimpunan campuran di 𝒫(A ∪ B). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Benar: A ⊆ B ⇔ 𝒫(A) ⊆ 𝒫(B) dan 𝒫(A ∩ B) = 𝒫(A) ∩ 𝒫(B). Umumnya salah: 𝒫(A ∪ B) ≠ 𝒫(A) ∪ 𝒫(B) (hanya ⊇ yang selalu benar). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti 𝒫(A ∩ B) = 𝒫(A) ∩ 𝒫(B): S ∈ 𝒫(A ∩ B) ⇔ S ⊆ A ∩ B ⇔ (S ⊆ A ∧ S ⊆ B) ⇔ (S ∈ 𝒫(A) ∧ S ∈ 𝒫(B)) ⇔ S ∈ 𝒫(A) ∩ 𝒫(B). Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penyangkal gabungan: A = {1}, B = {2}; subhimpunan {1, 2} ∈ 𝒫(A ∪ B), namun {1, 2} ∉ 𝒫(A) dan {1, 2} ∉ 𝒫(B). Latihan: buktikan arah balik 𝒫(A) ⊆ 𝒫(B) ⇒ A ⊆ B dengan memakai kenyataan A ∈ 𝒫(A). Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Struktur aljabar Boolean/kisi (𝒫(A), ⊆) dibahas di cabang Matematika Diskrit; di sini fokus pada bukti inklusi kuasa. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik pembuktian inklusi ganda dari Bab 4 ke level himpunan dari himpunan. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menduga 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B) atau 𝒫(A \ B) = 𝒫(A) \ 𝒫(B) (yang terakhir juga salah karena ∅ ada di 𝒫(A \ B) tetapi tidak di selisihnya). Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>E. Perkalian Kartesian melibatkan himpunan kuasa dan disambiguasi tipe</h3></summary>
  <p><strong>Catatan:</strong> Menelaah perbedaan struktural antara 𝒫(A × B) dan 𝒫(A) × 𝒫(B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan objek-objek anggota 𝒫(A × B) (himpunan pasangan) dari anggota 𝒫(A) × 𝒫(B) (pasangan himpunan) beserta perbandingan ukurannya. [S1]</p>
  <h4>Poin bahasan</h4><p>Analisis tipe himpunan: relasi biner sebagai anggota 𝒫(A × B); pasangan (S, T) sebagai anggota 𝒫(A) × 𝒫(B); ketaksamaan kardinalitas 2^{mn} vs 2^{m+n}. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>S ∈ 𝒫(A × B) berarti S ⊆ A × B (suatu relasi). Sebaliknya p ∈ 𝒫(A) × 𝒫(B) berarti p = (X, Y) dengan X ⊆ A dan Y ⊆ B. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbandingan tipe: (1) periksa kurung terluar elemen (kurung kurawal → anggota 𝒫(A × B), kurung lengkung → anggota 𝒫(A) × 𝒫(B)); (2) hitung ukuran: |𝒫(A × B)| = 2^{|A|·|B|} sedangkan |𝒫(A) × 𝒫(B)| = 2^{|A|+|B|}. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1,2}, B = {a,b} memberi |𝒫(A×B)| = 2⁴ = 16 dan |𝒫(A)×𝒫(B)| = 2²·2² = 16 (kebetulan sama di 2×2!), namun untuk |A|=2, |B|=3 diperoleh 2⁶ = 64 vs 2⁵ = 32! Latihan: tulis satu anggota sah dari masing-masing himpunan dan jelaskan mengapa keduanya tidak dapat dipertukarkan. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam tentang sifat relasi biner ∈ 𝒫(A × B) dialihkan ke Buku 28–29. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 2 (Kartesian) dan Bab 5 (kuasa) sebelum melangkah ke penghitungan ukuran pada Bab 6. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira 𝒫(A × B) = 𝒫(A) × 𝒫(B) karena kebetulan keduanya berukuran 16 ketika |A| = |B| = 2. Sumber: [S1]</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Banyak anggota himpunan kuasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat bahwa |𝒫(A)| = 2ⁿ untuk |A| = n, menguraikan distribusi subhimpunan berdasarkan ukuran k, serta memperkenalkan fenomena ledakan eksponensial.</p>
  <details>
  <summary><h3>A. Bukti kombinatorial aturan kali: dua pilihan per elemen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan |𝒫(A)| = 2ⁿ dari keputusan independen biner untuk setiap anggota A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menulis argumen kombinatorial aturan perkalian untuk membuktikan banyak subhimpunan dari himpunan beranggota n. [S4]</p>
  <h4>Poin bahasan</h4><p>Keputusan independen "ikut" atau "tidak ikut" untuk tiap elemen; bijeksi dengan string biner {0, 1}ⁿ; keterkaitan dengan prinsip dasar pencacahan. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Jika |A| = n (n ∈ ℕ₀), maka |𝒫(A)| = 2ⁿ. Setiap elemen aᵢ ∈ A berkontribusi faktor pilihan 2 secara independen. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah argumen: (1) urutkan A = {a₁, …, aₙ}; (2) untuk membentuk S ⊆ A, putuskan bᵢ ∈ {0, 1} apakah aᵢ ∈ S; (3) karena n keputusan saling bebas, total cara adalah 2 × 2 × … × 2 (n kali) = 2ⁿ; (4) tiap keputusan berbeda menghasilkan S berbeda (bijektif). Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan bumbu {garam, gula, merica, cabai} memiliki 2⁴ = 16 kombinasi racikan termasuk polos (∅). Latihan: sebuah aplikasi menyediakan 6 filter pencarian opsional; hitung total konfigurasi filter yang mungkin. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Perumuman kardinalitas kuasa untuk himpunan tak hingga (2^{ℵ₀}) dipelajari di pengantar Bab 11 dan jenjang S2. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar intuitif sebelum bukti formal memakai induksi matematika pada subbab B. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menghitung 2 × n alih-alih 2ⁿ (mis. untuk n = 5 menjawab 10 alih-alih 32). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Bukti induksi matematika pada ukuran himpunan n</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan |𝒫(A)| = 2ⁿ secara formal melalui induksi lemah terhadap n ≥ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pembuktian induksi lengkap yang memisahkan subhimpunan tanpa elemen baru dan subhimpunan yang memuat elemen baru. [S3]</p>
  <h4>Poin bahasan</h4><p>Basis induksi n = 0 (𝒫(∅) = {∅}, 2⁰ = 1); hipotesis induksi untuk n = k; partisi 𝒫(A ∪ {x}) menjadi dua keluarga saling lepas berukuran sama. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x ∉ A: 𝒫(A ∪ {x}) = 𝒫(A) ⊔ {S ∪ {x} : S ∈ 𝒫(A)}. Karena keduanya saling lepas dan berbijeksi, |𝒫(A ∪ {x})| = 2·|𝒫(A)|. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur induksi: (1) buktikan P(0) benar; (2) asumsikan setiap himpunan berukuran k memiliki 2ᵏ subhimpunan; (3) untuk |B| = k + 1, keluarkan satu elemen x sehingga |B \ {x}| = k; (4) hitung |𝒫(B)| = |𝒫(B \ {x})| + |𝒫(B \ {x})| = 2·2ᵏ = 2^{k+1}. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh transisi k = 2 ke k = 3: 𝒫({1,2}) punya 4 anggota; menambah 3 menyalin keempatnya menjadi {3}, {1,3}, {2,3}, {1,2,3} sehingga total 8. Latihan: tuliskan bukti induksi lengkap untuk subhimpunan tak-kosong berjumlah 2ⁿ − 1. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Teknik induksi kuat dan rekursi umum menjadi cakupan cabang Pembuktian Matematis (Buku 16–19). Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Meneguhkan validitas teorema 2ⁿ dengan standar bukti formal sesuai Buku 24. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan bahwa dua keluarga 𝒫(A) dan {S ∪ {x} : S ∈ 𝒫(A)} benar-benar saling lepas sehingga berisiko dianggap hitung ganda. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>C. Subhimpunan sejati dan subhimpunan tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus 2ⁿ ketika himpunan A sendiri atau ∅ dikecualikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak subhimpunan sejati (2ⁿ − 1), subhimpunan tak kosong (2ⁿ − 1), dan subhimpunan sejati tak kosong (2ⁿ − 2) dengan benar. [S4]</p>
  <h4>Poin bahasan</h4><p>Definisi subhimpunan sejati S ⊂ A (S ⊆ A dan S ≠ A); pengecualian ∅; kasus khusus n = 0 di mana ∅ tidak memiliki subhimpunan sejati. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 1: |{S : S ⊂ A}| = 2ⁿ − 1; |{S : S ⊆ A, S ≠ ∅}| = 2ⁿ − 1; |{S : ∅ ⊂ S ⊂ A}| = 2ⁿ − 2. Untuk n = 0: hanya ∅, jadi subhimpunan sejati = 0. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyesuaian: (1) hitung total 2ⁿ; (2) periksa apakah ∅ diizinkan (jika tidak, kurangi 1); (3) periksa apakah A sendiri diizinkan (jika tidak, kurangi 1); (4) khusus n = 0 pastikan hasil tidak negatif. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panitia dari 5 calon harus berisi minimal 1 orang dan bukan semuanya → 2⁵ − 2 = 30 formasi. Latihan: berapa banyak subhimpunan sejati tak kosong dari A = {p, q, r, s, t, u}? Bagaimana jika A = {p}? Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Pemilihan panitia dengan ukuran tepat k tanpa bebas ukuran masuk kajian koefisien binomial subbab D. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menjembatani rumus total 2ⁿ ke kondisi pembatas praktis yang sering muncul pada soal cerita Bab 15 dan 17. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengurangi 1 dari pangkatnya (menulis 2^{n−1}) alih-alih mengurangi 1 dari hasilnya (2ⁿ − 1)! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Distribusi ukuran k dan identitas jumlah baris segitiga Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan banyaknya anggota himpunan kuasa dengan jumlah koefisien binomial Σ C(n, k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah 2ⁿ ke dalam banyaknya subhimpunan berukuran tepat k dan memverifikasi identitas ∑ₖ₌₀ⁿ C(n, k) = 2ⁿ serta paritas genap-ganjil. [S5]</p>
  <h4>Poin bahasan</h4><p>Koefisien binomial C(n, k); partisi 𝒫(A) berdasarkan ukuran |S| = k; identitas Binomial (1 + 1)ⁿ = 2ⁿ dan (1 − 1)ⁿ = 0 (subhimpunan berukuran genap = ganjil). Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₖ₌₀ⁿ C(n, k) = 2ⁿ dengan C(n, k) = n! / (k!(n − k)!). Untuk n ≥ 1, ∑_{k genap} C(n, k) = ∑_{k ganjil} C(n, k) = 2^{n−1}. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung baris ke-n segitiga Pascal; (2) petakan tiap entri ke banyak subhimpunan ukuran k = 0, 1, …, n; (3) jumlahkan semua entri untuk uji silang 2ⁿ; (4) gunakan tanda selang-seling untuk memeriksa jumlah genap vs ganjil. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh n = 4: ukuran 0 (1), ukuran 1 (4), ukuran 2 (6), ukuran 3 (4), ukuran 4 (1); total 1+4+6+4+1 = 16; genap = 1+6+1 = 8, ganjil = 4+4 = 8. Latihan: gunakan n = 5 untuk mencari banyak subhimpunan berukuran minimal 3. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Teorema binomial umum dan kombinatorika lanjutan merupakan kajian Matematika Diskrit; di sini dipakai sebatas dekomposisi ukuran subhimpunan. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman struktur dalam 𝒫(A) sebelum menelaah pertumbuhan eksponensial subbab E. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak subhimpunan genap selalu berbeda dari yang ganjil ketika n bernilai ganjil (padahal sama, yaitu 2^{n−1} untuk semua n ≥ 1). Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>E. Pertumbuhan eksponensial 2ⁿ dan batas komputasi daftar eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menyadarkan pembaca akan laju pertumbuhan masif |𝒫(A)| dibandingkan n dan |A × A| = n².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan skala nilai 2ⁿ terhadap n² dan menghitung estimasi memori/waktu saat mencoba membangkitkan seluruh 𝒫(A) pada komputer. [S4]</p>
  <h4>Poin bahasan</h4><p>Perbandingan tabel n = 1, 5, 10, 20, 30, 50; sifat penggandaan tiap tambah 1 elemen; implikasi algoritma brute-force pada ilmu komputer. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 5 selalu berlaku 2ⁿ > n². Menambah 1 elemen ke A menggandakan ukuran 𝒫(A): |𝒫(A ∪ {x})| = 2·|𝒫(A)|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi kapasitas: (1) hitung 2ⁿ; (2) kalikan ukuran 1 byte (estimasi bawah per subhimpunan); (3) konversikan ke KB (2¹⁰), MB (2²⁰), GB (2³⁰), TB (2⁴⁰). Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 30 menghasilkan 2³⁰ ≈ 1,07 miliar subhimpunan (> 1 GB hanya untuk 1 byte/entri); n = 50 melampaui 1 petabyte! Latihan: cari n terkecil sehingga |𝒫(A)| > 1.000.000 dan bandingkan dengan n². Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas asimtotik Big-O dan NP-completeness merupakan kajian Ilmu Komputer (Bidang 08). Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5–6 tentang himpunan kuasa dan membuka tema besar berikutnya: kardinalitas (Bab 7). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah 1 elemen ke himpunan hanya menambah 1 subhimpunan baru alih-alih menggandakan seluruh jumlah subhimpunan. Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kardinalitas himpunan berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan ukuran atau kardinalitas |A| bagi himpunan berhingga secara presisi, membedakannya dari nilai elemen, menangani duplikasi daftar, dan memperkenalkan prinsip bijeksi.</p>
  <details>
  <summary><h3>A. Definisi kardinalitas |A| dan notasi n(A) atau #A</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan konsep jumlah anggota unik suatu himpunan berhingga dengan korespondensi terhadap {1, 2, …, n}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan kardinalitas himpunan berhingga secara formal dan menentukan |A| untuk berbagai notasi pembentuk himpunan. [S3]</p>
  <h4>Poin bahasan</h4><p>Pemetaan satu-ke-satu antara A dan [n] = {1, …, n}; variasi notasi |A|, n(A), card(A), #A; definisi khusus |∅| = 0. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan A berhingga berkardinalitas n (ditulis |A| = n) jika terdapat bijeksi f : {1, 2, …, n} → A (atau A = ∅ untuk n = 0). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan |A|: (1) terjemahkan aturan set-builder menjadi daftar elemen; (2) buang elemen yang berulang; (3) pasangkan satu per satu ke bilangan asli 1, 2, …, n; (4) bilangan terakhir menyatakan |A|. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {x ∈ ℤ : x² ≤ 4} = {−2, −1, 0, 1, 2} sehingga |A| = 5. Latihan: tentukan kardinalitas B = {huruf vokal berbeda dalam kata "MATEMATIKA"} dan C = {x ∈ ℕ : x < 1}. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Belum membahas kardinalitas tak hingga (ℵ₀, c); hal itu ditangguhkan sampai Bab 11. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi kuantitatif untuk seluruh Bab 8, 9, 10, dan 12. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menyamakan notasi kardinalitas |A| dengan nilai mutlak bilangan real; konteks tipe objek (himpunan vs skalar) harus selalu diperiksa. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Menangani pengulangan anggota dan daftar multi-elemen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perhitungan ganda ketika himpunan disajikan dengan elemen tertulis lebih dari sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi daftar berelemen ganda ke himpunan sejati dan membedakan kardinalitas himpunan dari panjang deret atau tuple. [S5]</p>
  <h4>Poin bahasan</h4><p>Prinsip ekstensionalitas pada elemen berulang; perbedaan multiset/barisan vs himpunan; identitas angka berbeda vs digit dalam sebuah bilangan. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika daftar L memuat elemen duplikat, maka |set(L)| ≤ panjang(L), dengan kesamaan hanya bila seluruh elemen L berbeda satu sama lain. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deduplikasi: (1) pindai daftar dari kiri ke kanan; (2) masukkan elemen baru hanya jika belum tercatat; (3) hitung total elemen unik yang terkumpul. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan huruf pada "STATISTIKA" adalah {S, T, A, I, K} dengan kardinalitas 5 (bukan 10). Latihan: tentukan |{1, 2, 2, 3, 3, 3, 1+2, 6/2}| dan uraikan elemen uniknya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Teori multiset dan koefisien multinomial berada di cabang Matematika Diskrit; di sini hanya fokus pada reduksi ke himpunan murni. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Memperjelas keunikan anggota sebelum membandingkan dua himpunan yang bertumpang tindih pada Bab 8. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menghitung "1 + 2" dan "3" sebagai dua anggota terpisah pada {1 + 2, 3}, padahal keduanya merepresentasikan bilangan 3 yang sama! Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Kardinalitas himpunan bersarang (elemen berupa himpunan)</h3></summary>
  <p><strong>Catatan:</strong> Melatih kehati-hatian membaca tanda kurung kurawal tingkat pertama ketika anggota himpunan juga berupa himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |A| secara tepat ketika A memuat ∅, {∅}, pasangan, maupun subhimpunan lain sebagai anggotanya. [S3]</p>
  <h4>Poin bahasan</h4><p>Konsep kedalaman kurung (tingkat 1 vs tingkat 2); sifat ∅ ≠ {∅}; perbedaan menghitung anggota tingkat atas dengan menghitung atom terdalam. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A = {S₁, S₂, …, Sₘ} dengan Sᵢ saling berbeda, maka |A| = m terlepas dari berapa pun isi masing-masing Sᵢ. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan koma tingkat atas: (1) buang kurung kurawal paling luar; (2) hitung blok elemen yang dipisahkan koma pada kedalaman kurung 0; (3) pastikan tidak ada dua blok yang mewakili himpunan sama. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, {2, 3}, ∅} memiliki 3 anggota: 1, {2, 3}, dan ∅; jadi |A| = 3 (bukan 4 atau 2). Latihan: tentukan kardinalitas dari B = {∅, {∅}, {∅, {∅}}}, C = {{1, 2}, {2, 1}}, dan D = {{}}. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Struktur pohon JSON atau teori tipe formal dibahas di Ilmu Komputer; di sini murni untuk keakuratan hitung kardinalitas. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan kurung ganda dari Bab 5 (himpunan kuasa) ke perhitungan |A|. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ∅ sebagai anggota karena tampak "kosong", padahal dalam {∅} jumlah anggotanya adalah 1! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas himpunan bilangan berhingga berbasis indeks</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran barisan aritmatika diskrit seperti {a, a+1, …, b} atau kelipatan k dalam suatu interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai rumus inklusif b − a + 1 serta rumus kelipatan tanpa meleset satu (off-by-one error). [S4]</p>
  <h4>Poin bahasan</h4><p>Kesalahan selisih b − a vs b − a + 1; penghitungan bilangan bulat antara a dan b (eksklusif vs inklusif); penghitungan kelipatan d pada [L, U]. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ ℤ dengan a ≤ b: |{x ∈ ℤ : a ≤ x ≤ b}| = b − a + 1; |{x ∈ ℤ : a < x < b}| = max(0, b − a − 1); kelipatan d di [1, N] berjumlah ⌊N / d⌋. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: (1) cek apakah batas ujung ikut (< vs ≤); (2) nyatakan anggota sebagai barisan a + j·d dengan j = 0, 1, …, m; (3) jawab banyak anggota = m + 1; (4) uji cepat dengan contoh kecil seperti [3, 5] → 5 − 3 + 1 = 3. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilangan bulat dari 12 hingga 47 inklusif berjumlah 47 − 12 + 1 = 36. Latihan: tentukan banyak kelipatan 7 antara 100 dan 500 inklusif dan verifikasi dengan indeks suku pertama serta terakhir. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Deret aritmatika/jumlah suku Sn tidak dibahas; hanya cacah banyak sukunya saja. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik hitung tepat sebelum masuk ke masalah kardinalitas gabungan dua/tiga himpunan (Bab 8–9). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menghitung banyak halaman dari halaman 15 sampai halaman 20 sebagai 20 − 15 = 5 halaman, padahal sebenarnya 6 halaman! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>E. Prinsip kesetaraan kardinalitas (bijeksi) dan prinsip sarang merpati</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan perbandingan ukuran |A| = |B| tanpa harus menghitung masing-masing angkanya secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah dua himpunan berhingga berkardinalitas sama melalui konstruksi korespondensi satu-ke-satu serta menerapkan prinsip sarang merpati sederhana. [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi kesetaraan kardinalitas |A| = |B| via bijeksi; korespondensi pasangan tanpa berhitung; prinsip sarang merpati (|A| > |B| ⇒ tak ada injeksi A → B). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Dua himpunan A dan B sama besar (|A| = |B|) ⇔ ada bijeksi f : A → B. Prinsip sarang merpati: bila n + 1 objek ditempatkan dalam n wadah, minimal satu wadah memuat ≥ 2 objek. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) identifikasi himpunan "objek" (merpati) dan himpunan "kategori" (sarang); (2) bandingkan ukurannya; (3) bila |objek| > |kategori|, tarik kesimpulan minimal ada dua objek di kategori sama. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di antara 13 orang pasti ada minimal 2 orang lahir di bulan yang sama (13 > 12). Latihan: gunakan argumen korespondensi untuk menunjukkan banyak bilangan genap pada {1..100} sama dengan banyak bilangan ganjilnya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Bentuk diperumum ⌈n/k⌉ dari prinsip sarang merpati dibahas penuh di cabang Matematika Diskrit. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi konseptual langsung bagi definisi kardinalitas tak hingga pada Bab 11. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menganggap argumen sarang merpati mampu menyebutkan siapa dua orang yang berbulan lahir sama (padahal hanya menjamin keberadaan). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>F. Kardinalitas himpunan bagian dan sifat monoton |A| ≤ |B|</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan ukuran antara himpunan dan himpunan bagiannya pada kasus berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan sifat A ⊆ B ⇒ |A| ≤ |B| dan (A ⊂ B ∧ B berhingga ⇒ |A| < |B|) untuk menguji kelayakan suatu klaim. [S2]</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan ukuran dari inklusi; sifat unik himpunan berhingga bahwa subhimpunan sejati selalu berukuran ketat lebih kecil; prasyarat pembeda terhadap himpunan tak hingga. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan berhingga B: A ⊆ B ⇒ |A| ≤ |B|, dan A ⊂ B ⇒ |A| < |B|. Juga |A \ B| = |A| − |A ∩ B|. Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) pastikan B benar-benar berhingga; (2) periksa apakah terdapat minimal satu x ∈ B \ A; (3) jika ya, pastikan |A| ≤ |B| − 1. Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika B = {1..10} dan A ⊆ B beranggota 10, maka pasti A = B. Latihan: beri alasan mengapa sifat A ⊂ B ⇒ |A| < |B| dapat gagal bila B tak hingga (mis. B = ℕ, A = 2ℕ). Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Himpunan Dedekind-tak-hingga dikupas tuntas pada Bab 11; di sini ditegaskan hanya sebagai kontras penutup Bab 7. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi ukuran satu himpunan sebelum masuk ke gabungan dua himpunan pada Bab 8. Sumber: [S2]</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sifat |A ⊂ B| ⇒ |A| < |B| pada himpunan tak hingga seperti menyimpulkan bilangan genap lebih sedikit dari bilangan asli! Sumber: [S2]</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kardinalitas gabungan dua himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan penjumlahan untuk himpunan saling lepas dan prinsip inklusi-eksklusi dua himpunan |A ∪ B| = |A| + |B| − |A ∩ B|, beserta berbagai bentuk manipulasi aljabar dan soal terapan.</p>
  <details>
  <summary><h3>A. Aturan penjumlahan bagi dua himpunan saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kasus dasar |A ∪ B| = |A| + |B| ketika A ∩ B = ∅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali syarat saling lepas (disjoint) sebelum menjumlahkan langsung kardinalitas dua himpunan. [S4]</p>
  <h4>Poin bahasan</h4><p>Definisi dua himpunan saling lepas A ∩ B = ∅; bukti aditivitas kardinalitas pada dua kelompok tak beririsan; penerapan pada klasifikasi biner seperti lulus/tidak lulus. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A dan B berhingga dengan A ∩ B = ∅, maka |A ∪ B| = |A| + |B|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) uji apakah ada elemen yang memenuhi syarat A sekaligus B; (2) jika terbukti kosong, jumlahkan |A| + |B|; (3) jika tidak pasti, jangan gunakan aturan penjumlahan murni—pakai inklusi-eksklusi subbab B. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 18 buku matematika berbeda dan 12 buku fisika berbeda tanpa judul ganda menghasilkan 18 + 12 = 30 buku. Latihan: klasifikasikan 40 mahasiswa ke himpunan nilai ≥ 75 dan nilai < 75, lalu pastikan syarat saling lepas terpenuhi. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas partisi k-bagian umum (milik Buku 25). Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan langsung untuk kasus beririsan pada subbab B. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung |A| + |B| saat kedua kategori sebenarnya saling bertumpuk (mis. mahasiswa pemilih Python dan Java). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Prinsip inklusi-eksklusi dua himpunan dan buktinya</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus |A ∪ B| = |A| + |B| − |A ∩ B| memakai dekomposisi saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara ketat mengapa irisan harus dikurangkan satu kali dan menghitung |A ∪ B| secara akurat. [S5]</p>
  <h4>Poin bahasan</h4><p>Partisi A ∪ B = (A \ B) ⊔ (A ∩ B) ⊔ (B \ A); mekanisme hitung-ganda elemen pada irisan; validasi terhadap kasus batas A ∩ B = ∅ dan A ⊆ B. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>|A ∪ B| = |A| + |B| − |A ∩ B|, dan secara ekuivalen |A ∩ B| = |A| + |B| − |A ∪ B|. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) tulis A = (A \ B) ⊔ (A ∩ B) ⇒ |A \ B| = |A| − |A ∩ B|; (2) tulis A ∪ B = (A \ B) ⊔ B; (3) jumlahkan sehingga |A ∪ B| = (|A| − |A ∩ B|) + |B| = |A| + |B| − |A ∩ B|. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 35, |B| = 28, |A ∩ B| = 12 ⇒ |A ∪ B| = 35 + 28 − 12 = 51. Latihan: dalam kelas 45 siswa, 27 gemar aljabar dan 24 gemar geometri; jika 5 tidak gemar keduanya, hitung banyak siswa yang gemar keduanya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Rumus umum untuk n himpunan merupakan cakupan cabang Matematika Diskrit Buku 09; di sini fokus tuntas pada n = 2. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep saling lepas subbab A dan membuka perhitungan tiga himpunan pada Bab 9. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menambahkan |A ∩ B| alih-alih mengurangkannya, atau lupa bahwa total semesta bisa memuat anggota di luar A ∪ B. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Menghitung "hanya A", "hanya B", dan beda simetris</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ukuran daerah eksklusif |A \ B|, |B \ A|, dan |A Δ B| dari data dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran anggota yang berada tepat pada satu himpunan tanpa terjebak antara "anggota A" dan "anggota hanya A". [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan semantik A vs A \ B; definisi ukuran beda simetris |A Δ B| = |(A \ B) ∪ (B \ A)|; hubungan ke |A ∪ B| − |A ∩ B|. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>|A \ B| = |A| − |A ∩ B|; |B \ A| = |B| − |A ∩ B|; |A Δ B| = |A| + |B| − 2|A ∩ B|. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) temukan |A ∩ B| terlebih dahulu; (2) kurangkan dari |A| untuk mendapat "hanya A"; (3) kurangkan dari |B| untuk mendapat "hanya B"; (4) jumlahkan keduanya untuk mendapat beda simetris. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |A|=30, |B|=25, |A∩B|=10 maka hanya A = 20, hanya B = 15, dan |A Δ B| = 20 + 15 = 35. Latihan: tunjukkan mengapa |A ∪ B| = |A Δ B| + |A ∩ B| dan uji pada data 50 responden survei. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Identitas aljabar himpunan bagi operasi Δ menjadi hak milik Buku 23. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas daerah eksklusif yang akan divisualkan pada Bab 12 (diagram Venn). Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan |A ∩ B| hanya satu kali (menulis |A| + |B| − |A ∩ B|) saat mencari yang gemar *tepat satu* dari dua pilihan! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas komplemen dan batas maksimum-minimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang nilai yang mungkin untuk |A ∩ B| dan |A ∪ B| di dalam semesta berhingga U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |U \ (A ∪ B)| serta menemukan batas atas dan batas bawah yang sah bagi |A ∩ B| maupun |A ∪ B|. [S4]</p>
  <h4>Poin bahasan</h4><p>Hukum De Morgan versi kardinalitas |Aᶜ ∩ Bᶜ| = |U| − |A ∪ B|; batas bawah Fréchet |A ∩ B| ≥ max(0, |A| + |B| − |U|); batas atas |A ∩ B| ≤ min(|A|, |B|). Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>max(|A|, |B|) ≤ |A ∪ B| ≤ min(|U|, |A| + |B|); max(0, |A| + |B| − |U|) ≤ |A ∩ B| ≤ min(|A|, |B|). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur batas: (1) uji apakah |A| + |B| > |U|; (2) jika ya, kelebihan |A| + |B| − |U| wajib berada di irisan; (3) batas atas irisan selalu ditentukan oleh himpunan yang lebih kecil; (4) verifikasi dengan mengecek tak ada daerah bernilai negatif. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam survei 100 orang, 70 memakai kopi dan 60 memakai teh → minimal 70 + 60 − 100 = 30 orang memakai keduanya, dan maksimal 60 orang. Latihan: bila |U| = 80, |A| = 55, |B| = 40, tentukan rentang nilai yang mungkin untuk "tidak keduanya". Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pertidaksamaan probabilitas Bonferroni umum; fokus pada batas ukuran diskrit. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat deteksi inkonsistensi data sebelum menyusun perhitungan Bab 13 (kesalahan umum). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira |A ∩ B| selalu boleh bernilai 0 tanpa mengecek apakah |A| + |B| melebihi ukuran semesta |U|. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>E. Penerapan penghitungan bilangan bulat habis dibagi dua pembagi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan inklusi-eksklusi dua himpunan pada problem keterbagian bilangan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak bilangan dalam [1, N] yang habis dibagi p atau q menggunakan KPK(p, q). [S4]</p>
  <h4>Poin bahasan</h4><p>Himpunan A = kelipatan p dan B = kelipatan q; sifat A ∩ B = kelipatan KPK(p, q); kasus khusus ketika p dan q saling prima sehingga KPK(p, q) = p·q. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>|A ∪ B| = ⌊N / p⌋ + ⌊N / q⌋ − ⌊N / KPK(p, q)⌋. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung KPK(p, q) terlebih dahulu (jangan langsung kalikan p·q!); (2) hitung tiga nilai lantai (floor); (3) terapkan rumus inklusi-eksklusi; (4) jika ditanya yang *tidak* habis dibagi keduanya, kurangkan dari N. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [1, 100], kelipatan 4 atau 6: KPK(4, 6) = 12 ⇒ ⌊100/4⌋ + ⌊100/6⌋ − ⌊100/12⌋ = 25 + 16 − 8 = 33. Latihan: hitung banyak bilangan 1..300 yang habis dibagi 6 atau 9, serta yang tidak habis dibagi keduanya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Teorema sisa Cina dan fungsi totien Euler berada di ranah Teori Bilangan; di sini hanya fokus pada pencacahan dua pembagi. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menggabungkan teknik floor Bab 7.D dengan prinsip inklusi-eksklusi Bab 8.B. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil kali p × q (mis. 4 × 6 = 24) alih-alih KPK(4, 6) = 12 sehingga mengurangi terlalu sedikit! Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kardinalitas gabungan tiga himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip inklusi-eksklusi ke tiga himpunan A, B, C dengan fokus khusus pada ketepatan tanda (+, −, +), verifikasi hitungan elemen irisan tiga, serta penerapan survei dan keterbagian.</p>
  <details>
  <summary><h3>A. Rumus inklusi-eksklusi tiga himpunan dan bukti cacah elemen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus |A ∪ B ∪ C| melalui pelacakan berapa kali setiap jenis elemen dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara tepat koefisien tiap suku (+1 untuk tunggal, −1 untuk pasangan, +1 untuk rangkap tiga) dan menerapkan rumus pada data tiga himpunan. [S4]</p>
  <h4>Poin bahasan</h4><p>Rumus 7 suku inklusi-eksklusi tiga himpunan; pembuktian dengan menghitung kontribusi elemen x yang berada di 1, 2, atau tepat 3 himpunan; reduksi saat satu himpunan kosong. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kontribusi elemen x: (1) jika x di 1 himpunan: 1 − 0 + 0 = 1; (2) jika x di 2 himpunan: 2 − 1 + 0 = 1; (3) jika x di 3 himpunan: 3 − 3 + 1 = 1. Setiap elemen di A ∪ B ∪ C terhitung tepat sekali! Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A|=20, |B|=22, |C|=18, |A∩B|=7, |A∩C|=6, |B∩C|=5, |A∩B∩C|=3 ⇒ |A∪B∪C| = 60 − 18 + 3 = 45. Latihan: turunkan rumus tiga himpunan secara aljabar dengan memperlakukan A ∪ B ∪ C = (A ∪ B) ∪ C lalu menerapkan rumus Bab 8 dua kali. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Generalisasi formula untuk n ≥ 4 himpunan tidak dibahas di buku ini (bagian Matematika Diskrit Buku 09). Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Meneruskan langsung Bab 8.B dan menjadi tulang punggung pemecahan masalah 3 kategori pada Bab 12 dan 16. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan |A ∩ B ∩ C| alih-alih menambahkannya, sehingga elemen di pusat irisan rangkap tiga justru terhitung −1! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Menghitung ukuran 8 daerah saling lepas dari data total</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan A, B, C ke dalam 7 daerah bagian dalam ditambah 1 daerah luar di dalam semesta U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung masing-masing daerah saling lepas dengan metode isi-dari-dalam-ke-luar mulai dari |A ∩ B ∩ C|. [S5]</p>
  <h4>Poin bahasan</h4><p>Struktur 2³ = 8 daerah atomik dalam semesta tiga himpunan; perbedaan "A ∩ B" vs "hanya A dan B" (A ∩ B \ C); strategi pengisian mundur. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>"Hanya A ∩ B" = |A ∩ B| − |A ∩ B ∩ C|; "Hanya A" = |A| − ("hanya A∩B") − ("hanya A∩C") − |A ∩ B ∩ C|. Total 8 daerah = |U|. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengisian wajib: (1) tulis irisan tiga |A ∩ B ∩ C|; (2) isi tiga daerah pasangan eksklusif; (3) isi tiga daerah tunggal eksklusif; (4) isi daerah luar |U| − |A ∪ B ∪ C|; (5) cek tak ada bilangan negatif dan jumlah tepat |U|. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |A∩B|=10 dan |A∩B∩C|=4, maka daerah "hanya A dan B" bernilai 10 − 4 = 6. Latihan: uraikan seluruh 8 daerah untuk survei 120 pembaca dengan data |A|=50, |B|=45, |C|=40, |A∩B|=15, |A∩C|=12, |B∩C|=10, |A∩B∩C|=5. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Penggambaran visual lingkaran tidak dibahas mendalam di sini karena mendapat porsi khusus di Bab 12. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus langsung subbab A agar pembaca mampu menjawab pertanyaan lokal tiap segmen. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Langsung menempatkan angka |A ∩ B| ke daerah "hanya A dan B" tanpa mengurangi |A ∩ B ∩ C| terlebih dahulu. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Menjawab pertanyaan "tepat satu", "tepat dua", dan "minimal dua"</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan daerah atomik sesuai frasa bahasa soal survei yang presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat kuantifier "tepat satu", "tepat dua", "minimal dua", dan "maksimal satu" ke dalam ekspresi kardinalitas baku. [S4]</p>
  <h4>Poin bahasan</h4><p>Pembedaan kalimat "tepat k" terhadap "minimal k" dan "maksimal k"; rumus cepat dari suku S₁, S₂, S₃ pada prinsip inklusi-eksklusi. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Misal S₁ = ∑|A|, S₂ = ∑|A∩B|, S₃ = |A∩B∩C|. Maka: Tepat 2 = S₂ − 3S₃; Minimal 2 = S₂ − 2S₃; Tepat 1 = S₁ − 2S₂ + 3S₃. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur terjemahan: (1) pastikan apakah irisan rangkap tiga termasuk dalam kalimat soal; (2) pilih kombinasi daerah atomik yang cocok; (3) uji hasil dengan memastikan (Tepat 0) + (Tepat 1) + (Tepat 2) + (Tepat 3) = |U|. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pakai data S₁ = 135, S₂ = 37, S₃ = 5 ⇒ Tepat 2 = 37 − 15 = 22; Minimal 2 = 37 − 10 = 27; Tepat 1 = 135 − 74 + 15 = 76. Cek: 76 + 22 + 5 = 103 = |A ∪ B ∪ C|. Latihan: turunkan sendiri rumus "Tepat 1" dari jumlah tiga daerah tunggal eksklusif. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi pembangkit eksponensial; cukup tiga himpunan elementer. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menyediakan rumus praktis yang siap dipakai pada soal cerita kompleks Bab 16. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menggunakan S₂ − S₃ untuk "tepat dua" padahal S₃ muncul 3 kali dalam S₂ (sekali di tiap pasangan) sehingga harus dikurangi 3S₃! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Mencari irisan rangkap tiga yang tidak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus kebalikan saat |A ∪ B ∪ C| diketahui tetapi |A ∩ B ∩ C| menjadi peubah yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik rumus inklusi-eksklusi tiga himpunan untuk mencari nilai |A ∩ B ∩ C| serta mengecek kelayakan seluruh 8 daerah. [S5]</p>
  <h4>Poin bahasan</h4><p>Pengaturan ulang persamaan linier untuk S₃; verifikasi batas fisibilitas (setiap daerah atomik harus ≥ 0); deteksi soal yang tidak konsisten secara matematis. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>|A ∩ B ∩ C| = |A ∪ B ∪ C| − (|A| + |B| + |C|) + (|A ∩ B| + |A ∩ C| + |B ∩ C|). Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kelayakan: (1) hitung nilai x = |A ∩ B ∩ C|; (2) pastikan x ≥ 0; (3) pastikan x ≤ min(|A∩B|, |A∩C|, |B∩C|); (4) isi sisa 7 daerah dan pastikan tak ada satu pun yang negatif. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 60 peserta memakai minimal 1 dari 3 aplikasi; S₁ = 95, S₂ = 42 ⇒ x = 60 − 95 + 42 = 7. Latihan: bila |U| = 50, semua ikut minimal 1 klub, S₁ = 80, S₂ = 35, cari x lalu uji apakah mungkin bila |A ∩ B| = 8. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Pemrograman linier untuk ketidakpastian penuh tidak dibahas di buku ini. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca mendeteksi anomali data pada Bab 13 (kesalahan umum kardinalitas). Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Berhenti di angka x = |A ∩ B ∩ C| tanpa mengecek apakah nilai itu melebihi salah satu irisan dua himpunan (yang menghasilkan daerah negatif). Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>E. Masalah keterbagian tiga pembagi pada rentang [1, N]</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan inklusi-eksklusi tiga himpunan untuk menghitung kelipatan tiga bilangan bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak bilangan dalam [1, N] yang habis dibagi p, q, atau r menggunakan KPK pasangan dan KPK bertiga. [S4]</p>
  <h4>Poin bahasan</h4><p>Tiga himpunan kelipatan A, B, C; tujuh nilai lantai berbasis KPK(p,q), KPK(p,r), KPK(q,r), dan KPK(p,q,r); versi komplemen (koprima terhadap p·q·r). Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>|A ∪ B ∪ C| = ⌊N/p⌋ + ⌊N/q⌋ + ⌊N/r⌋ − ⌊N/KPK(p,q)⌋ − ⌊N/KPK(p,r)⌋ − ⌊N/KPK(q,r)⌋ + ⌊N/KPK(p,q,r)⌋. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) faktorkan prima p, q, r; (2) hitung tiga KPK berpasangan dan satu KPK bertiga; (3) hitung tujuh suku lantai; (4) gabungkan dengan pola tanda (+, −, +). Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [1, 1000] habis dibagi 2, 3, atau 5: 500 + 333 + 200 − 166 − 100 − 66 + 33 = 734; yang tidak habis dibagi ketiganya: 1000 − 734 = 266. Latihan: hitung banyak bilangan 1..600 yang habis dibagi 4, 6, atau 10. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Rumus umum φ(n) untuk faktor prima tak terbatas berada di Teori Bilangan; di sini khusus tiga pembagi konkret. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan aplikasi klasik teori bilangan sebelum beralih ke kardinalitas perkalian Kartesian pada Bab 10. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil kali p·q·r langsung ketika pembagi belum saling prima (mis. 4, 6, 10 memiliki KPK = 60, bukan 240!). Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kardinalitas perkalian Kartesian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan aturan perkalian |A × B| = |A|·|B| untuk himpunan berhingga, memperluasnya ke n faktor serta pangkat Aⁿ, menganalisis kasus nol dan batas kombinatorial, dan menerapkannya pada kode digital.</p>
  <details>
  <summary><h3>A. Bukti |A × B| = |A| · |B| melalui partisi baris</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus kardinalitas dua faktor dengan membagi A × B ke dalam himpunan-himpunan bagian saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara formal mengapa |A × B| = |A|·|B| untuk seluruh himpunan berhingga A dan B termasuk kasus kosong. [S4]</p>
  <h4>Poin bahasan</h4><p>Partisi A × B = ⨆_{a∈A} ({a} × B); korespondensi satu-satu {a} × B ↔ B; penjumlahan |A| buah suku yang masing-masing bernilai |B|. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Jika A dan B berhingga, maka A × B berhingga dan |A × B| = |A| · |B|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti: (1) bila A = ∅ maka A × B = ∅ sehingga 0 = 0·|B|; (2) bila A = {a₁, …, aₘ}, tulis Rᵢ = {aᵢ} × B; (3) tunjukkan Rᵢ saling lepas berpasangan; (4) tiap Rᵢ berbijeksi dengan B lewat (aᵢ, b) ↦ b sehingga |Rᵢ| = |B|; (5) jumlahkan: ∑ᵢ₌₁ᵐ |B| = m·|B|. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 jenis roti dan 4 pilihan selai memberi 5 × 4 = 20 kombinasi pasangan (roti, selai). Latihan: bila |A × B| = 24 dan |A| = 6, tentukan |B| sekaligus daftar seluruh faktorisasi pasangan bilangan asli yang mungkin bagi |A × B| = 24. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Aritmatika kardinal tak hingga (seperti |ℕ × ℕ| = |ℕ|) masuk ke Bab 11; di sini khusus himpunan berhingga. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan struktur kisi Bab 2.B–C dan aditivitas saling lepas Bab 8.A. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan |A| + |B| ketika dua tahap pilihan terjadi secara berurutan (salah kaprah aturan tambah vs kali). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Perluasan ke n faktor: |A₁ × A₂ × … × Aₙ|</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi aturan perkalian untuk tiga atau lebih himpunan dengan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran ruang produk n-tupel berhingga dan menguji apakah terdapat faktor kosong yang me-nol-kan seluruh produk. [S5]</p>
  <h4>Poin bahasan</h4><p>Induksi matematika dari n = 2 ke n = k + 1; sifat |A₁ × … × Aₙ| = ∏ᵢ₌₁ⁿ |Aᵢ|; efek faktor bernilai 0 atau 1 pada hasil akhir. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>|A₁ × A₂ × … × Aₙ| = |A₁| · |A₂| · … · |Aₙ| = ∏ᵢ₌₁ⁿ |Aᵢ|. Faktor beranggota 1 bersifat netral; satu faktor kosong membuat hasil 0. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) identifikasi semua faktor independen A₁, …, Aₙ; (2) pastikan tiap faktor berhingga; (3) periksa apakah ada satu saja |Aᵢ| = 0; (4) kalikan seluruh |Aᵢ|. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat nomor sederhana 2 huruf (26) diikuti 4 digit (10) menghasilkan 26² × 10⁴ = 6.760.000 kemungkinan. Latihan: berapa banyak tripel (x, y, z) ∈ {1..5} × {a, b, c} × {T, F}? Bagaimana bila faktor kedua diganti ∅? Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Aturan permutasi tanpa pengembalian n(n−1)…(n−k+1) dibahas di Kombinatorika, bukan produk Kartesian penuh. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan tepat bagi Bab 3 dan studi kasus Bab 17–18. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor kosong dalam perkalian panjang (mis. menghitung 5 × 4 × 0 = 20). Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Kardinalitas pangkat Kartesian |Aⁿ| = |A|ⁿ dan string biner</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan produk berulang Aⁿ dengan ruang kata (string) panjang n atas alfabet A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |Aⁿ| serta menafsirkan Aⁿ sebagai himpunan seluruh string panjang n dari alfabet berukuran |A|. [S4]</p>
  <h4>Poin bahasan</h4><p>Notasi Aⁿ = A × A × … × A (n kali); kasus A⁰ = {ε} beranggota 1 (string kosong); aplikasi ke string biner {0,1}ⁿ dan bit sandi. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk |A| = m dan n ≥ 1, |Aⁿ| = mⁿ. Konvensi teori bahasa: A⁰ = {ε} dengan |A⁰| = 1. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) tentukan ukuran alfabet m = |A|; (2) tentukan panjang posisi n; (3) cek apakah pengulangan simbol diizinkan (wajib diizinkan agar benar-benar Aⁿ); (4) hitung mⁿ. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu byte adalah elemen {0, 1}⁸ sehingga memuat 2⁸ = 256 nilai berbeda (0 sampai 255). Latihan: hitung banyak kata 4 huruf dari alfabet {A, C, G, T} (DNA) dan bandingkan dengan panjang 5. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Teori otomata dan bahasa formal Kleene star A* merupakan ranah Ilmu Komputer (Bidang 08). Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menunjukkan paralelisme langsung antara |{0, 1}ⁿ| = 2ⁿ dan |𝒫(A)| = 2ⁿ pada Bab 5–6. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mencampur |Aⁿ| = mⁿ dengan nᵐ (mis. untuk 3 posisi dari 10 digit menulis 3¹⁰ = 59.049 alih-alih 10³ = 1.000!). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas gabungan dan irisan dua produk Kartesian</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan inklusi-eksklusi Bab 8 dengan aturan kali untuk menghitung |(A × B) ∪ (C × D)|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kardinalitas gabungan dua produk Kartesian dengan memanfaatkan identitas (A × B) ∩ (C × D) = (A ∩ C) × (B ∩ D). [S3]</p>
  <h4>Poin bahasan</h4><p>Substitusi identitas Bab 4.C ke dalam rumus inklusi-eksklusi Bab 8.B; perhitungan jumlah sel pada gabungan dua persegi panjang diskrit. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>|(A × B) ∪ (C × D)| = |A|·|B| + |C|·|D| − |A ∩ C|·|B ∩ D|. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung |A × B| dan |C × D|; (2) cari himpunan irisan A ∩ C dan B ∩ D; (3) hitung |A ∩ C|·|B ∩ D|; (4) kurangkan dari jumlah awal agar tidak terhitung ganda. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A={1,2,3}, B={a,b}, C={2,3,4}, D={b,c} ⇒ 6 + 6 − |{2,3}|·|{b}| = 12 − 2 = 10 pasangan unik. Latihan: hitung |(A×B) ∪ (B×A)| untuk A = {1,2,3,4} dan B = {3,4,5}. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Gabungan tiga atau lebih persegi panjang abstrak (masalah Klee) berada di Geometri Komputasi. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4.C, Bab 8.B, dan Bab 10.A dalam satu teknik gabungan. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan |(A × B) ∪ (C × D)| = |A ∪ C|·|B ∪ D| (kesalahan fatal karena memasukkan pasangan silang yang tidak ada!). Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan |A × B| terhadap |𝒫(A × B)| dan |𝒫(A) × 𝒫(B)|</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi selisih ukuran antara tiga konstruksi besar yang menggabungkan produk dan kuasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung serta mengurutkan ukuran |A × B|, |𝒫(A) × 𝒫(B)|, dan |𝒫(A × B)| untuk sebarang bilangan bulat m, n ≥ 0. [S4]</p>
  <h4>Poin bahasan</h4><p>Tiga rumus eksponensial berbeda: m·n, 2^{m+n}, dan 2^{mn}; kasus khusus kebetulan m = n = 2; makna praktis jumlah relasi biner dari A ke B. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk |A| = m, |B| = n: |A × B| = m·n; |𝒫(A) × 𝒫(B)| = 2^{m+n}; |𝒫(A × B)| = 2^{m·n}. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbandingan: (1) substitusi m dan n ke ketiga rumus; (2) perhatikan bahwa 2^{mn} > 2^{m+n} segera setelah mn > m + n (yakni (m−1)(n−1) > 1); (3) cocokkan dengan jumlah relasi biner = 2^{mn}. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: m = 3, n = 4 ⇒ |A×B| = 12; |𝒫(A)×𝒫(B)| = 2⁷ = 128; |𝒫(A×B)| = 2¹² = 4.096. Latihan: tentukan semua pasangan bulat positif (m, n) yang memenuhi |𝒫(A × B)| = |𝒫(A) × 𝒫(B)|. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Banyaknya *fungsi* (nᵐ) menjadi cakupan Buku 29–30, bukan di sini. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Memperkuat disambiguasi tipe Bab 5.E dengan ukuran kuantitatif eksak. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira |𝒫(A × B)| = 2^{|A|} · 2^{|B|} = 2^{|A|+|B|} karena terbawa sifat perkalian biasa. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>F. Pemodelan ruang sandi dan tabel relasional</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan |A × B| dan |Aⁿ| untuk menghitung kapasitas kata sandi dan batas baris join basis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran maksimum hasil CROSS JOIN dua tabel basis data serta menghitung ruang pencarian brute-force sandi sederhana. [S4]</p>
  <h4>Poin bahasan</h4><p>CROSS JOIN SQL sebagai implementasi langsung A × B; ukuran entropi sandi sederhana dalam bit (log₂ |S|); bahaya ledakan ukuran pada query tanpa kondisi WHERE. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tabel T₁ punya r₁ baris dan T₂ punya r₂ baris, maka T₁ CROSS JOIN T₂ menghasilkan tepat r₁·r₂ baris. Ruang sandi alfabet m sepanjang n memiliki ukuran mⁿ. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi ukuran tiap tabel atau karakter alfabet; (2) hitung produk total; (3) pada kasus sandi, hitung estimasi waktu uji jika kecepatan 10⁹ tebakan/detik; (4) pada SQL, periksa kebutuhan syarat filter agar hasil tetap terkendali. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: join tabel 10.000 pelanggan dengan 5.000 produk menghasilkan 50 juta baris. Sandi 6 digit angka (10⁶) jebol < 1 milidetik pada 10⁹/detik, sedangkan 8 karakter dari 62 simbol (62⁸ ≈ 2,18×10¹⁴) jauh lebih besar. Latihan: bandingkan ukuran ruang sandi 10 digit angka vs 6 huruf kecil (a–z). Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Aspek kriptografi modern, salt, dan hashing dibahas di Ilmu Komputer (Keamanan Siber); di sini murni ukuran produk. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menutup blok hitung himpunan berhingga (Bab 7–10) sebelum melangkah ke himpunan tak hingga pada Bab 11. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi waktu retas hanya dengan mengalikan panjang sandi dengan ukuran alfabet (m·n) alih-alih memangkatkannya (mⁿ). Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Himpunan berhingga dan tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka pengantar kardinalitas himpunan tak hingga secara hati-hati dan rigor: definisi terhitung vs tak terhitung, Hotel Hilbert, terhitungnya ℤ dan ℚ, serta argumen diagonal Cantor bahwa ℝ dan 𝒫(ℕ) lebih besar dari ℕ.</p>
  <details>
  <summary><h3>A. Definisi berhingga, terhitung tak hingga (ℵ₀), dan tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan klasifikasi dasar ukuran himpunan menggunakan keberadaan bijeksi dengan ℕ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara formal himpunan berhingga, terhitung tak hingga (denumerable), terhitung (countable), dan tak terhitung (uncountable). [S3]</p>
  <h4>Poin bahasan</h4><p>Kriteria bijeksi ke ℕ = {1, 2, 3, …}; notasi aleph-nol (ℵ₀) untuk |ℕ|; definisi Dedekind-tak-hingga (berbijeksi dengan subhimpunan sejati dirinya). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan A disebut terhitung tak hingga jika |A| = |ℕ| = ℵ₀ (∃ bijeksi f : ℕ → A). A disebut terhitung (countable) bila berhingga atau |A| = ℵ₀; selain itu tak terhitung. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) periksa apakah |A| = n untuk suatu n ∈ ℕ₀; (2) jika tidak, coba susun daftar berurutan a₁, a₂, a₃, … yang memuat semua anggota A tepat sekali; (3) jika berhasil → terhitung tak hingga; jika mustahil → tak terhitung. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan bilangan genap positif E = {2, 4, 6, …} berbijeksi dengan ℕ melalui f(n) = 2n, sehingga |E| = |ℕ| = ℵ₀. Latihan: bangun bijeksi eksplisit antara ℕ dan himpunan bilangan kuadrat sempurna {1, 4, 9, 16, …}. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Aritmatika kardinal transfinit penuh (ordinal, hipotesis kontinum, aksioma pemilihan) berada di ranah S2. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Meneruskan prinsip bijeksi Bab 7.E ke semesta tak hingga. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mengira E ⊂ ℕ pasti memaksa |E| < |ℕ| seperti yang hanya berlaku pada himpunan berhingga! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Paradoks Hotel Hilbert dan penyisipan elemen pada himpunan tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan intuisi ℵ₀ + 1 = ℵ₀ dan ℵ₀ + ℵ₀ = ℵ₀ melalui metafora klasik David Hilbert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus pemetaan pergeseran kamar untuk menampung 1 tamu baru, k tamu baru, maupun tak hingga tamu baru di hotel berpenghuni penuh ℵ₀ kamar. [S3]</p>
  <h4>Poin bahasan</h4><p>Pergeseran f(n) = n + 1 untuk 1 tamu baru; f(n) = n + k untuk k tamu baru; f(n) = 2n untuk bus berisi ℵ₀ tamu baru; alasan paradoks ini gagal di hotel berhingga. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan terhitung tak hingga: ℵ₀ + 1 = ℵ₀, ℵ₀ + k = ℵ₀ (k ∈ ℕ), dan ℵ₀ + ℵ₀ = ℵ₀. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penampungan: (1) tamu lama di kamar n dipindahkan ke f(n); (2) pastikan f bersifat injektif (tidak ada dua tamu sekamar); (3) tempatkan tamu baru di kamar-kamar yang kosong (tidak masuk rentang f). Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ℵ₀ tamu baru, pindah tamu kamar n ke kamar 2n; seluruh kamar ganjil {1, 3, 5, …} menjadi kosong. Latihan: tuliskan rumus bijeksi eksplisit dari ℕ ke ℤ = {0, ±1, ±2, …} dengan pola 0, 1, −1, 2, −2, … untuk membuktikan |ℤ| = ℵ₀. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi tak hingga bus berisi tak hingga tamu (karena setara ℕ × ℕ di subbab C). Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi kuat mengapa bilangan bulat ℤ berkardinalitas sama dengan ℕ. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tamu baru di "kamar terakhir + 1", padahal ℕ tidak memiliki elemen terakhir! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>C. Keterhitungan ℕ × ℕ dan bilangan rasional ℚ (diagonal Cantor)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan melalui penomoran zig-zag/diagonal bahwa ℕ × ℕ dan ℚ⁺ sama besar dengan ℕ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara mendaftar seluruh pasangan (m, n) ∈ ℕ × ℕ berdasarkan jumlah m + n serta membuang pecahan tak-sederhana untuk ℚ⁺. [S3]</p>
  <h4>Poin bahasan</h4><p>Kisi ℕ × ℕ yang disusun menurut diagonal konstan m + n = 2, 3, 4, …; fungsi pasangan Cantor π(m, n); perluasan ke ℚ penuh (negatif, nol, positif). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pasangan Cantor (untuk ℕ₀): π(x, y) = ½(x + y)(x + y + 1) + y bersifat bijektif dari ℕ₀ × ℕ₀ ke ℕ₀. Jadi |ℕ × ℕ| = |ℚ| = ℵ₀. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah daftar ℚ⁺: (1) buat kisi baris-kolom untuk pecahan p/q; (2) susuri diagonal p + q = 2, 3, 4, …; (3) lewati pecahan yang tidak dalam bentuk paling sederhana (FPB(p, q) > 1); (4) beri nomor urut 1, 2, 3, … pada pecahan yang lolos. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh urutan awal ℚ⁺: 1/1, 1/2, 2/1, 1/3, (skip 2/2), 3/1, 1/4, 2/3, 3/2, 4/1, … Latihan: hitung nilai π(2, 3) pada fungsi pasangan Cantor dan tentukan pasangan (x, y) untuk urutan ke-10. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Konstruksi formal medan ℚ sebagai kelas ekuivalensi berada di Pengantar Analisis Real; di sini fokus pada kardinalitas. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan produk Kartesian Bab 2 ke kardinalitas tak hingga secara mengejutkan. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendaftar ℚ⁺ baris demi baris (1/1, 1/2, 1/3, … dulu) sehingga tidak pernah sampai ke baris kedua (2/1)! Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Argumen diagonal Cantor: ketakterhitungan bilangan real ℝ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan melalui bukti kontradiksi Georg Cantor (1891) bahwa interval (0, 1) dan ℝ tidak dapat didaftar satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi langkah demi langkah argumen diagonal Cantor untuk menunjukkan bahwa tidak ada bijeksi antara ℕ dan (0, 1). [S8]</p>
  <h4>Poin bahasan</h4><p>Ekspansi desimal tak berhenti pada (0, 1); penanganan ambiguitas 0,4999… = 0,5000…; konstruksi bilangan baru d = 0,d₁d₂d₃… yang berbeda di digit ke-n dari rₙ; simbol kardinalitas kontinum c = |ℝ|. Sumber: [S8]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Cantor: |ℕ| = ℵ₀ < |(0, 1)| = |ℝ| = c = 2^{ℵ₀}. Bilangan real bersifat tak terhitung (uncountable). Sumber: [S8]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bukti: (1) andaikan ada daftar lengkap r₁, r₂, r₃, … atas (0, 1); (2) bentuk bilangan d = 0,d₁d₂d₃… dengan aturan dₙ = 4 jika digit ke-n dari rₙ bukan 4, dan dₙ = 5 jika digit ke-n adalah 4 (hindari digit 0 dan 9 agar representasi unik!); (3) buktikan d ∈ (0, 1) dan d ≠ rₙ untuk semua n — kontradiksi! Sumber: [S8]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila r₁ = 0,2718…, r₂ = 0,3141…, r₃ = 0,5454…, maka aturan 4/5 memberi d₁=4, d₂=4, d₃=4, … sehingga d berbeda di setiap posisi diagonal. Latihan: jelaskan mengapa memilih aturan hanya memakai digit 0 dan 9 berisiko merusak pembuktian! Sumber: [S8]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran Lebesgue atau himpunan Cantor fraktal; cukup pembuktian ketakterhitungan ℝ. Sumber: [S8]</p>
  <h4>Keterkaitan</h4><p>Menjawab secara tegas pertanyaan apakah semua tak hingga berukuran sama. Sumber: [S8]</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan masalah representasi desimal ganda (mis. 0,2000… = 0,1999…) sehingga bilangan baru d secara tidak sengaja ternyata sudah ada dalam daftar! Sumber: [S8]</p>
  </details>
  <details>
  <summary><h3>E. Teorema Cantor umum: |A| < |𝒫(A)| untuk semua himpunan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tidak pernah ada surjeksi (apalagi bijeksi) dari himpunan A ke himpunan kuasanya 𝒫(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bukti diagonal abstrak Teorema Cantor untuk menunjukkan hierarki tak berhingga dari ukuran tak hingga: |ℕ| < |𝒫(ℕ)| < |𝒫(𝒫(ℕ))| < …. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan diagonal D = {x ∈ A : x ∉ f(x)}; pembuktian kontradiksi bahwa D tidak memiliki prapeta a ∈ A; konsekuensi ketiadaan "himpunan terbesar" (paradoks Cantor). Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Cantor: ∀A, tidak ada fungsi surjektif f : A → 𝒫(A), sehingga |A| < |𝒫(A)|. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti: (1) andaikan f : A → 𝒫(A) surjektif; (2) definisikan D = {x ∈ A : x ∉ f(x)} ∈ 𝒫(A); (3) karena f surjektif, ada a ∈ A dengan f(a) = D; (4) tanyakan apakah a ∈ D? Jika a ∈ D ⇒ a ∉ f(a) = D (kontradiksi); jika a ∉ D ⇒ a ∈ f(a) = D (kontradiksi). Sumber: [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh berhingga: untuk A = {1,2}, |A|=2 < |𝒫(A)|=4; bila f(1)={1}, f(2)=∅, maka D = {2} tidak ada dalam citra f! Latihan: jalankan konstruksi D pada A = {a, b, c} dengan f(a)={a,b}, f(b)={c}, f(c)={b,c} dan pastikan D tidak muncul. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Hipotesis Kontinum (apakah ada kardinal di antara ℵ₀ dan 2^{ℵ₀}) hanya disinggung sebagai catatan batas ke jenjang S2. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menyatukan himpunan kuasa Bab 5–6 dengan teori kardinalitas Bab 11 sebagai puncak konseptual Buku 24. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Mengira bukti Teorema Cantor hanya berlaku pada himpunan berhingga (2ⁿ > n) dan gagal saat A tak hingga. Sumber: [S1]</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kardinalitas dan diagram Venn</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan visualisasi daerah (yang tata gambar dasarnya sudah dipelajari di Buku 21) dengan pengisian angka kardinalitas secara presisi, untuk kasus dua maupun tiga himpunan, hingga verifikasi silang terhadap rumus inklusi-eksklusi.</p>
  <details>
  <summary><h3>A. Mengisi diagram Venn dua himpunan berangka</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data |U|, |A|, |B|, dan |A ∩ B| menjadi empat angka saling lepas pada dua lingkaran bertumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi empat wilayah atomik diagram Venn dua himpunan tanpa menuliskan angka ganda dan memvalidasi totalnya terhadap |U|. [S5]</p>
  <h4>Poin bahasan</h4><p>Empat wilayah: hanya A, irisan A ∩ B, hanya B, dan luar U \ (A ∪ B); aturan pengisian irisan terlebih dahulu; uji jumlah total = |U|. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah: w₁ = |A| − |A∩B|, w₂ = |A∩B|, w₃ = |B| − |A∩B|, w₄ = |U| − (w₁ + w₂ + w₃). Syarat sah: semua wᵢ ≥ 0. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) gambar kotak semesta U dan dua lingkaran beririsan; (2) isi w₂ = |A ∩ B| pertama kali; (3) isi w₁ = |A| − w₂ dan w₃ = |B| − w₂; (4) isi w₄ di luar lingkaran; (5) cek w₁ + w₂ + w₃ + w₄ = |U|. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |U|=60, |A|=28, |B|=22, |A∩B|=9 ⇒ w₂=9, w₁=19, w₃=13, w₄=19; cek: 19+9+13+19 = 60. Latihan: bila hanya A = 14, hanya B = 18, luar = 8, dan |U| = 52, hitung |A ∩ B| dan |A|. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Teori dasar menggambar serta mengarsir diagram Venn telah tuntas di Buku 21; di sini fokus murni pada pelabelan angka kardinalitas. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan langsung rumus inklusi-eksklusi Bab 8.B dan 8.C. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menulis angka total |A| langsung di dalam bagian "hanya A" sehingga total keempat wilayah melebihi |U|! Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>B. Mengisi diagram Venn tiga himpunan dari pusat ke tepi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun delapan angka saling lepas pada tiga lingkaran bertumpuk dengan urutan pusat → kelopak → pinggir → luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi seluruh delapan wilayah diagram Venn tiga himpunan secara akurat dan menggunakannya untuk menjawab pertanyaan gabungan mana pun. [S4]</p>
  <h4>Poin bahasan</h4><p>Pelabelan 8 wilayah: pusat (3 himpunan), 3 kelopak pasangan eksklusif, 3 pinggir tunggal eksklusif, dan luar semesta; strategi bekerja dengan peubah x bila pusat belum diketahui. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat c = |A∩B∩C|; kelopak a_b = |A∩B| − c; pinggir a = |A| − a_b − a_c − c; luar u = |U| − (jumlah 7 wilayah dalam). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur berurutan: (1) tulis nilai c di irisan terdalam; (2) kurangi c dari masing-masing irisan dua untuk mengisi tiga kelopak; (3) kurangi kelopak terkait dan c dari total tiap lingkaran; (4) hitung wilayah luar dari |U|; (5) jumlahkan seluruh 8 angka. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pusat 3, |A∩B|=8 ⇒ kelopak AB = 5; |A∩C|=6 ⇒ AC = 3; |A|=20 ⇒ hanya A = 20 − 5 − 3 − 3 = 9. Latihan: lengkapkan 8 wilayah dari data 100 peserta: |A|=45, |B|=40, |C|=35, |A∩B|=15, |A∩C|=12, |B∩C|=10, |A∩B∩C|=4. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Batas visual Venn hanya nyaman sampai n = 3; untuk n ≥ 4 wajib menggunakan aljabar inklusi-eksklusi atau diagram Edwards. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Mengubah rumus aljabar Bab 9.A–B menjadi peta visual yang mudah diaudit. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengisi pinggir tunggal sebelum mengurangi kedua kelopak dan pusat sehingga muncul angka negatif yang merusak konsistensi. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Menyelesaikan diagram Venn dengan peubah tak diketahui x</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu peubah aljabar x di irisan pusat ketika soal hanya memberikan total gabungan tanpa nilai pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan ketujuh wilayah lain dalam bentuk fungsi linier terhadap x, menyusun persamaan total |U|, dan memecahkannya secara sistematis. [S5]</p>
  <h4>Poin bahasan</h4><p>Penempatan x pada pusat; ekspresi seperti (12 − x) pada kelopak dan (A_total − … + x) pada pinggir; penyusunan persamaan linier satu peubah. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah menulis pusat = x, kelopak = |A∩B| − x, pinggir = |A| − |A∩B| − |A∩C| + x. Penjumlahan semua 8 ekspresi = |U| menghasilkan persamaan dalam x. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aljabar: (1) tetapkan x = |A ∩ B ∩ C|; (2) nyatakan ketiga kelopak dalam x; (3) nyatakan ketiga pinggir dalam x (perhatikan tanda +x akibat pengurangan dua kali!); (4) jumlahkan semua wilayah = |U|; (5) pecahkan x lalu cek semua wilayah ≥ 0. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal kelopak AB = 10−x, AC = 8−x, dan |A|=25 → hanya A = 25 − (10−x) − (8−x) − x = 7 + x. Latihan: bila |U|=50, luar=5, |A|=25, |B|=22, |C|=20, dan tiap irisan pasangan sama dengan 8, tentukan x dan semua wilayahnya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Sistem persamaan multi-peubah bebas menggunakan matriks berada di Aljabar Linier; di sini fokus pada 1 peubah x di diagram Venn. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan versi aljabar Bab 9.D dengan versi visual diagram Venn. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali +x saat menyederhanakan |A| − (|A∩B| − x) − (|A∩C| − x) − x! Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang diagram Venn terhadap rumus inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Melatih kebiasaan audit dua jalur untuk mendeteksi salah hitung secara instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah tabel 8 angka di diagram Venn sepenuhnya konsisten dengan rumus inklusi-eksklusi dan ketidaksamaan batas data. [S4]</p>
  <h4>Poin bahasan</h4><p>Audit 4 lapis: non-negativitas setiap wilayah; kesamaan jumlah baris tiap lingkaran terhadap |A|, |B|, |C|; kesamaan jumlah dua kelopak+pusat terhadap |A∩B|; kesamaan total terhadap |U|. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus audit: ∀wᵢ ≥ 0; ∑_{w ⊆ A} w = |A|; ∑_{w ⊆ A∩B} w = |A∩B|; ∑ᵢ₌₁⁸ wᵢ = |U|; |A ∪ B ∪ C| cocok dengan rumus PIE. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa 4 langkah: (1) pastikan tidak ada angka negatif; (2) jumlahkan 4 sel di dalam lingkaran A lalu bandingkan dengan soal; (3) ulangi untuk B, C, dan ketiga irisan pasangan; (4) bandingkan jumlah 7 sel dalam dengan rumus PIE 7 suku. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hasil hitung memberi hanya A = −2, segera simpulkan data atau perhitungan irisan salah (tidak ada himpunan berukuran negatif!). Latihan: diberikan diagram Venn berisi 8 angka tertentu, temukan satu angka yang keliru dan perbaiki agar seluruh 4 cek audit lulus. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Pengujian statistik chi-kuadrat terhadap tabel kontingensi menjadi domain Statistika; di sini hanya uji eksak kardinalitas. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menyiapkan mentalitas audit data yang dipakai intensif di Bab 13 (kesalahan umum kardinalitas). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Merasa cukup hanya karena total 8 wilayah sama dengan |U|, padahal jumlah lingkaran A sendiri meleset dari data soal. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>E. Membaca grafik batas dan diagram Venn untuk kasus khusus (saling lepas / subset)</h3></summary>
  <p><strong>Catatan:</strong> Menangani topologi diagram Venn yang menyederhana ketika A ⊆ B atau B ∩ C = ∅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan pengisian angka ketika sebagian wilayah wajib bernilai 0 akibat relasi inklusi atau saling lepas. [S3]</p>
  <h4>Poin bahasan</h4><p>Implikasi A ⊆ B ⇒ |A \ B| = 0 dan |A ∩ B| = |A|; implikasi B ∩ C = ∅ ⇒ |A ∩ B ∩ C| = 0; penyederhanaan rumus PIE saat wilayah nol teridentifikasi sejak awal. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A ⊆ B, maka w(A \ B) = 0 dan |A ∪ B| = |B|. Jika B ∩ C = ∅, maka |B ∩ C| = 0 dan otomatis |A ∩ B ∩ C| = 0. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) baca syarat logis soal ("semua X adalah Y", "tidak ada Y yang Z"); (2) kunci wilayah mustahil menjadi 0 di awal; (3) isi sisa wilayah dengan prosedur pusat-ke-tepi; (4) cek kesesuaian syarat inklusi. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semua anggota tim lomba (L) adalah siswa IPA (I), dan tak ada siswa IPS (S) yang ikut tim L ⇒ |L \ I| = 0 dan |L ∩ S| = 0 serta |L ∩ I ∩ S| = 0. Latihan: gambar dan isi diagram Venn untuk 80 siswa dengan ketentuan tersebut serta data angka bebas yang konsisten. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Silogisme kategoris Aristotelian dipelajari di Logika Matematika Buku 01–05; di sini fokus pada penghitungan kardinalitas wilayah. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar pembaca ke analisis kesalahan sistematis Bab 13. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengisi ketiga irisan pasangan bernilai positif padahal soal secara eksplisit menyatakan dua himpunan saling lepas. Sumber: [S3]</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum kardinalitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah enam jebakan paling sering muncul dalam penghitungan kardinalitas — mulai dari hitung ganda irisan, melupakan elemen kosong/bersarang, mencampur aturan kali-tambah, hingga generalisasi keliru ke himpunan tak hingga.</p>
  <details>
  <summary><h3>A. Hitung ganda elemen pada gabungan yang bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa penjumlahan langsung |A| + |B| melambungkan hasil ketika A ∩ B ≠ ∅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kapan terjadi perhitungan ganda pada dua atau tiga himpunan serta mengoreksinya dengan tepat memakai prinsip inklusi-eksklusi. [S4]</p>
  <h4>Poin bahasan</h4><p>Gejala hasil hitung melebihi |U|; sumber kesalahan karena lupa mengurangkan irisan dua atau menambah kembali irisan tiga; analisis kasus survei nyata. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Besarnya kelebihan hitung pada dua himpunan tepat sama dengan |A ∩ B|; pada tiga himpunan sebesar |A∩B| + |A∩C| + |B∩C| − |A∩B∩C|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kesalahan: (1) bandingkan |A| + |B| dengan total semesta |U|; (2) periksa apakah definisi A dan B saling lepas; (3) koreksi dengan mengurangi irisan pasangan dan mengembalikan irisan rangkap tiga. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panitia mencatat 32 pendaftar lomba catur dan 28 pendaftar futsal lalu menyimpulkan ada 60 siswa unik, padahal 10 siswa mendaftar keduanya sehingga peserta unik sebenarnya 50. Latihan: audit laporan yang menyebut 120 siswa ikut minimal satu dari tiga klub dengan S₁=180, S₂=55, S₃=15. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bias sampling dalam survei sosial; fokus pada konsistensi aritmatika himpunan. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali konsep Bab 8 dan Bab 9 sebagai alat koreksi kesalahan. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan angka hasil penjumlahan mentah walau jelas-jelas melampaui jumlah seluruh anggota populasi |U|. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Salah baca antara "A" dan "hanya A" atau "A ∩ B" dan "hanya A ∩ B"</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ambiguitas bahasa alami pada soal cerita kardinalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan teks soal berbahasa Indonesia secara presisi ke notasi himpunan dan membedakan daerah total terhadap daerah eksklusif. [S5]</p>
  <h4>Poin bahasan</h4><p>Kata kunci pemicu: "menyukai A" vs "hanya menyukai A", "mengambil A dan B" vs "tepat mengambil A dan B"; perbedaan |A ∩ B| dan |A ∩ B \ C|. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>"A" berarti seluruh lingkaran A (|A|); "hanya A" berarti A \ (B ∪ C). "A dan B" berarti A ∩ B; "hanya A dan B" berarti (A ∩ B) \ C. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca teliti: (1) garis bawahi kata "hanya", "tepat", "minimal", "tidak keduanya"; (2) tuliskan simbol himpunan sebelum menulis angka; (3) pastikan tidak mengurangi irisan dua kali bila angka yang diberikan sudah berupa wilayah eksklusif. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalimat "8 siswa memilih matematika dan fisika" artinya |M ∩ F| = 8 (termasuk yang memilih ketiganya), sedangkan "8 siswa hanya memilih matematika dan fisika" artinya |(M ∩ F) \ K| = 8. Latihan: perbaiki dua solusi kontras terhadap soal cerita yang diberi kata "hanya" pada salah satu irisan. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Analisis linguistik formal kalimat majemuk menjadi bagian Semantik/Logika; di sini terbatas pada soal kardinalitas. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan diagram Bab 12 dengan keterampilan pemecahan soal cerita Bab 16. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Mengurangi |M ∩ F ∩ K| dari angka "hanya M dan F" sehingga terjadi pengurangan ganda yang menyebabkan nilai negatif. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>C. Salah hitung akibat himpunan kosong dan kurung bersarang</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kekeliruan saat menghitung |∅|, |{∅}|, |{∅, {∅}}|, dan himpunan elemen sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan memperbaiki kekeliruan klasifikasi tingkat kurung serta keberadaan anggota kosong dalam himpunan kuasa maupun daftar bersarang. [S3]</p>
  <h4>Poin bahasan</h4><p>Kontras 0 = |∅| vs 1 = |{∅}| vs 2 = |{∅, {∅}}|; kekeliruan |{a, {a}}| dianggap 1; kekeliruan |𝒫(∅)| dianggap 0. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>|∅| = 0; |{∅}| = 1; |{{∅}}| = 1; |{∅, {∅}}| = 2; |𝒫(∅)| = 1; |𝒫({∅})| = 2. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) ganti sementara setiap subhimpunan tingkat-1 dengan label huruf (mis. X = ∅, Y = {∅}); (2) buang duplikat setelah mengecek apakah dua label identik; (3) hitung jumlah label yang tersisa. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S = {∅, {∅}, {∅}}, labelnya X, Y, Y → uniknya {X, Y} sehingga |S| = 2 (bukan 3 dan bukan 0). Latihan: temukan kesalahan pada klaim "|{1, {1}, {1, 1}}| = 1" lalu tuliskan jawaban dan alasan yang sah. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paradoks Russell atau aksioma keteraturan ZF (ranah S2). Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Memperkokoh pemahaman Bab 5.B dan Bab 7.C sebelum masuk ke evaluasi latihan menyeluruh Bab 15–16. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menyatakan {∅} adalah himpunan kosong hanya karena ada simbol ∅ di dalamnya. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Tertukar antara aturan penjumlahan (∪) dan aturan perkalian (×)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan situasi "memilih satu dari dua kategori" terhadap "memilih satu dari tiap kategori secara berurutan".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara tepat antara |A| + |B| dan |A|·|B| berdasarkan kata hubung logis "atau" (saling lepas) vs "dan lalu" (berurutan). [S4]</p>
  <h4>Poin bahasan</h4><p>Kata hubung "atau" untuk pilihan alternatif tunggal (aturan tambah); "dan/kemudian" untuk pemilihan berurutan bebas (aturan kali); kesalahan mencampur 2ⁿ dengan n² dan 2n. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Alternatif saling lepas: |A ∪ B| = |A| + |B|. Keputusan berurutan independen: |A × B| = |A|·|B|. Keputusan ya/tidak per item: |𝒫(A)| = 2^{|A|}. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kalimat soal: (1) jika objek hasil akhir hanya *satu* item dari A atau B → tambah; (2) jika objek hasil akhir berupa *pasangan* (a, b) → kali; (3) jika objek hasil akhir berupa *subhimpunan* bebas ukuran dari A → pangkat 2ⁿ. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih 1 dari 4 minuman *atau* 1 dari 3 camilan memberi 4 + 3 = 7 pilihan; memilih 1 minuman *dan* 1 camilan memberi 4 × 3 = 12 paket; memilih sebarang kumpulan topping dari 4 topping memberi 2⁴ = 16 variasi. Latihan: klasifikasikan 6 skenario kantin/toko ke aturan tambah, kali, atau 2ⁿ. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Permutasi P(n, k) dan kombinasi C(n, k) tanpa pengulangan dibahas di cabang Kombinatorika. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman strategis lintas Bab 6, Bab 8, dan Bab 10. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Memakai 4 × 3 = 12 untuk memilih *satu* item saja dari menu berisi 4 minuman atau 3 camilan. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan batas indeks (off-by-one) pada himpunan bilangan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah meleset satu angka pada rentang inklusif/eksklusif serta pemotongan lantai (floor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan b − a vs b − a + 1 serta batas interval setengah terbuka [a, b). [S4]</p>
  <h4>Poin bahasan</h4><p>Perbandingan [a, b], (a, b), [a, b), (a, b] untuk bilangan bulat; uji dengan kasus rentang kecil b = a + 1 atau b = a; kesalahan ⌊U/d⌋ − ⌊L/d⌋ saat L habis dibagi d. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah integer di [L, U] = U − L + 1; kelipatan d di [L, U] = ⌊U/d⌋ − ⌊(L−1)/d⌋ (BUKAN ⌊U/d⌋ − ⌊L/d⌋!). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) selalu ganti batas soal dengan bilangan kecil berjarak 2–3 (mis. [10, 12] kelipatan 5); (2) hitung manual dengan jari untuk menguji rumus; (3) jika batas bawah L termasuk, kurangi 1 pada batas pengurang ⌊(L−1)/d⌋. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kelipatan 5 pada [10, 20] adalah {10, 15, 20} (jumlah 3). Rumus salah ⌊20/5⌋ − ⌊10/5⌋ = 4 − 2 = 2; rumus benar ⌊20/5⌋ − ⌊9/5⌋ = 4 − 1 = 3! Latihan: cari banyak kelipatan 6 pada [30, 90] inklusif dengan rumus benar dan verifikasi daftar ujungnya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan off-by-one pada perulangan kode C/Python secara mendalam (ranah Ilmu Komputer). Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kelemahan klasik yang kerap merusak jawaban akhir soal Bab 7.D, 8.E, dan 9.E. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak kelipatan d pada [L, U] cukup dihitung dari ⌊(U − L)/d⌋ padahal batas bawah bisa pas tepat kelipatan d! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>F. Menerapkan sifat berhingga secara keliru pada himpunan tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menghindari paradoks semu akibat mengekstrapolasi aturan |A| < |B| dari dunia berhingga ke dunia tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pernyataan tak hingga yang keliru (seperti "|2ℕ| = ½|ℕ|" atau "|ℚ| > |ℕ|") dan menyangkalnya menggunakan bijeksi konkret. [S2]</p>
  <h4>Poin bahasan</h4><p>Tiga kekeliruan populer: mengira subhimpunan sejati tak hingga selalu lebih kecil; mengira kerapatan ℚ memaksanya tak terhitung; mengira ℝ dan ℚ sama-sama "tak hingga" jadi pasti sama besar. Sumber: [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Fakta benar: |2ℕ| = |ℕ| = |ℤ| = |ℚ| = |ℕ × ℕ| = ℵ₀; tetapi |ℕ| < |ℝ| = |𝒫(ℕ)| = c. Sifat "bagian < keseluruhan" hanya berlaku mutlak untuk himpunan berhingga! Sumber: [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: (1) periksa apakah himpunan yang dibahas berhingga atau tak hingga; (2) bila tak hingga, hentikan pemakaian logika pengurangan atau pembagian biasa; (3) uji kesetaraan ukuran dengan mencari bijeksi (atau buktikan ketiadaannya via diagonal Cantor). Sumber: [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski ℚ padat di ℝ (selalu ada rasional di antara dua real), ℚ tetap terhitung sedangkan ℝ tak terhitung. Latihan: beri alasan formal mengapa pernyataan "karena ℤ ⊃ ℕ maka |ℤ| > |ℕ|" salah, lalu sertakan fungsi bijeksinya. Sumber: [S2]</p>
  <h4>Batas Cakupan</h4><p>Teori ukuran (measure) yang membedakan panjang interval nol bagi ℚ dan 1 bagi [0, 1] masuk Analisis Real, bukan kardinalitas murni. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan menjembatani evaluasi kesalahan dari dunia berhingga hingga batas tak hingga Bab 11. Sumber: [S2]</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konsep "lebih rapat" (density) dengan "berkardinalitas lebih besar" ketika membandingkan ℚ dan ℝ. Sumber: [S2]</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan perkalian Kartesian</h2></summary>
<p><strong>Catatan:</strong> Bab latihan terarah untuk mengokohkan penguasaan pasangan berurutan, produk Kartesian dua dan tiga himpunan, pembuktian sifat aljabarnya, serta analisis kasus kosong dan penyangkal.</p>
  <details>
  <summary><h3>A. Latihan kesamaan pasangan dan pemetaan koordinat</h3></summary>
  <p><strong>Catatan:</strong> Paket soal terstruktur untuk menguji sensitivitas urutan, notasi Kuratowski, dan penyelesaian sistem persamaan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal kesamaan pasangan linier/kuadrat, menulis pengkodean Kuratowski, dan membedakan pasangan dari himpunan secara cepat tanpa galat. [S3]</p>
  <h4>Poin bahasan</h4><p>Soal aljabar dua komponen; konversi ke bentuk {{a}, {a, b}}; pemetaan titik pada kuadran bidang ℝ²; soal jebakan {a, b} vs (a, b). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: seluruh nilai peubah memenuhi kedua koordinat secara serentak setelah substitusi balik. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pengerjaan: (1) tulis dua persamaan terpisah dari kesamaan pasangan; (2) periksa domain bilangan (ℕ, ℤ, atau ℝ); (3) uji balik ke bentuk awal; (4) untuk Kuratowski, periksa kurung ganda. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk (x + 1, y − 2) = (5, 3), diperoleh x + 1 = 5 ⇒ x = 4 dan y − 2 = 3 ⇒ y = 5; uji balik: (4+1, 5−2) = (5, 3), dan bentuk Kuratowski (4, 5) = {{4}, {4, 5}}. Latihan inti: (1) cari semua (x, y) ∈ ℤ² agar (x² − 4, 2x + y) = (5, 7); (2) tulis bentuk Kuratowski dari (3, 3) dan (3, 5); (3) tentukan apakah (a, b) = {a, b} mungkin terjadi. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan teori Bab 1; fokus murni pada eksekusi soal dan verifikasi hasil. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menguji kembali seluruh capaian Bab 1 dalam satu set latihan progresif. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menyisakan solusi kuadrat negatif saat soal secara tegas meminta domain bilangan asli ℕ. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Latihan menyusun A × B, B × A, dan diagram kisi</h3></summary>
  <p><strong>Catatan:</strong> Latihan keterampilan pendaftaran sistematis serta penggambaran daerah produk pada bidang Kartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memproduksi daftar pasangan A × B dan B × A secara lengkap, membandingkan irisannya, serta menggambar daerah campuran interval dan titik diskrit. [S4]</p>
  <h4>Poin bahasan</h4><p>Daftar leksikografis; identifikasi (A × B) ∩ (B × A) = (A ∩ B)²; sketsa daerah [a, b] × {c, d} dan (a, b) × [c, d]. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas pengecekan cepat: (A × B) ∩ (B × A) = (A ∩ B) × (A ∩ B). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: (1) urutkan elemen A dan B; (2) tulis A × B dan B × A secara terblok; (3) cocokkan jumlah anggota terhadap |A|·|B|; (4) tandai batas terbuka/tertutup dengan garis putus-putus atau utuh saat menggambar. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {1, 2} dan B = {2, 3}, A × B = {(1,2),(1,3),(2,2),(2,3)} dan B × A = {(2,1),(2,2),(3,1),(3,2)}, sehingga irisannya tepat {(2,2)} = (A ∩ B)². Latihan inti: untuk A = {−1, 0, 2} dan B = {0, 2, 4}, daftar A × B, B × A, dan irisannya lalu cocokkan dengan (A ∩ B)². Selanjutnya sketsakan [−1, 2) × {1, 3} pada ℝ². Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perhitungan luas integral karena berada di luar cakupan teori himpunan dasar. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menguji capaian praktis Bab 2 sebelum naik ke tiga dimensi pada subbab C. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mencampur arah batas garis (tertutup digambar putus-putus) atau melupakan salah satu pasangan diagonal saat menghitung irisan. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Latihan produk tiga himpunan dan uji asosiatif ketat</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun tripel A × B × C dan membedakan pasangan bersarang dari tripel datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangkitkan daftar A × B × C lengkap memakai pohon 3 tingkat serta menulis bijeksi eksplisit antara (A × B) × C dan A × (B × C). [S5]</p>
  <h4>Poin bahasan</h4><p>Pohon cabang 3 lapis; penyusunan tripel terurut; uji dimensi balok ℝ³; penulisan ulang ((a, b), c) ↔ (a, (b, c)). Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Total daun pohon wajib persis |A|·|B|·|C|; setiap tripel berbeda minimal pada satu posisi koordinat. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengerjaan: (1) gambar akar A, perluas ke B, lalu C; (2) baca setiap lintasan ke bawah; (3) untuk soal balok, verifikasi tiga pertidaksamaan batas secara terpisah. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [0, 2] × [1, 3] × [0, 4] membentuk balok dengan rusuk 2, 2, dan 4 sehingga bervolume 2 × 2 × 4 = 16; titik (1, 2, 3) termasuk di dalamnya sedangkan (3, 2, 3) tidak. Latihan inti: (1) daftar lengkap {P, Q} × {1, 2} × {+, −}; (2) hitung volume [−2, 3] × [1, 4] × [0, 5] dan sebutkan 4 titik sudutnya; (3) jelaskan mengapa ({a} × {b}) × {c} ≠ {a} × ({b} × {c}). Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Fokus tetap pada tripel berhingga kecil dan balok dasar tanpa perhitungan vektor 3D. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 3 secara menyeluruh. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menghapus satu pasang kurung secara diam-diam sehingga menganggap ((a, b), c) identik dengan (a, (b, c)). Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>D. Latihan pembuktian sifat distributif dan himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Paket soal bukti formal dua arah inklusi untuk hukum-hukum perkalian Kartesian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bukti lengkap dan rapi untuk identitas distributif kiri/kanan, monotonisitas, dan pembatalan dengan syarat tak-kosong. [S3]</p>
  <h4>Poin bahasan</h4><p>Format bukti "Ambil sebarang (x, y) ∈ …"; pemanfaatan ekuivalensi logika; uji apakah asumsi A ≠ ∅ dipakai dengan jujur. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci sah bukti: setiap baris perubahan memakai tepat satu definisi (×, ∪, ∩, \) atau hukum logika proposisi. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menulis bukti: (1) tulis tujuan "akan dibuktikan L = R"; (2) kerjakan arah L ⊆ R; (3) kerjakan arah R ⊆ L (atau rantai ⇔ bila seluruh langkah reversibel); (4) tutup dengan kesimpulan tegas. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {1}, B = {2}, C = {3}, ruas kiri A × (B ∩ C) = {1} × ∅ = ∅ dan ruas kanan (A × B) ∩ (A × C) = {(1,2)} ∩ {(1,3)} = ∅; pada bukti formal, (x,y) ∈ A × (B ∩ C) ⇔ x ∈ A ∧ (y ∈ B ∧ y ∈ C) ⇔ (x,y) ∈ (A × B) ∩ (A × C). Latihan inti: buktikan (1) (A \ B) × C = (A × C) \ (B × C); (2) A × (B ∩ C) = (A × B) ∩ (A × C); (3) jika A ≠ ∅ dan A × B ⊆ A × C, maka B ⊆ C. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Pembuktian induksi matematika dan kontradiksi abstrak umum merupakan materi Buku 16–19. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menguji kemampuan bukti formal Bab 4 secara terukur. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menulis bukti hanya untuk satu arah (L ⊆ R) lalu langsung menyimpulkan L = R tanpa membuktikan R ⊆ L. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>E. Latihan deteksi klaim salah dan konstruksi contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Melatih insting skeptis dengan menguji klaim-klaim Kartesian yang tampak meyakinkan namun keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun contoh penyangkal minimal (sekecil mungkin) untuk menyanggah pernyataan palsu tentang ×, ∪, ∩, dan komplemen. [S1]</p>
  <h4>Poin bahasan</h4><p>Strategi uji himpunan 1-elemen dan ∅; menuliskan verifikasi lengkap ruas kiri vs ruas kanan untuk menyangkal klaim; memperbaiki klaim palsu menjadi versi bersyarat yang benar. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menyangkal "∀A,B,C pernyataan P(A,B,C)", cukup satu contoh konkret (A₀, B₀, C₀) di mana P bernilai salah. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) uji A = ∅ atau B = ∅ terlebih dahulu; (2) bila masih benar, coba A = {1}, B = {2}, C = {3}; (3) hitung ruas kiri dan kanan secara eksplisit; (4) tunjukkan satu elemen pembeda. Sumber: [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penyangkal: klaim "A × B ⊆ B × A" disangkal oleh A = {1} dan B = {2}, sebab (1, 2) ∈ A × B tetapi (1, 2) ∉ B × A = {(2, 1)}. Latihan inti: sangkal dengan contoh minimal (1) (A ∪ B) × (C ∪ D) = (A × C) ∪ (B × D); (2) jika A × B = A × C maka B = C; (3) (A × B)ᶜ = Aᶜ × Bᶜ pada semesta U = {1, 2}. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyangkalan klaim perkalian Kartesian; penyangkalan identitas himpunan biasa sudah di Buku 23. Sumber: [S1]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum beralih ke paket latihan himpunan kuasa Bab 15. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Memberikan argumen narasi panjang alih-alih satu contoh konkret yang langsung menunjukkan ruas kiri ≠ ruas kanan. Sumber: [S1]</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan himpunan kuasa</h2></summary>
<p><strong>Catatan:</strong> Bab latihan khusus untuk memahirkan pembaca menulis 𝒫(A), menghitung subhimpunan bersyarat, membuktikan sifat inklusi kuasa, serta membedakan 𝒫(A × B) dari 𝒫(A) × 𝒫(B).</p>
  <details>
  <summary><h3>A. Latihan menulis 𝒫(A) untuk himpunan biasa dan bersarang</h3></summary>
  <p><strong>Catatan:</strong> Melatih akurasi tanda kurung ganda saat mendaftar anggota himpunan kuasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis seluruh anggota 𝒫(A) secara benar tanpa tertukar tanda ∈ dan ⊆, termasuk ketika elemen A berupa himpunan lain atau ∅. [S3]</p>
  <h4>Poin bahasan</h4><p>Daftar lengkap |A| ≤ 4; iterasi 𝒫(𝒫(∅)) dan 𝒫(𝒫({a})); identifikasi pernyataan benar/salah melibatkan ∈ dan ⊆ pada 𝒫(A). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Cek keabsahan: jumlah anggota daftar wajib tepat 2^{|A|}, dengan ∅ di posisi awal dan A sendiri di posisi akhir. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: (1) pastikan |A| dengan tepat; (2) tulis baris ukuran 0 (∅), ukuran 1, …, ukuran |A|; (3) bungkus semua dengan sepasang kurung kurawal luar; (4) verifikasi setiap entri benar-benar subhimpunan dari A. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 𝒫({∅}) = {∅, {∅}} beranggota 2¹ = 2, dan pernyataan ∅ ∈ 𝒫({∅}) maupun {∅} ∈ 𝒫({∅}) keduanya benar. Latihan inti: (1) tuliskan 𝒫({∅, 1}); (2) tentukan apakah {∅} ∈ 𝒫({∅, 1}) dan {∅} ⊆ 𝒫({∅, 1}); (3) tuliskan seluruh 8 anggota 𝒫({x, {y}, z}). Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta penulisan eksplisit 𝒫(A) untuk |A| ≥ 5 agar tetap efisien dan fokus pada ketepatan konsep. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menguji kembali seluruh materi Bab 5.A–C. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1 ∈ 𝒫({1, 2}) benar padahal anggota himpunan kuasa berupa {1}, bukan bilangan 1. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung subhimpunan bersyarat dan ukuran k</h3></summary>
  <p><strong>Catatan:</strong> Latihan terarah menghitung banyak subhimpunan dengan syarat eksklusi, inklusi, maupun ukuran tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak subhimpunan tak kosong, sejati, harus memuat elemen tertentu, atau tidak memuat elemen tertentu secara tepat. [S4]</p>
  <h4>Poin bahasan</h4><p>Subhimpunan sejati (2ⁿ − 1); subhimpunan wajib memuat x (2^{n−1}); subhimpunan tanpa y (2^{n−1}); subhimpunan berukuran tepat k (C(n, k)). Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Bila dari n elemen ada r elemen wajib-ikut dan s elemen wajib-dikeluarkan (saling lepas), sisa elemen bebas berjumlah n − r − s sehingga banyak subhimpunan = 2^{n−r−s}. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) pisahkan elemen A ke kelompok wajib-ikut, wajib-tolak, dan bebas; (2) hitung m = banyak elemen bebas; (3) hitung 2ᵐ; (4) bila masih ada syarat "tak kosong" atau "sejati", periksa apakah ∅ atau A masih ikut dalam 2ᵐ pilihan lalu kurangkan bila perlu. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari {1, 2, 3, 4}, banyak subhimpunan yang wajib memuat 1 dan tidak memuat 4 adalah 2^{4−2} = 4, yakni {1}, {1,2}, {1,3}, dan {1,2,3}. Latihan inti: dari A = {1, 2, 3, 4, 5, 6, 7}, hitung banyak subhimpunan yang: (a) memuat 1 dan 2 tetapi tidak memuat 7; (b) berukuran minimal 2; (c) memiliki tepat 3 elemen genap atau ganjil. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Soal lanjutan kombinatorika berulang/stars-and-bars berada di Matematika Diskrit, bukan di sini. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Memperkuat penguasaan praktis Bab 6.A–D. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan 1 untuk syarat "tak kosong" meskipun sudah ada syarat "wajib memuat elemen 1" (padahal himpunan yang memuat 1 mustahil kosong!). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Latihan pembuktian sifat aljabar dan monotonisitas 𝒫(·)</h3></summary>
  <p><strong>Catatan:</strong> Latihan bukti dua arah terkait interaksi himpunan kuasa dengan ⊆, ∩, dan ∪.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan implikasi inklusi 𝒫(A) ⊆ 𝒫(B) ⇒ A ⊆ B serta menyangkal klaim keliru mengenai 𝒫(A ∪ B) dan 𝒫(A \ B). [S3]</p>
  <h4>Poin bahasan</h4><p>Bukti dua arah A = B ⇔ 𝒫(A) = 𝒫(B); bukti 𝒫(A ∩ B) = 𝒫(A) ∩ 𝒫(B); penyangkalan 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B) dan pencarian syarat kapan kesamaan itu berlaku! Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Fakta menarik untuk diuji: 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B) ⇔ (A ⊆ B atau B ⊆ A). Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi bukti: (1) untuk membuktikan X ⊆ Y pada level kuasa, ambil S ∈ 𝒫(X) lalu tunjukkan S ⊆ Y; (2) untuk menurunkan kesimpulan A ⊆ B dari 𝒫(A) ⊆ 𝒫(B), gunakan fakta kunci A ∈ 𝒫(A). Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji: untuk A = {1} dan B = {1, 2}, berlaku A ⊆ B dan 𝒫(A) = {∅, {1}} ⊆ {∅, {1}, {2}, {1,2}} = 𝒫(B); untuk menyangkal 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B), ambil A = {1}, B = {2} sehingga {1,2} ∈ 𝒫(A ∪ B) \ (𝒫(A) ∪ 𝒫(B)). Latihan inti: (1) buktikan jika 𝒫(A) = 𝒫(B), maka A = B; (2) buktikan 𝒫(A) ∪ 𝒫(B) ⊆ 𝒫(A ∪ B); (3) buktikan 𝒫(A ∪ B) = 𝒫(A) ∪ 𝒫(B) hanya terjadi jika salah satu himpunan merupakan bagian dari yang lain. Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Teori kategori funcktor kuasa P : Set → Set melampaui cakupan buku ini. Sumber: [S2]</p>
  <h4>Keterkaitan</h4><p>Menguji ketajaman bukti formal Bab 5.D. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menulis S ∈ A saat seharusnya S ⊆ A, karena mengacaukan elemen S dari 𝒫(A) dengan elemen x dari A. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>D. Latihan membandingkan 𝒫(A × B), 𝒫(A) × 𝒫(B), dan 𝒫(𝒫(A))</h3></summary>
  <p><strong>Catatan:</strong> Latihan disambiguasi tipe objek dan perhitungan ukuran menara kuasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran serta menuliskan contoh anggota autentik dari 𝒫(A × B), 𝒫(A) × 𝒫(B), dan 𝒫(𝒫(A)) tanpa salah tingkat tipe. [S1]</p>
  <h4>Poin bahasan</h4><p>Evaluasi 2^{mn}, 2^{m+n}, dan 2^{2ⁿ}; penentuan nilai m, n yang membuat dua konstruksi berukuran sama; inspeksi visual kurung elemen. Sumber: [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika |A| = m, maka |𝒫(𝒫(A))| = 2^{2ᵐ} (perhatikan sifat kanan-ke-kiri pangkat!). Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung ukuran himpunan paling dalam lebih dulu; (2) naik satu lapis per operator 𝒫 atau ×; (3) tulis minimal 1 anggota contoh sambil mengecek kedalaman kurung kurawal dan kurung lengkungnya. Sumber: [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |A| = 2 dan |B| = 1, maka |𝒫(A × B)| = 2^{2·1} = 4, |𝒫(A) × 𝒫(B)| = 2^{2+1} = 8, sedangkan |𝒫(𝒫(A))| = 2^{2²} = 2⁴ = 16. Latihan inti: untuk A = {0, 1} dan B = {a}, hitung ukuran |𝒫(A×B)|, |𝒫(A)×𝒫(B)|, |𝒫(𝒫(A))|, dan |𝒫(𝒫(B))|, lalu beri dua anggota sah dari masing-masing himpunan. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hierarki kumulatif V_α dalam aksioma keteraturan ZF (cakupan S2). Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan gabungan Bab 5.E dan Bab 10.E. Sumber: [S1]</p>
  <h4>Kesalahan umum</h4><p>Menghitung |𝒫(𝒫(A))| sebagai (2ᵐ)² = 2^{2m} alih-alih 2^{2ᵐ} (untuk m = 3: salah 64, benar 256!). Sumber: [S1]</p>
  </details>
  <details>
  <summary><h3>E. Latihan soal terapan kombinasi pilihan dan fitur biner</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan himpunan kuasa dan eksponensial 2ⁿ pada konteks nyata seperti paket layanan dan kode bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan daftar opsi independen ke ruang himpunan kuasa, menghitung jumlah variasi yang mungkin, dan menentukan jumlah minimum item agar variasi melampaui target tertentu. [S4]</p>
  <h4>Poin bahasan</h4><p>Pemodelan tombol toggle on/off sebagai string biner {0,1}ⁿ; pencarian n minimum via log₂(T) agar 2ⁿ ≥ T; pemfilteran paket minimal 1 fitur. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Agar 2ⁿ ≥ T, diperlukan n ≥ ⌈log₂ T⌉. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan apakah setiap item bersifat opsional (ya/tidak) dan saling bebas; (2) identifikasi target jumlah konfigurasi T; (3) cari pangkat dua terkecil ≥ T; (4) periksa apakah konfigurasi kosong ∅ diizinkan. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: agar minimal tersedia 50 variasi konfigurasi biner (termasuk kondisi semua mati), dibutuhkan n = ⌈log₂ 50⌉ = 6 fitur karena 2⁵ = 32 < 50 ≤ 64 = 2⁶. Latihan inti: (1) sebuah kamera memiliki 5 pengaturan filter yang bisa dinyalakan/dimatikan bebas — hitung total kombinasi; (2) berapa banyak lampu LED minimum yang diperlukan untuk menampilkan minimal 100 pola nyala-mati berbeda (termasuk semua mati)? Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Optimasi kompresi kode Huffman dan kode koreksi galat berada di Teori Informasi/Ilmu Komputer. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi pemanasan langsung bagi soal cerita Bab 17–18. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah (floor) nilai log₂ T sehingga jumlah kombinasi jatuh di bawah target T yang diminta! Sumber: [S4]</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan kardinalitas</h2></summary>
<p><strong>Catatan:</strong> Bab latihan komprehensif yang menguji penghitungan kardinalitas himpunan berhingga, himpunan bersarang, inklusi-eksklusi dua dan tiga himpunan, diagram Venn berpeubah, keterbagian, hingga bijeksi dasar tak hingga.</p>
  <details>
  <summary><h3>A. Latihan kardinalitas daftar, deduplikasi, dan himpunan bersarang</h3></summary>
  <p><strong>Catatan:</strong> Paket soal pemanasan untuk menguji ketajaman membaca elemen unik dan tanda kurung bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kardinalitas eksak dari himpunan berelemen ganda, deskripsi pembentuk himpunan, dan himpunan berisi subhimpunan maupun ∅. [S3]</p>
  <h4>Poin bahasan</h4><p>Deduplikasi ekspresi setara (mis. 2/4 dan 0,5); pembacaan kurung tingkat-1; konversi himpunan alfabetis atau kuadrat bulat. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: setiap elemen yang dihitung terbukti unik dan berada tepat pada kedalaman kurung paling luar. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pengerjaan: (1) sederhanakan setiap ekspresi numerik di dalam kurung; (2) beri label unik untuk subhimpunan; (3) buang duplikat; (4) hitung total label akhir. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |{3, 6/2, √9, {3}}| = |{3, {3}}| = 2 karena 3, 6/2, dan √9 merupakan bilangan yang sama, sedangkan {3} adalah himpunan berbeda. Latihan inti: tentukan kardinalitas (1) {2, 4/2, √4, {2}}; (2) {x ∈ ℤ : x² < 10}; (3) {∅, {∅}, {{∅}}, {∅, ∅}}; (4) huruf unik dalam frasa "KARDINALITAS". Sumber: [S3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kompleks bilangan imajiner; fokus domain dasar ℤ, ℚ, ℝ. Sumber: [S3]</p>
  <h4>Keterkaitan</h4><p>Menguji kembali capaian Bab 7.A–C. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menganggap √4 dan 2 sebagai dua elemen terpisah pada himpunan bilangan real. Sumber: [S3]</p>
  </details>
  <details>
  <summary><h3>B. Latihan rentang bilangan bulat dan prinsip sarang merpati</h3></summary>
  <p><strong>Catatan:</strong> Soal hitungan indeks diskrit tanpa off-by-one serta aplikasi sarang merpati elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung cacah integer/kelipatan dalam interval tertutup maupun terbuka dan menyusun argumen keberadaan memakai prinsip sarang merpati. [S4]</p>
  <h4>Poin bahasan</h4><p>Rumus inklusif U − L + 1; kelipatan d di [L, U] = ⌊U/d⌋ − ⌊(L−1)/d⌋; pemetaan objek ke kategori pada sarang merpati. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip sarang merpati: bila M objek dibagi ke N wadah dengan M > N, ada wadah berisi minimal 2 objek (umumnya ⌈M/N⌉). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cek apakah batas ujung masuk; (2) uji rumus pada rentang kecil; (3) untuk sarang merpati, tuliskan jelas apa "objek" dan apa "wadah"-nya. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak kelipatan 5 pada [15, 45] inklusif adalah ⌊45/5⌋ − ⌊14/5⌋ = 9 − 2 = 7 (daftar: 15, 20, 25, 30, 35, 40, 45). Latihan inti: (1) banyak bilangan genap pada (10, 50); (2) banyak kelipatan 8 pada [40, 200]; (3) buktikan di antara 6 bilangan asli berbeda dari {1..10}, minimal ada dua yang berjumlah 11. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Versi Ramsey theory dari sarang merpati berada jauh di luar cakupan buku ini. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menguji capaian Bab 7.D–E dan memperbaiki celah Bab 13.E. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Memilih himpunan wadah terlalu besar sehingga gagal menunjukkan ketidaksetaraan M > N. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Latihan inklusi-eksklusi dua himpunan dan batas maksimum-minimum</h3></summary>
  <p><strong>Catatan:</strong> Latihan soal survei dua kategori, beda simetris, serta penentuan rentang fisibel |A ∩ B|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gabungan, irisan, wilayah eksklusif, komplemen, dan rentang nilai yang mungkin dari data survei dua kategori. [S4]</p>
  <h4>Poin bahasan</h4><p>Penerapan |A ∪ B| = |A| + |B| − |A ∩ B|; pencarian "hanya A", "tepat satu", "tidak keduanya"; batas bawah max(0, |A|+|B|−|U|) dan atas min(|A|, |B|). Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi: 0 ≤ |A ∩ B| ≤ min(|A|, |B|) dan |A| + |B| − |A ∩ B| ≤ |U|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) petakan angka soal ke |U|, |A|, |B|, |A∩B|, atau |A∪B|; (2) hitung nilai yang hilang dengan rumus PIE; (3) gambar sketsa 4 wilayah untuk verifikasi jumlah = |U|. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika |U| = 50, |A| = 30, dan |B| = 28, maka |A ∩ B|_min = max(0, 30 + 28 − 50) = 8 dan |A ∩ B|_maks = min(30, 28) = 28. Latihan inti: dari 90 pengguna aplikasi, 62 memakai fitur dark mode dan 48 memakai notifikasi push. (a) Jika 10 tidak memakai keduanya, berapa yang memakai keduanya? (b) Tanpa info "tidak memakai keduanya", tentukan nilai terkecil dan terbesar bagi irisan! Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi atau peluang bersyarat dua kejadian. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 8.B–D dan Bab 12.A. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap |A ∪ B| = |U| tanpa mengecek apakah ada anggota di luar kedua kategori. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Latihan inklusi-eksklusi tiga himpunan dan diagram Venn berpeubah</h3></summary>
  <p><strong>Catatan:</strong> Paket soal tiga kategori termasuk kasus pusat x belum diketahui serta audit kelayakan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal tiga kategori dengan mengisi 8 wilayah atomik secara lengkap dan menjawab pertanyaan "tepat satu", "tepat dua", maupun "minimal dua". [S5]</p>
  <h4>Poin bahasan</h4><p>Pengisian pusat-ke-tepi; pemecahan peubah x pada irisan pusat; evaluasi klaim data yang mustahil (wilayah negatif). Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>S₁ = ∑|A|, S₂ = ∑|A∩B|, S₃ = |A∩B∩C|; Tepat 2 = S₂ − 3S₃; Minimal 2 = S₂ − 2S₃; Tepat 1 = S₁ − 2S₂ + 3S₃. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) buat diagram Venn 3 lingkaran atau tabel 8 wilayah; (2) isi S₃ (atau x); (3) hitung tiga kelopak lalu tiga pinggir; (4) cek jumlah total = |U| dan seluruh sel ≥ 0. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada |U| = 40 dengan |A ∪ B ∪ C| = 35, S₁ = 60, dan S₂ = 32, diperoleh S₃ = |A ∩ B ∩ C| = 35 − 60 + 32 = 7; bila |A ∩ B| = 10, kelopak hanya A∩B bernilai 10 − 7 = 3 ≥ 0 (layak). Latihan inti: survei 150 mahasiswa tentang bahasa pemrograman menunjukkan P=80, J=70, C=60, P∩J=30, P∩C=25, J∩C=20, dan 15 tidak memakai ketiganya. Tentukan banyak pemakai ketiganya, tepat dua bahasa, dan hanya Python! Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Diagram untuk ≥ 4 kategori diselesaikan murni secara aljabar di cabang Matematika Diskrit. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menguji gabungan Bab 9.A–D dan Bab 12.B–D. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Mengurangi |P∩J| dari |P| tanpa menyadari elemen |P∩J∩C| ikut terkurangi di dalam kelopak sehingga harus ditambahkan kembali. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>E. Latihan keterbagian dua dan tiga pembagi pada rentang [1, N]</h3></summary>
  <p><strong>Catatan:</strong> Latihan penerapan fungsi lantai (floor) dan KPK pada soal pencacahan bilangan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak kelipatan gabungan dan bilangan yang bebas dari dua atau tiga faktor pembagi dalam rentang [1, N] maupun [L, U]. [S4]</p>
  <h4>Poin bahasan</h4><p>KPK pasangan dan KPK bertiga; kasus pembagi tidak saling prima; penyesuaian batas bawah [L, U] memakai ⌊(L−1)/d⌋. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak bilangan di [1, N] yang tidak habis dibagi p, q, maupun r adalah N − |M_p ∪ M_q ∪ M_r|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) faktorkan prima pembagi; (2) cari seluruh KPK yang dibutuhkan; (3) terapkan rumus PIE bertanda (+, −, +); (4) kurangkan dari panjang rentang bila ditanya komplemen. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [1, 60], banyak bilangan yang habis dibagi 4 atau 6 (KPK(4, 6) = 12) adalah ⌊60/4⌋ + ⌊60/6⌋ − ⌊60/12⌋ = 15 + 10 − 5 = 20. Latihan inti: (1) hitung banyak bilangan bulat 1..500 yang habis dibagi 3, 5, atau 7; (2) hitung banyak bilangan bulat 100..400 inklusif yang habis dibagi 4 atau 6 tetapi bukan keduanya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Fungsi totien Euler untuk n umum tidak diujikan di sini. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 8.E, Bab 9.E, dan Bab 13.E. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil kali langsung pembagi saat FPB(p, q) > 1 (mis. memakai 24 untuk 4 dan 6 alih-alih 12). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>F. Latihan pengantar bijeksi himpunan tak hingga dan diagonal Cantor</h3></summary>
  <p><strong>Catatan:</strong> Latihan membangun fungsi satu-ke-satu dan pada antara himpunan tak hingga terhitung serta mempraktikkan konstruksi diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang bijeksi eksplisit untuk menunjukkan kesetaraan ukuran dengan ℕ dan melakukan satu putaran konstruksi diagonal Cantor. [S3]</p>
  <h4>Poin bahasan</h4><p>Bijeksi ℕ → bilangan ganjil positif; bijeksi (0, 1) → (a, b) via pemetaan linier; konstruksi angka baru d yang berbeda dari daftar 5 bilangan desimal pertama. Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan linier f(x) = a + (b − a)x adalah bijeksi dari (0, 1) ke (a, b), sehingga |(a, b)| = |(0, 1)| = c. Sumber: [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) untuk membuktikan |A| = |B|, rumuskan f(x) eksplisit lalu cek injektif dan surjektif; (2) untuk latihan diagonal, baca digit ke-k dari baris ke-k lalu pilih digit aman (4 atau 5) agar unik. Sumber: [S8]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan linier f(x) = 3x + 1 bersifat bijektif dari (0, 1) ke (1, 4) (dengan invers f⁻¹(y) = (y − 1)/3), membuktikan |(0, 1)| = |(1, 4)| = c. Latihan inti: (1) bangun bijeksi eksplisit antara ℕ dan {5, 10, 15, …}; (2) tunjukkan |(0, 1)| = |(2, 10)|; (3) diberi 4 bilangan r₁=0,1234…, r₂=0,5432…, r₃=0,8765…, r₄=0,4444…, tentukan 4 digit pertama bilangan diagonal d dengan aturan 4/5. Sumber: [S8]</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema Schröder–Bernstein berada di jenjang lanjut / Analisis Real. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sekaligus menguji materi puncak Bab 11. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menyusun rumus f(n) yang hanya injektif (tidak surjektif) lalu langsung mengklaim telah membuktikan kesetaraan kardinalitas. Sumber: [S3]</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita pilihan menu</h2></summary>
<p><strong>Catatan:</strong> Bab studi terapan pertama memodelkan pilihan menu makanan, paket minuman, topping opsional, dan kendala larangan kombinasi secara utuh menggunakan perkalian Kartesian, himpunan kuasa, dan inklusi-eksklusi.</p>
  <details>
  <summary><h3>A. Pemodelan menu dasar paket makan sebagai A × B × C</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan daftar kategori makanan restoran menjadi produk tiga himpunan yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan ruang seluruh paket makan standar sebagai produk Kartesian dan memverifikasi kelengkapan jumlah paket. [S4]</p>
  <h4>Poin bahasan</h4><p>Penetapan himpunan makanan utama (A), minuman (B), dan penutup (C); pengabaian duplikat nama menu; penulisan contoh tripel paket. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika |A| = m, |B| = n, |C| = k dan setiap paket wajib berisi 1 item tiap kategori, maka ruang paket lengkap M = A × B × C dengan |M| = m·n·k. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) daftar item unik di setiap kategori; (2) periksa tidak ada kategori kosong; (3) definisikan tripel (makanan, minuman, penutup); (4) hitung total paket dan buat 3 contoh tripel valid. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 makanan utama, 3 minuman, 2 penutup memberi 4×3×2 = 24 paket. Latihan: sebuah warung kopi menyediakan 5 biji kopi, 3 jenis susu, dan 2 ukuran gelas; modelkan sebagai produk Kartesian dan hitung seluruh variasinya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Harga diskon dan analisis laba maksimum berada di bidang Ekonomi/Riset Operasi; fokus murni pada pencacahan kombinasi. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3.B dan Bab 10.B pada konteks akrab sehari-hari. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah satu pilihan ukuran gelas hanya menambah 1 variasi minuman, padahal menggandakan/memperluas seluruh paket yang ada! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Topping opsional sebagai himpunan kuasa 𝒫(T)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kebebasan pelanggan menambah nol, satu, sebagian, atau seluruh topping ke dalam satu pesanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan paket dasar A × B dengan himpunan kuasa 𝒫(T) menjadi produk Kartesian (A × B) × 𝒫(T) dan menghitung total variasi. [S4]</p>
  <h4>Poin bahasan</h4><p>Topping opsional biner (ambil/tidak); kombinasi polos ∅ sebagai pesanan tanpa topping; penggabungan |(A × B) × 𝒫(T)| = |A|·|B|·2^{|T|}. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang pesanan dengan topping opsional: S = A × B × 𝒫(T), dengan |S| = |A|·|B|·2^{|T|}. Jika wajib minimal 1 topping, ganti 2^{|T|} dengan 2^{|T|} − 1. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pisahkan pilihan *wajib tepat satu* (masuk faktor ×) dari pilihan *opsional bebas* (masuk faktor 𝒫); (2) hitung ukuran masing-masing; (3) kalikan seluruh faktor. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 base pizza, 2 ukuran, dan 5 topping opsional menghasilkan 3 × 2 × 2⁵ = 192 variasi pizza (termasuk polos tanpa topping). Latihan: hitung ulang jika setiap pizza wajib memakai minimal 1 topping dan maksimal 4 topping (bukan semua 5 sekaligus). Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembobotan nutrisi atau batas stok bahan dapur. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 6 (himpunan kuasa) dengan Bab 10 (kardinalitas produk). Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan |T| (5) alih-alih |𝒫(T)| = 2⁵ (32) saat pelanggan boleh memilih lebih dari satu topping sekaligus. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Menangani kendala kombinasi terlarang dengan pengurangan subhimpunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa paket valid ketika beberapa pasangan atau tripel menu tidak diperbolehkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurangi ruang paket total M dengan himpunan larangan F ⊆ M serta menerapkan inklusi-eksklusi bila terdapat dua larangan yang bertumpuk. [S4]</p>
  <h4>Poin bahasan</h4><p>Himpunan sah V = M \ F; pemisahan larangan tunggal F₁, F₂; koreksi |F₁ ∪ F₂| = |F₁| + |F₂| − |F₁ ∩ F₂| agar kombinasi yang melanggar keduanya tidak dikurangi dua kali. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>|M \ (F₁ ∪ F₂)| = |M| − |F₁| − |F₂| + |F₁ ∩ F₂|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung total tanpa syarat |M|; (2) hitung |F₁| (banyak paket melanggar aturan 1); (3) hitung |F₂|; (4) cari |F₁ ∩ F₂| (melanggar keduanya sekaligus); (5) terapkan rumus pengurangan. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 24 paket (4 makanan × 3 minuman × 2 penutup), misal 1 makanan tidak boleh dipasangkan dengan 1 minuman (2 paket) dan 1 minuman lain tidak boleh dipasangkan dengan 1 penutup (4 paket), keduanya saling lepas → valid = 24 − 2 − 4 = 18. Latihan: rancang dua larangan yang beririsan pada kasus 30 paket lalu hitung tepat jumlah paket validnya. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Pemrograman kendala (CSP) skala besar berada di Kecerdasan Buatan; di sini diselesaikan eksak dengan teori himpunan. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komplemen Bab 8.D dan prinsip inklusi-eksklusi Bab 8.B ke kasus bisnis nyata. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengurangi |F₁| dan |F₂| secara langsung tanpa menambahkan kembali |F₁ ∩ F₂| sehingga paket terlarang ganda terpotong dua kali. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan dua jalur paket berbeda (saling lepas vs beririsan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total pilihan ketika pelanggan boleh memilih Paket Hemat atau Paket Lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan apakah dua jalur paket menghasilkan menu berbeda seluruhnya atau ada menu tumpang tindih yang harus dikoreksi dengan inklusi-eksklusi. [S5]</p>
  <h4>Poin bahasan</h4><p>Pemodelan M = P₁ ∪ P₂; identifikasi apakah P₁ ∩ P₂ kosong (label paket berbeda vs isi menu sama); penerapan rumus |P₁ ∪ P₂|. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P₁ dan P₂ berisi menu identik yang muncul di keduanya, total menu unik adalah |P₁| + |P₂| − |P₁ ∩ P₂|. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis struktur Kartesian P₁ dan P₂; (2) uji apakah satu tripel menu dapat muncul di P₁ sekaligus P₂; (3) jika tidak → tambah langsung; jika ya → hitung ukuran irisan dan kurangkan. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket A (minuman panas × kue, 4×3=12) dan Paket B (minuman dingin × kue, 3×3=9) saling lepas → 21 pilihan unik. Bila satu jenis kue dan satu minuman masuk kedua daftar, kurangi irisannya. Latihan: buat dua struktur paket dengan irisan tepat 2 menu lalu buktikan totalnya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Penerapan strategi penetapan harga bundling berada di luar cakupan buku matematika ini. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 10.D (gabungan dua produk Kartesian). Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan irisan P₁ ∩ P₂ ketika dua promosi memuat kombinasi menu identik dengan nama paket berbeda. Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>E. Uji batas dan verifikasi enumerasi kecil untuk pilihan menu</h3></summary>
  <p><strong>Catatan:</strong> Melatih kebiasaan mengecek keabsahan rumus soal cerita dengan menyederhanakan ukuran menu ke kasus mini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi masalah menu besar ke versi kecil (|A|=2, |B|=2, |T|=2), mendaftar seluruh kemungkinannya secara manual, lalu menyamakan pola dengan rumus umum. [S5]</p>
  <h4>Poin bahasan</h4><p>Teknik pengecilan masalah (toy model); pembuatan daftar lengkap verifikasi; pencocokan silang hasil enumerasi manual terhadap ekspresi aljabar akhir. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip validasi: jika rumus umum f(|A|, |B|, |T|) tidak cocok dengan hitungan daftar manual pada kasus kecil (2, 2, 2), pasti terdapat galat logika pemodelan. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) kecilkan tiap himpunan menjadi 2 elemen; (2) terapkan seluruh syarat kendala soal yang sama; (3) daftar semua kombinasi valid secara manual; (4) bandingkan jumlahnya dengan rumus umum yang Anda susun. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2 base, 2 saus, 2 topping opsional dengan larangan 1 pasangan (base₁, saus₁): manual memberi 2×2×4 = 16 − 4 = 12 variasi sah; cocok dengan (4 − 1)·2² = 12. Latihan: lakukan uji kasus kecil pada soal menu buatan sendiri dan tulis laporan pencocokannya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Simulasi Monte Carlo atau skrip pemrograman berada di luar prasyarat buku ini. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus menu Bab 17 dengan budaya verifikasi yang siap diterapkan penuh di kajian kasus penutup Bab 18. Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan rumus akhir soal cerita tanpa pernah mengujinya pada contoh kecil beranggota 2 sehingga kesalahan konseptual tak terdeteksi. Sumber: [S5]</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus kombinasi seragam sekolah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh perangkat buku — pasangan/n-tupel Kartesian, himpunan kuasa aksesori, inklusi-eksklusi jadwal, uji kendala, dan catatan pola hitungan — ke dalam satu kajian kasus menyeluruh tentang kombinasi seragam sekolah.</p>
  <details>
  <summary><h3>A. Merumuskan himpunan komponen seragam dan ruang produk penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyusun inventaris terstruktur setiap komponen wajib seragam beserta ukuran himpunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan setelan seragam lengkap sebagai n-tupel pada produk Kartesian A × B × C × D dengan batas definisi yang presisi. [S4]</p>
  <h4>Poin bahasan</h4><p>Himpunan atasan (A), bawahan (B), alas kaki (C), dan ikat pinggang/hijab (D); perbedaan komponen wajib tepat satu vs komponen opsional; penulisan ruang total U_setelan. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A, B, C, D masing-masing wajib dipilih tepat satu tanpa kendala, ruang total U = A × B × C × D dengan |U| = |A|·|B|·|C|·|D|. Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) pisahkan atribut wajib dan opsional; (2) pastikan tiap himpunan bebas duplikat; (3) definisikan format tupel (a, b, c, d); (4) hitung total produk awal sebagai batas atas mutlak. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 atasan (putih, pramuka, batik), 2 bawahan (abu-abu, cokelat), 2 jenis sepatu (hitam, olahraga), 2 kaus kaki (putih, hitam) memberi 3×2×2×2 = 24 setelan mentah. Latihan: susun ruang produk mentah untuk seragam sekolah dengan 4 atasan, 3 bawahan, dan 2 sepatu. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran jahit (S/M/L/XL) kecuali diminta secara eksplisit sebagai faktor tambahan; fokus pada variasi model resmi. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung kerangka Bab 3 dan Bab 10.B sebagai tahap pembuka kajian kasus. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan aksesori opsional ke dalam faktor wajib sehingga setelan "tanpa aksesori" ikut terhitung hilang. Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>B. Menambahkan aksesori opsional dengan himpunan kuasa 𝒫(K)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kebebasan memakai atau tidak memakai aksesori resmi seperti dasi, topi, rompi, dan pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperluas ruang seragam dasar U menjadi U × 𝒫(K) serta menghitung efek penambahan tiap satu aksesori baru. [S4]</p>
  <h4>Poin bahasan</h4><p>Himpunan aksesori opsional K = {dasi, topi, rompi, pin}; pemakaian kosong ∅; pertumbuhan eksponensial 2^{|K|} per setelan dasar; variasi bersyarat (mis. minimal 1 aksesori). Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan K beranggota r aksesori opsional independen, total variasi = |U| · 2ʳ. Bila dibatasi aturan sekolah minimal 1 aksesori, menjadi |U| · (2ʳ − 1). Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) daftarkan seluruh aksesori opsional dalam himpunan K; (2) hitung |𝒫(K)| = 2^{|K|}; (3) periksa apakah ada larangan memakai dua aksesori bersamaan; (4) kalikan dengan jumlah setelan dasar yang sah. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 4 aksesori opsional, setiap setelan dasar memiliki 2⁴ = 16 konfigurasi aksesori; dari 6 setelan dasar sah diperoleh 6 × 16 = 96 tampilan. Latihan: bila topi tidak pernah dipakai bersama rompi, hitung sisa elemen sah pada 𝒫(K) lalu kalikan dengan 6 setelan dasar. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kode etik warna/lambang berada di ranah regulasi sekolah; di sini dimodelkan sebagai kendala himpunan eksplisit. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 17.B ke dalam kajian kasus utama. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan 4 (jumlah aksesori) alih-alih 2⁴ = 16 (jumlah subhimpunan aksesori). Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>C. Menerapkan aturan hari dan pasangan terlarang sekolah</h3></summary>
  <p><strong>Catatan:</strong> Menyaring ruang kombinasi mentah menggunakan syarat jadwal resmi (mis. pramuka hanya Jumat, sepatu olahraga khusus hari PJOK).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi kombinasi sah per hari sekolah (Senin–Sabtu) lalu menggabungkannya dengan inklusi-eksklusi agar setelan yang sah di banyak hari tidak dihitung ganda. [S4]</p>
  <h4>Poin bahasan</h4><p>Aturan pairing resmi (putih–abu-abu, pramuka–cokelat); himpunan sah per hari S_Sen, …, S_Sab; pemisahan irisan hari yang memakai seragam identik. Sumber: [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Total setelan *berbeda* yang sah dalam seminggu adalah |⋃_{hari} S_{hari}|, bukan ∑_{hari} |S_{hari}| bila dua hari memakai setelan yang sama! Sumber: [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tuliskan aturan resmi tiap hari dalam notasi himpunan; (2) buang pasangan terlarang (mis. pramuka + abu-abu); (3) hitung |S_i| tiap hari; (4) gabungkan hari berjadwal sama dengan PIE untuk mendapat setelan unik. Sumber: [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Senin–Selasa wajib (putih, abu-abu, sepatu hitam, kaus kaki putih) = 1 setelan dasar; Rabu batik + abu-abu = 1; Kamis batik + hitam = 1; Jumat pramuka + cokelat = 1 → total hanya 4 setelan dasar unik (bukan 24!). Latihan: perluas kasus dengan 2 warna kaus kaki dan hitung total variasi unik Senin–Jumat. Sumber: [S4]</p>
  <h4>Batas Cakupan</h4><p>Penyusunan jadwal pelajaran guru dan ruangan berada di bidang manajemen sekolah. Sumber: [S4]</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8–9 dan Bab 17.C dalam konteks aturan beririsan. Sumber: [S4]</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan banyak variasi Senin + Selasa secara langsung padahal setelan keduanya identik sehingga terjadi hitung ganda! Sumber: [S4]</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tabel verifikasi dan menyimpulkan hasil kajian</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh temuan hitungan kajian kasus dalam tabel audit lengkap yang dapat diperiksa pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan perbandingan kuantitatif antara ruang mentah, ruang pasca-aturan hari, dan ruang pasca-aksesori lengkap beserta alasan pengurangannya. [S5]</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan 3 tahap (mentah → aturan wajib → aksesori opsional); kolom rumus, angka, dan persentase penyusutan ruang; verifikasi silang daftar manual kasus mini. Sumber: [S5]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penyusutan aturan = |V_sah| / |U_mentah| × 100%; verifikasi akhir wajib memenuhi 0 ≤ |V_sah| ≤ |U_mentah|. Sumber: [S5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penulisan kesimpulan: (1) susun tabel 4 kolom (Tahap, Ekspresi Himpunan, Rumus, Nilai Eksak); (2) cocokkan setiap selisih dengan jumlah larangan; (3) tulis satu paragraf simpulan yang menyebutkan asumsi eksplisit dan batas aturan. Sumber: [S5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tabel ringkas: Mentah (3×2×2×2 = 24) → Aturan pasangan wajib (4) → Tambah 3 aksesori opsional valid (4 × 2³ = 32); penyusutan tahap pertama = 4/24 ≈ 16,7%. Latihan: lengkapi tabel audit penuh dengan tambahan syarat minimal 1 aksesori dan bandingkan hasilnya. Sumber: [S5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat laporan keuangan pengadaan seragam; fokus pada akurasi perhitungan kombinatorial himpunan. Sumber: [S5]</p>
  <h4>Keterkaitan</h4><p>Menjadi klimaks sintesis dari seluruh alur buku (Bab 1 sampai Bab 18.C). Sumber: [S5]</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan satu angka akhir tanpa mencantumkan asumsi mana yang diikutsertakan (mis. apakah kaus kaki berbeda warna dihitung berbeda). Sumber: [S5]</p>
  </details>
  <details>
  <summary><h3>E. Mencatat pola hitungan dan jembatan ke materi berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan pola umum pemecahan masalah pencacahan berbasis himpunan dan memetakan transisi ke buku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa pribadi (cheat sheet) yang membedakan kapan memakai ×, 𝒫(·), PIE, maupun argumen bijeksi, serta memahami posisi Buku 24 dalam rangkaian Teori Himpunan. [S3]</p>
  <h4>Poin bahasan</h4><p>Rangkuman 4 kerangka hitung inti buku ini; kriteria pemilihan alat untuk soal baru; transisi menuju Partisi Himpunan (Buku 25), Relasi (Buku 28), dan Fungsi (Buku 29–30). Sumber: [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan peta rumus: |A × B| = |A|·|B|; |𝒫(A)| = 2^{|A|}; |A ∪ B| = |A| + |B| − |A ∩ B|; |ℕ| = |ℤ| = |ℚ| = ℵ₀ < |ℝ| = c; |A| < |𝒫(A)|. Sumber: [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa 4 langkah menghadapi soal baru: (1) identifikasi tipe objek (pasangan/tupel, subhimpunan, atau gabungan kategori); (2) cek berhingga vs tak hingga; (3) periksa kemungkinan duplikasi/irisan dan syarat batas; (4) verifikasi pada kasus kecil sebelum menggeneralisasi. Sumber: [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh refleksi: soal "berapa relasi dari A ke B?" langsung teridentifikasi sebagai |𝒫(A × B)| = 2^{|A|·|B|} — jembatan alami ke Buku 28. Latihan: pilih satu masalah dari lingkungan sekitar Anda (jadwal piket, katalog perpustakaan, atau konfigurasi komputer) lalu buat cetak biru pemodelan himpunannya dalam 1 halaman. Sumber: [S1]</p>
  <h4>Batas Cakupan</h4><p>Materi lanjutan seperti kelas ekuivalensi (Buku 28), fungsi injektif/surjektif/bijektif formal (Buku 29–30), dan kardinalitas transfinit S2 tidak dimulai di sini. Sumber: [S6]</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 24 secara utuh dan mengarahkan pembaca langsung ke Buku 25 (Partisi Himpunan) dalam rumpun 04. Teori Himpunan. Sumber: [S3]</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan rumus tanpa memahami syarat berlakunya sehingga keliru memilih antara 2ⁿ, mⁿ, dan m·n saat konteks soal berubah. Sumber: [S3]</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Terverifikasi</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini terverifikasi dan digunakan secara langsung pada Brief subbab terkait melalui kode sitasi [S1]–[S8].</p>
<ul>
  <li><strong>[S1]</strong> Halmos, P. R. (1974). <em>Naive Set Theory</em>. Undergraduate Texts in Mathematics. New York: Springer-Verlag. ISBN 978-0-387-90092-6; doi:10.1007/978-1-4757-1645-0. (Edisi asli: D. Van Nostrand, 1960).</li>
  <li><strong>[S2]</strong> Enderton, H. B. (1977). <em>Elements of Set Theory</em>. New York: Academic Press. ISBN 0-12-238440-7.</li>
  <li><strong>[S3]</strong> Hammack, R. (2018). <em>Book of Proof</em> (3rd ed., ed. 3.4). Virginia Commonwealth University. ISBN 978-0-9894721-1-1. <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">https://richardhammack.github.io/BookOfProof/Main.pdf</a></li>
  <li><strong>[S4]</strong> Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li><strong>[S5]</strong> Epp, S. S. (2019). <em>Discrete Mathematics with Applications</em> (5th ed.). Boston: Cengage Learning. ISBN 978-1-337-69419-3.</li>
  <li><strong>[S6]</strong> Hrbacek, K., &amp; Jech, T. (1999). <em>Introduction to Set Theory</em> (3rd ed., revised and expanded). New York: Marcel Dekker / Routledge. ISBN 978-1-315-27409-6.</li>
  <li><strong>[S7]</strong> Kuratowski, K. (1921). Sur la notion de l'ordre dans la Théorie des Ensembles. <em>Fundamenta Mathematicae</em>, 2(1), 161–171. <a href="https://eudml.org/doc/212966">https://eudml.org/doc/212966</a></li>
  <li><strong>[S8]</strong> Cantor, G. (1891). Über eine elementare Frage der Mannigfaltigkeitslehre. <em>Jahresbericht der Deutschen Mathematiker-Vereinigung</em>, 1, 75–78.</li>
</ul>
</details>
