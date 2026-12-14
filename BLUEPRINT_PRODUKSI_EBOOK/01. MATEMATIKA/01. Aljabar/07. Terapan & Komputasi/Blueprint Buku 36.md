<h1>Kriptografi Kurva Elips: Grup Titik Kurva dan Protokol Modern</h1>

<h2>Daftar Bab Buku 36</h2>

<details>
<summary><h2>Bab 1: Medan hingga dan bentuk Weierstrass pendek</h2></summary>
<p><strong>Catatan:</strong> Pada medan prima 𝔽_p dengan karakteristik p &gt; 3, persamaan Weierstrass pendek y² ≡ x³ + ax + b (mod p) mendefinisikan himpunan titik afin bersama titik tak hingga O. Batas bab: rumus ini berlaku untuk karakteristik p &gt; 3, bukan medan biner 𝔽_{2^m}, karakteristik 3, atau gelanggang komposit ℤ_N. Rujukan: Hankerson, Menezes, &amp; Vanstone (2004), Bab 2–3; Washington (2008), Bab 2.</p>
<details>
<summary><h3>A. Koordinat di F_p</h3></summary>
<p><strong>Catatan:</strong> B36-01A — Koordinat di F_p: Representasi elemen medan prima 𝔽_p sebagai residu kanonik {0, 1, ..., p−1} dan pasangan koordinat afin (x, y) ∈ 𝔽_p × 𝔽_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menuliskan himpunan residu kanonik 𝔽_p dan mengidentifikasi koordinat afin (x, y) serta parameter kurva (p, a, b) dalam bentuk Weierstrass pendek.</p>
<h4>Poin bahasan</h4>
  <p>Konstruksi medan prima 𝔽_p = ℤ/pℤ untuk p prima &gt; 3; aritmetika penjumlahan, pengurangan, perkalian, dan invers modulo p; representasi titik afin (x, y) ∈ 𝔽_p × 𝔽_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>𝔽_p = {0, 1, ..., p−1} menyatakan medan hingga berorde prima p; a, b ∈ 𝔽_p adalah koefisien kurva Weierstrass pendek E/𝔽_p: y² ≡ x³ + ax + b (mod p); Δ_f = 4a³ + 27b² mod p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan p prima dan p &gt; 3. 2) Reduksi koefisien a, b dan koordinat x, y ke rentang [0, p−1]. 3) Gunakan teorema kecil Fermat u⁻¹ ≡ u^(p−2) (mod p) atau algoritma Euklides diperluas untuk invers elemen tak nol di 𝔽_p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), koefisien (a, b) = (2, 2) ∈ 𝔽₁₇ × 𝔽₁₇ dan Δ_f = 4(2)³ + 27(2)² = 140 ≡ 4 (mod 17) ≠ 0. Titik pembangkit G = (5, 1) memiliki koordinat x = 5, y = 1. Latihan: reduksi titik (−12, 18) ke koordinat kanonik di 𝔽₁₇ lalu periksa apakah hasilnya sama dengan G. Kunci: −12 ≡ 5 (mod 17) dan 18 ≡ 1 (mod 17), sehingga hasilnya tepat G = (5, 1).</p>
<h4>Batas Cakupan</h4>
  <p>Membatasi representasi pada koordinat afin atas medan prima 𝔽_p (p &gt; 3). Medan ekstensi 𝔽_{p^m} untuk m &gt; 1 dan koordinat projektif dibahas terpisah.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: Tidak ada (subbab pembuka buku); Lanjutan: B36-01B (pengujian keanggotaan titik pada persamaan kurva). Sumber: Hankerson et al. (2004), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Membiarkan koordinat negatif seperti (−12, 18) tanpa reduksi modulo p sebelum membandingkan kesamaan dua titik afin.</p>
</details>
<details>
<summary><h3>B. Uji persamaan afin</h3></summary>
<p><strong>Catatan:</strong> B36-01B — Uji persamaan afin: Prosedur substitusi langsung koordinat (x, y) ke persamaan y² − (x³ + ax + b) ≡ 0 (mod p) untuk memisahkan titik kurva dari titik luar kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi keanggotaan suatu pasangan (x, y) ∈ 𝔽_p × 𝔽_p pada kurva Weierstrass pendek melalui residu persamaan modulo p.</p>
<h4>Poin bahasan</h4>
  <p>Evaluasi ruas kiri L = y² mod p dan ruas kanan R = (x³ + ax + b) mod p; perhitungan residu r_eq = (L − R) mod p; penentuan status keanggotaan titik.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik afin P = (x, y) ∈ E(𝔽_p) jika dan hanya jika y² ≡ x³ + ax + b (mod p), ekuivalen dengan residu persamaan r_eq ≡ y² − x³ − ax − b ≡ 0 (mod p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung L ← y² mod p. 2) Hitung R ← (x³ + ax + b) mod p. 3) Hitung r_eq ← (L − R) mod p. 4) Terima P ∈ E(𝔽_p) hanya jika r_eq = 0 dan 0 ≤ x, y &lt; p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), uji Q = (6, 3): L = 3² = 9, R = 6³ + 2(6) + 2 = 230 ≡ 9 (mod 17), sehingga r_eq = 0 dan Q ∈ E(𝔽₁₇). Sebaliknya, untuk T = (4, 2): L = 4 dan R = 64 + 8 + 2 = 74 ≡ 6 (mod 17), sehingga r_eq = 15 ≠ 0 (bukan titik kurva). Latihan: uji titik (10, 6) dan (10, 5) pada kurva yang sama. Kunci: (10, 6) menghasilkan L = 36 ≡ 2 dan R = 1022 ≡ 2 (valid); (10, 5) menghasilkan L = 25 ≡ 8 ≠ 2 (ditolak).</p>
<h4>Batas Cakupan</h4>
  <p>Hanya menguji persamaan afin kurva; tidak menguji apakah titik berada dalam subgrup berorde prima tertentu (dibahas di Bab 8 dan Bab 17).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01A; Lanjutan: B36-01C (titik identitas O) dan B36-17A (validasi titik protokol). Sumber: Washington (2008), Bagian 2.1.</p>
<h4>Kesalahan umum</h4>
  <p>Lupa memeriksa batas rentang 0 ≤ x, y &lt; p sebelum evaluasi modulo sehingga menerima representasi non-kanonik.</p>
</details>
<details>
<summary><h3>C. Titik tak hingga O</h3></summary>
<p><strong>Catatan:</strong> B36-01C — Titik tak hingga O: Makna geometris-aljabar titik di tak hingga O sebagai elemen identitas aditif yang melengkapi himpunan titik afin menjadi E(𝔽_p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan perlunya titik tak hingga O melalui koordinat projektif homogen serta membedakannya dari pasangan afin (0, 0).</p>
<h4>Poin bahasan</h4>
  <p>Penutupan garis vertikal x = c pada bidang projektif ℙ²(𝔽_p); bentuk homogen Y²Z ≡ X³ + aXZ² + bZ³ (mod p); pembuktian O = (0 : 1 : 0) sebagai satu-satunya titik pada garis tak hingga Z = 0.</p>
<h4>Definisi &amp; notasi</h4>
  <p>E(𝔽_p) = {(x, y) ∈ 𝔽_p² : y² ≡ x³ + ax + b (mod p)} ∪ {O}; dalam koordinat projektif (X : Y : Z), titik afin (x, y) berkorespondensi dengan (x : y : 1) dan O = (0 : 1 : 0).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Homogenkan persamaan Weierstrass dengan mengganti x = X/Z dan y = Y/Z lalu kalikan Z³: Y²Z ≡ X³ + aXZ² + bZ³. 2) Substitusi Z = 0 menghasilkan X³ ≡ 0 ⇒ X = 0. 3) Karena (0 : 0 : 0) tidak sah di ℙ², satu-satunya titik dengan Z = 0 adalah (0 : 1 : 0) = O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), titik (0, 0) memberi 0² = 0 dan 0³ + 2(0) + 2 = 2 ≠ 0, sehingga (0, 0) bukan titik kurva dan bukan O. Titik O direpresentasikan secara projektif sebagai (0 : 1 : 0), bukan pasangan afin mana pun. Latihan: tunjukkan bahwa pada E₀/𝔽₁₇: y² ≡ x³ + x (mod 17), titik (0, 0) justru merupakan titik afin berorde 2 dan tetap berbeda dari O. Kunci: 0² ≡ 0³ + 0 (mod 17), sedangkan Z = 0 tetap memberi O = (0 : 1 : 0).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem koordinat Jacobian atau Lopez-Dahab secara rinci; fokus hanya pada peran O dalam melengkapi himpunan titik afin.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01B; Lanjutan: B36-03A (peran O sebagai identitas grup). Sumber: Washington (2008), Bagian 2.2–2.3.</p>
<h4>Kesalahan umum</h4>
  <p>Mengodekan titik tak hingga O sebagai (0, 0) dalam implementasi afin tanpa penanda khusus, padahal (0, 0) bisa menjadi titik sah pada kurva dengan b = 0.</p>
</details>
<details>
<summary><h3>D. Karakteristik medan</h3></summary>
<p><strong>Catatan:</strong> B36-01D — Karakteristik medan: Pengaruh karakteristik medan char(𝔽) terhadap bentuk persamaan kurva elips yang sah dan mengapa p &gt; 3 dipilih untuk Weierstrass pendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan medan prima karakteristik p &gt; 3 dari karakteristik 2 dan 3 dalam penyederhanaan bentuk Weierstrass umum.</p>
<h4>Poin bahasan</h4>
  <p>Persamaan Weierstrass umum y² + a₁xy + a₃y = x³ + a₂x² + a₄x + a₆; eliminasi suku xy dan a₃y melalui substitusi y ↦ y − (a₁x + a₃)/2 (butuh 2 ≠ 0); eliminasi suku x² melalui x ↦ x − b₂/12 (butuh 3 ≠ 0).</p>
<h4>Definisi &amp; notasi</h4>
  <p>char(𝔽) adalah bilangan bulat positif terkecil m sehingga m·1_𝔽 = 0_𝔽; pada 𝔽_p, char(𝔽_p) = p. Substitusi linier memerlukan invers dari 2 dan 3 di medan dasar.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bila char(𝔽) ≠ 2, selesaikan kuadrat pada y dengan y' = y + (a₁x + a₃)/2 untuk menghilangkan a₁ dan a₃. 2) Bila char(𝔽) ≠ 3, geser x' = x + a'₂/3 untuk menghilangkan suku kuadratik x². 3) Diperoleh y'² = x'³ + ax' + b.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada 𝔽₁₇, char(𝔽₁₇) = 17 &gt; 3, sehingga 2⁻¹ ≡ 9 (mod 17) dan 3⁻¹ ≡ 6 (mod 17) keduanya terdefinisi. Sebaliknya, pada 𝔽₂ pembagian oleh 2 tidak ada dan pada 𝔽₃ pembagian oleh 3 tidak ada. Latihan: ubah persamaan y² + 2xy = x³ + 3x² + 1 atas 𝔽₁₇ ke bentuk Weierstrass pendek. Kunci: substitusi y = y₁ − x memberi y₁² = x³ + 4x² + 1; lalu geser x = x₁ − 4·3⁻¹ ≡ x₁ − 7 (mod 17) untuk menghilangkan suku x².</p>
<h4>Batas Cakupan</h4>
  <p>Kurva biner 𝔽_{2^m} (yang menggunakan y² + xy = x³ + ax² + b) berada di luar cakupan buku ini, sejalan dengan penghentian kurva biner pada standar NIST FIPS 186-5.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01A; Lanjutan: B36-02C (peran karakteristik dalam diskriminan). Sumber: Hankerson et al. (2004), Bagian 3.1; NIST FIPS 186-5 (2023).</p>
</details>
<details>
<summary><h3>E. Batas bentuk Weierstrass pendek</h3></summary>
<p><strong>Catatan:</strong> B36-01E — Batas bentuk Weierstrass pendek: Batasan model Weierstrass pendek terhadap kesempurnaan rumus penjumlahan dan hubungannya dengan model Montgomery serta twisted Edwards.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi kasus-kasus khusus yang membatasi rumus afin Weierstrass pendek dan memetakannya ke model kurva alternatif modern.</p>
<h4>Poin bahasan</h4>
  <p>Ketidaklengkapan rumus afin Weierstrass pendek (butuh percabangan P = Q, P = −Q, P = O); kondisi keberadaan titik berorde 2/4 pada kurva Montgomery By² = x³ + Ax² + x dan twisted Edwards ax² + y² = 1 + dx²y².</p>
<h4>Definisi &amp; notasi</h4>
  <p>Model Weierstrass pendek: y² = x³ + ax + b; model Montgomery: Bv² = u³ + Au² + u; model twisted Edwards: ax² + y² = 1 + dx²y².</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah grup kurva memiliki titik berorde 2 atau 4 (kofaktor ≥ 4 pada Curve25519/Ed25519). 2) Bila ya, kurva ekuivalen birasional dengan bentuk Montgomery/Edwards yang memiliki rumus penjumlahan lengkap (complete addition). 3) Pada Weierstrass pendek berorde prima (mis. P-256 atau toy 𝔽₁₇), pertahankan percabangan P = Q dan P = −Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), orde grup adalah 19 (ganjil prima), sehingga tidak ada titik berorde genap dan E tidak dapat diubah ke bentuk Montgomery/Edwards tanpa memperbesar medan atau mengubah kurva. Sebaliknya, Curve25519 (RFC 7748) memakai p = 2²⁵⁵ − 19 dengan orde 8ℓ sehingga mendukung Montgomery ladder. Latihan: jelaskan mengapa E/𝔽₁₇ berorde 19 tidak memiliki titik dengan y = 0. Kunci: titik dengan y = 0 berorde 2, yang mustahil ada dalam grup berorde ganjil 19 menurut teorema Lagrange.</p>
<h4>Batas Cakupan</h4>
  <p>Transformasi birasional eksplisit antar-model hanya diringkas sebagai batas model; aritmetika penuh Montgomery/Edwards menjadi rujukan RFC 7748 dan RFC 8032.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01D; Lanjutan: B36-02A (syarat nonsingularitas kurva Weierstrass pendek). Sumber: Langley, Hamburg, &amp; Turner (2016), RFC 7748.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Nonsingularitas dan diskriminan</h2></summary>
<p><strong>Catatan:</strong> Syarat 4a³ + 27b² ≢ 0 (mod p) pada medan karakteristik p &gt; 3 menjamin kurva Weierstrass pendek bebas dari titik singular (cusp maupun node). Batas bab: kriteria diskriminan ini khusus untuk bentuk Weierstrass pendek pada char(𝔽) &gt; 3. Rujukan: Washington (2008), Bagian 2.1; Hankerson et al. (2004), Bagian 3.1.</p>
<details>
<summary><h3>A. Nilai diskriminan</h3></summary>
<p><strong>Catatan:</strong> B36-02A — Nilai diskriminan: Definisi dan perhitungan aljabar diskriminan kurva kubik Δ = −16(4a³ + 27b²) serta faktor inti Δ_f = 4a³ + 27b² mod p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung diskriminan kurva Weierstrass pendek atas 𝔽_p dan menghubungkannya dengan akar berulang polinomial kubik f(x) = x³ + ax + b.</p>
<h4>Poin bahasan</h4>
  <p>Hubungan f(x) = x³ + ax + b dengan turunan formal f'(x) = 3x² + a; hasil eliminasi resultant Res(f, f') = 4a³ + 27b²; definisi Δ = −16(4a³ + 27b²).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk E: y² = f(x) = x³ + ax + b atas 𝔽_p (p &gt; 3), diskriminan kurva ialah Δ = −16(4a³ + 27b²) mod p, dan faktor diskriminan ialah Δ_f = (4a³ + 27b²) mod p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung a³ mod p dan b² mod p. 2) Hitung Δ_f ← (4a³ + 27b²) mod p. 3) Bila diperlukan nilai lengkap, Δ ← (−16 · Δ_f) mod p. Karena p &gt; 3 dan p ≠ 2, Δ ≡ 0 (mod p) ⇔ Δ_f ≡ 0 (mod p).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan a = 2, b = 2: 4a³ = 4(8) = 32 ≡ 15 (mod 17), 27b² = 27(4) = 108 ≡ 6 (mod 17), sehingga Δ_f ≡ 15 + 6 = 21 ≡ 4 (mod 17) dan Δ ≡ −16(4) = −64 ≡ 4 (mod 17). Latihan: hitung Δ_f untuk kurva y² ≡ x³ + 3x + 5 (mod 17). Kunci: 4(27) + 27(25) = 108 + 675 = 783 ≡ 1 (mod 17).</p>
<h4>Batas Cakupan</h4>
  <p>Hanya membahas perhitungan Δ untuk Weierstrass pendek atas 𝔽_p (p &gt; 3), bukan diskriminan kurva Weierstrass umum yang melibatkan c₄ dan c₆.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01E; Lanjutan: B36-02B (interpretasi geometris nonsingularitas). Sumber: Washington (2008), Bagian 2.1 &amp; 2.10; Hankerson et al. (2004), Bagian 3.1.</p>
<h4>Kesalahan umum</h4>
  <p>Mengabaikan reduksi modulo p sebelum membandingkan dengan nol, misalnya menganggap 140 ≠ 0 sudah cukup padahal pada p = 7 nilai 140 ≡ 0 (mod 7).</p>
</details>
<details>
<summary><h3>B. Syarat nonsingular</h3></summary>
<p><strong>Catatan:</strong> B36-02B — Syarat nonsingular: Ekuivalensi antara kondisi Δ_f ≢ 0 (mod p), ketiadaan akar rangkap f(x), dan keunikan garis singgung di setiap titik kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan syarat perlu dan cukup agar kurva y² = x³ + ax + b bersifat nonsingular (halus) di semua titik afin maupun O.</p>
<h4>Poin bahasan</h4>
  <p>Kondisi titik singular via turunan parsial ∂F/∂x = 0 dan ∂F/∂y = 0 untuk F(x, y) = y² − x³ − ax − b; implikasi 2y = 0 ⇒ y = 0; pembuktian 3x² + a = 0 dan x³ + ax + b = 0 bersesuaian dengan 4a³ + 27b² = 0.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik P₀ = (x₀, y₀) ∈ E(𝔽̄_p) disebut singular jika F(x₀, y₀) = 0, ∂F/∂x(P₀) = −(3x₀² + a) = 0, dan ∂F/∂y(P₀) = 2y₀ = 0 secara serempak.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Dari 2y₀ ≡ 0 (mod p) dengan p &gt; 2, diperoleh y₀ = 0. 2) Substitusi y₀ = 0 memberi x₀³ + ax₀ + b = 0 dan 3x₀² + a = 0. 3) Eliminasi x₀ menghasilkan 4a³ + 27b² = 0. Jadi kurva nonsingular ⇔ 4a³ + 27b² ≢ 0 (mod p).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (a = 2, b = 2), Δ_f = 4 ≠ 0 menjamin tidak ada (x₀, y₀) yang membuat (3x₀² + 2, 2y₀) = (0, 0). Pada kurva E₂/𝔽₁₇ (a = 1, b = 1), Δ_f = 31 ≡ 14 ≠ 0; pada titik berorde dua (11, 0), ∂F/∂y = 0 tetapi ∂F/∂x = −(3·121 + 1) = −364 ≡ 10 ≠ 0 sehingga tetap nonsingular (garis singgung vertikal). Latihan: periksa nonsingularitas kurva y² ≡ x³ + 5x + 1 (mod 17). Kunci: 4(125) + 27(1) = 527 = 17 × 31 ≡ 0 (mod 17), jadi singular.</p>
<h4>Batas Cakupan</h4>
  <p>Pemeriksaan singularitas mencakup penutup aljabar 𝔽̄_p, tidak cukup hanya mengecek titik di 𝔽_p karena titik singular bisa berkoordinat di 𝔽_p sendiri maupun perluasan.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-02A; Lanjutan: B36-02C (mengapa p = 2 dan p = 3 melanggar kriteria ini). Sumber: Washington (2008), Bagian 2.1.</p>
</details>
<details>
<summary><h3>C. Peran karakteristik medan</h3></summary>
<p><strong>Catatan:</strong> B36-02C — Peran karakteristik medan: Analisis kegagalan rumus 4a³ + 27b² ≠ 0 pada medan berkarakteristik 2 dan 3 akibat hilangnya suku 4a³ atau 27b².</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar mengapa kriteria Δ_f = 4a³ + 27b² runtuh ketika p = 2 atau p = 3.</p>
<h4>Poin bahasan</h4>
  <p>Di 𝔽₂: 4 ≡ 0 dan 27 ≡ 1, membuat 4a³ + 27b² ≡ b² dan ∂F/∂y = 2y ≡ 0 identik; di 𝔽₃: 27 ≡ 0 dan 4 ≡ 1, membuat 4a³ + 27b² ≡ a³; implikasi singularitas permanen pada y² = x³ + ax + b di char 2.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pada char(𝔽) = 2, y² = x³ + ax + b selalu memiliki ∂F/∂y = 2y = 0 untuk setiap titik; pada char(𝔽) = 3, Δ_f tereduksi menjadi a³.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji char(𝔽) = 2: sistem F = 0, ∂F/∂x = 3x² + a = x² + a = 0, ∂F/∂y = 0 selalu punya solusi x₀ = √a ∈ 𝔽̄₂, sehingga y² = x³ + ax + b selalu singular. 2) Uji char(𝔽) = 3: 27b² ≡ 0 membuat Δ_f bergantung hanya pada a³.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Atas 𝔽₂, kurva y² = x³ + x + 1 mempunyai Δ_f = 4(1) + 27(1) ≡ 1 (mod 2) ≠ 0 secara naif, namun pada (x₀, y₀) = (1, 1) berlaku F(1,1) = 1 − (1+1+1) = 0, ∂F/∂x = 3(1)+1 = 0 (mod 2), dan ∂F/∂y = 2(1) = 0 (mod 2), terbukti singular! Latihan: buktikan bahwa kurva y² = x³ + x + 1 atas 𝔽₃ bersifat nonsingular (tidak memiliki titik singular), lalu tentukan titik singular pada y² = x³ + 1 atas 𝔽₃. Kunci: (1) Untuk y² = x³ + x + 1 atas 𝔽₃ dengan F(x, y) = y² − x³ − x − 1, turunan parsial ∂F/∂x = −(3x² + 1) ≡ −1 ≡ 2 ≠ 0 (mod 3) untuk semua x ∈ 𝔽₃, sehingga tidak ada titik yang memenuhi ∂F/∂x ≡ 0 (mod 3) dan kurva terbukti nonsingular; (2) Untuk y² = x³ + 1 atas 𝔽₃ (a = 0), ∂F/∂x = −3x² ≡ 0 (mod 3) selalu nol dan ∂F/∂y = 2y ≡ 0 (mod 3) menuntut y = 0, sehingga x³ + 1 ≡ 0 (mod 3) memberi titik singular (2, 0).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus diskriminan lengkap Δ untuk kurva biner y² + xy = x³ + ax² + b (yaitu Δ = b).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01D dan B36-02B; Lanjutan: B36-02D (klasifikasi contoh singular). Sumber: Hankerson et al. (2004), Bagian 3.1.</p>
<h4>Kesalahan umum</h4>
  <p>Menggunakan rumus 4a³ + 27b² mod p pada p = 2 atau p = 3 lalu menyimpulkan kurva aman hanya karena hasilnya bukan nol.</p>
</details>
<details>
<summary><h3>D. Contoh singular yang dilarang</h3></summary>
<p><strong>Catatan:</strong> B36-02D — Contoh singular yang dilarang: Klasifikasi dua jenis kurva kubik singular (cusp dan node), mengapa hukum grup gagal padanya, dan kerentanannya terhadap ECDLP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengenali kurva singular bertipe node dan cusp ketika 4a³ + 27b² ≡ 0 (mod p) serta menjelaskan alasan pelarangannya dalam kriptografi.</p>
<h4>Poin bahasan</h4>
  <p>Klasifikasi cusp (tiga akar kembar, x₀³ + ax₀ + b = 0 dan 3x₀² + a = 0 dengan a = b = 0) vs node (dua akar kembar, Δ_f = 0 tetapi a ≠ 0); kegagalan garis singgung tunggal di titik singular; pemetaan isomorfik ke grup aditif 𝔽_p atau multiplikatif 𝔽_p*.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Cusp: kurva dengan dua cabang bertemu di satu arah singgung (mis. y² = x³). Node: kurva yang memotong dirinya sendiri dengan dua arah singgung berbeda (mis. y² = x³ − 3x + 2 = (x−1)²(x+2)).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek Δ_f ≡ 0 (mod p). 2) Jika a ≡ 0 dan b ≡ 0 (mod p), kurva memiliki cusp di (0, 0) dan E_ns(𝔽_p) ≅ (𝔽_p, +). 3) Jika Δ_f ≡ 0 dengan a ≢ 0, kurva memiliki node di x₀ = −3b/(2a) mod p dan E_ns(𝔽_p) ≅ 𝔽_p* atau subgrup kuadratik.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Atas 𝔽₁₇, kurva y² ≡ x³ − 3x + 2 ≡ x³ + 14x + 2 (mod 17) memiliki 4(−3)³ + 27(2)² = −108 + 108 = 0, dengan titik singular node pada x₀ = −3(2)/(2·(−3)) = 1, y₀ = 0; di titik (1, 0), hukum penjumlahan gagal. Pemetaan φ(x, y) mereduksi masalah logaritma diskrit pada kurva singular ke aritmetika 𝔽₁₇ atau 𝔽₁₇* dalam waktu polinomial. Latihan: tentukan titik singular dari y² ≡ x³ − 12x + 16 (mod 17). Kunci: Δ_f = 4(−12)³ + 27(16)² = −6912 + 6912 = 0; x₀ = −3(16)/(2·(−12)) = 2, titik singular (2, 0).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak menurunkan secara penuh isomorfisme eksplisit ke 𝔽_p* atau 𝔽_{p²}* (pembahasan serangan reduksi kurva singular lebih dalam merupakan topik kriptanalisis lanjut).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-02B; Lanjutan: B36-02E (batas penerapan rumus diskriminan). Sumber: Washington (2008), Bagian 2.10.</p>
