<h1>Kestabilan: Routh–Hurwitz dan Root Locus</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Teori Sistem Kendali | Blueprint Buku 72 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Analisis kestabilan sistem linier: konsep stabilitas BIBO dan internal; kriteria kestabilan Routh–Hurwitz dan kasus khusus (baris nol, kolom nol); stabilitas relatif dan daerah s-plane; metode root locus (aturan konstruksi: asimtot, sudut keberangkatan/kedatangan, breakaway/break-in, persilangan sumbu imajiner); efek penambahan pole dan zero pada root locus; perancangan penguatan menggunakan root locus. TIDAK membahas analisis frekuensi/margin (milik Buku 73), tidak membahas desain kompensator penuh (milik Buku 76), dan tidak membahas kestabilan nonlinier (milik Buku 80).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Ogata (2010)</strong> — Katsuhiko Ogata, <em>Modern Control Engineering</em>, Edisi ke-5, Prentice Hall / Pearson, 2010.</li>
<li><strong>Nise (2019)</strong> — Norman S. Nise, <em>Control Systems Engineering</em>, Edisi ke-8, Wiley, 2019.</li>
<li><strong>Franklin et al. (2019)</strong> — Gene F. Franklin, J. David Powell, dan Abbas Emami-Naeini, <em>Feedback Control of Dynamic Systems</em>, Edisi ke-8, Pearson, 2019.</li>
<li><strong>Dorf & Bishop (2022)</strong> — Richard C. Dorf dan Robert H. Bishop, <em>Modern Control Systems</em>, Edisi ke-14, Pearson, 2022.</li>
</ul>

