<h1>Koreksi Galat: Kode Hamming, CRC, dan Reed-Solomon</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Koreksi dan deteksi galat (paritas, checksum, Hamming, kode linear, CRC, kode siklik, medan hingga GF(2<sup>m</sup>), BCH, Reed-Solomon, Berlekamp-Massey, Forney, erasure, interleaving, konvolusional/Viterbi, pengantar Turbo dan LDPC); aplikasi penyimpanan (ECC RAM, RAID-6, CD CIRC, Ceph/HDFS) dan komunikasi/identifikasi (QR Code ISO/IEC 18004, Wi-Fi, 5G NR). TIDAK membahas kriptografi (Buku 13–18), tidak membahas kompresi data sumber (Buku 18–19), dan tidak membahas pembuktian kapasitas kanal kontinu/Shannon Limit secara mendalam (diserahkan ke Buku 21).</p>

<details>
<summary><h2>Bab 1: Peta Koreksi Galat, Model Kanal Diskret, dan Jarak Hamming</h2></summary>

<p><strong>Catatan:</strong> Memetakan posisi channel coding terhadap kompresi dan kriptografi, memodelkan kanal biner, serta menetapkan jarak Hamming dan batas koreksi.</p>

  <details>
  <summary><h3>A. Taksonomi Kode Kontrol Galat dan Laju Informasi</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pengkodean sumber, kriptografi, dan kontrol galat serta merumuskan laju kode (n, k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengklasifikasikan fungsi kode blok (n, k) serta menghitung laju kode R dan overhead redundansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemisahan kompresi sumber (Buku 18–19), kriptografi (Buku 13–18), dan kontrol galat.</li>
      <li>Perbedaan kode blok (n, k) tanpa memori dan kode konvolusional bermemori.</li>
      <li>Laju kode R = k/n dan rasio redundansi (n − k)/n.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.1–1.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 §1.1–1.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode blok biner (n, k) memetakan pesan u ∈ {0,1}ᵏ ke kata sandi c ∈ {0,1}ⁿ (n &gt; k). Laju kode R = k/n (0 &lt; R &lt; 1) dengan r = n − k bit paritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan k dan n. 2) Hitung r = n − k. 3) Hitung R = k/n dan overhead ((n−k)/k)×100%. 4) Kalikan laju simbol kanal dengan 1/R agar throughput sumber tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengulangan (3, 1) memiliki R = 1/3 ≈ 0,333 (overhead 200%). Hamming (7, 4) memiliki R = 4/7 ≈ 0,571 (overhead 75%). Latihan: Jika laju kanal 10.000 bps memakai BCH (15, 7), hitung laju informasi efektifnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada parameter (n, k) dasar; kapasitas kanal kontinu AWGN diserahkan ke Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani kompresi sumber (Buku 19) menuju seluruh bab koreksi galat pada Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan laju kode R = k/n dengan rasio kompresi; pada ECC, R &lt; 1 menambah redundansi terukur untuk ketahanan derau.</p>

  </details>

  <details>
  <summary><h3>B. Model Kanal Simetris Biner (BSC) dan Kanal Penghapusan (BEC)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan probabilitas kesalahan bit acak pada kanal diskret tanpa memori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung peluang i galat pada blok n-bit BSC(p) dan membedakan BSC dengan BEC(ε).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi BSC(p) dengan peluang pembalikan bit p ∈ (0, 0,5) tanpa memori.</li>
      <li>Model BEC(ε) dengan simbol penghapusan (?) berlokasi diketahui.</li>
      <li>Distribusi binomial jumlah galat blok dan batas peluang gagal dekoding.</li>
      <li>Rujukan: MacKay (2003, ITILA, ISBN 978-0521642981) Bab 1 §1.1–1.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 §1.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada BSC(p), tiap bit terbalik independen dengan peluang p dan benar dengan 1 − p. Pada BEC(ε), bit diterima benar (1 − ε) atau terhapus '?' (ε) tanpa pernah terbalik diam-diam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Peluang tepat i galat pada blok n bit: P(W = i) = C(n, i)·pⁱ·(1 − p)ⁿ⁻ⁱ. 2) Peluang gagal blok kode koreksi t galat: P_B = 1 − ∑ᵢ₌₀..ₜ C(n, i)·pⁱ·(1 − p)ⁿ⁻ⁱ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada BSC(0,01) dengan n = 7, t = 1: P(0) = 0,99⁷ ≈ 0,93207; P(1) = 7(0,01)(0,99)⁶ ≈ 0,06590; P_B (≥2 galat) = 0,00203 (jauh lebih kecil dari 4-bit tak terkode 1 − 0,99⁴ ≈ 0,03940). Latihan: Hitung P_B pengulangan (5,1) (t=2) pada BSC(0,05).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada BSC dan BEC tanpa memori; kanal ber-memori dibahas di Bab 14 dan AWGN di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan model probabilistik bagi evaluasi Hamming (Bab 3) dan erasure RS (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor binomial C(n, i) saat menghitung peluang i galat di sembarang posisi blok.</p>

  </details>

  <details>
  <summary><h3>C. Jarak Hamming, Bobot Hamming, dan Geometri Ruang Biner</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan ruang vektor F₂ⁿ beserta metrik jarak dan bobot Hamming.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung jarak Hamming d(x, y) dan volume bola Hamming beradius t.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi bobot Hamming w(x) dan jarak d(x, y) = w(x ⊕ y) pada F₂ⁿ.</li>
      <li>Sifat ruang metrik dan ketaksamaan segitiga d(x, z) ≤ d(x, y) + d(y, z).</li>
      <li>Geometri bola Hamming B_t(c) berpusat di c dengan radius t.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.1–3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot w(x) adalah jumlah bit 1 pada x ∈ F₂ⁿ. Jarak Hamming d(x, y) adalah jumlah koordinat di mana xᵢ ≠ yᵢ. Jarak minimum kode C adalah d_min = min{d(u, v) : u ≠ v ∈ C}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung e = x ⊕ y. 2) Hitung jumlah bit 1 pada e sebagai d(x, y) = w(e). 3) Hitung volume bola radius t: V₂(n, t) = ∑ᵢ₌₀..ₜ C(n, i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = 10110100 dan y = 11100110: x ⊕ y = 01010010 memiliki tiga bit 1, jadi d(x, y) = 3 (w(x)=4, w(y)=5). Volume V₂(7, 1) = 1 + C(7,1) = 8 vektor. Latihan: Tentukan d_min himpunan {00000, 11100, 00111, 11011}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metrik Hamming diskret; jarak Lee dan Euclidean dibahas di Bab 15 dan Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian batas koreksi (Subbab 1.D) dan aljabar kode linear (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira d_min sama dengan bobot kata sandi terbesar, padahal ditentukan oleh selisih terkecil dua kata sandi berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Teorema Jarak Minimum: Kapasitas Deteksi vs. Koreksi Galat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas pasti galat terdeteksi (s) dan terkoreksi (t) dari d_min kode blok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menentukan batas s, t, serta kombinasi koreksi-deteksi simultan dari nilai d_min.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Syarat deteksi s galat: s = d_min − 1 (tidak ada kata sandi lain dalam radius s).</li>
      <li>Syarat koreksi t galat: t = ⌊(d_min − 1)/2⌋ (bola Hamming B_t saling lepas).</li>
      <li>Mode hibrida: koreksi hingga t_kor dan deteksi hingga s_det jika t_kor + s_det ≤ d_min − 1.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode berjarak minimum d_min menjamin deteksi seluruh pola galat w(e) ≤ d_min − 1 atau koreksi unik seluruh pola galat w(e) ≤ t = ⌊(d_min − 1)/2⌋.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan d_min. 2) Mode deteksi murni: s = d_min − 1. 3) Mode koreksi penuh: t = ⌊(d_min − 1)/2⌋. 4) Mode hibrida: pastikan t_kor + s_det + 1 ≤ d_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d_min = 5: deteksi murni s = 4; koreksi penuh t = 2; mode hibrida dapat mengoreksi t_kor = 1 sekaligus mendeteksi hingga s_det = 3 galat (1 + 3 + 1 = 5). Latihan: Berapa d_min minimum untuk koreksi t = 2 sekaligus deteksi 3 galat?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas jaminan kasus terburuk bounded-distance; list decoding melampaui t di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan metrik jarak (Subbab 1.C) ke rancangan SECDED (Bab 3.D) dan BCH/RS (Bab 10–11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira d_min = 4 dapat mengoreksi 2 galat; ⌊(4 − 1)/2⌋ = 1 sehingga 2 galat hanya dapat dideteksi.</p>

  </details>

  <details>
  <summary><h3>E. Dekoding Kemungkinan Maksimum (MLD) dan Dekoding Jarak Minimum</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan prinsip probabilistik MLD dengan aturan geometris jarak minimum pada BSC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan ekuivalensi MLD dan jarak minimum pada BSC(p &lt; 0,5) serta menerapkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Aturan MAP dan penyederhanaan menjadi MLD ketika semua kata sandi sama-peluang.</li>
      <li>Reduksi MLD menjadi arg min d(r, c) pada BSC dengan 0 &lt; p &lt; 0,5.</li>
      <li>Perbedaan dekoding lengkap (complete) vs. jarak terbatas (bounded-distance).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 §1.4; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekoder MLD memilih ĉ ∈ C yang memaksimalkan P(r | c) = p^(d(r,c))·(1−p)^(n−d(r,c)). Karena p/(1 − p) &lt; 1 untuk p &lt; 0,5, hal ini ekuivalen dengan meminimalkan d(r, c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d(r, cᵢ) untuk setiap cᵢ ∈ C. 2) Pilih ĉ = arg min d(r, c). 3) Jika terjadi seri di luar radius t, nyatakan kegagalan dekoding pada mode bounded-distance.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode C = {0000, 1110, 1011, 0101} (d_min = 3) menerima r = 1101. Jarak ke masing-masing kata sandi: 3, 2, 1, 1. Terjadi seri jarak 1 antara 1011 dan 0101 sehingga terdeteksi ≥ 2 galat. Latihan: Tentukan kata sandi MLD unik untuk r = 1001.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada keputusan keras BSC; metrik LLR lunak AWGN dibahas di Bab 15–16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prinsip dasar Standard Array (Bab 5.B) dan algoritma Viterbi (Bab 15.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan dekoding jarak minimum pada kanal p &gt; 0,5 tanpa membalik bit terima terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Deteksi Galat Dasar: Bit Paritas, Checksum, dan Paritas Dua Dimensi</h2></summary>

<p><strong>Catatan:</strong> Membahas mekanisme deteksi dan koreksi ringan sebelum aljabar medan hingga: paritas tunggal, paritas 2D, checksum jaringan, digit cek desimal, dan strategi ARQ/FEC.</p>

  <details>
  <summary><h3>A. Bit Paritas Tunggal (Genap/Ganjil) dan Sifat Kode Dual Pengulangan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kode cek paritas tunggal (n, n − 1) untuk mendeteksi galat berjumlah ganjil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membentuk kata sandi paritas tunggal, menghitung sindrom 1-bit, dan mengevaluasi peluang galat lolos.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembentukan bit paritas genap p = ⊕ dᵢ dan paritas ganjil.</li>
      <li>Kegagalan deteksi pada galat berjumlah genap dan rumus peluang galat tersembunyi.</li>
      <li>Dualitas antara kode cek paritas (n, n − 1) dan kode pengulangan (n, 1).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 §1.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Cek Paritas Tunggal (SPC) (n, n − 1) menambah 1 bit p agar bobot kata sandi selalu genap (atau ganjil), dengan d_min = 2 (s = 1, t = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung p = ⊕ᵢ₌₁..ₖ dᵢ. 2) Bentuk c = (d₁..dₖ, p). 3) Di penerima hitung S = ⊕ᵢ₌₁..ₙ rᵢ; jika S = 1 tolak blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ASCII 'A' = 1000001 berbobot 2 (genap) → p = 0, frame 8-bit 10000010. Pada BSC(0,01), peluang 2 galat lolos adalah C(8,2)(0,01)²(0,99)⁶ ≈ 0,00264. Latihan: Hitung peluang total galat genap lolos (2, 4, 6, 8) pada blok 8 bit BSC(0,02).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada deteksi 1-bit per blok; deteksi burst diserahkan ke CRC di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penyusun paritas 2D (Subbab 2.B) dan SECDED (Bab 3.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira paritas tunggal mendeteksi burst 2-bit bersebelahan; dua bit terbalik saling meniadakan paritasnya.</p>

  </details>

  <details>
  <summary><h3>B. Paritas Dua Dimensi (Baris-Kolom) dan Kode Produk Sederhana</h3></summary>

  <p><strong>Catatan:</strong> Memperluas paritas ke matriks 2D untuk koreksi 1 galat dan deteksi pola hingga 3 galat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun matriks paritas 2D, mengoreksi 1 galat pada perpotongan sindrom, dan mengenali pola 4-galat lolos.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konstruksi matriks data k₁ × k₂ menjadi blok (k₁ + 1)(k₂ + 1) dengan paritas baris, kolom, dan sudut.</li>
      <li>Jarak minimum d_min = 4 dan koreksi 1 galat tunggal lewat perpotongan S_R dan S_C.</li>
      <li>Pola galat 4-bit berbentuk persegi panjang yang tak terdeteksi.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.1; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paritas 2D menyusun k = k₁·k₂ bit data dan menambahkan paritas tiap baris, tiap kolom, serta 1 bit sudut, menghasilkan kode [ (k₁+1)(k₂+1), k₁k₂, 4 ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung paritas baris, kolom, dan sudut. 2) Di penerima hitung sindrom baris S_R dan kolom S_C. 3) Jika w(S_R)=1 dan w(S_C)=1, balik bit perpotongan (i, j). 4) Jika w ≥ 2, deteksi tanpa koreksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Matriks 3×3 [[1,0,1],[0,1,1],[1,1,0]] berparitas baris [0,0,0], kolom [0,0,0], sudut 0. Jika bit (2,3) terbalik, S_R=(0,1,0) dan S_C=(0,0,1) menunjuk tepat (2,3). Empat bit rusak membentuk persegi 2×2 memberi S_R=0, S_C=0. Latihan: Hitung laju kode R paritas 2D untuk data 8×8.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas paritas 2D biner; kode produk RS dan TPC dibahas di Bab 14 dan 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan paritas 1D (Subbab 2.A) ke kode produk 2D (Bab 14.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoreksi 2 galat dari dua sindrom baris dan dua sindrom kolom aktif, padahal dua pasangan diagonal sama-sama cocok.</p>

  </details>

  <details>
  <summary><h3>C. Checksum Internet (RFC 1071) dan Checksum Fletcher-16</h3></summary>

  <p><strong>Catatan:</strong> Membahas penjumlahan modular cepat protokol jaringan beserta batasannya terhadap pertukaran urutan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung checksum komplemen satu 16-bit (RFC 1071) dan Fletcher-16 secara manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Internet Checksum 16-bit menggunakan aritmetika komplemen satu modulo 2¹⁶ − 1.</li>
      <li>Kelemahan checksum aditif terhadap sisipan nol dan pertukaran kata 16-bit.</li>
      <li>Checksum Fletcher-16 dengan dua akumulator berbobot modulo 255.</li>
      <li>Rujukan: Braden, Borman &amp; Partridge (1988, RFC 1071, Computing the Internet Checksum); Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RFC 1071 menjumlahkan kata 16-bit dengan carry wrap-around lalu mengambil komplemen satu (~sum). Fletcher-16 menghitung s₁ = (∑ dᵢ) mod 255 dan s₂ = (∑ s₁,ᵢ) mod 255.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) RFC 1071: jumlahkan kata 16-bit; tambahkan carry bit ke-17 ke LSB; ambil ~sum. 2) Fletcher-16: mulai s₁=0, s₂=0; tiap byte dᵢ: s₁=(s₁+dᵢ)%255, s₂=(s₂+s₁)%255; tag=(s₂&lt;&lt;8)|s₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kata [0x4500, 0x003C] → jumlah 0x453C → RFC 1071 = ~0x453C = 0xBAC3. Fletcher-16 pada [0x01, 0x02]: langkah 1 (1, 1), langkah 2 (3, 4) → 0x0403 (jika ditukar [0x02, 0x01] menjadi 0x0503, tertangkap!). Latihan: Hitung RFC 1071 untuk [0xFFFF, 0x0001, 0x0002].</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada checksum non-kriptografis; perbandingan dengan CRC polinomial dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung sebelum CRC-32 Ethernet di Bab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan carry wrap-around pada RFC 1071 atau memakai modulo 256 alih-alih 255 pada Fletcher-16.</p>

  </details>

  <details>
  <summary><h3>D. Digit Cek Berbobot: Algoritma Luhn, ISBN-10, dan ISBN-13</h3></summary>

  <p><strong>Catatan:</strong> Membahas kode deteksi galat berbasis aritmetika modular untuk mencegah salah ketik tunggal dan transposisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung serta memverifikasi digit cek Luhn (mod 10), ISBN-10 (mod 11), dan ISBN-13 (mod 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Algoritma Luhn modulo 10 untuk kartu pembayaran dan nomor identifikasi perangkat.</li>
      <li>Kode ISBN-10 di atas F₁₁ berbobot 10..1 dengan simbol 'X' untuk nilai 10.</li>
      <li>Konversi ke ISBN-13 berbobot (1, 3) mod 10 serta kasus transposisi yang lolos.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN-10 memenuhi ∑ᵢ₌₁..₁₀ (11 − i)·xᵢ ≡ 0 (mod 11). ISBN-13 memenuhi ∑ wᵢ·xᵢ ≡ 0 (mod 10) dengan bobot (1, 3). Luhn menggandakan setiap digit kedua dari kanan (kurangi 9 jika ≥ 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) ISBN-10: hitung S = ∑ᵢ₌₁..₉ (11 − i)dᵢ; d₁₀ = (11 − (S mod 11)) mod 11 ('X' jika 10). 2) Luhn: dari kanan, kalikan 2 digit posisi genap (kurangi 9 bila &gt; 9), jumlahkan semua, cek mod 10 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ISBN-10 0-13-042672: S = 9+24+24+10+24+21+4 = 116; 116 mod 11 = 6 → d₁₀ = 5 (0-13-042672-5). Untuk ISBN-13 978-0-13-042672: jumlah berbobot (1,3) = 93 → d₁₃ = 7. Latihan: Uji validitas Luhn untuk 79927398.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Z₁₀ dan F₁₁; kode dihedral Verhoeff di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi contoh awal medan prima F₁₁ sebelum memasuki medan perluasan GF(2ᵐ) di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ISBN-13 mendeteksi semua transposisi; selisih dua digit |a − b| = 5 memberi selisih berbobot 10 ≡ 0 (mod 10) yang lolos.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Kontrol Galat: ARQ, FEC, dan Hibrida ARQ (HARQ)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan deteksi-kirim-ulang (ARQ), koreksi maju (FEC), serta gabungannya dalam HARQ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memilih skema ARQ, FEC, atau HARQ dan menghitung efisiensi throughput efektif η.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Mekanisme Stop-and-Wait, Go-Back-N, dan Selective Repeat ARQ berbasis CRC.</li>
      <li>Forward Error Correction (FEC) untuk kanal satu arah atau latensi tinggi.</li>
      <li>Hibrida ARQ Tipe I dan Tipe II (Incremental Redundancy) serta efisiensi η.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.6; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 1 §1.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi Selective Repeat ARQ murni dengan peluang gagal blok P_B dan laju deteksi R_d = k/n adalah η = R_d·(1 − P_B) dengan rata-rata transmisi N_tr = 1/(1 − P_B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan P_B kanal. 2) Untuk ARQ murni hitung N_tr = 1/(1 − P_B) dan η = (k/n)(1 − P_B). 3) Pilih FEC atau HARQ bila RTT tinggi atau P_B besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Blok 1000 bit (R_d = 0,968) pada P_B = 0,20: Selective Repeat butuh N_tr = 1,25 transmisi dengan η = 0,968 × 0,80 = 0,7744. Pada P_B = 0,80, η jatuh ke 0,1936 sehingga HARQ wajib dipakai. Latihan: Hitung η Stop-and-Wait bila RTT setara durasi 4 frame.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada permodelan efisiensi kontrol galat; rincian protokol TCP/RLC di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan praktis perpaduan CRC (Bab 7) dan FEC (Bab 3–16) di seluruh sistem modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih ARQ murni pada media simpan (CD/DVD) atau tautan luar angkasa tanpa kanal balik ber-latensi rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kode Hamming (7,4), Sindrom Biner, dan Kode Sempurna</h2></summary>