</details>
<details>
<summary><h3>E. Batas rumus diskriminan</h3></summary>
<p><strong>Catatan:</strong> B36-02E — Batas rumus diskriminan: Menegaskan bahwa syarat Δ_f ≢ 0 (mod p) hanya menjamin keabsahan hukum grup secara geometris, bukan kecukupan parameter kriptografi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan syarat nonsingularitas sebagai syarat minimum struktur grup dari syarat-syarat keamanan kriptografis tambahan.</p>
<h4>Poin bahasan</h4>
  <p>Nonsingularitas ≠ orde prima besar; kurva supersingular (t ≡ 0 mod p) atau kurva anomalus (#E(𝔽_p) = p) tetap nonsingular tetapi lemah terhadap serangan MOV atau Smart; kebutuhan parameter domain tervalidasi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kurva nonsingular hanya memastikan (E(𝔽_p), +) adalah grup abelian; keamanan membutuhkan orde subgrup prima besar n, kofaktor kecil h, dan ketiadaan struktur rentan (anomalus/supersingular).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi Δ_f ≢ 0 (mod p) sebagai gerbang 1. 2) Cek orde grup #E(𝔽_p) ≠ p (hindari kurva anomalus). 3) Cek derajat benaman (embedding degree) cukup besar untuk mencegah reduksi pairing MOV/Frey-Rück.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kurva E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17) lolos uji Δ_f = 4 ≠ 0 dan memiliki #E(𝔽₁₇) = 19 ≠ 17, sehingga valid sebagai contoh grup elips pedagogis, tetapi tetap tidak layak produksi karena orde 19 terlalu kecil. Latihan: sebutkan mengapa kurva nonsingular y² ≡ x³ + 3x + 2 (mod 5) (Δ_f ≡ 1 mod 5 ≠ 0) yang memiliki #E(𝔽₅) = 5 tidak aman meski Δ_f ≠ 0. Kunci: kurva tersebut anomalus (#E(𝔽_p) = p), sehingga ECDLP dapat diselesaikan dalam waktu linier melalui pengangkatan p-adik.</p>
<h4>Batas Cakupan</h4>
  <p>Membatasi cakupan pada identifikasi batas uji diskriminan; algoritma penghitungan titik Schoof/SEA dan serangan p-adik tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-02D; Lanjutan: B36-03A (struktur identitas dan invers pada grup nonsingular). Sumber: Hankerson et al. (2004), Bagian 4.1–4.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Identitas dan invers titik</h2></summary>
<p><strong>Catatan:</strong> Titik tak hingga O berperan sebagai elemen identitas aditif (P + O = O + P = P), sedangkan invers aditif dari titik afin P = (x, y) pada Weierstrass pendek adalah −P = (x, −y mod p). Batas bab: berlaku pada bentuk Weierstrass pendek dengan p &gt; 3; pada bentuk umum y² + a₁xy + a₃y = ..., rumus invers menyertakan −a₁x − a₃. Rujukan: Washington (2008), Bagian 2.2; Hankerson et al. (2004), Bagian 3.1.</p>
<details>
<summary><h3>A. Peran O</h3></summary>
<p><strong>Catatan:</strong> B36-03A — Peran O: Sifat aksiomatik titik tak hingga O sebagai elemen netral penjumlahan titik (O + P = P + O = P dan O + O = O).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menerapkan aturan identitas penjumlahan untuk O dalam aritmetika titik afin maupun kasus batas penjumlahan.</p>
<h4>Poin bahasan</h4>
  <p>Definisi elemen netral O pada hukum chord-tangent; konsistensi O + P = P + O = P untuk setiap P ∈ E(𝔽_p); kasus O + O = O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Elemen identitas aditif O memenuhi ∀P ∈ E(𝔽_p): P ⊕ O = O ⊕ P = P, termasuk O ⊕ O = O.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Sebelum menghitung gradien λ, periksa apakah P = O; jika ya, kembalikan Q. 2) Periksa apakah Q = O; jika ya, kembalikan P. 3) Jangan pernah memasukkan O ke dalam rumus gradien afin.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1), operasi O + G langsung mengembalikan G = (5, 1) dan G + O mengembalikan (5, 1) tanpa perhitungan gradien, menghasilkan 2 entri penjumlahan identitas yang identik dengan G. Latihan: sederhanakan ekspresi (O + 2G) + (O + (−2G)) pada E/𝔽₁₇ dengan 2G = (6, 3). Kunci: (6, 3) + (6, 14) = O.</p>
<h4>Batas Cakupan</h4>
  <p>Hanya membahas aturan aljabar O sebagai identitas pada E(𝔽_p), bukan konstruksi garis memotong kurva pada bidang projektif.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01C dan B36-02E; Lanjutan: B36-03B (negasi koordinat y untuk invers titik). Sumber: Washington (2008), Bagian 2.2; Hankerson et al. (2004), Bagian 3.1.</p>
</details>
<details>
<summary><h3>B. Negasi koordinat y</h3></summary>
<p><strong>Catatan:</strong> B36-03B — Negasi koordinat y: Konstruksi invers aditif titik afin P = (x, y) sebagai pencerminan terhadap sumbu x, yakni −P = (x, (−y) mod p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung invers aditif −P dari sebarang titik afin P = (x, y) pada kurva Weierstrass pendek atas 𝔽_p.</p>
<h4>Poin bahasan</h4>
  <p>Simetri sumbu x pada persamaan y² = x³ + ax + b; negasi modular (−y) mod p = (p − y) mod p; verifikasi bahwa −P selalu tetap berada pada kurva.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk P = (x, y) ∈ E(𝔽_p) \ {O}, inversnya adalah −P = (x, (p − y) mod p) bila y ≠ 0, dan −P = (x, 0) bila y = 0.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pertahankan koordinat x tidak berubah. 2) Hitung y' ← (p − y) mod p. 3) Kembalikan −P = (x, y'). Karena (p − y)² ≡ y² (mod p), −P otomatis memenuhi persamaan kurva.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, invers dari G = (5, 1) adalah −G = (5, (17 − 1) mod 17) = (5, 16), yang tepat sama dengan 18G pada tabel kelipatan G. Invers dari 2G = (6, 3) adalah −2G = (6, 14) = 17G. Latihan: tentukan invers dari 7G = (0, 6) dan 13G = (16, 4) pada E/𝔽₁₇. Kunci: −7G = (0, 11) = 12G dan −13G = (16, 13) = 6G.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus −(x, y) = (x, −y) tidak berlaku untuk kurva Weierstrass umum berkarakteristik 2 (di mana −(x, y) = (x, y + x)).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03A; Lanjutan: B36-03C (verifikasi P + (−P) = O). Sumber: Hankerson et al. (2004), Bagian 3.1.</p>
<h4>Kesalahan umum</h4>
  <p>Menuliskan invers di 𝔽_p sebagai (x, −y) dengan bilangan negatif mentah (misalnya (5, −1)) tanpa reduksi ke (5, 16), atau ikut menegasi koordinat x.</p>
</details>
<details>
<summary><h3>C. Pasangan titik invers</h3></summary>
<p><strong>Catatan:</strong> B36-03C — Pasangan titik invers: Interpretasi geometris garis vertikal x = x₁ yang memotong kurva di P, −P, dan titik tak hingga O sehingga P + (−P) = O.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan makna geometris dan aturan percabangan aljabar saat menjumlahkan dua titik berkoordinat x sama dengan y saling berlawanan.</p>
<h4>Poin bahasan</h4>
  <p>Perpotongan garis vertikal x = x₁ dengan E(𝔽_p) pada {P, −P, O}; syarat x₁ = x₂ dan y₁ + y₂ ≡ 0 (mod p); kesetaraan urutan P + (−P) = (−P) + P = O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dua titik afin P = (x₁, y₁) dan Q = (x₂, y₂) merupakan pasangan invers jika x₁ = x₂ dan y₁ + y₂ ≡ 0 (mod p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x₁ = x₂ dan (y₁ + y₂) mod p = 0, jangan hitung gradien (karena x₂ − x₁ = 0). 2) Langsung tetapkan P + Q = O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, pasangan P = 3G = (10, 6) dan Q = 16G = (10, 11) memiliki x₁ = x₂ = 10 dan y₁ + y₂ = 6 + 11 = 17 ≡ 0 (mod 17), sehingga 3G + 16G = 19G = O. Latihan: pasangan titik mana yang merupakan invers dari 8G = (13, 7) pada E/𝔽₁₇, dan berapa jumlahnya dengan 8G? Kunci: (13, 10) = 11G; 8G + 11G = 19G = O.</p>
<h4>Batas Cakupan</h4>
  <p>Hanya meninjau pasangan titik dengan x₁ = x₂ dan y₁ ≡ −y₂ (mod p); kasus x₁ = x₂ dan y₁ = y₂ ≠ 0 masuk ke doubling titik (Bab 5).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03B; Lanjutan: B36-03D (kasus khusus P = −P ketika y = 0). Sumber: Washington (2008), Bagian 2.2; Hankerson et al. (2004), Bagian 3.1.</p>
</details>
<details>
<summary><h3>D. Titik berorde dua dengan y=0</h3></summary>
<p><strong>Catatan:</strong> B36-03D — Titik berorde dua dengan y=0: Analisis titik dengan koordinat y = 0 yang menjadi invers dirinya sendiri (−P = P) dan berorde 2 dalam grup kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi titik berorde 2 pada kurva elips melalui akar polinomial kubik x³ + ax + b ≡ 0 (mod p) dan memahami dampaknya pada kofaktor.</p>
<h4>Poin bahasan</h4>
  <p>Kondisi y = 0 ⇔ y ≡ −y (mod p) ⇒ P = −P ⇔ 2P = O; hubungan jumlah titik berorde 2 dengan faktorisasi x³ + ax + b di 𝔽_p; implikasi paritas |E(𝔽_p)| genap.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik P = (x₀, 0) ∈ E(𝔽_p) adalah titik 2-torsi (berorde 2) karena x₀³ + ax₀ + b ≡ 0 (mod p) dan −P = (x₀, 0) = P, sehingga P + P = O.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan y = 0 dan cari akar x₀ ∈ 𝔽_p dari x³ + ax + b ≡ 0 (mod p). 2) Setiap akar nyata di 𝔽_p menghasilkan satu titik berorde 2. 3) Dalam penjumlahan, jika P = Q = (x₀, 0), langsung kembalikan O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), pencarian x ∈ 𝔽₁₇ menunjukkan x³ + 2x + 2 ≢ 0 (mod 17) untuk semua x, selaras dengan |E(𝔽₁₇)| = 19 yang ganjil. Sebaliknya, pada E₂/𝔽₁₇: y² ≡ x³ + x + 1 (mod 17), x = 11 memberi 11³ + 11 + 1 = 1343 ≡ 0 (mod 17), sehingga P = (11, 0) berorde 2 (2P = O) dan |E₂(𝔽₁₇)| = 18 genap. Latihan: uji apakah x = 0 atau x = 1 menghasilkan titik berorde 2 pada E₃/𝔽₁₇: y² ≡ x³ − x (mod 17). Kunci: x = 0, x = 1, dan x = 16 semuanya memberi y = 0, menghasilkan tiga titik berorde 2.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas titik berorde 2ⁿ yang lebih tinggi atau struktur subgrup 2-torsi E[2] ≅ ℤ₂ × ℤ₂ atas perluasan medan.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03C; Lanjutan: B36-05C (doubling titik dengan y = 0) dan B36-08D (kofaktor grup). Sumber: Washington (2008), Bab 3.</p>
</details>
<details>
<summary><h3>E. Identitas bukan koordinat afin</h3></summary>
<p><strong>Catatan:</strong> B36-03E — Identitas bukan koordinat afin: Konsekuensi implementasi fakta bahwa O tidak memiliki pasangan (x, y) afin dan kebutuhan tipe data/sentinel terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merancang representasi titik yang aman agar identitas O tidak pernah tertukar dengan titik afin mana pun saat serialisasi maupun aritmetika.</p>
<h4>Poin bahasan</h4>
  <p>Alasan O ∉ 𝔽_p × 𝔽_p; risiko bentrok jika memakai sentinel (0, 0) atau (−1, −1); opsi representasi: flag boolean `is_infinity`, objek `None`/`Point.INFINITY`, atau koordinat projektif (0 : 1 : 0).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Representasi aman titik kurva adalah tipe jumlah (sum type) E(𝔽_p) = {O} ⊔ {(x, y) ∈ 𝔽_p² : y² ≡ x³ + ax + b (mod p)}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan cabang O sebelum mengakses field x atau y. 2) Pada format ekspor SEC 1, kodekan O sebagai satu oktet tunggal 0x00, berbeda dari 0x04||x||y (uncompressed) atau 0x02/0x03||x (compressed). 3) Tolak titik afin palsu saat deserialisasi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, O muncul sebagai hasil 19G, tetapi O tidak mempunyai koordinat x ataupun y di {0,...,16}. Jika sebuah fungsi mereduksi O menjadi (0, 0), maka pemeriksaan validasi persamaan pada E/𝔽₁₇ akan gagal (residu 15 ≠ 0), dan pada kurva y² ≡ x³ + 2x (mod 17) justru keliru memperlakukan titik sah (0, 0) berorde 2 sebagai identitas! Latihan: berapa panjang byte representasi O menurut standar SEC 1 dibandingkan titik afin terkompresi pada kurva 256-bit? Kunci: O dikodekan sebagai 1 byte (0x00), sedangkan titik afin terkompresi butuh 33 byte (1 byte prefix + 32 byte x).</p>
<h4>Batas Cakupan</h4>
  <p>Detail penuh pengodean ASN.1/SEC 1 dibatasi pada perbedaan representasi O vs titik afin; parsing byte lengkap dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03D; Lanjutan: B36-04A (penjumlahan dua titik afin berbeda) dan B36-17B (pemeriksaan titik identitas). Sumber: Hankerson et al. (2004), Bagian 3.1 &amp; 4.3.3; SECG SEC 1 v2.0 (2009), Bagian 2.3.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penjumlahan dua titik berbeda</h2></summary>
<p><strong>Catatan:</strong> Untuk dua titik afin berbeda P = (x₁, y₁) dan Q = (x₂, y₂) dengan x₁ ≠ x₂ pada E/𝔽_p, garis tali busur (chord) menentukan gradien λ = (y₂ − y₁)(x₂ − x₁)⁻¹ mod p dan titik jumlah R = P + Q = (x₃, y₃). Batas bab: penyebut x₂ − x₁ harus tak nol di 𝔽_p; kasus x₁ = x₂ ditangani terpisah oleh invers (Bab 3) atau doubling (Bab 5). Rujukan: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
<details>
<summary><h3>A. Gradien tali busur</h3></summary>
<p><strong>Catatan:</strong> B36-04A — Gradien tali busur: Perhitungan gradien tali busur λ = (y₂ − y₁)(x₂ − x₁)⁻¹ mod p pada medan hingga 𝔽_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung gradien tali busur λ antara dua titik afin P = (x₁, y₁) dan Q = (x₂, y₂) dengan x₁ ≠ x₂ dalam aritmetika modulo p.</p>
<h4>Poin bahasan</h4>
  <p>Selisih ordinat dy = (y₂ − y₁) mod p dan selisih absis dx = (x₂ − x₁) mod p; perhitungan invers modular dx⁻¹ mod p; simetri gradien terhadap penukaran P dan Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>λ = (y₂ − y₁) · (x₂ − x₁)⁻¹ mod p untuk x₁ ≢ x₂ (mod p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung dy ← (y₂ − y₁) mod p. 2) Hitung dx ← (x₂ − x₁) mod p (pastikan dx ≠ 0). 3) Hitung inv_dx ← dx⁻¹ mod p via Euklides diperluas. 4) λ ← (dy · inv_dx) mod p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan P = G = (5, 1) dan Q = 2G = (6, 3): dy = 3 − 1 = 2, dx = 6 − 5 = 1, dx⁻¹ = 1, sehingga λ = 2 · 1 ≡ 2 (mod 17). Jika P = 2G = (6, 3) dan Q = 5G = (9, 16): dy = 16 − 3 = 13, dx = 9 − 6 = 3, dan 3⁻¹ ≡ 6 (mod 17), maka λ ≡ 13 · 6 = 78 ≡ 10 (mod 17). Latihan: hitung λ untuk P = (5, 1) dan Q = (10, 6) pada E/𝔽₁₇. Kunci: dy = 5, dx = 5, sehingga λ = 5 · 5⁻¹ ≡ 1 (mod 17).</p>
<h4>Batas Cakupan</h4>
  <p>Rumus ini hanya sah ketika P ≠ O, Q ≠ O, dan x₁ ≠ x₂ mod p; tidak berlaku untuk P = Q atau P = −Q.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03E; Lanjutan: B36-04B (menentukan absis x₃ dari λ). Sumber: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Melakukan pembagian bilangan bulat biasa (y₂ − y₁) // (x₂ − x₁) alih-alih mengalikan dengan invers modular (x₂ − x₁)⁻¹ mod p.</p>
</details>
<details>
<summary><h3>B. Koordinat x jumlah</h3></summary>
<p><strong>Catatan:</strong> B36-04B — Koordinat x jumlah: Penurunan dan penerapan rumus absis hasil penjumlahan x₃ ≡ λ² − x₁ − x₂ (mod p) melalui teorema Vieta pada perpotongan garis-kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menurunkan serta menghitung koordinat x₃ dari titik hasil penjumlahan P + Q pada kurva Weierstrass pendek.</p>
<h4>Poin bahasan</h4>
  <p>Substitusi garis y = λx + ν ke y² = x³ + ax + b menghasilkan x³ − λ²x² + (a − 2λν)x + (b − ν²) = 0; jumlah ketiga akar x₁ + x₂ + x₃ ≡ λ² (mod p); perhitungan x₃.</p>
<h4>Definisi &amp; notasi</h4>
  <p>x₃ = (λ² − x₁ − x₂) mod p, yakni akar ketiga polinomial kubik perpotongan garis tali busur dengan kurva E.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil λ dari B36-04A. 2) Hitung λ² mod p. 3) Kurangkan x₁ dan x₂ lalu reduksi modulo p: x₃ ← (λ² − x₁ − x₂) mod p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan P = (5, 1) dan Q = (6, 3) pada E/𝔽₁₇ dengan λ = 2: x₃ = (2² − 5 − 6) mod 17 = (−7) mod 17 = 10. Untuk pasangan kedua P = (6, 3), Q = (9, 16) dengan λ = 10: x₃ = (10² − 6 − 9) mod 17 = 85 mod 17 = 0. Latihan: hitung x₃ untuk penjumlahan G = (5, 1) dan 3G = (10, 6) dengan λ = 1. Kunci: x₃ = (1² − 5 − 10) mod 17 = (−14) mod 17 = 3.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus x₃ = λ² − x₁ − x₂ khusus untuk bentuk Weierstrass pendek (tidak ada suku a₁xy atau a₂x²).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-04A; Lanjutan: B36-04C (menghitung koordinat y₃). Sumber: Hankerson et al. (2004), Bagian 3.1.2 (penurunan koordinat x₃); Washington (2008), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil negatif λ² − x₁ − x₂ ke rentang [0, p−1], misalnya menulis x₃ = −7 pada 𝔽₁₇ alih-alih 10.</p>
</details>
<details>
<summary><h3>C. Koordinat y jumlah</h3></summary>
<p><strong>Catatan:</strong> B36-04C — Koordinat y jumlah: Perhitungan ordinat hasil penjumlahan y₃ ≡ λ(x₁ − x₃) − y₁ (mod p) beserta makna pencerminan terhadap sumbu x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung koordinat y₃ titik jumlah R = P + Q dan menjelaskan alasan tanda negasi pada titik potong ketiga R' = (x₃, −y₃).</p>
<h4>Poin bahasan</h4>
  <p>Titik potong ketiga R' = (x₃, y') pada garis y' = y₁ + λ(x₃ − x₁); refleksi sumbu x menjadi y₃ = −y' = λ(x₁ − x₃) − y₁; ekuivalensi jika memakai (x₂, y₂).</p>
<h4>Definisi &amp; notasi</h4>
  <p>y₃ = (λ(x₁ − x₃) − y₁) mod p ≡ (λ(x₂ − x₃) − y₂) mod p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung selisih (x₁ − x₃). 2) Kalikan dengan λ lalu kurangkan y₁. 3) Reduksi hasil modulo p ke [0, p−1].</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk P = (5, 1), Q = (6, 3), λ = 2, dan x₃ = 10 pada E/𝔽₁₇: y₃ = (2(5 − 10) − 1) mod 17 = (−11) mod 17 = 6, sehingga P + Q = (10, 6) = 3G. Untuk pasangan P = (6, 3), Q = (9, 16) dengan λ = 10 dan x₃ = 0: y₃ = (10(6 − 0) − 3) mod 17 = 57 mod 17 = 6, sehingga 2G + 5G = (0, 6) = 7G. Latihan: lengkapi ordinat y₃ untuk G + 3G di latihan B36-04B (λ = 1, x₃ = 3). Kunci: y₃ = (1(5 − 3) − 1) mod 17 = 1, hasil (3, 1) = 4G.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak mencakup rumus koordinat projektif (X₃, Y₃, Z₃) yang menunda inversi modular hingga akhir perkalian skalar.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-04B; Lanjutan: B36-04D (verifikasi hasil pada kurva). Sumber: Hankerson et al. (2004), Bagian 3.1.2 (rumus koordinat y₃); Washington (2008), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Memakai urutan λ(x₃ − x₁) + y₁ tanpa pencerminan, yang menghasilkan −(P + Q) alih-alih P + Q.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan hasil di kurva</h3></summary>
<p><strong>Catatan:</strong> B36-04D — Pemeriksaan hasil di kurva: Pengujian ulang titik hasil (x₃, y₃) terhadap persamaan kurva dan pemeriksaan konsistensi komutatif P + Q = Q + P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi kebenaran komputasi titik jumlah (x₃, y₃) melalui substitusi ke persamaan kurva dan uji simetri pertukaran argumen.</p>
<h4>Poin bahasan</h4>
  <p>Uji residu y₃² − (x₃³ + ax₃ + b) ≡ 0 (mod p); verifikasi komutativitas P + Q = Q + P; pemeriksaan silang dengan tabel kelipatan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik R = (x₃, y₃) sah bila R ∈ E(𝔽_p) dan invariant terhadap penukaran (P, Q) ↦ (Q, P).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi (x₃, y₃) ke persamaan kurva y² ≡ x³ + ax + b (mod p). 2) Hitung ulang Q + P dengan menukar peran (x₁, y₁) dan (x₂, y₂). 3) Pastikan kedua hasil identik.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, hasil 3G = (10, 6) memenuhi 6² = 36 ≡ 2 (mod 17) dan 10³ + 2(10) + 2 = 1022 ≡ 2 (mod 17). Bila dihitung sebagai 2G + G dengan P = (6, 3) dan Q = (5, 1), diperoleh λ = (1−3)(5−6)⁻¹ = 2, x₃ = 4−6−5 = 10, y₃ = 2(6−10)−3 = −11 ≡ 6 (mod 17), konsisten (10, 6). Latihan: verifikasi bahwa 7G = (0, 6) dari 2G + 5G memenuhi persamaan kurva dan hitung 5G + 2G. Kunci: 6² ≡ 2 (mod 17) = 0³ + 0 + 2; penukaran urutan tetap memberi (0, 6).</p>
<h4>Batas Cakupan</h4>
  <p>Pemeriksaan di kurva hanya mendeteksi kesalahan aljabar yang melempar titik keluar kurva, bukan kesalahan aritmetika yang kebetulan jatuh pada titik lain di kurva.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-04C; Lanjutan: B36-04E (penanganan kasus penyebut nol). Sumber: Hankerson et al. (2004), Bagian 3.1.2 (verifikasi titik hasil pada kurva); Washington (2008), Teorema 2.3.</p>
</details>
<details>
<summary><h3>E. Kasus penyebut nol</h3></summary>
<p><strong>Catatan:</strong> B36-04E — Kasus penyebut nol: Disambiguasi aljabar ketika x₂ − x₁ ≡ 0 (mod p): memisahkan cabang titik invers (O) dari cabang doubling (2P).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menangani kondisi x₁ = x₂ secara tepat agar algoritma penjumlahan tidak pernah mencoba membagi dengan nol di 𝔽_p.</p>
<h4>Poin bahasan</h4>
  <p>Sumber penyebut nol dx ≡ 0 (mod p) pada rumus chord; pemisahan dua subkasus berdasarkan nilai (y₁ + y₂) mod p vs y₁ = y₂; pengalihan ke identitas O atau rumus garis singgung.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika x₁ ≡ x₂ (mod p), maka y₁² ≡ y₂² (mod p), sehingga hanya dua kemungkinan: y₂ ≡ −y₁ (mod p) [kasus invers] atau y₂ ≡ y₁ (mod p) [kasus doubling].</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek x₁ == x₂. 2) Jika (y₁ + y₂) mod p == 0, kembalikan O. 3) Jika tidak (artinya y₁ == y₂ ≠ 0), panggil prosedur doubling titik P (Bab 5). Jangan pernah memanggil invers modular pada 0.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, penjumlahan P = 4G = (3, 1) dan Q = 15G = (3, 16) memberi dx = 3 − 3 = 0 dan (1 + 16) mod 17 = 0, sehingga langsung menghasilkan O. Sebaliknya, jika P = (3, 1) dan Q = (3, 1), dx = 0 namun (1 + 1) mod 17 = 2 ≠ 0, sehingga harus dialihkan ke doubling 2P = 8G = (13, 7). Latihan: klasifikasikan kasus penyebut nol untuk (11, 0) + (11, 0) pada E₂/𝔽₁₇: y² ≡ x³ + x + 1 (mod 17). Kunci: x₁ = x₂ = 11 dan (0 + 0) mod 17 = 0, sehingga hasilnya langsung O.</p>
<h4>Batas Cakupan</h4>
  <p>Membatasi percabangan pada aritmetika afin; pada implementasi tahan side-channel di produksi digunakan rumus lengkap atau proyeksi konstan waktu.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-04D; Lanjutan: B36-05A (rumus gradien garis singgung untuk doubling titik). Sumber: Washington (2008), Bagian 2.2 (verifikasi aljabar titik hasil); Hankerson et al. (2004), Bagian 3.1.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Doubling titik</h2></summary>
<p><strong>Catatan:</strong> Untuk menggandakan titik afin P = (x₁, y₁) dengan y₁ ≢ 0 (mod p), garis singgung pada kurva memberikan gradien λ = (3x₁² + a)(2y₁)⁻¹ mod p dan koordinat 2P = (x₃, y₃). Batas bab: jika 2y₁ ≡ 0 (mod p), garis singgung vertikal menghasilkan 2P = O tanpa pembagian. Rujukan: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
<details>
<summary><h3>A. Gradien garis singgung</h3></summary>
<p><strong>Catatan:</strong> B36-05A — Gradien garis singgung: Derivasi implisit gradien garis singgung λ = (3x₁² + a)(2y₁)⁻¹ mod p di titik P = (x₁, y₁).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menurunkan dan menghitung gradien garis singgung λ untuk penggandaan titik P pada kurva Weierstrass pendek atas 𝔽_p.</p>
<h4>Poin bahasan</h4>
  <p>Diferensiasi implisit 2y dy = (3x² + a) dx; syarat penyebut 2y₁ ≢ 0 (mod p); perhitungan invers modular (2y₁)⁻¹ mod p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>λ_tan = (3x₁² + a) · (2y₁)⁻¹ mod p untuk P = (x₁, y₁) dengan y₁ ≢ 0 (mod p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan y₁ ≠ 0. 2) Hitung pembilang num ← (3x₁² + a) mod p. 3) Hitung penyebut den ← (2y₁) mod p. 4) λ ← (num · den⁻¹) mod p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk P = G = (5, 1) pada E/𝔽₁₇ (a = 2): pembilang = 3(25) + 2 = 77 ≡ 9 (mod 17), penyebut = 2(1) = 2, dan 2⁻¹ ≡ 9 (mod 17), sehingga λ = 9 · 9 = 81 ≡ 13 (mod 17). Latihan: hitung gradien garis singgung untuk P = 2G = (6, 3) pada kurva yang sama. Kunci: pembilang = 3(36)+2 = 110 ≡ 8 (mod 17), penyebut = 6, 6⁻¹ ≡ 3 (mod 17), sehingga λ ≡ 8 · 3 = 24 ≡ 7 (mod 17).</p>
<h4>Batas Cakupan</h4>
  <p>Rumus 3x₁² + a berasal dari kurva y² = x³ + ax + b; pada kurva dengan koefisien a₁, a₂, a₃ (atau Montgomery), turunan implisitnya berbeda.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-04E; Lanjutan: B36-05B (koordinat 2P dari gradien singgung). Sumber: Hankerson et al. (2004), Bagian 3.1.2 (kasus P = −Q dan P = Q); Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>B. Koordinat 2P</h3></summary>
<p><strong>Catatan:</strong> B36-05B — Koordinat 2P: Penerapan rumus koordinat 2P = (λ² − 2x₁, λ(x₁ − x₃) − y₁) mod p sebagai batas P = Q dari rumus jumlah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung koordinat (x₃, y₃) dari 2P pada kurva Weierstrass pendek dengan x₂ = x₁ dan y₂ = y₁.</p>
<h4>Poin bahasan</h4>
  <p>Substitusi x₂ = x₁ ke rumus Vieta memberi x₃ ≡ λ² − 2x₁ (mod p); perhitungan y₃ ≡ λ(x₁ − x₃) − y₁ (mod p); makna geometris titik potong singgung ketiga yang dicerminkan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk 2P = (x₃, y₃): x₃ = (λ² − 2x₁) mod p dan y₃ = (λ(x₁ − x₃) − y₁) mod p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan λ dari B36-05A. 2) Hitung x₃ ← (λ² − 2x₁) mod p. 3) Hitung y₃ ← (λ(x₁ − x₃) − y₁) mod p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan P = G = (5, 1) dengan λ = 13 pada E/𝔽₁₇: x₃ = (13² − 2(5)) mod 17 = 159 mod 17 = 6; y₃ = (13(5 − 6) − 1) mod 17 = (−14) mod 17 = 3, sehingga 2G = (6, 3). Latihan: lengkapi koordinat 2·(2G) = 4G dari λ = 7 yang dihitung pada latihan B36-05A. Kunci: x₃ = (49 − 12) mod 17 = 3; y₃ = (7(6 − 3) − 3) mod 17 = 18 mod 17 = 1, hasil 4G = (3, 1).</p>
