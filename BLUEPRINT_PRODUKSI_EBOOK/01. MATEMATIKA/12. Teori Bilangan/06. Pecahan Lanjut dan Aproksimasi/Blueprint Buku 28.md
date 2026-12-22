<h1>Persamaan Pell dan Penyelesaian melalui Pecahan Lanjut</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> persamaan Pell, solusi fundamental, serta penyelesaiannya melalui pecahan lanjut periodik; persamaan norma kuadratik lanjutannya menjadi milik Buku 31, teori pecahan lanjut dasarnya menjadi milik Buku 24-27, aproksimasi Diophantine setaranya menjadi milik Buku 26.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan Pell</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan Diophantine kuadratik x² − D·y² = 1 dengan D bilangan bulat positif bukan kuadrat sempurna.</p>

  <details>
  <summary><h3>A. Selisih kuadrat sama dengan satu</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Selisih kuadrat sama dengan satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan bentuk baku persamaan Pell x² − D·y² = 1 pada himpunan bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Merumuskan bentuk baku persamaan Pell x² − D·y² = 1 pada himpunan bilangan bulat; Periksa apakah D positif dan bukan kuadrat sempurna sebelum mencari solusi tak trivial; waspadai: Mengira persamaan x² + D·y² = 1 (tanda tambah) adalah persamaan Pell klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Pell berbentuk x² − D·y² = 1 dengan D ∈ ℤ⁺ bukan kuadrat sempurna dan variabel x, y ∈ ℤ (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah D positif dan bukan kuadrat sempurna sebelum mencari solusi tak trivial.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 2, persamaan x² − 2y² = 1 dipenuhi oleh (3, 2) karena 3² − 2·2² = 9 − 8 = 1. Untuk D = 3, dipenuhi oleh (2, 1) karena 4 − 3 = 1. Latihan: Verifikasi apakah (5, 2) memenuhi x² − 6y² = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada D ∈ ℤ⁺ bukan kuadrat; norma kuadratik lanjut menjadi milik Buku 31.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan karakter periode pecahan lanjut dari Buku 27 Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan x² + D·y² = 1 (tanda tambah) adalah persamaan Pell klasik.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus persamaan Pell kecil D = 2, 3, 5</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus persamaan Pell kecil D = 2, 3, 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langsung dengan substitusi bahwa ketiga koefisien kecil ini memiliki solusi bulat positif.</p>
  <h4>Poin bahasan</h4><p>Menghitung langsung dengan substitusi bahwa ketiga koefisien kecil ini memiliki solusi bulat positif; Coba nilai y = 1, 2, 3, … lalu cek apakah 1 + D·y² berupa kuadrat sempurna; waspadai: Berhenti di y = 2 pada D = 5 lalu mengira tidak ada solusi bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi positif terkecil (x₁, y₁) disebut solusi fundamental persamaan Pell (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Coba nilai y = 1, 2, 3, … lalu cek apakah 1 + D·y² berupa kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>D=2: (3, 2); D=3: (2, 1); D=5: (9, 4) sebab 9² − 5·4² = 81 − 80 = 1. Latihan: Gunakan metode coba y kecil untuk menemukan solusi fundamental D = 8.</p>
  <h4>Batas Cakupan</h4><p>Metode coba langsung hanya praktis untuk y₁ sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Mendorong kebutuhan metode pecahan lanjut di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di y = 2 pada D = 5 lalu mengira tidak ada solusi bulat.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan substitusi langsung</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil dengan substitusi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi pasangan (x, y) melalui dua syarat: persamaan tepat sama dengan 1 dan x, y ∈ ℤ.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi pasangan (x, y) melalui dua syarat: persamaan tepat sama dengan 1 dan x, y ∈ ℤ; Hitung x² dan D·y² secara terpisah lalu kurangkan; waspadai: Salah menghitung D·y² sebagai (D·y)².</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim solusi (x, y) wajib lulus hitung balik x² − D·y² = 1 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x² dan D·y² secara terpisah lalu kurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk klaim (8, 3) pada D = 7: x² = 64, 7·y² = 7·9 = 63, selisih 64 − 63 = 1 (sah!). Latihan: Cek apakah (10, 3) memenuhi x² − 11y² = 1.</p>
  <h4>Batas Cakupan</h4><p>Standar cek wajib untuk setiap solusi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada seluruh latihan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung D·y² sebagai (D·y)².</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat simetri tanda (±x, ±y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan sifat simetri tanda (±x, ±y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa jika (x, y) solusi, maka (−x, y), (x, −y), dan (−x, −y) juga solusi.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa jika (x, y) solusi, maka (−x, y), (x, −y), dan (−x, −y) juga solusi; Fokuslah mencari solusi di kuadran pertama (x lebih dari 0, y lebih dari 0); tanda lain ikut otomatis; waspadai: Menulis (−3, 2) sebagai solusi &#x27;baru&#x27; yang independen dari (3, 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena variabel hanya muncul dalam bentuk kuadrat x² dan y², pergantian tanda tidak mengubah nilai x² − D·y² (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuslah mencari solusi di kuadran pertama (x lebih dari 0, y lebih dari 0); tanda lain ikut otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari solusi (3, 2) pada D = 2, diperoleh empat pasangan {(3, 2), (−3, 2), (3, −2), (−3, −2)}. Latihan: Tulis keempat solusi bertanda dari (2, 1) pada D = 3.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pengelompokan tanda.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan definisi solusi fundamental di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis (−3, 2) sebagai solusi &#x27;baru&#x27; yang independen dari (3, 2).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan Pell dari kendala selisih kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan menyusun persamaan Pell dari kendala selisih kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kalimat masalah &#x27;kuadrat x melebihi D kali kuadrat y sebesar 1&#x27; menjadi bentuk baku.</p>
  <h4>Poin bahasan</h4><p>Mengubah kalimat masalah &#x27;kuadrat x melebihi D kali kuadrat y sebesar 1&#x27; menjadi bentuk baku; Identifikasi nilai D dan pastikan bentuknya x² − D·y² = 1; waspadai: Menulis tanda tambah x² + 10y² = 1 saat memindahkan suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku selalu menempatkan suku D·y² di ruas kiri dengan tanda kurang dan konstanta +1 di kanan (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi nilai D dan pastikan bentuknya x² − D·y² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Masalah &#x27;x² = 10y² + 1&#x27; disusun ulang menjadi x² − 10y² = 1 (D = 10) dengan solusi fundamental (19, 6) sebab 361 − 360 = 1. Latihan: Susun ke bentuk baku x² − 15y² = 1 dan uji pasangan (4, 1).</p>
  <h4>Batas Cakupan</h4><p>Latihan awal pemodelan persamaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal soal cerita panjang Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda tambah x² + 10y² = 1 saat memindahkan suku.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa solusi dasar vs syarat D bukan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa solusi dasar vs syarat D bukan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan mengapa bila D = m² (kuadrat sempurna), persamaan hanya punya solusi trivial (±1, 0).</p>
  <h4>Poin bahasan</h4><p>Menegaskan mengapa bila D = m² (kuadrat sempurna), persamaan hanya punya solusi trivial (±1, 0); Periksa selalu apakah √D bulat sebelum memulai algoritma; waspadai: Mencoba mencari pecahan lanjut √9 untuk menyelesaikan x² − 9y² = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika D = m², persamaan memfaktor menjadi (x − my)(x + my) = 1 sehingga x − my = x + my = ±1 ⇒ y = 0 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu apakah √D bulat sebelum memulai algoritma.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 9: x² − 9y² = (x − 3y)(x + 3y) = 1 memaksa 6y = 0 ⇒ y = 0 dan x = ±1. Latihan: Buktikan tidak ada solusi y ≠ 0 untuk x² − 16y² = 1.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 1 sebelum klasifikasi solusi trivial di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan umum Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari pecahan lanjut √9 untuk menyelesaikan x² − 9y² = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Solusi trivial dan tak trivial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan solusi trivial (±1, 0) dari solusi tak trivial (x, y) dengan y ≠ 0 serta merumuskan urutan solusi fundamental.</p>

  <details>
  <summary><h3>A. Mengenal solusi trivial (±1, 0)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Mengenal solusi trivial (±1, 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pasangan (1, 0) dan (−1, 0) selalu memenuhi x² − D·y² = 1 untuk setiap D.</p>
  <h4>Poin bahasan</h4><p>Memastikan pasangan (1, 0) dan (−1, 0) selalu memenuhi x² − D·y² = 1 untuk setiap D; Pisahkan solusi y = 0 ketika soal meminta solusi bulat positif (x, y ∈ ℤ⁺); waspadai: Melaporkan (1, 0) sebagai &#x27;solusi fundamental&#x27; persamaan Pell.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi x = ±1, y = 0 memberi 1 − 0 = 1 sehingga disebut solusi trivial (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan solusi y = 0 ketika soal meminta solusi bulat positif (x, y ∈ ℤ⁺).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 7, (1, 0) dan (−1, 0) trivial; solusi positif terkecil adalah (8, 3). Latihan: Sebutkan solusi trivial dan solusi tak trivial positif terkecil untuk D = 11.</p>
  <h4>Batas Cakupan</h4><p>Berlaku bagi semua D ∈ ℤ⁺.</p>
  <h4>Keterkaitan</h4><p>Melengkapi simetri tanda Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan (1, 0) sebagai &#x27;solusi fundamental&#x27; persamaan Pell.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa definisi solusi fundamental (x₁, y₁)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Memeriksa definisi solusi fundamental (x₁, y₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan solusi fundamental sebagai solusi positif dengan x₁ (setara dengan y₁) terkecil.</p>
  <h4>Poin bahasan</h4><p>Merumuskan solusi fundamental sebagai solusi positif dengan x₁ (setara dengan y₁) terkecil; Pilih pasangan (x₁, y₁) dengan x₁ ≥ 1, y₁ ≥ 1 yang nilainya paling kecil; waspadai: Mengira solusi (17, 12) adalah fundamental pada D = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x = √(1 + Dy²) naik monoton terhadap y ≥ 1, meminimalkan x₁ otomatis setara dengan meminimalkan y₁ (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pasangan (x₁, y₁) dengan x₁ ≥ 1, y₁ ≥ 1 yang nilainya paling kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2, solusi positif berurutan adalah (3, 2), (17, 12), (99, 70), …; jadi solusi fundamentalnya (3, 2). Latihan: Dari pasangan (15, 4) dan (449, 120) untuk D = 14, manakah yang fundamental?</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan (x₁, y₁) berlaku bagi setiap D bukan kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menjadi generator seluruh solusi tak hingga di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi (17, 12) adalah fundamental pada D = 2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan bahwa solusi tak trivial selalu ada (Teorema Lagrange)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Menyimpulkan bahwa solusi tak trivial selalu ada (Teorema Lagrange).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa untuk setiap D positif bukan kuadrat, selalu ada tak berhingga banyak solusi bulat.</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa untuk setiap D positif bukan kuadrat, selalu ada tak berhingga banyak solusi bulat; Jangan menyerah ketika tidak menemukan y₁ pada y = 1..10; sebagian D memiliki solusi fundamental besar; waspadai: Menyimpulkan &#x27;tidak ada solusi&#x27; hanya karena y = 1..15 gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksistensi solusi tak trivial dijamin oleh sifat keperiodikan pecahan lanjut √D (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyerah ketika tidak menemukan y₁ pada y = 1..10; sebagian D memiliki solusi fundamental besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 13, solusi fundamental baru muncul di y₁ = 180 (x₁ = 649), bukan di y kecil! Latihan: Mengapa pemeriksaan coba-coba manual y = 1..20 sering gagal pada Pell?</p>
  <h4>Batas Cakupan</h4><p>Pernyataan eksistensi tanpa bukti batas Dirichlet penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 27 langsung ke metode konstruktif Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan &#x27;tidak ada solusi&#x27; hanya karena y = 1..15 gagal.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat ukuran perbandingan x₁ vs y₁√D</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Mencatat ukuran perbandingan x₁ vs y₁√D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa setiap solusi positif selalu memenuhi x₁ sedikit lebih besar dari y₁√D.</p>
  <h4>Poin bahasan</h4><p>Mengamati bahwa setiap solusi positif selalu memenuhi x₁ sedikit lebih besar dari y₁√D; Gunakan cek cepat x₁ ≈ ⌈y₁√D⌉ sebagai verifikasi kewajaran; waspadai: Menulis x₁ kurang dari y₁√D untuk solusi persamaan +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x₁² − Dy₁² = 1, maka x₁ − y₁√D = 1/(x₁ + y₁√D) selalu bernilai positif sangat kecil (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cek cepat x₁ ≈ ⌈y₁√D⌉ sebagai verifikasi kewajaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 7: y₁ = 3, 3√7 ≈ 7,937, dan memang x₁ = 8 tepat di atas 7,937. Latihan: Cek kewajaran pasangan (19, 6) pada D = 10.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji cepat positif.</p>
  <h4>Keterkaitan</h4><p>Mengantar tafsiran hampiran akar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis x₁ kurang dari y₁√D untuk solusi persamaan +1.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa solusi dasar saat D memiliki faktor kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa solusi dasar saat D memiliki faktor kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa D = 8 (= 4·2) dan D = 12 (= 4·3) tetap diselesaikan seperti biasa namun terhubung ke D bebas kuadrat.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa D = 8 (= 4·2) dan D = 12 (= 4·3) tetap diselesaikan seperti biasa namun terhubung ke D bebas kuadrat; Selesaikan persamaan untuk D atau gunakan solusi d yang memiliki y genap; waspadai: Mengira D = 8 tidak punya solusi karena memuat faktor 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap solusi x² − 4d·y² = 1 tepat berkorespondensi dengan solusi x² − d·(2y)² = 1 yang memiliki komponen y genap (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan untuk D atau gunakan solusi d yang memiliki y genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 8 (= 4·2): dari solusi D = 2 yaitu (3, 2) (y = 2 genap!), diperoleh (3, 1) untuk D = 8 (9 − 8·1 = 1). Latihan: Cari solusi fundamental D = 12 dari solusi D = 3 yaitu (2, 1) dan (7, 4).</p>
  <h4>Batas Cakupan</h4><p>Hubungan praktis koefisien berfaktor kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum metode pecahan lanjut di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira D = 8 tidak punya solusi karena memuat faktor 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Solusi dasar dari pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengambil solusi fundamental (x₁, y₁) langsung dari konvergen pecahan lanjut √D pada indeks akhir periode.</p>

  <details>
  <summary><h3>A. Menentukan indeks konvergen p − 1 vs 2p − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Menentukan indeks konvergen p − 1 vs 2p − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan indeks akhir periode ketika panjang periode p genap vs ganjil.</p>
  <h4>Poin bahasan</h4><p>Membedakan indeks akhir periode ketika panjang periode p genap vs ganjil; Tentukan p dari Buku 27 terlebih dahulu sebelum mengambil konvergen; waspadai: Mengambil indeks p − 1 untuk periode ganjil sehingga hasilnya −1 bukan +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk √D dengan panjang periode minimum p: bila p genap, (x₁, y₁) = (p_(p−1), q_(p−1)); bila p ganjil, (x₁, y₁) = (p_(2p−1), q_(2p−1)) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan p dari Buku 27 terlebih dahulu sebelum mengambil konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 7 (p = 4 genap): ambil indeks 3 → 8/3 ⇒ (8, 3). D = 5 (p = 1 ganjil): ambil indeks 2(1)−1 = 1 → 9/4 ⇒ (9, 4). Latihan: Tentukan indeks konvergen untuk D = 13 (p = 5) dan D = 14 (p = 4).</p>
  <h4>Batas Cakupan</h4><p>Aturan utama penyelesaian Pell melalui pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 27 Bab 7 dengan prosedur praktis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil indeks p − 1 untuk periode ganjil sehingga hasilnya −1 bukan +1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa mengapa setiap solusi positif adalah konvergen √D</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Memeriksa mengapa setiap solusi positif adalah konvergen √D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa tidak ada solusi tak trivial yang lolos di luar barisan konvergen √D.</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa tidak ada solusi tak trivial yang lolos di luar barisan konvergen √D; Gunakan batas 1/(2y²) untuk menjamin kelengkapan pencarian lewat konvergen; waspadai: Mengira mungkin ada solusi tersembunyi di antara dua konvergen berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena |x/y − √D| = 1/(y(x + y√D)) kurang dari 1/(2y²), Teorema Legendre memastikan x/y wajib merupakan konvergen pecahan lanjut √D (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas 1/(2y²) untuk menjamin kelengkapan pencarian lewat konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (8, 3) pada D = 7: |8/3 − √7| ≈ 0,0209 jauh di bawah 1/(2·9) = 0,0556, sehingga dijamin merupakan konvergen. Latihan: Cek ketaksamaan 1/(2y²) untuk pasangan (15, 4) pada D = 14.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan konseptual jaminan ketunggalan solusi fundamental.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa tidak mungkin terlewat solusi lebih kecil.</p>
  <h4>Kesalahan umum</h4><p>Mengira mungkin ada solusi tersembunyi di antara dua konvergen berurutan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan hubungan solusi −1 ke solusi +1</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Menyimpulkan hubungan solusi −1 ke solusi +1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat jalan pintas kuadrat saat p ganjil: tidak perlu menghitung konvergen sampai 2p − 1.</p>
  <h4>Poin bahasan</h4><p>Melihat jalan pintas kuadrat saat p ganjil: tidak perlu menghitung konvergen sampai 2p − 1; Hitung x₁ = u² + Dv² dan y₁ = 2uv (atau x₁ = 2u² + 1) untuk menghemat separuh langkah; waspadai: Lupa mengalikan 2 pada komponen y₁ = 2uv.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (u, v) memenuhi u² − D·v² = −1, maka (u + v√D)² = (u² + Dv²) + 2uv√D langsung memberi solusi fundamental +1: x₁ = u² + Dv², y₁ = 2uv (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x₁ = u² + Dv² dan y₁ = 2uv (atau x₁ = 2u² + 1) untuk menghemat separuh langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 10 (p = 1 ganjil): solusi −1 adalah (3, 1); maka x₁ = 2·3² + 1 = 19, y₁ = 2·3·1 = 6 ⇒ (19, 6). Cek: 361 − 360 = 1! Latihan: Hitung solusi fundamental +1 untuk D = 17 dari (4, 1).</p>
  <h4>Batas Cakupan</h4><p>Jalan pintas wajib saat p ganjil besar seperti D = 13.</p>
  <h4>Keterkaitan</h4><p>Diterapkan di Bab 4 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 2 pada komponen y₁ = 2uv.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat tabel indeks konvergen dan nilai norma</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Mencatat tabel indeks konvergen dan nilai norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun baris tabel (k, aₖ, pₖ, qₖ, pₖ² − Dqₖ²) agar pemantauan tanda (−1)^k jelas.</p>
  <h4>Poin bahasan</h4><p>Menyusun baris tabel (k, aₖ, pₖ, qₖ, pₖ² − Dqₖ²) agar pemantauan tanda (−1)^k jelas; Tandai indeks saat norma pertama kali bernilai +1; waspadai: Terus menghitung sampai k = 3 dan salah mengambil solusi kedua (49, 20) sebagai fundamental.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada indeks akhir periode ganjil pertama nilai norma adalah −1, dan pada akhir periode genap pertama selalu +1 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai indeks saat norma pertama kali bernilai +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 6 ([2; (2, 4)], p = 2): k=0 → 2/1 (−2); k=1 → 5/2 (+1) ← berhenti! Solusi fundamental (5, 2). Latihan: Buat tabel serupa untuk D = 11.</p>
  <h4>Batas Cakupan</h4><p>Format kerja baku untuk seluruh perhitungan manual.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pengisian tabel Pell Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Terus menghitung sampai k = 3 dan salah mengambil solusi kedua (49, 20) sebagai fundamental.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membaca solusi dasar dari ekspansi √14</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Latihan membaca solusi dasar dari ekspansi √14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi lengkap konvergen √14 = [3; (1, 2, 1, 6)] sampai indeks p − 1 = 3.</p>
  <h4>Poin bahasan</h4><p>Mengeksekusi lengkap konvergen √14 = [3; (1, 2, 1, 6)] sampai indeks p − 1 = 3; Rekursi: 3/1, 4/1, 11/3, 15/4; waspadai: Salah mengkalikan suku a₂ = 2 saat membentuk 11/3.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena p = 4 genap, solusi fundamental tepat berada di p₃/q₃ (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekursi: 3/1, 4/1, 11/3, 15/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (15, 4): 15² − 14·4² = 225 − 224 = 1! Jadi solusi fundamental D = 14 adalah (15, 4). Latihan: Hitung dan verifikasi solusi fundamental D = 15 dari [3; (1, 6)].</p>
  <h4>Batas Cakupan</h4><p>Contoh utama periode p = 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebelum latihan hitung sistematis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Salah mengkalikan suku a₂ = 2 saat membentuk 11/3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menghitung solusi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan langkah lengkap menghitung solusi fundamental untuk berbagai nilai D mulai dari kecil hingga D = 13 yang ber-solusi tiga digit.</p>

  <details>
  <summary><h3>A. Menghitung solusi dasar D = 2 dan D = 3</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Menghitung solusi dasar D = 2 dan D = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dua kasus klasik paling ringkas sebagai patokan hafalan cepat.</p>
  <h4>Poin bahasan</h4><p>Menguasai dua kasus klasik paling ringkas sebagai patokan hafalan cepat; Gunakan rekursi konvergen pₖ = aₖ·p_(k−1) + p_(k−2) dan qₖ = aₖ·q_(k−1) + q_(k−2); waspadai: Salah memulai inisialisasi konvergen (p₋₂ = 0, p₋₁ = 1; q₋₂ = 1, q₋₁ = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = 2 (p = 1) didapat (3, 2); untuk D = 3 (p = 2) didapat (2, 1) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekursi konvergen pₖ = aₖ·p_(k−1) + p_(k−2) dan qₖ = aₖ·q_(k−1) + q_(k−2).</p>
  <h4>Contoh &amp; latihan</h4><p>D = 2: 1/1 (−1) → 3/2 (+1). D = 3: 1/1 (−2) → 2/1 (+1). Latihan: Bandingkan jumlah langkah yang dibutuhkan antara D = 2 dan D = 3.</p>
  <h4>Batas Cakupan</h4><p>Kasus dasar pemanasan.</p>
  <h4>Keterkaitan</h4><p>Fondasi bagi perhitungan D lebih besar.</p>
  <h4>Kesalahan umum</h4><p>Salah memulai inisialisasi konvergen (p₋₂ = 0, p₋₁ = 1; q₋₂ = 1, q₋₁ = 0).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung solusi dasar D = 7 (p = 4)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Menghitung solusi dasar D = 7 (p = 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan empat langkah konvergen penuh untuk √7 = [2; (1, 1, 1, 4)].</p>
  <h4>Poin bahasan</h4><p>Menunjukkan empat langkah konvergen penuh untuk √7 = [2; (1, 1, 1, 4)]; Periksa nilai pₖ² − 7qₖ² di tiap indeks: −3, +2, −3, +1; waspadai: Salah menjumlah 5 + 3 menjadi 7 sehingga meleset.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen berturut-turut: 2/1, 3/1, 5/2, 8/3 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai pₖ² − 7qₖ² di tiap indeks: −3, +2, −3, +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Di indeks k = 3 diperoleh (8, 3) dengan 64 − 63 = 1; solusi fundamental D = 7 adalah (8, 3). Latihan: Hitung pula solusi fundamental D = 18 = [4; (4, 8)].</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik periode p = 4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan tabel √7 Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlah 5 + 3 menjadi 7 sehingga meleset.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung solusi dasar D = 13 (p = 5 ganjil)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Menghitung solusi dasar D = 13 (p = 5 ganjil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalami sendiri lonjakan ukuran solusi fundamental meskipun D relatif kecil (13).</p>
  <h4>Poin bahasan</h4><p>Mengalami sendiri lonjakan ukuran solusi fundamental meskipun D relatif kecil (13); Kuadratkan solusi −1 (18, 5) memakai x₁ = 2u² + 1 dan y₁ = 2uv; waspadai: Mengira solusi fundamental selalu berangka satu atau dua digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = 13 ([3; (1,1,1,1,6)]), konvergen indeks k = 4 adalah 18/5 dengan norma −1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan solusi −1 (18, 5) memakai x₁ = 2u² + 1 dan y₁ = 2uv.</p>
  <h4>Contoh &amp; latihan</h4><p>x₁ = 2·18² + 1 = 649, y₁ = 2·18·5 = 180; cek 649² − 13·180² = 421.201 − 421.200 = 1! Latihan: Hitung solusi fundamental D = 10 dari solusi −1 (3, 1).</p>
  <h4>Batas Cakupan</h4><p>Contoh ikonik lompatan ukuran solusi Pell.</p>
  <h4>Keterkaitan</h4><p>Menguatkan jalan pintas Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi fundamental selalu berangka satu atau dua digit.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung solusi dasar keluarga D = m² + 1 dan m² − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Menghitung solusi dasar keluarga D = m² + 1 dan m² − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup langsung untuk solusi fundamental keluarga kuadrat terdekat.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus tertutup langsung untuk solusi fundamental keluarga kuadrat terdekat; Cek substitusi langsung: m² − (m² − 1)·1² = 1 dan (2m²+1)² − (m²+1)·(2m)² = 1; waspadai: Menukar rumus (m, 1) ke D = m² + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = m² − 1, solusi fundamental adalah (m, 1); untuk D = m² + 1, solusi fundamental adalah (2m² + 1, 2m) (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek substitusi langsung: m² − (m² − 1)·1² = 1 dan (2m²+1)² − (m²+1)·(2m)² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>m=4: D=15 → (4, 1); D=17 → (2·16+1, 8) = (33, 8). Latihan: Tentukan solusi fundamental untuk D = 24 dan D = 26 menggunakan rumus keluarga.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus D = m² ± 1.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengisian tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus (m, 1) ke D = m² + 1.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun langkah D = 19 (p = 6)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan menyusun langkah D = 19 (p = 6).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung solusi fundamental berangka tiga digit D = 19 menggunakan ekspansi [4; (2, 1, 3, 1, 2, 8)].</p>
  <h4>Poin bahasan</h4><p>Menghitung solusi fundamental berangka tiga digit D = 19 menggunakan ekspansi [4; (2, 1, 3, 1, 2, 8)]; Hitung konvergen: 4/1, 9/2, 13/3, 48/11, 61/14, 170/39; waspadai: Berhenti pada 61/14 (indeks 4) yang baru memberi norma −3.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena p = 6 genap, solusi fundamental berada di indeks k = 5 (p₅/q₅) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konvergen: 4/1, 9/2, 13/3, 48/11, 61/14, 170/39.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (170, 39): 170² − 19·39² = 28.900 − 19·1.521 = 28.900 − 28.899 = 1! Solusi: (170, 39). Latihan: Cek digit satuan 170² − 19·39² untuk validasi cepat.</p>
  <h4>Batas Cakupan</h4><p>Latihan tingkat menengah periode p = 6.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan pecahan lanjut pada solusi besar.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada 61/14 (indeks 4) yang baru memberi norma −3.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa digit akhir hasil kali besar untuk verifikasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa digit akhir hasil kali besar untuk verifikasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai aritmetika modulo 10 untuk menangkap salah hitung pada x₁² − D·y₁².</p>
  <h4>Poin bahasan</h4><p>Memakai aritmetika modulo 10 untuk menangkap salah hitung pada x₁² − D·y₁²; Cek juga modulo 3 atau modulo 4 bila digit satuan kebetulan cocok; waspadai: Menganggap lolos cek modulo 10 sudah menjamin nilai eksak tepat sama dengan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x₁² − D·y₁² ≡ 1 (mod 10) tidak terpenuhi, pasti terdapat kesalahan perhitungan (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek juga modulo 3 atau modulo 4 bila digit satuan kebetulan cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (649, 180) untuk D = 13: 9² − 13·0² = 81 ≡ 1 (mod 10) — cocok! Pada (170, 39) untuk D = 19: 0² − 9·1 = −9 ≡ 1 (mod 10) — cocok! Latihan: Uji digit satuan untuk (197, 42) pada D = 22.</p>
  <h4>Batas Cakupan</h4><p>Filter awal cepat sebelum perkalian penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membangun solusi tak berhingga di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lolos cek modulo 10 sudah menjamin nilai eksak tepat sama dengan 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Membangun solusi berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membangkitkan seluruh solusi positif (xₙ, yₙ) dari satu solusi fundamental (x₁, y₁) menggunakan perpangkatan aljabar.</p>

  <details>
  <summary><h3>A. Prinsip perkalian (x₁ + y₁√D)ⁿ = xₙ + yₙ√D</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Prinsip perkalian (x₁ + y₁√D)ⁿ = xₙ + yₙ√D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pangkat bulat positif dari solusi fundamental tetap berupa solusi Pell.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa setiap pangkat bulat positif dari solusi fundamental tetap berupa solusi Pell; Jabarkan pangkat binomial (x₁ + y₁√D)ⁿ lalu pisahkan bagian rasional (xₙ) dan koefisien √D (yₙ); waspadai: Mengira solusi kedua adalah (2x₁, 2y₁) (itu salah karena memberi 4·1 = 4 ≠ 1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena norma bersifat multiplikatif N(α·β) = N(α)·N(β), maka xₙ² − D·yₙ² = N(x₁ + y₁√D)ⁿ = 1ⁿ = 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jabarkan pangkat binomial (x₁ + y₁√D)ⁿ lalu pisahkan bagian rasional (xₙ) dan koefisien √D (yₙ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 2, (x₁, y₁) = (3, 2): n=2 → (3+2√2)² = 17 + 12√2 ⇒ (17, 12); n=3 → (17+12√2)(3+2√2) = 99 + 70√2 ⇒ (99, 70). Latihan: Hitung (x₂, y₂) dan (x₃, y₃) untuk D = 3 dari (2, 1).</p>
  <h4>Batas Cakupan</h4><p>Membangkitkan seluruh solusi positif tanpa satu pun terlewat.</p>
  <h4>Keterkaitan</h4><p>Langkah utama setelah solusi fundamental Bab 4 ditemukan.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi kedua adalah (2x₁, 2y₁) (itu salah karena memberi 4·1 = 4 ≠ 1!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bahwa semua solusi positif muncul dari pola pangkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Memeriksa bahwa semua solusi positif muncul dari pola pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa tidak mungkin ada solusi positif yang terjepit di antara (xₙ, yₙ) dan (x_(n+1), y_(n+1)).</p>
  <h4>Poin bahasan</h4><p>Memahami mengapa tidak mungkin ada solusi positif yang terjepit di antara (xₙ, yₙ) dan (x_(n+1), y_(n+1)); Gunakan pembagian dengan (x₁ − y₁√D)ⁿ untuk menarik mundur solusi ke rentang fundamental; waspadai: Mencari solusi baru dengan mencoba-coba angka di antara y₁ dan y₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ada solusi α antara u₁ⁿ dan u₁ⁿ⁺¹, maka α/u₁ⁿ adalah solusi positif dengan 1 kurang dari α/u₁ⁿ kurang dari u₁, bertentangan dengan sifat terkecil u₁ (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pembagian dengan (x₁ − y₁√D)ⁿ untuk menarik mundur solusi ke rentang fundamental.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3 (u₁ = 2 + √3), solusi positif berurutan adalah (2, 1), (7, 4), (26, 15), (97, 56), …. Tidak ada solusi dengan 1 kurang dari y kurang dari 4! Latihan: Cek y = 2 dan y = 3 pada x² − 3y² = 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti ketunggalan generator tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menguatkan peran sentral solusi fundamental Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mencari solusi baru dengan mencoba-coba angka di antara y₁ dan y₂.</p>
  </details>

  <details>
  <summary><h3>C. Rumus eksplisit solusi kedua (x₂, y₂)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Rumus eksplisit solusi kedua (x₂, y₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus pintas x₂ = x₁² + Dy₁² = 2x₁² − 1 dan y₂ = 2x₁y₁.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus pintas x₂ = x₁² + Dy₁² = 2x₁² − 1 dan y₂ = 2x₁y₁; Gunakan x₂ = 2x₁² − 1 untuk menghemat perkalian besar; waspadai: Menulis x₂ = 2x₁² + 1 (itu untuk menaikkan solusi −1 menjadi +1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari (x₁ + y₁√D)² = (x₁² + Dy₁²) + 2x₁y₁√D dan Dy₁² = x₁² − 1 diperoleh x₂ = 2x₁² − 1 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan x₂ = 2x₁² − 1 untuk menghemat perkalian besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 7 (x₁=8, y₁=3): x₂ = 2·64 − 1 = 127, y₂ = 2·8·3 = 48 ⇒ (127, 48). Cek: 127² − 7·48² = 16.129 − 16.128 = 1. Latihan: Hitung (x₂, y₂) untuk D = 6 dan D = 14.</p>
  <h4>Batas Cakupan</h4><p>Khusus n = 2 (penggandaan indeks).</p>
  <h4>Keterkaitan</h4><p>Mempercepat perhitungan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis x₂ = 2x₁² + 1 (itu untuk menaikkan solusi −1 menjadi +1!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat pola pertumbuhan eksponensial solusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Mencatat pola pertumbuhan eksponensial solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa nilai xₙ dan yₙ melonjak sekitar faktor 2x₁ di setiap langkah n → n + 1.</p>
  <h4>Poin bahasan</h4><p>Mengamati bahwa nilai xₙ dan yₙ melonjak sekitar faktor 2x₁ di setiap langkah n → n + 1; Kalikan estimasi sebelumnya dengan ~2x₁ untuk memeriksa kewajaran orde besar solusi berikutnya; waspadai: Mengira jarak antara x₁, x₂, x₃ bertambah secara linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena xₙ + yₙ√D = (x₁ + y₁√D)ⁿ dan x₁ − y₁√D kecil, maka xₙ ≈ ½(x₁ + y₁√D)ⁿ (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan estimasi sebelumnya dengan ~2x₁ untuk memeriksa kewajaran orde besar solusi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 7 (2x₁ = 16): x₁ = 8, x₂ = 127 (≈16×8), x₃ = 2.024 (≈16×127). Latihan: Taksir kasar besar x₄ untuk D = 7 sebelum menghitung.</p>
  <h4>Batas Cakupan</h4><p>Heuristik cek kewajaran skala.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penaksiran besar solusi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak antara x₁, x₂, x₃ bertambah secara linear.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil pangkat menggunakan identitas selisih xₙ² − Dyₙ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa hasil pangkat menggunakan identitas selisih xₙ² − Dyₙ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap pasangan baru tetap menghasilkan tepat 1.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap pasangan baru tetap menghasilkan tepat 1; Uji minimal untuk n = 2 dan n = 3 pada tiap soal; waspadai: Melompati pemeriksaan balik pada n ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian balik xₙ² − Dyₙ² = 1 menangkap salah tanda atau salah salin koefisien segera (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji minimal untuk n = 2 dan n = 3 pada tiap soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 3, n = 3: (26, 15) memberi 26² − 3·15² = 676 − 675 = 1 (benar!). Latihan: Verifikasi solusi n = 3 untuk D = 2 yaitu (99, 70).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum menyusun rumus rekursi linear Bab 6.</p>
  <h4>Keterkaitan</h4><p>Disiplin cek wajib sebelum melangkah ke Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan balik pada n ≥ 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Rumus rekursi solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah perkalian aljabar (xₙ + yₙ√D)(x₁ + y₁√D) menjadi sistem rekursi linear dan matriks 2×2 yang mudah dijalankan.</p>

  <details>
  <summary><h3>A. Rekursi kopling dua variabel (x_(n+1), y_(n+1))</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Rekursi kopling dua variabel (x_(n+1), y_(n+1)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak dua rumus langsung untuk melangkah dari solusi ke-n ke solusi ke-(n+1).</p>
  <h4>Poin bahasan</h4><p>Mengekstrak dua rumus langsung untuk melangkah dari solusi ke-n ke solusi ke-(n+1); Simpan nilai (x₁, y₁) tetap sebagai pengali di setiap langkah; waspadai: Tertukar memakai nilai xₙ yang sudah diperbarui saat menghitung y_(n+1).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari perkalian (xₙ + yₙ√D)(x₁ + y₁√D), diperoleh x_(n+1) = x₁·xₙ + D·y₁·yₙ dan y_(n+1) = y₁·xₙ + x₁·yₙ (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan nilai (x₁, y₁) tetap sebagai pengali di setiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 5 (x₁=9, y₁=4): x₂ = 9·9 + 5·4·4 = 161, y₂ = 4·9 + 9·4 = 72 ⇒ (161, 72). Latihan: Gunakan rekursi untuk menghitung (x₃, y₃) pada D = 5.</p>
  <h4>Batas Cakupan</h4><p>Metode termudah untuk menghitung solusi berurutan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai nilai xₙ yang sudah diperbarui saat menghitung y_(n+1).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa rekursi dua langkah terpisah (Chebyshev)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Memeriksa rekursi dua langkah terpisah (Chebyshev).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan ketergantungan silang antara x dan y memakai rumus orde dua.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan ketergantungan silang antara x dan y memakai rumus orde dua; Gunakan nilai awal x₀ = 1, x₁ dan y₀ = 0, y₁; waspadai: Lupa mengurangkan suku sebelumnya (x_(n−1)) atau salah mulai dari x₀ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Baik xₙ maupun yₙ memenuhi rekursi yang identik: x_(n+1) = 2x₁·xₙ − x_(n−1) dan y_(n+1) = 2x₁·yₙ − y_(n−1) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai awal x₀ = 1, x₁ dan y₀ = 0, y₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 3 (2x₁ = 4): x₀=1, x₁=2, x₂=4·2−1=7, x₃=4·7−2=26, x₄=4·26−7=97! Sama persis untuk y: 0, 1, 4, 15, 56! Latihan: Hitung x₄ dan y₄ untuk D = 2 (2x₁ = 6).</p>
  <h4>Batas Cakupan</h4><p>Sangat cepat untuk hitungan tangan maupun tabel.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada latihan rekursi Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan suku sebelumnya (x_(n−1)) atau salah mulai dari x₀ = 0.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan bentuk matriks 2×2 [[x₁, Dy₁], [y₁, x₁]]ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menyimpulkan bentuk matriks 2×2 [[x₁, Dy₁], [y₁, x₁]]ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rekursi Pell sebagai perpangkatan matriks berdeterminan tepat 1.</p>
  <h4>Poin bahasan</h4><p>Menulis rekursi Pell sebagai perpangkatan matriks berdeterminan tepat 1; Untuk indeks besar seperti n = 4 atau n = 8, gunakan pengkuadratan berulang (A² → A⁴ → A⁸); waspadai: Menempatkan D di posisi baris kedua [[x₁, y₁], [Dy₁, x₁]] sehingga tidak cocok.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A = [[x₁, Dy₁], [y₁, x₁]], maka det(A) = x₁² − Dy₁² = 1 dan kolom pertama Aⁿ memuat (xₙ, yₙ) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk indeks besar seperti n = 4 atau n = 8, gunakan pengkuadratan berulang (A² → A⁴ → A⁸).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3: A = [[2, 3], [1, 2]]; A² = [[7, 12], [4, 7]] (kolom 1 = (7, 4)); A⁴ = (A²)² = [[97, 168], [56, 97]] (kolom 1 = (97, 56))! Latihan: Hitung matriks A² untuk D = 2.</p>
  <h4>Batas Cakupan</h4><p>Efisien untuk melompat ke indeks genap besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Pell dengan aljabar linear dasar.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan D di posisi baris kedua [[x₁, y₁], [Dy₁, x₁]] sehingga tidak cocok.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat tabel lima solusi berurutan pertama</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Mencatat tabel lima solusi berurutan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel (n, xₙ, yₙ, cek xₙ² − Dyₙ²) untuk D = 2 atau D = 3.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel (n, xₙ, yₙ, cek xₙ² − Dyₙ²) untuk D = 2 atau D = 3; Susun 4 kolom: n | xₙ | yₙ | Cek = 1; waspadai: Menghitung keliru satu baris awal sehingga seluruh baris berikutnya ikut melenceng.</p>
  <h4>Definisi &amp; notasi</h4><p>Penampilan sejajar memudahkan pengecekan pola rekursi orde dua x_(n+1) = 2x₁xₙ − x_(n−1) (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 4 kolom: n | xₙ | yₙ | Cek = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 2: n=1 (3, 2), n=2 (17, 12), n=3 (99, 70), n=4 (577, 408). Latihan: Tambahkan baris n = 5 pada D = 2.</p>
  <h4>Batas Cakupan</h4><p>Format latihan standar.</p>
  <h4>Keterkaitan</h4><p>Berguna saat menyusun laporan akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung keliru satu baris awal sehingga seluruh baris berikutnya ikut melenceng.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencocokkan dua metode rekursi</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan mencocokkan dua metode rekursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa rekursi kopling dan rekursi Chebyshev memberi angka identik.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa rekursi kopling dan rekursi Chebyshev memberi angka identik; Hitung (x₃, y₃) untuk D = 6 dengan kedua metode lalu bandingkan; waspadai: Berhenti memakai metode Chebyshev saat n = 2 tanpa menginisialisasi x₀ = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang dua rumus berbeda menjamin ketiadaan salah hitung aritmetika (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (x₃, y₃) untuk D = 6 dengan kedua metode lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 6 (x₁=5, y₁=2): Chebyshev memberi x₃ = 10·49 − 5 = 485, y₃ = 10·20 − 2 = 198; kopling memberi x₃ = 5·49 + 6·2·20 = 245 + 240 = 485, y₃ = 2·49 + 5·20 = 198. Cocok! Latihan: Cek kesamaan keduanya pada D = 7 untuk n = 3.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum menelaah deret solusi tak hingga Bab 7.</p>
  <h4>Keterkaitan</h4><p>Disiplin cek ganda yang dianjurkan sepanjang buku.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memakai metode Chebyshev saat n = 2 tanpa menginisialisasi x₀ = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Deret solusi tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat pertumbuhan, bentuk tertutup Binet, dan keterkaitan rasio xₙ/yₙ saat n menuju tak berhingga.</p>

  <details>
  <summary><h3>A. Rumus tertutup xₙ dan yₙ (mirip rumus Binet)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Rumus tertutup xₙ dan yₙ (mirip rumus Binet).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan solusi ke-n langsung sebagai kombinasi pangkat u₁ⁿ dan konjugatnya.</p>
  <h4>Poin bahasan</h4><p>Menyatakan solusi ke-n langsung sebagai kombinasi pangkat u₁ⁿ dan konjugatnya; Ambil pembulatan terdekat dari u₁ⁿ/2 untuk memperkirakan nilai xₙ; waspadai: Lupa membagi dengan 2 pada rumus tertutup xₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan u₁ = x₁ + y₁√D dan u₁&#x27; = x₁ − y₁√D = 1/u₁, berlaku xₙ = (u₁ⁿ + u₁&#x27;ⁿ)/2 dan yₙ = (u₁ⁿ − u₁&#x27;ⁿ)/(2√D) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil pembulatan terdekat dari u₁ⁿ/2 untuk memperkirakan nilai xₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3, u₁ = 2 + √3 ≈ 3,732; u₁³/2 ≈ 51,98/2 = 25,99, dibulatkan tepat menjadi x₃ = 26! Latihan: Cek nilai pembulatan u₁⁴/2 pada D = 3 (target x₄ = 97).</p>
  <h4>Batas Cakupan</h4><p>Analogi indah terhadap rumus Binet bilangan Fibonacci.</p>
  <h4>Keterkaitan</h4><p>Memperjelas struktur aljabar solusi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan 2 pada rumus tertutup xₙ.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa batas rasio xₙ/yₙ menuju √D</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Memeriksa batas rasio xₙ/yₙ menuju √D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan konvergensi super cepat xₙ/yₙ → √D seiring n membesar.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan konvergensi super cepat xₙ/yₙ → √D seiring n membesar; Hitung galat |xₙ/yₙ − √D| ≈ 1/(2√D·yₙ²) untuk melihat pelipatan digit presisi; waspadai: Mengira rasio mendekati √D secara bergantian (untuk Pell +1, xₙ/yₙ selalu lebih besar dari √D!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena xₙ/yₙ = √D · (u₁ⁿ + u₁&#x27;ⁿ)/(u₁ⁿ − u₁&#x27;ⁿ) dan |u₁&#x27;| kurang dari 1, rasio mengerucut eksponensial ke √D (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat |xₙ/yₙ − √D| ≈ 1/(2√D·yₙ²) untuk melihat pelipatan digit presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2: 3/2 = 1,500; 17/12 = 1,4167; 99/70 = 1,414286; 577/408 = 1,4142157 (tepat 5 desimal!). Latihan: Hitung rasio 97/56 pada D = 3 dan bandingkan terhadap √3.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju analisis aproksimasi Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan praktis solusi Pell.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio mendekati √D secara bergantian (untuk Pell +1, xₙ/yₙ selalu lebih besar dari √D!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat monoton ketat x₁ kurang dari x₂ kurang dari …</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Menyimpulkan sifat monoton ketat x₁ kurang dari x₂ kurang dari ….</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan barisan solusi positif naik ketat tanpa pernah berulang atau berputar balik.</p>
  <h4>Poin bahasan</h4><p>Memastikan barisan solusi positif naik ketat tanpa pernah berulang atau berputar balik; Gunakan sifat monoton ini untuk memeriksa hasil: setiap solusi baru wajib lebih besar dari sebelumnya; waspadai: Mengira ada jumlah solusi maksimal tertentu bagi D prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena u₁ = x₁ + y₁√D lebih dari 1, maka u₁ⁿ naik ketat sehingga x₁ kurang dari x₂ kurang dari … dan y₁ kurang dari y₂ kurang dari … (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat monoton ini untuk memeriksa hasil: setiap solusi baru wajib lebih besar dari sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 5: x₁ = 9 kurang dari x₂ = 161 kurang dari x₃ = 2.889. Bila perhitungan memberi x₃ lebih kecil dari 161, pasti ada kesalahan tanda. Latihan: Mengapa solusi x² − Dy² = 1 tidak pernah berbatas atas?</p>
  <h4>Batas Cakupan</h4><p>Konsekuensi langsung dari u₁ lebih dari 1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti ketunggalan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira ada jumlah solusi maksimal tertentu bagi D prima.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan paritas antara xₙ dan yₙ</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Mencatat hubungan paritas antara xₙ dan yₙ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kapan xₙ dan yₙ bisa sama-sama genap atau sama-sama ganjil.</p>
  <h4>Poin bahasan</h4><p>Menganalisis kapan xₙ dan yₙ bisa sama-sama genap atau sama-sama ganjil; Gunakan uji modulo 2 pada persamaan sebagai saringan cepat solusi; waspadai: Menerima solusi salah yang berparitas genap-genap (selisihnya selalu kelipatan 4 ≠ 1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x² − D·y² = 1: bila D genap, x wajib selalu ganjil; bila D ganjil, x dan y selalu berlawanan paritas; secara khusus untuk D ≡ 1 (mod 4), x wajib ganjil dan y wajib genap, sedangkan untuk D ≡ 3 (mod 4), keduanya mungkin (mis. (2, 1) dan (7, 4) pada D = 3) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji modulo 2 pada persamaan sebagai saringan cepat solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2 (genap), x = 3, 17, 99, 577 semuanya ganjil. Pada D = 5 (ganjil), (9, 4) ganjil-genap dan (161, 72) ganjil-genap. Latihan: Mungkinkah x² − 3y² = 1 memiliki solusi dengan x dan y keduanya ganjil?</p>
  <h4>Batas Cakupan</h4><p>Cek cepat berbasis modulo 2.</p>
  <h4>Keterkaitan</h4><p>Membantu audit cepat pada latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerima solusi salah yang berparitas genap-genap (selisihnya selalu kelipatan 4 ≠ 1!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari solusi pertama dengan yₙ melampaui 100</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan mencari solusi pertama dengan yₙ melampaui 100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rekursi hingga melampaui ambang nilai yang diminta soal.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rekursi hingga melampaui ambang nilai yang diminta soal; Jalankan rekursi langkah demi langkah dan berhenti tepat pada indeks n pertama dengan yₙ lebih dari 100; waspadai: Berhenti di y₄ = 56 atau salah menghitung suku terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena pertumbuhan bersifat eksponensial, hanya diperlukan sedikit langkah n untuk melewati y lebih dari 100 (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan rekursi langkah demi langkah dan berhenti tepat pada indeks n pertama dengan yₙ lebih dari 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 3: y₁=1, y₂=4, y₃=15, y₄=56, y₅=209 lebih dari 100 → berhenti di n = 5 dengan (362, 209). Latihan: Tentukan indeks n pertama sehingga yₙ lebih dari 100 untuk D = 2.</p>
  <h4>Batas Cakupan</h4><p>Latihan batas ambang praktis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan taksiran ukuran di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di y₄ = 56 atau salah menghitung suku terakhir.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bahwa semua solusi Pell +1 memenuhi FPB(xₙ, yₙ) = 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa bahwa semua solusi Pell +1 memenuhi FPB(xₙ, yₙ) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara satu baris bahwa xₙ dan yₙ selalu koprima.</p>
  <h4>Poin bahasan</h4><p>Membuktikan secara satu baris bahwa xₙ dan yₙ selalu koprima; Gunakan sifat ini sebagai uji verifikasi tambahan: bila xₙ dan yₙ berbagi faktor lebih dari 1, pasti salah!; waspadai: Mengira persamaan Pell bisa menghasilkan pecahan xₙ/yₙ yang masih dapat disederhanakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena 1·xₙ·xₙ + (−D·yₙ)·yₙ = 1, identitas Bézout langsung memaksa FPB(xₙ, yₙ) = 1 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ini sebagai uji verifikasi tambahan: bila xₙ dan yₙ berbagi faktor lebih dari 1, pasti salah!</p>
  <h4>Contoh &amp; latihan</h4><p>Cek pada D = 7: FPB(8, 3) = 1; FPB(127, 48) = 1. Latihan: Mengapa persamaan x² − Dy² = 1 tidak mungkin memiliki solusi (10, 4)?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum membahas persamaan Pell umum Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan identitas Bézout Buku 01 Bab 5.C ke solusi Pell.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan Pell bisa menghasilkan pecahan xₙ/yₙ yang masih dapat disederhanakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Persamaan Pell dengan koefisien lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pembahasan ke persamaan Pell negatif x² − D·y² = −1 dan persamaan Pell umum x² − D·y² = k.</p>

  <details>
  <summary><h3>A. Persamaan Pell negatif x² − D·y² = −1</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Persamaan Pell negatif x² − D·y² = −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan persamaan bernilai −1 memiliki solusi bulat dan cara membangkitkan semua solusinya.</p>
  <h4>Poin bahasan</h4><p>Menentukan kapan persamaan bernilai −1 memiliki solusi bulat dan cara membangkitkan semua solusinya; Jika p ganjil, ambil solusi dasar (u₀, v₀) = (p_(p−1), q_(p−1)), lalu kalikan dengan pangkat dari u₁ = u₀² + Dv₀² + 2u₀v₀√D; waspadai: Mengambil pangkat genap (u₀²) yang justru menghasilkan +1 bukan −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan x² − D·y² = −1 memiliki solusi jika dan hanya jika panjang periode p(√D) ganjil; semua solusinya berasal dari pangkat ganjil u₀^(2m+1) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p ganjil, ambil solusi dasar (u₀, v₀) = (p_(p−1), q_(p−1)), lalu kalikan dengan pangkat dari u₁ = u₀² + Dv₀² + 2u₀v₀√D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 2 (u₀ = 1+√2): pangkat 1 → (1, 1); pangkat 3 → (7, 5) sebab 49−50=−1; pangkat 5 → (41, 29) sebab 1681−1682=−1! Latihan: Hitung solusi negatif kedua untuk D = 5 dari u₀ = 2 + √5.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap untuk ruas kanan −1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan temuan paritas Buku 27 Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil pangkat genap (u₀²) yang justru menghasilkan +1 bukan −1.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Pell umum x² − D·y² = k</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Persamaan Pell umum x² − D·y² = k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerti bahwa bila ada satu solusi awal (a, b) untuk ruas kanan k, mengalikan dengan solusi Pell +1 melahirkan tak hingga banyak solusi lain.</p>
  <h4>Poin bahasan</h4><p>Mengerti bahwa bila ada satu solusi awal (a, b) untuk ruas kanan k, mengalikan dengan solusi Pell +1 melahirkan tak hingga banyak solusi lain; Kalikan solusi dasar (a, b) terhadap (xₙ + yₙ√D) untuk membangun satu keluarga solusi tak hingga; waspadai: Mengira persamaan x² − Dy² = k selalu punya solusi (contoh tandingan: x² − 3y² = 2 mustahil modulo 3!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a² − Db² = k dan x² − Dy² = 1, maka (a + b√D)(x + y√D) memiliki norma k·1 = k (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan solusi dasar (a, b) terhadap (xₙ + yₙ√D) untuk membangun satu keluarga solusi tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x² − 2y² = 7, ditemukan solusi awal (3, 1) (9 − 2 = 7); dikali (3 + 2√2) memberi (13, 9) dengan 169 − 162 = 7! Latihan: Dari solusi (4, 1) untuk x² − 7y² = 9, bangun satu solusi baru memakai (8, 3).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembangunan satu keluarga dari solusi awal; batas lengkap menjadi milik Buku 31.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa solusi Pell +1 penting untuk semua nilai k.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan x² − Dy² = k selalu punya solusi (contoh tandingan: x² − 3y² = 2 mustahil modulo 3!).</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan residu modular untuk menolak k yang mustahil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menggunakan residu modular untuk menolak k yang mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan cepat bila x² − D·y² = k tidak memiliki solusi bulat sama sekali.</p>
  <h4>Poin bahasan</h4><p>Membuktikan dengan cepat bila x² − D·y² = k tidak memiliki solusi bulat sama sekali; Reduksi menjadi x² ≡ k (mod D) dan periksa daftar kuadrat sisa mod D; waspadai: Langsung menjalankan algoritma panjang sebelum mengecek sisa modulo D.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji persamaan modulo D atau modulo faktor prima D; bila k bukan residu kuadratik modulo D, solusi mustahil ada (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi menjadi x² ≡ k (mod D) dan periksa daftar kuadrat sisa mod D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² − 3y² = 2: modulo 3 memberi x² ≡ 2 (mod 3), padahal kuadrat modulo 3 hanya 0 dan 1 → tidak ada solusi bulat! Latihan: Buktikan bahwa x² − 5y² = 3 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Filter negatif cepat bebas pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Mencegah pencarian sia-sia pada persamaan tanpa solusi.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan algoritma panjang sebelum mengecek sisa modulo D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat contoh persamaan x² − 2y² = −7</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat contoh persamaan x² − 2y² = −7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa persamaan umum x² − Dy² = k dapat memiliki lebih dari satu keluarga solusi berbeda.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa persamaan umum x² − Dy² = k dapat memiliki lebih dari satu keluarga solusi berbeda; Cek dua pasangan kecil (1, 2) dan (5, 4) untuk melihat keduanya memenuhi norma −7; waspadai: Mengira satu solusi awal otomatis mencakup semua solusi x² − Dy² = k.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari k = 1, pada k umum bisa terdapat beberapa kelas solusi yang tidak saling terkait lewat perkalian unit +1 (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua pasangan kecil (1, 2) dan (5, 4) untuk melihat keduanya memenuhi norma −7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² − 2y² = −7: (1, 2) → 1 − 8 = −7 dan (5, 4) → 25 − 32 = −7. Keduanya menjadi bibit bagi keluarga solusi tak hingga berbeda. Latihan: Kalikan (1 + 2√2) dengan (3 + 2√2) untuk menemukan anggota berikutnya dari keluarga pertama.</p>
  <h4>Batas Cakupan</h4><p>Wawasan singkat sebelum norma kuadratik umum Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekayaan struktur persamaan Pell umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu solusi awal otomatis mencakup semua solusi x² − Dy² = k.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa batas cakupan terhadap Buku 31</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa batas cakupan terhadap Buku 31.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa klasifikasi penuh persamaan norma x² − Dy² = k (k ≠ ±1) dibahas tuntas di Buku 31.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa klasifikasi penuh persamaan norma x² − Dy² = k (k ≠ ±1) dibahas tuntas di Buku 31; Pastikan latihan lanjutan tetap berpusat pada x² − Dy² = 1 dan x² − Dy² = −1; waspadai: Mencampuradukkan aturan indeks konvergen p − 1 pada k ≠ ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 28 berfokus pada solusi fundamental dan keluarga Pell ±1 beserta ide awal pengali unit untuk k umum (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan latihan lanjutan tetap berpusat pada x² − Dy² = 1 dan x² − Dy² = −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengantar k = 7 dan k = −7 cukup menunjukkan kegunaan unit u₁ = 3 + 2√2 sebagai generator pengali. Latihan: Sebutkan perbedaan paling mendasar antara solusi k = 1 vs k umum.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sesuai batas cakupan kurikulum.</p>
  <h4>Keterkaitan</h4><p>Mengantar tafsir satuan kuadratik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan indeks konvergen p − 1 pada k ≠ ±1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Hubungan dengan satuan kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandang solusi Pell sebagai grup satuan (unit group) pada gelanggang bilangan kuadratik real ℤ[√D].</p>

  <details>
  <summary><h3>A. Norma dan elemen satuan (unit) pada ℤ[√D]</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Norma dan elemen satuan (unit) pada ℤ[√D].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan norma N(x + y√D) = x² − D·y² dan kaitannya dengan keterbalikan elemen.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan norma N(x + y√D) = x² − D·y² dan kaitannya dengan keterbalikan elemen; Invers dari x + y√D saat N = +1 adalah x − y√D; saat N = −1 adalah −x + y√D; waspadai: Lupa membalik tanda menjadi −x + y√D ketika norma bernilai −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen α = x + y√D ∈ ℤ[√D] memiliki invers perkalian di ℤ[√D] jika dan hanya jika N(α) = ±1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Invers dari x + y√D saat N = +1 adalah x − y√D; saat N = −1 adalah −x + y√D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 3, invers dari 2 + √3 adalah 2 − √3 sebab (2 + √3)(2 − √3) = 4 − 3 = 1. Latihan: Tentukan invers dari 1 + √2 di ℤ[√2] dan dari 8 + 3√7 di ℤ[√7].</p>
  <h4>Batas Cakupan</h4><p>Pengantar aljabar ringkas sebelum Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 27 Bab 17.B ke struktur solusi Pell.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda menjadi −x + y√D ketika norma bernilai −1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bahwa hasil kali dua solusi Pell selalu solusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Memeriksa bahwa hasil kali dua solusi Pell selalu solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat ketertutupan himpunan solusi Pell terhadap perkalian di ℤ[√D].</p>
  <h4>Poin bahasan</h4><p>Membuktikan sifat ketertutupan himpunan solusi Pell terhadap perkalian di ℤ[√D]; Kalikan dua pasangan (a, b) dan (c, d) memakai (ac + Dbd, ad + bc); waspadai: Mengalikan komponen secara langsung (ac, bd) alih-alih aturan perkalian binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena norma bersifat multiplikatif N(α·β) = N(α)·N(β), hasil kali dua elemen ber-norma 1 selalu ber-norma 1 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dua pasangan (a, b) dan (c, d) memakai (ac + Dbd, ad + bc).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2, kali (3, 2) dengan (17, 12): x = 3·17 + 2·2·12 = 51 + 48 = 99, y = 3·12 + 2·17 = 36 + 34 = 70 ⇒ (99, 70)! Latihan: Kalikan (2, 1) dengan (7, 4) pada D = 3.</p>
  <h4>Batas Cakupan</h4><p>Dasar struktur grup siklik satuan positif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar asal rumus rekursi Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan komponen secara langsung (ac, bd) alih-alih aturan perkalian binomial.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan struktur semua unit {±εⁿ : n ∈ ℤ}</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menyimpulkan struktur semua unit {±εⁿ : n ∈ ℤ}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa seluruh unit di ℤ[√D] berbentuk ±εⁿ dengan ε unit fundamental positif terkecil lebih dari 1.</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa seluruh unit di ℤ[√D] berbentuk ±εⁿ dengan ε unit fundamental positif terkecil lebih dari 1; Ingat pangkat negatif ε⁻ⁿ menghasilkan pasangan (xₙ, −yₙ) dengan tanda y terbalik; waspadai: Lupa menyertakan faktor tanda −1 di depan ±εⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila x² − Dy² = −1 tidak punya solusi, ε = x₁ + y₁√D; bila punya solusi, ε = u₀ + v₀√D (pangkat genapnya memberi norma +1) (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat pangkat negatif ε⁻ⁿ menghasilkan pasangan (xₙ, −yₙ) dengan tanda y terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3, ε = 2 + √3; maka ε⁰ = 1, ε¹ = 2+√3, ε⁻¹ = 2−√3, ε² = 7+4√3, dan seterusnya. Latihan: Tulis keempat unit pertama dari ε = 1 + √2 untuk n = −1, 0, 1, 2.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus Teorema Unit Dirichlet untuk bidang kuadratik real.</p>
  <h4>Keterkaitan</h4><p>Menyatukan solusi +1, −1, dan tanda ±x, ±y dalam satu rumus ringkas.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor tanda −1 di depan ±εⁿ.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat perbedaan unit ℤ[√D] vs ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat perbedaan unit ℤ[√D] vs ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tak berhingga banyaknya unit real terhadap hanya 4 unit {1, −1, i, −i} pada bilangan Gauss.</p>
  <h4>Poin bahasan</h4><p>Membandingkan tak berhingga banyaknya unit real terhadap hanya 4 unit {1, −1, i, −i} pada bilangan Gauss; Perhatikan tanda pada norma sebagai pembeda utama; waspadai: Mengira persamaan x² + y² = 1 juga mempunyai tak hingga banyak solusi bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada medan kuadratik real (D lebih dari 0), persamaan x² − Dy² = 1 punya tak hingga solusi; pada kompleks (D kurang dari 0), x² + |D|y² = 1 hanya punya solusi berhingga (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanda pada norma sebagai pembeda utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℤ[√2] ada tak hingga unit seperti 3+2√2, 17+12√2, …; di ℤ[i] (Buku 29) hanya ada {±1, ±i}. Latihan: Jelaskan secara geometris mengapa lingkaran x² + y² = 1 hanya memuat 4 titik bulat sedangkan hiperbola x² − 2y² = 1 memuat tak hingga titik bulat.</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual menuju Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejelasan transisi antar-buku.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan x² + y² = 1 juga mempunyai tak hingga banyak solusi bulat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari unit fundamental dari D = 5</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan mencari unit fundamental dari D = 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan unit fundamental ℤ[√5] (2 + √5) dari rasio emas φ = (1 + √5)/2.</p>
  <h4>Poin bahasan</h4><p>Membedakan unit fundamental ℤ[√5] (2 + √5) dari rasio emas φ = (1 + √5)/2; Pastikan domain tetap di ℤ[√D] (koefisien bulat) sesuai definisi persamaan Pell; waspadai: Menggunakan (1+√5)/2 sebagai solusi bulat persamaan Pell x² − 5y² = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gelanggang bilangan bulat penuh O_K = ℤ[(1+√5)/2], unit fundamentalnya adalah φ = (1+√5)/2, sedangkan di ℤ[√5] adalah 2+√5 = φ³ (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan domain tetap di ℤ[√D] (koefisien bulat) sesuai definisi persamaan Pell.</p>
  <h4>Contoh &amp; latihan</h4><p>N(φ) = (1−5)/4 = −1, φ³ = 2+√5 ∈ ℤ[√5] (norma −1), φ⁶ = 9+4√5 ∈ ℤ[√5] (norma +1)! Latihan: Cek norma dari φ² = (3 + √5)/2.</p>
  <h4>Batas Cakupan</h4><p>Catatan pengayaan penting agar tidak bingung saat membaca buku aljabar lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum tafsiran hampiran akar Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan (1+√5)/2 sebagai solusi bulat persamaan Pell x² − 5y² = −1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tafsiran hampiran akar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan mengapa setiap solusi Pell (x, y) secara otomatis merupakan hampiran rasional luar biasa akurat bagi √D.</p>

  <details>
  <summary><h3>A. Menurunkan batas galat |x/y − √D| dari x² − Dy² = 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Menurunkan batas galat |x/y − √D| dari x² − Dy² = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaksamaan presisi hampiran langsung lewat faktorisasi selisih kuadrat.</p>
  <h4>Poin bahasan</h4><p>Membuktikan ketaksamaan presisi hampiran langsung lewat faktorisasi selisih kuadrat; Gunakan penaksir cepat galat ≈ 1/(2√D·y²) untuk menilai banyak digit benar; waspadai: Lupa membagi dengan √D atau faktor 2 pada batas atas galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari (x − y√D)(x + y√D) = 1 diperoleh 0 kurang dari x/y − √D = 1/(y(x + y√D)) kurang dari 1/(2√D·y²) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penaksir cepat galat ≈ 1/(2√D·y²) untuk menilai banyak digit benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 2, solusi (17, 12): galat batas atas 1/(2·1,414·144) = 0,00246; galat aktual 17/12 − √2 = 0,00245! Latihan: Hitung batas atas dan galat aktual rasio 8/3 terhadap √7.</p>
  <h4>Batas Cakupan</h4><p>Penerapan langsung analisis galat sederhana.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat konvergen Buku 27 Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan √D atau faktor 2 pada batas atas galat.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bahwa solusi Pell selalu mendekati √D dari atas</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa bahwa solusi Pell selalu mendekati √D dari atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati tanda positif konstan pada x/y − √D untuk semua solusi x² − Dy² = +1.</p>
  <h4>Poin bahasan</h4><p>Mengamati tanda positif konstan pada x/y − √D untuk semua solusi x² − Dy² = +1; Sebaliknya, solusi Pell negatif x² − Dy² = −1 selalu menghampiri √D dari bawah (x/y kurang dari √D); waspadai: Mengira solusi Pell +1 juga bergantian tanda galatnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x² = Dy² + 1 lebih besar dari Dy², maka x/y selalu ketat lebih besar dari √D (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebaliknya, solusi Pell negatif x² − Dy² = −1 selalu menghampiri √D dari bawah (x/y kurang dari √D).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 5: solusi negatif 2/1 = 2,000 kurang dari √5 ≈ 2,236; solusi positif 9/4 = 2,250 lebih dari √5. Latihan: Tentukan apakah 19/6 menghampiri √10 dari atas atau dari bawah.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan arah hampiran yang rapi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan sifat konvergen Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi Pell +1 juga bergantian tanda galatnya.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan banyaknya digit desimal akurat</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan banyaknya digit desimal akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan bahwa penyebut y sebesar 10ᵏ menghasilkan ketepatan sekitar 2k digit desimal.</p>
  <h4>Poin bahasan</h4><p>Memperkirakan bahwa penyebut y sebesar 10ᵏ menghasilkan ketepatan sekitar 2k digit desimal; Gunakan aturan praktis: jumlah desimal akurat ≈ 2·log₁₀(y) + log₁₀(2√D); waspadai: Mengira presisi hanya naik sebanding dengan 1/y (1 digit per 1 digit y).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena galat sebanding dengan 1/y², setiap kali jumlah digit y bertambah 1, jumlah digit desimal akurat bertambah 2 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis: jumlah desimal akurat ≈ 2·log₁₀(y) + log₁₀(2√D).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2, solusi (577, 408) (y ≈ 408 ≈ 4×10²) memberi galat ≈ 1/(2,83·166.464) ≈ 2,1×10⁻⁶ (akurat 5–6 desimal!). Latihan: Taksir berapa digit desimal akurat dari solusi (649, 180) untuk √13.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi order-of-magnitude.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan efisiensi eksponensial metode Pell.</p>
  <h4>Kesalahan umum</h4><p>Mengira presisi hanya naik sebanding dengan 1/y (1 digit per 1 digit y).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan dengan metode Newton (Babylonian)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat hubungan dengan metode Newton (Babylonian).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa solusi kedua (x₂/y₂) = (x₁² + Dy₁²)/(2x₁y₁) tepat sama dengan 1 langkah metode Newton dari x₁/y₁.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa solusi kedua (x₂/y₂) = (x₁² + Dy₁²)/(2x₁y₁) tepat sama dengan 1 langkah metode Newton dari x₁/y₁; Bandingkan rumus penggandaan Pell x₂/y₂ terhadap rumus rata-rata Babylonian ½(x₁/y₁ + D·y₁/x₁); waspadai: Mengira metode Newton juga menghasilkan indeks n = 3 (padahal ia melompat n → 2n → 4n → 8n).</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi Newton untuk f(t) = t² − D menghasilkan t_baru = ½(t + D/t) = (x₁² + Dy₁²)/(2x₁y₁) = x₂/y₂ (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rumus penggandaan Pell x₂/y₂ terhadap rumus rata-rata Babylonian ½(x₁/y₁ + D·y₁/x₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari x₁/y₁ = 3/2 untuk √2, satu langkah Newton memberi ½(3/2 + 4/3) = 17/12 = x₂/y₂! Satu langkah lagi memberi 577/408 = x₄/y₄! Latihan: Hitung 1 langkah Newton dari 2/1 untuk √3 dan cocokkan dengan (x₂, y₂).</p>
  <h4>Batas Cakupan</h4><p>Kaitan indah antara teori bilangan dan analisis numerik.</p>
  <h4>Keterkaitan</h4><p>Mengantar perbandingan hampiran Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode Newton juga menghasilkan indeks n = 3 (padahal ia melompat n → 2n → 4n → 8n).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih solusi Pell untuk galat kurang dari 10⁻⁴</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan memilih solusi Pell untuk galat kurang dari 10⁻⁴.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan indeks n minimum agar rasio xₙ/yₙ akurat hingga 4 angka di belakang koma.</p>
  <h4>Poin bahasan</h4><p>Menentukan indeks n minimum agar rasio xₙ/yₙ akurat hingga 4 angka di belakang koma; Selesaikan batas bawah yₙ lebih dari √(10⁴ / (2√D)), lalu cek barisan yₙ; waspadai: Memakai yₙ lebih dari 10⁴ yang berlebihan besarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup cari yₙ terkecil sehingga 2√D·yₙ² lebih dari 10⁴ (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan batas bawah yₙ lebih dari √(10⁴ / (2√D)), lalu cek barisan yₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 3 (2√3 ≈ 3,464), butuh yₙ lebih dari √(10.000/3,464) ≈ 53,7; pada barisan yₙ = 1, 4, 15, 56, langsung terpilih n = 4 dengan (97, 56)! Cek: 97/56 = 1,73214 vs √3 = 1,73205 (galat 0,00009 kurang dari 10⁻⁴!). Latihan: Cari n terkecil agar galat kurang dari 10⁻⁴ untuk D = 2.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pemilihan parameter ketelitian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai yₙ lebih dari 10⁴ yang berlebihan besarnya.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas cakupan terhadap Buku 26</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa batas cakupan terhadap Buku 26.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa teori aproksimasi Diophantine umum (Dirichlet/Hurwitz) dibahas di Buku 26.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa teori aproksimasi Diophantine umum (Dirichlet/Hurwitz) dibahas di Buku 26; Tetap kaitkan setiap contoh aproksimasi dengan nilai xₙ² − Dyₙ² = 1; waspadai: Membahas bilangan transenden e atau π dalam bab persamaan Pell.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 28 hanya membahas hampiran akar kuadrat yang muncul langsung sebagai rasio solusi persamaan Pell (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetap kaitkan setiap contoh aproksimasi dengan nilai xₙ² − Dyₙ² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio 97/56 untuk √3 selalu berasal dari pasangan bulat 97² − 3·56² = 1. Latihan: Sebutkan satu keunggulan rasio Pell dibanding desimal biasa saat menghitung dengan pecahan eksak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sesuai batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 28 kembali ke Buku 26.</p>
  <h4>Kesalahan umum</h4><p>Membahas bilangan transenden e atau π dalam bab persamaan Pell.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel solusi Pell</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi solusi fundamental (x₁, y₁) persamaan Pell x² − Dy² = 1 untuk D = 2 sampai D = 20.</p>

  <details>
  <summary><h3>A. Merumuskan kolom koefisien, p, dan solusi fundamental</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom koefisien, p, dan solusi fundamental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan struktur tabel acuan yang memuat seluruh informasi penting tiap nilai D.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan struktur tabel acuan yang memuat seluruh informasi penting tiap nilai D; Susun 5 kolom: D | p | Pell −1? | (x₁, y₁) | Cek x₁² − Dy₁²; waspadai: Lupa menyertakan kolom verifikasi sehingga salah salin mudah lolos.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel operasional Pell memuat nilai D, panjang periode p(√D), status Pell −1, dan pasangan (x₁, y₁) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 5 kolom: D | p | Pell −1? | (x₁, y₁) | Cek x₁² − Dy₁².</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: 7 | 4 | Tidak | (8, 3) | 64 − 63 = 1. Latihan: Rancang header tabel serupa untuk rentang D = 21 sampai D = 25.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Merangkum hasil Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan kolom verifikasi sehingga salah salin mudah lolos.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan kolom solusi dasar sebagai pasangan terurut rapi</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menuliskan kolom solusi dasar sebagai pasangan terurut rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan urutan (x₁, y₁) selalu menempatkan komponen besar x₁ di depan.</p>
  <h4>Poin bahasan</h4><p>Memastikan urutan (x₁, y₁) selalu menempatkan komponen besar x₁ di depan; Cek selalu x₁ lebih dari y₁ untuk seluruh D ≥ 2; waspadai: Menulis (2, 3) alih-alih (3, 2) untuk D = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi baku menulis (x₁, y₁) dengan x₁² − Dy₁² = 1 dan x₁, y₁ ∈ ℤ⁺ (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu x₁ lebih dari y₁ untuk seluruh D ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D=10 → (19, 6); D=11 → (10, 3); D=12 → (7, 2). Latihan: Tulis pasangan solusi fundamental untuk D = 14 dan D = 15.</p>
  <h4>Batas Cakupan</h4><p>Standar notasi seragam.</p>
  <h4>Keterkaitan</h4><p>Mencegah tertukarnya posisi x dan y.</p>
  <h4>Kesalahan umum</h4><p>Menulis (2, 3) alih-alih (3, 2) untuk D = 2.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap D = 2 sampai D = 10</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian lengkap D = 2 sampai D = 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan ketujuh bilangan non-kuadrat pertama lengkap dengan cek normanya.</p>
  <h4>Poin bahasan</h4><p>Menampilkan ketujuh bilangan non-kuadrat pertama lengkap dengan cek normanya; Verifikasi kembali bahwa p ganjil {2, 5, 10} semuanya memakai rumus kuadrat dari solusi −1; waspadai: Salah memasukkan (2, 1) sebagai solusi +1 untuk D = 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat sempurna 4 dan 9 dilewati karena hanya memiliki solusi trivial (±1, 0) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kembali bahwa p ganjil {2, 5, 10} semuanya memakai rumus kuadrat dari solusi −1.</p>
  <h4>Contoh &amp; latihan</h4><p>2→(3, 2); 3→(2, 1); 5→(9, 4); 6→(5, 2); 7→(8, 3); 8→(3, 1); 10→(19, 6). Latihan: Lengkapi baris D = 17, 18, 19, dan 20.</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan inti sepanjang buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan (2, 1) sebagai solusi +1 untuk D = 5.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai uji FPB dan digit akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil tabel memakai uji FPB dan digit akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit seluruh baris tabel secara cepat tanpa mengulang ekspansi pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Mengaudit seluruh baris tabel secara cepat tanpa mengulang ekspansi pecahan lanjut; Jalankan ketiga cek berurutan untuk tiap baris; waspadai: Hanya mengecek apakah x₁ lebih besar dari y₁ tanpa menguji x₁² − Dy₁² = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cek instan: x₁² − Dy₁² = 1, FPB(x₁, y₁) = 1, dan x₁ lebih dari y₁√D (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ketiga cek berurutan untuk tiap baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit baris D = 13: (649, 180) → 649 lebih dari 180√13 (≈649,00), FPB(649, 180) = 1, dan 649² − 13·180² = 1. Latihan: Audit klaim baris D = 19 → (170, 39).</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek apakah x₁ lebih besar dari y₁ tanpa menguji x₁² − Dy₁² = 1.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa solusi dasar keluarga m² ± 1 dan lonjakan D = 13, 19</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa solusi dasar keluarga m² ± 1 dan lonjakan D = 13, 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyoroti kontras ekstrem ukuran solusi antara D = 13 (649, 180) dan D = 15 (4, 1).</p>
  <h4>Poin bahasan</h4><p>Menyoroti kontras ekstrem ukuran solusi antara D = 13 (649, 180) dan D = 15 (4, 1); Bandingkan D = 13, 14, 15, 17, 19 dalam satu baris pengamatan; waspadai: Mengira semakin besar D maka solusi fundamental (x₁, y₁) pasti semakin besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluktuasi ukuran x₁ mengikuti panjang periode p(√D) dan besar suku-suku aᵢ di dalamnya (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan D = 13, 14, 15, 17, 19 dalam satu baris pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>13→(649, 180); 14→(15, 4); 15→(4, 1); 17→(33, 8); 19→(170, 39). Latihan: Sebutkan dua nilai D di rentang 2..20 dengan y₁ paling besar.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum bedah kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Persiapan penaksiran besar solusi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin besar D maka solusi fundamental (x₁, y₁) pasti semakin besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Pell</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling lazim dalam menyelesaikan persamaan Pell beserta langkah perbaikan konkret.</p>

  <details>
  <summary><h3>A. Memakai suku periode yang salah (indeks p bukan p − 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Memakai suku periode yang salah (indeks p bukan p − 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mengambil konvergen tepat pada suku 2a₀ menghasilkan angka jauh dari ±1.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa mengambil konvergen tepat pada suku 2a₀ menghasilkan angka jauh dari ±1; Selalu periksa ulang indeks 0 untuk a₀ sebelum memilih baris akhir; waspadai: Mengira p = 2 berarti mengambil konvergen ke-2 (indeks 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks konvergen solusi dasar selalu p − 1 (untuk p genap) atau 2p − 1 (untuk p ganjil), bukan indeks p (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa ulang indeks 0 untuk a₀ sebelum memilih baris akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √3 = [1; (1, 2)] (p = 2): indeks k=1 memberi 2/1 (+1, benar!); indeks k=2 memberi 5/3 (−2, salah!). Latihan: Perbaiki kesalahan indeks pada √7 yang mengambil 5/2 (k = 2) alih-alih 8/3 (k = 3).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan indeks nomor satu dalam metode pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke aturan indeks Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira p = 2 berarti mengambil konvergen ke-2 (indeks 2).</p>
  </details>

  <details>
  <summary><h3>B. Lupa syarat koefisien D bukan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Lupa syarat koefisien D bukan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak memasukkan D = 4, 9, 16, atau 25 ke algoritma Pell.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan dampak memasukkan D = 4, 9, 16, atau 25 ke algoritma Pell; Jalankan tes awal &#x27;if ⌊√D⌋² == D: hanya solusi trivial (±1, 0)&#x27;; waspadai: Memaksa menghitung ekspansi √16 lalu terhenti pada pembagian nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila D = m², persamaan (x − my)(x + my) = 1 memaksa y = 0 sehingga tidak ada solusi tak trivial (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan tes awal &#x27;if ⌊√D⌋² == D: hanya solusi trivial (±1, 0)&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari solusi tak trivial x² − 25y² = 1 adalah sia-sia karena (x − 5y)(x + 5y) = 1 hanya menghasilkan (±1, 0). Latihan: Sebutkan semua solusi bulat x² − 36y² = 1.</p>
  <h4>Batas Cakupan</h4><p>Cek awal wajib.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menghitung ekspansi √16 lalu terhenti pada pembagian nol.</p>
  </details>

  <details>
  <summary><h3>C. Salah membangun solusi kedua (x₂, y₂)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Salah membangun solusi kedua (x₂, y₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan umum mengira (2x₁, 2y₁) atau (x₁², y₁²) adalah solusi kedua.</p>
  <h4>Poin bahasan</h4><p>Meluruskan kesalahan umum mengira (2x₁, 2y₁) atau (x₁², y₁²) adalah solusi kedua; Gunakan rumus benar x₂ = 2x₁² − 1 dan y₂ = 2x₁y₁ lalu uji balik x₂² − Dy₂² = 1; waspadai: Mengalikan pasangan solusi secara skalar dengan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi kedua wajib dihitung dari (x₁ + y₁√D)² = (x₁² + Dy₁²) + 2x₁y₁√D (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus benar x₂ = 2x₁² − 1 dan y₂ = 2x₁y₁ lalu uji balik x₂² − Dy₂² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2 (3, 2): salah → (6, 4) memberi 36 − 32 = 4 ≠ 1; benar → (17, 12) memberi 289 − 288 = 1. Latihan: Perbaiki klaim solusi kedua D = 3 yang menulis (4, 2).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan paling sering saat membangun solusi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan pasangan solusi secara skalar dengan 2.</p>
  </details>

  <details>
  <summary><h3>D. Protokol tiga langkah memperbaiki solusi Pell salah</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Protokol tiga langkah memperbaiki solusi Pell salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan pelacakan: cek kuadrat D, cek tanda norma (+1 vs −1), dan cek indeks/rekursi.</p>
  <h4>Poin bahasan</h4><p>Menyusun urutan pelacakan: cek kuadrat D, cek tanda norma (+1 vs −1), dan cek indeks/rekursi; Jika hasil bernilai −1, kuadratkan! Jika bernilai ≠ ±1, periksa kembali tabel konvergen; waspadai: Mengulang dari nol padahal hanya lupa langkah pengkuadratan solusi −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagian besar error langsung terisolasi dalam satu menit dengan uji balik nilai norma dan modulo 10 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil bernilai −1, kuadratkan! Jika bernilai ≠ ±1, periksa kembali tabel konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mendapat (18, 5) pada D = 13 (norma −1), cukup kuadratkan menjadi (649, 180) untuk mendapat +1. Latihan: Apa perbaikan langsung jika seseorang mendapat (3, 1) pada x² − 10y² = 1?</p>
  <h4>Batas Cakupan</h4><p>Panduan debugging mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup celah error sebelum Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengulang dari nol padahal hanya lupa langkah pengkuadratan solusi −1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat log kesalahan tanda pada rekursi Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat log kesalahan tanda pada rekursi Chebyshev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan tanda minus pada rumus x_(n+1) = 2x₁·xₙ − x_(n−1).</p>
  <h4>Poin bahasan</h4><p>Mengingatkan tanda minus pada rumus x_(n+1) = 2x₁·xₙ − x_(n−1); Selalu cek ulang suku ketiga x₂ = 2x₁² − 1 sebelum meneruskan ke x₃; waspadai: Menghafal rumus rekursi tanpa memeriksa ulang x₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Menulis tanda tambah alih-alih kurang pada rekursi orde dua langsung membuat norma meledak keluar dari nilai 1 (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek ulang suku ketiga x₂ = 2x₁² − 1 sebelum meneruskan ke x₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3 (2x₁ = 4), salah tulis 4·2 + 1 = 9 memberi 81 − 48 = 33 ≠ 1; benar 4·2 − 1 = 7 memberi 49 − 48 = 1. Latihan: Verifikasi x₃ pada D = 6 dengan tanda kurang yang benar.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum latihan intensif Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mencegah error pada latihan rekursi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus rekursi tanpa memeriksa ulang x₂.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan solusi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terstruktur untuk menemukan solusi fundamental pada koefisien kecil, sedang, dan campuran.</p>

  <details>
  <summary><h3>A. Soal solusi dasar koefisien kecil (D = 5, 6, 8, 10)</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal solusi dasar koefisien kecil (D = 5, 6, 8, 10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih peralihan cepat antara p = 1 (ganjil) dan p = 2 (genap).</p>
  <h4>Poin bahasan</h4><p>Melatih peralihan cepat antara p = 1 (ganjil) dan p = 2 (genap); Tentukan solusi fundamental lalu uji balik x₁² − Dy₁² = 1; waspadai: Lupa mengkuadratkan (3, 1) pada D = 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien kecil ini menguji penerapan rumus keluarga serta jalan pintas pengkuadratan (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan solusi fundamental lalu uji balik x₁² − Dy₁² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Acuan: D=5→(9, 4); D=6→(5, 2); D=8→(3, 1); D=10→(19, 6). Latihan: Tunjukkan langkah lengkap menemukan solusi fundamental D = 10 dari √10 = [3; (6)].</p>
  <h4>Batas Cakupan</h4><p>Rentang D ≤ 10.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan (3, 1) pada D = 10.</p>
  </details>

  <details>
  <summary><h3>B. Soal solusi dasar koefisien sedang (D = 11, 12, 14, 15)</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal solusi dasar koefisien sedang (D = 11, 12, 14, 15).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketelitian pada D = 11, 12, 14, dan 15.</p>
  <h4>Poin bahasan</h4><p>Melatih ketelitian pada D = 11, 12, 14, dan 15; Hitung ekspansi √D hingga 2a₀, lalu hitung konvergen hingga indeks p − 1; waspadai: Mengira D = 12 perlu langkah panjang padahal √12 = [3; (2, 6)] hanya p = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh keempat koefisien ini berperiode genap sehingga solusi dasar langsung ada di p_(p−1)/q_(p−1) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ekspansi √D hingga 2a₀, lalu hitung konvergen hingga indeks p − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Acuan: D=11→(10, 3); D=12→(7, 2); D=14→(15, 4); D=15→(4, 1). Latihan: Susun tabel konvergen lengkap untuk D = 11 dan D = 12.</p>
  <h4>Batas Cakupan</h4><p>Rentang 11 ≤ D ≤ 15.</p>
  <h4>Keterkaitan</h4><p>Memperluas variasi latihan di luar D ≤ 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira D = 12 perlu langkah panjang padahal √12 = [3; (2, 6)] hanya p = 2.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran termasuk D = 21 dan D = 22</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran termasuk D = 21 dan D = 22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan aritmetika pada dua koefisien berperiode p = 6.</p>
  <h4>Poin bahasan</h4><p>Menguji ketahanan aritmetika pada dua koefisien berperiode p = 6; Gunakan cek palindrom pada ekspansi sebelum menghitung konvergen; waspadai: Salah menyalin satu suku tengah pada periode p = 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada D = 21 dan D = 22, solusi fundamental mulai bernilai dua dan tiga digit (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cek palindrom pada ekspansi sebelum menghitung konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Acuan: D=21 ([4; (1,1,2,1,1,8)]) → (55, 12); D=22 ([4; (1,2,4,2,1,8)]) → (197, 42). Latihan: Verifikasi 55² − 21·12² dan 197² − 22·42².</p>
  <h4>Batas Cakupan</h4><p>Latihan lanjutan berperiode p = 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali tabel periode Buku 27 Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin satu suku tengah pada periode p = 6.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci cek silang</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan kunci cek silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan tabel ringkas berisi pasangan solusi dan hasil selisih kuadrat untuk soal A–C.</p>
  <h4>Poin bahasan</h4><p>Menyediakan tabel ringkas berisi pasangan solusi dan hasil selisih kuadrat untuk soal A–C; Cocokkan jawaban Anda secara bertahap mulai dari y₁; waspadai: Melewatkan pemeriksaan selisih kuadrat pada bilangan tiga digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kunci wajib lulus tiga tes: selisih tepat 1, FPB = 1, dan nilai positif terkecil (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jawaban Anda secara bertahap mulai dari y₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek D = 21: 55² = 3.025, 21·144 = 3.024, selisih 1! Cek D = 22: 197² = 38.809, 22·1.764 = 38.808, selisih 1! Latihan: Lakukan cek serupa pada D = 23 → (24, 5).</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemeriksaan selisih kuadrat pada bilangan tiga digit.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan Pell untuk target y₁ spesifik</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menyusun persamaan Pell untuk target y₁ spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat persamaan Pell sederhana dari bentuk m² − 1 dan m² + 1.</p>
  <h4>Poin bahasan</h4><p>Membuat persamaan Pell sederhana dari bentuk m² − 1 dan m² + 1; Substitusikan m sesuai permintaan soal untuk langsung membentuk D; waspadai: Mengira ada nilai D lain selain D = 99 yang memiliki solusi (10, 1), padahal substitusi langsung 10² − D·1² = 1 memaksa D = 99 tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang m ≥ 2, D = m² − 1 menjamin solusi fundamental tepat (m, 1) (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan m sesuai permintaan soal untuk langsung membentuk D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 6: D = 35 memberi x² − 35y² = 1 dengan solusi fundamental (6, 1). Untuk m = 7: D = 48 memberi (7, 1). Latihan: Buat satu persamaan Pell yang memiliki solusi fundamental (10, 1).</p>
  <h4>Batas Cakupan</h4><p>Latihan konstruksi balik persamaan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam rumus keluarga Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira ada nilai D lain selain D = 99 yang memiliki solusi (10, 1), padahal substitusi langsung 10² − D·1² = 1 memaksa D = 99 tunggal.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa solusi dasar terhadap batas y₁ ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa solusi dasar terhadap batas y₁ ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada solusi trivial yang terselip dan tidak ada faktor kuadrat tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada solusi trivial yang terselip dan tidak ada faktor kuadrat tersembunyi; Hitung (x₁² − 1) / D lalu pastikan sama dengan y₁²; waspadai: Salah membagi x₁² − 1 oleh D sehingga memperoleh hasil pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ulang apakah x₁² − 1 habis dibagi D dan hasil baginya benar berupa kuadrat sempurna (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (x₁² − 1) / D lalu pastikan sama dengan y₁².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 22 (197, 42): (197² − 1)/22 = 38.808/22 = 1.764 = 42². Sah! Latihan: Cek ulang (x₁² − 1)/D untuk D = 14 (15, 4).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan rekursi Bab 14.</p>
  <h4>Keterkaitan</h4><p>Metode verifikasi alternatif yang sangat cepat.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi x₁² − 1 oleh D sehingga memperoleh hasil pecahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan solusi lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembangunan solusi kedua, ketiga, dan keempat serta pemeriksaan keabsahan pasangan solusi besar.</p>

  <details>
  <summary><h3>A. Soal rekursi membangun (x₂, y₂) dan (x₃, y₃)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal rekursi membangun (x₂, y₂) dan (x₃, y₃).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung solusi ke-2 dan ke-3 dari solusi fundamental memakai rekursi Chebyshev.</p>
  <h4>Poin bahasan</h4><p>Menghitung solusi ke-2 dan ke-3 dari solusi fundamental memakai rekursi Chebyshev; Catat x₀ = 1, y₀ = 0 pada baris paling atas agar tidak salah rumus; waspadai: Lupa mengganti pengali 2x₁ saat berpindah dari D = 8 ke D = 11.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan x_(n+1) = 2x₁·xₙ − x_(n−1) dan y_(n+1) = 2x₁·yₙ − y_(n−1) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat x₀ = 1, y₀ = 0 pada baris paling atas agar tidak salah rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 8 (x₁=3, y₁=1, 2x₁=6): (x₂, y₂) = (17, 6), (x₃, y₃) = (99, 35). Latihan: Hitung (x₂, y₂) dan (x₃, y₃) untuk D = 11 dari (10, 3).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan hitung berulang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.B secara mandiri.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti pengali 2x₁ saat berpindah dari D = 8 ke D = 11.</p>
  </details>

  <details>
  <summary><h3>B. Soal pemeriksaan apakah pasangan besar benar solusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal pemeriksaan apakah pasangan besar benar solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji klaim pasangan bilangan tiga digit dengan kombinasi cek modulo dan perkalian penuh.</p>
  <h4>Poin bahasan</h4><p>Menguji klaim pasangan bilangan tiga digit dengan kombinasi cek modulo dan perkalian penuh; Lakukan uji digit akhir lebih dulu sebelum mengalikan penuh; waspadai: Hanya mengecek digit satuan sehingga lolos pada pasangan salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (x, y) adalah solusi sah hanya bila x² − Dy² = 1 dan FPB(x, y) = 1 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji digit akhir lebih dulu sebelum mengalikan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (99, 70) pada D = 2: 99² = 9.801, 2·70² = 9.800, selisih 1 (sah!). Uji (98, 70): genap-genap langsung gugur! Latihan: Uji klaim (199, 115) pada D = 3 dan (15, 4) pada D = 14.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit solusi besar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan filter paritas Bab 7.D dan cek penuh.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek digit satuan sehingga lolos pada pasangan salah.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran solusi Pell negatif dan positif</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran solusi Pell negatif dan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan solusi −1 kedua sekaligus solusi +1 kedua untuk D = 2 dan D = 5.</p>
  <h4>Poin bahasan</h4><p>Menentukan solusi −1 kedua sekaligus solusi +1 kedua untuk D = 2 dan D = 5; Urutkan pangkat u₀¹, u₀², u₀³, u₀⁴ dan beri label tanda normanya bergantian; waspadai: Tertukar menempatkan indeks genap pada persamaan −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari u₀ ber-norma −1, pangkat ganjil memberi −1 sedangkan pangkat genap memberi +1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan pangkat u₀¹, u₀², u₀³, u₀⁴ dan beri label tanda normanya bergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 5 (u₀ = 2 + √5): n=1 (2,1)[−1]; n=2 (9,4)[+1]; n=3 (38,17)[−1]; n=4 (161,72)[+1]. Latihan: Lengkapi pangkat 1 sampai 4 untuk u₀ = 3 + √10 pada D = 10.</p>
  <h4>Batas Cakupan</h4><p>Mengintegrasikan kembali Bab 8.A.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesatuan solusi +1 dan −1 dalam satu barisan.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menempatkan indeks genap pada persamaan −1.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi rasio pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan verifikasi rasio pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio x_(n+1)/xₙ terhadap nilai teoretis 2x₁.</p>
  <h4>Poin bahasan</h4><p>Membandingkan rasio x_(n+1)/xₙ terhadap nilai teoretis 2x₁; Bagi x₃ dengan x₂; jika jauh dari 2x₁, pasti ada salah hitung; waspadai: Mengira rasio tepat sama dengan 2x₁ tanpa memperhitungkan −x_(n−1)/xₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2, rasio x_(n+1)/xₙ selalu sangat dekat dengan 2x₁ sebagai uji cepat anti-error (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi x₃ dengan x₂; jika jauh dari 2x₁, pasti ada salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 11 (x₁=10, 2x₁=20): x₂=199, x₃=3.970; rasio 3.970/199 = 19,95 ≈ 20! Latihan: Cek rasio x₃/x₂ terhadap 2x₁ pada D = 8.</p>
  <h4>Batas Cakupan</h4><p>Alat audit cepat solusi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio tepat sama dengan 2x₁ tanpa memperhitungkan −x_(n−1)/xₙ.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi invers dengan matriks A⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa konsistensi invers dengan matriks A⁻¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek bahwa mengalikan (xₙ, yₙ) dengan [[x₁, −Dy₁], [−y₁, x₁]] tepat mundur kembali ke (x_(n−1), y_(n−1)).</p>
  <h4>Poin bahasan</h4><p>Mengecek bahwa mengalikan (xₙ, yₙ) dengan [[x₁, −Dy₁], [−y₁, x₁]] tepat mundur kembali ke (x_(n−1), y_(n−1)); Hitung x_prev = x₁·xₙ − D·y₁·yₙ dan y_prev = x₁·yₙ − y₁·xₙ; waspadai: Salah tanda saat menyusun matriks invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Invers matriks Pell berdeterminan 1 diperoleh langsung dengan membalik tanda elemen luar diagonal (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x_prev = x₁·xₙ − D·y₁·yₙ dan y_prev = x₁·yₙ − y₁·xₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Mundur dari (127, 48) pada D = 7 (8, 3): x = 8·127 − 7·3·48 = 1.016 − 1.008 = 8, y = 8·48 − 3·127 = 384 − 381 = 3! Latihan: Mundur satu langkah dari (99, 70) pada D = 2.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat dapat dibalik dari rekursi Pell.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat menyusun matriks invers.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita ukuran panjang bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan Pell pada masalah klasik seperti bilangan segitiga-kuadrat dan susunan barisan persegi.</p>

  <details>
  <summary><h3>A. Membaca masalah bilangan segitiga yang juga kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca masalah bilangan segitiga yang juga kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan persamaan n(n+1)/2 = m² menjadi bentuk baku persamaan Pell.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan persamaan n(n+1)/2 = m² menjadi bentuk baku persamaan Pell; Tetapkan substitusi x = 2n + 1 dan y = m; waspadai: Lupa mengalikan 8 sebelum melengkapi kuadrat (2n + 1)².</p>
  <h4>Definisi &amp; notasi</h4><p>Kalikan kedua ruas dengan 8 lalu tambah 1 menjadi (2n + 1)² − 8·m² = 1 — tepat persamaan Pell dengan D = 8! (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan substitusi x = 2n + 1 dan y = m.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan x² − 8y² = 1 mengubah persoalan dua variabel tak linier menjadi pencarian solusi Pell standar. Latihan: Tunjukkan bahwa setiap nilai x ganjil positif dari x² − 8y² = 1 selalu menghasilkan n = (x − 1)/2 bulat.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi klasik paling terkenal dari persamaan Pell.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan penyusunan model Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 8 sebelum melengkapi kuadrat (2n + 1)².</p>
  </details>

  <details>
  <summary><h3>B. Menyusun persamaan Pell dan menyelesaikan empat solusi pertama</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Menyusun persamaan Pell dan menyelesaikan empat solusi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung empat pasangan bilangan segitiga-kuadrat pertama dari solusi D = 8.</p>
  <h4>Poin bahasan</h4><p>Menghitung empat pasangan bilangan segitiga-kuadrat pertama dari solusi D = 8; Kembalikan ke variabel asli memakai n = (x − 1)/2 dan m = y; waspadai: Melaporkan (x, y) = (17, 6) langsung tanpa mengembalikan x ke n = (17−1)/2 = 8.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari x₁ = 3, y₁ = 1 (2x₁ = 6), rekursi menghasilkan (3,1), (17,6), (99,35), (577,204) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kembalikan ke variabel asli memakai n = (x − 1)/2 dan m = y.</p>
  <h4>Contoh &amp; latihan</h4><p>n=1, m=1 (nilai 1); n=8, m=6 (8·9/2 = 36 = 6²); n=49, m=35 (49·50/2 = 1.225 = 35²); n=288, m=204 (41.616 = 204²). Latihan: Verifikasi nilai segitiga ke-49 dan kuadrat 35².</p>
  <h4>Batas Cakupan</h4><p>Contoh terpadu lengkap dari model hingga jawaban akhir.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung rekursi Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan (x, y) = (17, 6) langsung tanpa mengembalikan x ke n = (17−1)/2 = 8.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung contoh variasi soal panjang sisi taman</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menghitung contoh variasi soal panjang sisi taman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan syarat &#x27;luas persegi besar lebih 1 m² dari 3 kali luas persegi kecil&#x27;.</p>
  <h4>Poin bahasan</h4><p>Memodelkan syarat &#x27;luas persegi besar lebih 1 m² dari 3 kali luas persegi kecil&#x27;; Selesaikan (xₙ, yₙ) lalu saring solusi yang memenuhi rentang ukuran nyata (misal y lebih dari 10 m); waspadai: Lupa menyertakan satuan meter pada jawaban akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan x² = 3y² + 1 langsung berupa persamaan Pell D = 3 (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan (xₙ, yₙ) lalu saring solusi yang memenuhi rentang ukuran nyata (misal y lebih dari 10 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 3, solusi positif adalah (2, 1), (7, 4), (26, 15), (97, 56); pilihan terkecil dengan sisi kecil y lebih dari 10 m adalah x = 26 m dan y = 15 m. Latihan: Cek luas keduanya (676 vs 3·225 = 675).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi satuan panjang dan luas.</p>
  <h4>Keterkaitan</h4><p>Melatih pembacaan kendala batas ukuran.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan satuan meter pada jawaban akhir.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kewajaran solusi kontekstual</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Menyimpulkan kewajaran solusi kontekstual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh solusi negatif dan trivial (y = 0) dibuang karena panjang sisi wajib positif.</p>
  <h4>Poin bahasan</h4><p>Memastikan seluruh solusi negatif dan trivial (y = 0) dibuang karena panjang sisi wajib positif; Uji balik ke kalimat soal asli (bukan hanya ke persamaan hasil transformasi); waspadai: Menerima n = 0 atau m = −6 sebagai panjang fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Persoalan geometri mewajibkan x lebih dari 0 dan y lebih dari 0 sehingga hanya cabang kuadran pertama yang diterima (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik ke kalimat soal asli (bukan hanya ke persamaan hasil transformasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal segitiga-kuadrat, x = 1, y = 0 menghasilkan n = 0 yang tidak dianggap persegi positif; solusi bermakna pertama adalah 1 = 1² dan 36 = 6². Latihan: Pilih solusi bermakna pertama dengan lebih dari 1.000 ubin.</p>
  <h4>Batas Cakupan</h4><p>Standar pemeriksaan konteks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil numerik ke laporan akhir.</p>
  <h4>Kesalahan umum</h4><p>Menerima n = 0 atau m = −6 sebagai panjang fisik.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat varian masalah nomor rumah Ramanujan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat varian masalah nomor rumah Ramanujan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal kaitan soal terkenal &#x27;jumlah nomor rumah di kiri = jumlah di kanan&#x27; dengan x² − 8y² = 1.</p>
  <h4>Poin bahasan</h4><p>Mengenal kaitan soal terkenal &#x27;jumlah nomor rumah di kiri = jumlah di kanan&#x27; dengan x² − 8y² = 1; Gunakan pasangan (x, y) dari subbab B dengan n = (x − 1)/2 dan k = y; waspadai: Mengira ada banyak solusi berbeda di antara 50 dan 500.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan 1 + … + (k − 1) = (k + 1) + … + n setara dengan n(n+1)/2 = k², kembali tepat ke Pell D = 8 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan (x, y) dari subbab B dengan n = (x − 1)/2 dan k = y.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jalan berpanjang 50 ≤ n ≤ 500 rumah, solusi uniknya adalah n = 288 rumah dan nomor rumah k = 204! (cek: jumlah 1..203 = 20.706 = jumlah 205..288). Latihan: Verifikasi kasus kecil n = 8 rumah, k = 6.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 15 sebelum penaksiran ukuran solusi Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kisah klasik matematika dengan teori Pell.</p>
  <h4>Kesalahan umum</h4><p>Mengira ada banyak solusi berbeda di antara 50 dan 500.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir besar solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa ukuran solusi fundamental (x₁, y₁) dapat melompat sangat drastis untuk nilai D tertentu dan cara menaksir skalanya.</p>

  <details>
  <summary><h3>A. Membandingkan D = 13 vs D = 14 vs D = 15</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Membandingkan D = 13 vs D = 14 vs D = 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati lompatan besar solusi fundamental pada tiga bilangan bulat berurutan.</p>
  <h4>Poin bahasan</h4><p>Mengamati lompatan besar solusi fundamental pada tiga bilangan bulat berurutan; Periksa faktor prima mod 4 dan panjang periode sebelum menaksir besar x₁; waspadai: Mengira x₁ selalu naik berurutan seiring naiknya nilai D.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai D = 13 (p = 5) memberi x₁ = 649, sementara D = 14 (p = 4) hanya x₁ = 15 dan D = 15 (p = 2) hanya x₁ = 4 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa faktor prima mod 4 dan panjang periode sebelum menaksir besar x₁.</p>
  <h4>Contoh &amp; latihan</h4><p>D=13 (649) lebih dari 160× lebih besar dari D=15 (4) meski nilai D-nya lebih kecil! Latihan: Bandingkan besar x₁ pada D = 17, 18, dan 19.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan empiris dasar sensitivitas ukuran solusi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira x₁ selalu naik berurutan seiring naiknya nilai D.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran batas atas klasik x₁</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran batas atas klasik x₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa solusi fundamental dapat mencapai orde eksponensial e^(√D · ln D).</p>
  <h4>Poin bahasan</h4><p>Menyadari bahwa solusi fundamental dapat mencapai orde eksponensial e^(√D · ln D); Jangan heran atau buru-buru menyimpulkan salah jika D sekitar 20–60 menghasilkan solusi 3–10 digit; waspadai: Menghentikan perhitungan D = 61 di 4 digit karena mengira sudah terlalu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Salah satu kasus terkenal kecil adalah D = 61 dengan solusi fundamental 10 digit: x₁ = 1.766.319.049 dan y₁ = 226.153.980 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan heran atau buru-buru menyimpulkan salah jika D sekitar 20–60 menghasilkan solusi 3–10 digit.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan D = 60 (p = 2, solusi (31, 4)) vs D = 61 (p = 11 ganjil, solusi 10 digit!). Latihan: Jelaskan mengapa D = 61 menjadi contoh terkenal dalam sejarah matematika.</p>
  <h4>Batas Cakupan</h4><p>Wawasan historis dan kewajaran komputasi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kepanikan saat solusi manual melompat besar.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan D = 61 di 4 digit karena mengira sudah terlalu besar.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan pengaruh paritas periode p terhadap lonjakan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan pengaruh paritas periode p terhadap lonjakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa periode p ganjil menggandakan logaritma ukuran solusi karena langkah pengkuadratan.</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa periode p ganjil menggandakan logaritma ukuran solusi karena langkah pengkuadratan; Hitung jumlah digit u₀ dahulu, lalu kalikan 2 untuk menaksir jumlah digit x₁; waspadai: Mengira pengkuadratan hanya menambah 1 digit angka.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x₁ = 2u₀² + 1 ketika p ganjil, ukuran digit x₁ melompat menjadi dua kali lipat ukuran digit solusi −1 (u₀) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah digit u₀ dahulu, lalu kalikan 2 untuk menaksir jumlah digit x₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 13: u₀ = 18 (2 digit) → x₁ = 649 (3 digit, mendekati 2×18² = 648). Pada D = 61: u₀ ≈ 2,97×10⁴ (5 digit) → x₁ ≈ 1,77×10⁹ (10 digit!). Latihan: Taksir kasar x₁ bila sebuah D berperiode ganjil memiliki u₀ = 50.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kuantitatif sederhana lonjakan Pell ganjil.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung kasus D = 13 dan D = 61.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengkuadratan hanya menambah 1 digit angka.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan pertumbuhan log(xₙ) = n · log(x₁)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat hubungan pertumbuhan log(xₙ) = n · log(x₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir jumlah digit solusi ke-n tanpa harus mengalikan semua digit penuh.</p>
  <h4>Poin bahasan</h4><p>Menaksir jumlah digit solusi ke-n tanpa harus mengalikan semua digit penuh; Gunakan log₁₀(xₙ) ≈ n·log₁₀(2x₁) − 0,3; waspadai: Menyimpan solusi x₁₀ atau x₂₀ ke tipe bilangan bulat 32-bit standar (rentan overflow!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena xₙ ≈ ½(2x₁)ⁿ, jumlah digit desimal xₙ naik hampir linear sebesar log₁₀(2x₁) tiap kenaikan n (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan log₁₀(xₙ) ≈ n·log₁₀(2x₁) − 0,3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 7 (2x₁ = 16, log₁₀16 ≈ 1,20): pada n = 10 diperkirakan sekitar 12 digit (nilai aktual x₁₀ memang 12 digit!). Latihan: Taksir berapa digit x₅ untuk D = 3 (2x₁ = 4).</p>
  <h4>Batas Cakupan</h4><p>Berguna saat merencanakan ruang kertas atau tipe data komputasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan solusi x₁₀ atau x₂₀ ke tipe bilangan bulat 32-bit standar (rentan overflow!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menaksir cepat apakah x₁ kecil atau besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan menaksir cepat apakah x₁ kecil atau besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring D = 24, 25, 26, 27, 29, 30 sebelum menghitung penuh.</p>
  <h4>Poin bahasan</h4><p>Menyaring D = 24, 25, 26, 27, 29, 30 sebelum menghitung penuh; Kelompokkan menjadi &#x27;kecil (≤ 2 digit)&#x27; vs &#x27;besar (≥ 3 digit)&#x27; berdasarkan jarak dari m²; waspadai: Mengira semua bilangan ganjil di sekitar 25 memiliki solusi kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk m² − 1 dan m² + 1 selalu memberi solusi kecil; D prima ≡ 1 (mod 4) jauh dari kuadrat berpotensi memberi solusi besar (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan menjadi &#x27;kecil (≤ 2 digit)&#x27; vs &#x27;besar (≥ 3 digit)&#x27; berdasarkan jarak dari m².</p>
  <h4>Contoh &amp; latihan</h4><p>24(5²−1→5,1 kecil), 26(5²+1→51,10 kecil), 27(5²+2→26,5 kecil), 29(prima≡1 mod 4→besar, p=5!). Latihan: Tentukan tanpa menghitung mana yang punya solusi lebih kecil antara D = 35 dan D = 29.</p>
  <h4>Batas Cakupan</h4><p>Melatih intuisi sebelum perhitungan tabel.</p>
  <h4>Keterkaitan</h4><p>Mengantar perbandingan aproksimasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan ganjil di sekitar 25 memiliki solusi kecil.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bahwa x₁² − Dy₁² tetap persis 1 meski x₁ besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa bahwa x₁² − Dy₁² tetap persis 1 meski x₁ besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari betapa tajamnya pembatalan angka raksasa x₁² dan D·y₁² yang berselisih tepat 1.</p>
  <h4>Poin bahasan</h4><p>Menyadari betapa tajamnya pembatalan angka raksasa x₁² dan D·y₁² yang berselisih tepat 1; Jangan pernah membulatkan x₁ atau y₁ dalam perhitungan integer eksak; waspadai: Menggunakan tipe float biasa (presisi terbatas) untuk memeriksa solusi Pell lebih dari 10⁸.</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun x₁² dan Dy₁² mencapai ratusan ribu atau jutaan, pembatalan sempurna menyisakan selisih tepat 1 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah membulatkan x₁ atau y₁ dalam perhitungan integer eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 13: 649² = 421.201 dan 13·180² = 421.200 — keduanya 6 digit namun berselisih tepat 1! Latihan: Cek selisih 170² dan 19·39² pada D = 19.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum perbandingan aproksimasi Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perlunya aritmetika bilangan bulat eksak.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tipe float biasa (presisi terbatas) untuk memeriksa solusi Pell lebih dari 10⁸.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pell dan aproksimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan ketelitian hampiran √D dari barisan Pell terhadap hampiran desimal baku dan konvergen pecahan lanjut umum.</p>

  <details>
  <summary><h3>A. Membandingkan galat rasio Pell vs desimal berpenyebut 100</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Membandingkan galat rasio Pell vs desimal berpenyebut 100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa pecahan Pell jauh lebih ringkas untuk ketelitian yang sama.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa pecahan Pell jauh lebih ringkas untuk ketelitian yang sama; Pilih pasangan dengan penyebut ≤ 100 lalu bandingkan galat absolutnya terhadap pembulatan 2 desimal; waspadai: Mengira pecahan desimal 141/100 selalu optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Pell memiliki galat kurang dari 1/(2√D·y²) dibanding galat pembulatan desimal biasa sebesar 1/(2·10ᵏ) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pasangan dengan penyebut ≤ 100 lalu bandingkan galat absolutnya terhadap pembulatan 2 desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √2: desimal 141/100 (q=100) galat 0,00421; Pell 99/70 (q=70 lebih kecil!) galat hanya 0,000072 (58× lebih akurat!). Latihan: Bandingkan 173/100 vs Pell 97/56 untuk √3.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kuantitatif langsung.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 10.A–C.</p>
  <h4>Kesalahan umum</h4><p>Mengira pecahan desimal 141/100 selalu optimal.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa mengapa setiap rasio Pell lolos batas Hurwitz</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa mengapa setiap rasio Pell lolos batas Hurwitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek ketaksamaan |x/y − √D| kurang dari 1/(√5·y²) untuk solusi Pell.</p>
  <h4>Poin bahasan</h4><p>Mengecek ketaksamaan |x/y − √D| kurang dari 1/(√5·y²) untuk solusi Pell; Bandingkan nilai konstanta penyebut 2√D terhadap √5 ≈ 2,236; waspadai: Salah menyatakan batas Hurwitz lebih ketat daripada 1/(2√D·y²) untuk D ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh D ≥ 2 berlaku 2√D ≥ 2√2 ≈ 2,828 lebih dari √5 ≈ 2,236, sehingga setiap solusi Pell otomatis memenuhi batas tajam Teorema Hurwitz (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai konstanta penyebut 2√D terhadap √5 ≈ 2,236.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2: 2√2 = 2,828 lebih dari 2,236; pada D = 7: 2√7 = 5,292 lebih dari 2,236 — makin besar D, makin tajam hampiran Pell! Latihan: Hitung perbandingan 2√D / √5 untuk D = 5.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Pell dengan teorema puncak aproksimasi Buku 26.</p>
  <h4>Keterkaitan</h4><p>Membangun keterkaitan lintas buku di rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Salah menyatakan batas Hurwitz lebih ketat daripada 1/(2√D·y²) untuk D ≥ 2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan trade-off antara langkah Newton dan rekursi Pell</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan trade-off antara langkah Newton dan rekursi Pell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan kuadratik Newton (n → 2n) vs kecepatan linear-eksponensial rekursi Pell (n → n + 1).</p>
  <h4>Poin bahasan</h4><p>Membandingkan kecepatan kuadratik Newton (n → 2n) vs kecepatan linear-eksponensial rekursi Pell (n → n + 1); Pilih Newton bila hanya butuh ketelitian desimal sangat tinggi dalam sedikit langkah; waspadai: Mengira metode Newton lebih hemat bila soal meminta semua solusi berurutan n = 1, 2, 3, 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi Pell menghasilkan seluruh suku berurutan (cocok untuk tabel lengkap), sementara Newton melompat cepat ke pangkat dua n = 1, 2, 4, 8 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Newton bila hanya butuh ketelitian desimal sangat tinggi dalam sedikit langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 2, tiga langkah Newton dari 3/2 langsung mencapai indeks n = 8 (penyebut y₈ = 470.832, akurat 11–12 digit!). Latihan: Jelaskan kapan rekursi Pell lebih baik daripada metode Newton.</p>
  <h4>Batas Cakupan</h4><p>Analisis perbandingan praktis dua metode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi temuan Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode Newton lebih hemat bila soal meminta semua solusi berurutan n = 1, 2, 3, 4.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat aplikasi aproksimasi Pell pada geometri dan arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat aplikasi aproksimasi Pell pada geometri dan arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat pemakaian rasio 17/12 dan 99/70 dalam memodelkan diagonal persegi berskala bulat.</p>
  <h4>Poin bahasan</h4><p>Melihat pemakaian rasio 17/12 dan 99/70 dalam memodelkan diagonal persegi berskala bulat; Bentuk tiga sisi (y, y, x) lalu hitung |x² − (y² + y²)| = 1; waspadai: Menyebut (12, 12, 17) sebagai tripel Pythagoras eksak (padahal berselisih 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Pell x² − 2y² = ±1 membentuk segitiga siku-siku hampir sama kaki (y, y, x) dengan sisi miring meleset tepat 1 dari diagonal kuadrat (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tiga sisi (y, y, x) lalu hitung |x² − (y² + y²)| = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga (12, 12, 17): 12² + 12² = 288 vs 17² = 289 (hampir siku-siku sempurna!). Segitiga (70, 70, 99): 9.800 vs 9.801. Latihan: Cek segitiga hampir siku-siku (29, 29, 41) dari Pell negatif D = 2.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi geometris visual menyenangkan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian aproksimasi sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyebut (12, 12, 17) sebagai tripel Pythagoras eksak (padahal berselisih 1).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ulang konsistensi seluruh angka galat</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa ulang konsistensi seluruh angka galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perhitungan galat |x/y − √D| memakai nilai √D minimal 6 digit di belakang koma.</p>
  <h4>Poin bahasan</h4><p>Memastikan perhitungan galat |x/y − √D| memakai nilai √D minimal 6 digit di belakang koma; Gunakan rumus eksak 1/(y(x + y√D)) yang jauh lebih tahan galat pembatalan; waspadai: Membulatkan √2 ke 1,41 saat menguji 99/70 (1,4143).</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi pecahan sangat akurat dengan √D yang dibulatkan 2 desimal justru menghasilkan angka galat palsu (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus eksak 1/(y(x + y√D)) yang jauh lebih tahan galat pembatalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menghitung 99/70 − √2 memakai √2 ≈ 1,4142136, rumus 1/(70·(99 + 70√2)) langsung memberi 0,00007215 tanpa kehilangan digit penting. Latihan: Hitung galat 26/15 − √3 memakai rumus bebas pembatalan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur numerik stabil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum kajian kasus daftar solusi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan √2 ke 1,41 saat menguji 99/70 (1,4143).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus daftar solusi Pell untuk beberapa koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum, memverifikasi silang, dan melaporkan daftar lengkap solusi fundamental &amp; solusi kedua untuk lima koefisien utama D ∈ {2, 3, 5, 7, 13}.</p>

  <details>
  <summary><h3>A. Membaca data lima koefisien pilihan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data lima koefisien pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan memilih D = 2, 3, 5, 7, dan 13 sebagai wakil lengkap semua pola Pell.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan alasan memilih D = 2, 3, 5, 7, dan 13 sebagai wakil lengkap semua pola Pell; Catat nilai D, panjang periode p dari Buku 27, serta status eksistensi solusi −1; waspadai: Lupa memisahkan kasus periode ganjil vs genap sejak awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelima nilai mewakili p = 1 (D=2, 5), p = 2 (D=3), p = 4 (D=7), dan p = 5 ganjil besar (D=13) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai D, panjang periode p dari Buku 27, serta status eksistensi solusi −1.</p>
  <h4>Contoh &amp; latihan</h4><p>D ∈ {2, 5, 13} berperiode ganjil (punya solusi −1), sedangkan D ∈ {3, 7} berperiode genap (tidak punya solusi −1). Latihan: Sebutkan berapa bilangan di antara kelima data ini yang merupakan bilangan prima.</p>
  <h4>Batas Cakupan</h4><p>Lingkup tetap lima koefisien representatif.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian perbandingan Buku 27 dan Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kasus periode ganjil vs genap sejak awal.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung solusi fundamental dan solusi kedua masing-masing</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung solusi fundamental dan solusi kedua masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan (x₁, y₁) dan (x₂, y₂) lengkap beserta uji x² − Dy² = 1.</p>
  <h4>Poin bahasan</h4><p>Menurunkan (x₁, y₁) dan (x₂, y₂) lengkap beserta uji x² − Dy² = 1; Pastikan setiap pasangan lolos uji selisih kuadrat tepat 1; waspadai: Salah menyalin angka y₂ = 2·649·180 = 233.640 menjadi 233.460.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan x₂ = 2x₁² − 1 dan y₂ = 2x₁y₁ untuk seluruh lima koefisien (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap pasangan lolos uji selisih kuadrat tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>D=2: (3, 2), (17, 12) | D=3: (2, 1), (7, 4) | D=5: (9, 4), (161, 72) | D=7: (8, 3), (127, 48) | D=13: (649, 180), (842401, 233640). Latihan: Verifikasi secara penuh x₂ = 2·649² − 1 pada D = 13.</p>
  <h4>Batas Cakupan</h4><p>Seluruh 10 pasangan solusi terverifikasi eksak.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Bab 3, 4, 5, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin angka y₂ = 2·649·180 = 233.640 menjadi 233.460.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan perbandingan ukuran dan galat hampiran</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan perbandingan ukuran dan galat hampiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan ukuran x₁ terhadap ketelitian hampiran √D di solusi fundamental.</p>
  <h4>Poin bahasan</h4><p>Menganalisis hubungan ukuran x₁ terhadap ketelitian hampiran √D di solusi fundamental; Hitung galat 1/(2√D·y₁²) bagi masing-masing koefisien; waspadai: Mengira D = 3 memberi hampiran n = 1 lebih akurat daripada D = 13.</p>
  <h4>Definisi &amp; notasi</h4><p>D = 13 memiliki solusi fundamental terbesar (649, 180) sehingga langsung akurat hingga 6 digit desimal sejak n = 1 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat 1/(2√D·y₁²) bagi masing-masing koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat n=1: D=2 (0,088), D=3 (0,289), D=5 (0,014), D=7 (0,021), D=13 (4,3×10⁻⁶!). Latihan: Urutkan kelima koefisien dari hampiran fundamental paling kasar hingga paling tajam.</p>
  <h4>Batas Cakupan</h4><p>Sintesis kuantitatif akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira D = 3 memberi hampiran n = 1 lebih akurat daripada D = 13.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas daftar solusi Pell</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan ringkas daftar solusi Pell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas kelima baris data ke satu tabel akhir siap pakai bagi studi lanjutan.</p>
  <h4>Poin bahasan</h4><p>Mengemas kelima baris data ke satu tabel akhir siap pakai bagi studi lanjutan; Cantumkan tanda &#x27;Tidak ada&#x27; secara tegas pada kolom solusi −1 untuk D = 3 dan D = 7; waspadai: Mengosongkan sel solusi −1 sehingga pembaca bingung apakah belum dihitung atau memang tidak ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel laporan memuat 5 kolom: D | p | Solusi −1 | (x₁, y₁) | (x₂, y₂) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan tanda &#x27;Tidak ada&#x27; secara tegas pada kolom solusi −1 untuk D = 3 dan D = 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: 13 | 5 | (18, 5) | (649, 180) | (842401, 233640). Latihan: Tulis baris laporan serupa untuk D = 7.</p>
  <h4>Batas Cakupan</h4><p>Keluaran rujukan akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menutup dokumentasi praktis Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan sel solusi −1 sehingga pembaca bingung apakah belum dihitung atau memang tidak ada.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 28 serta mengarahkan kelanjutan ke Buku 29 (Bilangan Gauss dan Gelanggang Z[i]).</p>
  <h4>Poin bahasan</h4><p>Menutup Buku 28 serta mengarahkan kelanjutan ke Buku 29 (Bilangan Gauss dan Gelanggang Z[i]); Jalankan audit akhir 3 butir: (1) seluruh D bukan kuadrat, (2) semua solusi lolos x² − Dy² = 1, (3) semua FPB = 1; waspadai: Membawa rumus rekursi Pell real ke dalam gelanggang kompleks Z[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Dari persamaan kuadratik real x² − Dy² = 1 (satuan tak hingga di ℤ[√D]), rumpun berikutnya beralih ke bidang kompleks x² + y² = p di gelanggang Gauss ℤ[i] (Silverman, 2012, Bab 28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit akhir 3 butir: (1) seluruh D bukan kuadrat, (2) semua solusi lolos x² − Dy² = 1, (3) semua FPB = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga butir terverifikasi tepat untuk kelima koefisien. Buku 28 tuntas dan estafet berlanjut ke Buku 29 (Bilangan Gauss dan Gelanggang Z[i]). Latihan: Bandingkan bentuk norma di ℤ[√D] vs di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 28; teori bilangan Gauss dibahas penuh di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 28 menuju Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Membawa rumus rekursi Pell real ke dalam gelanggang kompleks Z[i].</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Ed. 7). McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Ed. 6). Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Ed. 5). Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Ed. 6). Addison-Wesley. https://openlibrary.org/books/OL26384760M/Elementary_number_theory_and_its_applications_-_6._ed.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Ed. 4). Pearson.</li>
</ul>