<p><strong>Catatan:</strong> Membedah kode koreksi galat pertama dalam sejarah: konstruksi Hamming (7,4), penguraian sindrom, keluarga parameter m, perluasan SECDED, dan bukti kesempurnaan.</p>

  <details>
  <summary><h3>A. Konstruksi Sistematis Kode Hamming (7,4) dengan Posisi Pangkat Dua</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan penempatan bit paritas pada posisi pangkat dua (1, 2, 4) untuk mengkodekan 4 bit data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun kata sandi Hamming (7,4) dari pesan 4-bit menggunakan himpunan cakupan posisi 1, 2, 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penomoran posisi bit 1..7 dalam representasi biner 3-bit.</li>
      <li>Penempatan p₁, p₂, p₄ di posisi 1, 2, 4 dan d₁..d₄ di posisi 3, 5, 6, 7.</li>
      <li>Tiga persamaan paritas genap untuk masing-masing bit paritas.</li>
      <li>Rujukan: MacKay (2003, ITILA, ISBN 978-0521642981) Bab 1 §1.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Hamming (7,4) posisi berurut: p₁ = d₁ ⊕ d₂ ⊕ d₄ (posisi 1,3,5,7), p₂ = d₁ ⊕ d₃ ⊕ d₄ (2,3,6,7), dan p₄ = d₂ ⊕ d₃ ⊕ d₄ (4,5,6,7), disusun menjadi c = (p₁, p₂, d₁, p₄, d₂, d₃, d₄).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Letakkan d₁..d₄ di indeks 3, 5, 6, 7. 2) Hitung p₁, p₂, p₄ dengan XOR genap. 3) Gabungkan menjadi vektor 7-bit c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = (1, 0, 1, 1): p₁ = 1⊕0⊕1 = 0, p₂ = 1⊕1⊕1 = 1, p₄ = 0⊕1⊕1 = 0 → kata sandi c = 0110011. Latihan: Bangun kata sandi Hamming (7,4) untuk pesan d = 1101.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan penomoran posisi 1..7; bentuk matriks sistematis [I₄ | P] dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi penguraian sindrom biner pada Subbab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan bit posisi 3 dan 4 sehingga sindrom tidak lagi menunjuk indeks posisi biner.</p>

  </details>

  <details>
  <summary><h3>B. Penguraian Sindrom Biner Hamming (7,4) sebagai Penunjuk Lokasi Galat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana 3 bit pemeriksaan paritas membentuk angka biner yang menunjuk indeks bit rusak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung sindrom 3-bit pada Hamming (7,4) dan mengoreksi 1 galat bit di sembarang posisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi s₁, s₂, s₄ dari pengecekan paritas genap vektor terima r = (r₁..r₇).</li>
      <li>Interpretasi biner (s₄s₂s₁)₂ sebagai indeks posisi galat 1..7.</li>
      <li>Perilaku salah koreksi (miscorrection) ketika terjadi ≥ 2 galat.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sindrom 3-bit adalah s₁ = r₁⊕r₃⊕r₅⊕r₇, s₂ = r₂⊕r₃⊕r₆⊕r₇, s₄ = r₄⊕r₅⊕r₆⊕r₇, dengan indeks lokasi galat pos = 4s₄ + 2s₂ + s₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s₁, s₂, s₄. 2) Hitung pos = 4s₄ + 2s₂ + s₁. 3) Jika pos = 0, bebas galat; jika pos ∈ {1..7}, balik r_pos lalu ambil indeks 3, 5, 6, 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika c = 0110011 rusak di bit ke-5 menjadi r = 0110111: s₁ = 0⊕1⊕1⊕1 = 1, s₂ = 1⊕1⊕1⊕1 = 0, s₄ = 0⊕1⊕1⊕1 = 1 → pos = (101)₂ = 5! Membalik bit ke-5 memulihkan d̂ = 1011. Latihan: Uraikan r = 1110011.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus Hamming (7,4); deteksi 2 galat memerlukan bit paritas ekstra SECDED pada Subbab 3.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengkodean Subbab 3.A dengan perkalian matriks H·rᵀ di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca urutan sindrom terbalik menjadi (s₁s₂s₄)₂ sehingga membalik bit yang salah.</p>

  </details>

  <details>
  <summary><h3>C. Keluarga Kode Hamming (2ᵐ − 1, 2ᵐ − 1 − m) untuk m Sembarang</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi kode Hamming untuk parameter m ≥ 2 guna memahami penskalaan efisiensi laju kode.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menentukan (n, k), laju R, dan matriks H kode Hamming berparameter m.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konstruksi matriks H (m × (2ᵐ − 1)) berisi semua vektor biner m-bit tak-nol sebagai kolom.</li>
      <li>Bukti d_min = 3 karena tidak ada kolom nol maupun dua kolom kembar.</li>
      <li>Penskalaan laju R = 1 − m/(2ᵐ − 1) vs. naiknya peluang ≥ 2 galat pada blok besar.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.8; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m ≥ 2, kode Hamming Ham(m) memiliki n = 2ᵐ − 1, k = 2ᵐ − 1 − m, d_min = 3, dan R = 1 − m/(2ᵐ − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih m. 2) Hitung n = 2ᵐ − 1 dan k = n − m. 3) Isi kolom H dengan bilangan biner 1..n. 4) Tukar kolom identitas ke kanan untuk bentuk sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>m=3: (7,4) R=57,1%; m=4: (15,11) R=73,3%; m=5: (31,26) R=83,9%; m=7: (127,120) R=94,5%. Namun pada BSC(0,01), blok 127-bit memiliki peluang ≥2 galat sebesar 1 − 0,99¹²⁷ − 127(0,01)(0,99)¹²⁶ ≈ 36,3%. Latihan: Hitung (n, k) dan R untuk m = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kode Hamming biner atas F₂; Hamming q-ary di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Hamming (7,4) ke kode linear umum (Bab 4) dan Hamming siklik (Bab 8.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan m selalu menurunkan galat blok; blok lebih panjang lebih rentan mengalami ≥2 galat serentak.</p>

  </details>

  <details>
  <summary><h3>D. Kode Hamming Diperluas (SECDED): Single-Error Correction, Double-Error Detection</h3></summary>

  <p><strong>Catatan:</strong> Menambah 1 bit paritas keseluruhan pada kode Hamming untuk menaikkan d_min dari 3 menjadi 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merancang pengkode dan dekoder SECDED (8,4) serta (72,64) dan membedakan 0, 1, dan 2 galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penambahan bit paritas total p₀ sehingga bobot kata sandi selalu genap.</li>
      <li>Logika keputusan 4 kasus dari pasangan (sindrom Hamming S, paritas total P_all).</li>
      <li>Penerapan pada ECC RAM (72, 64) sebagai versi shortened dari (128, 120).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.3 &amp; Bab 16 §16.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode SECDED (2ᵐ, 2ᵐ − 1 − m) berjarak d_min = 4 membedakan: (S=0, P_all=0) → 0 galat; (S≠0, P_all=1) → 1 galat di S; (S=0, P_all=1) → 1 galat di p₀; (S≠0, P_all=0) → 2 galat terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kata sandi Hamming standar. 2) Tambah p₀ = XOR seluruh bit. 3) Di penerima hitung S dan P_all. 4) Terapkan 4 kondisi di atas; tolak koreksi bila S≠0 dan P_all=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Hamming (7,4) 0110011 (bobot 4), p₀ = 0 sehingga SECDED (8,4) = 01100110. Jika bit ke-5 dan ke-6 terbalik (r = 01101010), maka S = 101⊕110 = 011 ≠ 0 dan P_all = 0 (genap) → galat ganda terdeteksi tanpa salah koreksi. Latihan: Tentukan m dan jumlah bit paritas total pada ECC RAM (72, 64).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada SECDED berbasis perluasan Hamming; matriks Hsiao bobot ganjil dibahas di Bab 17.A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi arsitektur ECC RAM DDR4/DDR5 pada Bab 17.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoreksi posisi S ketika S ≠ 0 dan P_all = 0; tindakan ini justru menambah jumlah galat menjadi 3 bit.</p>

  </details>

  <details>
  <summary><h3>E. Kesempurnaan Kode Hamming terhadap Batas Sphere-Packing</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa keluarga kode Hamming tergolong kode sempurna (perfect code) di ruang biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan bahwa bola Hamming beradius 1 di sekitar kata sandi Hamming mempartisi F₂ⁿ tanpa sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pernyataan Batas Sphere-Packing (Hamming Bound): M · ∑ᵢ₌₀..ₜ C(n, i) ≤ 2ⁿ.</li>
      <li>Pembuktian kesamaan persis 2^(n−m) · (1 + 2ᵐ − 1) = 2ⁿ pada kode Hamming.</li>
      <li>Implikasi radius penutup (covering radius) = 1 di seluruh ruang F₂ⁿ.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.12; MacKay (2003, ITILA, ISBN 978-0521642981) Bab 1 §1.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode biner [n, k, 2t + 1] disebut kode sempurna apabila memenuhi kesamaan batas Hamming: 2ᵏ · ∑ᵢ₌₀..ₜ C(n, i) = 2ⁿ, atau ekuivalen 2ⁿ⁻ᵏ = ∑ᵢ₌₀..ₜ C(n, i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan n = 2ᵐ − 1, k = n − m, t = 1 ke Batas Hamming. 2) Hitung V₂(n, 1) = 1 + n = 2ᵐ. 3) Verifikasi 2ᵏ · 2ᵐ = 2ⁿ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Hamming (7, 4): tiap bola beradius 1 memuat 1 + 7 = 8 vektor. Dengan 2⁴ = 16 kata sandi, total vektor tercakup = 16 × 8 = 128 = 2⁷, mempartisi F₂⁷ sempurna tanpa celah. Latihan: Buktikan SECDED (8, 4) tidak sempurna dan hitung persentase ruang F₂⁸ yang tercakup bola radius 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan kesempurnaan Hamming (t = 1); kode sempurna t = 3 (Golay) dibahas di Bab 5.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi geometris untuk seluruh batas teoretis kode blok pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kode Hamming yang diperpendek seperti (6, 3, 3) tetap sempurna; hanya panjang n = 2ᵐ − 1 yang mencapai kesamaan batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Aljabar Linear Biner, Matriks Generator G, dan Matriks Cek Paritas H</h2></summary>