<h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk penggandaan afin dengan y₁ ≠ 0; kasus y₁ = 0 ditangani di subbab berikutnya.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-05A; Lanjutan: B36-05C (doubling y = 0 langsung ke O). Sumber: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Mengurangkan x₁ hanya sekali (λ² − x₁) alih-alih 2x₁ ketika menggandakan titik.</p>
</details>
<details>
<summary><h3>C. Doubling y=0 langsung ke O</h3></summary>
<p><strong>Catatan:</strong> B36-05C — Doubling y=0 langsung ke O: Penanganan kasus garis singgung vertikal pada titik 2-torsi (x₁, 0) sehingga 2P = O tanpa inversi nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan secara geometris dan algoritmis mengapa penggandaan titik dengan y₁ = 0 langsung menghasilkan titik tak hingga O.</p>
<h4>Poin bahasan</h4>
  <p>Garis singgung vertikal x = x₁ memotong kurva dengan multiplisitas 2 di (x₁, 0) dan titik ketiga di O; kondisi 2y₁ ≡ 0 (mod p) pada p &gt; 2 setara y₁ = 0; percabangan wajib sebelum inversi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika P = (x₁, 0) ∈ E(𝔽_p), maka 2P = O karena garis singgung vertikal x = x₁ berpotongan di tak hingga O.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Sebelum menghitung 2y₁, uji apakah y₁ == 0. 2) Jika y₁ == 0, hentikan perhitungan gradien dan langsung kembalikan O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E₂/𝔽₁₇: y² ≡ x³ + x + 1 (mod 17), titik P = (11, 0) memiliki y₁ = 0, sehingga 2P = O. Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), karena |E(𝔽₁₇)| = 19 ganjil, cabang y₁ = 0 tidak pernah terpanggil oleh titik mana pun. Latihan: uji apa yang terjadi saat menggandakan titik (0, 0) pada y² ≡ x³ + 2x (mod 17). Kunci: karena y₁ = 0, fungsi doubling langsung mengembalikan O tanpa menghitung (2·0)⁻¹.</p>
<h4>Batas Cakupan</h4>
  <p>Pada kurva berkarakteristik 2 (tidak dibahas di sini), kondisi singgung vertikal bergantung pada x₁, bukan sekadar y₁ = 0.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-03D dan B36-05B; Lanjutan: B36-05D (substitusi modular langkah demi langkah). Sumber: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>D. Substitusi modular</h3></summary>
<p><strong>Catatan:</strong> B36-05D — Substitusi modular: Pelacakan aritmetika modular antara (intermediate modular steps) dalam satu operasi doubling beruntun untuk menghindari overflow atau kesalahan tanda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Melaksanakan substitusi modular yang tertib pada langkah-langkah doubling berantai seperti komputasi 2G → 4G → 8G.</p>
<h4>Poin bahasan</h4>
  <p>Reduksi modulo p di setiap operasi dasar; verifikasi inversi dengan perkalian balik (d · d⁻¹ ≡ 1 mod p); penelusuran jejak 2G → 4G → 8G pada E/𝔽₁₇.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Rantai doubling: P₀ = G, P₁ = 2P₀ = 2G, P₂ = 2P₁ = 4G, P₃ = 2P₂ = 8G, dengan setiap nilai antara direduksi ke 𝔽_p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Reduksi x₁² mod p sebelum dikalikan 3. 2) Pastikan (2y₁)·((2y₁)⁻¹) ≡ 1 (mod p). 3) Hitung x₃, y₃ dengan reduksi akhir modulo p. 4) Ulangi untuk iterasi berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dari 4G = (3, 1): 3x₁² + a = 3(9) + 2 = 29 ≡ 12 (mod 17); 2y₁ = 2, 2⁻¹ ≡ 9 (mod 17); λ ≡ 12·9 = 108 ≡ 6 (mod 17); x₃ ≡ 36 − 6 = 30 ≡ 13 (mod 17); y₃ ≡ 6(3 − 13) − 1 = −61 ≡ 7 (mod 17), menghasilkan 8G = (13, 7). Latihan: hitung 16G = 2·(8G) dengan substitusi modular yang sama. Kunci: λ = (3·169+2)·(14)⁻¹ ≡ 16·11 = 176 ≡ 6 (mod 17); x₃ ≡ 36 − 26 = 10; y₃ ≡ 6(13−10) − 7 = 11, jadi 16G = (10, 11).</p>
<h4>Batas Cakupan</h4>
  <p>Hanya menelusuri aritmetika afin; pada aplikasi berkinerja tinggi di CPU 64-bit, inversi modular ditunda memakai koordinat projektif Jacobian.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-05C; Lanjutan: B36-05E (pemeriksaan kebenaran hasil doubling). Sumber: Hankerson et al. (2004), Bagian 3.1; Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan doubling</h3></summary>
<p><strong>Catatan:</strong> B36-05E — Pemeriksaan doubling: Metode verifikasi independen terhadap hasil 2P menggunakan uji keanggotaan kurva dan identitas selisih 2P − P = P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memvalidasi titik hasil doubling 2P terhadap persamaan kurva serta memverifikasi identitas penjumlahan balik 2P + (−P) = P.</p>
<h4>Poin bahasan</h4>
  <p>Uji residu persamaan kurva pada 2P; uji kesesuaian 2P + (−P) = P (memakai rumus chord karena 2P ≠ ±P kecuali kasus khusus); deteksi kesalahan tanda atau invers.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik R = 2P tervalidasi apabila R ∈ E(𝔽_p) dan R ⊕ (−P) = P.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek y₃² ≡ x₃³ + ax₃ + b (mod p). 2) Bentuk −P = (x₁, (−y₁) mod p). 3) Jika x₃ ≠ x₁, hitung R + (−P) dengan rumus chord dan pastikan hasilnya tepat P.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, hasil 8G = (13, 7) memenuhi 7² = 49 ≡ 15 (mod 17) dan 13³ + 2(13) + 2 = 2225 ≡ 15 (mod 17). Selanjutnya, 8G + (−4G) = (13, 7) + (3, 16) memberi λ = (16−7)(3−13)⁻¹ ≡ 9·7⁻¹ ≡ 9·5 = 45 ≡ 11 (mod 17), x = 11² − 13 − 3 = 105 ≡ 3 (mod 17), dan y = 11(13−3) − 7 = 103 ≡ 1 (mod 17), tepat 4G = (3, 1). Latihan: lakukan uji silang yang sama untuk memverifikasi 16G = (10, 11) dari 8G = (13, 7). Kunci: (10, 11) + (13, 10) memberi λ = 11, x = 121 − 23 = 13, y = 11(10−13)−11 = −44 ≡ 7, cocok 8G.</p>
<h4>Batas Cakupan</h4>
  <p>Uji verifikasi ini ditujukan untuk pemeriksaan unit testing dan latihan tangan, bukan untuk dijalankan di dalam loop produksi.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-05D; Lanjutan: B36-06A (aksioma grup pada hukum chord-tangent). Sumber: Hankerson et al. (2004), Bagian 3.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Hukum grup dan sifat asosiatif</h2></summary>
<p><strong>Catatan:</strong> Himpunan titik kurva nonsingular E(𝔽_p) bersama operasi chord-tangent membentuk grup abelian. Sifat asosiatif (P + Q) + R = P + (Q + R) merupakan teorema aljabar-geometri umum (misalnya melalui teorema Cayley-Bacharach atau grup kelas pembagi), bukan sesuatu yang dibuktikan oleh enumerasi contoh hingga. Batas bab: bukti umum asosiatif melampaui aritmetika dasar sehingga dirujuk ke literatur aljabar-geometri. Rujukan: Washington (2008), Bagian 2.4; Silverman (2009), Bab III.</p>
<details>
<summary><h3>A. Aksioma grup</h3></summary>
<p><strong>Catatan:</strong> B36-06A — Aksioma grup: Empat aksioma grup abelian pada (E(𝔽_p), +): ketertutupan, asosiatif, elemen identitas O, invers setiap elemen, serta komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merumuskan kelima sifat grup abelian untuk E(𝔽_p) dan memetakan setiap sifat ke prosedur aritmetika bab-bab sebelumnya.</p>
<h4>Poin bahasan</h4>
  <p>Ketertutupan (P + Q ∈ E(𝔽_p)); asosiatif ((P + Q) + R = P + (Q + R)); identitas (P + O = P); invers (P + (−P) = O); komutatif (P + Q = Q + P).</p>
<h4>Definisi &amp; notasi</h4>
  <p>(E(𝔽_p), ⊕, O) adalah grup abelian apabila memenuhi ketertutupan, asosiatif, identitas, invers, dan komutatifitas.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ketertutupan dan komutatifitas diperoleh langsung dari konstruksi chord-tangent simetris. 2) Identitas O dan invers −P dibuktikan di Bab 3. 3) Asosiatif berlaku sebagai teorema umum.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, ambil P = 2G = (6, 3), Q = 5G = (9, 16), R = 7G = (0, 6). Terlebih dahulu P + Q = 7G = (0, 6), lalu (P + Q) + R = 7G + 7G = 14G = (9, 1). Di sisi lain Q + R = (9, 16) + (0, 6) = 12G = (0, 11), lalu P + (Q + R) = (6, 3) + (0, 11) = 14G = (9, 1), cocok persis! Latihan: periksa apakah (3G + 4G) + 6G = 3G + (4G + 6G) pada E/𝔽₁₇. Kunci: keduanya menghasilkan 13G = (16, 4).</p>
<h4>Batas Cakupan</h4>
  <p>Aksioma grup berlaku untuk titik pada kurva nonsingular; pada kurva singular dengan titik singular dibuang (E_ns), hukum grup tetap berlaku tetapi tanpa keamanan ECDLP.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-05E; Lanjutan: B36-06B (kedudukan sifat asosiatif sebagai teorema). Sumber: Washington (2008), Bagian 2.4 &amp; 4.2; Hankerson et al. (2004), Bagian 3.1.</p>
</details>
<details>
<summary><h3>B. Sifat asosiatif sebagai teorema</h3></summary>
<p><strong>Catatan:</strong> B36-06B — Sifat asosiatif sebagai teorema: Mengapa sifat asosiatif (P + Q) + R = P + (Q + R) tidak sepele pada kurva kubik dan harus dibuktikan dengan teorema umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan mengapa pembuktian langsung asosiatif lewat substitusi aljabar sangat panjang dan bagaimana teorema Cayley-Bacharach atau divisor class group Pic⁰(E) membuktikannya secara elegan.</p>
<h4>Poin bahasan</h4>
  <p>Ledakan kasus percabangan (P=Q, P=−Q, P+Q=R, dst.) dalam bukti aljabar langsung; gagasan teorema Cayley-Bacharach pada 9 titik potong dua kubik; korespondensi P ↦ [P] − [O] ke grup Pic⁰(E).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pic⁰(E) adalah grup kelas divisor berderajat nol pada kurva projektif halus E; pemetaan κ: E(𝔽_p) → Pic⁰(E) dengan κ(P) = [P] − [O] adalah bijeksi pengawet penjumlahan.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Karena penambahan di Pic⁰(E) hanyalah penjumlahan formal divisor modulo divisor fungsi rasional, asosiatif di Pic⁰(E) bersifat otomatis. 2) Akibat bijeksi κ(P ⊕ Q) = κ(P) + κ(Q), maka (P ⊕ Q) ⊕ R = P ⊕ (Q ⊕ R) berlaku untuk semua P, Q, R ∈ E.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, pengujian acak tiga titik seperti (2G + 5G) + 7G = 2G + (5G + 7G) = (9, 1) hanyalah ilustrasi konsistensi. Bukti lengkap atas medan sebarang membutuhkan Cayley-Bacharach (jika dua kubik berpotongan di 9 titik dan kubik ketiga melewati 8 di antaranya, ia pasti melewati titik ke-9). Latihan: sebutkan mengapa menguji 19³ = 6.859 tripel pada E/𝔽₁₇ tetap bukan bukti untuk kurva lain seperti P-256. Kunci: enumerasi hingga hanya membuktikan satu instans kurva tertentu, sedangkan teori divisor membuktikan seluruh kelas kurva nonsingular.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema Riemann-Roch secara penuh; hanya menjelaskan peran strukturalnya dalam bukti asosiatif.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-06A; Lanjutan: B36-06C (ketertutupan pada contoh hingga). Sumber: Washington (2008), Bagian 2.4.</p>
</details>
<details>
<summary><h3>C. Ketertutupan pada contoh hingga</h3></summary>
<p><strong>Catatan:</strong> B36-06C — Ketertutupan pada contoh hingga: Verifikasi sifat ketertutupan operasi penjumlahan pada himpunan hingga 19 titik E(𝔽₁₇) beserta batas ukuran himpunan oleh teorema Hasse.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memastikan setiap jumlah sebarang dua anggota E(𝔽_p) tetap berada di E(𝔽_p) dan mengenal batas Hasse untuk #E(𝔽_p).</p>
<h4>Poin bahasan</h4>
  <p>Ketertutupan koefisien rasional terhadap operasi chord-tangent di 𝔽_p; batas Hasse |#E(𝔽_p) − (p + 1)| ≤ 2√p; pencacahan lengkap 18 titik afin + O pada E/𝔽₁₇.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Teorema Hasse: #E(𝔽_p) = p + 1 − t dengan |t| ≤ 2√p, di mana t disebut trace of Frobenius.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung batas bawah dan atas Hasse: p + 1 − ⌊2√p⌋ ≤ #E(𝔽_p) ≤ p + 1 + ⌊2√p⌋. 2) Untuk p = 17, 2√17 ≈ 8,246, sehingga #E(𝔽₁₇) ∈ [10, 26]. 3) Nilai aktual 19 (dengan t = −1) berada di dalam interval Hasse.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, seluruh 18 titik afin {(5,1), (6,3), (10,6), (3,1), (9,16), (16,13), (0,6), (13,7), (7,6), (7,11), (13,10), (0,11), (16,4), (9,1), (3,16), (10,11), (6,14), (5,16)} ditambah O tertutup sempurna terhadap ⊕: setiap jumlah dua titik menghasilkan tepat salah satu dari 19 elemen ini. Latihan: tentukan interval Hasse untuk kurva elips atas 𝔽₂₃ dan periksa apakah grup berorde 35 mungkin ada atas 𝔽₂₃. Kunci: 2√23 ≈ 9,59 ⇒ interval [15, 33]; orde 35 berada di luar interval Hasse sehingga mustahil.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penghitungan #E(𝔽_p) untuk p besar (algoritma Schoof-Elkies-Atkin).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-06B; Lanjutan: B36-06D (identitas dan invers dalam struktur grup). Sumber: Washington (2008), Bagian 4.2.</p>
</details>
<details>
<summary><h3>D. Identitas dan invers</h3></summary>
<p><strong>Catatan:</strong> B36-06D — Identitas dan invers: Penggunaan sifat identitas dan invers dalam penyederhanaan ekspresi aljabar titik serta pembuktian pencoretan (cancellation law).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menerapkan hukum identitas, invers, dan pencoretan grup untuk menyederhanakan kombinasi titik dalam bukti protokol kriptografi.</p>
<h4>Poin bahasan</h4>
  <p>Hukum pencoretan P + R = Q + R ⇒ P = Q; invers dari jumlah −(P + Q) = (−P) + (−Q); penyederhanaan ekspresi seperti (A + B) − B = A.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pada grup abelian E(𝔽_p): −(P ⊕ Q) = (−P) ⊕ (−Q), −(−P) = P, dan P ⊕ R = Q ⊕ R ⇔ P = Q.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menyelesaikan X + P = Q, tambahkan −P ke kedua ruas sehingga X = Q + (−P). 2) Gunakan asosiatif dan identitas O untuk menyederhanakan suku yang saling meniadakan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, selesaikan X + 5G = 14G: X = 14G + (−5G) = 14G + 14G = 28G = 9G = (7, 6) karena 28 ≡ 9 (mod 19). Verifikasi: 9G + 5G = 14G = (9, 1). Latihan: sederhanakan (7G + 12G) + (3G − 3G) + 4G pada E/𝔽₁₇. Kunci: 7G + 12G = 19G = O dan 3G − 3G = O, sehingga tersisa 4G = (3, 1).</p>
<h4>Batas Cakupan</h4>
  <p>Penyederhanaan aljabar ini berlaku pada himpunan titik grup penuh; saat bekerja di subgrup berorde n, reduksi skalar dilakukan modulo n.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-06C; Lanjutan: B36-06E (batas pembuktian via enumerasi toy). Sumber: Washington (2008), Bagian 2.4 &amp; 4.2; Hankerson et al. (2004), Bagian 3.1.</p>
</details>
<details>
<summary><h3>E. Batas enumerasi kurva contoh</h3></summary>
<p><strong>Catatan:</strong> B36-06E — Batas enumerasi kurva contoh: Pembedaan antara verifikasi komputasional pada kurva toy berorde kecil (mis. |E|=19) dan pembuktian matematis umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menegaskan batas validitas pengujian ekshaustif pada kurva kecil dan mengidentifikasi hal-hal yang tidak dapat disimpulkan dari kurva toy.</p>
<h4>Poin bahasan</h4>
  <p>Enumerasi penuh hanya memeriksa satu instans parameter (p, a, b); tidak membuktikan asosiatif untuk p lain; tidak mencerminkan perilaku kompleksitas sub-eksponensial/Pollard rho pada kurva 256-bit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Uji enumerasi ekshaustif (exhaustive check) adalah verifikasi empiris atas 100% elemen dalam satu grup hingga berukuran kecil, bukan bukti deduktif atas seluruh keluarga kurva.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan kurva toy untuk memvalidasi kebenaran rumus dan implementasi kode terhadap kasus tepi (O, y=0, invers). 2) Rujuk teorema umum (Hasse, Cayley-Bacharach, Lagrange) untuk klaim yang berlaku pada kurva produksi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Meskipun seluruh 19³ = 6.859 kombinasi tripel pada E/𝔽₁₇ memenuhi asosiatif dan setiap elemen tak nol menghasilkan seluruh grup berorde prima 19, hasil itu tidak membenarkan klaim bahwa semua kurva atas 𝔽_p selalu siklik (contoh tandingan: E₃/𝔽₁₇: y² ≡ x³ − x (mod 17) punya tiga titik berorde 2 — (0, 0), (1, 0), dan (16, 0) — yang semuanya memiliki titik setengahnya sehingga E₃(𝔽₁₇) ≅ ℤ₄ × ℤ₄ (bukan grup siklik ℤ₁₆). Latihan: selidiki apakah E₂/𝔽₁₇: y² ≡ x³ + x + 1 (mod 17) berorde 18 merupakan grup siklik ℤ₁₈ atau non-siklik ℤ₆ × ℤ₃. Kunci: Selain hanya memiliki 1 titik berorde 2 yaitu (11, 0) (sehingga komponen 2-Sylow adalah ℤ₂), uji titik P = (0, 1) ∈ E₂(𝔽₁₇) menghasilkan 6P = (10, 12) ≠ O dan 9P = (11, 0) ≠ O. Karena kelipatan pembagi sejati 6 dan 9 tidak menghasilkan O, maka ord(P) = 18, terbukti E₂(𝔽₁₇) ≅ ℤ₁₈ siklik (hanya memiliki 2 titik berorde 3, bukan 8).</p>
<h4>Batas Cakupan</h4>
  <p>Menutup pembahasan hukum grup dasar sebelum memasuki algoritma perkalian skalar di Bab 7.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-06D; Lanjutan: B36-07A (definisi dan komputasi scalar multiplication). Sumber: Washington (2008), Bagian 2.4 &amp; 4.2; Hankerson et al. (2004), Bagian 3.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Perkalian skalar</h2></summary>
<p><strong>Catatan:</strong> Perkalian skalar kP didefinisikan sebagai penjumlahan berulang titik P sebanyak k kali menggunakan hukum grup, sedangkan algoritma double-and-add menurunkannya dari O(k) menjadi O(log k) operasi kurva. Batas bab: fokus pada definisi aljabar dan algoritma biner dasar; teknik jendela w-NAF, prekomputasi tetap, dan proteksi side-channel waktu konstan diringkas sebagai batas implementasi. Rujukan: Hankerson, Menezes, &amp; Vanstone (2004), Bagian 3.3; Washington (2008), Bagian 2.2.</p>
<details>
<summary><h3>A. Penjumlahan berulang</h3></summary>
<p><strong>Catatan:</strong> B36-07A — Penjumlahan berulang: Definisi rekursif perkalian skalar kP untuk k ∈ ℤ_≥0 melalui penjumlahan titik berulang dan alasan kompleksitas O(k) tidak layak untuk skalar 256-bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mendefinisikan kP secara induktif dari penjumlahan titik dan menghitung kompleksitas penjumlahan naif dibandingkan ukuran skalar kriptografis.</p>
<h4>Poin bahasan</h4>
  <p>Definisi dasar 0P = O, 1P = P, (k + 1)P = kP + P; komputasi bertahap 2G, 3G, 4G, 5G; ketaklayakan O(k) saat k ≈ 2²⁵⁶.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk P ∈ E(𝔽_p) dan k ∈ ℤ_≥0: 0P = O, dan kP = P ⊕ P ⊕ ... ⊕ P (k suku).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari R ← O. 2) Ulangi sebanyak k kali: R ← R ⊕ P. 3) Kembalikan R. Memerlukan k − 1 operasi penjumlahan titik.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1), penjumlahan berulang untuk k = 5 menghasilkan: 1G = (5, 1), 2G = (6, 3), 3G = (10, 6), 4G = (3, 1), dan 5G = (9, 16) dalam 4 langkah penjumlahan/doubling. Latihan: hitung 6G dari 5G + G pada E/𝔽₁₇ lalu bandingkan dengan tabel 6G = (16, 13). Kunci: chord (9, 16) + (5, 1) memberi λ = (1−16)(5−9)⁻¹ = (−15)(−4)⁻¹ ≡ 2·4 = 8; x₃ = 64 − 14 = 50 ≡ 16; y₃ = 8(9−16) − 16 = −72 ≡ 13.</p>
<h4>Batas Cakupan</h4>
  <p>Penjumlahan berulang hanya berfungsi sebagai definisi konseptual dan pembanding uji kebenaran untuk skalar kecil k ≤ 100.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-06E; Lanjutan: B36-07B (perluasan ke skalar negatif). Sumber: Hankerson et al. (2004), Bagian 3.3; Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>B. Skalar negatif</h3></summary>
<p><strong>Catatan:</strong> B36-07B — Skalar negatif: Perluasan definisi perkalian skalar ke k &lt; 0 melalui (−k)P = k(−P) = −(kP) beserta hubungannya dengan reduksi skalar modulo orde n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung kP untuk skalar negatif dan membuktikan kesetaraan (−k)P = −(kP) pada grup kurva elips.</p>
<h4>Poin bahasan</h4>
  <p>Definisi (−k)P = k(−P) untuk k &gt; 0; komputasi (−5)G melalui −(5G) maupun 5(−G); reduksi skalar negatif modulo orde subgrup n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk k &gt; 0 dan P = (x, y) ∈ E(𝔽_p): (−k)P = −(kP) = k(−P), dan jika ord(P) = n maka (−k)P = (n − (k mod n))P.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menghitung (−k)P, hitung Q ← kP lalu balikkan koordinat y menjadi −Q = (x_Q, (−y_Q) mod p). 2) Alternatif pada subgrup berorde n: ganti skalar menjadi k' = (−k) mod n ∈ [0, n−1] lalu hitung k'P.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan ord(G) = 19 dan 5G = (9, 16), maka (−5)G = −(5G) = (9, 17−16) = (9, 1). Karena −5 ≡ 14 (mod 19), nilai ini tepat sama dengan 14G = (9, 1). Latihan: hitung (−7)G pada E/𝔽₁₇ dengan dua cara: membalikkan 7G = (0, 6) dan menghitung 12G. Kunci: −(0, 6) = (0, 11) dan 12G = (0, 11).</p>
<h4>Batas Cakupan</h4>
  <p>Reduksi (−k) mod n hanya sah bila orde n dari titik P diketahui dan valid; untuk titik berorde tak diketahui, gunakan invers titik −(kP).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-07A dan B36-03B; Lanjutan: B36-07C (algoritma double-and-add). Sumber: Hankerson et al. (2004), Bagian 3.3; Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>C. Jejak langkah double-and-add</h3></summary>
<p><strong>Catatan:</strong> B36-07C — Jejak langkah double-and-add: Algoritma binary double-and-add (kiri-ke-kanan dan kanan-ke-kiri) untuk menghitung kP dalam O(log₂ k) operasi kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menelusuri jejak langkah-demi-langkah algoritma double-and-add biner dan menghitung jumlah doubling serta penjumlahan yang terjadi.</p>
<h4>Poin bahasan</h4>
  <p>Ekspansi biner k = ∑ b_i 2^i; algoritma left-to-right (scan MSB ke LSB); algoritma right-to-left; kompleksitas rata-rata ⌊log₂ k⌋ doubling dan (w_H(k) − 1) penjumlahan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika k = (b_{m-1} ... b_1 b_0)₂ dengan b_i ∈ {0, 1}, maka kP = ∑_{i=0}^{m-1} b_i (2^i P), dengan w_H(k) adalah bobot Hamming dari k.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Metode kiri-ke-kanan: 1) Inisialisasi R ← O. 2) Untuk i = m−1 turun ke 0: R ← 2R; jika b_i = 1 maka R ← R ⊕ P. 3) Kembalikan R.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Hitung 13G pada E/𝔽₁₇ (13 = 1101₂) secara kiri-ke-kanan: bit 1 ⇒ R = G = (5,1); bit 1 ⇒ R = 2G + G = (6,3)+(5,1) = 3G = (10,6); bit 0 ⇒ R = 2(3G) = 6G = (16,13); bit 1 ⇒ R = 2(6G)+G = 12G+G = (0,11)+(5,1) = 13G = (16,4). Hanya butuh 3 doubling dan 2 penjumlahan alih-alih 12 langkah naif. Latihan: buat jejak left-to-right untuk 11G (11 = 1011₂) pada E/𝔽₁₇. Kunci: 1G → 2G → (4G+G)=5G → (10G+G)=11G = (13, 10).</p>
<h4>Batas Cakupan</h4>
  <p>Algoritma double-and-add standar bercabang pada nilai bit b_i = 1, sehingga rawan serangan timing/power side-channel; produksi memakai Montgomery ladder atau double-and-add-always.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-07B; Lanjutan: B36-07D (sifat distributivitas skalar). Sumber: Hankerson et al. (2004), Algoritma 3.26–3.27.</p>
<h4>Kesalahan umum</h4>
  <p>Tertukar arah pembacaan bit (LSB ke MSB) pada loop kiri-ke-kanan sehingga menghasilkan 11G alih-alih 13G.</p>
</details>
<details>
<summary><h3>D. Distributivitas skalar</h3></summary>
<p><strong>Catatan:</strong> B36-07D — Distributivitas skalar: Identitas aljabar (a + b)P = aP + bP dan a(bP) = (ab)P sebagai landasan matematis bagi protokol ECDH dan ECDSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan dan menerapkan hukum distributivitas dan asosiatif perkalian skalar terhadap penjumlahan titik serta komposisi skalar.</p>
<h4>Poin bahasan</h4>
  <p>Identitas (k₁ + k₂)P = k₁P + k₂P; komposisi skalar k₁(k₂P) = (k₁k₂)P = k₂(k₁P); dasar komutatif pertukaran kunci Diffie-Hellman.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Perkalian skalar menjadikan E(𝔽_p) sebagai ℤ-modul (dan subgrup berorde prima n sebagai ruang vektor 1-dimensi atas ℤ_n): (a + b)P = aP ⊕ bP dan a(bP) = (ab)P.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Karena hukum penjumlahan titik bersifat asosiatif dan komutatif, pengelompokan a(bP) dapat ditukar menjadi b(aP). 2) Untuk verifikasi tanda tangan atau optimasi Shamir's trick, kombinasikan u₁G + u₂Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, cek (4 + 15)G = 19G = O dan 4G + 15G = (3, 1) + (3, 16) = O. Cek juga 4(15G) = 4(3, 16) = (10, 6) = 3G dan 15(4G) = 15(3, 1) = (10, 6) = 3G (karena 60 ≡ 3 mod 19). Latihan: verifikasi (2 + 5)G = 2G + 5G dan 3(4G) = 12G pada E/𝔽₁₇. Kunci: 2G + 5G = (6,3) + (9,16) = (0,6) = 7G; 3(3,1) = 12G = (0,11).</p>
