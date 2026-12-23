<h1>Ruang Keadaan: Controllability, Observability, dan Pole Placement</h1>

<h2>Daftar Bab Buku 75</h2>

<p><strong>Batas Cakupan:</strong> Representasi ruang keadaan: controllable dan observable canonical form; uji controllability dan observability (kriteria Kalman); dekomposisi Kalman pengantar; state transition matrix dan penyelesaian persamaan keadaan; desain regulator dengan pole placement; observer Luenberger dan pemisahan prinsip; estimasi dan estimasi penuh; regulator otonom dan servo (tracking reference) pengantar; keterbatasan pengukuran (sensor minimal). TIDAK membahas kendali optimal LQR dan modern lanjutan (milik Buku 78 (Kontrol Mekatronika dan Robotika)), tidak membahas filter Kalman penuh (di luar cakupan seri ini), dan tidak membahas kendali sistem nonlinier (milik Buku 80 (Kontrol Mekatronika dan Robotika)).</p>

<details>
<summary><h2>Bab 1: Fondasi Representasi Ruang Keadaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pergeseran dari fungsi alih klasik menuju deskripsi vektor keadaan orde-<em>n</em> sebagai landasan seluruh buku.</p>

<details>
<summary><h3>A. Motivasi ruang keadaan dan keterbatasan fungsi alih SISO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan deskripsi input–output klasik tidak mencukupi dan mengapa model ruang keadaan diperlukan untuk sistem multi-variabel dan kondisi awal tak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan fungsi alih untuk kondisi awal tak nol</li>
    <li>Kebutuhan pemodelan sistem MIMO</li>
    <li>Pengungkapan mode internal tersembunyi akibat pencoretan kutub-nol</li>
    <li>Posisi ruang keadaan dalam alur desain kendali modern</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x(t)</em> ∈ ℝ<sup><em>n</em></sup> = vektor keadaan; <em>u(t)</em> ∈ ℝ<sup><em>m</em></sup> = vektor masukan; <em>y(t)</em> ∈ ℝ<sup><em>p</em></sup> = vektor keluaran; <em>G(s)</em> = matriks fungsi alih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi variabel penyimpan energi independen. 2. Nyatakan turunan pertama tiap variabel keadaan dalam bentuk <em>ẋ = Ax + Bu</em> dan keluaran <em>y = Cx + Du</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem massa–pegas–peredam memiliki dua penyimpan energi (posisi <em>q</em> dan kecepatan <em>q̇</em>), sehingga orde keadaan <em>n</em> = 2. <strong>Latihan:</strong> Tentukan jumlah keadaan minimum untuk rangkaian RLC seri. <em>Jawaban:</em> <em>n</em> = 2 (arus induktor <em>i<sub>L</sub></em> dan tegangan kapasitor <em>v<sub>C</sub></em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi parameter sistem secara eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan dasar pemodelan ruang keadaan menuju Bab 1.B (<em>Bentuk umum persamaan keadaan linier tak berubah waktu (LTI)</em>). Rujukan: [S1] Bab 2; [S2] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan orde sistem selalu dengan jumlah komponen fisik tanpa memeriksa hubungan ketergantungan linier antar-elemen penyimpan energi.</p>

</details>

<details>
<summary><h3>B. Bentuk umum persamaan keadaan linier tak berubah waktu (LTI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan struktur empat matriks (<em>A, B, C, D</em>) beserta dimensi dan makna fisiknya untuk sistem mekanik dan elektrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks sistem <em>A</em> dan dinamika alami</li>
    <li>Matriks masukan <em>B</em> dan distribusi gaya</li>
    <li>Matriks keluaran <em>C</em> dan penempatan sensor</li>
    <li>Matriks <em>feedthrough</em> <em>D</em> pada sistem <em>proper</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>A</em> ∈ ℝ<sup><em>n×n</em></sup> = matriks keadaan; <em>B</em> ∈ ℝ<sup><em>n×m</em></sup> = matriks masukan; <em>C</em> ∈ ℝ<sup><em>p×n</em></sup> = matriks keluaran; <em>D</em> ∈ ℝ<sup><em>p×m</em></sup> = matriks transmisi langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan persamaan diferensial orde-<em>n</em>. 2. Definisikan vektor <em>x = [x<sub>1</sub>, ..., x<sub>n</sub>]<sup>T</sup></em>. 3. Susun dalam bentuk matriks dan verifikasi konsistensi dimensi setiap perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>m</em> = 1 kg, <em>b</em> = 3 N·s/m, <em>k</em> = 2 N/m: <em>A = [[0, 1], [-2, -3]]</em>, <em>B = [[0], [1]]</em>, <em>C = [1, 0]</em>, <em>D = [0]</em>. <strong>Latihan:</strong> Sebutkan dimensi matriks <em>B</em> bila ada 3 keadaan dan 2 aktuator. <em>Jawaban:</em> 3 × 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada sistem LTI berwaktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.A (<em>Motivasi ruang keadaan dan keterbatasan fungsi alih SISO</em>) dan memasok landasan bagi Bab 1.C (<em>Konversi dari persamaan diferensial orde tinggi ke ruang keadaan</em>). Rujukan: [S1] Bab 2.5; [S3] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda negatif koefisien redaman dan kekakuan secara terbalik pada baris kedua matriks pendamping <em>A</em>.</p>

</details>

<details>
<summary><h3>C. Konversi dari persamaan diferensial orde tinggi ke ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan diferensial skalar orde-<em>n</em> dengan atau tanpa turunan masukan menjadi representasi ruang keadaan kanonis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan variabel fase untuk sistem tanpa turunan masukan</li>
    <li>Penanganan suku turunan masukan melalui variabel antara</li>
    <li>Verifikasi dimensi dan kesetaraan fungsi alih</li>
    <li>Pencegahan kondisi singular saat transformasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>a<sub>i</sub></em> = koefisien polinomial penyebut; <em>b<sub>j</sub></em> = koefisien polinomial pembilang; <em>D = b<sub>n</sub></em> bila derajat pembilang sama dengan penyebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi persamaan dengan koefisien pangkat tertinggi <em>a<sub>n</sub></em> = 1. 2. Tetapkan <em>x<sub>1</sub> = y</em> dan <em>x<sub>k</sub> = ẋ<sub>k-1</sub></em> (bila tanpa turunan <em>u</em>). 3. Verifikasi kembali dengan <em>G(s) = C(sI - A)<sup>-1</sup>B + D</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Persamaan <em>ÿ + 3ẏ + 2y = u</em> menghasilkan <em>ẋ<sub>1</sub> = x<sub>2</sub></em> dan <em>ẋ<sub>2</sub> = -2x<sub>1</sub> - 3x<sub>2</sub> + u</em> dengan nilai eigen λ = -1 dan -2. <strong>Latihan:</strong> Tentukan <em>D</em> untuk <em>G(s) = (2s + 1)/(s + 4)</em>. <em>Jawaban:</em> <em>D</em> = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi sistem nonlinier di luar linierisasi lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.B (<em>Bentuk umum persamaan keadaan linier tak berubah waktu (LTI)</em>) dan memasok landasan bagi Bab 1.D (<em>Bentuk kanonis terkendali (controllable canonical form)</em>). Rujukan: [S3] Bab 3.5; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku <em>feedthrough</em> <em>D</em> ketika derajat pembilang dan penyebut fungsi alih sama besar (<em>biproper</em>).</p>

</details>

<details>
<summary><h3>D. Bentuk kanonis terkendali (controllable canonical form)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur matriks pendamping (<em>companion form</em>) untuk memudahkan perancangan umpan balik keadaan secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baris terakhir matriks <em>A<sub>c</sub></em></li>
    <li>Bentuk vektor masukan <em>B<sub>c</sub> = [0 ... 0 1]<sup>T</sup></em></li>
    <li>Pemetaan koefisien pembilang ke vektor <em>C<sub>c</sub></em></li>
    <li>Keterkaitan dengan rumus Ackermann dan <em>pole placement</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>A<sub>c</sub></em> = matriks keadaan bentuk kanonis terkendali; <em>B<sub>c</sub></em> = vektor masukan kanonis; <em>C<sub>c</sub></em> = vektor keluaran kanonis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi fungsi alih sehingga penyebut bersifat monik. 2. Isi super-diagonal <em>A<sub>c</sub></em> dengan angka 1 dan baris terakhir dengan negatif koefisien <em>a<sub>i</sub></em>. 3. Isi <em>C<sub>c</sub></em> dengan <em>b<sub>i</sub> - b<sub>n</sub>a<sub>i</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>G(s) = (s + 5)/(s<sup>2</sup> + 3s + 2)</em>: <em>A<sub>c</sub> = [[0, 1], [-2, -3]]</em>, <em>B<sub>c</sub> = [[0], [1]]</em>, <em>C<sub>c</sub> = [5, 1]</em>. <strong>Latihan:</strong> Sebutkan isi vektor <em>B<sub>c</sub></em> untuk sistem orde-3 SISO. <em>Jawaban:</em> [0, 0, 1]<sup>T</sup>.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem SISO tanpa pembatalan kutub-nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.C (<em>Konversi dari persamaan diferensial orde tinggi ke ruang keadaan</em>) dan memasok landasan bagi Bab 1.E (<em>Bentuk kanonis teramati (observable canonical form)</em>). Rujukan: [S1] Bab 9.2; [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi baris terakhir <em>A<sub>c</sub></em> dengan tanda positif alih-alih negatif koefisien polinomial karakteristik.</p>

</details>

<details>
<summary><h3>E. Bentuk kanonis teramati (observable canonical form)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dual dari bentuk kanonis terkendali guna mempermudah perancangan pengamat keadaan (<em>observer</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dualitas transpos <em>A<sub>o</sub> = A<sub>c</sub><sup>T</sup></em></li>
    <li>Struktur kolom terakhir matriks <em>A<sub>o</sub></em></li>
    <li>Pemetaan koefisien pembilang ke vektor <em>B<sub>o</sub></em></li>
    <li>Keunggulan numerik relatif untuk sistem orde rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>A<sub>o</sub></em> = matriks keadaan kanonis teramati; <em>B<sub>o</sub></em> = vektor masukan; <em>C<sub>o</sub> = [0 ... 0 1]</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk pasangan terkendali (<em>A<sub>c</sub>, B<sub>c</sub>, C<sub>c</sub></em>). 2. Lakukan dualitas: <em>A<sub>o</sub> = A<sub>c</sub><sup>T</sup></em>, <em>B<sub>o</sub> = C<sub>c</sub><sup>T</sup></em>, <em>C<sub>o</sub> = B<sub>c</sub><sup>T</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>G(s) = (s + 5)/(s<sup>2</sup> + 3s + 2)</em>: <em>A<sub>o</sub> = [[0, -2], [1, -3]]</em>, <em>B<sub>o</sub> = [[5], [1]]</em>, <em>C<sub>o</sub> = [0, 1]</em>. <strong>Latihan:</strong> Berapa nilai <em>det(sI - A<sub>o</sub>)</em> dibanding <em>det(sI - A<sub>c</sub>)</em>? <em>Jawaban:</em> Identik (<em>s<sup>2</sup> + 3s + 2</em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bentuk kanonis multi-input multi-output (MIMO) lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.D (<em>Bentuk kanonis terkendali (controllable canonical form)</em>) dan memasok landasan bagi Bab 1.F (<em>Transformasi keserupaan (similarity transformation) dan bentuk diagonal</em>). Rujukan: [S1] Bab 9.2; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan baris dan kolom saat mentranspos matriks <em>A<sub>c</sub></em> sehingga koefisien <em>a<sub>0</sub></em> berpindah ke posisi yang salah.</p>

</details>

<details>
<summary><h3>F. Transformasi keserupaan (similarity transformation) dan bentuk diagonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan perubahan basis <em>x = Pz</em> untuk menyederhanakan matriks <em>A</em> menjadi diagonal atau Jordan sambil mempertahankan kutub sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks transformasi tak singular <em>P</em></li>
    <li>Invariansi nilai eigen, fungsi alih, dan sifat keterkendalian</li>
    <li>Dekomposisi modal menggunakan vektor eigen</li>
    <li>Kasus nilai eigen kembar dan blok Jordan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>P</em> ∈ ℝ<sup><em>n×n</em></sup> (<em>det(P) ≠ 0</em>) = matriks transformasi; <em>Ã = P<sup>-1</sup>AP</em>; <em>B̃ = P<sup>-1</sup>B</em>; <em>C̃ = CP</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai eigen dan vektor eigen <em>A</em>. 2. Susun vektor eigen sebagai kolom matriks <em>P</em>. 3. Pastikan <em>det(P) ≠ 0</em> lalu hitung <em>(Ã, B̃, C̃)</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>A = [[0, 1], [-2, -3]]</em>, vektor eigen untuk λ = -1 dan -2 membentuk <em>P = [[1, 1], [-1, -2]]</em>, menghasilkan <em>Ã = diag(-1, -2)</em>. <strong>Latihan:</strong> Apakah fungsi alih <em>G(s)</em> berubah akibat transformasi <em>P</em>? <em>Jawaban:</em> Tidak berubah (invarian).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kondisioning numerik untuk matriks nyaris defektif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.E (<em>Bentuk kanonis teramati (observable canonical form)</em>) dan memasok landasan bagi Bab 2.A (<em>Sifat fundamental matriks transisi keadaan e^(At)</em>). Rujukan: [S5] Bab 3; [S7] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus <em>PAP<sup>-1</sup></em> terbalik dengan <em>P<sup>-1</sup>AP</em> saat menerapkan substitusi <em>x = Pz</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Matriks Transisi Keadaan dan Solusi Persamaan Keadaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas solusi eksak respons bebas maupun respons paksa sistem LTI melalui matriks eksponensial <em>e<sup>At</sup></em>.</p>

<details>
<summary><h3>A. Sifat fundamental matriks transisi keadaan e^(At)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan enam sifat aljabar utama matriks eksponensial yang mengatur evolusi vektor keadaan dari waktu ke waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi deret pangkat matriks</li>
    <li>Sifat identitas <em>Φ(0) = I</em></li>
    <li>Sifat semigrup <em>Φ(t<sub>1</sub> + t<sub>2</sub>) = Φ(t<sub>1</sub>)Φ(t<sub>2</sub>)</em></li>
    <li>Invers eksak <em>Φ(t)<sup>-1</sup> = Φ(-t)</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Φ(t) = e<sup>At</sup></em> = matriks transisi keadaan; <em>I</em> = matriks identitas ukuran <em>n × n</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat komutatif <em>AB = BA</em> sebelum memecah eksponensial. 2. Gunakan sifat <em>Φ(t) = e<sup>At</sup></em> hanya untuk sistem LTI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>A = [[0, 1], [-2, -3]]</em>, evaluasi pada <em>t</em> = 0,5 s memberi <em>Φ(0,5) = [[0,8452, 0,2387], [-0,4773, 0,1292]]</em>. <strong>Latihan:</strong> Hitung <em>Φ(0)</em> untuk sistem orde-3. <em>Jawaban:</em> Matriks identitas <em>I<sub>3</sub></em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk matriks keadaan konstan (LTI).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 1.F (<em>Transformasi keserupaan (similarity transformation) dan bentuk diagonal</em>) dan memasok landasan bagi Bab 2.B (<em>Perhitungan e^(At) dengan transformasi Laplace</em>). Rujukan: [S1] Bab 9.4; [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan <em>e<sup>(A+B)t</sup> = e<sup>At</sup> e<sup>Bt</sup></em> berlaku umum padahal hanya benar jika <em>AB = BA</em>.</p>

</details>

<details>
<summary><h3>B. Perhitungan e^(At) dengan transformasi Laplace</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung <em>e<sup>At</sup></em> secara sistematis dengan mengambil invers Laplace dari matriks resolven <em>(sI - A)<sup>-1</sup></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan matriks resolven <em>(sI - A)</em></li>
    <li>Invers matriks dan pecahan parsial tiap elemen</li>
    <li>Verifikasi batas awal <em>t → 0<sup>+</sup></em></li>
    <li>Pemeriksaan turunan <em>dΦ/dt = AΦ(t)</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>(sI - A)<sup>-1</sup></em> = matriks resolven; <em>L<sup>-1</sup>{·}</em> = transformasi Laplace invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk <em>sI - A</em>. 2. Hitung invers <em>adj(sI-A)/det(sI-A)</em>. 3. Ambil Laplace invers elemen per elemen dan uji <em>Φ(0) = I</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>A = [[0, 1], [-2, -3]]</em>, determinan <em>det(sI - A) = (s+1)(s+2)</em> dan elemen (1,1) adalah <em>2e<sup>-t</sup> - e<sup>-2t</sup></em> = 0,8452 saat <em>t</em> = 0,5 s. <strong>Latihan:</strong> Sebutkan nilai <em>Φ<sub>11</sub>(t)</em> saat <em>t</em> = 0. <em>Jawaban:</em> 2(1) - 1 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis secara manual untuk sistem hingga orde-3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 2.A (<em>Sifat fundamental matriks transisi keadaan e^(At)</em>) dan memasok landasan bagi Bab 2.C (<em>Metode Cayley–Hamilton untuk menghitung fungsi matriks</em>). Rujukan: [S1] Bab 9.4; [S3] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan transpos matriks kofaktor saat menghitung adjoin untuk memperoleh invers <em>(sI - A)<sup>-1</sup></em>.</p>

</details>

<details>
<summary><h3>C. Metode Cayley–Hamilton untuk menghitung fungsi matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan teorema Cayley–Hamilton agar deret tak hingga <em>e<sup>At</sup></em> tereduksi menjadi polinomial matriks berderajat <em>n - 1</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik <em>Δ(λ) = 0</em></li>
    <li>Sisa pembagian <em>e<sup>λt</sup></em> terhadap <em>Δ(λ)</em></li>
    <li>Penentuan koefisien <em>α<sub>0</sub>(t), ..., α<sub>n-1</sub>(t)</em></li>
    <li>Modifikasi turunan untuk nilai eigen kembar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Δ(λ) = det(λI - A)</em>; <em>α<sub>k</sub>(t)</em> = koefisien skalar fungsi waktu pada ekspansi <em>e<sup>At</sup> = Σ α<sub>k</sub>(t) A<sup>k</sup></em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari semua nilai eigen <em>A</em>. 2. Susun sistem persamaan linier untuk <em>α<sub>k</sub>(t)</em> dari <em>e<sup>λ<sub>i</sub>t</sup> = Σ α<sub>k</sub>(t) λ<sub>i</sub><sup>k</sup></em>. 3. Kalikan dengan pangkat matriks <em>A<sup>k</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk orde-2 (λ = -1, -2): <em>e<sup>At</sup> = α<sub>0</sub>(t)I + α<sub>1</sub>(t)A</em> dengan <em>α<sub>0</sub> = 2e<sup>-t</sup> - e<sup>-2t</sup></em> dan <em>α<sub>1</sub> = e<sup>-t</sup> - e<sup>-2t</sup></em>. <strong>Latihan:</strong> Evaluasi <em>α<sub>1</sub>(0,5)</em>. <em>Jawaban:</em> 0,6065 - 0,3679 = 0,2387.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi algoritma Padé untuk komputasi numerik besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 2.B (<em>Perhitungan e^(At) dengan transformasi Laplace</em>) dan memasok landasan bagi Bab 2.D (<em>Solusi respons input nol (zero-input) dan keadaan nol (zero-state)</em>). Rujukan: [S1] Bab 9.4; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penurunan persamaan tambahan terhadap <em>λ</em> saat muncul nilai eigen kembar sehingga koefisien tidak unik.</p>

</details>

<details>
<summary><h3>D. Solusi respons input nol (zero-input) dan keadaan nol (zero-state)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan evolusi total vektor keadaan <em>x(t)</em> menjadi komponen akibat kondisi awal dan komponen akibat masukan kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Respons bebas <em>x<sub>zi</sub>(t) = e<sup>At</sup> x(0)</em></li>
    <li>Integral konvolusi <em>x<sub>zs</sub>(t)</em></li>
    <li>Superposisi respons total pada sistem LTI</li>
    <li>Persamaan keluaran total <em>y(t)</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x<sub>zi</sub>(t)</em> = respons input nol; <em>x<sub>zs</sub>(t)</em> = respons keadaan nol; <em>τ</em> = variabel integrasi semu [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>e<sup>At</sup></em>. 2. Kalikan dengan <em>x(0)</em> untuk respons bebas. 3. Integralkan <em>e<sup>A(t-τ)</sup> B u(τ) dτ</em> dari 0 hingga <em>t</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>x(0) = [1, 0]<sup>T</sup></em> dan <em>u(t) = 0</em>, pada <em>t</em> = 0,5 s diperoleh <em>x(0,5) = [0,8452, -0,4773]<sup>T</sup></em>. <strong>Latihan:</strong> Berapa nilai <em>x<sub>zs</sub>(0)</em> untuk masukan terbatas? <em>Jawaban:</em> Vektor nol [0, 0]<sup>T</sup>.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sinyal masukan terintegrasi secara lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 2.C (<em>Metode Cayley–Hamilton untuk menghitung fungsi matriks</em>) dan memasok landasan bagi Bab 2.E (<em>Diskretisasi eksak persamaan keadaan (zero-order hold)</em>). Rujukan: [S2] Bab 3; [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan <em>e<sup>Aτ</sup></em> alih-alih <em>e<sup>A(t-τ)</sup></em> di dalam integral konvolusi respons paksa.</p>

</details>

<details>
<summary><h3>E. Diskretisasi eksak persamaan keadaan (zero-order hold)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi model ruang keadaan kontinu menjadi persamaan beda diskret dengan waktu cuplik <em>T<sub>s</sub></em> untuk implementasi kontroler digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus matriks diskret <em>A<sub>d</sub> = e<sup>AT<sub>s</sub></sup></em></li>
    <li>Integral matriks masukan <em>B<sub>d</sub></em></li>
    <li>Penyederhanaan <em>B<sub>d</sub> = A<sup>-1</sup>(A<sub>d</sub> - I)B</em> bila <em>A</em> invertibel</li>
    <li>Pemetaan kutub kontinu ke bidang-<em>z</em>: <em>z = e<sup>sT<sub>s</sub></sup></em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>T<sub>s</sub></em> = periode pencuplikan [s]; <em>A<sub>d</sub>, B<sub>d</sub></em> = matriks keadaan dan masukan diskret pada indeks <em>k</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih <em>T<sub>s</sub></em> minimal 10× lebih cepat dari konstanta waktu tercepat. 2. Hitung <em>A<sub>d</sub> = e<sup>AT<sub>s</sub></sup></em>. 3. Hitung <em>B<sub>d</sub></em> dengan integral eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>T<sub>s</sub></em> = 0,5 s dan <em>A = [[0, 1], [-2, -3]]</em>, kutub kontinu -1 dan -2 berpindah ke <em>z = e<sup>-0,5</sup></em> = 0,6065 dan <em>e<sup>-1</sup></em> = 0,3679 (keduanya di dalam lingkaran satuan). <strong>Latihan:</strong> Apakah sistem diskret tersebut stabil? <em>Jawaban:</em> Ya, karena |<em>z</em>| &lt; 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan masukan konstan sepanjang interval cuplik (ZOH).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 2.D (<em>Solusi respons input nol (zero-input) dan keadaan nol (zero-state)</em>) dan memasok landasan bagi Bab 3.A (<em>Definisi formal controllability keadaan dan keluaran</em>). Rujukan: [S4] Bab 8; [S7] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi Euler maju untuk <em>T<sub>s</sub></em> besar yang dapat mengubah kutub stabil kontinu menjadi tidak stabil di bidang-<em>z</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Konsep dan Uji Controllability (Keterkendalian)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kriteria Kalman dan PBH untuk menentukan apakah seluruh mode sistem dapat digerakkan oleh masukan kontrol.</p>

<details>
<summary><h3>A. Definisi formal controllability keadaan dan keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara kemampuan mengemudikan seluruh vektor keadaan (<em>state controllability</em>) dengan hanya mengarahkan keluaran (<em>output controllability</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi perpindahan keadaan dalam waktu berhingga</li>
    <li>Perbedaan <em>complete controllability</em> dan <em>stabilizability</em></li>
    <li>Hubungan keterkendalian keadaan terhadap keluaran</li>
    <li>Makna fisik mode tak terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x(t<sub>0</sub>) → x(t<sub>f</sub>)</em> = transisi keadaan terarah; <em>t<sub>f</sub> - t<sub>0</sub></em> = horizon waktu berhingga [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah sasaran desain mengontrol seluruh keadaan internal atau hanya keluaran terukur. 2. Uji peringkat matriks Kalman yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dengan dua massa terhubung paralel identik terhadap satu gaya memiliki dua keadaan yang tak dapat digerakkan independen, sehingga tidak <em>state-controllable</em> penuh. <strong>Latihan:</strong> Apakah sistem <em>stabilizable</em> harus <em>controllable</em> penuh? <em>Jawaban:</em> Tidak, asalkan seluruh mode tak terkendali stabil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali dengan kendala saturasi aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 2.E (<em>Diskretisasi eksak persamaan keadaan (zero-order hold)</em>) dan memasok landasan bagi Bab 3.B (<em>Matriks keterkendalian Kalman dan uji peringkat penuh</em>). Rujukan: [S1] Bab 9.6; [S8] Bag. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap sistem yang stabil secara alami otomatis terkendali oleh masukan luar.</p>

</details>

<details>
<summary><h3>B. Matriks keterkendalian Kalman dan uji peringkat penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan uji klasik Kalman <em>rank(C<sub>o</sub>) = n</em> untuk memastikan eksistensi sinyal kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi matriks <em>C<sub>o</sub> = [B, AB, ..., A<sup>n-1</sup>B]</em></li>
    <li>Uji determinan untuk sistem SISO</li>
    <li>Uji peringkat kolom untuk sistem MIMO</li>
    <li>Penerapan teorema Cayley–Hamilton untuk batas pangkat <em>n-1</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>C<sub>o</sub></em> ∈ ℝ<sup><em>n×nm</em></sup> = matriks keterkendalian Kalman; <em>rank(C<sub>o</sub>)</em> = jumlah kolom bebas linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>AB, A<sup>2</sup>B, ..., A<sup>n-1</sup>B</em>. 2. Gabungkan secara horizontal membentuk <em>C<sub>o</sub></em>. 3. Uji apakah <em>rank(C<sub>o</sub>) = n</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>A = [[0, 1], [-2, -3]]</em> dan <em>B = [[0], [1]]</em>, diperoleh <em>C<sub>o</sub> = [[0, 1], [1, -3]]</em> dengan <em>det(C<sub>o</sub>) = -1 ≠ 0</em> dan <em>rank = 2</em> (terkendali penuh). <strong>Latihan:</strong> Bagaimana status bila <em>A = diag(-1, -2)</em> dan <em>B = [[1], [0]]</em>? <em>Jawaban:</em> <em>rank(C<sub>o</sub>) = 1 &lt; 2</em> (tidak terkendali).</p>

  <h4>Batas Cakupan</h4>
  <p>Sensitif terhadap pembulatan numerik pada sistem berorde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 3.A (<em>Definisi formal controllability keadaan dan keluaran</em>) dan memasok landasan bagi Bab 3.C (<em>Uji Popov–Belevitch–Hautus (PBH) untuk identifikasi mode</em>). Rujukan: [S1] Bab 9.6; [S8] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji sampai matriks <em>A<sup>n</sup>B</em> tanpa menyadari pangkat di atas <em>n-1</em> selalu kombinasi linier dari kolom sebelumnya.</p>

</details>

<details>
<summary><h3>C. Uji Popov–Belevitch–Hautus (PBH) untuk identifikasi mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan uji peringkat PBH pada tiap nilai eigen untuk menemukan mode spesifik mana yang tidak terkendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi <em>rank([λ<sub>i</sub>I - A, B]) = n</em></li>
    <li>Identifikasi vektor eigen kiri yang ortogonal terhadap <em>B</em></li>
    <li>Keunggulan uji PBH dibanding uji Kalman</li>
    <li>Keterkaitan langsung dengan uji <em>stabilizability</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>λ<sub>i</sub></em> = nilai eigen matriks <em>A</em>; <em>v<sub>i</sub><sup>T</sup></em> = vektor eigen kiri sehingga <em>v<sub>i</sub><sup>T</sup>A = λ<sub>i</sub>v<sub>i</sub><sup>T</sup></em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung seluruh nilai eigen <em>λ<sub>i</sub></em> dari <em>A</em>. 2. Bentuk matriks <em>[λ<sub>i</sub>I - A, B]</em>. 3. Periksa peringkatnya untuk setiap <em>λ<sub>i</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>A = diag(-1, -2)</em> dan <em>B = [[1], [0]]</em>, uji untuk <em>λ = -2</em> memberi <em>[[-1, 0, 1], [0, 0, 0]]</em> dengan peringkat 1 &lt; 2, menunjukkan mode -2 tak terkendali. <strong>Latihan:</strong> Apakah sistem tersebut <em>stabilizable</em>? <em>Jawaban:</em> Ya, karena mode tak terkendali berada di <em>λ = -2 &lt; 0</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan nilai eigen <em>A</em> sudah diketahui terlebih dahulu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 3.B (<em>Matriks keterkendalian Kalman dan uji peringkat penuh</em>) dan memasok landasan bagi Bab 3.D (<em>Hubungan pencoretan kutub-nol dan hilangnya controllability</em>). Rujukan: [S5] Bab 6; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji peringkat <em>[λI - A, B]</em> pada nilai skalar sembarang alih-alih tepat di seluruh nilai eigen matriks <em>A</em>.</p>

</details>

<details>
<summary><h3>D. Hubungan pencoretan kutub-nol dan hilangnya controllability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pembatalan faktor pembilang dan penyebut pada fungsi alih mengindikasikan mode internal yang terputus dari masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis realisasi tak minimal</li>
    <li>Contoh pembatalan kutub-nol pada orde-2</li>
    <li>Bahaya pencoretan kutub tidak stabil di separuh kanan bidang-<em>s</em></li>
    <li>Perbedaan bentuk <em>controllable</em> vs <em>observable</em> saat ada pencoretan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>z<sub>k</sub> = p<sub>k</sub></em> = kondisi pembatalan nol dan kutub pada fungsi alih <em>G(s)</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan pembilang dan penyebut <em>G(s)</em>. 2. Periksa faktor yang sama. 3. Uji matriks <em>C<sub>o</sub></em> dan <em>O<sub>b</sub></em> pada realisasi ruang keadaan terkait.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>G(s) = (s + 2)/[(s + 1)(s + 2)]</em>, realisasi orde-2 selalu gagal minimal (entah kehilangan <em>controllability</em> atau <em>observability</em> pada mode <em>λ = -2</em>). <strong>Latihan:</strong> Apakah mode <em>λ = -2</em> terlihat di respons keluaran jika kondisi awal nol? <em>Jawaban:</em> Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sistem LTI SISO.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 3.C (<em>Uji Popov–Belevitch–Hautus (PBH) untuk identifikasi mode</em>) dan memasok landasan bagi Bab 3.E (<em>Kondisioning numerik dan Gramian keterkendalian</em>). Rujukan: [S1] Bab 9.6; [S3] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret kutub tidak stabil dengan nol tepat di sebelahnya pada diagram blok tanpa menyadari mode internal tetap membengkak.</p>

</details>

<details>
<summary><h3>E. Kondisioning numerik dan Gramian keterkendalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa mudah keadaan digerakkan menggunakan nilai singular matriks Kalman dan Gramian keterkendalian <em>W<sub>c</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Gramian <em>W<sub>c</sub>(t)</em> untuk sistem stabil</li>
    <li>Energi kontrol minimum berbasis <em>W<sub>c</sub><sup>-1</sup></em></li>
    <li>Bilangan kondisi (<em>condition number</em>) sebagai ukuran praktis</li>
    <li>Bahaya mengandalkan peringkat biner di komputer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>W<sub>c</sub> = ∫ e<sup>Aτ</sup> BB<sup>T</sup> e<sup>A<sup>T</sup>τ</sup> dτ</em>; <em>κ(C<sub>o</sub>) = σ<sub>max</sub>/σ<sub>min</sub></em> = bilangan kondisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan persamaan Lyapunov <em>AW<sub>c</sub> + W<sub>c</sub>A<sup>T</sup> + BB<sup>T</sup> = 0</em> untuk sistem stabil. 2. Periksa rasio nilai eigen terbesar ke terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meskipun secara teoritis <em>rank(C<sub>o</sub>) = n</em>, bila <em>κ(C<sub>o</sub>) &gt; 10<sup>8</sup></em> maka usaha aktuator nyata untuk memindahkan kutub akan menyebabkan saturasi ekstrem. <strong>Latihan:</strong> Apakah <em>W<sub>c</sub></em> selalu definit positif untuk sistem stabil yang terkendali? <em>Jawaban:</em> Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi penempatan aktuator lanjut (Buku 78).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 3.D (<em>Hubungan pencoretan kutub-nol dan hilangnya controllability</em>) dan memasok landasan bagi Bab 4.A (<em>Definisi observability dan peran pengukuran keluaran</em>). Rujukan: [S4] Bab 7; [S7] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem mudah dikontrol hanya karena <em>det(C<sub>o</sub>) = 10<sup>-12</sup> ≠ 0</em> secara aritmetika presisi ganda.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Konsep dan Uji Observability (Keteramatan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas syarat agar seluruh keadaan internal dapat direkonstruksi secara unik dari riwayat masukan dan keluaran terukur.</p>

<details>
<summary><h3>A. Definisi observability dan peran pengukuran keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan konsep kemampuan menentukan kondisi awal <em>x(0)</em> secara unik dari pengukuran <em>y(t)</em> dan <em>u(t)</em> selama waktu berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah rekonstruksi keadaan dari sensor terbatas</li>
    <li>Perbedaan <em>observability</em> dan <em>detectability</em></li>
    <li>Peran matriks <em>C</em> sebagai proyeksi sensor</li>
    <li>Implikasi bagi desain pengamat keadaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>y(t) = Cx(t) + Du(t)</em>; <em>x(0)</em> = vektor keadaan awal yang hendak diidentifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan sinyal apa saja yang diukur sensor fisik. 2. Periksa apakah semua dinamika internal terpantul pada <em>y(t)</em> atau turunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem massa–pegas–peredam dengan hanya sensor posisi (<em>C = [1, 0]</em>), kecepatan tetap dapat diamati karena kecepatan merupakan turunan langsung posisi. <strong>Latihan:</strong> Bagaimana bila hanya sensor kecepatan yang dipasang? <em>Jawaban:</em> Posisi tidak dapat diamati (konstanta integrasi hilang).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan sinyal pengukuran bebas derau acak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 3.E (<em>Kondisioning numerik dan Gramian keterkendalian</em>) dan memasok landasan bagi Bab 4.B (<em>Matriks keteramatan Kalman dan uji peringkat baris</em>). Rujukan: [S1] Bab 9.6; [S8] Bag. 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua variabel keadaan harus dipasang sensor fisik tersendiri agar dapat digunakan dalam umpan balik keadaan.</p>

</details>

<details>
<summary><h3>B. Matriks keteramatan Kalman dan uji peringkat baris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan uji peringkat matriks <em>O<sub>b</sub></em> guna membuktikan apakah sistem teramati penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur matriks <em>O<sub>b</sub> = [C; CA; ...; CA<sup>n-1</sup>]</em></li>
    <li>Uji determinan untuk sistem satu keluaran</li>
    <li>Uji peringkat untuk sistem multi-keluaran</li>
    <li>Interpretasi ruang nol (<em>nullspace</em>) dari <em>O<sub>b</sub></em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>O<sub>b</sub></em> ∈ ℝ<sup><em>np×n</em></sup> = matriks keteramatan Kalman; <em>ker(O<sub>b</sub>)</em> = subruang tak teramati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>CA, CA<sup>2</sup>, ..., CA<sup>n-1</sup></em>. 2. Tumpuk secara vertikal membentuk <em>O<sub>b</sub></em>. 3. Uji apakah <em>rank(O<sub>b</sub>) = n</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>A = [[0, 1], [-2, -3]]</em> dan <em>C = [1, 0]</em>, diperoleh <em>O<sub>b</sub> = [[1, 0], [0, 1]]</em> dengan <em>det(O<sub>b</sub>) = 1</em> dan <em>rank = 2</em> (teramati penuh). <strong>Latihan:</strong> Berapa peringkat <em>O<sub>b</sub></em> bila <em>C = [0, 1]</em>? <em>Jawaban:</em> <em>rank([[0, 1], [-2, -3]]) = 2</em> (pada sistem dengan pegas <em>k ≠ 0</em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas derau pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 4.A (<em>Definisi observability dan peran pengukuran keluaran</em>) dan memasok landasan bagi Bab 4.C (<em>Uji PBH untuk keteramatan dan sifat detectability</em>). Rujukan: [S1] Bab 9.6; [S3] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun matriks <em>O<sub>b</sub></em> secara horizontal seperti <em>C<sub>o</sub></em> sehingga dimensi tidak sesuai untuk sistem multi-keluaran.</p>

</details>

<details>
<summary><h3>C. Uji PBH untuk keteramatan dan sifat detectability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan uji PBH untuk memetakan mode mana yang tersembunyi dari sensor dan apakah mode tersebut stabil secara alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi <em>rank([λ<sub>i</sub>I - A; C]) = n</em></li>
    <li>Identifikasi vektor eigen kanan yang berada di <em>ker(C)</em></li>
    <li>Definisi <em>detectability</em> bagi mode tak teramati</li>
    <li>Perbandingan ketahanan numerik dengan <em>O<sub>b</sub></em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>i</sub></em> = vektor eigen kanan <em>A</em>; syarat tak teramati: <em>Cv<sub>i</sub> = 0</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai eigen <em>λ<sub>i</sub></em> dari <em>A</em>. 2. Tumpuk <em>λ<sub>i</sub>I - A</em> di atas <em>C</em>. 3. Uji peringkat kolomnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika suatu mode tak teramati berada di <em>λ = -5</em> (separuh kiri bidang-<em>s</em>), sistem tidak <em>observable</em> namun tetap <em>detectable</em> sehingga error pengamat tetap meluruh ke nol. <strong>Latihan:</strong> Bolehkah membangun pengamat untuk mode tak teramati di <em>λ = +1</em>? <em>Jawaban:</em> Tidak boleh (tidak <em>detectable</em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan filter Kalman penuh untuk estimasi stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 4.B (<em>Matriks keteramatan Kalman dan uji peringkat baris</em>) dan memasok landasan bagi Bab 4.D (<em>Prinsip dualitas Kalman antara controllability dan observability</em>). Rujukan: [S5] Bab 6; [S9] Bag. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan vektor eigen kiri alih-alih vektor eigen kanan saat mencari mode yang hilang dari sensor keluaran.</p>

</details>

<details>
<summary><h3>D. Prinsip dualitas Kalman antara controllability dan observability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan simetri matematis antara pasangan <em>(A, B)</em> dan pasangan dual <em>(A<sup>T</sup>, C<sup>T</sup>)</em> untuk mempercepat analisis dan desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan dual <em>A ↔ A<sup>T</sup></em> dan <em>B ↔ C<sup>T</sup></em></li>
    <li>Kesetaraan <em>O<sub>b</sub>(A, C) = C<sub>o</sub>(A<sup>T</sup>, C<sup>T</sup>)<sup>T</sup></em></li>
    <li>Aplikasi langsung rumus <em>pole placement</em> untuk desain gain pengamat <em>L</em></li>
    <li>Keuntungan menguasai satu algoritma untuk dua tugas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>(A<sub>d</sub>, B<sub>d</sub>) = (A<sup>T</sup>, C<sup>T</sup>)</em> = sistem dual untuk perancangan pengamat <em>L = K<sub>dual</sub><sup>T</sup></em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan <em>A<sup>T</sup></em> dan <em>C<sup>T</sup></em> ke prosedur desain <em>pole placement</em>. 2. Transpos vektor gain hasil untuk memperoleh matriks <em>L</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk sistem <em>A = [[0, 1], [-2, -3]]</em> dan <em>C = [1, 0]</em>, dualitas memastikan nilai eigen <em>A - LC</em> sama persis dengan <em>A<sup>T</sup> - C<sup>T</sup>L<sup>T</sup></em>. <strong>Latihan:</strong> Jika <em>K<sub>dual</sub> = [19, 61]</em>, tuliskan matriks <em>L</em>. <em>Jawaban:</em> <em>L = [[19], [61]]</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tepat untuk sistem linier berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 4.C (<em>Uji PBH untuk keteramatan dan sifat detectability</em>) dan memasok landasan bagi Bab 4.E (<em>Pemilihan sensor minimal dan kasus tak teramati fisik</em>). Rujukan: [S1] Bab 9.6; [S8] Bag. 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan operasi transpos akhir saat mengubah gain <em>K<sub>dual</sub></em> menjadi gain pengamat <em>L</em>.</p>

</details>

<details>
<summary><h3>E. Pemilihan sensor minimal dan kasus tak teramati fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kombinasi sensor fisik terkecil yang tetap menjamin peringkat penuh matriks <em>O<sub>b</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi kandidat sensor posisi, kecepatan, arus</li>
    <li>Deteksi simetri fisik yang merusak keteramatan</li>
    <li>Biaya perangkat keras versus kekokohan pengamatan</li>
    <li>Studi ringkas bandul terbalik dan motor DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>p<sub>min</sub></em> = jumlah sensor minimum agar <em>rank(O<sub>b</sub>) = n</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua sensor yang tersedia secara fisik. 2. Uji peringkat <em>O<sub>b</sub></em> dari kombinasi 1 sensor sebelum menambah sensor kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada motor DC terbebani (posisi θ, kecepatan ω, arus i), pengukuran posisi sudut θ saja secara teori sudah memberi <em>rank(O<sub>b</sub>) = 3</em> (teramati penuh). <strong>Latihan:</strong> Mengapa sering tetap ditambahkan sensor arus di industri? <em>Jawaban:</em> Untuk menolak derau numerik dan proteksi torsi lebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempatan sensor optimal berbasis kovarians derau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 4.D (<em>Prinsip dualitas Kalman antara controllability dan observability</em>) dan memasok landasan bagi Bab 5.A (<em>Empat subruang struktural dekomposisi Kalman</em>). Rujukan: [S2] Bab 11; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sensor mahal di titik simetri mekanis yang membuat dua mode getaran berlawanan saling meniadakan pada bacaan sensor.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Dekomposisi Kalman Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memisahkan ruang keadaan secara struktural menjadi empat subruang berdasarkan kombinasi sifat terkendali dan teramati.</p>

<details>
<summary><h3>A. Empat subruang struktural dekomposisi Kalman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami partisi vektor keadaan menjadi komponen <em>co</em>, <em>cō</em>, <em>c̄o</em>, dan <em>c̄ō</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subruang terkendali dan teramati (<em>co</em>)</li>
    <li>Subruang terkendali namun tak teramati (<em>cō</em>)</li>
    <li>Subruang tak terkendali namun teramati (<em>c̄o</em>)</li>
    <li>Subruang tak terkendali dan tak teramati (<em>c̄ō</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>R<sub>c</sub></em> = subruang terkendali (<em>im(C<sub>o</sub>)</em>); <em>N<sub>o</sub></em> = subruang tak teramati (<em>ker(O<sub>b</sub>)</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung basis <em>R<sub>c</sub></em> dan <em>N<sub>o</sub></em>. 2. Bentuk irisan dan komplemen ortogonal untuk menyusun basis transformasi <em>T</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Hanya blok subruang <em>co</em> (terkendali dan teramati) yang berkontribusi pada fungsi alih input–output <em>G(s) = C<sub>co</sub>(sI - A<sub>co</sub>)<sup>-1</sup>B<sub>co</sub> + D</em>. <strong>Latihan:</strong> Subruang mana yang terhubung ke keluaran tetapi kebal terhadap masukan? <em>Jawaban:</em> <em>c̄o</em> (tak terkendali namun teramati).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengantar konseptual dan contoh orde rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 4.E (<em>Pemilihan sensor minimal dan kasus tak teramati fisik</em>) dan memasok landasan bagi Bab 5.B (<em>Konstruksi transformasi dekomposisi keterkendalian</em>). Rujukan: [S5] Bab 6; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keempat subruang harus selalu memiliki dimensi lebih dari nol pada setiap sistem fisik.</p>

</details>

<details>
<summary><h3>B. Konstruksi transformasi dekomposisi keterkendalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks transformasi <em>P</em> untuk memisahkan bagian terkendali dari bagian yang terputus dari masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan <em>r</em> kolom bebas linier dari <em>C<sub>o</sub></em></li>
    <li>Penambahan <em>n - r</em> vektor bebas linier sembarang</li>
    <li>Bentuk blok segitiga atas matriks <em>(Ã, B̃, C̃)</em></li>
    <li>Uji kutub tetap (<em>fixed modes</em>) pada blok tak terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>r = rank(C<sub>o</sub>)</em> = dimensi subruang terkendali; <em>A<sub>c̄</sub></em> = matriks dinamika mode tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun basis kolom <em>C<sub>o</sub></em> menjadi <em>P<sub>1</sub></em>. 2. Lengkapi dengan <em>P<sub>2</sub></em> hingga <em>P = [P<sub>1</sub>, P<sub>2</sub>]</em> tak singular. 3. Hitung <em>Ã = P<sup>-1</sup>AP</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada bentuk hasil transformasi, blok kanan-bawah <em>A<sub>22</sub></em> memiliki nilai eigen yang tidak dapat digeser oleh umpan balik keadaan <em>u = -Kx</em> apa pun. <strong>Latihan:</strong> Bagaimana isi blok bawah <em>B̃<sub>2</sub></em>? <em>Jawaban:</em> Seluruhnya nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi SVD stabil untuk matriks berdimensi ratusan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 5.A (<em>Empat subruang struktural dekomposisi Kalman</em>) dan memasok landasan bagi Bab 5.C (<em>Konstruksi transformasi dekomposisi keteramatan</em>). Rujukan: [S5] Bab 6.3; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih vektor pelengkap <em>P<sub>2</sub></em> yang masih bergantung linier pada kolom <em>P<sub>1</sub></em> sehingga <em>P</em> menjadi singular.</p>

</details>

<details>
<summary><h3>C. Konstruksi transformasi dekomposisi keteramatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan keadaan yang dapat dilihat oleh sensor dari keadaan yang berada di ruang nol matriks <em>O<sub>b</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian basis ruang nol <em>ker(O<sub>b</sub>)</em></li>
    <li>Struktur blok segitiga bawah hasil transformasi</li>
    <li>Pemeriksaan <em>C̃<sub>2</sub> = 0</em> pada blok tak teramati</li>
    <li>Interpretasi respons sensor terhadap kondisi awal internal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>q = rank(O<sub>b</sub>)</em> = dimensi subruang teramati; <em>n - q</em> = dimensi <em>ker(O<sub>b</sub>)</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari basis <em>ker(O<sub>b</sub>)</em> sebagai kolom terakhir matriks transformasi. 2. Lengkapi dengan vektor bebas linier hingga penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika suatu keadaan berada di <em>ker(O<sub>b</sub>)</em>, perubahan nilainya pada <em>t</em> = 0 tidak akan pernah muncul di sinyal keluaran <em>y(t)</em> untuk waktu berapa pun. <strong>Latihan:</strong> Apakah mode tak teramati muncul di fungsi alih? <em>Jawaban:</em> Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem LTI kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 5.B (<em>Konstruksi transformasi dekomposisi keterkendalian</em>) dan memasok landasan bagi Bab 5.D (<em>Realisasi minimal dan sifat sistem irreducible</em>). Rujukan: [S5] Bab 6.3; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan vektor ruang nol pada bagian kiri matriks transformasi sehingga blok nol berada di sisi yang tertukar.</p>

</details>

<details>
<summary><h3>D. Realisasi minimal dan sifat sistem irreducible</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat agar suatu representasi ruang keadaan berukuran sekecil mungkin yang masih tepat mewakili fungsi alih <em>G(s)</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Kalman: minimal jika dan hanya jika <em>co</em></li>
    <li>Penghapusan mode <em>cō, c̄o, c̄ō</em></li>
    <li>Keunikan realisasi minimal hingga transformasi keserupaan</li>
    <li>Keterkaitan dengan derajat McMillan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>n<sub>min</sub></em> = orde realisasi minimal = dimensi blok <em>co</em> dalam dekomposisi Kalman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan dekomposisi Kalman. 2. Ekstrak sub-model <em>(A<sub>co</sub>, B<sub>co</sub>, C<sub>co</sub>, D)</em>. 3. Pastikan kedua peringkat <em>C<sub>o</sub></em> dan <em>O<sub>b</sub></em> sama dengan <em>n<sub>min</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Model orde-3 yang memiliki satu mode tak terkendali dan stabil cukup diwakili oleh realisasi minimal orde-2 untuk perancangan fungsi alih. <strong>Latihan:</strong> Apakah dua realisasi minimal dari fungsi alih yang sama selalu serupa? <em>Jawaban:</em> Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi model hampiran (<em>balanced truncation</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 5.C (<em>Konstruksi transformasi dekomposisi keteramatan</em>) dan memasok landasan bagi Bab 5.E (<em>Implikasi dekomposisi Kalman bagi kendali industri</em>). Rujukan: [S5] Bab 6; [S8] Bag. 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang mode tak terkendali atau tak teramati yang tidak stabil (separuh kanan bidang-<em>s</em>) dari model keselamatan sistem nyata.</p>

</details>

<details>
<summary><h3>E. Implikasi dekomposisi Kalman bagi kendali industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan teori empat subruang dengan praktik rekayasa seperti deteksi kegagalan sensor dan pemilihan aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis mode resonansi struktur tersembunyi</li>
    <li>Dampak <em>fixed modes</em> pada sistem terdistribusi</li>
    <li>Checklist audit sebelum desain <em>pole placement</em></li>
    <li>Keterkaitan antara dekomposisi Kalman dan keamanan operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Fixed Mode</em> = nilai eigen sistem di blok <em>c̄</em> yang tidak terpengaruh oleh umpan balik keadaan linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa seluruh nilai eigen pada blok selain <em>co</em>. 2. Pastikan semuanya memiliki bagian riil negatif tegas sebelum melanjutkan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Apabila motor tidak mampu menggerakkan mode getar rangka yang berfrekuensi tinggi namun meredam cepat, insinyur cukup memastikan mode tersebut berada di subruang <em>c̄</em> yang stabil. <strong>Latihan:</strong> Apa syarat mutlak agar blok <em>c̄</em> boleh diabaikan saat desain regulator? <em>Jawaban:</em> Seluruh nilai eigennya stabil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kendali adaptif untuk perubahan parameter fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 5.D (<em>Realisasi minimal dan sifat sistem irreducible</em>) dan memasok landasan bagi Bab 6.A (<em>Konsep umpan balik keadaan penuh dan dinamika lingkar tertutup</em>). Rujukan: [S5] Bab 6; [S7] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mode <em>cō</em> yang tidak tampak di sensor aman untuk dibiarkan berosilasi tak terkendali hingga merusak struktur.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Desain Regulator dengan Pole Placement</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hukum umpan balik keadaan penuh <em>u = -Kx</em> untuk menempatkan seluruh kutub lingkar tertutup di lokasi target.</p>

<details>
<summary><h3>A. Konsep umpan balik keadaan penuh dan dinamika lingkar tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks sistem lingkar tertutup <em>A<sub>cl</sub> = A - BK</em> dan pengaruhnya terhadap kestabilan serta kecepatan respons.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi diagram blok <em>u = -Kx</em></li>
    <li>Persamaan karakteristik target <em>det(sI - A + BK) = 0</em></li>
    <li>Teorema eksistensi penempatan kutub sebarang</li>
    <li>Perbedaan dengan umpan balik keluaran PID klasik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>K</em> ∈ ℝ<sup><em>m×n</em></sup> = matriks penguatan umpan balik keadaan; <em>A<sub>cl</sub> = A - BK</em> = matriks lingkar tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji syarat <em>rank(C<sub>o</sub>) = n</em>. 2. Tentukan lokasi kutub target <em>{p<sub>1</sub>, ..., p<sub>n</sub>}</em> sesuai spesifikasi transien. 3. Selesaikan untuk <em>K</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>A = [[0, 1], [-2, -3]]</em>, <em>B = [[0], [1]]</em>, dan target kutub <em>-4, -5</em> (<em>s<sup>2</sup> + 9s + 20 = 0</em>), diperoleh <em>K = [18, 6]</em>. <strong>Latihan:</strong> Berapa nilai <em>A<sub>cl</sub></em>? <em>Jawaban:</em> <em>[[0, 1], [-20, -9]]</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh keadaan <em>x(t)</em> dapat diukur sempurna tanpa derau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 5.E (<em>Implikasi dekomposisi Kalman bagi kendali industri</em>) dan memasok landasan bagi Bab 6.B (<em>Penempatan kutub dengan penyamaan koefisien karakteristik</em>). Rujukan: [S1] Bab 10.2; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda positif <em>A + BK</em> saat menurunkan matriks lingkar tertutup dari hukum kontrol negatif <em>u = -Kx</em>.</p>

</details>

<details>
<summary><h3>B. Penempatan kutub dengan penyamaan koefisien karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan penguatan <em>K</em> secara langsung dengan menyamakan koefisien polinomial <em>det(sI - A + BK)</em> terhadap polinomial target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan polinomial target dari <em>ζ</em> dan <em>ω<sub>n</sub></em></li>
    <li>Penyusunan sistem persamaan linier untuk <em>k<sub>1</sub>, ..., k<sub>n</sub></em></li>
    <li>Penggunaan praktis untuk orde-2 dan orde-3</li>
    <li>Pemeriksaan kembali nilai eigen hasil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>φ(s) = s<sup>n</sup> + α<sub>1</sub>s<sup>n-1</sup> + ... + α<sub>n</sub></em> = polinomial karakteristik lingkar tertutup yang diinginkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspansi <em>det(sI - (A - BK))</em> secara simbolik. 2. Samakan koefisien tiap pangkat <em>s</em> dengan <em>φ(s)</em>. 3. Pecahkan untuk <em>k<sub>i</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Target <em>s = -4, -5</em> menghasilkan <em>2 + k<sub>1</sub> = 20 ⇒ k<sub>1</sub> = 18</em> dan <em>3 + k<sub>2</sub> = 9 ⇒ k<sub>2</sub> = 6</em>. <strong>Latihan:</strong> Cari <em>K</em> bila target kutub adalah <em>-3, -3</em> (<em>s<sup>2</sup> + 6s + 9</em>). <em>Jawaban:</em> <em>K = [7, 3]</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi panjang secara aljabar untuk sistem di atas orde-3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 6.A (<em>Konsep umpan balik keadaan penuh dan dinamika lingkar tertutup</em>) dan memasok landasan bagi Bab 6.C (<em>Metode transformasi ke bentuk kanonis terkendali</em>). Rujukan: [S1] Bab 10.2; [S3] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menjumlahkan tanda negatif pada suku <em>(s + 3 + k<sub>2</sub>)</em> saat menghitung determinan matriks 2×2.</p>

</details>

<details>
<summary><h3>C. Metode transformasi ke bentuk kanonis terkendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung <em>K</em> pada basis kanonis <em>(A<sub>c</sub>, B<sub>c</sub>)</em> yang mudah lalu mengembalikannya ke basis fisik semula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan matriks transformasi <em>T = C<sub>o</sub> W</em></li>
    <li>Perhitungan selisih koefisien <em>α<sub>i</sub> - a<sub>i</sub></em></li>
    <li>Pengembalian basis <em>K = K<sub>c</sub> T<sup>-1</sup></em></li>
    <li>Keunggulan sistematis untuk sistem orde menengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>K<sub>c</sub> = [α<sub>n</sub> - a<sub>n</sub>, ..., α<sub>1</sub> - a<sub>1</sub>]</em>; <em>T</em> = matriks transformasi dari bentuk fisik ke kanonis terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari koefisien karakteristik terbuka <em>a<sub>i</sub></em> dan target <em>α<sub>i</sub></em>. 2. Bentuk <em>T</em> dan pastikan tak singular. 3. Hitung <em>K = [α<sub>n</sub> - a<sub>n</sub>, ..., α<sub>1</sub> - a<sub>1</sub>] T<sup>-1</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk sistem yang sudah berbentuk kanonis terkendali, <em>T = I</em> sehingga <em>k<sub>1</sub> = 20 - 2 = 18</em> dan <em>k<sub>2</sub> = 9 - 3 = 6</em> langsung terbaca. <strong>Latihan:</strong> Apakah rumus ini berlaku jika <em>C<sub>o</sub></em> singular? <em>Jawaban:</em> Tidak berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem SISO.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 6.B (<em>Penempatan kutub dengan penyamaan koefisien karakteristik</em>) dan memasok landasan bagi Bab 6.D (<em>Rumus Ackermann untuk penempatan kutub SISO</em>). Rujukan: [S1] Bab 10.2; [S5] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan <em>K<sub>c</sub></em> dengan <em>T</em> alih-alih <em>T<sup>-1</sup></em> ketika mengembalikan penguatan ke koordinat fisik.</p>

</details>

<details>
<summary><h3>D. Rumus Ackermann untuk penempatan kutub SISO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan formula tertutup Ackermann untuk menghitung vektor penguatan <em>K</em> secara langsung tanpa transformasi koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi polinomial matriks <em>φ(A)</em></li>
    <li>Struktur baris pemilih <em>e<sub>n</sub><sup>T</sup> = [0 ... 0 1]</em></li>
    <li>Pembuktian ringkas melalui Cayley–Hamilton</li>
    <li>Peringatan kondisioning numerik untuk <em>n &gt; 6</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>K = [0 ... 0 1] C<sub>o</sub><sup>-1</sup> φ(A)</em> = rumus Ackermann (1972) untuk sistem SISO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>C<sub>o</sub><sup>-1</sup></em>. 2. Evaluasi matriks <em>φ(A) = A<sup>n</sup> + α<sub>1</sub>A<sup>n-1</sup> + ... + α<sub>n</sub>I</em>. 3. Kalikan dari kiri dengan baris terakhir <em>C<sub>o</sub><sup>-1</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>φ(A) = A<sup>2</sup> + 9A + 20I</em> pada <em>A = [[0, 1], [-2, -3]]</em> dan <em>C<sub>o</sub> = [[0, 1], [1, -3]]</em>, hasil eksak adalah <em>K = [18, 6]</em>. <strong>Latihan:</strong> Apakah <em>φ(A)</em> bernilai nol bila kutub target sama dengan kutub terbuka? <em>Jawaban:</em> Ya (Cayley–Hamilton), sehingga <em>K = [0, 0]</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu masukan (SISO); untuk MIMO gunakan metode penempatan eigenstruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 6.C (<em>Metode transformasi ke bentuk kanonis terkendali</em>) dan memasok landasan bagi Bab 6.E (<em>Pemilihan lokasi kutub target dan kendala usaha aktuator</em>). Rujukan: [S1] Bab 10.2; [S10] Hal. 297.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta skalar <em>α<sub>n</sub></em> tanpa mengalikannya dengan matriks identitas <em>I</em> saat mengevaluasi <em>φ(A)</em>.</p>

</details>

<details>
<summary><h3>E. Pemilihan lokasi kutub target dan kendala usaha aktuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan spesifikasi <em>overshoot</em> dan <em>settling time</em> menjadi posisi kutub dominan sambil menjaga sinyal kontrol tetap realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan <em>%OS</em> dengan rasio redaman <em>ζ</em></li>
    <li>Hubungan <em>t<sub>s</sub>(2%) ≈ 4/(ζω<sub>n</sub>)</em></li>
    <li>Pertukaran antara kecepatan respons dan saturasi aktuator</li>
    <li>Penempatan kutub tak dominan (rasio 5×–10×)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ζ</em> = rasio redaman; <em>ω<sub>n</sub></em> = frekuensi alami [rad/s]; <em>u<sub>max</sub></em> = batas saturasi aktuator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>ζω<sub>n</sub></em> dari target waktu turun/tetap. 2. Hitung <em>K</em>. 3. Uji puncak <em>u(0) = -Kx(0)</em> agar tidak menjenuhkan aktuator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memindahkan kutub dari -1, -2 ke -4, -5 menghasilkan <em>K = [18, 6]</em>; bila digeser terlalu jauh ke -20, -25, nilai <em>k<sub>1</sub></em> melonjak ke 498 dan rawan saturasi. <strong>Latihan:</strong> Berapa perkiraan <em>t<sub>s</sub>(2%)</em> untuk pasangan kutub kompleks <em>-2 ± j2</em>? <em>Jawaban:</em> Sekitar 4 / 2 = 2 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan optimal secara otomatis (LQR) dibahas di Buku 78.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 6.D (<em>Rumus Ackermann untuk penempatan kutub SISO</em>) dan memasok landasan bagi Bab 7.A (<em>Perbedaan masalah regulator otonom dan pelacakan referensi</em>). Rujukan: [S2] Bab 11; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kutub lingkar tertutup 20× lebih cepat dari dinamika alami sehingga penguatan <em>K</em> membengkak dan memperkuat derau sensor.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Regulator Otonom dan Sistem Servo (Tracking Reference)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas desain regulator agar keluaran sistem mampu mengikuti referensi tangga dengan galat keadaan tunak nol.</p>

<details>
<summary><h3>A. Perbedaan masalah regulator otonom dan pelacakan referensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan stabilisasi keadaan ke titik nol (regulator) dari pelacakan nilai set-point tak nol (servo).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sasaran <em>x(t) → 0</em> pada regulator</li>
    <li>Sasaran <em>y(t) → r(t)</em> pada sistem servo</li>
    <li>Konsekuensi galat tunak jika memakai <em>u = -Kx + r</em> mentah</li>
    <li>Struktur pengumpanan maju referensi <em>N̄r</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>r(t)</em> = sinyal referensi; <em>e<sub>ss</sub> = lim<sub>t→∞</sub>(r - y)</em> = galat keadaan tunak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah <em>y<sub>ss</sub> = r</em> pada persamaan <em>0 = (A - BK)x<sub>ss</sub> + Br</em>. 2. Tambahkan penskala referensi <em>N̄</em> atau aksi integral bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tanpa <em>N̄</em> pada sistem <em>K = [18, 6]</em>, referensi <em>r</em> = 1 hanya menghasilkan <em>y<sub>ss</sub></em> = 1/20 = 0,05 (galat 95%). <strong>Latihan:</strong> Mengapa nilai <em>y<sub>ss</sub></em> mengecil saat <em>k<sub>1</sub></em> diperbesar? <em>Jawaban:</em> Karena penguatan DC lingkar tertutup berbanding terbalik dengan <em>2 + k<sub>1</sub></em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada referensi tangga konstan (tipe-0 dan tipe-1).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 6.E (<em>Pemilihan lokasi kutub target dan kendala usaha aktuator</em>) dan memasok landasan bagi Bab 7.B (<em>Perancangan prefilter feedforward N̄ untuk penguatan DC kesatuan</em>). Rujukan: [S1] Bab 10.3; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hukum <em>u = r - Kx</em> otomatis menghilangkan galat keadaan tunak seperti pada umpan balik keluaran kesatuan.</p>

</details>

<details>
<summary><h3>B. Perancangan prefilter feedforward N̄ untuk penguatan DC kesatuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pengali referensi skalar <em>N̄</em> agar penguatan DC lingkar tertutup tepat sama dengan satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan <em>N̄ = -1 / [C(A - BK)<sup>-1</sup>B]</em></li>
    <li>Syarat sistem tidak memiliki nol transmisi di <em>s = 0</em></li>
    <li>Kelemahan terhadap perubahan parameter dan gangguan konstan</li>
    <li>Alternatif kombinasi <em>N<sub>x</sub></em> dan <em>N<sub>u</sub></em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>N̄</em> = konstanta prefilter referensi feedforward (skalar untuk SISO).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>A<sub>cl</sub> = A - BK</em>. 2. Selesaikan <em>N̄ = -1 / (C A<sub>cl</sub><sup>-1</sup> B)</em>. 3. Terapkan <em>u = -Kx + N̄r</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>A<sub>cl</sub> = [[0, 1], [-20, -9]]</em>, <em>B = [[0], [1]]</em>, dan <em>C = [1, 0]</em>, diperoleh nilai eksak <em>N̄ = 20,0</em> sehingga <em>y<sub>ss</sub> = r</em>. <strong>Latihan:</strong> Apa yang terjadi jika parameter pegas <em>k</em> berubah 10% di lapangan? <em>Jawaban:</em> Muncul galat tunak baru karena <em>N̄</em> tidak memiliki aksi integral.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak tahan terhadap gangguan beban konstan (gunakan subbab C).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 7.A (<em>Perbedaan masalah regulator otonom dan pelacakan referensi</em>) dan memasok landasan bagi Bab 7.C (<em>Penambahan aksi integral pada ruang keadaan (servo tipe-1)</em>). Rujukan: [S4] Bab 7.5; [S7] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus di depan pecahan saat menghitung <em>N̄ = -1/[C(A-BK)<sup>-1</sup>B]</em> sehingga keluaran menuju <em>-r</em>.</p>

</details>

<details>
<summary><h3>C. Penambahan aksi integral pada ruang keadaan (servo tipe-1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas vektor keadaan dengan integrator galat <em>x<sub>i</sub></em> guna menjamin galat tunak nol terhadap referensi maupun gangguan tangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keadaan integral <em>ẋ<sub>i</sub> = r - y = r - Cx</em></li>
    <li>Pembentukan matriks teraugmentasi orde <em>n + 1</em></li>
    <li>Syarat keterkendalian pasangan <em>(Ā, B̄)</em></li>
    <li>Posisi titik nol di <em>s = 0</em> sebagai syarat perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x<sub>i</sub></em> = keadaan integral galat; <em>k<sub>i</sub></em> = penguatan aksi integral; <em>Ā, B̄</em> = matriks sistem teraugmentasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk <em>Ā = [[A, 0], [-C, 0]]</em> dan <em>B̄ = [[B], [0]]</em>. 2. Uji peringkat keterkendalian pasangan teraugmentasi. 3. Lakukan <em>pole placement</em> untuk <em>n + 1</em> kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk sistem massa–pegas–peredam orde-2, penambahan integrator mengubah orde desain menjadi 3 sehingga menghasilkan <em>u = -k<sub>1</sub>x<sub>1</sub> - k<sub>2</sub>x<sub>2</sub> + k<sub>i</sub>x<sub>i</sub></em>. <strong>Latihan:</strong> Apa syarat nol transmisi agar integrator tidak membuat sistem tak terkendali? <em>Jawaban:</em> Plant tidak boleh memiliki nol di titik asal <em>s = 0</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme <em>anti-windup</em> saturasi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 7.B (<em>Perancangan prefilter feedforward N̄ untuk penguatan DC kesatuan</em>) dan memasok landasan bagi Bab 7.D (<em>Penolakan gangguan beban konstan secara analitis</em>). Rujukan: [S1] Bab 10.3; [S4] Bab 7.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang integrator ketika plant sudah memiliki nol transmisi di <em>s = 0</em> sehingga menciptakan pasangan tak terkendali.</p>

</details>

<details>
<summary><h3>D. Penolakan gangguan beban konstan secara analitis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan performa <em>N̄</em> versus kontrol integral ketika muncul gangguan beban <em>d(t) = d<sub>0</sub></em> di masukan plant.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model persamaan dengan gangguan <em>ẋ = Ax + Bu + Ed</em></li>
    <li>Respons tunak gangguan pada regulator dengan <em>N̄</em></li>
    <li>Penghapusan penuh efek gangguan oleh <em>x<sub>i</sub></em></li>
    <li>Verifikasi lewat contoh numerik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>d(t)</em> = sinyal gangguan eksternal; <em>E</em> = matriks distribusi gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan suku gangguan ke persamaan lingkar tertutup. 2. Setel <em>ẋ = 0</em> pada kondisi tunak. 3. Pecahkan untuk <em>y<sub>ss</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>u = -Kx + N̄r</em> dengan gangguan konstan <em>d<sub>0</sub> = 1</em>, keluaran bergeser sebesar <em>1/20 = 0,05</em>; dengan aksi integral, <em>y<sub>ss</sub></em> kembali tepat ke <em>r</em>. <strong>Latihan:</strong> Apakah aksi integral juga menolak gangguan sinusoid berfrekuensi tinggi? <em>Jawaban:</em> Tidak, hanya efektif pada frekuensi sangat rendah / DC.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gangguan deterministik bertingkat tangga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 7.C (<em>Penambahan aksi integral pada ruang keadaan (servo tipe-1)</em>) dan memasok landasan bagi Bab 7.E (<em>Evaluasi transien sistem servo dan kompromi overshoot</em>). Rujukan: [S2] Bab 11; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan letak masuknya gangguan (masukan plant vs. keluaran sensor) saat menganalisis penolakan gangguan.</p>

</details>

<details>
<summary><h3>E. Evaluasi transien sistem servo dan kompromi overshoot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pengaruh lokasi nol tambahan dan penempatan kutub integrator terhadap lonjakan awal respons tangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek <em>k<sub>i</sub></em> terlalu besar terhadap redaman transien</li>
    <li>Aturan praktis posisi kutub integrator</li>
    <li>Perbandingan waktu naik dan puncak sinyal kontrol</li>
    <li>Simulasi konseptual respon tangga servo</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>r</sub></em> = waktu naik (10%–90%); <em>%OS</em> = lonjakan maksimum; <em>t<sub>s</sub></em> = waktu penetapan (2%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan kutub integrator sedikit di kiri kutub dominan atau sebanding dengan bagian riilnya. 2. Cek batas puncak torsi atau gaya aktuator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menempatkan kutub integrator 5× lebih jauh ke kiri dibanding kutub dominan umumnya memperkecil osilasi lambat tanpa memicu <em>overshoot</em> berlebih. <strong>Latihan:</strong> Apa akibat jika kutub integrator ditempatkan terlalu dekat sumbu imajiner? <em>Jawaban:</em> Waktu penetapan menjadi sangat lambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan bobot energi optimal dibahas pada Buku 78 (LQR).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 7.D (<em>Penolakan gangguan beban konstan secara analitis</em>) dan memasok landasan bagi Bab 8.A (<em>Arsitektur pengamat keadaan orde penuh (full-order observer)</em>). Rujukan: [S3] Bab 12; [S7] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai <em>k<sub>i</sub></em> yang sangat besar untuk mempercepat penghapusan galat sehingga respons menjadi berosilasi tajam.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Observer Luenberger dan Prinsip Pemisahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini merancang pengamat keadaan orde penuh (Luenberger) untuk mengestimasi keadaan internal yang tidak diukur sensor.</p>

<details>
<summary><h3>A. Arsitektur pengamat keadaan orde penuh (full-order observer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja tiruan model plant yang dikoreksi secara kontinu oleh galat estimasi keluaran <em>y - ŷ</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur persamaan <em>ẋ̂ = Ax̂ + Bu + L(y - Cx̂)</em></li>
    <li>Peran penguatan koreksi <em>L</em></li>
    <li>Mengapa umpan balik <em>y - ŷ</em> mengalahkan simulasi lingkar terbuka</li>
    <li>Persyaratan awal keteramatan pasangan <em>(A, C)</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x̂(t)</em> = vektor estimasi keadaan; <em>ŷ = Cx̂</em> = keluaran terestimasi; <em>L</em> ∈ ℝ<sup><em>n×p</em></sup> = matriks penguatan pengamat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan <em>(A, C)</em> teramati (atau minimal <em>detectable</em>). 2. Bentuk persamaan pengamat yang menyalin <em>(A, B, C)</em>. 3. Tambahkan suku koreksi <em>L(y - Cx̂)</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika model plant tepat dan <em>L = 0</em>, galat awal <em>e(0) = x(0) - x̂(0)</em> tidak pernah hilang apabila plant memiliki kutub marjinal atau tidak stabil. <strong>Latihan:</strong> Sinyal mana saja yang masuk ke blok pengamat? <em>Jawaban:</em> Masukan kontrol <em>u(t)</em> dan keluaran terukur <em>y(t)</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup filter Kalman stokastik untuk derau Gaussian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 7.E (<em>Evaluasi transien sistem servo dan kompromi overshoot</em>) dan memasok landasan bagi Bab 8.B (<em>Dinamika galat estimasi dan kecepatan konvergensi</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan masukan <em>u(t)</em> yang sama ke dalam model pengamat sehingga galat estimasi terus membengkak saat sistem beraksi.</p>

</details>

<details>
<summary><h3>B. Dinamika galat estimasi dan kecepatan konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan otonom galat estimasi <em>ė = (A - LC)e</em> dan aturan praktis penempatan kutub pengamat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan <em>ė = (A - LC)e</em></li>
    <li>Kebebasan memilih kecepatan peluruhan galat</li>
    <li>Aturan praktis kutub pengamat 2×–5× lebih cepat dari pengontrol</li>
    <li>Batas atas karena penguatan derau sensor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>e(t) = x(t) - x̂(t)</em> = galat estimasi keadaan; <em>A<sub>obs</sub> = A - LC</em> = matriks dinamika pengamat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan persamaan <em>ẋ̂</em> dari <em>ẋ</em>. 2. Tentukan polinomial target <em>φ<sub>obs</sub>(s)</em>. 3. Pilih kutub 2×–5× lebih kiri dari kutub dominan pengontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk kutub pengontrol di <em>-4, -5</em>, penempatan kutub pengamat di <em>-10, -12</em> memberi <em>φ<sub>obs</sub>(s) = s<sup>2</sup> + 22s + 120</em>, menghasilkan <em>L = [[19], [61]]</em>. <strong>Latihan:</strong> Berapa nilai eigen <em>A - LC</em>? <em>Jawaban:</em> -10 dan -12.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan model <em>(A, B, C)</em> bebas ketidakpastian parameter besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 8.A (<em>Arsitektur pengamat keadaan orde penuh (full-order observer)</em>) dan memasok landasan bagi Bab 8.C (<em>Perhitungan penguatan L melalui dualitas dan Ackermann</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kutub pengamat 20× lebih cepat dari pengontrol sehingga derau sensor kecil langsung diamplifikasi ke sinyal aktuator.</p>

</details>

<details>
<summary><h3>C. Perhitungan penguatan L melalui dualitas dan Ackermann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup Ackermann versi pengamat untuk sistem satu keluaran (SO) secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dualitas <em>(A, C) ↔ (A<sup>T</sup>, C<sup>T</sup>)</em></li>
    <li>Rumus <em>L = φ<sub>obs</sub>(A) O<sub>b</sub><sup>-1</sup> [0 ... 0 1]<sup>T</sup></em></li>
    <li>Verifikasi manual untuk orde-2</li>
    <li>Pengecekan nilai eigen <em>A - LC</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>O<sub>b</sub></em> = matriks keteramatan Kalman; <em>φ<sub>obs</sub>(A)</em> = evaluasi polinomial target pengamat pada matriks <em>A</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>O<sub>b</sub><sup>-1</sup></em>. 2. Evaluasi <em>φ<sub>obs</sub>(A)</em>. 3. Kalikan dengan kolom terakhir <em>O<sub>b</sub><sup>-1</sup></em> untuk memperoleh <em>L</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>A = [[0, 1], [-2, -3]]</em> dan <em>C = [1, 0]</em> (<em>O<sub>b</sub> = I</em>), <em>φ<sub>obs</sub>(A) = A<sup>2</sup> + 22A + 120I</em> memberikan kolom terakhir <em>L = [[19], [61]]</em>. <strong>Latihan:</strong> Periksa <em>trace(A - LC)</em>. <em>Jawaban:</em> -19 - 3 = -22 = (-10) + (-12).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem dengan satu keluaran terukur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 8.B (<em>Dinamika galat estimasi dan kecepatan konvergensi</em>) dan memasok landasan bagi Bab 8.D (<em>Prinsip pemisahan (separation principle) dan bukti blok segitiga</em>). Rujukan: [S1] Bab 10.4; [S10] Hal. 299.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan matriks <em>O<sub>b</sub><sup>-1</sup></em> di sisi kiri <em>φ<sub>obs</sub>(A)</em> alih-alih di sisi kanan.</p>

</details>

<details>
<summary><h3>D. Prinsip pemisahan (separation principle) dan bukti blok segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa nilai eigen sistem gabungan pengontrol + pengamat adalah gabungan bebas dari nilai eigen <em>(A - BK)</em> dan <em>(A - LC)</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi ke koordinat <em>[x; e]</em></li>
    <li>Struktur matriks blok segitiga atas orde <em>2n</em></li>
    <li>Pemfaktoran determinan karakteristik</li>
    <li>Implikasi desain modular terpisah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>det(sI<sub>2n</sub> - A<sub>tot</sub>) = det(sI - A + BK) · det(sI - A + LC)</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang <em>K</em> seolah semua keadaan terukur. 2. Rancang <em>L</em> secara terpisah. 3. Gabungkan hukum kontrol <em>u = -Kx̂</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>K = [18, 6]</em> dan <em>L = [[19], [61]]</em>, keempat kutub sistem gabungan orde-4 tetap tepat berada di <em>-4, -5, -10, -12</em>. <strong>Latihan:</strong> Apakah prinsip pemisahan berlaku jika ada ketidakpastian model besar? <em>Jawaban:</em> Tidak tepat; interaksi dapat menurunkan margin stabilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku eksak hanya untuk sistem LTI ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 8.C (<em>Perhitungan penguatan L melalui dualitas dan Ackermann</em>) dan memasok landasan bagi Bab 8.E (<em>Fungsi alih kompensator pengontrol–pengamat</em>). Rujukan: [S1] Bab 10.5; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan <em>u = -Kx̂</em> lalu secara salah menyangka kutub pengamat tidak memengaruhi bentuk respons transien bila <em>e(0) ≠ 0</em>.</p>

</details>

<details>
<summary><h3>E. Fungsi alih kompensator pengontrol–pengamat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mewujudkan gabungan pengontrol <em>K</em> dan pengamat <em>L</em> sebagai satu kompensator dinamis dari keluaran <em>y</em> ke masukan <em>u</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan ruang keadaan kompensator orde-<em>n</em></li>
    <li>Bentuk <em>G<sub>c</sub>(s) = K(sI - A + BK + LC)<sup>-1</sup>L</em></li>
    <li>Pemeriksaan stabilitas internal kompensator</li>
    <li>Penerapan praktis di mikroprosesor atau PLC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>G<sub>c</sub>(s)</em> = fungsi alih kompensator umpan balik keluaran dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi <em>u = -Kx̂</em> ke dalam persamaan pengamat. 2. Susun <em>ẋ̂ = (A - BK - LC)x̂ + Ly</em>. 3. Ekstrak fungsi alih dari <em>y</em> ke <em>-u</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem orde-2, kompensator memiliki orde-2 sehingga mirip dengan filter <em>lead-lag</em> orde ganda. <strong>Latihan:</strong> Bolehkah nilai eigen <em>A - BK - LC</em> berada di sebelah kanan bidang-<em>s</em>? <em>Jawaban:</em> Diupayakan stabil agar implementasi kompensator mudah dirawat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan linier tanpa penjadwalan penguatan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 8.D (<em>Prinsip pemisahan (separation principle) dan bukti blok segitiga</em>) dan memasok landasan bagi Bab 9.A (<em>Motivasi efisiensi pengamat orde tereduksi</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui suku <em>-BKx̂</em> di dalam dinamika kompensator sehingga terbentuk fungsi alih dengan polaritas terbalik.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Pengamat Orde Tereduksi (Reduced-Order Observer)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merancang pengamat berorde <em>n - p</em> yang hanya mengestimasi keadaan tak terukur untuk menghemat komputasi.</p>

<details>
<summary><h3>A. Motivasi efisiensi pengamat orde tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pengamat orde penuh dengan orde tereduksi ketika sebagian keadaan telah diukur secara akurat oleh sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi beban hitung dari orde <em>n</em> menjadi <em>n - p</em></li>
    <li>Menghindari estimasi ulang variabel terukur</li>
    <li>Trade-off sensitivitas derau pengukuran langsung</li>
    <li>Kapan orde tereduksi lebih disukai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>p</em> = jumlah keluaran independen terukur; <em>n - p</em> = jumlah keadaan yang belum terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan vektor keadaan menjadi <em>x<sub>a</sub></em> (terukur) dan <em>x<sub>b</sub></em> (tak terukur). 2. Cek apakah sensor <em>y</em> memiliki tingkat derau rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem massa–pegas–peredam dengan sensor posisi (<em>n = 2, p = 1</em>), pengamat orde tereduksi hanya membutuhkan orde-1 untuk mengestimasi kecepatan. <strong>Latihan:</strong> Mengapa orde penuh lebih sering dipakai bila derau sensor tinggi? <em>Jawaban:</em> Karena orde penuh memfilter juga variabel terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penyaringan derau digital terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 8.E (<em>Fungsi alih kompensator pengontrol–pengamat</em>) dan memasok landasan bagi Bab 9.B (<em>Partisi matriks dan persamaan pengamat orde n-p</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pengamat orde tereduksi langsung pada bacaan sensor yang sangat berderau sehingga derau mengalir mentah ke hukum kontrol.</p>

</details>

<details>
<summary><h3>B. Partisi matriks dan persamaan pengamat orde n-p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan struktur blok matriks <em>(A<sub>aa</sub>, A<sub>ab</sub>, A<sub>ba</sub>, A<sub>bb</sub>)</em> dan hukum estimasi <em>x̂<sub>b</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi vektor <em>x = [x<sub>a</sub>; x<sub>b</sub>]</em></li>
    <li>Peran turunan keluaran <em>ẏ</em> sebagai pengukuran semu</li>
    <li>Transformasi penghilang turunan <em>η = x̂<sub>b</sub> - L<sub>r</sub> y</em></li>
    <li>Bentuk realisasi tanpa diferensiator murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>L<sub>r</sub></em> ∈ ℝ<sup><em>(n-p)×p</em></sup> = penguatan pengamat orde tereduksi; <em>η</em> = variabel keadaan bantu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun blok <em>A<sub>aa</sub>, A<sub>ab</sub>, A<sub>ba</sub>, A<sub>bb</sub></em>. 2. Rancang <em>L<sub>r</sub></em> sehingga nilai eigen <em>A<sub>bb</sub> - L<sub>r</sub> A<sub>ab</sub></em> berada di lokasi target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem <em>A = [[0, 1], [-2, -3]]</em>, diperoleh <em>A<sub>bb</sub> = -3</em> dan <em>A<sub>ab</sub> = 1</em>; agar kutub pengamat berada di <em>-10</em>, pilih <em>L<sub>r</sub> = 7</em>. <strong>Latihan:</strong> Berapa orde persamaan diferensial untuk <em>η</em>? <em>Jawaban:</em> <em>n - p = 1</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan <em>C = [I<sub>p</sub>, 0]</em> (dapat dicapai lewat transformasi awal).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.A (<em>Motivasi efisiensi pengamat orde tereduksi</em>) dan memasok landasan bagi Bab 9.C (<em>Uji keteramatan sub-pasangan (A_bb, A_ab)</em>). Rujukan: [S1] Bab 10.4; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengimplementasikan suku turunan <em>ẏ</em> langsung secara digital tanpa eliminasi melalui variabel bantu <em>η</em>.</p>

</details>

<details>
<summary><h3>C. Uji keteramatan sub-pasangan (A_bb, A_ab)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keteramatan pasangan penuh <em>(A, C)</em> menjamin keteramatan pasangan tereduksi <em>(A<sub>bb</sub>, A<sub>ab</sub>)</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat peringkat penuh untuk <em>(A<sub>bb</sub>, A<sub>ab</sub>)</em></li>
    <li>Contoh kasus orde-2 dan orde-3</li>
    <li>Implikasi bagi penempatan kutub <em>L<sub>r</sub></em></li>
    <li>Verifikasi melalui dualitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>O<sub>r</sub> = [A<sub>ab</sub>; A<sub>ab</sub>A<sub>bb</sub>; ...]</em> = matriks keteramatan sub-sistem tereduksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak blok <em>A<sub>bb</sub></em> dan <em>A<sub>ab</sub></em>. 2. Uji apakah <em>rank(O<sub>r</sub>) = n - p</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Karena <em>A<sub>ab</sub> = 1 ≠ 0</em> pada contoh massa–pegas–peredam, sub-pasangan skalar <em>(-3, 1)</em> otomatis teramati penuh. <strong>Latihan:</strong> Apakah sistem mungkin teramati penuh tetapi <em>(A<sub>bb</sub>, A<sub>ab</sub>)</em> tidak? <em>Jawaban:</em> Tidak mungkin.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada partisi <em>C = [I<sub>p</sub>, 0]</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.B (<em>Partisi matriks dan persamaan pengamat orde n-p</em>) dan memasok landasan bagi Bab 9.D (<em>Bukti prinsip pemisahan untuk pengamat orde tereduksi</em>). Rujukan: [S5] Bab 6; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan transformasi basis untuk menukar <em>C</em> tetapi lupa ikut mengubah vektor <em>B</em> dan <em>A</em>.</p>

</details>

<details>
<summary><h3>D. Bukti prinsip pemisahan untuk pengamat orde tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kutub sistem gabungan orde <em>2n - p</em> tetap merupakan gabungan bebas dari pengontrol dan pengamat tereduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat error <em>e<sub>b</sub> = x<sub>b</sub> - x̂<sub>b</sub></em></li>
    <li>Struktur blok segitiga atas matriks total</li>
    <li>Verifikasi <em>n + (n - p)</em> kutub</li>
    <li>Kestabilan asimtotik total</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>A<sub>cl,red</sub></em> = matriks sistem gabungan orde <em>2n - p</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan hukum kontrol <em>u = -K<sub>a</sub>y - K<sub>b</sub>x̂<sub>b</sub></em>. 2. Periksa seluruh nilai eigen matriks gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>K = [18, 6]</em> dan <em>L<sub>r</sub> = 7</em>, ketiga kutub gabungan tepat berada di <em>-4, -5, -10</em>. <strong>Latihan:</strong> Berapa orde total sistem lingkar tertutup? <em>Jawaban:</em> 2 + 1 = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ketidakpastian model atau saturasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.C (<em>Uji keteramatan sub-pasangan (A_bb, A_ab)</em>) dan memasok landasan bagi Bab 9.E (<em>Perbandingan praktis orde penuh versus orde tereduksi</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghubungkan bagian gain <em>K<sub>a</sub></em> ke <em>x̂<sub>b</sub></em> alih-alih langsung ke pengukuran <em>y</em>.</p>

</details>

<details>
<summary><h3>E. Perbandingan praktis orde penuh versus orde tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi pedoman keputusan bagi insinyur kendali dalam memilih arsitektur pengamat sesuai spesifikasi proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban CPU dan memori di sistem tertanam</li>
    <li>Kekebalan terhadap derau pengukuran frekuensi tinggi</li>
    <li>Sensitivitas terhadap perubahan parameter plant</li>
    <li>Rekomendasi untuk industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Noise Gain</em> = amplifikasi variansi derau sensor ke sinyal estimasi dan kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan rasio sinyal terhadap derau (SNR) sensor. 2. Pilih orde penuh bila derau tinggi atau komputasi memadai; pilih orde tereduksi bila SNR tinggi dan CPU terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada mikrokontroler berdaya rendah yang mengukur posisi enkoder bersih, pengamat orde tereduksi memangkas jumlah operasi matriks sekitar 40%–50%. <strong>Latihan:</strong> Mana yang lebih mudah menahan derau kuantisasi? <em>Jawaban:</em> Pengamat orde penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter Kalman penuh (di luar cakupan buku).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.D (<em>Bukti prinsip pemisahan untuk pengamat orde tereduksi</em>) dan memasok landasan bagi Bab 9.F (<em>Verifikasi implementasi diskret pengamat keadaan</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pengamat orde tereduksi untuk menghemat sedikit memori sambil mengorbankan ketahanan terhadap derau.</p>

</details>

<details>
<summary><h3>F. Verifikasi implementasi diskret pengamat keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan eksekusi kode pengamat saat diimplementasikan pada waktu cuplik tetap <em>T<sub>s</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pengamat prediksi (<em>predictor</em>) vs. terkini (<em>current</em>)</li>
    <li>Urutan baca sensor, hitung <em>u[k]</em>, perbarui <em>x̂[k+1]</em></li>
    <li>Pencegahan keterlambatan komputasi</li>
    <li>Pengujian dengan sinyal tangga dan gangguan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x̂[k|k]</em> = estimasi terkini; <em>x̂[k+1|k]</em> = estimasi satu langkah ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Diskretisasi <em>(A, B, C)</em> ke <em>(A<sub>d</sub>, B<sub>d</sub>, C<sub>d</sub>)</em>. 2. Rancang <em>L<sub>d</sub></em> di dalam lingkaran satuan |<em>z</em>| &lt; 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>T<sub>s</sub></em> = 0,01 s, menempatkan kutub diskret pengamat di <em>z ≈ 0,8–0,9</em> menjaga keseimbangan antara kecepatan dan kekebalan derau. <strong>Latihan:</strong> Apa akibat jika kutub pengamat diskret ditempatkan di <em>z = -0,9</em>? <em>Jawaban:</em> Respons berosilasi berganti tanda tiap cuplikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman driver ADC/DAC secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.E (<em>Perbandingan praktis orde penuh versus orde tereduksi</em>) dan memasok landasan bagi Bab 10.A (<em>Sensitivitas nilai eigen terhadap variasi matriks A</em>). Rujukan: [S4] Bab 8; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai gain kontinu <em>L</em> langsung di persamaan beda diskret tanpa transformasi ulang di bidang-<em>z</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Analisis Sensitivitas Parameter dan Ketangguhan Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memeriksa bagaimana variasi parameter fisik <em>A</em> dan <em>B</em> menggeser kutub lingkar tertutup dan hasil estimasi.</p>

<details>
<summary><h3>A. Sensitivitas nilai eigen terhadap variasi matriks A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur laju perubahan kutub sistem akibat gangguan kecil matriks keadaan melalui vektor eigen kiri dan kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan tingkat pertama nilai eigen <em>dλ<sub>i</sub> = w<sub>i</sub><sup>T</sup> dA v<sub>i</sub></em></li>
    <li>Normalisasi biorthogonal <em>w<sub>i</sub><sup>T</sup> v<sub>i</sub> = 1</em></li>
    <li>Kondisi sensitivitas tinggi pada kutub kembar</li>
    <li>Pemetaan elemen matriks paling kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>S<sub>ij</sub><sup>(k)</sup> = ∂λ<sub>k</sub>/∂a<sub>ij</sub></em> = matriks sensitivitas kutub ke-<em>k</em>; <em>w<sub>k</sub>, v<sub>k</sub></em> = vektor eigen kiri dan kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>v<sub>k</sub></em> dan <em>w<sub>k</sub></em> sehingga <em>w<sub>k</sub><sup>T</sup>v<sub>k</sub> = 1</em>. 2. Evaluasi hasil kali luar <em>w<sub>k</sub> v<sub>k</sub><sup>T</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bila rasio norma <em>‖w‖‖v‖ = 15</em>, gangguan 0,01 pada elemen <em>A</em> berpotensi menggeser kutub hingga 0,15 rad/s. <strong>Latihan:</strong> Kapan sensitivitas mencapai minimum absolut? <em>Jawaban:</em> Saat matriks <em>A</em> bersifat normal (vektor eigen saling ortogonal).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis nilai singular terstruktur <em>μ</em> (Buku 78).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 9.F (<em>Verifikasi implementasi diskret pengamat keadaan</em>) dan memasok landasan bagi Bab 10.B (<em>Pergeseran kutub akibat kesalahan massa dan redaman</em>). Rujukan: [S5] Bab 3; [S6] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai ketangguhan hanya dari jarak kutub ke sumbu imajiner tanpa memeriksa bilangan kondisi matriks vektor eigennya.</p>

</details>

<details>
<summary><h3>B. Pergeseran kutub akibat kesalahan massa dan redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seberapa jauh kutub lingkar tertutup melenceng saat massa beban bertambah 20% atau gesekan menurun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan perturbasi <em>A<sub>real</sub> = A<sub>nom</sub> + ΔA</em></li>
    <li>Evaluasi ulang <em>det(sI - A<sub>real</sub> + BK)</em></li>
    <li>Bandingkan redaman nominal terhadap kondisi beban maksimum</li>
    <li>Batas aman perubahan koefisien pegas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Δm</em> = deviasi massa [%]; <em>Δb</em> = variasi koefisien redaman [%]; <em>ζ<sub>min</sub></em> = batas bawah rasio redaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>A<sub>real</sub></em> pada massa +20% dan -20%. 2. Evaluasi nilai eigen <em>A<sub>real</sub> - BK</em> untuk kedua kasus ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>K = [18, 6]</em> tetap, jika massa naik 25% maka <em>a<sub>21</sub></em> dan <em>a<sub>22</sub></em> terbagi 1,25 sehingga frekuensi alami turun dan kutub bergerak mendekati sumbu imajiner. <strong>Latihan:</strong> Apakah kenaikan massa biasanya memperlambat atau mempercepat respons? <em>Jawaban:</em> Memperlambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk variasi parameter konstan (<em>time-invariant</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 10.A (<em>Sensitivitas nilai eigen terhadap variasi matriks A</em>) dan memasok landasan bagi Bab 10.C (<em>Ketahanan pengamat saat parameter plant meleset</em>). Rujukan: [S2] Bab 4; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel penguatan <em>K</em> hanya pada massa kosong lalu lupa menguji stabilitas pada kondisi beban penuh.</p>

</details>

<details>
<summary><h3>C. Ketahanan pengamat saat parameter plant meleset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis timbulnya galat estimasi tunak apabila matriks model di dalam pengamat berbeda dari plant sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan galat terkopling <em>ė = (A - LC)e + ΔAx + ΔBu</em></li>
    <li>Peran penguatan <em>L</em> besar dalam menekan efek <em>ΔA</em></li>
    <li>Bahaya kopling balik antara <em>e</em> dan keadaan <em>x</em></li>
    <li>Kompromi penolakan kesalahan model vs. derau</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ΔA = A<sub>p</sub> - A<sub>m</sub></em> = selisih matriks plant terhadap model; <em>ΔB = B<sub>p</sub> - B<sub>m</sub></em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan persamaan pengamat bermodel <em>(A<sub>m</sub>, B<sub>m</sub>)</em> dari plant <em>(A<sub>p</sub>, B<sub>p</sub>)</em>. 2. Identifikasi suku pemaksa <em>ΔAx + ΔBu</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kesalahan 15% pada resistansi jangkar motor membuat estimasi arus bias saat torsi beban konstan, namun bias mengecil seiring naiknya <em>‖L‖</em>. <strong>Latihan:</strong> Apakah prinsip pemisahan tetap eksak bila <em>ΔA ≠ 0</em>? <em>Jawaban:</em> Tidak eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengamat gangguan (<em>disturbance observer</em>) lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 10.B (<em>Pergeseran kutub akibat kesalahan massa dan redaman</em>) dan memasok landasan bagi Bab 10.D (<em>Pemeriksaan margin penguatan dan fasa ekivalen</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengamat Luenberger otomatis tahan terhadap kesalahan model 50% hanya karena nilai eigen <em>A - LC</em> sangat cepat.</p>

</details>

<details>
<summary><h3>D. Pemeriksaan margin penguatan dan fasa ekivalen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi lingkar <em>u = -Kx̂</em> kembali ke domain frekuensi untuk membaca margin penguatan (GM) dan margin fasa (PM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi alih lingkar terbuka <em>L(s) = K(sI - A)<sup>-1</sup>B</em></li>
    <li>Aturan GM ≥ 6 dB dan PM ≥ 45°</li>
    <li>Hilangnya jaminan margin ideal saat pengamat ditambahkan</li>
    <li>Plot Bode dan Nyquist kompensator penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>GM</em> = margin penguatan [dB]; <em>PM</em> = margin fasa [°]; <em>ω<sub>cp</sub></em> = frekuensi persilangan penguatan [rad/s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk <em>L(s)</em> di titik masukan aktuator. 2. Evaluasi magnitudo dan fasa pada diagram Bode/Nyquist.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Umpan balik keadaan penuh ideal tanpa pengamat tidak menjamin <em>PM</em> besar bila kutub ditempatkan sembarangan; gabungan dengan pengamat bahkan bisa menurunkan <em>PM</em> di bawah 30°. <strong>Latihan:</strong> Di mana titik potong lingkar untuk memeriksa GM dan PM sistem SISO? <em>Jawaban:</em> Tepat di saluran masukan plant <em>u(t)</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pemulihan LTR (<em>Loop Transfer Recovery</em>) berada di Buku 78.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 10.C (<em>Ketahanan pengamat saat parameter plant meleset</em>) dan memasok landasan bagi Bab 10.E (<em>Uji skenario terburuk (worst-case corner analysis)</em>). Rujukan: [S4] Bab 7; [S7] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji margin frekuensi karena merasa semua nilai eigen lingkar tertutup sudah negatif.</p>

</details>

<details>
<summary><h3>E. Uji skenario terburuk (worst-case corner analysis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks kombinasi sudut ekstrem parameter untuk menjamin kestabilan sebelum pengujian perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan batas atas/bawah untuk tiap parameter</li>
    <li>Pemetaan 2<sup><em>q</em></sup> kombinasi sudut ekstrem</li>
    <li>Verifikasi batas lonjakan <em>u<sub>max</sub></em> dan <em>%OS</em></li>
    <li>Dokumentasi amplop operasi aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>q</em> = jumlah parameter tak pasti; <em>2<sup>q</sup></em> = jumlah titik sudut uji pada hiperkubus parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang toleransi manufaktur tiap parameter. 2. Uji stabilitas dan puncak sinyal kendali pada seluruh sudut ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk 3 parameter tak pasti (<em>m, b, k</em>), evaluasi 2<sup>3</sup> = 8 titik sudut mengonfirmasi tidak ada kutub melintasi sumbu imajiner. <strong>Latihan:</strong> Berapa kombinasi sudut untuk 4 parameter bebas? <em>Jawaban:</em> 16 kombinasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti sertifikasi robus formal berbasis <em>H<sub>∞</sub></em>.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 10.D (<em>Pemeriksaan margin penguatan dan fasa ekivalen</em>) dan memasok landasan bagi Bab 11.A (<em>Kriteria peringkat keteramatan untuk seleksi sensor</em>). Rujukan: [S2] Bab 11; [S7] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memvariasikan satu parameter setiap kali uji dan melewatkan interaksi terburuk saat semua parameter bergeser bersamaan.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Keterbatasan Pengukuran dan Desain Sensor Minimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemilihan titik ukur fisik, dampak resolusi sensor, serta trade-off jumlah sensor versus kinerja kendali.</p>

<details>
<summary><h3>A. Kriteria peringkat keteramatan untuk seleksi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring daftar kandidat sensor fisik berdasarkan peringkat matriks <em>O<sub>b</sub></em> dan nilai singular terkecilnya <em>σ<sub>min</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <em>σ<sub>min</sub>(O<sub>b</sub>)</em> tiap kandidat sensor</li>
    <li>Ranking kombinasi satu versus dua sensor</li>
    <li>Biaya perangkat keras versus kekokohan estimasi</li>
    <li>Eliminasi penempatan sensor buta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>σ<sub>min</sub>(O<sub>b</sub>)</em> = nilai singular terkecil matriks keteramatan; <em>SNR</em> = rasio sinyal terhadap derau [dB].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks <em>C<sub>i</sub></em> untuk tiap opsi sensor. 2. Hitung peringkat dan <em>σ<sub>min</sub></em>. 3. Pilih sensor dengan <em>σ<sub>min</sub></em> terbesar dalam batas anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem dua massa berpegas lunak, memasang sensor posisi di massa ke-2 menghasilkan <em>σ<sub>min</sub></em> lebih tinggi dibanding memasangnya di titik tumpu kaku. <strong>Latihan:</strong> Apakah sensor kedua selalu wajib bila <em>rank(O<sub>b</sub>) = n</em> sudah tercapai? <em>Jawaban:</em> Tidak wajib, kecuali untuk menekan amplifikasi derau.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi jaringan sensor nirkabel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 10.E (<em>Uji skenario terburuk (worst-case corner analysis)</em>) dan memasok landasan bagi Bab 11.B (<em>Pengaruh derau kuantisasi ADC pada estimasi kecepatan</em>). Rujukan: [S5] Bab 6; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran pada dua sensor identik di lokasi yang sama sehingga tidak menambah informasi keteramatan mode internal.</p>

</details>

<details>
<summary><h3>B. Pengaruh derau kuantisasi ADC pada estimasi kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besarnya riak sinyal kecepatan hasil pengamat ketika input posisi berasal dari enkoder atau ADC beresolusi terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah kuantisasi <em>Δq = FS / 2<sup>N</sup></em></li>
    <li>Variansi derau kuantisasi <em>Δq<sup>2</sup> / 12</em></li>
    <li>Amplifikasi derau melalui matriks penguatan <em>L</em></li>
    <li>Pilihan filter <em>low-pass</em> pra-pengamat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>N</em> = resolusi bit ADC; <em>FS</em> = rentang penuh tegangan/posisi; <em>Δq</em> = resolusi langkah terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>Δq</em> dari jumlah pulsa enkoder per putaran. 2. Simulasikan sinyal tangga diskret masuk ke pengamat untuk mengamati riak kecepatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Enkoder 1000 PPR menghasilkan langkah 0,36°; bila pengamat disetel terlalu cepat (<em>l<sub>2</sub> = 61</em>), lonjakan 0,36° memicu pulsa torsi tinggi sesaat. <strong>Latihan:</strong> Berapa faktor pengurangan derau saat resolusi naik dari 10-bit ke 12-bit? <em>Jawaban:</em> Turun 4× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain konverter analog-digital.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 11.A (<em>Kriteria peringkat keteramatan untuk seleksi sensor</em>) dan memasok landasan bagi Bab 11.C (<em>Keterlambatan pengukuran (time delay) dan dampaknya</em>). Rujukan: [S4] Bab 8; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kutub pengamat setinggi mungkin untuk respon cepat tanpa mengecek ukuran pulsa kuantisasi enkoder di lapangan.</p>

</details>

<details>
<summary><h3>C. Keterlambatan pengukuran (time delay) dan dampaknya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis degradasi margin fasa akibat jeda komunikasi bus, penyaringan digital, dan waktu konversi sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model hampiran Padé orde-1 untuk jeda <em>e<sup>-sτ<sub>d</sub></sup></em></li>
    <li>Pengurangan fasa <em>Δφ = -ω τ<sub>d</sub></em> [rad]</li>
    <li>Batas maksimum jeda yang masih menjaga stabilitas</li>
    <li>Kompensasi ruang keadaan dengan menambah keadaan tunda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>τ<sub>d</sub></em> = keterlambatan murni sensor/jaringan [s]; <em>Δφ</em> = kehilangan margin fasa [°].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jeda total dari pembacaan ADC hingga pembaruan PWM. 2. Hitung kehilangan fasa pada frekuensi persilangan <em>ω<sub>cp</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jeda 20 ms pada sistem dengan <em>ω<sub>cp</sub></em> = 15 rad/s mengurangi margin fasa sebesar 17,2°, cukup untuk memicu osilasi tajam. <strong>Latihan:</strong> Jika batas kehilangan fasa adalah 10° pada <em>ω<sub>cp</sub></em> = 10 rad/s, berapa jeda maksimum? <em>Jawaban:</em> Sekitar 17,5 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prediktor Smith khusus waktu tunda besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 11.B (<em>Pengaruh derau kuantisasi ADC pada estimasi kecepatan</em>) dan memasok landasan bagi Bab 11.D (<em>Deteksi kehilangan sinyal sensor pada sistem teramati</em>). Rujukan: [S2] Bab 10; [S7] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan sensor bus lapangan seolah instan tanpa menyertakan latensi siklus PLC atau filter anti-aliasing.</p>

</details>

<details>
<summary><h3>D. Deteksi kehilangan sinyal sensor pada sistem teramati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan residu inovasi <em>r(t) = y(t) - Cx̂(t)</em> untuk mengenali putus kabel, macet nilai, atau penyimpangan sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan sinyal residu <em>r = y - ŷ</em></li>
    <li>Nilai ambang alarm dan jendela waktu <em>debounce</em></li>
    <li>Membedakan gangguan beban vs. gagal sensor</li>
    <li>Prosedur beralih ke mode berhenti aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>r(t) = y(t) - Cx̂(t)</em> = residu pengamat; <em>r<sub>th</sub></em> = ambang deteksi kesalahan terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau amplitudo <em>|r(t)|</em> selama operasi normal. 2. Tetapkan <em>r<sub>th</sub></em> di atas 3× puncak derau alami. 3. Picu alarm jika terlampaui berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika kabel enkoder putus (sinyal terbaca konstan nol) saat motor terus berputar, residu <em>|y - ŷ|</em> melonjak tajam dalam beberapa pulsa cuplik. <strong>Latihan:</strong> Mengapa dibutuhkan waktu <em>debounce</em> sebelum alarm aktif? <em>Jawaban:</em> Untuk mencegah alarm palsu akibat satu lonjakan derau acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik tunggal, bukan isolasi multikesalahan (FDI) lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 11.C (<em>Keterlambatan pengukuran (time delay) dan dampaknya</em>) dan memasok landasan bagi Bab 11.E (<em>Panduan praktis menentukan titik pasang sensor</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal sensor bernilai beku masuk terus ke hukum kontrol <em>u = -Kx̂</em> hingga motor berlari tak terkendali.</p>

</details>

<details>
<summary><h3>E. Panduan praktis menentukan titik pasang sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum daftar periksa mekanis, elektris, dan dinamis sebelum mengunci lokasi pemasangan sensor di mesin nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari simpul getaran mekanik (<em>vibration nodes</em>)</li>
    <li>Minimalkan panjang kabel sinyal analog sensitif</li>
    <li>Kemudahan kalibrasi dan perawatan berkala</li>
    <li>Sinkronisasi antara koordinat fisik dan matriks <em>C</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Co-located Sensor</em> = sensor yang dipasang tepat pada titik kerja yang sama dengan aktuator gaya/torsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa lokasi terhadap kekakuan braket. 2. Uji peringkat keteramatan dan <em>σ<sub>min</sub></em> pada posisi final. 3. Kunci definisi <em>C</em> di dokumen model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemasangan sensor <em>co-located</em> pada lengan fleksibel menghasilkan fasa lebih bersahabat sehingga penguatan kendali aman dinaikkan lebih tinggi dibanding sensor di ujung jauh. <strong>Latihan:</strong> Apa risiko memasang enkoder pada poros belakang yang terpisah kopling karet lunak? <em>Jawaban:</em> Menambah dinamika resonansi tak termodelkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme pelindung IP atau tahan ledak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 11.D (<em>Deteksi kehilangan sinyal sensor pada sistem teramati</em>) dan memasok landasan bagi Bab 12.A (<em>Pemodelan ruang keadaan motor DC arus-kecepatan-posisi</em>). Rujukan: [S2] Bab 4; [S3] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah posisi fisik sensor di bengkel tanpa memperbarui baris matriks <em>C</em> pada perangkat lunak pengamat.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Implementasi Sistem Ruang Keadaan untuk Motor DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep keterkendalian, keteramatan, <em>pole placement</em>, dan pengamat pada model elektromekanik motor DC.</p>

<details>
<summary><h3>A. Pemodelan ruang keadaan motor DC arus-kecepatan-posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan model linier orde-3 dengan variabel posisi sudut <em>θ</em>, kecepatan sudut <em>ω</em>, dan arus jangkar <em>i<sub>a</sub></em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum tegangan Kirchhoff pada kumparan jangkar</li>
    <li>Persamaan torsi mekanik beban inersia <em>J</em></li>
    <li>Konstanta ggl balik <em>K<sub>e</sub></em> dan torsi <em>K<sub>t</sub></em></li>
    <li>Susunan matriks 3×3 dari parameter lembar data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>R<sub>a</sub></em> [Ω], <em>L<sub>a</sub></em> [H], <em>J</em> [kg·m²], <em>b</em> [N·m·s/rad], <em>K<sub>t</sub></em> [N·m/A], <em>K<sub>e</sub></em> [V·s/rad].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan <em>v<sub>a</sub> = R<sub>a</sub>i<sub>a</sub> + L<sub>a</sub>(di<sub>a</sub>/dt) + K<sub>e</sub>ω</em>. 2. Hubungkan <em>Jω̇ + bω = K<sub>t</sub>i<sub>a</sub></em>. 3. Tambahkan <em>θ̇ = ω</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan <em>R<sub>a</sub></em>=1 Ω, <em>L<sub>a</sub></em>=0,5 H, <em>J</em>=0,01, <em>b</em>=0,1, <em>K<sub>t</sub>=K<sub>e</sub></em>=0,01, diperoleh tiga kutub terbuka di 0, -2, dan -10 rad/s. <strong>Latihan:</strong> Sebutkan jumlah variabel keadaan motor DC bila posisi sudut diabaikan. <em>Jawaban:</em> 2 (<em>ω</em> dan <em>i<sub>a</sub></em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan saturasi magnetik dan gesekan statis Coulomb.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 11.E (<em>Panduan praktis menentukan titik pasang sensor</em>) dan memasok landasan bagi Bab 12.B (<em>Uji Kalman dan PBH dengan satu sensor enkoder</em>). Rujukan: [S1] Bab 3; [S3] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan kecepatan rpm langsung ke persamaan diferensial tanpa mengonversi ke rad/s.</p>

</details>

<details>
<summary><h3>B. Uji Kalman dan PBH dengan satu sensor enkoder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keterkendalian tegangan jangkar dan keteramatan penuh seluruh tiga keadaan hanya dari pembacaan posisi sudut <em>θ</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <em>rank(C<sub>o</sub>) = 3</em> dari tegangan <em>v<sub>a</sub></em></li>
    <li>Evaluasi <em>rank(O<sub>b</sub>) = 3</em> dari sensor <em>θ</em></li>
    <li>Pemeriksaan mode di titik asal <em>λ = 0</em></li>
    <li>Perhitungan bilangan kondisi kedua matriks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>C = [1, 0, 0]</em> = matriks keluaran enkoder posisi sudut tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk <em>C<sub>o</sub> = [B, AB, A<sup>2</sup>B]</em> dan hitung determinan. 2. Bentuk <em>O<sub>b</sub> = [C; CA; CA<sup>2</sup>]</em> dan periksa peringkatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selama <em>K<sub>t</sub> ≠ 0</em> dan <em>L<sub>a</sub> &gt; 0</em>, motor DC teruji <em>controllable</em> penuh terhadap tegangan input sekaligus <em>observable</em> penuh dari enkoder posisi. <strong>Latihan:</strong> Apa yang terjadi pada keterkendalian bila <em>K<sub>t</sub> = 0</em>? <em>Jawaban:</em> Peringkat jatuh karena torsi terputus dari arus.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan parameter listrik dan mekanik diketahui cukup akurat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 12.A (<em>Pemodelan ruang keadaan motor DC arus-kecepatan-posisi</em>) dan memasok landasan bagi Bab 12.C (<em>Desain penguatan umpan balik keadaan untuk kontrol posisi</em>). Rujukan: [S1] Bab 9.6; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan penskalaan satuan saat menghitung <em>det(C<sub>o</sub>)</em> karena <em>L<sub>a</sub></em> dan <em>J</em> berskala milimili sehingga terbaca nyaris nol.</p>

</details>

<details>
<summary><h3>C. Desain penguatan umpan balik keadaan untuk kontrol posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan ketiga kutub lingkar tertutup motor DC agar posisi sudut merespons cepat tanpa lonjakan berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan pasangan kutub dominan dari target <em>t<sub>s</sub></em></li>
    <li>Penempatan kutub listrik ketiga jauh di kiri</li>
    <li>Perhitungan vektor <em>K = [k<sub>θ</sub>, k<sub>ω</sub>, k<sub>i</sub>]</em></li>
    <li>Pengecekan batas tegangan catu daya 24 V</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>k<sub>θ</sub></em> [V/rad], <em>k<sub>ω</sub></em> [V·s/rad], <em>k<sub>i</sub></em> [V/A] = tiga elemen penguatan umpan balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kutub target (misal <em>-4±j4, -20</em>). 2. Terapkan rumus Ackermann untuk memperoleh <em>K</em>. 3. Tambahkan prefilter <em>N̄</em> untuk referensi sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk langkah sudut 1 rad, verifikasi awal memastikan tegangan puncak <em>u(0) = N̄r</em> tidak melampaui batas pasokan catu daya penggerak motor. <strong>Latihan:</strong> Bagaimana cara menjaga tegangan awal agar tidak saturasi? <em>Jawaban:</em> Geser kutub dominan lebih dekat atau batasi laju referensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup <em>anti-windup</em> arus berlebih penggerak H-bridge.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 12.B (<em>Uji Kalman dan PBH dengan satu sensor enkoder</em>) dan memasok landasan bagi Bab 12.D (<em>Desain pengamat arus dan kecepatan berbasis enkoder</em>). Rujukan: [S1] Bab 10.2; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kutub ketiga melampaui frekuensi PWM penggerak motor sehingga timbul interferensi switching.</p>

</details>

<details>
<summary><h3>D. Desain pengamat arus dan kecepatan berbasis enkoder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun pengamat orde penuh untuk mengestimasi kecepatan dan arus motor sehingga tidak perlu membeli takometer dan sensor arus eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan tiga kutub pengamat 3× lebih cepat dari pengontrol</li>
    <li>Perhitungan vektor <em>L = [l<sub>1</sub>, l<sub>2</sub>, l<sub>3</sub>]<sup>T</sup></em></li>
    <li>Uji peluruhan galat dari <em>x̂(0) = 0</em></li>
    <li>Analisis kekebalan terhadap lonjakan torsi beban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>x̂ = [θ̂, ω̂, î<sub>a</sub>]<sup>T</sup></em> = vektor estimasi internal motor DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk polinomial target pengamat orde-3. 2. Hitung <em>L</em> lewat dualitas. 3. Verifikasi seluruh nilai eigen <em>A - LC</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat poros ditahan mendadak (torsi beban eksternal naik), estimasi arus <em>î<sub>a</sub></em> dapat berbeda dari arus asli kecuali ditambahkan gangguan keadaan teraugmentasi. <strong>Latihan:</strong> Variabel mana yang tetap wajib diukur fisik pada konfigurasi ini? <em>Jawaban:</em> Posisi sudut <em>θ</em> melalui enkoder.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti proteksi arus hubung singkat perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 12.C (<em>Desain penguatan umpan balik keadaan untuk kontrol posisi</em>) dan memasok landasan bagi Bab 12.E (<em>Analisis perbandingan dengan kontrol PID kaskade</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan estimasi arus pengamat sebagai satu-satunya sakelar proteksi hubung singkat penggerak motor.</p>

</details>

<details>
<summary><h3>E. Analisis perbandingan dengan kontrol PID kaskade</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kelemahan pendekatan ruang keadaan terhadap arsitektur standar industri PID posisi–kecepatan–arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan penalaan lapangan (<em>tuning</em>) di pabrik</li>
    <li>Transparansi batas saturasi internal tiap lingkar</li>
    <li>Keunggulan ruang keadaan pada dinamika terkopling</li>
    <li>Panduan kapan memilih PID vs. ruang keadaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Cascade PID</em> = tiga lingkar umpan balik seri (arus dalam, kecepatan tengah, posisi luar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai ketersediaan sensor arus/kecepatan. 2. Pertimbangkan tingkat pengetahuan tim perawatan mesin sebelum menentukan arsitektur akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada servo industri tunggal yang sudah memiliki driver arus internal, PID kaskade jauh lebih mudah dibatasi arusnya; ruang keadaan unggul saat dua atau lebih sumbu terkopling kuat. <strong>Latihan:</strong> Apa kelebihan utama PID kaskade untuk keselamatan arus? <em>Jawaban:</em> Batas saturasi arus dapat dijepit eksplisit di referensi lingkar dalam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan otomatis PID berbasis relai.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 12.D (<em>Desain pengamat arus dan kecepatan berbasis enkoder</em>) dan memasok landasan bagi Bab 13.A (<em>Penurunan matriks keadaan orde-4 dari hukum Newton</em>). Rujukan: [S2] Bab 11; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti driver servo siap pakai dengan kontroler ruang keadaan kustom tanpa menyediakan pembatas arus perangkat keras.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Implementasi untuk Sistem Massa–Pegas–Peredam Ganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sistem mekanik orde-4 dua derajat kebebasan untuk menunjukkan interaksi antar-mode getaran.</p>

<details>
<summary><h3>A. Penurunan matriks keadaan orde-4 dari hukum Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun model ruang keadaan dua kereta bermassa terhubung pegas dan peredam secara eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram benda bebas massa <em>m<sub>1</sub></em> dan <em>m<sub>2</sub></em></li>
    <li>Pemilihan vektor keadaan <em>[q<sub>1</sub>, q̇<sub>1</sub>, q<sub>2</sub>, q̇<sub>2</sub>]<sup>T</sup></em></li>
    <li>Matriks kekakuan dan redaman terkopling</li>
    <li>Pemeriksaan simetri energi total</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>m<sub>1</sub>, m<sub>2</sub></em> [kg]; <em>k<sub>1</sub>, k<sub>2</sub></em> [N/m]; <em>b<sub>1</sub>, b<sub>2</sub></em> [N·s/m]; <em>u</em> = gaya pada massa pertama [N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kedua persamaan Newton orde-2. 2. Nyatakan percepatan <em>q̈<sub>1</sub>, q̈<sub>2</sub></em> terpisah. 3. Susun dalam matriks 4×4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua pasang kutub kompleks konjugat muncul sesuai dua frekuensi alami getaran (mode sefase berfrekuensi rendah dan mode berlawanan berfrekuensi tinggi). <strong>Latihan:</strong> Berapa ukuran matriks <em>B</em> untuk satu gaya tunggal? <em>Jawaban:</em> 4 × 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pegas linier Hukum Hooke.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 12.E (<em>Analisis perbandingan dengan kontrol PID kaskade</em>) dan memasok landasan bagi Bab 13.B (<em>Identifikasi mode gerak sefase dan berlawanan fase</em>). Rujukan: [S1] Bab 2; [S3] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan tanda gaya pegas kopel <em>k<sub>2</sub>(q<sub>2</sub> - q<sub>1</sub>)</em> antara massa pertama dan kedua.</p>

</details>

<details>
<summary><h3>B. Identifikasi mode gerak sefase dan berlawanan fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami makna fisik vektor eigen untuk mengetahui massa mana yang bergerak paling aktif pada tiap frekuensi alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami <em>ω<sub>n1</sub></em> dan <em>ω<sub>n2</sub></em></li>
    <li>Rasio amplitudo vektor eigen <em>v<sub>1</sub></em> dan <em>v<sub>2</sub></em></li>
    <li>Perbedaan redaman antar-mode</li>
    <li>Visualisasi respon impuls bebas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ω<sub>n1</sub> &lt; ω<sub>n2</sub></em> = dua frekuensi alami sistem orde-4 [rad/s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai eigen dan vektor eigen <em>A</em>. 2. Bandingkan tanda elemen posisi <em>q<sub>1</sub></em> dan <em>q<sub>2</sub></em> pada tiap vektor eigen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mode pertama memiliki tanda yang sama (bergerak sefase bersama), sedangkan mode kedua berlawanan tanda (saling mendekat–menjauh). <strong>Latihan:</strong> Mode mana yang biasanya lebih cepat meredam? <em>Jawaban:</em> Mode berlawanan fase karena peredam tengah bekerja maksimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis elemen hingga kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 13.A (<em>Penurunan matriks keadaan orde-4 dari hukum Newton</em>) dan memasok landasan bagi Bab 13.C (<em>Uji keterkendalian dengan satu aktuator gaya tunggal</em>). Rujukan: [S2] Bab 3; [S5] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan sistem dua massa terkopel lunak menjadi satu massa tunggal lalu terkejut saat muncul resonansi kedua.</p>

</details>

<details>
<summary><h3>C. Uji keterkendalian dengan satu aktuator gaya tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah satu gaya pada massa pertama cukup untuk mengontrol kedua mode getaran secara bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan matriks <em>C<sub>o</sub></em> ukuran 4×4</li>
    <li>Kondisi kehilangan keterkendalian bila <em>k<sub>2</sub> = 0</em></li>
    <li>Dampak kelemahan pegas kopel pada <em>σ<sub>min</sub></em></li>
    <li>Evaluasi dengan uji PBH</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>rank(C<sub>o</sub>) = 4</em> = syarat kendali penuh keempat variabel keadaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>B, AB, A<sup>2</sup>B, A<sup>3</sup>B</em>. 2. Periksa determinan dan bilangan kondisi <em>C<sub>o</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat <em>k<sub>2</sub> &gt; 0</em> dan <em>b<sub>2</sub> &gt; 0</em>, satu gaya pada <em>m<sub>1</sub></em> mampu mengontrol seluruh 4 keadaan; bila pegas kopel putus (<em>k<sub>2</sub>=b<sub>2</sub>=0</em>), peringkat jatuh menjadi 2. <strong>Latihan:</strong> Mengapa pegas lunak menghasilkan bilangan kondisi besar? <em>Jawaban:</em> Karena energi lambat mengalir ke massa kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan batas gaya maksimum aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 13.B (<em>Identifikasi mode gerak sefase dan berlawanan fase</em>) dan memasok landasan bagi Bab 13.D (<em>Keteramatan ketika hanya posisi massa kedua yang diukur</em>). Rujukan: [S1] Bab 9.6; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu gaya pada <em>m<sub>1</sub></em> untuk meredam cepat getaran <em>m<sub>2</sub></em> yang terhubung lewat pegas sangat lunak tanpa mengecek gaya puncak.</p>

</details>

<details>
<summary><h3>D. Keteramatan ketika hanya posisi massa kedua yang diukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kelayakan mengukur posisi beban ujung <em>q<sub>2</sub></em> saja untuk mengestimasi posisi dan kecepatan kedua massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan <em>O<sub>b</sub></em> dengan <em>C = [0, 0, 1, 0]</em></li>
    <li>Bandingkan <em>σ<sub>min</sub></em> sensor di <em>m<sub>1</sub></em> vs <em>m<sub>2</sub></em></li>
    <li>Efek kekakuan kopel pada keteramatan</li>
    <li>Implikasi bagi desain peredam aktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>C = [0, 0, 1, 0]</em> = sensor non-<em>co-located</em> pada beban massa kedua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk <em>O<sub>b</sub></em> 4×4 untuk masing-masing opsi sensor. 2. Bandingkan nilai singular terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selama <em>k<sub>2</sub> &gt; 0</em>, kedua opsi (sensor di <em>m<sub>1</sub></em> atau di <em>m<sub>2</sub></em>) memberi peringkat penuh 4, tetapi konfigurasi non-<em>co-located</em> lebih sensitif terhadap fasa tunda. <strong>Latihan:</strong> Mana yang secara klasik lebih mudah distabilkan terhadap perubahan parameter? <em>Jawaban:</em> Sensor <em>co-located</em> pada <em>m<sub>1</sub></em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model getaran balok fleksibel orde tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 13.C (<em>Uji keterkendalian dengan satu aktuator gaya tunggal</em>) dan memasok landasan bagi Bab 13.E (<em>Penempatan kutub untuk peredaman aktif getaran</em>). Rujukan: [S4] Bab 7; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan uji stabilitas saat beban massa kedua berubah beratnya pada konfigurasi sensor non-<em>co-located</em>.</p>

</details>

<details>
<summary><h3>E. Penempatan kutub untuk peredaman aktif getaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser dua pasang kutub kompleks berredaman tipis ke sebelah kiri agar osilasi cepat mereda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan rasio redaman target <em>ζ = 0,707</em></li>
    <li>Penggunaan Ackermann/komputer untuk orde-4</li>
    <li>Verifikasi usaha gaya puncak <em>u<sub>max</sub></em></li>
    <li>Perbandingan energi getaran sebelum dan sesudah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ζ<sub>target</sub> = 0,707</em> = rasio redaman kompromi cepat dan minim lonjakan (≈ 4,3% OS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dua pasang kutub target berredaman 0,707. 2. Hitung vektor <em>K = [k<sub>1</sub>, k<sub>2</sub>, k<sub>3</sub>, k<sub>4</sub>]</em>. 3. Simulasikan respons awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menaikkan redaman efektif dari <em>ζ = 0,05</em> ke <em>0,7</em> memangkas waktu penetapan getaran lebih dari 10× lipat tanpa perlu menambah peredam mekanik berat. <strong>Latihan:</strong> Berapa perkiraan lonjakan untuk pasangan kutub dengan <em>ζ = 0,707</em>? <em>Jawaban:</em> Sekitar 4,3%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan peredaman aktif optimal berbasis LQR tersedia di Buku 78.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 13.D (<em>Keteramatan ketika hanya posisi massa kedua yang diukur</em>) dan memasok landasan bagi Bab 14.A (<em>Linierisasi lokal di sekitar sudut tegak θ ≈ 0</em>). Rujukan: [S1] Bab 10.2; [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan seluruh redaman mekanis fisik karena mengandalkan peredaman aktif saja yang hilang saat daya listrik padam.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Implementasi pada Sistem Bandul Terbalik (Inverted Pendulum)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan stabilisasi sistem tak stabil terbuka di sekitar titik keseimbangan atas menggunakan umpan balik keadaan.</p>

<details>
<summary><h3>A. Linierisasi lokal di sekitar sudut tegak θ ≈ 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan model linier orde-4 kereta–bandul dengan pendekatan <em>sin(θ) ≈ θ</em> dan <em>cos(θ) ≈ 1</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gerak Euler–Lagrange kereta dan batang</li>
    <li>Pengabaian suku kuadrat kecepatan sudut <em>θ̇<sup>2</sup></em></li>
    <li>Matriks <em>A</em> dan <em>B</em> dalam parameter fisik</li>
    <li>Batas validitas sudut ±10°–15°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>M</em> = massa kereta [kg]; <em>m</em> = massa bandul [kg]; <em>l</em> = jarak ke pusat massa [m]; <em>θ</em> = deviasi sudut dari vertikal [rad].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Linierkan <em>sin(θ) → θ</em>, <em>cos(θ) → 1</em>, <em>θ̇<sup>2</sup> → 0</em>. 2. Isolasi <em>ẍ</em> dan <em>θ̈</em> dalam bentuk matriks ruang keadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada <em>θ</em> = 10° (0,1745 rad), galat aproksimasi <em>sin(θ)</em> hanya 0,5%, sehingga model linier masih cukup akurat di dekat posisi tegak. <strong>Latihan:</strong> Berapa persen galat <em>sin(θ)</em> saat sudut mencapai 45°? <em>Jawaban:</em> Sekitar 11% (model linier mulai menyimpang).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma ayun-naik nonlinier (<em>swing-up</em>) di Buku 80.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 13.E (<em>Penempatan kutub untuk peredaman aktif getaran</em>) dan memasok landasan bagi Bab 14.B (<em>Analisis kutub tidak stabil terbuka di separuh kanan bidang-s</em>). Rujukan: [S1] Bab 3; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan model linier tegak atas saat bandul masih tergantung di posisi bawah atau berayun pada sudut besar.</p>

</details>

<details>
<summary><h3>B. Analisis kutub tidak stabil terbuka di separuh kanan bidang-s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi nilai eigen positif nyata yang menyebabkan bandul jatuh secara eksponensial tanpa kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan satu kutub positif <em>+√(g/l)</em></li>
    <li>Satu kutub di titik asal <em>λ = 0</em> akibat posisi kereta</li>
    <li>Konsekuensi ketidakstabilan lingkar terbuka</li>
    <li>Syarat perlu frekuensi cuplik minimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>p<sub>u</sub> ≈ +√[(M+m)g / (Ml)]</em> = laju jatuh eksponensial bandul [rad/s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung determinan <em>det(sI - A)</em>. 2. Temukan nilai eigen positif. 3. Hitung konstanta waktu jatuh <em>τ<sub>u</sub> = 1/p<sub>u</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Batang sepanjang <em>l</em> = 0,5 m jatuh dengan konstanta waktu sekitar 0,23 s; kontroler harus bertindak jauh lebih cepat dari angka tersebut. <strong>Latihan:</strong> Bandul yang lebih panjang lebih mudah atau lebih sulit diseimbangkan? <em>Jawaban:</em> Lebih mudah karena laju jatuh <em>p<sub>u</sub></em> lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pada bidang gerak satu sumbu horizontal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 14.A (<em>Linierisasi lokal di sekitar sudut tegak θ ≈ 0</em>) dan memasok landasan bagi Bab 14.C (<em>Uji keterkendalian dan keteramatan sensor posisi kereta</em>). Rujukan: [S2] Bab 3; [S7] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bandul dapat diseimbangkan dengan frekuensi cuplik lambat yang mendekati konstanta waktu jatuhnya.</p>

</details>

<details>
<summary><h3>C. Uji keterkendalian dan keteramatan sensor posisi kereta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi apakah gaya kereta tunggal mampu menyeimbangkan batang dan apakah sensor posisi kereta cukup untuk mengamati sudut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Kalman <em>C<sub>o</sub></em> ukuran 4×4</li>
    <li>Perbandingan <em>C</em> sensor posisi kereta saja vs. kereta + sudut</li>
    <li>Alasan mekanis mengapa posisi kereta saja cukup secara teori</li>
    <li>Kebutuhan sensor sudut praktis karena batas linierisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>C = [1, 0, 0, 0]</em> = hanya mengukur posisi kereta <em>x</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji peringkat <em>C<sub>o</sub></em> dan <em>O<sub>b</sub></em> untuk opsi satu sensor. 2. Uji perubahan jika hanya sudut <em>θ</em> yang diukur (tanpa posisi kereta).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika hanya sudut <em>θ</em> yang diukur, posisi kereta menjadi tak teramati (kereta dapat meluncur menjauh tanpa terdeteksi). <strong>Latihan:</strong> Sensor minimal mana yang menjamin <em>rank(O<sub>b</sub>) = 4</em> secara teori? <em>Jawaban:</em> Posisi kereta <em>x</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori murni tanpa mempertimbangkan gesekan rel kereta.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 14.B (<em>Analisis kutub tidak stabil terbuka di separuh kanan bidang-s</em>) dan memasok landasan bagi Bab 14.D (<em>Perancangan regulator penyeimbang dengan pole placement</em>). Rujukan: [S1] Bab 9.6; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang hanya giroskop/enkoder sudut pada batang lalu terkejut melihat kereta bergerak terus hingga menabrak ujung rel.</p>

</details>

<details>
<summary><h3>D. Perancangan regulator penyeimbang dengan pole placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan keempat kutub di separuh kiri bidang-<em>s</em> untuk menahan bandul tegak sekaligus membawa kereta kembali ke tengah rel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dua pasang kutub dominan stabil</li>
    <li>Perhitungan <em>K = [k<sub>x</sub>, k<sub>ẋ</sub>, k<sub>θ</sub>, k<sub>θ̇</sub>]</em></li>
    <li>Tanda berlawanan antara penguatan kereta dan sudut</li>
    <li>Verifikasi arah gerak awal (respons fasa tak minimum)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>k<sub>x</sub>, k<sub>θ</sub></em> = penguatan posisi kereta dan sudut bandul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>K</em> dengan rumus Ackermann. 2. Cek bahwa kereta bergerak mundur sesaat untuk menopang bandul yang condong ke depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat bandul miring sedikit ke kanan (+θ), hukum <em>u = -Kx</em> memberi dorongan kereta ke kanan lebih dahulu untuk mengembalikan pusat massa ke atas titik tumpu. <strong>Latihan:</strong> Bolehkah menukar tanda <em>k<sub>x</sub></em> secara manual? <em>Jawaban:</em> Tidak boleh, kereta akan bergerak kabur menjauh dari pusat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada stabilisasi di titik tetap <em>x = 0, θ = 0</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 14.C (<em>Uji keterkendalian dan keteramatan sensor posisi kereta</em>) dan memasok landasan bagi Bab 14.E (<em>Batas sudut linierisasi dan kegagalan saat gangguan besar</em>). Rujukan: [S1] Bab 10.2; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak fenomena kereta bergerak berlawanan sesaat di awal perintah langkah sebagai kerusakan kontroler.</p>

</details>

<details>
<summary><h3>E. Batas sudut linierisasi dan kegagalan saat gangguan besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa regulator linier kehilangan stabilitas bila gangguan dorongan melampaui batas sudut dan batas gaya motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <em>u<sub>sat</sub></em> terhadap sudut awal maksimum</li>
    <li>Daerah tarikan (<em>region of attraction</em>) lokal</li>
    <li>Prosedur proteksi pemutus darurat saat <em>|θ| &gt; 25°</em></li>
    <li>Kebutuhan kendali nonlinier untuk pemulihan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>θ<sub>max</sub></em> = sudut deviasi terbesar sebelum gaya pemulih menjenuhkan motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya minimum untuk menahan gravitasi <em>u<sub>req</sub> ≈ (M+m)g tan(θ)</em>. 2. Bandingkan dengan gaya puncak motor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada bandul dengan batas dorong motor terbatas, dorongan impuls yang melebihi sudut 20° memicu saturasi aktuator sehingga regulator tak mampu menyelamatkan batang. <strong>Latihan:</strong> Apa langkah aman perangkat lunak saat sudut melampaui ambang? <em>Jawaban:</em> Nonaktifkan daya penggerak agar kereta tidak menghantam pembatas rel.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali nonlinier dan ayun-naik dibahas pada Buku 80.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 14.D (<em>Perancangan regulator penyeimbang dengan pole placement</em>) dan memasok landasan bagi Bab 15.A (<em>Pemodelan ruang keadaan dua-kompartemen termal</em>). Rujukan: [S7] Bab 5; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi desain bandul terbalik hanya dengan simulasi linier tak terbatas sehingga kegagalan saturasi motor baru muncul di bangku uji.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Implementasi pada Sistem Termal dan Proses Berwaktu Lambat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengadaptasi teknik ruang keadaan untuk sistem dua-zona termal dengan konstanta waktu orde menit.</p>

<details>
<summary><h3>A. Pemodelan ruang keadaan dua-kompartemen termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan kesetimbangan energi dua ruang bersekat untuk mendapatkan model ruang keadaan orde-2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitansi termal <em>C<sub>1</sub>, C<sub>2</sub></em> [J/K]</li>
    <li>Resistansi termal dinding <em>R<sub>12</sub></em> dan luar <em>R<sub>2a</sub></em> [K/W]</li>
    <li>Variabel deviasi suhu <em>ΔT = T - T<sub>amb</sub></em></li>
    <li>Susunan matriks keadaan simetris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>C<sub>i</sub></em> = kapasitas panas ruang [J/K]; <em>R<sub>ij</sub></em> = hambatan panas antar-ruang [K/W]; <em>q</em> = daya pemanas [W].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis <em>C<sub>1</sub>Ṫ<sub>1</sub> = q - (T<sub>1</sub>-T<sub>2</sub>)/R<sub>12</sub></em>. 2. Tulis <em>C<sub>2</sub>Ṫ<sub>2</sub> = (T<sub>1</sub>-T<sub>2</sub>)/R<sub>12</sub> - (T<sub>2</sub>-T<sub>a</sub>)/R<sub>2a</sub></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan nilai <em>RC</em> ratusan detik, kutub alami berada dekat titik asal (misal -0,002 dan -0,008 rad/s). <strong>Latihan:</strong> Mengapa suhu lingkungan <em>T<sub>amb</sub></em> diperlakukan sebagai gangguan eksternal? <em>Jawaban:</em> Karena nilainya berubah di luar kendali pemanas.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan radiasi termal tak linier <em>T<sup>4</sup></em>.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 14.E (<em>Batas sudut linierisasi dan kegagalan saat gangguan besar</em>) dan memasok landasan bagi Bab 15.B (<em>Analisis keterkendalian dengan satu pemanas bersama</em>). Rujukan: [S1] Bab 4; [S3] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai suhu Celsius mentah tanpa mendefinisikan suhu deviasi sehingga muncul suku offset konstan yang terlewat.</p>

</details>

<details>
<summary><h3>B. Analisis keterkendalian dengan satu pemanas bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah satu elemen pemanas di kompartemen pertama mampu mengatur suhu kedua ruangan sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji peringkat <em>C<sub>o</sub></em> terhadap hambatan sekat <em>R<sub>12</sub></em></li>
    <li>Keterbatasan fisis bila pemanas hanya memanaskan (<em>u ≥ 0</em>)</li>
    <li>Kehilangan keterkendalian bila sekat terisolasi sempurna</li>
    <li>Pertukaran energi satu arah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>0 ≤ u(t) ≤ P<sub>max</sub></em> = kendala unipolar daya elemen pemanas listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji <em>rank(C<sub>o</sub>) = 2</em>. 2. Periksa bahwa <em>R<sub>12</sub></em> berhingga agar panas dapat mengalir ke ruang kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Secara aljabar model teruji terkendali penuh, namun secara fisik pemanas tidak dapat mendinginkan lebih cepat daripada laju rugi panas alami ke udara luar. <strong>Latihan:</strong> Bagaimana cara mengatasi kendala pendinginan lambat bila diperlukan? <em>Jawaban:</em> Tambahkan kipas pembuang atau pendingin aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali model prediktif (MPC) berkendala.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 15.A (<em>Pemodelan ruang keadaan dua-kompartemen termal</em>) dan memasok landasan bagi Bab 15.C (<em>Desain servo tipe-1 untuk pelacakan suhu tanpa galat tunak</em>). Rujukan: [S1] Bab 9.6; [S2] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suhu dapat turun secepat saat dipanaskan hanya karena persamaan linier memperbolehkan nilai <em>u</em> negatif.</p>

</details>

<details>
<summary><h3>C. Desain servo tipe-1 untuk pelacakan suhu tanpa galat tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan aksi integral pada ruang keadaan agar suhu ruang target tetap tepat meskipun suhu lingkungan turun drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Augmentasi keadaan integral galat suhu</li>
    <li>Penolakan perubahan suhu ruangan luar</li>
    <li>Penyesuaian skala satuan waktu (detik ke menit)</li>
    <li>Uji batas daya pemanas maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>e<sub>T</sub> = T<sub>set</sub> - T<sub>2</sub></em> [K] = galat suhu ruang target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Skalakan matriks ke satuan menit agar koefisien lebih terkelola. 2. Rancang penguatan orde-3 untuk menempatkan kutub sedikit lebih cepat dari dinamika alami.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan aksi integral, penurunan mendadak suhu udara luar sebesar 5 °C tidak meninggalkan galat tunak di ruang kedua. <strong>Latihan:</strong> Apa efek jika <em>P<sub>max</sub></em> terlalu kecil? <em>Jawaban:</em> Pemanas menjenuh di 100% dan integrator berisiko <em>windup</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembatasan <em>anti-windup</em> dibahas di literatur implementasi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 15.B (<em>Analisis keterkendalian dengan satu pemanas bersama</em>) dan memasok landasan bagi Bab 15.D (<em>Pengamat suhu ruang internal berbasis sensor dinding luar</em>). Rujukan: [S1] Bab 10.3; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang laju respons 10× lebih cepat dari kemampuan pemanas fisik sehingga terjadi <em>overshoot</em> termal yang lama mendingin.</p>

</details>

<details>
<summary><h3>D. Pengamat suhu ruang internal berbasis sensor dinding luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengestimasi suhu bagian inti ruang yang sulit dipasang sensor termokopel menggunakan bacaan suhu permukaan luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keteramatan dari sensor ruang kedua</li>
    <li>Penempatan kutub pengamat lambat agar kebal derau termokopel</li>
    <li>Sensitivitas terhadap perubahan isolasi dinding</li>
    <li>Verifikasi konvergensi saat pemanasan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>T̂<sub>1</sub></em> = estimasi suhu inti ruang [°C]; <em>T<sub>2</sub></em> = suhu terukur sensor dinding luar [°C].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan <em>rank(O<sub>b</sub>) = 2</em>. 2. Tempatkan kutub pengamat 2×–3× lebih cepat dari kutub pengontrol termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Karena laju sinyal termal sangat lambat, filter pengamat otomatis menolak fluktuasi derau acak sensor termokopel berfrekuensi tinggi. <strong>Latihan:</strong> Apa akibat jika dinding isolasi mengalami kerusakan mendadak? <em>Jawaban:</em> Nilai <em>R<sub>12</sub></em> berubah sehingga estimasi <em>T̂<sub>1</sub></em> meleset.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model difusi panas persamaan diferensial parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 15.C (<em>Desain servo tipe-1 untuk pelacakan suhu tanpa galat tunak</em>) dan memasok landasan bagi Bab 15.E (<em>Pemilihan waktu cuplik diskret yang sesuai dinamika lambat</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai konstanta ruang kosong untuk mengestimasi suhu oven yang sedang terisi penuh muatan logam berat.</p>

</details>

<details>
<summary><h3>E. Pemilihan waktu cuplik diskret yang sesuai dinamika lambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung periode pencuplikan <em>T<sub>s</sub></em> yang optimal untuk sistem termal tanpa membuang sumber daya CPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 1/10–1/20 konstanta waktu dominan</li>
    <li>Hindari <em>T<sub>s</sub></em> terlalu kecil pada presisi <em>float32</em></li>
    <li>Masalah pembulatan <em>A<sub>d</sub> ≈ I</em> saat <em>T<sub>s</sub></em> sangat kecil</li>
    <li>Sinkronisasi dengan siklus switching PWM lambat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>τ<sub>dom</sub></em> = konstanta waktu termal dominan [s]; <em>T<sub>s</sub></em> = waktu cuplik kontroler [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>τ<sub>dom</sub> = 1/|Re(λ<sub>dom</sub>)|</em>. 2. Tetapkan <em>T<sub>s</sub></em> antara <em>τ<sub>dom</sub>/20</em> hingga <em>τ<sub>dom</sub>/10</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk oven berkonstanta waktu 500 s, pencuplikan setiap 10–25 s sudah memadai dan menghindari galat pembulatan matriks eksponensial. <strong>Latihan:</strong> Apa risiko memakai <em>T<sub>s</sub></em> = 1 ms pada sistem oven lambat? <em>Jawaban:</em> Matriks <em>A<sub>d</sub></em> kehilangan perbedaan dari identitas pada aritmetika presisi tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan perangkat keras solid-state relay.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 15.D (<em>Pengamat suhu ruang internal berbasis sensor dinding luar</em>) dan memasok landasan bagi Bab 16.A (<em>Salah tafsir rank biner tanpa memeriksa condition number</em>). Rujukan: [S4] Bab 8; [S7] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan frekuensi cuplik cepat khas motor servo untuk proses suhu lambat tanpa memakai aritmetika presisi ganda.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Diagnostik Masalah Numerik dan Salah Tafsir Lazim</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum jebakan umum dalam pemodelan ruang keadaan, perhitungan matriks, dan pengujian komputer.</p>

<details>
<summary><h3>A. Salah tafsir rank biner tanpa memeriksa condition number</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahaya fungsi <code>rank()</code> bawaan komputer yang bergantung pada ambang toleransi tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan peringkat aljabar dan numerik</li>
    <li>Peran dekomposisi nilai singular (SVD)</li>
    <li>Kasus matriks nyaris singular dengan <em>σ<sub>min</sub> ≈ 10<sup>-10</sup></em></li>
    <li>Interpretasi praktis bagi energi kendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>SVD</em> = <em>Singular Value Decomposition</em>; <em>σ<sub>1</sub> ≥ ... ≥ σ<sub>n</sub></em> = nilai singular matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu cetak seluruh nilai singular <em>σ<sub>i</sub></em> dari <em>C<sub>o</sub></em> dan <em>O<sub>b</sub></em>. 2. Waspadai bila rasio <em>σ<sub>1</sub>/σ<sub>n</sub> &gt; 10<sup>6</sup></em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah sistem bisa saja terbaca <em>rank = 4</em> oleh komputer padahal membutuhkan torsi sejuta kali lebih besar untuk menggerakkan mode keempat. <strong>Latihan:</strong> Nilai apa yang harus selalu diperiksa selain <em>rank</em>? <em>Jawaban:</em> Bilangan kondisi <em>κ = σ<sub>max</sub>/σ<sub>min</sub></em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pustaka presisi sebarang (<em>arbitrary precision</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 15.E (<em>Pemilihan waktu cuplik diskret yang sesuai dinamika lambat</em>) dan memasok landasan bagi Bab 16.B (<em>Kesalahan pencoretan kutub-nol tak stabil dalam model</em>). Rujukan: [S5] Bab 6; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan jawaban ya/tidak dari determinan <em>det(C<sub>o</sub>) ≠ 0</em> pada matriks berorde tinggi tanpa melihat skalanya.</p>

</details>

<details>
<summary><h3>B. Kesalahan pencoretan kutub-nol tak stabil dalam model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan risiko fatal menghapus faktor sama <em>(s - a)</em> dengan <em>a &gt; 0</em> saat menyederhanakan diagram blok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda stabilitas input–output vs. stabilitas internal</li>
    <li>Contoh mode laten membengkak eksponensial</li>
    <li>Uji eksistensi realisasi minimal</li>
    <li>Prosedur audit fungsi alih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Internal Stability</em> = seluruh nilai eigen matriks keadaan berada di separuh kiri bidang-<em>s</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan pernah mencoret faktor tak stabil secara simbolik. 2. Periksa selalu nilai eigen dari matriks gabungan keseluruhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Walaupun fungsi alih tampak stabil karena pencoretan <em>(s - 2)</em>, setiap gangguan kecil di kondisi awal tetap membuat variabel keadaan internal tumbuh sebagai <em>e<sup>2t</sup></em>. <strong>Latihan:</strong> Apakah sistem dengan pencoretan kutub-nol tak stabil aman diimplementasikan? <em>Jawaban:</em> Tidak aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk model linier.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 16.A (<em>Salah tafsir rank biner tanpa memeriksa condition number</em>) dan memasok landasan bagi Bab 16.C (<em>Risiko pole placement terlalu agresif terhadap derau</em>). Rujukan: [S1] Bab 9.6; [S3] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan persamaan secara otomatis dengan perangkat lunak simbolik tanpa meninjau faktor apa yang dicoret.</p>

</details>

<details>
<summary><h3>C. Risiko pole placement terlalu agresif terhadap derau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan amplifikasi derau saat insinyur memaksa kutub lingkar tertutup berpindah terlalu jauh ke kiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kubik atau kuadrat antara lokasi kutub dan besar <em>K</em></li>
    <li>Kenaikan lebar pita (<em>bandwidth</em>) yang memasukkan derau</li>
    <li>Dampak pada keausan aktuator dan pemanasan motor</li>
    <li>Batas kecepatan realistis 2×–4× dinamika alami</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ω<sub>bw</sub></em> = lebar pita lingkar tertutup [rad/s]; <em>K<sub>rms</sub></em> = penguatan amplifikasi derau.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan <em>‖K‖</em> untuk beberapa pilihan lokasi kutub. 2. Hentikan pergeseran ke kiri begitu sinyal kontrol mulai didominasi derau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memindahkan dua kutub dari -1, -2 menjadi -10, -10 menaikkan <em>k<sub>1</sub></em> dari 18 menjadi 98 (lebih dari 5× lipat). <strong>Latihan:</strong> Apa tanda di perangkat keras bahwa <em>K</em> terlalu tinggi? <em>Jawaban:</em> Aktuator berdengung panas meskipun referensi diam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter adaptif penghilang derau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 16.B (<em>Kesalahan pencoretan kutub-nol tak stabil dalam model</em>) dan memasok landasan bagi Bab 16.D (<em>Dampak pemilihan skala satuan fisik yang tidak seragam</em>). Rujukan: [S4] Bab 7; [S7] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lokasi kutub di -50 rad/s hanya agar grafik simulasi ideal bebas derau terlihat selesai dalam sekejap.</p>

</details>

<details>
<summary><h3>D. Dampak pemilihan skala satuan fisik yang tidak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pencampuran milimeter, kilometer, volt, dan mega-ohm merusak akurasi perhitungan komputer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab matriks berisikan angka 10<sup>-6</sup> sekaligus 10<sup>6</sup></li>
    <li>Normalisasi variabel ke rentang nominal orde-1</li>
    <li>Dampak penskalaan pada <em>C<sub>o</sub></em> dan rumus Ackermann</li>
    <li>Pengembalian gain ke satuan fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>D<sub>s</sub></em> = matriks diagonal penskala sehingga <em>x<sub>norm</sub> = D<sub>s</sub><sup>-1</sup> x</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi tiap variabel keadaan dengan nilai kerja nominalnya. 2. Lakukan semua uji peringkat dan desain <em>K, L</em> pada variabel ternormalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Normalisasi tegangan (24 V), sudut (1 rad), dan arus (5 A) sering menurunkan bilangan kondisi matriks <em>C<sub>o</sub></em> hingga ribuan kali lipat. <strong>Latihan:</strong> Apakah nilai eigen sistem berubah akibat penskalaan diagonal <em>D<sub>s</sub></em>? <em>Jawaban:</em> Tidak berubah (transformasi keserupaan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi prasyarat otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 16.C (<em>Risiko pole placement terlalu agresif terhadap derau</em>) dan memasok landasan bagi Bab 16.E (<em>Daftar periksa verifikasi numerik sebelum implementasi</em>). Rujukan: [S5] Bab 4; [S7] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan fungsi <code>acker()</code> langsung pada model sistem listrik–mekanik mentah tanpa menormalisasi satuan terlebih dahulu.</p>

</details>

<details>
<summary><h3>E. Daftar periksa verifikasi numerik sebelum implementasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan 6 gerbang pemeriksaan akhir yang harus lulus sebelum kode kendali diunduh ke perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ulang <em>rank</em> dan <em>κ</em> matriks <em>C<sub>o</sub>, O<sub>b</sub></em></li>
    <li>Cek seluruh nilai eigen <em>A - BK</em> dan <em>A - LC</em></li>
    <li>Uji respon puncak aktuator terhadap batas saturasi</li>
    <li>Verifikasi diskretisasi dan margin frekuensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pre-Flight Checklist</em> = daftar verifikasi biner (Lulus/Gagal) pra-uji bangku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan skrip verifikasi otomatis untuk keenam gerbang. 2. Pastikan seluruh metrik berada di dalam batas aman tertulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menjalankan verifikasi nilai eigen <em>A - LC</em> secara independen mencegah kesalahan penempatan tanda atau urutan transpos saat perhitungan manual. <strong>Latihan:</strong> Langkah apa yang harus diulang bila waktu cuplik <em>T<sub>s</sub></em> diubah? <em>Jawaban:</em> Diskretisasi ulang dan verifikasi ulang lokasi kutub di bidang-<em>z</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji keselamatan perangkat keras (LOTO/E-stop).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 16.D (<em>Dampak pemilihan skala satuan fisik yang tidak seragam</em>) dan memasok landasan bagi Bab 17.A (<em>Uji respons impuls dan tangga pada model ruang keadaan</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai penguatan langsung dari catatan kertas ke mikrokontroler tanpa verifikasi ulang nilai eigen di komputer.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Simulasi dan Prosedur Uji Bangku (Bench Test)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan alur validasi model, pengontrol, dan pengamat dari simulasi ideal hingga pengujian perangkat keras.</p>

<details>
<summary><h3>A. Uji respons impuls dan tangga pada model ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi dinamika dasar model lingkar terbuka dan tertutup terhadap ekspektasi teoretis sebelum menyertakan pengamat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan <em>t<sub>s</sub>, %OS, e<sub>ss</sub></em> terhadap hitungan analitis</li>
    <li>Verifikasi tanda arah respon awal</li>
    <li>Pemeriksaan ketercapaian <em>y<sub>ss</sub> = r</em></li>
    <li>Simpan kurva acuan (<em>baseline</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>r</sub></em> = waktu naik; <em>%OS</em> = lonjakan maksimum; <em>t<sub>s</sub>(2%)</em> = waktu penetapan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan masukan tangga satuan dengan kondisi awal nol. 2. Bandingkan hasil grafik dengan spesifikasi penempatan kutub target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk target kutub <em>-4, -5</em> tanpa nol tambahan, respon tangga dengan <em>N̄ = 20</em> harus bersifat teredam penuh tanpa <em>overshoot</em>. <strong>Latihan:</strong> Apa tanda adanya kesalahan tanda <em>N̄</em> di grafik simulasi? <em>Jawaban:</em> Keluaran melesat menuju nilai negatif referensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup pengaruh derau dan saturasi perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 16.E (<em>Daftar periksa verifikasi numerik sebelum implementasi</em>) dan memasok landasan bagi Bab 17.B (<em>Injeksi galat kondisi awal untuk memvalidasi pengamat</em>). Rujukan: [S2] Bab 5; [S3] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menguji model tertutup kompleks di perangkat keras tanpa memvalidasi respon tangga lingkar terbuka terlebih dahulu.</p>

</details>

<details>
<summary><h3>B. Injeksi galat kondisi awal untuk memvalidasi pengamat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kecepatan konvergensi <em>x̂ → x</em> dengan memberi nilai awal pengamat yang sengaja disimpangkan dari plant.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan <em>x(0) ≠ 0</em> dan <em>x̂(0) = 0</em></li>
    <li>Pantau grafik peluruhan norma galat <em>‖e(t)‖</em></li>
    <li>Bandingkan waktu peluruhan terhadap <em>4/|Re(λ<sub>obs</sub>)|</em></li>
    <li>Uji kondisi ketika sistem juga diberi referensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>‖e(t)‖ = ‖x(t) - x̂(t)‖</em> = norma vektor galat estimasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel <em>e(0)</em> sesuai deviasi terburuk yang mungkin terjadi saat startup. 2. Pastikan <em>‖e(t)‖</em> meluruh mulus mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan kutub pengamat di <em>-10, -12</em>, galat kondisi awal harus menyusut lebih dari 98% dalam waktu sekitar 0,4 detik. <strong>Latihan:</strong> Berapa faktor keamanan jika <em>x̂(0)</em> disetel sama dengan <em>x(0)</em> saat simulasi? <em>Jawaban:</em> Tidak menguji kestabilan pengamat sama sekali.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan model pengamat cocok dengan plant.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 17.A (<em>Uji respons impuls dan tangga pada model ruang keadaan</em>) dan memasok landasan bagi Bab 17.C (<em>Evaluasi ketangguhan terhadap derau putih dan bias sensor</em>). Rujukan: [S1] Bab 10.4; [S9] Bag. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimulasikan pengamat dari kondisi awal identik sehingga kesalahan penulisan tanda matriks <em>L</em> tidak pernah terlihat.</p>

</details>

<details>
<summary><h3>C. Evaluasi ketangguhan terhadap derau putih dan bias sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan sumber derau acak dan offset DC pada sinyal keluaran terukur guna menilai kehalusan sinyal aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan variansi derau sesuai lembar data sensor</li>
    <li>Pengamatan puncak riak sinyal kontrol <em>u(t)</em></li>
    <li>Uji dampak offset DC (bias) pada keluaran tunak</li>
    <li>Penyesuaian ulang kutub pengamat bila terlalu kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>σ<sub>noise</sub></em> = simpangan baku derau sensor; <em>b<sub>offset</sub></em> = bias tetap bacaan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan derau Gaussian ber-<em>σ<sub>noise</sub></em> sesuai kenyataan. 2. Periksa agar riak <em>u(t)</em> tidak melampaui 5%–10% rentang aktuator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika riak sinyal kontrol melampaui 10% dari rentang PWM pada saat referensi diam, geser kutub pengamat sedikit mendekati sumbu imajiner. <strong>Latihan:</strong> Apakah aksi integral dapat menghilangkan bias tetap pada sensor posisi sendiri? <em>Jawaban:</em> Tidak, keluaran fisik akan bergeser sebesar bias tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain filter Kalman optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 17.B (<em>Injeksi galat kondisi awal untuk memvalidasi pengamat</em>) dan memasok landasan bagi Bab 17.D (<em>Verifikasi batas saturasi torsi dan tegangan aktuator</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan simulasi derau hingga tahap pengujian motor nyata yang menyebabkan getaran kasar dan panas berlebih.</p>

</details>

<details>
<summary><h3>D. Verifikasi batas saturasi torsi dan tegangan aktuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan blok pembatas (<em>clipping</em>) eksplisit pada keluaran kontroler serta memastikan sinyal pembatas yang sama masuk ke pengamat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan sinyal <em>u<sub>sat</sub></em> ke model pengamat</li>
    <li>Pencegahan divergensi estimasi saat jenuh</li>
    <li>Pengamatan waktu pemulihan setelah saturasi</li>
    <li>Uji lonjakan referensi maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>u<sub>sat</sub> = clip(u, u<sub>min</sub>, u<sub>max</sub>)</em> = sinyal kontrol aktual yang dikirim ke aktuator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan blok saturasi tepat sebelum plant. 2. Ambil umpan masukan pengamat dari titik <em>setelah</em> blok saturasi, bukan sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika pengamat menerima <em>u</em> ideal sementara motor hanya menerima <em>u<sub>sat</sub></em>, selisih keduanya dianggap sebagai kesalahan dinamika sehingga estimasi melenceng jauh. <strong>Latihan:</strong> Ke mana jalur masukan <em>u</em> untuk pengamat harus disambungkan? <em>Jawaban:</em> Setelah blok pembatas saturasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme pemulihan anti-windup tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 17.C (<em>Evaluasi ketangguhan terhadap derau putih dan bias sensor</em>) dan memasok landasan bagi Bab 17.E (<em>Dokumentasi parameter desain untuk serah terima tim</em>). Rujukan: [S4] Bab 7; [S7] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan masukan pengamat ke sinyal sebelum pembatas daya sehingga pengamat berhalusinasi motor memberi gaya melebihi batas fisiknya.</p>

</details>

<details>
<summary><h3>E. Dokumentasi parameter desain untuk serah terima tim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar rangkuman parameter final agar teknisi perawatan dan pengembang berikutnya dapat memahami rancangan tanpa menebak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel parameter fisik dan satuan baku</li>
    <li>Daftar matriks <em>(A, B, C, K, L, N̄)</em> beserta versi</li>
    <li>Rekaman kurva uji bangku (acuan)</li>
    <li>Catatan batas aman operasi dan kode alarm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Dossier</em> = paket dokumentasi teknis serah terima desain kendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lampirkan skrip komputasi reproduksi matriks. 2. Cantumkan tanggal revisi dan nama pemeriksa pada berkas arsip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mencatat waktu cuplik <em>T<sub>s</sub></em>, batas saturasi, dan urutan tanda matriks <em>K, L</em> mencegah kesalahan fatal saat migrasi ke papan pengendali generasi berikutnya. <strong>Latihan:</strong> Sebutkan satu parameter wajib dicatat selain <em>K</em> dan <em>L</em>. <em>Jawaban:</em> Periode pencuplikan diskret <em>T<sub>s</sub></em> dan faktor skala sensor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen mutu korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 17.D (<em>Verifikasi batas saturasi torsi dan tegangan aktuator</em>) dan memasok landasan bagi Bab 18.A (<em>Spesifikasi kebutuhan dan pemodelan meja posisi presisi</em>). Rujukan: [S2] Bab 11; [S7] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan deretan angka matriks <em>K</em> dan <em>L</em> sebagai konstanta mentah di kode tanpa catatan model dan satuan asalnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Perancangan Sistem Servo Presisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh tahapan dari pemodelan hingga verifikasi akhir dalam satu studi kasus meja posisi linier.</p>

<details>
<summary><h3>A. Spesifikasi kebutuhan dan pemodelan meja posisi presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan sasaran waktu penetapan, akurasi tunak, dan model ruang keadaan meja berulir bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa kereta, kekakuan transmisi, dan gesekan viskos</li>
    <li>Target <em>t<sub>s</sub> ≤ 0,6 s</em>, <em>%OS ≤ 5%</em>, <em>e<sub>ss</sub> = 0</em></li>
    <li>Batas gaya puncak motor linier</li>
    <li>Pembentukan matriks orde-2 dan penskalaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>s,req</sub> = 0,6 s</em>; <em>%OS<sub>max</sub> = 5%</em>; <em>F<sub>max</sub></em> = batas gaya dorong motor linier [N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur parameter mekanik meja. 2. Terjemahkan spesifikasi transien menjadi daerah target kutub bidang-<em>s</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Target <em>t<sub>s</sub> ≤ 0,6 s</em> mensyaratkan bagian riil kutub dominan paling tidak di sebelah kiri <em>-6,7 rad/s</em>. <strong>Latihan:</strong> Berapa rasio redaman minimum untuk menjaga <em>%OS ≤ 5%</em>? <em>Jawaban:</em> Sekitar <em>ζ ≥ 0,69</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek kelenturan rangka pondasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 17.E (<em>Dokumentasi parameter desain untuk serah terima tim</em>) dan memasok landasan bagi Bab 18.B (<em>Verifikasi keterkendalian, keteramatan, dan skala matriks</em>). Rujukan: [S1] Bab 10; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan spesifikasi <em>t<sub>s</sub></em> sangat cepat tanpa memeriksa batas daya dorong puncak motor linier yang dipilih.</p>

</details>

<details>
<summary><h3>B. Verifikasi keterkendalian, keteramatan, dan skala matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan lengkap peringkat, nilai singular, dan bilangan kondisi sebelum merancang pengontrol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <em>C<sub>o</sub></em> dan <em>O<sub>b</sub></em> pada meja linier</li>
    <li>Penskalaan satuan meter ke milimeter untuk kerapian</li>
    <li>Pemeriksaan mode tersembunyi</li>
    <li>Keputusan penggunaan enkoder linier tunggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>res<sub>enc</sub></em> = resolusi enkoder linier optik [µm]; <em>κ</em> = bilangan kondisi ternormalisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peringkat Kalman dan PBH. 2. Periksa <em>σ<sub>min</sub></em> dan pastikan jauh dari ambang presisi komputer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemilihan enkoder optik 1 µm menjaga derau kuantisasi tetap sangat kecil sehingga memungkinkan penggunaan pengamat dengan laju cepat. <strong>Latihan:</strong> Apakah meja posisi teruji <em>observable</em> penuh dari enkoder posisi saja? <em>Jawaban:</em> Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan transmisi bebas kelonggaran (<em>backlash</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 18.A (<em>Spesifikasi kebutuhan dan pemodelan meja posisi presisi</em>) dan memasok landasan bagi Bab 18.C (<em>Desain gabungan servo integral dan pengamat orde penuh</em>). Rujukan: [S1] Bab 9.6; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan kekakuan kopling saat menyederhanakan sistem meja menjadi satu massa kaku.</p>

</details>

<details>
<summary><h3>C. Desain gabungan servo integral dan pengamat orde penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengontrol servo tipe-1 orde-3 dan pengamat orde-2 lalu memverifikasi prinsip pemisahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 3 kutub pengontrol termasuk integrator</li>
    <li>Pemilihan 2 kutub pengamat 3× lebih cepat</li>
    <li>Perhitungan <em>K, k<sub>i</sub>, L</em></li>
    <li>Uji gabungan nilai eigen orde-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>A<sub>tot</sub></em> ∈ ℝ<sup>5×5</sup> = matriks sistem gabungan servo integral + pengamat orde penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang <em>[K, k<sub>i</sub>]</em> untuk sistem teraugmentasi. 2. Rancang <em>L</em> untuk <em>(A, C)</em>. 3. Periksa kelima kutub sistem gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Hasil verifikasi memastikan kelima kutub lingkar tertutup duduk tepat pada lokasi target yang ditentukan tanpa saling bergeser. <strong>Latihan:</strong> Berapa orde total kompensator hasil gabungan tersebut? <em>Jawaban:</em> 3 (2 dari pengamat + 1 dari integrator).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mekanisme <em>anti-windup</em> kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 18.B (<em>Verifikasi keterkendalian, keteramatan, dan skala matriks</em>) dan memasok landasan bagi Bab 18.D (<em>Analisis pergeseran kutub akibat beban benda kerja berubah</em>). Rujukan: [S1] Bab 10.3–10.5; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang integrator di luar pengamat dengan tanda umpan balik yang terbalik sehingga sistem menjadi tak stabil.</p>

</details>

<details>
<summary><h3>D. Analisis pergeseran kutub akibat beban benda kerja berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketangguhan desain meja posisi saat massa benda kerja berubah dari kondisi kosong hingga muatan maksimum 3× lipat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji sudut ekstrem pada <em>m<sub>min</sub></em> dan <em>m<sub>max</sub></em></li>
    <li>Evaluasi penurunan redaman dan lonjakan</li>
    <li>Pemeriksaan margin penguatan dan fasa</li>
    <li>Batas aman perubahan beban yang diizinkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>m<sub>ratio</sub> = m<sub>max</sub> / m<sub>min</sub></em> = rasio variasi beban massa kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti nilai massa di matriks <em>A</em> dan <em>B</em>. 2. Evaluasi ulang nilai eigen matriks orde-5 terhadap kedua kondisi beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat beban dinaikkan 3× lipat, kutub dominan bergerak lebih lambat dan <em>%OS</em> naik sedikit namun tetap di dalam batas aman 10%. <strong>Latihan:</strong> Kapan sistem penjadwalan penguatan (<em>gain scheduling</em>) mulai diperlukan? <em>Jawaban:</em> Saat variasi massa begitu besar hingga mengancam stabilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjadwalan penguatan lanjutan berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 18.C (<em>Desain gabungan servo integral dan pengamat orde penuh</em>) dan memasok landasan bagi Bab 18.E (<em>Ringkasan hasil pengujian dan catatan operasional</em>). Rujukan: [S2] Bab 11; [S7] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memvalidasi meja posisi saat kosong lalu mengirim mesin ke lini yang memuat cetakan baja berat.</p>

</details>

<details>
<summary><h3>E. Ringkasan hasil pengujian dan catatan operasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pencapaian spesifikasi meja posisi beserta daftar pantau perawatan untuk tim operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan target vs. hasil aktual</li>
    <li>Verifikasi deviasi kalibrasi titik nol</li>
    <li>Rekomendasi pemeriksaan rel dan pelumasan</li>
    <li>Arsip parameter digital terverifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Acceptance Sheet</em> = lembar penutupan teknis pengujian studi kasus meja posisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap spesifikasi awal (Lulus/Gagal). 2. Lampirkan kurva respon tangga aktual dan catatan beban maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meja posisi memenuhi sasaran <em>t<sub>s</sub> ≤ 0,6 s</em>, <em>%OS ≤ 5%</em>, dan galat tunak nol tanpa melampaui batas arus driver motor. <strong>Latihan:</strong> Tindakan apa yang wajib dilakukan jika rel linier mulai kering dan gesekan naik? <em>Jawaban:</em> Periksa pelumasan dan verifikasi ulang residu pengamat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan biaya siklus hidup (LCC).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 18.D (<em>Analisis pergeseran kutub akibat beban benda kerja berubah</em>) dan memasok landasan bagi Bab 19.A (<em>Ringkasan alur keputusan desain ruang keadaan</em>). Rujukan: [S4] Bab 7; [S7] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan pengujian tanpa menyertakan batas puncak tegangan/arus yang benar-benar terukur saat uji tangga.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan Jembatan ke Topik Kendali Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup cakupan buku dengan merangkum peta keputusan dan mengarahkan pembaca ke buku lanjutan dalam seri Teknik Mesin.</p>

<details>
<summary><h3>A. Ringkasan alur keputusan desain ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan peta alur ringkas mulai dari pemodelan LTI hingga implementasi pengontrol–pengamat diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pemodelan dan penskalaan satuan</li>
    <li>Gerbang uji Kalman, PBH, dan <em>condition number</em></li>
    <li>Pemilihan regulator vs. servo integral</li>
    <li>Validasi terpadu sebelum uji bangku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Workflow Gate</em> = urutan langkah wajib sebelum pindah ke tahap desain berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi model dan stabilitas terbuka. 2. Uji peringkat penuh. 3. Rancang <em>K</em> dan <em>L</em> terpisah. 4. Validasi ketangguhan dan saturasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengikuti urutan ini mencegah kegagalan paling umum seperti merancang pengamat pada sistem yang ternyata tidak teramati. <strong>Latihan:</strong> Gerbang mana yang tidak boleh dilewati sebelum menghitung rumus Ackermann? <em>Jawaban:</em> Uji peringkat keterkendalian dan bilangan kondisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada ruang lingkup sistem linier waktu tak berubah (LTI).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 18.E (<em>Ringkasan hasil pengujian dan catatan operasional</em>) dan memasok landasan bagi Bab 19.B (<em>Kapan berpindah dari pole placement ke kendali optimal LQR</em>). Rujukan: [S1] Bab 9–10; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke penulisan kode kontroler tanpa melewati tahap verifikasi peringkat dan analisis sensitivitas.</p>

</details>

<details>
<summary><h3>B. Kapan berpindah dari pole placement ke kendali optimal LQR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan memilih lokasi kutub secara manual pada sistem berorde tinggi dan peran optimasi energi LQR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesulitan menebak lokasi kutub untuk <em>n ≥ 6</em> atau MIMO</li>
    <li>Konsep fungsi biaya kuadratik <em>Q</em> dan <em>R</em></li>
    <li>Jaminan margin stabilitas bawaan LQR (GM=∞, PM≥60°)</li>
    <li>Jembatan langsung menuju Buku 78</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>J = ∫ (x<sup>T</sup>Qx + u<sup>T</sup>Ru) dt</em> = indeks kinerja kuadratik linier (LQR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <em>pole placement</em> untuk sistem SISO orde rendah yang fokus pada bentuk transien. 2. Beralih ke LQR bila sistem berorde tinggi atau membutuhkan kompromi energi terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem MIMO 6 keadaan dengan 3 aktuator, <em>pole placement</em> memberi kebebasan tak unik yang sulit ditangani manual, sementara LQR menyelesaikan penguatan unik secara otomatis. <strong>Latihan:</strong> Mengapa LQR tidak dibahas mendalam di buku ini? <em>Jawaban:</em> Karena menjadi pokok utama Buku 78.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa panduan transisi; penurunan persamaan Riccati ada di Buku 78.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 19.A (<em>Ringkasan alur keputusan desain ruang keadaan</em>) dan memasok landasan bagi Bab 19.C (<em>Kapan filter Kalman stokastik dibutuhkan di atas Luenberger</em>). Rujukan: [S1] Bab 10.6; [S4] Bab 7.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menebak 8 lokasi kutub secara manual pada sistem multi-input besar yang menghasilkan usaha aktuator tidak seimbang.</p>

</details>

<details>
<summary><h3>C. Kapan filter Kalman stokastik dibutuhkan di atas Luenberger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara pengamat deterministik Luenberger dengan estimator optimal berbasis kovarians derau (filter Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran kovarians derau proses <em>Q<sub>n</sub></em> dan ukur <em>R<sub>n</sub></em></li>
    <li>Trade-off matematis penempatan kutub <em>L</em> tetap vs. optimal</li>
    <li>Kapan Luenberger sudah memadai di industri</li>
    <li>Catatan batas cakupan seri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Q<sub>n</sub>, R<sub>n</sub></em> = matriks kovarians derau proses dan derau sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Luenberger ketika SNR sensor tinggi dan model cukup akurat. 2. Pertimbangkan filter Kalman bila derau pengukuran stokastik mendominasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada posisi servo enkoder bersih di lantai pabrik, pengamat Luenberger sudah cukup cepat dan ringan komputasinya dibanding menghitung pembaruan matriks kovarians setiap siklus. <strong>Latihan:</strong> Apa perbedaan utama masukan informasi desain antara Luenberger dan Kalman? <em>Jawaban:</em> Luenberger memakai lokasi kutub target, sedangkan Kalman memakai statistik kovarians derau.</p>

  <h4>Batas Cakupan</h4>
  <p>Filter Kalman penuh berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 19.B (<em>Kapan berpindah dari pole placement ke kendali optimal LQR</em>) dan memasok landasan bagi Bab 19.D (<em>Kesiapan dasar menuju analisis sistem nonlinier</em>). Rujukan: [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan filter Kalman penuh tanpa data statistik derau yang terukur sehingga matriks kovarians hanya ditebak sembarangan.</p>

</details>

<details>
<summary><h3>D. Kesiapan dasar menuju analisis sistem nonlinier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep mana dari teori linier yang tetap berlaku lokal dan mana yang harus digantikan saat memasuki ranah nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keabsahan linierisasi Jacobian di sekitar titik setimbang</li>
    <li>Hilangnya prinsip superposisi dan pemisahan</li>
    <li>Kebutuhan metode langsung Lyapunov</li>
    <li>Pengantar ke cakupan Buku 80</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ẋ = f(x, u)</em> = model sistem dinamis nonlinier umum; <em>J<sub>f</sub></em> = matriks Jacobian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi titik setimbang <em>f(x<sub>0</sub>, u<sub>0</sub>) = 0</em>. 2. Hitung matriks linier lokal <em>(A, B)</em> dari turunan parsial <em>f</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pengetahuan tentang nilai eigen dan kestabilan lokal di buku ini menjadi syarat wajib sebelum mempelajari fungsi energi Lyapunov di ranah nonlinier. <strong>Latihan:</strong> Apakah prinsip superposisi berlaku untuk sistem nonlinier? <em>Jawaban:</em> Tidak berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis nonlinier penuh menjadi bahasan Buku 80.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil Bab 19.C (<em>Kapan filter Kalman stokastik dibutuhkan di atas Luenberger</em>) dan memasok landasan bagi Bab 19.E (<em>Peta keterkaitan ke Buku 78 dan Buku 80 pada cabang yang sama</em>). Rujukan: [S7] Bab 5; [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji kestabilan nilai eigen Jacobian untuk menyimpulkan kestabilan global saat sistem beroperasi jauh dari titik setimbang.</p>

</details>

<details>
<summary><h3>E. Peta keterkaitan ke Buku 78 dan Buku 80 pada cabang yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 75 dengan menunjukkan batas tanggung jawab yang tegas terhadap buku pendamping di rumpun Teori Sistem Kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan tuntas Buku 75 (LTI, Kalman, pole placement, Luenberger)</li>
    <li>Rujukan ke Buku 78 untuk LQR dan kendali optimal lanjutan</li>
    <li>Rujukan ke Buku 80 untuk analisis dan kendali sistem nonlinier</li>
    <li>Rekomendasi latihan integratif lanjutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Series Map</em> = batas ruang lingkup antar-buku rumpun <em>Teori Sistem Kendali</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pemahaman penuh uji <em>C<sub>o</sub>, O<sub>b</sub></em>, Ackermann, dan prinsip pemisahan. 2. Lanjutkan ke Buku 78 atau Buku 80 sesuai kebutuhan proyek Anda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan menuntaskan buku ini, pembaca memiliki fondasi aljabar dan fisik yang kokoh untuk merancang regulator dan pengamat standar sekaligus siap melangkah ke kendali optimal dan nonlinier. <strong>Latihan:</strong> Buku mana yang tepat dibuka bila proyek Anda memerlukan minimisasi konsumsi daya berbasis matriks bobot? <em>Jawaban:</em> Buku 78.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 75 tanpa mencampur isi teknis Buku 78 maupun Buku 80.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini melanjutkan sintesis dari Bab 19.D (<em>Kesiapan dasar menuju analisis sistem nonlinier</em>) sekaligus menutup cakupan Buku 75 dan mengarahkan pembaca ke Buku 78 (LQR) dan Buku 80 (Kendali Nonlinier). Rujukan: [S1] Bab 10; [S4] Bab 7; [S7] Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan masalah kendali nonlinier global atau optimasi energi multi-variabel hanya dengan rumus penempatan kutub dasar.</p>

</details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li><strong>[S1]</strong> Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall.</li>
  <li><strong>[S2]</strong> Dorf, R. C., &amp; Bishop, R. H. (2022). <em>Modern Control Systems</em> (14th ed.). Pearson.</li>
  <li><strong>[S3]</strong> Nise, N. S. (2019). <em>Control Systems Engineering</em> (8th ed.). Wiley.</li>
  <li><strong>[S4]</strong> Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). <em>Feedback Control of Dynamic Systems</em> (8th ed.). Pearson.</li>
  <li><strong>[S5]</strong> Chen, C.-T. (2013). <em>Linear System Theory and Design</em> (4th ed.). Oxford University Press.</li>
  <li><strong>[S6]</strong> Kailath, T. (1980). <em>Linear Systems</em>. Prentice Hall.</li>
  <li><strong>[S7]</strong> Åström, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press.</li>
  <li><strong>[S8]</strong> Kalman, R. E. (1960). On the General Theory of Control Systems. <em>Proceedings of the 1st IFAC World Congress</em>, 1, 481–492.</li>
  <li><strong>[S9]</strong> Luenberger, D. G. (1964). Observing the State of a Linear System. <em>IEEE Transactions on Military Electronics</em>, 8(2), 74–80.</li>
  <li><strong>[S10]</strong> Ackermann, J. (1972). Der Entwurf linearer Regelungssysteme im Zustandsraum. <em>Regelungstechnik und Prozess-Datenverarbeitung</em>, 20(7), 297–300.</li>
</ul>