<p><strong>Catatan:</strong> Memformalkan kode blok sebagai subruang vektor atas F₂, menyusun matriks sistematis G dan H, serta membahas operasi modifikasi panjang dan dimensi kode.</p>

  <details>
  <summary><h3>A. Kode Blok Linear sebagai Subruang Vektor atas F₂</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan sifat subruang linear dan menyederhanakan pencarian d_min menjadi bobot minimum tak-nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menguji ketertutupan linear kode [n, k, d] dan menentukan d_min dari bobot kata sandi tak-nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Aksioma subruang vektor: 0 ∈ C dan ketertutupan terhadap penjumlahan XOR.</li>
      <li>Bukti d_min(C) = min{w(c) : c ∈ C, c ≠ 0} pada kode linear.</li>
      <li>Konsep basis berdimensi k dan ukuran kode |C| = 2ᵏ.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.1–1.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan C ⊆ F₂ⁿ adalah kode linear [n, k, d] jika C membentuk subruang vektor berdimensi k atas F₂. Karena u ⊕ v ∈ C, berlaku d(u, v) = w(u ⊕ v) sehingga d_min = w_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah 0 ∈ C. 2) Cek ketertutupan XOR semua pasangan kata sandi. 3) Hitung w(c) seluruh 2ᵏ − 1 kata sandi tak-nol dan ambil nilai minimumnya sebagai d_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan C = {00000, 10110, 01011, 11101} tertutup terhadap XOR (10110⊕01011 = 11101 ∈ C) sehingga linear [5, 2]. Bobot tak-nolnya 3, 3, 4 → d_min = 3 tanpa mengecek 6 pasangan. Latihan: Uji apakah {0000, 1110, 0111, 1000} merupakan kode linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kode linear biner atas F₂; kode non-linear dan kode atas Z₄ di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung penyusunan matriks basis G (Subbab 4.B) dan analisis kolom H (Subbab 4.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan d_min hanya dari bobot baris-baris G; kombinasi linear dua baris G bisa berbobot lebih kecil.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Generator G dan Pengkodean Bentuk Sistematis</h3></summary>

  <p><strong>Catatan:</strong> Membahas representasi basis melalui matriks G (k × n) dan konversinya ke bentuk sistematis [Iₖ | P].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun matriks G sistematis dan menghitung kata sandi c = u · G untuk pesan u ∈ F₂ᵏ.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi matriks generator G (k × n) yang baris-barisnya bebas linear.</li>
      <li>Bentuk sistematis G = [Iₖ | P] dengan k bit pesan asli dan n − k bit paritas.</li>
      <li>Reduksi Gauss-Jordan untuk memperoleh bentuk sistematis ekuivalen.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks generator G (k × n) memetakan pesan u (1 × k) ke kata sandi c = u · G (mod 2). Dalam bentuk sistematis G = [Iₖ | P], kata sandi berbentuk c = [u | u · P].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan eliminasi baris/permutasi kolom hingga blok kiri menjadi Iₖ. 2) Untuk mengkodekan u, hitung p = u · P (mod 2) dan susun c = (u, p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Hamming (7,4) sistematis dengan P = [[1,1,0],[1,0,1],[0,1,1],[1,1,1]], pesan u = (1,0,1,1) menghasilkan p = (1⊕0⊕1, 1⊕1⊕1, 0⊕1⊕1) = (0,1,0), sehingga c = (1,0,1,1,0,1,0) dengan w(c)=4. Latihan: Hitung kata sandi u = (0,1,1,0) memakai P yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengkodean matriks-vektor; sirkuit geser polinomial dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan subruang Subbab 4.A dengan matriks cek paritas H pada Subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan u · G dengan penjumlahan aritmetika biasa tanpa modulo 2.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Cek Paritas H, Ortogonalitas G · Hᵀ = 0, dan Kode Dual</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan matriks H dari G sistematis serta memperkenalkan kode dual C⊥.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menurunkan H = [Pᵀ | Iᵣ] dari G = [Iₖ | P], membuktikan c · Hᵀ = 0, dan mengenali kode dual.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konstruksi H berukuran r × n (r = n − k) menjadi H = [Pᵀ | Iᵣ].</li>
      <li>Bukti G · Hᵀ = [Iₖ | P]·[P ; Iᵣ] = P ⊕ P = 0 (mod 2).</li>
      <li>Definisi kode dual C⊥ = {v ∈ F₂ⁿ : v·cᵀ = 0 ∀ c ∈ C} dengan generator H.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.1; Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks cek paritas H (r × n) memenuhi c ∈ C ⇔ c · Hᵀ = 0 (mod 2). Untuk G = [Iₖ | P], H = [Pᵀ | Iᵣ]. Ruang baris H membentuk kode dual C⊥ [n, n − k].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak P (k × r) dari G. 2) Transposisikan menjadi Pᵀ (r × k). 3) Tempelkan Iᵣ menjadi H = [Pᵀ | Iᵣ]. 4) Uji G · Hᵀ ≡ 0 (mod 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari P Subbab 4.B, H = [[1,1,0,1,1,0,0],[1,0,1,1,0,1,0],[0,1,1,1,0,0,1]]. Uji pada c = (1,0,1,1,0,1,0): H·cᵀ = (0,0,0)ᵀ. Kode dual [7, 3, 4] dari Hamming (7,4) adalah kode Simplex. Latihan: Buktikan bahwa kode pengulangan [n, 1, n] dan SPC [n, n−1, 2] saling dual.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ortogonalitas atas F₂; kode self-dual atas F₄ di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung untuk menentukan d_min dari kolom H (Subbab 4.D) dan sindrom (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mentransposisikan P menjadi Pᵀ saat menyusun H sehingga dimensi tidak cocok dengan Iᵣ.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Ketergantungan Linear Kolom H dengan Jarak Minimum d_min</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema yang menentukan d_min kode langsung dari kolom-kolom matriks H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menentukan d_min kode linear dengan memeriksa ketergantungan linear terkecil antar-kolom H.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Teorema: ada kata sandi berbobot w ⇔ ada w kolom H yang berjumlah vektor nol.</li>
      <li>Akibat: d_min ≥ d ⇔ setiap d − 1 kolom H bebas linear.</li>
      <li>Uji cepat d_min = 3 (tanpa kolom 0/kembar) dan d_min = 4 (semua kolom ganjil dan unik).</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.4; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan c · Hᵀ = ∑ cⱼ·hⱼᵀ = 0 menunjukkan bahwa d_min sama dengan jumlah minimum kolom H yang saling bergantung linear (berjumlah 0 mod 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kolom 0 (d_min=1). 2) Cek dua kolom kembar (d_min=2). 3) Cek tiga kolom berjumlah 0 (d_min=3). 4) Lanjutkan hingga kombinasi terkecil ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada H Hamming (7,4) Subbab 4.C, semua kolom tak-nol dan berbeda (d_min ≥ 3), namun h₁ ⊕ h₅ ⊕ h₆ = (1,1,0)ᵀ⊕(1,0,0)ᵀ⊕(0,1,0)ᵀ = 0, sehingga d_min = 3. Latihan: Tentukan d_min kode dengan H = [[1,1,0,1,0,0],[1,0,1,0,1,0],[0,1,1,0,0,1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis untuk d_min kecil; penentuan d_min kode acak besar tergolong NP-hard.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar mengapa Hamming berjarak 3, SECDED berjarak 4, dan mendasari matriks Hsiao (Bab 17.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa ketergantungan baris H alih-alih kolom H; baris H menentukan jarak dual C⊥, bukan C.</p>

  </details>

  <details>
  <summary><h3>E. Modifikasi Kode Linear: Puncturing, Shortening, dan Extending</h3></summary>

  <p><strong>Catatan:</strong> Membahas tiga operasi penyesuaian parameter [n, k, d] kode standar agar cocok dengan ukuran blok aplikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung perubahan [n, k, d] akibat puncturing, shortening, dan extending.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Extending: menambah 1 bit paritas total sehingga [n, k, d_ganjil] → [n + 1, k, d + 1].</li>
      <li>Puncturing: membuang p bit paritas sehingga [n, k, d] → [n − p, k, d' ≥ d − p].</li>
      <li>Shortening: memaksa s bit data bernilai 0 lalu membuangnya → [n − s, k − s, d' ≥ d].</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.5; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Extending menaikkan n dan d_ganjil sebesar 1; Puncturing menurunkan n sebesar p dan menaikkan R; Shortening menurunkan n dan k sebesar s tanpa menurunkan d_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Extending: tambah baris semua-1 pada H dan kolom paritas baru. 2) Shortening s bit: hapus s kolom data dari H. 3) Puncturing: hapus kolom paritas dari G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ECC RAM (72, 64, 4) diperoleh dengan men-shortening SECDED (128, 120, 4) sebanyak s = 56 bit data: panjang turun ke 72, data menjadi 64, paritas tetap 8, d_min tetap ≥ 4. Latihan: Tentukan parameter hasil shortening RS(255, 223, 33) untuk data 100 simbol.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kode blok linear; puncturing kode konvolusional dibahas pada Bab 15.E.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada ECC RAM (Bab 17.A), CD CIRC (Bab 17.C), dan QR Code (Bab 18.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar shortening dengan puncturing; membuang paritas (puncturing) menurunkan d_min, sedangkan membuang bit data nol (shortening) mempertahankannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Penguraian Sindrom, Tabel Standar, dan Batas Teoretis Kode Blok</h2></summary>

<p><strong>Catatan:</strong> Membahas penguraian sindrom umum, Standard Array, batas Singleton, Plotkin, dan Gilbert-Varshamov, kode Golay sempurna, serta distribusi bobot dan peluang galat lolos.</p>

  <details>
  <summary><h3>A. Vektor Sindrom s = r · Hᵀ dan Pemetaan Pola Galat</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sindrom vektor terima hanya bergantung pada pola galat e, bukan kata sandi c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung sindrom s = r · Hᵀ dan menentukan pola galat berbobot minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan s = r · Hᵀ = (c ⊕ e) · Hᵀ = e · Hᵀ.</li>
      <li>Partisi F₂ⁿ menjadi 2ⁿ⁻ᵏ koset berdasarkan nilai sindrom.</li>
      <li>Pencarian tabel sindrom berukuran 2ⁿ⁻ᵏ untuk dekoding cepat.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sindrom r = c ⊕ e adalah s = r · Hᵀ = e · Hᵀ ∈ F₂ⁿ⁻ᵏ. Dua vektor r₁, r₂ bersindrom sama ⇔ r₁ ⊕ r₂ ∈ C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s = r · Hᵀ (mod 2). 2) Jika s = 0, ĉ = r. 3) Jika s ≠ 0, cari ê berbobot minimum dengan ê·Hᵀ = s lalu ĉ = r ⊕ ê.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada H Hamming (7,4) Subbab 4.C, r = (1,0,1,1,1,1,0) memberi s = (1,0,0), tepat sama dengan kolom ke-5 H → ê = (0,0,0,0,1,0,0) dan ĉ = (1,0,1,1,0,1,0). Latihan: Tentukan pola galat berbobot terkecil untuk s = (1,1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sindrom matriks biner; sindrom polinomial RS dibahas pada Bab 12.A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyusunan Standard Array pada Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira s = 0 pasti bebas galat; jika e ∈ C∖{0}, maka s = 0 dan galat tak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>B. Tabel Standar (Standard Array) dan Pemilihan Coset Leader</h3></summary>

  <p><strong>Catatan:</strong> Menyusun partisi seluruh 2ⁿ vektor ke dalam koset-koset untuk mewujudkan MLD lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun Standard Array kode [n, k] kecil dan memilih coset leader berbobot minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konstruksi tabel 2ⁿ⁻ᵏ × 2ᵏ dengan baris 0 berisi C dimulai dari 0.</li>
      <li>Pemilihan coset leader eᵢ berbobot Hamming terkecil dari vektor tersisa.</li>
      <li>Sifat kesamaan sindrom tiap baris dan pemetaan MLD ke kepala kolom.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 1 §1.11; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standard Array adalah tabel 2ⁿ⁻ᵏ × 2ᵏ dengan baris 0 = C dan baris i = eᵢ ⊕ C, di mana coset leader eᵢ dipilih dari F₂ⁿ ∖ ∪ⱼ&lt;ᵢ(eⱼ ⊕ C) yang ber-bobot w(eᵢ) minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis C pada baris 0. 2) Pilih vektor tersisa berbobot terkecil sebagai eᵢ. 3) Isi baris i dengan eᵢ ⊕ cⱼ. 4) Dekode r dengan mengembalikan kepala kolom tempat r berada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode [4,2,2] C = {0000, 1010, 0101, 1111}: Baris 0 = C; Baris 1 (e₁=1000) = [1000, 0010, 1101, 0111]; Baris 2 (e₂=0100) = [0100, 1110, 0001, 1011]; Baris 3 (e₃=1100) = [1100, 0110, 1001, 0011]. Latihan: Susun Standard Array untuk pengulangan [4, 1, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya praktis untuk n − k ≤ 16; kode panjang memakai dekoder aljabar atau iteratif.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan ekuivalensi penguraian sindrom (Subbab 5.A) dengan MLD (Bab 1.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih coset leader berbobot lebih besar padahal vektor berbobot lebih kecil masih tersisa di koset tersebut.</p>

  </details>

  <details>
  <summary><h3>C. Batas Singleton dan Karakterisasi Kode MDS (Maximum Distance Separable)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas atas jarak minimum paling umum yang dicapai secara tepat oleh kode Reed-Solomon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan Batas Singleton d_min ≤ n − k + 1 dan mengenali sifat kode MDS.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Bukti Batas Singleton: d_min ≤ n − k + 1 untuk sembarang alfabet q-ary.</li>
      <li>Definisi kode MDS (d_min = n − k + 1).</li>
      <li>Sifat matriks: setiap k kolom G bebas linear dan setiap n − k kolom H bebas linear.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 2 §2.4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Singleton menyatakan d_min ≤ n − k + 1 untuk sembarang kode panjang n dan dimensi k = log_q(M) atas alfabet ukuran q. Kode yang mencapai kesamaan disebut MDS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_max = n − k + 1. 2) Cek kebebasan linear tiap n − k kolom H untuk membuktikan MDS. 3) Kapasitas koreksi maksimum MDS adalah t_max = ⌊(n − k)/2⌋.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada biner (q=2), Hamming [7,4,3] punya d_min = 3 &lt; 4 (bukan MDS); hanya pengulangan, SPC, dan trivial yang MDS. Atas GF(2⁸), RS[255, 223] mencapai d_min = 255 − 223 + 1 = 33 (MDS, t=16). Latihan: Hitung d_min dan t kode MDS [15, 9].</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas batas dimensi terhingga; bentuk asimtotiknya diulas bersama batas lain pada Subbab 5.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama penggunaan alfabet non-biner GF(2ᵐ) pada Reed-Solomon di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas Singleton ketat untuk kode biner panjang; untuk q = 2, batas Hamming dan Plotkin jauh lebih ketat.</p>

  </details>

  <details>
  <summary><h3>D. Batas Plotkin dan Batas Eksistensi Gilbert–Varshamov</h3></summary>

  <p><strong>Catatan:</strong> Membahas batas atas ketat untuk kode berjarak besar (Plotkin) dan batas bawah eksistensi kode (GV).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memakai Batas Plotkin untuk membuktikan kemustahilan kode serta Batas GV untuk menjamin eksistensi kode.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Batas Plotkin: untuk 2d &gt; n, ukuran kode biner M ≤ 2⌊d / (2d − n)⌋.</li>
      <li>Batas Gilbert–Varshamov: eksistensi [n, k, d] terjamin jika ∑ᵢ₌₀..d₋₂ C(n − 1, i) &lt; 2ⁿ⁻ᵏ.</li>
      <li>Celah antara batas bawah eksistensi GV dan batas atas Hamming/Plotkin.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 2 §2.2 &amp; §2.10; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Plotkin membatasi M ≤ 2⌊d/(2d − n)⌋ saat 2d &gt; n. Batas GV menjamin keberadaan kode linear [n, k, d] selama ∑ᵢ₌₀..d₋₂ C(n−1, i) &lt; 2ⁿ⁻ᵏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk uji Plotkin (2d &gt; n), bandingkan 2ᵏ terhadap 2⌊d/(2d − n)⌋. 2) Untuk uji GV, hitung S = ∑ᵢ₌₀..d₋₂ C(n−1, i) dan cari r terkecil sehingga 2ʳ &gt; S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode biner [10, 4, 6] mustahil ada karena 2d=12 &gt; 10 memberi Plotkin M ≤ 2⌊6/2⌋ = 6 &lt; 2⁴ = 16! Untuk n=15, d=5 lewat GV: ∑ᵢ₌₀..₃ C(14, i) = 1+14+91+364 = 470 &lt; 2⁹ = 512, jadi kode [15, 6, 5] dijamin ada. Latihan: Cari M_max kode biner n=7, d=4 dengan batas Plotkin.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas panjang terhingga; versi asimtotik H₂(δ) dibahas sekilas menuju Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta batas bersama Batas Hamming (Bab 3.E) dan Batas Singleton (Subbab 5.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Plotkin 2⌊d/(2d − n)⌋ ketika 2d ≤ n sehingga penyebut nol atau negatif.</p>

  </details>

  <details>
  <summary><h3>E. Kode Golay Biner [23, 12, 7] dan Kode Golay Diperluas [24, 12, 8]</h3></summary>

  <p><strong>Catatan:</strong> Membahas satu-satunya kode biner sempurna non-trivial untuk t &gt; 1 beserta perluasannya yang dipakai di misi Voyager.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan kesempurnaan Golay [23, 12, 7] dan menjelaskan sifat self-dual pada [24, 12, 8].</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Kesempurnaan G₂₃ [23, 12, 7] (t = 3): 1 + 23 + 253 + 1771 = 2048 = 2¹¹.</li>
      <li>Perluasan G₂₄ [24, 12, 8] (R = 1/2) yang bersifat self-dual (C = C⊥) dengan bobot kelipatan 4.</li>
      <li>Penerapan historis G₂₄ pada transmisi citra misi luar angkasa Voyager 1 dan 2.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 10 §10.1; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 5 §5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Golay biner G₂₃ adalah kode siklik [23, 12, 7] (t = 3). Perluasannya G₂₄ [24, 12, 8] bersifat self-dual dan seluruh kata sandinya berbobot 0, 8, 12, 16, atau 24.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung V₂(23, 3) = C(23,0)+C(23,1)+C(23,2)+C(23,3). 2) Pastikan 2¹²·V₂(23,3) = 2²³. 3) Gunakan matriks generator G₂₄ = [I₁₂ | B] dengan B simetris untuk pengkodean cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>V₂(23, 3) = 1 + 23 + 253 + 1.771 = 2.048 = 2¹¹ → 2¹² × 2.048 = 2²³ (sempurna!). Pada G₂₄ terdapat tepat 759 kata sandi berbobot 8. Latihan: Tunjukkan kode Golay terner [11, 6, 5] atas F₃ (t = 2) juga memenuhi Batas Sphere-Packing 3-ary.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur dan parameter G₂₃/G₂₄; dekoding IMLD Kasami atau hexacode di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup klasifikasi kode sempurna bersama Hamming (Bab 3.E) menuju kode siklik di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira [24, 12, 8] juga kode sempurna; 2¹² × (1+24+276+2024) = 2¹² × 2325 &lt; 2²⁴.</p>

  </details>

  <details>
  <summary><h3>F. Distribusi Bobot, Peluang Galat Tak Terdeteksi, dan Identitas MacWilliams</h3></summary>

  <p><strong>Catatan:</strong> Menghitung peluang galat lolos deteksi secara eksak dari spektrum bobot kata sandi kode linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung P_ue dari distribusi bobot Aᵢ dan menerapkan Identitas MacWilliams untuk kode dual.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Enumerator bobot W_C(x, y) = ∑ᵢ₌₀..ₙ Aᵢ xⁿ⁻ⁱ yⁱ.</li>
      <li>Rumus eksak BSC(p): P_ue(C) = ∑ᵢ₌d_min..ₙ Aᵢ pⁱ (1 − p)ⁿ⁻ⁱ.</li>
      <li>Identitas MacWilliams yang mengaitkan W_C⊥(x, y) dengan W_C(x + y, x − y).</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 7 §7.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 §3.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat tak terdeteksi terjadi ⇔ e ∈ C∖{0}. Dengan distribusi bobot Aᵢ, P_ue(C) = ∑ᵢ₌₁..ₙ Aᵢ pⁱ (1 − p)ⁿ⁻ⁱ, dan W_C(x, y) = 2⁻⁽ⁿ⁻ᵏ⁾ W_C⊥(x + y, x − y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Aᵢ (langsung atau via MacWilliams dari C⊥ yang lebih kecil). 2) Substitusikan ke ∑ Aᵢ pⁱ (1 − p)ⁿ⁻ⁱ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hamming (7,4) memiliki A₀=1, A₃=7, A₄=7, A₇=1 (dari dual Simplex [7,3,4]). Pada BSC(0,01): P_ue = 7(0,01)³(0,99)⁴ + 7(0,01)⁴(0,99)³ + (0,01)⁷ ≈ 6,79 × 10⁻⁶. Latihan: Hitung P_ue untuk SPC [4, 3, 2] (A₀=1, A₂=6, A₄=1) pada BSC(0,05).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada evaluasi analitik pada BSC; union bound kode panjang dibahas di Bab 15–16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur keandalan deteksi CRC (Bab 7) dan ECC RAM (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P_ue selalu ≤ 2⁻⁽ⁿ⁻ᵏ⁾; kode linear yang dirancang buruk dapat melampaui 2⁻⁽ⁿ⁻ᵏ⁾ untuk p tertentu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aritmetika Polinomial di atas F₂ dan Cincin Polinomial</h2></summary>

<p><strong>Catatan:</strong> Membangun fondasi aljabar polinomial biner F₂[x] sebagai mesin hitung bagi CRC (Bab 7), kode siklik (Bab 8), dan medan hingga GF(2ᵐ) (Bab 9).</p>

  <details>
  <summary><h3>A. Representasi Polinomial Vektor Biner dan Operasi Penjumlahan-Perkalian</h3></summary>

  <p><strong>Catatan:</strong> Memetakan vektor n-bit ke polinomial di F₂[x] beserta penjumlahan dan perkalian bebas-carry.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi vektor biner ke F₂[x] dan melakukan penjumlahan serta perkalian polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Korespondensi 1-ke-1 vektor (a₀..aₙ₋₁) ↔ a(x) = ∑ aᵢxⁱ.</li>
      <li>Penjumlahan dan pengurangan identik dengan XOR koefisien (−f(x) = f(x)).</li>
      <li>Perkalian polinomial sebagai konvolusi tanpa carry.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di F₂[x], koefisien berada di {0, 1} dengan f(x) + f(x) = 0. Perkalian xᵏ·f(x) menggeser bit sejauh k posisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah bit 1 menjadi suku xⁱ. 2) Tambah/kurang dengan XOR koefisien sejenis. 3) Kalikan distributif lalu hilangkan suku kembar genap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(x) = x³ + x + 1 dan g(x) = x² + 1: f + g = x³ + x² + x; f·g = x⁵ + x³ + x² + x³ + x + 1 = x⁵ + x² + x + 1. Latihan: Hitung (x⁴ + x² + 1)(x² + x + 1) di F₂[x].</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada F₂[x]; polinomial atas GF(2ᵐ) dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar pembagian polinomial (Subbab 6.B) dan CRC (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan carry ke pangkat x lebih tinggi saat menjumlahkan dua suku xᵏ yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma Pembagian Polinomial Euclidean di F₂[x]</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan pembagian bersusun polinomial F₂[x] untuk menghitung hasil bagi dan sisa CRC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membagi a(x) oleh g(x) di F₂[x] untuk memperoleh q(x) dan sisa r(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Teorema pembagian: a(x) = q(x)g(x) + r(x) dengan deg(r) &lt; deg(g).</li>
      <li>Langkah pembagian bersusun memakai XOR tanpa perbandingan besar koefisien.</li>
      <li>Interpretasi reduksi modulo a(x) mod g(x).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g(x) ≠ 0 di F₂[x], terdapat pasangan unik q(x), r(x) dengan a(x) = q(x)g(x) + r(x) dan deg(r) &lt; deg(g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai s(x) = a(x). 2) Selama deg(s) ≥ deg(g), XOR-kan x^(deg(s)−deg(g))·g(x) ke s(x) dan catat ke q(x). 3) Kembalikan r(x) = s(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bagi x⁶ + x⁴ + x + 1 oleh x³ + x + 1: langkah 1 XOR x³g(x) = x⁶+x⁴+x³ → sisa x³+x+1; langkah 2 XOR 1·g(x) → sisa 0 (q = x³+1, r = 0). Latihan: Hitung (x⁷ + x⁵ + x² + 1) mod (x³ + x + 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagian satu variabel di F₂[x]; rangkaian LFSR dibahas di Bab 7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam CRC (Bab 7), sindrom siklik (Bab 8), dan reduksi GF(2ᵐ) (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pembagian ketika deg(s) = deg(g); wajib berlanjut hingga deg(s) &lt; deg(g).</p>

  </details>

  <details>
  <summary><h3>C. Polinomial Tak-Tereduksi (Irreducible) dan Polinomial Primitif</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan polinomial tak-tereduksi di F₂[x] beserta syarat keprimitifannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menguji ketaktereduksian dan membedakan polinomial tak-tereduksi biasa dengan primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi polinomial tak-tereduksi sebagai analog bilangan prima di F₂[x].</li>
      <li>Syarat polinomial primitif berderajat m: tak-tereduksi dan periode terkecil n = 2ᵐ − 1.</li>
      <li>Contoh p₂(x) = x⁴ + x³ + x² + x + 1 (tak-tereduksi tapi periode 5, tak primitif).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.3; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial p(x) berderajat m tak-tereduksi jika tak terbagi polinomial derajat 1..m−1, dan disebut primitif jika periode terkecil n pembagi xⁿ + 1 adalah 2ᵐ − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek p(0)=1 dan p(1)=1 (jumlah suku ganjil). 2) Uji bagi oleh semua tak-tereduksi berderajat ≤ ⌊m/2⌋. 3) Cek p(x) ∤ (xᵈ + 1) untuk pembagi sejati d | (2ᵐ − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p₁(x) = x⁴+x+1 dan p₂(x) = x⁴+x³+x²+x+1 sama-sama tak-tereduksi (tak terbagi x, x+1, atau x²+x+1). Namun p₂(x)(x+1) = x⁵+1 (periode 5 &lt; 15) sehingga p₂ tak primitif, sedangkan p₁ primitif. Latihan: Buktikan x³+x²+1 primitif.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada uji derajat kecil (m ≤ 6); faktorisasi Berlekamp di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pemilihan CRC optimal (Bab 7) dan polinomial pembangun GF(2ᵐ) (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah suku ganjil pasti tak-tereduksi; x⁴ + x² + 1 = (x² + x + 1)² tereduksi.</p>

  </details>

  <details>
  <summary><h3>D. Cincin Kuosien F₂[x]/(xⁿ − 1) dan Pergeseran Siklik</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan pergeseran siklik vektor dengan perkalian x modulo xⁿ − 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung pergeseran siklik di F₂[x]/(xⁿ − 1) dan memfaktorkan xⁿ − 1 untuk n kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi cincin Rₙ = F₂[x]/(xⁿ − 1) dengan aturan xⁿ ≡ 1.</li>
      <li>Pergeseran siklik i langkah sama dengan xⁱ · c(x) mod (xⁿ − 1).</li>
      <li>Struktur ideal pada Rₙ sebagai padanan aljabar kode siklik.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 4 §4.1; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam F₂[x]/(xⁿ − 1) (di mana xⁿ − 1 = xⁿ + 1), mengalikan c(x) dengan x menghasilkan pergeseran siklik satu posisi karena xⁿ ≡ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis c(x) derajat &lt; n. 2) Kalikan xⁱ. 3) Ganti tiap xᵏ dengan x^(k mod n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 7, c(x) = 1 + x² + x³ digeser 4 langkah: x⁴c(x) = x⁴ + x⁶ + x⁷ ≡ 1 + x⁴ + x⁶ (mod x⁷+1). Faktorisasi x⁷+1 = (x+1)(x³+x+1)(x³+x²+1). Latihan: Hitung x⁵(1 + x + x⁴) mod (x⁷ + 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas cincin F₂[x]/(xⁿ − 1) sebelum konstruksi pembangkit kode siklik di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi aljabar langsung bagi ideal kode siklik pada Bab 8.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membedakan tanda xⁿ − 1 dan xⁿ + 1 di karakteristik 2; keduanya identik di F₂[x].</p>

  </details>

  <details>
  <summary><h3>E. Algoritma Euclidean Diperluas (EEA) di F₂[x] untuk FPB dan Invers</h3></summary>

  <p><strong>Catatan:</strong> Memaparkan EEA polinomial biner untuk mencari FPB dan invers perkalian modular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjalankan tabel EEA di F₂[x] untuk menghitung gcd dan invers a(x)⁻¹ mod m(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Algoritma Euclidean untuk menghitung gcd(a(x), b(x)) di F₂[x].</li>
      <li>Koefisien Bezout u(x)a(x) + v(x)m(x) = 1 untuk mencari invers modulo m(x).</li>
      <li>Aplikasi pada pembagian di GF(2ᵐ) serta Persamaan Kunci Reed-Solomon.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a(x), m(x)) = 1, EEA menghasilkan u(x) sehingga u(x)·a(x) ≡ 1 (mod m(x)), yakni invers a(x)⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set r₀=m, r₁=a, t₀=0, t₁=1. 2) Selama rᵢ ≠ 0, bagi rᵢ₋₁ dengan rᵢ → qᵢ, rᵢ₊₁ dan tᵢ₊₁ = tᵢ₋₁ ⊕ qᵢtᵢ. 3) Saat berhenti pada rₖ=1, invers = tₖ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Invers a(x) = x+1 mod (x³+x+1): r₀/r₁ memberi q₁ = x²+x, r₂ = 1, t₂ = 0 ⊕ (x²+x)(1) = x²+x. Uji: (x+1)(x²+x) = x³+x ≡ 1 (mod x³+x+1). Latihan: Cari invers (x²+1)⁻¹ mod (x³+x+1).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada EEA F₂[x]; versi Sugiyama terhenti dini untuk RS dibahas di Bab 13.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung invers elemen GF(2ᵐ) (Bab 9) dan dekoder Euclidean RS (Bab 13.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis pengurangan tᵢ₋₁ − qᵢtᵢ secara aritmetika biasa alih-alih XOR pada F₂[x].</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Cyclic Redundancy Check (CRC), LFSR, dan Standar Industri</h2></summary>

<p><strong>Catatan:</strong> Membahas teori dan implementasi CRC untuk deteksi galat: pembagian polinomial, LFSR, daya deteksi burst, standar CRC-16/CRC-32, dan notasi Koopman.</p>

  <details>
  <summary><h3>A. Prinsip Pengkodean dan Verifikasi CRC Sistematis</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan pengkodean CRC-r dengan menggeser pesan r bit lalu membubuhkan sisa modulo G(x).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung nilai CRC-r secara manual dan memverifikasi integritas frame di penerima.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Polinomial pesan M(x), pembangkit G(x) derajat r, dan frame T(x) = xʳM(x) ⊕ R(x).</li>
      <li>Sifat habis dibagi: T(x) ≡ 0 (mod G(x)) di F₂[x].</li>
      <li>Verifikasi penerima: sisa T'(x) mod G(x) = E(x) mod G(x).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pesan M(x) dan generator G(x) derajat r, nilai CRC adalah R(x) = (xʳ·M(x)) mod G(x) (deg(R) &lt; r), dan frame terkirim T(x) = xʳM(x) ⊕ R(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambah r nol di belakang M membentuk xʳM(x). 2) Bagi xʳM(x) oleh G(x) di F₂[x] memakai XOR hingga deg(sisa) &lt; r. 3) Ganti r nol dengan R(x). 4) Di penerima, bagi T'(x) oleh G(x); valid jika sisa = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pesan M = 1011 dan G = 1101 (r=3): x³M = 1011000. Bagi oleh 1101: 1011⊕1101=0110 → turun 0 (1100⊕1101=0001) → turun 00 → R = 100, sehingga T = 1011100. Latihan: Hitung CRC-4 untuk M = 110101 dengan G = 10011.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas CRC murni tanpa init atau xorOut; parameter komersial dibahas di Subbab 7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pembagian F₂[x] (Bab 6.B) menuju rangkaian LFSR pada Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan r bit nol di belakang pesan sebelum membagi dengan G(x).</p>

  </details>

  <details>
  <summary><h3>B. Implementasi Perangkat Keras LFSR dan Percepatan Tabel Perangkat Lunak</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan rangkaian LFSR pembagi G(x) dan metode tabel lookup 256-entri untuk perangkat lunak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merancang LFSR Galois untuk G(x) dan menggunakan tabel CRC per byte.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Register geser berumpan-balik (LFSR) dengan r flip-flop D dan gerbang XOR.</li>
      <li>Perbandingan arsitektur Fibonacci vs. Galois (XOR antar-register).</li>
      <li>Algoritma table-driven byte-by-byte (256 entri) dan slicing-by-8.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.3–4.4; Williams (1993, A Painless Guide to CRC Error Detection Algorithms, Rocksoft) §8–§10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LFSR Galois r-bit memperbarui register Rᵢ dengan umpan balik u = Rᵣ₋₁ ⊕ b_in pada posisi tap koefisien gᵢ = 1 dari G(x) = xʳ + ∑ gᵢxⁱ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi r register ke 0 (atau seed). 2) Geser bit pesan ke LFSR; pada akhir pesan, isi register adalah sisa CRC. 3) Di perangkat lunak, prakomputasi 256 sisa byte lalu proses table[(crc&gt;&gt;(r−8))^byte]^(crc&lt;&lt;8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk G(x) = x³ + x² + 1 (g₂=1, g₀=1), R₂'=R₁⊕u, R₁'=R₀, R₀'=u (u=R₂⊕b_in). Masukan MSB-first M = 1011 menghasilkan [R₂,R₁,R₀]: [0,0,0] → [1,0,1] → [1,1,1] → [1,1,0] → [1,0,0] (R=100!). Latihan: Lacak register untuk M = 1110.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada LFSR dan tabel 256-entri; instruksi CPU khusus seperti CRC32 x86 di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori CRC (Subbab 7.A) dengan sirkuit pengkode siklik (Bab 8.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyelaraskan arah geser bit (MSB-first vs LSB-first) dengan urutan tap polinomial.</p>

  </details>

  <details>
  <summary><h3>C. Kemampuan Deteksi Galat CRC: Tunggal, Ganda, Ganjil, dan Ledakan (Burst)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan syarat aljabar G(x) untuk menjamin deteksi 100% empat kelas pola galat utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan syarat G(x) untuk mendeteksi galat 1-bit, 2-bit, ganjil, dan burst hingga panjang r.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Deteksi 1-bit: G(x) punya ≥ 2 suku tak-nol (x⁰ = 1 dan suku lain).</li>
      <li>Deteksi 2-bit: G(x) ∤ (xᵏ + 1) untuk k &lt; n (terpenuhi bila G(x) primitif dan n ≤ 2ʳ − 1).</li>
      <li>Deteksi semua galat ganjil: (x + 1) | G(x); deteksi 100% burst panjang ≤ r.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat E(x) = xⁱ·B(x) lolos ⇔ G(x) | E(x). Bila G(0) = 1, setiap burst panjang b ≤ r memiliki deg(B) = b − 1 &lt; r = deg(G), sehingga G(x) mustahil membagi B(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan G(0) = 1. 2) Untuk burst b ≤ r, deteksi 100% terjamin; untuk b = r + 1, peluang lolos = 2⁻⁽ʳ⁻¹⁾. 3) Untuk mendeteksi semua galat ganjil, sertakan faktor (x + 1) pada G(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CRC-16 dengan G(x) = (x+1)(x¹⁵+x+1) (r=16, periode 32.767) mendeteksi 100% galat 1-bit, 100% galat 2-bit hingga 32.767 bit, 100% galat ganjil, dan 100% burst ≤ 16 bit (burst 17-bit lolos dengan peluang 2⁻¹⁵ ≈ 3,05×10⁻⁵). Latihan: Mengapa G(x) = x⁴ + x² gagal mendeteksi galat tunggal tertentu?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada deteksi galat CRC; koreksi 1-bit via tabel sindrom dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan CRC atas checksum (Bab 2.C) dan mendasari standar pada Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CRC-32 mendeteksi 100% galat 2-bit untuk panjang tak terbatas; dua bit berjarak satu periode G(x) tetap lolos.</p>

  </details>

  <details>
  <summary><h3>D. Standar Industri: CRC-16-CCITT, CRC-32 (IEEE 802.3), dan CRC-32C (Castagnoli)</h3></summary>

  <p><strong>Catatan:</strong> Membedah parameter lengkap standar CRC agar implementasi perangkat lunak/keras kompatibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menerapkan 6 parameter Rocksoft (width, poly, init, refIn, refOut, xorOut) untuk CRC-16 dan CRC-32.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Model Rocksoft CRC: width, poly, init, refIn, refOut, xorOut.</li>
      <li>Representasi normal vs. reflected (LSB-first) pada CRC-16/CCITT (0x1021).</li>
      <li>CRC-32 IEEE 802.3 (0x04C11DB7) vs. CRC-32C Castagnoli (0x1EDC6F41).</li>
      <li>Rujukan: Williams (1993, A Painless Guide to CRC Error Detection Algorithms, Rocksoft) §15–§16; IEEE Std 802.3 (Ethernet FCS) §3.2.9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk normal membuang xʳ (misal 0x04C11DB7), bentuk reflected membalik urutan bit (0xEDB88320). Nilai init = 0xFFFFFFFF dan xorOut = 0xFFFFFFFF melindungi terhadap sisipan/hilangnya byte nol di ujung frame.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan ke-6 parameter Rocksoft. 2) Jika refIn = true, proses bit LSB-first atau pakai poly reflected. 3) Mulai dengan init, lalu di akhir lakukan refOut dan XOR dengan xorOut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk masukan ASCII '123456789': CRC-32 IEEE 802.3 (init=0xFFFFFFFF, refIn/Out=true, xorOut=0xFFFFFFFF) menghasilkan 0xCBF43926; CRC-32C Castagnoli menghasilkan 0xE3069283. Latihan: Mengapa init = 0 gagal mendeteksi penambahan byte 0x00 di awal pesan?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada spesifikasi standar CRC-16/32; pemilihan jarak optimal dibahas di Subbab 7.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan konfigurasi praktis sebelum teori umum kode siklik pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai init = 0 tanpa xorOut pada CRC-32 Ethernet sehingga hasil tidak cocok dengan vektor uji '123456789'.</p>

  </details>

  <details>
  <summary><h3>E. Notasi Koopman dan Pemilihan Polinomial CRC Jarak Optimal</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemilihan polinomial CRC berdasarkan jarak Hamming (HD) hingga panjang payload tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi notasi normal ke notasi Koopman dan memilih polinomial CRC sesuai ukuran paket.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konversi notasi normal ke notasi Koopman (membuang suku +1 lalu geser kanan 1 bit).</li>
      <li>Profil HD = 3, 4, 5, 6 terhadap panjang data pada CRC 16-bit dan 32-bit.</li>
      <li>Keunggulan CRC-32C Castagnoli atas IEEE 802.3 pada payload panjang HD=4/6.</li>
      <li>Rujukan: Koopman &amp; Chakravarty (2004, Proc. IEEE DSN 2004, CRC Polynomial Selection) §2–§4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Koopman menuliskan polinomial derajat r dengan membuang +1 lalu menggeser kanan 1 bit: koopman = ((1 &lt;&lt; r) | poly_normal) &gt;&gt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konversi normal → Koopman dengan ((1&lt;&lt;r)|poly)&gt;&gt;1. 2) Tetapkan panjang paket maksimum L_max. 3) Pilih polinomial dari tabel Koopman dengan HD tertinggi hingga L_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CRC-32 IEEE 802.3 (0x04C11DB7 → penuh 0x104C11DB7 → Koopman 0x82608EDB) mencapai HD=4 hingga 91.607 bit; CRC-32C (Koopman 0x8F6E37A0) bertahan HD=4 hingga 114.663 bit dan HD=6 hingga 5.243 bit (ideal untuk blok 4 KiB). Latihan: Ubah CRC-16-CCITT 0x1021 menjadi notasi Koopman.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kriteria jarak Hamming; metode pencarian komputasi lengkap Koopman di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab CRC dan mengantar ke polinomial pembangkit kode siklik umum pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai heksadesimal normal, reversed, dan Koopman saat mengonfigurasi pustaka CRC.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kode Siklik Umum: Polinomial Pembangkit, Paritas, dan Sirkuit Pengkode</h2></summary>