<h4>Batas Cakupan</h4>
  <p>Sifat (k₁ + k₂)P = k₁P + k₂P TIDAK boleh dikacaukan dengan linearitas koordinat: x(k₁P + k₂P) ≠ x(k₁P) + x(k₂P).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-07C; Lanjutan: B36-07E (pemisahan domain skalar vs koordinat) dan B36-10C (kesamaan titik ECDH). Sumber: Hankerson et al. (2004), Bagian 3.3; Washington (2008), Bagian 2.2.</p>
</details>
<details>
<summary><h3>E. Beda skalar dan koordinat</h3></summary>
<p><strong>Catatan:</strong> B36-07E — Beda skalar dan koordinat: Pembedaan tegas antara ruang skalar ℤ_n (eksponen/pengali modulo orde subgrup n) dan ruang koordinat medan dasar 𝔽_p (modulo prima p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mencegah kesalahan klasik tertukarnya modulus orde subgrup n dengan modulus medan p dalam aritmetika skalar dan titik.</p>
<h4>Poin bahasan</h4>
  <p>Perbedaan p (ukuran medan koordinat x, y) dan n (orde subgrup siklik G); mengapa (k mod p)G ≠ kG ketika n ≠ p; contoh nyata p = 17 vs n = 19 pada kurva toy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Koordinat titik (x, y) ∈ 𝔽_p × 𝔽_p direduksi modulo p; skalar pengali k ∈ ℤ_n direduksi modulo n = ord(G), dengan umumnya n ≠ p.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu reduksi operasi x, y, λ dengan mod p. 2) Selalu reduksi operasi skalar k, d, z, r, s dengan mod n. 3) Jangan pernah mencampur nilai p dan n dalam satu operasi modular kecuali saat mengubah koordinat x_R menjadi r = x_R mod n di ECDSA.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, p = 17 tetapi ord(G) = n = 19. Menghitung 18G memakai skalar 18 mod 19 menghasilkan (5, 16) = −G, sedangkan jika salah mereduksi skalar 18 mod 17 menjadi 1, hasilnya 1G = (5, 1) ≠ (5, 16)! Latihan: hitung 20G pada E/𝔽₁₇ dan jelaskan mengapa hasilnya 1G, bukan 3G. Kunci: 20 ≡ 1 (mod 19), sehingga 20G = 1G = (5, 1); reduksi mod 17 akan keliru menghasilkan 3G = (10, 6).</p>
<h4>Batas Cakupan</h4>
  <p>Aturan ini berlaku umum untuk semua kurva kriptografis non-anomalus; pada kurva produksi P-256 pun p ≠ n meski keduanya berdekatan (~2²⁵⁶).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-07D; Lanjutan: B36-08A (penentuan orde titik dan subgrup). Sumber: Hankerson et al. (2004), Bagian 3.3; Washington (2008), Bagian 2.2.</p>
<h4>Kesalahan umum</h4>
  <p>Mereduksi kunci privat atau skalar ECDSA dengan mod p alih-alih mod n, atau mereduksi koordinat titik dengan mod n alih-alih mod p.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Orde titik dan subgrup</h2></summary>
<p><strong>Catatan:</strong> Orde sebuah titik P adalah bilangan bulat positif terkecil r sehingga rP = O; kelipatan P membentuk subgrup siklik ⟨P⟩ ⊆ E(𝔽_p) berorde r yang membagi #E(𝔽_p). Batas bab: penentuan orde pada contoh toy menggunakan pencacahan langsung, sedangkan untuk kurva besar parameter (n, h) diambil dari standar domain terverifikasi. Rujukan: Washington (2008), Bagian 2.2 &amp; 4.1; NIST SP 800-56A Rev. 3 (2018).</p>
<details>
<summary><h3>A. Pemeriksaan rP=O</h3></summary>
<p><strong>Catatan:</strong> B36-08A — Pemeriksaan rP=O: Definisi orde titik r = ord(P) sebagai kelipatan positif terkecil yang mencapai O dan konsekuensi teorema Lagrange r | #E(𝔽_p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menentukan orde suatu titik P ∈ E(𝔽_p) dengan menguji kelipatan positif hingga mencapai identitas O dan memverifikasinya dengan pembagi #E(𝔽_p).</p>
<h4>Poin bahasan</h4>
  <p>Syarat rP = O saja belum cukup (bisa jadi r kelipatan orde sejati); syarat lengkap ord(P) = r bila rP = O dan (r/q)P ≠ O untuk setiap faktor prima q | r.</p>
<h4>Definisi &amp; notasi</h4>
  <p>ord(P) = min{r ∈ ℤ_≥1 : rP = O}. Jika #E(𝔽_p) = N, maka menurut teorema Lagrange ord(P) | N.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jika faktorisasi N diketahui, uji hanya pembagi r | N. 2) Pastikan rP = O dan untuk setiap faktor prima q dari r, (r/q)P ≠ O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan #E(𝔽₁₇) = 19 (prima), satu-satunya pembagi 19 adalah 1 dan 19. Karena G = (5, 1) ≠ O dan 18G = (5, 16) ≠ O sementara 19G = O, maka ord(G) = 19. Sebaliknya, pada E₂/𝔽₁₇ (#E₂ = 18 = 2·3²), titik P = (10, 5) memenuhi 3P = O dan P ≠ O, sehingga ord(P) = 3. Latihan: tunjukkan bahwa pada E₂/𝔽₁₇, jika kita tahu 6P = O tetapi 3P = O, maka orde P adalah 3 bukan 6. Kunci: faktor prima 6 adalah 2 dan 3; karena (6/2)P = 3P = O, maka 6 bukan kelipatan positif terkecil.</p>
<h4>Batas Cakupan</h4>
  <p>Metode pembagi langsung mengasumsikan faktorisasi orde grup N telah diketahui.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-07E; Lanjutan: B36-08B (pembentukan subgrup siklik). Sumber: Washington (2008), Bagian 2.2 &amp; 4.1; Hankerson et al. (2004), Bagian 4.1.</p>
</details>
<details>
<summary><h3>B. Kelipatan sebagai subgrup</h3></summary>
<p><strong>Catatan:</strong> B36-08B — Kelipatan sebagai subgrup: Struktur subgrup siklik ⟨P⟩ = {O, P, 2P, ..., (r−1)P} yang dibangkitkan oleh satu titik P dan pemetaan isomorfismenya dengan (ℤ_r, +).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan semua kelipatan skalar dari satu titik P membentuk subgrup siklik tertutup berorde ord(P).</p>
<h4>Poin bahasan</h4>
  <p>Uji subgrup pada ⟨P⟩ (tertutup terhadap penjumlahan dan invers karena (aP) + (−bP) = ((a − b) mod r)P); jumlah generator subgrup berorde r adalah φ(r).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subgrup siklik yang dibangkitkan oleh P ialah ⟨P⟩ = {kP : k ∈ {0, 1, ..., r−1}} ≅ (ℤ/rℤ, +).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap elemen Q ∈ ⟨P⟩ dapat ditulis unik sebagai kP dengan 0 ≤ k &lt; r. 2) Penjumlahan k₁P + k₂P pada subgrup setara dengan ((k₁ + k₂) mod r)P.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, karena ord(G) = 19 prima, maka ⟨G⟩ = E(𝔽₁₇) dan setiap titik selain O (sebanyak φ(19) = 18 titik) juga membangkitkan seluruh grup. Sebaliknya, pada E₂/𝔽₁₇ (|E₂| = 18), titik P = (10, 5) hanya membangkitkan subgrup sejati berorde 3 yaitu ⟨P⟩ = {O, (10, 5), (10, 12)}. Latihan: tuliskan seluruh anggota subgrup ⟨Q⟩ untuk Q = (11, 0) pada E₂/𝔽₁₇. Kunci: karena 2Q = O, ⟨Q⟩ = {O, (11, 0)} berorde 2.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan struktur grup umum E(𝔽_p) ≅ ℤ_{n₁} × ℤ_{n₂} dengan n₁ | n₂ hanya disentuh sebatas keberadaan subgrup siklik.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-08A; Lanjutan: B36-08C (pemilihan dan peran generator subgrup kriptografis). Sumber: Washington (2008), Bagian 2.2 &amp; 4.1; Hankerson et al. (2004), Bagian 4.1.</p>
</details>
<details>
<summary><h3>C. Orde pembangkit</h3></summary>
<p><strong>Catatan:</strong> B36-08C — Orde pembangkit: Kriteria titik pembangkit (base point) G berorde prima besar n pada parameter domain kurva elips.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan mengapa protokol kriptografi modern memilih subgrup berorde prima n dan sifat-sifat generator G.</p>
<h4>Poin bahasan</h4>
  <p>Keunggulan orde prima n: tidak ada subgrup sejati non-trivial (menghindari serangan Pohlig-Hellman); setiap elemen tak nol di ⟨G⟩ adalah generator; keunikan invers modular mod n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Base point G ∈ E(𝔽_p) adalah titik tetap dalam parameter domain (p, a, b, G, n, h) dengan ord(G) = n prima.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan n prima besar (mis. ~2²⁵⁶ untuk keamanan 128-bit). 2) Pastikan G ≠ O dan nG = O. 3) Karena n prima, setiap 1 ≤ k &lt; n memiliki invers k⁻¹ mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kurva toy E/𝔽₁₇, n = 19 adalah prima sehingga G = (5, 1) memenuhi 19G = O dan setiap k ∈ {1,...,18} memiliki invers mod 19 (mis. 7⁻¹ ≡ 11 mod 19). Pada standar produksi, misalnya NIST P-256 (secp256r1), n adalah prima 256-bit dengan h = 1. Latihan: mengapa parameter domain ECDSA melarang n bernilai komposit? Kunci: selain rentan terhadap Pohlig-Hellman, perhitungan s = k⁻¹(z + rd) mod n bisa gagal jika gcd(k, n) &gt; 1 dan verifikasi tidak unik.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pembangkitan parameter domain acak yang dapat diverifikasi (verifiably random curves) di FIPS 186-5.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-08B; Lanjutan: B36-08D (makna dan implikasi kofaktor h = #E(𝔽_p)/n). Sumber: Hankerson et al. (2004), Bagian 4.2.</p>
</details>
<details>
<summary><h3>D. Kofaktor sebagai istilah</h3></summary>
<p><strong>Catatan:</strong> B36-08D — Kofaktor sebagai istilah: Definisi kofaktor h = #E(𝔽_p) / n serta implikasinya terhadap keberadaan titik berorde kecil di luar subgrup prima ⟨G⟩.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung kofaktor h dari orde kurva dan orde subgrup prima serta menjelaskan risiko keamanan saat h &gt; 1.</p>
<h4>Poin bahasan</h4>
  <p>Hubungan #E(𝔽_p) = h · n; kurva berkofaktor 1 (seperti P-256, E/𝔽₁₇) vs kofaktor 8 (Curve25519) atau 4 (Curve448); risiko small-subgroup attack bila kunci publik tidak divalidasi atau kofaktor diabaikan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kofaktor h = #E(𝔽_p) / n ∈ ℤ_≥1 menyatakan indeks subgrup ⟨G⟩ di dalam grup penuh E(𝔽_p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung h = #E(𝔽_p) / n. 2) Jika h = 1, maka setiap titik tak nol di E(𝔽_p) berada di ⟨G⟩. 3) Jika h &gt; 1, sembarang titik Q ∈ E(𝔽_p) dapat ditulis sebagai Q = Q_n + Q_h dengan ord(Q_h) | h, dan mengalikan dengan h (hQ) memproyeksikan Q ke subgrup ⟨G⟩.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, #E(𝔽₁₇) = 19 dan ord(G) = 19, sehingga h = 19/19 = 1. Sebaliknya, pada E₂/𝔽₁₇ dengan #E₂(𝔽₁₇) = 18 dan subgrup prima berorde n = 3 (dibangkitkan (10, 5)), kofaktornya h = 18/3 = 6; terdapat titik berorde 2 yaitu (11, 0) di luar subgrup orde 3. Pada Curve25519 (RFC 7748), #E = 8ℓ sehingga h = 8. Latihan: jika sebuah kurva memiliki #E = 8ℓ dengan ℓ prima, apa saja kemungkinan orde titik Q ∈ E yang bukan O? Kunci: menurut Lagrange, ord(Q) ∈ {2, 4, 8, ℓ, 2ℓ, 4ℓ, 8ℓ}.</p>
<h4>Batas Cakupan</h4>
  <p>Protokol ECDH dengan kofaktor (Cofactor ECDH di NIST SP 800-56A Rev. 3) dan clamping RFC 7748 dirujuk lebih lanjut pada Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-08C; Lanjutan: B36-08E (batas uji on-curve terhadap subgrup). Sumber: Washington (2008), Bagian 2.2 &amp; 4.1; Hankerson et al. (2004), Bagian 4.2.</p>
</details>
<details>
<summary><h3>E. Batas uji keanggotaan kurva</h3></summary>
<p><strong>Catatan:</strong> B36-08E — Batas uji keanggotaan kurva: Mengapa pemeriksaan persamaan kurva y² ≡ x³ + ax + b (mod p) saja tidak menjamin titik berada pada subgrup prima ⟨G⟩ ketika h &gt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan uji keanggotaan kurva (on-curve check) dari uji keanggotaan subgrup (nQ = O) pada kurva dengan h &gt; 1.</p>
<h4>Poin bahasan</h4>
  <p>Titik pada subgrup kecil (small-subgroup point) tetap memenuhi y² ≡ x³ + ax + b (mod p); kebocoran informasi skalar (a mod ord(Q)) lewat serangan small-subgroup; kapan on-curve check cukup (h = 1) vs tidak cukup (h &gt; 1).</p>
<h4>Definisi &amp; notasi</h4>
  <p>On-curve check menguji Q ∈ E(𝔽_p); subgroup check menguji Q ∈ ⟨G⟩ \ {O} (yakni Q ≠ O dan nQ = O).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji Q ≠ O dan y_Q² ≡ x_Q³ + ax_Q + b (mod p). 2) Jika h = 1, selesai (Q ∈ ⟨G⟩). 3) Jika h &gt; 1, lakukan uji tambahan nQ = O (atau gunakan cofactor multiplication h(aQ) sesuai protokol).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E₂/𝔽₁₇ (#E₂ = 18, subgrup utama berorde n = 3, h = 6), titik Q = (11, 0) lolos 100% uji persamaan kurva (0² ≡ 11³ + 11 + 1 mod 17), tetapi 3Q = (11, 0) ≠ O! Jika server memakai skalar rahasia a lalu mengembalikan aQ kepada penyerang, hasil O menyingkap bahwa a genap, sedangkan (11, 0) menyingkap bahwa a ganjil. Latihan: mengapa uji 19Q = O tidak diperlukan tambahan jika h = 1 pada E/𝔽₁₇? Kunci: karena #E = 19 prima, setiap titik afin yang lolos uji persamaan kurva otomatis memiliki orde 19 dan berada dalam ⟨G⟩.</p>
<h4>Batas Cakupan</h4>
  <p>Validasi penuh input titik termasuk serangan invalid-curve dibahas lebih lanjut pada Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-08D; Lanjutan: B36-09A (masalah logaritma diskrit kurva elips) dan B36-17C. Sumber: Washington (2008), Bagian 2.2 &amp; 4.1; Hankerson et al. (2004), Bagian 4.2–4.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Elliptic-curve discrete logarithm</h2></summary>
<p><strong>Catatan:</strong> Masalah Elliptic Curve Discrete Logarithm (ECDLP) meminta skalar k ∈ [0, n−1] dari pasangan (G, Q) dengan Q = kG. Kesulitan komputasional ECDLP pada kurva terpilih menjadi asumsi dasar keamanan skema ECC, bukan konsekuensi otomatis dari sekadar penjumlahan titik. Batas bab: tidak memberi estimasi security bits untuk kurva toy maupun mengeklaim ketahanan terhadap komputer kuantum (algoritma Shor). Rujukan: Hankerson et al. (2004), Bab 4; Washington (2008), Bab 5.</p>
<details>
<summary><h3>A. Masukan pembangkit dan target</h3></summary>
<p><strong>Catatan:</strong> B36-09A — Masukan pembangkit dan target: Formulasi formal instans ECDLP: diberikan domain kurva E/𝔽_p, titik dasar G berorde n, dan titik target Q ∈ ⟨G⟩, temukan skalar k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merumuskan masukan, prasyarat keabsahan instans, dan keluaran masalah logaritma diskrit pada grup kurva elips.</p>
<h4>Poin bahasan</h4>
  <p>Pasangan masukan (E, G, n, Q); asumsi Q ∈ ⟨G⟩; sifat satu arah komputasi (k ↦ kG mudah dalam O(log n), sedangkan Q ↦ k sulit secara klasik).</p>
<h4>Definisi &amp; notasi</h4>
  <p>ECDLP(E, G, n, Q): diberikan G ∈ E(𝔽_p) berorde n dan Q ∈ ⟨G⟩, cari k ∈ {0, 1, ..., n−1} sehingga kG = Q.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan G berorde n diketahui dan Q ∈ ⟨G⟩. 2) Untuk verifikasi solusi kandidat k, cukup hitung kG via double-and-add dan uji kG == Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1), n = 19, dan target Q = (0, 6), instans ECDLP meminta k ∈ {0,...,18} sedemikian sehingga k(5, 1) = (0, 6). Pencarian langsung menemukan k = 7 karena 7G = (0, 6). Latihan: rumuskan instans ECDLP untuk Q = (16, 4) pada E/𝔽₁₇ lalu tentukan solusinya dari tabel kelipatan G. Kunci: k = 13 karena 13G = (16, 4).</p>
<h4>Batas Cakupan</h4>
  <p>Jika Q ∉ ⟨G⟩, instans ECDLP tidak memiliki solusi (tidak terdefinisi).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-08E; Lanjutan: B36-09B (keunikan solusi k modulo n). Sumber: Hankerson et al. (2004), Bab 4; Washington (2008), Bab 5.</p>
</details>
<details>
<summary><h3>B. Keunikan modulo orde</h3></summary>
<p><strong>Catatan:</strong> B36-09B — Keunikan modulo orde: Bukti keunikan solusi k dalam kelas residu ℤ/nℤ akibat sifat k₁G = k₂G ⇔ k₁ ≡ k₂ (mod n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan bahwa solusi ECDLP bersifat tunggal pada rentang [0, n−1] apabila Q ∈ ⟨G⟩ dan ord(G) = n.</p>
<h4>Poin bahasan</h4>
  <p>Implikasi k₁G = k₂G ⇒ (k₁ − k₂)G = O ⇒ n | (k₁ − k₂); pembuktian eksistensi dan ketunggalan k mod n; perbedaan saat titik bukan generator berorde n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk ord(G) = n dan Q ∈ ⟨G⟩, terdapat tepat satu k ∈ {0, 1, ..., n−1} dengan kG = Q, ditulis k = log_G(Q) mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Misal k₁G = k₂G dengan 0 ≤ k₁, k₂ &lt; n. 2) Maka (k₁ − k₂)G = O, sehingga n membagi |k₁ − k₂|. 3) Karena 0 ≤ |k₁ − k₂| &lt; n, haruslah k₁ = k₂.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), Q = (0, 6) dipenuhi oleh k = 7, 26, 45, −12, ..., yang seluruhnya kongruen dengan 7 (mod 19). Di dalam rentang kanonik [0, 18], hanya k = 7 yang menjadi solusi. Latihan: apakah skalar k = 32 dan k = −6 menunjuk titik yang sama dengan k = 13 pada E/𝔽₁₇? Kunci: 32 − 13 = 19 dan −6 − 13 = −19, keduanya habis dibagi 19, sehingga 32G = (−6)G = 13G = (16, 4).</p>
<h4>Batas Cakupan</h4>
  <p>Keunikan modulo n bergantung pada nilai n = ord(G); jika G berorde lebih kecil r | n, maka solusi hanya unik modulo r.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-09A; Lanjutan: B36-09C (verifikasi kandidat skalar). Sumber: Hankerson et al. (2004), Bab 4; Washington (2008), Bab 5.</p>
</details>
<details>
<summary><h3>C. Pemeriksaan kandidat k</h3></summary>
<p><strong>Catatan:</strong> B36-09C — Pemeriksaan kandidat k: Prosedur verifikasi deterministik apakah suatu kandidat skalar k* benar merupakan logaritma diskrit dari target Q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji keabsahan kandidat solusi ECDLP k* secara cepat melalui perkalian skalar dan perbandingan titik.</p>
<h4>Poin bahasan</h4>
  <p>Normalisasi k* mod n; komputasi k*G dengan double-and-add; perbandingan koordinat afin (atau O bila k* ≡ 0 mod n); asimetri waktu komputasi verifikasi vs pencarian.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fungsi verifikasi VerifyECDLP(G, n, Q, k*) mengembalikan True jika dan hanya jika (k* mod n)G = Q.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung k₀ ← k* mod n. 2) Hitung T ← k₀G menggunakan double-and-add. 3) Bandingkan T == Q (sama keduanya O, atau x_T = x_Q dan y_T = y_Q).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk Q = (0, 6) pada E/𝔽₁₇, kandidat k* = 5 memberi 5G = (9, 16) ≠ (0, 6) [tolak], sedangkan k* = 7 memberi 7G = (0, 6) == Q [terima]. Waktu verifikasi hanya 2 doubling dan 2 penjumlahan (7 = 111₂). Latihan: uji kandidat k* = 9 dan k* = 14 untuk target Q = (9, 1) pada E/𝔽₁₇. Kunci: 9G = (7, 6) ≠ Q; 14G = (9, 1) == Q (terima k* = 14).</p>
<h4>Batas Cakupan</h4>
  <p>Menghitung T = k*G lebih cepat daripada membandingkan Q dengan tabel, tetapi tetap membutuhkan n diketahui jika k* di luar [0, n−1].</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-09B; Lanjutan: B36-09D (pencarian ekshaustif dan algoritma meet-in-the-middle pada contoh toy). Sumber: Hankerson et al. (2004), Bab 4; Washington (2008), Bab 5.</p>
</details>
<details>
<summary><h3>D. Logaritma diskrit kurva contoh</h3></summary>
<p><strong>Catatan:</strong> B36-09D — Logaritma diskrit kurva contoh: Demonstrasi penyelesaian ECDLP pada kurva toy E/𝔽₁₇ dengan pencarian berurutan maupun metode Baby-Step Giant-Step (BSGS).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menyelesaikan instans ECDLP pada E/𝔽₁₇ secara langsung menggunakan langkah berurutan dan membandingkannya dengan langkah Baby-Step Giant-Step.</p>
<h4>Poin bahasan</h4>
  <p>Pencarian linear 0G, 1G, 2G, ... hingga kG = Q; pengantar BSGS dengan m = ⌈√n⌉ = 5, tabel jG (0 ≤ j &lt; 5), dan langkah Q − imG.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pada Baby-Step Giant-Step, tulis k = i·m + j dengan m = ⌈√n⌉, 0 ≤ j &lt; m, sehingga Q − i(mG) = jG.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan m = ⌈√19⌉ = 5. 2) Baby steps: simpan {0G:0, 1G:1, 2G:2, 3G:3, 4G:4}. 3) Hitung langkah raksasa −5G = 14G = (9, 1). 4) Giant steps: uji Q + i(−5G) untuk i = 0, 1, 2, 3 hingga cocok di tabel baby steps, lalu k = i·5 + j.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk Q = 11G = (13, 10) pada E/𝔽₁₇: tabel baby steps berisi {O:0, (5,1):1, (6,3):2, (10,6):3, (3,1):4}. Giant steps: i=0 ⇒ Q=(13,10) tidak ada; i=1 ⇒ Q − 5G = 6G = (16,13) tidak ada; i=2 ⇒ Q − 10G = 1G = (5,1) cocok pada j = 1! Diperoleh k = 2·5 + 1 = 11 hanya dalam 5 + 3 = 8 langkah, bukan 11 langkah. Latihan: gunakan BSGS (m = 5) untuk menemukan k bagi Q = (7, 11) pada E/𝔽₁₇. Kunci: i=2 memberi Q − 10G = O (j = 0), sehingga k = 2·5 + 0 = 10.</p>
<h4>Batas Cakupan</h4>
  <p>BSGS membutuhkan memori O(√n); pada skalar 256-bit (√n ≈ 2¹²⁸), algoritma Pollard rho digunakan karena hanya butuh memori O(1) dengan kompleksitas waktu O(√n).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-09C; Lanjutan: B36-09E (batas klaim kekerasan ECDLP). Sumber: Washington (2008), Bagian 5.2.</p>
</details>
<details>
<summary><h3>E. Batas klaim tingkat kesulitan</h3></summary>
<p><strong>Catatan:</strong> B36-09E — Batas klaim tingkat kesulitan: Kondisi agar ECDLP benar-benar sulit secara klasik dan kasus-kasus khusus di mana ECDLP runtuh meski n besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi batasan asumsi kekerasan ECDLP: ketergantungan pada ukuran subgrup prima n, kelas kurva lemah, serta ancaman algoritma kuantum Shor.</p>
<h4>Poin bahasan</h4>
  <p>Batas kompleksitas generik Ω(√n) (Pollard rho butuh ~0,88√n operasi grup); kurva lemah (anomalus #E = p, supersingular / embedding degree kecil via MOV/Frey-Rück, kofaktor tanpa validasi); dampak algoritma Shor berwaktu polinomial kuantum.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Tingkat keamanan klasik b-bit untuk kurva elips mensyaratkan faktor prima terbesar n ≥ 2^{2b} (mis. n ≈ 2²⁵⁶ untuk keamanan klasik ~128-bit).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tolak kurva dengan n kecil (seperti n = 19). 2) Pastikan kurva bukan anomalus (#E ≠ p) dan memiliki embedding degree besar. 3) Akui bahwa keamanan pasca-kuantum tidak dipenuhi oleh ECDLP karena algoritma Shor menyelesaikannya dalam waktu O((log n)³).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), √19 ≈ 4,36 operasi sudah cukup untuk memecahkan ECDLP, sehingga kurva ini memiliki 0 nilai keamanan produksi. Pada kurva P-256 (n ≈ 2²⁵⁶), Pollard rho butuh ~2¹²⁸ operasi klasik, tetapi komputer kuantum berskala besar dapat memecahkannya dengan algoritma Shor. Latihan: berapa kira-kira operasi grup Pollard rho yang dibutuhkan jika sebuah kurva memakai subgrup prima n ≈ 2¹⁶⁰? Kunci: sekitar √(2¹⁶⁰) = 2⁸⁰ operasi grup (~80-bit keamanan klasik).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas skema kriptografi pasca-kuantum (seperti ML-KEM/ML-DSA berbasis kisi) maupun kriptografi isogeni.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-09D; Lanjutan: B36-10A (penerapan ECDLP pada pertukaran kunci ECDH). Sumber: Hankerson et al. (2004), Bagian 4.1–4.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pertukaran kunci ECDH</h2></summary>
<p><strong>Catatan:</strong> Dalam Elliptic Curve Diffie-Hellman (ECDH), pihak Alice (kunci privat a, publik A = aG) dan Bob (kunci privat b, publik B = bG) menghitung titik bersama yang sama aB = bA = abG pada subgrup yang sama. Batas bab: ECDH dasar hanya menghasilkan kesepakatan kunci bersama tanpa autentikasi identitas lawan bicara. Rujukan: NIST SP 800-56A Rev. 3 (2018); Hankerson et al. (2004), Bagian 4.5.</p>
<details>
<summary><h3>A. Kunci publik A</h3></summary>
<p><strong>Catatan:</strong> B36-10A — Kunci publik A: Pembangkitan pasangan kunci pihak pertama (skalar privat acak a ∈ [1, n−1] dan titik publik A = aG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghasilkan pasangan kunci ECDH pihak A (a, A) pada parameter domain (E, G, n) dan memverifikasi keabsahannya.</p>
<h4>Poin bahasan</h4>
  <p>Pemilihan skalar acak seragam a ∈ {1, ..., n−1}; komputasi A = aG; kewajiban menjaga kerahasiaan a sementara A dikirim secara terbuka.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci privat Alice a ∈_R [1, n−1]; kunci publik Alice A = aG ∈ ⟨G⟩ \ {O}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan bilangan bulat acak a ∈ [1, n−1] dari CSPRNG. 2) Hitung A ← aG via double-and-add. 3) Kirim A ke Bob dan simpan a secara rahasia.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1) dan n = 19, misalkan Alice memilih skalar privat a = 4 ∈ [1, 18]. Maka kunci publik Alice adalah A = 4G = (3, 1). Nilai A boleh dilihat penyadap karena menemukan a = 4 dari (3, 1) adalah instans ECDLP (walau pada n = 19 masih mudah secara toy). Latihan: jika Alice memilih a = 9 pada E/𝔽₁₇, berapa kunci publik A? Kunci: A = 9G = (7, 6).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas format pengodean sertifikat X.509 atau pembangkitan kunci acak berbasis perangkat keras (TRNG/DRBG).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-09E; Lanjutan: B36-10B (kunci publik pihak B). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 6; Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>B. Kunci publik B</h3></summary>
