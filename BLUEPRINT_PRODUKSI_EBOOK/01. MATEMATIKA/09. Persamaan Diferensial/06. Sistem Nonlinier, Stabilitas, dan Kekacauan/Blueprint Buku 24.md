<h1>Siklus Batas dan Teorema Poincare-Bendixson</h1>
<p>Cetak biru ini merancang buku <strong>Siklus Batas dan Teorema Poincare-Bendixson</strong> (Buku 24, Rumpun 06 Sistem Nonlinier, Stabilitas, dan Kekacauan) yang berfokus pada identifikasi siklus batas vs pusat, kestabilan orbital, Teorema Poincaré–Bendixson, konstruksi daerah terperangkap, indeks Poincaré, kriteria Bendixson–Dulac, estimasi amplitudo, serta kajian kasus model glikolisis Sel'kov.</p>
<h2>Daftar Bab Buku 24</h2>
<ol>
<li>Bab 1: Gagasan siklus batas</li>
<li>Bab 2: Beda siklus batas dan pusat</li>
<li>Bab 3: Siklus batas stabil dan tak stabil</li>
<li>Bab 4: Teorema Poincare-Bendixson</li>
<li>Bab 5: Menyusun daerah terperangkap</li>
<li>Bab 6: Medan vektor pada batas daerah</li>
<li>Bab 7: Indeks titik seimbang</li>
<li>Bab 8: Menghitung indeks kurva tertutup</li>
<li>Bab 9: Indeks dan keberadaan siklus</li>
<li>Bab 10: Kriteria Bendixon negatif</li>
<li>Bab 11: Menaksir letak siklus</li>
<li>Bab 12: Tabel pemeriksaan daerah</li>
<li>Bab 13: Kesalahan umum siklus batas</li>
<li>Bab 14: Latihan identifikasi siklus</li>
<li>Bab 15: Latihan daerah terperangkap</li>
<li>Bab 16: Soal cerita osilasi berkelanjutan</li>
<li>Bab 17: Menaksir amplitudo siklus</li>
<li>Bab 18: Kajian kasus siklus pada model interaksi</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan siklus batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan orbit periodik terisolasi (siklus batas) pada sistem otonom planar dan alasan mengapa ia mustahil muncul pada sistem linier.</p>
<details>
<summary><h3>A. Definisi orbit periodik dan siklus batas</h3></summary>
<p><strong>Catatan:</strong> Membedakan lintasan tertutup umum dari siklus batas yang terisolasi di lingkungan sekitarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan siklus batas pada bidang fase ℝ² secara tepat.</p>
<h4>Poin bahasan</h4><p>Solusi periodik x(t + T) = x(t); keterisolasian orbit; sistem otonom planar.</p>
<h4>Definisi &amp; notasi</h4><p>Orbit tertutup Γ disebut siklus batas (limit cycle) jika terdapat lingkungan terbuka di sekitar Γ yang tidak memuat orbit tertutup lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap lintasan di dekat Γ bergerak mendekati atau menjauhi Γ saat t → +∞ atau t → −∞; jika ya, Γ terisolasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem polar r′ = r(1 − r²), θ′ = 1, lingkaran r = 1 adalah orbit periodik berperiode T = 2π. Karena r′ > 0 untuk 0 < r < 1 dan r′ < 0 untuk r > 1, seluruh lintasan tetangga mendekati r = 1 sehingga r = 1 adalah siklus batas stabil. Latihan: tentukan periode dan jenis keterisolasian untuk r′ = r(4 − r²), θ′ = 2.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas sistem otonom planar ℝ²; atraktor periodik dan aneh di ℝ³ dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi seluruh Buku 24 setelah dasar linearisasi di Buku 22 dan Lyapunov di Buku 23 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap kurva tertutup pada potret fase otomatis merupakan siklus batas.</p>
</details>
<details>
<summary><h3>B. Mengapa sistem linier tidak memiliki siklus batas?</h3></summary>
<p><strong>Catatan:</strong> Membuktikan dengan sifat penskalaan homogen bahwa orbit periodik linier selalu datang dalam keluarga kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa siklus batas adalah fenomena khas sistem nonlinier.</p>
<h4>Poin bahasan</h4><p>Prinsip homogenitas cx(t); pusat linier (center); keluarga elips kontinu.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x(t) solusi periodik sistem linier x′ = Ax, maka cx(t) juga solusi periodik untuk setiap skalar c > 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membantah keberadaan siklus batas linier, ambil c = 1 + ε (ε kecil tak nol) untuk menemukan orbit tertutup lain sedekat yang diinginkan dari x(t).</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator harmonik x₁′ = x₂, x₂′ = −x₁, setiap lingkaran x₁² + x₂² = r₀² (r₀ > 0) adalah orbit periodik. Karena untuk r₀ = 1 selalu ada r₀ = 1,01 di dekatnya, lingkaran r₀ = 1 bukan siklus batas! Latihan: tunjukkan hal yang sama untuk elips 4x₁² + x₂² = c pada x₁′ = x₂, x₂′ = −4x₁.</p>
<h4>Batas Cakupan</h4><p>Sistem linier tetap dapat memiliki pusat dengan keluarga orbit periodik tak terisolasi.</p>
<h4>Keterkaitan</h4><p>Memperjelas batas antara Rumpun 05 dan sistem nonlinier Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyebut titik pusat pada osilator harmonik sebagai siklus batas.</p>
</details>
<details>
<summary><h3>C. Mengapa osilasi tak teredam di alam memerlukan siklus batas?</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan ketahanan amplitudo osilasi biologis dan rekayasa terhadap gangguan kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan sifat penarik siklus batas dengan kestabilan ritme nyata.</p>
<h4>Poin bahasan</h4><p>Ketahanan terhadap perturbasi; amplitudo intrinsik; osilator mandiri (self-sustained oscillator).</p>
<h4>Definisi &amp; notasi</h4><p>Sistem berosilasi mandiri selalu kembali ke amplitudo tertentu setelah diganggu kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan efek gangguan Δr = 0,2 pada pusat linier (amplitudo bergeser permanen ke r + 0,2) vs siklus batas stabil (amplitudo kembali meluruh ke r*).</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), θ′ = 1, jika sistem berada di r = 1 lalu diganggu menjadi r(0) = 1,5, karena r′(1,5) = −1,875 &lt; 0 jari-jari segera menyusut kembali menuju 1. Latihan: hitung laju awal r′ saat gangguan menurunkan jari-jari ke r(0) = 0,5.</p>
<h4>Batas Cakupan</h4><p>Model rinci osilator Van der Pol menggunakan pendekatan rata-rata dibahas khusus di Buku 27.</p>
<h4>Keterkaitan</h4><p>Menjadi motivasi praktis bagi studi kasus osilasi Bab 16 dan 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo siklus batas ditentukan oleh syarat awal seperti pada osilator linier.</p>
</details>
<details>
<summary><h3>D. Konversi sistem polar ke Kartesius dan sebaliknya</h3></summary>
<p><strong>Catatan:</strong> Melatih transformasi r² = x² + y² dan θ = arctan(y/x) untuk menganalisis siklus batas lingkaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rr′ = xx′ + yy′ dan r²θ′ = xy′ − yx′ secara cepat.</p>
<h4>Poin bahasan</h4><p>Koordinat polar (r, θ); identitas diferensial radial dan sudut.</p>
<h4>Definisi &amp; notasi</h4><p>rr′ = xx′ + yy′ dan r²θ′ = xy′ − yx′.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung xx′ + yy′ untuk memperoleh persamaan r′, dan xy′ − yx′ untuk memperoleh θ′.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x′ = y + x(1 − x² − y²), y′ = −x + y(1 − x² − y²): xx′ + yy′ = (x²+y²)(1 − x² − y²) = r²(1 − r²) ⇒ r′ = r(1 − r²), dan xy′ − yx′ = −(x²+y²) ⇒ θ′ = −1 (berputar searah jarum jam!). Latihan: ubah x′ = −y + x(4 − x² − y²), y′ = x + y(4 − x² − y²) ke koordinat polar.</p>
<h4>Batas Cakupan</h4><p>Sangat efektif untuk sistem dengan simetri rotasi; sistem tak simetris dianalisis dengan daerah terperangkap (Bab 5).</p>
<h4>Keterkaitan</h4><p>Alat hitung utama pada Bab 2, 3, 14, dan 15 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor pembagi r pada rr′ = r²(1 − r²) atau salah tanda pada xy′ − yx′.</p>
</details>
<details>
<summary><h3>E. Mengidentifikasi titik seimbang di dalam orbit tertutup</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan fakta topologis bahwa setiap orbit tertutup pada bidang pasti melingkupi minimal satu titik seimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan titik seimbang sebagai petunjuk awal mencari letak siklus batas.</p>
<h4>Poin bahasan</h4><p>Interior orbit tertutup; keberadaan titik setimbang; peran indeks Poincaré (Bab 7–9).</p>
<h4>Definisi &amp; notasi</h4><p>Jika Γ kurva tertutup sederhana yang dibentuk orbit periodik di ℝ², interior Γ selalu memuat sedikitnya satu titik seimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari seluruh titik seimbang (x′, y′) = (0, 0) terlebih dahulu; jika tidak ada satu pun titik seimbang di bidang, maka siklus batas tidak mungkin ada!</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = 1 + y², y′ = −x + y tidak memiliki titik seimbang karena 1 + y² ≥ 1 &gt; 0 untuk semua y ∈ ℝ; akibatnya sistem ini pasti tidak memiliki siklus batas! Latihan: periksa apakah x′ = e<sup>x</sup> + y², y′ = x − y dapat memiliki orbit periodik.</p>
<h4>Batas Cakupan</h4><p>Syarat perlu saja; memiliki titik seimbang belum menjamin adanya siklus batas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi menuju teori indeks Bab 7–9 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mencari siklus batas menggunakan simulasi numerik pada sistem yang tidak mempunyai titik seimbang sama sekali.</p>
</details>
<details>
<summary><h3>F. Ringkasan prasyarat stabilitas dan notasi bidang fase</h3></summary>
<p><strong>Catatan:</strong> Menyelaraskan notasi medan vektor f(x), matriks Jacobian J, dan himpunan limit ω sebelum masuk ke Bab 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan penguasaan prasyarat dari Buku 22 dan Buku 23.</p>
<h4>Poin bahasan</h4><p>Notasi x = (x, y)ᵀ, f = (f₁, f₂)ᵀ, Γ, div f, ind_Γ(f), dan daerah terperangkap R.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem otonom planar ditulis x′ = f₁(x, y), y′ = f₂(x, y) dengan f ∈ C¹(ℝ², ℝ²).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kembali cara menghitung matriks Jacobian J = [[∂f₁/∂x, ∂f₁/∂y], [∂f₂/∂x, ∂f₂/∂y]] dan nilai eigennya di titik seimbang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada titik asal (0, 0) sistem x′ = y + x(1 − x² − y²), y′ = −x + y(1 − x² − y²), Jacobiannya J(0, 0) = [[1, 1], [−1, 1]] dengan nilai eigen λ = 1 ± i (spiral tak stabil!). Latihan: hitung J(0, 0) untuk sistem dengan tanda minus di depan suku (1 − x² − y²).</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang bukti penuh teorema Hartman–Grobman (Buku 22) maupun fungsi Lyapunov (Buku 23).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 22 dan Buku 23 ke seluruh Bab 2–18 buku ini (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Menggunakan linearisasi di titik asal untuk menyimpulkan keberadaan siklus batas tanpa memeriksa perilaku di jarak jauh.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Beda siklus batas dan pusat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara tajam antara pusat (keluarga orbit periodik kontinu) dan siklus batas (orbit periodik terisolasi).</p>
<details>
<summary><h3>A. Karakteristik pusat pada sistem konservatif</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana besaran kekal energi E(x, y) menghasilkan keluarga orbit tertutup bersarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji keberadaan pusat menggunakan fungsi energi kekal konstan sepanjang lintasan.</p>
<h4>Poin bahasan</h4><p>Sistem konservatif / Hamiltonian; kontur tingkat E(x, y) = c.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dE/dt = (∂E/∂x)x′ + (∂E/∂y)y′ ≡ 0, setiap kurva tingkat tertutup E(x, y) = c yang tidak memuat titik seimbang adalah orbit periodik.</p>
<h4>Rumus &amp; prosedur</h4><p>Integralkan persamaan dy/dx = y′/x′ untuk menemukan E(x, y); bila kontur di sekitar titik seimbang membentuk oval tertutup, titik itu pusat (bukan siklus batas).</p>
<h4>Contoh &amp; latihan</h4><p>Bandul tak teredam x′ = y, y′ = −sin x memiliki energi kekal E(x, y) = ½y² − cos x. Untuk −1 &lt; E &lt; 1 terbentuk keluarga kontinu oval tertutup di sekitar (0, 0). Karena bersarang kontinu, tak satu pun merupakan siklus batas! Latihan: periksa E(x, y) untuk x′ = y, y′ = −x − x³.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup sistem konservatif; osilator berdisipasi tidak memiliki energi kekal.</p>
<h4>Keterkaitan</h4><p>Memperjelas batas terhadap analisis Lyapunov di Buku 23 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap orbit periodik nonlinier (seperti bandul tanpa gesekan) adalah siklus batas.</p>
</details>
<details>
<summary><h3>B. Karakteristik pusat pada sistem reversibel</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan simetri pembalikan waktu (t → −t, y → −y) yang juga dapat melahirkan keluarga pusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali invariansi sistem terhadap pencerminan sumbu x diikuti pembalikan waktu.</p>
<h4>Poin bahasan</h4><p>Sistem reversibel; simetri refleksi (x, y, t) → (x, −y, −t).</p>
<h4>Definisi &amp; notasi</h4><p>Sistem disebut reversibel jika substitusi x → x, y → −y, t → −t membiarkan persamaan tak berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika lintasan berawal pada sumbu x dan kembali memotong sumbu x, simetri menjamin ia tertutup sempurna (bukan spiral!).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = y, y′ = −x + y² tidak konservatif sederhana tetapi invarian terhadap (x, y, t) → (x, −y, −t). Titik (0, 0) berjenis pusat nonlinier dengan orbit tertutup bersarang. Latihan: uji reversibilitas x′ = y, y′ = −x − x²y.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi lengkap pusat isokron.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman bahwa tidak semua pusat berasal dari energi Hamiltonian (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Langsung menyimpulkan titik asal ber-λ = ±i pada sistem nonlinier pasti berupa pusat (padahal bisa spiral lemah!).</p>
</details>
<details>
<summary><h3>C. Uji perbedaan sensitivitas terhadap gangguan kecil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan respons orbit tertutup terhadap perubahan kecil syarat awal maupun koefisien model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan ketahanan struktural siklus batas vs kerapuhan pusat.</p>
<h4>Poin bahasan</h4><p>Kestabilan struktural; efek redaman kecil ε &gt; 0 pada pusat.</p>
<h4>Definisi &amp; notasi</h4><p>Penambahan suku redaman −εy sekecil apa pun mengubah pusat menjadi spiral stabil, tetapi siklus batas hiperbolik tetap bertahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan suku −εy (ε = 0,01) pada sistem: jika seluruh orbit tertutup hancur menjadi spiral, awalnya adalah pusat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bandul x′ = y, y′ = −sin x − 0,01y, seluruh oval energi berubah menjadi spiral menuju (0, 0). Sebaliknya pada r′ = r(1 − r²) − 0,01r, siklus batas hanya bergeser sedikit ke r* = √0,99 ≈ 0,995! Latihan: hitung r* baru bila redaman dinaikkan menjadi ε = 0,19.</p>
<h4>Batas Cakupan</h4><p>Teori stabilitas struktural penuh Peixoto berada pada literatur lanjut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kestabilan siklus batas ke Bab 3 dan bifurkasi Bab 25 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan efek pembulatan numerik saat mensimulasikan sistem pusat (sering tampak seperti spiral semu).</p>
</details>
<details>
<summary><h3>D. Perilaku suku radial pada sistem polar</h3></summary>
<p><strong>Catatan:</strong> Menggunakan akar-akar f(r) pada r′ = f(r), θ′ = g(r) untuk membedakan pusat dan siklus batas dalam sekejap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji f(r) ≡ 0 (pusat) vs akar terisolasi f(r*) = 0 (siklus batas).</p>
<h4>Poin bahasan</h4><p>Akar terisolasi f(r*) = 0; pergantian tanda f(r).</p>
<h4>Definisi &amp; notasi</h4><p>Pada r′ = f(r) dengan θ′ ≠ 0, setiap akar positif terisolasi r* &gt; 0 membentuk siklus batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan f(r); bila f(r) ≡ 0 semua lingkaran adalah pusat; bila f(r) memiliki akar positif diskret r*, tiap akar adalah siklus batas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r′ = r sin(πr), θ′ = 1, terdapat siklus batas pada r = 1, 2, 3, … yang masing-masing terisolasi dan bergantian stabil–tak stabil! Latihan: tentukan kestabilan r = 1, r = 2, dan r = 3.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bila persamaan sudut θ′ tidak bernilai nol pada lingkaran r = r*.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 3 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sistem dengan tak hingga banyak siklus batas (r = 1, 2, 3, …) bukan siklus batas karena jumlahnya banyak.</p>
</details>
<details>
<summary><h3>E. Tabel perbandingan langsung pusat vs siklus batas</h3></summary>
<p><strong>Catatan:</strong> Menyajikan ringkasan lima pembeda utama antara pusat dan siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan contoh orbit periodik dengan cepat.</p>
<h4>Poin bahasan</h4><p>Keterisolasian, ketergantungan amplitudo pada x₀, ketahanan perturbasi, keberadaan E(x,y), dan divergensi.</p>
<h4>Definisi &amp; notasi</h4><p>Kelima kriteria bekerja serentak untuk memastikan diagnosis bebas keraguan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda divergen: bila sistem memiliki ∫∫ div f dA = 0 di seluruh keluarga, ia konservatif; bila lintasan tetangga meluruh ke Γ, ia siklus batas.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan x′ = y, y′ = −x (amplitudo = √(x₀² + y₀²), bergantung x₀ → pusat) vs r′ = r(1 − r²), θ′ = 1 (amplitudo = 1 untuk semua r₀ &gt; 0 → siklus batas). Latihan: klasifikasikan r′ = 0, θ′ = 1 + r².</p>
<h4>Batas Cakupan</h4><p>Ringkasan konseptual planar.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum klasifikasi kestabilan Bab 3 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mencampur istilah stabil netral (pusat) dengan stabil asimtotik orbital (siklus batas stabil).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Siklus batas stabil dan tak stabil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari tiga jenis kestabilan siklus batas (stabil, tak stabil, semistabil) menggunakan uji tanda radial dan peta Poincaré.</p>
<details>
<summary><h3>A. Klasifikasi stabil, tak stabil, dan semistabil</h3></summary>
<p><strong>Catatan:</strong> Menentukan jenis kestabilan dari arah lintasan di sisi dalam (r &lt; r*) dan luar (r &gt; r*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap siklus batas dari grafik r′ = f(r).</p>
<h4>Poin bahasan</h4><p>Siklus stabil (attracting); tak stabil (repelling); semistabil (half-stable).</p>
<h4>Definisi &amp; notasi</h4><p>Γ stabil bila kedua sisi mendekat (+ | −); tak stabil bila kedua sisi menjauh (− | +); semistabil bila satu sisi mendekat dan sisi lain menjauh (+ | + atau − | −).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat garis fase satu dimensi untuk r &gt; 0 dan petakan panah di kiri dan kanan r*.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r)²(3 − r), θ′ = 1: tanda pada (0,1) positif, (1,3) positif, (3,∞) negatif. Maka r = 1 semistabil (menarik dari dalam, menolak di luar) dan r = 3 stabil! Latihan: klasifikasikan r = 1 dan r = 2 pada r′ = r(r − 1)(2 − r), θ′ = 1.</p>
<h4>Batas Cakupan</h4><p>Tanda panah pada sumbu r tepat analog dengan analisis garis fase 1D di Buku 03.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan keterampilan garis fase dari Buku 03 pada konteks 2D (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan r = 1 stabil hanya karena di dalam lingkaran r′ &gt; 0 tanpa memeriksa sisi luar r &gt; 1.</p>
</details>
<details>
<summary><h3>B. Uji turunan radial f′(r*) untuk siklus batas hiperbolik</h3></summary>
<p><strong>Catatan:</strong> Menggunakan linearisasi 1D pada persamaan radial untuk menentukan kestabilan cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan tanda f′(r*) sebagai indikator kestabilan siklus batas lingkaran.</p>
<h4>Poin bahasan</h4><p>Turunan f′(r*); siklus batas hiperbolik (f′(r*) ≠ 0).</p>
<h4>Definisi &amp; notasi</h4><p>Jika r′ = f(r) dengan f(r*) = 0 dan θ′ ≠ 0, maka r* stabil jika f′(r*) &lt; 0 dan tak stabil jika f′(r*) &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f′(r), evaluasi di r = r*; bila f′(r*) = 0 periksa tanda di kiri dan kanan (mungkin semistabil atau derajat ganjil).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(r) = r(1 − r²) = r − r³, f′(r) = 1 − 3r². Di r* = 1, f′(1) = −2 &lt; 0 (stabil!). Untuk f(r) = r(r² − 4), di r* = 2 diperoleh f′(2) = 8 &gt; 0 (tak stabil!). Latihan: evaluasi f′(r*) di r* = 1 dan r* = 3 pada r′ = r(1 − r)(r − 3).</p>
<h4>Batas Cakupan</h4><p>Khusus sistem polar terpisah; untuk sistem umum gunakan peta Poincaré (Subbab D).</p>
<h4>Keterkaitan</h4><p>Menghubungkan kestabilan 1D ke stabilitas orbital 2D (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan tanda f′(r*) = 0 untuk menyatakan siklus batas pasti semistabil (padahal f(r) = r(1 − r)³ juga punya f′(1) = 0 tetapi stabil!).</p>
</details>
<details>
<summary><h3>C. Siklus batas bersarang dan daerah tarikan (basin of attraction)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis sistem yang memiliki dua atau lebih siklus batas konsentris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan daerah tarikan setiap siklus batas dan titik seimbang stabil.</p>
<h4>Poin bahasan</h4><p>Pergantian stabilitas; separatriks tak stabil; basin of attraction.</p>
<h4>Definisi &amp; notasi</h4><p>Pada bidang, dua siklus batas yang berdekatan secara umum bergantian stabilitasnya (jika hiperbolik).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh akar r = 0, r₁, r₂, …, lalu tentukan ke mana lintasan dari tiap selang akan berakhir saat t → +∞.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(r − 1)(2 − r), θ′ = 1: titik asal r = 0 stabil (basin 0 ≤ r &lt; 1), r = 1 tak stabil (separatriks), dan r = 2 stabil (basin r &gt; 1)! Jadi syarat awal r(0) = 0,99 mati ke 0, sedangkan r(0) = 1,01 tumbuh menuju 2. Latihan: tentukan nasib akhir r(0) = 0,5 dan r(0) = 3,5 pada r′ = r(1 − r²)(4 − r²).</p>
<h4>Batas Cakupan</h4><p>Khusus orbit periodik sederhana pada ℝ².</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi daerah perangkap Bab 5 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira titik asal selalu tak stabil apabila terdapat siklus batas stabil di luarnya.</p>
</details>
<details>
<summary><h3>D. Pengantar peta Poincaré (return map) satu dimensi</h3></summary>
<p><strong>Catatan:</strong> Mengukur kestabilan siklus batas umum melalui potongan transversal Σ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kemiringan P′(r*) pada peta kembali untuk menguji kestabilan siklus batas.</p>
<h4>Poin bahasan</h4><p>Potongan Poincaré Σ; titik tetap P(r*) = r*; pengali Floquet |P′(r*)|.</p>
<h4>Definisi &amp; notasi</h4><p>Jika Σ memotong Γ secara transversal di r*, maka Γ stabil bila |P′(r*)| &lt; 1 dan tak stabil bila |P′(r*)| &gt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada sistem polar, integralkan dr/dθ = f(r)/g(r) dari θ = 0 hingga θ = 2π untuk memperoleh P(r₀).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r′ = r(1 − r), θ′ = 1: solusi r(2π) = 1/[1 + (1/r₀ − 1)e<sup>−2π</sup>] = P(r₀). Di titik tetap r* = 1, P′(1) = e<sup>−2π</sup> ≈ 0,00187 &lt; 1 (sangat stabil!). Latihan: hitung P′(r*) bila θ′ = 2π sehingga periode T = 1.</p>
<h4>Batas Cakupan</h4><p>Peta Poincaré penuh untuk sistem 3D dibahas lebih lanjut pada Buku 26.</p>
<h4>Keterkaitan</h4><p>Menghubungkan stabilitas orbital siklus batas dengan stabilitas titik tetap peta diskret (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan syarat P′(r*) &lt; 0 alih-alih |P′(r*)| &lt; 1 (padahal pada peta diskret kondisi stabil adalah di antara −1 dan 1!).</p>
</details>
<details>
<summary><h3>E. Contoh multi-siklus batas dan verifikasi numerik</h3></summary>
<p><strong>Catatan:</strong> Menguji stabilitas tiga siklus batas dalam satu sistem polar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggambar diagram panah radial dan memverifikasi hasil terhadap peta Poincaré.</p>
<h4>Poin bahasan</h4><p>Evaluasi tanda f(r), f′(r*), dan daerah tarikan.</p>
<h4>Definisi &amp; notasi</h4><p>Rangkaian r = 0, r₁, r₂, r₃ membagi setengah garis r ≥ 0 menjadi 4 selang.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel selang, uji satu titik tengah tiap selang, lalu simpulkan arah aliran.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r′ = −r(r − 1)(r − 2)(r − 3), θ′ = 1: tanda pada (0,1) positif, (1,2) negatif, (2,3) positif, (3,∞) negatif. Jadi r = 0 tak stabil, r = 1 stabil, r = 2 tak stabil, dan r = 3 stabil. Latihan: cek f′(1), f′(2), dan f′(3) untuk mengonfirmasi seluruh tanda.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem polar terpisah.</p>
<h4>Keterkaitan</h4><p>Menutup blok klasifikasi sebelum masuk ke Teorema Poincaré–Bendixson Bab 4 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah tanda kali empat faktor negatif saat menguji selang (3, ∞).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Teorema Poincare-Bendixson</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan teorema klasik terpenting bagi keberadaan orbit periodik pada bidang ℝ² beserta syarat penerapannya.</p>
<details>
<summary><h3>A. Himpunan limit ω dan sifat lintasan terbatas</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan titik limit masa depan dari suatu lintasan maju yang terperangkap di daerah kompak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan titik seimbang, orbit periodik, dan orbit homoklinik/heteroklinik dalam himpunan ω(x₀).</p>
<h4>Poin bahasan</h4><p>Himpunan limit ω(x₀); kompak dan tertutup; invariansi aliran.</p>
<h4>Definisi &amp; notasi</h4><p>p ∈ ω(x₀) jika terdapat barisan waktu tₙ → +∞ sehingga x(tₙ) → p.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika lintasan maju tetap berada di dalam himpunan kompak R ⊂ ℝ², maka ω(x₀) tidak kosong, kompak, terhubung, dan invarian.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), θ′ = 1 dengan r(0) = 0,5, seluruh titik maju berada di [0,5; 1] dan ω(x₀) adalah lingkaran satuan {r = 1}. Pada r(0) = 0, ω(0) = {(0, 0)}. Latihan: tentukan ω(x₀) untuk r(0) = 2 dan r(0) = 0,2 pada r′ = r(r − 1)(2 − r).</p>
<h4>Batas Cakupan</h4><p>Khusus sistem otonom C¹ pada bidang ℝ²; di ℝ³ himpunan ω dapat berupa atraktor aneh (Buku 26).</p>
<h4>Keterkaitan</h4><p>Menjadi bahasa formal pernyataan Teorema Poincaré–Bendixson (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menyamakan himpunan ω(x₀) dengan titik awal atau seluruh lintasan maju termasuk bagian transien.</p>
</details>
<details>
<summary><h3>B. Pernyataan formal Teorema Poincaré–Bendixson</h3></summary>
<p><strong>Catatan:</strong> Menyatakan syarat tertutup–terbatas (kompak) dan bebas titik seimbang untuk menjamin adanya siklus tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa keempat hipotesis Teorema Poincaré–Bendixson pada suatu sistem planar.</p>
<h4>Poin bahasan</h4><p>Daerah kompak R ⊂ ℝ²; invarian positif; medan vektor C¹; ketiadaan titik seimbang di R.</p>
<h4>Definisi &amp; notasi</h4><p>Jika R kompak, invarian positif, f ∈ C¹ pada lingkungan terbuka memuat R, dan R tidak memuat titik seimbang, maka R memuat sedikitnya satu orbit periodik Γ.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) bangun R kompak (umumnya anulus/cincin); (2) buktikan vektor f mengarah ke dalam di seluruh batas ∂R; (3) pastikan f = 0 tidak punya solusi di R; (4) simpulkan keberadaan orbit periodik di R.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), θ′ = 1, pilih anulus R = {0,5 ≤ r ≤ 1,5}. Di r = 0,5 berlaku r′ = 0,375 &gt; 0 (masuk); di r = 1,5 berlaku r′ = −1,875 &lt; 0 (masuk); tak ada titik seimbang di R. Jadi R pasti memuat orbit periodik! Latihan: periksa apakah anulus {0 ≤ r ≤ 1,5} memenuhi hipotesis teorema.</p>
<h4>Batas Cakupan</h4><p>Teorema menjamin keberadaan sedikitnya satu orbit periodik, bukan keunikan maupun kestabilannya.</p>
<h4>Keterkaitan</h4><p>Menjadi tulang punggung Bab 5, 6, 15, dan 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memasukkan titik seimbang (0, 0) di dalam daerah R saat menerapkan versi bebas titik seimbang.</p>
</details>
<details>
<summary><h3>C. Konsekuensi penting: ketiadaan kekacauan di bidang ℝ²</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa sistem otonom kontinu dua dimensi tidak mungkin menunjukkan kekacauan deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kaitan Teorema Kurva Jordan dengan keterbatasan dinamika planar.</p>
<h4>Poin bahasan</h4><p>Teorema Kurva Jordan; larangan perpotongan lintasan otonom; perbandingan ℝ² vs ℝ³.</p>
<h4>Definisi &amp; notasi</h4><p>Lintasan pada ℝ² tidak dapat saling memotong sehingga setiap lintasan terbatas terkunci menuju titik seimbang atau orbit periodik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa untuk kekacauan kontinu diperlukan minimal 3 peubah keadaan (atau sistem tak otonom periodik 2D + waktu).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem Van der Pol (2D) hanya dapat berosilasi periodik atau menuju keseimbangan, sedangkan sistem Lorenz (3D, Buku 26) dapat membentuk atraktor aneh kacau! Latihan: jelaskan mengapa model dua spesies otonom planar tidak mungkin kacau.</p>
<h4>Batas Cakupan</h4><p>Pembahasan kekacauan 3D dan peta diskret 1D berada pada Buku 26.</p>
<h4>Keterkaitan</h4><p>Menjembatani Buku 24 dan Buku 26 dalam Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira sistem dua persamaan nonlinier otonom dapat menghasilkan atraktor aneh hanya karena rumusnya rumit.</p>
</details>
<details>
<summary><h3>D. Versi diperluas dengan titik seimbang di dalam R</h3></summary>
<p><strong>Catatan:</strong> Menguraikan kemungkinan himpunan ω berupa siklus homoklinik/heteroklinik bila R memuat titik pelana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan orbit periodik murni dari gabungan titik pelana dan busur penyambung.</p>
<h4>Poin bahasan</h4><p>Rantai pelana (saddle connection); siklus homoklinik; siklus heteroklinik.</p>
<h4>Definisi &amp; notasi</h4><p>Jika R hanya memuat berhingga titik seimbang, maka ω(x₀) berupa satu titik seimbang, satu orbit periodik, atau gabungan berhingga titik seimbang dan lintasan penyambung di antaranya.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila ingin menjamin orbit periodik murni, selalu buang lubang kecil mengelilingi setiap titik seimbang tak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bandul terkonservasi E = 1, lintasan menghubungkan dua titik pelana (−π, 0) dan (π, 0) membentuk siklus heteroklinik — bukan orbit periodik berperiode hingga! Latihan: mengapa lubang di sekitar titik asal harus dibuat saat menganalisis r′ = r(1 − r²)?</p>
<h4>Batas Cakupan</h4><p>Bukti lengkap menggunakan transversal dan sifat monotonisitas indeks berada pada Perko (2001).</p>
<h4>Keterkaitan</h4><p>Mempertegas alasan pembuatan anulus di Bab 5 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan koneksi pelana saat daerah R masih memuat titik seimbang.</p>
</details>
<details>
<summary><h3>E. Apakah teorema menjamin keunikan siklus batas?</h3></summary>
<p><strong>Catatan:</strong> Menekankan bahwa Poincaré–Bendixson hanya menjamin keberadaan, bukan banyaknya siklus batas di dalam R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberikan contoh daerah terperangkap yang memuat lebih dari satu siklus batas.</p>
<h4>Poin bahasan</h4><p>Keberadaan vs keunikan; contoh multi-siklus dalam satu anulus.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam satu anulus terperangkap dapat terdapat 1, 3, atau lebih siklus batas bersarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji tanda radial di titik-titik tengah R untuk memastikan ada tidaknya akar tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²)(4 − r²)(9 − r²), θ′ = 1, anulus R = {0,5 ≤ r ≤ 3,5} memenuhi seluruh syarat Poincaré–Bendixson (r′(0,5) &gt; 0, r′(3,5) &lt; 0), tetapi di dalamnya ada TIGA siklus batas (r = 1, 2, 3)! Latihan: hitung tanda r′ pada r = 0,5 dan r = 3,5.</p>
<h4>Batas Cakupan</h4><p>Teorema keunikan siklus batas khusus (seperti Teorema Liénard) dibahas ringkas di Buku 27.</p>
<h4>Keterkaitan</h4><p>Mencegah kesimpulan berlebihan saat menutup studi kasus Bab 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan ada tepat satu siklus batas di dalam R hanya dari lolosnya Teorema Poincaré–Bendixson.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Menyusun daerah terperangkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan strategi praktis memilih bentuk daerah kompak invarian positif (cincin lingkaran, persegi, poligon).</p>
<details>
<summary><h3>A. Anulus (cincin) lingkaran r₁ ≤ r ≤ r₂</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan koordinat polar untuk membuktikan vektor mengarah ke dalam pada dua lingkaran konsentris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari jari-jari dalam r₁ dan jari-jari luar r₂ sehingga r′ &gt; 0 di r₁ dan r′ &lt; 0 di r₂.</p>
<h4>Poin bahasan</h4><p>Pertidaksamaan min/max fungsi trigonometri pada r = r₁ dan r = r₂.</p>
<h4>Definisi &amp; notasi</h4><p>Anulus R = {(x, y) : r₁ ≤ √(x² + y²) ≤ r₂} tidak memuat titik asal (0, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rr′ = xx′ + yy′ dalam (r, θ); cari nilai r₁ cukup kecil sehingga min_θ r′(r₁, θ) &gt; 0 dan r₂ cukup besar sehingga max_θ r′(r₂, θ) &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x′ = x − y − x³ − xy², y′ = x + y − x²y − y³: diperoleh rr′ = r² − r⁴ ⇒ r′ = r(1 − r²). Pilih r₁ = ½ (r′ = ⅜ &gt; 0) dan r₂ = 2 (r′ = −6 &lt; 0). Latihan: temukan r₁ dan r₂ untuk sistem dengan suku tambahan +½r² cos θ.</p>
<h4>Batas Cakupan</h4><p>Cocok bagi sistem yang didominasi suku radial di dekat asal dan di jarak jauh.</p>
<h4>Keterkaitan</h4><p>Diterapkan langsung pada latihan Bab 15 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek r′ &gt; 0 di satu sudut θ = 0 alih-alih untuk semua θ ∈ [0, 2π).</p>
</details>
<details>
<summary><h3>B. Melubangi titik seimbang spiral/simpul tak stabil</h3></summary>
<p><strong>Catatan:</strong> Membuang lingkaran kecil di sekitar titik seimbang tak stabil di dalam daerah luar yang sudah terperangkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan batas dalam lubang mengarahkan aliran masuk ke dalam anulus.</p>
<h4>Poin bahasan</h4><p>Cakram terbuang B_ε(p); linearisasi lokal di titik seimbang p.</p>
<h4>Definisi &amp; notasi</h4><p>Jika kedua nilai eigen Jacobian di p memiliki Re(λ) &gt; 0, maka terdapat ε &gt; 0 kecil sehingga aliran keluar dari batas B_ε(p) menuju R.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi tr J(p) &gt; 0 dan det J(p) &gt; 0; buang cakram kecil (atau elips Lyapunov) di sekitar p.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model Sel'kov (Bab 18) dengan a = 0,08, b = 0,6, titik seimbang (0,6; 1,364) memiliki tr J = +0,196 &gt; 0 dan det J = 0,44 &gt; 0 (tak stabil!), sehingga kita dapat membuang elips kecil di sekitarnya. Latihan: pastikan mengapa titik pelana tidak cukup dilubangi dengan lingkaran kecil sembarang.</p>
<h4>Batas Cakupan</h4><p>Untuk titik pusat atau eigen Re(λ) = 0 diperlukan analisis suku orde tinggi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan linearisasi Buku 22 dengan konstruksi daerah berlubang (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Membuang lubang mengelilingi titik seimbang stabil (yang justru menarik aliran ke dalam lubang, bukan keluar!).</p>
</details>
<details>
<summary><h3>C. Daerah perangkap berbentuk poligon atau segiempat</h3></summary>
<p><strong>Catatan:</strong> Menyusun batas garis lurus x = a, y = b, dan x + y = c untuk model ekologi dan reaksi kimia kuadran I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji tanda x′, y′, dan x′ + y′ pada tiap sisi poligon.</p>
<h4>Poin bahasan</h4><p>Sisi vertikal (x′), sisi horizontal (y′), sisi miring (x′ + y′).</p>
<h4>Definisi &amp; notasi</h4><p>Poligon tertutup cembung di kuadran I cocok untuk variabel konsentrasi atau populasi tak negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada tiap sisi poligon, periksa dot product f(x, y)·n ≤ 0 (dengan n vektor normal keluar).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = −x + 0,08y + x²y, y′ = 0,6 − 0,08y − x²y (Sel'kov): di x = 0, x′ = 0,08y ≥ 0 (masuk); di y = 0, y′ = 0,6 &gt; 0 (masuk); di y = 7,5, y′ = 0,6 − 0,6 − 7,5x² &lt; 0 (masuk); di x + y = c besar, (x + y)′ = 0,6 − x &lt; 0 (masuk!). Latihan: verifikasi keempat sisi untuk b = 0,8.</p>
<h4>Batas Cakupan</h4><p>Pada sisi tempat f·n = 0 sesaat, pastikan aliran tetap berbelok ke dalam.</p>
<h4>Keterkaitan</h4><p>Diterapkan penuh pada kajian kasus Sel'kov Bab 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menulis syarat masuk x′ &gt; 0 di batas kanan x = x_max (padahal di batas kanan, arah masuk ke dalam daerah adalah x′ &lt; 0!).</p>
</details>
<details>
<summary><h3>D. Menghindari jebakan sudut poligon</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perilaku vektor tepat di titik sudut pertemuan dua sisi daerah terperangkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada lintasan yang lolos melalui titik sudut poligon.</p>
<h4>Poin bahasan</h4><p>Uji kedua sisi di titik sudut; sudut tumpul pemotong (beveling).</p>
<h4>Definisi &amp; notasi</h4><p>Pada sudut, kedua pertidaksamaan batas sisi yang bertemu harus terpenuhi serentak.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f(p_sudut) tepat di setiap titik sudut dan cek arah panahnya masuk ke interior poligon.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sudut (0, 0) model Sel'kov: x′ = 0, y′ = 0,6 &gt; 0 (meluncur naik sepanjang sumbu y masuk ke poligon!). Pada sudut (0, 7,5): x′ = 0,6 &gt; 0, y′ = 0 (masuk ke kanan!). Latihan: cek arah vektor di sudut (x_max, y_max).</p>
<h4>Batas Cakupan</h4><p>Sudut yang salah satu arahnya tepat menuju keluar tidak sah tanpa memodifikasi sisi.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan ketelitian bukti batas Bab 6 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji titik sudut ketika menggunakan daerah berbentuk persegi atau trapesium.</p>
</details>
<details>
<summary><h3>E. Alur kerja sistematis memilih bentuk R</h3></summary>
<p><strong>Catatan:</strong> Merangkum panduan memilih anulus lingkaran vs poligon berdasarkan struktur persamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih bentuk R tercepat untuk sebuah soal baru.</p>
<h4>Poin bahasan</h4><p>Simetri rotasi/kuadratik → anulus; kuadran I/reaksi kimia → poligon.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin sederhana bentuk R, semakin mudah verifikasi batasnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda suku kubik/kuadratik pada rr′ terlebih dahulu; jika tidak bersih, pindah ke poligon kuadran I.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem dengan suku −x(x²+y²) dan −y(x²+y²) mudah dibungkus lingkaran; model kimia seperti Sel'kov atau Brusselator jauh lebih mudah dibungkus poligon trapesium/pentagon. Latihan: pilih bentuk R terbaik untuk x′ = y, y′ = −x + (1 − x²)y.</p>
<h4>Batas Cakupan</h4><p>Lihat Bab 15 untuk latihan penuh kedua strategi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan normal batas Bab 6 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memaksakan lingkaran r = konstan pada sistem kimia yang memiliki garis nul y′ = 0 lurus.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Medan vektor pada batas daerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan pengujian dot product f·n &lt; 0 pada seluruh kurva batas ∂R.</p>
<details>
<summary><h3>A. Vektor normal keluar n pada kurva implisit G(x, y) = c</h3></summary>
<p><strong>Catatan:</strong> Menggunakan gradien ∇G sebagai arah normal keluar dari daerah G(x, y) ≤ c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung f·∇G untuk menguji apakah medan vektor menembus batas ke dalam.</p>
<h4>Poin bahasan</h4><p>Gradien ∇G = (∂G/∂x, ∂G/∂y); fungsi Lyapunov sebagai batas daerah.</p>
<h4>Definisi &amp; notasi</h4><p>Daerah R = {G(x, y) ≤ c} invarian positif jika f·∇G &lt; 0 di seluruh batas G(x, y) = c.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dG/dt = f₁(∂G/∂x) + f₂(∂G/∂y) dan pastikan nilainya negatif pada G = c.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk G(x, y) = x² + y² = 4 dan f = (−y − x³, x − y³), diperoleh dG/dt = −2(x⁴ + y⁴) &lt; 0 di seluruh lingkaran r = 2! Latihan: uji daerah elips 2x² + y² ≤ 9 pada f = (−x + y, −x − 2y).</p>
<h4>Batas Cakupan</h4><p>Batas dalam daerah berlubang (G ≥ c₁) justru menuntut f·∇G &gt; 0 agar aliran masuk ke R!</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung metode Lyapunov Buku 23 dengan daerah terperangkap (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda syarat dari &lt; 0 menjadi &gt; 0 pada batas dalam lubang R.</p>
</details>
<details>
<summary><h3>B. Menghitung f·n pada garis batas miring ax + by = c</h3></summary>
<p><strong>Catatan:</strong> Menyederhanakan uji batas sisi miring poligon dengan kombinasi linear ax′ + by′.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan arah aliran melintasi sisi miring tanpa repot mencari sudut.</p>
<h4>Poin bahasan</h4><p>Normal keluar n = (a, b) atau (−a, −b) tergantung sisi mana interior R berada.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk daerah ax + by ≤ c, syarat masuk ke dalam adalah ax′ + by′ &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ax′ + by′ lalu substitusi y = (c − ax)/b untuk memeriksa tandanya di seluruh segmen sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model Sel'kov, di batas miring x + y = 2 dengan daerah x + y ≤ 2, syarat masuk ialah x′ + y′ = 0,6 − x &lt; 0, berlaku untuk x &gt; 0,6! Untuk x ≤ 0,6 diperlukan batas horizontal di atasnya. Latihan: cari nilai minimal c agar x + y = c menerima aliran masuk untuk semua x ≥ 1.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada setiap segmen garis lurus.</p>
<h4>Keterkaitan</h4><p>Keterampilan praktis langsung bagi Bab 5.C dan Bab 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Lupa mensubstitusikan persamaan batas ax + by = c saat menguji tanda.</p>
</details>
<details>
<summary><h3>C. Uji batas sistem polar dengan suku sudut tak seragam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa θ′ tidak perlu konstan asalkan tanda r′ tepat di seluruh θ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan batas min/max cos θ dan sin θ untuk menjamin r′ &gt; 0 atau r′ &lt; 0 di semua sudut.</p>
<h4>Poin bahasan</h4><p>Ketaksamaan −1 ≤ cos θ, sin θ ≤ 1; Cauchy–Schwarz |a cos θ + b sin θ| ≤ √(a²+b²).</p>
<h4>Definisi &amp; notasi</h4><p>Jika r′(r, θ) = r[1 − r² + 0,5 cos θ], maka r′ ≥ r[0,5 − r²] dan r′ ≤ r[1,5 − r²].</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan batas bawah untuk mencari r₁ (agar min r′ &gt; 0) dan batas atas untuk mencari r₂ (agar max r′ &lt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Dari r′ ≥ r(0,5 − r²), pilih r₁ = 0,5 ⇒ r′ ≥ 0,5(0,25) = 0,125 &gt; 0 di semua θ! Dari r′ ≤ r(1,5 − r²), pilih r₂ = 1,5 ⇒ r′ ≤ 1,5(−0,75) = −1,125 &lt; 0 di semua θ! Latihan: cari r₁ dan r₂ untuk r′ = r(2 − r² + 0,8 sin 2θ).</p>
<h4>Batas Cakupan</h4><p>Bila batas bawah tidak pernah positif, anulus lingkaran sederhana terlalu kasar.</p>
<h4>Keterkaitan</h4><p>Memperluas Bab 5.A ke sistem tak simetris (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengambil nilai cos θ = 0 saja sebagai wakil seluruh lingkaran.</p>
</details>
<details>
<summary><h3>D. Menggunakan garis nul (nullclines) sebagai batas awal</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan kurva x′ = 0 dan y′ = 0 untuk langsung mengetahui arah vektor (vertikal atau horizontal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memotong bidang berdasarkan garis nul untuk mempersempit lokasi daerah perangkap.</p>
<h4>Poin bahasan</h4><p>Garis nul-x (x′ = 0); garis nul-y (y′ = 0); pembagian kuadran arah panah.</p>
<h4>Definisi &amp; notasi</h4><p>Pada garis nul-x, vektor selalu vertikal; pada garis nul-y, vektor selalu horizontal.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar kedua garis nul, beri tanda panah atas/bawah/kiri/kanan di tiap selang, lalu bentuk batas poligon yang selaras.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y − x, y′ = 1 − xy, di x = 0 vektor mengarah ke atas bila y &gt; 0; di y = 0 vektor mengarah ke atas kanan. Latihan: gambar arah panah pada garis nul x′ = x(1 − y) dan y′ = y(x − 1).</p>
<h4>Batas Cakupan</h4><p>Garis nul sendiri biasanya memotong kedua arah sehingga tetap perlu batas kotak luar.</p>
<h4>Keterkaitan</h4><p>Menghubungkan potret fase Buku 22 dengan konstruksi daerah Bab 5 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira perpotongan dua garis nul tidak mungkin merupakan titik pelana.</p>
</details>
<details>
<summary><h3>E. Checklist verifikasi batas daerah ∂R</h3></summary>
<p><strong>Catatan:</strong> Merangkum daftar periksa empat langkah sebelum menyimpulkan R invarian positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit bukti daerah terperangkap secara cepat.</p>
<h4>Poin bahasan</h4><p>Empat cek: kompak, tidak ada titik seimbang di R, f·n &lt; 0 di tiap sisi, dan cek sudut.</p>
<h4>Definisi &amp; notasi</h4><p>Kegagalan di satu sisi saja menggugurkan klaim invarian positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel satu baris per segmen batas ∂R yang mencatat persamaan batas, normal keluar, dan tanda f·n.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel batas Sel'kov memiliki 4–5 baris (sisi x = 0, sisi y = 0, sisi atas y = b/a, sisi miring x + y = c, dan lubang titik seimbang). Latihan: lengkapi tabel audit bagi anulus r₁ = 0,5, r₂ = 1,5 pada Subbab C.</p>
<h4>Batas Cakupan</h4><p>Khusus daerah planar tertutup.</p>
<h4>Keterkaitan</h4><p>Menutup blok konstruksi daerah sebelum masuk ke teori indeks Bab 7 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan daerah invarian positif tanpa memverifikasi satu sisi pun.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Indeks titik seimbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan indeks Poincaré sebagai bilangan bulat topologis yang mengukur jumlah putaran vektor di sekitar titik seimbang.</p>
<details>
<summary><h3>A. Definisi sudut medan vektor dan indeks Poincaré</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan indeks I_C sebagai perubahan sudut vektor f dibagi 2π saat mengelilingi kurva tertutup C berlawanan arah jarum jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami makna geometris bilangan bulat putaran vektor di sekitar suatu titik.</p>
<h4>Poin bahasan</h4><p>Sudut φ = arctan(f₂/f₁); orientasi positif (berlawanan jarum jam); bilangan bulat I_C ∈ ℤ.</p>
<h4>Definisi &amp; notasi</h4><p>I_C = (1/2π)∮_C dφ = (1/2π)∮_C (f₁df₂ − f₂df₁)/(f₁² + f₂²).</p>
<h4>Rumus &amp; prosedur</h4><p>Berjalanlah mengelilingi kurva tertutup sederhana C berlawanan arah jarum jam; hitung putaran penuh vektor f (positif berlawanan jarum jam, negatif searah jarum jam).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk medan radial keluar f(x, y) = (x, y), di lingkaran satuan f = (cos θ, sin θ) berputar tepat +1 putaran penuh sehingga I_C = +1. Untuk f(x, y) = (x, −y) (pelana), f = (cos θ, −sin θ) berputar −1 putaran penuh sehingga I_C = −1! Latihan: hitung I_C untuk f(x, y) = (−y, x).</p>
<h4>Batas Cakupan</h4><p>Kurva C tidak boleh melewati satu pun titik seimbang.</p>
<h4>Keterkaitan</h4><p>Membuka tiga bab teori indeks (Bab 7–9) (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengelilingi kurva C searah jarum jam tanpa membalik tanda hasil indeks.</p>
</details>
<details>
<summary><h3>B. Indeks titik seimbang dasar: simpul, spiral, pusat, pelana</h3></summary>
<p><strong>Catatan:</strong> Merangkum nilai indeks baku bagi semua titik seimbang hiperbolik planar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menyebutkan indeks suatu titik seimbang dari determinan Jacobiannya.</p>
<h4>Poin bahasan</h4><p>Simpul/spiral/pusat: I = +1; pelana: I = −1; rumus det J(p).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk titik seimbang nondegenerate (det J(p) ≠ 0): I(p) = sign(det J(p)) ∈ {+1, −1}.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung det J(p): bila &gt; 0 indeksnya +1 (simpul, spiral, atau pusat); bila &lt; 0 indeksnya −1 (pelana).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−2, 1], [1, −2]], det A = 3 &gt; 0 ⇒ I = +1 (simpul stabil). Pada A = [[1, 2], [2, 1]], det A = −3 &lt; 0 ⇒ I = −1 (pelana). Latihan: tentukan indeks seluruh titik seimbang x′ = x(1 − x), y′ = −y.</p>
<h4>Batas Cakupan</h4><p>Bila det J(p) = 0 (titik seimbang tak hiperbolik/degenerate), indeks dapat bernilai lain (mis. 0, +2, −2).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung untuk mengecek keberadaan siklus batas di Bab 9 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira simpul tak stabil memiliki indeks −1 (padahal simpul stabil dan tak stabil keduanya punya det J &gt; 0 sehingga I = +1!).</p>
</details>
<details>
<summary><h3>C. Indeks titik seimbang degenerate (det J = 0)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan contoh titik seimbang berindeks 0 (saddle-node) dan +2 (dipol).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung indeks medan vektor monomial sederhana dalam koordinat polar.</p>
<h4>Poin bahasan</h4><p>Representasi kompleks zᵏ = rᵏe<sup>ikθ</sup> (indeks +k) dan z̄ᵏ (indeks −k).</p>
<h4>Definisi &amp; notasi</h4><p>Medan vektor f(z) = zᵏ memiliki indeks +k di titik asal; f(z) = z̄ᵏ memiliki indeks −k.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah (f₁, f₂) ke bilangan kompleks f₁ + if₂ untuk membaca pangkat k dari z atau z̄.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x′ = x² − y², y′ = 2xy, kita lihat f₁ + if₂ = (x + iy)² = z², sehingga di titik asal berindeks +2 (dipol)! Untuk x′ = x², y′ = y, di (0, 0) berindeks 0 (saddle-node!). Latihan: tentukan indeks x′ = x² − y², y′ = −2xy.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi penuh titik seimbang nilpoten.</p>
<h4>Keterkaitan</h4><p>Memperluas wawasan topologis sebelum Bab 8 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira indeks titik seimbang selalu terbatas pada −1 atau +1.</p>
</details>
<details>
<summary><h3>D. Indeks titik biasa (bukan titik seimbang)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa indeks kurva tertutup yang tidak melingkupi titik seimbang selalu 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan fakta I_C = 0 untuk menyaring keberadaan titik seimbang.</p>
<h4>Poin bahasan</h4><p>Medan hampir seragam di lingkungan kecil titik biasa.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f(p) ≠ 0, di sekitar p seluruh vektor menunjuk hampir ke satu arah yang sama sehingga sudut total kembali ke nilai semula (Δφ = 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji bila tidak ada titik seimbang di interior C, langsung tetapkan I_C = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f = (2 + x, 1 − y) di dalam lingkaran r = 0,5 berpusat di (0, 0), f₁ ≥ 1,5 &gt; 0 selalu menunjuk ke kanan sehingga putaran bersih 0 ⇒ I_C = 0. Latihan: jelaskan mengapa f = (x, y) di lingkaran berpusat di (3, 0) berjari-jari 1 memiliki I_C = 0.</p>
<h4>Batas Cakupan</h4><p>Berlaku bila interior C bebas titik singular.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar sifat penjumlahan indeks Bab 8 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menghitung indeks di sekitar titik biasa dengan asumsi hasilnya +1.</p>
</details>
<details>
<summary><h3>E. Sifat invariansi terhadap homotopi (deformasi kurva)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa indeks tetap tidak berubah selama kurva C diubah bentuk tanpa menyentuh titik seimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti kurva rumit dengan lingkaran sederhana untuk menghitung indeks.</p>
<h4>Poin bahasan</h4><p>Deformasi kontinu; invariansi bilangan bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Karena I_C fungsi kontinu yang hanya bernilai bilangan bulat, nilainya wajib konstan sepanjang deformasi yang tidak melintasi f = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah kurva elips/persegi menjadi lingkaran kecil atau besar yang melingkupi himpunan titik seimbang yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Indeks kotak [−2, 2] × [−2, 2] pada f = (x, y) tepat sama dengan indeks lingkaran satuan r = 1, yaitu +1. Latihan: jelaskan mengapa indeks tidak berubah saat f diganti menjadi −f di ℝ²!</p>
<h4>Batas Cakupan</h4><p>Catatan menarik: di ℝ², −f adalah rotasi 180° dari f sehingga indeks tidak berubah (I(−f) = I(f)).</p>
<h4>Keterkaitan</h4><p>Menyiapkan bukti indeks orbit periodik pada Bab 9 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira mengubah tanda medan f → −f (membalik waktu t → −t) membalik tanda indeks di bidang.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Menghitung indeks kurva tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan sifat aditif indeks untuk kurva yang melingkupi banyak titik seimbang sekaligus.</p>
<details>
<summary><h3>A. Teorema penjumlahan indeks I_C = Σ I(pᵢ)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa indeks kurva tertutup sama dengan jumlah indeks seluruh titik seimbang terisolasi di dalamnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjumlahkan indeks beberapa titik seimbang untuk mendapatkan I_C secara instan.</p>
<h4>Poin bahasan</h4><p>Dekomposisi kurva dengan garis potong saling berlawanan; aditivitas.</p>
<h4>Definisi &amp; notasi</h4><p>Jika C melingkupi titik seimbang terisolasi p₁, …, pₖ (dan tak ada di ∂C), maka I_C = I(p₁) + … + I(pₖ).</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan semua titik seimbang di interior C, tentukan I(pᵢ) masing-masing, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila kurva C melingkupi 2 simpul (+1, +1) dan 1 pelana (−1), maka I_C = 1 + 1 − 1 = +1! Latihan: hitung I_C bila C melingkupi 2 spiral (+1, +1) dan 2 pelana (−1, −1).</p>
<h4>Batas Cakupan</h4><p>Seluruh titik seimbang harus terisolasi.</p>
<h4>Keterkaitan</h4><p>Diterapkan langsung pada syarat perlu siklus batas Bab 9 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada titik pelana saat menjumlahkan indeks.</p>
</details>
<details>
<summary><h3>B. Menghitung I_C dengan integral garis sudut</h3></summary>
<p><strong>Catatan:</strong> Melatih evaluasi eksplisit I_C = (1/2π)∮_C (f₁df₂ − f₂df₁)/(f₁² + f₂²).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral garis indeks pada kurva lingkaran sederhana.</p>
<h4>Poin bahasan</h4><p>Parametrisasi lingkaran x = R cos θ, y = R sin θ; turunan df₁, df₂.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai integral selalu berupa bilangan bulat tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan parametrisasi, sederhanakan pembilang dan penyebut, lalu integralkan dari 0 ke 2π.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f = (−y, x) di r = 1: f₁ = −sin θ, f₂ = cos θ, f₁²+f₂² = 1, f₁df₂ − f₂df₁ = (sin²θ + cos²θ)dθ = dθ. Integral dari 0 ke 2π dibagi 2π tepat sama dengan +1! Latihan: hitung integral untuk f = (x² − y², 2xy) di r = 1.</p>
<h4>Batas Cakupan</h4><p>Biasanya dipakai untuk membuktikan atau mengecek indeks titik degenerate.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 7.A dengan kalkulus vektor (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi hasil integral 2πk dengan faktor 2π.</p>
</details>
<details>
<summary><h3>C. Indeks pada kurva batas daerah dengan suku dominan jauh</h3></summary>
<p><strong>Catatan:</strong> Menggunakan suku berpangkat tertinggi untuk menghitung indeks lingkaran r = R sangat besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengabaikan suku berderajat rendah saat R → ∞ jika suku tertinggi tak pernah nol di lingkaran.</p>
<h4>Poin bahasan</h4><p>Dominasi suku derajat tinggi; homotopi ke bagian homogen tertinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f = f_m + f_{&lt;m} dan f_m ≠ 0 untuk semua (cos θ, sin θ), maka I_{C_R} = I(f_m) untuk R cukup besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Sisakan hanya suku berderajat tertinggi di f₁ dan f₂ lalu hitung indeksnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f₁ = x² − y² + 3x − 1, f₂ = 2xy − y + 5, suku tertinggi adalah (x² − y², 2xy) = z² yang tak pernah nol di r = 1 ⇒ untuk R besar, I_{C_R} = +2! Akibatnya jumlah indeks semua titik seimbang berhingga sistem ini pasti +2! Latihan: tentukan jumlah indeks seluruh titik seimbang f = (x³ − 3xy², 3x²y − y³ + 1).</p>
<h4>Batas Cakupan</h4><p>Gagal bila bagian homogen tertinggi f_m bernilai nol pada suatu arah θ.</p>
<h4>Keterkaitan</h4><p>Menghubungkan perilaku di tak hingga dengan total titik seimbang (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Membuang suku derajat rendah padahal suku tertinggi lenyap di suatu arah (mis. f_m = (x², 0)).</p>
</details>
<details>
<summary><h3>D. Indeks kurva tertutup yang sejajar orbit periodik</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa indeks setiap orbit tertutup sederhana Γ selalu tepat +1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa vektor singgung sepanjang kurva tertutup sederhana berputar tepat satu kali.</p>
<h4>Poin bahasan</h4><p>Teorema Hopf Turning Tangents; vektor singgung kurva tertutup sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap orbit periodik Γ di ℝ², f selalu bersinggungan dengan Γ dan tidak pernah nol, sehingga I_Γ = +1.</p>
<h4>Rumus &amp; prosedur</h4><p>Amati arah vektor singgung saat berjalan sekali mengelilingi kurva tertutup sederhana (berlawanan jarum jam): total rotasinya tepat +2π.</p>
<h4>Contoh &amp; latihan</h4><p>Pada lingkaran r = 1 milik r′ = r(1 − r²), θ′ = 1, vektor kecepatan selalu tegak lurus jari-jari dan berputar +2π sekali putar ⇒ I_Γ = +1. Bentuk elips atau oval terdistorsi mana pun tetap memberi I_Γ = +1! Latihan: buktikan bahwa I_Γ tetap +1 walau gerak orbit berlangsung searah jarum jam!</p>
<h4>Batas Cakupan</h4><p>Khusus kurva tertutup sederhana (tanpa menyilang diri sendiri).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi Teorema Indeks Siklus Batas di Bab 9 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira orbit yang berputar searah jarum jam memiliki indeks −1 (padahal putaran total vektor singgung tetap +2π!).</p>
</details>
<details>
<summary><h3>E. Latihan cepat penjumlahan indeks</h3></summary>
<p><strong>Catatan:</strong> Menyediakan tiga konfigurasi titik seimbang untuk menguji kelayakan kurva tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi konfigurasi mana yang dapat atau tidak dapat dilingkupi orbit periodik.</p>
<h4>Poin bahasan</h4><p>Uji syarat perlu Σ I(pᵢ) = +1.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap orbit periodik hanya mungkin melingkupi himpunan titik seimbang yang jumlah indeksnya tepat +1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah titik simpul/spiral/pusat dikurangi jumlah titik pelana.</p>
<h4>Contoh &amp; latihan</h4><p>Konfigurasi A (1 pelana): ΣI = −1 (mustahil). Konfigurasi B (2 simpul + 1 pelana): ΣI = +1 (mungkin). Konfigurasi C (1 simpul + 1 pelana): ΣI = 0 (mustahil). Latihan: tentukan semua konfigurasi dengan total 3 titik seimbang hiperbolik yang mungkin dilingkupi orbit periodik.</p>
<h4>Batas Cakupan</h4><p>Syarat perlu saja; tidak menjamin orbit periodik benar-benar ada.</p>
<h4>Keterkaitan</h4><p>Langsung mengantar ke Bab 9 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira jumlah titik seimbang di dalam siklus batas cukup berjumlah ganjil tanpa mengecek ΣI = +1.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Indeks dan keberadaan siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan syarat Σ I(pᵢ) = +1 untuk menyaring secara cepat sistem yang mustahil memiliki siklus batas.</p>
<details>
<summary><h3>A. Syarat perlu I_Γ = Σ I(pᵢ) = +1</h3></summary>
<p><strong>Catatan:</strong> Menyatukan hasil Bab 8.A dan 8.D menjadi satu uji penolakan yang sangat kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menolak keberadaan orbit periodik pada sistem dengan konfigurasi titik seimbang terlarang.</p>
<h4>Poin bahasan</h4><p>Uji penolakan berbasis indeks.</p>
<h4>Definisi &amp; notasi</h4><p>Jika setiap himpunan bagian titik seimbang sistem gagal menghasilkan Σ I(pᵢ) = +1, maka sistem tidak memiliki orbit periodik sama sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan semua titik seimbang, hitung indeks masing-masing, lalu periksa apakah ada himpunan bagian dengan jumlah indeks +1.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem dengan hanya satu titik seimbang berjenis pelana (I = −1) tidak mungkin memiliki siklus batas. Contoh: x′ = x + y², y′ = −y hanya punya (0, 0) (det J = −1 ⇒ pelana) ⇒ pasti bebas orbit periodik! Latihan: uji sistem yang memiliki tepat dua titik seimbang: satu simpul stabil dan satu pelana.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan Poincaré–Bendixson bila ada himpunan bagian berjumlah +1.</p>
<h4>Keterkaitan</h4><p>Diterapkan pada latihan Bab 14 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira adanya dua simpul dan satu pelana (ΣI = +1) otomatis membuktikan ada siklus batas.</p>
</details>
<details>
<summary><h3>B. Mengapa setiap orbit periodik harus melingkupi minimal satu titik berindeks positif?</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan konsekuensi langsung dari Σ I(pᵢ) = +1 bagi sistem dengan titik seimbang hiperbolik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan keberadaan minimal satu simpul, spiral, atau pusat di dalam Γ.</p>
<h4>Poin bahasan</h4><p>Bukti bilangan bulat: jumlah angka −1 dan +1 yang menghasilkan +1 pasti memuat minimal satu +1.</p>
<h4>Definisi &amp; notasi</h4><p>Bila ada s simpul/spiral/pusat dan p pelana di dalam Γ, maka s − p = 1 ⇒ s = p + 1 ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari seluruh titik seimbang berindeks +1; bila tidak ada satu pun, orbit periodik mustahil ada.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model Lotka–Volterra x′ = x(1 − y), y′ = y(x − 1): titik (0, 0) pelana (I = −1), titik (1, 1) pusat (I = +1). Orbit periodik hanya mungkin melingkupi (1, 1) seorang diri (s = 1, p = 0)! Latihan: buktikan orbit periodik tidak mungkin melingkupi kedua titik sekaligus.</p>
<h4>Batas Cakupan</h4><p>Khusus titik seimbang hiperbolik/nondegenerate (I = ±1).</p>
<h4>Keterkaitan</h4><p>Sangat berguna untuk menganalisis model biologi Bab 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Lupa memisahkan titik seimbang batas sumbu (seperti (0, 0) pada Lotka–Volterra).</p>
</details>
<details>
<summary><h3>C. Mengesampingkan siklus batas pada model dua spesies bersaing</h3></summary>
<p><strong>Catatan:</strong> Menerapkan teori indeks pada sistem persaingan Lotka–Volterra yang seluruh titik interiornya pelana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan ketiadaan siklus batas di kuadran I hanya dengan melihat tanda indeks.</p>
<h4>Poin bahasan</h4><p>Model persaingan x′ = x(3 − x − 2y), y′ = y(2 − x − y).</p>
<h4>Definisi &amp; notasi</h4><p>Titik interior (1, 1) memiliki J = [[−1, −2], [−1, −1]] dengan det J = −1 &lt; 0 (pelana, I = −1)!</p>
<h4>Rumus &amp; prosedur</h4><p>Karena satu-satunya titik seimbang di kuadran I terbuka adalah pelana, tidak ada orbit periodik di kuadran I!</p>
<h4>Contoh &amp; latihan</h4><p>Cek: di (1, 1), I = −1 ≠ +1, sehingga kedua spesies bersaing tersebut tidak pernah berosilasi periodik di kuadran I! Latihan: periksa indeks titik interior pada sistem x′ = x(2 − x − 0,5y), y′ = y(2 − 0,5x − y).</p>
<h4>Batas Cakupan</h4><p>Analisis lebih lengkap juga dapat menggunakan kriteria Dulac (Bab 10).</p>
<h4>Keterkaitan</h4><p>Memberikan jembatan menuju aplikasi ekologi Bab 18 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mencoba membangun daerah terperangkap di sekitar titik pelana (1, 1).</p>
</details>
<details>
<summary><h3>D. Indeks pada bifurkasi penciptaan siklus batas</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kekekalan indeks ketika titik seimbang berubah kestabilan menjadi pusat/spiral + siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bahwa saat spiral stabil (+1) berubah menjadi spiral tak stabil (+1) dan melahirkan siklus batas stabil, indeks total tetap +1.</p>
<h4>Poin bahasan</h4><p>Kekekalan indeks sebelum dan sesudah bifurkasi Hopf.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus batas memiliki indeks +1 dan melingkupi satu titik seimbang tak stabil berindeks +1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pantau apakah det J tetap positif saat tr J melewati 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(μ − r²), θ′ = 1: saat μ &lt; 0 titik (0, 0) spiral stabil (I = +1); saat μ &gt; 0 titik (0, 0) spiral tak stabil (I = +1) dikelilingi siklus batas r = √μ (I_Γ = +1). Latihan: jelaskan kekekalan indeks pada sistem dengan siklus batas semistabil yang pecah menjadi dua.</p>
<h4>Batas Cakupan</h4><p>Rincian analisis bifurkasi Hopf dibahas penuh di Buku 25.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju Buku 25 (*Analisis Bifurkasi*) (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira munculnya siklus batas mengubah indeks total di lingkungan sekitar titik seimbang.</p>
</details>
<details>
<summary><h3>E. Ringkasan aturan penolakan berbasis indeks</h3></summary>
<p><strong>Catatan:</strong> Merangkum daftar uji penolakan cepat sebelum masuk ke kriteria Bendixson–Dulac.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan uji ketiadaan titik seimbang dan uji ΣI = +1.</p>
<h4>Poin bahasan</h4><p>Tiga aturan penolakan: 0 titik seimbang, semua titik pelana, atau tidak ada subhimpunan berindeks +1.</p>
<h4>Definisi &amp; notasi</h4><p>Lolosnya aturan indeks hanya berarti siklus batas *tidak mustahil*; pembuktian tetap membutuhkan Poincaré–Bendixson.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan uji indeks terlebih dahulu karena hanya butuh hitungan detik.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = x², y′ = y memiliki satu titik (0, 0) berindeks 0 (saddle-node) ⇒ tidak mungkin ada orbit periodik! Latihan: susun satu contoh sistem dengan 3 titik seimbang yang bebas orbit periodik menurut aturan indeks.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar ℝ².</p>
<h4>Keterkaitan</h4><p>Menyiapkan perbandingan dengan kriteria Bendixson–Dulac Bab 10 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menulis kesimpulan 'pasti ada siklus batas' hanya karena ada satu titik seimbang berindeks +1.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Kriteria Bendixon negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari uji divergen (Bendixson dan Dulac) untuk membuktikan ketiadaan orbit tertutup di suatu daerah terhubung sederhana.</p>
<details>
<summary><h3>A. Divergensi medan vektor dan Teorema Green</h3></summary>
<p><strong>Catatan:</strong> Menurunkan kriteria negatif Bendixson langsung dari Teorema Green ∬_R (∂f₁/∂x + ∂f₂/∂y)dA = ∮_Γ (f₁dy − f₂dx).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa integral garis sepanjang orbit periodik selalu nol.</p>
<h4>Poin bahasan</h4><p>Divergensi div f = ∂f₁/∂x + ∂f₂/∂y; daerah terhubung sederhana (tanpa lubang).</p>
<h4>Definisi &amp; notasi</h4><p>Sepanjang orbit periodik Γ berlaku f₁ = x′ dan f₂ = y′, sehingga f₁dy − f₂dx = (x′y′ − y′x′)dt = 0!</p>
<h4>Rumus &amp; prosedur</h4><p>Jika div f tidak pernah berubah tanda (selalu &gt; 0 atau selalu &lt; 0) di daerah terhubung sederhana D, maka ∬_R div f dA ≠ 0 untuk tiap subdaerah R ⊂ D, sehingga tidak ada orbit tertutup di D.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = −x + y³, y′ = −y − x³, diperoleh div f = −2 &lt; 0 di seluruh ℝ² ⇒ mustahil ada siklus batas di seluruh bidang! Latihan: uji Bendixson pada x′ = x + y², y′ = 2y − x².</p>
<h4>Batas Cakupan</h4><p>Daerah D wajib terhubung sederhana (tidak boleh berlubang seperti anulus!).</p>
<h4>Keterkaitan</h4><p>Menjadi pasangan kuat bagi uji indeks Bab 9 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menerapkan kriteria Bendixson pada daerah berbentuk anulus (berlubang) sehingga melanggar syarat Teorema Green.</p>
</details>
<details>
<summary><h3>B. Kasus div f berubah tanda: uji gagal (tidak menyimpulkan)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan secara tegas bahwa kriteria Bendixson bersifat satu arah (syarat cukup ketiadaan, bukan keberadaan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari kesimpulan keliru ketika div f berganti tanda.</p>
<h4>Poin bahasan</h4><p>Logika implikasi satu arah.</p>
<h4>Definisi &amp; notasi</h4><p>Jika div f berubah tanda di D, kriteria Bendixson tidak memberi kesimpulan apa pun — siklus batas mungkin ada atau mungkin tidak ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila div f berubah tanda, lanjutkan dengan kriteria Dulac (Subbab C) atau coba bangun daerah terperangkap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y, y′ = −x + (1 − x²)y (Van der Pol), div f = 1 − x² positif untuk |x| &lt; 1 dan negatif untuk |x| &gt; 1. Uji Bendixson gagal (bukan menolak), dan kenyataannya siklus batas memang ada! Latihan: hitung div f untuk r′ = r(1 − r²), θ′ = 1.</p>
<h4>Batas Cakupan</h4><p>Lihat Buku 27 untuk analisis lengkap osilator Van der Pol.</p>
<h4>Keterkaitan</h4><p>Mencegah salah logika pada latihan Bab 14 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan 'pasti ada siklus batas' setiap kali div f berubah tanda.</p>
</details>
<details>
<summary><h3>C. Kriteria Dulac dengan fungsi pembobot φ(x, y)</h3></summary>
<p><strong>Catatan:</strong> Memperluas uji Bendixson menggunakan fungsi halus φ(x, y) &gt; 0 agar div(φf) bertanda tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung div(φf) = ∂(φf₁)/∂x + ∂(φf₂)/∂y untuk pembobot standar φ = xᵃyᵇ atau e<sup>kx</sup>.</p>
<h4>Poin bahasan</h4><p>Fungsi Dulac φ(x, y) ∈ C¹(D); pembobot xᵃyᵇ pada kuadran I.</p>
<h4>Definisi &amp; notasi</h4><p>Jika div(φf) bertanda tetap (≠ 0) pada daerah terhubung sederhana D, maka tidak ada orbit tertutup di D.</p>
<h4>Rumus &amp; prosedur</h4><p>Coba pembobot φ = 1/(xy) untuk model populasi kuadran I atau φ = e<sup>ax+by</sup> untuk sistem eksponensial.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model persaingan x′ = x(3 − x − 2y), y′ = y(2 − x − y) di kuadran I terbuka, pilih φ = 1/(xy). Maka φf₁ = 3/y − x/y − 2 dan φf₂ = 2/x − 1 − y/x, sehingga div(φf) = −1/y − 1/x &lt; 0 di seluruh kuadran I! Tidak ada siklus batas! Latihan: uji φ = 1/(xy) pada x′ = x(1 − x + y), y′ = y(2 − 2x − y).</p>
<h4>Batas Cakupan</h4><p>Tidak ada algoritma tunggal untuk menemukan φ; pemilihan mengikuti bentuk persamaan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan bukti ketiadaan siklus batas model ekologi Bab 9.C dan 18 (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Memilih fungsi pembobot φ(x, y) yang bernilai nol atau tak terdefinisi di dalam daerah D.</p>
</details>
<details>
<summary><h3>D. Menghindari lubang di daerah D (catatan topologis)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan contoh nyata mengapa div f &lt; 0 di anulus tidak melarang adanya siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan daerah terhubung sederhana vs terhubung ganda.</p>
<h4>Poin bahasan</h4><p>Domain ℝ² \ {(0, 0)} tidak terhubung sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Teorema Green pada anulus menghasilkan selisih dua integral batas, bukan satu integral batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pastikan D memuat seluruh interior dari setiap kurva tertutup yang berada di dalam D.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem dengan div f = 1 − 4r² negatif di seluruh anulus {r &gt; ½}, tetapi tetap dapat memiliki siklus batas di r = 1 bila div f positif di dalam cakram {r &lt; ½}! Latihan: tentukan apakah kuadran I terbuka {(x, y) : x &gt; 0, y &gt; 0} terhubung sederhana.</p>
<h4>Batas Cakupan</h4><p>Pada sistem yang punya singularitas di titik asal, gunakan domain terbuka tanpa melingkupi asal.</p>
<h4>Keterkaitan</h4><p>Mempertegas syarat ketat Teorema Green (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan Bendixson pada domain ℝ² \ {(0, 0)} seolah-olah domain tersebut terhubung sederhana.</p>
</details>
<details>
<summary><h3>E. Ringkasan perbandingan uji Indeks vs Bendixson–Dulac</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan kedua metode pembuktian ketiadaan siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih uji penolakan paling cepat untuk suatu sistem.</p>
<h4>Poin bahasan</h4><p>Indeks (berdasarkan titik seimbang); Bendixson–Dulac (berdasarkan turunan parsial div(φf)).</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya saling melengkapi: ketika indeks gagal menolak, Dulac sering berhasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung div f dulu (satu baris!); jika gagal, cek titik seimbang dan indeks; bila perlu, coba pembobot Dulac φ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x′ = −x + y², y′ = −y − x²: div f = −2 &lt; 0 langsung selesai dalam satu detik. Untuk x′ = x(3−x−2y), y′ = y(2−x−y): keduanya (indeks pelana maupun Dulac φ = 1/xy) berhasil menolak siklus batas! Latihan: pilih uji tercepat untuk x′ = y + x³, y′ = −x + y³.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar ℝ².</p>
<h4>Keterkaitan</h4><p>Menutup blok teori penolakan sebelum masuk ke estimasi letak siklus Bab 11 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menganggap kegagalan kedua uji penolakan otomatis membuktikan adanya siklus batas.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Menaksir letak siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyempitan anulus r₁ ≤ r ≤ r₂ agar rentang lokasi siklus batas semakin tajam.</p>
<details>
<summary><h3>A. Mempersempit batas r₁ dan r₂ pada sistem polar</h3></summary>
<p><strong>Catatan:</strong> Mencari nilai r₁ terbesar dengan min r′ &gt; 0 dan r₂ terkecil dengan max r′ &lt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun selang jari-jari terketat yang tetap memenuhi syarat Poincaré–Bendixson.</p>
<h4>Poin bahasan</h4><p>Fungsi radial r′ = r[a(θ) − b(θ)r²]; optimasi batas atas dan bawah.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus batas wajib berada seluruhnya di dalam anulus {r₁ ≤ r ≤ r₂}.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan min_θ(r′) = 0 untuk r₁ dan max_θ(r′) = 0 untuk r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r² + 0,2 sin θ): min = r(0,8 − r²) ⇒ r₁ = √0,8 ≈ 0,894; max = r(1,2 − r²) ⇒ r₂ = √1,2 ≈ 1,095! Jadi siklus batas pasti berada di cincin sempit 0,894 ≤ r ≤ 1,095. Latihan: persempit cincin untuk r′ = r(4 − r² + 0,5 cos 3θ).</p>
<h4>Batas Cakupan</h4><p>Jika gangguan sudut terlalu besar, anulus lingkaran tunggal mungkin tidak cukup.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 6.C dengan estimasi amplitudo Bab 17 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memilih r₁ terlalu besar sehingga pada sebagian sudut θ diperoleh r′ &lt; 0.</p>
</details>
<details>
<summary><h3>B. Menggunakan kurva r′ = 0 sebagai penuntun bentuk</h3></summary>
<p><strong>Catatan:</strong> Memplot lokus r′(r, θ) = 0 untuk memperkirakan bentuk lonjong siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca bahwa siklus batas selalu memotong atau berada di antara nilai ekstrem r′ = 0.</p>
<h4>Poin bahasan</h4><p>Kurva r′ = 0; batas dalam dan luar non-lingkaran.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada siklus batas yang boleh seluruhnya berada di daerah r′ &gt; 0 atau seluruhnya di daerah r′ &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan r′(r, θ) = 0 untuk r(θ); ambil r₁ = min r(θ) dan r₂ = max r(θ).</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r² + 0,2 sin θ), kurva r′ = 0 adalah r(θ) = √(1 + 0,2 sin θ) yang berayun dari 0,894 sampai 1,095. Siklus batas harus berada di dalam pita tersebut! Latihan: cari r(θ) untuk r′ = r(2 − r² − 0,4 cos 2θ).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bila θ′ tidak bernilai nol di sekitar pita.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pendekatan amplitudo Bab 17 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menganggap siklus batas berimpit persis dengan kurva r′ = 0 (padahal ada pergeseran fase kecil akibat θ′).</p>
</details>
<details>
<summary><h3>C. Menggunakan fungsi energi E(x, y) untuk melokalisasi siklus</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan laju perubahan dE/dt pada osilator teredam lemah untuk mencari kontur energi seimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari nilai E* tempat ∮ dE/dt dt = 0 sebagai taksiran letak siklus batas.</p>
<h4>Poin bahasan</h4><p>Rata-rata perubahan energi sepanjang satu putaran; osilator hampir konservatif.</p>
<h4>Definisi &amp; notasi</h4><p>Pada siklus batas, total perubahan energi bersih dalam satu periode wajib nol: ∮_Γ dE = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dE/dt pada kontur lingkaran E = ½r² dan cari jari-jari r* agar integral satu putarannya nol.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y, y′ = −x + 0,1(1 − x²)y (Van der Pol lemah), E = ½(x² + y²) dan dE/dt = 0,1(1 − x²)y². Pada x = R cos θ, y = R sin θ, integral nol memberi ∫₀²π (1 − R² cos²θ)sin²θ dθ = π(1 − R²/4) = 0 ⇒ R ≈ 2! Latihan: hitung R taksiran bila suku (1 − x²) diganti (1 − 4x²).</p>
<h4>Batas Cakupan</h4><p>Pendekatan rata-rata formal untuk Van der Pol dibahas lengkap di Buku 27.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Buku 27 (*Osilator Van der Pol*) (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira siklus batas tepat berjari-jari R = 2 untuk parameter ε = 5 besar (padahal hanya akurat untuk ε ≪ 1!).</p>
</details>
<details>
<summary><h3>D. Menaksir periode T siklus batas di dalam anulus</h3></summary>
<p><strong>Catatan:</strong> Menggunakan batas minimum dan maksimum |θ′| di dalam anulus R untuk mengapit periode T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung T_min = 2π/max|θ′| dan T_max = 2π/min|θ′|.</p>
<h4>Poin bahasan</h4><p>Pertidaksamaan laju sudut θ′ pada anulus.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 0 &lt; ω_min ≤ θ′ ≤ ω_max di seluruh anulus R, maka 2π/ω_max ≤ T ≤ 2π/ω_min.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi batas bawah dan atas θ′(r, θ) di dalam r₁ ≤ r ≤ r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), θ′ = 2 + 0,2r² sin θ di dalam 0,9 ≤ r ≤ 1,1: ω_min ≥ 2 − 0,242 = 1,758 dan ω_max ≤ 2 + 0,242 = 2,242, sehingga 2,80 ≤ T ≤ 3,57! Latihan: apit periode T untuk θ′ = 1 + 0,1 cos θ.</p>
<h4>Batas Cakupan</h4><p>Syarat perlu θ′ &gt; 0 (atau &lt; 0) di seluruh anulus.</p>
<h4>Keterkaitan</h4><p>Melengkapi estimasi amplitudo pada Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengambil θ′ pada titik tengah saja tanpa mengapit nilai ekstrem di seluruh anulus.</p>
</details>
<details>
<summary><h3>E. Ringkasan audit lokasi siklus</h3></summary>
<p><strong>Catatan:</strong> Menyatukan tiga alat pelokalisasian: anulus ketat, kurva r′ = 0, dan neraca energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan taksiran letak dan periode siklus batas beserta batas galatnya.</p>
<h4>Poin bahasan</h4><p>Pita anulus [r₁, r₂]; rentang periode [T_min, T_max].</p>
<h4>Definisi &amp; notasi</h4><p>Rentang yang valid selalu menjamin siklus batas eksak berada di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis r₁ ≤ r(t) ≤ r₂ dan cek bahwa r′ &gt; 0 di r₁ serta r′ &lt; 0 di r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A (0,894 ≤ r ≤ 1,095), amplitudo siklus batas dijamin berada dalam selang 1,00 ± 0,10. Latihan: sajikan laporan ringkas lokasi dan periode bagi r′ = r(1 − r² + 0,1 cos θ), θ′ = 3.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar.</p>
<h4>Keterkaitan</h4><p>Menyiapkan tabel kerja Bab 12 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Melaporkan satu angka tunggal hasil tebakan tanpa mencantumkan batas bawah dan atas anulus.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Tabel pemeriksaan daerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum daftar periksa lengkap pembuktian keberadaan maupun ketiadaan siklus batas.</p>
<details>
<summary><h3>A. Tabel pemeriksaan syarat Poincaré–Bendixson</h3></summary>
<p><strong>Catatan:</strong> Menyediakan 5 baris verifikasi berurutan sebelum mengklaim keberadaan siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit setiap langkah pembuktian keberadaan orbit periodik.</p>
<h4>Poin bahasan</h4><p>Cek: f ∈ C¹, R tertutup &amp; terbatas, R bebas titik seimbang, f·n &lt; 0 di ∂R, dan cek sudut.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh lima baris wajib berstatus LULUS.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi satu baris untuk tiap hipotesis dengan bukti aljabar eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk anulus {0,5 ≤ r ≤ 1,5} pada r′ = r(1 − r²), θ′ = 1: kelima baris lulus (f polinomial C¹, kompak, r=0 terbuang, r′(0,5)=0,375&gt;0, r′(1,5)=−1,875&lt;0, tanpa sudut). Latihan: isi tabel untuk anulus pada Bab 6.C.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan keberadaan minimal satu orbit periodik.</p>
<h4>Keterkaitan</h4><p>Referensi operasional Bab 4–6 dan Bab 15 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Melupakan baris pemeriksaan 'bebas titik seimbang di dalam R'.</p>
</details>
<details>
<summary><h3>B. Tabel pemeriksaan kriteria Bendixson–Dulac</h3></summary>
<p><strong>Catatan:</strong> Menyediakan 4 baris verifikasi untuk pembuktian ketiadaan siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit keabsahan domain terhubung sederhana dan tanda div(φf).</p>
<h4>Poin bahasan</h4><p>Cek: f ∈ C¹, D terhubung sederhana, φ &gt; 0 di D, dan div(φf) bertanda tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat baris wajib lulus agar penolakan sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rumus eksplisit div(φf) dan bukti pertidaksamaannya di D.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model persaingan Bab 10.C dengan D = kuadran I terbuka dan φ = 1/(xy): div(φf) = −1/x − 1/y &lt; 0 di seluruh D (lulus!). Latihan: isi tabel untuk x′ = −2x + y², y′ = −y − x².</p>
<h4>Batas Cakupan</h4><p>Jika div(φf) berganti tanda, catat status 'TIDAK MENYIMPULKAN'.</p>
<h4>Keterkaitan</h4><p>Referensi operasional Bab 10 (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Mengisi 'GAGAL = ADA SIKLUS BATAS' saat div f berubah tanda.</p>
</details>
<details>
<summary><h3>C. Tabel pemeriksaan indeks Poincaré</h3></summary>
<p><strong>Catatan:</strong> Menyusun format rekapitulasi titik seimbang, det J, dan indeks masing-masing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat Σ I(pᵢ) = +1 secara transparan.</p>
<h4>Poin bahasan</h4><p>Kolom: titik pᵢ, Jacobian J(pᵢ), det J(pᵢ), jenis, indeks I(pᵢ).</p>
<h4>Definisi &amp; notasi</h4><p>Catat seluruh titik seimbang sistem (termasuk yang berada di sumbu koordinat).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan indeks untuk setiap subhimpunan yang mungkin dilingkupi kurva tertutup sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Lotka–Volterra: (0,0) → det = −1 → I = −1; (1,1) → det = +1 → I = +1. Hanya {(1,1)} berjumlah +1. Latihan: buat tabel indeks untuk x′ = x(1 − x), y′ = y(2 − y).</p>
<h4>Batas Cakupan</h4><p>Untuk titik degenerate (det J = 0), hitung indeks dengan definisi sudut atau polar.</p>
<h4>Keterkaitan</h4><p>Referensi operasional Bab 7–9 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Melewatkan titik seimbang batas saat menyusun daftar seluruh titik.</p>
</details>
<details>
<summary><h3>D. Tabel perbandingan siklus batas vs pusat vs atraktor</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ketiga objek batas planar secara ringkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan stabilitas orbital siklus batas dari stabilitas titik setimbang.</p>
<h4>Poin bahasan</h4><p>Keterisolasian, stabilitas, dimensi himpunan ω.</p>
<h4>Definisi &amp; notasi</h4><p>Himpunan ω berupa titik (dim 0) vs kurva tertutup (dim 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan apakah lintasan menuju titik tunggal, berosilasi tergantung x₀, atau menuju satu kurva terisolasi.</p>
<h4>Contoh &amp; latihan</h4><p>Simpul stabil (ω = titik), pusat (orbit bergantung x₀), siklus batas stabil (ω = kurva terisolasi unik di lingkungannya). Latihan: cocokkan tiga sistem polar contoh.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar ℝ².</p>
<h4>Keterkaitan</h4><p>Penutup rujukan sebelum Bab 13 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyebut siklus batas stabil sebagai 'titik setimbang'.</p>
</details>
<details>
<summary><h3>E. Peta keputusan analisis siklus batas planar</h3></summary>
<p><strong>Catatan:</strong> Merangkum alur kerja cepat dari soal mentah hingga kesimpulan akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengurutkan langkah analisis tanpa membuang waktu.</p>
<h4>Poin bahasan</h4><p>Urutan: titik seimbang → uji indeks → uji Bendixson/Dulac → bangun daerah R → Poincaré–Bendixson.</p>
<h4>Definisi &amp; notasi</h4><p>Uji penolakan murah selalu dijalankan sebelum membangun daerah R.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti lima tahap secara berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Saat diberi model baru di ujian, cari titik seimbang dulu; jika semua pelana langsung tolak dalam 10 detik. Jika ada titik tak stabil berindeks +1, langsung bangun anulus/poligon terperangkap! Latihan: terapkan alur 5 tahap pada x′ = −x + y³, y′ = −2y + x.</p>
<h4>Batas Cakupan</h4><p>Untuk parameter yang bervariasi (bifurkasi Hopf), lanjutkan ke Buku 25.</p>
<h4>Keterkaitan</h4><p>Menjadi panduan praktis menuju Bab 14–18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Langsung menggambar potret fase tanpa mencari titik seimbang dan tanda div f terlebih dahulu.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan umum siklus batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis kesalahan logika dan aljabar paling sering muncul pada analisis siklus batas.</p>
<details>
<summary><h3>A. Menganggap titik pusat linier sebagai siklus batas</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kekeliruan yang mencampuradukkan keluarga orbit bersarang kontinu dengan orbit terisolasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji keterisolasian orbit sebelum menyebutnya siklus batas.</p>
<h4>Poin bahasan</h4><p>Prinsip homogenitas; sensitivitas terhadap perturbasi ε.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap orbit periodik di ℝ² terbagi menjadi dua kelas saling lepas: non-terisolasi (pusat) atau terisolasi (siklus batas).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah ada orbit tertutup lain yang menempel di sebelah orbit ini? Jika ya, bukan siklus batas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y, y′ = −4x, setiap elips 4x² + y² = C adalah orbit periodik, sehingga tidak ada yang terisolasi (bukan siklus batas!). Latihan: buktikan hal serupa untuk x′ = y, y′ = −x − x³.</p>
<h4>Batas Cakupan</h4><p>Merujuk Bab 2.A–E.</p>
<h4>Keterkaitan</h4><p>Menjaga ketepatan istilah pada seluruh Bab 14–18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menulis 'ada siklus batas pada r = 1' untuk osilator harmonik sederhana.</p>
</details>
<details>
<summary><h3>B. Melupakan syarat bebas titik seimbang pada anulus R</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan mengapa menyisakan titik seimbang stabil/pelana di dalam R meruntuhkan klaim orbit periodik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu selalu mengecek f(x, y) ≠ 0 di seluruh R.</p>
<h4>Poin bahasan</h4><p>Daerah berlubang vs cakram penuh.</p>
<h4>Definisi &amp; notasi</h4><p>Cakram r ≤ 2 pada r′ = r(1 − r²) memuat (0, 0) sehingga tidak sah dipakai langsung untuk Poincaré–Bendixson.</p>
<h4>Rumus &amp; prosedur</h4><p>Wajib buang lingkungan kecil di sekitar titik asal (atau titik seimbang tak stabil) agar R tidak memuat f = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Cakram {r ≤ 2} memiliki aliran masuk di r = 2 tetapi memuat titik asal (0, 0); baru setelah dilubangi menjadi {0,5 ≤ r ≤ 2} teorema berlaku sah! Latihan: identifikasi alasan mengapa {0 ≤ x ≤ 3, 0 ≤ y ≤ 3} belum cukup bagi Sel'kov.</p>
<h4>Batas Cakupan</h4><p>Lihat Bab 4.B dan 4.D.</p>
<h4>Keterkaitan</h4><p>Mencegah cacat bukti pada Bab 15 dan 18 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menulis 'karena aliran masuk di batas luar, pasti ada siklus batas di dalam'.</p>
</details>
<details>
<summary><h3>C. Menerapkan Bendixson pada domain berlubang</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan penerapan Teorema Green pada daerah yang tidak terhubung sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa ada tidaknya lubang sebelum memakai kriteria Bendixson–Dulac.</p>
<h4>Poin bahasan</h4><p>Keterhubungan sederhana D.</p>
<h4>Definisi &amp; notasi</h4><p>Anulus {0,5 ≤ r ≤ 2} BUKAN domain terhubung sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap lingkaran di dalam D dapat diciutkan menjadi satu titik tanpa keluar dari D.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), div f = 2 − 4r² negatif untuk semua r &gt; 0,71. Meski demikian siklus batas tetap ada di r = 1 karena {r &gt; 0,71} memiliki lubang berisi titik asal! Latihan: periksa keabsahan domain pada x′ = −x + y, y′ = −x − y.</p>
<h4>Batas Cakupan</h4><p>Merujuk Bab 10.D.</p>
<h4>Keterkaitan</h4><p>Mempertegas syarat ketat analisis vektor (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Menggunakan domain r &gt; 1 untuk menolak siklus batas pada r = 2.</p>
</details>
<details>
<summary><h3>D. Salah logika satu arah pada indeks dan Bendixson</h3></summary>
<p><strong>Catatan:</strong> Membedakan syarat perlu, syarat cukup, dan kegagalan uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan logis yang tepat saat uji tidak menolak.</p>
<h4>Poin bahasan</h4><p>Logika implikasi P ⇒ Q ≠ (Q ⇒ P).</p>
<h4>Definisi &amp; notasi</h4><p>div f berganti tanda ≠ ada siklus batas; ΣI = +1 ≠ ada siklus batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Hanya gunakan istilah 'tidak mungkin ada' (untuk Bendixson/indeks) dan 'dijamin ada' (untuk Poincaré–Bendixson).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = x(1 − x²), y′ = −y memiliki div f = 1 − 3x² − 1 = −3x² ≤ 0 (bernilai 0 di sumbu y) dan ΣI = +1 di (0,0), tetapi tidak punya siklus batas karena y(t) = y₀e<sup>−t</sup> → 0! Latihan: jelaskan mengapa contoh ini lolos uji indeks tetapi tak bersiklus batas.</p>
<h4>Batas Cakupan</h4><p>Menekankan ketepatan penalaran matematis.</p>
<h4>Keterkaitan</h4><p>Sangat penting pada latihan Bab 14 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menulis 'karena uji Bendixson gagal, sistem terbukti memiliki siklus batas'.</p>
</details>
<details>
<summary><h3>E. Salah menentukan arah tanda normal keluar di batas bawah/kiri</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan tanda x′ &gt; 0 vs x′ &lt; 0 pada empat sisi segiempat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa arah panah masuk di kiri (x′ &gt; 0), kanan (x′ &lt; 0), bawah (y′ &gt; 0), dan atas (y′ &lt; 0).</p>
<h4>Poin bahasan</h4><p>Orientasi normal keluar n = (−1,0), (1,0), (0,−1), (0,1).</p>
<h4>Definisi &amp; notasi</h4><p>Di batas dalam lubang, arah masuk ke R justru mengarah KELUAR dari lubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar kotak sederhana dengan panah mengarah ke tengah sebelum menguji pertidaksamaan aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kotak [0, 5] × [0, 5]: di x = 0 masuk berarti x′ &gt; 0; di x = 5 masuk berarti x′ &lt; 0; di y = 0 masuk berarti y′ &gt; 0; di y = 5 masuk berarti y′ &lt; 0. Latihan: tuliskan syarat masuk untuk sisi x + y = 8 di kuadran I.</p>
<h4>Batas Cakupan</h4><p>Merujuk Bab 5.C dan 6.B.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan konstruksi Bab 15 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menggunakan x′ &lt; 0 di batas kiri x = 0 sehingga aliran sebenarnya meninggalkan kotak.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan identifikasi siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan mengidentifikasi ada/tidaknya siklus batas serta kestabilannya.</p>
<details>
<summary><h3>A. Latihan sistem polar satu dan dua siklus batas</h3></summary>
<p><strong>Catatan:</strong> Melatih faktorisasi f(r) dan uji tanda radial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan seluruh siklus batas dan kestabilannya pada sistem polar.</p>
<h4>Poin bahasan</h4><p>Akar r* &gt; 0; uji f′(r*).</p>
<h4>Definisi &amp; notasi</h4><p>Akar r* = 0 adalah titik seimbang, bukan siklus batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan r′ = f(r), buang r = 0, lalu uji tanda di setiap selang positif.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: r′ = r(9 − r²), θ′ = 1 ⇒ satu siklus batas stabil di r = 3. Soal 2: r′ = r(r − 2)(5 − r), θ′ = −2 ⇒ r = 2 tak stabil, r = 5 stabil (berputar searah jarum jam). Latihan: selesaikan r′ = r(1 − r)(r − 4)², θ′ = 1.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem polar terpisah.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 1.D dan 3.A–C (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memasukkan r = 0 sebagai salah satu siklus batas.</p>
</details>
<details>
<summary><h3>B. Latihan menguji ketiadaan siklus via Bendixson–Dulac</h3></summary>
<p><strong>Catatan:</strong> Melatih penggunaan div f dan fungsi pembobot φ = 1/(xy).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara sah tidak adanya orbit tertutup.</p>
<h4>Poin bahasan</h4><p>Cek domain terhubung sederhana dan tanda div(φf).</p>
<h4>Definisi &amp; notasi</h4><p>Jangan lupa menyebutkan domain D tempat uji berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung div f dulu; jika gagal, coba φ = 1/(xy) atau e<sup>kx</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: x′ = −x + y² − x³, y′ = −y + x² − y³ ⇒ div f = −2 − 3x² − 3y² &lt; 0 di seluruh ℝ² (bebas siklus!). Soal 2: x′ = x(4 − x − y), y′ = y(2 − x − 3y) dengan φ = 1/(xy) ⇒ div(φf) = −1/y − 3/x &lt; 0 di kuadran I. Latihan: uji x′ = x − y³, y′ = 2y + x³.</p>
<h4>Batas Cakupan</h4><p>Bila div f berganti tanda, catat bahwa uji tidak menyimpulkan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 10.A–C (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Lupa mengutip domain terhubung sederhana saat menyimpulkan.</p>
</details>
<details>
<summary><h3>C. Latihan menguji ketiadaan siklus via indeks Poincaré</h3></summary>
<p><strong>Catatan:</strong> Melatih pendaftaran titik seimbang dan perhitungan Σ I(pᵢ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menolak keberadaan siklus batas tanpa menghitung divergensi.</p>
<h4>Poin bahasan</h4><p>det J(pᵢ) dan jumlah indeks.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap orbit periodik wajib memenuhi Σ I(pᵢ) = +1.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari semua titik seimbang, hitung det J, tentukan I = ±1.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = x + e<sup>−y</sup>, y′ = −y punya titik seimbang tunggal (−1, 0) dengan J = [[1, −1], [0, −1]] ⇒ det J = −1 (pelana, I = −1). Karena hanya ada satu pelana, bebas orbit periodik! Latihan: uji sistem x′ = y, y′ = x − x³.</p>
<h4>Batas Cakupan</h4><p>Sistem x′ = y, y′ = x − x³ punya (0,0) pelana (−1) dan (±1,0) pusat (+1) sehingga ΣI = +1 (tidak ditolak indeks!).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 7–9 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira adanya dua pusat berarti pasti ada siklus batas.</p>
</details>
<details>
<summary><h3>D. Latihan membedakan pusat vs siklus batas</h3></summary>
<p><strong>Catatan:</strong> Menguji kemampuan memisahkan orbit konservatif dari siklus batas stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu sistem memiliki pusat atau siklus batas.</p>
<h4>Poin bahasan</h4><p>Uji energi kekal dE/dt = 0 vs dE/dt ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dE/dt ≡ 0 di sekitar titik berindeks +1, terbentuk pusat.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji E = ½(x² + y²) atau fungsi energi Hamiltonian H(x, y).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y, y′ = −x − x⁵, E = ½y² + ½x² + ⅙x⁶ memenuhi dE/dt ≡ 0 (pusat, bukan siklus batas!). Sebaliknya x′ = y + x(1−r²), y′ = −x + y(1−r²) punya dE/dt = 2r²(1−r²) ≠ 0 (siklus batas di r = 1). Latihan: uji x′ = y − x(x²+y²), y′ = −x − y(x²+y²).</p>
<h4>Batas Cakupan</h4><p>Merujuk Bab 2.</p>
<h4>Keterkaitan</h4><p>Meningkatkan ketajaman diagnosis sebelum Bab 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyebut sistem konservatif nonlinier sebagai siklus batas.</p>
</details>
<details>
<summary><h3>E. Pembahasan audit jawaban identifikasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelengkapan alasan matematis pada tiap soal Bab 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu bukti identifikasi sudah ketat.</p>
<h4>Poin bahasan</h4><p>Checklist alasan: definisi, domain, tanda, dan teorema rujukan.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap klaim wajib disertai dasar teorema yang cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah alasan hanya berupa dugaan grafik tanpa bukti analitik.</p>
<h4>Contoh &amp; latihan</h4><p>Menulis 'karena tidak terlihat lingkaran, tak ada siklus batas' tidak sah; bukti sah wajib memakai indeks atau Bendixson–Dulac. Latihan: perbaiki bukti lemah untuk x′ = −3x + sin y, y′ = cos x − 2y (gunakan div f = −5 &lt; 0!).</p>
<h4>Batas Cakupan</h4><p>Khusus latihan Bab 14.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan konstruksi Bab 15 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan tanpa menyebutkan nama teorema dan syarat berlakunya.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Latihan daerah terperangkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan anulus lingkaran dan poligon kuadran I untuk membuktikan keberadaan siklus batas via Poincaré–Bendixson.</p>
<details>
<summary><h3>A. Latihan anulus pada sistem polar terganggu</h3></summary>
<p><strong>Catatan:</strong> Menghitung r₁ dan r₂ eksplisit untuk sistem hampir simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai batas min/max fungsi sudut untuk merancang anulus.</p>
<h4>Poin bahasan</h4><p>Batas −1 ≤ cos θ, sin θ ≤ 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan r₁ &gt; 0 agar titik asal terbuang.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan batas bawah untuk r₁ dan batas atas untuk r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r′ = r(4 − r² + cos θ), θ′ = 1: r′ ≥ r(3 − r²) dan r′ ≤ r(5 − r²). Pilih r₁ = 1 (r′ ≥ 2 &gt; 0) dan r₂ = 3 (r′ ≤ −12 &lt; 0). Anulus {1 ≤ r ≤ 3} sah memuat siklus batas! Latihan: persempit batasnya menjadi r₁ = 1,7 dan r₂ = 2,3.</p>
<h4>Batas Cakupan</h4><p>Cek juga θ′ ≠ 0 di dalam anulus.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.A dan 6.C (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memilih r₂ = 2 padahal di θ = 0 berlaku r′ = 2(4 − 4 + 1) = +2 &gt; 0 (keluar!).</p>
</details>
<details>
<summary><h3>B. Latihan anulus dengan transformasi ke polar dari Kartesius</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rr′ = xx′ + yy′ pada sistem polinomial kubik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan radial dari bentuk Kartesius dan menemukan R.</p>
<h4>Poin bahasan</h4><p>Identitas rr′ = xx′ + yy′; penyederhanaan x² + y² = r².</p>
<h4>Definisi &amp; notasi</h4><p>Sistem berbentuk x′ = x − y − x(x² + 2y²), y′ = x + y − y(x² + 2y²).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rr′ = r² − r²(x² + 2y²); gunakan batas r² ≤ x² + 2y² ≤ 2r²!</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh r(1 − 2r²) ≤ r′ ≤ r(1 − r²)! Pilih r₁ = 0,5 (r′ ≥ 0,5·0,5 = 0,25 &gt; 0) dan r₂ = 1,5 (r′ ≤ 1,5·(−1,25) = −1,875 &lt; 0). Ada siklus batas di {0,5 ≤ r ≤ 1,5}! Latihan: periksa apakah ada titik seimbang di dalam anulus.</p>
<h4>Batas Cakupan</h4><p>Bila batas tak berfaktor rapi, coba fungsi elips Lyapunov.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 1.D dan 6.A (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Menulis x² + 2y² = r² sehingga kehilangan faktor 2 pada batas bawah.</p>
</details>
<details>
<summary><h3>C. Latihan daerah perangkap menggunakan elips</h3></summary>
<p><strong>Catatan:</strong> Menggunakan G(x, y) = ax² + by² untuk membuktikan aliran masuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dG/dt = 2axx′ + 2byy′.</p>
<h4>Poin bahasan</h4><p>Gradien elips; nilai batas c₁ dan c₂.</p>
<h4>Definisi &amp; notasi</h4><p>Pilih c₁ kecil (dekat asal tak stabil) dan c₂ besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dG/dt &gt; 0 pada G = c₁ dan dG/dt &lt; 0 pada G = c₂.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = x − y − x³, y′ = x + y − y³, pakai lingkaran G = x² + y²: dG/dt = 2(x² + y² − x⁴ − y⁴). Karena ½r⁴ ≤ x⁴ + y⁴ ≤ r⁴, diperoleh 2r²(1 − r²) ≤ dG/dt ≤ 2r²(1 − ½r²). Pilih r₁ = 0,5 dan r₂ = 2! Latihan: periksa nilai dG/dt di titik (2, 0) dan (√2, √2).</p>
<h4>Batas Cakupan</h4><p>Catatan: gunakan Cauchy–Schwarz (x² + y²)² ≤ 2(x⁴ + y⁴).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 23 dan Buku 24 (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Salah menulis x⁴ + y⁴ ≥ r⁴ (padahal x⁴ + y⁴ ≤ r⁴!).</p>
</details>
<details>
<summary><h3>D. Latihan melubangi titik seimbang tak stabil</h3></summary>
<p><strong>Catatan:</strong> Memastikan titik seimbang tunggal di dalam daerah luar bersifat sumber (repeller).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Jacobian dan memverifikasi tr J &gt; 0 dan det J &gt; 0.</p>
<h4>Poin bahasan</h4><p>Cakram kecil B_ε(p); syarat Re(λ) &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Sumber linier (simpul/spiral tak stabil) menjamin adanya elips kecil berarah keluar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung J(p), cek tr &gt; 0 dan det &gt; 0, lalu nyatakan lubang kecil B_ε(p) terbuang dari R.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab C, di (0, 0) diperoleh J = [[1, −1], [1, 1]] dengan λ = 1 ± i (spiral tak stabil), sehingga lubang kecil di asal sah! Latihan: periksa jenis titik seimbang (0, 0) pada x′ = 2x − y − x³, y′ = x + 2y − y³.</p>
<h4>Batas Cakupan</h4><p>Jika titik seimbang adalah pelana, tidak cukup melubangi dengan lingkaran kecil.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.B (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi apakah ada titik seimbang lain di antara lubang dan batas luar.</p>
</details>
<details>
<summary><h3>E. Rubrik audit bukti daerah terperangkap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelengkapan pembuktian Poincaré–Bendixson pada soal latihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun bukti tertulis bebas celah.</p>
<h4>Poin bahasan</h4><p>Lima cek: kompak, C¹, bebas f = 0, batas luar masuk, batas dalam masuk.</p>
<h4>Definisi &amp; notasi</h4><p>Semua klaim pertidaksamaan harus sah untuk seluruh θ atau seluruh segmen.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca kembali setiap tanda &lt; dan &gt; pada dG/dt di r₁ dan r₂.</p>
<h4>Contoh &amp; latihan</h4><p>Bukti lengkap Subbab C mencakup: ketaksamaan x⁴ + y⁴, cek J(0,0), cek tidak ada titik seimbang lain, dan kesimpulan Poincaré–Bendixson. Latihan: susun bukti lengkap 5 baris bagi r′ = r(2 − r² + 0,5 sin θ), θ′ = 1.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar.</p>
<h4>Keterkaitan</h4><p>Menyiapkan studi kasus Bab 16–18 (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Melewatkan bukti ketiadaan titik seimbang tambahan di dalam daerah R.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Soal cerita osilasi berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan siklus batas pada dua model nyata osilasi mandiri: rangkaian listrik umpan balik dan osilator biologi.</p>
<details>
<summary><h3>A. Model rangkaian osilator umpan balik nonlinier</h3></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan orde dua arus dengan resistansi negatif pada amplitudo kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan resistansi nonlinier R(I) = −R₀ + αI² menjadi sistem planar.</p>
<h4>Poin bahasan</h4><p>Induktor L, kapasitor C, elemen nonlinier −R₀I + αI³.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk tak berdimensi menghasilkan x′ = y, y′ = −x + μ(1 − x²)y (tipe Van der Pol).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan x = tegangan/arus terskala dan y = x′; identifikasi parameter penguatan μ &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk μ = 0,5, pada amplitudo kecil |x| &lt; 1 suku redaman +0,5(1 − x²)y menyuntikkan energi (pertumbuhan); pada amplitudo besar |x| &gt; 1 menyedot energi (peluruhan). Latihan: hitung tr J dan det J di titik seimbang (0, 0).</p>
<h4>Batas Cakupan</h4><p>Pendekatan rata-rata kuantitatif untuk osilator Van der Pol dibahas penuh di Buku 27.</p>
<h4>Keterkaitan</h4><p>Menunjukkan relevansi fisik langsung siklus batas dalam elektronika (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira rangkaian tanpa sumber AC luar tidak mungkin menghasilkan tegangan berosilasi terus-menerus.</p>
</details>
<details>
<summary><h3>B. Memeriksa titik seimbang dan membuang lubang asal</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa titik asal rangkaian bersifat tak stabil untuk seluruh μ &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan tr J = μ &gt; 0 dan det J = 1 &gt; 0 untuk menjamin aliran keluar dari (0, 0).</p>
<h4>Poin bahasan</h4><p>Spiral tak stabil (0 &lt; μ &lt; 2); simpul tak stabil (μ ≥ 2).</p>
<h4>Definisi &amp; notasi</h4><p>Pada (0, 0), Jacobian adalah [[0, 1], [−1, μ]].</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan diskriminan Δ = μ² − 4 untuk menentukan apakah lintasan keluar berputar atau monoton.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk μ = 0,5, λ = 0,25 ± i√0,9375 ≈ 0,25 ± 0,968i (spiral tak stabil!). Jadi lubang kecil mengelilingi (0, 0) sah mengarahkan aliran ke dalam daerah perangkap. Latihan: klasifikasikan (0, 0) untuk μ = 2 dan μ = 3.</p>
<h4>Batas Cakupan</h4><p>Tidak bergantung pada ukuran batas luar.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.B dan Buku 22 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah tanda pada entri (2,2) matriks Jacobian sehingga mengira titik asal stabil.</p>
</details>
<details>
<summary><h3>C. Membangun osilator biologis polar sederhana (jam sirkadian)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan osilator ritme biologis 24 jam sebagai siklus batas lingkaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan parameter frekuensi θ′ = ω agar periode tepat 24 jam.</p>
<h4>Poin bahasan</h4><p>Frekuensi sudut ω = 2π/24 ≈ 0,2618 rad/jam; laju pemulihan radial γ.</p>
<h4>Definisi &amp; notasi</h4><p>r′ = γr(R² − r²), θ′ = ω.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan γ besar untuk pemulihan cepat setelah gangguan (jet lag) dan ω = 2π/T untuk mengatur periode.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan T = 24 jam, R = 1, dan γ = 0,1 jam⁻¹, gangguan ke r(0) = 1,4 pulih kembali dekat 1 dalam beberapa jam sementara fase berputar stabil dengan periode 24 jam. Latihan: hitung laju pemulihan radial r′(1,4) saat gangguan terjadi.</p>
<h4>Batas Cakupan</h4><p>Model jam sirkadian rinci berbasis ekspresi gen jauh lebih kompleks (di luar cakupan buku ini).</p>
<h4>Keterkaitan</h4><p>Ilustrasi pedagogis ketahanan amplitudo siklus batas (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menyamakan satuan ω dalam rad/jam dengan frekuensi biasa 1/24 siklus/jam.</p>
</details>
<details>
<summary><h3>D. Menafsirkan ketahanan osilasi terhadap gangguan luar</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pemulihan amplitudo vs pergeseran fase (phase shift) pasca-gangguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa amplitudo selalu kembali ke R sedangkan fase bisa bergeser permanen.</p>
<h4>Poin bahasan</h4><p>Stabilitas asimtotik orbital; isokron sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Pada model radial–sudut terpisah, fase θ tergeser sesuai gangguan tanpa kembali ke fase lama.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva r(t) (kembali ke R) dan selisih θ(t) − θ_lama(t) (tetap bergeser).</p>
<h4>Contoh &amp; latihan</h4><p>Jika jam sirkadian mendapat impuls yang menggeser posisi dari (1, 0) ke (0, 1,5), jari-jari meluruh kembali ke 1 tetapi fase tetap maju +6 jam! Latihan: berapa lama gangguan r(0) = 0,5 mencapai r = 0,95 pada γ = 1?</p>
<h4>Batas Cakupan</h4><p>Pembahasan detail isokron dan kurva respons fase berada di literatur dinamika lanjut.</p>
<h4>Keterkaitan</h4><p>Menunjukkan perbedaan stabilitas titik vs stabilitas orbital (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira siklus batas stabil selalu mengembalikan sistem ke fase waktu semula setelah gangguan.</p>
</details>
<details>
<summary><h3>E. Ringkasan audit model osilasi mandiri</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi konsistensi fisik, ketidakstabilan asal, dan keterbatasan model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa seluruh klaim osilasi berkelanjutan dengan alat Bab 4–10.</p>
<h4>Poin bahasan</h4><p>Cek div f berubah tanda; cek titik asal tak stabil; cek keterbatasan energi.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh osilator mandiri nyata wajib memiliki sumber energi internal yang digambarkan suku nonlinier pemompa.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan daerah pemasukan energi (div f &gt; 0) dan daerah disipasi (div f &lt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada model Van der Pol Bab 16.A, div f = μ(1 − x²): positif (memompa) di pita |x| &lt; 1 dan negatif (mendisipasi) di luar |x| &gt; 1. Keseimbangan keduanya melahirkan siklus batas! Latihan: identifikasi daerah memompa dan mendisipasi bagi r′ = r(4 − r²), θ′ = 1.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif amplitudo Bab 17 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mencoba membuat osilasi mandiri pada sistem dengan div f &lt; 0 di seluruh bidang.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Menaksir amplitudo siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat amplitudo dan periode siklus batas tanpa integrasi numerik berat.</p>
<details>
<summary><h3>A. Menaksir amplitudo dari rata-rata energi ∮ dE/dt = 0</h3></summary>
<p><strong>Catatan:</strong> Menerapkan metode keseimbangan energi pada satu putaran lingkaran r = R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung R taksiran bagi osilator hampir harmonik x′ = y, y′ = −x + εh(x, y).</p>
<h4>Poin bahasan</h4><p>Substitusi x = R cos θ, y = R sin θ; integral ⟨cos²θ sin²θ⟩ = ⅛ dan ⟨sin²θ⟩ = ½.</p>
<h4>Definisi &amp; notasi</h4><p>E = ½(x² + y²) ⇒ dE/dt = εyh(x, y).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus rata-rata ∫₀²π h(R cos θ, R sin θ) sin θ dθ = 0 untuk memecahkan R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk h(x, y) = (1 − 4x²)y: ∫₀²π (1 − 4R²cos²θ)sin²θ dθ = π − R²π = 0 ⇒ R ≈ 1! (Berbeda dari Van der Pol standar R ≈ 2 karena koefisien 4 di depan x²!). Latihan: taksir R untuk h(x, y) = (1 − x² − y²)y.</p>
<h4>Batas Cakupan</h4><p>Hanya akurat bila ε sangat kecil (ε ≪ 1).</p>
<h4>Keterkaitan</h4><p>Memperluas Bab 11.C menuju Buku 27 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor ¼ pada rata-rata cos²θ sin²θ = ⅛ dibanding sin²θ = ½.</p>
</details>
<details>
<summary><h3>B. Menaksir amplitudo dari batas dalam–luar anulus</h3></summary>
<p><strong>Catatan:</strong> Menggunakan titik tengah dan lebar pita anulus R = [r₁, r₂] sebagai estimasi kasar berbatas galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan estimasi amplitudo dalam bentuk r_mid ± Δr yang terjamin.</p>
<h4>Poin bahasan</h4><p>r_mid = (r₁ + r₂)/2; batas galat Δr = (r₂ − r₁)/2.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai amplitudo maksimum eksak selalu berada di dalam [r₁, r₂].</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih r₁ sebesar mungkin dan r₂ sekecil mungkin agar Δr menyusut.</p>
<h4>Contoh &amp; latihan</h4><p>Pada anulus {0,894 ≤ r ≤ 1,095} (Bab 11.A), estimasinya r = 0,995 ± 0,101. Latihan: hitung r_mid dan Δr untuk anulus Bab 15.A setelah dipersempit ke [1,7; 2,3].</p>
<h4>Batas Cakupan</h4><p>Lebih konservatif dibanding rata-rata energi tetapi 100% terjamin ketat.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 11.A dengan laporan teknis (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Mengira r_mid adalah amplitudo eksak siklus batas.</p>
</details>
<details>
<summary><h3>C. Menaksir efek perubahan parameter terhadap amplitudo</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana pembesaran parameter μ atau α menggeser ukuran siklus batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi penskalaan R terhadap parameter model.</p>
<h4>Poin bahasan</h4><p>Penskalaan R ∝ √μ pada bifurkasi Hopf superkritis.</p>
<h4>Definisi &amp; notasi</h4><p>Pada r′ = r(μ − αr²), amplitudo eksak adalah R = √(μ/α).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan akar kuadrat rasio koefisien pertumbuhan vs penekan kubik.</p>
<h4>Contoh &amp; latihan</h4><p>Jika μ dinaikkan 4× lipat dari 0,5 menjadi 2,0 pada r′ = r(μ − r²), amplitudo siklus batas hanya naik 2× lipat dari √0,5 ≈ 0,707 menjadi √2 ≈ 1,414! Latihan: berapa faktor kenaikan μ agar amplitudo naik 3× lipat?</p>
<h4>Batas Cakupan</h4><p>Hukum penskalaan √μ berlaku tepat di dekat ambang bifurkasi Hopf (Buku 25).</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan alami ke analisis bifurkasi Buku 25 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo tumbuh linear sebanding μ alih-alih √μ.</p>
</details>
<details>
<summary><h3>D. Menaksir periode T untuk osilator hampir harmonik</h3></summary>
<p><strong>Catatan:</strong> Membandingkan periode eksak 2π/ω₀ saat ε → 0 terhadap perubahan frekuensi akibat parameter besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai T ≈ 2π/ω₀ sebagai perkiraan awal untuk sistem hampir linier.</p>
<h4>Poin bahasan</h4><p>Frekuensi sudut alami ω₀; koreksi kecil orde ε².</p>
<h4>Definisi &amp; notasi</h4><p>Pada x′ = y, y′ = −ω₀²x + εh(x, y), saat ε kecil periode sangat dekat dengan 2π/ω₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan ω₀ dari koefisien suku linear −ω₀²x, lalu hitung 2π/ω₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = y, y′ = −9x + 0,1(1 − x²)y, ω₀ = 3 sehingga periode taksiran T ≈ 2π/3 ≈ 2,09 satuan waktu! Latihan: taksir T untuk x′ = y, y′ = −4x + 0,05(1 − x²)y.</p>
<h4>Batas Cakupan</h4><p>Untuk μ sangat besar (osilasi relaksasi), T jauh membesar dari 2π/ω₀ (dibahas di Buku 27).</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 11.D (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira periode Van der Pol tetap 2π ketika μ = 10 sangat besar.</p>
</details>
<details>
<summary><h3>E. Ringkasan uji kewajaran amplitudo dan periode</h3></summary>
<p><strong>Catatan:</strong> Menyediakan perbandingan cepat antara taksiran analitik dan perilaku fisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan skala pada hasil simulasi numerik siklus batas.</p>
<h4>Poin bahasan</h4><p>Tiga cek: R ∈ [r₁, r₂], penskalaan √μ, dan T ≈ 2π/ω₀ (ε kecil).</p>
<h4>Definisi &amp; notasi</h4><p>Taksiran kasar yang konsisten melindungi dari kesalahan langkah waktu numerik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil simulasi terhadap batas anulus dan T ≈ 2π/ω₀ sebelum melaporkan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila sebuah simulasi x′ = y, y′ = −x + 0,1(1 − x²)y menghasilkan amplitudo R = 5 atau periode T = 20, langsung terdeteksi ada kesalahan skrip karena seharusnya R ≈ 2 dan T ≈ 2π ≈ 6,28! Latihan: cek kewajaran R = 1,02 pada h(x,y) = (1 − 4x²)y.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem planar.</p>
<h4>Keterkaitan</h4><p>Menyiapkan kajian kasus penutup Bab 18 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mempercayai penuh hasil plot numerik tanpa mengecek terhadap batas anulus analitik.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus siklus pada model interaksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alat Buku 24 pada model glikolisis Sel'kov yang memiliki siklus batas biologis nyata.</p>
<details>
<summary><h3>A. Membaca model glikolisis Sel'kov dan parameter</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan sistem reaksi kimia dua spesies (ADP dan F6P) yang dapat berosilasi mandiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan Sel'kov dan mengidentifikasi parameter positif a, b.</p>
<h4>Poin bahasan</h4><p>Model Sel'kov: x′ = −x + ay + x²y, y′ = b − ay − x²y dengan a, b &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>x ≥ 0 mewakili konsentrasi ADP terskala dan y ≥ 0 konsentrasi F6P terskala.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan parameter uji spesifik a = 0,08 dan b = 0,6.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh sistem x′ = −x + 0,08y + x²y dan y′ = 0,6 − 0,08y − x²y di kuadran I. Kedua variabel wajib nonnegatif. Latihan: cek bahwa x′ ≥ 0 di sumbu x = 0 dan y′ &gt; 0 di sumbu y = 0.</p>
<h4>Batas Cakupan</h4><p>Model ini adalah penyederhanaan dua variabel dari jalur biokimia glikolisis.</p>
<h4>Keterkaitan</h4><p>Studi kasus puncak klasik Strogatz Bab 7.3 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh reaksi kimia selalu meluruh monoton ke satu titik keseimbangan (tanpa osilasi).</p>
</details>
<details>
<summary><h3>B. Menghitung titik seimbang tunggal dan kestabilannya</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan x′ = y′ = 0 dan menguji Jacobian di (x*, y*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan titik seimbang tunggal (x*, y*) tak stabil pada a = 0,08, b = 0,6.</p>
<h4>Poin bahasan</h4><p>Jumlahkan kedua persamaan: x′ + y′ = b − x = 0 ⇒ x* = b.</p>
<h4>Definisi &amp; notasi</h4><p>Substitusi ke y′ = 0 memberi y* = b/(a + b²).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk a = 0,08, b = 0,6: x* = 0,6 dan y* = 0,6/0,44 ≈ 1,364.</p>
<h4>Contoh &amp; latihan</h4><p>Jacobian J(x*, y*) = [[−1 + 2x*y*, a + x*²], [−2x*y*, −(a + x*²)]] = [[0,636; 0,44], [−1,636; −0,44]]. Diperoleh det J = a + x*² = 0,44 &gt; 0 (indeks +1!) dan tr J = +0,196 &gt; 0 ⇒ spiral/simpul tak stabil! Latihan: periksa apakah titik (0,6; 1,364) stabil bila b dinaikkan menjadi 1,0.</p>
<h4>Batas Cakupan</h4><p>Pergantian kestabilan saat b berubah membentuk bifurkasi Hopf (Buku 25).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.B dan 9.A (Perko, 2001).</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat menghitung entri (1,1) Jacobian −1 + 2x*y*.</p>
</details>
<details>
<summary><h3>C. Membangun daerah terperangkap poligon kuadran I</h3></summary>
<p><strong>Catatan:</strong> Merakit segmen batas x = 0, y = 0, y = b/a, dan garis miring x + y = c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi tanda aliran masuk di setiap sisi poligon Sel'kov.</p>
<h4>Poin bahasan</h4><p>Sisi kiri x = 0; bawah y = 0; atas y = 7,5; miring x + y = c; batas kanan x = 7,5.</p>
<h4>Definisi &amp; notasi</h4><p>Di y = b/a = 7,5: y′ = 0,6 − 0,08(7,5) − 7,5x² = −7,5x² ≤ 0 (selalu masuk!).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih c = 8,1 sehingga garis miring x + y = 8,1 memotong y = 7,5 di x = 0,6. Untuk semua x &gt; 0,6 berlaku x′ + y′ = 0,6 − x &lt; 0 (selalu masuk!).</p>
<h4>Contoh &amp; latihan</h4><p>Di x = 8,1 (atau cukup potong di garis miring hingga y = 0 di x = 8,1): semua lima sisi mengarahkan aliran masuk ke dalam poligon kompak R! Latihan: periksa arah vektor tepat di titik sudut (0,6; 7,5) dan (8,1; 0).</p>
<h4>Batas Cakupan</h4><p>Untuk menjamin tidak ada titik seimbang di R, lubang kecil dibuang di sekitar (0,6; 1,364).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.C, 5.D, dan 6.B secara penuh (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Memilih garis miring terlalu dekat sehingga memotong sumbu y = 7,5 di x &lt; 0,6 (tempat x′ + y′ &gt; 0!).</p>
</details>
<details>
<summary><h3>D. Menerapkan Teorema Poincaré–Bendixson dan memeriksa Bendixson</h3></summary>
<p><strong>Catatan:</strong> Menutup bukti keberadaan siklus batas dengan memverifikasi lubang dalam dan ketiadaan kontradiksi Bendixson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan seluruh syarat teorema menjadi satu bukti tertulis utuh.</p>
<h4>Poin bahasan</h4><p>Lubang kecil B_ε(0,6; 1,364) + poligon luar R + div f berubah tanda.</p>
<h4>Definisi &amp; notasi</h4><p>Karena det J = 0,44 &gt; 0 dan tr J = +0,196 &gt; 0, lubang kecil di sekitar (0,6; 1,364) berarah keluar masuk ke R.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis rangkuman bukti: (1) poligon berlubang kompak dan C¹; (2) aliran masuk di seluruh batas luar dan batas dalam; (3) bebas titik seimbang; (4) Poincaré–Bendixson menjamin ≥ 1 siklus batas!</p>
<h4>Contoh &amp; latihan</h4><p>Catatan cek silang: div f = −1 + 2xy − a − x² positif di sekitar titik seimbang (+0,196) dan negatif jauh di sumbu y = 0 (−1,08 − x²), sehingga Bendixson tidak menolak. Latihan: tuliskan batas bawah/atas kurva b tempat siklus batas menghilang (cari akar tr J = 0!).</p>
<h4>Batas Cakupan</h4><p>Bukti ini menjamin keberadaan minimal satu siklus batas; keunikan memerlukan analisis tambahan.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 4, 5, 6, 9, dan 10 (Khalil, 2002).</p>
<h4>Kesalahan umum</h4><p>Lupa membuang titik seimbang (0,6; 1,364) dari poligon sebelum memanggil Poincaré–Bendixson.</p>
</details>
<details>
<summary><h3>E. Kesimpulan buku dan jembatan menuju Buku 25</h3></summary>
<p><strong>Catatan:</strong> Menutup Buku 24 dan menunjukkan bahwa saat parameter b melintasi ambang kritis, siklus batas lahir/hilang (bifurkasi Hopf).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan transisi dari analisis siklus batas pada parameter tetap menuju analisis bifurkasi.</p>
<h4>Poin bahasan</h4><p>Persamaan tr J = 0; transisi Buku 24 → Buku 25.</p>
<h4>Definisi &amp; notasi</h4><p>Di a = 0,08, siklus batas muncul saat b berada pada pita tempat tr J &gt; 0 (sekitar 0,42 &lt; b &lt; 0,79).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat sistem di b = 0,3 (titik seimbang stabil, tanpa osilasi) vs b = 0,6 (siklus batas stabil).</p>
<h4>Contoh &amp; latihan</h4><p>Pada b = 0,3: x* = 0,3, y* = 0,3/0,17 = 1,765, tr J = −1 + 2(0,3)(1,765) − 0,17 = −0,111 &lt; 0 (stabil!). Pada b = 0,6: tr J = +0,196 &gt; 0 (siklus batas!). Kelahiran siklus batas ini adalah topik utama Buku 25 (<em>Analisis Bifurkasi</em>). Latihan akhir: periksa tanda tr J di b = 0,9.</p>
<h4>Batas Cakupan</h4><p>Analisis penuh bifurkasi saddle-node, transkritikal, garpu, dan Hopf dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4><p>Menutup Blueprint Buku 24 dan menyambung mulus ke Buku 25 dalam Rumpun 06 (Strogatz, 2015).</p>
<h4>Kesalahan umum</h4><p>Menarik kesimpulan bahwa parameter b = 0,6 mewakili semua nilai b &gt; 0 tanpa memeriksa ambang tr J = 0.</p>
</details>
</details>
<h2>Daftar Pustaka Utama</h2><ol>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Edisi ke-3). Amsterdam: Academic Press / Elsevier.</li>
<li>Khalil, H. K. (2002). <em>Nonlinear Systems</em> (Edisi ke-3). Upper Saddle River, NJ: Prentice Hall.</li>
<li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (Edisi ke-3). New York: Springer.</li>
<li>Strogatz, S. H. (2015). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (Edisi ke-2). Boca Raton, FL: CRC Press / Westview Press.</li>
</ol>