<p><strong>Catatan:</strong> Memformalkan kode siklik sebagai ideal pada F₂[x]/(xⁿ − 1), penyusunan matriks G dan H siklik, sirkuit pengkode, dekoder Meggitt, dan Hamming siklik.</p>

  <details>
  <summary><h3>A. Definisi Ideal Siklik, Polinomial Pembangkit g(x), dan Syarat g(x) | (xⁿ − 1)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan setiap kode siklik [n, k] dibangkitkan oleh satu polinomial monik pembagi xⁿ − 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menguji syarat pembangkit g(x) | (xⁿ − 1) dan membangkitkan kata sandi siklik.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi kode siklik: tertutup terhadap penjumlahan linear dan pergeseran siklik.</li>
      <li>Teorema Ideal Utama: polinomial pembangkit unik g(x) berderajat r = n − k membagi xⁿ − 1.</li>
      <li>Pengkodean non-sistematis c(x) = u(x)·g(x) untuk deg(u) &lt; k.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.1; Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 4 §4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode linear C ⊆ F₂[x]/(xⁿ − 1) siklik ⇔ C adalah ideal yang dibangkitkan oleh faktor unik g(x) | (xⁿ − 1) berderajat n − k, dengan c(x) ∈ C ⇔ g(x) | c(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan xⁿ − 1 di F₂[x]. 2) Pilih g(x) | (xⁿ − 1) berderajat r. 3) Tetapkan k = n − r. 4) Bangkitkan kata sandi non-sistematis c(x) = u(x)·g(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x⁷ + 1 = (x+1)(x³+x+1)(x³+x²+1). Memilih g(x) = x³+x+1 menghasilkan kode siklik [7, 4]. Untuk u(x) = 1+x²+x³, c(x) = u(x)g(x) = 1+x+x²+x³+x⁴+x⁵+x⁶ = (1,1,1,1,1,1,1). Latihan: Sebutkan semua dimensi k kode siklik biner n = 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kode siklik biner panjang ganjil; kode kuasi-siklik dibahas di Bab 16.E.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan cincin F₂[x]/(xⁿ − 1) (Bab 6.D) dan memformalkan generator CRC (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih g(x) yang tidak membagi xⁿ − 1 sehingga pergeseran siklik keluar dari ruang kode.</p>

  </details>

  <details>
  <summary><h3>B. Polinomial Paritas h(x) dan Penyusunan Matriks G serta H Siklik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan polinomial paritas h(x) = (xⁿ − 1)/g(x) dan membentuk matriks G serta H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung h(x), membentuk matriks G dan H dari g(x) dan h*(x), serta memverifikasi G·Hᵀ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Polinomial paritas h(x) = (xⁿ − 1)/g(x) berderajat k dan resiprokal h*(x) = xᵏh(x⁻¹).</li>
      <li>Matriks G dari k pergeseran g(x) dan H dari n − k pergeseran h*(x).</li>
      <li>Konstruksi matriks sistematis G_sys = [P | Iₖ] dari sisa xⁿ⁻ᵏ⁺ⁱ mod g(x).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.2; Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 4 §4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial paritas h(x) = (xⁿ − 1)/g(x) memenuhi c(x)h(x) ≡ 0 (mod xⁿ − 1). Resiprokalnya h*(x) = xᵏh(x⁻¹) membangkitkan kode dual C⊥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung h(x) = (xⁿ+1)/g(x). 2) Isi baris G dengan pergeseran g(x). 3) Balik koefisien h(x) → h*(x) lalu isi baris H dengan pergeserannya. 4) Untuk G sistematis, isi paritas baris i dengan x^(r+i) mod g(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n=7, g(x)=1+x+x³: h(x) = 1+x+x²+x⁴, maka h*(x) = 1+x²+x³+x⁴. Baris 1 H = (1,0,1,1,1,0,0) dan baris 1 G = (1,1,0,1,0,0,0) → hasil kali = 1⊕0⊕0⊕1 = 0. Latihan: Susun G sistematis untuk g(x) = 1+x+x³ pada n=7.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada matriks kode siklik biner; matriks kuasi-siklik dibahas di Bab 16.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar matriks (Bab 4) dengan polinomial pembangkit (Subbab 8.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan koefisien h(x) menjadi h*(x) saat menyusun baris matriks H.</p>

  </details>

  <details>
  <summary><h3>C. Pengkodean Sistematis Polinomial dan Rangkaian Pengali/Pembagi Siklik</h3></summary>

  <p><strong>Catatan:</strong> Membahas pembentukan kata sandi siklik sistematis c(x) = xⁿ⁻ᵏu(x) + b(x) dan sirkuit gesernya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung kata sandi siklik sistematis dan melacak keadaan sirkuit pengkode (n − k)-stage.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Rumus sistematis c(x) = xⁿ⁻ᵏu(x) + (xⁿ⁻ᵏu(x) mod g(x)).</li>
      <li>Efisiensi register geser (n − k)-stage vs. k-stage (berbasis h(x)).</li>
      <li>Kontrol gerbang sakelar selama k siklus pesan dan n − k siklus paritas.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.3; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjaga pesan u(x) utuh di koefisien atas xⁿ⁻ᵏ..xⁿ⁻¹, dihitung sisa b(x) = xⁿ⁻ᵏu(x) mod g(x) lalu disusun c(x) = b(x) + xⁿ⁻ᵏu(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung xⁿ⁻ᵏu(x). 2) Bagi dengan g(x) di F₂[x] → sisa b(x). 3) Gabung c = (b₀..bᵣ₋₁, u₀..uₖ₋₁). 4) Di sirkuit (n−k)-stage: tutup umpan balik k siklus, lalu buka dan keluarkan register r siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n=7, k=4, g(x)=1+x+x³, u=(1,0,1,1) → x³u(x) = x³+x⁵+x⁶. Pembagian dengan x³+x+1 memberi q = x³+x²+x+1 dan sisa b(x) = 1, sehingga c = (1,0,0,1,0,1,1). Latihan: Hitung kata sandi sistematis u = (0,1,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengkodean siklik biner; pengkodean RS non-biner dibahas di Bab 11.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesamaan algoritma CRC (Bab 7.A) dengan pengkodean siklik sistematis.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan pesan u(x) di pangkat rendah tanpa menggeser xⁿ⁻ᵏ sehingga hasil tidak habis dibagi g(x).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Sindrom Siklik dan Dekoder Error-Trapping (Meggitt)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan sifat pergeseran sindrom siklik untuk dekoding Meggitt dan error-trapping.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung sindrom s(x) = r(x) mod g(x), menggesernya, dan menjalankan error-trapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Teorema pergeseran sindrom: sindrom x·r(x) adalah s⁽¹⁾(x) = x·s(x) mod g(x).</li>
      <li>Prinsip Dekoder Meggitt untuk mengoreksi bit pada pangkat tertinggi xⁿ⁻¹.</li>
      <li>Error-Trapping Decoder untuk galat tunggal atau burst pendek ≤ n − k.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.5; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 4 §4.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sindrom siklik s(x) = r(x) mod g(x) = e(x) mod g(x). Bila seluruh galat terkumpul dalam r = n − k posisi berurutan, penggeseran siklik hingga galat jatuh di posisi 0..r−1 membuat s⁽ⁱ⁾(x) identik dengan pola galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s(x) = r(x) mod g(x). 2) Jika w(s) ≤ t, pola galat tertangkap di register. 3) Jika belum, geser s ← (x·s(x)) mod g(x) dan ulangi hingga w(s) ≤ t, lalu koreksi dan geser balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [7,4,3] (g(x)=1+x+x³, t=1) dengan galat di x⁶ (s(x) = x⁶ mod g(x) = x²+1, bobot 2), satu geseran siklik x·s(x) mod g(x) = (x³+x) mod (x³+x+1) = 1 (bobot 1 ≤ t) langsung menangkap dan mengoreksi galat di x⁶! Latihan: Hitung s(x) dan jumlah geseran untuk galat e(x) = x⁴.</p>

  <h4>Batas Cakupan</h4>
  <p>Error-trapping murni efektif untuk galat tunggal/burst pendek; galat acak t ≥ 2 memakai BCH/RS (Bab 10–12).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi ruang dekoder siklik dibanding tabel standar berukuran 2ⁿ⁻ᵏ (Bab 5.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan putaran sebelum n siklus penuh atau lupa mengoreksi ulang register sindrom.</p>

  </details>

  <details>
  <summary><h3>E. Kode Hamming Siklik dan Kode Fire untuk Burst Error</h3></summary>

  <p><strong>Catatan:</strong> Membahas kode Hamming siklik berpolinomial primitif dan perluasannya menjadi Kode Fire pengoreksi burst.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan Hamming siklik [2ᵐ−1, 2ᵐ−1−m, 3] dan menyusun parameter Kode Fire.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Hamming siklik dengan g(x) = p(x) primitif derajat m (ekuivalen permutasi dengan Bab 3).</li>
      <li>Konstruksi Kode Fire g(x) = (xᶜ + 1)·p(x) untuk mengoreksi satu burst panjang ≤ l.</li>
      <li>Syarat deg(p) = m ≥ l, c ≥ 2l − 1, dan periode ρ ∤ c dengan panjang n = lcm(c, ρ).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 4 §4.6 &amp; Bab 20; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial primitif p(x) derajat m membangkitkan Hamming siklik [2ᵐ−1, 2ᵐ−1−m, 3]. Kode Fire g(x) = (xᶜ+1)p(x) (m ≥ l, c ≥ 2l−1, ρ ∤ c) memiliki n = lcm(c, ρ) dan mengoreksi burst ≤ l.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk Hamming siklik: pakai p(x) primitif derajat m. 2) Untuk Kode Fire burst l: pilih p(x) tak-tereduksi derajat m ≥ l (periode ρ), pilih c = 2l − 1 (ρ ∤ c), bentuk g(x)=(xᶜ+1)p(x), hitung r=c+m dan n=lcm(c, ρ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pilih p(x) = x⁴+x+1 (m=4, ρ=15) dan l=3: c = 2(3)−1 = 5 (15 ∤ 5), r = 5+4 = 9, n = lcm(5,15) = 15 → Kode Fire [15, 6] mengoreksi burst ≤ 3 bit. Latihan: Rancang Kode Fire untuk l = 4 dengan p(x) derajat 5 (ρ = 31).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Hamming siklik dan Kode Fire biner; sistem burst modern memakai RS + interleaving (Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kode Hamming (Bab 3) dengan medan hingga GF(2ᵐ) (Bab 9) dan burst error (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih c kelipatan periode ρ sehingga xᶜ+1 dan p(x) berbagi faktor dan merusak kapasitas burst Kode Fire.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Konstruksi Medan Hingga (Galois Field) GF(2ᵐ) dan Polinomial Primitif</h2></summary>

<p><strong>Catatan:</strong> Membangun aritmetika medan hingga GF(2ᵐ): aksioma medan, tabel lengkap GF(2³), tabel log/antilog O(1), polinomial minimal, serta standar GF(2⁸) 0x11D.</p>

  <details>
  <summary><h3>A. Aksioma Medan Hingga F_q dan Karakteristik 2 pada GF(2ᵐ)</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aksioma medan hingga agar tambah, kurang, kali, dan bagi tertutup tanpa pembagi nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan grup, gelanggang, dan medan serta menjelaskan sifat karakteristik 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Aksioma medan: grup penjumlahan, grup perkalian tak-nol, dan sifat distributif.</li>
      <li>Teorema eksistensi dan ketunggalan GF(pᵐ) untuk prima p dan m ≥ 1.</li>
      <li>Sifat karakteristik 2: β + β = 0 dan identitas Frobenius (α + β)² = α² + β².</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.1–2.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan GF(2ᵐ) memiliki 2ᵐ elemen dengan β + β = 0. Ke-(2ᵐ − 1) elemen tak-nol membentuk grup siklik GF(2ᵐ)* yang dibangkitkan oleh elemen primitif α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan GF(2ᵐ) (bukan mod 2ᵐ) untuk aritmetika bit/byte. 2) Terapkan (a + b)² = a² + b² untuk menyederhanakan kuadrat di karakteristik 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di GF(2ᵐ), (α + α²)² = α² + α⁴. Sebaliknya, Z₈ bukan medan karena 2×4 ≡ 0 (mod 8) (2 tak punya invers). Latihan: Buktikan (a + b)⁴ = a⁴ + b⁴ di GF(2ᵐ).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada GF(2ᵐ); medan GF(pᵐ) untuk prima ganjil p ≥ 3 diulas sepintas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak bagi tabel GF(2³) (Subbab 9.B) serta BCH/RS (Bab 10–11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira GF(2⁸) identik dengan aritmetika integer modulo 256.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Eksplisit GF(2³) dengan Polinomial Primitif p(x) = x³ + x + 1</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel lengkap 8 elemen GF(2³) dalam representasi pangkat, polinomial, dan vektor biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menurunkan seluruh elemen GF(2³) dari α³ = α + 1 dan melakukan operasi tambah serta kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penetapan akar primitif α memenuhi p(α) = α³ + α + 1 = 0 (α³ = α + 1).</li>
      <li>Tabel 8 elemen GF(2³): 0, 1, α, α², α³=α+1, α⁴=α²+α, α⁵=α²+α+1, α⁶=α²+1.</li>
      <li>Penjumlahan dengan vektor/XOR dan perkalian dengan penjumlahan eksponen mod 7.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GF(2³) = F₂[x]/(x³+x+1) memiliki relasi α³ = α + 1 sehingga setiap elemen tak-nol unik dinyatakan sebagai αⁱ (0 ≤ i ≤ 6) atau polinomial a₂α²+a₁α+a₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan α⁰=1 (001), α¹=α (010), α²=α² (100). 2) Kalikan α berulang kali dengan mengganti α³ → α+1. 3) Pastikan α⁷ = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel GF(2³): α³=α+1 (011), α⁴=α²+α (110), α⁵=α²+α+1 (111), α⁶=α²+1 (101). Contoh: α³+α⁵ = (011)⊕(111) = (100) = α²; α⁴·α⁵ = α^(9 mod 7) = α². Latihan: Bangun tabel GF(2³) memakai p₂(x) = x³+x²+1.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan GF(2³) sebagai model lengkap; medan lebih besar dibahas di Subbab 9.C dan 9.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tabel referensi hitung untuk seluruh contoh BCH (Bab 10) dan RS (Bab 11–13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan eksponen saat menjumlahkan elemen (mengira α² + α³ = α⁵); penjumlahan wajib dalam bentuk vektor.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian dan Pembagian Cepat Menggunakan Tabel Logaritma (log/antilog)</h3></summary>

  <p><strong>Catatan:</strong> Membahas teknik perangkat lunak O(1) untuk mengalikan dan membagi elemen GF(2ᵐ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun tabel gf_exp dan gf_log serta menghitung a·b, a/b, dan a⁻¹ di GF(2ᵐ).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Tabel antilogaritma exp[i] = αⁱ dan logaritma diskret log[val] = i.</li>
      <li>Rumus O(1): a·b = exp[(log[a]+log[b]) mod q] dan a/b = exp[(log[a]−log[b]+q) mod q].</li>
      <li>Penanganan khusus kasus a = 0 atau b = 0.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 5 §5.3; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 3 §3.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk q = 2ᵐ − 1, dua tabel gf_exp[0..2q−1] dan gf_log[1..q] mereduksi perkalian dan pembagian medan hingga menjadi operasi penjumlahan indeks modulo q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bangun gf_exp dengan geser kiri + XOR polinomial primitif bila meluap. 2) Isi gf_log[gf_exp[i]] = i. 3) Cek nol dahulu sebelum mengakses gf_log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di GF(2³) (q=7): (110)/(111) = α⁴/α⁵ = α^(4−5+7 mod 7) = α⁶ = (101). Cek: (101)·(111) = α⁶·α⁵ = α⁴ = (110). Latihan: Hitung (011)⁻¹ dan (101)·(011)/(110).</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis untuk m ≤ 16; medan kriptografi besar memakai pengali biner langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada dekoder RS (Bab 12–13) serta RAID-6 dan QR Code (Bab 17–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakses gf_log[0] atau lupa menambah q sebelum modulo ketika log[a] &lt; log[b].</p>

  </details>

  <details>
  <summary><h3>D. Orde Elemen, Himpunan Konjugat Siklotomik, dan Polinomial Minimal</h3></summary>

  <p><strong>Catatan:</strong> Membahas orde elemen dan koset siklotomik untuk menyusun polinomial minimal Mᵢ(x) di atas F₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menentukan orde elemen, koset siklotomik, dan polinomial minimal M_β(x) atas F₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Orde elemen ord(β) | (2ᵐ − 1) menurut Teorema Lagrange.</li>
      <li>Konjugat Frobenius: jika β akar f(x) ∈ F₂[x], maka β², β⁴, ... juga akarnya.</li>
      <li>Rumus polinomial minimal M_β(x) = ∏_{γ ∈ C_β} (x − γ).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 2 §2.4; Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 3 §3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial minimal M_β(x) atas F₂ adalah polinomial monik derajat terkecil di F₂[x] berakar β, berbentuk ∏ (x + γ) atas koset siklotomik {β, β², β⁴, ...}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung koset siklotomik β, β², ... mod (2ᵐ − 1) hingga berulang. 2) Kalikan faktor (x + γ) di GF(2ᵐ); koefisien akhir pasti di {0, 1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di GF(2⁴) (x⁴+x+1, mod 15): koset α¹ = {α,α²,α⁴,α⁸} → M₁(x) = x⁴+x+1; koset α³ = {α³,α⁶,α¹²,α⁹} → M₃(x) = x⁴+x³+x²+x+1; koset α⁵ = {α⁵,α¹⁰} → M₅(x) = x²+x+1. Latihan: Tentukan semua koset siklotomik di GF(2³).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada polinomial minimal atas F₂; perluasan atas medan antara di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku polinomial pembangkit kode BCH pada Bab 10.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira derajat M_β(x) selalu sama dengan m; elemen submedan (seperti α⁵ di GF(2⁴)) memiliki derajat pembagi sejati m.</p>

  </details>

  <details>
  <summary><h3>E. Standar GF(2⁸) pada Reed-Solomon, QR Code, dan RAID-6</h3></summary>

  <p><strong>Catatan:</strong> Membahas konstruksi GF(256) byte-level dan perbedaan polinomial reduksi 0x11D vs. 0x11B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu melakukan perkalian xtime (· α) dan perkalian Rusia di GF(2⁸) dengan polinomial 0x11D.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Polinomial primitif 0x11D (x⁸ + x⁴ + x³ + x² + 1) pada CCSDS, QR Code, CIRC, dan RAID-6.</li>
      <li>Perbedaan dengan 0x11B (x⁸ + x⁴ + x³ + x + 1) pada AES (tak primitif, 0x02 berorde 51).</li>
      <li>Operasi bitwise xtime(a) dan perkalian penuh 8-bit.</li>
      <li>Rujukan: ISO/IEC 18004:2015 (QR Code) §7.5; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 3 &amp; Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di GF(2⁸) (0x11D), x⁸ ≡ x⁴+x³+x²+1 (0x1D). Mengalikan byte a dengan α (0x02) cukup menggeser kiri 1 bit lalu XOR 0x1D jika MSB sebelumnya 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) xtime(a): t = (a&lt;&lt;1)&amp;0xFF; jika a&amp;0x80 kembalikan t^0x1D, selainnya t. 2) Perkalian a·b: akumulasi p^=a saat bit b&amp;1 aktif, lalu a=xtime(a), b&gt;&gt;=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>0x57 · 0x83 di GF(2⁸) (0x11D): bit 0 memberi 0x57; bit 1 (xtime=0xAE) memberi 0x57^0xAE=0xF9; geser berulang hingga a₇=0xC8 memberi p = 0xF9^0xC8 = 0x31! Latihan: Hitung xtime(0x9A) dan 0x53 · 0xCA di GF(2⁸) (0x11D).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada basis polinomial GF(2⁸); basis normal Massey-Omura di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin aritmetika byte-level bagi Bab 11–13, RAID-6 (Bab 17.B), dan QR Code (Bab 18.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai polinomial AES 0x11B pada kode Reed-Solomon yang mensyaratkan elemen pembangkit berorde 255 seperti 0x02 pada 0x11D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kode BCH Biner: Polinomial Minimal, Jarak Rancangan, dan Koreksi Acak</h2></summary>

<p><strong>Catatan:</strong> Membahas kode BCH biner sebagai perluasan siklik kode Hamming untuk mengoreksi banyak galat bit acak secara simultan.</p>

  <details>
  <summary><h3>A. Konstruksi Polinomial Pembangkit BCH dari Polinomial Minimal</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan g(x) kode BCH primitif berkapasitas koreksi t galat via lcm polinomial minimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun polinomial pembangkit g(x) kode BCH biner berjarak rancangan δ = 2t + 1 dari polinomial minimal GF(2ᵐ).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Kode BCH primitif panjang n = 2ᵐ − 1 dengan 2t akar berurutan α, α², ..., α²ᵗ.</li>
      <li>Reduksi pangkat ganjil: g(x) = lcm(M₁(x), M₃(x), ..., M₂ₜ₋₁(x)) karena M₂ᵢ(x) = Mᵢ(x).</li>
      <li>Batas bit paritas: n − k = deg(g) ≤ m·t.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode BCH biner primitif pengoreksi t galat berpanjang n = 2ᵐ − 1 memiliki g(x) = lcm(M₁(x), M₃(x), ..., M₂ₜ₋₁(x)), dengan Mᵢ(x) polinomial minimal αⁱ ∈ GF(2ᵐ) atas F₂ dan deg(g) ≤ m·t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan m dari n = 2ᵐ − 1 dan target t. 2) Cari M₁(x), M₃(x), ..., M₂ₜ₋₁(x) di GF(2ᵐ). 3) Hilangkan duplikat koset siklotomik lalu kalikan polinomial minimal berbeda menjadi g(x). 4) Hitung k = n − deg(g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 15 (m = 4, p(x) = x⁴+x+1): t = 1 memberi g(x) = M₁(x) = x⁴+x+1 → BCH(15, 11, 3). Untuk t = 2 (δ = 5), g(x) = (x⁴+x+1)(x⁴+x³+x²+x+1) = x⁸+x⁷+x⁶+x⁴+1 → BCH(15, 7, 5). Untuk t = 3 (δ = 7), kalikan M₅(x) = x²+x+1 → BCH(15, 5, 7). Latihan: Hitung k dan bit paritas BCH(31, k) untuk t = 2 dan t = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada BCH biner primitif narrow-sense (b = 1); BCH non-primitif dan non-biner umum di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan polinomial minimal (Bab 9.D) dan menjembatani ke Reed-Solomon di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan M₁(x)·M₂(x)·M₃(x)·M₄(x) tanpa lcm sehingga g(x) memuat faktor ganda dan tidak membagi xⁿ − 1.</p>

  </details>

  <details>
  <summary><h3>B. Bukti Batas BCH (d_min ≥ δ) melalui Matriks Vandermonde</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa 2t akar berurutan menjamin jarak minimum kode minimal δ = 2t + 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan Batas BCH dengan determinan Vandermonde di GF(2ᵐ) dan membedakan δ dari d_min sejati.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks cek paritas H_BCH dengan entri α^(i·j) untuk 1 ≤ i ≤ 2t dan 0 ≤ j ≤ n − 1.</li>
      <li>Kebebasan linear setiap 2t kolom berbeda via determinan Vandermonde tak-nol.</li>
      <li>Jarak rancangan δ = 2t + 1 sebagai batas bawah vs. jarak sejati d_min ≥ δ.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 5 §5.1; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas BCH menyatakan jika g(x) memuat δ − 1 pangkat berurutan αᵇ, αᵇ⁺¹, ..., αᵇ⁺δ⁻² sebagai akar, maka d_min ≥ δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil δ − 1 kolom sembarang dari H_BCH pada posisi j₁ &lt; ... &lt; j_{δ−1}. 2) Faktorkan α^(b·j_r) dari tiap kolom untuk membentuk matriks Vandermonde atas X_r = α^(j_r). 3) Karena semua X_r berbeda di GF(2ᵐ), determinan ∏(X_s − X_r) ≠ 0 sehingga tiada kata sandi berbobot ≤ δ − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada BCH(31, 16) dengan t = 3 (δ = 7), deg(g) = 15 dan H berukuran 6 × 31 atas GF(2⁵). Setiap 6 kolom H membentuk determinan Vandermonde tak-nol sehingga d_min ≥ 7 terjamin. Pada BCH [23, 12] dengan 4 akar berurutan (δ = 5), jarak sejatinya mencapai d_min = 7 (Golay). Latihan: Buktikan bahwa menambah akar α⁰ = 1 ke BCH(15, 7, 5) menghasilkan kode [15, 6] dengan d_min ≥ 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas BCH klasik; perbaikan batas Hartmann-Tzeng dan Roos di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian sifat MDS pada Reed-Solomon (Bab 11.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap d_min selalu tepat sama dengan δ; batas BCH hanya memberi batas bawah d_min ≥ δ.</p>

  </details>

  <details>
  <summary><h3>C. Pengkodean Sistematis dan Contoh Lengkap BCH(15, 7, 5)</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan penyusunan kata sandi sistematis BCH(15, 7, 5) dan verifikasi akar sindrom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu melakukan pengkodean sistematis BCH(15, 7, 5) serta memverifikasi c(α) = c(α³) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembangkit BCH(15, 7, 5): g(x) = x⁸ + x⁷ + x⁶ + x⁴ + 1 (biner 111010001).</li>
      <li>Rumus sistematis c(x) = x⁸u(x) + (x⁸u(x) mod g(x)) untuk pesan 7-bit u(x).</li>
      <li>Verifikasi akar c(α) = 0 dan c(α³) = 0 di GF(2⁴).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.2; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode BCH(15, 7, 5) memetakan 7 bit data u(x) menjadi 15 bit c(x) = b(x) + x⁸u(x) dengan b(x) = x⁸u(x) mod g(x), deg(b) ≤ 7, dan c(αⁱ) = 0 untuk i = 1..4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Geser u(x) sebesar 8 bit menjadi x⁸u(x). 2) Bagi x⁸u(x) dengan g(x) = x⁸ + x⁷ + x⁶ + x⁴ + 1 di F₂[x] untuk mendapat sisa b(x). 3) Gabungkan c(x) = b(x) + x⁸u(x). 4) Uji c(α) = 0 di GF(2⁴).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pesan tunggal u(x) = 1 (vektor 0000001), x⁸ mod g(x) = x⁷ + x⁶ + x⁴ + 1, sehingga c(x) = x⁸ + x⁷ + x⁶ + x⁴ + 1 = g(x) berbobot tepat 5 = d_min. Untuk u(x) = 1 + x⁶ (1000001), x⁸u(x) = x¹⁴ + x⁸ dibagi g(x) memberi sisa b(x) = x⁵ + x⁴ + x³ + 1, sehingga c(x) = x¹⁴ + x⁸ + x⁵ + x⁴ + x³ + 1. Latihan: Hitung kata sandi sistematis BCH(15, 7, 5) untuk pesan u(x) = x + x².</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengkodean sistematis BCH biner; penguraiannya dibahas di Subbab 10.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pembagian siklik (Bab 8.C) pada kode multi-galat nyata t = 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa α¹⁵ = 1 saat menyederhanakan pangkat tinggi ketika mengecek c(α³) = 0 di GF(2⁴).</p>

  </details>

  <details>
  <summary><h3>D. Penguraian Sindrom BCH Biner dan Penyelesaian Analitik t = 2</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan prosedur dekoding BCH biner dengan fokus pada rumus tertutup kuadratik untuk t = 2 di GF(2ᵐ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung sindrom S₁, S₃, menyusun σ(x), dan menemukan dua lokasi galat pada BCH(15, 7, 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Sindrom Sⱼ = r(αʲ) dan sifat karakteristik-2: S₂ⱼ = Sⱼ² pada kode biner.</li>
      <li>Rumus tertutup t ≤ 2: σ(x) = 1 + S₁x + ((S₃ + S₁³)/S₁)·x².</li>
      <li>Pencarian akar σ(α⁻ⁱ) = 0 (Chien search) dan pembalikan bit.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.3–6.4; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk BCH biner t = 2, identitas Newton memberi S₁ = X₁ + X₂ dan S₃ = S₁³ + σ₂S₁. Jika S₁ ≠ 0, diperoleh σ₁ = S₁ dan σ₂ = (S₃ + S₁³)/S₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung S₁ = r(α) dan S₃ = r(α³). 2) Jika S₁ = S₃ = 0, bebas galat. 3) Jika S₁ ≠ 0 dan S₃ = S₁³, 1 galat di posisi log_α(S₁). 4) Jika S₁ ≠ 0 dan S₃ ≠ S₁³, bentuk σ(x) = 1 + S₁x + ((S₃ + S₁³)/S₁)x², cari akar β₁, β₂, dan balik bit posisi log_α(βₗ⁻¹).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal r(x) = x² + x⁷ pada BCH(15, 7, 5) (α⁴ = α+1). S₁ = α² + α⁷ = α² + (α³+α+1) = α¹²; S₃ = α⁶ + α²¹ = α⁶ + α⁶ = 0. Karena S₁³ = α³⁶ = α⁶, maka σ₂ = (0 + α⁶)/α¹² = α⁹. Jadi σ(x) = 1 + α¹²x + α⁹x² = (1 + α²x)(1 + α⁷x), menunjuk tepat posisi 2 dan 7. Latihan: Uraikan vektor terima dengan S₁ = α⁵ dan S₃ = 1 pada BCH(15, 7, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup berlaku untuk t ≤ 2; t ≥ 3 memakai Berlekamp-Massey (Bab 12.C). Tidak perlu algoritma Forney karena magnitudo biner selalu 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penyederhanaan khas BCH biner sebelum masuk kasus non-biner Reed-Solomon (Bab 11–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus σ₂ = (S₃ + S₁³)/S₁ saat S₁ = 0 dan S₃ ≠ 0; kondisi ini menandakan ≥ 3 galat tak terkoreksi.</p>

  </details>

  <details>
  <summary><h3>E. Kode BCH Diperpendek pada Pengontrol NAND Flash (SSD)</h3></summary>

  <p><strong>Catatan:</strong> Membahas penerapan kode BCH biner terpendek (shortened BCH) untuk melindungi sel memori NAND Flash pada SSD.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung parameter m, jumlah bit paritas, dan laju kode BCH terpendek untuk sektor 512 B atau 1 KiB.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemendekan BCH (2ᵐ − 1, k) untuk sektor 4.096 bit (512 B) atau 8.192 bit (1 KiB).</li>
      <li>Kebutuhan m = 13 (n_induk = 8.191) untuk 512 B dan m = 14 (n_induk = 16.383) untuk 1 KiB.</li>
      <li>Overhead paritas m·t terhadap area spare (OOB) serta transisi SSD modern ke LDPC.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.2 &amp; Bab 16; Micheloni dkk. (2010, Inside NAND Flash Memories, ISBN 978-9048194308) Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k_data bit data dan kapasitas koreksi t bit, dipilih m terkecil dengan k_data + m·t ≤ 2ᵐ − 1. Kode induk (2ᵐ − 1, 2ᵐ − 1 − m·t) di-shortening menjadi (k_data + m·t, k_data, ≥ 2t + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan k_data (bit) dan target t dari laju galat mentah (RBER) NAND. 2) Cari m terkecil agar 2ᵐ − 1 ≥ k_data + m·t. 3) Hitung bit paritas m·t terhadap kapasitas spare area. 4) Evaluasi laju R = k_data / (k_data + m·t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sektor NAND 1 KiB (k_data = 8.192 bit) dengan area spare 56 byte (= 448 bit) memakai m = 14 (n_induk = 16.383). Kapasitas koreksi maksimumnya t = ⌊448 / 14⌋ = 32 bit per 1 KiB, panjang sektor terkode 8.640 bit, dan laju R = 8.192 / 8.640 ≈ 94,8%. Latihan: Jika area spare hanya 28 byte per sektor 512 B (4.096 bit), tentukan m dan t maksimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ECC hard-decision BCH untuk NAND Flash; skema soft-sensing LDPC pada TLC/QLC dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik shortening (Bab 4.E) dan konstruksi BCH (Bab 10.A) ke rekayasa penyimpanan SSD.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih m = 13 untuk data 8.192 bit; 2¹³ − 1 = 8.191 sudah lebih kecil daripada ukuran data sebelum ditambah paritas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kode Reed-Solomon: Konstruksi Simbol Non-Biner dan Kode MDS</h2></summary>

<p><strong>Catatan:</strong> Membahas kode Reed-Solomon (RS) di atas GF(2ᵐ) sebagai kode BCH non-biner berjarak maksimum (MDS), konstruksi g(x), ketahanan burst, dan interpretasi GFFT.</p>

  <details>
  <summary><h3>A. Definisi Reed-Solomon sebagai Kode BCH Non-Biner Panjang n = 2ᵐ − 1</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan polinomial pembangkit RS berkoefisien di GF(2ᵐ) dengan polinomial minimal berderajat tepat satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun polinomial pembangkit g(x) kode RS(n, k) atas GF(2ᵐ) untuk koreksi t simbol.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Spesialisasi BCH q-ary saat q = 2ᵐ dan n = q − 1 = 2ᵐ − 1.</li>
      <li>Setiap polinomial minimal atas GF(2ᵐ) berbentuk faktor linear (x + αⁱ).</li>
      <li>Rumus g(x) = ∏_{i=b..b+2t−1} (x + αⁱ) berderajat tepat 2t (lazim b = 0 atau b = 1).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Reed-Solomon RS(n, k) atas GF(2ᵐ) berpanjang n = 2ᵐ − 1 simbol (m bit/simbol), dimensi k = n − 2t, dan 2t simbol paritas dengan g(x) = ∏_{i=b}^{b+2t−1} (x + αⁱ) ∈ GF(2ᵐ)[x] berderajat tepat 2t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih GF(2ᵐ) (n = 2ᵐ − 1) dan target t simbol. 2) Tetapkan eksponen awal b (1 untuk narrow-sense atau 0). 3) Kalikan 2t faktor linear (x + αᵇ)...(x + αᵇ⁺²ᵗ⁻¹) di GF(2ᵐ). 4) Hitung k = n − 2t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk RS(7, 3) (t = 2, b = 1) atas GF(2³) (p(x) = x³+x+1): (x+α)(x+α²) = x²+α⁴x+α³ dan (x+α³)(x+α⁴) = x²+α⁶x+1. Perkalian keduanya memberi g(x) = x⁴ + α³x³ + x² + αx + α³ (deg = 4, k = 3). Latihan: Hitung g(x) untuk RS(7, 5) (t = 1, b = 1) atas GF(2³).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada RS primitif panjang n = 2ᵐ − 1; versi terpendek dibahas di Subbab 11.E dan RS perluasan ganda-paritas di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan tabel medan GF(2ᵐ) (Bab 9) dan menyiapkan pengkodean sistematis pada Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai polinomial minimal atas F₂ alih-alih faktor linear (x + αⁱ) di GF(2ᵐ), yang menghasilkan kode biner berdimensi lebih kecil.</p>

  </details>

  <details>
  <summary><h3>B. Bukti Sifat MDS Reed-Solomon dan Ketahanan terhadap Burst Error Biner</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa RS selalu mencapai Batas Singleton (d_min = n − k + 1) dan unggul melawan burst error biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan sifat MDS RS serta menghitung panjang burst bit berurutan maksimum yang dijamin terkoreksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembuktian d_min = 2t + 1 = n − k + 1 dari batas bawah BCH dan batas atas Singleton.</li>
      <li>Jaminan koreksi burst bit acak sepanjang hingga B_max = (t − 1)m + 1 bit berurutan.</li>
      <li>Perbandingan efisiensi paritas RS vs. BCH biner pada kanal burst.</li>
      <li>Rujukan: Huffman &amp; Pless (2003, Fundamentals of Error-Correcting Codes, ISBN 978-0521782807) Bab 5 §5.2; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 9 §9.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena g(x) memuat 2t akar berurutan, Batas BCH memberi d_min ≥ 2t + 1 = n − k + 1, sementara Batas Singleton membatasi d_min ≤ n − k + 1. Maka d_min = n − k + 1 (MDS). Burst bit sepanjang B_max = (t − 1)m + 1 paling banyak merusak t simbol bertetangga sehingga 100% terkoreksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_min = n − k + 1 dan t = ⌊(n − k)/2⌋. 2) Untuk simbol m-bit, hitung burst bit terburuk yang selalu muat dalam ≤ t simbol berturut-turut: B_max = (t − 1)m + 1 bit (tanpa syarat perataan batas byte).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode CCSDS/NASA RS(255, 223) atas GF(2⁸) (m = 8, 2t = 32, d_min = 33, t = 16) menjamin koreksi 100% burst sembarang hingga B_max = (16 − 1)×8 + 1 = 121 bit berurutan (atau 128 bit jika sejajar batas byte). Latihan: Hitung B_max untuk RS(63, 55) atas GF(2⁶).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada koreksi simbol murni tanpa erasure; gabungan galat + penghapusan (2v + e ≤ 2t) dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat Batas Singleton (Bab 5.C) dengan aplikasi burst media penyimpanan pada Bab 14 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira t simbol selalu mengoreksi burst t·m bit di posisi sembarang; pergeseran 1 bit dari batas simbol membuat burst t·m bit menyentuh t + 1 simbol.</p>

  </details>

  <details>
  <summary><h3>C. Pengkodean Sistematis Reed-Solomon atas GF(2ᵐ)</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan pembagian polinomial di GF(2ᵐ)[x] untuk menghasilkan simbol paritas sistematis Reed-Solomon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung simbol paritas sistematis RS(n, k) dan memverifikasi c(αⁱ) = 0 untuk seluruh akar generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Rumus sistematis c(x) = x²ᵗu(x) + (x²ᵗu(x) mod g(x)) di GF(2ᵐ)[x].</li>
      <li>Pembagian polinomial dengan pengali koefisien di GF(2ᵐ) dan penjumlahan XOR.</li>
      <li>Sirkuit LFSR pembagi berbasis pengali konstanta g₀..g₂ₜ₋₁ ∈ GF(2ᵐ).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan pesan k-simbol u(x) dengan uᵢ ∈ GF(2ᵐ), sisa b(x) = x²ᵗu(x) mod g(x) berderajat ≤ 2t − 1 menjadi 2t simbol paritas pada kata sandi sistematis c(x) = b(x) + x²ᵗu(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk x²ᵗu(x). 2) Dari pangkat xⁿ⁻¹ turun ke x²ᵗ, ambil koefisien terdepan qⱼ lalu XOR-kan qⱼ·g(x)·x^(j−2t) memakai perkalian GF(2ᵐ). 3) Sisa berderajat &lt; 2t adalah paritas b(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) (g(x) = x⁴+α³x³+x²+αx+α³) dan pesan u(x) = 1 + αx + α²x², x⁴u(x) = α²x⁶ + αx⁵ + x⁴. Pembagian di GF(2³)[x] menghasilkan sisa b(x) = α⁶x³ + α⁵x² + α⁴x + α³ dan c(x) = α²x⁶ + αx⁵ + x⁴ + α⁶x³ + α⁵x² + α⁴x + α³. Latihan: Verifikasi bahwa c(α) = 0 dan c(α²) = 0 pada kata sandi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengkodean domain waktu (pembagian polinomial); pengkodean berbasis evaluasi titik dibahas di Subbab 11.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan kata sandi c(x) yang langsung diuji oleh dekoder RS pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan seluruh koefisien g(x) oleh qⱼ ∈ GF(2ᵐ) atau memakai aritmetika integer biasa.</p>

  </details>

  <details>
  <summary><h3>D. Pandangan Asli Reed–Solomon (Evaluasi Polinomial) dan Transformasi Fourier GF (GFFT)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan definisi asli RS (1960) sebagai evaluasi polinomial pesan dengan pandangan spektral via GFFT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memetakan kata sandi RS melalui evaluasi polinomial dan menjelaskan ekuivalensinya dengan spektrum nol GFFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Konstruksi Reed &amp; Solomon (1960): koefisien pesan P(x) berderajat &lt; k dievaluasi pada (α⁰, ..., αⁿ⁻¹).</li>
      <li>Transformasi GFFT: Cⱼ = c(αʲ) dan invers IGFFT cᵢ = ∑ Cⱼ α^(−i·j) (karena n ≡ 1 mod 2 di GF(2ᵐ)).</li>
      <li>Sifat spektrum nol 2t komponen berurutan pada kata sandi RS sistematis.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GFFT memetakan c(x) ke spektrum Cⱼ = c(αʲ) (j = 0..n−1) dengan invers cᵢ = ∑ Cⱼ α^(−i·j). Dua polinomial berbeda berderajat &lt; k berpotongan di paling banyak k − 1 titik sehingga d_min ≥ n − k + 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konstruksi evaluasi: susun P(x) berderajat &lt; k dari simbol pesan lalu hitung P(αⁱ) untuk i = 0..n−1 (non-sistematis). 2) Analisis spektral: evaluasi c(αʲ) dan amati 2t komponen nol berurutan pada j = b..b+2t−1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) atas GF(2³), P(x) = 1 + αx + α²x² menghasilkan P(1) = 1+α+α² = α⁵, P(α) = 1+α²+α⁴ = 1+α = α³, dan seterusnya hingga 7 simbol dengan d_min = 7 − 2 = 5. Latihan: Hitung P(α²)..P(α⁶) dan verifikasi sifat invers IGFFT.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi aljabar GFFT dan pandangan asli RS 1960; spectral decoding penuh tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan isomorfisme ruang kode RS-1960 dan RS-BCH serta mendasari RS Cauchy/Vandermonde untuk erasure jaringan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira evaluasi langsung (P(α⁰), ..., P(αⁿ⁻¹)) bersifat sistematis; bentuk sistematis butuh interpolasi atau pembagian sisa (Subbab 11.C).</p>

  </details>

  <details>
  <summary><h3>E. Reed-Solomon Diperpendek (Shortened) dan Konfigurasi Standar QR Code / CD CIRC</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemendekan RS(255, 255−2t) ke ukuran blok lebih kecil untuk QR Code, CD Audio, dan satelit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung parameter RS terpendek (n', k') dan memverifikasi keutuhan jarak minimum serta jumlah paritasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemendekan RS(255, k) → RS(255 − s, k − s) dengan s simbol awal bernilai nol virtual.</li>
      <li>Compact Disc CIRC (IEC 60908): C₁ RS(32, 28) dan C₂ RS(28, 24) dari induk RS(255, 251).</li>
      <li>QR Code Versi 1-M (ISO/IEC 18004): RS(26, 16) (t = 5) dari induk RS(255, 245).</li>
      <li>Rujukan: Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 9 §9.4; ISO/IEC 18004:2015 §7.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memendekkan RS(n, k, d) sebanyak s simbol menghasilkan RS(n − s, k − s, d) di GF(2ᵐ) yang sama: jumlah simbol paritas 2t = n − k dan jarak minimum d = 2t + 1 (tetap MDS) tidak berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih GF(256) (n = 255). 2) Tetapkan panjang blok aplikasi n' &lt; 255 dan kapasitas t. 3) Hitung k' = n' − 2t dan padding nol virtual s = 255 − n'. 4) Pakai g(x) berderajat 2t yang sama; batasi Chien search pada i = 0..n'−1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>QR Code Versi 1-M memakai 1 blok RS(26, 16) (16 byte data, 10 byte ECC, t = 5, s = 229) dari induk RS(255, 245) atas GF(2⁸) (0x11D). Pada CD Audio CIRC, C₁ adalah RS(32, 28) (s = 223) dan C₂ adalah RS(28, 24) (s = 227). Latihan: Tentukan (n', k') dan s untuk payload 64 byte dengan t = 4 byte atas GF(2⁸).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemendekan RS byte-level GF(2⁸); arsitektur lengkap CIRC dan QR Code dibahas di Bab 17.C dan 18.A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan shortening (Bab 4.E) dan teori RS (Bab 11.A–C) menuju sistem produksi pada Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemendekan RS mengurangi jumlah paritas atau d_min; hanya dimensi data k yang berkurang sementara 2t dan d_min tetap utuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penguraian Aljabar Reed-Solomon: Sindrom, Berlekamp-Massey, Chien, dan Forney</h2></summary>