<p><strong>Catatan:</strong> B36-10B — Kunci publik B: Pembangkitan pasangan kunci pihak kedua (b, B = bG) secara independen oleh Bob pada parameter domain yang disepakati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung pasangan kunci pihak B (b, B) pada domain kurva yang sama dengan pihak A serta memverifikasi kecocokan parameter.</p>
<h4>Poin bahasan</h4>
  <p>Kemandirian pemilihan b ∈ [1, n−1] oleh Bob; keharusan memakai parameter domain (p, a, b_kurva, G, n) yang sama persis; kasus unik saat b = n − a sehingga B = −A.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci privat Bob b ∈_R [1, n−1]; kunci publik Bob B = bG ∈ ⟨G⟩ \ {O}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan Bob memakai (E, G, n) yang identik dengan Alice. 2) Pilih b ∈ [1, n−1] secara acak dan independen dari a. 3) Hitung B ← bG dan kirimkan B ke Alice.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), misalkan Bob memilih b = 15 ∈ [1, 18]. Maka kunci publik Bob adalah B = 15G = (3, 16). Perhatikan bahwa 4 + 15 = 19, sehingga B kebetulan sama dengan −A, namun keduanya tetap pasangan kunci valid dengan B ≠ O. Latihan: hitung kunci publik B jika Bob memilih b = 11 pada E/𝔽₁₇. Kunci: B = 11G = (13, 10).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pertukaran kunci asimetris lain seperti RSA-KEM atau Kyber.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-10A; Lanjutan: B36-10C (pembuktian kesamaan titik bersama). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.1.2 (pembentukan kunci publik); Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>C. Kesamaan titik bersama</h3></summary>
<p><strong>Catatan:</strong> B36-10C — Kesamaan titik bersama: Pembuktian dan verifikasi komputasi bahwa kedua pihak memperoleh titik rahasia bersama yang identik: aB = bA = (ab mod n)G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung titik rahasia bersama S dari kedua sisi protokol ECDH dan membuktikan kesamaannya melalui sifat distributivitas skalar.</p>
<h4>Poin bahasan</h4>
  <p>Komputasi sisi Alice S_A = aB; komputasi sisi Bob S_B = bA; pembuktian S_A = a(bG) = (ab)G = b(aG) = S_B; kondisi penolakan jika S = O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik bersama ECDH adalah S = aB = bA = (ab mod n)G ∈ ⟨G⟩.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Alice memvalidasi B ≠ O dan B ∈ ⟨G⟩, lalu menghitung S_A ← aB. 2) Bob memvalidasi A ≠ O dan A ∈ ⟨G⟩, lalu menghitung S_B ← bA. 3) Pastikan S_A ≠ O (sesuai SP 800-56A Rev. 3); dalam eksekusi jujur berlaku S_A = S_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dengan a = 4, A = (3, 1) dan b = 15, B = (3, 16) pada E/𝔽₁₇: Alice menghitung S_A = 4B = 4(3, 16) = (10, 6) karena 4·15 = 60 ≡ 3 (mod 19) dan 3G = (10, 6). Bob menghitung S_B = 15A = 15(3, 1) = (10, 6). Keduanya sepakat pada S = (10, 6) dengan x_S = 10. Latihan: hitung S untuk pasangan latihan a = 9 (A = (7, 6)) dan b = 11 (B = (13, 10)) pada E/𝔽₁₇. Kunci: 9·11 = 99 ≡ 4 (mod 19), sehingga S = 4G = (3, 1).</p>
<h4>Batas Cakupan</h4>
  <p>Protokol X25519 (RFC 7748) hanya mengembalikan koordinat u bersama (tanpa v), bukan titik lengkap (x, y); bagian ini memodelkan titik penuh (x, y) pada Weierstrass pendek.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-10B dan B36-07D; Lanjutan: B36-10D (kewajiban skalar segar). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.7.1.2 (ECDH primitif) &amp; Bagian 6.1.2; Hankerson et al. (2004), Bagian 4.5.</p>
<h4>Kesalahan umum</h4>
  <p>Menggunakan seluruh titik S = (x_S, y_S) atau langsung x_S sebagai kunci enkripsi AES tanpa KDF.</p>
</details>
<details>
<summary><h3>D. Skalar segar sebagai syarat protokol</h3></summary>
<p><strong>Catatan:</strong> B36-10D — Skalar segar sebagai syarat protokol: Peran kesegaran (freshness) dan keacakan skalar efemeral a, b pada setiap sesi untuk mencegah kebocoran rahasia lintas sesi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan dampak penggunaan ulang skalar yang sama atau sumber acak lemah dalam ECDH serta syarat sesi efemeral yang aman.</p>
<h4>Poin bahasan</h4>
  <p>Penggunaan ulang skalar statis membuat S = abG konstan jika lawan juga statis; kerentanan replay dan hilangnya forward secrecy; syarat entropi minimal untuk CSPRNG.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Skalar efemeral (ephemeral scalar) adalah skalar rahasia baru yang dibangkitkan acak untuk satu sesi pertukaran kunci dan dihapus segera setelah kunci sesi diturunkan.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan a_sesi baru ∈_R [1, n−1] untuk setiap sesi ECDHE. 2) Jangan pernah memakai ulang pasangan (a_sesi, A_sesi) di dua sesi berbeda. 3) Hapus a_sesi dan S dari memori setelah KDF selesai.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika pada E/𝔽₁₇ Alice selalu memakai a = 4 (A = (3, 1)) dan Bob selalu memakai b = 15 (B = (3, 16)) pada sepuluh sesi berturut-turut, maka seluruh sepuluh sesi menghasilkan titik rahasia yang identik S = (10, 6). Bila a = 4 bocor di kemudian hari, semua sesi lampau ikut terbongkar. Latihan: sebutkan dua risiko jika generator acak Alice hanya memilih a dari {1, 2, 3}. Kunci: ruang kunci hanya 3 kemungkinan (mudah ditebak brute force) dan probabilitas bentrok sesi sangat tinggi.</p>
<h4>Batas Cakupan</h4>
  <p>Skenario ECDH semi-statis (di mana server memiliki kunci statis B terautentikasi sertifikat dan klien mengirim kunci efemeral A) dianalisis perbedaannya di Bab 12.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-10C; Lanjutan: B36-10E (batas autentikasi pada ECDH murni). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.1.2 (pemilihan kunci efemeral baru); Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>E. Batas autentikasi</h3></summary>
<p><strong>Catatan:</strong> B36-10E — Batas autentikasi: Penegasan bahwa persamaan aB = bA hanya membuktikan konsistensi matematika, bukan identitas pengirim A atau B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memisahkan sifat kerahasiaan bersyarat (key agreement) dari sifat autentikasi entitas pada pertukaran kunci ECDH polos.</p>
<h4>Poin bahasan</h4>
  <p>Ketiadaan tanda tangan atau sertifikat pada A dan B; kerentanan terhadap penyerang aktif di tengah jalur; kebutuhan integrasi ECDH dengan ECDSA/EdDSA atau MAC.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Unauthenticated ECDH adalah kesepakatan kunci yang tidak mengikat titik publik A, B ke identitas Alice atau Bob.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) ECDH polos hanya memberi jaminan terhadap penyadap pasif (eavesdropper). 2) Untuk autentikasi, pasangkan ECDH dengan mekanisme pengikatan identitas (tanda tangan digital atas transkrip atau kunci publik statis tersertifikasi).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, jika Alice mengirim A = 4G = (3, 1) namun penyerang M menggantinya dengan M_pub = 2G = (6, 3), Alice tetap bisa menghitung 4·M_pub = 8G = (13, 7) tanpa error aritmetika apa pun, mengira ia berbagi rahasia dengan Bob. Latihan: apakah uji on-curve dan uji subgrup pada titik B dapat mendeteksi serangan penggantian titik oleh M? Kunci: tidak, karena titik M_pub = 2G adalah titik sah yang lolos uji kurva maupun uji subgrup.</p>
<h4>Batas Cakupan</h4>
  <p>Detail skenario serangan Man-in-the-Middle dan analisis handshake TLS/Signal dibahas khusus di Bab 12.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-10D; Lanjutan: B36-11A (pemrosesan keluaran ECDH menuju KDF). Sumber: NIST SP 800-56A Rev. 3 (2018).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Rahasia bersama dan KDF</h2></summary>
<p><strong>Catatan:</strong> Titik bersama S = abG (atau koordinat x_S) hasil ECDH adalah entropi mentah yang tidak terdistribusi seragam sebagai bit acak, sehingga harus diproses melalui Key Derivation Function (KDF) dengan pemisahan konteks sebelum dipakai sebagai kunci simetris. Batas bab: merujuk prinsip rekayasa NIST SP 800-56C / HKDF; implementasi KDF tidak dieksekusi pada contoh toy F₁₇. Rujukan: NIST SP 800-56A Rev. 3 (2018), Bagian 5.8; Hankerson et al. (2004), Bagian 4.5.</p>
<details>
<summary><h3>A. Keluaran pertukaran kunci</h3></summary>
<p><strong>Catatan:</strong> B36-11A — Keluaran pertukaran kunci: Bentuk keluaran matematis pertukaran kunci ECDH (Z = x_S) serta mengapa distribusi bit x_S tidak seragam secara kriptografis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi keluaran mentah pertukaran kunci ECDH (shared point S dan shared secret Z = x_S) beserta ketidakseragaman distribusinya.</p>
<h4>Poin bahasan</h4>
  <p>Ekstraksi koordinat absis Z = FE2OSP(x_S) sesuai SP 800-56A; hilangnya tanda y_S (kompresi informasi simetris ±S); bias nilai x_S karena tidak semua x ∈ 𝔽_p merupakan absis titik kurva (~50% saja).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Shared secret mentah Z adalah representasi oktet dari koordinat x titik bersama S = (x_S, y_S) = abG (bukan gabungan x_S || y_S pada standar NIST).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung S = (x_S, y_S) = aB. 2) Tolak jika S = O. 3) Ekstrak Z = x_S sebagai masukan awal KDF (bukan kunci enkripsi langsung).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1), pilih a = 6 dan b = 18: A = 6G = (16, 13), B = 18G = (5, 16), sehingga aB = 6B = 18A = (16, 4) (karena 6·18 = 108 ≡ 13 mod 19 dan 13G = (16, 4)). Nilai Z mentah adalah x_S = 16. Terlihat bahwa nilai x ∈ {1, 2, 4, 8, 11, 12, 14, 15} bahkan tidak pernah muncul sebagai koordinat x titik mana pun di E/𝔽₁₇! Latihan: berapa banyak nilai x ∈ 𝔽₁₇ yang muncul sebagai absis titik pada E/𝔽₁₇ (18 titik afin)? Kunci: karena tiap x dengan y ≠ 0 memberi 2 titik (x, ±y), hanya 18/2 = 9 dari 17 residu yang pernah muncul sebagai x_S.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas detail pengodean little-endian 32-byte milik X25519 (RFC 7748).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-10E; Lanjutan: B36-11B (peran KDF mengubah Z menjadi kunci simetris). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.8; Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>B. Peran KDF</h3></summary>
<p><strong>Catatan:</strong> B36-11B — Peran KDF: Fungsi Key Derivation Function (HKDF / NIST SP 800-56C) untuk mengekstrak entropi seragam dan mengekspansi kunci sesi independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan dua fase kerja KDF (Extract dan Expand) dalam mengubah shared secret ECDH Z menjadi materi kunci yang seragam secara kriptografis.</p>
<h4>Poin bahasan</h4>
  <p>Penghapusan bias struktural koordinat x_S (Extract dengan HMAC/hash); perluasan menjadi beberapa kunci independen (kunci enkripsi, kunci MAC, IV) tanpa korelasi; sifat satu arah KDF.</p>
<h4>Definisi &amp; notasi</h4>
  <p>KDF(Z, salt, info, L) → K_out adalah fungsi deterministik berbasis fungsi hash/HMAC (mis. HKDF-SHA256 pada RFC 5869) yang menghasilkan L bit kunci pseudo-acak.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Fase Extract: PRK ← HMAC(salt, Z). 2) Fase Expand: K_1 || K_2 || ... ← HKDF-Expand(PRK, info, L). 3) Pisahkan K_enc dan K_mac dari keluaran berurutan, lalu hapus Z dan PRK.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari contoh B36-11A (Z = x_S = 16 pada E/𝔽₁₇), Z hanya memiliki 9 nilai yang mungkin (atau 18 titik penuh S) sehingga entropinya maksimal log₂ 9 ≈ 3,17 bit (≈ 4,17 bit bila mengambil titik penuh) dan distribusinya tidak seragam. Pada implementasi nyata dengan P-256, Z berukuran 32 byte (~128 bit keamanan klasik), lalu HKDF-SHA256 mengubah Z menjadi K_enc (128/256-bit untuk AES-GCM) dan K_mac yang tampak acak seragam. Latihan: mengapa dua arah lalu lintas TLS (client-to-server dan server-to-client) harus mengambil irisan kunci berbeda dari fase Expand, bukan memakai satu kunci yang sama? Kunci: memakai kunci dan nonce yang sama pada kedua arah di AES-GCM/ChaCha20 akan menghancurkan kerahasiaan (nonce reuse).</p>
<h4>Batas Cakupan</h4>
  <p>Blueprint ini menjelaskan peran arsitektural KDF tanpa mengimplementasikan primitif SHA-256 atau HMAC secara penuh.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-11A; Lanjutan: B36-11C (pengikatan konteks protokol pada parameter info). Sumber: Krawczyk &amp; Eronen (2010), RFC 5869 Bagian 2 (Extract-and-Expand HKDF); NIST SP 800-56C Rev. 2 (2020), Bagian 4.</p>
</details>
<details>
<summary><h3>C. Pemisahan konteks</h3></summary>
<p><strong>Catatan:</strong> B36-11C — Pemisahan konteks: Pengikatan parameter konteks (label protokol, identitas pihak, transkrip, versi) ke dalam masukan `info` KDF untuk mencegah serangan cross-protocol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merancang parameter pemisahan konteks (`info`/`OtherInfo`) dalam KDF agar kunci sesi terikat pada protokol, tujuan, dan pasangan identitas tertentu.</p>
<h4>Poin bahasan</h4>
  <p>Isi `info`: string tujuan ('enc' vs 'auth'), ID pengirim/penerima, kunci publik A || B, hash transkrip handshake; pencegahan serangan refleksi dan unknown key-share.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Context separation adalah penyertaan data publik unik sesi (FixedInfo / info) ke masukan KDF: K = KDF(Z, salt, A || B || label_protokol).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Susun label domain eksplisit (mis. 'TLS 1.3 key' atau 'ECDH-AES256-v1'). 2) Sertakan kedua kunci publik (A, B) atau hash transkrip sesi ke dalam `info`. 3) Hasilkan kunci terpisah untuk tiap tujuan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada RFC 7748 (Bagian 6.1), catatan keamanan memperingatkan bahwa beberapa kunci publik yang berbeda secara aljabar (akibat faktor kofaktor 8) dapat menghasilkan shared secret yang sama; menyertakan A || B ke dalam input KDF mencegah serangan di mana penyerang menukar kunci publik tanpa mengubah Z. Latihan: bila aplikasi memakai Z yang sama untuk menurunkan kunci enkripsi dan kunci tanda tangan MAC memakai KDF tanpa label `info` berbeda, apa akibatnya? Kunci: kedua kunci akan identik, membuka celah serangan substitusi antar-primitif.</p>
<h4>Batas Cakupan</h4>
  <p>Format serialisasi `FixedInfo` mengikuti standar protokol masing-masing (mis. TLS 1.3 RFC 8446 atau SP 800-56C).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-11B; Lanjutan: B36-11D (pemisahan tahap kesepakatan kunci dan enkripsi). Sumber: Krawczyk &amp; Eronen (2010), RFC 5869 Bagian 3.2 (parameter info); NIST SP 800-56C Rev. 2 (2020), Bagian 4.1 (FixedInfo).</p>
</details>
<details>
<summary><h3>D. Pemisahan kesepakatan kunci dan enkripsi</h3></summary>
<p><strong>Catatan:</strong> B36-11D — Pemisahan kesepakatan kunci dan enkripsi: Prinsip desain modular yang memisahkan lapisan kesepakatan kunci (ECDH + KDF) dari lapisan enkripsi terautentikasi (AEAD).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memisahkan tanggung jawab antara kesepakatan kunci kurva elips dan skema enkripsi simetris sehingga tidak terjadi penyalahgunaan titik kurva sebagai ciphertext.</p>
<h4>Poin bahasan</h4>
  <p>Mengapa titik kurva tidak dipakai mengenkripsi pesan panjang (beda dengan ElGamal kurva elips klasik); arsitektur hybrid encryption (ECIES / HPKE RFC 9180); pemisahan siklus hidup kunci.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Hybrid encryption memadukan KEM/key-agreement asimetris (ECDH + KDF) untuk menghasilkan kunci sesi simetris K, dan AEAD (mis. AES-GCM) untuk mengenkripsi payload.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Lapisan Asimetris: (A, K) ← KeyAgreement_Encapsulate(B_pub). 2) Lapisan Simetris: (C, tag) ← AEAD_Encrypt(K, nonce, plaintext, AAD). 3) Kirim (A, C, tag).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika pesan 10 MB dienkripsi memakai pemetaan langsung ke titik E(𝔽_p), diperlukan ribuan penyandian pesan-ke-titik (Koblitz encoding) dan ratusan ribu perkalian skalar. Dengan pemisahan ECDH + HKDF + AES-GCM, hanya butuh 1 operasi ECDH untuk menurunkan K lalu enkripsi simetris berkecepatan tinggi. Latihan: dalam arsitektur ECIES/HPKE, komponen mana yang menjamin integritas pesan (ciphertext), ECDH atau AEAD? Kunci: tag autentikasi pada lapisan AEAD (bersama KDF yang mengikat kunci publik).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas detail internal mode AEAD (GCM/Poly1305) maupun standar penuh HPKE RFC 9180.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-11C; Lanjutan: B36-11E (batas panduan rekayasa KDF). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.8–5.9 (key-confirmation &amp; AEAD); Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>E. Batas panduan rekayasa</h3></summary>
<p><strong>Catatan:</strong> B36-11E — Batas panduan rekayasa: Batasan antara teori aljabar kurva elips dan keputusan rekayasa implementasi KDF di pustaka produksi (seperti OpenSSL atau pyca/cryptography).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi elemen-elemen rekayasa KDF yang berada di luar model grup kurva elips dan wajib mengikuti spesifikasi standar aktif.</p>
<h4>Poin bahasan</h4>
  <p>Pemilihan hash (SHA-256 vs SHA-384 menyesuaikan tingkat keamanan kurva); manajemen zeroization memori Z; perbedaan API pustaka kriptografi; audit kesesuaian standar.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas panduan rekayasa memisahkan jaminan kebenaran matematis (S_A = S_B) dari jaminan implementasi aman (keamanan memori, pemilihan hash, dan kepatuhan FIPS/RFC).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Padankan kekuatan hash KDF dengan kurva (mis. SHA-256 untuk P-256/Curve25519; SHA-384 untuk P-384). 2) Gunakan pustaka teruji alih-alih menulis KDF sendiri. 3) Nolkan buffer Z segera sesudah derivasi kunci.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dokumentasi pustaka seperti `pyca/cryptography` mewajibkan pemanggilan `HKDF` pada hasil `private_key.exchange(ECDH(), peer_public_key)` dan melarang pemakaian langsung byte keluaran `exchange()` sebagai kunci cipher. Latihan: mengapa memakai HKDF-SHA256 dengan kurva P-521 (~256-bit keamanan) bisa menurunkan kekuatan efektif jika hash-nya kurang kuat terhadap pembangkitan kunci 256-bit? Kunci: untuk tingkat keamanan di atas 128-bit (seperti P-384 atau P-521), SP 800-56A/C mensyaratkan fungsi hash berkapasitas lebih tinggi (SHA-384 atau SHA-512) agar tidak menjadi bottleneck entropi.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi API spesifik bahasa pemrograman tertentu secara mendalam.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-11D; Lanjutan: B36-12A (model ancaman autentikasi ECDH). Sumber: NIST SP 800-56C Rev. 2 (2020), Bagian 4 (pemilihan fungsi hash &amp; panduan rekayasa KDF); NIST SP 800-56A Rev. 3 (2018), Bagian 5.8.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Autentikasi dan batas ECDH</h2></summary>
<p><strong>Catatan:</strong> ECDH tanpa autentikasi tidak mengikat titik publik yang diterima ke identitas peer; skema lengkap membutuhkan pengikatan identitas, konfirmasi kunci, dan manajemen kunci efemeral untuk forward secrecy. Batas bab: analisis handshake jaringan TLS lengkap dan PKI/sertifikat X.509 dibahas pada tingkat model kriptografis, bukan spesifikasi paket jaringan. Rujukan: NIST SP 800-56A Rev. 3 (2018), Bagian 6; Hankerson et al. (2004), Bagian 4.5–4.6.</p>
<details>
<summary><h3>A. Pihak yang memiliki skalar</h3></summary>
<p><strong>Catatan:</strong> B36-12A — Pihak yang memiliki skalar: Analisis kepemilikan pengetahuan skalar privat: persamaan S = aB hanya membuktikan salah satu pihak tahu a atau b, tanpa jaminan siapa pemilik B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan pihak yang benar-benar mengetahui skalar rahasia dari pihak yang hanya meneruskan titik publik di jaringan.</p>
<h4>Poin bahasan</h4>
  <p>Asimetri pembuktian pengetahuan skalar; kemampuan siapa saja membangkitkan pasangan (m, mG) yang valid secara kurva; implikasi terhadap model penyerang.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kepemilikan skalar (proof of possession) adalah bukti bahwa suatu entitas menguasai nilai rahasia a yang berkorespondensi dengan A = aG.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Menerima titik A ∈ ⟨G⟩ yang valid tidak membuktikan pengirim tahu a (ia bisa menyalin A milik orang lain). 2) Bukti kepemilikan mensyaratkan operasi yang hanya bisa dilakukan oleh pemegang a (seperti tanda tangan atau konfirmasi MAC atas K).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, siapa pun dapat melihat A = (3, 1) di kanal terbuka lalu mengirim ulang A ke Bob sambil mengaku sebagai Alice, atau membuat titik baru M = 8G = (13, 7) dengan skalar m = 8 yang hanya diketahui penyerang. Bob tidak dapat membedakan apakah (13, 7) berasal dari Alice atau penyerang hanya dari koordinat titiknya. Latihan: jika penyerang mengirim ulang A milik Alice kepada Bob, apakah penyerang bisa membaca pesan terenkripsi yang memakai S = bA? Kunci: tidak, karena penyerang tidak mengetahui skalar a maupun b sehingga tidak bisa menghitung abG.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol Zero-Knowledge Proof of Knowledge (seperti Schnorr PoK) secara formal.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-11E; Lanjutan: B36-12B (pengikatan identitas dengan titik publik). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 6; Hankerson et al. (2004), Bagian 4.5–4.6.</p>
</details>
<details>
<summary><h3>B. Pengikatan identitas dan titik publik</h3></summary>
<p><strong>Catatan:</strong> B36-12B — Pengikatan identitas dan titik publik: Mekanisme pengikatan kriptografis antara identitas entitas (ID_A, ID_B) dengan titik publik (A, B) melalui tanda tangan digital atau sertifikat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merancang pengikatan (binding) antara identitas peer dan titik publik ECDH untuk menutup celah penyamaran titik.</p>
<h4>Poin bahasan</h4>
  <p>Dua pola binding: (1) kunci statis tersertifikasi CA, (2) kunci efemeral A_eph ditandatangani dengan kunci identitas ECDSA/EdDSA; konfirmasi kunci (key confirmation) via MAC.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Identity-to-point binding adalah hubungan terverifikasi (ID_A, A) yang disahkan oleh otoritas tepercaya (PKI) atau kunci autentikasi jangka panjang milik A.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk ECDHE terautentikasi: pengirim membangkitkan A_eph = aG dan menandatangani σ = Sign(d_id, A_eph || konteks_sesi). 2) Penerima memverifikasi Verify(Q_id_tersertifikasi, A_eph || konteks_sesi, σ) sebelum menghitung a_B · A_eph.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, jika Alice hanya mengirim A = (3, 1), titik itu anonim. Namun jika sertifikat mengikat Q_id_Alice dan Alice menandatangani pasangan (A = (3, 1), ID_Bob, nonce_sesi), maka Bob yakin (3, 1) benar berasal dari sesi segar milik Alice. Latihan: mengapa tanda tangan harus mencakup nonce sesi atau B_eph (bukan hanya A_eph saja)? Kunci: jika σ hanya menandatangani A_eph tanpa konteks sesi, penyerang dapat memutar ulang (replay) pasangan (A_eph, σ) pada sesi lain.</p>
<h4>Batas Cakupan</h4>
  <p>Manajemen pencabutan sertifikat (CRL/OCSP) dan kepercayaan CA berada di luar cakupan blueprint matematika ini.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-12A; Lanjutan: B36-12C (serangan Man-in-the-Middle bila binding absen). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 6.2.2 (skema dengan jaminan kepemilikan); Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>C. MITM sebagai batas model</h3></summary>
<p><strong>Catatan:</strong> B36-12C — MITM sebagai batas model: Konstruksi eksplisit serangan Man-in-the-Middle (MITM) pada ECDH tanpa autentikasi beserta dua rahasia terpisah S_AM dan S_MB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memodelkan serangan MITM pada ECDH polos dan menunjukkan mengapa kedua korban gagal mendeteksi manipulasi tanpa autentikasi.</p>
<h4>Poin bahasan</h4>
  <p>Intersepsi A dan B oleh penyerang Mallory dengan kunci (m, M = mG); Alice menghitung S_AM = amG sedangkan Bob menghitung S_MB = bmG; kemampuan Mallory mendekripsi, membaca, dan mengenkripsi ulang lalu lintas.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Serangan MITM pada ECDH terjadi ketika penyerang aktif M menyisipkan M_pub = mG di antara Alice dan Bob sehingga membentuk dua kanal terpisah: K_AM dan K_MB.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Alice kirim A → Mallory tahan A, kirim M_pub = mG ke Bob. 2) Bob kirim B → Mallory tahan B, kirim M_pub ke Alice. 3) Alice hitung S_AM = aM_pub = amG; Bob hitung S_MB = bM_pub = bmG; Mallory hitung keduanya via mA dan mB.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan a = 4 (A = (3, 1)), b = 15 (B = (3, 16)), dan penyerang memilih m = 2 (M = 2G = (6, 3)): Alice menghitung 4M = 8G = (13, 7) dan Bob menghitung 15M = 30G = 11G = (13, 10). Mallory menghitung 2A = 8G = (13, 7) dan 2B = 30G = 11G = (13, 10), sehingga memegang kedua kunci! Latihan: pada contoh tersebut, apakah nilai S_AM sama dengan S_MB? Kunci: tidak, S_AM = (13, 7) dan S_MB = (13, 10), sehingga Alice dan Bob sebenarnya tidak pernah berbagi titik yang sama.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis MITM dibatasi pada level primitif pertukaran kunci; mitigasi tingkat aplikasi (mis. TOFU, Certificate Pinning) dirujuk ke keamanan jaringan.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-12B; Lanjutan: B36-12D (perbandingan kunci efemeral vs statis). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2 (validasi dan pengikatan kunci); Hankerson et al. (2004), Bagian 4.6.</p>