<h2>Daftar Bab Buku 72</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Kestabilan Sistem Linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan kestabilan BIBO, asimtotik, dan internal serta kaitannya dengan letak pole di bidang-s.</p>
  <details>
  <summary><h3>A. Stabilitas BIBO (Bounded-Input Bounded-Output)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan syarat fisis agar setiap masukan terbatas selalu menghasilkan keluaran yang tetap terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat fisis agar setiap masukan terbatas selalu menghasilkan keluaran yang tetap terbatas.</p>
  <h4>Poin bahasan</h4><p>Sebuah sistem LTI disebut stabil <strong>BIBO</strong> apabila untuk setiap sinyal masukan berbatas (<code>|r(t)| ≤ M_r</code>), keluarannya selalu tetap berbatas (<code>|y(t)| ≤ M_y</code>). Syarat mutlak dan cukupnya adalah respons impuls <code>h(t)</code> terintegrasi mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat matematis BIBO: <code>∫₀^∞ |h(t)| dt</code> berhingga (ekuivalen seluruh pole <code>T(s)</code> berada di paruh kiri bidang-s <code>σ kurang dari 0</code>) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>h(t) = e^(−2t)</code> → integral = <code>0,5</code> (stabil BIBO). 2. <code>h(t) = e^(+2t)</code> → integral <code>∞</code> (tidak stabil).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui status BIBO wajib dilakukan sebelum menerapkan teorema nilai akhir maupun uji langkah. Latihan: periksa apakah sistem <code>h(t) = 1</code> (integrator murni) stabil BIBO.</p>
  <h4>Batas Cakupan</h4><p>Membahas kestabilan sistem linier; kestabilan nonlinier dibahas pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Menyambung prasyarat domain waktu Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem integrator murni <code>1/s</code> stabil BIBO hanya karena keluarannya tidak meledak seketika.</p>
  </details>
  <details>
  <summary><h3>B. Stabilitas Asimtotik, Marginal, dan Tidak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengklasifikasikan tiga rezim perilaku alami sistem berdasarkan posisi pole lup tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan tiga rezim perilaku alami sistem berdasarkan posisi pole lup tertutup.</p>
  <h4>Poin bahasan</h4><p><strong>Stabil asimtotik</strong>: seluruh pole di LHP (<code>σ kurang dari 0</code>), transien meluruh ke nol. <strong>Stabil marginal</strong>: pole sederhana di sumbu imajiner (<code>σ = 0</code>, tidak berulang) dan lainnya di LHP, berosilasi tetap. <strong>Tak stabil</strong>: minimal satu pole di RHP (<code>σ lebih dari 0</code>) atau pole berulang di sumbu imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Pole kembar <code>s = ±jω</code> (atau <code>s² = 0</code>) menghasilkan suku <code>t·sin(ωt)</code> yang tumbuh menuju tak hingga (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s = −1 ± j3</code> → stabil asimtotik. 2. <code>s = ±j3</code> (tunggal) → stabil marginal. 3. <code>s = ±j3</code> (ganda) → tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem mekanis tanpa gesekan berosilasi konstan (marginal) tidak boleh dianggap stabil BIBO karena masukan resonansi membuatnya meledak. Latihan: klasifikasikan sistem dengan pole <code>s = 0, −2, −5</code>.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi dasar pole bidang-s.</p>
  <h4>Keterkaitan</h4><p>Mendasari kriteria Routh–Hurwitz Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sistem dengan pole kembar di titik asal (<code>1/s²</code>) sebagai stabil marginal.</p>
  </details>
  <details>
  <summary><h3>C. Kestabilan Internal dan Bahaya Pembatalan Pole–Zero RHP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan kestabilan fungsi alih luar dari keamanan seluruh sinyal di dalam blok kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kestabilan fungsi alih luar dari keamanan seluruh sinyal di dalam blok kendali.</p>
  <h4>Poin bahasan</h4><p>Sebuah sistem lup tertutup mungkin tampak stabil pada <code>T(s) = Y(s)/R(s)</code> karena pole tak stabil dibatalkan zero kontroler, namun mode internal antara kontroler dan plant tetap tumbuh meledak tanpa batas (<strong>internal instability</strong>).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kestabilan internal: keempat fungsi alih tertutup (<code>S, T, G_c S, G_p S</code>) semuanya wajib bebas pole RHP (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plant <code>G_p = 1/(s−1)</code>, kontroler <code>G_c = (s−1)/s</code>. 2. <code>T(s)</code> tampak stabil <code>1/(s+1)</code>, namun <code>G_p S</code> tetap punya pole di <code>+1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam praktik nyata, ketidaktepatan kecil pembatalan langsung membuat sinyal aktuator jenuh dan mesin tak terkendali. Latihan: mengapa dilarang membatalkan pole RHP milik plant memakai zero kontroler?</p>
  <h4>Batas Cakupan</h4><p>Pencegahan cacat desain fatal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kestabilan <code>T(s)</code> tanpa memeriksa adanya pembatalan pole RHP di <code>G_c G_p</code>.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Perlu Kestabilan (Tanda Koefisien Polinomial)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyaring secara cepat sistem yang pasti tak stabil hanya dengan melihat koefisien persamaan karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring secara cepat sistem yang pasti tak stabil hanya dengan melihat koefisien persamaan karakteristik.</p>
  <h4>Poin bahasan</h4><p>Untuk polinomial <code>a_n s^n + ... + a_1 s + a_0 = 0</code>, syarat <strong>perlu</strong> (belum cukup!) agar seluruh akar berada di LHP adalah: <strong>semua koefisien ada (tidak nol) dan bertanda sama (semua positif)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk orde dua (<code>s² + a_1 s + a_0</code>), syarat ini kebetulan juga bersifat <strong>cukup</strong> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 2s² + 5 = 0</code> → koefisien <code>s</code> hilang (<code>a_1 = 0</code>) → <strong>pasti tak stabil</strong>. 2. <code>s³ + s² + s + 10 = 0</code> → semua positif, perlu uji Routh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengecekan visual 2 detik ini langsung membuang kandidat desain yang jelas cacat sebelum menyusun tabel Routh penuh. Latihan: tentukan status <code>s⁴ + 3s³ − s² + 2s + 1 = 0</code> tanpa membuat tabel Routh.</p>
  <h4>Batas Cakupan</h4><p>Saringan cepat orde 3 ke atas.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke syarat cukup Bab 2–3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh koefisien positif otomatis menjamin kestabilan pada sistem orde 3 ke atas.</p>
  </details>
  <details>
  <summary><h3>E. Kestabilan Absolut versus Kestabilan Relatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan pertanyaan &#x27;apakah stabil?&#x27; dari &#x27;seberapa jauh dari ambang ketidakstabilan?&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertanyaan &#x27;apakah stabil?&#x27; dari &#x27;seberapa jauh dari ambang ketidakstabilan?&#x27;.</p>
  <h4>Poin bahasan</h4><p><strong>Kestabilan absolut</strong> hanya menjawab biner (ya/tidak). <strong>Kestabilan relatif</strong> menilai seberapa cepat transien meluruh (margin jarak <code>σ</code> dari sumbu imajiner) dan seberapa kuat redaman <code>ζ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pole di <code>s = −0,1 ± j5</code> stabil absolut, namun sangat buruk stabilitas relatifnya karena <code>t_s(2%) ≈ 40 s</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sistem A: pole <code>−0,2 ± j2</code> (<code>t_s ≈ 20 s</code>). 2. Sistem B: pole <code>−2 ± j2</code> (<code>t_s ≈ 2 s</code>, jauh lebih kokoh).</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan kendali industri selalu menuntut margin kestabilan relatif agar tetap aman meski parameter plant berubah. Latihan: bandingkan stabilitas relatif pole <code>−1 ± j1</code> dengan <code>−1 ± j10</code>.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 71 ke margin Routh/Root Locus.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 6 (Routh tergeser).</p>
  <h4>Kesalahan umum</h4><p>Puas hanya karena semua pole berada di sebelah kiri sumbu imajiner sejauh <code>−0,01</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Karakteristik dan Teorema Dasar Routh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun persamaan karakteristik lup tertutup <code>1 + G(s)H(s) = 0</code> dan landasan teori tabel Routh–Hurwitz.</p>
  <details>
  <summary><h3>A. Menurunkan Persamaan Karakteristik dari Diagram Blok</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membentuk polinomial penyebut lup tertutup <code>D(s) = 0</code> secara benar dari jalur lup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk polinomial penyebut lup tertutup <code>D(s) = 0</code> secara benar dari jalur lup terbuka.</p>
  <h4>Poin bahasan</h4><p>Pada sistem umpan balik negatif <code>T(s) = G(s) / (1 + G(s)H(s))</code>, kestabilan ditentukan oleh akar-akar <strong>persamaan karakteristik <code>1 + G(s)H(s) = 0</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila <code>G(s)H(s) = N(s)/D_0(s)</code>, maka polinomial karakteristik adalah <strong><code>D_0(s) + N(s) = 0</code></strong> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = K / [s(s+2)(s+4)]</code>, <code>H(s) = 1</code>. 2. <code>D_0 + N = s³ + 6s² + 8s + K = 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan bahwa pembilang <code>N(s)</code> (zero lup terbuka) ikut mengubah posisi akar persamaan karakteristik lup tertutup! Latihan: susun polinomial karakteristik untuk <code>G(s) = K(s+3) / [s(s+1)(s+5)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk umpan balik negatif standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama tabel Routh Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji akar penyebut lup terbuka <code>D_0(s)</code> dan melupakan penjumlahan <code>+ N(s)</code>.</p>
  </details>
  <details>
  <summary><h3>B. Landasan Matematis Kriteria Routh–Hurwitz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa tabel aljabar koefisien dapat menghitung jumlah pole RHP tanpa mencari akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa tabel aljabar koefisien dapat menghitung jumlah pole RHP tanpa mencari akar.</p>
  <h4>Poin bahasan</h4><p>Ditemukan oleh Routh dan Hurwitz akhir abad ke-19, metode ini memanfaatkan sifat aljabar koefisien polinomial untuk memastikan <strong>tepat berapa banyak</strong> akar yang berada di paruh kanan bidang-s (<code>σ lebih dari 0</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah akar di RHP <strong>sama persis</strong> dengan jumlah <strong>perubahan tanda</strong> pada kolom pertama tabel Routh (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kolom pertama <code>+1, +3, −2, +5</code>: terjadi 2 perubahan tanda (<code>+→−</code>, <code>−→+</code>). 2. Kesimpulan: <strong>tepat 2 pole di RHP</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kriteria ini sangat kuat untuk menganalisis kestabilan parametrik (mencari rentang <code>K</code> atau parameter fisik lain secara simbolik). Latihan: jika kolom pertama <code>[+2, +4, +1, −3, −1]</code>, berapa pole di RHP?</p>
  <h4>Batas Cakupan</h4><p>Alat uji aljabar untuk polinomial derajat berhingga.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada kasus normal Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung perubahan tanda dari baris bawah ke atas atau pada kolom selain kolom pertama.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Sistem Orde Dua dan Orde Tiga Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan rumus cepat syarat stabil langsung untuk polinomial derajat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus cepat syarat stabil langsung untuk polinomial derajat rendah.</p>
  <h4>Poin bahasan</h4><p>Orde 2 (<code>s² + a_1 s + a_0</code>): stabil iff <strong><code>a_1 lebih dari 0</code> dan <code>a_0 lebih dari 0</code></strong>. Orde 3 (<code>s³ + a_2 s² + a_1 s + a_0</code>): stabil iff semua koefisien positif <strong>dan <code>a_2·a_1 lebih dari a_0</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat <code>a_2·a_1 lebih dari a_0</code> berasal langsung dari elemen <code>b_1 = (a_2 a_1 − a_0)/a_2 lebih dari 0</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 6s² + 8s + K = 0</code>. 2. Syarat stabil: <code>K lebih dari 0</code> dan <code>6 × 8 lebih dari K → 0 kurang dari K kurang dari 48</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus cepat orde 3 ini menjadi jalan pintas sangat praktis untuk memeriksa batas penguatan <code>K</code> sistem servo standar. Latihan: cari rentang <code>K</code> stabil untuk <code>s³ + 5s² + 6s + K = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Jalan pintas khusus orde 2 dan orde 3.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke orde 4+ pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat orde 3 cukup semua koefisien positif tanpa memeriksa <code>a_2·a_1 lebih dari a_0</code>.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Jumlah Pole RHP, LHP, dan sumbu-jω</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melengkapi perhitungan total akar <code>n</code> dari polinomial derajat <code>n</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi perhitungan total akar <code>n</code> dari polinomial derajat <code>n</code>.</p>
  <h4>Poin bahasan</h4><p>Dengan mengetahui derajat <code>n</code> dan jumlah pole RHP (dari perubahan tanda), maka jumlah pole LHP adalah <code>n − N_RHP − N_jω</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kasus normal tanpa baris nol, tidak ada pole di sumbu imajiner (<code>N_jω = 0</code>) (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Orde <code>n = 4</code>, kolom pertama <code>+1, +2, −1, +3, +4</code> → <code>N_RHP = 2</code>. 2. Karena tidak ada baris nol, <code>N_LHP = 2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Informasi lokasi eksak membantu perancang mengetahui apakah sistem tidak stabil oleh satu pole riil atau pasangan osilasi kompleks. Latihan: jika <code>n = 5</code> dan ada 1 perubahan tanda tanpa baris nol, berapa pole di LHP?</p>
  <h4>Batas Cakupan</h4><p>Interpretasi menyeluruh hasil tabel Routh.</p>
  <h4>Keterkaitan</h4><p>Dilengkapi analisis baris nol Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem dengan satu perubahan tanda hanya memiliki satu pole riil negatif.</p>
  </details>
  <details>
  <summary><h3>E. Penskalaan Baris Tabel Routh untuk Kemudahan Hitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyederhanakan pecahan rumit dengan mengalikan atau membagi satu baris penuh oleh konstanta positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan pecahan rumit dengan mengalikan atau membagi satu baris penuh oleh konstanta positif.</p>
  <h4>Poin bahasan</h4><p>Sifat determinan Routh menjamin bahwa <strong>membagi atau mengalikan seluruh elemen dalam satu baris dengan bilangan positif</strong> tidak pernah mengubah tanda elemen di baris-baris berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan ketat: <strong>hanya konstanta positif</strong> (<code>c lebih dari 0</code>); mengalikan baris dengan negatif membalik tanda dan merusak kesimpulan (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baris <code>[2, 6, 4]</code> → bagi <code>2</code> menjadi <code>[1, 3, 2]</code>. 2. Hitung baris di bawahnya dengan angka bulat sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyederhanaan baris ini sangat menekan risiko salah hitung aritmetika saat mengerjakan soal orde 4 dan orde 5 secara manual. Latihan: mengapa baris <code>[−4, 8]</code> tidak boleh dibagi <code>−4</code>?</p>
  <h4>Batas Cakupan</h4><p>Teknik praktis perhitungan manual rapi.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membagi baris Routh dengan bilangan negatif sehingga memicu kesalahan hitungan perubahan tanda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi Tabel Routh–Hurwitz Kasus Normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan tabel Routh langkah demi langkah untuk polinomial orde tinggi kasus standar.</p>
  <details>
  <summary><h3>A. Pengisian Dua Baris Pertama (Koefisien Genap &amp; Ganjil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun koefisien <code>s^n</code> dan <code>s^(n−1)</code> secara selang-seling hingga konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun koefisien <code>s^n</code> dan <code>s^(n−1)</code> secara selang-seling hingga konstanta.</p>
  <h4>Poin bahasan</h4><p>Baris <strong><code>s^n</code></strong> memuat koefisien <code>a_n, a_(n−2), a_(n−4), ...</code>. Baris <strong><code>s^(n−1)</code></strong> memuat koefisien <code>a_(n−1), a_(n−3), a_(n−5), ...</code>. Tempat kosong di kanan dianggap nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Susunan rapi menjaga kesejajaran kolom sebelum menghitung elemen determinan <code>b_i</code> dan <code>c_i</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s⁴ + 2s³ + 3s² + 4s + 5</code>. 2. Baris <code>s⁴</code>: <code>1, 3, 5</code>. 3. Baris <code>s³</code>: <code>2, 4, 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebiasaan menulis angka <code>0</code> eksplisit di ujung kanan membantu mencegah salah perkalian silang pada baris di bawahnya. Latihan: susun dua baris pertama dari <code>2s⁵ + 4s⁴ + 3s³ + 6s² + s + 5</code>.</p>
  <h4>Batas Cakupan</h4><p>Langkah awal seluruh tabel Routh.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada perhitungan baris berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan koefisien secara berurutan horizontal tanpa melompati selang-seling.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Determinan Silang Baris <code>s^(n−2)</code> dan Seterusnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung elemen baru dengan tepat tanpa terbalik urutan tanda negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung elemen baru dengan tepat tanpa terbalik urutan tanda negatif.</p>
  <h4>Poin bahasan</h4><p>Setiap elemen baru dihitung dari kolom pertama dua baris di atasnya sebagai pivot dan kolom di sebelah kanan elemen tersebut: <strong><code>b_1 = (a_(n−1)·a_(n−2) − a_n·a_(n−3)) / a_(n−1)</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai elemen selalu sama dengan <strong>minus determinan <code>2×2</code></strong> dibagi elemen pivot di kiri atas (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari <code>s⁴: [1, 3, 5]</code> dan <code>s³: [2, 4, 0]</code>: <code>b_1 = (2×3 − 1×4)/2 = 1</code>. 2. <code>b_2 = (2×5 − 1×0)/2 = 5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris akhir <code>s⁰</code> selalu bernilai tepat sama dengan koefisien konstanta <code>a_0</code> sebagai alat cek silang hitungan tangan. Latihan: lanjutkan tabel <code>s⁴ + 2s³ + 3s² + 4s + 5</code> hingga baris <code>s⁰</code> dan tentukan kestabilannya.</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama elemen pivot kolom pertama tidak nol.</p>
  <h4>Keterkaitan</h4><p>Kasus khusus pivot nol dibahas di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan pengurangan <code>(a_n·a_(n−3) − a_(n−1)·a_(n−2))</code> tanpa tanda minus.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Rentang Penguatan <code>K</code> Stabil pada Orde Empat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas bawah dan atas <code>K</code> menggunakan pertidaksamaan majemuk kolom pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas bawah dan atas <code>K</code> menggunakan pertidaksamaan majemuk kolom pertama.</p>
  <h4>Poin bahasan</h4><p>Bila parameter <code>K</code> muncul di tabel, syarat kestabilan diperoleh dari <strong>irisan seluruh pertidaksamaan</strong> agar setiap elemen kolom pertama bernilai <strong>positif (<code>&gt; 0</code>)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan: <code>K_min = max(batas bawah)</code> dan <code>K_max = min(batas atas)</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bila kolom pertama <code>[1, 5, 4, (20−K)/4, K]</code>. 2. Syarat: <code>20−K lebih dari 0</code> (<code>K kurang dari 20</code>) dan <code>K lebih dari 0</code>. 3. Rentang: <code>0 kurang dari K kurang dari 20</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode simbolik ini menghemat ratusan percobaan tebak nilai <code>K</code> di simulator. Latihan: tentukan rentang <code>K</code> stabil jika kolom pertama berisi <code>[1, 3, 2, (12−2K)/2, K]</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi alih linier terhadap <code>K</code>.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perancangan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya satu pertidaksamaan dari baris <code>s¹</code> dan lupa memeriksa syarat <code>K lebih dari 0</code> di baris <code>s⁰</code>.</p>
  </details>
  <details>
  <summary><h3>D. Cek Silang Dua Arah dan Deteksi Akar Kembar Real</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tidak ada kesalahan aritmetika dengan menguji kasus numerik pada titik batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kesalahan aritmetika dengan menguji kasus numerik pada titik batas.</p>
  <h4>Poin bahasan</h4><p>Pada nilai batas <code>K = K_max</code>, baris <code>s¹</code> menjadi nol (untuk orde 3/4 dengan crossing imajiner). Substitusi <code>K_max</code> ke polinomial bantu baris <code>s²</code> harus menghasilkan akar imajiner murni <code>s = ±jω</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial bantu selalu bersifat <strong>genap</strong> (<code>s⁴, s², s⁰</code>) dan simetris terhadap titik asal (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji <code>s³ + 6s² + 8s + 48 = 0</code>. 2. Baris <code>s¹ = 0</code>. 3. Aux <code>6s² + 48 = 0 → s = ±j√8</code> (<code>±j2,83 rad/s</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Frekuensi <code>ω = 2,83 rad/s</code> inilah tepat frekuensi osilasi kritis tempat kurva <em>Root Locus</em> memotong sumbu imajiner. Latihan: cari frekuensi osilasi kritis untuk <code>s³ + 5s² + 6s + 30 = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Penghubung langsung Routh ke Root Locus.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai <code>K_max</code> membuat semua akar berada tepat di titik asal <code>s = 0</code>.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Hasil Routh Menggunakan <code>numpy.roots()</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi perhitungan manual rentang kestabilan memakai akar polinomial numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi perhitungan manual rentang kestabilan memakai akar polinomial numerik.</p>
  <h4>Poin bahasan</h4><p>Setelah menemukan <code>K_max</code>, uji titik <code>0,9 K_max</code> (semua <code>Re(s) kurang dari 0</code>), <code>K_max</code> (ada <code>Re(s) = 0</code>), dan <code>1,1 K_max</code> (ada <code>Re(s) lebih dari 0</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian tiga titik sekitar batas memastikan tidak ada salah aljabar tanda (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>np.roots([1, 6, 8, 43.2])</code> → semua bagian riil negatif. 2. Uji <code>52.8</code> → muncul bagian riil positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi aljabar Routh dan verifikasi numerik cepat menjadi standar kerja insinyur kendali modern. Latihan: sebutkan nilai <code>Re(s)</code> yang diharapkan tepat ketika <code>K = K_max</code>.</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi ganda.</p>
  <h4>Keterkaitan</h4><p>Menutup kasus normal Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah memverifikasi titik batas <code>K_max</code> hasil hitung tangan dengan akar polinomial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kasus Khusus 1: Nol pada Kolom Pertama (Pivot Nol)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani kondisi macet pembagian nol pada tabel Routh menggunakan metode substitusi <code>ε</code> dan polinomial kebalikan.</p>
  <details>
  <summary><h3>A. Penyebab Munculnya Nol Tunggal di Kolom Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan baris yang hanya elemen pertamanya nol dari baris yang seluruh elemennya nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan baris yang hanya elemen pertamanya nol dari baris yang seluruh elemennya nol.</p>
  <h4>Poin bahasan</h4><p>Bila elemen pertama suatu baris bernilai <strong><code>0</code></strong> namun masih ada elemen bukan nol di kanannya (misal <code>[0, 5]</code>), pembagian pada baris di bawahnya menjadi tak terdefinisi (<code>÷ 0</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Nol tunggal menandakan adanya akar yang tidak langsung simetris, bukan otomatis seluruh baris nol (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s⁴ + 2s³ + 3s² + 6s + 5</code>. 2. Baris <code>s²</code>: <code>(2×3 − 1×6)/2 = 0</code>, elemen kanan <code>= 5</code> → pivot nol <code>[0, 5]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui perbedaan ini mencegah salah mengambil polinomial bantu padahal seharusnya memakai substitusi <code>ε</code>. Latihan: periksa apakah <code>[0, 0, 0]</code> termasuk kasus pivot nol tunggal atau baris nol penuh.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk baris <code>[0, x, ...]</code> dengan minimal satu <code>x ≠ 0</code>.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode epsilon subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan tabel Routh dan menyatakan sistem tak stabil begitu melihat satu angka nol.</p>
  </details>
  <details>
  <summary><h3>B. Metode Substitusi Epsilon (<code>ε → 0⁺</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengganti elemen nol dengan bilangan positif sangat kecil <code>ε</code> lalu mengambil limit akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti elemen nol dengan bilangan positif sangat kecil <code>ε</code> lalu mengambil limit akhir.</p>
  <h4>Poin bahasan</h4><p>Ganti <code>0</code> di kolom pertama dengan <strong><code>ε</code></strong> (dianggap positif sangat kecil), lanjutkan pengisian baris di bawahnya secara aljabar, lalu periksa tanda setiap elemen kolom pertama saat <strong><code>ε → 0⁺</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah perubahan tanda saat <code>ε → 0⁺</code> (atau <code>ε → 0⁻</code>) tetap menghasilkan jumlah pole RHP <strong>eksak sama</strong> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baris <code>s²</code>: <code>[ε, 5]</code>. 2. Baris <code>s¹</code>: <code>(6ε − 10)/ε ≈ −10/ε</code> (negatif!). 3. Baris <code>s⁰</code>: <code>5</code> (positif). 4. Perubahan <code>+→−→+</code> = <strong>2 pole RHP</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski nilai <code>ε</code> bisa dipilih positif maupun negatif, konsistensi mengambil <code>ε → 0⁺</code> meminimalkan kekeliruan tanda. Latihan: hitung perubahan tanda bila dipakai <code>ε → 0⁻</code> pada contoh yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan tanda suku dominan <code>1/ε</code> saat mengambil limit.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan metode balik subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan <code>6ε − 10</code> sebagai positif saat <code>ε → 0⁺</code>.</p>
  </details>
  <details>
  <summary><h3>C. Metode Polinomial Kebalikan (<em>Reverse Coefficients</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari aljabar pecahan <code>ε</code> dengan membalik urutan koefisien polinomial asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari aljabar pecahan <code>ε</code> dengan membalik urutan koefisien polinomial asli.</p>
  <h4>Poin bahasan</h4><p>Mengganti variabel <code>s = 1/p</code> menghasilkan polinomial berkoefisien terbalik yang memiliki <strong>jumlah akar RHP identik</strong> namun umumnya langsung menghilangkan pivot nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi <code>p = 1/s</code> mempertahankan tanda bagian riil: <code>Re(1/s) = Re(s) / |s|²</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s⁴ + 2s³ + 3s² + 6s + 5</code> dibalik → <code>5p⁴ + 6p³ + 3p² + 2p + 1</code>. 2. Uji Routh normal tanpa pivot nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode balik ini jauh lebih bersih ketika mengerjakan soal orde 5 atau orde 6 secara manual di kertas. Latihan: balik koefisien polinomial <code>s⁵ + 2s⁴ + 3s³ + 6s² + 5s + 3</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila <code>a_0 ≠ 0</code> (tidak ada akar tepat di <code>s = 0</code>).</p>
  <h4>Keterkaitan</h4><p>Alternatif cepat metode <code>ε</code>.</p>
  <h4>Kesalahan umum</h4><p>Memakai metode balik pada polinomial yang memiliki suku konstanta <code>a_0 = 0</code>.</p>
  </details>
  <details>
  <summary><h3>D. Cek Sensitivitas Kasus Pivot Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamati bahwa kemunculan nol tunggal di kolom pertama selalu mengindikasikan sistem tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa kemunculan nol tunggal di kolom pertama selalu mengindikasikan sistem tidak stabil.</p>
  <h4>Poin bahasan</h4><p>Untuk polinomial yang muncul tanpa baris nol penuh, bila suatu baris hanya bernilai <code>[0, x]</code> dengan <code>x lebih dari 0</code>, hasil limit <code>ε → 0⁺</code> hampir selalu menunjukkan <strong>minimal satu perubahan tanda</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Oleh sebab itu, untuk sekadar cek stabilitas absolut ya/tidak, <code>[0, x]</code> sudah cukup menandai <strong>tidak stabil</strong> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bila pertanyaan hanya &#x27;stabil atau tidak?&#x27;, keberadaan <code>[0, 5]</code> sudah menjawab &#x27;tidak stabil&#x27;. 2. Bila ditanya jumlah pole RHP, wajib tuntaskan tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan praktis ini mempercepat penyaringan awal meski perhitungan jumlah pole tetap membutuhkan penyelesaian penuh. Latihan: berapa minimal jumlah pole RHP bila kolom pertama berurutan <code>+ , + , ε , −10/ε , +</code>?</p>
  <h4>Batas Cakupan</h4><p>Efisiensi diagnostik kestabilan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem dengan baris <code>[0, 5]</code> dapat bersifat stabil marginal.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terpadu Orde Lima dengan Pivot Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan metode <code>ε</code> pada polinomial derajat 5 dan memvalidasinya terhadap akar numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode <code>ε</code> pada polinomial derajat 5 dan memvalidasinya terhadap akar numerik.</p>
  <h4>Poin bahasan</h4><p>Polinomial <code>s⁵ + 2s⁴ + 2s³ + 4s² + 11s + 10</code> menghasilkan baris <code>s³: [0, 6]</code> yang wajib diselesaikan dengan <code>ε</code> atau pembalikan koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi memakai pembalikan koefisien menghasilkan <code>10p⁵ + 11p⁴ + 4p³ + 2p² + 2p + 1</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun tabel dengan <code>ε</code>. 2. Ditemukan perubahan tanda <code>2</code> → <code>2</code> pole RHP, <code>3</code> pole LHP.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengerjakan kedua metode (epsilon dan balik) sebagai cek silang menjamin hasil 100% bebas salah hitung. Latihan: cek apakah ada akar di sumbu imajiner pada polinomial tersebut.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis kasus khusus pertama.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju baris nol penuh Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda suku dominan <code>1/ε²</code> pada baris di bawah pivot <code>ε</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kasus Khusus 2: Seluruh Baris Nol (Zero Row)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas baris nol penuh yang menandakan adanya akar simetris terhadap titik asal, termasuk pole sumbu imajiner <code>±jω</code>.</p>
  <details>
  <summary><h3>A. Arti Fisis dan Geometris Baris Nol Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa baris nol penuh muncul tepat ketika terdapat pasangan akar berlawanan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa baris nol penuh muncul tepat ketika terdapat pasangan akar berlawanan tanda.</p>
  <h4>Poin bahasan</h4><p>Seluruh elemen satu baris bernilai <strong><code>0</code></strong> apabila polinomial memiliki <strong>akar simetris terhadap titik asal</strong>, seperti sepasang akar riil <code>±σ</code>, sepasang imajiner murni <code>±jω</code>, atau kuartet kompleks <code>±σ ± jω</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor simetris selalu berbentuk polinomial genap <code>A(s)</code> yang membagi habis polinomial asli (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Akar <code>±j2</code> → faktor <code>(s² + 4)</code>. 2. Akar <code>±1 ± j1</code> → faktor <code>(s⁴ + 4)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ini justru sangat berharga dalam desain karena kemunculannya di batas <code>K = K_max</code> memberi <strong>frekuensi osilasi kritis <code>ω</code></strong> secara eksak! Latihan: sebutkan tiga kemungkinan konfigurasi akar yang memicu baris nol.</p>
  <h4>Batas Cakupan</h4><p>Khas pada polinomial simetris atau batas stabilitas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke polinomial bantu subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baris nol penuh selalu pasti berarti ada pole di sumbu imajiner.</p>
  </details>
  <details>
  <summary><h3>B. Membentuk Polinomial Bantu (<em>Auxiliary Polynomial</em>) <code>A(s)</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan baris di atas baris nol untuk menggantikan baris nol secara sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan baris di atas baris nol untuk menggantikan baris nol secara sah.</p>
  <h4>Poin bahasan</h4><p>Ambil koefisien dari <strong>baris tepat di atas baris nol</strong> untuk membentuk <strong>polinomial bantu genap <code>A(s)</code></strong>. Turunkan <code>A(s)</code> terhadap <code>s</code> (<code>dA(s)/ds</code>), lalu masukkan koefisien turunannya menggantikan baris nol tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan <code>dA(s)/ds</code> mempertahankan seluruh informasi akar di luar faktor simetris (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baris <code>s²</code> berisi <code>[2, 8]</code> → <code>A(s) = 2s² + 8</code>. 2. <code>dA/ds = 4s</code>. 3. Ganti baris nol <code>s¹</code> dengan <code>[4]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Semua akar dari <code>A(s) = 0</code> juga merupakan akar asli persamaan karakteristik sistem! Latihan: bentuk <code>A(s)</code> dan turunannya jika baris <code>s⁴</code> berisi <code>[1, 6, 8]</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya dilakukan untuk baris nol penuh, bukan pivot nol tunggal.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perhitungan frekuensi kritis Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa melompati pangkat ganjil saat menuliskan polinomial genap <code>A(s)</code>.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Pole RHP, LHP, dan sumbu-jω</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelesaikan tabel di bawah <code>dA/ds</code> dan memisahkan akar simetris milik <code>A(s)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan tabel di bawah <code>dA/ds</code> dan memisahkan akar simetris milik <code>A(s)</code>.</p>
  <h4>Poin bahasan</h4><p>Tuntaskan tabel Routh dari <code>dA/ds</code> sampai <code>s⁰</code>. Perubahan tanda <strong>di bawah baris <code>A(s)</code></strong> menunjukkan jumlah akar RHP di dalam <code>A(s)</code>. Karena akar <code>A(s)</code> simetris, jumlah akar LHP-nya sama dengan RHP, dan sisanya berada di <strong>sumbu imajiner <code>jω</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <code>A(s)</code> berderajat <code>2m</code>: jika ada <code>k</code> akar RHP di <code>A(s)</code>, maka <code>k</code> di LHP dan <code>2m − 2k</code> di sumbu <code>jω</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>A(s) = s⁴ + 4</code> (<code>2m = 4</code>), ditemukan <code>2</code> perubahan tanda di bawah <code>A(s)</code>. 2. Maka <code>2</code> RHP, <code>2</code> LHP, <code>0</code> di sumbu <code>jω</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi presisi ini tidak bisa ditebak dari pengamatan sekilas tanda koefisien saja. Latihan: jika <code>A(s)</code> berderajat <code>4</code> dan menghasilkan <code>0</code> perubahan tanda di bawah <code>A(s)</code>, berapa akar yang terletak tepat di sumbu imajiner?</p>
  <h4>Batas Cakupan</h4><p>Penghitungan eksak lokasi akar simetris.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung akar sumbu imajiner sebagai sistem stabil asimtotik.</p>
  </details>
  <details>
  <summary><h3>D. Mencari Nilai <code>K</code> Kritis dan Frekuensi Osilasi <code>ω_c</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas penguatan maksimum <code>K_cr</code> tempat kurva Root Locus menyeberangi sumbu imajiner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas penguatan maksimum <code>K_cr</code> tempat kurva Root Locus menyeberangi sumbu imajiner.</p>
  <h4>Poin bahasan</h4><p>Cari nilai <strong><code>K_cr</code></strong> yang membuat baris <code>s¹</code> tepat menjadi nol. Substitusikan <code>K_cr</code> ke polinomial bantu baris <code>s²</code>, lalu selesaikan <code>A(s) = 0</code> untuk memperoleh <strong><code>s = ±jω_c</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai <code>K_cr</code> dan periode <code>P_cr = 2π/ω_c</code> adalah dasar metode <em>tuning PID</em> Ziegler–Nichols <em>closed-loop</em> (Buku 74) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 6s² + 11s + 6 + K = 0</code>. 2. Baris <code>s¹</code>: <code>(66 − 6 − K)/6 = 0 → K_cr = 60</code>. 3. Aux <code>6s² + 66 = 0 → ω_c = √11 ≈ 3,32 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode analitik ini memberi dua angka kunci Ziegler–Nichols tanpa perlu menggoyangkan mesin fisik sampai hampir rusak. Latihan: hitung <code>K_cr</code> dan <code>ω_c</code> untuk <code>s³ + 3s² + 2s + K = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Jembatan praktis menuju Buku 74 dan Buku 73.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perpotongan sumbu-jω Root Locus Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan nilai <code>K_cr</code> ke dalam konstanta baris <code>s²</code> saat menyelesaikan <code>A(s) = 0</code>.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Gabungan: Dua Baris Nol Berturut-turut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kasus langka akar kembar di sumbu imajiner yang menghasilkan sistem tak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kasus langka akar kembar di sumbu imajiner yang menghasilkan sistem tak stabil.</p>
  <h4>Poin bahasan</h4><p>Bila terjadi dua pasang akar imajiner berimpit <code>(s² + ω²)²</code>, baik tabel awal maupun turunan pertama sama-sama dapat menghasilkan baris nol. Setiap kali baris nol muncul, ulangi proses polinomial bantu.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar kembar di sumbu imajiner menghasilkan respons <code>t·sin(ωt)</code> yang <strong>tidak stabil</strong> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>(s² + 1)² = s⁴ + 2s² + 1</code>. 2. Akar <code>±j1</code> ganda → tidak stabil meski tidak ada perubahan tanda!</p>
  <h4>Contoh &amp; latihan</h4><p>Inilah satu-satunya pengecualian halus yang wajib diwaspadai: ketiadaan perubahan tanda <strong>tidak</strong> menjamin aman bila ada akar kembar di sumbu imajiner. Latihan: faktorisasi <code>s⁴ + 8s² + 16</code> dan tentukan status stabilitasnya.</p>
  <h4>Batas Cakupan</h4><p>Batas ketelitian kasus paling ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh teori Routh–Hurwitz Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem <code>(s² + 1)²</code> stabil marginal hanya karena tidak ada pole di <code>σ lebih dari 0</code>.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Terpadu Sistem Orde Lima dengan Baris Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan seluruh langkah penyelesaian kasus baris nol mulai dari pemfaktoran <code>A(s)</code> hingga klasifikasi lokasi seluruh lima pole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan seluruh langkah penyelesaian kasus baris nol mulai dari pemfaktoran <code>A(s)</code> hingga klasifikasi lokasi seluruh lima pole.</p>
  <h4>Poin bahasan</h4><p>Ketika polinomial orde lima memunculkan <strong>baris nol</strong> pada <code>s³</code>, persamaan bantu <code>A(s)</code> berorde empat menghasilkan dua pasang akar simetris yang menentukan apakah sistem stabil marginal atau tidak stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah total perubahan tanda kolom pertama pasca-turunan <code>dA/ds</code> tetap eksak menghitung banyaknya pole RHP (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji polinomial <code>s⁵ + s⁴ + 4s³ + 4s² + 3s + 3 = 0</code>: baris <code>s⁴</code> berisi <code>[1, 4, 3]</code> dan baris <code>s³</code> bernilai <code>[0, 0]</code> (baris nol). 2. Bentuk <code>A(s) = s⁴ + 4s² + 3</code>, turunan <code>dA/ds = 4s³ + 8s</code> mengganti baris <code>s³</code> menjadi <code>[4, 8]</code>; kolom pertama <code>[1, 1, 4, 2, 2, 3]</code> tanpa ganti tanda (0 pole RHP). 3. Faktorkan <code>A(s) = (s² + 1)(s² + 3)</code> → empat pole di sumbu-jω (<code>±j1</code>, <code>±j√3</code>) dan satu pole sisa di LHP (<code>s = −1</code>), sehingga sistem stabil marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyelesaian orde tinggi ini menguji ketelitian penuh agar pole simetris di RHP tidak tertutupi oleh pasangan osilasi di sumbu-jω. Latihan: periksa apakah muncul perubahan tanda tambahan setelah baris <code>s³</code> diganti.</p>
  <h4>Batas Cakupan</h4><p>Konsolidasi kasus khusus baris nol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum pergeseran sumbu Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua akar persamaan bantu <code>A(s)</code> pasti murni imajiner di sumbu-jω.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Stabilitas Relatif via Pergeseran Sumbu Routh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser sumbu imajiner ke kiri (<code>s = p − σ₀</code>) untuk menguji apakah seluruh pole meluruh lebih cepat dari <code>e^(−σ₀ t)</code>.</p>
  <details>
  <summary><h3>A. Konsep Pergeseran Sumbu <code>s = p − σ₀</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah uji kestabilan absolut menjadi uji jaminan batas waktu <em>settling</em> <code>t_s(2%) ≤ 4/σ₀</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah uji kestabilan absolut menjadi uji jaminan batas waktu <em>settling</em> <code>t_s(2%) ≤ 4/σ₀</code>.</p>
  <h4>Poin bahasan</h4><p>Kriteria Routh standar hanya mengecek apakah semua pole berada di sebelah kiri <code>s = 0</code>. Dengan substitusi <strong><code>s = p − σ₀</code></strong>, sumbu imajiner berpindah ke garis <strong><code>Re(s) = −σ₀</code></strong> sehingga Routh menguji apakah semua pole lebih kiri dari <code>−σ₀</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh akar polinomial dalam <code>p</code> berada di LHP <code>p</code>, maka seluruh akar asli memenuhi <code>Re(s) kurang dari −σ₀</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>t_s(2%) ≤ 2 s</code> → <code>σ₀ = 4/2 = 2</code>. 2. Substitusi <code>s = p − 2</code> ke polinomial karakteristik.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik sederhana ini memungkinkan jaminan kecepatan <em>settling time</em> pada sistem orde 4–5 tanpa mencari satu pun akar numerik. Latihan: substitusi mana yang dipakai untuk menjamin <code>t_s(5%) ≤ 1 s</code>?</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji margin horizontal <code>σ₀</code>; batas sudut <code>ζ</code> memerlukan Root Locus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas Bab 1 ke metrik Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda substitusi memakai <code>s = p + σ₀</code> sehingga menggeser sumbu ke kanan (RHP).</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Aljabar <code>s = p − σ₀</code> untuk Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung koefisien polinomial baru dalam <code>p</code> secara rapi dan bebas salah tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien polinomial baru dalam <code>p</code> secara rapi dan bebas salah tanda.</p>
  <h4>Poin bahasan</h4><p>Untuk <code>s³ + a₂s² + a₁s + a₀</code>, substitusi <code>s = p − σ₀</code> diekspansi memakai segitiga Pascal <code>(p − σ₀)³ = p³ − 3σ₀p² + 3σ₀²p − σ₀³</code>, lalu kumpulkan per pangkat <code>p</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap koefisien baru dalam <code>p</code> wajib positif sebagai syarat perlu pertama sebelum uji Routh (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 6s² + 11s + 6</code> dengan <code>s = p − 1</code>. 2. Hasil: <code>p³ + 3p² + 2p + 0</code> → ada akar tepat di <code>s = −1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai konstanta baru tepat <code>0</code> menandakan salah satu pole asli memang terletak tepat pada garis batas <code>s = −1</code>. Latihan: substitusi <code>s = p − 2</code> ke <code>s² + 6s + 10 = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Aljabar eksak untuk polinomial orde rendah.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh batas Bab 6/D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku silang saat mengekspansi <code>(p − σ₀)³</code>.</p>
  </details>
  <details>
  <summary><h3>C. Cek Cepat dengan Pergeseran Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan lokasi bagian riil pole paling lambat (<em>dominant real part</em>) memakai metode bagi-dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi bagian riil pole paling lambat (<em>dominant real part</em>) memakai metode bagi-dua.</p>
  <h4>Poin bahasan</h4><p>Dengan mencoba beberapa nilai <code>σ₀</code> (misal <code>σ₀ = 1</code>, lalu <code>2</code>, lalu <code>1,5</code>), kita dapat mengurung lokasi bagian riil pole paling kanan hingga ketelitian yang diinginkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode <em>bisection</em> pada uji Routh tergeser mengonvergensi batas <code>σ_max</code> secara sistematis (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>σ₀ = 1</code> lulus semua di kiri. 2. <code>σ₀ = 3</code> gagal (ada di kanan). 3. Uji tengah <code>σ₀ = 2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan ini sering dipakai saat memeriksa apakah perubahan beban masih menjaga <code>t_s</code> di dalam batas kontrak. Latihan: bila <code>σ₀ = 2</code> lulus namun <code>σ₀ = 2,5</code> gagal, di rentang mana pole paling kanan berada?</p>
  <h4>Batas Cakupan</h4><p>Estimasi cepat settling time orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua pole jauh di kiri hanya karena <code>σ₀ = 0,5</code> lulus.</p>
  </details>
  <details>
  <summary><h3>D. Mencari Rentang Gain <code>K</code> agar <code>t_s(2%) ≤ t_s_max</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan substitusi <code>s = p − σ₀</code> dengan parameter simbolik <code>K</code> di dalam tabel Routh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan substitusi <code>s = p − σ₀</code> dengan parameter simbolik <code>K</code> di dalam tabel Routh.</p>
  <h4>Poin bahasan</h4><p>Setelah mengekspansi <code>D(p − σ₀, K) = 0</code>, terapkan syarat semua elemen kolom pertama <code>&gt; 0</code> untuk memperoleh rentang <code>K</code> yang <strong>tidak hanya stabil, tetapi juga pasti cepat</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang <code>K</code> untuk <code>σ₀ lebih dari 0</code> selalu lebih sempit (atau kosong) dibanding rentang <code>K</code> untuk kestabilan absolut <code>σ₀ = 0</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 6s² + 8s + K = 0</code>, target <code>σ₀ = 0,5</code> (<code>t_s(2%) ≤ 8 s</code>). 2. Substitusi <code>s = p − 0,5</code> menghasilkan <code>p³ + 4,5p² + 2,75p + (K − 2,625) = 0</code>. 3. Syarat Routh: <code>K &gt; 2,625</code> dan <code>4,5 × 2,75 &gt; K − 2,625</code> (<code>K &lt; 15</code>), sehingga rentang ketat menjadi <strong>2,625 &lt; K &lt; 15</strong> (dibanding rentang absolut <code>0 &lt; K &lt; 48</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rentang <code>K</code> menjadi kosong pada <code>σ₀</code> yang diminta, itu bukti aljabar bahwa kontroler proporsional murni tidak mampu memenuhinya. Latihan: mengapa menaikkan <code>σ₀</code> selalu mempersempit rentang <code>K</code> yang diizinkan?</p>
  <h4>Batas Cakupan</h4><p>Alat desain batas kecepatan parametrik.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perancangan Root Locus Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem memenuhi <code>t_s ≤ 2 s</code> hanya dari rentang stabilitas absolut <code>0 kurang dari K kurang dari K_max</code>.</p>
  </details>
  <details>
  <summary><h3>E. Batas Metode Pergeseran Sumbu terhadap Redaman <code>ζ</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa pergeseran vertikal saja belum membatasi lonjakan <em>overshoot</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pergeseran vertikal saja belum membatasi lonjakan <em>overshoot</em>.</p>
  <h4>Poin bahasan</h4><p>Pergeseran <code>s = p − σ₀</code> hanya menggeser batas garis vertikal di bidang-s. Pole di <code>s = −2 ± j20</code> tetap lulus <code>σ₀ = 1</code>, namun memiliki redaman sangat kecil (<code>ζ ≈ 0,1</code>) dan <em>overshoot</em> besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengendalian garis sudut <code>θ = arccos(ζ)</code> secara langsung jauh lebih mudah menggunakan metode <strong>Root Locus</strong> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek <code>σ₀ = 1</code> untuk <code>s = −2 ± j20</code> → lulus. 2. Hitung <code>ζ = 2 / √404 ≈ 0,099</code> (<code>%OS ≈ 73%</code>, buruk!).</p>
  <h4>Contoh &amp; latihan</h4><p>Inilah alasan kita melangkah dari Routh–Hurwitz ke <strong>Root Locus</strong> pada Bab 7 hingga Bab 14. Latihan: garis apa di bidang-s yang diwakili oleh batas <code>σ₀ = 3</code> dan batas <code>ζ = 0,7</code>?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan transisi konseptual Routh → Root Locus.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian Routh–Hurwitz Bab 2–6.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pole di sebelah kiri <code>σ₀ = 2</code> otomatis memiliki overshoot kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengantar Root Locus: Kondisi Magnitudo dan Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan kurva <em>Root Locus</em> sebagai jejak perpindahan pole lup tertutup saat gain <code>K</code> berubah dari <code>0</code> ke <code>∞</code>.</p>
  <details>
  <summary><h3>A. Gagasan Utama Kurva Root Locus (<code>0 ≤ K kurang dari ∞</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memvisualisasikan seluruh kemungkinan lokasi pole lup tertutup hanya dari pole dan zero lup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan seluruh kemungkinan lokasi pole lup tertutup hanya dari pole dan zero lup terbuka.</p>
  <h4>Poin bahasan</h4><p><strong>Root Locus</strong> adalah lintasan geometris semua akar persamaan <code>1 + K·G(s)H(s) = 0</code> di bidang-s ketika penguatan <strong><code>K</code></strong> divariasikan secara kontinu dari <strong><code>0</code> hingga <code>+∞</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik <code>s</code> berada di Root Locus jika dan hanya jika memenuhi persamaan vektor <code>K·G(s)H(s) = −1</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada <code>K = 0</code>, pole berada tepat di pole lup terbuka. 2. Saat <code>K</code> naik, pole bergerak menuju zero lup terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Dikembangkan oleh Walter R. Evans (1948), metode ini mempermudah insinyur melihat trade-off antara kecepatan, redaman, dan kestabilan sekaligus. Latihan: di mana posisi awal seluruh cabang Root Locus saat <code>K = 0</code>?</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem dengan penguatan <code>K ≥ 0</code> pada umpan balik negatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar aturan sketsa Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Mengira Root Locus memplot lokasi pole fungsi alih lup terbuka <code>G(s)H(s)</code>.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Sudut (<em>Angle Condition</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa apakah sebuah titik kompleks <code>s_1</code> tertentu benar-benar dilewati oleh kurva Root Locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah titik kompleks <code>s_1</code> tertentu benar-benar dilewati oleh kurva Root Locus.</p>
  <h4>Poin bahasan</h4><p>Karena <code>−1</code> memiliki sudut <strong><code>±180°</code> (atau kelipatan ganjil <code>180°</code>)</strong>, suatu titik <code>s_1</code> berada di Root Locus <strong>hanya jika</strong> jumlah sudut vektor dari zero dikurangi jumlah sudut dari pole bernilai kelipatan ganjil <code>180°</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>Σ∠ (s_1 + z_i) − Σ∠ (s_1 + p_j) = (2k + 1) · 180°</code>, <code>k = 0, ±1, ...</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Zero di <code>−3</code>, pole di <code>0, −1</code>, titik uji <code>s₁ = −2 + j1</code>. 2. Hitung sudut: <code>∠(s₁ + 3) = 45°</code>, <code>∠s₁ = 153,4°</code>, <code>∠(s₁ + 1) = 135°</code>. 3. Total sudut: <code>45° − (153,4° + 135°) = −243,4° ≠ ±180°</code>, sehingga <code>s₁</code> bukan titik Root Locus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kondisi sudut adalah <strong>satu-satunya syarat eksak</strong> penentu apakah sebuah titik desain layak dicapai hanya dengan mengatur gain <code>K</code>. Latihan: uji secara kualitatif apakah titik <code>s = −2</code> pada sumbu riil berada di Root Locus bila ada satu pole di <code>0</code> dan satu di <code>−4</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh <code>K lebih dari 0</code>.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung sudut keluar/masuk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan sudut pole terlebih dahulu dikurangi sudut zero tanpa membalik tanda.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Magnitudo (<em>Magnitude Condition</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung nilai penguatan <code>K</code> tepat yang menempatkan pole lup tertutup di titik Root Locus pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai penguatan <code>K</code> tepat yang menempatkan pole lup tertutup di titik Root Locus pilihan.</p>
  <h4>Poin bahasan</h4><p>Setelah titik <code>s_1</code> dipastikan lolos kondisi sudut, nilai <code>K</code> di titik tersebut dihitung langsung dari rasio perkalian panjang jarak seluruh vektor pole dibagi perkalian panjang jarak seluruh vektor zero.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>K = Π |s_1 + p_j| / Π |s_1 + z_i|</code>, dengan <code>K lebih dari 0</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s)H(s) = K / [s(s+4)]</code>, titik uji <code>s_1 = −2 + j2</code>. 2. <code>|s_1| = √8</code>, <code>|s_1+4| = √8</code>. 3. <code>K = √8 × √8 = 8</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan kondisi sudut dan magnitudo ini membuat penempatan pole langsung di bidang-s menjadi sangat presisi. Latihan: hitung <code>K</code> di <code>s_1 = −2</code> untuk <code>G(s)H(s) = K / [s(s+6)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya bermakna pada titik <code>s_1</code> yang sudah memenuhi kondisi sudut.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perancangan gain Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kondisi magnitudo di titik yang tidak berada pada kurva Root Locus.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah Cabang dan Simetri Sumbu Riil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan aturan awal paling dasar sebelum menggambar detail sketsa Root Locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan awal paling dasar sebelum menggambar detail sketsa Root Locus.</p>
  <h4>Poin bahasan</h4><p>Jumlah cabang Root Locus sama dengan jumlah pole lup terbuka <strong><code>n</code></strong> (dengan asumsi <code>n ≥ m</code>). Karena koefisien polinomial bersifat riil, kurva selalu <strong>simetris cermin terhadap sumbu riil</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap cabang berawal di sebuah pole lup terbuka (<code>K = 0</code>); <code>m</code> cabang berakhir di zero berhingga, sisanya (<code>n − m</code>) menuju tak hingga (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>n = 3</code> pole, <code>m = 1</code> zero. 2. Ada 3 cabang: 1 berakhir di zero, 2 cabang menuju <code>∞</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat simetri mempermudah perhitungan tangan karena kita cukup menganalisis kuadran atas (paruh imajiner positif) saja. Latihan: jika ada <code>4</code> pole dan <code>1</code> zero, berapa cabang yang menuju tak hingga?</p>
  <h4>Batas Cakupan</h4><p>Aturan konstruksi #1 dan #2.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aturan sumbu riil dan asimtot Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva Root Locus yang tidak simetris antara bagian atas dan bawah sumbu riil.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Utuh Root Locus Orde Dua Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan secara utuh dua pole riil yang bergerak saling mendekat, berpisah, lalu naik tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan secara utuh dua pole riil yang bergerak saling mendekat, berpisah, lalu naik tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Pada <code>G(s)H(s) = K / [s(s + 4)]</code>, kedua pole mulai di <code>0</code> dan <code>−4</code>, bertemu di titik tengah <code>s = −2</code> (<code>K = 4</code>), lalu berpisah naik-turun sepanjang garis vertikal <code>σ = −2</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak lurus sepanjang garis vertikal membuktikan <code>t_s(2%) = 4/2 = 2 s</code> konstan untuk semua <code>K lebih dari 4</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>K = 0</code>: pole di <code>0, −4</code>. 2. <code>K = 4</code>: pole kembar di <code>−2</code>. 3. <code>K = 8</code>: pole di <code>−2 ± j2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik ini langsung memvisualisasikan seluruh pembahasan trade-off gain dari Buku 71 Bab 11. Latihan: sketsakan lintasan pole untuk <code>G(s)H(s) = K / [(s+1)(s+5)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi geometris paling dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar Root Locus Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua pole dapat kembali ke sumbu riil padahal tidak ada zero berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aturan Konstruksi Root Locus: Sumbu Riil dan Asimtot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai dua aturan konstruksi tercepat yang langsung membentuk kerangka utama sketsa Root Locus.</p>
  <details>
  <summary><h3>A. Aturan Segmen pada Sumbu Riil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan bagian mana saja pada sumbu riil yang termasuk dalam kurva Root Locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bagian mana saja pada sumbu riil yang termasuk dalam kurva Root Locus.</p>
  <h4>Poin bahasan</h4><p>Suatu titik pada sumbu riil berada di Root Locus <strong>jika dan hanya jika</strong> jumlah total pole dan zero lup terbuka <strong>di sebelah kanannya</strong> bernilai <strong>ganjil</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya akar riil yang berpengaruh; pasangan pole/zero kompleks saling meniadakan sudutnya di sumbu riil (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole riil di <code>0, −2, −4</code>. 2. Segmen locus berada di <code>(−2, 0)</code> (1 akar di kanan) dan <code>(−∞, −4)</code> (3 akar di kanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan sederhana ini dalam hitungan 5 detik langsung menentukan arah gerak awal seluruh pole riil pada sistem. Latihan: tentukan segmen sumbu riil bila ada pole di <code>0, −3, −6</code> dan zero di <code>−1</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada umpan balik negatif (<code>K lebih dari 0</code>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan cabang Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah pole/zero di sebelah <em>kiri</em> alih-alih di sebelah kanan titik uji.</p>
  </details>
  <details>
  <summary><h3>B. Sudut Asimtot Menuju Tak Hingga (<code>θ_a</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung arah garis lurus yang diikuti oleh <code>n − m</code> cabang saat <code>K → ∞</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arah garis lurus yang diikuti oleh <code>n − m</code> cabang saat <code>K → ∞</code>.</p>
  <h4>Poin bahasan</h4><p>Cabang yang tidak memiliki zero berhingga akan menyebar lurus menuju tak hingga mengikuti garis asimtot berjarak sudut seragam sebesar <code>360° / (n − m)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus sudut asimtot: <code>θ_a = [(2k + 1) · 180°] / (n − m)</code>, untuk <code>k = 0, 1, ..., n−m−1</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>n − m = 2</code> → sudut <code>90°, 270°</code>. 2. <code>n − m = 3</code> → sudut <code>60°, 180°, 300°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <code>n − m = 3</code> selalu memiliki cabang asimtot <code>±60°</code> yang pasti menyeberang masuk ke RHP ketika <code>K</code> besar! Latihan: hitung seluruh sudut asimtot bila <code>n = 5</code> dan <code>m = 1</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya muncul jika <code>n lebih dari m</code>.</p>
  <h4>Keterkaitan</h4><p>Digabung dengan titik sentroid subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>2k × 180°</code> (genap) alih-alih <code>(2k+1) × 180°</code> (ganjil) untuk umpan balik negatif.</p>
  </details>
  <details>
  <summary><h3>C. Titik Potong Asimtot (Centroid <code>σ_a</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan titik pangkal pada sumbu riil tempat seluruh garis asimtot bertemu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik pangkal pada sumbu riil tempat seluruh garis asimtot bertemu.</p>
  <h4>Poin bahasan</h4><p>Seluruh garis asimtot berpotongan di satu titik sumbu riil tunggal bernama <strong>centroid (<code>σ_a</code>)</strong> yang merupakan pusat massa selisih pole dan zero lup terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>σ_a = (Σ Re(p_i) − Σ Re(z_j)) / (n − m)</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole di <code>0, −2, −4</code>, zero tidak ada (<code>n − m = 3</code>). 2. <code>σ_a = (0 − 2 − 4) / 3 = −2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin jauh <code>σ_a</code> berada di sebelah kiri, semakin besar ruang stabil yang dimiliki sistem sebelum cabang asimtot melintas ke RHP. Latihan: hitung <code>σ_a</code> jika pole di <code>0, −1, −5</code> dan zero di <code>−2</code>.</p>
  <h4>Batas Cakupan</h4><p>Bagian imajiner pasangan kompleks saling hapus dalam penjumlahan <code>Σ p_i</code>.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sudut asimtot subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda menjadi <code>Σ z_j − Σ p_i</code> sehingga pusat asimtot berpindah ke paruh kanan.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Efek <code>σ_a</code> terhadap Kestabilan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan nilai centroid sebagai kompas cepat menilai apakah menambah pole/zero membantu stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai centroid sebagai kompas cepat menilai apakah menambah pole/zero membantu stabilitas.</p>
  <h4>Poin bahasan</h4><p>Menambah <strong>LHP zero</strong> di kiri menggeser <code>σ_a</code> ke kiri (stabilitas membaik) dan menurunkan <code>n − m</code>. Sebaliknya, menambah <strong>LHP pole</strong> menaikkan <code>n − m</code> dan berisiko menarik asimtot ke kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan <code>n − m ≥ 3</code> selalu menghasilkan asimtot dengan sudut <code>|θ_a| kurang dari 90°</code> yang menuju RHP (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambah zero di <code>−3</code> pada sistem 3-pole → <code>n − m</code> turun dari <code>3</code> ke <code>2</code> (<code>θ_a = ±90°</code>, tak pernah masuk RHP!).</p>
  <h4>Contoh &amp; latihan</h4><p>Wawasan geometris ini adalah inti di balik seluruh metode perancangan kompensator <strong>Lead dan PD</strong> pada Buku 76. Latihan: mengapa sistem orde satu dan orde dua tanpa zero selalu memiliki sudut asimtot di LHP?</p>
  <h4>Batas Cakupan</h4><p>Panduan konseptual awal desain kompensator.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah satu LHP pole filter tidak memengaruhi arah asimtot.</p>
  </details>
  <details>
  <summary><h3>E. Sketsa Kerangka Awal Root Locus Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan aturan cabang, sumbu riil, asimtot, dan centroid menjadi sketsa kerangka utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan aturan cabang, sumbu riil, asimtot, dan centroid menjadi sketsa kerangka utuh.</p>
  <h4>Poin bahasan</h4><p>Dengan hanya empat aturan pertama, bentuk global sistem <code>G(s)H(s) = K / [s(s+2)(s+4)]</code> sudah langsung terbaca: satu cabang lari ke <code>−∞</code>, dua cabang bertemu di antara <code>0</code> dan <code>−2</code> lalu melengkung ke <code>±60°</code> menuju RHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka awal langsung memperlihatkan apakah sistem berpotensi tidak stabil pada penguatan tinggi (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar pole <code>0, −2, −4</code>. 2. Arsir <code>(−2,0)</code> dan <code>(−∞,−4)</code>. 3. Gambar asimtot <code>±60°, 180°</code> dari <code>σ_a = −2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah berikut (Bab 9–10) tinggal memperhalus posisi tepat titik pisah (<em>breakaway</em>) dan perpotongan sumbu imajiner. Latihan: sketsakan kerangka awal <code>K / [(s+1)(s+3)(s+5)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Sintesis aturan awal Bab 7–8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan eksak Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar cabang asimtot keluar dari salah satu pole bukan dari centroid <code>σ_a</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Titik Breakaway dan Break-In pada Sumbu Riil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung koordinat eksak tempat cabang Root Locus meninggalkan (<em>breakaway</em>) atau kembali memasuki (<em>break-in</em>) sumbu riil.</p>
  <details>
  <summary><h3>A. Konsep Titik Breakaway dan Break-In</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan dua pole yang bertemu lalu berpisah ke bidang kompleks dengan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua pole yang bertemu lalu berpisah ke bidang kompleks dengan sebaliknya.</p>
  <h4>Poin bahasan</h4><p><strong>Breakaway</strong> terjadi ketika dua cabang riil bergerak saling mendekat di segmen antar dua pole, bertabrakan di satu titik (akar kembar), lalu berpisah tegak lurus ke bidang kompleks. <strong>Break-in</strong> terjadi sebaliknya di segmen antar dua zero.</p>
  <h4>Definisi &amp; notasi</h4><p>Di titik breakaway/break-in, nilai penguatan <strong><code>K</code></strong> mencapai maksimum/minimum lokal sepanjang sumbu riil (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Antara dua pole <code>0</code> dan <code>−4</code>, terdapat <strong>breakaway</strong> di <code>s = −2</code>. 2. Antara dua zero, terjadi <strong>break-in</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui titik ini sangat krusial untuk mengetahui nilai gain minimum tempat respons sistem mulai berosilasi (<em>underdamped</em>). Latihan: apakah selalu terdapat titik breakaway di antara dua pole riil bertetangga?</p>
  <h4>Batas Cakupan</h4><p>Hanya berada pada segmen sumbu riil yang termasuk Root Locus.</p>
  <h4>Keterkaitan</h4><p>Diperhitungkan dengan turunan pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memilih akar <code>dK/ds = 0</code> yang tidak terletak pada segmen sah sumbu riil.</p>
  </details>
  <details>
  <summary><h3>B. Metode Turunan <code>dK/ds = 0</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan koordinat kandidat titik breakaway/break-in dengan memaksimalkan <code>K(s)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan koordinat kandidat titik breakaway/break-in dengan memaksimalkan <code>K(s)</code>.</p>
  <h4>Poin bahasan</h4><p>Dari <code>1 + K·G(s)H(s) = 0</code>, nyatakan <strong><code>K = −1 / [G(s)H(s)]</code></strong>, turunkan terhadap <code>s</code>, lalu selesaikan persamaan polinomial <strong><code>dK/ds = 0</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap akar riil dari <code>dK/ds = 0</code> yang terletak di <strong>segmen sumbu riil sah</strong> (dan menghasilkan <code>K lebih dari 0</code>) adalah titik valid (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>K = −(s³ + 6s² + 8s)</code>. 2. <code>dK/ds = −(3s² + 12s + 8) = 0</code>. 3. Akar: <code>s = −0,845</code> (sah di <code>(−2,0)</code>) dan <code>s = −3,155</code> (ditolak).</p>
  <h4>Contoh &amp; latihan</h4><p>Akar <code>−3,155</code> ditolak karena tidak berada di segmen locus <code>(−2,0)</code> maupun <code>(−∞,−4)</code>. Latihan: tentukan titik breakaway untuk <code>G(s)H(s) = K / [(s+1)(s+3)(s+6)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Metode analitik eksak; untuk derajat tinggi gunakan solver numerik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kerangka Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerima semua akar riil <code>dK/ds = 0</code> tanpa memverifikasi apakah berada di segmen locus.</p>
  </details>
  <details>
  <summary><h3>C. Metode Persamaan Jumlah Timbal Balik <code>Σ 1/(s+p_i) = Σ 1/(s+z_j)</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Alternatif cepat tanpa mengekspansi perkalian polinomial panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Alternatif cepat tanpa mengekspansi perkalian polinomial panjang.</p>
  <h4>Poin bahasan</h4><p>Turunan logaritmik dari <code>K(s)</code> menghasilkan persamaan praktis <strong><code>Σ 1/(σ + p_i) = Σ 1/(σ + z_j)</code></strong> yang mudah dipecahkan memakai iterasi coba-uji numerik cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem tanpa zero, cukup cari titik <code>σ</code> di mana <code>Σ 1/(σ + p_i) = 0</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole <code>0, −2, −4</code>: <code>1/σ + 1/(σ+2) + 1/(σ+4) = 0</code>. 2. Uji <code>σ = −0,845</code> → jumlah ≈ <code>0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk pecahan ini sangat nyaman dipakai saat mencari titik breakaway dengan kalkulator atau skrip Python. Latihan: tuliskan persamaan timbal balik untuk pole <code>0, −3</code> dan zero <code>−6</code>.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalen matematis dengan <code>dK/ds = 0</code>.</p>
  <h4>Keterkaitan</h4><p>Praktik hitung alternatif cepat.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjaga tanda negatif ketika pole atau zero berada di paruh kanan bidang-s.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Keberangkatan dari Titik Breakaway</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui arah simetris cabang saat meninggalkan sumbu riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui arah simetris cabang saat meninggalkan sumbu riil.</p>
  <h4>Poin bahasan</h4><p>Untuk <code>q</code> cabang yang bertemu serempak di satu titik breakaway, cabang-cabang tersebut berpisah dengan jarak sudut seragam sebesar <strong><code>180° / q</code></strong> (untuk <code>q = 2</code> selalu tegak lurus <code>±90°</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pole berpisah pada sudut <code>±90°</code>; tiga pole bertemu berpisah pada sudut <code>±60°</code> dan <code>180°</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dua cabang bertemu di <code>s = −0,845</code> → langsung naik dan turun tegak lurus <code>±90°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Fakta geometris ini memastikan sketsa awal di sekitar sumbu riil selalu halus dan akurat. Latihan: pada sudut berapa 4 cabang yang bertemu serempak di satu titik akan berpisah?</p>
  <h4>Batas Cakupan</h4><p>Melengkapi akurasi bentuk kurva.</p>
  <h4>Keterkaitan</h4><p>Diperhalus oleh sudut keluar pole kompleks Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggambar dua cabang berpisah di sudut miring <code>45°</code> pada titik pertemuan dua pole.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Kasus Lingkaran Breakaway–Break-In</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamati sistem ber-zero riil di mana dua cabang keluar sumbu riil lalu kembali masuk membentuk lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati sistem ber-zero riil di mana dua cabang keluar sumbu riil lalu kembali masuk membentuk lingkaran.</p>
  <h4>Poin bahasan</h4><p>Pada <code>G(s)H(s) = K(s + 3) / [s(s + 1)]</code>, kedua pole bertemu di breakaway, melengkung membentuk <strong>lingkaran sempurna</strong> berpusat di zero <code>s = −3</code>, lalu kembali masuk (<em>break-in</em>) di sumbu riil kiri sebelum satu lari ke <code>−3</code> dan satu ke <code>−∞</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi memakai kondisi sudut memastikan kedua titik potong <code>s_ba</code> dan <code>s_bi</code> sama-sama valid dan memberi <code>K lebih dari 0</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>dK/ds = 0</code> untuk <code>K = −(s²+s)/(s+3)</code>. 2. Diperoleh <code>s ≈ −0,55</code> (<em>breakaway</em>) dan <code>s ≈ −5,45</code> (<em>break-in</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk lingkaran menunjukkan bagaimana penambahan zero di kiri mampu menarik seluruh cabang kembali ke daerah redaman tinggi. Latihan: hitung radius lingkaran dari titik <code>−0,55</code> dan <code>−5,45</code>.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi klasik interaksi pole–zero.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 menuju sudut keluar/masuk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira cabang yang sudah keluar ke bidang kompleks tidak pernah bisa kembali ke sumbu riil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sudut Keberangkatan dan Sudut Kedatangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus sudut keluar dari pole kompleks dan sudut masuk ke zero kompleks untuk menyempurnakan sketsa lokal root locus.</p>
  <details>
  <summary><h3>A. Konsep Sudut Lokal di Sekitar Pole Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana kondisi sudut menentukan arah awal gerak cabang yang meninggalkan pole kompleks konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kondisi sudut menentukan arah awal gerak cabang yang meninggalkan pole kompleks konjugat.</p>
  <h4>Poin bahasan</h4><p>Sebuah titik uji <code>s</code> yang amat dekat dengan pole kompleks <code>p_k</code> merasakan sudut dari seluruh pole dan zero lain seolah diukur langsung dari <code>p_k</code>. Selisih dari <code>±180°</code> memaksa sudut <strong>keberangkatan (<code>θ_d</code>)</strong> tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus sudut keberangkatan: <code>θ_d = 180° − Σθ_p + Σθ_z</code> (modulo <code>360°</code>), dihitung dari seluruh pole lain dan zero ke <code>p_k</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Contoh pole di <code>0</code> dan pasangan kompleks <code>−1 ± j1</code>; tinjau <code>p₁ = −1 + j1</code>. 2. Sudut dari pole <code>0</code> ke <code>p₁</code> adalah <code>135°</code> dan dari konjugat <code>−1 − j1</code> ke <code>p₁</code> adalah <code>90°</code>. 3. Selesaikan: <code>θ_d = 180° − (135° + 90°) = −45°</code> (setara <code>315°</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketelitian arah awal ini menentukan apakah cabang langsung melengkung ke kiri menuju daerah aman atau menyimpang ke kanan menuju batas tak stabil. Latihan: gambar arah vektor dari pole riil <code>s = −2</code> ke pole kompleks <code>−1 + j2</code>.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi arah awal cabang kompleks.</p>
  <h4>Keterkaitan</h4><p>Memperluas kondisi sudut Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sudut vektor dari <code>p_k</code> menuju pole lain alih-alih dari pole lain menuju <code>p_k</code>.</p>
  </details>
  <details>
  <summary><h3>B. Rumus dan Prosedur Sudut Kedatangan ke Zero Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan sudut arah akhir saat cabang root locus mendarat di zero kompleks konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut arah akhir saat cabang root locus mendarat di zero kompleks konjugat.</p>
  <h4>Poin bahasan</h4><p>Dengan prinsip simetri yang sama pada titik uji di sekitar zero kompleks <code>z_k</code>, <strong>sudut kedatangan (<code>θ_a</code>)</strong> dirumuskan sebagai kebalikan tanda dari sudut keberangkatan sehingga kurva mendekati <code>z_k</code> dengan kemiringan presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus sudut kedatangan: <code>θ_a = 180° + Σθ_p − Σθ_z</code> (modulo <code>360°</code>) (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk pasangan zero konjugat di <code>−1 ± j1</code> dan dua pole di <code>0, −2</code>: sudut menuju <code>z₁ = −1 + j1</code> adalah <code>θ_p1 = 135°</code> (dari <code>0</code>), <code>θ_p2 = 45°</code> (dari <code>−2</code>), dan <code>θ_z2 = 90°</code> (dari konjugat <code>−1 − j1</code>). 2. <code>θ_a = 180° + (135° + 45°) − 90° = 270°</code> (masuk lurus dari bawah).</p>
  <h4>Contoh &amp; latihan</h4><p>Sudut kedatangan penting saat memakai kompensator zero kompleks atau <em>notch filter</em> untuk meredam mode resonansi mekanis. Latihan: hitung sudut kedatangan pada zero konjugat <code>−1 − j1</code> memakai simetri sumbu riil.</p>
  <h4>Batas Cakupan</h4><p>Menyempurnakan bentuk cabang dekat zero kompleks.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan subbab sudut keberangkatan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus sudut keberangkatan tanpa membalik tanda <code>Σθ_p</code> dan <code>Σθ_z</code> saat menghitung <code>θ_a</code>.</p>
  </details>
  <details>
  <summary><h3>C. Pemanfaatan Simetri Konjugat Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mempercepat perhitungan manual karena separuh bawah bidang-s merupakan cermin sempurna dari separuh atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat perhitungan manual karena separuh bawah bidang-s merupakan cermin sempurna dari separuh atas.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem dengan koefisien riil, apabila pole atas <code>−α + jβ</code> memiliki sudut keluar <code>+θ_d</code>, maka pasangan konjugatnya <code>−α − jβ</code> selalu memiliki sudut keluar <strong><code>−θ_d</code></strong> secara eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat simetri cermin terhadap sumbu riil memastikan <code>θ_d(conj(p)) = −θ_d(p)</code> dan <code>θ_a(conj(z)) = −θ_a(z)</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>θ_d = +135°</code> untuk <code>p₁ = −1 + j2</code>. 2. Tanpa hitung ulang, tetapkan <code>θ_d = −135°</code> untuk <code>p₂ = −1 − j2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghematan separuh langkah hitung ini sekaligus berfungsi sebagai kontrol mutu visual ketika memverifikasi sketsa komputer. Latihan: cek simetri kurva saat <code>θ_d = 180°</code> (lurus mendatar ke kiri).</p>
  <h4>Batas Cakupan</h4><p>Aturan percepatan sketsa lokal.</p>
  <h4>Keterkaitan</h4><p>Berlaku untuk seluruh polinomial berkoefisien riil.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda sudut saat berpindah ke pole konjugat di kuadran ketiga.</p>
  </details>
  <details>
  <summary><h3>D. Efek Sudut pada Lintasan Menuju Sumbu Imajiner</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai sejak dini apakah cabang kompleks langsung memotong batas tak stabil atau berbelok menjauh ke kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai sejak dini apakah cabang kompleks langsung memotong batas tak stabil atau berbelok menjauh ke kiri.</p>
  <h4>Poin bahasan</h4><p>Sudut keberangkatan di kuadran pertama atau keempat (<code>−90° kurang dari θ_d kurang dari +90°</code>) memberi peringatan dini bahwa kenaikan penguatan <code>K</code> yang kecil saja dapat langsung mendorong sistem melintasi sumbu-jω.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sudut lokal membantu menaksir risiko kestabilan sebelum menyelesaikan tabel Routh penuh (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole kompleks di <code>−0,5 + j3</code> dengan <code>θ_d = +20°</code> → langsung mengarah ke sumbu imajiner. 2. Penambahan zero penarik menggeser <code>θ_d</code> ke <code>+140°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Wawasan arah lokal ini sering dipakai insinyur kendali untuk memilih lokasi pemasangan sensor atau zero kompensator. Latihan: berapa rentang <code>θ_d</code> yang menjamin cabang awalnya bergerak makin stabil?</p>
  <h4>Batas Cakupan</h4><p>Penghubung intuisi lokal ke kestabilan global.</p>
  <h4>Keterkaitan</h4><p>Dikonfirmasi persilangannya pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut keluar ke kiri otomatis menjamin cabang tidak akan pernah memotong sumbu imajiner.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Numerik Sudut Keluar dan Masuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji hasil hitung sudut analitis memakai evaluasi numerik titik uji kecil berjari-jari <code>ε</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji hasil hitung sudut analitis memakai evaluasi numerik titik uji kecil berjari-jari <code>ε</code>.</p>
  <h4>Poin bahasan</h4><p>Dengan mengevaluasi argumen <code>G(s)H(s)</code> pada titik <code>s = p_k + ε·e^(jθ_d)</code> memakai Python atau MATLAB, galat sudut dari nilai target <code>±180°</code> dapat langsung diukur secara kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai selisih <code>|∠G(s)H(s) − 180°| kurang dari 1°</code> mengonfirmasi ketepatan arah tangen lokal (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan <code>ε = 10⁻⁵</code>. 2. Evaluasi <code>np.angle(G(p_k + ε<em>exp(j</em>θ_d)), deg=True)</code>. 3. Pastikan hasil mendekati <code>±180°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah verifikasi numerik sederhana ini menghilangkan kesalahan hitung sudut kuadran pada sistem berorde tinggi. Latihan: uji rumus pada kasus pole riil–kompleks campuran.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi komputasi untuk sketsa manual.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke persilangan sumbu imajiner Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>arctan(Δω/Δσ)</code> tanpa koreksi kuadran (<code>atan2</code>) sehingga sudut meleset <code>180°</code>.</p>
  </details>
  <details>
  <summary><h3>F. Aturan Praktis Memperkirakan Sudut Keluar Tanpa Alat Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menaksir arah kasar keberangkatan pole kompleks secara cepat memakai geometri segitiga siku-siku sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir arah kasar keberangkatan pole kompleks secara cepat memakai geometri segitiga siku-siku sederhana.</p>
  <h4>Poin bahasan</h4><p>Dalam diskusi desain cepat, sudut dari pole riil ke pole kompleks dapat ditaksir dari rasio <code>tan(θ) = ω / (σ_p − σ_r)</code> untuk memperoleh perkiraan arah keluar dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran sudut kasar tetap harus mempertahankan akurasi kuadran <code>±10°</code> agar arah kecenderungan ke kiri atau kanan tidak tertukar (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole di <code>−1 + j2</code>, pole riil di <code>−3</code>. 2. Jarak mendatar <code>2</code>, tinggi <code>2</code> → sudut tepat <code>45°</code>. 3. Jumlahkan bersama sudut lain untuk taksiran cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kemampuan estimasi cepat ini sangat membantu saat mengevaluasi sketsa di papan tulis sebelum verifikasi numerik dengan komputer. Latihan: taksir sudut dari pole <code>−5</code> ke <code>−1 + j4</code>.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan estimasi cepat rekayasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan eksak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah menaksir sudut tumpul (di atas <code>90°</code>) sebagai sudut lancip saat pole pengukur berada di sebelah kanan <code>p_k</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Persilangan Sumbu Imajiner dan Batas Penguatan Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan tabel Routh–Hurwitz dengan root locus untuk menemukan nilai penguatan kritis <code>K_cr</code> dan frekuensi osilasi <code>ω_cr</code>.</p>
  <details>
  <summary><h3>A. Mencari Titik Potong Sumbu-jω dengan Routh–Hurwitz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan nilai penguatan <code>K_cr</code> saat dua cabang konjugat tepat menyeberangi batas kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai penguatan <code>K_cr</code> saat dua cabang konjugat tepat menyeberangi batas kestabilan.</p>
  <h4>Poin bahasan</h4><p>Persilangan sumbu imajiner pada root locus bertepatan persis dengan kemunculan <strong>baris nol</strong> pada tabel Routh–Hurwitz. Persamaan bantu baris di atasnya langsung memberi frekuensi osilasi <code>ω_cr</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur klasik: bentuk <code>1 + K·G(s)H(s) = 0</code>, susun tabel Routh, cari <code>K_cr lebih dari 0</code> yang membuat baris <code>s¹</code> nol, lalu selesaikan <code>A(s) = 0</code> di baris <code>s²</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s³ + 4s² + 5s + K = 0</code>. 2. Baris <code>s¹</code>: <code>(20 − K)/4 = 0</code> → <code>K_cr = 20</code>. 3. Baris <code>s²</code>: <code>4s² + 20 = 0</code> → <code>ω_cr = √5 ≈ 2,24 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai <code>K_cr</code> ini setara dengan batas atas osilasi terus-menerus yang kelak dipakai dalam penyetelan empiris Ziegler–Nichols. Latihan: cari <code>K_cr</code> dan <code>ω_cr</code> untuk <code>s³ + 5s² + 4s + K = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Integrasi langsung metode Routh dan root locus.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik baris nol Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat <code>K_cr lebih dari 0</code> ketika persamaan baris <code>s¹</code> menghasilkan beberapa akar riil.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi Langsung <code>s = jω</code> sebagai Alternatif Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelesaikan titik potong sumbu imajiner melalui pemisahan bagian riil dan imajiner persamaan karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan titik potong sumbu imajiner melalui pemisahan bagian riil dan imajiner persamaan karakteristik.</p>
  <h4>Poin bahasan</h4><p>Pada orde tiga hingga empat yang ringkas, substitusi <code>s = jω</code> ke dalam persamaan karakteristik menghasilkan dua persamaan aljabar sederhana: <strong><code>Re = 0</code></strong> dan <strong><code>Im = 0</code></strong>, yang langsung memberi <code>ω_cr</code> dan <code>K_cr</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode substitusi <code>s = jω</code> memberikan nilai eksak yang identik dengan persamaan bantu Routh (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>(jω)³ + 4(jω)² + 5(jω) + K = 0</code>. 2. Bagian imajiner: <code>−ω³ + 5ω = 0</code> → <code>ω = √5 ≈ 2,24 rad/s</code>. 3. Bagian riil: <code>−4ω² + K = 0</code> → <code>K_cr = 20</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik aljabar ini jauh lebih singkat saat dihitung di atas kertas untuk sistem orde rendah tanpa risiko salah tulis tabel determinan. Latihan: periksa apakah ada lebih dari satu nilai <code>ω_cr lebih dari 0</code> pada sistem orde lima.</p>
  <h4>Batas Cakupan</h4><p>Metode cek silang aljabar ringkas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi tabel Routh Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengambil solusi <code>ω = 0</code> sebagai frekuensi osilasi kritis padahal itu hanyalah persilangan di titik asal.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Rentang Kestabilan Bersyarat (<em>Conditional Stability</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis sistem di mana cabang root locus masuk ke RHP lalu kembali masuk ke LHP saat <code>K</code> dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sistem di mana cabang root locus masuk ke RHP lalu kembali masuk ke LHP saat <code>K</code> dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Tidak semua sistem stabil pada <code>K</code> kecil. Sistem <strong>stabil bersyarat</strong> bisa tidak stabil pada <code>K kurang dari K₁</code>, stabil pada <code>K₁ kurang dari K kurang dari K₂</code>, lalu kembali tidak stabil saat <code>K lebih dari K₂</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan karakteristik dengan beberapa akar positif <code>K_cr</code> menunjukkan jumlah kali cabang melintasi sumbu-jω (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Akar baris Routh memberi <code>K₁ = 2,5</code> dan <code>K₂ = 18,0</code>. 2. Cek uji tanda: hanya rentang <code>2,5 kurang dari K kurang dari 18,0</code> yang menempatkan seluruh pole di LHP.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem stabil bersyarat berbahaya dalam praktik karena penurunan penguatan akibat keausan aktuator justru dapat memicu ketidakstabilan. Latihan: identifikasi penyebab fisik munculnya stabilitas bersyarat.</p>
  <h4>Batas Cakupan</h4><p>Analisis rentang penguatan non-monoton.</p>
  <h4>Keterkaitan</h4><p>Dasar pengamatan margin penguatan pada Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan menurunkan penguatan <code>K</code> selalu membuat sistem kendali menjadi lebih aman.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Frekuensi dan Penguatan pada Kurva Komputer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi hasil <code>K_cr</code> dan <code>ω_cr</code> langsung dari pembacaan kursor <em>grid</em> pada grafik root locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil <code>K_cr</code> dan <code>ω_cr</code> langsung dari pembacaan kursor <em>grid</em> pada grafik root locus.</p>
  <h4>Poin bahasan</h4><p>Fungsi interaktif seperti <code>rlocus()</code> atau <code>control.root_locus()</code> memudahkan pembacaan titik persilangan sumbu vertikal <code>σ = 0</code> berikut nilai <code>K</code> dan frekuensi <code>ω</code> secara instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi selisih numerik antara titik baca grafik dan solusi eksak analitis semestinya di bawah <code>0,5%</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbesar area sekitar <code>σ = 0</code>. 2. Catat titik <code>(0, +j2,24)</code> dan nilai <code>K = 20,0</code>. 3. Cocokkan dengan hasil Routh.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan ganda (analitis + numerik) adalah kebiasaan kerja profesional untuk mencegah cacat penskalaan sumbu atau salah tanda. Latihan: plot sistem <code>K / [s(s+1)(s+2)(s+4)]</code> lalu catat titik potongnya.</p>
  <h4>Batas Cakupan</h4><p>Validasi grafis–analitis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan penguatan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem selalu stabil hanya karena jendela grafik memotong sumbu-jω di luar batas tampilan.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Root Locus yang Tidak Pernah Memotong Sumbu-jω</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali topologi pole–zero yang menjamin kestabilan mutlak untuk seluruh nilai penguatan <code>K lebih dari 0</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali topologi pole–zero yang menjamin kestabilan mutlak untuk seluruh nilai penguatan <code>K lebih dari 0</code>.</p>
  <h4>Poin bahasan</h4><p>Apabila sistem memiliki ekses pole <code>n − m ≤ 2</code> dengan seluruh pole dan zero di LHP (serta memenuhi syarat sudut asimtot <code>±90°</code>), kurva root locus umumnya bertahan di LHP untuk semua <code>K lebih dari 0</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekses pole <code>n − m = 2</code> memberi asimtot tegak lurus pada sentroid <code>σ_a kurang dari 0</code>, mencegah persilangan ke kanan (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s)H(s) = K / [(s+1)(s+5)]</code> → <code>σ_a = −3</code>, asimtot <code>±90°</code>. 2. Stabil untuk seluruh <code>0 kurang dari K kurang dari ∞</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam perangkat nyata, batas penguatan praktis akhirnya ditentukan oleh kejenuhan aktuator dan penguatan derau sensor, bukan oleh batas Routh teoretis. Latihan: buktikan mengapa sistem orde tiga ber-pole di LHP pasti akan memotong sumbu-jω pada <code>K</code> cukup besar.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi sistem stabil tanpa syarat.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis batas stabilitas menuju desain Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira kestabilan teoretis untuk <code>K → ∞</code> berarti sistem nyata tahan terhadap penguatan tak terbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Efek Penambahan Pole dan Zero pada Bentuk Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara kualitatif dan kuantitatif bagaimana penambahan satu pole atau zero menggeser kelengkungan dan sentroid root locus.</p>
  <details>
  <summary><h3>A. Dampak Penambahan Pole Terbuka di LHP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami kecenderungan destabilisasi ketika sebuah pole baru (seperti dinamika sensor atau aktuator) ditambahkan ke lup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kecenderungan destabilisasi ketika sebuah pole baru (seperti dinamika sensor atau aktuator) ditambahkan ke lup terbuka.</p>
  <h4>Poin bahasan</h4><p>Menambahkan <strong>pole terbuka</strong> baru menarik cabang root locus <strong>ke arah kanan</strong> (mendekati sumbu imajiner), mengurangi redaman relatif, dan menurunkan batas penguatan kritis <code>K_cr</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara matematis, satu pole baru menambah jumlah <code>n</code> sebesar 1 sehingga sudut asimtot menyempit ke kanan dan sentroid <code>σ_a</code> bergeser mendekati titik asal (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Awal: <code>K/[s(s+2)]</code> (selalu stabil, asimtot <code>±90°</code>). 2. Tambah pole <code>(s+4)</code> → asimtot berubah menjadi <code>±60°, 180°</code>, muncul <code>K_cr = 48</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelajaran praktisnya: memperhitungkan keterlambatan aktuator dan filter derau yang tampak sepele sangat penting agar sistem nyata tidak berubah menjadi tidak stabil. Latihan: bandingkan dampak pole jauh <code>s = −50</code> dengan pole dekat <code>s = −1</code>.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas struktur lup.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pemilihan struktur kompensator di Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dinamika lambat aktuator karena mengira plant utamanya sudah sangat stabil.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Penambahan Zero Terbuka di LHP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan bagaimana zero terbuka menarik kurva root locus ke kiri untuk memperbaiki kestabilan dan mempercepat respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana zero terbuka menarik kurva root locus ke kiri untuk memperbaiki kestabilan dan mempercepat respons.</p>
  <h4>Poin bahasan</h4><p>Sebaliknya dari pole, menambahkan <strong>zero terbuka</strong> di paruh kiri bidang-s menarik cabang root locus <strong>ke arah kiri</strong> (menjauh dari sumbu imajiner), memperbesar margin redaman, dan sering melenyapkan persilangan sumbu-jω.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu zero baru mengurangi ekses pole <code>n − m</code> sebesar 1 dan menyumbang fasa maju positif pada kondisi sudut (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sistem <code>K/[s(s+2)(s+4)]</code> memiliki <code>K_cr = 48</code>. 2. Tambah zero <code>(s+3)</code> → ekses pole jadi 2, sentroid pindah ke <code>−1,5</code>, stabil untuk semua <code>K lebih dari 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Prinsip tarik-menarik ini menjadi jiwa dari kontroler PD dan <em>lead compensator</em> yang akan dirancang secara formal pada buku lanjutan. Latihan: mengapa zero yang terlalu dekat ke titik asal bisa memperbesar <em>overshoot</em> meskipun pole makin ke kiri?</p>
  <h4>Batas Cakupan</h4><p>Intuisi desain fasa maju.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan konsep zero Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua zero di LHP pasti memperkecil <em>overshoot</em> tanpa memperhatikan interaksi magnitudo residu zero.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Zero Non-Minimum Phase di RHP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan tarikan destruktif dari zero paruh kanan bidang-s yang mengarahkan cabang menuju ketidakstabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tarikan destruktif dari zero paruh kanan bidang-s yang mengarahkan cabang menuju ketidakstabilan.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari zero LHP, sebuah <strong>zero di RHP</strong> (<code>s = +z</code>) memaksa setidaknya satu cabang berakhir di paruh kanan bidang-s sehingga membatasi penguatan maksimum <code>K_cr</code> secara ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem non-minimum phase menunjukkan respons awal terbalik (<em>undershoot</em>) dan batas penguatan stabilitas yang sempit (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = K(1 − s)/[s(s+2)]</code>. 2. Zero berada di <code>+1</code>, menarik cabang sumbu riil positif langsung menyeberang menuju RHP saat <code>K</code> naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Fenomena ini sering ditemui pada kendali tinggi air ketel uap (<em>boiler</em>) dan ketinggian terbang pesawat tertentu. Latihan: tandai segmen sumbu riil aktif untuk zero di <code>+1</code> dan pole di <code>0, −2</code>.</p>
  <h4>Batas Cakupan</h4><p>Batas fisik sistem non-minimum phase.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan kehati-hatian pada Buku 71 dan 76.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan aturan posisi zero RHP dengan manfaat stabilisasi milik zero LHP.</p>
  </details>
  <details>
  <summary><h3>D. Efek Pasangan Dipole Pole–Zero Dekat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis pasangan pole dan zero yang berjarak sangat berdekatan sehingga pengaruh globalnya hampir saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pasangan pole dan zero yang berjarak sangat berdekatan sehingga pengaruh globalnya hampir saling meniadakan.</p>
  <h4>Poin bahasan</h4><p>Apabila pole dan zero terletak amat berdekatan (<code>|p − z| ≪ |p|</code>), kontribusi sudut keduanya terhadap area operasi dominan hampir nol (<strong>quasi-cancellation</strong>), sehingga bentuk global root locus nyaris tidak berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa cabang pendek terjebak melaju dari <code>p</code> menuju <code>z</code>, sementara error tunak tetap dapat diubah oleh rasio <code>z/p</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambah <code>(s + 0,1) / (s + 0,01)</code> (<em>lag dipole</em>). 2. Kurva dominan di <code>−1 ± j2</code> bergeser kurang dari <code>2°</code>, tetapi <code>K_v</code> meningkat <code>10×</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Trik dipole inilah yang menjadi mekanisme dasar <em>lag compensator</em> dalam menurunkan <em>steady-state error</em> tanpa merusak perilaku transien. Latihan: mengapa dipole tidak boleh ditaruh tepat di RHP?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar penyesuaian error tunak.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 71 (konstanta error) dengan Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Menaruh dipole <em>lag</em> di sebelah kiri terlalu jauh sehingga mengganggu sudut cabang dominan.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Perbandingan Kurva Sebelum dan Sesudah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyajikan grafik tumpang-tindih (<em>overlay</em>) untuk membandingkan lintasan pole lama dan baru secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan grafik tumpang-tindih (<em>overlay</em>) untuk membandingkan lintasan pole lama dan baru secara objektif.</p>
  <h4>Poin bahasan</h4><p>Dengan menggambar dua root locus pada satu sumbu bidang-s (garis putus-putus untuk sistem awal, garis penuh untuk sistem termodifikasi), arah tarikan pole atau zero terlihat gamblang dalam satu pandang.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi perbandingan menyandingkan sentroid <code>σ_a</code>, rasio redaman maksimum, dan batas <code>K_cr</code> pada tabel ringkas (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot sistem asli <code>G₀(s)</code>. 2. Plot sistem termodifikasi <code>G₁(s)</code> dengan warna berbeda. 3. Bandingkan nilai <code>K</code> pada garis <code>ζ = 0,5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyajian perbandingan ini wajib ada pada laporan desain kendali industri agar reviewer segera melihat alasan penambahan komponen. Latihan: susun tabel tiga kolom perbandingan efek pole, zero LHP, dan zero RHP.</p>
  <h4>Batas Cakupan</h4><p>Praktik komunikasi desain rekayasa.</p>
  <h4>Keterkaitan</h4><p>Mendukung evaluasi spesifikasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggambar dua kurva terpisah dengan skala sumbu yang berbeda sehingga pergeseran sulit dinilai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Memetakan Spesifikasi Kinerja ke Daerah Bidang-s</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan metrik domain waktu seperti <code>%OS</code>, <code>t_s</code>, dan <code>t_p</code> menjadi batas geometris di bidang-s untuk desain root locus.</p>
  <details>
  <summary><h3>A. Garis Redaman Konstan untuk Batas Overshoot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah batas maksimum persen <em>overshoot</em> menjadi garis radial bersudut <code>θ = arccos(ζ)</code> dari titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah batas maksimum persen <em>overshoot</em> menjadi garis radial bersudut <code>θ = arccos(ζ)</code> dari titik asal.</p>
  <h4>Poin bahasan</h4><p>Seluruh titik pole dominan yang menghasilkan persen <em>overshoot</em> sama berada pada sepasang sinar radial simetris dari titik asal dengan sudut <strong><code>θ = arccos(ζ)</code></strong> diukur dari sumbu riil negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menjamin <code>%OS ≤ OS_max</code>, pole dominan wajib terletak di dalam irisan baji dengan sudut <code>≤ arccos(ζ_min)</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>%OS ≤ 16,3%</code> → <code>ζ ≥ 0,5</code>. 2. Sudut radial: <code>θ = arccos(0,5) = 60°</code>. 3. Pole harus berada di antara garis <code>+60°</code> dan <code>−60°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan geometris sederhana ini langsung menyaring seluruh nilai <code>K</code> yang melanggar batas ayunan berlebih pada aktuator mekanis. Latihan: hitung sudut radial maksimum untuk <code>%OS ≤ 5%</code>.</p>
  <h4>Batas Cakupan</h4><p>Geometri spesifikasi redaman.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rumus <code>%OS</code> dari Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sudut <code>θ</code> dari sumbu imajiner positif alih-alih dari sumbu riil negatif.</p>
  </details>
  <details>
  <summary><h3>B. Garis Vertikal untuk Batas Settling Time</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan kecepatan peluruhan respons (<code>t_s</code>) menjadi garis batas vertikal <code>σ = −σ_min</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kecepatan peluruhan respons (<code>t_s</code>) menjadi garis batas vertikal <code>σ = −σ_min</code>.</p>
  <h4>Poin bahasan</h4><p>Kriteria <em>settling time</em> 2% (<code>t_s ≈ 4 / σ</code>) menetapkan bahwa bagian riil pole dominan wajib berada <strong>di sebelah kiri</strong> garis vertikal <code>σ = −4 / t_s_max</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kriteria 5%, batas vertikal diletakkan di <code>σ = −3 / t_s_max</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>t_s(2%) ≤ 2 s</code>. 2. Batas vertikal: <code>σ = −4 / 2 = −2 s⁻¹</code>. 3. Seluruh pole dominan harus memiliki <code>Re(s) ≤ −2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Makin pendek target waktu tunak yang diminta, makin jauh daerah aman terdorong ke kiri sehingga menuntut penguatan dan daya aktuator lebih tinggi. Latihan: tentukan garis vertikal untuk <code>t_s(2%) ≤ 0,8 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Geometri kecepatan peluruhan.</p>
  <h4>Keterkaitan</h4><p>Sinkron dengan definisi <code>t_s</code> Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis batas <code>t_s</code> diletakkan di sisi kanan garis vertikal <code>σ = −2</code>.</p>
  </details>
  <details>
  <summary><h3>C. Garis Horizontal untuk Batas Peak Time</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan waktu puncak pertama (<code>t_p</code>) menjadi batas frekuensi teredam <code>ω_d = π / t_p</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan waktu puncak pertama (<code>t_p</code>) menjadi batas frekuensi teredam <code>ω_d = π / t_p</code>.</p>
  <h4>Poin bahasan</h4><p>Karena waktu puncak hanya bergantung pada bagian imajiner pole dominan (<code>ω_d</code>), target <strong><code>t_p ≤ t_p_max</code></strong> menuntut pole berada <strong>di luar</strong> pita horizontal <code>−ω_d_min kurang dari ω kurang dari +ω_d_min</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan geometris: <code>ω_d = ω_n √(1 − ζ²) = π / t_p</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>t_p ≤ 1 s</code>. 2. <code>ω_d ≥ π / 1 ≈ 3,14 rad/s</code>. 3. Pole atas harus memiliki <code>Im(s) ≥ 3,14 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan batas <code>t_s</code>, <code>%OS</code>, dan <code>t_p</code> menghasilkan kotak jendela terbuka yang langsung menunjukkan apakah penguatan <code>K</code> murni sudah cukup untuk memenuhi semua syarat. Latihan: hitung <code>ω_d_min</code> untuk <code>t_p ≤ 0,5 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Geometri kecepatan puncak awal.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan batasan daerah aman.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan <code>ω_d</code> (garis horizontal) dengan <code>ω_n</code> (lingkaran berpusat di titik asal).</p>
  </details>
  <details>
  <summary><h3>D. Lingkaran Frekuensi Alami <code>ω_n</code> Konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali lokus titik-titik berfrekuensi alami sama sebagai busur lingkaran berjari-jari <code>ω_n</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali lokus titik-titik berfrekuensi alami sama sebagai busur lingkaran berjari-jari <code>ω_n</code>.</p>
  <h4>Poin bahasan</h4><p>Setiap titik pada lingkaran berpusat di <code>(0, 0)</code> dengan jari-jari <code>R</code> memiliki frekuensi alami tak teredam <strong><code>ω_n = R = √(σ² + ω_d²)</code></strong>. Busur lingkaran ini berguna membatasi lebar pita (<em>bandwidth</em>) sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Area di luar lingkaran menjamin <code>ω_n ≥ R</code>, sedangkan area di dalam lingkaran membatasi <code>ω_n ≤ R</code> demi meredam derau sensor (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole di <code>−3 + j4</code> → <code>ω_n = √(9 + 16) = 5 rad/s</code>. 2. Seluruh pole dengan <code>ω_n ≤ 5</code> terletak di dalam lingkaran berjari-jari <code>5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Membatasi <code>ω_n</code> maksimum sama pentingnya dengan batas minimum agar kontroler tidak menyalurkan derau frekuensi tinggi ke motor servo. Latihan: tentukan batas bawah dan atas <code>ω_n</code> pada satu sketsa.</p>
  <h4>Batas Cakupan</h4><p>Geometri lebar pita respons.</p>
  <h4>Keterkaitan</h4><p>Persiapan penghubung ke domain frekuensi Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan <code>ω_n</code> setinggi mungkin tanpa batas atas sehingga memperparah saturasi dan derau.</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan Seluruh Batas ke Daerah Target Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan baji <code>ζ</code>, garis vertikal <code>σ</code>, pita <code>ω_d</code>, dan lingkaran <code>ω_n</code> menjadi satu poligon desain terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan baji <code>ζ</code>, garis vertikal <code>σ</code>, pita <code>ω_d</code>, dan lingkaran <code>ω_n</code> menjadi satu poligon desain terpadu.</p>
  <h4>Poin bahasan</h4><p>Daerah irisan keempat batas geometris pada bidang-s disebut <strong>daerah desain target</strong>. Jika cabang root locus melintasi irisan tersebut, maka penguatan proporsional <code>K</code> murni sudah memadai; bila tidak, diperlukan kompensator.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi <code>s_d</code> di dalam daerah target tetap wajib disertai pengecekan syarat dominansi pole ketiga (≥ <code>5×</code> lebih kiri) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar batas <code>ζ ≥ 0,5</code>, <code>σ ≤ −2</code>, <code>ω_d ≥ 2</code>. 2. Cek apakah garis root locus memasuki area arsiran hijau. 3. Pilih titik <code>s_d</code> di tengah area aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan visual ini menjadi bahasa universal saat menyelaraskan kebutuhan produk dengan keterbatasan fisik perangkat keras. Latihan: identifikasi syarat mana yang paling dulu dilanggar saat daerah arsiran kosong.</p>
  <h4>Batas Cakupan</h4><p>Kerangka keputusan desain berbasis penguatan.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencari titik desain hanya untuk memenuhi <code>%OS</code> lalu lupa memeriksa batas <code>t_s</code> dan posisi pole ketiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Merancang Penguatan K Menggunakan Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun langkah eksak menghitung penguatan proporsional <code>K</code> agar pole dominan tepat berada pada titik desain <code>s_d</code> di root locus.</p>
  <details>
  <summary><h3>A. Langkah Pilih Titik Desain <code>s_d</code> di Kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan koordinat perpotongan antara kurva root locus dan garis spesifikasi (misalnya garis <code>ζ</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan koordinat perpotongan antara kurva root locus dan garis spesifikasi (misalnya garis <code>ζ</code>).</p>
  <h4>Poin bahasan</h4><p>Titik desain <strong><code>s_d</code></strong> harus tepat berada pada kurva root locus sehingga memenuhi kondisi sudut <code>∠G(s_d)H(s_d) = ±180°</code>. Titik perpotongan ini dicari secara analitis dengan kondisi sudut atau secara numerik dengan <code>fsolve</code>/kursor.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <code>s_d</code> diambil sembarangan di luar kurva, tidak ada nilai <code>K</code> riil yang mampu menempatkan pole tertutup tepat di <code>s_d</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Contoh <code>G(s)H(s) = K / [s(s + 2)(s + 6)]</code> pada garis <code>ζ = 0,5</code> (<code>θ = 120°</code>, yaitu <code>s = r·e^(j120°)</code>). 2. Uji numerik sudut menemukan <code>r = 1,5</code> tepat menghasilkan <code>∠(1/[s(s+2)(s+6)]) = −180°</code>. 3. Diperoleh titik desain <code>s_d = −0,75 + j1,299</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketelitian mencari <code>s_d</code> menentukan ketepatan <code>%OS</code> aktual dibandingkan nilai rancangan awal. Latihan: periksa apakah titik <code>−1 + j1,73</code> berada di kurva <code>K/[s(s+3)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Tahap penentuan lokasi pole target.</p>
  <h4>Keterkaitan</h4><p>Menggunakan irisan daerah Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih koordinat <code>s_d</code> hanya dari target <code>%OS</code> dan <code>t_s</code> tanpa memeriksa apakah <code>s_d</code> dilewati oleh kurva.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Nilai <code>K</code> via Kondisi Magnitudo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengonversi koordinat titik desain <code>s_d</code> menjadi angka penguatan pengatur <code>K</code> menggunakan rasio panjang vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi koordinat titik desain <code>s_d</code> menjadi angka penguatan pengatur <code>K</code> menggunakan rasio panjang vektor.</p>
  <h4>Poin bahasan</h4><p>Setelah <code>s_d</code> dipastikan berada di kurva, nilai penguatan eksaknya langsung dihitung dari kondisi magnitudo: <strong><code>K = ∏|s_d − p_i| / ∏|s_d − z_j|</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai <code>K</code> selalu bernilai positif riil dan sebanding dengan hasil kali jarak dari seluruh pole ke <code>s_d</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lanjutkan <code>G(s)H(s) = K / [s(s + 2)(s + 6)]</code> pada titik <code>s_d = −0,75 + j1,299</code> dari Bab 14/A. 2. Hitung panjang vektor: <code>|s_d| = 1,500</code>, <code>|s_d + 2| = 1,803</code>, <code>|s_d + 6| = 5,408</code>. 3. <code>K = 1,500 × 1,803 × 5,408 = 14,625</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan bahwa rumus magnitudo tidak bergantung pada bentuk sudut asimtot maupun arah gerak cabang, cukup jarak mutlak setiap faktor. Latihan: hitung <code>K</code> jika ditambah zero di <code>s = −6</code>.</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi inti desain penguatan murni.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kondisi magnitudo Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membagi jarak pole dengan jarak zero dalam urutan terbalik sehingga <code>K</code> menjadi kebalikan nilai benar.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Lokasi Pole Non-Dominan Lainnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan lokasi seluruh pole lup tertutup yang tersisa pada nilai <code>K</code> terpilih untuk menguji validitas pendekatan orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi seluruh pole lup tertutup yang tersisa pada nilai <code>K</code> terpilih untuk menguji validitas pendekatan orde dua.</p>
  <h4>Poin bahasan</h4><p>Sebuah sistem orde tiga atau lebih yang dirancang memakai target orde dua wajib diperiksa sisa pole-nya dengan memfaktorkan <code>1 + K·G(s)H(s) = 0</code> pada angka <code>K</code> terpilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis dominansi: <code>|Re(p_lain)| ≥ 5 × |Re(s_d)|</code> tanpa zero dekat yang mengganggu (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari <code>K = 14,625</code> pada <code>G(s)H(s) = K / [s(s + 2)(s + 6)]</code> (Bab 14/A–B), faktorkan polinomial tertutup <code>s³ + 8s² + 12s + 14,625 = 0</code>. 2. Ditemukan <code>s = −0,75 ± j1,299</code> dan pole ketiga <code>s = −6,5</code>. 3. Rasio <code>6,5 / 0,75 = 8,67 ≥ 5</code> → dominansi valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila pole ketiga justru lebih dekat ke sumbu imajiner dibandingkan <code>s_d</code>, respons aktual dapat melambat drastis atau berosilasi liar. Latihan: hitung ulang rasio saat pole ketiga berada di <code>s = −3</code>.</p>
  <h4>Batas Cakupan</h4><p>Audit validitas desain orde dua.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan efek pole tambahan di Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan desain sukses dari posisi dua pole dominan tanpa mengecek lokasi pole sisanya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Konstanta Error Tunak pada <code>K</code> Terpilih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung nilai <code>K_p</code>, <code>K_v</code>, atau <code>K_a</code> yang otomatis dihasilkan oleh penguatan <code>K</code> hasil desain transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai <code>K_p</code>, <code>K_v</code>, atau <code>K_a</code> yang otomatis dihasilkan oleh penguatan <code>K</code> hasil desain transien.</p>
  <h4>Poin bahasan</h4><p>Memilih <code>K</code> demi respons transien akan sekaligus mengunci besar kesalahan keadaan tunak (<code>e_ss</code>). Perhitungan <code>K_v = lim s·K·G(s)H(s)</code> menunjukkan apakah target ketelitian sudah ikut tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan <code>K</code> memperkecil <code>e_ss</code>, tetapi di sisi lain mendorong pole naik menuju batas redaman (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sistem Type 1 dengan <code>G = K/[s(s+4)]</code>, <code>K = 8</code>. 2. <code>K_v = 8/4 = 2 s⁻¹</code>. 3. Error <em>unit ramp</em>: <code>e_ss = 1/2 = 0,5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Konflik klasik antara kecepatan/redaman dan error tunak ini sering memaksa insinyur beralih ke kompensator penuh pada buku lanjutan. Latihan: hitung berapa <code>K</code> yang diperlukan agar <code>e_ss ≤ 0,1</code> pada sistem contoh.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi trade-off transien versus tunak.</p>
  <h4>Keterkaitan</h4><p>Menyambung materi konstanta error Buku 71.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemilihan <code>K</code> optimal dari root locus otomatis menghilangkan kesalahan tunak sistem.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Akhir via Simulasi Respons Langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji desain akhir dengan mensimulasikan kurva <code>y(t)</code> untuk membandingkan metrik aktual terhadap spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji desain akhir dengan mensimulasikan kurva <code>y(t)</code> untuk membandingkan metrik aktual terhadap spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Simulasi domain waktu dengan <code>step_response()</code> merupakan hakim akhir untuk memastikan <code>%OS</code>, <code>t_s</code>, <code>t_p</code>, dan <code>e_ss</code> aktual benar-benar memenuhi kontrak desain sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi penyimpangan akibat pole non-dominan atau zero tercatat eksplisit bersama grafik respons (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan <code>K = 8</code> ke <code>T(s)</code>. 2. Jalankan simulasi langkah 5 detik. 3. Bandingkan <code>%OS</code> aktual dengan target <code>≤ 16,3%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah penutup ini menangkap efek tak terduga sebelum algoritma kendali ditanamkan ke perangkat keras nyata. Latihan: buat catatan koreksi bila <code>%OS</code> aktual melampaui target sebesar <code>3%</code>.</p>
  <h4>Batas Cakupan</h4><p>Validasi menyeluruh desain penguatan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju desain kompensator Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan nilai <code>K</code> akhir hanya dari sketsa bidang-s tanpa pernah memplot respons waktunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sensitivitas Root Locus terhadap Perubahan Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep <em>root locus</em> umum terhadap parameter fisik selain <code>K</code>, seperti redaman motor, massa beban, atau konstanta gesekan.</p>
  <details>
  <summary><h3>A. Konsep Root Contour terhadap Parameter Bebas <code>α</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis ulang persamaan karakteristik agar parameter fisik sembarang <code>α</code> tampil sebagai penguatan efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang persamaan karakteristik agar parameter fisik sembarang <code>α</code> tampil sebagai penguatan efektif.</p>
  <h4>Poin bahasan</h4><p>Meskipun teori standar memakai penguatan <code>K</code>, sembarang parameter linear <strong><code>α</code></strong> (misalnya massa beban atau gesekan kental <code>b</code>) dapat dipelajari pergerakan pole-nya dengan memfaktorkan ulang persamaan menjadi <strong><code>1 + α·G_eq(s) = 0</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk ekuivalen: pisahkan seluruh suku tanpa <code>α</code> (<code>D_eq</code>) dan suku berfaktor <code>α</code> (<code>N_eq</code>), lalu definisikan <code>G_eq(s) = N_eq(s)/D_eq(s)</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s² + (2 + b)s + 10 = 0</code>. 2. Pisahkan: <code>(s² + 2s + 10) + b·s = 0</code>. 3. Bentuk baku: <code>1 + b·[s / (s² + 2s + 10)] = 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik <em>root contour</em> sangat berharga dalam analisis ketahanan (<em>robustness</em>) ketika komponen mekanis mengalami variasi akibat suhu atau keausan. Latihan: susun <code>G_eq(s)</code> untuk variasi konstanta pegas <code>k</code> pada <code>ms² + bs + k = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Perluasan root locus ke parameter fisik.</p>
  <h4>Keterkaitan</h4><p>Memakai seluruh aturan konstruksi Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan root locus pada parameter kuadratik <code>α²</code> tanpa mengubahnya ke bentuk linier terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Variasi Dua Parameter Secara Bertahap (<em>Root Contours</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan keluarga kurva pergerakan pole saat dua parameter berubah bersama-sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan keluarga kurva pergerakan pole saat dua parameter berubah bersama-sama.</p>
  <h4>Poin bahasan</h4><p>Untuk mempelajari variasi gabungan <code>α</code> dan <code>β</code>, tetapkan terlebih dahulu satu set nilai tetap <code>α₁, α₂, α₃</code>, lalu gambar kurva root locus terhadap <code>β</code> untuk tiap-tiap nilai <code>α</code> tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpukan kurva menghasilkan peta bidang-s dua dimensi yang menampakkan kantong nilai paling aman terhadap variasi gabungan (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Variasikan konstanta proporsional <code>K_p</code> dan derivatif <code>K_d</code>. 2. Kunci <code>K_d = 1, 2, 5</code>. 3. Gambar root locus terhadap <code>K_p</code> untuk tiap kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode <em>root contours</em> merupakan alat visual efektif saat menyetel dua parameter kontroler PD secara simultan di atas bidang-s. Latihan: jelaskan efek memperbesar <code>K_d</code> pada kurva keluarga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis interaksi dua parameter.</p>
  <h4>Keterkaitan</h4><p>Dasar intuisi penyetelan PD dan PID di Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Mengubah dua parameter acak sekaligus tanpa menahan satu parameter tetap saat memetakan kontur.</p>
  </details>
  <details>
  <summary><h3>C. Root Sensitivity <code>S_α</code> dan Posisi Pole Sensitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur secara kuantitatif seberapa jauh pole berpindah akibat perubahan persentase kecil pada parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur secara kuantitatif seberapa jauh pole berpindah akibat perubahan persentase kecil pada parameter.</p>
  <h4>Poin bahasan</h4><p><strong>Sensitivitas akar (<code>S_α</code>)</strong> menyatakan rasio pergeseran lokasi pole <code>ds</code> terhadap variasi relatif parameter <code>dα/α</code>. Nilai magnitudo <code>|S_α|</code> yang besar menandakan titik operasi rawan bergeser drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi standar: <code>S_α = ds / (dα / α) = α · (ds / dα)</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung pergeseran <code>Δs</code> akibat kenaikan <code>α</code> sebesar <code>+5%</code>. 2. Bagi <code>Δs</code> dengan <code>0,05</code> untuk memperoleh taksiran <code>S_α</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pole di dekat titik breakaway memiliki sensitivitas sangat tinggi karena tangen kurva <code>dK/ds</code> bernilai nol sehingga variasi kecil mendorong pole jauh ke samping. Latihan: mengapa desainer menghindari menempatkan titik operasi tepat di titik breakaway?</p>
  <h4>Batas Cakupan</h4><p>Metrik kuantitatif ketahanan lokasi pole.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis rentang stabilitas Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensitivitas paling tinggi terjadi saat penguatan <code>K</code> bernilai sangat besar saja.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Ketidakpastian Beban dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan metode kontur untuk memverifikasi sistem tetap stabil saat massa beban berubah ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode kontur untuk memverifikasi sistem tetap stabil saat massa beban berubah ekstrem.</p>
  <h4>Poin bahasan</h4><p>Dengan mengevaluasi polinomial tertutup pada tiga titik ekstrem (beban minimum, nominal, dan maksimum), insinyur dapat memastikan seluruh pole tetap bertahan di dalam daerah target desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi <em>worst-case corner</em> menjamin <code>σ kurang dari −σ_min</code> untuk seluruh rentang operasional <code>(m_min ≤ m ≤ m_max)</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lengan robot mengangkat beban <code>0 kg</code> hingga <code>5 kg</code>. 2. Plot root locus untuk kedua ekstrem. 3. Pastikan nilai <code>K</code> terpilih tetap stabil di keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian sudut ekstrem ini mencegah sistem yang bekerja sempurna di meja laboratorium menjadi berosilasi liar saat dipakai di pabrik. Latihan: hitung rentang aman <code>K</code> untuk dua nilai massa beban berbeda.</p>
  <h4>Batas Cakupan</h4><p>Validasi ketahanan operasional lapangan.</p>
  <h4>Keterkaitan</h4><p>Praktik baku rekayasa kendali.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan verifikasi kestabilan pada nilai beban nominal tanpa memeriksa kondisi tanpa beban.</p>
  </details>
  <details>
  <summary><h3>E. Komplementer Root Locus Negatif (<code>K kurang dari 0</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali aturan konstruksi khusus saat parameter bernilai negatif atau sistem berumpan balik positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali aturan konstruksi khusus saat parameter bernilai negatif atau sistem berumpan balik positif.</p>
  <h4>Poin bahasan</h4><p>Saat parameter efektif <code>α kurang dari 0</code> (atau umpan balik positif), syarat sudut bergeser dari <code>±180°</code> menjadi <strong><code>0°</code> (kelipatan genap <code>360°</code>)</strong>, sehingga segmen sumbu riil aktif berpindah ke sisi genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan <em>complementary root locus</em>: jumlah pole + zero riil di sebelah kanan titik uji harus bernilai <strong>genap</strong> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk <code>1 − K/[s(s+2)] = 0</code> (<code>K lebih dari 0</code>). 2. Segmen aktif berada di <code>(−∞, −2)</code> dan <code>(0, +∞)</code>. 3. Cabang langsung lari ke RHP begitu <code>K lebih dari 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami kurva <code>0°</code> penting saat menganalisis gangguan umpan balik positif atau ketidakpastian tanda penguatan sensor. Latihan: tentukan sudut asimtot untuk <code>n − m = 2</code> pada root locus negatif.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke kasus umpan balik positif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan standar <code>±180°</code> Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan ganjil standar pada sistem yang memiliki tanda negatif di depan suku <code>K</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Implementasi Komputasi: Python Control dan Verifikasi Routh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan alur kerja komputasi modern untuk menghitung tabel Routh secara simbolik dan memplot root locus secara presisi.</p>
  <details>
  <summary><h3>A. Menghitung Tabel Routh Simbolik dengan SymPy</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengotomasi penyusunan determinan baris Routh berorde tinggi menggunakan pustaka Python simbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengotomasi penyusunan determinan baris Routh berorde tinggi menggunakan pustaka Python simbolik.</p>
  <h4>Poin bahasan</h4><p>Untuk persamaan karakteristik berorde empat ke atas yang mengandung parameter <code>K</code>, pustaka <strong>SymPy</strong> menghilangkan risiko salah hitung pecahan serta memudahkan pencarian rentang kestabilan <code>K</code> secara eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi simbolik menjaga bentuk rasional penuh tanpa galat pembulatan <em>floating-point</em> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan <code>s, K = sp.symbols(&#x27;s K&#x27;)</code>. 2. Bangun matriks baris determinan secara rekursif. 3. Selesaikan pertidaksamaan seluruh elemen kolom pertama <code>&gt; 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Skrip Routh simbolik dapat digunakan ulang untuk ratusan variasi sistem kendali hanya dengan mengganti daftar koefisien polinomial. Latihan: tambahkan deteksi otomatis untuk kasus pivot nol dan baris nol.</p>
  <h4>Batas Cakupan</h4><p>Otomasi analisis aljabar kestabilan.</p>
  <h4>Keterkaitan</h4><p>Mempercepat verifikasi manual Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka pecahan desimal ke SymPy alih-alih <code>sp.Rational</code> sehingga ekspresi menjadi rumit.</p>
  </details>
  <details>
  <summary><h3>B. Memplot Root Locus Presisi dengan <code>python-control</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan fungsi <code>control.root_locus()</code> untuk menghasilkan grafik bidang-s beresolusi tinggi dengan grid redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fungsi <code>control.root_locus()</code> untuk menghasilkan grafik bidang-s beresolusi tinggi dengan grid redaman.</p>
  <h4>Poin bahasan</h4><p>Pustaka <strong><code>python-control</code></strong> menyediakan plotting otomatis, garis <code>ζ</code> dan <code>ω_n</code> konstan (<code>grid=True</code>), serta kemampuan ekstraksi koordinat pole untuk daftar penguatan <code>K</code> tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanggilan <code>rlist, klist = ct.root_locus(sys, plot=True)</code> membalikkan array kompleks lokasi pole sesuai urutan <code>klist</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat <code>sys = ct.tf([1], [1, 6, 8, 0])</code>. 2. Panggil <code>ct.root_locus(sys)</code>. 3. Beri batas sumbu seimbang agar sudut <code>60°</code> tidak tampak terdistorsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio aspek <code>1:1</code> (<code>ax.set_aspect(&#x27;equal&#x27;)</code>) wajib aktif agar sudut keluar, lingkaran <code>ω_n</code>, dan garis <code>ζ</code> tampil dengan bentuk geometris sebenarnya. Latihan: tampilkan titik persilangan sumbu-jω memakai penanda bintang merah.</p>
  <h4>Batas Cakupan</h4><p>Standar plotting grafik bidang-s.</p>
  <h4>Keterkaitan</h4><p>Menyokong validasi visual Bab 8–14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaturan rasio aspek <code>1:1</code> sehingga lingkaran <code>ω_n</code> tampak seperti elips lonjong.</p>
  </details>
  <details>
  <summary><h3>C. Mengekstrak Nilai <code>K</code> Kritis dan Titik Breakaway Secara Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengombinasikan fungsi <code>numpy.roots()</code> dan pencarian akar turunan untuk mengonfirmasi titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan fungsi <code>numpy.roots()</code> dan pencarian akar turunan untuk mengonfirmasi titik kritis.</p>
  <h4>Poin bahasan</h4><p>Dengan mencari nilai <code>K</code> di mana <code>max(np.real(poles))</code> melewati angka nol (menggunakan <em>bisection</em>), kita memperoleh konfirmasi numerik bebas kesalahan terhadap hasil <code>K_cr</code> Routh–Hurwitz.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketelitian metode bagi dua (<em>bisection</em>) mencapai <code>10⁻⁶</code> hanya dalam sekitar 20 iterasi (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan fungsi <code>max_re(K)</code>. 2. Cari rentang <code>K_a</code> (stabil) dan <code>K_b</code> (tak stabil). 3. Iterasi hingga <code>|K_b − K_a| kurang dari 10⁻⁶</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengecekan independen ini juga mendeteksi kasus <em>conditional stability</em> apabila dilakukan pemindaian logaritmik rentang <code>K</code> dari kecil hingga besar. Latihan: buat fungsi Python untuk menghitung semua akar <code>d(G_den·N&#x27; − G_num·D&#x27;) = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Konfirmasi numerik independen.</p>
  <h4>Keterkaitan</h4><p>Validasi silang hasil analitis Bab 9 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya memindai nilai <code>K</code> secara linier kecil sehingga melewatkan titik potong pada <code>K</code> sangat besar.</p>
  </details>
  <details>
  <summary><h3>D. Mengevaluasi Pola Pole–Zero dengan <code>pzmap()</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa kelayakan model awal sebelum memulai plotting root locus guna mendeteksi pembatalan pole–zero berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan model awal sebelum memulai plotting root locus guna mendeteksi pembatalan pole–zero berbahaya.</p>
  <h4>Poin bahasan</h4><p>Fungsi pemetaan pole–zero (<code>ct.pzmap()</code>) menampilkan tanda silang (<code>×</code>) dan lingkaran (<code>○</code>) awal sekaligus membantu mengenali apakah terdapat pole atau zero tersembunyi di RHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi awal <code>poles = ct.poles(sys)</code> dan <code>zeros = ct.zeros(sys)</code> memastikan sistem memenuhi syarat stabilitas internal (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak daftar pole dan zero terbuka. 2. Tandai setiap pole dengan <code>Re lebih dari 0</code> atau <code>Re = 0</code>. 3. Pastikan tidak ada pembatalan RHP.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah inspeksi lima detik ini mencegah pemborosan waktu akibat kesalahan ketik tanda minus pada koefisien polinomial plant. Latihan: periksa apakah ada pole ganda di titik asal pada sistem contoh.</p>
  <h4>Batas Cakupan</h4><p>Audit integritas model sebelum analisis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat kestabilan internal Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar root locus tanpa memeriksa daftar numerik pole–zero yang mungkin salah ketik.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Jebakan Skala dan Diskontinuitas Warna Cabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperbaiki tampilan grafik saat cabang melompat warna atau terlihat patah dekat titik breakaway.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki tampilan grafik saat cabang melompat warna atau terlihat patah dekat titik breakaway.</p>
  <h4>Poin bahasan</h4><p>Pada kerapatan <code>klist</code> yang terlalu jarang, kurva root locus di sekitar titik breakaway sering tampak bersudut tajam atau patah. Penambahan kerapatan logaritmik <code>np.logspace(-3, 4, 2000)</code> membuat lengkungan halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan rentang <code>K</code> yang rapat menjaga kelanjutan pelacakan urutan cabang antar-iterasi nilai eigen (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti vektor <code>K</code> bawaan dengan <code>np.logspace(-4, 4, 3000)</code>. 2. Plot ulang di sekitar titik <code>s_ba</code>. 3. Pastikan transisi <code>±90°</code> tampak mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Skrip yang bersih dan terdokumentasi juga memudahkan reproduksi hasil ketika revisi parameter plant datang di tengah proyek. Latihan: bandingkan visualisasi 50 titik versus 2000 titik di sekitar titik breakaway.</p>
  <h4>Batas Cakupan</h4><p>Kualitas visualisasi data teknik.</p>
  <h4>Keterkaitan</h4><p>Mendukung pelaporan akhir Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan cabang root locus putus hanya karena langkah sampling <code>K</code> terlalu kasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Kestabilan Sistem Rekayasa Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan Routh–Hurwitz dan root locus pada tiga sistem fisik nyata: motor servo DC, lengan robot, dan pengendali sudut pesawat.</p>
  <details>
  <summary><h3>A. Motor Servo DC dengan Dinamika Induktansi Jangkar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis kestabilan kendali posisi motor DC orde tiga ketika induktansi kumparan tidak diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kestabilan kendali posisi motor DC orde tiga ketika induktansi kumparan tidak diabaikan.</p>
  <h4>Poin bahasan</h4><p>Pada model motor DC lengkap, hadirnya induktansi jangkar <code>L_a</code> menaikkan orde sistem lup tertutup menjadi <strong>orde tiga</strong>, sehingga memunculkan batas penguatan kritis <code>K_cr</code> yang tidak terlihat pada model orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan karakteristik berpola <code>s(J·L_a s² + (J·R_a + b·L_a)s + (b·R_a + K_t K_e)) + K·K_t = 0</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Parameter motor: <code>J = 0,01 kg·m²</code>, <code>b = 0,1 N·m·s</code>, <code>K_t = K_e = 0,01</code>, <code>R_a = 1 Ω</code>, <code>L_a = 0,5 H</code>. 2. Persamaan karakteristik: <code>0,005s³ + 0,06s² + 0,1001s + 0,01K = 0</code>. 3. Syarat Routh: <code>0,01K_cr = (0,06 × 0,1001)/0,005 = 1,2012</code> → <code>K_cr = 120,12</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan ini menjelaskan mengapa pengendali posisi motor DC berdaya tinggi dapat mendengung dan berosilasi ketika penguatan dinaikkan terlalu jauh. Latihan: periksa bagaimana penurunan <code>L_a</code> memperluas rentang stabil <code>K</code>.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sistem elektromekanis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Routh Bab 3 dan desain Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <code>L_a</code> pada motor berkecepatan tinggi sehingga tidak menyadari adanya batas osilasi <code>K_cr</code>.</p>
  </details>
  <details>
  <summary><h3>B. Kendali Posisi Satelit dengan Pole Ganda di Titik Asal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamati sistem pesawat antariksa tanpa gesekan (<code>G(s) = 1 / (J·s²)</code>) yang selalu berosilasi tanpa peredaman tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati sistem pesawat antariksa tanpa gesekan (<code>G(s) = 1 / (J·s²)</code>) yang selalu berosilasi tanpa peredaman tambahan.</p>
  <h4>Poin bahasan</h4><p>Model murni <code>1/(J·s²)</code> memiliki dua pole kembar di titik asal. Penambahan penguatan proporsional <code>K</code> murni hanya menggeser kedua pole ke <strong>sumbu imajiner (<code>±j√(K/J)</code>)</strong> sehingga tetap stabil marginal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut asimtot untuk <code>n − m = 2</code> pada sentroid <code>σ_a = 0</code> tepat berada di <code>±90°</code> sepanjang sumbu imajiner (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot root locus <code>K/(J·s²)</code> → garis lurus vertikal di <code>σ = 0</code>. 2. Tambahkan satu zero <em>lead</em> <code>(s + z)</code> untuk membelokkan kurva masuk ke LHP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ini secara elegan menunjukkan keterbatasan kontrol proporsional murni dan alasan mutlak hadirnya komponen derivatif pada sistem kelembaman murni. Latihan: hitung lokasi zero agar pole berada pada <code>−1 ± j1</code>.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sistem tanpa redaman intrinsik.</p>
  <h4>Keterkaitan</h4><p>Dasar motivasi kompensator PD di Buku 74 dan 76.</p>
  <h4>Kesalahan umum</h4><p>Mencoba meredam satelit murni hanya dengan memperkecil nilai penguatan proporsional <code>K</code>.</p>
  </details>
  <details>
  <summary><h3>C. Stabilisasi Sistem Bandul Terbalik (<em>Inverted Pendulum</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menangani plant terbuka tidak stabil yang memiliki satu pole awal di RHP menggunakan root locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani plant terbuka tidak stabil yang memiliki satu pole awal di RHP menggunakan root locus.</p>
  <h4>Poin bahasan</h4><p>Bandul terbalik linierisasi memiliki sepasang pole riil simetris di <code>±√(g/l)</code>. Penguatan proporsional murni tidak pernah sanggup menarik pole RHP melewati sumbu imajiner; diperlukan kombinasi zero atau kendali umpan balik keadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan kriteria Routh, suku konstanta maupun koefisien <code>s¹</code> yang negatif menuntut kontroler untuk membalik tanda koefisien (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plant <code>1 / (s² − 10)</code>. 2. Uji root locus dengan <code>K</code> murni → cabang berpisah dari <code>+√10</code> dan <code>−√10</code>, bertemu di <code>0</code>, tetap di sumbu imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami cara kerja pole RHP menjadi fondasi penting dalam desain robot beroda dua penyeimbang otomatis dan roket peluncur. Latihan: buktikan mengapa menambah zero di LHP saja belum tentu membuat bandul stabil untuk <code>K</code> kecil.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus plant terbuka tak stabil.</p>
  <h4>Keterkaitan</h4><p>Menyambung kestabilan sistem kritis Bab 1 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tabel Routh untuk plant tak stabil lalu langsung menerima <code>K lebih dari 0</code> tanpa memeriksa tanda semua baris.</p>
  </details>
  <details>
  <summary><h3>D. Kendali Kecepatan Turbin dengan Keterlambatan Katup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan pendekatan Padé orde satu untuk mengevaluasi pengaruh <em>time delay</em> katup terhadap batas <code>K_cr</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pendekatan Padé orde satu untuk mengevaluasi pengaruh <em>time delay</em> katup terhadap batas <code>K_cr</code>.</p>
  <h4>Poin bahasan</h4><p>Keterlambatan murni <code>e^(−τs)</code> menghasilkan tak hingga banyak pole, tetapi <strong>aproksimasi Padé orde satu</strong> <code>(1 − τs/2)/(1 + τs/2)</code> mengonversinya menjadi satu pole LHP dan satu zero non-minimum phase di RHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero RHP hasil pendekatan Padé meniru efek tarikan ke kanan akibat keterlambatan waktu nyata (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti <code>e^(−0,2s)</code> dengan <code>(1 − 0,1s)/(1 + 0,1s)</code>. 2. Susun root locus. 3. Tentukan <code>K_cr</code> maksimum sebelum katup mulai berosilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Aproksimasi Padé memungkinkan seluruh perangkat analisis aljabar Routh dan root locus diterapkan pada proses industri bertunda waktu. Latihan: bandingkan penurunan <code>K_cr</code> saat <code>τ</code> membesar dari <code>0,1 s</code> ke <code>0,5 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sistem dengan waktu tunda.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan efek zero RHP Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu tunda katup sehingga prediksi <code>K_cr</code> di atas kertas jauh lebih tinggi dari batas nyata.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Audit Kestabilan Menyeluruh pada Sistem Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun daftar periksa standar sebelum parameter penguatan diterapkan ke perangkat kendali lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa standar sebelum parameter penguatan diterapkan ke perangkat kendali lapangan.</p>
  <h4>Poin bahasan</h4><p>Sebelum penguatan <code>K</code> diunduh ke PLC atau mikrokontroler, tim kendali wajib memastikan: tidak ada pembatalan pole–zero RHP, margin <code>K_cr/K_operasi ≥ 3</code>, pole dominan sesuai rasio <code>5×</code>, dan uji <em>worst-case</em> beban lolos.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kerja ini memadukan ketelitian aljabar Routh–Hurwitz dengan keamanan grafis root locus (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi model <code>pzmap</code>. 2. Hitung <code>K_cr</code> via Routh. 3. Pilih <code>K_op</code> di area aman <code>ζ</code>. 4. Uji beban ekstrem &amp; simulasi langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Protokol singkat ini mengubah teori buku teks menjadi jaminan keselamatan operasional yang dapat diaudit oleh rekan sejawat. Latihan: isi daftar periksa tersebut untuk studi kasus motor servo DC.</p>
  <h4>Batas Cakupan</h4><p>Sintesis praktik terbaik industri.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus menuju ringkasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu simulasi nominal tanpa margin keamanan sudah cukup untuk operasi pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Kesalahan Klasik, dan Peta Jalan ke Buku Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka keputusan kestabilan, menghindari kesalahan analisis paling sering terjadi, dan menyambungkan konsep menuju domain frekuensi.</p>
  <details>
  <summary><h3>A. Matriks Pemilihan Metode: Routh–Hurwitz vs Root Locus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memandu pembaca memilih alat paling tepat antara uji aljabar murni dan pemetaan grafis bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memandu pembaca memilih alat paling tepat antara uji aljabar murni dan pemetaan grafis bidang-s.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>Routh–Hurwitz</strong> ketika tujuan utamanya mencari batas kestabilan eksak (<code>K_cr</code>, rentang aman, jumlah pole RHP) secara cepat tanpa grafik. Gunakan <strong>root locus</strong> saat tujuan utamanya merancang posisi pole, redaman <code>ζ</code>, dan menyelidiki efek penambahan pole–zero.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua metode saling memverifikasi secara matematis melalui titik persilangan sumbu imajiner (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pertanyaan batas <code>K</code> stabil → Routh. 2. Pertanyaan nilai <code>K</code> untuk <code>ζ = 0,5</code> → root locus. 3. Validasi silang keduanya pada <code>σ = 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguasai keduanya secara berpasangan memastikan jawaban cepat untuk soal aljabar sekaligus intuisi visual yang kuat untuk perancangan. Latihan: tentukan metode terbaik untuk mengecek kestabilan polinomial orde enam numerik.</p>
  <h4>Batas Cakupan</h4><p>Panduan strategi analisis.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menggambar root locus penuh hanya untuk mengetahui apakah polinomial tertentu stabil.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Sepuluh Kesalahan Analisis Paling Umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengumpulkan jebakan aljabar dan visual yang paling sering muncul pada pengerjaan tabel Routh maupun sketsa root locus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan jebakan aljabar dan visual yang paling sering muncul pada pengerjaan tabel Routh maupun sketsa root locus.</p>
  <h4>Poin bahasan</h4><p>Kesalahan tersering meliputi: salah menyusun urutan genap–ganjil baris Routh, lupa menangani pivot nol/baris nol, mengukur sudut <code>θ_d</code> terbalik, salah memasukkan <code>1/K</code>, serta mengabaikan rasio aspek <code>1:1</code> di grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit diri tiga langkah (cek tanda koefisien, cek jumlah cabang <code>n</code>, cek titik <code>K_cr</code> via <code>s = jω</code>) menangkap mayoritas kesalahan (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan tanda baris Routh dengan <code>np.roots()</code>. 2. Verifikasi jumlah segmen sumbu riil. 3. Uji satu titik sembarang dengan kondisi sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui jebakan klasik lebih awal menghemat waktu revisi panjang saat merancang kendali nyata. Latihan: koreksi sebuah contoh tabel Routh yang sengaja diberi salah tanda di baris kedua.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan galat sistematik.</p>
  <h4>Keterkaitan</h4><p>Konsolidasi catatan kesalahan Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil tabel tanpa memeriksa syarat perlu bahwa seluruh koefisien harus positif.</p>
  </details>
  <details>
  <summary><h3>C. Batasan Analisis Bidang-s untuk Kestabilan Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menegaskan lingkup validitas teori linier agar tidak diterapkan secara keliru pada sistem berkejenuhan atau gesekan kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan lingkup validitas teori linier agar tidak diterapkan secara keliru pada sistem berkejenuhan atau gesekan kering.</p>
  <h4>Poin bahasan</h4><p>Routh–Hurwitz dan root locus hanya berlaku mutlak untuk sistem <strong>LTI linier berparameter tetap</strong>. Pada sistem nonlinier (saturasi aktuator, <em>backlash</em>, gesekan Coulomb), perilaku <em>limit cycle</em> atau ketidakstabilan dapat muncul meski seluruh pole linier di LHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis nonlinier formal memerlukan metode Lyapunov, <em>describing function</em>, atau bidang fasa (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Motor servo stabil di root locus dengan <code>K = 50</code>. 2. Saat tegangan jenuh di <code>24 V</code>, respons melambat drastis dan memunculkan osilasi <em>limit cycle</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyadari batas teori merupakan tanda kedewasaan seorang insinyur kendali dalam memilih alat analisis yang sah. Latihan: identifikasi minimal dua sumber nonlinier pada lengan robot fisik.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan teori linier.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca ke Buku 80 (Kendali Nonlinier).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem fisik bebas dari segala bentuk ketidakstabilan hanya karena tabel Routh lolos.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Menuju Analisis Frekuensi (Buku 73)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan batas <code>K_cr</code> dan <code>ω_cr</code> pada bidang-s dengan konsep <em>gain margin</em> dan <em>phase margin</em> di plot Bode dan Nyquist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan batas <code>K_cr</code> dan <code>ω_cr</code> pada bidang-s dengan konsep <em>gain margin</em> dan <em>phase margin</em> di plot Bode dan Nyquist.</p>
  <h4>Poin bahasan</h4><p>Titik persilangan sumbu imajiner (<code>s = jω_cr</code>, <code>K = K_cr</code>) pada root locus sebenarnya tepat sama dengan titik <strong>frekuensi phase crossover</strong> (<code>−180°</code>) pada diagram Bode serta titik kritis <code>(−1, 0)</code> pada kurva Nyquist.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak penguatan <code>K_cr / K_op</code> langsung berubah menjadi <strong>Gain Margin</strong> dalam desibel (<code>20·log₁₀(K_cr/K_op)</code>) (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika <code>K_cr = 48</code> dan <code>K_op = 12</code>, rasio batas = <code>4</code>. 2. Dalam domain frekuensi: <code>GM = 20·log₁₀(4) ≈ 12 dB</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan konseptual ini memastikan Anda melihat domain waktu, bidang-s, dan domain frekuensi sebagai tiga sudut pandang dari satu sistem fisik yang sama. Latihan: hitung perkiraan <em>gain margin</em> bila <code>K_op = 24</code>.</p>
  <h4>Batas Cakupan</h4><p>Penghubung antarbuku dalam rumpun kendali.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung ke Buku 73 (Respons Frekuensi).</p>
  <h4>Kesalahan umum</h4><p>Mempelajari diagram Bode dan root locus sebagai dua topik terpisah tanpa keterkaitan matematis.</p>
  </details>
  <details>
  <summary><h3>E. Proyek Akhir: Audit dan Desain Penguatan Lengan Satu Sendi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengajak pembaca merampungkan satu paket analisis kestabilan dan desain <code>K</code> utuh dari persamaan gerak hingga laporan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajak pembaca merampungkan satu paket analisis kestabilan dan desain <code>K</code> utuh dari persamaan gerak hingga laporan simulasi.</p>
  <h4>Poin bahasan</h4><p>Proyek akhir ini menuntut integrasi seluruh bab: penurunan persamaan karakteristik, uji Routh lengkap, sketsa manual dan plot <code>python-control</code>, pemilihan <code>K</code> sesuai target <code>ζ</code> dan <code>t_s</code>, serta verifikasi sensitivitas beban ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil proyek memenuhi standar audit akademik: kecocokan nilai <code>K_cr</code> analitis–numerik, validasi pole non-dominan <code>≥ 5×</code>, dan tabel margin beban (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis model plant beserta keterlambatan sensor. 2. Lakukan uji Routh &amp; plot root locus. 3. Laporkan nilai <code>K</code> akhir beserta grafik langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyelesaikan proyek terpadu ini menutup kesenjangan antara pemahaman rumus dan keterampilan analisis rekayasa yang siap diterapkan. Latihan: bandingkan hasil desain Anda saat target <code>ζ</code> dinaikkan dari <code>0,5</code> ke <code>0,7</code>.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi pencapaian akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 72 menuju seri desain kontroler Buku 74–76.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji sensitivitas beban dalam laporan proyek akhir.</p>
  </details>
</details>