<p><strong>Catatan:</strong> Membedah empat tahap dekoder aljabar standar Reed-Solomon: perhitungan 2t sindrom, Persamaan Kunci &amp; Berlekamp-Massey, pencarian Chien, dan algoritma Forney.</p>

  <details>
  <summary><h3>A. Perhitungan 2t Sindrom Reed-Solomon dengan Skema Horner</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan tahap pertama dekoder RS: mengevaluasi r(x) pada 2t akar generator memakai skema Horner O(n·t).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung S₁..S₂ₜ dari r(x) di GF(2ᵐ) menggunakan skema Horner dan mendeteksi blok bebas galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi sindrom Sⱼ = r(α^(b+j−1)) = e(α^(b+j−1)) untuk j = 1..2t.</li>
      <li>Evaluasi Horner: r(z) = (...((r_{n−1}z + r_{n−2})z + ...)z + r₀).</li>
      <li>Penghentian dini (early exit) saat seluruh S₁ = ... = S₂ₜ = 0.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r(x) = c(x) + e(x) atas GF(2ᵐ), sindrom ke-j adalah Sⱼ = r(α^(b+j−1)) = ∑_{l=1..ν} Yₗ Xₗ^(b+j−1) (j = 1..2t), dengan lokator Xₗ = α^(iₗ) dan magnitudo Yₗ = e_{iₗ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tiap j = 1..2t, set z = α^(b+j−1) dan acc = 0. 2) Iterasi dari r_{n−1} turun ke r₀: acc = (acc·z) ⊕ rᵢ. 3) Simpan Sⱼ = acc. 4) Jika semua Sⱼ = 0, keluarkan ĉ = r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kata sandi RS(7, 3) (b = 1, t = 2) dari Subbab 11.C dengan 2 galat e₂ = α⁴ (X₁ = α², Y₁ = α⁴) dan e₅ = α² (X₂ = α⁵, Y₂ = α²): S₁ = α⁴·α² + α²·α⁵ = α⁶ + 1 = α²; S₂ = α⁴·α⁴ + α²·α¹⁰ = α + α⁵ = α⁶; S₃ = α⁴·α⁶ + α²·α¹⁵ = α³ + α³ = 0; S₄ = α⁴·α⁸ + α²·α²⁰ = α⁵ + α = α⁶. Latihan: Hitung S₁..S₄ jika terjadi 1 galat e₃ = α⁵.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sindrom RS galat murni; sindrom untuk erasure dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung bagi Persamaan Kunci (Subbab 12.B) dan Berlekamp-Massey (Subbab 12.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan indeks koefisien pada skema Horner sehingga posisi galat terbalik simetris.</p>

  </details>

  <details>
  <summary><h3>B. Polinomial Pelokasi Galat Λ(x), Evaluator Ω(x), dan Persamaan Kunci</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan Persamaan Kunci yang mengubah sistem persamaan non-linear sindrom menjadi kongruensi polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merumuskan Λ(x), Ω(x), dan Persamaan Kunci Λ(x)·S(x) ≡ Ω(x) (mod x²ᵗ) beserta syarat derajatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Polinomial pelokasi galat Λ(x) = ∏_{l=1..ν}(1 + Xₗx) = 1 + Λ₁x + ... + Λ_ν x^ν.</li>
      <li>Polinomial sindrom S(x) = ∑_{j=1..2t} Sⱼ x^(j−1) dan evaluator Ω(x) berderajat &lt; ν.</li>
      <li>Persamaan Kunci untuk b = 1: Λ(x)·S(x) ≡ Ω(x) (mod x²ᵗ).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan S(x) = S₁ + S₂x + ... + S₂ₜx^(2t−1) dan Λ(x) = ∏_{l=1..ν}(1 + Xₗx) (ν ≤ t), Persamaan Kunci (b = 1) menyatakan Λ(x)·S(x) ≡ Ω(x) (mod x²ᵗ) dengan deg(Ω) &lt; deg(Λ) = ν.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun S(x) dari S₁..S₂ₜ. 2) Manfaatkan syarat bahwa koefisien x^ν..x^(2t−1) pada Λ(x)S(x) bernilai nol. 3) Setelah Λ(x) didapat, ambil suku x⁰..x^(ν−1) dari Λ(x)S(x) mod x²ᵗ sebagai Ω(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Subbab 12.A (S = [α², α⁶, 0, α⁶]; X₁ = α², X₂ = α⁵): Λ(x) = (1 + α²x)(1 + α⁵x) = 1 + α³x + x². Perkalian Λ(x)S(x) mod x⁴ memberi koefisien x⁰ = α², x¹ = α⁶ + α³·α² = α, x² = 0 + α³·α⁶ + α² = 0, dan x³ = α⁶ + 0 + α⁶ = 0, sehingga Ω(x) = α² + αx (deg 1 &lt; 2). Latihan: Buktikan koefisien x^ν..x^(2t−1) pada Λ(x)S(x) selalu nol untuk b = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perumusan Persamaan Kunci; pemecahannya dengan BM dan Euclidean dibahas di Subbab 12.C dan Bab 13.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sindrom (Subbab 12.A) ke algoritma Berlekamp-Massey (Subbab 12.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pergeseran indeks sindrom saat kode memakai b = 0, yang mengubah faktor Xₗ^(1−b) di Forney.</p>

  </details>

  <details>
  <summary><h3>C. Algoritma Berlekamp-Massey (BM) untuk Mencari Polinomial Pelokasi Galat</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan algoritma iteratif Berlekamp-Massey untuk mensintesis LFSR terpendek pembangkit barisan sindrom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengeksekusi iterasi k = 1..2t Berlekamp-Massey secara lengkap dan memperoleh Λ(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Sintesis LFSR berpanjang minimal L atas GF(2ᵐ).</li>
      <li>Discrepancy Δ = S_k + ∑_{i=1..L} Λᵢ S_{k−i} dan aturan pembaruan Λ(x) serta B(x).</li>
      <li>Validasi dekoding: deg(Λ) = L ≤ t.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma BM mengiterasi k = 1..2t dengan keadaan Λ(x), B(x), panjang L, dan geseran m_shift. Pada tiap langkah, Δ = S_k ⊕ ∑_{i=1..L} Λᵢ S_{k−i} menentukan pembaruan Λ(x) ← Λ(x) ⊕ Δ·x^(m_shift)·B(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi Λ = 1, B = 1, L = 0, m_shift = 1. 2) Untuk k = 1..2t: hitung Δ. 3) Jika Δ = 0, naikkan m_shift ← m_shift + 1. 4) Jika Δ ≠ 0: simpan T = Λ, perbarui Λ ← Λ ⊕ Δ·x^(m_shift)·B; jika 2L ≤ k − 1, set L ← k − L, B ← Δ⁻¹·T, m_shift = 1; selainnya m_shift ← m_shift + 1. 5) Cek deg(Λ) = L ≤ t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1 galat pada RS(7,3) (S = [α⁴, α⁶, α, α³], X₁=α², Y₁=α²): k=1 memberi Δ=α⁴ → Λ=1+α⁴x, L=1, B=α³, m_shift=1; k=2 memberi Δ=α⁶+α⁴·α⁴=α⁵ → Λ=(1+α⁴x)+α⁵x·α³ = 1+α²x (2L=2 &gt; 1 sehingga L tetap 1, m_shift=2); k=3 dan k=4 memberi Δ=0. Hasil akhir Λ(x) = 1 + α²x. Latihan: Jalankan tabel BM 4 langkah untuk S = [α², α⁶, 0, α⁶].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada BM klasik galat murni; varian inversionless BM untuk ASIC diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan Λ(x) langsung untuk Pencarian Chien (Subbab 12.D) dan Forney (Subbab 12.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui B(x) tanpa syarat 2L ≤ k − 1, yang merusak panjang register minimal L.</p>

  </details>

  <details>
  <summary><h3>D. Pencarian Chien (Chien Search) untuk Menemukan Akar Polinomial Pelokasi Galat</h3></summary>

  <p><strong>Catatan:</strong> Membahas algoritma deterministik berkecepatan tinggi untuk menemukan akar-akar Λ(x) tanpa faktorisasi aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjalankan Pencarian Chien untuk menemukan posisi galat iₗ dan memvalidasi jumlah akar.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Hubungan lokator Xₗ = α^(iₗ) dengan akar Λ(α^(−iₗ)) = 0.</li>
      <li>Evaluasi rekursif tiap suku cⱼ ← cⱼ·α^(−j) untuk i = 0..n−1.</li>
      <li>Deteksi kegagalan dekoding bila jumlah akar di medan ≠ deg(Λ).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4.4; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena Λ(x) = ∏(1 + Xₗx) dengan Xₗ = α^(iₗ), akarnya adalah z = Xₗ⁻¹ = α^(−iₗ). Pencarian Chien menguji semua i = 0..n−1 (atau 0..n'−1 pada RS terpendek) apakah Λ(α⁻ⁱ) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi cⱼ = Λⱼ (j = 1..L). 2) Untuk i = 0..n−1: uji apakah 1 ⊕ ∑ cⱼ = 0; jika ya, catat i dan Xₗ = αⁱ. 3) Perbarui cⱼ ← cⱼ·α^(−j). 4) Tolak dekoding bila jumlah akar ≠ L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Λ(x) = 1 + α³x + x² di GF(2³) (α³ = α+1). Pada i = 2 (z = α⁵): 1 + α³·α⁵ + α¹⁰ = 1 + α + α³ = 0. Pada i = 5 (z = α²): 1 + α³·α² + α⁴ = 1 + α⁵ + α⁴ = 0. Indeks lain tak-nol, sehingga ditemukan tepat 2 akar di posisi i₁ = 2 dan i₂ = 5. Latihan: Cari kedua posisi galat untuk Λ(x) = 1 + α⁵x + α³x² di GF(2³).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencarian akar sekuensial; versi paralel multi-simbol untuk FPGA diulas sebagai catatan implementasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup penentuan lokasi galat dan memasok Xₗ⁻¹ ke Algoritma Forney pada Subbab 12.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap akar z yang ditemukan langsung adalah posisi galat Xₗ alih-alih Xₗ⁻¹, sehingga indeks koreksi terbalik menjadi n − i.</p>

  </details>

  <details>
  <summary><h3>E. Algoritma Forney untuk Magnitudo Galat dan Penyelesaian Dekoding RS</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi dekoder RS dengan menghitung besar nilai galat Yₗ di tiap lokasi hasil Pencarian Chien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung turunan formal Λ'(x) di karakteristik 2, menerapkan rumus Forney, dan memulihkan kata sandi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Rumus Forney: Yₗ = (Xₗ^(1−b) · Ω(Xₗ⁻¹)) / Λ'(Xₗ⁻¹) di GF(2ᵐ).</li>
      <li>Turunan formal di karakteristik 2: hanya suku berpangkat ganjil Λ_{2k+1}x^(2k) yang tersisa.</li>
      <li>Koreksi akhir r̂_{iₗ} = r_{iₗ} ⊕ Yₗ dan verifikasi ulang sindrom.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4.5; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari Λ(x), Ω(x) ≡ Λ(x)S(x) (mod x²ᵗ), dan akar Xₗ⁻¹, nilai galat pada posisi iₗ di karakteristik 2 adalah Yₗ = (Xₗ^(1−b) · Ω(Xₗ⁻¹)) / Λ'(Xₗ⁻¹), dengan Λ'(x) = ∑_{k≥0} Λ_{2k+1} x^(2k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Ω(x) = (Λ(x)S(x)) mod x²ᵗ. 2) Bentuk Λ'(x) dengan membuang suku genap dan menurunkan pangkat suku ganjil sebesar 1. 3) Untuk tiap l, hitung Yₗ = (Xₗ^(1−b)·Ω(Xₗ⁻¹)) / Λ'(Xₗ⁻¹) lalu XOR-kan ke r_{iₗ}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) (b = 1), Λ(x) = 1 + α³x + x² memberi Λ'(x) = α³, dan Ω(x) = α² + αx. Di X₁ = α² (X₁⁻¹ = α⁵): Ω(α⁵) = α² + α⁶ = (100)⊕(101) = 1, sehingga Y₁ = 1 / α³ = α⁴. Di X₂ = α⁵ (X₂⁻¹ = α²): Ω(α²) = α² + α³ = α⁵, sehingga Y₂ = α⁵ / α³ = α². Keduanya pulih eksak! Latihan: Hitung Y₁ dengan Forney jika Λ(x) = 1 + α²x dan Ω(x) = α⁴.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Forney galat murni; perluasan Forney dengan erasure dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan seluruh siklus penguraian aljabar Reed-Solomon dari Bab 12.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor Xₗ^(1−b) saat standar kode RS menggunakan b = 0 (misalnya pada QR Code).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Koreksi Penghapusan (Erasure) dan Algoritma Euclidean Reed-Solomon</h2></summary>

<p><strong>Catatan:</strong> Memperluas dekoder RS untuk menangani penghapusan (erasure) berposisi diketahui serta memperkenalkan Algoritma Euclidean (EEA) untuk Persamaan Kunci.</p>

  <details>
  <summary><h3>A. Kapasitas Gabungan Galat dan Penghapusan: Syarat 2v + e ≤ d_min − 1</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan mengapa satu simbol penghapusan berbiaya separuh dari satu simbol galat tak diketahui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung kombinasi maksimum galat v dan penghapusan e yang dapat dikoreksi kode RS(n, k).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Galat (lokasi &amp; nilai tak diketahui: 2 variabel) vs. penghapusan (lokasi diketahui: 1 variabel).</li>
      <li>Teorema koreksi gabungan: 2v + e ≤ d_min − 1 = n − k = 2t.</li>
      <li>Penandaan erasure dari demodulator/CSI atau dekoder dalam (inner decoder).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode berjarak minimum d_min mampu memulihkan v galat tak diketahui dan e penghapusan (erasure) berindeks diketahui secara unik selama 2v + e ≤ d_min − 1 (pada RS: 2v + e ≤ 2t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung anggaran paritas 2t = n − k. 2) Catat jumlah erasure e yang ditandai penerima. 3) Hitung sisa kapasitas galat acak v_max = ⌊(2t − e)/2⌋. 4) Jika e &gt; 2t, nyatakan gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode NASA RS(255, 223) memiliki 2t = 32 paritas. Jika e = 12 simbol ditandai terhapus, dekoder masih mengoreksi v_max = ⌊(32 − 12)/2⌋ = 10 galat acak (total 22 simbol rusak). Pada erasure murni (v = 0), hingga e = 32 simbol pulih 100%. Latihan: Berapa v_max pada QR Code RS(26, 16) jika 4 byte ditandai erasure?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas deterministik errors-and-erasures; list decoding Guruswami-Sudan di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konstruksi Γ(x) pada Subbab 13.B dan pemulihan RAID-6 pada Bab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira erasure gratis dan tidak memakan anggaran paritas 2t; tiap 1 erasure mengurangi kapasitas koreksi galat sebesar 1/2 simbol.</p>

  </details>

  <details>
  <summary><h3>B. Polinomial Pelokasi Penghapusan Γ(x) dan Sindrom Termodifikasi Forney</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan Γ(x) dari indeks erasure yang diketahui dan membentuk sindrom termodifikasi T(x).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun Γ(x), menghitung T(x), dan merumuskan Persamaan Kunci gabungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Polinomial pelokasi penghapusan Γ(x) = ∏_{k=1..e}(1 + Z_k x) dengan Z_k = α^(j_k) diketahui.</li>
      <li>Pengisian nol pada posisi erasure sebelum menghitung sindrom awal S(x).</li>
      <li>Sindrom termodifikasi T(x) ≡ Γ(x)·S(x) (mod x²ᵗ) dan Ψ(x) = Λ(x)·Γ(x).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.5; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 9 §9.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk e lokasi erasure {j₁, ..., j_e} dengan Z_k = α^(j_k), didefinisikan Γ(x) = ∏_{k=1..e}(1 + Z_k x). Setelah mengisi posisi erasure pada r(x) dengan 0 untuk menghitung S(x), Persamaan Kunci gabungan adalah Ψ(x)·S(x) ≡ Ω(x) (mod x²ᵗ) dengan Ψ(x) = Λ(x)·Γ(x), atau Λ(x)·T(x) ≡ Ω(x) (mod x²ᵗ) untuk T(x) ≡ Γ(x)S(x) (mod x²ᵗ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti seluruh posisi j_k pada vektor terima dengan 0 lalu hitung S₁..S₂ₜ. 2) Bentuk Γ(x) = ∏_{k=1..e}(1 + α^(j_k)x). 3) Hitung T(x) = (Γ(x)S(x)) mod x²ᵗ atau inisialisasi BM langsung dengan Γ(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) (2t = 4, b = 1) dengan erasure di j₁ = 1 dan j₂ = 4 (Z₁ = α, Z₂ = α⁴): Γ(x) = (1 + αx)(1 + α⁴x) = 1 + (α + α⁴)x + α⁵x² = 1 + α²x + α⁵x². Sisa kapasitas galat acak tinggal v_max = ⌊(4 − 2)/2⌋ = 1. Latihan: Jika S(x) = 1 + αx + α²x² + α³x³, hitung T(x) = Γ(x)S(x) mod x⁴.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyusunan T(x) dan Ψ(x); eksekusi penyelesaiannya dibahas di Subbab 13.C–D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas gabungan (Subbab 13.A) dengan algoritma BM/Forney pada Subbab 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi posisi erasure dengan nilai acak tak-nol sebelum menghitung S(x), yang menggeser nilai magnitudo pemulihan.</p>

  </details>

  <details>
  <summary><h3>C. Dekoding Gabungan Errors-and-Erasures via Berlekamp-Massey dan Forney</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan BM termodifikasi dari Γ(x) dan memulihkan magnitudo galat serta erasure sekaligus via Forney.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengeksekusi dekoder errors-and-erasures lengkap pada RS(n, k) untuk v galat dan e penghapusan serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Inisialisasi BM: Ψ(x) = Γ(x), B(x) = Γ(x), L = e, iterasi k = e + 1..2t.</li>
      <li>Alternatif ekuivalen: jalankan BM standar pada koefisien T_{e+1}..T₂ₜ lalu kalikan Ψ = Λ·Γ.</li>
      <li>Evaluasi Forney tunggal atas Ψ'(X_m⁻¹) untuk semua v + e posisi.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.5; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 9 §9.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menginisialisasi BM pada Ψ = B = Γ dan L = e lalu mengiterasi k = e + 1..2t membuat BM hanya mencari v ≤ ⌊(2t − e)/2⌋ akar baru. Polinomial akhir Ψ(x) memuat seluruh v + e akar, dan Y_m = (X_m^(1−b) Ω(X_m⁻¹))/Ψ'(X_m⁻¹) memulihkan semuanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Γ(x) (deg e) dan S(x). 2) Jalankan BM untuk k = e+1..2t dari Ψ = B = Γ, L = e. 3) Cek L − e ≤ (2t − e)/2 dan cari seluruh akar Ψ(x) via Chien search. 4) Hitung Ω(x) = Ψ(x)S(x) mod x²ᵗ, Ψ'(x), lalu terapkan Forney.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) (2t = 4) dengan 2 erasure di posisi 1 dan 4 (Γ = 1 + α²x + α⁵x², L = 2) plus 1 galat acak di posisi 0: BM mulai dari k = 3 dan dalam 2 iterasi (k = 3, 4) menaikkan L menjadi 3 dengan Ψ(x) = (1 + x)(1 + αx)(1 + α⁴x). Forney atas Ψ'(x) memulihkan ketiga nilai dalam satu putaran. Latihan: Jika e = 2t, berapa kali iterasi BM dijalankan?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyatuan aljabar errors-and-erasures; optimasi erasure-only untuk RAID-6 dibahas di Subbab 13.E.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas arsitektur BM + Forney (Bab 12) ke skenario nyata seperti CD CIRC dan QR Code.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan deg(Λ) = v dan deg(Ψ) = v + e saat memvalidasi batas kapasitas koreksi.</p>

  </details>

  <details>
  <summary><h3>D. Algoritma Euclidean (Sugiyama) untuk Persamaan Kunci Reed-Solomon</h3></summary>

  <p><strong>Catatan:</strong> Membahas metode Sugiyama (1975) untuk memecahkan Λ(x)S(x) ≡ Ω(x) (mod x²ᵗ) via EEA terhenti dini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjalankan EEA Sugiyama dengan syarat henti deg(r_k) &lt; t dan menormalisasi hasil untuk memperoleh Λ(x) dan Ω(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penerapan EEA pada r₋₁(x) = x²ᵗ dan r₀(x) = S(x).</li>
      <li>Syarat henti dini: berhenti pada langkah k pertama saat deg(r_k) &lt; t.</li>
      <li>Normalisasi skalar c = t_k(0) agar Λ(x) = t_k(x)/c memenuhi Λ(0) = 1 dan Ω(x) = r_k(x)/c.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 6 §6.5; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Bezout s_k(x)x²ᵗ + t_k(x)S(x) = r_k(x) berarti t_k(x)S(x) ≡ r_k(x) (mod x²ᵗ). Saat iterasi dihentikan pada deg(r_k) &lt; t, (t_k(x), r_k(x)) sebanding dengan (Λ(x), Ω(x)) hingga skalar t_k(0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set r₋₁ = x²ᵗ, r₀ = S(x), t₋₁ = 0, t₀ = 1. 2) Selama deg(r_k) ≥ t: bagi r_{k−1} oleh r_k → q_{k+1}, r_{k+1}, lalu t_{k+1} = t_{k−1} ⊕ q_{k+1}t_k. 3) Saat deg(r_k) &lt; t, normalisasi Λ(x) = t_k(x)/t_k(0) dan Ω(x) = r_k(x)/t_k(0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RS(7, 3) (t = 2, x⁴) dengan S(x) = α⁴ + α⁶x + αx² + α³x³: membagi x⁴ oleh S(x) memberi q₁ = α⁴x + α² dan sisa r₁(x) = α⁶ (deg 0 &lt; 2, berhenti!). Nilai t₁(x) = α² + α⁴x. Normalisasi oleh t₁(0) = α² memberi Λ(x) = 1 + α²x dan Ω(x) = α⁴, identik dengan BM. Latihan: Jalankan EEA Sugiyama untuk S(x) = α² + α⁶x + α⁶x³ hingga deg(r_k) &lt; 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membandingkan EEA Sugiyama dengan BM; implementasi systolic-array ASIC di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan EEA polinomial (Bab 6.E) sebagai alternatif modular dari BM.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi t_k(x) dan r_k(x) dengan t_k(0)⁻¹ sehingga Ω/Λ' tetap harus diskalakan konsisten pada Forney.</p>

  </details>

  <details>
  <summary><h3>E. Pemulihan Erasure Murni pada Penyimpanan Terdistribusi (Erasure Coding)</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemulihan erasure murni untuk penyimpanan berkinerja tinggi (RAID-6, Ceph, Object Storage) tanpa BM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memulihkan hingga 2t blok hilang via inversi matriks Vandermonde/Cauchy kecil atau sistem paritas GF(2ᵐ).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Model erasure coding (n, k) untuk pemulihan disk atau node gagal.</li>
      <li>Pemulihan 2 disk gagal menggunakan paritas P (XOR) dan Q (perkalian GF(2⁸) berbobot gⁱ).</li>
      <li>Matriks Cauchy vs. Vandermonde untuk sistem k + m node dan kompleksitas XOR.</li>
      <li>Rujukan: Anvin (2004/2011, The Mathematics of RAID-6, Linux Kernel Docs); Plank (2005, Erasure Codes for Storage Applications, FAST Tutorial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada erasure coding murni (k blok data, r = n − k paritas) dengan posisi hilang diketahui, pemulihan ≤ r blok cukup memecahkan sistem linear berukuran ≤ r × r di atas GF(2ᵐ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika disk data D_x dan D_y hilang (P dan Q utuh), hitung sindrom parsial P_miss dan Q_miss dari blok hidup. 2) Pecahkan D_x ⊕ D_y = P_miss dan g^x D_x ⊕ g^y D_y = Q_miss. 3) Diperoleh D_y = (g^x P_miss ⊕ Q_miss)/(g^x ⊕ g^y) dan D_x = P_miss ⊕ D_y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 4 byte data D₀..D₃, P = ⊕ Dᵢ, dan Q = D₀⊕2D₁⊕4D₂⊕8D₃ di GF(2⁸) (0x11D), misal D₀ dan D₂ hilang dengan P_miss = 0x15 dan Q_miss = 0x29. Maka D₀⊕D₂ = 0x15 dan D₀⊕4D₂ = 0x29 → (1⊕4)D₂ = 5·D₂ = 0x3C. Karena 5⁻¹ = 0xA7 di GF(256), maka D₂ = 0x3C · 0xA7 dan D₀ = 0x15 ⊕ D₂. Latihan: Tulis rumus pemulihan bila yang hilang adalah D₁ dan Q (sedangkan P utuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada erasure coding RS/Vandermonde/Cauchy; Locally Repairable Codes (LRC) diulas sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori erasure RS (Subbab 13.A–C) ke arsitektur RAID-6 dan Ceph pada Bab 17.B &amp; 17.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Vandermonde murni untuk m ≥ 3 tanpa verifikasi invertibilitas setiap submatriks k × k (sebagian kombinasi kolom Vandermonde bisa singular di GF(2ᵐ)).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Penanganan Galat Ledakan (Burst Error), Interleaving, dan Kode Produk</h2></summary>

<p><strong>Catatan:</strong> Membahas strategi arsitektural menaklukkan burst error pada kanal ber-memori lewat block/convolutional interleaving, kode produk 2D, dan kode terangkai.</p>

  <details>
  <summary><h3>A. Kanal Ber-Memori (Model Gilbert-Elliott) dan Karakteristik Burst Error</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan kanal di mana galat muncul berkelompok (goresan optik, deep fading nirkabel) alih-alih independen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung peluang keadaan buruk dan durasi burst rata-rata pada rantai Markov Gilbert-Elliott.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Rantai Markov 2-keadaan: Good (p_G kecil) dan Bad (p_B besar) dengan transisi p_GB dan p_BG.</li>
      <li>Distribusi stasioner π_B = p_GB/(p_GB + p_BG) dan rata-rata durasi burst L_B = 1/p_BG.</li>
      <li>Kegagalan kode acak pendek saat fase Bad mendominasi.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 §1.3; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 11 §11.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Gilbert-Elliott memodelkan derau berkelompok sebagai rantai Markov 2-keadaan. Peluang tunak di keadaan Bad adalah π_B = p_GB/(p_GB + p_BG), dan durasi burst rata-rata mengikuti distribusi geometrik L_B = 1/p_BG.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan p_GB dan p_BG. 2) Hitung π_B = p_GB/(p_GB + p_BG) dan π_G = 1 − π_B. 3) Hitung BER rata-rata p_avg = π_G p_G + π_B p_B serta L_B = 1/p_BG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kanal dengan p_GB = 0,002, p_BG = 0,05, p_G = 10⁻⁴, dan p_B = 0,4 memiliki π_B ≈ 3,85%, p_avg ≈ 0,0155, dan durasi burst rata-rata L_B = 1/0,05 = 20 bit berturut-turut, yang langsung melumpuhkan Hamming (7,4). Latihan: Hitung π_B dan L_B baru bila p_BG turun menjadi 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model Markov 2-keadaan; kanal fading Rayleigh kontinu dan model Fritchman di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alasan kuantitatif perlunya interleaving pada Subbab 14.B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang kode hanya memakai p_avg dengan asumsi BSC independen; pengelompokan galat mematahkan asumsi binomial.</p>

  </details>

  <details>
  <summary><h3>B. Block Interleaving: Memecah Burst Panjang menjadi Galat Acak Terbatas</h3></summary>

  <p><strong>Catatan:</strong> Membahas penulisan matriks per baris dan pembacaan per kolom agar burst error panjang tersebar ke D kata sandi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung kapasitas koreksi burst D·t dari block interleaver kedalaman D dan mengevaluasi latensinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks interleaver berukuran D baris × n kolom (tulis baris, kirim kolom).</li>
      <li>Burst berpanjang ≤ D·t terpecah menjadi ≤ t simbol rusak di tiap kata sandi baris.</li>
      <li>Trade-off latensi ujung-ke-ujung (2·D·n simbol) dan kebutuhan buffer RAM.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 20 §20.2; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 11 §11.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Block interleaver kedalaman D menyusun D kata sandi berpanjang n sebagai matriks D × n lalu mengirimnya kolom demi kolom. Burst sepanjang b ≤ D·t simbol tersebar menjadi ≤ ⌈b/D⌉ ≤ t simbol rusak per baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan kapasitas t tiap kata sandi (n, k). 2) Untuk target burst B_target, pilih D = ⌈B_target / t⌉. 3) Hitung buffer = D·n simbol per sisi dan latensi total dua arah = 2·D·n simbol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>RS(15, 11) (m = 4, t = 2 simbol) dengan interleaver D = 6 membentuk blok 6 × 15 = 90 simbol (360 bit). Burst hingga D·t = 12 simbol (maks 45 bit acak) tersebar menjadi ≤ 2 simbol per baris dan 100% pulih, dengan latensi total 180 simbol. Latihan: Tentukan D minimum untuk Hamming (7,4) agar tahan burst 16 bit dan hitung ukuran buffer-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada block interleaver persegi panjang; pseudo-random interleaver Turbo dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur efisiensi memori sebelum beralih ke Convolutional Interleaving (Subbab 14.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ketahanan burst bit sebagai D·t·m tanpa memperhitungkan ketidaksejajaran batas simbol.</p>

  </details>

  <details>
  <summary><h3>C. Convolutional (Cross) Interleaving Forney dan Penghematan Memori 50%</h3></summary>

  <p><strong>Catatan:</strong> Membahas interleaver konvolusional Ramsey/Forney yang menyebarkan simbol secara kontinu dengan memori tepat separuh block interleaver.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung delay tiap jalur interleaver konvolusional dan membandingkan total buffer-nya dengan block interleaver.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Arsitektur I jalur paralel: jalur ke-i (0 ≤ i ≤ I − 1) diberi FIFO delay i·M simbol.</li>
      <li>De-interleaver komplementer ber-delay (I − 1 − i)·M sehingga total tunda konstan (I − 1)·M.</li>
      <li>Penghematan memori 50%: M·I(I − 1)/2 simbol per sisi.</li>
      <li>Rujukan: Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 11 §11.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 20 §20.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interleaver konvolusional (I, M) menyalurkan aliran simbol siklik ke I jalur dengan buffer i·M pada jalur i (0 ≤ i ≤ I − 1). Jarak sebar minimum dua simbol bertetangga adalah I·M + 1, dengan total memori pengirim M·I(I − 1)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan jumlah jalur I dan langkah delay M. 2) Hitung jarak sebar I·M + 1 dan total latensi ujung-ke-ujung I(I − 1)M. 3) Hitung memori per sisi M·I(I − 1)/2 (separuh block interleaver berjarak sebar sama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Standar DVB-S (RS(204, 188), t = 8) memakai Forney interleaver I = 12, M = 17 byte (12 × 17 = 204). Memori pengirim = 17 × 12 × 11 / 2 = 1.122 byte (separuh dari block interleaver 12 × 204 = 2.448 byte!), sanggup memecah burst hingga 96 byte menjadi ≤ 8 byte per kata sandi. Latihan: Hitung memori per sisi dan latensi total untuk I = 28, M = 4 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interleaver konvolusional seragam (I, M); detail CIRC dua-lapis dibahas di Bab 17.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani block interleaver (Subbab 14.B) ke aplikasi DVB-S dan Compact Disc CIRC (Bab 17.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan delay di penerima menjadi (I − 1 − i)·M sehingga simbol gagal sejajar kembali.</p>

  </details>

  <details>
  <summary><h3>D. Kode Produk Dua Dimensi (Product Codes) dan Dekoding Iteratif Baris-Kolom</h3></summary>

  <p><strong>Catatan:</strong> Membahas penggabungan ortogonal dua kode blok C₁ [n₁, k₁, d₁] dan C₂ [n₂, k₂, d₂] menjadi kode produk berjarak d₁·d₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung parameter [n, k, d] kode produk C₁ ⊗ C₂ dan menjalankan dekoding iteratif baris-kolom.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks kode n₂ × n₁ dengan parameter [n₁n₂, k₁k₂, d₁d₂] dan laju R = R₁·R₂.</li>
      <li>Bukti jarak minimum d_min = d₁·d₂ dan ketahanan burst hingga t₂·n₁.</li>
      <li>Dekoding iteratif baris-kolom dengan erasure flagging (studi kasus RS-PC DVD-ROM).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 3 &amp; 16; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 3 §3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode produk C₁ ⊗ C₂ menyusun k₁·k₂ simbol dalam matriks k₂ × k₁, mengkodekan baris dengan C₁ [n₁, k₁, d₁] lalu kolom dengan C₂ [n₂, k₂, d₂], menghasilkan kode [n₁n₂, k₁k₂, d₁d₂].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n = n₁n₂, k = k₁k₂, d_min = d₁d₂. 2) Pada dekoding: uraikan semua baris via C₁ (tandai baris gagal sebagai erasure bila perlu), lalu uraikan semua kolom via C₂. 3) Ulangi putaran baris-kolom hingga sindrom nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DVD-ROM (ECMA-267) memakai RS-PC 208 × 182 byte: baris C₁ RS(182, 172, 11) (t₁=5) dan kolom C₂ RS(208, 192, 17) (t₂=8). Total data 172 × 192 = 33.024 B, blok 37.856 B (R ≈ 87,2%), dan d_min = 11 × 17 = 187. Dengan erasure flagging baris, DVD mengoreksi goresan hingga 16 baris penuh (~2.900 B). Latihan: Hitung [n, k, d_min] untuk produk (7,4,3) × (7,4,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kode produk hard-decision dan erasure flagging; Turbo Product Codes dibahas singkat di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi paritas 2D sederhana (Bab 2.B) menggunakan kode BCH/RS.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira d_min kode produk adalah d₁ + d₂; karena sifat ortogonal matriks, jarak minimumnya d₁·d₂.</p>

  </details>

  <details>
  <summary><h3>E. Kode Terangkai (Concatenated Codes): Outer Reed-Solomon + Inner Viterbi</h3></summary>

  <p><strong>Catatan:</strong> Membahas arsitektur serial Forney (1966) yang merangkai inner code konvolusional dengan outer code Reed-Solomon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung laju gabungan R_total = R_in · R_out dan menjelaskan sinergi inner Viterbi + outer RS.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Rangkaian seri: Data → Outer RS → Interleaver → Inner Convolutional → Kanal → Viterbi → De-interleaver → Outer RS.</li>
      <li>Galat sisa Viterbi muncul sebagai burst pendek yang efektif dibersihkan oleh Reed-Solomon.</li>
      <li>Standar misi antariksa CCSDS: RS(255, 223) + Konvolusional laju 1/2 (K = 7).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 15 §15.1–15.2; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kode terangkai serial, inner code (R_in) menurunkan BER kanal dari ~10⁻¹ ke ~10⁻³–10⁻⁴, lalu interleaver memecah burst sisa Viterbi sebelum outer RS (R_out) menurunkannya hingga BER &lt; 10⁻¹². Laju totalnya R_total = R_in · R_out.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung R_total = R_in · R_out. 2) Pilih kedalaman interleaver byte agar burst terpanjang sisa Viterbi tidak merusak lebih dari 1 simbol per kata sandi RS. 3) Evaluasi margin BER akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Standar telemetri CCSDS merangkai inner konvolusional (2, 1, 7) (R_in = 1/2) dengan outer RS(255, 223) (R_out = 223/255) dan interleaver I = 5, memberi R_total ≈ 0,4373. Pada E_b/N₀ ≈ 2,5 dB, BER ~10⁻³ pasca-Viterbi turun menjadi &lt; 10⁻⁹ setelah outer RS. Latihan: Hitung R_total jika inner punctured 3/4 digabung dengan RS(204, 188).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian seri klasik; rangkaian paralel Turbo/LDPC dibahas di Bab 16 dan kurva kapasitas di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan RS (Bab 11–13) dan interleaving (Subbab 14.B–C) ke kode konvolusional pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi menjadi RS sebagai inner dan konvolusional sebagai outer; RS lemah pada BER mentah tinggi ~10⁻¹.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kode Konvolusional, Diagram Trellis, dan Algoritma Viterbi</h2></summary>