<h4>Kesalahan umum</h4>
  <p>Menganggap kriptografi kurva elips secara otomatis kebal terhadap penyadapan aktif hanya karena ECDLP sulit.</p>
</details>
<details>
<summary><h3>D. Kunci efemeral versus kunci statis</h3></summary>
<p><strong>Catatan:</strong> B36-12D — Kunci efemeral versus kunci statis: Perbandingan arsitektur pertukaran kunci static-static, ephemeral-static, dan ephemeral-ephemeral (ECDHE) dari sisi keamanan dan kinerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membandingkan sifat keamanan ketiga mode kunci ECDH (SS, ES, EE) sesuai taksonomi NIST SP 800-56A Rev. 3.</p>
<h4>Poin bahasan</h4>
  <p>Mode C(0e, 2s) static-static (kunci bersama deterministik tetap); mode C(1e, 2s) / C(1e, 1s) ephemeral-static; mode C(2e, 0s) ephemeral-ephemeral (ECDHE + tanda tangan terpisah).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci statis dipakai berulang lintas sesi (jangka panjang), sedangkan kunci efemeral dibangkitkan baru untuk satu sesi tunggal dan dimusnahkan setelahnya.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) SS: S = a_stat · b_stat · G (sama di semua sesi; butuh nonce di KDF). 2) ES: S = a_eph · b_stat · G (berubah tiap sesi, namun bocor jika b_stat dicuri). 3) EE (ECDHE): S = a_eph · b_eph · G (kunci sesi tetap aman meski kunci identitas bocor).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada TLS 1.2 RSA atau ECDH statis, kebocoran kunci privat server memungkinkan dekripsi seluruh rekaman lalu lintas lampau ('harvest now, decrypt later' secara klasik). Sebaliknya, pada TLS 1.3 yang mewajibkan ECDHE (mode C(2e, 0s) dengan a_eph, b_eph baru), kunci identitas server hanya dipakai menandatangani transkrip, bukan membentuk S. Latihan: klasifikasikan mode ECDH yang memakai kunci publik statis penerima terenkripsi satu arah (seperti ECIES pada email/file) ke dalam kategori SP 800-56A. Kunci: termasuk kategori 1e, 1s (satu kunci efemeral pengirim dan satu kunci statis penerima).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas mode MQV atau HMQV secara mendetail.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-12C; Lanjutan: B36-12E (syarat klaim forward secrecy). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 6.1 (skema C(2e, 0s) vs C(0e, 2s)); Hankerson et al. (2004), Bagian 4.5.</p>
</details>
<details>
<summary><h3>E. Syarat klaim forward secrecy</h3></summary>
<p><strong>Catatan:</strong> B36-12E — Syarat klaim forward secrecy: Kondisi ketat yang harus dipenuhi agar protokol berhak mengeklaim Perfect Forward Secrecy (PFS): keacakan efemeral, penghapusan memori, dan pemisahan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merumuskan syarat-syarat perlu agar skema berbasis ECDH benar-benar memberikan jaminan forward secrecy pasca-kompromi kunci jangka panjang.</p>
<h4>Poin bahasan</h4>
  <p>Syarat 1: kedua pihak memakai skalar efemeral sejati (ECDHE); Syarat 2: penghapusan aman (zeroization) a_eph, b_eph, Z, dan kunci sesi setelah sesi berakhir; Syarat 3: tidak memakai session ticket key statis yang membocorkan rahasia sesi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Forward secrecy adalah sifat bahwa kompromi seluruh kunci jangka panjang (kunci tanda tangan identitas/sertifikat) di masa depan tidak membuka rahasia sesi masa lalu.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kedua pihak memilih a_eph, b_eph secara acak dan independen dari kunci statis. 2) Nolkan a_eph, b_eph, S, dan KDF PRK begitu kunci sesi selesai dipakai. 3) Verifikasi tidak ada mekanisme pemulihan kunci sesi berbasis kunci statis.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh E/𝔽₁₇, jika setelah sesi dengan a_eph = 6 dan b_eph = 18 berakhir, kunci identitas ECDSA Alice (d_id = 7) bocor, penyerang tetap tidak dapat menurunkan S = (16, 4) karena d_id tidak ikut membentuk S dan (6, 18) sudah dihapus dari RAM. Sebaliknya, jika salah satu pihak memakai kunci statis (ES) tanpa rotasi cepat, PFS tidak terpenuhi. Latihan: mengapa penggunaan TLS Session Ticket dengan satu kunci tiket statis tahunan dapat merusak forward secrecy yang sudah diberikan ECDHE? Kunci: siapa pun yang mencuri kunci tiket statis tersebut dapat mendekripsi kembali seluruh sesi lampau yang memakai tiket itu.</p>
<h4>Batas Cakupan</h4>
  <p>PFS melindungi dari kompromi kunci jangka panjang secara klasik; terhadap musuh kuantum di masa depan yang merekam ciphertext hari ini, ECDHE tetap tidak kebal.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-12D; Lanjutan: B36-13A (model tanda tangan digital ECDSA). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 6.1.2 (penghapusan kunci efemeral dan forward secrecy); Hankerson et al. (2004), Bagian 4.5–4.6.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: ECDSA sebagai model tanda tangan</h2></summary>
<p><strong>Catatan:</strong> Model ECDSA bekerja pada subgrup berorde prima n menggunakan kunci privat d ∈ [1, n−1], titik publik Q = dG, perwakilan hash pesan z, nonce efemeral k ∈ [1, n−1], komponen r = x(kG) mod n, dan s = k⁻¹(z + rd) mod n. Batas bab: rumus toy mengasumsikan r ≠ 0 dan s ≠ 0 serta invers modular ada; detail pengodean DER ASN.1 dan pembangkitan nonce RFC 6979 dibahas pada Bab 16. Rujukan: NIST FIPS 186-5 (2023); Hankerson et al. (2004), Bagian 4.4.</p>
<details>
<summary><h3>A. Titik publik Q</h3></summary>
<p><strong>Catatan:</strong> B36-13A — Titik publik Q: Pembentukan pasangan kunci penandatanganan ECDSA (d, Q = dG) dan keharusan d ∈ [1, n−1] dengan Q ≠ O.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membentuk pasangan kunci ECDSA (d, Q) pada subgrup berorde prima n dan memverifikasi validitas Q terhadap identitas O.</p>
<h4>Poin bahasan</h4>
  <p>Pemilihan skalar privat acak seragam d ∈ [1, n−1]; komputasi titik verifikasi publik Q = dG; larangan d ≡ 0 (mod n) yang menghasilkan Q = O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci privat ECDSA d ∈ {1, ..., n−1}; kunci publik ECDSA Q = dG ∈ ⟨G⟩ \ {O}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih d ∈_R [1, n−1]. 2) Hitung Q ← dG via double-and-add. 3) Tolak jika Q = O dan ulangi pemilihan d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ dengan G = (5, 1) dan n = 19, misalkan penanda tangan memilih d = 7 ∈ [1, 18]. Maka kunci publiknya adalah Q = 7G = (0, 6) ≠ O. Latihan: hitung kunci publik Q apabila penanda tangan memilih d = 14 pada E/𝔽₁₇. Kunci: Q = 14G = (9, 1).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpanan aman kunci privat pada HSM atau pengodean PKCS#8.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-12E; Lanjutan: B36-13B (konversi hash pesan menjadi skalar z). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Bagian 4.4.</p>
</details>
<details>
<summary><h3>B. Representasi skalar z</h3></summary>
<p><strong>Catatan:</strong> B36-13B — Representasi skalar z: Penurunan skalar pesan z dari fungsi hash kriptografis H(m) menurut aturan pemotongan bit teratas di NIST FIPS 186-5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengonversi keluaran hash biner H(m) menjadi bilangan bulat representatif z ∈ [0, n−1] sesuai standar ECDSA.</p>
<h4>Poin bahasan</h4>
  <p>Penggunaan hash kriptografis (SHA-256/SHA-384); pengambilan ⌈log₂ n⌉ bit paling kiri jika panjang hash &gt; bit-length(n); mengapa nilai z = 0 tetap sah secara aljabar tetapi berisiko jika hash lemah.</p>
<h4>Definisi &amp; notasi</h4>
  <p>z adalah bilangan bulat yang dibentuk dari min(L_H, ⌈log₂ n⌉) bit paling kiri (big-endian) dari H(m), dengan L_H panjang bit keluaran hash.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung e = H(m). 2) Ambil ⌈log₂ n⌉ bit teratas dari e lalu ubah ke integer z. 3) Pada model toy, z diberikan langsung sebagai residu di ℤ_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kurva contoh E/𝔽₁₇ (n = 19), contoh penandatanganan memakai z = 15 ∈ [0, 18]. Misalnya, jika keluaran hash biner H(m) diawali bit 01111010₂ (8 bit) dan orde subgrup n = 19 memiliki panjang ⌈log₂ 19⌉ = 5 bit, maka 5 bit paling kiri adalah 01111₂ = 0·16 + 1·8 + 1·4 + 1·2 + 1·1 = 15 ∈ [0, 18], sehingga z = 15. Pada P-256 (⌈log₂ n⌉ = 256) dengan SHA-512 (512 bit), hanya 256 bit paling kiri dari SHA-512(m) yang diambil sebagai z. Latihan: mengapa ECDSA tidak menandatangani pesan mentah m tanpa hash H(m)? Kunci: pesan mentah panjangnya bervariasi dan tanpa fungsi hash tahan-kolisi penyerang dapat memalsukan pesan baru yang mereduksi ke nilai z yang sama.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas varian pre-hash HashEdDSA maupun pembatasan panjang pesan maksimum pada SHA-2.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13A; Lanjutan: B36-13C (pemilihan dan komputasi titik nonce kG). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4.</p>
</details>
<details>
<summary><h3>C. Titik nonce kG</h3></summary>
<p><strong>Catatan:</strong> B36-13C — Titik nonce kG: Pembangkitan skalar efemeral rahasia k ∈ [1, n−1] dan komputasi titik acak sementara R = kG = (x_R, y_R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung titik sementara R = kG untuk satu operasi tanda tangan dan mengekstrak koordinat absisnya.</p>
<h4>Poin bahasan</h4>
  <p>Kerahasiaan mutlak nonce k (setara kerahasiaan d); komputasi R = kG = (x_R, y_R); syarat k ∈ [1, n−1] agar k⁻¹ mod n ada.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Nonce k ∈ {1, ..., n−1} adalah skalar sekali pakai; titik nonce R = kG = (x_R, y_R) ∈ ⟨G⟩ \ {O}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan k ∈ [1, n−1] yang tidak terprediksi dan unik untuk tiap tanda tangan. 2) Hitung R = (x_R, y_R) ← kG. 3) Hitung k⁻¹ mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), jika dipilih nonce k = 1, maka R = 1G = (5, 1), sehingga x_R = 5 dan k⁻¹ = 1. Jika dipilih k = 3, maka R = 3G = (10, 6), sehingga x_R = 10 dan k⁻¹ ≡ 13 (mod 19). Latihan: untuk nonce k = 5 pada E/𝔽₁₇, tentukan titik R dan nilai k⁻¹ mod 19. Kunci: R = 5G = (9, 16) dan 5⁻¹ ≡ 4 (mod 19) karena 5·4 = 20 ≡ 1 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Pembangkitan k secara deterministik berbasis HMAC-DRBG (RFC 6979) dibahas di Bab 16; di sini k dimodelkan sebagai masukan skalar yang valid.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13B; Lanjutan: B36-13D (perhitungan komponen r dan s). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Bagian 4.4.</p>
</details>
<details>
<summary><h3>D. Komponen r dan s</h3></summary>
<p><strong>Catatan:</strong> B36-13D — Komponen r dan s: Perhitungan pasangan tanda tangan (r, s) melalui r = x_R mod n dan s = k⁻¹(z + rd) mod n serta makna setiap variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung komponen tanda tangan ECDSA (r, s) secara tepat dari (d, z, k, R) dan memverifikasi bahwa keduanya tak nol.</p>
<h4>Poin bahasan</h4>
  <p>Reduksi koordinat x_R dari 𝔽_p ke ℤ_n untuk membentuk r; persamaan linear mod n untuk s; syarat r ≠ 0 dan s ≠ 0.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Tanda tangan ECDSA adalah pasangan (r, s) ∈ [1, n−1]² dengan r = x(kG) mod n dan s = k⁻¹(z + r·d) mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) r ← x_R mod n; jika r = 0, pilih k baru. 2) s ← (k⁻¹ · (z + r·d)) mod n; jika s = 0, pilih k baru. 3) Keluarkan (r, s).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19) dengan d = 7, z = 15, dan k = 1 (R = (5, 1)): r = 5 mod 19 = 5, lalu s = 1⁻¹ · (15 + 5·7) mod 19 = 50 mod 19 = 12. Kedua komponen r = 5 dan s = 12 berada di [1, 18]. Latihan: hitung (r, s) untuk d = 7, z = 4, dan k = 3 (R = (10, 6), 3⁻¹ ≡ 13 mod 19). Kunci: r = 10; s = 13·(4 + 10·7) mod 19 = 13·74 ≡ 13·17 = 221 ≡ 12 (mod 19), sehingga (r, s) = (10, 12).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas normalisasi low-S (s ≤ n/2) yang digunakan pada beberapa protokol blockchain untuk mencegah signature malleability.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13C; Lanjutan: B36-13E (batas model tanda tangan). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Bagian 4.4.</p>
</details>
<details>
<summary><h3>E. Batas model tanda tangan</h3></summary>
<p><strong>Catatan:</strong> B36-13E — Batas model tanda tangan: Perbedaan antara model matematis ECDSA (r, s) dengan skema tanda tangan kurva elips lain (EdDSA / Schnorr) serta masalah malleability.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi batasan model aljabar ECDSA murni, termasuk signature malleability (r, −s mod n) dan ketergantungan pada keacakan k.</p>
<h4>Poin bahasan</h4>
  <p>Simetri (r, s) dan (r, n − s) yang keduanya valid untuk pesan yang sama; kebutuhan inversi modular mod n saat signing dan verifying; perbandingan singkat dengan EdDSA (RFC 8032).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Signature malleability berarti pihak ketiga tanpa d dapat mengubah tanda tangan valid (r, s) menjadi (r, n − s) yang juga lolos verifikasi untuk pesan m yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah (r, n − s) menghasilkan titik verifikasi yang sama dengan tanda berlawanan pada X (absisnya tetap x_X = r). 2) Jika protokol melarang malleability, terapkan aturan s ≤ ⌊n/2⌋ atau gunakan Ed25519.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh B36-13D dengan (r, s) = (5, 12) mod 19, pasangan (5, 19 − 12) = (5, 7) secara aljabar memberikan titik verifikasi −R = (5, 16) yang memiliki koordinat x sama persis yaitu 5! Jadi (5, 7) juga lolos persamaan verifikasi ECDSA. Latihan: sebutkan pasangan malleable dari (r, s) = (10, 12) mod 19. Kunci: (10, 19 − 12) = (10, 7).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi penuh EdDSA/Ed25519 (RFC 8032), hanya memposisikannya sebagai pembanding batas model ECDSA.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13D; Lanjutan: B36-13F (pengecekan rentang dan nilai nol r, s). Sumber: Josefsson &amp; Liusvaara (2017), RFC 8032.</p>
</details>
<details>
<summary><h3>F. Rentang dan nilai nol r,s pada model ECDSA</h3></summary>
<p><strong>Catatan:</strong> B36-13F — Rentang dan nilai nol r,s pada model ECDSA: Alasan matematis mengapa r = 0 dan s = 0 wajib ditolak baik saat penandatanganan maupun verifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan keruntuhan keamanan dan kegagalan verifikasi jika r ≡ 0 (mod n) atau s ≡ 0 (mod n) dibiarkan lolos.</p>
<h4>Poin bahasan</h4>
  <p>Jika r = 0: suku rd hilang dari s = k⁻¹z, membuka pemulihan k = z·s⁻¹ tanpa d dan tanda tangan palsu; jika s = 0: invers s⁻¹ mod n tidak ada sehingga verifikasi runtuh; cek batas 1 ≤ r, s ≤ n − 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat rentang wajib ECDSA: r ∈ [1, n−1] dan s ∈ [1, n−1]; nilai 0 atau ≥ n adalah tidak sah.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Saat signing: jika r == 0 atau s == 0, buang k dan ulangi dengan k baru. 2) Saat verifying: tolak segera jika r &lt; 1, r ≥ n, s &lt; 1, atau s ≥ n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), bayangkan pesan memiliki z = 19 − rd (mod 19), misalnya dengan d = 7, r = 5, dan z = 3: maka z + rd = 3 + 35 = 38 ≡ 0 (mod 19) ⇒ s = 0! Jika s = 0 tidak ditolak, verifikasi tidak dapat menghitung s⁻¹ mod 19. Sebaliknya, bila r = 0 diterima, maka s = k⁻¹z membocorkan k = z·s⁻¹ mod n secara langsung (lalu jika r = 0 pada verifikasi, u₂ = r·s⁻¹ = 0 membuat kunci publik Q terabaikan total!). Latihan: bila d = 7, k = 1 (r = 5), nilai z ∈ [0, 18] berapa yang memaksa s = 0 sehingga k = 1 harus diganti? Kunci: z ≡ −5·7 = −35 ≡ 3 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Fokus pada pengecekan batas skalar r, s; validasi titik Q dan encoding ASN.1 DER dibahas di Bab 14 dan Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13E; Lanjutan: B36-14A (invers s pada verifikasi ECDSA). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Bagian 4.4.</p>
<h4>Kesalahan umum</h4>
  <p>Hanya memeriksa r != 0 tanpa memeriksa batas atas r &lt; n, sehingga menerima r' = r + n yang kongruen mod n.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pemeriksaan tanda tangan ECDSA</h2></summary>
<p><strong>Catatan:</strong> Verifikasi ECDSA menguji rentang (r, s), menghitung w = s⁻¹ mod n, dua skalar u₁ = zw mod n dan u₂ = rw mod n, titik X = u₁G + u₂Q, lalu membandingkan x(X) mod n == r. Batas bab: uji persamaan toy ini tidak menggantikan validasi kunci publik/sertifikat maupun parsing canonical DER ASN.1. Rujukan: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Algoritma 4.30.</p>
<details>
<summary><h3>A. Invers s</h3></summary>
<p><strong>Catatan:</strong> B36-14A — Invers s: Langkah pertama aritmetika verifikasi ECDSA: memvalidasi 1 ≤ r, s &lt; n dan menghitung w = s⁻¹ mod n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung invers modular w = s⁻¹ mod n sebagai pengganti pembagian oleh s dalam persamaan verifikasi ECDSA.</p>
<h4>Poin bahasan</h4>
  <p>Validasi prasyarat 1 ≤ r ≤ n−1 dan 1 ≤ s ≤ n−1; perhitungan w = s⁻¹ mod n; penolakan segera bila gcd(s, n) ≠ 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>w = s⁻¹ mod n ∈ {1, ..., n−1} sehingga s·w ≡ 1 (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan 1 ≤ r &lt; n dan 1 ≤ s &lt; n. 2) Hitung w ← s⁻¹ mod n via algoritma Euklides diperluas. 3) Verifikasi (s · w) mod n == 1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada verifikasi toy di E/𝔽₁₇ (n = 19) dengan tanda tangan (r, s) = (5, 16): keduanya berada di [1, 18]. Invers dari s = 16 modulo 19 adalah w = 6 karena 16 · 6 = 96 = 5·19 + 1 ≡ 1 (mod 19). Latihan: hitung w = s⁻¹ mod 19 untuk tanda tangan (r, s) = (5, 12) dari Bab 13. Kunci: w = 8 karena 12 · 8 = 96 ≡ 1 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Mengasumsikan n prima (sehingga semua 1 ≤ s &lt; n mempunyai invers); jika n bukan prima dalam domain rusak, verifikasi harus gagal.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-13F; Lanjutan: B36-14B (perhitungan dua skalar u₁ dan u₂). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4; Hankerson et al. (2004), Algoritma 4.30.</p>
</details>
<details>
<summary><h3>B. Dua skalar pada verifikasi</h3></summary>
<p><strong>Catatan:</strong> B36-14B — Dua skalar pada verifikasi: Penurunan dan perhitungan skalar verifikasi u₁ = zw mod n dan u₂ = rw mod n dari persamaan s = k⁻¹(z + rd).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menurunkan ekspresi u₁ dan u₂ secara aljabar dan menghitung keduanya dengan benar modulo n.</p>
<h4>Poin bahasan</h4>
  <p>Penyusunan ulang s = k⁻¹(z + rd) ⇒ k ≡ s⁻¹z + s⁻¹rd = u₁ + u₂d (mod n); perhitungan u₁ = (z·w) mod n dan u₂ = (r·w) mod n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>u₁ = (z · w) mod n dan u₂ = (r · w) mod n, dengan w = s⁻¹ mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung u₁ ← (z · w) mod n. 2) Hitung u₂ ← (r · w) mod n. 3) Reduksi keduanya ke [0, n−1].</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh verifikasi z = 0, (r, s) = (5, 16), w = 6 (mod 19): u₁ = (0 · 6) mod 19 = 0 dan u₂ = (5 · 6) mod 19 = 30 mod 19 = 11. Untuk pasangan dari Bab 13 (z = 15, (r, s) = (5, 12), w = 8): u₁ = 15·8 = 120 ≡ 6 (mod 19) dan u₂ = 5·8 = 40 ≡ 2 (mod 19). Latihan: hitung u₁ dan u₂ untuk z = 4, (r, s) = (10, 12) mod 19 (w = 8). Kunci: u₁ = 32 mod 19 = 13; u₂ = 80 mod 19 = 4.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Shamir's simultaneous multiple point multiplication untuk mempercepat u₁G + u₂Q.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-14A; Lanjutan: B36-14C (perhitungan titik verifikasi X = u₁G + u₂Q). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4.2 (perhitungan u₁ dan u₂); Hankerson et al. (2004), Algoritma 4.30.</p>
</details>
<details>
<summary><h3>C. Titik X hasil verifikasi</h3></summary>
<p><strong>Catatan:</strong> B36-14C — Titik X hasil verifikasi: Komputasi kombinasi linier titik X = u₁G + u₂Q dan penanganan wajib kasus X = O.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung titik X = u₁G + u₂Q pada grup kurva elips dan menjelaskan mengapa X = O harus langsung ditolak.</p>
<h4>Poin bahasan</h4>
  <p>Substitusi Q = dG memberi X = (u₁ + u₂d)G = kG bila tanda tangan sah; penanganan saat u₁ = 0; penolakan mutlak jika X = O (tidak punya koordinat afin).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik verifikasi X = u₁G ⊕ u₂Q ∈ ⟨G⟩; tanda tangan ditolak seketika apabila X = O.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P₁ ← u₁G (jika u₁ = 0 maka P₁ = O). 2) Hitung P₂ ← u₂Q. 3) Hitung X ← P₁ ⊕ P₂. 4) Jika X = O, kembalikan TOLAK.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh z = 0, Q = 7G = (0, 6), u₁ = 0, u₂ = 11: X = 0G + 11Q = 11·(7G) = 77G = 1G = (5, 1) ≠ O (karena 77 ≡ 1 mod 19). Pada contoh z = 15, u₁ = 6, u₂ = 2: X = 6G + 2Q = (16, 13) + 14G = (16, 13) + (9, 1) = 1G = (5, 1) ≠ O! Latihan: hitung X = 13G + 4Q untuk Q = (0, 6) pada latihan B36-14B. Kunci: 13G = (16, 4) dan 4Q = 28G = 9G = (7, 6); jumlahnya 13G + 9G = 22G = 3G = (10, 6).</p>
<h4>Batas Cakupan</h4>
  <p>Mengasumsikan Q sudah divalidasi sebelumnya sebagai titik valid di ⟨G⟩ \ {O}.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-14B; Lanjutan: B36-14D (perbandingan koordinat x(X) mod n == r). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4.2 (titik verifikasi X dan penolakan X = O); Hankerson et al. (2004), Algoritma 4.30.</p>
</details>
<details>
<summary><h3>D. Perbandingan modulo n</h3></summary>
<p><strong>Catatan:</strong> B36-14D — Perbandingan modulo n: Langkah penentu keputusan verifikasi: mereduksi koordinat x_X dari X = (x_X, y_X) modulo n dan membandingkannya dengan r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menyelesaikan keputusan TERIMA atau TOLAK pada verifikasi ECDSA melalui perbandingan v = x_X mod n == r.</p>
<h4>Poin bahasan</h4>
  <p>Reduksi v = x_X mod n (penting saat x_X ≥ n, ketika p &gt; n); perbandingan eksak v == r; mengapa koordinat y_X tidak dibandingkan dalam verifikasi ECDSA.</p>
<h4>Definisi &amp; notasi</h4>
  <p>v = x_X mod n; tanda tangan (r, s) dinyatakan SAH jika dan hanya jika X ≠ O dan v = r.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil x_X dari X = (x_X, y_X). 2) Hitung v ← x_X mod n. 3) Kembalikan TERIMA jika v == r, selain itu TOLAK.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh z = 0, X = (5, 1) memberikan v = 5 mod 19 = 5 == r, sehingga keputusan adalah TERIMA (status = SAH). Pada contoh latihan B36-14C, X = (10, 6) memberi v = 10 mod 19 = 10 == r, juga TERIMA. Latihan: bila X = (5, 1) tetap diperoleh tetapi r yang dikirim bernilai 6, apakah hasilnya? Kunci: v = 5 ≠ 6, sehingga TOLAK.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulihan kunci publik (public key recovery) dari (r, s, z, rec_id) yang dipakai pada beberapa sistem kripto.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-14C; Lanjutan: B36-14E (batas uji persamaan semata). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4.2 (reduksi x_X mod n dan perbandingan dengan r); Hankerson et al. (2004), Algoritma 4.30.</p>
<h4>Kesalahan umum</h4>
  <p>Lupa mereduksi x_X modulo n (langsung membandingkan x_X == r), yang gagal ketika p &gt; n dan x_X ≥ n.</p>
</details>
<details>
<summary><h3>E. Batas uji persamaan semata</h3></summary>
<p><strong>Catatan:</strong> B36-14E — Batas uji persamaan semata: Celah keamanan serius jika verifikator hanya mengecek v == r tanpa memvalidasi kunci publik Q, rentang (r, s), atau keutuhan parsing DER.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan serangan pemalsuan yang muncul apabila implementasi hanya memeriksa persamaan verifikasi tanpa validasi prasyarat lengkap.</p>
<h4>Poin bahasan</h4>
  <p>Bahaya melewatkan uji 1 ≤ r, s &lt; n (menerima r=0, s=0, atau kelebihan nilai); bahaya tidak memvalidasi Q (serangan titik O atau kunci publik jahat); ancaman BER vs strict DER (CVE malleability / psychic signature).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Equation-only test adalah verifikasi naif yang hanya menghitung v = x(u₁G + u₂Q) mod n == r tanpa validasi batas masukan, validasi Q, dan validasi format pengodean.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu validasi Q ≠ O, Q ∈ E(𝔽_p), dan nQ = O. 2) Selalu validasi 1 ≤ r, s &lt; n. 3) Wajibkan encoding DER kanonik sebelum mengekstrak (r, s).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada bug terkenal 'Psychic Signatures' (CVE-2022-21449 di Java), kegagalan memeriksa r != 0 dan s != 0 menyebabkan w = 0⁻¹ = 0, u₁ = 0, u₂ = 0, sehingga X = O (yang jika keliru direpresentasikan memiliki x = 0) menghasilkan 0 == r = 0 dan menerima tanda tangan (0, 0) untuk pesan apa pun! Latihan: mengapa menerima (r, s) = (r, s + 19) pada n = 19 merusak keunikan tanda tangan meski v == r tetap terpenuhi? Kunci: s = s_valid + n berada di luar [1, n−1] dan melanggar aturan kanonik standar FIPS 186-5.</p>
