<h1>Osilator Van der Pol dan Pendekatan Rata-rata</h1>

<h2>Daftar Bab Buku 27</h2>
<p><strong>Batas Cakupan:</strong> osilator Van der Pol, metode perturbasi kecil, pendekatan rata-rata, serta peralihan menuju getaran terpaksa; teori bifurkasinya menjadi milik Buku 25, teori kekacauannya menjadi milik Buku 26, model mekanika serta sirkuit klasiknya menjadi milik rumpun 09.</p>
<ol>
<li>Bab 1: Gagasan osilator Van der Pol</li>
<li>Bab 2: Bentuk persamaan osilator</li>
<li>Bab 3: Redaman negatif pada simpangan kecil</li>
<li>Bab 4: Redaman positif pada simpangan besar</li>
<li>Bab 5: Kemunculan siklus batas</li>
<li>Bab 6: Membandingkan dengan osilator harmonik</li>
<li>Bab 7: Gagasan metode perturbasi</li>
<li>Bab 8: Pendekatan rata-rata amplitudo</li>
<li>Bab 9: Menentukan amplitudo siklus</li>
<li>Bab 10: Osilator terpaksa</li>
<li>Bab 11: Peralihan menuju kekacauan pada osilator</li>
<li>Bab 12: Tabel hampiran amplitudo</li>
<li>Bab 13: Kesalahan umum pendekatan rata-rata</li>
<li>Bab 14: Latihan bentuk osilator</li>
<li>Bab 15: Latihan amplitudo siklus</li>
<li>Bab 16: Soal cerita getaran rangkaian berdenyut</li>
<li>Bab 17: Menaksir amplitudo akhir</li>
<li>Bab 18: Kajian kasus osilator elektronik</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan osilator Van der Pol</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan osilator Van der Pol sebagai model klasik getaran berdaya-tahan mandiri (self-sustained oscillation) dengan koefisien redaman yang bergantung pada besar simpangan x.</p>
<details>
<summary><h3>A. Redaman bergantung simpangan</h3></summary>
<p><strong>Catatan:</strong> Memahami inti fisik persamaan Van der Pol x'' + mu (x^2 - 1) x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan wilayah redaman negatif (|x| &lt; 1) dari redaman positif (|x| &gt; 1).</p>
<h4>Poin bahasan</h4><p>x'' + mu (x^2 - 1) x' + x = 0, dengan parameter tak linier mu &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Saat simpangan kecil (|x| &lt; 1), sistem memompa energi masuk; saat simpangan besar (|x| &gt; 1), sistem membuang energi keluar.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda koefisien redaman c(x) = mu(x^2 - 1) di tiga titik: x = 0, x = 1, dan x = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 0,5: di x = 0, c(0) = -0,5 (energi bertambah!); di x = 1, c(1) = 0 (netral); di x = 2, c(2) = +1,5 (energi terbuang!). Keseimbangan kedua proses ini menciptakan siklus batas unik stabil! Latihan: Di mana batas simpangan |x| tepat saat redaman berubah tanda? Kunci: Di |x| = 1 (tidak bergantung pada nilai mu &gt; 0).</p>
<h4>Batas Cakupan</h4><p>Mekanisme keseimbangan energi osilator Van der Pol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh kasus numerik laju energi di Subbab B. Sumber: Strogatz (2024), Ch. 7.1 &amp; 7.4.</p>
<h4>Kesalahan umum</h4><p>Mengira koefisien mu(x^2 - 1) selalu bertanda positif seperti peredam viskos biasa.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung laju perubahan energi mekanik E = (1/2)(x^2 + (x')^2) pada x = 0,5 dan x = 2,0 untuk mu = 0,2 dan x' = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara langsung bahwa dE/dt = -mu (x^2 - 1) (x')^2.</p>
<h4>Poin bahasan</h4><p>dE/dt = x x' + x' x'' = -mu (x^2 - 1) (x')^2.</p>
<h4>Definisi &amp; notasi</h4><p>Energi meningkat ketika dE/dt &gt; 0 (|x| &lt; 1) dan menurun ketika dE/dt &lt; 0 (|x| &gt; 1) selama x' != 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan mu, x, dan x' ke rumus -mu(x^2 - 1)(x')^2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,2, x' = 1: di x = 0,5 -&gt; dE/dt = -0,2(0,25 - 1)(1) = +0,15 (energi masuk!). Di x = 2,0 -&gt; dE/dt = -0,2(4 - 1)(1) = -0,60 (energi keluar!). Latihan: Berapa nilai dE/dt saat x = 0, x' = 2, mu = 0,5? Kunci: -0,5(-1)(4) = +2,0 (laju pompa energi tertinggi di dekat titik asal!).</p>
<h4>Batas Cakupan</h4><p>Neraca energi sesaat osilator Van der Pol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda minus di depan mu(x^2 - 1)(x')^2.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat simetri ganjil persamaan Van der Pol terhadap pembalikan tanda (x, x') -&gt; (-x, -x').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa bentuk siklus batas Van der Pol simetris terhadap titik asal (0, 0).</p>
<h4>Poin bahasan</h4><p>Substitusi x -&gt; -x: (-x)'' + mu((-x)^2 - 1)(-x') + (-x) = -[x'' + mu(x^2 - 1)x' + x].</p>
<h4>Definisi &amp; notasi</h4><p>Karena (-x)^2 = x^2 genap, persamaan tetap invarian ketika tanda seluruh lintasan dibalik.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah setiap suku berubah tanda tepat satu kali di bawah x -&gt; -x.</p>
<h4>Contoh &amp; latihan</h4><p>x'' -&gt; -x'', (x^2 - 1)x' -&gt; (x^2 - 1)(-x'), x -&gt; -x. Semua suku berubah tanda negatif -&gt; persamaan tak berubah! Artinya jika (x(t), y(t)) adalah siklus batas, maka (-x(t), -y(t)) juga siklus batas yang sama. Latihan: Apakah suku mu(x^3 - 1)x' tetap simetris terhadap x -&gt; -x? Kunci: Tidak, karena (-x)^3 = -x^3 merusak kesimetrian.</p>
<h4>Batas Cakupan</h4><p>Uji simetri ruang fase Van der Pol.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Strogatz (2024), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Mengira koefisien x^2 ikut berubah tanda menjadi -x^2 saat x diganti -x.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum mengapa osilator Van der Pol menjadi jembatan antara osilator harmonik linier (mu = 0) dan getaran relaksasi (mu &gt;&gt; 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan tiga rezim parameter: mu = 0 (konservatif), 0 &lt; mu &lt;&lt; 1 (hampir sinusoidal), dan mu &gt;&gt; 1 (osilasi relaksasi tajam).</p>
<h4>Poin bahasan</h4><p>mu = 0: x'' + x = 0. mu &lt;&lt; 1: siklus hampir lingkaran r ≈ 2. mu &gt;&gt; 1: siklus tajam seperti gergaji (periode T ≈ (3 - 2 ln 2) mu).</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan bentuk gelombang antara mu kecil dan mu besar sangat mencolok walau sama-sama berupa siklus batas tunggal stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk gelombang x(t) untuk mu = 0,1 dan mu = 10.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,1: gelombang x(t) tampak seperti sinus murni 2 cos(t) dengan periode ~6,28. Pada mu = 10: gelombang melambat datar lalu meloncat curam antar +2 dan -2 dengan periode ≈ (3 - 1,386)(10) = 16,14! Latihan: Berapa taksiran periode osilasi relaksasi saat mu = 20? Kunci: 1,614 x 20 ≈ 32,3 satuan waktu.</p>
<h4>Batas Cakupan</h4><p>Tiga rezim parameter utama osilator Van der Pol.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.5.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus periode 2 pi untuk mu = 10.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih penulisan persamaan Van der Pol sebagai sistem dua persamaan orde satu (x' = y, y' = ...).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mengonversi ODE orde dua ke bentuk ruang fase 2D standar.</p>
<h4>Poin bahasan</h4><p>dx/dt = y; dy/dt = -x - mu (x^2 - 1) y.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk sistem orde satu adalah pintu wajib untuk mencari titik setimbang, Jacobian, dan potret fase.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan y = x', pindahkan semua suku selain x'' ke ruas kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Dari x'' + mu(x^2 - 1)x' + x = 0: x' = y dan y' = -x + mu(1 - x^2)y. Titik setimbang tunggal berada di (x*, y*) = (0, 0). Latihan: Ubah x'' + 0,5(x^2 - 1)x' + 4x = 0 menjadi sistem 2D! Kunci: x' = y; y' = -4x - 0,5(x^2 - 1)y.</p>
<h4>Batas Cakupan</h4><p>Konversi orde dua ke sistem planar 2D.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat memindahkan suku mu(x^2 - 1)y ke ruas kanan.</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sifat titik setimbang (0, 0) untuk 0 &lt; mu &lt; 2 (fokus tak stabil) vs mu &gt;= 2 (simpul tak stabil).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung nilai eigen Jacobian di (0, 0): lambda = (mu +/- sqrt(mu^2 - 4)) / 2.</p>
<h4>Poin bahasan</h4><p>J(0, 0) = [[0, 1], [-1, mu]]; tr J = mu &gt; 0; det J = 1 &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena tr J = mu &gt; 0 dan det J = 1 &gt; 0, titik (0, 0) SELALU tak stabil untuk semua mu &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi diskriminan Delta = mu^2 - 4 untuk mengklasifikasi fokus vs simpul.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,2: Delta = 0,04 - 4 = -3,96 &lt; 0 -&gt; fokus tak stabil (lambda = 0,1 +/- 0,995 i). Pada mu = 3: Delta = 9 - 4 = 5 &gt; 0 -&gt; simpul tak stabil (lambda ≈ 2,62 dan 0,38). Latihan: Pada nilai mu berapa titik (0, 0) tepat berubah dari fokus tak stabil menjadi simpul tak stabil? Kunci: mu = 2 (Delta = 0).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju bentuk persamaan osilator di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju variasi bentuk osilator di Bab 2. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Mengira titik (0, 0) stabil ketika mu sangat kecil (0,01).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Bentuk persamaan osilator</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas berbagai bentuk standar persamaan osilator tak linier (Van der Pol, Lienard, dan Rayleigh) serta transformasi skalanya.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kesetaraan antara persamaan Lienard x'' + f(x) x' + g(x) = 0 dan osilator Van der Pol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali fungsi f(x) dan g(x) untuk menguji teorema keberadaan siklus batas Lienard.</p>
<h4>Poin bahasan</h4><p>Lienard: x'' + f(x) x' + g(x) = 0; Van der Pol: f(x) = mu(x^2 - 1), g(x) = x.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Van der Pol, F(x) = integral f(x) dx = mu(x^3/3 - x) adalah fungsi ganjil dengan tepat satu akar positif di x = sqrt(3).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan koefisien x' dan x terhadap pola baku Lienard.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Van der Pol: f(x) = mu(x^2 - 1) (genap!), g(x) = x (ganjil, xg(x) &gt; 0 untuk x != 0!), dan F(x) = mu(x^3/3 - x) negatif di (0, sqrt(3)) lalu naik ke +inf. Seluruh syarat Teorema Lienard terpenuhi sehingga tepat ada 1 siklus batas stabil unik! Latihan: Hitung akar positif F(x) = 0 untuk mu = 1! Kunci: x^3/3 - x = 0 -&gt; x = sqrt(3) ≈ 1,732.</p>
<h4>Batas Cakupan</h4><p>Aplikasi Teorema Lienard pada Van der Pol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Mengira akar positif F(x) = 0 sama dengan akar f(x) = 0 (x = 1).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hubungan langsung antara osilator Rayleigh (u'' + mu((u')^3/3 - u') + u = 0) dan Van der Pol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Van der Pol hanya dengan mendiferensialkan persamaan Rayleigh terhadap t.</p>
<h4>Poin bahasan</h4><p>Rayleigh: u'' + mu((u')^3/3 - u') + u = 0; tetapkan x = u'.</p>
<h4>Definisi &amp; notasi</h4><p>Diferensiasi mengubah suku kubik kecepatan (u')^3/3 menjadi suku kuadratik x^2 x' khas Van der Pol.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan seluruh persamaan Rayleigh terhadap t lalu ganti u' dengan x.</p>
<h4>Contoh &amp; latihan</h4><p>d/dt [u'' + mu((u')^3/3 - u') + u] = u''' + mu((u')^2 - 1) u'' + u' = 0. Ganti u' = x: x'' + mu(x^2 - 1) x' + x = 0 (identik tepat!). Latihan: Apakah suku kecepatan pada Rayleigh bergantung pada u atau u'? Kunci: Hanya pada kecepatan u'.</p>
<h4>Batas Cakupan</h4><p>Transformasi Rayleigh ke Van der Pol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan turunan rantai u'' saat menurunkan (u')^3/3.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keunggulan penulisan dalam koordinat Lienard (x, w) dengan w = x' + F(x) saat menganalisis mu besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bagaimana perubahan peubah membuat analisis osilasi relaksasi menjadi geometris dan jernih.</p>
<h4>Poin bahasan</h4><p>dx/dt = w - F(x); dw/dt = -x, dengan F(x) = mu(x^3/3 - x).</p>
<h4>Definisi &amp; notasi</h4><p>Pada bidang (x, w), kurva nol-klin w = F(x) adalah kurva kubik berbentuk huruf N.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi w = x' + F(x) dan turunkan dw/dt = x'' + f(x)x' = -x.</p>
<h4>Contoh &amp; latihan</h4><p>Dari x' = w - F(x) dan w' = -x, lintasan untuk mu besar merayap lambat di sepanjang dua cabang luar kurva kubik F(x) lalu melompat horizontal secepat kilat di titik balik x = +/- 1! Latihan: Di mana titik maksimum dan minimum lokal kurva F(x) = x^3/3 - x? Kunci: F'(x) = x^2 - 1 = 0 -&gt; x = -1 (maks F = +2/3) dan x = +1 (min F = -2/3).</p>
<h4>Batas Cakupan</h4><p>Geometri bidang Lienard (x, w).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.5.</p>
<h4>Kesalahan umum</h4><p>Menggambar kurva kubik F(x) = x^3/3 - x tanpa menandai titik balik di x = +/- 1.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tiga bentuk ekuivalen: Orde Dua | Sistem Planar (x, y) | Koordinat Lienard (x, w).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta konversi cepat antar-representasi osilator Van der Pol.</p>
<h4>Poin bahasan</h4><p>Tiga representasi standar.</p>
<h4>Definisi &amp; notasi</h4><p>Pemilihan representasi bergantung tujuan: perturbasi memakai orde dua, Jacobian memakai (x, y), relaksasi memakai (x, w).</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan rumus transformasi penghubung di antara ketiga baris.</p>
<h4>Contoh &amp; latihan</h4><p>Orde dua: x'' + mu(x^2-1)x' + x = 0. Planar (y=x'): x'=y, y'=-x-mu(x^2-1)y. Lienard (w=x'+F(x)): x'=w-F(x), w'=-x. Latihan: Bentuk mana yang paling mudah dipakai untuk menghitung periode osilasi relaksasi mu &gt;&gt; 1? Kunci: Koordinat Lienard (x, w).</p>
<h4>Batas Cakupan</h4><p>Tabel tiga representasi Van der Pol.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Strogatz (2024), Ch. 7.4-7.5.</p>
<h4>Kesalahan umum</h4><p>Mencampur y = x' dengan w = x' + F(x).</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara menormalkan persamaan osilator fisik x'' + eps (x^2/a^2 - 1) x' + omega_0^2 x = 0 ke bentuk tak berdimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan ulang skala waktu tau = omega_0 t dan simpangan u = x / a.</p>
<h4>Poin bahasan</h4><p>Substitusi tau = omega_0 t dan u = x/a menghasilkan d^2u/dtau^2 + (eps/omega_0)(u^2 - 1) du/dtau + u = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter kecil tak berdimensi sejati adalah mu = eps / omega_0 (bukan eps semata!).</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi seluruh persamaan dengan a * omega_0^2 setelah mengubah turunan terhadap t menjadi turunan terhadap tau.</p>
<h4>Contoh &amp; latihan</h4><p>Jika eps = 0,4 dan omega_0 = 4 rad/s: parameter tak berdimensi mu = 0,4 / 4 = 0,10 (sangat kecil -&gt; perturbasi sah!). Latihan: Bila eps = 0,4 tetapi omega_0 = 0,1 rad/s, berapa mu dan sahkah perturbasi kecil? Kunci: mu = 0,4 / 0,1 = 4,0 (TIDAK kecil -&gt; perturbasi gagal!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju redaman negatif simpangan kecil di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju analisis redaman negatif simpangan kecil di Bab 3. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Melihat eps = 0,4 lalu langsung mengira parameter kecil tanpa membaginya dengan omega_0.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Redaman negatif pada simpangan kecil</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menganalisis perilaku dekat titik asal (|x| &lt;&lt; 1) tempat suku nonlinier x^2 dapat diabaikan sehingga osilator menyerupai getaran terpompa eksponensial.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Melinearisasi Van der Pol di dekat x = 0 menjadi x'' - mu x' + x = 0 untuk mu = 0,2 dan menghitung laju pertumbuhan amplitudo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan karakteristik lambda^2 - mu lambda + 1 = 0.</p>
<h4>Poin bahasan</h4><p>lambda = mu/2 +/- i sqrt(1 - mu^2/4); amplitudo tumbuh sebanding e^{(mu/2) t}.</p>
<h4>Definisi &amp; notasi</h4><p>Selama |x| &lt;&lt; 1, setiap kali waktu bertambah 2/mu, amplitudo membesar sekitar faktor e ≈ 2,718.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan mu = 0,2 ke rumus bagian riil dan bagian imajiner nilai eigen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 0,2: bagian riil alpha = 0,10; bagian imajiner omega = sqrt(1 - 0,01) = 0,995 rad/s. Jadi x(t) ≈ A_0 e^{0,10 t} cos(0,995 t)! Dari A_0 = 0,05, setelah t = 10 satuan waktu amplitudo naik menjadi 0,05 * e^1 ≈ 0,136! Latihan: Kira-kira kapan amplitudo awal 0,05 tumbuh menjadi 0,50 (10x)? Kunci: 0,10 t = ln(10) -&gt; t ≈ 23,0 satuan waktu.</p>
<h4>Batas Cakupan</h4><p>Linearisasi dan laju pompa energi di dekat titik asal.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil di Subbab B. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan faktor 1/2 sehingga menulis pertumbuhan sebagai e^{mu t} alih-alih e^{(mu/2) t}.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio amplitudo antar dua puncak berurutan (faktor pengali e^{alpha T}) pada mu = 0,2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung faktor penguatan satu siklus tanpa memecahkan seluruh ODE.</p>
<h4>Poin bahasan</h4><p>T ≈ 2 pi / omega; rasio puncak = A_{k+1} / A_k = e^{(mu/2) T} ≈ e^{pi mu}.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk mu = 0,2, setiap satu putaran penuh memperbesar simpangan sebesar e^{0,2 pi} ≈ 1,874 kali lipat!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pi * mu lalu ambil eksponensialnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan mu = 0,2: pi * 0,2 = 0,6283 -&gt; e^{0,6283} ≈ 1,874! Artinya bila puncak pertama 0,050, puncak berikutnya ≈ 0,094 (masih dalam zona |x| &lt; 1). Latihan: Berapa rasio penguatan per siklus jika mu = 0,05 (sangat lemah)? Kunci: e^{0,05 pi} = e^{0,157} ≈ 1,170 (naik 17% per siklus).</p>
<h4>Batas Cakupan</h4><p>Faktor amplifikasi satu putaran di dekat titik asal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung amplifikasi menggunakan e^{2 pi mu} alih-alih e^{pi mu}.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan batas berlakunya hampiran linier: begitu amplitudo mendekati 1, suku mu x^2 x' tidak lagi boleh diabaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan waktu transisi dari rezim pertumbuhan linier menuju kejenuhan siklus batas.</p>
<h4>Poin bahasan</h4><p>Hampiran linier sah hanya selama x^2 &lt;&lt; 1 (misal |x| &lt; 0,3).</p>
<h4>Definisi &amp; notasi</h4><p>Begitu amplitudo mendekati 1, laju pertumbuhan melambat tajam lalu berhenti di siklus batas r* ≈ 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung waktu mencapai |x| = 0,5 dari kondisi awal kecil x(0) = 0,05.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,2, x(0) = 0,05 mencapai 0,5 sekitar t ≈ 23 satuan waktu. Setelah melewati x = 1, hampiran linier memprediksi ledakan tak terbatas padahal kenyataannya kurva mendatar di amplitudo 2! Latihan: Mengapa sistem Van der Pol disebut memiliki 'pengaturan diri' (self-limiting)? Kunci: Karena redaman berubah tanda otomatis dari negatif ke positif saat |x| melewati 1.</p>
<h4>Batas Cakupan</h4><p>Batas validitas pendekatan linier di dekat asal.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan solusi e^{0,1 t} cos(t) untuk memprediksi simpangan di t = 100.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan perilaku dekat asal untuk mu = 0,05; 0,2; dan 0,5 (nilai alpha, omega, rasio puncak/siklus).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel pembanding pengaruh besar mu terhadap kecepatan lepas dari titik asal.</p>
<h4>Poin bahasan</h4><p>Tiga baris perbandingan parameter mu.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel memperlihatkan langsung bahwa frekuensi omega nyaris tidak berubah (≈ 1) selama mu kecil, sementara alpha naik linier.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung alpha = mu/2, omega = sqrt(1 - mu^2/4), dan exp(pi mu) untuk ketiga mu.</p>
<h4>Contoh &amp; latihan</h4><p>mu=0,05: alpha=0,025, omega=0,9997, rasio=1,17. mu=0,20: alpha=0,100, omega=0,9950, rasio=1,87. mu=0,50: alpha=0,250, omega=0,9682, rasio=4,81. Latihan: Mengapa omega hanya turun sekitar 3% meski mu sudah dinaikkan 10x dari 0,05 ke 0,5? Kunci: Karena koreksi omega bersifat orde dua (mu^2/8).</p>
<h4>Batas Cakupan</h4><p>Tabel parameter dekat asal untuk tiga nilai mu.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan frekuensi berubah linier terhadap mu.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan laju pertumbuhan dekat asal untuk osilator modifikasi x'' + mu (x^2 - 4) x' + 9x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menggeneralisasi nilai ambang dan eigen dari bentuk baku.</p>
<h4>Poin bahasan</h4><p>Linearisasi di x = 0: x'' - 4 mu x' + 9x = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Ambang redaman berubah dari |x| = 1 menjadi |x| = 2, dan frekuensi alami berubah dari 1 menjadi 3 rad/s.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan nilai eigen dari lambda^2 - 4 mu lambda + 9 = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 0,1: x'' - 0,4 x' + 9x = 0 -&gt; lambda = 0,2 +/- i sqrt(9 - 0,04) = 0,2 +/- 2,993 i! Jadi alpha = 0,2 dan omega ≈ 3 rad/s. Latihan: Pada simpangan |x| berapa redaman berubah dari negatif ke positif? Kunci: x^2 - 4 = 0 -&gt; |x| = 2.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju redaman positif simpangan besar di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju analisis redaman positif simpangan besar di Bab 4. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien 4 ke suku -4 mu x'.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Redaman positif pada simpangan besar</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menganalisis dinamika saat simpangan melampaui |x| &gt; 1 di mana redaman positif kuat membuang energi dan menarik lintasan besar kembali ke siklus batas.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung koefisien redaman efektif c(x) = mu(x^2 - 1) dan laju peluruhan energi saat x = 3 dan x = 5 untuk mu = 0,2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat pertumbuhan kuadratik efek pengereman pada simpangan besar.</p>
<h4>Poin bahasan</h4><p>c(x) = mu(x^2 - 1); dE/dt = -mu(x^2 - 1)(x')^2.</p>
<h4>Definisi &amp; notasi</h4><p>Karena bergantung pada x^2, pengereman di x = 5 adalah delapan kali lebih kuat daripada di x = 2!</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi c(x) dan bandingkan terhadap nilai c(2) = 0,6.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 0,2: c(2) = 0,6; c(3) = 0,2(8) = 1,6; c(5) = 0,2(24) = 4,8 (8x lipat c(2)!). Akibatnya, kondisi awal sangat besar seperti x(0) = 10 segera meluruh cepat mendekati amplitudo siklus batas 2! Latihan: Berapa perbandingan pengereman c(4) terhadap c(2)? Kunci: (16 - 1)/(4 - 1) = 15/3 = 5 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Pertumbuhan kuadratik efek disipasi di simpangan besar.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Mengira pengereman naik secara linier terhadap x.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa perubahan energi rata-rata satu putaran &lt;dE/dt&gt; bernilai negatif untuk setiap lingkaran berjari-jari R &gt; 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan secara analitik bahwa lingkaran berjari-jari R &gt; 2 pasti menyusut ke dalam.</p>
<h4>Poin bahasan</h4><p>Dengan x = R cos(t), x' = -R sin(t): rata-rata &lt;dE/dt&gt; = -mu R^2 [(R^2/8) - (1/2)].</p>
<h4>Definisi &amp; notasi</h4><p>Tanda &lt;dE/dt&gt; berubah tepat di R^2/8 = 1/2 -&gt; R^2 = 4 -&gt; R = 2!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji nilai &lt;(dE/dt)&gt; untuk R = 1, R = 2, dan R = 4 dengan mu = 0,2.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan mu = 0,2: R = 1 -&gt; -0,2(1)(1/8 - 1/2) = +0,075 &gt; 0 (mengembang!). R = 2 -&gt; -0,2(4)(4/8 - 1/2) = 0 (seimbang di siklus batas!). R = 4 -&gt; -0,2(16)(16/8 - 1/2) = -4,8 &lt; 0 (menyusut tajam!). Latihan: Berapa rata-rata &lt;dE/dt&gt; saat R = 3, mu = 0,2? Kunci: -0,2(9)(9/8 - 1/2) = -1,8(0,625) = -1,125 &lt; 0.</p>
<h4>Batas Cakupan</h4><p>Bukti energi rata-rata stabilitas global siklus batas R = 2.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan siklus batas terjadi di R = 1 karena c(1) = 0 (padahal separuh siklus berada di |x| &lt; 1!).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan mengapa jari-jari siklus batas adalah R = 2, bukan R = 1: selama satu putaran penuh, energi yang dibuang di |x| &gt; 1 baru seimbang dengan energi yang masuk di |x| &lt; 1 saat amplitudo mencapai 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai intuisi fisis paling penting pada osilator Van der Pol.</p>
<h4>Poin bahasan</h4><p>Rata-rata cos^2(t) sin^2(t) = 1/8; rata-rata sin^2(t) = 1/2.</p>
<h4>Definisi &amp; notasi</h4><p>Jika R = 1, lintasan hanya menyentuh x = +/- 1 sesaat dan menghabiskan hampir seluruh waktunya di zona redaman negatif sehingga terus mengembang.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan proporsi waktu yang dihabiskan di |x| &lt; 1 saat R = 1 vs R = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada R = 1: 100% waktu di |x| &lt; 1 (energi terus naik!). Pada R = 2: 2 cos(t) = +/- 1 terjadi di t = pi/3, sehingga lintasan menghabiskan tepat 1/3 waktu di |x| &lt; 1 dan 2/3 waktu di |x| &gt; 1! Latihan: Mengapa perlu 2/3 waktu di luar namun energi tetap impas? Kunci: Karena di |x| &gt; 1 kecepatan x' = -R sin(t) juga sedang besar saat melintas dekat 1.</p>
<h4>Batas Cakupan</h4><p>Intuisi fisis mengapa amplitudo siklus batas R = 2.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menebak amplitudo siklus batas sama dengan akar batas redaman x = 1.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tanda &lt;dE/dt&gt; di tiga zona jari-jari (R &lt; 2, R = 2, R &gt; 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca merangkum struktur tarikan global siklus batas dalam tiga baris jelas.</p>
<h4>Poin bahasan</h4><p>R &lt; 2: &lt;dE/dt&gt; &gt; 0 (memuai). R = 2: &lt;dE/dt&gt; = 0 (siklus batas). R &gt; 2: &lt;dE/dt&gt; &lt; 0 (menyusut).</p>
<h4>Definisi &amp; notasi</h4><p>Pola tanda (+, 0, -) ini merupakan bukti fisik langsung bahwa siklus batas stabil secara asimtotik.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai numerik uji untuk R = 1, 2, dan 4 dengan mu = 0,2.</p>
<h4>Contoh &amp; latihan</h4><p>R=1 -&gt; +0,075; R=2 -&gt; 0,000; R=4 -&gt; -4,800. Latihan: Apa yang terjadi jika tanda koefisien redaman dibalik menjadi x'' - mu(x^2 - 1)x' + x = 0? Kunci: Tanda menjadi (-, 0, +), sehingga R = 2 berubah menjadi siklus batas TAK STABIL!</p>
<h4>Batas Cakupan</h4><p>Tabel tanda perubahan energi rata-rata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa kedua sisi (R &lt; 2 dan R &gt; 2) saat menentukan kestabilan siklus.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan rata-rata &lt;dE/dt&gt; pada osilator termodifikasi x'' + mu(x^2 - 4)x' + x = 0 untuk menemukan jari-jari R*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas rata-rata &lt;(x^2 - a^2)(x')^2&gt; = 0.</p>
<h4>Poin bahasan</h4><p>R^2 / 8 - a^2 / 2 = 0 -&gt; R* = 2a.</p>
<h4>Definisi &amp; notasi</h4><p>Jari-jari siklus batas selalu tepat dua kali batas perubahan tanda redaman a!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan a = 2 ke rumus R* = 2a dan uji di R = 3 vs R = 5.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x^2 - 4 (a = 2): R* = 2(2) = 4! Uji R = 3: 9/8 - 2 = -0,875 -&gt; &lt;dE/dt&gt; &gt; 0 (memuai). Uji R = 5: 25/8 - 2 = +1,125 -&gt; &lt;dE/dt&gt; &lt; 0 (menyusut). Latihan: Berapa amplitudo siklus batas bila persamaan memiliki suku (x^2 - 9)x'? Kunci: a = 3 -&gt; R* = 6!</p>
<h4>Batas Cakupan</h4><p>Generalisasi rumus amplitudo R* = 2a.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menjawab R* = 4 untuk (x^2 - 9)x'.</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa syarat &lt;dE/dt&gt; ≈ 0 mengasumsikan R(t) berubah sangat lambat selama satu periode (mu &lt;&lt; 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyadari mengapa rumus R* = 2 hanya akurat secara lingkaran saat mu kecil.</p>
<h4>Poin bahasan</h4><p>Syarat rata-rata: mu &lt;&lt; 1 (perubahan R per siklus dR &lt;&lt; R).</p>
<h4>Definisi &amp; notasi</h4><p>Saat mu = 10, bentuk gelombang bukan lagi cos(t) melainkan lompatan tajam, meski amplitudo puncaknya kebetulan masih dekat ~2,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa besarnya rasio mu * R^2 / 8 terhadap 1 pada mu = 0,1 vs mu = 5.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,1, perubahan energi per siklus relatif terhadap total energi E = R^2/2 adalah sekitar 0,1 pi ≈ 31% (masih kecil di dekat R=2). Pada mu = 5, hampiran lingkaran cos(t) runtuh total. Latihan: Mengapa amplitudo puncak Van der Pol untuk mu besar tetap dekat 2? Kunci: Karena pada koordinat Lienard cabang kubik F(x) = x^3/3 - x memiliki nilai balik +/- 2/3 yang memotong kembali kurva di x = +/- 2!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju kemunculan siklus batas di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju potret fase kemunculan siklus batas di Bab 5. Sumber: Strogatz (2024), Ch. 7.5-7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira bentuk lintasan (x, y) tetap lingkaran R = 2 saat mu = 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Kemunculan siklus batas</h2></summary>
<p><strong>Catatan:</strong> Bab 5 menyatukan perilaku dekat asal (memuai) dan jauh dari asal (menyusut) untuk menjelaskan lahirnya siklus batas tunggal stabil menggunakan teorema Poincare-Bendixson.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membangun daerah jebakan (trapping region) berbentuk cincin (annulus) antara jari-jari dalam r_1 = 0,1 dan jari-jari luar r_2 = 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa semua lintasan yang masuk cincin tidak pernah bisa keluar lagi.</p>
<h4>Poin bahasan</h4><p>Tidak ada titik setimbang di dalam cincin 0,1 &lt;= r &lt;= 5 karena satu-satunya titik setimbang adalah (0, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Berdasarkan Teorema Poincare-Bendixson, cincin tertutup tanpa titik setimbang wajib memuat minimal satu siklus batas!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda aliran radial dr/dt di lingkaran dalam (menuju luar) dan di lingkaran luar (menuju dalam).</p>
<h4>Contoh &amp; latihan</h4><p>Di r = 0,1: redaman negatif mendorong energi naik sehingga aliran menembus keluar cincin. Di r = 5: redaman positif kuat membuang energi sehingga aliran masuk ke dalam cincin. Tidak ada titik setimbang di antaranya -&gt; wajib ada siklus batas! Latihan: Mengapa titik (0, 0) harus dilubangi keluar dari daerah jebakan? Kunci: Karena (0, 0) adalah titik setimbang sehingga melanggar syarat bebas titik setimbang Poincare-Bendixson.</p>
<h4>Batas Cakupan</h4><p>Konstruksi cincin Poincare-Bendixson untuk Van der Pol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan cakram penuh (termasuk titik asal) saat mengutip Poincare-Bendixson.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keunikan siklus batas Van der Pol sehingga tidak mungkin ada dua siklus batas berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan keberadaan (Poincare-Bendixson) dari keunikan (Teorema Lienard).</p>
<h4>Poin bahasan</h4><p>Teorema Poincare-Bendixson menjamin &gt;= 1 siklus batas; Teorema Lienard menjamin tepat 1 siklus batas stabil.</p>
<h4>Definisi &amp; notasi</h4><p>Jika suatu sistem memiliki dua siklus batas konsentris tanpa titik setimbang lain, kestabilannya harus berselang-seling.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa seluruh 5 syarat Teorema Lienard pada f(x) = mu(x^2 - 1), g(x) = x.</p>
<h4>Contoh &amp; latihan</h4><p>Lima syarat Lienard: (1) f, g mulus; (2) g ganjil dan g(x) &gt; 0 untuk x &gt; 0; (3) f genap; (4) F(x) ganjil punya tepat satu akar positif a = sqrt(3); (5) F(x) naik monoton ke +inf untuk x &gt; a. Semua 5 terpenuhi -&gt; siklus batas unik! Latihan: Syarat mana yang gagal bila g(x) = x^2? Kunci: Syarat (2) gagal karena x^2 bukan fungsi ganjil.</p>
<h4>Batas Cakupan</h4><p>Verifikasi keberadaan dan keunikan siklus batas.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Mengira Poincare-Bendixson sendiri sudah membuktikan siklus batas bersifat tunggal.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan independensi amplitudo siklus batas terhadap kondisi awal x(0), y(0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan osilator harmonik (amplitudo bergantung energi awal) dari Van der Pol (amplitudo selalu menuju 2).</p>
<h4>Poin bahasan</h4><p>Selama (x(0), y(0)) != (0, 0), semua lintasan berujung pada satu siklus batas yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat penarik global ini membuat osilator Van der Pol sangat cocok memodelkan jam, detak jantung, dan osilator radio.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil akhir t -&gt; inf untuk x(0) = 0,01 vs x(0) = 10.</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator Van der Pol (mu = 0,2): baik dimulai dari x(0) = 0,01 maupun x(0) = 10, keduanya akhirnya berosilasi dengan amplitudo sama persis ≈ 2,0! Latihan: Apa satu-satunya kondisi awal yang tidak pernah sampai ke siklus batas? Kunci: Tepat di titik setimbang tak stabil (0, 0) (secara teoritis tanpa gangguan).</p>
<h4>Batas Cakupan</h4><p>Sifat self-starting dan amplitudo baku siklus batas.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Mengira menggandakan kondisi awal x(0) akan menggandakan amplitudo akhir siklus batas.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan siklus batas: Kondisi Awal Uji | Perilaku Transien | Amplitudo Akhir | Periode Hampiran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan bukti konvergensi dari dalam maupun dari luar siklus.</p>
<h4>Poin bahasan</h4><p>Empat kolom catatan uji siklus batas.</p>
<h4>Definisi &amp; notasi</h4><p>Uji minimal satu titik di dalam (r &lt; 2) dan satu titik di luar (r &gt; 2) membuktikan sifat penarik dua sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi tiga baris: (0, 0), (0,1; 0), dan (5, 0) pada mu = 0,2.</p>
<h4>Contoh &amp; latihan</h4><p>(0, 0): diam (tak stabil). (0,1; 0): memutar membesar menuju R ≈ 2, T ≈ 6,3. (5, 0): memutar mengecil menuju R ≈ 2, T ≈ 6,3. Latihan: Apa tanda turunan radial dr/dR tepat di R = 2? Kunci: Negatif (dr/dR &lt; 0), menandakan kestabilan asimtotik.</p>
<h4>Batas Cakupan</h4><p>Format catatan uji dua sisi siklus batas.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji satu titik di dalam siklus tanpa menguji titik dari luar.</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelangsungan lahirnya siklus batas saat mu bergeser melintasi 0 dari negatif ke positif (bifurkasi Hopf!).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghubungkan Van der Pol dengan materi Buku 25: mu = 0 adalah bifurkasi Hopf yang sangat khusus (berubah dari fokus stabil -&gt; pusat -&gt; fokus tak stabil + siklus batas).</p>
<h4>Poin bahasan</h4><p>mu &lt; 0: siklus batas tak stabil di R = 2, (0, 0) fokus stabil. mu &gt; 0: siklus batas stabil di R = 2, (0, 0) fokus tak stabil.</p>
<h4>Definisi &amp; notasi</h4><p>Berbeda dengan Hopf standar yang amplitudonya sqrt(mu), pada Van der Pol jari-jari R ≈ 2 langsung ada untuk setiap mu &gt; 0 sekecil apa pun!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda koefisien redaman di mu = -0,1 vs mu = +0,1.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mu = 0,01 (sangat kecil positif), amplitudo siklus batas tetap ≈ 2,00 (bukan 0,1!), hanya saja waktu yang dibutuhkan untuk mencapainya sangat lama (skala 1/mu = 100)! Latihan: Berapa kira-kira waktu transien untuk mu = 0,02 dibanding mu = 0,2? Kunci: Sekitar 10 kali lebih lama.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju perbandingan dengan osilator harmonik di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju perbandingan kontras terhadap osilator harmonik di Bab 6. Sumber: Strogatz (2024), Ch. 7.6 &amp; 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo siklus batas Van der Pol menyusut ke nol saat mu -&gt; 0+.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Membandingkan dengan osilator harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membandingkan osilator harmonik linier (x'' + x = 0) dengan osilator Van der Pol (mu kecil) untuk mempertegas peran suku tak linier mu(x^2 - 1)x'.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan potret fase, kekekalan energi, dan ketergantungan kondisi awal antara x'' + x = 0 dan x'' + 0,1(x^2 - 1)x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebut tepat empat perbedaan fundamental antara sistem konservatif linier dan siklus batas tak linier.</p>
<h4>Poin bahasan</h4><p>Harmonik: x(t) = R_0 cos(t + phi), kontinu keluarga lingkaran. Van der Pol: satu siklus batas terisolasi R* ≈ 2.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkaran-lingkaran harmonik tidak terisolasi (terganggu sedikit langsung pindah lingkaran); siklus batas Van der Pol terisolasi dan stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun perbandingan di empat baris: (1) titik asal; (2) energi; (3) amplitudo akhir; (4) kekokohan struktural.</p>
<h4>Contoh &amp; latihan</h4><p>Dari x(0) = 1, y(0) = 0: harmonik selamanya berputar di lingkaran R = 1; Van der Pol perlahan membesar dari R = 1 hingga terkunci di siklus batas R ≈ 2! Latihan: Apa yang terjadi jika kedua sistem mendapat dorongan kecil memperbesar kecepatan? Kunci: Harmonik berpindah permanen ke lingkaran lebih besar; Van der Pol kembali ke siklus R ≈ 2.</p>
<h4>Batas Cakupan</h4><p>Empat perbedaan inti harmonik vs Van der Pol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menyebut keluarga lingkaran osilator harmonik sebagai sekumpulan siklus batas.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi koreksi frekuensi orde dua (pergeseran frekuensi Stokes/Poincare) pada Van der Pol terhadap omega = 1 harmonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengetahui bahwa pada orde pertama mu, frekuensi Van der Pol masih tepat 1; koreksi baru muncul di mu^2.</p>
<h4>Poin bahasan</h4><p>omega_VdP ≈ 1 - mu^2 / 16 + O(mu^4).</p>
<h4>Definisi &amp; notasi</h4><p>Karena koreksi sebanding -mu^2/16, periode sedikit lebih panjang dari 2 pi seiring naiknya mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung omega_VdP dan T_VdP ≈ 2 pi / omega_VdP untuk mu = 0,4 dan mu = 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,4: omega ≈ 1 - 0,16/16 = 0,990 rad/s (hanya turun 1%!) -&gt; T ≈ 6,347. Pada mu = 1,0: omega ≈ 1 - 1/16 = 0,9375 rad/s -&gt; T ≈ 6,70 (nilai numerik eksak 6,663!). Latihan: Mengapa hampiran orde pertama gagal mendeteksi pergeseran periode ini? Kunci: Karena tidak ada suku linier mu di dalam ekspansi omega.</p>
<h4>Batas Cakupan</h4><p>Koreksi frekuensi orde dua Van der Pol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira periode Van der Pol naik linier sebanding mu saat mu kecil.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan kapan osilator harmonik x(t) = A cos(t) boleh dipakai sebagai solusi awal (orde nol) untuk Van der Pol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan solusi jangka pendek (harmonik akurat untuk t &lt;&lt; 1/mu) dari jangka panjang (wajib pakai metode rata-rata).</p>
<h4>Poin bahasan</h4><p>Untuk mu = 0,05, dalam 1 siklus (t ≈ 6,28) solusi Van der Pol hampir tak terbedakan dari harmonik.</p>
<h4>Definisi &amp; notasi</h4><p>Namun setelah t ≈ 20-40, akumulasi suku mu kecil menyebabkan amplitudo menyimpang jauh dari nilai awal R_0!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu siklus T = 6,28 terhadap skala waktu lambat tau = 1 / mu.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mu = 0,02: tau = 50 (hampir 8 siklus penuh!). Oleh karena itu dalam 1 siklus kita dapat menganggap amplitudo R konstan, tetapi untuk memprediksi t ~ 50 kita wajib memakai metode dua skala waktu atau rata-rata! Latihan: Jika mu = 0,5, masih sahkah menganggap R konstan selama 1 siklus penuh? Kunci: Tidak, karena skala lambat tau = 2 lebih pendek daripada periode T ≈ 6,28.</p>
<h4>Batas Cakupan</h4><p>Konsep dua skala waktu (t cepat dan mu*t lambat).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan akumulasi galat suku mu pada waktu panjang t ~ 1/mu.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel perbandingan sifat untuk mu = 0 (harmonik) vs mu = 0,2 (Van der Pol) vs mu = 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki rujukan perbandingan kuantitatif langsung antar-rezim mu.</p>
<h4>Poin bahasan</h4><p>Kolom: mu | Jenis Asal | Amplitudo | Frekuensi Hampiran | Periode Hampiran.</p>
<h4>Definisi &amp; notasi</h4><p>Melihat keempat metrik berdampingan menampakkan dengan jelas sifat transisi tak linier.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi ketiga baris menggunakan rumus R* = 2 dan omega ≈ 1 - mu^2/16.</p>
<h4>Contoh &amp; latihan</h4><p>mu=0: pusat | bebas R_0 | 1,0000 | 6,283. mu=0,2: fokus tak stabil | ~2,00 | 0,9975 | 6,299. mu=1,0: fokus tak stabil | ~2,01 | 0,9375 | 6,702 (eksak 6,663). Latihan: Seberapa kecil selisih persen periode rumus mu^2/16 terhadap nilai eksak di mu = 1,0? Kunci: (6,702 - 6,663) / 6,663 ≈ 0,58% saja!</p>
<h4>Batas Cakupan</h4><p>Tabel perbandingan harmonik vs Van der Pol.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus T ≈ 2 pi / (1 - mu^2/16) untuk mu = 4 (gagal karena 1 - 16/16 = 0!).</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai mu = 0,4 pada persamaan x'' + 0,4(x^2 - 1)x' + x = 0 terhadap solusi harmonik dari x(0) = 1, x'(0) = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa pada t = 0 percepatan dan bentuk awal identik, lalu mulai berbeda lewat suku redaman.</p>
<h4>Poin bahasan</h4><p>x''(0) = -x(0) - 0,4(1^2 - 1)(0) = -1.</p>
<h4>Definisi &amp; notasi</h4><p>Tepat di (1, 0), nilai x'' = -1 sama persis dengan osilator harmonik!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x''(0) untuk dua titik awal: (1, 0) dan (0, 2).</p>
<h4>Contoh &amp; latihan</h4><p>Di (0, 2): harmonik memberi x'' = 0, sedangkan Van der Pol memberi x'' = -0 - 0,4(0 - 1)(2) = +0,8 (energi sedang dipompa kencang!). Latihan: Berapa x'' pada (2, 1) untuk Van der Pol mu = 0,4? Kunci: -2 - 0,4(4 - 1)(1) = -2 - 1,2 = -3,2 (pengereman sangat kuat!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju gagasan metode perturbasi di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju metode perturbasi parameter kecil di Bab 7. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira kedua osilator memiliki percepatan berbeda di semua titik ruang fase.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Gagasan metode perturbasi</h2></summary>
<p><strong>Catatan:</strong> Bab 7 memperkenalkan metode perturbasi reguler (ekspansi deret pangkat dalam epsilon) beserta kegagalannya akibat munculnya suku sekuler (secular term) t sin(t).</p>
<details>
<summary><h3>A. Parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Menyusun ekspansi deret pangkat x(t; eps) = x_0(t) + eps x_1(t) + eps^2 x_2(t) + ... untuk persamaan osilator berparameter kecil eps &lt;&lt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelompokkan suku menurut pangkat eps^0, eps^1, dan eps^2.</p>
<h4>Poin bahasan</h4><p>x'' + x + eps h(x, x') = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Masalah orde nol (eps^0) selalu berupa osilator harmonik murni x_0'' + x_0 = 0 yang mudah dipecahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi deret x(t) ke ODE, jabarkan hingga orde eps^1, lalu samakan koefisien tiap pangkat eps dengan nol.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Van der Pol x'' + x + eps(x^2 - 1)x' = 0: orde eps^0 -&gt; x_0'' + x_0 = 0; orde eps^1 -&gt; x_1'' + x_1 = -(x_0^2 - 1) x_0'! Latihan: Apa syarat awal untuk x_1(0) dan x_1'(0) bila syarat awal penuh sudah dipikul oleh x_0(0) = a, x_0'(0) = 0? Kunci: x_1(0) = 0 dan x_1'(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Prosedur ekspansi perturbasi reguler orde nol dan satu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju contoh munculnya suku sekuler di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa menyamakan syarat awal x_1(0) = x_1'(0) = 0.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung ruas kanan orde eps^1 untuk Van der Pol dengan x_0(t) = a cos(t) dan mengidentifikasi suku resonansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai identitas trigonometri cos^2(t) sin(t) = (1/4)(sin t + sin 3t).</p>
<h4>Poin bahasan</h4><p>-(x_0^2 - 1) x_0' = a(a^2 cos^2 t - 1) sin t = a(a^2/4 - 1) sin t + (a^3/4) sin(3t).</p>
<h4>Definisi &amp; notasi</h4><p>Suku pertama berfrekuensi 1 (tepat sama dengan frekuensi alami!) sehingga bertindak sebagai gaya paksa resonansi!</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai koefisien di depan sin(t): a(a^2/4 - 1). Nilai ini menciptakan suku sekuler t cos(t) pada x_1(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x_0(t) = cos(t) (a = 1): koefisien sin(t) adalah 1(1/4 - 1) = -3/4 != 0! Solusi x_1(t) akan memuat suku -(3/8) t cos(t) yang meledak ke tak terhingga saat t -&gt; inf! Latihan: Pada nilai amplitudo a &gt; 0 berapa koefisien suku sekuler sin(t) tepat LENYAP menjadi nol? Kunci: a^2/4 - 1 = 0 -&gt; a = 2!</p>
<h4>Batas Cakupan</h4><p>Identifikasi dan pemusnahan suku sekuler pada Van der Pol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan deret perturbasi reguler gagal total tanpa menyadari syarat a = 2 langsung muncul dari penghapusan suku sekuler!</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi identitas trigonometri cos^2(t) sin(t) = (1/4)(sin t + sin 3t) dengan uji titik t = pi/2 dan t = pi/4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada salah koefisien pada pemecahan frekuensi dasar dan harmonik ketiga.</p>
<h4>Poin bahasan</h4><p>Uji: cos^2(t) sin(t) == 0,25 (sin t + sin 3t).</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan satu tanda atau faktor 1/2 dalam identitas trigonometri akan menghasilkan nilai amplitudo siklus salah!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan t = pi/2 dan t = pi/4 ke kedua ruas.</p>
<h4>Contoh &amp; latihan</h4><p>Di t = pi/2: kiri = 0^2 * 1 = 0; kanan = 0,25(1 + (-1)) = 0 (cocok!). Di t = pi/4: kiri = (1/2)(sqrt(2)/2) = sqrt(2)/4; kanan = 0,25(sqrt(2)/2 + sqrt(2)/2) = sqrt(2)/4 (cocok!). Latihan: Apakah suku sin(3t) juga menciptakan suku sekuler pada x_1'' + x_1? Kunci: Tidak, karena frekuensi 3 jauh dari frekuensi alami 1 (solusinya -(a^3/32) sin(3t), terbatas!).</p>
<h4>Batas Cakupan</h4><p>Uji titik identitas trigonometri kunci.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menulis cos^2(t) sin(t) sebagai (1/2)(sin t + sin 3t) sehingga mendapat amplitudo salah.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan mengapa suku sekuler rusak di waktu t ~ 1/eps dan bagaimana metode dua skala waktu / rata-rata memperbaikinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami ide inti metode skala majemuk (multiple scales): membiarkan amplitudo a bergantung pada waktu lambat tau = eps t.</p>
<h4>Poin bahasan</h4><p>x(t) ≈ a(tau) cos(t + phi(tau)), dengan tau = eps t.</p>
<h4>Definisi &amp; notasi</h4><p>Penghapusan suku sekuler menjadi persamaan diferensial lambat bagi da/dtau dan dphi/dtau!</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan syarat 'suku sekuler = 0' dengan persamaan da/dtau = (a/2)(1 - a^2/4).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Van der Pol, koefisien sin(t) menghasilkan persamaan evolusi amplitudo da/dtau = (a/2)(1 - a^2/4). Titik setimbangnya adalah a = 0 (tak stabil) dan a = 2 (stabil!) - tepat sama dengan hasil metode energi Bab 4! Latihan: Mengapa hampiran x(t) = a(eps t) cos(t) sah hingga waktu t ~ 1/eps? Kunci: Karena tidak ada lagi suku sekuler t yang meledak.</p>
<h4>Batas Cakupan</h4><p>Transisi dari perturbasi reguler ke metode dua skala waktu.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Tetap memaksa a konstan saat kondisi awal a(0) != 2.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian suku orde eps^1 untuk osilator Duffing x'' + x + eps x^3 = 0 dengan x_0 = a cos(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati bahwa pada Duffing suku sekuler berbentuk cos(t) sehingga menghasilkan pergeseran frekuensi, bukan perubahan amplitudo!</p>
<h4>Poin bahasan</h4><p>cos^3(t) = (3/4) cos(t) + (1/4) cos(3t).</p>
<h4>Definisi &amp; notasi</h4><p>Suku cos(t) sefase dengan posisi (mengubah frekuensi), sedangkan sin(t) sefase dengan kecepatan (mengubah amplitudo).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi x_0 = a cos(t) ke -eps x_0^3 dan baca koefisien cos(t).</p>
<h4>Contoh &amp; latihan</h4><p>Ruas kanan orde eps^1: -(3 a^3 / 4) cos(t) - (a^3 / 4) cos(3t). Penghapusan suku sekuler memberi pergeseran frekuensi omega ≈ 1 + (3/8) eps a^2! Latihan: Jika eps = 0,1 dan a = 2, berapa frekuensi hampiran osilator Duffing? Kunci: 1 + (3/8)(0,1)(4) = 1 + 0,15 = 1,15 rad/s.</p>
<h4>Batas Cakupan</h4><p>Pembedaan suku sefase cos(t) vs sin(t) pada perturbasi.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira semua suku sekuler mengubah amplitudo (lupa peran cos(t) vs sin(t)).</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi tanda pergeseran frekuensi Duffing (eps &gt; 0 pegas mengeras -&gt; omega naik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tanda +3/8 eps a^2 masuk akal secara fisis.</p>
<h4>Poin bahasan</h4><p>x'' + (1 + eps x^2) x = 0 -&gt; kekakuan efektif k_eff = 1 + eps x^2 &gt; 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pegas yang makin keras pada simpangan besar pasti bergetar lebih cepat (frekuensi naik).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah omega(a) naik saat a membesar untuk eps &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada eps = +0,1: a = 1 -&gt; omega ≈ 1,0375; a = 2 -&gt; omega ≈ 1,1500 (makin cepat, konsisten dengan pegas keras!). Latihan: Apa yang terjadi pada frekuensi jika eps &lt; 0 (pegas melunak seperti pendulum sin x ≈ x - x^3/6)? Kunci: Frekuensi turun (omega ≈ 1 - a^2/16 untuk eps = -1/6).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju pendekatan rata-rata amplitudo di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju metode pendekatan rata-rata di Bab 8. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah tanda sehingga pegas keras tampak bergetar lebih lambat.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pendekatan rata-rata amplitudo</h2></summary>
<p><strong>Catatan:</strong> Bab 8 merumuskan secara rapi metode pendekatan rata-rata Krylov-Bogoliubov (averaging) untuk menurunkan persamaan evolusi lambat r'(t) dan phi'(t).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rumus rata-rata dr/dt = eps &lt;h sin t&gt; dan r dphi/dt = eps &lt;h cos t&gt; untuk x'' + x + eps h(x, x') = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan dua integral rata-rata satu periode [0, 2 pi] secara sistematis.</p>
<h4>Poin bahasan</h4><p>x = r cos(t + phi), x' = -r sin(t + phi); r' = eps h sin(theta), r phi' = eps h cos(theta), theta = t + phi.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan merata-ratakan ruas kanan terhadap theta dari 0 sampai 2 pi (r dan phi dianggap konstan), osilasi cepat tersaring bersih!</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan empat rata-rata baku: &lt;sin^2&gt;=1/2, &lt;cos^2&gt;=1/2, &lt;sin cos&gt;=0, &lt;cos^2 sin^2&gt;=1/8.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Van der Pol h = (x^2 - 1)x' = -r(r^2 cos^2 theta - 1) sin theta: r' = eps &lt;-r(r^2 cos^2 - 1) sin^2&gt; = eps [-r^3(1/8) + r(1/2)] = (eps r / 2)(1 - r^2/4)! Sedangkan phi' = eps &lt;-(r^2 cos^2 - 1) sin cos&gt; = 0! Latihan: Berapa nilai r' saat r = 1 dan eps = 0,2? Kunci: (0,2*1/2)(1 - 1/4) = 0,075 &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Penurunan baku persamaan rata-rata Van der Pol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa &lt;cos^2 theta sin^2 theta&gt; = 1/8 (bukan 1/4!).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi solusi tertutup persamaan Bernoulli dr/dt = (eps/2) r (1 - r^2/4) dari kondisi awal r(0) = r_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memprediksi amplitudo r(t) pada waktu t berapa pun secara analitik!</p>
<h4>Poin bahasan</h4><p>r(t) = 2 / sqrt(1 + (4/r_0^2 - 1) e^{-eps t}).</p>
<h4>Definisi &amp; notasi</h4><p>Saat t -&gt; inf, suku eksponensial lenyap dan r(t) -&gt; 2 untuk setiap r_0 &gt; 0!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji solusi tertutup pada t = 0, r_0 = 2, dan t -&gt; inf.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r_0 = 1 dan eps = 0,2: r(t) = 2 / sqrt(1 + 3 e^{-0,2 t}). Di t = 0: 2/sqrt(4) = 1 (cocok!). Di t = 5: 2/sqrt(1 + 3 e^{-1}) = 2/sqrt(2,104) = 1,379! Latihan: Hitung r(10) untuk r_0 = 1 dan eps = 0,2! Kunci: 2/sqrt(1 + 3 e^{-2}) = 2/sqrt(1,406) = 1,687.</p>
<h4>Batas Cakupan</h4><p>Solusi analitik penuh transien amplitudo Van der Pol.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah tanda eksponen e^{+eps t} yang membuat r(t) menuju 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keunggulan luar biasa metode rata-rata: persamaan orde dua tak linier berubah menjadi satu ODE otonom 1D pada r yang bisa langsung dianalisis dengan garis fase!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat melihat seluruh siklus batas beserta kestabilannya hanya dari akar dan turunan fungsi r' = f(r).</p>
<h4>Poin bahasan</h4><p>Titik tetap r* &gt; 0 dari f(r) = 0 adalah siklus batas; stabil bila f'(r*) &lt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Metode rata-rata langsung mengubah masalah 2D yang sulit (siklus batas) menjadi masalah 1D yang sangat sederhana!</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan akar r &gt;= 0 dan evaluasi f'(r*) untuk memeriksa kestabilan siklus batas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f(r) = (eps r / 2)(1 - r^2/4): akar r* = 0 (f'(0) = +eps/2 &gt; 0, tak stabil) dan r* = 2 (f'(2) = -eps &lt; 0, STABIL!). Latihan: Berapa konstanta waktu peluruhan mendekati r* = 2? Kunci: tau = 1 / |f'(2)| = 1 / eps.</p>
<h4>Batas Cakupan</h4><p>Reduksi siklus batas 2D ke garis fase 1D.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa membatasi domain akar pada r &gt;= 0 (menafsirkan r = -2 sebagai siklus kedua).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel rata-rata trigonometri wajib agar perhitungan Bab 9 sampai 17 cepat dan bebas salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki bank nilai integral rata-rata pada [0, 2 pi].</p>
<h4>Poin bahasan</h4><p>&lt;sin^2&gt; = &lt;cos^2&gt; = 1/2; &lt;sin^4&gt; = &lt;cos^4&gt; = 3/8; &lt;sin^2 cos^2&gt; = 1/8; pangkat ganjil = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap suku berderajat ganjil dalam sin atau cos selalu rata-rata tepat nol pada satu periode penuh!</p>
<h4>Rumus &amp; prosedur</h4><p>Cek jumlah &lt;sin^4&gt; + 2&lt;sin^2 cos^2&gt; + &lt;cos^4&gt; = 3/8 + 2/8 + 3/8 = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Identitas cek cepat: (sin^2 + cos^2)^2 = 1 -&gt; 3/8 + 1/4 + 3/8 = 1 (terbukti eksak!). Latihan: Berapa rata-rata &lt;sin^3 theta cos theta&gt; pada [0, 2 pi]? Kunci: 0 (pangkat sin dan cos keduanya ganjil).</p>
<h4>Batas Cakupan</h4><p>Lembar referensi cepat rata-rata trigonometri.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah mengingat &lt;sin^4&gt; sebagai 1/4 alih-alih 3/8.</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa pendekatan rata-rata untuk osilator Rayleigh x'' + eps((x')^3/3 - x') + x = 0 juga menghasilkan amplitudo tepat 2!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi konsistensi hasil transformasi Bab 2B dengan metode rata-rata.</p>
<h4>Poin bahasan</h4><p>h = (x')^3/3 - x' = -(r^3/3) sin^3 theta + r sin theta.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Rayleigh, muncul suku &lt;sin^4 theta&gt; = 3/8 yang menguji ketelitian pemakaian bank rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r' = eps &lt;h sin theta&gt; = eps [-(r^3/3)(3/8) + r(1/2)].</p>
<h4>Contoh &amp; latihan</h4><p>Sederhanakan: r' = eps [-r^3/8 + r/2] = (eps r / 2)(1 - r^2/4)! IDENTIK 100% dengan Van der Pol! Latihan: Mengapa persamaan amplitudonya sama persis dengan Van der Pol? Kunci: Karena pada Rayleigh, kecepatan u' = x memenuhi Van der Pol sehingga untuk x = r cos t, amplitudo u dan x sama-sama 2!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju penentuan amplitudo siklus di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju penentuan amplitudo berbagai osilator siklus di Bab 9. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah memakai &lt;sin^4&gt; = 1/4 sehingga mendapat r* = sqrt(6) alih-alih 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Menentukan amplitudo siklus</h2></summary>
<p><strong>Catatan:</strong> Bab 9 menerapkan metode rata-rata untuk menghitung amplitudo dan kestabilan siklus batas pada berbagai variasi osilator tak linier.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung amplitudo siklus batas stabil pada x'' + eps (x^4 - 1) x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan rata-rata &lt;cos^4 sin^2&gt; = 1/16 untuk polinomial redaman derajat tinggi.</p>
<h4>Poin bahasan</h4><p>r' = eps &lt;-r(r^4 cos^4 - 1) sin^2&gt; = eps [-r^5 (1/16) + r (1/2)].</p>
<h4>Definisi &amp; notasi</h4><p>Nilai rata-rata &lt;cos^4 sin^2&gt; = &lt;cos^4 - cos^6&gt; = 3/8 - 5/16 = 1/16.</p>
<h4>Rumus &amp; prosedur</h4><p>Setel r' = 0 untuk r &gt; 0 dan tarik akar pangkat empat.</p>
<h4>Contoh &amp; latihan</h4><p>Dari r^4 / 16 = 1/2 didapat r^4 = 8 -&gt; r* = 8^{1/4} ≈ 1,682! Perhatikan amplitudo lebih kecil dari 2 karena suku x^4 mengerem lebih tajam di |x| &gt; 1. Latihan: Cek apakah siklus r* = 1,682 stabil! Kunci: f'(r) = eps(1/2 - 5r^4/16); di r^4=8, f'(r*) = eps(0,5 - 2,5) = -2 eps &lt; 0 (STABIL!).</p>
<h4>Batas Cakupan</h4><p>Aplikasi metode rata-rata pada redaman kuartik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menghitung &lt;cos^4 sin^2&gt; sebagai (3/8)(1/2) = 3/16 (tidak boleh mengalikan dua rata-rata fungsi tak bebas!).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sistem dengan DUA siklus batas (satu dalam tak stabil, satu luar stabil): x'' + eps(1 - 3x^2 + x^4) x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan kedua akar positif r*_1 dan r*_2 serta menentukan mana yang stabil.</p>
<h4>Poin bahasan</h4><p>r' = eps r [-(1/2) + (3/8) r^2 - (1/16) r^4].</p>
<h4>Definisi &amp; notasi</h4><p>Kalikan -16: u^2 - 6u + 8 = 0 dengan u = r^2 -&gt; (u - 2)(u - 4) = 0 -&gt; u = 2 dan u = 4!</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan tanda r' di tiga interval: (0, sqrt(2)), (sqrt(2), 2), dan (2, inf).</p>
<h4>Contoh &amp; latihan</h4><p>Di u = 1 (r = 1): -1/2 + 3/8 - 1/16 = -3/16 &lt; 0 (menuju 0, stabil!). Di u = 3 (r = 1,73): -8/16 + 18/16 - 9/16 = +1/16 &gt; 0 (memuai ke 2!). Di u = 5: negatif (menyusut ke 2!). Jadi r*_1 = sqrt(2) ≈ 1,414 TAK STABIL dan r*_2 = 2 STABIL! Latihan: Apa nasib kondisi awal r(0) = 1,0? Kunci: Mati menuju titik asal (0, 0) karena berada di dalam siklus batas tak stabil 1,414.</p>
<h4>Batas Cakupan</h4><p>Sistem multi-siklus batas (Hopf subkritis ekuivalen).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan faktor 1/2, 1/8, dan 1/16 saat membentuk persamaan kuadrat dalam r^2.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pola umum hubungan suku pangkat redaman x^{2k} dengan amplitudo siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bagaimana bentuk kurva redaman mengatur ukuran maupun jumlah siklus batas.</p>
<h4>Poin bahasan</h4><p>Redaman kuadratik (Van der Pol): tepat 1 siklus stabil. Redaman kuartik bertanda campur: bisa 0, 1, atau 2 siklus.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah perubahan tanda f(r) untuk r &gt; 0 menentukan persis jumlah maksimum siklus batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa berapa kali fungsi g(r) = &lt;h sin theta&gt; memotong sumbu r di r &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x'' + eps(x^2 + 1)x' + x = 0: seluruh suku positif sehingga g(r) &lt; 0 untuk semua r &gt; 0 -&gt; tidak ada siklus batas (semua lintasan mati ke 0). Latihan: Mengapa x'' + eps(x^2 - 1)x' + x = 0 wajib punya 1 siklus stabil? Kunci: Karena tanda koefisien berganti tepat satu kali dari negatif ke positif.</p>
<h4>Batas Cakupan</h4><p>Kaidah tanda fungsi rata-rata untuk jumlah siklus.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mencari siklus batas pada osilator dengan seluruh suku redaman positif.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel hasil tiga osilator Bab 9: Persamaan | Persamaan r' | Akar r* | Kestabilan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki katalog contoh terhitung osilator tak linier.</p>
<h4>Poin bahasan</h4><p>Tiga model pembanding.</p>
<h4>Definisi &amp; notasi</h4><p>Katalog ini mempermudah pencocokan pola saat mengerjakan soal campuran di Bab 15.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan Van der Pol, kuartik tunggal (Bab 9A), dan kuartik ganda (Bab 9B).</p>
<h4>Contoh &amp; latihan</h4><p>VdP: r*=2 (stabil). Kuartik tunggal: r*=1,682 (stabil). Kuartik ganda: r*=1,414 (tak stabil) dan r*=2 (stabil). Latihan: Di antara ketiga model, mana yang bersifat bistabil bersama titik asal (0, 0)? Kunci: Kuartik ganda (Bab 9B).</p>
<h4>Batas Cakupan</h4><p>Katalog tiga model siklus batas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Tidak menuliskan label stabil/tak stabil di sebelah akar r*.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian amplitudo siklus untuk x'' + eps(x^2 - 1/4) x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan R* = 2a pada pecahan a = 1/2.</p>
<h4>Poin bahasan</h4><p>r' = eps r [-(r^2/8) + 1/8] = (eps r / 8)(1 - r^2).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai a = 1/2 langsung memberi r* = 2(1/2) = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan menyelesaikan 1 - r^2 = 0 untuk r &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Dari r^2 = 1 didapat r* = 1 (stabil, f'(1) = -eps/4 &lt; 0). Latihan: Berapa nilai konstanta waktu peluruhan mendekati r* = 1 jika eps = 0,2? Kunci: tau = 1 / (0,2/4) = 20 satuan waktu!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju osilator terpaksa di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju osilator Van der Pol terpaksa di Bab 10. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah mengira a = 1/4 alih-alih sqrt(1/4) = 1/2.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Osilator terpaksa</h2></summary>
<p><strong>Catatan:</strong> Bab 10 memperluas osilator Van der Pol dengan menambahkan gaya dorong periodik luar F cos(omega t) sehingga muncul fenomena penguncian frekuensi (entrainment/frequency locking) dan resonansi.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis persamaan Van der Pol terpaksa x'' + mu (x^2 - 1) x' + x = F cos(omega t) saat frekuensi paksa dekat dengan frekuensi alami (omega ≈ 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dua frekuensi bersaing: frekuensi alami (1) dan frekuensi gaya luar (omega).</p>
<h4>Poin bahasan</h4><p>Parameter detuning: sigma = (omega^2 - 1) / (2 eps) (untuk omega dekat 1 dan eps = mu kecil).</p>
<h4>Definisi &amp; notasi</h4><p>Sistem otonom 2D berubah menjadi non-otonom 2D (ekuivalen sistem otonom 3D dalam x, y, theta = omega t).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi ketiga parameter kontrol utama: mu (tak linier), F (amplitudo paksa), dan omega (frekuensi paksa).</p>
<h4>Contoh &amp; latihan</h4><p>Saat F = 0, osilator bergetar di frekuensi alaminya omega_0 = 1. Ketika F &gt; 0 cukup besar dan omega cukup dekat 1 (misal omega = 1,02), osilator 'tertangkap' dan bergetar tepat pada frekuensi paksa 1,02! Latihan: Apa istilah teknis untuk penangkapan frekuensi ini? Kunci: Penguncian frekuensi (frequency locking atau entrainment).</p>
<h4>Batas Cakupan</h4><p>Perumusan osilator Van der Pol terpaksa.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 8.6.</p>
<h4>Kesalahan umum</h4><p>Mengira dimensi ruang fase sistem terpaksa tetap 2D.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi lebar pita penguncian frekuensi saat amplitudo gaya luar F kecil dibanding mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan seberapa jauh omega boleh bergeser dari 1 agar masih terkunci.</p>
<h4>Poin bahasan</h4><p>Kurva respons amplitudo paksa memenuhi rho^2 [sigma^2 + (rho - 1)^2] = f_0^2, dengan rho = (r/2)^2.</p>
<h4>Definisi &amp; notasi</h4><p>Saat F = 0, seluruh respons kembali ke r = 2 (rho = 1). Saat F dinaikkan, pita kunci di sekitar sigma = 0 melebar.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan sigma = 0 (resonansi tepat omega = 1) untuk mencari besar rho saat resonansi.</p>
<h4>Contoh &amp; latihan</h4><p>Di sigma = 0: rho (rho - 1)^2 = f_0^2. Jika f_0 = 0 (tanpa gaya), rho = 1 (r = 2). Jika f_0 = 2: uji rho = 2 -&gt; 2(1)^2 = 2 != 4; coba rho = 2,5 -&gt; 2,5(2,25) = 5,625 -&gt; akar berada di antara 2 dan 2,5 (r ≈ 2,9-3,1, lebih besar dari 2!). Latihan: Apa arti fisis r &gt; 2 saat sigma = 0? Kunci: Gaya paksa luar ikut memompa amplitudo melampaui amplitudo alami.</p>
<h4>Batas Cakupan</h4><p>Analisis respons amplitudo di sekitar resonansi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 8.6.</p>
<h4>Kesalahan umum</h4><p>Mengira gaya luar F kecil pada sigma = 0 tidak mengubah amplitudo siklus batas.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan tiga perilaku utama di peta parameter (F, omega): terkunci (periodik), layangan/kuasi-periodik (beat), dan kacau (bila F &amp; mu besar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa dua frekuensi yang tidak rasional menghasilkan gerak kuasi-periodik pada permukaan torus.</p>
<h4>Poin bahasan</h4><p>Rasio frekuensi rasional p/q -&gt; terkunci (periodic). Irasional -&gt; kuasi-periodik (torus).</p>
<h4>Definisi &amp; notasi</h4><p>Di luar pita penguncian (saat omega jauh dari 1 dan F kecil), kedua frekuensi saling mengganggu membentuk pola layangan amplitudo.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat spektrum dan potret fase ketiga rezim tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Bila alat pacu jantung (osilator Van der Pol) diberi pulsa eksternal berfrekuensi dekat 1, ia mengunci sinkron. Bila pulsa terlalu lemah dan jauh frekuensinya, muncul irama layangan tak teratur (kuasi-periodik). Latihan: Mengapa osilator terpaksa mampu menghasilkan kekacauan padahal Van der Pol bebas tidak pernah? Kunci: Karena penambahan fasa theta = omega t menaikkan dimensi sistem menjadi 3D!</p>
<h4>Batas Cakupan</h4><p>Tiga rezim osilator Van der Pol terpaksa.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 8.6 &amp; 9.0.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sistem terpaksa hanya memiliki satu jenis gerak periodik.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat parameter operasi osilator terpaksa dalam format: mu | F | omega | Detuning | Status (Kunci/Kuasi/Kacau).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan peta penguncian frekuensi secara rapi.</p>
<h4>Poin bahasan</h4><p>Lima kolom ringkasan uji osilator terpaksa.</p>
<h4>Definisi &amp; notasi</h4><p>Mencatat rasio omega / omega_0 langsung memperlihatkan seberapa dekat sistem ke pita resonansi utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tiga baris uji dari omega = 1,00; 1,05; dan 1,50.</p>
<h4>Contoh &amp; latihan</h4><p>mu=0,2, F=0,5, omega=1,00 -&gt; terkunci 1:1. omega=1,05 -&gt; dekat batas pita kunci. omega=1,50 -&gt; kuasi-periodik (layangan). Latihan: Pada mu = 0,2 dan F = 0,01 (gaya sangat lemah), kira-kira apakah omega = 1,50 dapat mengunci 1:1? Kunci: Tidak, terlalu jauh dari resonansi dan F terlalu lemah.</p>
<h4>Batas Cakupan</h4><p>Format catatan peta penguncian frekuensi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 8.6.</p>
<h4>Kesalahan umum</h4><p>Lupa mencatat frekuensi alami omega_0 sebagai acuan detuning.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih penulisan sistem otonom 3D untuk osilator Van der Pol terpaksa x'' + mu(x^2 - 1)x' + x = F cos(omega t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambahkan variabel sudut ketiga theta' = omega untuk mengotonomkan persamaan.</p>
<h4>Poin bahasan</h4><p>dx/dt = y; dy/dt = -x - mu(x^2 - 1)y + F cos(theta); dtheta/dt = omega.</p>
<h4>Definisi &amp; notasi</h4><p>Penulisan otonom 3D memperjelas mengapa sistem ini lolos dari larangan kekacauan teorema Poincare-Bendixson.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan y = x' dan theta = omega t lalu tulis ketiga persamaan orde satu.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan theta in [0, 2 pi) (melingkar), ruang fase berbentuk silinder padat R^2 x S^1 (3 dimensi!). Latihan: Apa syarat agar sistem ini kembali menjadi 2D murni? Kunci: Saat F = 0 (gaya paksa luar dimatikan).</p>
<h4>Batas Cakupan</h4><p>Konversi persamaan terpaksa non-otonom ke sistem otonom 3D.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Strogatz (2024), Ch. 7.3 &amp; 8.6.</p>
<h4>Kesalahan umum</h4><p>Tetap menulis cos(omega t) mentah sambil mengklaim sistem otonom.</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penskalaan amplitudo gaya luar F = eps * f_0 dalam metode rata-rata agar gaya luar sebanding dengan suku redaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami mengapa F harus berskala O(eps) dalam perturbasi kecil di dekat resonansi.</p>
<h4>Poin bahasan</h4><p>x'' + x + eps [(x^2 - 1) x' - f_0 cos(omega t)] = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika F = O(1) besar, gaya luar akan mendominasi seluruh dinamika dan pendekatan rata-rata di dekat x = r cos t tidak lagi berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio F / eps pada dua kasus: (eps=0,1, F=0,2) vs (eps=0,1, F=5).</p>
<h4>Contoh &amp; latihan</h4><p>Pada eps=0,1, F=0,2: f_0 = 2 (sebanding O(1), metode rata-rata berlaku!). Pada F=5: f_0 = 50 (jauh terlalu besar, metode rata-rata gagal!). Latihan: Berapa nilai F yang sebanding f_0 = 1 bila eps = 0,05? Kunci: F = 0,05 * 1 = 0,05.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju peralihan kekacauan pada osilator di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju peralihan kekacauan pada osilator di Bab 11. Sumber: Strogatz (2024), Ch. 7.6 &amp; 8.6.</p>
<h4>Kesalahan umum</h4><p>Menerapkan rumus rata-rata lemah pada gaya dorong raksasa F = 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Peralihan menuju kekacauan pada osilator</h2></summary>
<p><strong>Catatan:</strong> Bab 11 menjembatani Buku 27 dengan Buku 26: menjelaskan bagaimana osilator Van der Pol terpaksa (mu besar, F sedang) mengalami periode-ganda hingga kekacauan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Mengenali eksperimen klasik van der Pol &amp; van der Mark (1927) yang pertama kali mendengar 'derau tak beraturan' pada osilator lampu neon terpaksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan perubahan frekuensi paksa terhadap transisi periodik -&gt; periode-2 -&gt; kacau.</p>
<h4>Poin bahasan</h4><p>Pada mu = 8,53, F = 1,2, omega = 2 pi / 10: sistem menghasilkan deret waktu tak periodik yang peka kondisi awal.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam ruang fase 3D (x, y, theta), lintasan membentuk penampang Poincare berlapis mirip struktur atraktor aneh.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai tiga parameter pendorong utama kekacauan pada osilator: mu besar, F tak nol, dan omega di luar resonansi 1:1.</p>
<h4>Contoh &amp; latihan</h4><p>Saat F dinaikkan pada osilator relaksasi terpaksa, siklus 1:1 berubah menjadi subharmonik 1:2, 1:3, diselingi zona kekacauan sempit di antara lidah penguncian (Arnold tongues)! Latihan: Mengapa penampang Poincare diambil setiap T = 2 pi / omega (stroboskopik)? Kunci: Karena memotret sistem tepat sefase dengan gaya luar mengubah torus 3D menjadi titik-titik diskret 2D.</p>
<h4>Batas Cakupan</h4><p>Eksperimen klasik dan penampang stroboskopik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 8.7 &amp; 9.0.</p>
<h4>Kesalahan umum</h4><p>Mengira Van der Pol bebas (F = 0) juga bisa menghasilkan kekacauan jika mu diperbesar ke 100.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan penampang stroboskopik (titik di t = n T) antara gerak terkunci 1:1, periode-2, kuasi-periodik, dan kacau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca jenis dinamika langsung dari pola titik hasil pemotretan stroboskopik.</p>
<h4>Poin bahasan</h4><p>Terkunci 1:1 -&gt; 1 titik. Periode-2 -&gt; 2 titik. Kuasi-periodik -&gt; kurva tertutup. Kacau -&gt; awan fraktal terstruktur.</p>
<h4>Definisi &amp; notasi</h4><p>Pemotretan stroboskopik T = 2 pi / omega adalah versi paling praktis dari penampang Poincare untuk osilator terpaksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis gerak dari contoh jumlah/bentuk titik pada bidang (x, y).</p>
<h4>Contoh &amp; latihan</h4><p>Jika setelah membuang 50 siklus awal, titik-titik pada bidang (x, y) terus melompat di antara tepat 3 lokasi berbeda, maka osilator terkunci pada subharmonik periode-3! Latihan: Apa yang tampak bila periode osilator sebanding dengan sqrt(2) kali periode gaya luar? Kunci: Sebuah kurva lingkaran tertutup yang terisi rapat (kuasi-periodik).</p>
<h4>Batas Cakupan</h4><p>Diagnostik jenis dinamika dari peta stroboskopik.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 8.7.</p>
<h4>Kesalahan umum</h4><p>Lupa membuang siklus transien awal sebelum menggambar peta stroboskopik.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan peran Arnold tongues (lidah penguncian) saat gaya F membesar hingga lidah-lidah saling tumpang tindih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami intuisi geometris bahwa kekacauan muncul ketika resonansi p/q saling bertabrakan.</p>
<h4>Poin bahasan</h4><p>Rasio lilitan (winding number) = f_osilator / f_paksa.</p>
<h4>Definisi &amp; notasi</h4><p>Selama F kecil, lidah-lidah penguncian terpisah rapi oleh zona kuasi-periodik. Saat F besar, tumpang tindih memicu kekacauan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi F kecil (teratur) vs F besar (tumpang tindih lidah).</p>
<h4>Contoh &amp; latihan</h4><p>Pada rasio 1/2 dan 1/3 saat gaya luar masih lemah, di antara keduanya terhampar gerak kuasi-periodik mulus. Begitu F dinaikkan tinggi, sistem bolak-balik berebut antara dua resonansi tersebut sehingga lahirlah perilaku kacau! Latihan: Mengapa metode rata-rata orde satu tidak mampu menangkap fenomena tabrakan lidah ini? Kunci: Karena metode rata-rata hanya memodelkan satu frekuensi dominan di sekitar 1:1.</p>
<h4>Batas Cakupan</h4><p>Mekanisme tabrakan resonansi (Arnold tongues).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 8.6.</p>
<h4>Kesalahan umum</h4><p>Mencoba meramal rezim kacau Van der Pol terpaksa memakai rumus rata-rata Bab 8.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat batas berlakunya hampiran rata-rata vs kebutuhan simulasi numerik penuh dalam satu tabel perbandingan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca tahu tepat kapan berhenti memakai aljabar analitik dan beralih ke integrasi numerik.</p>
<h4>Poin bahasan</h4><p>mu &lt;&lt; 1 &amp; F &lt;&lt; 1 -&gt; analitik (rata-rata). mu &gt;= 2 atau F besar -&gt; numerik + peta stroboskopik.</p>
<h4>Definisi &amp; notasi</h4><p>Penggunaan alat yang tepat menghemat waktu sekaligus menghindari prediksi salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kriteria parameter beserta metode yang direkomendasikan.</p>
<h4>Contoh &amp; latihan</h4><p>Kondisi mu = 0,1, F = 0: metode rata-rata (r* ≈ 2). Kondisi mu = 8,53, F = 1,2: integrasi numerik RK4 + peta stroboskopik. Latihan: Apa tanda pertama bahwa hampiran rata-rata sudah tidak memadai pada eksperimen? Kunci: Munculnya gelombang tidak sinusoidal atau subharmonik 1:2 / 1:3.</p>
<h4>Batas Cakupan</h4><p>Kriteria peralihan metode analitik ke numerik.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Strogatz (2024), Ch. 7.5-7.6.</p>
<h4>Kesalahan umum</h4><p>Memaksakan metode rata-rata pada mu = 8,53.</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa seluruh kekacauan Van der Pol terpaksa terjadi jauh di luar rezim mu &lt;&lt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi keamanan penggunaan metode rata-rata di sepanjang wilayah parameter kecil.</p>
<h4>Poin bahasan</h4><p>Pada mu &lt;&lt; 1 dan F = 0, tidak ada kekacauan sama sekali.</p>
<h4>Definisi &amp; notasi</h4><p>Transisi menuju kekacauan baru membutuhkan baik nonlinieritas memadai maupun dimensi 3 (gaya luar).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kedua syarat sebelum mencurigai adanya kekacauan pada suatu model osilator.</p>
<h4>Contoh &amp; latihan</h4><p>Jika model adalah osilator bebas x'' + 0,1(x^2 - 1)x' + x = 0 (F = 0, mu = 0,1), dijamin 100% hanya ada 1 siklus batas stabil mulus tanpa kekacauan! Latihan: Dua perubahan apa yang diperlukan untuk memunculkan peluang kekacauan? Kunci: Menambahkan gaya luar periodik (dimensi 3) dan memperbesar parameter mu/F.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju tabel hampiran amplitudo di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju tabel hampiran amplitudo di Bab 12. Sumber: Strogatz (2024), Ch. 7.3 &amp; 8.6.</p>
<h4>Kesalahan umum</h4><p>Mencurigai setiap osilator tak linier pasti kacau.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Tabel hampiran amplitudo</h2></summary>
<p><strong>Catatan:</strong> Bab 12 merangkum perbandingan antara amplitudo dan periode hasil metode rata-rata terhadap nilai numerik baku untuk rentang parameter mu kecil hingga sedang.</p>
<details>
<summary><h3>A. Kolom parameter</h3></summary>
<p><strong>Catatan:</strong> Menetapkan rentang parameter uji mu dari 0,05 hingga 1,50 dengan kepadatan lebih rapat di zona kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih titik uji representatif untuk melihat batas keakuratan rumus perturbasi.</p>
<h4>Poin bahasan</h4><p>mu = 0,05; 0,10; 0,20; 0,50; 1,00; 1,50.</p>
<h4>Definisi &amp; notasi</h4><p>Enam titik ini mencakup seluruh daerah transisi dari hampir harmonik hingga mulai terdistorsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom mu menaik dan pisahkan zona sangat akurat (&lt;= 0,5) dari zona mulai menyimpang.</p>
<h4>Contoh &amp; latihan</h4><p>Titik uji: 0,05; 0,10; 0,20 (akurasi tinggi), 0,50 (sedang), 1,00 dan 1,50 (uji batas atas). Latihan: Mengapa titik mu = 0,001 tidak wajib dicantumkan di tabel perbandingan utama? Kunci: Karena sudah nyaris identik dengan mu = 0 (harmonik murni).</p>
<h4>Batas Cakupan</h4><p>Struktur kolom parameter uji mu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju kolom amplitudo hasil di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Hanya memilih satu nilai mu = 0,1 tanpa menguji batas atas mu = 1,0.</p>
</details>
<details>
<summary><h3>B. Kolom amplitudo hasil</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kolom berdampingan: r* (rata-rata orde 0) | r_num (numerik referensi) | T_hampiran | T_num.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca secara jujur galat hampiran amplitudo maupun periode di tiap nilai mu.</p>
<h4>Poin bahasan</h4><p>T_hampiran ≈ 2 pi / (1 - mu^2 / 16); r* orde 0 = 2,000.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom periode justru memperlihatkan penyimpangan orde dua lebih cepat daripada amplitudo puncak!</p>
<h4>Rumus &amp; prosedur</h4><p>Pasangkan rumus analitik dengan nilai rujukan numerik dan hitung persen galatnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mu = 0,1: T_hamp = 6,287 vs T_num = 6,287 (galat &lt; 0,1%). Pada mu = 1,0: T_hamp = 6,702 vs T_num = 6,663 (galat 0,58%!). Pada mu = 1,5: T_hamp = 7,311 vs T_num = 7,02 (galat naik ke 4,1%!). Latihan: Berapa galat persen T_hamp terhadap 6,663 saat mu = 1,0? Kunci: 0,039 / 6,663 ≈ 0,59%.</p>
<h4>Batas Cakupan</h4><p>Perbandingan kuantitatif hampiran vs numerik.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyajikan hasil hampiran tanpa mencantumkan rentang keakuratan galatnya.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi penuh satu baris baru untuk mu = 0,40 menggunakan rumus orde dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menghitung T_hamp dan memeriksa apakah galatnya masih di bawah 1%.</p>
<h4>Poin bahasan</h4><p>mu = 0,40 -&gt; mu^2/16 = 0,16 / 16 = 0,01.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai omega = 0,99 langsung memberi T_hamp = 2 pi / 0,99 ≈ 6,3467.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 1 - mu^2/16, bagi 2 pi dengan hasilnya, lalu catat amplitudo puncak ~2,00.</p>
<h4>Contoh &amp; latihan</h4><p>Baris mu = 0,40: r* = 2,00 | omega_hamp = 0,9900 | T_hamp = 6,347 | T_num ≈ 6,346 (galat sangat kecil &lt; 0,02%!). Latihan: Hitung T_hamp untuk mu = 0,80! Kunci: 1 - 0,64/16 = 0,96 -&gt; T_hamp = 2 pi / 0,96 = 6,545.</p>
<h4>Batas Cakupan</h4><p>Pengisian baris baru pada tabel hampiran.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah membagi 0,16 / 16 menjadi 0,1 alih-alih 0,01.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keabsahan tren monoton: nilai periode T harus selalu membesar seiring bertambahnya mu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi salah hitung jika ada baris dengan mu lebih besar justru memberi T lebih kecil.</p>
<h4>Poin bahasan</h4><p>Untuk semua mu &gt; 0: dT / dmu &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Secara fisis, makin besar mu makin besar perlambatan di sekitar lengkungan tajam sehingga periode selalu naik.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa urutan angka T_hamp dari mu = 0,05 hingga mu = 1,50.</p>
<h4>Contoh &amp; latihan</h4><p>6,284 &lt; 6,287 &lt; 6,299 &lt; 6,347 &lt; 6,383 &lt; 6,545 &lt; 6,702 &lt; 7,311 (naik monoton 100% konsisten!). Latihan: Apa batas atas mu agar rumus 1 - mu^2/16 tetap bernilai positif? Kunci: mu &lt; 4 (namun secara praktis tidak akurat lagi di atas mu ≈ 1,5).</p>
<h4>Batas Cakupan</h4><p>Uji monotonisitas dan batas domain rumus frekuensi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus T = 2 pi / (1 - mu^2/16) untuk mu &gt;= 4.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyimpan tabel hampiran amplitudo lengkap dengan catatan kaki batas sah (mu &lt;= 1,5 untuk periode orde dua).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel referensi siap pakai untuk soal cerita rangkaian elektronik di Bab 16 dan 18.</p>
<h4>Poin bahasan</h4><p>Tambahkan pula rumus asimtotik relaksasi T ≈ 1,614 mu untuk pembanding saat mu &gt;&gt; 1.</p>
<h4>Definisi &amp; notasi</h4><p>Dua rumus (mu kecil dan mu besar) saling melengkapi di seluruh sumbu mu &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan kedua batas rumus di bagian catatan kaki tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan: 'Untuk mu &lt;= 1,5 gunakan T ≈ 2 pi / (1 - mu^2/16). Untuk mu &gt;= 5 gunakan T ≈ (3 - 2 ln 2) mu ≈ 1,614 mu.' Latihan: Untuk mu = 10, rumus mana yang harus dipilih? Kunci: Rumus relaksasi 1,614 x 10 = 16,14 satuan waktu.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju kesalahan umum pendekatan rata-rata di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju kesalahan umum pendekatan rata-rata di Bab 13. Sumber: Strogatz (2024), Ch. 7.5-7.6.</p>
<h4>Kesalahan umum</h4><p>Tidak mencantumkan batas berlakunya masing-masing rumus.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum pendekatan rata-rata</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah tiga kekeliruan paling sering muncul dalam metode rata-rata (parameter tidak kecil, salah rata-rata trigonometri, lupa memeriksa kestabilan siklus) beserta solusinya.</p>
<details>
<summary><h3>A. Memakai parameter tidak kecil</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kegagalan fatal memakai rumus hampiran cos(t) dan omega ≈ 1 - mu^2/16 saat mu &gt;= 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali gejala pelanggaran asumsi parameter kecil dari besarnya perubahan energi per siklus.</p>
<h4>Poin bahasan</h4><p>Syarat utama: mu &lt;&lt; 1 (praktis aman mu &lt;= 1).</p>
<h4>Definisi &amp; notasi</h4><p>Saat mu = 4, rumus 1 - mu^2/16 menghasilkan frekuensi NOL (periode tak terhingga!), bukti nyata kegagalan ekspansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai |mu^2 / 16|; jika &gt; 0,15, segera hentikan pemakaian rumus orde dua.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 3: mu^2/16 = 9/16 = 0,5625 (&gt; 0,15!) -&gt; rumus memberi T = 14,36 (melenceng sangat jauh dari nilai numerik eksak ~8,86!). Latihan: Berapa batas mu agar koreksi frekuensi mu^2/16 tetap &lt;= 10%? Kunci: mu^2 &lt;= 1,6 -&gt; mu &lt;= 1,26.</p>
<h4>Batas Cakupan</h4><p>Batas kuantitatif kegagalan ekspansi parameter kecil.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju kesalahan merata-ratakan di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira rumus deret pangkat orde dua selalu makin akurat untuk mu berapa pun.</p>
</details>
<details>
<summary><h3>B. Salah merata-ratakan</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan klasik mengalikan rata-rata dua fungsi bergantung (misal mengira &lt;cos^2 sin^2&gt; = &lt;cos^2&gt;&lt;sin^2&gt; = 1/4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan fatal yang mengubah amplitudo Van der Pol dari 2 menjadi sqrt(2)!</p>
<h4>Poin bahasan</h4><p>Salah: &lt;cos^2&gt;&lt;sin^2&gt; = (1/2)(1/2) = 1/4. Benar: &lt;cos^2 sin^2&gt; = &lt;(sin 2t)^2&gt;/4 = 1/8.</p>
<h4>Definisi &amp; notasi</h4><p>Karena cos(t) dan sin(t) tidak saling bebas secara statistik, rata-rata hasil kali != hasil kali rata-rata!</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu ubah produk ke jumlah sudut rangkap memakai sin(2t) = 2 sin(t) cos(t) sebelum mengambil rata-rata.</p>
<h4>Contoh &amp; latihan</h4><p>Lihat dampaknya pada Van der Pol: jika memakai angka salah 1/4, persamaan r' memberi 1/2 - r^2/4 = 0 -&gt; r* = sqrt(2) ≈ 1,414 (SALAH 29%!). Dengan nilai benar 1/8: 1/2 - r^2/8 = 0 -&gt; r* = 2 (TEPAT!). Latihan: Hitung rata-rata benar dari &lt;cos^2 t sin^2 t&gt; memakai sin(2t)! Kunci: (1/4) &lt;sin^2(2t)&gt; = (1/4)(1/2) = 1/8.</p>
<h4>Batas Cakupan</h4><p>Koreksi kesalahan klasik rata-rata produk trigonometri.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju lupa memeriksa kestabilan siklus di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengalikan &lt;cos^2&gt; dengan &lt;sin^2&gt; langsung.</p>
</details>
<details>
<summary><h3>C. Lupa memeriksa kestabilan siklus</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahaya melaporkan setiap akar positif r* dari r' = 0 sebagai siklus batas nyata tanpa memeriksa tanda f'(r*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan siklus batas penarik (teramati di alam) dari siklus batas penolak (tak pernah teramati).</p>
<h4>Poin bahasan</h4><p>Stabil: f'(r*) &lt; 0. Tak stabil: f'(r*) &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada osilator x'' - mu(x^2 - 1)x' + x = 0, akar r* = 2 memang ada tetapi f'(2) = +mu &gt; 0 sehingga tidak pernah teramati sebagai osilasi stabil!</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu turunkan f(r) terhadap r dan evaluasi tanda f'(r*) di setiap akar positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Van der Pol terbalik (tanda -mu): r(0) = 1,99 meluruh ke 0, sedangkan r(0) = 2,01 meledak ke inf! Tidak ada osilasi r = 2 yang bertahan! Latihan: Mengapa akar positif saja belum cukup menyimpulkan adanya osilasi mandiri? Kunci: Karena hanya akar stabil (f'(r*) &lt; 0) yang dapat menarik lintasan di sekitarnya.</p>
<h4>Batas Cakupan</h4><p>Uji kestabilan wajib setiap akar r*.</p>
<h4>Keterkaitan</h4><p>Menuju SOP perbaikan di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Melewatkan perhitungan tanda f'(r*) setelah menemukan r* = 2.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun daftar periksa 4 langkah wajib sebelum menyelesaikan setiap soal pendekatan rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengaudit seluruh perhitungan secara mandiri dalam kurang dari 1 menit.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) cek mu tak berdimensi &lt;&lt; 1; (2) pakai bank rata-rata sudut rangkap; (3) batasi r &gt; 0; (4) uji tanda f'(r*) &lt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat langkah menangkap seluruh kesalahan utama yang dibahas pada Subbab A sampai C.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan keempat ceklis berurutan pada setiap model baru.</p>
<h4>Contoh &amp; latihan</h4><p>Jika suatu soal memberi r' = 0,1 r (r^2/8 - 1/2), langkah (4) langsung menandai: f'(2) = +0,1 &gt; 0 -&gt; siklus batas TAK STABIL! Latihan: Bagaimana cara memperbaiki bila langkah (1) gagal (misal mu = 8)? Kunci: Beralih ke analisis koordinat Lienard (osilasi relaksasi) atau integrasi numerik.</p>
<h4>Batas Cakupan</h4><p>SOP validasi empat langkah metode rata-rata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Langsung menerima r* = 2 sebagai stabil tanpa menguji langkah (4).</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih pembuktian nilai &lt;cos^2 sin^2&gt; = 1/8 dan &lt;sin^4&gt; = 3/8 memakai identitas sudut rangkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca tidak perlu menghafal angka secara buta karena mampu menurunkannya kembali kapan saja.</p>
<h4>Poin bahasan</h4><p>sin^2 t = (1 - cos 2t) / 2; cos^2 t = (1 + cos 2t) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Mengkuadratkan (1 - cos 2t)/2 langsung memberi (1 - 2 cos 2t + cos^2 2t)/4.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil rata-rata suku demi suku (rata-rata cos 2t = 0, rata-rata cos^2 2t = 1/2).</p>
<h4>Contoh &amp; latihan</h4><p>&lt;sin^4 t&gt; = (1 - 0 + 1/2) / 4 = (3/2) / 4 = 3/8! Latihan: Dengan cara sama, hitung &lt;cos^4 t&gt; dan &lt;cos^2 t sin^2 t&gt;! Kunci: &lt;cos^4 t&gt; = (1 + 0 + 1/2)/4 = 3/8; &lt;cos^2 t sin^2 t&gt; = (1/4)&lt;1 - cos^2 2t&gt; = (1/4)(1/2) = 1/8.</p>
<h4>Batas Cakupan</h4><p>Penurunan mandiri bank rata-rata trigonometri.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa rata-rata &lt;cos^2(2t)&gt; tetap 1/2 (bukan 1/4!).</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan penskalaan parameter kecil ketika persamaan mengandung omega_0 != 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa mu_efektif = eps / omega_0 adalah angka pemutus yang benar.</p>
<h4>Poin bahasan</h4><p>x'' + eps (x^2 - 1) x' + omega_0^2 x = 0 -&gt; mu_eff = eps / omega_0.</p>
<h4>Definisi &amp; notasi</h4><p>Perhitungan tanpa normalisasi waktu selalu berisiko salah menganggap eps kecil padahal omega_0 juga kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio eps / omega_0 dan bandingkan terhadap batas aman 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x'' + 0,5(x^2 - 1)x' + 25x = 0: omega_0 = 5 -&gt; mu_eff = 0,5 / 5 = 0,10 (sangat kecil -&gt; aman!). Latihan: Jika 25x diganti 0,25x (omega_0 = 0,5), berapa mu_eff? Kunci: 0,5 / 0,5 = 1,0 (di batas atas hampiran orde dua!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju paket latihan bentuk osilator di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan bentuk osilator di Bab 14. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Membagi eps dengan omega_0^2 alih-alih omega_0.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan bentuk osilator</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan paket latihan mengonversi berbagai osilator tak linier ke sistem 2D, menghitung mu_eff, dan menentukan sifat titik asal (fokus vs simpul).</p>
<details>
<summary><h3>A. Soal parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Dua soal menormalkan persamaan dan menentukan jenis titik asal (0, 0) untuk parameter kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mengidentifikasi nilai eigen, omega_0, dan mu_eff.</p>
<h4>Poin bahasan</h4><p>Soal 1: x'' + 0,2(x^2 - 1)x' + 4x = 0. Soal 2: x'' + 0,6(x^2 - 4)x' + 9x = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Uji linearisasi di x = 0 segera memberi lambda = (c_0 +/- sqrt(c_0^2 - 4 omega_0^2)) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah ke sistem (x, y), hitung Jacobian di (0, 0), lalu klasifikasikan.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: linearisasi x'' - 0,2x' + 4x = 0 -&gt; mu_eff = 0,2/2 = 0,10; lambda = 0,1 +/- 1,997 i (fokus tak stabil!). Latihan: Selesaikan Soal 2! Kunci: linearisasi x'' - 2,4x' + 9x = 0 -&gt; lambda = 1,2 +/- 2,750 i (fokus tak stabil!); ambang redaman di |x| = 2.</p>
<h4>Batas Cakupan</h4><p>Latihan parameter kecil dan linearisasi asal.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal parameter sedang di Subbab B. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan 0,6 dengan -4 pada linearisasi Soal 2.</p>
</details>
<details>
<summary><h3>B. Soal parameter sedang</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi transisi fokus tak stabil ke simpul tak stabil pada x'' + mu(x^2 - 1)x' + 9x = 0 saat mu dinaikkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari nilai mu tepat saat diskriminan mu^2 - 36 berubah tanda.</p>
<h4>Poin bahasan</h4><p>lambda^2 - mu lambda + 9 = 0; diskriminan Delta = mu^2 - 36.</p>
<h4>Definisi &amp; notasi</h4><p>Transisi fokus &lt;-&gt; simpul selalu terjadi tepat di mu_eff = 2 (yaitu mu = 2 omega_0).</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan Delta = 0 untuk mu &gt; 0 lalu uji mu = 4 dan mu = 10.</p>
<h4>Contoh &amp; latihan</h4><p>Delta = 0 memberi mu = 6! Di mu = 4: Delta = -20 &lt; 0 (fokus tak stabil). Di mu = 10: Delta = +64 &gt; 0 -&gt; lambda = (10 +/- 8)/2 = 9 dan 1 (simpul tak stabil!). Latihan: Pada omega_0 = 5, pada mu berapa titik asal berubah menjadi simpul tak stabil? Kunci: mu = 2 x 5 = 10.</p>
<h4>Batas Cakupan</h4><p>Latihan transisi fokus-simpul pada mu sedang.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Menjawab batas fokus-simpul selalu mu = 2 meski omega_0 = 3.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Membedakan mana dari tiga osilator yang memenuhi syarat simetri ganjil dan Teorema Lienard.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyaring sistem dengan siklus batas unik dari sistem tanpa siklus.</p>
<h4>Poin bahasan</h4><p>A: x'' + (x^2 - 1)x' + x = 0. B: x'' + (x^2 + 1)x' + x = 0. C: x'' + (x - 1)x' + x = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Periksa kesimetrian (f genap) dan tanda f(0) &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji ketiga syarat dasar pada masing-masing A, B, dan C.</p>
<h4>Contoh &amp; latihan</h4><p>A: memenuhi seluruh syarat Lienard (1 siklus stabil unik!). B: f(x) selalu positif (tidak ada siklus, semua mati ke 0!). C: f(x) = x - 1 bukan fungsi genap (tidak simetris!). Latihan: Apakah A masih memiliki siklus stabil unik jika x diganti 4x? Kunci: Ya, karena g(x) = 4x tetap ganjil dan &gt; 0 untuk x &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Latihan penyaringan syarat Lienard.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Strogatz (2024), Ch. 7.4.</p>
<h4>Kesalahan umum</h4><p>Mengira f(x) = x - 1 memenuhi syarat fungsi genap Lienard.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Pembahasan verifikasi nilai eigen dan syarat Lienard untuk seluruh soal Subbab 14A sampai 14C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengecek ketelitian tanda diskriminan dan sifat fungsi ganjil/genap.</p>
<h4>Poin bahasan</h4><p>J(0, 0) = [[0, 1], [-omega_0^2, -c(0)]].</p>
<h4>Definisi &amp; notasi</h4><p>Trace J = -c(0) &gt; 0 memastikan semua sistem di 14A-B bertolak dari titik asal.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa hasil kali lambda_1 * lambda_2 = det J = omega_0^2 dan jumlah = tr J = -c(0).</p>
<h4>Contoh &amp; latihan</h4><p>Uji Soal 2 (14B, mu=10): lambda = 9 dan 1 -&gt; jumlah = 10 = mu (cocok!), kali = 9 = omega_0^2 (cocok!). Latihan: Lakukan uji jumlah dan kali untuk Soal 1 (14A)! Kunci: Jumlah = 0,1 + 0,1 = 0,2 = -c(0); kali = 0,01 + 3,99 = 4 = omega_0^2 (cocok!).</p>
<h4>Batas Cakupan</h4><p>Audit silang nilai eigen memakai trace dan determinan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan cek silang trace dan determinan sesudah menghitung rumus kuadrat.</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa nilai tak berdimensi mu_eff pada kedua soal Subbab 14A untuk memastikan keduanya sah dihitung dengan metode rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca selalu memverifikasi mu_eff &lt;&lt; 1 sebelum melangkah ke Bab 15.</p>
<h4>Poin bahasan</h4><p>Soal 1: mu_eff = 0,2/2 = 0,10. Soal 2: c(0) = -2,4 -&gt; mu_eff = 2,4/3 = 0,80.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan pada Soal 2, meski koefisien awal 0,6 tampak kecil, karena faktor (x^2 - 4) nilai mu_eff sebenarnya 0,80!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua nilai mu_eff terhadap ambang aman 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1 (0,10) sangat aman untuk hampiran orde dua; Soal 2 (0,80) masih di bawah 1 namun galat periodenya mulai terasa (~0,4%). Latihan: Bagaimana cara menghitung mu_eff Soal 2 dengan cepat? Kunci: Bagi |c(0)| = 2,4 dengan omega_0 = 3 -&gt; 0,80.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju paket latihan amplitudo siklus di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju paket latihan amplitudo siklus di Bab 15. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Melihat koefisien 0,6 di depan (x^2 - 4) lalu lupa mengalikan 4 saat mengecek parameter kecil.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan amplitudo siklus</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menyediakan paket latihan terstruktur menghitung amplitudo r*, periode T, dan kestabilan siklus batas memakai metode rata-rata.</p>
<details>
<summary><h3>A. Soal hampiran sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung r* dan kestabilannya untuk x'' + 0,1 (x^2 - 4) x' + x = 0 dan x'' + 0,2 (4x^2 - 1) x' + x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai bentuk umum r* = 2 a (dengan redaman proporsional x^2 - a^2).</p>
<h4>Poin bahasan</h4><p>Soal 1: x^2 - 4 (a = 2). Soal 2: 4(x^2 - 1/4) (a = 1/2).</p>
<h4>Definisi &amp; notasi</h4><p>Faktorkan koefisien di depan x^2 terlebih dulu agar pola (x^2 - a^2) langsung terlihat jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi a, hitung r* = 2a, lalu cek f'(r*) &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: a = 2 -&gt; r* = 4 (stabil!). Soal 2: 4(x^2 - 1/4) -&gt; a = 1/2 -&gt; r* = 2(1/2) = 1 (stabil!). Latihan: Berapa amplitudo siklus batas untuk x'' + 0,1(9x^2 - 16)x' + x = 0? Kunci: 9(x^2 - 16/9) -&gt; a = 4/3 -&gt; r* = 8/3 ≈ 2,67!</p>
<h4>Batas Cakupan</h4><p>Latihan cepat amplitudo dengan aturan faktorisasi a.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju soal pembanding di Subbab B. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Salah mengira koefisien 4 pada 4x^2 - 1 tidak memengaruhi amplitudo siklus.</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua osilator dengan nilai amplitudo r* = 2 yang sama tetapi parameter mu berbeda (mu = 0,1 vs mu = 0,8).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa r* sama, namun konstanta waktu menuju r* dan periode T berbeda.</p>
<h4>Poin bahasan</h4><p>tau_konvergen = 1 / mu; T ≈ 2 pi / (1 - mu^2 / 16).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin besar mu, semakin cepat osilator mengunci ke siklus batas tetapi semakin panjang periodenya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tau dan T untuk mu = 0,1 dan mu = 0,8 lalu bandingkan.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,1: tau = 10,0; T = 6,287. mu = 0,8: tau = 1,25 (8x lebih cepat mengunci!); T = 6,545 (4,1% lebih lambat!). Latihan: Pada mu berapa waktu konvergensi tau = 2 satuan waktu? Kunci: mu = 1/2 = 0,5.</p>
<h4>Batas Cakupan</h4><p>Perbandingan kecepatan konvergensi vs periode.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira memperbesar mu tidak memengaruhi kecepatan kembali ke siklus batas.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung r* dan kestabilan untuk osilator campuran yang tidak berpola kuadratik tunggal: x'' + 0,1 (x^2 - 1) x' + 4x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan dengan omega_0 = 2 != 1.</p>
<h4>Poin bahasan</h4><p>Normalisasi tau = 2t -&gt; mu_eff = 0,1/2 = 0,05 -&gt; r* = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Mengubah frekuensi alami ke omega_0 = 2 mengubah periode T ≈ 2 pi / 2 = pi ≈ 3,142 tanpa mengubah amplitudo r* = 2!</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan mu_eff, amplitudo r*, dan periode T ≈ (2 pi / omega_0) / (1 - mu_eff^2 / 16).</p>
<h4>Contoh &amp; latihan</h4><p>mu_eff = 0,05; r* = 2,00; T ≈ pi / (1 - 0,0025/16) ≈ 3,142 (hampir tepat pi!). Latihan: Berapa amplitudo kecepatan maksimum y_maks = |x'|_maks pada siklus batas itu? Kunci: Karena x ≈ 2 cos(2t), x' ≈ -4 sin(2t) -&gt; y_maks ≈ 4!</p>
<h4>Batas Cakupan</h4><p>Osilator dengan frekuensi alami omega_0 != 1.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menjawab kecepatan maksimum sama dengan amplitudo posisi 2 tanpa mengalikannya dengan omega_0 = 2.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Membahas pembuktian kembali r* = 2(4/3) = 8/3 pada Soal 15A (9x^2 - 16) langsung dari persamaan rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memverifikasi hasil cepat faktorisasi memakai integral baku Bab 8.</p>
<h4>Poin bahasan</h4><p>r' = 0,1 &lt;-r(9 r^2 cos^2 - 16) sin^2&gt; = 0,1 r [-(9/8) r^2 + 8].</p>
<h4>Definisi &amp; notasi</h4><p>Menyamakan (9/8) r^2 = 8 memberi r^2 = 64/9 -&gt; r* = 8/3 (eksak cocok!).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung turunan f'(r*) = 0,1 [-(27/8) r^2 + 8] di r^2 = 64/9.</p>
<h4>Contoh &amp; latihan</h4><p>f'(8/3) = 0,1 [-(27/8)(64/9) + 8] = 0,1 [-24 + 8] = -1,6 &lt; 0 (STABIL!). Latihan: Berapa konstanta waktu peluruhan mendekati r* = 8/3? Kunci: tau = 1 / 1,6 = 0,625 satuan waktu.</p>
<h4>Batas Cakupan</h4><p>Verifikasi analitik ganda hasil amplitudo dan kestabilan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 3 saat menurunkan -(9/8) r^3 menjadi -(27/8) r^2.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel rekap ketiga soal Bab 15 lengkap dengan r*, omega_0, y_maks, T, dan tau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format pelaporan lengkap karakteristik satu siklus batas.</p>
<h4>Poin bahasan</h4><p>Lima metrik wajib setiap osilator siklus batas.</p>
<h4>Definisi &amp; notasi</h4><p>Mencantumkan y_maks = omega_0 * r* melengkapi gambaran ukuran cincin di bidang fase (x, y).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi untuk Soal 15A (1 &amp; 2) serta Soal 15C.</p>
<h4>Contoh &amp; latihan</h4><p>15A-1: r*=4, omega=1, y_maks=4, T≈6,41, tau=2,5. 15C: r*=2, omega=2, y_maks=4, T≈3,14, tau=20. Latihan: Berapa rasio kelonjongan elips siklus batas (y_maks / r*) pada Soal 15C? Kunci: 4 / 2 = 2 (tepat sama dengan omega_0!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju soal cerita rangkaian berdenyut di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju soal cerita getaran rangkaian berdenyut di Bab 16. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira siklus batas di bidang (x, y) selalu berbentuk lingkaran saat omega_0 = 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita getaran rangkaian berdenyut</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan osilator Van der Pol pada rangkaian elektronik RLC tak linier berarus-tegangan kubik (tabung vakum/dioda terowongan).</p>
<details>
<summary><h3>A. Membaca model</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan persamaan arus/tegangan rangkaian RLC dengan resistor aktif tak linier V_R(i) = -alpha i + beta i^3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Van der Pol dalam arus i(t) dari hukum tegangan Kirchhoff.</p>
<h4>Poin bahasan</h4><p>L di'/dt + (-alpha i + beta i^3) + (1/C) integral i dt = 0 -&gt; L i'' + (-alpha + 3 beta i^2) i' + i/C = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Resistors aktif negatif (-alpha i) berperan memompa daya dari catu daya searah ke dalam osilasi!</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi seluruh persamaan dengan L dan kenali omega_0 = 1 / sqrt(LC) serta batas arus i_0 = sqrt(alpha / (3 beta)).</p>
<h4>Contoh &amp; latihan</h4><p>Misal L = 1 H, C = 1 F (omega_0 = 1 rad/s), alpha = 0,3 Ohm, beta = 0,1 Ohm/A^2. Maka persamaan menjadi i'' + 0,3(i^2 - 1)i' + i = 0! Latihan: Hitung nilai omega_0 bila L = 1 H dan C = 0,25 F! Kunci: omega_0 = 1 / sqrt(0,25) = 2 rad/s.</p>
<h4>Batas Cakupan</h4><p>Pemodelan rangkaian elektronik Van der Pol (Kirchhoff).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju penghampiran amplitudo di Subbab B. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Salah menurunkan suku beta i^3 menjadi beta i^2 i' (lupa faktor 3!).</p>
</details>
<details>
<summary><h3>B. Menghampiri</h3></summary>
<p><strong>Catatan:</strong> Menghitung amplitudo arus maksimum i_maks, tegangan puncak kapasitor, dan frekuensi kerja rangkaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan r* = 2 langsung ke besaran listrik ampere dan volt.</p>
<h4>Poin bahasan</h4><p>i(t) ≈ 2 i_0 cos(omega_0 t); dengan i_0 = sqrt(alpha / (3 beta)).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk contoh alpha = 0,3, beta = 0,1, didapat i_0 = 1 A sehingga arus puncak i_maks ≈ 2 A!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan parameter rangkaian ke rumus i_maks, mu_eff, dan T_hamp.</p>
<h4>Contoh &amp; latihan</h4><p>Pada L = 1 H, C = 1 F, alpha = 0,3, beta = 0,1: mu = 0,3 (parameter kecil sah!). i_maks ≈ 2 A. omega_hamp ≈ 1 - 0,09/16 = 0,9944 rad/s (f ≈ 0,158 Hz; T ≈ 6,319 s). Latihan: Jika beta dinaikkan 4x menjadi 0,4 Ohm/A^2, berapa arus puncak i_maks baru? Kunci: i_0 = sqrt(0,3/1,2) = 0,5 A -&gt; i_maks ≈ 1,0 A (turun setengahnya!).</p>
<h4>Batas Cakupan</h4><p>Penghampiran besaran listrik rangkaian osilator.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan teknis di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyamakan frekuensi sudut omega (rad/s) dengan frekuensi siklus f (Hz) tanpa membagi 2 pi.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bagaimana desainer rangkaian mengatur amplitudo (lewat rasio alpha/beta) dan frekuensi (lewat L dan C) hampir secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami keunggulan praktis desain osilator selama mu_eff kecil.</p>
<h4>Poin bahasan</h4><p>Selama mu_eff = alpha / (L omega_0) &lt;&lt; 1, frekuensi hampir murni ditentukan oleh 1/sqrt(LC).</p>
<h4>Definisi &amp; notasi</h4><p>Inilah alasan mengapa osilator harmonik aktif bekerja sangat stabil sebagai pembangkit sinyal sinus.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan tuas kendali amplitudo (alpha, beta) dari tuas kendali frekuensi (L, C).</p>
<h4>Contoh &amp; latihan</h4><p>Jika insinyur ingin menggandakan frekuensi tanpa mengubah arus puncak 2 A, cukup turunkan C menjadi seperempatnya (dari 1 F ke 0,25 F)! Latihan: Apakah mu_eff ikut mengecil saat omega_0 digandakan? Kunci: Ya, mu_eff turun setengahnya sehingga gelombang justru makin bersih menyerupai sinus!</p>
<h4>Batas Cakupan</h4><p>Prinsip desain terpisah (decoupled tuning) osilator.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan kewajaran di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menaikkan alpha berlebihan untuk memperbesar amplitudo hingga gelombang terdistorsi relaksasi.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keseimbangan daya rata-rata selama 1 siklus: daya yang dipompa resistor aktif = daya yang dibuang oleh suku beta i^3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan kekokohan hasil i_maks = 2 A melalui hukum fisika kekekalan daya.</p>
<h4>Poin bahasan</h4><p>Daya sesaat P(t) = -alpha i^2 + beta i^4; rata-rata &lt;P&gt; = -alpha (i_m^2 / 2) + beta (3 i_m^4 / 8).</p>
<h4>Definisi &amp; notasi</h4><p>Atur &lt;P&gt; = 0: 3 beta i_m^2 / 8 = alpha / 2 -&gt; i_m^2 = 4 alpha / (3 beta) -&gt; i_m = 2 sqrt(alpha / (3 beta))!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji angka alpha = 0,3, beta = 0,1, i_m = 2 A ke &lt;P&gt;.</p>
<h4>Contoh &amp; latihan</h4><p>Daya masuk: 0,3(4/2) = 0,60 W. Daya keluar: 0,1(3*16/8) = 0,1(6) = 0,60 W! Selisih tepat 0,00 W (seimbang sempurna!). Latihan: Berapa daya bersih bila arus sesaat hanya i_m = 1 A? Kunci: Masuk 0,15 W - keluar 0,0375 W = +0,1125 W (daya masuk &gt; keluar, amplitudo naik!).</p>
<h4>Batas Cakupan</h4><p>Uji kekekalan daya listrik rata-rata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun bentuk osilator di Subbab E. Sumber: Strogatz (2024), Ch. 7.1.</p>
<h4>Kesalahan umum</h4><p>Lupa faktor 3/8 pada rata-rata &lt;i^4&gt;.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun bentuk osilator</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan perubahan mu_eff bila induktor L dikecilkan dari 1 H menjadi 0,1 H (C tetap 1 F, alpha tetap 0,3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati bahwa memperkecil L menaikkan frekuensi sekaligus menaikkan mu_eff!</p>
<h4>Poin bahasan</h4><p>omega_0 = 1 / sqrt(0,1) = 3,162 rad/s; mu_eff = (alpha / L) / omega_0 = alpha / sqrt(L/C).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan rumus ringkas mu_eff = alpha * sqrt(C / L)!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi L = 0,1 H, C = 1 F, alpha = 0,3 ke rumus alpha * sqrt(C / L).</p>
<h4>Contoh &amp; latihan</h4><p>mu_eff = 0,3 * sqrt(1 / 0,1) = 0,3 * 3,162 = 0,949 (mendekati batas atas metode rata-rata!). Latihan: Berapa nilai C agar gelombang kembali sangat mulus (mu_eff = 0,3)? Kunci: sqrt(C/0,1) = 1 -&gt; C = 0,1 F.</p>
<h4>Batas Cakupan</h4><p>Analisis impedansi karakteristik Z = sqrt(L/C) terhadap mu_eff.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab F. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menurunkan L tanpa menyadari bahwa rasio C/L ikut melonjak.</p>
</details>
<details>
<summary><h3>F. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi satuan fisik mu_eff = alpha * sqrt(C / L) agar terbukti tak berdimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan rumus dengan analisis dimensi listrik.</p>
<h4>Poin bahasan</h4><p>[alpha] = Ohm; [sqrt(L/C)] = Ohm (impedansi karakteristik).</p>
<h4>Definisi &amp; notasi</h4><p>Hasil bagi Ohm / Ohm = 1 (murni tak berdimensi!).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan satuan alpha terhadap impedansi sqrt(L / C).</p>
<h4>Contoh &amp; latihan</h4><p>Pada L = 1 H, C = 1 F: Z_0 = sqrt(1/1) = 1 Ohm. Karena alpha = 0,3 Ohm, maka mu_eff = 0,3 / 1 = 0,3 (tak berdimensi sah!). Latihan: Berapa mu_eff bila rangkaian memiliki Z_0 = 100 Ohm dan alpha = 10 Ohm? Kunci: 10 / 100 = 0,10 (sangat kecil -&gt; mulus sinusoidal!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju penaksiran amplitudo akhir di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju penaksiran amplitudo akhir di Bab 17. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Melupakan uji satuan saat menurunkan parameter tak berdimensi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Menaksir amplitudo akhir</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menjelaskan cara menaksir amplitudo akhir r* dan waktu menuju keadaan tunak pada berbagai skenario gangguan serta batas presisi hampiran orde dua.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan taksiran amplitudo orde nol (r* = 2) melawan nilai numerik eksak untuk mu = 0,1; 0,5; 1,0; dan 5,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat fakta mengejutkan bahwa amplitudo puncak Van der Pol hampir selalu dekat 2,0 bahkan saat mu membesar!</p>
<h4>Poin bahasan</h4><p>Nilai numerik eksak puncak Van der Pol: mu=0,1 (~2,000), mu=0,5 (~2,003), mu=1,0 (~2,009), mu=5,0 (~2,021).</p>
<h4>Definisi &amp; notasi</h4><p>Meski bentuk gelombang berubah drastis menjadi gergaji tajam, ketinggian puncaknya hampir tidak pernah beranjak jauh dari 2,0!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan persen penyimpangan |r_num - 2| / r_num terhadap penyimpangan periode.</p>
<h4>Contoh &amp; latihan</h4><p>Di mu = 1,0: galat amplitudo hanya ~0,45% (2,000 vs 2,009) sementara galat periode orde nol 2 pi adalah 5,7% (6,283 vs 6,663)! Di mu = 5,0: amplitudo tetap ~2,021 (selisih ~1%) namun periode melonjak ke ~11,6! Latihan: Mengapa amplitudo Van der Pol jauh lebih stabil dari periodenya saat mu naik? Kunci: Karena titik balik kurva kubik Lienard selalu mengunci lompatan balik di sekitar x = +/- 2.</p>
<h4>Batas Cakupan</h4><p>Ketahanan taksiran amplitudo puncak r* ≈ 2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan kewajaran di Subbab B. Sumber: Strogatz (2024), Ch. 7.5-7.6.</p>
<h4>Kesalahan umum</h4><p>Menyangka galat amplitudo sama besarnya dengan galat periode saat mu = 5.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan waktu mencapai 95% amplitudo akhir (t_95) dari kondisi awal sangat kecil r_0 = 0,1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pemanasan (start-up time) osilator menggunakan solusi Bernoulli Bab 8B.</p>
<h4>Poin bahasan</h4><p>r(t) = 2 / sqrt(1 + (4/r_0^2 - 1) e^{-eps t}); target r = 1,90 (95% dari 2).</p>
<h4>Definisi &amp; notasi</h4><p>Waktu start-up sangat penting dalam perancangan pemancar radio dan jam elektronik.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi r = 1,90 dan r_0 = 0,1 ke persamaan Bernoulli lalu selesaikan untuk t_95.</p>
<h4>Contoh &amp; latihan</h4><p>4 / (1,9)^2 - 1 = 4/3,61 - 1 = 0,1080. Di t = 0: 4/0,01 - 1 = 399. Maka e^{-eps t_95} = 0,1080 / 399 = 0,0002707 -&gt; eps t_95 = -ln(0,0002707) = 8,215! Untuk eps = 0,2: t_95 = 8,215 / 0,2 = 41,1 satuan waktu! Latihan: Berapa waktu start-up bila eps diperbesar ke 0,4? Kunci: 8,215 / 0,4 = 20,5 satuan waktu (setengahnya!).</p>
<h4>Batas Cakupan</h4><p>Perhitungan eksak waktu start-up osilator.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menaksir waktu start-up hanya sebagai 1/eps padahal dari r_0 = 0,1 butuh sekitar 8,2/eps.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pertukaran desain (trade-off) utama antara kemurnian gelombang sinus (mu kecil) dan kecepatan start-up (mu besar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih nilai mu optimal sesuai kebutuhan aplikasi.</p>
<h4>Poin bahasan</h4><p>mu kecil: gelombang sinus murni, tetapi start-up lambat (8,2/mu). mu besar: start-up kilat, gelombang terdistorsi.</p>
<h4>Definisi &amp; notasi</h4><p>Insinyur sering memilih titik kompromi di sekitar mu = 0,1 hingga 0,3.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua metrik untuk mu = 0,05 vs mu = 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,05: T sangat dekat 2 pi (galat 0,02%) namun start-up t_95 = 164 s! mu = 0,5: start-up hanya t_95 = 16,4 s (10x lebih cepat!) namun periode melenceng ~1,6%. Latihan: Nilai mu mana yang lebih baik untuk osilator audio presisi tinggi? Kunci: mu kecil (0,05-0,1) agar distorsi harmonik ke-3 minimal.</p>
<h4>Batas Cakupan</h4><p>Trade-off kemurnian sinus vs waktu start-up.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menaikkan mu demi start-up cepat tanpa mengecek distorsi harmonik ke-3.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan spesifikasi akhir osilator: r_maks | T_hamp | t_95 (r_0=0,1) | Rasio Harmonik ke-3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan hasil analisis sebagai lembar spesifikasi teknis.</p>
<h4>Poin bahasan</h4><p>Empat kolom spesifikasi teknis osilator.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Van der Pol, besar amplitudo harmonik ke-3 sin(3t) orde pertama sebanding dengan (mu * r^3) / 32 = mu / 4.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung komponen harmonik ke-3 untuk mu = 0,1 dan mu = 0,4.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,1: r*=2,00 | T=6,287 | t_95=82,2 | harmonik ke-3 ≈ 0,1/4 = 0,025 (1,25% dari 2,00!). mu = 0,4: r*=2,00 | T=6,347 | t_95=20,5 | harmonik ke-3 ≈ 0,4/4 = 0,10 (5% dari 2,00!). Latihan: Berapa nilai mu maksimum agar harmonik ke-3 &lt;= 2,5% dari amplitudo dasar? Kunci: mu / 8 &lt;= 0,025 -&gt; mu &lt;= 0,20!</p>
<h4>Batas Cakupan</h4><p>Lembar spesifikasi teknis lengkap termasuk THD kasar.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan parameter kecil di Subbab E. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan besar distorsi harmonik ke-3 saat menaikkan mu.</p>
</details>
<details>
<summary><h3>E. Memeriksa parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali rumus rasio harmonik ke-3 terhadap amplitudo dasar: (mu / 4) / 2 = mu / 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan pembagian 2 saat membandingkan amplitudo harmonik ke-3 terhadap r* = 2.</p>
<h4>Poin bahasan</h4><p>Dari Bab 7B: x_1 memuat suku -(a^3 / 32) sin(3t). Pada a = 2: -(8/32) = -1/4.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio terhadap amplitudo dasar a = 2 adalah (mu/4) / 2 = mu / 8.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rasio mu / 8 untuk mu = 0,16.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = 0,16: amplitudo harmonik ke-3 = 0,16 / 4 = 0,04; rasio terhadap dasar 2,00 adalah 0,04 / 2,00 = 0,02 (2,0%!). Latihan: Jika mu = 0,8, berapa persen perkiraan harmonik ke-3? Kunci: 0,8 / 8 = 0,10 (10%!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus osilator elektronik di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus terpadu osilator elektronik di Bab 18. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo harmonik ke-3 adalah mu/4 sebagai rasio (melupakan pembagi a = 2).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus osilator elektronik</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menutup Buku 27 dan Rumpun 06 dengan satu kajian kasus perancangan terpadu: merancang dan memverifikasi osilator RLC aktif Van der Pol untuk target 100 Hz dan arus puncak 10 mA.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Membaca spesifikasi target desain: frekuensi f = 100 Hz (omega_0 = 200 pi ≈ 628,3 rad/s), arus puncak i_maks = 10 mA, induktor L = 10 mH, dan batas harmonik ke-3 &lt;= 2,5%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan parameter kapasitansi C dan parameter tak berdimensi mu maksimum dari spesifikasi.</p>
<h4>Poin bahasan</h4><p>omega_0 = 1 / sqrt(LC) -&gt; C = 1 / (L omega_0^2).</p>
<h4>Definisi &amp; notasi</h4><p>Target harmonik ke-3 &lt;= 2,5% langsung membatasi mu_eff &lt;= 8 * 0,025 = 0,20.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai C, impedansi karakteristik Z_0 = sqrt(L / C), dan batas maksimum alpha.</p>
<h4>Contoh &amp; latihan</h4><p>omega_0^2 = (628,32)^2 ≈ 394.784. C = 1 / (0,01 * 394.784) ≈ 253,3 uF! Impedansi Z_0 = sqrt(0,01 / 0,0002533) ≈ 6,283 Ohm. Untuk mu_eff = 0,20: alpha_maks = 0,20 * 6,283 = 1,257 Ohm! Latihan: Berapa nilai alpha jika desainer memilih mu_eff = 0,10 agar gelombang lebih murni? Kunci: 0,10 * 6,283 = 0,628 Ohm.</p>
<h4>Batas Cakupan</h4><p>Penurunan komponen awal rangkaian dari spesifikasi target.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju analisis lengkap di Subbab B. Sumber: Strogatz (2024), Ch. 7.1 &amp; 7.6.</p>
<h4>Kesalahan umum</h4><p>Lupa mengubah mH (10^{-3} H) dan mA (10^{-3} A) ke satuan SI dasar.</p>
</details>
<details>
<summary><h3>B. Menganalisis</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai koefisien nonlinier beta, frekuensi kerja terkoreksi, waktu start-up t_95 (dari 0,5 mA), dan harmonik ke-3 pada pilihan desain mu_eff = 0,15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatukan seluruh rumus Buku 27 ke dalam satu desain elektronik nyata.</p>
<h4>Poin bahasan</h4><p>i_maks = 2 sqrt(alpha / (3 beta)) = 0,010 A -&gt; beta = 4 alpha / (3 * 0,010^2).</p>
<h4>Definisi &amp; notasi</h4><p>Dengan mu_eff = 0,15: alpha = 0,15 * 6,283 = 0,9425 Ohm.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung beta, omega_aktual, waktu start-up t_95 (dalam ms), dan persen harmonik ke-3.</p>
<h4>Contoh &amp; latihan</h4><p>beta = 4(0,9425) / (0,0003) = 12.566 Ohm/A^2. Frekuensi aktual: f = 100 * (1 - 0,15^2/16) = 99,86 Hz! Waktu start-up (r_0 = 0,5/5 = 0,1; Bab 17B memberi mu_eff * tau_95 = 8,215): tau_95 = 8,215 / 0,15 = 54,77 radian -&gt; t_95 = 54,77 / 628,32 = 87,2 ms! Harmonik ke-3 = 0,15 / 8 = 1,875% (memenuhi &lt;= 2,5%!). Latihan: Apa yang terjadi jika alpha dinaikkan ke 1,25 Ohm (mu_eff = 0,20)? Kunci: Start-up lebih cepat (65,4 ms), namun harmonik ke-3 naik tepat ke batas 2,5%.</p>
<h4>Batas Cakupan</h4><p>Verifikasi menyeluruh seluruh spesifikasi target desain.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan teknis di Subbab C. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Melupakan konversi waktu tak berdimensi tau_95 ke milidetik (membagi omega_0).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan kelayakan desain mu_eff = 0,15 karena lolos seluruh spesifikasi dengan margin aman terhadap batas harmonik ke-3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menilai keunggulan margin 0,625 poin persen di bawah batas 2,5% terhadap toleransi komponen nyata.</p>
<h4>Poin bahasan</h4><p>Harmonik: 1,875% vs batas 2,5%. Frekuensi: 99,86 Hz (selisih -0,14% dari 100 Hz). Start-up: 87,2 ms.</p>
<h4>Definisi &amp; notasi</h4><p>Jika kapasitor komersial memiliki toleransi +/- 5%, frekuensi akan bergeser sekitar +/- 2,5% sehingga perlu trimmer tuning.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap metrik hasil desain terhadap target spesifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Keputusan: desain mu_eff = 0,15 diterima. Untuk mengoreksi pergeseran -0,14% akibat efek nonlinier, cukup kecilkan C sedikit sekitar 0,28% (dari 253,3 uF ke 252,6 uF). Latihan: Berapa perubahan persentase f jika C diturunkan 0,28%? Kunci: Karena f berbanding terbalik dengan sqrt(C), f naik sekitar +0,14% kembali tepat ke 100,00 Hz!</p>
<h4>Batas Cakupan</h4><p>Validasi toleransi dan kompensasi frekuensi desain.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan teknik akhir di Subbab D. Sumber: Strogatz (2024), Ch. 7.6.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan margin toleransi komponen nyata saat mengklaim target tepat terpenuhi.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan ringkas rancangan osilator satu paragraf lengkap berisi BOM komponen, kinerja hampiran, margin harmonik, dan saran uji bangku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum kajian kasus rekayasa secara jernih dan meyakinkan.</p>
<h4>Poin bahasan</h4><p>BOM: L = 10 mH, C = 252,6 uF, alpha = 0,942 Ohm, beta = 12.566 Ohm/A^2.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan wajib mencantumkan bahwa perhitungan didasarkan pada metode rata-rata orde dua (sangat akurat di mu_eff = 0,15).</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai komponen, kinerja (i_maks, f, t_95, THD), dan saran verifikasi osiloskop.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Osilator Van der Pol 100 Hz / 10 mA dirancang memakai L = 10 mH, C = 252,6 uF, alpha = 0,942 Ohm, dan beta = 12.566 Ohm/A^2 (mu_eff = 0,15). Hasil metode rata-rata memprediksi arus puncak 10 mA, frekuensi terkoreksi 100,0 Hz, waktu start-up 87,2 ms (dari 0,5 mA), serta harmonik ke-3 sebesar 1,88% (aman di bawah batas 2,5%). Disarankan verifikasi osiloskop dan FFT sebelum produksi.' Latihan: Sebutkan 1 alat ukur wajib untuk memverifikasi nilai harmonik ke-3 di laboratorium! Kunci: Penganalisis spektrum (FFT pada osiloskop).</p>
<h4>Batas Cakupan</h4><p>Laporan desain akhir osilator elektronik.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir Buku 27 dan Rumpun 06 di Subbab E. Sumber: Strogatz (2024), Ch. 7.1 &amp; 7.6.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hasil desain tanpa menyebutkan batas toleransi atau rencana pengujian laboratorium.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 27 (redaman bergantung simpangan, Teorema Lienard, metode perturbasi, metode rata-rata, osilator terpaksa, dan desain RLC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta utuh penutup Rumpun 06 (Sistem Nonlinier, Stabilitas, dan Kekacauan).</p>
<h4>Poin bahasan</h4><p>Buku 25 (Bifurkasi) -&gt; Buku 26 (Kekacauan &amp; Atraktor) -&gt; Buku 27 (Osilator Van der Pol &amp; Rata-rata).</p>
<h4>Definisi &amp; notasi</h4><p>Tiga buku terakhir membentuk satu kesatuan utuh analisis kualitatif, global, dan asimtotik sistem nonlinier.</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan rumus inti R* = 2a, omega ≈ 1 - mu^2/16, dan mu_eff = eps / omega_0.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 27: Van der Pol memiliki siklus batas unik stabil (Lienard); pada mu kecil r* ≈ 2, omega ≈ 1 - mu^2/16, harmonik ke-3 ≈ mu/8, dan start-up t_95 ≈ 8,215/mu; bila ditambah gaya luar periodik, sistem naik ke 3D dan berpotensi mengunci frekuensi maupun menjadi kacau. Latihan: Sebutkan satu alasan utama mengapa metode rata-rata hanya sah saat mu_eff &lt;&lt; 1! Kunci: Karena hanya pada mu_eff &lt;&lt; 1 amplitudo berubah lambat dibanding periode sehingga solusi dekat sinus.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 27.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 27 dan menuntaskan paket 3 berkas Rumpun 06 Persamaan Diferensial. Sumber: Strogatz (2024), Ch. 7 &amp; 8; Boyce &amp; DiPrima (2017), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Melupakan batas validitas mu_eff saat mengutip rumus-rumus hampiran buku ini.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks sistem dinamik nonlinier, persamaan diferensial, dan kekacauan yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Strogatz, S. H. (2024). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (3rd ed., Ch. 7 Limit Cycles &amp; Weakly Nonlinear Oscillators). CRC Press / Chapman &amp; Hall.</li>
<li>Boyce, W. E., &amp; DiPrima, R. C. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Ch. 9 Nonlinear Differential Equations and Stability). Wiley.</li>
</ul>
</details>