<p><strong>Catatan:</strong> Beralih dari kode blok ke kode aliran bermemori: polinomial generator, diagram keadaan &amp; trellis, algoritma Viterbi hard/soft-decision, dan puncturing.</p>

  <details>
  <summary><h3>A. Pengkode Konvolusional (n, k, K), Memori Register, dan Polinomial Generator</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pengkode konvolusional berpanjang kendala K dan menghitung keluaran via polinomial generator g^(j)(D).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung aliran keluaran kode konvolusional (2, 1, 3) lewat register geser maupun transformasi-D.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Parameter (n, k, K) dengan panjang kendala K dan memori m = K − 1.</li>
      <li>Generator standar NASA (2, 1, 3): g^(1) = 1+D+D² (7₈) dan g^(2) = 1+D² (5₈).</li>
      <li>Konvolusi diskret u(D)·g^(j)(D) di F₂[D] ditambah m bit nol penutup (zero-tailing).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 11 §11.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 12 §12.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode konvolusional (n, k, K) memproses k bit masukan dengan memori m = K − 1 bit sebelumnya (2^(k·m) keadaan) dan menghasilkan n bit keluaran melalui g^(1)(D)..g^(n)(D). Laju asimtotiknya R = k/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nolkan m register. 2) Untuk tiap u_t, hitung v_t^(j) = ∑ g_i^(j) u_{t−i} mod 2 lalu geser u_t ke register. 3) Tambahkan m bit nol ekor agar register kembali ke keadaan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kode (2, 1, 3) (g^(1)=7₈, g^(2)=5₈), masukan u = (1, 0, 1) plus 2 nol ekor memberi u(D) = 1 + D². Maka v^(1)(D) = (1+D²)(1+D+D²) = 1 + D + D³ + D⁴ → (1,1,0,1,1) dan v^(2)(D) = (1+D²)² = 1 + D⁴ → (1,0,0,0,1). Keluaran tergabung: 11 10 00 10 11. Latihan: Hitung keluaran untuk u = (1, 1, 0, 1) plus 2 nol ekor.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengkode feedforward; pengkode rekursif sistematis (RSC) dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggambaran Diagram Keadaan dan Trellis pada Subbab 15.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambah m = K − 1 bit nol ekor sehingga register tidak kembali ke keadaan 0 dan merusak dekoding akhir blok.</p>

  </details>

  <details>
  <summary><h3>B. Diagram Keadaan (State Diagram), Diagram Trellis, dan Jarak Bebas d_free</h3></summary>

  <p><strong>Catatan:</strong> Merepresentasikan dinamika pengkode konvolusional melalui Diagram Keadaan dan Trellis serta menentukan jarak bebas d_free.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menggambar trellis 4 keadaan kode (2, 1, 3) dan menghitung d_free dari bobot lintasan keluar-masuk keadaan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Keadaan register s = (u_{t−1}, u_{t−2}) ∈ {00, 01, 10, 11} dan transisi cabang (input/output).</li>
      <li>Pembukaan diagram keadaan terhadap waktu menjadi Diagram Trellis.</li>
      <li>Jarak bebas d_free: bobot Hamming minimum lintasan tak-nol keluar-masuk keadaan 00.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 12 §12.2; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 11 §11.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Trellis menyusun 2^(K−1) keadaan secara vertikal tiap langkah waktu t. Jarak bebas d_free adalah jarak Hamming minimum antar dua kata sandi berbeda, menentukan koreksi lokal t = ⌊(d_free − 1)/2⌋.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar 2^(K−1) keadaan s = (u_{t−1}, u_{t−2}). 2) Catat transisi s → s_new berlabel (input/output) untuk u_t ∈ {0, 1}. 3) Cari bobot Hamming terkecil lintasan yang keluar dari 00 (u_t=1) dan kembali ke 00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kode (2, 1, 3) (g^(1)=7₈, g^(2)=5₈), transisi 00→10 (1/11), 10→01 (0/10), 01→00 (0/11) membentuk lintasan terpendek keluar-masuk 00 dengan output 11 10 11 berbobot total 2 + 1 + 2 = 5, sehingga d_free = 5 (t = 2 lokal). Latihan: Hitung bobot lintasan 00 → 10 → 11 → 01 → 00 pada trellis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengkode non-catastrophic; syarat gcd(g^(1), ..., g^(n)) = D^l diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta lintasan langsung bagi algoritma pencarian jalur terpendek Viterbi (Subbab 15.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar konvensi urutan bit keadaan (u_{t−1}, u_{t−2}) vs (u_{t−2}, u_{t−1}) sehingga panah trellis salah sambung.</p>

  </details>

  <details>
  <summary><h3>C. Algoritma Viterbi Keputusan Keras (Hard-Decision): ACS dan Traceback</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan Algoritma Viterbi sebagai pemrograman dinamis trellis untuk menemukan jalur MLD berjarak Hamming minimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjalankan langkah Add-Compare-Select (ACS) pada trellis (2, 1, 3) dan melakukan traceback.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Prinsip optimalitas Bellman: hanya menyimpan satu jalur penyintas (survivor path) di tiap simpul.</li>
      <li>Operasi Add-Compare-Select (ACS) memakai metrik jarak Hamming.</li>
      <li>Traceback dari keadaan 00 dan jendela keputusan (traceback depth ≈ 5·K).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 12 §12.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 12 §12.1–12.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Viterbi mencari jalur berbiaya total minimum dari keadaan awal 00 (t=0) ke keadaan akhir 00 (t=T). Tiap langkah melakukan Add (metrik lama + jarak cabang), Compare (dua jalur masuk), dan Select (simpan pemenang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set PM(00) = 0, PM(lainnya) = ∞. 2) Untuk t = 1..T, hitung metrik kandidat tiap keadaan dari dua pendahulunya dengan jarak Hamming d(r_t, out). 3) Pilih PM terkecil dan simpan pointer pendahulu. 4) Traceback dari 00 pada t = T kembali ke t = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keluaran 11 10 00 10 11 (pesan 10100) terkena 2 galat menjadi r = 11 00 00 11 11. Pada t=1 (r₁=11): PM(00)=2, PM(10)=0. Pada t=2 (r₂=00): jalur dari 10 ke 01 (out 10, d=1) memberi PM(01)=1 dan ke 11 (out 01, d=1) memberi PM(11)=1. Pada t=3 (r₃=00): 01→10 (out 00, d=0) memberi PM(10)=1. Melanjutkan hingga t=5: jalur penyintas berakhir di 00 dengan PM(00) = 2 (2 galat dikoreksi), dan traceback memulihkan (1,0,1,0,0) → pesan 101. Latihan: Jalankan ACS 5 langkah untuk r = 11 10 11 10 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Viterbi hard-decision dengan K ≤ 7; kompleksitas 2^(K−1) membatasi Viterbi untuk K &gt; 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti inner decoder pada sistem terangkai Bab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih cabang berjarak terkecil secara greedy di tiap langkah tanpa menyimpan 2^(K−1) survivor path.</p>

  </details>

  <details>
  <summary><h3>D. Viterbi Keputusan Lunak (Soft-Decision), Kuantisasi LLR, dan Terminasi Trellis</h3></summary>

  <p><strong>Catatan:</strong> Membahas peningkatan kinerja ~2 dB melalui metrik lunak (jarak Euclidean / LLR) dan teknik penutupan trellis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung metrik cabang soft-decision serta membandingkan zero-tailing vs. tail-biting.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Penggantian jarak Hamming oleh kuadrat jarak Euclidean ||r − s||² atau korelasi ∑ rᵢ·sᵢ pada BPSK AWGN.</li>
      <li>Coding gain ~2 dB dari kuantisasi lunak 3-bit atau float dibanding hard-decision 1-bit.</li>
      <li>Terminasi zero-tailing (overhead m bit) vs. tail-biting (keadaan awal = akhir tanpa overhead).</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 12 §12.3; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 12 §12.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulasi BPSK (0 → +1, 1 → −1), meminimalkan jarak Euclidean ∑(rᵢ − sᵢ)² ekuivalen dengan memaksimalkan korelasi ∑ rᵢ·sᵢ. Pada tail-biting (TBCC), register diinisialisasi dengan m bit terakhir pesan sehingga keadaan awal = akhir tanpa bit ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan vᵢ ∈ {0, 1} ke sᵢ = 1 − 2vᵢ ∈ {+1, −1}. 2) Hitung metrik cabang Euclidean (r₁−s₁)² + (r₂−s₂)² (minimalkan) atau korelasi r₁s₁ + r₂s₂ (maksimalkan). 3) Hitung laju efektif zero-tailing R_eff = L / ((L + m)·n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat r = (−0,1, +0,9), keputusan keras menghasilkan 10 yang berjarak Hamming 1 baik dari 00 maupun 11 (seri). Metrik Euclidean lunak memberi d²(r, 00) = (−0,1−1)² + (0,9−1)² = 1,22 vs. d²(r, 11) = (−0,1+1)² + (0,9+1)² = 4,42, memilih 00 dengan tegas! Latihan: Hitung laju efektif blok 40 bit pada kode K = 7 (m = 6) dengan zero-tailing.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metrik Viterbi lunak; algoritma MAP/BCJR untuk Turbo dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Viterbi (Subbab 15.C) dengan informasi lunak LLR pada Turbo dan LDPC (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksimalkan kuadrat jarak Euclidean alih-alih meminimalkannya (yang dimaksimalkan adalah korelasi ∑ rᵢ·sᵢ).</p>

  </details>

  <details>
  <summary><h3>E. Puncturing Kode Konvolusional dan Penentuan Laju Tinggi (2/3, 3/4, 5/6)</h3></summary>

  <p><strong>Catatan:</strong> Membahas penaikan laju kode induk 1/2 menjadi 2/3, 3/4, atau 5/6 lewat matriks penusukan periodik tanpa mengganti dekoder.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menerapkan matriks puncturing, menghitung laju hasil, dan menyisipkan erasure netral pada depuncturing Viterbi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks puncturing P berukuran n × p (1 = kirim, 0 = buang).</li>
      <li>Laju hasil R = p / w(P) dan pola standar IEEE 802.11 (Wi-Fi) untuk 2/3 dan 3/4.</li>
      <li>Depuncturing di penerima: sisipkan LLR = 0 (netral) pada posisi bit yang ditusuk.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 11 §11.6; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 12 §12.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kode induk laju 1/2 dan matriks P berukuran 2 × p berisi w angka 1 (p &lt; w ≤ 2p), setiap p siklus hanya w bit yang dikirim sehingga R = p/w. Di penerima, posisi 0 pada P diisi LLR = 0 agar trellis Viterbi 1/2 tetap sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih P berukuran 2 × p (misal R=3/4: P = [[1,1,0],[1,0,1]]). 2) Kirim hanya bit berposisi 1 di P. 3) Di penerima, sisipkan LLR = 0 pada posisi 0 di P lalu jalankan Viterbi 1/2 standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Wi-Fi IEEE 802.11 (kode induk 1/2, K=7) dengan P = [[1,1,0],[1,0,1]] (p=3, w=4), keluaran (A₁B₁, A₂B₂, A₃B₃) = (10, 11, 01) membuang B₂ dan A₃ sehingga terkirim (1, 0, 1, 1) ber-laju 3/4 dan d_free = 5. Latihan: Tentukan laju dan bit terkirim untuk P = [[1,1],[1,0]] atas (11, 01, 10, 00).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada puncturing periodik kode konvolusional; rate-matching LDPC 5G dibahas di Bab 18.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kode konvolusional dan menyiapkan implementasi Wi-Fi pada Bab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi posisi punctured dengan bit 0 keras (+1 pada BPSK) alih-alih LLR = 0, yang membiaskan metrik cabang Viterbi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Kode Modern Iteratif: Kode Turbo dan LDPC pada Graf Tanner</h2></summary>