<h4>Batas Cakupan</h4>
  <p>Audit keamanan pustaka spesifik (seperti OpenSSL atau Java JCA) hanya dijadikan ilustrasi batas model.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-14D; Lanjutan: B36-15A (analisis keruntuhan keamanan saat nonce k dipakai ulang). Sumber: NIST FIPS 186-5 (2023).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Penggunaan ulang nonce dan pemulihan skalar kurva contoh</h2></summary>
<p><strong>Catatan:</strong> Jika dua pesan berbeda (z₁ ≠ z₂) ditandatangani dengan kunci privat d yang sama dan nonce k yang sama (sehingga r identik), sistem dua persamaan linear modulo n memungkinkan pemulihan eksak k dan kunci privat d dalam beberapa langkah aljabar. Batas bab: demonstrasi aljabar toy pada E/𝔽₁₇ dengan asumsi invers (s₁ − s₂)⁻¹ mod n dan r⁻¹ mod n ada. Rujukan: Hankerson et al. (2004), Bagian 4.4; Pornin (2013), RFC 6979 Bagian 1.</p>
<details>
<summary><h3>A. Dua persamaan tanda tangan</h3></summary>
<p><strong>Catatan:</strong> B36-15A — Dua persamaan tanda tangan: Pembentukan sistem dua persamaan kongruensi linear modulo n ketika nonce k yang sama dipakai pada dua hash berbeda z₁ dan z₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menuliskan sistem persamaan ECDSA untuk dua tanda tangan (r, s₁) dan (r, s₂) yang berbagi nilai r akibat penggunaan ulang nonce k.</p>
<h4>Poin bahasan</h4>
  <p>Identifikasi gejala r₁ = r₂ pada dua tanda tangan dari kunci publik Q yang sama; penulisan s₁k ≡ z₁ + rd (mod n) dan s₂k ≡ z₂ + rd (mod n); dua variabel tak diketahui (k, d).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dua tanda tangan atas z₁ ≠ z₂ memakai nonce k yang sama menghasilkan s₁·k ≡ z₁ + r·d (mod n) dan s₂·k ≡ z₂ + r·d (mod n) dengan r = x(kG) mod n yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa r₁ == r₂ == r dan z₁ ≢ z₂ (mod n). 2) Tulis ulang persamaan pertama: s₁k − rd ≡ z₁ (mod n). 3) Tulis ulang persamaan kedua: s₂k − rd ≡ z₂ (mod n).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), diberikan dua tanda tangan dari kunci yang sama: (z₁, r, s₁) = (4, 10, 12) dan (z₂, r, s₂) = (5, 10, 6). Karena r = 10 muncul identik di kedua tanda tangan dan z₁ ≠ z₂, sistem persamaannya adalah 12k − 10d ≡ 4 (mod 19) dan 6k − 10d ≡ 5 (mod 19). Latihan: tuliskan sistem dua persamaan modulo 19 jika (z₁, r, s₁) = (2, 5, 11) dan (z₂, r, s₂) = (9, 5, 4). Kunci: 11k − 5d ≡ 2 (mod 19) dan 4k − 5d ≡ 9 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Suku rd hanya identik apabila kedua tanda tangan dibuat dengan kunci privat d yang sama dan nonce k yang sama (atau k₁ = −k₂ yang juga memberi r sama).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-14E; Lanjutan: B36-15B (eliminasi variabel d untuk mencari k). Sumber: Hankerson et al. (2004), Bagian 4.4; Pornin (2013), RFC 6979 Bagian 1.</p>
</details>
<details>
<summary><h3>B. Eliminasi skalar privat</h3></summary>
<p><strong>Catatan:</strong> B36-15B — Eliminasi skalar privat: Pengurangan kedua persamaan kongruensi untuk mengeliminasi suku rd sehingga diperoleh persamaan tunggal bagi nonce k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengeliminasi kunci privat d dari sistem dua persamaan ECDSA dan menyatakan k secara eksplisit dalam (z₁, z₂, s₁, s₂).</p>
<h4>Poin bahasan</h4>
  <p>Pengurangan ruas-ke-ruas (s₁ − s₂)k ≡ (z₁ − z₂) (mod n); penyelesaian k ≡ (z₁ − z₂)(s₁ − s₂)⁻¹ (mod n); tidak bergantung pada nilai r maupun d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Rumus pemulihan nonce: k ≡ (z₁ − z₂) · (s₁ − s₂)⁻¹ (mod n) untuk s₁ ≢ s₂ (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Δz ← (z₁ − z₂) mod n. 2) Hitung Δs ← (s₁ − s₂) mod n. 3) Hitung k ← (Δz · Δs⁻¹) mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari contoh B36-15A dengan (z₁, z₂) = (4, 5) dan (s₁, s₂) = (12, 6) mod 19: Δz = (4 − 5) mod 19 = 18; Δs = (12 − 6) mod 19 = 6. Karena 6⁻¹ ≡ 16 (mod 19), diperoleh k = (18 · 16) mod 19 = 288 mod 19 = 3. Latihan: selesaikan k pada sistem latihan B36-15A ((z₁, z₂) = (2, 9), (s₁, s₂) = (11, 4) mod 19). Kunci: Δz = −7 ≡ 12, Δs = 7, 7⁻¹ ≡ 11 (mod 19), sehingga k ≡ 12 · 11 = 132 ≡ 18 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Jika tanda tangan kedua kebetulan memakai −k (bukan k) sehingga s₂ = (−k)⁻¹(z₂ + rd), maka penjumlahan (s₁ + s₂)k ≡ z₁ − z₂ yang dipakai, bukan pengurangan.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15A; Lanjutan: B36-15C (syarat eksistensi invers modular). Sumber: Hankerson et al. (2004), Bagian 4.4.1 (eliminasi d dari s₁ dan s₂); Pornin (2013), RFC 6979 Bagian 1.</p>
</details>
<details>
<summary><h3>C. Syarat invers</h3></summary>
<p><strong>Catatan:</strong> B36-15C — Syarat invers: Analisis kondisi aljabar agar (s₁ − s₂)⁻¹ mod n dan r⁻¹ mod n ada, serta apa maknanya bila salah satu pembagi bernilai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memeriksa syarat invertibilitas (s₁ − s₂) ≢ 0 (mod n) dan r ≢ 0 (mod n) sebelum melakukan pemulihan k dan d.</p>
<h4>Poin bahasan</h4>
  <p>Karena n prima, syarat invers ada cukup s₁ − s₂ ≠ 0 mod n dan r ≠ 0 mod n; kasus s₁ = s₂ terjadi hanya jika z₁ ≡ z₂ (pesan/hash sama) atau k gagal; pembandingan kondisi n komposit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat invertibilitas pada subgrup berorde prima n: gcd(s₁ − s₂, n) = 1 ⇔ s₁ ≢ s₂ (mod n), dan gcd(r, n) = 1 ⇔ r ≢ 0 (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji Δs = (s₁ − s₂) mod n ≠ 0. 2) Uji r mod n ≠ 0. 3) Hitung invers modular memakai Fermat (a^{n−2} mod n) atau Euklides diperluas.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh (z₁, z₂) = (4, 5), r = 10, (s₁, s₂) = (12, 6) mod 19: Δs = 6 ≠ 0 dan r = 10 ≠ 0, dengan gcd(6, 19) = 1 dan gcd(10, 19) = 1, sehingga 6⁻¹ = 16 dan 10⁻¹ = 2 keduanya terdefinisi. Bila kedua pesan menghasilkan z₁ = z₂, maka s₁ = s₂ dan Δs = 0 sehingga eliminasi tidak memberi informasi baru. Latihan: periksa apakah invers ada untuk (s₁, s₂) = (7, 12) dan r = 19 pada n = 19. Kunci: Δs = −5 ≡ 14 ≠ 0 (punya invers), tetapi r ≡ 0 (mod 19) tidak punya invers sehingga tanda tangan tidak sah.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemulihan kunci parsial (lattice/LLL) ketika hanya beberapa bit MSB/LSB nonce yang bocor tanpa nonce reuse penuh.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15B; Lanjutan: B36-15D (rekonstruksi kunci privat d setelah k ditemukan). Sumber: Hankerson et al. (2004), Bagian 4.4.1 (syarat s₁ − s₂ ≢ 0 mod n); Washington (2008), Bagian 6.4.</p>
</details>
<details>
<summary><h3>D. Rekonstruksi kurva contoh</h3></summary>
<p><strong>Catatan:</strong> B36-15D — Rekonstruksi kurva contoh: Substitusi balik nilai k yang telah dipulihkan ke salah satu persamaan tanda tangan untuk mendapatkan kunci privat d = r⁻¹(s₁k − z₁) mod n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung kunci privat d dari k yang telah dipulihkan dan memverifikasi bahwa dG tepat sama dengan kunci publik Q.</p>
<h4>Poin bahasan</h4>
  <p>Penyelesaian d ≡ r⁻¹(s₁k − z₁) (mod n); kesetaraan memakai persamaan pertama maupun kedua; verifikasi akhir dG == Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Rumus pemulihan kunci privat: d ≡ r⁻¹ · (s₁·k − z₁) (mod n) ≡ r⁻¹ · (s₂·k − z₂) (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil k dari B36-15B. 2) Hitung pembilang num ← (s₁·k − z₁) mod n. 3) Hitung d ← (r⁻¹ · num) mod n. 4) Pastikan dG == Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh B36-15B dengan k = 3, r = 10, s₁ = 12, z₁ = 4 (mod 19): s₁k − z₁ = 12·3 − 4 = 32 ≡ 13 (mod 19), dan 10⁻¹ ≡ 2 (mod 19), sehingga d = (2 · 13) mod 19 = 26 mod 19 = 7! Verifikasi kunci publik: 7G = (0, 6) = Q. Latihan: selesaikan d pada latihan B36-15B (z₁ = 2, r = 5, s₁ = 11, k = 18 mod 19). Kunci: 5⁻¹ ≡ 4 (mod 19); s₁k − z₁ = 11·18 − 2 = 196 ≡ 6 (mod 19); d ≡ 4 · 6 = 24 ≡ 5 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Demonstrasi ini memakai nilai toy n = 19, namun rumus aljabar d = r⁻¹(s₁k − z₁) mod n persis sama untuk kurva produksi 256-bit (seperti insiden PlayStation 3 tahun 2010 dan dompet Bitcoin).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15C; Lanjutan: B36-15E (batas generalisasi serangan nonce reuse). Sumber: NIST FIPS 186-5 (2023), Bagian 6.4.1; Hankerson et al. (2004), Bagian 4.4.1.</p>
</details>
<details>
<summary><h3>E. Batas generalisasi</h3></summary>
<p><strong>Catatan:</strong> B36-15E — Batas generalisasi: Klarifikasi ruang lingkup serangan nonce reuse: berlaku pada ECDSA/DSA, berbeda mekanismenya pada serangan bias nonce parsial atau skema EdDSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan pemulihan aljabar langsung akibat nonce identik dari teknik serangan kriptanalisis lanjut (lattice HNP) atau protokol lain.</p>
<h4>Poin bahasan</h4>
  <p>Pemulihan 2 persamaan hanya bekerja jika k persis sama (atau terkait linier diketahui); jika k berbeda tetapi punya bias beberapa bit, butuh puluhan tanda tangan + reduksi kisi LLL; pembandingan dengan Ed25519.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Generalisasi serangan nonce meliputi: (a) nonce reuse eksak (2 tanda tangan, O(1) aljabar), dan (b) biased/leaked nonce (Hidden Number Problem via kisi LLL).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek r₁ = r₂ untuk mendeteksi reuse eksak. 2) Jangan menganggap skema bebas bahaya hanya karena r₁ ≠ r₂: nonce yang dapat diprediksi (LCG/PRNG lemah) tetap membocorkan d lewat hubungan linier k₂ = ak₁ + b.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika dua tanda tangan di E/𝔽₁₇ memiliki r₁ ≠ r₂ (mis. k₁ = 3, k₂ = 4), metode pengurangan dua persamaan di B36-15B tidak langsung bisa mengeliminasi d karena k₁ dan k₂ tidak sama. Namun jika diketahui k₂ = k₁ + 1 (nonce inkremental), eliminasi tetap bisa memulihkan d! Latihan: mengapa pemakaian generator k berbasis waktu (timestamp detik) pada tanda tangan berkecepatan tinggi sangat rentan meski tidak selalu identik? Kunci: dua tanda tangan dalam detik yang sama memakai k identik, dan detik berurutan memberi k₂ = k₁ + Δ yang dapat ditebak atau diserang.</p>
<h4>Batas Cakupan</h4>
  <p>Algoritma reduksi basis kisi LLL/BKZ untuk Hidden Number Problem tidak diturunkan dalam buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15D; Lanjutan: B36-15F (uji substitusi ulang untuk memeriksa pemulihan nonce). Sumber: Pornin (2013), RFC 6979 Bagian 1.1 (risiko kebocoran parsial nonce); Hankerson et al. (2004), Bagian 4.4.</p>
</details>
<details>
<summary><h3>F. Substitusi ulang untuk memeriksa pemulihan nonce</h3></summary>
<p><strong>Catatan:</strong> B36-15F — Substitusi ulang untuk memeriksa pemulihan nonce: Prosedur pemeriksaan silang (residual check) terhadap (k, d) hasil pemulihan ke kedua persamaan tanda tangan dan titik R = kG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi kebenaran pasangan (k, d) yang dipulihkan dengan menghitung ulang r, s₁, s₂ dan residu nol pada kedua persamaan.</p>
<h4>Poin bahasan</h4>
  <p>Uji x(kG) mod n == r; uji residu (s₁k − z₁ − rd) mod n == 0 dan (s₂k − z₂ − rd) mod n == 0; konfirmasi dG == Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Residu persamaan pemulihan ke-i ialah res_i = (s_i · k − z_i − r · d) mod n; pemulihan sah bila res₁ = res₂ = 0 dan x(kG) mod n = r.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung R_check ← kG dan pastikan x(R_check) mod n == r. 2) Hitung res₁ ← (s₁k − z₁ − rd) mod n. 3) Hitung res₂ ← (s₂k − z₂ − rd) mod n. 4) Pastikan res₁ == 0 dan res₂ == 0.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk (k, d) = (3, 7) yang dipulihkan pada B36-15D dari (z₁, z₂) = (4, 5), r = 10, (s₁, s₂) = (12, 6) mod 19: pertama, 3G = (10, 6) memberi x(3G) mod 19 = 10 == r; kedua, res₁ = (12·3 − 4 − 10·7) mod 19 = (−38) mod 19 = 0; ketiga, res₂ = (6·3 − 5 − 10·7) mod 19 = (−57) mod 19 = 0. Latihan: lakukan substitusi ulang untuk (k, d) = (18, 5) pada latihan B36-15D dengan (z₁, r, s₁) = (2, 5, 11). Kunci: 18G = (5, 16) ⇒ x = 5 == r; res₁ = (11·18 − 2 − 5·5) = 171 ≡ 0 (mod 19).</p>
<h4>Batas Cakupan</h4>
  <p>Pemeriksaan residu memastikan konsistensi aritmetika pemulihan; tidak menggantikan uji validitas parameter domain.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15E; Lanjutan: B36-16A (mitigasi penggunaan ulang nonce melalui nonce deterministik RFC 6979). Sumber: Pornin (2013), RFC 6979 Bagian 1; NIST FIPS 186-5 (2023), Bagian 6.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Nonce deterministik dan pemisahan tujuan kunci</h2></summary>
<p><strong>Catatan:</strong> Standar modern mencegah bencana nonce reuse dengan membangkitkan k secara deterministik dari kunci privat d dan hash pesan H(m) sesuai RFC 6979 (disahkan di NIST FIPS 186-5), serta mewajibkan pemisahan kunci antara penandatanganan (ECDSA) dan pertukaran kunci (ECDH). Batas bab: memaparkan prinsip kerja dan batas skema sesuai spesifikasi RFC 6979 / FIPS 186-5 tanpa mengimplementasikan primitif HMAC-DRBG penuh di atas contoh toy F₁₇. Rujukan: Pornin (2013), RFC 6979; NIST FIPS 186-5 (2023); Langley et al. (2016), RFC 7748 &amp; Josefsson &amp; Liusvaara (2017), RFC 8032 (khusus pemisahan kunci).</p>
<details>
<summary><h3>A. Nonce deterministik bergantung masukan</h3></summary>
<p><strong>Catatan:</strong> B36-16A — Nonce deterministik bergantung masukan: Mekanisme konseptual RFC 6979: menurunkan k secara deterministik dan pseudo-acak dari (d, H(m)) melalui HMAC_DRBG sehingga pesan berbeda selalu mendapat k berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan cara kerja nonce deterministik bergantung-masukan pada RFC 6979 dan keunggulannya dibandingkan bergantung penuh pada CSPRNG saat signing.</p>
<h4>Poin bahasan</h4>
  <p>Masukan HMAC_DRBG: int2octets(d) || bits2octets(H(m)); sifat tanda tangan tetap 100% kompatibel dengan verifikator ECDSA standar; penolakan nilai k di luar [1, n−1] via loop tanpa reduksi modulo bias.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Deterministic ECDSA (RFC 6979) menghitung k = HMAC_DRBG_Gen(d, H(m)) mod_valid [1, n−1] sehingga dua pesan dengan H(m₁) ≠ H(m₂) menghasilkan k₁ ≠ k₂ tanpa RNG eksternal.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Konversi d ke oktet big-endian sepanjang qlen dan H(m) menjadi bit2octets. 2) Inisialisasi K, V pada HMAC_DRBG (SP 800-90A). 3) Hasilkan kandidat T hingga bits2int(T) ∈ [1, n−1] dan r ≠ 0, s ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Sesuai RFC 6979 Bagian 1 &amp; 3.2, penandatanganan pesan m₁ = 'sample' dan m₂ = 'test' dengan kunci d yang sama akan menghasilkan pasangan (r₁, s₁) dan (r₂, s₂) yang memiliki r₁ ≠ r₂ secara konsisten di setiap eksekusi ulang. Verifikator tidak perlu mengetahui apakah penanda tangan memakai RNG atau RFC 6979 karena format (r, s) identik. Latihan: mengapa RFC 6979 melarang penggunaan nilai k = H(d || m) secara langsung dengan reduksi modulo n? Kunci: hash tunggal tanpa konstruksi DRBG yang tepat dan reduksi modulo langsung dapat menimbulkan bias distribusi kecil pada k yang rentan terhadap serangan lattice.</p>
<h4>Batas Cakupan</h4>
  <p>Blueprint ini menjelaskan alur konseptual RFC 6979 tanpa menuliskan vektor uji byte-per-byte SHA-256 HMAC_DRBG.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-15F; Lanjutan: B36-16B (contoh tandingan bahaya nonce tetap). Sumber: Pornin (2013), RFC 6979 Bagian 3.2–3.3; NIST FIPS 186-5 (2023).</p>
</details>
<details>
<summary><h3>B. Contoh tandingan nonce tetap</h3></summary>
<p><strong>Catatan:</strong> B36-16B — Contoh tandingan nonce tetap: Contoh tandingan mengapa mengganti RNG dengan konstanta tetap atau fungsi yang tidak bergantung pada pesan justru memicu pemulihan kunci instan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membuktikan melalui contoh tandingan bahwa determinisme tanpa ketergantungan pada pesan (fixed nonce) identik risikonya dengan nonce reuse.</p>
<h4>Poin bahasan</h4>
  <p>Perbedaan deterministik input-dependent (k = f(d, H(m))) vs fixed/konstan (k = c); skenario bug implementasi di mana k hanya bergantung pada d tanpa H(m); bukti keruntuhan langsung.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fixed nonce adalah pemilihan k konstan (atau fungsi k(d) yang mengabaikan pesan m), sehingga semua pesan menghasilkan r yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Misal k = k₀ tetap untuk semua pesan. 2) Kirim dua pesan dengan z₁ ≠ z₂. 3) Penyerang langsung menghitung k₀ = (z₁ − z₂)(s₁ − s₂)⁻¹ mod n dan d = r⁻¹(s₁k₀ − z₁) mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika pada E/𝔽₁₇ sebuah implementasi keliru menanamkan k = 3 sebagai konstanta 'deterministik' tanpa memasukkan z, maka penandatanganan z₁ = 4 dan z₂ = 5 menghasilkan (10, 12) dan (10, 6), yang segera membongkar k = 3 dan d = 7 sebagaimana dihitung di Bab 15. Latihan: bagaimana jika k diturunkan dari hash pesan saja tanpa kunci privat d (yakni k = H(m))? Kunci: fatal! Karena m dan H(m) bersifat publik, siapa pun dapat menghitung k = H(m) sendiri lalu langsung memulihkan d = r⁻¹(sk − z) mod n dari satu tanda tangan saja.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas serangan fault-injection terhadap RFC 6979 (di mana penyerang menyuntikkan galat fisik saat signing agar dua tanda tangan pada pesan sama menghasilkan k berbeda atau rusak).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-16A; Lanjutan: B36-16C (pemisahan tujuan kunci signing dan ECDH). Sumber: Pornin (2013), RFC 6979 Bagian 1 &amp; 3.1; NIST FIPS 186-5 (2023).</p>
</details>
<details>
<summary><h3>C. Pemisahan kunci tanda tangan dan kunci ECDH</h3></summary>
<p><strong>Catatan:</strong> B36-16C — Pemisahan kunci tanda tangan dan kunci ECDH: Prinsip cryptographic key separation: mengapa satu kunci privat d tidak boleh dipakai bersama untuk penandatanganan (ECDSA/EdDSA) dan pertukaran kunci (ECDH).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan risiko keamanan lintas-protokol apabila pasangan kunci kurva elips yang sama digunakan sekaligus untuk tanda tangan dan key agreement.</p>
<h4>Poin bahasan</h4>
  <p>Perbedaan semantik operasi (tanda tangan mengembalikan fungsi linear mod n, ECDH mengembalikan titik aB); risiko oracle/cross-protocol attack; perbedaan kurva standar (Ed25519 vs X25519).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Key separation adalah aturan bahwa setiap kunci kriptografis hanya boleh digunakan untuk satu tujuan kriptografis tunggal (hanya signing atau hanya key agreement).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan (d_sign, Q_sign) khusus untuk ECDSA/EdDSA. 2) Bangkitkan (d_ecdh, Q_ecdh) terpisah untuk ECDH. 3) Pada sertifikat X.509, tegakkan ekstensi `KeyUsage` (`digitalSignature` vs `keyAgreement`).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada ekosistem kurva modern, RFC 7748 mendefinisikan X25519 (Montgomery) khusus untuk ECDH dan RFC 8032 mendefinisikan Ed25519 (twisted Edwards) khusus untuk tanda tangan. Meskipun keduanya ekuivalen secara birasional, mengonversi dan memakai satu skalar mentah untuk keduanya tanpa pemisahan domain berisiko membocorkan informasi antar-protokol atau kebingungan clamping. Latihan: sebutkan satu risiko jika kunci privat d_sign juga dipakai sebagai kunci statis ECDH yang menerima titik arbitrer B dari lawan. Kunci: jika validasi subgrup pada B diabaikan, serangan small-subgroup pada ECDH dapat membocorkan bit-bit dari d_sign yang kemudian memalsukan tanda tangan!</p>
<h4>Batas Cakupan</h4>
  <p>Pengecualian teoretis tertentu dalam literatur (seperti pembuktian keamanan gabungan pada protokol khusus) berada di luar praktik standar umum.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-16B; Lanjutan: B36-16D (cakupan dokumentasi standar nonce dan key usage). Sumber: Pornin (2013), RFC 6979 Bagian 3.6 (domain separation &amp; key usage); NIST FIPS 186-5 (2023), Bagian 6.4.</p>
</details>
<details>
<summary><h3>D. Cakupan dokumentasi</h3></summary>
<p><strong>Catatan:</strong> B36-16D — Cakupan dokumentasi: Pemetaan posisi dokumen otoritatif (FIPS 186-5, RFC 6979, SP 800-56A Rev. 3, RFC 7748, RFC 8032) terhadap komponen sistem ECC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memetakan standar resmi mana yang mengatur masing-masing primitif kurva elips sehingga rujukan teknis selalu tepat sasaran.</p>
<h4>Poin bahasan</h4>
  <p>FIPS 186-5 (2023) untuk ECDSA, deterministic ECDSA, dan EdDSA; SP 800-186 untuk parameter kurva NIST; SP 800-56A Rev. 3 untuk ECDH; RFC 6979 untuk k deterministik; RFC 7748/8032 untuk Curve25519/448.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Peta cakupan standar menetapkan batas normatif tiap dokumen agar implementor tidak mencampuradukkan aturan antar-protokol.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tanda tangan ECDSA/EdDSA → rujuk FIPS 186-5 + RFC 6979 / RFC 8032. 2) Untuk pertukaran kunci ECDH → rujuk SP 800-56A Rev. 3 + RFC 7748. 3) Untuk KDF → rujuk SP 800-56C / RFC 5869.</p>
<h4>Contoh &amp; latihan</h4>
  <p>NIST FIPS 186-5 (terbit Februari 2023) secara resmi menggantikan FIPS 186-4, menyetujui ECDSA deterministik (RFC 6979) dan EdDSA (RFC 8032), memindahkan daftar kurva ke SP 800-186, serta menghentikan dukungan kurva biner untuk penandatanganan baru. Latihan: dokumen mana yang harus dirujuk untuk mengetahui aturan cofactor ECDH dan validasi kunci publik peer? Kunci: NIST SP 800-56A Rev. 3.</p>
<h4>Batas Cakupan</h4>
  <p>Standar industri spesifik seperti SEC 1/SEC 2 atau IETF COSE/JOSE hanya disebut sejauh keterkaitannya dengan primitif inti.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-16C; Lanjutan: B36-16E (batas rekomendasi produksi). Sumber: NIST SP 800-186 (2023), Bagian 3; NIST FIPS 186-5 (2023), Bagian 6–7; Pornin (2013), RFC 6979 Bagian 3.6.</p>
</details>
<details>
<summary><h3>E. Batas rekomendasi produksi</h3></summary>
<p><strong>Catatan:</strong> B36-16E — Batas rekomendasi produksi: Alasan mengapa blueprint teoretis tidak boleh dijadikan resep implementasi kriptografi sendiri ('don't roll your own crypto') dan daftar aspek produksi yang berada di luar skop aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan aspek-aspek non-aljabar yang menentukan keamanan implementasi produksi: aritmetika waktu konstan, mitigasi fault attack, dan sertifikasi modul.</p>
<h4>Poin bahasan</h4>
  <p>Risiko serangan side-channel (timing, cache, power DPA) pada double-and-add biasa; ancaman serangan fault terhadap nonce deterministik; keharusan memakai pustaka teraudit (OpenSSL, BoringSSL, libsodium, pyca/cryptography).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas rekomendasi produksi membedakan kebenaran rumus matematika (yang dipelajari di buku ini) dari ketahanan implementasi fisik dan perangkat lunak.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan pustaka kriptografi standar yang menerapkan aritmetika constant-time dan validasi penuh. 2) Bila memakai RFC 6979 di lingkungan rawan fault injection, pertimbangkan varian hedged/randomized (memasukkan tambahan entropi acak sesuai RFC 6979 Bagian 3.6).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Meskipun rumus RFC 6979 menjamin tidak ada nonce reuse pada eksekusi normal, penelitian menunjukkan serangan fault injection dapat memaksa eksekusi kedua menghasilkan k' yang sedikit rusak dari pesan sama, membocorkan d. Oleh sebab itu, FIPS 186-5 dan Ed25519/libsodium menerapkan perlindungan tambahan pada implementasi produksi. Latihan: mengapa menulis fungsi `mod_inv` dengan algoritma Euklides biasa pada kurva produksi berbahaya meski secara matematis 100% benar? Kunci: jumlah iterasi loop Euklides bergantung pada nilai rahasia sehingga membocorkan informasi melalui waktu eksekusi (timing side-channel).</p>
<h4>Batas Cakupan</h4>
  <p>Analisis teknik mitigasi side-channel tingkat perangkat keras (masking, blinding skalar) dirujuk ke literatur rekayasa kriptografi.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-16D; Lanjutan: B36-17A (validasi titik dan subgrup). Sumber: NIST FIPS 186-5 (2023), Bagian 6.3–6.4 (ketahanan serangan kanal samping); Pornin (2013), RFC 6979 Bagian 3.4.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Validasi titik dan subgrup</h2></summary>