<p><strong>Catatan:</strong> Menjembatani kode aljabar klasik dengan pengkodean modern mendekati batas Shannon melalui kode Turbo paralel dan LDPC pada graf bipartit.</p>

  <details>
  <summary><h3>A. Kode Turbo: Pengkode RSC Paralel dan Peran Interleaver Acak-Semu</h3></summary>

  <p><strong>Catatan:</strong> Membahas arsitektur Parallel Concatenated Convolutional Code (PCCC) Berrou, Glavieux, dan Thitimajshima (1993).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan pengkode RSC dari non-rekursif dan menghitung laju kode Turbo standar maupun punctured.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Pengkode Recursive Systematic Convolutional (RSC) dengan umpan balik g₀(D) (input bobot 1 memberi keluaran berbobot tak-hingga).</li>
      <li>Perangkaian paralel dua RSC dipisahkan oleh interleaver acak-semu Π berukuran N.</li>
      <li>Laju dasar 1/3 (u, p₁, p₂) dan puncturing bergantian menjadi laju 1/2.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 16 §16.1; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 14 §14.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Turbo menyusun dua pengkode RSC identik secara paralel: RSC 1 menerima u dan menghasilkan p₁; RSC 2 menerima u' = Π(u) dan menghasilkan p₂. Kata sandi (u, p₁, p₂) ber-laju 1/3 (atau 1/2 bila p₁, p₂ ditusuk bergantian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk fungsi alih RSC G(D) = [1, g₁(D)/g₀(D)]. 2) Terapkan interleaver Π panjang N agar pola input bobot-2 di RSC 1 terpecah di RSC 2. 3) Hitung laju efektif termasuk bit terminasi: R = N / (3N + 4m) untuk laju 1/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengkode RSC 3GPP LTE/UMTS memakai m = 3 dengan g₀(D) = 1+D²+D³ (13₈) dan g₁(D) = 1+D+D³ (15₈). Untuk N = 1.024 bit pada laju 1/3, keluaran penuhnya 3(1.024) + 12 = 3.084 bit (R ≈ 0,332), atau ~2.060 bit jika di-puncturing ke laju 1/2. Latihan: Jelaskan mengapa input bobot-1 pada RSC tidak pernah menghasilkan keluaran berbobot berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada PCCC; varian Serial Concatenated (SCCC) dan interleaver QPP LTE diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan evolusi kode konvolusional (Bab 15) menuju dekoding iteratif lunak pada Subbab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pengkode non-rekursif di arsitektur paralel Turbo; input bobot-1 menghasilkan kata sandi berbobot rendah sehingga interleaving gain hilang.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip Dekoding Turbo Iteratif: Pertukaran Informasi Ekstrinsik dan Error Floor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua dekoder SISO (BCJR/Log-MAP) bertukar informasi ekstrinsik L_e selama beberapa iterasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memisahkan LLR posterior menjadi informasi kanal, a priori, dan ekstrinsik serta mengenali waterfall dan error floor.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Algoritma BCJR (MAP bit-demi-bit): L_post(u_k) = L_ch + L_a(u_k) + L_e(u_k).</li>
      <li>Aturan ketat: hanya informasi ekstrinsik L_e (bukan L_post) yang diteruskan ke dekoder mitra.</li>
      <li>Kurva BER: daerah tebing curam (waterfall) vs. lantai galat (error floor).</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 14 §14.2–14.3; MacKay (2003, ITILA, ISBN 978-0521642981) Bab 48.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dekoder SISO menerima LLR kanal sistematis L_ch dan informasi a priori L_a dari mitra, lalu menghitung LLR posterior L_post. Informasi baru yang dikirim ke mitra hanyalah L_e = L_post − L_ch − L_a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi L_{a,1} = 0. 2) Dekoder 1 menghasilkan L_{e,1} = L_{post,1} − L_ch − L_{a,1}. 3) Interleave menjadi L_{a,2} = Π(L_{e,1}). 4) Dekoder 2 menghasilkan L_{e,2}, lalu de-interleave menjadi L_{a,1} = Π⁻¹(L_{e,2}). 5) Ulangi 4–8 iterasi lalu ambil tanda(L_{post,2}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika L_ch = +1,4 dan L_{a,1} = +0,8, lalu dekoder 1 BCJR menghasilkan L_{post,1} = +3,1, maka informasi ekstrinsik yang diteruskan ke dekoder 2 adalah L_{e,1} = 3,1 − 1,4 − 0,8 = +0,9 (bukan +3,1). Latihan: Mengapa kurva BER Turbo melandai (error floor) di sekitar 10⁻⁶–10⁻⁷, dan bagaimana outer CRC/BCH mengatasinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pertukaran ekstrinsik dan kurva BER; rincian rekursi α, β, γ BCJR di luar cakupan mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kode Turbo dengan pertukaran pesan pada Graf Tanner LDPC (Subbab 16.C–D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim L_post utuh alih-alih L_e ke dekoder mitra, yang memicu umpan balik positif palsu dan merusak konvergensi.</p>

  </details>

  <details>
  <summary><h3>C. Kode LDPC (Low-Density Parity-Check) dan Representasi Graf Tanner</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan kode LDPC dengan matriks H sangat jarang beserta visualisasi graf bipartit Tanner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi matriks H LDPC menjadi Graf Tanner dan menghitung laju desain R kode reguler (d_v, d_c).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks cek paritas jarang H (Gallager, 1962) dan LDPC reguler (d_v, d_c) vs. ireguler.</li>
      <li>Pemetaan matriks H berukuran m × n ke Graf Tanner: n Variable Nodes (VN) dan m Check Nodes (CN).</li>
      <li>Laju desain R_des = 1 − m/n = 1 − d_v/d_c (laju sejati R = 1 − rank(H)/n ≥ R_des).</li>
      <li>Rujukan: MacKay (2003, ITILA, ISBN 978-0521642981) Bab 47; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 15 §15.1–15.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode LDPC [n, k] didefinisikan oleh matriks H berukuran m × n dengan entri 1 sangat sedikit (O(n)). Pada kode reguler (d_v, d_c), tiap kolom berbobot d_v dan tiap baris berbobot d_c sehingga n·d_v = m·d_c dan R_des = 1 − d_v/d_c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek bobot kolom d_v dan baris d_c pada H. 2) Gambar n simpul variabel v₁..v_n dan m simpul cek c₁..c_m. 3) Hubungkan sisi (v_j, c_i) bila H_{i,j} = 1. 4) Hitung k = n − rank(H) dan R = k/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Matriks H berukuran 4 × 8 dengan baris [11110000; 00001111; 10101010; 01010101] memiliki d_v = 2, d_c = 4, dan 16 sisi pada Graf Tanner. Karena jumlah keempat baris = 0 mod 2, rank(H) = 3 sehingga R_des = 0,5 sedangkan laju sejatinya R = (8 − 3)/8 = 0,625. Latihan: Untuk LDPC reguler (3, 6) panjang n = 1.200 bit berperingkat penuh, tentukan m dan k.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada LDPC biner dan Graf Tanner; LDPC non-biner atas GF(2ᵐ) di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi struktur graf dasar bagi algoritma Message Passing pada Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira laju LDPC selalu tepat 1 − m/n tanpa memeriksa ketergantungan linear antar-baris matriks H.</p>

  </details>

  <details>
  <summary><h3>D. Message Passing pada Graf Tanner: Bit-Flipping, Sum-Product, dan Min-Sum</h3></summary>

  <p><strong>Catatan:</strong> Membahas dekoding iteratif LDPC dari bit-flipping keras hingga Belief Propagation (Sum-Product) dan Min-Sum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjalankan Bit-Flipping, menghitung pembaruan pesan Min-Sum, dan menjelaskan bahaya 4-cycle.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Bit-Flipping Gallager: hitung cek gagal per VN dan balik bit yang melanggar terbanyak.</li>
      <li>Sum-Product (Belief Propagation) di domain LLR dan aproksimasi efisien Min-Sum.</li>
      <li>Pengaruh panjang siklus terpendek (girth): menghindari 4-cycle demi independensi pesan.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 15 §15.3; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 17 §17.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam dekoding Min-Sum, setiap Check Node c_i mengirim ke v_j pesan m_{c_i→v_j} = (∏_{j'∈N(i)∖j} sgn(m_{v_{j'}→c_i})) · min_{j'∈N(i)∖j} |m_{v_{j'}→c_i}|, sementara Variable Node menjumlahkan LLR kanal dengan pesan cek tetangga lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi v_j→c_i dengan LLR kanal L_j. 2) Langkah CN: untuk tiap tepi (i, j), hitung produk tanda dan min absolut dari tetangga j' ≠ j. 3) Langkah VN: L_{total,j} = L_j + ∑ m_{c_i→v_j} dan m_{v_j→c_i} = L_{total,j} − m_{c_i→v_j}. 4) Hentikan bila H·x̂ᵀ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Check Node c₁ terhubung ke v₁..v₄ dengan pesan masuk (+2,5; −0,8; +1,9; +3,2). Pesan balik ke v₂ memakai tetangga lain {v₁, v₃, v₄} bertanda (+) semua dengan min = 1,9 → m_{c1→v2} = +1,9. Untuk v₁, tetangga lain punya satu (−) pada v₂ dengan min = 0,8 → m_{c1→v1} = −0,8. Latihan: Jelaskan mengapa dua baris H yang sama-sama bernilai 1 di kolom 2 dan 5 membentuk 4-cycle.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Bit-Flipping dan Min-Sum; Offset/Normalized Min-Sum dan Density Evolution di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Graf Tanner (Subbab 16.C) dengan algoritma dekoding yang dipakai di SSD dan 5G.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikutsertakan pesan v_j sendiri saat menghitung min dan tanda balik ke v_j; aturan ekstrinsik mewajibkan j' ≠ j.</p>

  </details>

  <details>
  <summary><h3>E. QC-LDPC (Quasi-Cyclic LDPC) untuk Implementasi Paralel Wi-Fi, 5G, dan SSD</h3></summary>

  <p><strong>Catatan:</strong> Membahas matriks blok siklik terstruktur (QC-LDPC) untuk pengkodean linear dan dekoder paralel berkecepatan puluhan Gbps.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun matriks H QC-LDPC dari matriks dasar eksponen geser siklik berukuran Z × Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Ekspansi matriks H (m_b·Z) × (n_b·Z) dari matriks dasar B berukuran m_b × n_b.</li>
      <li>Entri s ≥ 0 diganti matriks identitas Z × Z digeser kanan s langkah; entri −1 diganti matriks nol Z × Z.</li>
      <li>Standar QC-LDPC pada IEEE 802.11n/ax (Wi-Fi) dan 5G NR.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 17 §17.6; 3GPP TS 38.212 §5.3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QC-LDPC menggunakan faktor ekspansi Z. Setiap sel B_{i,j} pada matriks dasar m_b × n_b diperluas menjadi blok nol Z × Z (bila −1) atau permutasi siklik P^s berukuran Z × Z (bila 0 ≤ s &lt; Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan Z dan matriks dasar B (m_b × n_b). 2) Bangun H berdimensi (m_b·Z) × (n_b·Z). 3) Cegah 4-cycle pada subblok 2×2 tak-nol dengan memastikan (s₁,₁ − s₁,₂) − (s₂,₁ − s₂,₂) ≢ 0 (mod Z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Wi-Fi IEEE 802.11n blok n = 648 bit laju 1/2 (n_b = 24, m_b = 12), faktor ekspansinya Z = 648 / 24 = 27 dan k = 12 × 27 = 324 bit. Untuk subblok 2×2 dengan s₁,₁=0, s₁,₂=3, s₂,₁=1, s₂,₂=5: (0−3)−(1−5) = 1 ≢ 0 (mod 27), bebas 4-cycle. Latihan: Tentukan Z pada blok Wi-Fi n = 1.944 bit dengan n_b = 24.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada struktur blok siklik dan syarat bebas 4-cycle; desain matriks dasar 5G BG1/BG2 diulas di Bab 18.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab kode iteratif dan langsung diterapkan pada studi kasus Wi-Fi/5G (Bab 18.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan modulo Z saat menguji syarat 4-cycle atau menyamakan geseran dua baris/kolom yang langsung memunculkan Z buah 4-cycle.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Penyimpanan &amp; Media Optik: ECC RAM, RAID-6, dan CD CIRC</h2></summary>

<p><strong>Catatan:</strong> Membedah arsitektur koreksi galat pada perangkat keras dan penyimpanan: ECC RAM (Hsiao SECDED &amp; Chipkill), RAID-6, CD CIRC, Ceph/HDFS, dan scrubbing.</p>

  <details>
  <summary><h3>A. ECC RAM (DDR4/DDR5): Matriks Hsiao SECDED (72, 64) dan Chipkill</h3></summary>

  <p><strong>Catatan:</strong> Membahas perlindungan 64 bit data memori peladen dengan 8 bit paritas ber-latensi minimum (matriks Hsiao) serta Chipkill.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjelaskan keunggulan matriks Hsiao (1970) pada SECDED (72, 64) dan prinsip Chipkill berbasis simbol.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Matriks Hsiao (1970): semua kolom berbobot ganjil (1, 3, 5) dengan bobot baris seimbang untuk meminimalkan pohon XOR.</li>
      <li>SECDED (72, 64): d_min = 4, koreksi 1-bit dan deteksi 2-bit dalam 1 siklus akses memori.</li>
      <li>Chipkill (IBM/AMD) berbasis simbol 4-bit/8-bit vs. ECC on-die DDR5.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 16 §16.1; Hsiao (1970, IBM J. Res. Dev. 14(4):395–401).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Hsiao (72, 64) menyusun 72 kolom H (8 × 72) hanya dari kolom berbobot ganjil: 8 kolom bobot 1, semua C(8,3) = 56 kolom bobot 3, dan 8 kolom bobot 5. Total entri 1 adalah 216 sehingga setiap baris hanya perlu XOR 27 bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai I₈ untuk 8 kolom cek. 2) Isi 64 kolom data dengan 56 kolom bobot 3 dan 8 kolom bobot 5 yang seimbang per baris. 3) Karena semua kolom berbobot ganjil, d_min = 4 terjamin. 4) Untuk Chipkill x4, gunakan kode simbol 4-bit GF(2⁴) lintas chip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Hsiao (72, 64), kedalaman pohon XOR 2-input tiap baris hanya ⌈log₂ 27⌉ = 5 gerbang. Bila 1 chip DRAM x4 mati total (4 bit rusak), SECDED (72, 64) gagal; Chipkill memetakan 128 bit data + 16 bit ECC ke 36 chip x4 (simbol 4-bit) sehingga 1 chip mati = 1 simbol rusak dan pulih 100%. Latihan: Hitung jumlah kolom bobot 3 tersedia untuk SECDED 9-bit paritas (melindungi 128 bit data).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ECC memori utama; ECC NAND Flash telah dibahas di Bab 10.E.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan matriks H (Bab 4.D) dan SECDED (Bab 3.D) ke arsitektur memori peladen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ECC on-die pada DDR5 non-ECC sudah melindungi bus memori; ECC on-die hanya melindungi sel internal chip, bukan jalur bus.</p>

  </details>

  <details>
  <summary><h3>B. RAID-6: Paritas P (XOR) dan Q (Reed-Solomon atas GF(2⁸))</h3></summary>

  <p><strong>Catatan:</strong> Membedah matematika RAID-6 standar Linux (Anvin) yang menjamin ketahanan terhadap kegagalan dua disk serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung blok paritas P dan Q pada RAID-6 serta memulihkan dua disk gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Paritas baris P = ⊕ D_i dan paritas Q = ⊕ 2ⁱ·D_i di GF(2⁸) (0x11D).</li>
      <li>Evaluasi Horner untuk Q dan optimasi SIMD xtime (32 byte/instruksi tanpa tabel).</li>
      <li>Empat skenario pemulihan RAID-6: 2 data, 1 data + Q, 1 data + P, atau P + Q.</li>
      <li>Rujukan: Anvin (2004/2011, The Mathematics of RAID-6, Linux Kernel Docs); Plank (2005, Erasure Codes for Storage Applications, FAST Tutorial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RAID-6 dengan n disk data (n ≤ 255) menambah disk paritas P = ⊕_{i=0..n−1} D_i dan Q = ⊕_{i=0..n−1} 2ⁱ·D_i di GF(2⁸) (0x11D), setara kode RS terpendek berjarak d_min = 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P dengan XOR semua stripe. 2) Hitung Q via Horner dari D_{n−1} turun ke D₀ dengan xtime + XOR. 3) Jika 2 data hilang, pakai pemulihan erasure 2×2 (Bab 13.E); jika D_x dan P hilang, pulihkan D_x = 2^(−x)·(Q ⊕ Q_parsial) lalu hitung P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk D₀ = 0x10, D₁ = 0x20, D₂ = 0x05: P = 0x10^0x20^0x05 = 0x35; Horner memberi xtime(0x05)^0x20 = 0x2A, lalu xtime(0x2A)^0x10 = 0x44 = Q. Jika D₁ dan P rusak: Q_parsial = 0x10 ^ 4·0x05 = 0x04, maka 2·D₁ = 0x44 ^ 0x04 = 0x40 → D₁ = 0x20, lalu P = 0x35. Latihan: Hitung P dan Q untuk D = [0x80, 0x01, 0x02, 0x04] di GF(2⁸) (0x11D).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada RAID-6 dual-parity; RAID-TP triple-parity dibahas singkat via matriks Cauchy.</p>

  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan sistem erasure GF(2⁸) (Bab 9.E &amp; 13.E) di sistem penyimpanan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser bit tanpa reduksi XOR 0x1D saat menghitung 2ⁱ·D_i sehingga persamaan P dan Q menjadi bergantung linear.</p>

  </details>

  <details>
  <summary><h3>C. Compact Disc Audio (IEC 60908): Cross-Interleaved Reed-Solomon Code (CIRC)</h3></summary>

  <p><strong>Catatan:</strong> Membedah sistem CIRC pada CD Audio yang memadukan dua kode RS pendek dan cross-interleaving untuk menahan goresan fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung laju kode CIRC, menjelaskan alur C₂–interleaver–C₁, dan menghitung panjang burst tertahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Frame 24 byte audio → C₂ RS(28, 24) → interleaver 28 jalur D = 4 frame → C₁ RS(32, 28) (IEC 60908).</li>
      <li>Penandaan erasure oleh C₁ (jika &gt; 1 byte rusak) untuk disebar ke 28 frame C₂ berbeda.</li>
      <li>Ketahanan burst hingga ~4.000 bit kanal (~2,4 mm goresan melingkar pada cakram CD).</li>
      <li>Rujukan: IEC 60908:1999 (Compact disc digital audio system); Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 11 §11.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CIRC merangkai outer C₂ RS(28, 24, 5) dan inner C₁ RS(32, 28, 5) atas GF(2⁸), dipisahkan oleh interleaver konvolusional 28 jalur dengan langkah D = 4 frame (sebaran total 108 frame). Laju murni CIRC adalah R = (24/28)×(28/32) = 0,75.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) C₁ mengoreksi 1 galat acak; bila &gt; 1 simbol rusak, C₁ menandai seluruh 28 byte sebagai erasure. 2) De-interleaver menyebarkan 28 tanda erasure ke 28 blok C₂ berbeda. 3) C₂ RS(28, 24) memulihkan hingga 4 erasure per blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena sebaran interleaver mencapai 27 × 4 = 108 frame, burst sepanjang 12 frame berturut-turut (= 336 byte data ≈ 2.688 bit atau ~4.000 bit kanal termasuk EFM, setara ~2,4 mm goresan) terpecah menjadi ≤ 4 erasure per blok C₂ dan pulih sempurna. Latihan: Mengapa menyetel C₁ untuk mengoreksi t = 2 galat tanpa erasure flagging justru memperburuk kinerja CIRC?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada CIRC CD Audio; lapisan ketiga RSPC CD-ROM dan modulasi EFM di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan RS terpendek (Bab 11.E), erasure flagging (Bab 13.A), dan interleaver konvolusional (Bab 14.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan C₁ memaksakan koreksi t = 2 galat saat burst besar; peluang salah koreksi (miscorrection) C₁ menipu C₂ tanpa tanda erasure.</p>

  </details>

  <details>
  <summary><h3>D. Erasure Coding pada Penyimpanan Terdistribusi (Ceph, HDFS, Object Storage)</h3></summary>

  <p><strong>Catatan:</strong> Membahas penerapan RS(k, m) pada klaster petabita untuk menggantikan replikasi 3× dengan overhead penyimpanan rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung penghematan kapasitas, biaya baca pemulihan (repair amplification), dan toleransi node RS(k, m).</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Replikasi 3× (overhead 200%, tahan 2 node mati) vs. RS(6, 3) / RS(8, 3) / RS(10, 4).</li>
      <li>Repair amplification: butuh membaca k fragmen untuk merekonstruksi 1 fragmen hilang.</li>
      <li>Matriks Cauchy sistematis (Jerasure / ISA-L) di GF(2⁸) untuk percepatan XOR.</li>
      <li>Rujukan: Plank (2005, Erasure Codes for Storage Applications, FAST Tutorial); Weatherspoon &amp; Kubiatowicz (2002, IPTPS, Erasure Coding vs. Replication).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema RS(k, m) memecah objek menjadi k fragmen data plus m fragmen paritas ke (k + m) server berbeda. Sistem tahan m server mati serentak dengan faktor ruang F = (k + m)/k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung C_raw = ((k + m)/k) · C_net. 2) Toleransi kegagalan simultan = m node. 3) Hitung biaya I/O pemulihan 1 fragmen hilang = k × ukuran fragmen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 100 TiB data bersih: replikasi 3× butuh 300 TiB (tahan 2 node); HDFS RS(6, 3) butuh (9/6)×100 = 150 TiB (tahan 3 node, hemat 150 TiB); Ceph RS(8, 3) butuh 137,5 TiB (overhead 37,5%, tahan 3 node, pemulihan baca 8 fragmen). Latihan: Hitung C_raw untuk 240 TiB data memakai RS(10, 4) dan penghematannya dibanding replikasi 3×.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada RS(k, m) klasik; Locally Repairable Codes (LRC) diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas RAID-6 (Subbab 17.B, m = 2) ke skala klaster terdistribusi (m ≥ 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan RS(10, 4) pada basis data IOPS acak kecil tanpa memperhitungkan penalti baca/tulis sebesar k.</p>

  </details>

  <details>
  <summary><h3>E. Scrubbing Proaktif, Silent Data Corruption, dan Estimasi MTTDL</h3></summary>

  <p><strong>Catatan:</strong> Membahas manajemen siklus hidup ECC penyimpanan agar akumulasi bit-rot laten tidak melampaui kapasitas kode saat rebuild.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjelaskan silent data corruption, peran background scrubbing, dan memodelkan MTTDL RAID-5 vs. RAID-6.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Latent Sector Error (LSE) dan silent data corruption yang luput dari kontroler disk.</li>
      <li>End-to-end checksum (ZFS/Btrfs) untuk deteksi korup diam-diam dan self-healing.</li>
      <li>Model Markov MTTDL: RAID-5 ≈ μ/(n(n−1)λ²) vs. RAID-6 ≈ μ²/(n(n−1)(n−2)λ³).</li>
      <li>Rujukan: Bairavasundaram dkk. (2007, ACM SIGMETRICS, Latent Sector Errors); Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n disk dengan laju gagal λ dan laju rebuild μ (μ ≫ λ), model Markov memberi MTTDL_{RAID-5} ≈ μ/(n(n−1)λ²) dan MTTDL_{RAID-6} ≈ μ²/(n(n−1)(n−2)λ³). Scrubbing berkala membersihkan LSE sebelum disk kedua gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung λ = AFR / 8.760 jam⁻¹ dan μ = 1 / T_rebuild jam⁻¹. 2) Substitusikan ke rumus MTTDL. 3) Jadwalkan scrubbing berkala dan aktifkan checksum end-to-end.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Larik 10 disk dengan AFR = 2% (λ ≈ 2,28×10⁻⁶/jam) dan T_rebuild = 20 jam (μ = 0,05/jam): MTTDL_{RAID-5} ≈ 1,07×10⁸ jam (namun 1 LSE saja saat rebuild menggagalkan pemulihan), sedangkan MTTDL_{RAID-6} melonjak ke ≈ 2,9×10¹¹ jam. Latihan: Jelaskan mengapa kenaikan kapasitas disk 1 TB → 20 TB membuat RAID-5 tidak lagi aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model analitik MTTDL dan scrubbing; kegagalan berkorelasi penuh di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan deteksi checksum/CRC (Bab 7) dan koreksi RAID-6 (Subbab 17.B) dalam keandalan jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira RAID-6 kebal kehilangan data tanpa scrubbing berkala; dua LSE laten saat rebuild tetap menghilangkan stripe.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Komunikasi &amp; Identifikasi: QR Code, Wi-Fi/5G, dan Audit Sistem</h2></summary>