<p><strong>Catatan:</strong> Validasi kunci publik kurva elips mencakup pemeriksaan bukan titik identitas O, pemeriksaan keanggotaan persamaan kurva (on-curve check), pemeriksaan subgrup nQ = O (jika h &gt; 1), serta batas format pengodean bita. Batas bab: merujuk prosedur validasi NIST SP 800-56A Rev. 3 Bagian 5.6.2; aturan parsing ASN.1 lengkap bergantung pada profil standar protokol masing-masing. Rujukan: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2; Hankerson et al. (2004), Bagian 4.3.</p>
<details>
<summary><h3>A. Substitusi titik pada kurva</h3></summary>
<p><strong>Catatan:</strong> B36-17A — Substitusi titik pada kurva: Pertahanan terhadap Invalid-Curve Attack dengan memeriksa 0 ≤ x, y &lt; p dan y² ≡ x³ + ax + b (mod p) sebelum menghitung skalar bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menerapkan uji substitusi titik pada kurva sebagai pertahanan utama terhadap serangan invalid-curve pada ECDH.</p>
<h4>Poin bahasan</h4>
  <p>Bagaimana penyerang mengirim titik Q' dari kurva lemah y² = x³ + ax + b' (dengan b' ≠ b karena rumus penjumlahan Weierstrass pendek tidak memakai b!); deteksi lewat substitusi persamaan lengkap dengan b asli.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Invalid-curve attack terjadi ketika implementasi menghitung aQ' tanpa mengecek apakah Q' memenuhi y² ≡ x³ + ax + b (mod p), sehingga aritmetika berjalan pada kurva lain dengan b' = y'² − x'³ − ax' yang mungkin berorde kecil.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan x_Q, y_Q ∈ [0, p−1]. 2) Hitung residu r_eq = (y_Q² − x_Q³ − a·x_Q − b) mod p. 3) Jika r_eq ≠ 0, tolak titik Q dan batalkan pertukaran kunci.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (y² ≡ x³ + 2x + 2 mod 17), titik palsu (0, 0) memberi residu r_eq = 0 − (0 + 0 + 2) ≡ 15 (mod 17) ≠ 0 sehingga ditolak. Titik ini sebenarnya berada pada kurva lain y² ≡ x³ + 2x + 0 (mod 17) dengan b' = 0! Sebaliknya, G = (5, 1) memberi r_eq = 1 − (125 + 10 + 2) = −136 ≡ 0 (mod 17) dan diterima. Latihan: uji titik palsu P' = (1, 0) pada E/𝔽₁₇; berapa residunya dan pada kurva b' berapa titik itu sebenarnya berada? Kunci: r_eq = 0 − (1 + 2 + 2) = −5 ≡ 12 (mod 17) ≠ 0 (ditolak); titik (1, 0) berada pada kurva dengan b' = −3 ≡ 14 (mod 17).</p>
<h4>Batas Cakupan</h4>
  <p>Uji on-curve tidak berlaku pada X25519 (RFC 7748) dengan cara yang sama karena Montgomery ladder bekerja di koordinat u tanpa v, di mana twist kurva juga dirancang aman (twist-secure).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-01B dan B36-16E; Lanjutan: B36-17B (pemeriksaan titik identitas). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2; Hankerson et al. (2004), Bagian 4.3.</p>
</details>
<details>
<summary><h3>B. Pemeriksaan titik identitas</h3></summary>
<p><strong>Catatan:</strong> B36-17B — Pemeriksaan titik identitas: Kewajiban menolak titik tak hingga O (dan keluaran shared secret S = O) pada kunci publik yang diterima dari pihak lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memastikan titik identitas O ditolak sebagai kunci publik peer maupun sebagai hasil titik rahasia bersama dalam ECDH.</p>
<h4>Poin bahasan</h4>
  <p>Mengapa Q = O menghasilkan aO = O untuk setiap skalar a; cara O dikirim dalam format pengodean (0x00 di SEC 1 atau semua-nol di X25519); syarat penolakan S = O pada SP 800-56A Rev. 3.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Uji titik identitas menolak Q apabila Q = O (baik sebelum perkalian skalar maupun jika hasil S = aQ = O).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah representasi masukan adalah O (mis. oktet 0x00 atau flag infinity); jika ya, tolak. 2) Setelah menghitung S = aQ, periksa lagi apakah S == O (sesuai SP 800-56A Rev. 3); pada X25519, tolak shared secret 32-byte bernilai all-zero.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇, jika penyerang mengirim Q = O, maka untuk skalar rahasia apa pun a ∈ [1, 18] hasil aQ selalu O, memaksa shared secret menjadi nilai konstan yang diketahui penyerang. Pada X25519 (RFC 7748 Bagian 6.1), mengirim titik berorde kecil (mis. u = 0, 1, atau elemen orde 8) membuat hasil perkalian skalar clamped menjadi titik identitas (32 byte nol), yang wajib dicek dan ditolak jika protokol mengharuskan kontribusi entropi peer. Latihan: kapan dua titik bukan-O pada E₂/𝔽₁₇ (#E₂ = 18, subgrup orde 3, h = 6) dapat menghasilkan S = aQ = O saat a = 6? Kunci: ketika Q adalah titik berorde 2 seperti (11, 0) atau orde 3 seperti (10, 5), karena 6 kelipatan dari 2 dan 3.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas serangan denial-of-service melalui pengiriman titik O berulang pada layanan publik.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-17A dan B36-03E; Lanjutan: B36-17C (uji keanggotaan subgrup). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2; Hankerson et al. (2004), Bagian 4.3.</p>
</details>
<details>
<summary><h3>C. Uji subgrup yang relevan</h3></summary>
<p><strong>Catatan:</strong> B36-17C — Uji subgrup yang relevan: Pengujian nQ = O (full public key validation) versus cofactor multiplication untuk mencegah kebocoran skalar pada kurva dengan h &gt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menentukan kapan uji subgrup nQ = O wajib dilakukan dan cara mengeksekusinya secara tepat untuk kurva berkofaktor h &gt; 1.</p>
<h4>Poin bahasan</h4>
  <p>Full Public Key Validation (SP 800-56A Rev. 3 Bagian 5.6.2.3.3): Q ≠ O, on-curve, dan nQ = O; optimasi saat h = 1 (uji nQ = O dapat dihilangkan); perbedaan dengan partial validation + cofactor ECDH (S = h·a·Q).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Uji subgrup memverifikasi ord(Q) | n dengan menghitung nQ dan memastikan nQ = O (bersama Q ≠ O, karena n prima maka ord(Q) = n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek Q ≠ O dan Q on-curve. 2) Jika h == 1, maka Q ∈ ⟨G⟩ otomatis terpenuhi. 3) Jika h &gt; 1, hitung R ← nQ; terima Q hanya jika R == O (atau gunakan cofactor ECDH S = (h·a mod n)Q dalam protokol).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19, h = 1), G = (5, 1) memenuhi r_eq = 0 dan 19G = O. Namun pada E₂/𝔽₁₇ (#E₂ = 18, n = 3, h = 6), titik torsi campuran berorde 6 yaitu Q = (11, 0) + (10, 5) = (4, 16) memenuhi persamaan kurva tetapi 3Q = (11, 0) ≠ O, sehingga gagal uji subgrup (sedangkan cofactor ECDH h(aQ) = 6(aQ) memetakan komponen orde 6 ke O) dan ditolak! Latihan: pada E₂/𝔽₁₇ yang sama, apakah titik Q' = (10, 5) lolos uji subgrup 3Q' = O? Kunci: ya, 3(10, 5) = O sehingga (10, 5) berada di subgrup prima berorde 3.</p>
<h4>Batas Cakupan</h4>
  <p>Pada X25519 (h = 8), RFC 7748 tidak melakukan uji subgrup nQ = O melainkan melakukan clamping skalar (memastikan a kelipatan 8) yang membunuh komponen torsi kecil.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-17B dan B36-08E; Lanjutan: B36-17D (batas pengodean masukan bita). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2.3.3; Hankerson et al. (2004), Bagian 4.3.</p>
</details>
<details>
<summary><h3>D. Batas pengodean masukan</h3></summary>
<p><strong>Catatan:</strong> B36-17D — Batas pengodean masukan: Validasi format representasi bita kunci publik (uncompressed 0x04||x||y, compressed 0x02/0x03||x) sebelum parsing ke elemen medan 𝔽_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengenali kesalahan parsing pengodean titik kurva (panjang byte, prefix salah, nilai x/y ≥ p, dekompresi akar kuadrat gagal) sebagai garis pertahanan pertama.</p>
<h4>Poin bahasan</h4>
  <p>Format SEC 1: 0x00 (O), 0x04||x||y (panjang 1 + 2·L_p byte), 0x02/0x03||x (panjang 1 + L_p byte); penolakan x ≥ p atau y ≥ p sebelum uji modulo; verifikasi residu kuadratik x³+ax+b saat dekompresi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Input encoding boundary adalah lapisan validasi sintaks dan rentang numerik oktet sebelum deserialisasi menjadi pasangan (x, y) ∈ 𝔽_p².</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek panjang array byte sesuai mode (1, 1+L_p, atau 1+2L_p). 2) Cek byte prefix ∈ {0x00, 0x02, 0x03, 0x04}. 3) Ubah x, y ke integer big-endian dan pastikan 0 ≤ x, y &lt; p. 4) Untuk compressed, pastikan x³+ax+b adalah residu kuadratik mod p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kurva P-256 (L_p = 32 byte), kunci publik tak-terkompresi harus tepat 65 byte diawali 0x04. Jika pengirim menaruh nilai integer x = p + 5 (lebih besar dari p), reduksi diam-diam `x % p` akan menghasilkan x = 5 yang mungkin kebetulan berada di kurva, padahal pengodeannya tidak kanonik! Pada E/𝔽₁₇, pasangan (22, 1) tidak boleh diterima meski 22 ≡ 5 (mod 17). Latihan: pada E/𝔽₁₇, berapa kemungkinan nilai y untuk titik terkompresi dengan x = 6 dan bit paritas ganjil (0x03)? Kunci: 6³ + 2(6) + 2 ≡ 9 (mod 17); akar kuadrat 9 mod 17 adalah 3 (ganjil) dan 14 (genap), sehingga prefix 0x03 memilih (6, 3).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pembungkus ASN.1 SubjectPublicKeyInfo (OID kurva di X.509).</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-17C; Lanjutan: B36-17E (batas cakupan standar validasi). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2; Hankerson et al. (2004), Bagian 4.3.</p>
</details>
<details>
<summary><h3>E. Batas cakupan standar</h3></summary>
<p><strong>Catatan:</strong> B36-17E — Batas cakupan standar: Perbedaan persyaratan validasi antara NIST SP 800-56A Rev. 3, FIPS 186-5, dan RFC 7748/8032 sesuai konteks protokol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membandingkan cakupan validasi antar-standar resmi sehingga pengembang tidak menerapkan aturan satu standar secara keliru ke kurva/protokol lain.</p>
<h4>Poin bahasan</h4>
  <p>SP 800-56A Rev. 3 (wajib validasi penuh/parsial untuk ECDH pada kurva Weierstrass); FIPS 186-5 (validasi Q untuk verifikasi ECDSA &amp; aturan EdDSA); RFC 7748 (tanpa on-curve check, pakai all-zero check).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Scope standar validasi adalah pemetaan aturan validasi spesifik terhadap keluarga kurva dan peran protokolnya.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Kurva Weierstrass pendek di ECDH → ikuti SP 800-56A Rev. 3 (Q ≠ O, 0 ≤ x, y &lt; p, on-curve, subgroup/cofactor). 2) X25519/X448 → ikuti RFC 7748 (clamping + uji all-zero output). 3) Ed25519 → ikuti RFC 8032 (dekode titik + aturan kofaktor verifikasi).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada RFC 7748 (X25519), implementasi hanya menerima 32 byte u lalu membersihkan bit ke-255 (masking) tanpa memeriksa apakah u berada pada kurva atau twist, karena Curve25519 dirancang twist-secure. Sebaliknya, melewatkan on-curve check pada kurva NIST P-256 (Weierstrass pendek) langsung membuka kerentanan invalid-curve attack. Latihan: mengapa Ed25519 pada RFC 8032 memeriksa validitas dekode titik A sebelum verifikasi tanda tangan 8[S]B = 8[R] + 8[k]A atau [S]B = [R] + [k]A? Kunci: memastikan A berada di kurva edwards25519 dan mencegah ambiguitas dekode non-kanonik (small-order / torsion component).</p>
<h4>Batas Cakupan</h4>
  <p>Menutup bahasan validasi protokol sebelum beralih ke penegasan batas parameter toy di Bab 18.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-17D; Lanjutan: B36-18A (evaluasi parameter toy vs produksi). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.6.2; Hankerson et al. (2004), Bagian 4.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Parameter kurva contoh dan klaim keamanan</h2></summary>
<p><strong>Catatan:</strong> Kurva toy E/𝔽₁₇ memudahkan verifikasi aritmetika eksak dengan tangan maupun skrip, tetapi orde grup n = 19 membuatnya murni contoh pedagogis tanpa keamanan kriptografis. Batas bab: buku ini tidak memberikan rekomendasi pemilihan kurva produksi kustom ataupun estimasi bit keamanan di luar penegasan batas parameter toy. Rujukan: Hankerson et al. (2004), Bagian 4.2; Washington (2008), Bab 4–5; NIST FIPS 186-5 (2023).</p>
<details>
<summary><h3>A. Masukan kurva contoh</h3></summary>
<p><strong>Catatan:</strong> B36-18A — Masukan kurva contoh: Ringkasan lengkap tuple parameter domain toy (p, a, b, G, n, h) pada E/𝔽₁₇ dan perbedaan skalanya terhadap parameter domain standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menginventarisasi keenam komponen parameter domain (p, a, b, G, n, h) pada kurva toy dan membandingkannya dengan skala parameter nyata.</p>
<h4>Poin bahasan</h4>
  <p>Tuple parameter domain D = (p, a, b, G, n, h); nilai toy D_toy = (17, 2, 2, (5, 1), 19, 1); pembandingan ukuran bit p (~5 bit vs 256 bit pada P-256).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Parameter domain kurva elips atas medan prima adalah tupel enam komponen D = (p, a, b, G, n, h).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi keenam komponen D: p prima &gt; 3, 4a³ + 27b² ≢ 0 (mod p), G ∈ E(𝔽_p), n prima dengan nG = O, dan h = #E(𝔽_p)/n. 2) Untuk D_toy: (17, 2, 2, (5,1), 19, 1).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada D_toy = (17, 2, 2, (5, 1), 19, 1), p hanya membutuhkan 5 bit (10001₂) dan n juga 5 bit (10011₂). Sebagai pembanding skala, kurva standar NIST P-256 (SP 800-186) memakai prima p = 2²⁵⁶ − 2²²⁴ + 2¹⁹² + 2⁹⁶ − 1 (256 bit) dengan orde prima n ~ 2²⁵⁶ dan h = 1. Latihan: sebutkan keenam komponen parameter domain untuk kurva pembanding E₂/𝔽₁₇ dengan pembangkit (10, 5) dan n = 3. Kunci: D_E2 = (17, 1, 1, (10, 5), 3, 6).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak menurunkan koefisien numerik lengkap 256-bit milik P-256/secp256k1/Curve25519 di luar perbandingan skala.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-17E; Lanjutan: B36-18B (pencacahan penuh titik kurva contoh). Sumber: Hankerson et al. (2004), Bagian 4.2; Washington (2008), Bab 4–5; NIST FIPS 186-5 (2023).</p>
</details>
<details>
<summary><h3>B. Enumerasi titik terbatas</h3></summary>
<p><strong>Catatan:</strong> B36-18B — Enumerasi titik terbatas: Metode pencacahan langsung seluruh titik afin pada kurva kecil dengan menguji residu kuadratik x³ + ax + b untuk setiap x ∈ 𝔽_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Melakukan enumerasi lengkap titik-titik E(𝔽_p) untuk p kecil guna memperoleh orde grup eksak #E(𝔽_p).</p>
<h4>Poin bahasan</h4>
  <p>Uji simbol Legendre ((x³ + ax + b) | p) untuk x = 0, ..., p−1; hitungan jumlah titik (0, 1, atau 2 per nilai x) ditambah titik O; verifikasi total 18 + 1 = 19 titik pada E/𝔽₁₇.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ 𝔽_p, banyaknya solusi y ∈ 𝔽_p dari y² ≡ f(x) (mod p) adalah 1 + (f(x) | p), dengan (· | p) simbol Legendre.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tiap x ∈ {0, ..., p−1}, hitung f(x) = (x³ + ax + b) mod p. 2) Jika f(x) = 0, tambah 1 titik (x, 0). 3) Jika f(x)^{(p−1)/2} ≡ 1 (mod p), cari akar y dan tambah 2 titik (x, y) dan (x, p−y). 4) Tambahkan 1 untuk titik O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇: y² ≡ x³ + 2x + 2 (mod 17), dari 17 nilai x ∈ [0, 16], tepat 9 nilai x ({0, 3, 5, 6, 7, 9, 10, 13, 16}) menghasilkan residu kuadratik tak nol (masing-masing 2 nilai y), 0 nilai x memberi f(x) = 0, dan 8 nilai x sisanya bukan residu kuadratik. Total titik adalah 9·2 + 1 (O) = 19 titik. Latihan: gunakan fakta p ≡ 1 (mod 4) atau kriteria Euler untuk menguji x = 1 pada E/𝔽₁₇ apakah menghasilkan titik pada kurva. Kunci: f(1) = 1 + 2 + 2 = 5; 5⁸ mod 17 = 25⁴ = 8⁴ = 64² = 13² = 169 ≡ 16 ≡ −1 (mod 17), bukan residu kuadratik (0 titik pada x = 1).</p>
<h4>Batas Cakupan</h4>
  <p>Enumerasi O(p) hanya praktis untuk p kecil (mis. p &lt; 10⁶); untuk kurva kriptografis 256-bit (p ≈ 10⁷⁷), enumerasi mustahil dan digantikan algoritma Schoof.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-18A; Lanjutan: B36-18C (perbandingan orde kurva contoh terhadap kebutuhan keamanan). Sumber: Hankerson et al. (2004), Bagian 4.2 (parameter domain kurva contoh); Washington (2008), Bab 4.</p>
</details>
<details>
<summary><h3>C. Perbandingan orde kurva contoh</h3></summary>
<p><strong>Catatan:</strong> B36-18C — Perbandingan orde kurva contoh: Analisis kuantitatif jurang ukuran orde n = 19 pada kurva toy versus n ≈ 2²⁵⁶ pada kurva produksi menggunakan kompleksitas √n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung rasio kompleksitas pencarian logaritma diskrit antara kurva toy dan kurva kriptografis modern.</p>
<h4>Poin bahasan</h4>
  <p>Kompleksitas Pollard rho O(√n): √19 ≈ 4,36 langkah vs √(2²⁵⁶) = 2¹²⁸ ≈ 3,4 × 10³⁸ langkah; mengapa kelipatan kecil apa pun pada 𝔽_p tidak pernah mendekati keamanan praktis.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas bawah generik serangan grup pada orde prima n adalah O(√n) operasi titik kurva.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Estimasi bit keamanan klasik ≈ 0,5 · log₂(n). 2) Untuk n = 19: 0,5 · log₂(19) ≈ 2,12 bit. 3) Untuk keamanan klasik minimal 128-bit, diperlukan log₂(n) ≥ 256.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada E/𝔽₁₇ (n = 19), BSGS hanya butuh ⌈√19⌉ = 5 langkah tabel + paling banyak 4 langkah raksasa (total ≤ 9 evaluasi) untuk memecahkan kunci privat mana pun—kurang dari 1 mikrodetik di komputer modern. Sebaliknya, pada n ≈ 2²⁵⁶, 2¹²⁸ operasi grup melampaui kapasitas energi komputasi konvensional. Latihan: berapa bit keamanan klasik perkiraan dari kurva berorde prima n ≈ 2¹⁹²? Kunci: 0,5 × 192 = 96 bit (di bawah standar minimal modern 112–128 bit).</p>
<h4>Batas Cakupan</h4>
  <p>Estimasi 0,5·log₂(n) hanya berlaku untuk serangan klasik generik pada kurva non-lemah; tidak berlaku untuk komputer kuantum.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-18B; Lanjutan: B36-18D (pelabelan eksplisit non-produksi). Sumber: NIST FIPS 186-5 (2023), Bagian 6.1 (kurva standar P-256/P-384); Hankerson et al. (2004), Bagian 4.2.</p>
</details>
<details>
<summary><h3>D. Label non-produksi</h3></summary>
<p><strong>Catatan:</strong> B36-18D — Label non-produksi: Aturan dokumentasi dan penandaan wajib agar kurva toy, skalar kecil, dan rutin aritmetika pedagogis tidak pernah lolos ke kode produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Merancang konvensi pelabelan non-production dan gerbang pemisah antara kode pembelajaran (toy/teaching) dan modul kriptografi nyata.</p>
<h4>Poin bahasan</h4>
  <p>Peringatan eksplisit pada modul contoh, test vector, dan dokumentasi; pemisahan namespace (`toy_ecc` vs modul produksi); penolakan parameter p &lt; 2²²⁴ pada validasi domain.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Label non-production adalah penandaan eksplisit pada parameter, contoh, dan kode uji bahwa artefak tersebut hanya sah untuk pendidikan dan unit test, dilarang keras untuk keamanan nyata.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Beri label jelas 'NON-PRODUCTION / TOY' pada setiap definisi D_toy. 2) Terapkan asersi batas minimal ukuran bit n (mis. bit_length(n) ≥ 224) pada konfigurasi produksi. 3) Jangan pernah menyematkan kurva toy dalam fallback kode produksi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dalam struktur modul pengajaran, kurva D_toy = (17, 2, 2, (5, 1), 19, 1) selalu disertai keterangan non-produksi dan uji unit otomatis menggunakan vektor uji kecil (seperti 19G = O, ECDSA (5, 12)). Jika kode produksi mengizinkan parameter domain kustom tanpa cek bit-length n, penyerang bisa memaksa negosiasi ke kurva kecil. Latihan: sebutkan dua pemeriksaan otomatis yang mencegah kurva toy terpakai di sistem produksi. Kunci: (1) tolak parameter domain kustom dan hanya izinkan kurva bernama standar (P-256, X25519, Ed25519); (2) tegakkan bit_length(n) ≥ 224.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan manajemen kunci organisasi atau audit kepatuhan FIPS 140-3.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-18C; Lanjutan: B36-18E (daftar klaim keamanan yang tidak dibuat oleh buku ini). Sumber: NIST SP 800-56A Rev. 3 (2018), Bagian 5.5 (klasifikasi parameter domain); Washington (2008), Bab 5.</p>
</details>
<details>
<summary><h3>E. Daftar klaim keamanan yang tidak dibuat</h3></summary>
<p><strong>Catatan:</strong> B36-18E — Daftar klaim keamanan yang tidak dibuat: Inventarisasi eksplisit hal-hal yang TIDAK diklaim oleh blueprint ini: tidak memberi rekomendasi kurva produksi baru, tidak mengklaim ketahanan side-channel/kuantum, dan tidak menyarankan implementasi mandiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menegaskan batas akhir ruang lingkup buku agar pembaca tidak menarik klaim keamanan produksi dari demonstrasi pedagogis kurva toy.</p>
<h4>Poin bahasan</h4>
  <p>Lima hal yang tidak diklaim: (1) keamanan parameter toy n=19; (2) klaim constant-time dari rumus afin; (3) ketahanan kuantum ECDLP; (4) kelengkapan standar KDF/ASN.1 produksi; (5) otorisasi merancang kurva kustom.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Daftar non-klaim (explicit non-claims) adalah batas pertanggungjawaban teknis yang menyatakan properti keamanan mana yang berada di luar jaminan model pedagogis.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Model pedagogis memverifikasi kebenaran aljabar 100% (aritmetika kurva, ECDH, ECDSA, dan kerentanan nonce reuse). 2) Jaminan keamanan dunia nyata mensyaratkan parameter standar aktif (NIST SP 800-186 / RFC 7748 / RFC 8032), implementasi constant-time teraudit, dan kesesuaian protokol.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari seluruh 18 bab buku ini, enumerasi 18 titik afin + O dengan ord(G) = 19 pada E/𝔽₁₇ membuktikan kebenaran hukum grup dan mekanisme protokol secara eksak, namun secara eksplisit menyatakan `security_bits = 0` untuk produksi. Untuk penerapan nyata, gunakan pustaka standar seperti `OpenSSL`, `libsodium`, atau `pyca/cryptography` dengan kurva terstandar. Latihan: periksa klaim berikut—'Karena rumus double-and-add sudah diverifikasi pada E/𝔽₁₇, implementasi ini siap dipakai mengamankan kunci Dompet Kripto'—dan identifikasi tiga kesalahan klaimnya. Kunci: (1) n=19 tidak aman; (2) double-and-add biasa tidak constant-time (rentan side-channel); (3) belum mencakup validasi titik penuh, RFC 6979, dan audit pustaka.</p>
<h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan Blueprint Buku 36 dengan menjaga batas tegas antara pendidikan matematika kriptografi dan rekayasa keamanan produksi.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat: B36-18D; Lanjutan: Tidak ada (penutup Blueprint Buku 36; pengenalan kriptografi pasca-kuantum dan aplikasi lanjut merupakan cakupan buku terpisah). Sumber: Hankerson et al. (2004), Bagian 4.1; Washington (2008), Bab 4–5; NIST FIPS 186-5 (2023).</p>
</details>
</details>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li>Hankerson, D., Menezes, A. J., &amp; Vanstone, S. (2004). <em>Guide to Elliptic Curve Cryptography</em>. Springer-Verlag New York. ISBN 978-0-387-95273-4.</li>
  <li>Washington, L. C. (2008). <em>Elliptic Curves: Number Theory and Cryptography</em> (2nd ed.). Chapman &amp; Hall/CRC Press. ISBN 978-1-4200-7146-7.</li>
  <li>Silverman, J. H. (2009). <em>The Arithmetic of Elliptic Curves</em> (2nd ed.). Springer. ISBN 978-0-387-09493-9.</li>
  <li>National Institute of Standards and Technology (NIST). (2023). <em>FIPS 186-5: Digital Signature Standard (DSS)</em>.</li>
  <li>National Institute of Standards and Technology (NIST). (2023). <em>SP 800-186: Recommendations for Discrete Logarithm-based Cryptography: Elliptic Curve Domain Parameters</em>. DOI: 10.6028/NIST.SP.800-186.</li>
  <li>National Institute of Standards and Technology (NIST). (2018). <em>SP 800-56A Rev. 3: Recommendation for Pair-Wise Key-Establishment Schemes Using Discrete Logarithm Cryptography</em>. DOI: 10.6028/NIST.SP.800-56Ar3.</li>
  <li>Pornin, T. (2013). <em>RFC 6979: Deterministic Usage of the Digital Signature Algorithm (DSA) and Elliptic Curve Digital Signature Algorithm (ECDSA)</em>. IETF.</li>
  <li>Standards for Efficient Cryptography Group (SECG). (2009). <em>SEC 1: Elliptic Curve Cryptography</em> (Version 2.0).</li>
  <li>Langley, A., Hamburg, M., &amp; Turner, S. (2016). <em>RFC 7748: Elliptic Curves for Security</em>. IRTF CFRG. DOI: 10.17487/RFC7748.</li>
  <li>Josefsson, S., &amp; Liusvaara, I. (2017). <em>RFC 8032: Edwards-Curve Digital Signature Algorithm (EdDSA)</em>. IRTF CFRG. DOI: 10.17487/RFC8032.</li>
  <li>Krawczyk, H., &amp; Eronen, P. (2010). <em>RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function (HKDF)</em>. IETF. DOI: 10.17487/RFC5869.</li>
  <li>National Institute of Standards and Technology (NIST). (2020). <em>SP 800-56C Rev. 2: Recommendation for Key-Derivation Methods in Key-Establishment Schemes</em>. DOI: 10.6028/NIST.SP.800-56Cr2.</li>
</ul>