<p><strong>Catatan:</strong> Mengulas penerapan koreksi galat pada QR Code, Wi-Fi &amp; 5G NR, perbandingan tujuh keluarga kode, uji verifikasi dekoder, dan metodologi desain end-to-end.</p>

  <details>
  <summary><h3>A. QR Code (ISO/IEC 18004): Reed-Solomon GF(2⁸), Level L/M/Q/H, dan Masking</h3></summary>

  <p><strong>Catatan:</strong> Membedah perlindungan galat QR Code: payload RS dengan akar awal b = 0, interleaving sub-blok, dan format info BCH.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung kapasitas koreksi level L/M/Q/H, menyusun blok RS QR Code, dan menjelaskan BCH(15, 5) format info.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Empat level ECC QR Code: L (~7%), M (~15%), Q (~25%), H (~30%) (ISO/IEC 18004:2015 §7.5).</li>
      <li>RS atas GF(2⁸) (0x11D) dengan akar awal b = 0 (g(x) dimulai dari x + 1) dan interleaving sub-blok.</li>
      <li>Format Information (15 bit) dilindungi BCH(15, 5, 7) bermask 0x5412; Version Info memakai BCH(18, 6, 7).</li>
      <li>Rujukan: ISO/IEC 18004:2015 §7.5 &amp; §7.9; Wicker (1995, Error Control Systems, ISBN 978-0132008099) Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QR Code memakai RS(n, k) terpendek atas GF(2⁸) (0x11D) dengan g(x) = ∏_{i=0..2t−1}(x + αⁱ) (b = 0). Metadata 5-bit Format Info dilindungi terpisah oleh BCH(15, 5, 7) (t = 3 bit) sebelum payload RS dibaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil (n_i, k_i) per blok dari tabel Versi &amp; level ISO/IEC 18004. 2) Hitung byte ECC memakai g(x) dengan b = 0. 3) Interleave byte data antar-blok lalu byte ECC antar-blok. 4) Masking pola optimal (0..7) dan kodekan format info via BCH(15, 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>QR Versi 1-M memakai 1 blok RS(26, 16) (16 byte data, 10 ECC, t = 5 byte). Versi 5-Q (total 134 byte codeword: 62 byte data + 72 byte ECC) memecah blok menjadi 2 blok RS(33, 15) + 2 blok RS(34, 16) (masing-masing 18 byte ECC, t = 9 byte/blok, total tahan 36 byte rusak). Latihan: Mengapa pada rumus Forney dekoder QR Code faktor pengali Xₗ^(1−b) bernilai Xₗ?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur ECC dan format info QR Code; mode encoding Kanji/alfanumerik dan detail penalti masking di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan RS terpendek (Bab 11.E), BCH(15, 5, 7) (Bab 10.A), dan block interleaving (Bab 14.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai b = 1 pada generator atau dekoder RS untuk QR Code; standar ISO/IEC 18004 mewajibkan b = 0.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Galat pada Wi-Fi (IEEE 802.11) dan Jaringan Seluler 5G NR</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan susunan kontrol galat berlapis di jaringan nirkabel: CRC deteksi frame bersama BCC/LDPC (Wi-Fi) dan Polar/LDPC (5G NR).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memetakan peran CRC, pengkode konvolusional/LDPC, dan Polar Code pada Wi-Fi serta 5G NR.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Wi-Fi (IEEE 802.11-2020): konvolusional (2, 1, 7) punctured atau QC-LDPC (648/1296/1944 bit) + CRC-32 FCS.</li>
      <li>5G NR kanal data (3GPP TS 38.212): QC-LDPC BG1/BG2 + CRC-24A/B.</li>
      <li>5G NR kanal kontrol: Polar Codes (Arıkan) dengan CA-SCL untuk blok pendek.</li>
      <li>Rujukan: IEEE Std 802.11-2020 §17 &amp; §19; 3GPP TS 38.212 §5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan fisik (PHY) memakai FEC mendekati kapasitas (QC-LDPC untuk data besar dan Polar Code untuk kontrol pendek 5G), sementara lapisan MAC/Transport membubuhkan CRC-24/CRC-32 untuk validasi pasca-dekoding dan memicu HARQ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambah CRC-24A ke blok transport 5G NR (atau pecah dengan CRC-24B tiap blok jika melebihi batas BG1/BG2). 2) Kodekan dengan QC-LDPC (BG1 laju 1/3..8/9; BG2 laju 1/5..2/3). 3) Hentikan iterasi Min-Sum saat cek paritas dan CRC lolos.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Wi-Fi 6, frame MAC 1.500 B + 4 B FCS CRC-32 (= 12.032 bit) memakai QC-LDPC n = 1.944 bit laju 5/6 (k = 1.620 bit/blok) membutuhkan ⌈12.032 / 1.620⌉ = 8 blok (15.552 bit terkode). Latihan: Mengapa 5G NR memilih Polar Code untuk pesan kontrol pendek alih-alih LDPC?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur makro Wi-Fi/5G; teori channel polarization Arıkan dibahas mendalam pada Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan CRC-32 (Bab 7.D), puncturing (Bab 15.E), dan QC-LDPC (Bab 16.E) dalam standar telekomunikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Wi-Fi atau 5G hanya memakai satu kode tunggal; HARQ memadukan CRC, rate-matching, dan FEC dinamis.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Menyeluruh Keluarga Kode: Overhead, Gain, Kompleksitas, dan Latensi</h3></summary>

  <p><strong>Catatan:</strong> Mensintesis tujuh keluarga kode Buku 20 dalam kerangka evaluasi kuantitatif lintas empat dimensi rekayasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membandingkan Hamming, CRC, BCH, RS, Konvolusional, Turbo, dan LDPC pada overhead, gain, kompleksitas, dan latensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Domain unggul: deteksi (CRC), latensi sub-ns (SECDED), acak keras (BCH), burst/erasure (RS), dan AWGN (LDPC/Turbo).</li>
      <li>Trade-off laju kode, coding gain (dB pada BER = 10⁻⁵), kompleksitas dekoder, dan latensi blok.</li>
      <li>Alasan kode aljabar klasik tetap tak tergantikan oleh LDPC/Turbo di blok kecil dan penyimpanan.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 &amp; 17; Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 1 &amp; 15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan kode bergantung pada kendala sistem: SECDED unggul pada latensi 1 siklus clock (64 bit); CRC untuk deteksi cepat; BCH untuk koreksi acak hard-decision; RS tak tertandingi untuk erasure/burst byte; Viterbi untuk aliran pendek soft-decision; LDPC/Turbo unggul pada blok ≥ 1.000 bit ber-throughput tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan ukuran blok, profil galat dominan, dan batas latensi. 2) Eliminasi kode yang melanggar kendala latensi/kompleksitas. 3) Bandingkan coding gain dan overhead laju kandidat tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bus RAM DDR5 (&lt; 2 ns) wajib memakai SECDED Hsiao (72, 64), sedangkan tautan satelit blok 4.096 bit memakai LDPC laju 1/2 (coding gain ~9–10 dB). Latihan: Susun matriks keputusan BCH, RS, Viterbi, dan LDPC untuk: (a) paket IoT 16-byte, (b) klaster objek 100 TB.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sintesis komparatif kode Buku 20; perhitungan kurva kapasitas AWGN eksak dilakukan di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 2–16 menjadi peta keputusan praktis sebelum verifikasi dan desain akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih LDPC untuk blok sangat pendek (misal 64 bit) atau RS untuk AWGN ber-SNR rendah tanpa soft-decision.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi, Pengujian Injeksi Galat, dan Audit Implementasi Dekoder</h3></summary>

  <p><strong>Catatan:</strong> Membahas prosedur uji deterministik untuk memastikan implementasi pengkode/dekoder bebas bug indeks, invers nol, dan kasus tepi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merancang suite uji otomatis untuk memverifikasi Hamming, CRC, BCH, dan RS terhadap batas teoretisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Uji identitas: kata sandi nol, pola 1..t galat acak, dan cek sindrom nol pasca-koreksi.</li>
      <li>Uji batas RS/BCH: tepat t galat, tepat 2t erasure, dan kombinasi 2v + e = 2t.</li>
      <li>Kasus tepi: galat di indeks i = 0 dan n' − 1, Δ = 0 beruntun di BM, serta penolakan aman saat &gt; t galat.</li>
      <li>Rujukan: Moon (2005, Error Correction Coding, ISBN 978-0471648000) Bab 6 §6.4–6.5; Williams (1993, A Painless Guide to CRC Error Detection Algorithms, Rocksoft) §16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekoder terverifikasi harus lolos: (1) vektor uji standar (misal '123456789' CRC-32), (2) kasus batas 0 ≤ v ≤ t dan 2v + e ≤ 2t termasuk indeks ujung 0 dan n'−1, serta (3) abort aman saat jumlah akar Chien ≠ deg(Λ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji 0 galat (early exit). 2) Suntikkan tepat t galat termasuk indeks 0 dan n'−1 serta 2v + e = 2t. 3) Suntikkan t + 1 dan t + 2 galat untuk memastikan dekoder tidak crash dan menolak saat deg(Λ) ≠ jumlah akar Chien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji RS(26, 16) (t = 5) QR Code: (a) 0 galat keluar sebelum BM; (b) 5 galat di [0, 1, 12, 24, 25] wajib pulih 100%; (c) 6 galat di mana deg(Λ) = 5 tapi Chien hanya menemukan 3 akar di [0..25] wajib mengembalikan status gagal (abort). Latihan: Tulis skenario uji kasus tepi xtime GF(2⁸) saat MSB = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji unit fungsional dan batas aljabar; simulasi Monte Carlo kurva BER vs. E_b/N₀ dibahas di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan standar jaminan mutu perangkat lunak untuk semua algoritma Bab 3–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji 1 galat di tengah blok; bug paling sering bersembunyi di ujung i = 0, i = n' − 1, dan kasus Δ = 0 pada BM.</p>

  </details>

  <details>
  <summary><h3>E. Metodologi Pemilihan Kode End-to-End dan Jembatan ke Buku 21</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan alur desain sistem kontrol galat dari awal hingga akhir serta menyerahkan teori kapasitas Shannon ke Buku 21.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merancang arsitektur kontrol galat lengkap untuk skenario baru dan memetakan lanjutannya ke kapasitas kanal.</p>

  <h4>Poin bahasan</h4>
  <ul>
      <li>Alur 5 langkah: profil kanal → target BER/UBER → batasan latensi &amp; daya → pilih kode/rangkaian → validasi margin.</li>
      <li>Studi desain end-to-end telemetri, penyimpanan, dan jaringan tertanam.</li>
      <li>Jembatan ke Buku 21 (Channel Coding: Kapasitas dan Shannon Limit): C = B log₂(1 + SNR) dan teorema pengkodean kanal.</li>
      <li>Rujukan: Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.6–1.7; MacKay (2003, ITILA, ISBN 978-0521642981) Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain kontrol galat end-to-end memadukan model kanal, target BER/UBER, dan kendala perangkat keras. Buku 20 memfokuskan konstruksi dan dekoder diskretnya, sementara batas fundamental laju maksimum kanal C dijawab oleh Teorema Shannon pada Buku 21.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karakterisasi kanal (BSC, BEC, Gilbert-Elliott, AWGN). 2) Tetapkan target UBER/BER dan panjang frame. 3) Pilih FEC primer + CRC deteksi. 4) Hitung overhead laju R dan buffer. 5) Pastikan R &lt; C (dihitung eksak di Buku 21).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Telemetri akustik bawah air (256 B/paket, latensi ~2 d, fading burst ~30 bit) memadukan CRC-16 + konvolusional (2, 1, 7) + block interleaver D = 16 (atau outer RS) agar tahan burst tanpa menunggu ARQ. Latihan: Susun argumen mengapa satelit LEO 100 Mbps memilih LDPC + CRC-32 dibanding RS tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 20; Teorema Pengkodean Kanal Berderau, kapasitas BSC/AWGN, dan batas Shannon dibahas penuh di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Buku 20 sekaligus pintu masuk langsung ke Buku 21 dalam rumpun Teori Informasi dan Kompresi Data.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang kode ber-laju R &gt; C pada SNR tertentu; Teorema Shannon (Buku 21) membuktikan mustahil mencapai BER serendah mungkin saat R &gt; C.</p>

  </details>

</details>
