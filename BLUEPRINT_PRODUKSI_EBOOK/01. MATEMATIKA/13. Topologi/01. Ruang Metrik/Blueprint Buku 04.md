<h1>Ruang Metrik Lengkap dan Penyempurnaan</h1>

<h2>Identitas dan Peta Buku</h2>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> Topologi | <strong>Rumpun:</strong> 01. Ruang Metrik | <strong>Berkas:</strong> Blueprint Buku 04.md</p>
<p><strong>Cakupan Struktur:</strong> 20 bab, 106 subbab (variasi 5–6 subbab per bab), tingkat pembaca: mahasiswa matematika tahap sarjana yang telah menguasai konsep dasar jarak, bola terbuka, himpunan terbuka/tertutup, kontinuitas, dan konvergensi barisan pada ruang metrik (Buku 01–03).</p>
<p><strong>Batas Cakupan:</strong> kelengkapan abstrak — teorema perpotongan tertutup-mengecil (Cantor), pewarisan sifat lengkap, katalog ruang metrik lengkap dan tak lengkap, aplikasi awal Teorema Kategori Baire, serta pembangunan dan ketunggalan penyempurnaan suatu ruang metrik; aksioma kelengkapan serta konstruksi bilangan real Dedekind menjadi milik cabang Calculus Buku 39, dan teorema titik tetap pemetaan kontraktif Banach menjadi milik Buku 20.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN 0-13-181629-2 (978-0-13-181629-9). Khususnya §43 Complete Metric Spaces dan §48 A Space-Filling Curve / Baire Spaces.</li>
  <li>Kreyszig, E. (1978). <em>Introductory Functional Analysis with Applications</em>. John Wiley &amp; Sons. ISBN 0-471-50731-8. Khususnya Bab 1.4–1.6: Convergence, Cauchy Sequences, Completeness, dan Completion of Metric Spaces.</li>
  <li>Rudin, W. (1976). <em>Principles of Mathematical Analysis</em> (ed. ke-3). McGraw-Hill. ISBN 0-07-054235-X (978-0-07-054235-8). Khususnya Bab 3: Numerical Sequences and Series (Cauchy Sequences, Completeness, Compactness).</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (ed. ke-2). Oxford University Press. ISBN 978-0-19-956308-1. Khususnya bab kelengkapan dan ruang metrik lengkap.</li>
</ul>

<h2>Daftar Bab Buku 04</h2>

<details>
<summary><h2>Bab 1: Motivasi dan Gagasan Kelengkapan Ruang Metrik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menempatkan kelengkapan sebagai sifat metrik (bukan semata topologis) yang menjamin tidak adanya lubang konvergensi pada ruang metrik abstrak; aksioma kelengkapan Dedekind pada R diserahkan ke cabang Calculus.</p>
  <details>
  <summary><h3>A. Intuisi lubang konvergensi melalui barisan rasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah intuisi lubang konvergensi melalui barisan rasional dalam kerangka motivasi dan gagasan kelengkapan ruang metrik. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi keterbatasan ruang rasional Q terhadap proses limit barisan dan menjelaskan perlunya konsep kelengkapan metrik abstrak.</p>
  <h4>Poin bahasan</h4><p>Fenomena barisan di Q yang suku-sukunya saling mendekat tanpa memiliki limit di Q; perbandingan heuristik dengan celah pada (0, 1); peran kelengkapan dalam analisis dan topologi metrik. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang metrik (X, d); barisan (x_n) di X; ekspansi desimal terpotong a_n ∈ Q menuju √2 ∉ Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau barisan Heron x_0 = 1 dan x_{n+1} = (x_n + 2/x_n)/2 di Q. Setiap x_n rasional positif, x_n^2 ≥ 2 untuk n ≥ 1, dan |x_{n+1} - x_n| = |x_n^2 - 2|/(2x_n) → 0, namun tidak ada L ∈ Q dengan L^2 = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x_0 = 1, x_1 = 3/2 = 1,5, x_2 = 17/12 ≈ 1,4167, x_3 = 577/408 ≈ 1,4142157; selisih |x_3 - x_2| ≈ 0,00245. Latihan: hitung x_1, x_2, x_3 untuk x_{n+1} = (x_n + 3/x_n)/2 dengan x_0 = 2 dan buktikan x_n ∈ Q.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan konstruksi Dedekind untuk R maupun aksioma supremum secara formal; keduanya menjadi cakupan cabang Calculus Buku 39.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengenalan ruang metrik dan bola pada Buku 01 serta konvergensi barisan pada Buku 03; memotivasi definisi Cauchy di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang metrik padat selalu lengkap (padahal Q padat di R tetapi tidak lengkap).</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal ruang metrik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah definisi formal ruang metrik lengkap dalam kerangka motivasi dan gagasan kelengkapan ruang metrik. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan definisi formal ruang metrik lengkap beserta urutan kuantornya secara presisi dan menguji definisi tersebut pada contoh sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi kelengkapan: setiap barisan Cauchy di (X, d) konvergen ke suatu titik di X; perbedaan status sifat lengkap terhadap ruang sekitar Y ⊇ X; peran ketunggalan limit pada ruang metrik. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>(X, d) lengkap ⇔ (∀(x_n) ⊂ X, (x_n) Cauchy ⇒ ∃x ∈ X, lim_{n→∞} d(x_n, x) = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan (X, d) lengkap: (1) ambil sembarang barisan Cauchy (x_n) di X; (2) bangun kandidat limit x ∈ X menggunakan struktur ruang; (3) buktikan ∀ε &gt; 0, ∃N ∈ N sehingga n ≥ N ⇒ d(x_n, x) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang diskrit (X, d_disc) dengan d_disc(x, y) = 1 untuk x ≠ y bersifat lengkap karena untuk ε = 1/2, setiap barisan Cauchy memenuhi d_disc(x_n, x_m) &lt; 1/2 ⇒ x_n = x_N untuk semua n ≥ N, sehingga konvergen ke x_N ∈ X. Latihan: periksa kelengkapan ruang satu titik dan ruang hingga sembarang.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas karakterisasi setara melalui irisan himpunan tertutup mengecil (Bab 6) atau kategori Baire (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Memakai konsep limit barisan Buku 03; menjadi fondasi seluruh Bab 3–20.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan antara syarat konvergen dan syarat Cauchy sehingga hanya membuktikan barisan konvergen bersifat Cauchy.</p>
  </details>
  <details>
  <summary><h3>C. Kelengkapan sebagai sifat metrik, bukan sifat topologis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah kelengkapan sebagai sifat metrik, bukan sifat topologis dalam kerangka motivasi dan gagasan kelengkapan ruang metrik. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan dengan contoh tandingan bahwa dua metrik homeomorfik pada himpunan sama dapat berbeda status kelengkapannya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat topologis vs sifat metrik (seragam); homeomorfisme antara R dan (-π/2, π/2) melalui fungsi tangen; metrik induksi d_1(x, y) = |arctan x - arctan y| pada R. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1(x, y) = |arctan x - arctan y|; homeomorfisme f: R → (-π/2, π/2), f(x) = arctan x; ruang topologis metrizabel lengkap (Polish/completely metrizable).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menunjukkan d_1 tidak lengkap di R: pilih x_n = n. Maka d_1(x_n, x_m) = |arctan n - arctan m| → 0 karena lim_{n→∞} arctan n = π/2, sehingga (n) Cauchy pada (R, d_1). Namun untuk sembarang x ∈ R, d_1(x_n, x) → π/2 - arctan x &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan n = 100 dan m = 1000, d_1(100, 1000) ≈ |1,5608 - 1,5698| = 0,0090, sedangkan d_std(100, 1000) = 900. Latihan: buktikan barisan x_n = n pada (R, d_2) dengan d_2(x, y) = |e^{-x} - e^{-y}| adalah Cauchy tetapi tidak konvergen.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum kesetaraan metrik dan topologi hasil-induksi secara menyeluruh berada pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan metrik topologis ekuivalen dengan metrik seragam ekuivalen yang diperdalam di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa karena (0, 1) homeomorfik dengan R maka (0, 1) dengan metrik biasa ikut lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Posisi kelengkapan dalam peta rumpun Ruang Metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah posisi kelengkapan dalam peta rumpun ruang metrik dalam kerangka motivasi dan gagasan kelengkapan ruang metrik. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan ketergantungan konseptual antara sifat dasar metrik, kelengkapan, penyempurnaan, dan aplikasi analisis lanjutan.</p>
  <h4>Poin bahasan</h4><p>Hubungan kelengkapan dengan sifat tertutup, kompak, dan terhubung; alur estafet dari Buku 01–03 ke Buku 04 dan transisi ke Buku 05 serta Buku 20. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Implikasi baku: kompak ⇒ lengkap dan terbatas total; lengkap tidak ⇒ kompak (contoh: R); tertutup di ruang lengkap ⇔ lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bagan implikasi logis satu arah: (1) uji apakah ruang lengkap via subruang tertutup atau kriteria Cauchy; (2) bila tidak lengkap, bangun penyempurnaan (Bab 11–12); (3) bila lengkap, terapkan Cantor (Bab 6) atau Baire (Bab 18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [0, 1] kompak sehingga lengkap; R lengkap namun tidak kompak (barisan x_n = n tanpa subbarisan konvergen); (0, 1) tidak lengkap dan tidak kompak. Latihan: berikan contoh ruang metrik terbatas, tertutup di dirinya sendiri, lengkap, namun tidak kompak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bukti teorema Heine–Borel maupun teorema titik tetap kontraktif Banach (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01–03 dengan peta lanjutan Buku 05 (metrik ekuivalen) dan cabang Analisis Fungsional.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'lengkap dan terbatas' otomatis menjamin kompak (salah di ruang berdimensi tak hingga seperti bola tertutup l^2).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan strategi pembuktian kelengkapan dan ketaklengkapkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah ringkasan strategi pembuktian kelengkapan dan ketaklengkapkan dalam kerangka motivasi dan gagasan kelengkapan ruang metrik. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih metode pembuktian yang paling efisien antara konstruksi langsung, pewarisan subruang tertutup, dan pencarian contoh tandingan.</p>
  <h4>Poin bahasan</h4><p>Heuristik pembuktian 'lengkap': langsung, subruang tertutup, hasil kali, dan Cantor; heuristik 'tak lengkap': cari barisan di ruang X yang konvergen di ruang pelengkap Y ke titik di Y \ X. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi A (lengkap): d(x_n, x) → 0 dengan x ∈ X. Strategi B (tak lengkap): ∃(x_n) ⊂ X, y ∈ Y \ X sehingga d_Y(x_n, y) → 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek apakah X ⊆ Y diketahui lengkap: jika ya, cukup periksa apakah X tertutup di Y. 2. Jika X tertutup di Y, simpulkan lengkap; jika ada titik limit y ∈ cl_Y(X) \ X, ambil barisan x_n ∈ X menuju y sebagai bukti tak lengkap. 3. Jika belum ada Y, gunakan definisi langsung atau teorema penyempurnaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuktikan Q tidak lengkap cukup dengan barisan a_n = floor(10^n √2)/10^n ∈ Q menuju √2 ∈ R \ Q; membuktikan Z lengkap cukup dengan melihat Z tertutup di R. Latihan: tentukan strategi tercepat untuk membuktikan Z × Z dan {1/n : n ∈ N} ∪ {0} lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti rinci tiap metode yang diuraikan secara bertahap pada Bab 2–12.</p>
  <h4>Keterkaitan</h4><p>Menjadi kompas metodologis bagi seluruh bab inti dan bab latihan (Bab 14–16).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan ruang tak lengkap dengan gagal mencari limit tanpa menunjukkan secara eksplisit sifat Cauchy dan ketiadaan limit di X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Barisan Cauchy dan Sifat-Sifat Dasarnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun teori operasional barisan Cauchy dalam ruang metrik abstrak tanpa mengasumsikan kelengkapan ruang, mulai dari definisi kuantor hingga keterbatasan dan sifat subbarisan.</p>
  <details>
  <summary><h3>A. Definisi epsilon-N barisan Cauchy dan interpretasi jarak berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah definisi epsilon-n barisan cauchy dan interpretasi jarak berpasangan dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan definisi ε-N barisan Cauchy dengan benar serta membedakannya dari syarat jarak suku berurutan d(x_{n+1}, x_n) → 0.</p>
  <h4>Poin bahasan</h4><p>Definisi barisan Cauchy: ∀ε positif, ∃N ∈ N sehingga ∀m, n ≥ N ⇒ d(x_m, x_n) kurang dari ε; ekuivalensi dengan m = n + k (k ≥ 1); peran diameter ekor barisan diam({x_k : k ≥ n}) → 0. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>diam(T_n) = sup{d(x_j, x_k) : j, k ≥ n}; (x_n) Cauchy ⇔ lim_{n→∞} diam(T_n) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan (x_n) Cauchy: (1) tetapkan ε &gt; 0; (2) peroleh taksiran eksplisit d(x_m, x_n) ≤ g(min(m, n)) dengan g(N) → 0; (3) pilih N ∈ N agar g(N) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x_n = 1/n Cauchy di (R, |·|). Untuk m, n ≥ N, |1/m - 1/n| ≤ 1/m + 1/n ≤ 2/N; pilih N = ceil(2/ε) + 1 agar &lt; ε. Latihan: buktikan x_n = n/(n+1) Cauchy dengan menaksir |x_m - x_n| ≤ 1/N.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup barisan Cauchy pada ruang seragam non-metrik (uniform spaces) maupun jaring (nets).</p>
  <h4>Keterkaitan</h4><p>Menggunakan metrik dan ketaksamaan segitiga dari Buku 01; dipakai langsung pada Bab 3–13.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kuantor '∀m, n ≥ N' dengan 'm = n + 1' saja (gagal pada deret harmonik x_n = H_n).</p>
  </details>
  <details>
  <summary><h3>B. Setiap barisan Cauchy bersifat terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah setiap barisan cauchy bersifat terbatas dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan keterbatasan setiap barisan Cauchy dalam sembarang ruang metrik tanpa mengandalkan eksistensi limit.</p>
  <h4>Poin bahasan</h4><p>Arti keterbatasan himpunan {x_n : n ∈ N} di ruang metrik; pemilihan ε = 1 dalam definisi Cauchy untuk memperoleh indeks N_1; pemilihan jari-jari M = max{d(x_1, x_{N_1}), ..., d(x_{N_1-1}, x_{N_1}), 1}. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>S terbatas ⇔ ∃x_0 ∈ X, ∃M &gt; 0 sehingga S ⊆ B(x_0, M) (ekuivalen: diam(S) &lt; ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ε = 1 ⇒ ∃N ∈ N sehingga ∀m, n ≥ N, d(x_m, x_n) &lt; 1. 2. Tetapkan pusat x_0 = x_N dan M = 1 + max_{1 ≤ k ≤ N-1} d(x_k, x_N) (dengan konvensi M = 1 jika N = 1). 3. Untuk setiap n ∈ N, tunjukkan d(x_n, x_0) &lt; M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x_n Cauchy dengan d(x_m, x_n) &lt; 1 untuk m, n ≥ 4 dan d(x_1, x_4) = 5, d(x_2, x_4) = 3, d(x_3, x_4) = 7, maka seluruh suku masuk ke dalam bola terbuka B(x_4, 8). Latihan: buktikan x_n = (-1)^n terbatas tetapi tidak Cauchy.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan barisan Cauchy berlaku di semua ruang metrik, tetapi konversnya (terbatas ⇒ Cauchy) umumnya salah.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk membuktikan kekonvergenan atau sifat terbatas pada barisan hasil operasi aljabar di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil M = max_{k &lt; N} d(x_k, x_N) tanpa menyertakan angka 1 sehingga suku dengan k ≥ N tidak terjamin masuk bola.</p>
  </details>
  <details>
  <summary><h3>C. Subbarisan Cauchy dan kriteria konvergensi melalui satu subbarisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah subbarisan cauchy dan kriteria konvergensi melalui satu subbarisan dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika suatu barisan Cauchy memiliki satu subbarisan yang konvergen ke x, maka seluruh barisan wajib konvergen ke x.</p>
  <h4>Poin bahasan</h4><p>Pewarisan sifat Cauchy ke setiap subbarisan (x_{n_k}); bukti ε/2 bahwa konvergensi satu subbarisan memaksa konvergensi seluruh barisan; implikasi pada ruang kompak. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x_n, x) ≤ d(x_n, x_{n_k}) + d(x_{n_k}, x) &lt; ε/2 + ε/2 = ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Diberikan (x_n) Cauchy dan x_{n_k} → x. 2. Untuk ε &gt; 0, pilih N_1 agar m, n ≥ N_1 ⇒ d(x_m, x_n) &lt; ε/2, dan K agar k ≥ K ⇒ d(x_{n_k}, x) &lt; ε/2. 3. Pilih satu k ≥ K dengan n_k ≥ N_1; maka untuk semua n ≥ N_1 berlaku d(x_n, x) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam R^2, jika (x_n) Cauchy dan subbarisan indeks genap x_{2k} → (3, -1), maka seluruh barisan (x_n) konvergen ke (3, -1). Latihan: buktikan bahwa setiap barisan Cauchy dengan dua subbarisan menuju L_1 dan L_2 memaksa L_1 = L_2.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi satu subbarisan tidak cukup jika barisan induknya tidak diketahui Cauchy (contoh: x_n = (-1)^n).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pembuktian bahwa ruang metrik kompak pasti lengkap (Bab 4) serta bukti teorema titik akumulasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memastikan bahwa indeks terpilih n_k juga memenuhi n_k ≥ N_1 (tidak cukup hanya k ≥ K).</p>
  </details>
  <details>
  <summary><h3>D. Barisan kontraktif dan kriteria deret selisih berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah barisan kontraktif dan kriteria deret selisih berurutan dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan syarat konvergensi deret ∑ d(x_{n+1}, x_n) &lt; ∞ untuk membuktikan suatu barisan bersifat Cauchy secara cepat.</p>
  <h4>Poin bahasan</h4><p>Kriteria kuat Cauchy via deret geometri atau deret konvergen ∑ d(x_{n+1}, x_n) berhingga; ketaksamaan teleskopik berulang untuk m ≥ n + 1; pembedaan dengan d(x_{n+1}, x_n) → 0. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x_m, x_n) ≤ ∑_{k=n}^{m-1} d(x_{k+1}, x_k) ≤ ∑_{k=n}^{∞} d(x_{k+1}, x_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Taksir d(x_{k+1}, x_k) ≤ c_k dengan ∑_{k=1}^∞ c_k &lt; ∞. 2. Terapkan ketaksamaan segitiga berulang untuk m &gt; n. 3. Karena ekor deret konvergen menuju 0, pilih N agar ∑_{k=N}^∞ c_k &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika d(x_{n+1}, x_n) ≤ (1/2)^n, maka untuk m &gt; n ≥ N, d(x_m, x_n) ≤ ∑_{k=n}^{m-1} 2^{-k} &lt; 2^{1-n} ≤ 2^{1-N}. Untuk ε = 0,01, cukup pilih N = 8 karena 2^{-7} = 1/128 ≈ 0,00781 &lt; 0,01. Latihan: buktikan jika d(x_{n+1}, x_n) ≤ 1/n^2 maka (x_n) Cauchy.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian eksistensi titik tetap Banach (Buku 20); di sini hanya alat pembuktian sifat Cauchy.</p>
  <h4>Keterkaitan</h4><p>Sangat sering dipakai pada pembuktian kelengkapan l^p, C[a,b], dan irisan Cantor (Bab 4 &amp; 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap barisan Cauchy wajib memiliki ∑ d(x_{n+1}, x_n) &lt; ∞ (salah: x_n = (-1)^n / n adalah Cauchy namun ∑ |x_{n+1} - x_n| divergen).</p>
  </details>
  <details>
  <summary><h3>E. Relasi ekuivalensi antara dua barisan Cauchy dan jarak asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah relasi ekuivalensi antara dua barisan cauchy dan jarak asimtotik dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa d(x_n, y_n) merupakan barisan Cauchy di R sehingga memiliki limit, lalu mendefinisikan relasi ekuivalensi antarbarisan Cauchy.</p>
  <h4>Poin bahasan</h4><p>Kestabilan jarak d(x_n, y_n) dari dua barisan Cauchy (x_n) dan (y_n); pembuktian ketaksamaan |d(x_m, y_m) - d(x_n, y_n)| ≤ d(x_m, x_n) + d(y_m, y_n); definisi relasi (x_n) ~ (y_n) ⇔ lim d(x_n, y_n) = 0. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>(x_n) ~ (y_n) ⇔ lim_{n→∞} d(x_n, y_n) = 0; refleksif, simetris, transitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan ketaksamaan segitiga dua arah untuk membuktikan |d(x_n, y_n) - d(x_m, y_m)| ≤ d(x_n, x_m) + d(y_n, y_m). 2. Karena R lengkap, ρ([(x_n)], [(y_n)]) = lim d(x_n, y_n) terdefinisi baik. 3. Periksa ketiga aksioma relasi ekuivalensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Q, x_n = floor(10^n √2)/10^n dan y_n = ceil(10^n √2)/10^n keduanya Cauchy dengan |x_n - y_n| ≤ 10^{-n} → 0, sehingga (x_n) ~ (y_n). Latihan: buktikan bahwa jika (x_n) ~ (x'_n) dan (y_n) ~ (y'_n), maka lim d(x_n, y_n) = lim d(x'_n, y'_n).</p>
  <h4>Batas Cakupan</h4><p>Pembentukan ruang metrik kuosien secara utuh ditangani pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan langsung untuk konstruksi penyempurnaan ruang metrik (Bab 10–12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan d(x_n, y_n) = 0 (terlalu ketat) alih-alih lim_{n→∞} d(x_n, y_n) = 0 saat mendefinisikan relasi ekuivalensi.</p>
  </details>
  <details>
  <summary><h3>F. Pemetaan kontinu seragam dan pengawetan barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2F adalah pemetaan kontinu seragam dan pengawetan barisan cauchy dalam kerangka barisan cauchy dan sifat-sifat dasarnya. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pemetaan kontinu seragam memetakan setiap barisan Cauchy ke barisan Cauchy serta memberi contoh tandingan fungsi kontinu biasa.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kontinuitas titik demi titik vs kontinuitas seragam (δ tidak bergantung pada x); bukti f(x_n) Cauchy jika f kontinu seragam; kegagalan pada f(x) = 1/x di (0, 1). Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>∀ε &gt; 0, ∃δ &gt; 0, ∀x, y ∈ X: d_X(x, y) &lt; δ ⇒ d_Y(f(x), f(y)) &lt; ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang barisan Cauchy (x_n) di X dan ε &gt; 0. 2. Dari kontinuitas seragam f, peroleh δ &gt; 0. 3. Dari sifat Cauchy (x_n), peroleh N agar m, n ≥ N ⇒ d_X(x_m, x_n) &lt; δ. 4. Simpulkan d_Y(f(x_m), f(x_n)) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = 1/x kontinu di (0, 1) dan x_n = 1/n Cauchy di (0, 1), tetapi f(x_n) = n tidak terbatas sehingga tidak Cauchy di R. Latihan: buktikan pemetaan Lipschitz dengan konstanta L &gt; 0 selalu mengawetkan barisan Cauchy.</p>
  <h4>Batas Cakupan</h4><p>Teorema perluasan pemetaan kontinu seragam ke ruang penyempurnaan dibahas penuh pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan materi kontinuitas dari Buku 03; menjadi dasar isometri dan ekstensi penyempurnaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi kontinu memetakan barisan Cauchy menjadi barisan Cauchy (salah tanpa syarat kontinu seragam atau domain kompak).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perbedaan Konvergensi dan Barisan Cauchy</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan secara tegas implikasi 'konvergen ⇒ Cauchy' yang berlaku universal dari konversnya 'Cauchy ⇒ konvergen' yang hanya berlaku di ruang metrik lengkap.</p>
  <details>
  <summary><h3>A. Bukti universal: setiap barisan konvergen bersifat Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah bukti universal: setiap barisan konvergen bersifat cauchy dalam kerangka perbedaan konvergensi dan barisan cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan bukti ε/2 bahwa setiap barisan konvergen di sembarang ruang metrik wajib merupakan barisan Cauchy.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan limit tunggal x; pemecahan toleransi ε menjadi ε/2 + ε/2 lewat ketaksamaan segitiga; keberlakuan di semua ruang metrik tanpa asumsi tambahan. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x_m, x_n) ≤ d(x_m, x) + d(x, x_n) &lt; ε/2 + ε/2 = ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan x_n → x di (X, d). 2. Diberikan ε &gt; 0, pilih N ∈ N agar ∀k ≥ N, d(x_k, x) &lt; ε/2. 3. Untuk sembarang m, n ≥ N, terapkan ketaksamaan segitiga dan simetri metrik d(x, x_n) = d(x_n, x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x_n = 3 + 1/n^2 → 3, pilih N sehingga 1/N^2 &lt; ε/2 (yakni N &gt; √(2/ε)); maka untuk m, n ≥ N, |x_m - x_n| &lt; ε. Latihan: buktikan ulang teorema ini pada ruang (C[0,1], d_∞) dengan menuliskan eksplisit indeks N untuk f_n(t) = t/n.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan kelengkapan maupun keterbatasan total dari ruang X.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi limit barisan Buku 03 dan ketaksamaan segitiga Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ε penuh pada langkah d(x_k, x) &lt; ε sehingga berakhir pada kesimpulan lemah d(x_m, x_n) &lt; 2ε.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi kegagalan konvers: mengapa Cauchy belum tentu konvergen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah anatomi kegagalan konvers: mengapa cauchy belum tentu konvergen dalam kerangka perbedaan konvergensi dan barisan cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis bahwa kegagalan konvergensi suatu barisan Cauchy selalu berarti hilangnya kandidat titik limit dari ruang X, bukan gagalnya sifat saling mendekat.</p>
  <h4>Poin bahasan</h4><p>Analisis keberadaan limit di ruang pelengkap; pembedaan kegagalan eksistensi titik (ruang tak lengkap) vs kegagalan sifat Cauchy (barisan berosilasi/divergen). Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kemungkinan perilaku barisan: (1) konvergen (⇒ Cauchy), (2) Cauchy non-konvergen, (3) non-Cauchy (pasti non-konvergen).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji sifat Cauchy lebih dulu (atau terbatas). 2. Jika tidak Cauchy, langsung simpulkan divergen di X maupun di setiap ruang pelengkap. 3. Jika Cauchy, periksa apakah titik limit alaminya termasuk dalam X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1) x_n = 1/n di R (konvergen &amp; Cauchy); (2) x_n = 1/n di (0, 1] (Cauchy, tak konvergen di (0, 1]); (3) x_n = (-1)^n di R (tak Cauchy, tak konvergen). Latihan: klasifikasikan x_n = sin(n) dan x_n = (1 + 1/n)^n di Q ke dalam tiga kategori tersebut.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi hanya berlaku pada satu metrik tetap; mengubah metrik dapat memindahkan barisan antar-kategori.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 1 dan Bab 2; menjadi panduan analisis soal klasifikasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan barisan tak konvergen 'karena jaraknya tidak menuju nol' padahal barisan itu Cauchy dan hanya kekurangan titik batas di X.</p>
  </details>
  <details>
  <summary><h3>C. Uji penyangkalan Cauchy menggunakan jarak suku jauh d(x_{2n}, x_n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah uji penyangkalan cauchy menggunakan jarak suku jauh d(x_{2n}, x_n) dalam kerangka perbedaan konvergensi dan barisan cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa barisan yang suku berurutannya menuju nol seperti deret harmonik tetap bukan barisan Cauchy melalui pemilihan pasangan indeks (n, 2n).</p>
  <h4>Poin bahasan</h4><p>Contoh klasik kegagalan d(x_{n+1}, x_n) → 0; metode blok dyadik pada deret harmonik H_n = ∑_{k=1}^n 1/k; contoh barisan x_n = √n dan x_n = ln n. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>H_{2n} - H_n = ∑_{k=n+1}^{2n} 1/k ≥ n · (1/(2n)) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk menyangkal Cauchy, cukup temukan satu ε_0 &gt; 0 sehingga ∀N ∈ N, ∃m &gt; n ≥ N dengan d(x_m, x_n) ≥ ε_0. 2. Pada deret harmonik pilih ε_0 = 1/2 dan pasangan (m, n) = (2n, n). 3. Verifikasi selisih selalu ≥ ε_0 untuk semua n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: H_8 - H_4 = 1/5 + 1/6 + 1/7 + 1/8 = 533/840 ≈ 0,6345 ≥ 1/2, sedangkan |H_{n+1} - H_n| = 1/(n+1) → 0. Latihan: buktikan x_n = ln n dan x_n = √n tidak Cauchy walau selisih suku berurutannya menuju 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji konvergensi deret analisis real lanjutan (uji rasio/akar/integral di cabang Calculus).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan kuantor Bab 2A dan mencegah jebakan klasik pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengira d(x_{n+1}, x_n) → 0 sudah cukup untuk menjamin barisan Cauchy.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria konvergensi di ruang metrik tanpa menyebut nilai limit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah kriteria konvergensi di ruang metrik tanpa menyebut nilai limit dalam kerangka perbedaan konvergensi dan barisan cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan keuntungan praktis kriteria Cauchy ketika nilai limit eksak tidak diketahui (seperti pada jumlah deret dan iterasi numerik).</p>
  <h4>Poin bahasan</h4><p>Mengapa definisi ε-N limit biasa menuntut kandidat L; pembebasan dari menebak L melalui kriteria Cauchy di ruang lengkap; aplikasi pada deret ∑ a_n dan iterasi. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Di (X, d) lengkap: (x_n) konvergen ⇔ (x_n) Cauchy (tidak memerlukan tebakan L).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ruang (X, d) telah diketahui lengkap. 2. Buktikan barisan jumlah parsial atau iterasi bersifat Cauchy dengan taksiran m, n ≥ N. 3. Simpulkan eksistensi limit L ∈ X secara non-konstruktif (baru kemudian taksir galat d(x_n, L)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan jumlah parsial deret s_n = ∑_{k=1}^n 1/k^3 di R terbukti Cauchy lewat s_m - s_n ≤ ∑_{k=n+1}^∞ 1/k^2 ≤ 1/n, sehingga konvergen ke ζ(3) ∈ R tanpa perlu mengetahui bentuk tertutupnya. Latihan: buktikan s_n = ∑_{k=1}^n (-1)^k / k! konvergen di R melalui kriteria Cauchy.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai numerik eksak konstanta ζ(3); hanya menjamin eksistensi limitnya di R.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat dasar Cauchy dengan ruang fungsi lengkap (Bab 4) dan masalah penaksiran titik batas (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kriteria Cauchy pada ruang tak lengkap (seperti Q) lalu mengklaim limitnya pasti ada di Q.</p>
  </details>
  <details>
  <summary><h3>E. Tabel perbandingan diagnostik: Cauchy vs Konvergen vs Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah tabel perbandingan diagnostik: cauchy vs konvergen vs terbatas dalam kerangka perbedaan konvergensi dan barisan cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan implikasi benar dan salah di antara ketiga sifat dasar barisan pada ruang metrik lengkap maupun tak lengkap.</p>
  <h4>Poin bahasan</h4><p>Ringkasan 6 pasangan implikasi antar-sifat (terbatas, Cauchy, konvergen); daftar contoh tandingan minimal untuk tiap implikasi yang salah; peran syarat kelengkapan. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ⇒ Cauchy ⇒ Terbatas (selalu); Cauchy ⇒ Konvergen (hanya jika lengkap); Terbatas ⇒ Cauchy (salah di R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel uji tiga kolom (Konvergen, Cauchy, Terbatas) saat mengevaluasi klaim barisan baru: selalu periksa apakah status 'lengkap' sudah diketahui sebelum membalik panah Cauchy → Konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x_n = (-1)^n di R terbatas tetapi tidak Cauchy dan tidak konvergen; barisan a_n = floor(10^n √2)/10^n di Q terbatas dan Cauchy tetapi tidak konvergen di Q. Latihan: buat contoh di (C[0,1], d_∞) yang terbatas namun tidak Cauchy dan tidak memiliki subbarisan konvergen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvergensi lemah maupun konvergensi titik demi titik di luar topologi metrik.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 2–3 sebelum masuk ke katalog ruang lengkap (Bab 4) dan tak lengkap (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu barisan di ruang tak lengkap 'terbatas ⇒ punya limit'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Katalog Ruang Metrik Lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bukti lengkap dan contoh terhitung bagi kelas-kelas ruang metrik lengkap terpenting dalam matematika, dari ruang Euclidean hingga ruang barisan l^p dan ruang fungsi kontinu C[a,b].</p>
  <details>
  <summary><h3>A. Kelengkapan R^k dan C^k dengan metrik Euclidean, taxicab, dan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah kelengkapan r^k dan c^k dengan metrik euclidean, taxicab, dan maksimum dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan R^k (dan C^k) terhadap metrik d_2, d_1, serta d_∞ menggunakan kelengkapan komponen di R.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan norma d_∞ ≤ d_2 ≤ d_1 ≤ k·d_∞ pada R^k; ekuivalensi konvergensi dan sifat Cauchy per koordinat; bukti kelengkapan untuk C^k melalui identifikasi dengan R^{2k}. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞(x, y) ≤ d_2(x, y) ≤ d_1(x, y) ≤ k · d_∞(x, y) (lebih tajam: d_2 ≤ √k·d_∞, d_1 ≤ √k·d_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil (x^{(n)}) Cauchy di (R^k, d_2). 2. Dari |x_j^{(m)} - x_j^{(n)}| ≤ d_2(x^{(m)}, x^{(n)}), tiap koordinat j = 1..k Cauchy di R. 3. Oleh kelengkapan R, ∃x_j ∈ R dengan x_j^{(n)} → x_j. 4. Susun x = (x_1, ..., x_k) dan tunjukkan d_2(x^{(n)}, x) ≤ √k·max_j |x_j^{(n)} - x_j| → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 4, vektor selisih (1, 1, 1, 1) memberi d_∞ = 1, d_2 = 2 = √4·d_∞, dan d_1 = 4 = √4·d_2, memperlihatkan ketajaman batas. Latihan: buktikan kelengkapan (C^2, d_1) dengan menuliskan batas ε/4 per komponen real dan imajiner.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kelengkapan R digunakan sebagai aksioma dasar yang dipelajari pada cabang Calculus Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuktian kelengkapan hasil kali berhingga (Bab 8) dan ruang dimensi tak hingga di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan bukti 'tiap koordinat konvergen ⇒ konvergen di ruang' pada ruang dimensi tak hingga l^2 tanpa mengecek ekor deret (salah!).</p>
  </details>
  <details>
  <summary><h3>B. Kelengkapan ruang barisan terbatas l^∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah kelengkapan ruang barisan terbatas l^∞ dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan (l^∞, d_∞) dengan metode standar tiga langkah: Cauchy per koordinat, keterbatasan kandidat limit, dan konvergensi seragam.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang l^∞ dan metrik supremum d_∞(x, y) = sup_{k ≥ 1} |x_k - y_k|; langkah kritis verifikasi y ∈ l^∞; bukti konvergensi seragam terhadap k. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>l^∞ = {x = (x_k) ⊂ R : sup_k |x_k| &lt; ∞}; d_∞(x, y) = sup_k |x_k - y_k|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk (x^{(n)}) Cauchy di l^∞, tunjukkan tiap koordinat k Cauchy di R sehingga ∃y_k ∈ R dengan x_k^{(n)} → y_k. 2. Gunakan sifat terbatas Cauchy: ∃M sehingga |x_k^{(n)}| ≤ M ∀n, k; ambil limit n → ∞ ⇒ |y_k| ≤ M ∀k sehingga y ∈ l^∞. 3. Untuk ε &gt; 0, pilih N agar m, n ≥ N ⇒ |x_k^{(m)} - x_k^{(n)}| &lt; ε/2 ∀k; ambil limit m → ∞ ⇒ |y_k - x_k^{(n)}| ≤ ε/2 &lt; ε ∀k, sehingga d_∞(x^{(n)}, y) ≤ ε/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x^{(n)}_k = 1/k jika k ≤ n dan 0 jika k &gt; n bersifat Cauchy di l^∞ (d_∞(x^{(m)}, x^{(n)}) = 1/(n+1) untuk m &gt; n) dan konvergen ke y_k = 1/k ∈ l^∞. Latihan: buktikan subruang c_0 = {x ∈ l^∞ : x_k → 0} juga lengkap terhadap d_∞.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dualitas (l^1)* ≅ l^∞ maupun sifat tak terpisahkan (non-separable) l^∞.</p>
  <h4>Keterkaitan</h4><p>Struktur tiga langkah pada subbab ini langsung paralel dengan bukti kelengkapan C[a,b] dan l^p.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan bahwa kandidat limit y = (y_k) benar-benar berada di l^∞ (terbatas) sebelum menulis d_∞(x^{(n)}, y).</p>
  </details>
  <details>
  <summary><h3>C. Kelengkapan ruang barisan l^p untuk 1 ≤ p &lt; ∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah kelengkapan ruang barisan l^p untuk 1 ≤ p &lt; ∞ dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan (l^p, d_p) dengan mengendalikan jumlah parsial hingga K sebelum mengambil limit m → ∞ dan K → ∞.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang l^p dan metrik d_p(x, y) = (∑_{k=1}^∞ |x_k - y_k|^p)^{1/p}; bukti y ∈ l^p dan d_p(x^{(n)}, y) → 0 lewat pemotongan jumlah hingga K; ketaksamaan Minkowski sebagai sifat metrik. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>l^p = {x = (x_k) : ∑_{k=1}^∞ |x_k|^p &lt; ∞}; d_p(x, y) = (∑_{k=1}^∞ |x_k - y_k|^p)^{1/p}, 1 ≤ p &lt; ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (x^{(n)}) Cauchy di l^p ⇒ tiap koordinat k Cauchy di R ⇒ ∃y_k ∈ R. 2. Diberikan ε &gt; 0, pilih N agar ∀m, n ≥ N, ∑_{k=1}^K |x_k^{(m)} - x_k^{(n)}|^p &lt; ε^p untuk setiap K ∈ N. 3. Ambil limit m → ∞ pada jumlah berhingga K: ∑_{k=1}^K |y_k - x_k^{(n)}|^p ≤ ε^p. 4. Ambil K → ∞ ⇒ y - x^{(n)} ∈ l^p, sehingga y = x^{(n)} + (y - x^{(n)}) ∈ l^p dan d_p(x^{(n)}, y) ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p = 2, x^{(n)} = (1, 1/2, ..., 1/n, 0, ...) Cauchy di l^2 karena untuk m &gt; n, d_2(x^{(m)}, x^{(n)})^2 = ∑_{k=n+1}^m 1/k^2 &lt; 1/n; limitnya y = (1/k) ∈ l^2 dengan ||y||_2 = π/√6. Latihan: uji apakah x^{(n)} = (1, 1/√2, ..., 1/√n, 0, ...) Cauchy di l^2.</p>
  <h4>Batas Cakupan</h4><p>Kasus 0 &lt; p &lt; 1 tidak memenuhi ketaksamaan segitiga (hanya kuasi-metrik kecuali pangkat 1/p dihilangkan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog ruang barisan standar setelah l^∞ (4B); dipakai sebagai sumber contoh pada Bab 5, 7, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar limit m → ∞ langsung ke dalam deret tak hingga ∑_{k=1}^∞ tanpa memotong ke jumlah hingga K terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Kelengkapan ruang fungsi kontinu C[a, b] dengan metrik supremum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah kelengkapan ruang fungsi kontinu c[a, b] dengan metrik supremum dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan (C[a, b], d_∞) menggunakan konvergensi seragam dan teorema kekontinuan limit seragam fungsi kontinu.</p>
  <h4>Poin bahasan</h4><p>Definisi d_∞(f, g) = sup_{t ∈ [a, b]} |f(t) - g(t)|; pembuktian limit titik demi titik f(t); bukti konvergensi seragam f_n → f; verifikasi f ∈ C[a, b] via argumen ε/3. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>C[a, b] = {f: [a, b] → R kontinu}; d_∞(f, g) = max_{t ∈ [a, b]} |f(t) - g(t)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (f_n) Cauchy di (C[a,b], d_∞) ⇒ ∀t ∈ [a,b], |f_m(t) - f_n(t)| ≤ d_∞(f_m, f_n) sehingga (f_n(t)) Cauchy di R ⇒ ∃f(t) ∈ R. 2. Untuk ε &gt; 0, pilih N agar ∀m, n ≥ N, ∀t: |f_m(t) - f_n(t)| &lt; ε/2; ambil m → ∞ ⇒ |f(t) - f_n(t)| ≤ ε/2 (konvergensi seragam). 3. Buktikan f kontinu di t_0 ∈ [a,b] lewat |f(t) - f(t_0)| ≤ |f(t) - f_N(t)| + |f_N(t) - f_N(t_0)| + |f_N(t_0) - f(t_0)| &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_n(t) = ∑_{k=0}^n t^k / k! di C[0, 1] adalah Cauchy terhadap d_∞ karena d_∞(f_m, f_n) ≤ ∑_{k=n+1}^m 1/k! → 0, dan konvergen seragam ke e^t ∈ C[0, 1]. Latihan: periksa kelengkapan B(S, R), ruang semua fungsi terbatas pada himpunan tak kosong S dengan metrik supremum.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ruang C[a, b] dengan metrik integral L^1 atau L^2 (yang justru tak lengkap, dibahas pada Bab 5C).</p>
  <h4>Keterkaitan</h4><p>Mengikuti pola Kreyszig (1978, Bab 1.5) dan Munkres (2000, §43); menjadi bahan Kajian Kasus Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi titik demi titik sudah cukup untuk menjamin limit fungsi kontinu tetap kontinu (salah: f_n(t) = t^n pada [0, 1]).</p>
  </details>
  <details>
  <summary><h3>E. Ruang diskrit dan ruang ultrametrik bilangan p-adik Q_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah ruang diskrit dan ruang ultrametrik bilangan p-adik q_p dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan ruang diskrit serta menjelaskan kriteria Cauchy sederhana d(x_{n+1}, x_n) → 0 pada ruang ultrametrik seperti Q_p.</p>
  <h4>Poin bahasan</h4><p>Sifat khusus ruang diskrit (setiap barisan Cauchy akhirnya konstan); aksioma ultrametrik d(x, z) ≤ max(d(x, y), d(y, z)); ekuivalensi barisan Cauchy ⇔ d(x_{n+1}, x_n) → 0 pada ruang ultrametrik. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x, z) ≤ max{d(x, y), d(y, z)}; |a|_p = p^{-v_p(a)} untuk a ∈ Q \ {0}, |0|_p = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ruang ultrametrik: jika d(x_{n+1}, x_n) &lt; ε untuk semua n ≥ N, maka dengan induksi dan ketaksamaan ultrametrik untuk sembarang m &gt; n ≥ N berlaku d(x_m, x_n) ≤ max_{n ≤ k &lt; m} d(x_{k+1}, x_k) &lt; ε, sehingga (x_n) Cauchy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Q_5, deret geometri ∑_{k=0}^∞ 5^k memiliki |5^k|_5 = 5^{-k} → 0 sehingga jumlah parsialnya Cauchy dan konvergen di Q_5 ke -1/4 (cek: 1 + 5 + 25 + ... = 1/(1-5) = -1/4). Latihan: buktikan setiap ruang diskrit bersifat lengkap dan tentukan jari-jari bola terbuka di ruang ultrametrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi aljabar cincin Z_p secara mendalam; hanya sebagai contoh penting kelengkapan non-Archimedean.</p>
  <h4>Keterkaitan</h4><p>Memperkaya contoh ruang lengkap selain ruang bernorma; terhubung ke teori bilangan p-adik dan Buku 11 (penyempurnaan Q).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kriteria 'd(x_{n+1}, x_n) → 0 ⇒ Cauchy' pada ruang metrik Euclidean biasa (hanya sah di ultrametrik!).</p>
  </details>
  <details>
  <summary><h3>F. Ruang metrik kompak selalu lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4F adalah ruang metrik kompak selalu lengkap dalam kerangka katalog ruang metrik lengkap. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap ruang metrik kompak (secara barisan) bersifat lengkap menggunakan sifat subbarisan konvergen.</p>
  <h4>Poin bahasan</h4><p>Kekompakan barisan: setiap barisan memiliki subbarisan konvergen; penggabungan dengan Lemma 2C (barisan Cauchy + satu subbarisan konvergen ⇒ seluruh barisan konvergen); keterbatasan total sebagai pasangan lengkap. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompak ⇔ Lengkap dan Terbatas Total (total boundedness).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang barisan Cauchy (x_n) di ruang kompak (X, d). 2. Oleh kekompakan, terdapat subbarisan (x_{n_k}) yang konvergen ke suatu x ∈ X. 3. Terapkan hasil Bab 2C untuk menyimpulkan seluruh barisan (x_n) konvergen ke x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [a, b] tertutup terbatas di R, bola tertutup S^{n-1} di R^n, dan himpunan Cantor C semuanya kompak sehingga langsung terbukti lengkap. Latihan: berikan contoh ruang metrik lengkap dan terbatas yang tidak terbatas total (misal basis ortonormal {e_n} di l^2).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh arah konvers (lengkap + terbatas total ⇒ kompak) dipelajari pada topik kekompakan ruang metrik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 2C dan membuka pandangan mengapa 'lengkap' lebih lemah daripada 'kompak'.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu ruang tidak kompak hanya karena tidak terbatas total tanpa memeriksa kelengkapannya (contoh: (0, 1) terbatas total namun tidak lengkap).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Katalog Ruang Metrik Tak Lengkap dan Contoh Tandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoleksi ruang-ruang metrik tak lengkap yang paling sering muncul dalam analisis dan topologi beserta barisan Cauchy eksplisit sebagai bukti penyangkalan.</p>
  <details>
  <summary><h3>A. Ruang bilangan rasional Q dan bilangan irasional R \ Q</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah ruang bilangan rasional q dan bilangan irasional r \ q dalam kerangka katalog ruang metrik tak lengkap dan contoh tandingan. Rujukan utama: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonstruksi barisan Cauchy eksplisit di Q yang tidak konvergen di Q serta barisan Cauchy di R \ Q yang konvergen ke bilangan rasional.</p>
  <h4>Poin bahasan</h4><p>Ketaklengkapkan Q (lewat √2, e, atau π); ketaklengkapkan himpunan irasional R \ Q (lewat q + √2/n); implikasi bahwa kedua himpunan padat tetapi tidak lengkap terhadap metrik biasa. Rujukan: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <h4>Definisi &amp; notasi</h4><p>a_n = floor(10^n √2)/10^n ∈ Q; b_n = √2/n ∈ R \ Q (limit 0 ∈ Q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyangkal kelengkapan X ⊂ R: bangun barisan (x_n) di X yang konvergen di R ke suatu y ∈ R \ X. Karena (x_n) konvergen di R maka ia Cauchy di R (dan juga di X), tetapi tidak mungkin konvergen di X karena keunikan limit di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R \ Q, pilih x_n = 1 + √2/n. Setiap x_n irasional, d(x_m, x_n) = √2 |1/m - 1/n| → 0, tetapi limitnya di R adalah 1 ∈ Q, bukan di R \ Q. Latihan: konstruksi barisan Cauchy di R \ Q yang menuju 5/3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik lengkap yang dapat diinduksi pada R \ Q (sebagai himpunan G_δ, R \ Q sebenarnya metrizabel lengkap).</p>
  <h4>Keterkaitan</h4><p>Mengontraskan Bab 4A; memperlihatkan bahwa kepadatan tidak menjamin kelengkapan.</p>
  <h4>Kesalahan umum</h4><p>Mengira komplemen himpunan tak lengkap (seperti R \ Q terhadap Q di dalam R) pasti lengkap.</p>
  </details>
  <details>
  <summary><h3>B. Interval terbuka (a, b) dan ruang tanpa titik batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah interval terbuka (a, b) dan ruang tanpa titik batas dalam kerangka katalog ruang metrik tak lengkap dan contoh tandingan. Rujukan utama: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan ketaklengkapkan interval terbuka (a, b) atau bola terbuka B(x_0, r) dengan mengonstruksi barisan menuju titik batasnya.</p>
  <h4>Poin bahasan</h4><p>Barisan mendekati ujung interval (a, b); bola terbuka B(x_0, r) di R^k; bidang tertusuk R^2 \ {(0, 0)} sebagai contoh ruang tak lengkap yang hanya kehilangan satu titik. Rujukan: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <h4>Definisi &amp; notasi</h4><p>x_n = a + (b - a)/(n + 1) ∈ (a, b) → a ∉ (a, b); y_n = (1/n, 0) ∈ R^2 \ {(0,0)} → (0,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi satu titik batas p ∈ ∂X \ X. 2. Susun barisan (x_n) di X dengan d(x_n, p) &lt; 1/n. 3. Simpulkan (x_n) Cauchy di X karena konvergen ke p di ruang induk, tetapi tak punya limit di X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada X = (2, 5), x_n = 2 + 3/(n + 1) berada di (2, 5) untuk semua n ≥ 1 (x_1 = 3,5, x_2 = 3, x_3 = 2,75, ...) dan menuju 2 ∉ (2, 5). Latihan: buktikan interval setengah terbuka [0, 1) tidak lengkap di R.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk metrik standar; dengan metrik d(x, y) = |tan(π(x-1/2)) - tan(π(y-1/2))|, (0, 1) menjadi lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh tandingan langsung bagi Bab 1C dan Bab 7 (subruang tak tertutup).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua ruang metrik yang tidak lengkap pasti kehilangan tak hingga banyaknya titik (salah: R \ {0} hanya kehilangan satu titik).</p>
  </details>
  <details>
  <summary><h3>C. Ruang fungsi kontinu C[a, b] dengan metrik integral L^1 dan L^2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah ruang fungsi kontinu c[a, b] dengan metrik integral l^1 dan l^2 dalam kerangka katalog ruang metrik tak lengkap dan contoh tandingan. Rujukan utama: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara eksplisit bahwa C[0, 1] tidak lengkap terhadap metrik integral d_1(f, g) = ∫_0^1 |f - g| dan d_2(f, g) = (∫_0^1 |f - g|^2)^{1/2}.</p>
  <h4>Poin bahasan</h4><p>Barisan fungsi ramp kontinu f_n yang mendekati fungsi tangga tak kontinu; perhitungan eksak d_1(f_m, f_n) dan d_2(f_m, f_n); bukti bahwa tidak ada g ∈ C[0, 1] dengan d_1(f_n, g) → 0. Rujukan: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1(f, g) = ∫_0^1 |f(t) - g(t)| dt; d_2(f, g) = (∫_0^1 |f(t) - g(t)|^2 dt)^{1/2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan f_n ∈ C[0, 1] (n ≥ 3): 0 pada [0, 1/2], n(t - 1/2) pada [1/2, 1/2 + 1/n], dan 1 pada [1/2 + 1/n, 1]. Untuk m &gt; n, |f_m - f_n| didukung hanya pada segitiga alas 1/n dan tinggi ≤ 1, sehingga d_1(f_m, f_n) = 1/2(1/n - 1/m) → 0 dan d_2(f_m, f_n) ≤ 1/√n → 0. Buktikan tidak ada g ∈ C[0, 1] yang menjadi limitnya karena g wajib bernilai 0 pada [0, 1/2) dan 1 pada (1/2, 1], bertentangan dengan kontinuitas di t = 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 4 dan m = 8, luas segitiga selisih f_8 - f_4 adalah (1/2)(1/4 - 1/8) = 1/16 = 0,0625. Latihan: adaptasi barisan f_n pada [-1, 1] yang menuju fungsi tanda sgn(t) untuk menyangkal kelengkapan (C[-1, 1], d_2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membangun integral Lebesgue maupun ruang L^1[0, 1] secara penuh; penyempurnaannya hanya dipetakan pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan Bab 4D (metrik d_∞ lengkap vs d_1, d_2 tak lengkap); sangat penting dalam analisis fungsional.</p>
  <h4>Kesalahan umum</h4><p>Mengira d_1(f_n, g) = 0 untuk fungsi kontinu hanya berarti g = 0 hampir di mana-mana tanpa memakai kekontinuan g.</p>
  </details>
  <details>
  <summary><h3>D. Ruang polinomial P[a, b] terhadap metrik supremum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah ruang polinomial p[a, b] terhadap metrik supremum dalam kerangka katalog ruang metrik tak lengkap dan contoh tandingan. Rujukan utama: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa ruang semua polinomial P[a, b] dengan metrik supremum d_∞ tidak lengkap menggunakan deret Taylor dari fungsi non-polinomial.</p>
  <h4>Poin bahasan</h4><p>Subruang padat P[a, b] di dalam (C[a, b], d_∞) (menyebut teorema aproksimasi Weierstrass tanpa bukti panjang); contoh eksplisit jumlah parsial e^t; ketiadaan limit polinomial karena batas derajat. Rujukan: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <h4>Definisi &amp; notasi</h4><p>p_n(t) = ∑_{k=0}^n t^k / k! ∈ P[0, 1]; limit seragam e^t ∈ C[0, 1] \ P[0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil p_n(t) = ∑_{k=0}^n t^k/k!. 2. Tunjukkan untuk m &gt; n ≥ 1, d_∞(p_m, p_n) = ∑_{k=n+1}^m 1/k! ≤ (1/(n+1)!) · 2 → 0, sehingga Cauchy di (P[0, 1], d_∞). 3. Limitnya di C[0, 1] adalah f(t) = e^t; karena turunan ke-k dari e^t tak pernah nol sedangkan setiap polinomial berderajat d memiliki turunan ke-(d+1) bernilai nol, e^t ∉ P[0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 4, d_∞(p_m, p_4) ≤ e - p_4(1) ≈ 2,71828 - 2,70833 = 0,00995 &lt; 0,01. Latihan: gunakan p_n(t) = ∑_{k=0}^n (-1)^k t^{2k}/(2k)! untuk membuktikan P[0, 1] tak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan ketaklengkapkan P[a, b] (subruang P_d[a, b] berderajat ≤ d justru tertutup dan lengkap!).</p>
  <h4>Keterkaitan</h4><p>Menggunakan kelengkapan C[a, b] (Bab 4D) dan menyambungkan ke penyempurnaan P[a, b] → C[a, b] pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan polinomial berderajat paling banyak d (P_d[a, b]) juga tak lengkap.</p>
  </details>
  <details>
  <summary><h3>E. Ruang barisan berpenopang hingga c_{00} di dalam l^p dan l^∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah ruang barisan berpenopang hingga c_{00} di dalam l^p dan l^∞ dalam kerangka katalog ruang metrik tak lengkap dan contoh tandingan. Rujukan utama: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan ketaklengkapkan c_{00} (barisan yang hanya punya hingga banyaknya suku tak nol) terhadap setiap metrik d_p (1 ≤ p ≤ ∞).</p>
  <h4>Poin bahasan</h4><p>Definisi c_{00}; konstruksi barisan terpotong x^{(n)} = (1, 1/2, ..., 1/n, 0, 0, ...); pemeriksaan sifat Cauchy dan bukti limit y = (1/k) ∉ c_{00}. Rujukan: Sutherland (2009), ISBN 978-0-19-956308-1.</p>
  <h4>Definisi &amp; notasi</h4><p>c_{00} = {x = (x_k) : ∃K, ∀k &gt; K, x_k = 0}; x^{(n)}_k = 1/k (k ≤ n), 0 (k &gt; n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p = ∞: d_∞(x^{(m)}, x^{(n)}) = 1/(n+1) → 0. Untuk 1 &lt; p &lt; ∞: d_p(x^{(m)}, x^{(n)})^p = ∑_{k=n+1}^m 1/k^p → 0 karena deret-p konvergen. Untuk p = 1: ganti suku dengan 1/k^2 sehingga d_1(x^{(m)}, x^{(n)}) = ∑_{k=n+1}^m 1/k^2 ≤ 1/n → 0. Dalam semua kasus, limit di l^p memiliki tak hingga banyaknya suku tak nol sehingga tidak berada di c_{00}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di (c_{00}, d_1) dengan x^{(n)}_k = 2^{-k} (k ≤ n), d_1(x^{(m)}, x^{(n)}) &lt; 2^{-n} → 0, tetapi limitnya (2^{-k}) ∉ c_{00}. Latihan: buktikan c_{00} padat di (l^p, d_p) untuk 1 ≤ p &lt; ∞ tetapi tidak padat di (l^∞, d_∞).</p>
  <h4>Batas Cakupan</h4><p>Penyempurnaan c_{00} terhadap d_∞ adalah c_0 (bukan seluruh l^∞), dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi pewarisan subruang tertutup (Bab 7) dan contoh penyempurnaan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan x^{(n)}_k = 1/k pada (c_{00}, d_1) (gagal karena ∑ 1/k divergen sehingga tidak Cauchy di l^1!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Teorema Perpotongan Himpunan Tertutup Mengecil (Cantor)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan karakterisasi geometris kelengkapan melalui irisan barisan himpunan tertutup tak kosong yang mengecil dengan diameter menuju nol.</p>
  <details>
  <summary><h3>A. Pernyataan dan bukti Teorema Perpotongan Cantor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah pernyataan dan bukti teorema perpotongan cantor dalam kerangka teorema perpotongan himpunan tertutup mengecil (cantor). Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada ruang metrik lengkap (X, d), irisan ⋂_{n=1}^∞ F_n dari barisan himpunan tertutup tak kosong mengecil dengan diam(F_n) → 0 tepat berisi satu titik.</p>
  <h4>Poin bahasan</h4><p>Tiga hipotesis mutlak: F_n tertutup, F_n tak kosong, F_1 ⊇ F_2 ⊇ ..., dan diam(F_n) → 0; konstruksi barisan Cauchy lewat pemilihan x_n ∈ F_n; bukti eksistensi dan ketunggalan titik irisan. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 ⊇ F_2 ⊇ ... ≠ ∅, F_n tertutup, lim_{n→∞} diam(F_n) = 0 ⇒ ∃! x ∈ X: ⋂_{n=1}^∞ F_n = {x}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu titik x_n ∈ F_n untuk setiap n ≥ 1 (karena F_n ≠ ∅). 2. Untuk m ≥ n, x_m ∈ F_m ⊆ F_n sehingga d(x_m, x_n) ≤ diam(F_n) → 0; jadi (x_n) Cauchy. 3. Oleh kelengkapan X, ∃x ∈ X dengan x_n → x. 4. Untuk tiap tetap k, x_n ∈ F_k ∀n ≥ k dan F_k tertutup ⇒ x ∈ F_k; jadi x ∈ ⋂ F_n. 5. Jika x, y ∈ ⋂ F_n, d(x, y) ≤ diam(F_n) → 0 ⇒ x = y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di R, F_n = [0, 1/n] tertutup, tak kosong, mengecil, diam(F_n) = 1/n → 0, sehingga ⋂ F_n = {0}. Latihan: terapkan Cantor untuk menentukan ⋂_{n=1}^∞ [1 - 1/n, 1 + 1/2^n].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teorema irisan kompak berhingga (Finite Intersection Property) tanpa syarat diam → 0.</p>
  <h4>Keterkaitan</h4><p>Menjadi padanan geometris definisi kelengkapan (Bab 1B); dipakai untuk membuktikan Teorema Kategori Baire (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melewati bukti ketunggalan atau lupa memakai sifat tertutup F_k saat menyimpulkan x ∈ F_k.</p>
  </details>
  <details>
  <summary><h3>B. Konvers: karakterisasi kelengkapan melalui sifat perpotongan Cantor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah konvers: karakterisasi kelengkapan melalui sifat perpotongan cantor dalam kerangka teorema perpotongan himpunan tertutup mengecil (cantor). Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika setiap barisan himpunan tertutup tak kosong mengecil dengan diam(F_n) → 0 di (X, d) memiliki irisan tak kosong, maka (X, d) lengkap.</p>
  <h4>Poin bahasan</h4><p>Konstruksi himpunan tertutup mengecil F_n = cl({x_k : k ≥ n}) dari sembarang barisan Cauchy (x_n); fakta diam(cl(A)) = diam(A); penarikan kesimpulan x_n → x dari x ∈ ⋂ F_n. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_n = cl(T_n), T_n = {x_k : k ≥ n}; diam(cl(A)) = diam(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil (x_n) Cauchy di (X, d). 2. Bentuk T_n = {x_k : k ≥ n} dan F_n = cl(T_n). 3. Verifikasi F_n tertutup, tak kosong (x_n ∈ F_n), F_{n+1} ⊆ F_n, dan diam(F_n) = diam(T_n) → 0. 4. Menurut hipotesis, ∃x ∈ ⋂ F_n. 5. Karena x_n, x ∈ F_n, d(x_n, x) ≤ diam(F_n) → 0 ⇒ x_n → x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x_n = 1/n di R, T_n = {1/n, 1/(n+1), ...}, F_n = T_n ∪ {0}, diam(F_n) = 1/n → 0, dan ⋂ F_n = {0}. Latihan: buktikan secara singkat identitas diam(cl(A)) = diam(A) menggunakan ketaksamaan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Arah konvers hanya memerlukan irisan tak kosong (ketunggalan otomatis mengikuti diam(F_n) → 0).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekuivalensi penuh dengan Bab 6A mengikuti Sutherland (2009) dan Kreyszig (1978).</p>
  <h4>Kesalahan umum</h4><p>Mendefinisikan F_n = T_n tanpa mengambil penutupnya (cl) sehingga F_n tidak terjamin tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Uji kegagalan tiga hipotesis: tertutup, diameter menuju nol, dan kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah uji kegagalan tiga hipotesis: tertutup, diameter menuju nol, dan kelengkapan dalam kerangka teorema perpotongan himpunan tertutup mengecil (cantor). Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyajikan contoh tandingan eksplisit untuk setiap hipotesis yang dihapus dari Teorema Perpotongan Cantor.</p>
  <h4>Poin bahasan</h4><p>Penghapusan syarat tertutup: (0, 1/n) di R; penghapusan syarat diam → 0: [n, ∞) di R; penghapusan syarat kelengkapan: [√2 - 1/n, √2 + 1/n] ∩ Q di Q; penghapusan syarat tak kosong (trivial). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh 1: ⋂ (0, 1/n) = ∅. Contoh 2: ⋂ [n, ∞) = ∅. Contoh 3: ⋂ (Q ∩ [√2-1/n, √2+1/n]) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji ketajaman teorema: isolasi tepat satu hipotesis yang digugurkan, jaga dua hipotesis lainnya tetap terpenuhi, dan tunjukkan irisan akhirnya kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (l^2, d_2), himpunan tertutup tak kosong F_n = {x ∈ l^2 : ||x||_2 ≤ 1, x_1 = ... = x_{n-1} = 0} memiliki irisan {0} (tak kosong), namun bola tertutup berjari-jari 1 pada F_n = {e_k : k ≥ n} tertutup, mengecil, tak kosong, diam(F_n) = √2 ≠ 0, dan ⋂ F_n = ∅! Latihan: cari contoh di C[0, 1] dengan d_∞ yang tertutup, mengecil, diam = 1, tetapi irisannya kosong.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus ruang kompak tempat syarat diam → 0 dapat diganti dengan kekompakan tiap F_n.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketajaman logika bukti pada Bab 6A–6B dan mencegah kesalahan umum Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan tertutup, tak kosong, dan terbatas di R^k atau l^2 selalu memiliki irisan tak kosong tanpa syarat diam → 0 (salah di l^2!).</p>
  </details>
  <details>
  <summary><h3>D. Peran lemma diam(cl(A)) = diam(A) dan estimasi bola tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah peran lemma diam(cl(a)) = diam(a) dan estimasi bola tertutup dalam kerangka teorema perpotongan himpunan tertutup mengecil (cantor). Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan sifat ketakberubahan diameter saat penutupan serta memeriksa hubungan diam(B̄(x, r)) ≤ 2r pada ruang metrik umum.</p>
  <h4>Poin bahasan</h4><p>Bukti diam(cl(A)) = diam(A); peringatan bahwa diam(B̄(x, r)) tidak selalu sama dengan 2r (contoh ruang diskrit); kapan bola tertutup dalam B(x, r) memiliki penutup di dalam bola lebih besar. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>cl(B(x, r)) ⊆ B̄(x, r) = {y ∈ X : d(x, y) ≤ r}; diam(B̄(x, r)) ≤ 2r.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk diam(cl(A)) ≤ diam(A): ambil u, v ∈ cl(A) dan ε &gt; 0; pilih a, b ∈ A dengan d(u, a) &lt; ε/2 dan d(v, b) &lt; ε/2; maka d(u, v) ≤ d(a, b) + ε ≤ diam(A) + ε. 2. Karena ε sembarang, d(u, v) ≤ diam(A); supremum atas u, v memberi diam(cl(A)) ≤ diam(A). 3. Sebaliknya A ⊆ cl(A) ⇒ diam(A) ≤ diam(cl(A)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang diskrit dengan minimal 2 titik, B̄(x, 1/2) = {x} memiliki diameter 0 &lt; 2(1/2) = 1. Latihan: buktikan cl(B(x, r)) tidak selalu sama dengan B̄(x, r) pada ruang diskrit dengan r = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada alat metrik untuk Cantor dan Baire; topik interior/penutup umum berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara langsung dalam Bab 6B dan konstruksi bola bersarang Teorema Baire (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan diam(B(x, r)) = 2r atau cl(B(x, r)) = B̄(x, r) di sembarang ruang metrik tanpa menguji ruang diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi langsung Cantor pada eksistensi titik unik dan bagi-dua metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah aplikasi langsung cantor pada eksistensi titik unik dan bagi-dua metrik dalam kerangka teorema perpotongan himpunan tertutup mengecil (cantor). Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan Teorema Perpotongan Cantor untuk membuktikan eksistensi dan ketunggalan solusi dari konstruksi iteratif bersarang.</p>
  <h4>Poin bahasan</h4><p>Penerapan prinsip bagi-dua (bisection) pada [a, b]; penyusunan selang tertutup bersarang I_n dengan panjang (b - a)/2^n; taksiran galat eksak terhadap solusi unik. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>I_{n+1} ⊆ I_n, panjang(I_n) = (b - a)/2^n, |x_n - x*| ≤ (b - a)/2^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan F_0 yang memuat solusi dan diam(F_0) &lt; ∞. 2. Bagi dua secara induktif menjadi F_{n+1} ⊆ F_n yang tetap tertutup tak kosong dan diam(F_{n+1}) ≤ r·diam(F_n) dengan 0 &lt; r &lt; 1. 3. Terapkan Cantor untuk memperoleh titik unik x* ∈ ⋂ F_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencari akar f(x) = x^3 - x - 1 = 0 di [1, 2] dengan bagi-dua: f(1) = -1 &lt; 0, f(2) = 5 &gt; 0, f(1,5) = 0,875 &gt; 0 → I_1 = [1, 1,5]; f(1,25) = -0,296875 &lt; 0 → I_2 = [1,25, 1,5]; f(1,375) = 0,2246 &gt; 0 → I_3 = [1,25, 1,375], diam = 0,125. Latihan: tentukan jumlah iterasi minimum agar diam(I_n) &lt; 10^{-4} pada [1, 2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema titik tetap Banach maupun laju konvergensi Newton–Raphson (Buku 20 / Analisis Numerik).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori abstrak Bab 6A dengan soal cerita penaksiran titik batas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi kekontinuan fungsi f sebelum menyimpulkan akar x* berada di irisan interval bagi-dua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pewarisan Kelengkapan ke Subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan pasti kapan sebuah subruang metrik Y ⊆ X mewarisi kelengkapan dari X, serta kapan sebuah subruang lengkap otomatis tertutup di ruang induknya.</p>
  <details>
  <summary><h3>A. Teorema: subruang tertutup dari ruang lengkap adalah lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah teorema: subruang tertutup dari ruang lengkap adalah lengkap dalam kerangka pewarisan kelengkapan ke subruang. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika (X, d) lengkap dan Y ⊆ X tertutup di X, maka (Y, d|_Y) juga lengkap.</p>
  <h4>Poin bahasan</h4><p>Barisan Cauchy di (Y, d|_Y) tetap Cauchy di (X, d); eksistensi limit x ∈ X oleh kelengkapan X; keanggotaan x ∈ Y oleh ketertutupan Y. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>(X lengkap dan Y tertutup di X) ⇒ Y lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang barisan Cauchy (y_n) di (Y, d|_Y). 2. Karena metrik di Y adalah pembatasan metrik X, (y_n) juga Cauchy di (X, d). 3. Karena X lengkap, ∃x ∈ X dengan y_n → x. 4. Karena Y tertutup dan y_n ∈ Y, maka x ∈ Y; jadi (y_n) konvergen di Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola tertutup B̄(0, 1) di R^k, himpunan M = {f ∈ C[0, 1] : f(0) = 0} di (C[0, 1], d_∞), dan c_0 di (l^∞, d_∞) semuanya subruang tertutup dari ruang lengkap sehingga langsung lengkap. Latihan: buktikan bahwa himpunan {x ∈ ℓ² : ∑_{k=1}^∞ x_k / k = 0} merupakan subruang lengkap dari (ℓ², d₂) dengan memanfaatkan kekontinuan fungsional hasil kali dalam terhadap vektor (1/k) ∈ ℓ².</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika metrik pada Y diganti dengan metrik lain yang tidak ekuivalen seragam.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat himpunan tertutup dari Buku 02 dan katalog ruang lengkap Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan terlebih dahulu bahwa Y tertutup di X sebelum memanggil teorema pewarisan.</p>
  </details>
  <details>
  <summary><h3>B. Konvers: setiap subruang lengkap dari ruang metrik mana pun bersifat tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah konvers: setiap subruang lengkap dari ruang metrik mana pun bersifat tertutup dalam kerangka pewarisan kelengkapan ke subruang. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa kelengkapan subruang Y selalu memaksa Y tertutup di dalam ruang induk X, tanpa mensyaratkan X lengkap.</p>
  <h4>Poin bahasan</h4><p>Pembuktian lewat karakterisasi barisan himpunan tertutup; fakta barisan (y_n) di Y konvergen ke x ∈ X otomatis Cauchy di Y; ketunggalan limit di ruang metrik. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>(Y lengkap dan Y ⊆ X) ⇒ Y tertutup di X (untuk sembarang ruang metrik X!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang x ∈ cl_X(Y). 2. Terdapat barisan (y_n) di Y sehingga d(y_n, x) → 0 di X. 3. Maka (y_n) Cauchy di X, dan karenanya Cauchy di (Y, d|_Y). 4. Karena Y lengkap, ∃y ∈ Y sehingga y_n → y di Y (dan juga di X). 5. Oleh ketunggalan limit di X, x = y ∈ Y; jadi cl_X(Y) = Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan Z lengkap di dalam ruang tak lengkap Q, maka Z pasti tertutup di Q. Sebaliknya (0, 1) tidak tertutup di Q ∩ [0, 1], sehingga tidak mungkin lengkap. Latihan: buktikan himpunan {1/n : n ∈ N} tidak tertutup di R sehingga tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk metrik pembatasan d|_Y yang sama; bukan untuk subruang dengan metrik berbeda.</p>
  <h4>Keterkaitan</h4><p>Bersama 7A menghasilkan karakterisasi tunggal 'Y lengkap ⇔ Y tertutup' di ruang lengkap X.</p>
  <h4>Kesalahan umum</h4><p>Mengira hipotesis 'X lengkap' diperlukan untuk membuktikan 'Y lengkap ⇒ Y tertutup'.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi: Y lengkap ⇔ Y tertutup di dalam ruang lengkap X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah korelasi: y lengkap ⇔ y tertutup di dalam ruang lengkap x dalam kerangka pewarisan kelengkapan ke subruang. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai ekuivalensi penuh Y lengkap ⇔ Y tertutup sebagai uji cepat pada subruang dari R^k, l^p, l^∞, dan C[a, b].</p>
  <h4>Poin bahasan</h4><p>Penerapan fungsional kontinu Φ: X → R sehingga Y = Φ^{-1}(F) dengan F tertutup di R; daftar cepat subruang tertutup vs tak tertutup di ruang fungsi. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ kontinu dan F tertutup di R ⇒ Φ^{-1}(F) tertutup di X ⇒ lengkap (bila X lengkap).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi ruang lengkap X yang memuat Y. 2. Ekspresikan Y sebagai prapeta himpunan tertutup oleh pemetaan kontinu Φ (misal evaluasi f ↦ f(t_0) atau integral f ↦ ∫_a^b f). 3. Simpulkan Y tertutup di X ⇒ Y lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: H = {f ∈ C[0, 1] : ∫_0^1 f(t) dt = 5} adalah prapeta {5} oleh fungsional kontinu I(f) = ∫_0^1 f(t) dt di (C[0, 1], d_∞), sehingga tertutup dan lengkap. Latihan: uji kelengkapan S = {f ∈ C[0, 1] : f(t) &gt; 0 ∀t ∈ [0, 1]} dan T = {f ∈ C[0, 1] : f(t) ≥ 0 ∀t ∈ [0, 1]}.</p>
  <h4>Batas Cakupan</h4><p>Fungsional I(f) = ∫ f kontinu terhadap d_∞, tetapi evaluasi f ↦ f(0) tidak kontinu terhadap d_1 (sehingga S atau M tidak otomatis tertutup di d_1).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 02 (prapeta tertutup), Buku 03 (kontinuitas), dan Bab 4 (ruang induk lengkap).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan {f ∈ C[0,1] : f(t) &gt; 0} lengkap karena tampak 'teratur' (padahal tidak tertutup: f_n(t) = 1/n → 0).</p>
  </details>
  <details>
  <summary><h3>D. Operasi aljabar himpunan: irisan sembarang dan gabungan berhingga subruang lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah operasi aljabar himpunan: irisan sembarang dan gabungan berhingga subruang lengkap dalam kerangka pewarisan kelengkapan ke subruang. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa irisan sembarang dan gabungan berhingga dari subruang lengkap di dalam ruang metrik X selalu tetap lengkap, serta menyangkal gabungan terhitung.</p>
  <h4>Poin bahasan</h4><p>Irisan sembarang himpunan tertutup selalu tertutup; gabungan berhingga himpunan tertutup selalu tertutup; contoh tandingan gabungan terhitung tak lengkap. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Y_α lengkap ∀α ∈ I ⇒ ⋂_{α ∈ I} Y_α lengkap; Y_1, ..., Y_m lengkap ⇒ ⋃_{i=1}^m Y_i lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta Bab 7B bahwa tiap Y_α tertutup di X. Karena irisan sembarang dan gabungan berhingga himpunan tertutup adalah tertutup di X, cukup tunjukkan setiap barisan Cauchy di gabungan berhingga mempunyai subbarisan yang berada di salah satu Y_i (oleh prinsip rumah merpati).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap titik tunggal {q} di Q adalah lengkap (dan tertutup), namun Q = ⋃_{q ∈ Q} {q} (gabungan terhitung) tidak lengkap! Latihan: buktikan di R bahwa Y_1 = [0, 1] dan Y_2 = [2, 3] memberi gabungan lengkap, sedangkan ⋃_{n=1}^∞ [1/n, 1] = (0, 1] tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Untuk irisan sembarang, bila hasilnya himpunan kosong ∅, maka secara hampa tetap lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat topologi tertutup Buku 02 dengan kategori Baire (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan tak hingga dari himpunan lengkap tetap lengkap (salah: Q = ⋃ {q}).</p>
  </details>
  <details>
  <summary><h3>E. Subruang padat di ruang lengkap dan batas kelengkapannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah subruang padat di ruang lengkap dan batas kelengkapannya dalam kerangka pewarisan kelengkapan ke subruang. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa subruang sejati yang padat dalam suatu ruang metrik lengkap pasti tidak lengkap.</p>
  <h4>Poin bahasan</h4><p>Definisi kepadatan cl_X(Y) = X; kontradiksi antara Y padat sejati (Y ≠ X) dan Y lengkap (⇒ Y tertutup ⇒ Y = cl_X(Y) = X). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>(X lengkap, cl_X(Y) = X, dan Y ≠ X) ⇒ Y tidak lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan Y lengkap. 2. Oleh Bab 7B, Y tertutup di X sehingga cl_X(Y) = Y. 3. Karena Y padat di X, cl_X(Y) = X. 4. Gabungkan keduanya untuk memperoleh Y = X, bertentangan dengan Y sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Q padat sejati di R ⇒ Q tak lengkap; P[0, 1] padat sejati di (C[0, 1], d_∞) (Weierstrass) ⇒ P[0, 1] tak lengkap; c_{00} padat sejati di (l^2, d_2) ⇒ c_{00} tak lengkap. Latihan: gunakan argumen ini untuk membuktikan himpunan bilangan diadik {m/2^n : m ∈ Z, n ≥ 0} tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan ini hanya menguji ketaklengkapkan; bukan untuk mengonstruksi barisan Cauchy eksplisit.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti cepat satu paragraf untuk hampir seluruh contoh Bab 5 dan menyiapkan pengertian 'padat di penyempurnaan' (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira subruang padat pada ruang tak lengkap tidak mungkin lengkap (tetap tidak bisa: jika Y lengkap maka cl_X(Y)=Y=X juga memaksa Y = X!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kelengkapan Ruang Hasil Kali Berhingga dan Terhitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menurunkan kelengkapan pada hasil kali Kartesius dua ruang, berhingga ruang, maupun terhitung banyaknya ruang metrik lengkap.</p>
  <details>
  <summary><h3>A. Metrik hasil kali pada X × Y dan ekuivalensi Cauchy komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah metrik hasil kali pada x × y dan ekuivalensi cauchy komponen dalam kerangka kelengkapan ruang hasil kali berhingga dan terhitung. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada X × Y dengan metrik d_1, d_2, atau d_∞, suatu barisan pasangan ((x_n, y_n)) bersifat Cauchy jika dan hanya jika kedua komponennya Cauchy.</p>
  <h4>Poin bahasan</h4><p>Definisi metrik d_1, d_2, d_∞ pada X × Y; ketaksamaan penjepit max(d_X, d_Y) ≤ d_2 ≤ d_1 ≤ 2·max(d_X, d_Y); bukti d_∞((x_m, y_m), (x_n, y_n)) kurang dari ε ⇔ d_X kurang dari ε dan d_Y kurang dari ε. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞((x_1, y_1), (x_2, y_2)) = max{d_X(x_1, x_2), d_Y(y_1, y_2)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan max{d_X, d_Y} ≤ d_2 ≤ d_1 ≤ 2·d_∞. 2. Arah (⇒): bila pasangan Cauchy, masing-masing proyeksi memenuhi d_X(x_m, x_n) ≤ d((x_m, y_m), (x_n, y_n)) → 0. 3. Arah (⇐): pilih N = max(N_X, N_Y) untuk toleransi ε/2 (pada d_1) atau ε/√2 (pada d_2) atau ε (pada d_∞).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (R × C[0, 1], d_∞) dengan (x_n, f_n) = (1/n, t/n), d_∞((x_m, f_m), (x_n, f_n)) = max{|1/m - 1/n|, |1/m - 1/n|} = |1/m - 1/n| → 0. Latihan: buktikan kesetaraan Cauchy untuk d_p((x_1, y_1), (x_2, y_2)) = (d_X^p + d_Y^p)^{1/p} dengan 1 ≤ p &lt; ∞.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk hasil kali dua ruang; perluasan umum ke n ruang dan hasil kali terhitung berada pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat ruang hasil kali Buku 01 dan konsep proyeksi kontinu Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menentukan N untuk d_1 menggunakan ε penuh per komponen sehingga hanya memperoleh d_1 &lt; 2ε.</p>
  </details>
  <details>
  <summary><h3>B. Teorema kelengkapan hasil kali berhingga dan arah konversnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah teorema kelengkapan hasil kali berhingga dan arah konversnya dalam kerangka kelengkapan ruang hasil kali berhingga dan terhitung. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa (X_1 × ... × X_k, d_∞) lengkap jika dan hanya jika setiap faktor (X_j, d_j) lengkap.</p>
  <h4>Poin bahasan</h4><p>Bukti arah (⇐) melalui kelengkapan tiap koordinat; bukti arah (⇒) dengan menanamkan salinan isometrik X_j atau mengambil titik tetap pada koordinat lain; peran sifat tak kosong setiap X_j. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>X_1 × ... × X_k lengkap ⇔ ∀j ∈ {1, ..., k}, X_j lengkap (asumsi tiap X_j ≠ ∅).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah (⇐): ambil barisan Cauchy pada hasil kali, buktikan tiap proyeksi Cauchy lalu konvergen ke x_j ∈ X_j, lalu simpulkan konvergensi pada d_∞ memakai N = max(N_1, ..., N_k). Arah (⇒): perbaiki titik a_i ∈ X_i untuk i ≠ j; jika (u_n) Cauchy di X_j, barisan tuple dengan koordinat ke-j diisi u_n dan lainnya a_i bersifat Cauchy di hasil kali, maka konvergen sehingga u_n konvergen di X_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Z × [0, 1] × C[0, 1] lengkap karena ketiga faktornya lengkap; R × Q tidak lengkap karena Q tidak lengkap. Latihan: gunakan arah (⇒) untuk menyangkal kelengkapan R^2 × (0, 1) secara satu baris.</p>
  <h4>Batas Cakupan</h4><p>Asumsi setiap faktor X_j tak kosong wajib dinyatakan karena jika satu faktor kosong maka hasil kalinya ∅ (lengkap secara hampa).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Bab 4A (R^k) ke sembarang ruang metrik lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arah konvers tidak memerlukan titik jangkar a_i ∈ X_i (tidak bisa membentuk tuple bila salah satu X_i kosong).</p>
  </details>
  <details>
  <summary><h3>C. Metrik hasil kali terhitung dan kelengkapan ∏_{k=1}^∞ X_k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah metrik hasil kali terhitung dan kelengkapan ∏_{k=1}^∞ x_k dalam kerangka kelengkapan ruang hasil kali berhingga dan terhitung. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa hasil kali terhitung ∏_{k=1}^∞ X_k dari ruang metrik lengkap bersifat lengkap terhadap metrik bobot d(x, y) = ∑_{k=1}^∞ 2^{-k} min(1, d_k(x_k, y_k)).</p>
  <h4>Poin bahasan</h4><p>Konstruksi metrik terbatas d̄_k = min(1, d_k); pembuktian bahwa setiap koordinat k memiliki proyeksi kontinu seragam; verifikasi konvergensi deret ekor ∑_{k ≥ K + 1} 2^{-k} = 2^{-K}. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x, y) = ∑_{k=1}^∞ 2^{-k} · d̄_k(x_k, y_k), dengan d̄_k(u, v) = min{1, d_k(u, v)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil (x^{(n)}) Cauchy di (∏ X_k, d). 2. Untuk tiap tetap k, d̄_k(x_k^{(m)}, x_k^{(n)}) ≤ 2^k d(x^{(m)}, x^{(n)}) → 0 ⇒ (x_k^{(n)}) Cauchy di (X_k, d_k). 3. Karena X_k lengkap, ∃y_k ∈ X_k dengan x_k^{(n)} → y_k; bentuk y = (y_k). 4. Untuk ε &gt; 0, pilih K agar ∑_{k=K+1}^∞ 2^{-k} = 2^{-K} &lt; ε/2, lalu pilih N agar untuk semua n ≥ N dan 1 ≤ k ≤ K berlaku d̄_k(x_k^{(n)}, y_k) &lt; ε/2; simpulkan d(x^{(n)}, y) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R^ω = ∏_{k=1}^∞ R (ruang semua barisan real dengan topologi produk), setiap faktor R lengkap sehingga R^ω lengkap terhadap d(x, y) = ∑ 2^{-k} min(1, |x_k - y_k|). Untuk ε = 0,05, pilih K = 6 karena 2^{-6} = 1/64 ≈ 0,0156 &lt; 0,025. Latihan: buktikan ruang Cantor {0, 1}^N lengkap terhadap metrik bobot tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bentuk metrik d_sup = sup_k d̄_k tidak menginduksi topologi produk melainkan topologi kotak/seragam.</p>
  <h4>Keterkaitan</h4><p>Merupakan versi metrik klasik dari Munkres (2000, §43, Teorema 43.3) untuk hasil kali terhitung.</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi d_k menjadi min(1, d_k) sehingga deret ∑ 2^{-k} d_k(x_k, y_k) bisa divergen.</p>
  </details>
  <details>
  <summary><h3>D. Ruang fungsi F(S, X) dengan konvergensi seragam saat X lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah ruang fungsi f(s, x) dengan konvergensi seragam saat x lengkap dalam kerangka kelengkapan ruang hasil kali berhingga dan terhitung. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa ruang semua fungsi terbatas B(S, X) dari himpunan tak kosong S ke ruang metrik lengkap (X, d) bersifat lengkap terhadap metrik supremum.</p>
  <h4>Poin bahasan</h4><p>Tidak adanya syarat topologi pada domain S; peran kelengkapan kodomain X (bukan domain); ketaksamaan d_∞(f, g) = sup_{s ∈ S} d(f(s), g(s)). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>B(S, X) = {f: S → X : diam(f(S)) &lt; ∞}; d_∞(f, g) = sup_{s ∈ S} d(f(s), g(s)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (f_n) Cauchy di B(S, X) ⇒ ∀s ∈ S, (f_n(s)) Cauchy di X. 2. Karena X lengkap, ∃f(s) ∈ X dengan f_n(s) → f(s). 3. Ambil ε &gt; 0 dan N agar ∀m, n ≥ N, ∀s: d(f_m(s), f_n(s)) &lt; ε/2; ambil m → ∞ ⇒ d(f(s), f_n(s)) ≤ ε/2 (konvergensi seragam). 4. Buktikan f terbatas lewat diam(f(S)) ≤ diam(f_N(S)) + ε &lt; ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika S = N dan X = R, maka B(N, R) tepat sama dengan l^∞! Jika S = [0, 1] dan X = R, maka C[0, 1] adalah subruang tertutup dari B([0, 1], R). Latihan: buktikan bahwa jika S = [0, 1] dan X = Q (tak lengkap), maka B([0, 1], Q) tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang fungsi kontinu C(S, X) bila S tidak kompak (harus dibatasi fungsi kontinu terbatas C_b(S, X)).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4B (l^∞) dan Bab 4D (C[a, b]) dalam satu kerangka tunggal (Munkres, 2000, §43).</p>
  <h4>Kesalahan umum</h4><p>Mengira domain S harus kompak agar ruang fungsi terbatas B(S, X) bersifat lengkap.</p>
  </details>
  <details>
  <summary><h3>E. Ruang fungsi kontinu terbatas C_b(S, X) untuk ruang metrik umum S</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah ruang fungsi kontinu terbatas c_b(s, x) untuk ruang metrik umum s dalam kerangka kelengkapan ruang hasil kali berhingga dan terhitung. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan C_b(S, X) sebagai subruang tertutup dari B(S, X) ketika kodomain X lengkap.</p>
  <h4>Poin bahasan</h4><p>Sifat ketertutupan C_b(S, X) di dalam B(S, X); bukti bahwa limit seragam dari fungsi kontinu tetap kontinu di sembarang ruang metrik S (tanpa syarat kompak). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>C_b(S, X) = {f ∈ B(S, X) : f kontinu}; C_b(S, X) tertutup di B(S, X).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil barisan (f_n) ⊂ C_b(S, X) yang konvergen seragam ke f ∈ B(S, X). 2. Untuk s_0 ∈ S dan ε &gt; 0, pilih N agar d_∞(f_N, f) &lt; ε/3. 3. Dari kekontinuan f_N di s_0, pilih δ &gt; 0 agar d_S(s, s_0) &lt; δ ⇒ d_X(f_N(s), f_N(s_0)) &lt; ε/3. 4. Terapkan ketaksamaan segitiga tiga suku untuk menyimpulkan d_X(f(s), f(s_0)) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S = R (tak kompak) dan X = R, fungsi f(t) = sin(t) ∈ C_b(R, R), sedangkan g(t) = t ∉ C_b(R, R). Latihan: buktikan barisan f_n(t) = (1/n) sin(nt) berada di C_b(R, R) dan konvergen ke 0 di d_∞.</p>
  <h4>Batas Cakupan</h4><p>Jika domain S kompak, maka C_b(S, X) berimpit dengan C(S, X).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7A (subruang tertutup) dan Bab 8D (B(S, X) lengkap).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas seragam d_∞ dengan kekontinuan seragam fungsi f (f(t) = sin(t^2) berada di C_b(R, R) meski tidak kontinu seragam!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ekuivalensi Seragam, Isometri, dan Kelestarian Kelengkapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan transformasi mana yang mengawetkan sifat lengkap dan mana yang merusaknya, sebagai jembatan menuju konsep penyempurnaan unik hingga isometri.</p>
  <details>
  <summary><h3>A. Ekuivalensi seragam (bi-Lipschitz dan modulus) antar dua metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah ekuivalensi seragam (bi-lipschitz dan modulus) antar dua metrik dalam kerangka ekuivalensi seragam, isometri, dan kelestarian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan metrik ekuivalen topologis dari metrik ekuivalen seragam serta membuktikan bahwa ekuivalensi seragam mengawetkan kelengkapan.</p>
  <h4>Poin bahasan</h4><p>Definisi ekuivalensi bi-Lipschitz c·d_1 ≤ d_2 ≤ C·d_1; definisi ekuivalensi seragam melalui kontinuitas seragam identitas kedua arah; bukti pengawetan barisan Cauchy dan kelengkapan. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>∃c, C &gt; 0: c·d_1(x, y) ≤ d_2(x, y) ≤ C·d_1(x, y) ⇒ (X, d_1) lengkap ⇔ (X, d_2) lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari d_2 ≤ C·d_1, setiap barisan d_1-Cauchy adalah d_2-Cauchy. 2. Dari d_1 ≤ (1/c)·d_2, konvergensi pada d_2 memaksa konvergensi pada d_1. 3. Maka kelengkapan d_2 langsung mengimplikasikan kelengkapan d_1, dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R^k, metrik d_∞, d_2, dan d_1 saling bi-Lipschitz (d_∞ ≤ d_2 ≤ d_1 ≤ k·d_∞), sehingga ketiganya sama-sama lengkap. Latihan: buktikan d_b(x, y) = min(1, |x - y|) pada R tidak bi-Lipschitz dengan |x - y| tetapi tetap ekuivalen seragam dan lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan luas perbandingan topologi metrik berada pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kontras yang diperkenalkan pada Bab 1C dan melengkapi Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua metrik yang tidak bi-Lipschitz pasti tidak ekuivalen seragam (counterexample: d dan min(1, d)).</p>
  </details>
  <details>
  <summary><h3>B. Isometri dan pembenaman isometrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah isometri dan pembenaman isometrik dalam kerangka ekuivalensi seragam, isometri, dan kelestarian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan isometri surjektif maupun pembenaman isometrik serta membuktikan pengawetan sifat Cauchy, konvergensi, dan kelengkapan.</p>
  <h4>Poin bahasan</h4><p>Definisi f: (X, d_X) → (Y, d_Y) dengan d_Y(f(x_1), f(x_2)) = d_X(x_1, x_2); sifat otomatis injektif dan kontinu seragam; perbedaan isometri (surjektif) vs pembenaman isometrik (belum tentu surjektif). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d_Y(f(x_1), f(x_2)) = d_X(x_1, x_2) ∀x_1, x_2 ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Injektivitas: f(x_1) = f(x_2) ⇒ d_Y(f(x_1), f(x_2)) = 0 ⇒ d_X(x_1, x_2) = 0 ⇒ x_1 = x_2. 2. Bila f isometri surjektif, f^{-1} juga isometri. 3. Setiap barisan Cauchy (x_n) di X memetakan ke Cauchy (f(x_n)) di Y dan sebaliknya, sehingga X lengkap ⇔ Y lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan T: R^2 → (C, |·|), T(a, b) = a + bi adalah isometri surjektif dari (R^2, d_2) ke C. Pemetaan ι: Q ↪ R, ι(q) = q adalah pembenaman isometrik (tidak surjektif). Latihan: buktikan bahwa citra isometrik f(X) dari ruang lengkap X selalu tertutup di Y.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelompok isometri (isometry group) dalam konteks geometri diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa baku untuk merumuskan definisi penyempurnaan (Bab 10–12).</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap pemetaan yang mengawetkan jarak sebagai 'isometri' tanpa memeriksa syarat surjektivitas ketika membutuhkan keberadaan f^{-1}.</p>
  </details>
  <details>
  <summary><h3>C. Homeomorfisme seragam dan metrik terbatas d/(1 + d)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah homeomorfisme seragam dan metrik terbatas d/(1 + d) dalam kerangka ekuivalensi seragam, isometri, dan kelestarian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa metrik terbatas standar d*(x, y) = d(x, y)/(1 + d(x, y)) selalu ekuivalen seragam dengan d dan mempertahankan status kelengkapan.</p>
  <h4>Poin bahasan</h4><p>Sifat fungsi φ(t) = t/(1 + t) yang menaik dan subaditif; bukti d* memenuhi aksioma metrik; ekuivalensi d* kurang dari δ ⇔ d kurang dari δ/(1 - δ) untuk δ ∈ (0, 1). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d*(x, y) = d(x, y) / (1 + d(x, y)); 0 ≤ d*(x, y) &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi φ(t) = t/(1+t) menaik dan memenuhi φ(s + t) ≤ φ(s) + φ(t) untuk s, t ≥ 0. 2. Tunjukkan ∀ε ∈ (0, 1), d*(x, y) &lt; ε ⇔ d(x, y) &lt; ε/(1 - ε). 3. Simpulkan bahwa barisan Cauchy dan barisan konvergen pada d dan d* sepenuhnya identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk d(x, y) = |x - y| di R, d*(0, 1) = 1/2, d*(0, 99) = 99/100 = 0,99. Untuk ε = 0,2, d*(x, y) &lt; 0,2 ⇔ |x - y| &lt; 0,2/0,8 = 0,25. Latihan: buktikan (Q, d*) tetap tidak lengkap meski d* terbatas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim bahwa setiap metrik terbatas yang ekuivalen topologis otomatis mempertahankan kelengkapan (lihat Bab 1C: d_1 = |arctan x - arctan y|).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01 (transformasi metrik) dengan Bab 10 (kelestarian sifat lengkap).</p>
  <h4>Kesalahan umum</h4><p>Mengira membatasi suatu metrik dengan fungsi arctan atau d/(1+d) selalu memiliki dampak sama terhadap kelengkapan.</p>
  </details>
  <details>
  <summary><h3>D. Ketakbergantungan kelengkapan terhadap perubahan metrik tunggal di dalam kelas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah ketakbergantungan kelengkapan terhadap perubahan metrik tunggal di dalam kelas dalam kerangka ekuivalensi seragam, isometri, dan kelestarian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan melalui contoh tandingan bahwa ruang metrizabel lengkap dapat memiliki metrik tak lengkap yang membangkitkan topologi yang sama.</p>
  <h4>Poin bahasan</h4><p>Pembedaan sifat 'lengkap' (bergantung metrik) dan 'metrizabel lengkap / topologically complete' (sifat topologis); contoh R vs d_1(x, y) = |arctan x - arctan y| dan (0, 1) dengan d_2(x, y) = |x - y| + |1/x - 1/y| + |1/(1-x) - 1/(1-y)|. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d_2(x, y) = |x - y| + |1/x - 1/y| + |1/(1-x) - 1/(1-y)| pada (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan x_n → x pada d_2 ⇔ x_n → x pada d_std (homeomorfik). 2. Ambil barisan Cauchy (x_n) pada ((0, 1), d_2): maka (x_n), (1/x_n), dan (1/(1-x_n)) semuanya Cauchy di R. 3. Limit x ∈ [0, 1] tidak boleh 0 (karena 1/x_n terbatas) dan tidak boleh 1 (karena 1/(1-x_n) terbatas), sehingga x ∈ (0, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (0, 1), barisan x_n = 1/n memiliki d_2(1/n, 1/(n+1)) ≥ |n - (n+1)| = 1 sehingga tidak lagi Cauchy! Latihan: rancang metrik lengkap pada R \ {0} yang ekuivalen topologis dengan metrik biasa.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Teorema Alexandrov (G_δ ⇔ metrizabel lengkap) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran argumen sejak Bab 1C dan memperlihatkan fleksibilitas konsep kelengkapan.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan '(0, 1) adalah ruang yang tidak mungkin dilengkapi dengan metrik apa pun' (salah: hanya tidak lengkap pada metrik Euclidean biasa).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria uji cepat pelestarian kelengkapan untuk pemetaan dua arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah kriteria uji cepat pelestarian kelengkapan untuk pemetaan dua arah dalam kerangka ekuivalensi seragam, isometri, dan kelestarian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memutuskan apakah suatu transformasi bijektif f: X → Y mengawetkan kelengkapan berdasarkan sifat f dan f^{-1}.</p>
  <h4>Poin bahasan</h4><p>Perbandingan empat kelas bijeksi: (1) isometri, (2) bijeksi bi-Lipschitz, (3) homeomorfisme seragam, (4) homeomorfisme biasa; status pelestarian Cauchy dan kelengkapan. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel: isometri (Ya), bi-Lipschitz (Ya), homeomorfisme seragam (Ya), homeomorfisme biasa (Tidak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menyimpulkan (Y, d_Y) lengkap dari (X, d_X) lengkap lewat bijeksi f: X → Y, wajib verifikasi minimal bahwa f^{-1} kontinu seragam (agar setiap barisan Cauchy di Y terangkat kembali ke barisan Cauchy di X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f: R → (0, ∞), f(x) = e^x adalah homeomorfisme dengan R lengkap dan (0, ∞) tak lengkap; f kontinu? Ya, tetapi f^{-1}(y) = ln y tidak kontinu seragam di dekat 0. Latihan: periksa apakah f(x) = x + sin(x)/2 pada R merupakan bijeksi bi-Lipschitz dan apakah mengawetkan kelengkapan.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada pemetaan antar ruang metrik tanpa struktur ruang vektor bernorma.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat sifat universal penyempurnaan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup f yang kontinu seragam untuk memindahkan kelengkapan dari X ke Y (padahal yang diperlukan adalah f^{-1} kontinu seragam!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gagasan dan Definisi Penyempurnaan Ruang Metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan bahwa setiap ruang metrik yang berlubang selalu dapat disisipkan secara isometrik dan padat ke dalam suatu ruang metrik lengkap.</p>
  <details>
  <summary><h3>A. Definisi formal penyempurnaan (completion) ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah definisi formal penyempurnaan (completion) ruang metrik dalam kerangka gagasan dan definisi penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan definisi formal penyempurnaan (X̂, d̂, ι) suatu ruang metrik (X, d) dengan ketiga syarat wajibnya.</p>
  <h4>Poin bahasan</h4><p>Tiga syarat penyempurnaan: (1) (X̂, d̂) adalah ruang metrik lengkap; (2) ι: X → X̂ adalah pembenaman isometrik; (3) ι(X) padat di X̂ (yakni cl_{X̂}(ι(X)) = X̂). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>cl_{X̂}(ι(X)) = X̂ dan d̂(ι(x_1), ι(x_2)) = d(x_1, x_2) ∀x_1, x_2 ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah pasangan (Y, j) yang diberikan merupakan penyempurnaan dari X, uji berurutan: (1) apakah Y lengkap? (2) apakah j isometrik? (3) apakah untuk setiap y ∈ Y dan ε &gt; 0 ada x ∈ X dengan d_Y(j(x), y) &lt; ε?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (R, |·|) adalah penyempurnaan dari (Q, |·|) via inklusi Q ↪ R; ([0, 1], |·|) adalah penyempurnaan dari ((0, 1), |·|). Namun (R, |·|) bukan penyempurnaan dari ((0, 1), |·|) karena (0, 1) tidak padat di R! Latihan: gunakan daftar periksa empat syarat untuk membuktikan bahwa (ℓ^∞, d_∞) gagal menjadi penyempurnaan dari (c_{00}, d_∞), lalu bandingkan dengan (c_0, d_∞).</p>
  <h4>Batas Cakupan</h4><p>Bukti eksistensi konstruktif dan ketunggalan penyempurnaan disajikan masing-masing pada Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep isometri (Bab 9B), kepadatan (Buku 02), dan kelengkapan (Bab 1B).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat kepadatan cl_{X̂}(ι(X)) = X̂ sehingga menganggap setiap ruang lengkap pemuat X sebagai penyempurnaan X.</p>
  </details>
  <details>
  <summary><h3>B. Intuisi geometris: penutup subruang di dalam R^k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah intuisi geometris: penutup subruang di dalam r^k dalam kerangka gagasan dan definisi penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonstruksi penyempurnaan secara geometris bagi subruang-subruang standar di dalam ruang Euklides R^k dengan mengambil penutupnya cl_{R^k}(X) tanpa memerlukan teorema ketunggalan abstrak.</p>
  <h4>Poin bahasan</h4><p>Pengamatan visual titik batas yang hilang pada subruang R^k; verifikasi kelengkapan cl_{R^k}(X) sebagai subruang tertutup R^k; verifikasi kepadatan X pada cl_{R^k}(X) melalui barisan konvergen. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ⊆ R^k, pasangan (cl_{R^k}(X), d_2|_{cl_{R^k}(X)}, ι) memenuhi syarat penyempurnaan dari (X, d_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot atau identifikasi semua titik limit dari X di dalam R^k untuk membentuk cl_{R^k}(X). 2. Karena R^k lengkap dan cl_{R^k}(X) tertutup di R^k, subruang ini lengkap (Bab 7A). 3. Pembatasan metrik Euklides mengawetkan jarak dan setiap titik di cl_{R^k}(X) merupakan limit barisan di X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X = (0, 1) ∪ {3} ⊂ R, titik batas yang hilang adalah 0 dan 1 sehingga penutupnya [0, 1] ∪ {3}. Untuk cakram terbuka B((0, 0), 1) ⊂ R^2, penutupnya adalah cakram tertutup B̄((0, 0), 1). Latihan: gambarkan dan tentukan penutup geometris dari X = {(x, y) ∈ R^2 : x &gt; 0, y = sin(1/x)} di dalam R^2.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini dibatasi pada intuisi geometris di R^k dan belum mengklaim ketunggalan abstrak hingga isometri (bukti umum cl_Y(X) ≅ X̂ dibahas di Bab 12D).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7A pada R^k; menjadi jembatan visual menuju konstruksi intrinsik Bab 11 dan bukti isometri umum Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil seluruh R^k sebagai penyempurnaan dari subruang terbatas X alih-alih hanya penutupnya cl_{R^k}(X).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa diperlukan konstruksi abstrak tanpa ruang induk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah mengapa diperlukan konstruksi abstrak tanpa ruang induk dalam kerangka gagasan dan definisi penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan logis mengapa kita tidak dapat selalu mengandalkan ruang pelengkap Y yang sudah ada dan perlu membangun X̂ secara intrinsik.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan ruang induk bawaan untuk ruang metrik abstrak (X, d); masalah sirkularitas jika menggunakan ruang fungsi tanpa konstruksi Cantor/Cauchy; ide menyimpan 'titik yang hilang' sebagai kelas barisan Cauchy. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik hilang ≡ kelas ekuivalensi barisan Cauchy [(x_n)] dengan (x_n) ~ (y_n) ⇔ lim d(x_n, y_n) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila X abstrak dan tak ada Y lengkap yang diketahui memuat X, gunakan bahan internal X sendiri: himpunan semua barisan Cauchy C(X) dibagi relasi ekuivalensi ~ (Bab 2E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (C[0, 1], d_1), sebelum teori ukuran Lebesgue dibangun, tidak ada ruang fungsi klasik yang diketahui lengkap memuatnya; konstruksi abstrak dari barisan Cauchy di C[0, 1] melahirkan definisi fungsional L^1[0, 1]. Latihan: bandingkan gagasan 'titik baru = kelas barisan Cauchy' dengan cara definisi bilangan real dari Q.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstruksi irisan Dedekind (milik cabang Calculus Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E dengan Bab 11 (konstruksi formal).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang metrik abstrak secara otomatis berupa himpunan bagian dari R^k.</p>
  </details>
  <details>
  <summary><h3>D. Ruang metrik yang sudah lengkap sebagai penyempurnaannya sendiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah ruang metrik yang sudah lengkap sebagai penyempurnaannya sendiri dalam kerangka gagasan dan definisi penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika (X, d) sudah lengkap, maka (X, d, id_X) adalah penyempurnaan dari dirinya sendiri dan ι(X) = X̂.</p>
  <h4>Poin bahasan</h4><p>Verifikasi tiga aksioma penyempurnaan untuk identitas; bukti bahwa citra ι(X) tertutup dan padat di X̂ bila X lengkap ⇒ ι surjektif. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>X lengkap ⇒ ι(X) tertutup &amp; padat di X̂ ⇒ ι(X) = X̂ (isometrik surjektif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan (X̂, ι) penyempurnaan dari X dan X lengkap. 2. Karena ι isometrik, ι(X) lengkap sehingga tertutup di X̂ (Bab 7B). 3. Karena ι(X) padat di X̂, X̂ = cl_{X̂}(ι(X)) = ι(X). 4. Jadi ι adalah isometri surjektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penyempurnaan Z adalah Z sendiri; penyempurnaan C[0, 1] dengan d_∞ adalah C[0, 1] sendiri. Latihan: buktikan bahwa setiap penyempurnaan dari ruang diskrit (X, d_disc) harus isometrik surjektif dengan (X, d_disc).</p>
  <h4>Batas Cakupan</h4><p>Menyiratkan bahwa operasi penyempurnaan bersifat idempoten: penyempurnaan dari X̂ adalah X̂ itu sendiri.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Bab 7B dan menegaskan sifat penutup operasi penyempurnaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira proses penyempurnaan selalu menambahkan titik baru yang sebelumnya tidak ada di X.</p>
  </details>
  <details>
  <summary><h3>E. Intuisi pemetaan titik lama ke barisan konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah intuisi pemetaan titik lama ke barisan konstan dalam kerangka gagasan dan definisi penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana titik asli x ∈ X tertanam ke dalam ruang kelas barisan Cauchy melalui kelas barisan konstan [(x, x, x, ...)].</p>
  <h4>Poin bahasan</h4><p>Pemetaan kanonis ι(x) = [(x, x, ...)]; mengapa kelas barisan konstan mencakup seluruh barisan yang konvergen ke x; visualisasi 'titik lama' vs 'titik baru' pada X̂ \ ι(X). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>ι: X → X̂, ι(x) = [c_x] dengan c_x = (x, x, x, ...); (y_n) ∈ [c_x] ⇔ lim_{n→∞} y_n = x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa dua titik berbeda x ≠ y di X memiliki jarak konstan d(x, y) &gt; 0 sehingga barisan konstan (x, x, ...) dan (y, y, ...) tidak ekuivalen; sedangkan setiap barisan (y_n) yang konvergen ke x memenuhi d(y_n, x) → 0 sehingga berada tepat di kelas [c_x].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Q, bilangan 3 diwakili oleh [(3, 3, 3, ...)], yang juga sama kelasnya dengan [(3 + 1/n)]. Sebaliknya kelas [(floor(10^n √2)/10^n)] tidak memuat barisan konstan rasional mana pun sehingga menjadi titik baru di R \ Q. Latihan: buktikan bahwa ι(x) = [c_x] bersifat injektif tanpa menghitung d̂ terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal bahwa d̂([c_x], [c_y]) = d(x, y) dan kelengkapan X̂ dikerjakan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi Bab 10C dengan langkah teknis konstruksi formal Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu titik x ∈ X hanya diwakili oleh barisan konstan saja, padahal kelas [c_x] memuat seluruh barisan yang konvergen ke x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konstruksi Formal Penyempurnaan Ruang Metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun penyempurnaan abstrak (X̂, d̂) dari sembarang ruang metrik (X, d) melalui kelas ekuivalensi barisan Cauchy, memverifikasi sifat metrik, kepadatan citra isometrik, dan kelengkapan X̂.</p>
  <details>
  <summary><h3>A. Himpunan barisan Cauchy dan relasi ekuivalensi asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah himpunan barisan cauchy dan relasi ekuivalensi asimtotik dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan relasi ekuivalensi ~ pada himpunan semua barisan Cauchy di (X, d) serta membuktikan ketiga sifat relasi ekuivalensi secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Himpunan C(X) dari semua barisan Cauchy di (X, d); definisi (x_n) ~ (y_n) ⇔ lim_{n→∞} d(x_n, y_n) = 0; pembuktian refleksif, simetris, dan transitif melalui ketaksamaan segitiga. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>C(X) = {(x_n) ⊂ X : (x_n) Cauchy}; [(x_n)] = {(y_n) ∈ C(X) : lim_{n→∞} d(x_n, y_n) = 0}; X̂ = C(X)/~.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan transitivitas: jika (x_n) ~ (y_n) dan (y_n) ~ (z_n), maka 0 ≤ d(x_n, z_n) ≤ d(x_n, y_n) + d(y_n, z_n). Karena kedua suku kanan menuju 0, teorema apit memberikan lim_{n→∞} d(x_n, z_n) = 0, sehingga (x_n) ~ (z_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Q, barisan x_n = (1 + 1/n)^n dan y_n = Σ_{k=0}^n 1/k! keduanya Cauchy dan d(x_n, y_n) → 0, sehingga [(x_n)] = [(y_n)] dalam Q̂. Latihan: buktikan barisan x_n = 1 + 1/n dan y_n = 1 - 1/n^2 ekuivalen dalam C(Q).</p>
  <h4>Batas Cakupan</h4><p>Tidak membatasi X pada ruang bernorma atau ruang hasil kali dalam; konstruksi murni memakai aksioma metrik.</p>
  <h4>Keterkaitan</h4><p>Memformalkan gagasan heuristik penyempurnaan di Bab 10; menyiapkan pendefinisian metrik d̂ di subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua barisan dengan jarak yang terbatas pasti ekuivalen, padahal syaratnya jarak harus menuju 0.</p>
  </details>
  <details>
  <summary><h3>B. Pendefinisian dan keterdefinisian baik metrik d̂ pada X̂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah pendefinisian dan keterdefinisian baik metrik d̂ pada x̂ dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan fungsi jarak d̂([(x_n)], [(y_n)]) = lim_{n→∞} d(x_n, y_n) dan membuktikan limitnya selalu ada serta tidak bergantung pada pemilihan wakil barisan.</p>
  <h4>Poin bahasan</h4><p>Eksistensi limit bilangan real (d(x_n, y_n)) dengan menunjukkan ia Cauchy di R; bukti keterdefinisian baik (well-defined) terhadap perubahan wakil (x_n) ~ (x'_n) dan (y_n) ~ (y'_n). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d̂([(x_n)], [(y_n)]) = lim_{n→∞} d(x_n, y_n); ketaksamaan kunci |d(x_n, y_n) - d(x_m, y_m)| ≤ d(x_n, x_m) + d(y_n, y_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: dari ketaksamaan segitiga dua arah, |d(x_n, y_n) - d(x_m, y_m)| ≤ d(x_n, x_m) + d(y_n, y_m) → 0 saat n, m → ∞, sehingga (d(x_n, y_n)) Cauchy di R dan konvergen. Langkah 2: untuk wakil lain (x'_n) ~ (x_n) dan (y'_n) ~ (y_n), |d(x_n, y_n) - d(x'_n, y'_n)| ≤ d(x_n, x'_n) + d(y_n, y'_n) → 0, sehingga kedua limit sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x_n = 1/n dan y_n = 2 + 1/n^2 di Q, d(x_n, y_n) = |2 + 1/n^2 - 1/n| → 2, maka d̂([(x_n)], [(y_n)]) = 2. Latihan: buktikan bahwa dengan x'_n = 0 dan y'_n = 2 + 3/n, limit jaraknya tetap 2.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kelengkapan R sebagai fakta analisis real yang diterima dari cabang Calculus Buku 39.</p>
  <h4>Keterkaitan</h4><p>Bergantung langsung pada relasi ~ di subbab 11A; dilanjutkan verifikasi aksioma metrik pada subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis d̂ = lim d(x_n, y_n) tanpa terlebih dahulu membuktikan bahwa limit tersebut ada di R.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi aksioma ruang metrik untuk (X̂, d̂)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah verifikasi aksioma ruang metrik untuk (x̂, d̂) dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi keempat aksioma metrik (taknegatif, identitas tak terbedakan, simetri, ketaksamaan segitiga) bagi d̂ pada X̂.</p>
  <h4>Poin bahasan</h4><p>Pewarisan ketaknegatifan dan simetri melalui sifat limit barisan real; kaitan d̂([(x_n)], [(y_n)]) = 0 dengan definisi relasi ~; limit ketaksamaan segitiga. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d̂(ξ, η) ≥ 0; d̂(ξ, η) = 0 ⇔ ξ = η; d̂(ξ, η) = d̂(η, ξ); d̂(ξ, ζ) ≤ d̂(ξ, η) + d̂(η, ζ) untuk ξ, η, ζ ∈ X̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk identitas tak terbedakan: d̂([(x_n)], [(y_n)]) = 0 ⇔ lim_{n→∞} d(x_n, y_n) = 0 ⇔ (x_n) ~ (y_n) ⇔ [(x_n)] = [(y_n)]. Untuk ketaksamaan segitiga: ambil limit n → ∞ dari d(x_n, z_n) ≤ d(x_n, y_n) + d(y_n, z_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinjau ξ = [(1/n)], η = [(1/2 + 1/n)], dan ζ = [(1 - 1/n)] di Q̂; hitung d̂(ξ, ζ) = 1 ≤ 1/2 + 1/2 = d̂(ξ, η) + d̂(η, ζ). Latihan: verifikasi keempat aksioma untuk subruang X̂ yang dibangkitkan oleh barisan konstan.</p>
  <h4>Batas Cakupan</h4><p>Belum membuktikan sifat isometri pembenaman ι maupun kelengkapan X̂.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan konstruksi ruang metrik (X̂, d̂); menyiapkan pembenaman ι pada subbab 11D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunjukkan arah ⇐ pada identitas tak terbedakan atau mengabaikan ketergantungan pada relasi ~.</p>
  </details>
  <details>
  <summary><h3>D. Pembenaman isometrik kanonik ι: X → X̂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah pembenaman isometrik kanonik ι: x → x̂ dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun pemetaan kanonik ι(x) = [(x, x, x, ...)] dan membuktikan bahwa ι adalah isometri (otomatis injektif) dari X ke dalam X̂.</p>
  <h4>Poin bahasan</h4><p>Definisi barisan konstan c_x = (x, x, x, ...); verifikasi c_x ∈ C(X); bukti d̂(ι(x), ι(y)) = d(x, y); implikasi injektivitas dan pengidentifikasian X dengan subruang W = ι(X) ⊂ X̂. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>ι: X → X̂, ι(x) = [(x)_n]; W = ι(X) ⊆ X̂; ∀x, y ∈ X, d̂(ι(x), ι(y)) = d(x, y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Barisan konstan selalu Cauchy karena d(x, x) = 0 &lt; ε untuk semua n, m. Selanjutnya d̂(ι(x), ι(y)) = lim_{n→∞} d(x, y) = d(x, y). Jika ι(x) = ι(y), maka d(x, y) = d̂(ι(x), ι(y)) = 0 ⇒ x = y, sehingga ι injektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada X = (0, 1) dengan metrik biasa, ι(1/2) = [(1/2, 1/2, ...)] dan ι(1/3) = [(1/3, 1/3, ...)] memenuhi d̂(ι(1/2), ι(1/3)) = 1/6. Latihan: buktikan bahwa jika X sudah lengkap, maka ι(X) = X̂ (surjektif).</p>
  <h4>Batas Cakupan</h4><p>Pemetaan ι tidak selalu surjektif kecuali X telah lengkap; klaim ini dibuktikan pada subbab 11E–11F.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep isometri dari Bab 9; menjadi syarat pertama definisi penyempurnaan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap X secara harfiah merupakan himpunan bagian dari X̂ padahal yang benar X isometrik dengan ι(X) ⊂ X̂.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian kepadatan ι(X) di dalam X̂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah pembuktian kepadatan ι(x) di dalam x̂ dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa citra isometrik W = ι(X) padat di X̂ dengan membangun barisan elemen W yang konvergen ke sembarang titik ξ ∈ X̂.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan padat W̄ = X̂; penggunaan definisi Cauchy untuk ξ = [(x_n)] dalam memilih suku x_N ∈ X sehingga d̂(ξ, ι(x_N)) kurang dari ε. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>∀ξ = [(x_n)] ∈ X̂, ∀ε &gt; 0, ∃N ∈ N sehingga d̂(ξ, ι(x_N)) &lt; ε; akibatnya lim_{k→∞} ι(x_k) = ξ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ξ = [(x_n)] ∈ X̂ dan ε &gt; 0. Karena (x_n) Cauchy, terdapat N ∈ N sehingga n, m ≥ N ⇒ d(x_n, x_m) &lt; ε/2. Tetapkan m = N lalu ambil limit n → ∞: d̂(ξ, ι(x_N)) = lim_{n→∞} d(x_n, x_N) ≤ ε/2 &lt; ε. Jadi setiap bola terbuka B(ξ, ε) memuat titik ι(x_N) ∈ W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ξ = [(x_n)] dengan x_n = ⌊10^n √2⌋/10^n di Q̂ dan ε = 0,001, pilih N = 4 sehingga x_4 = 1,4142 memenuhi d̂(ξ, ι(1,4142)) &lt; 0,0001 &lt; 0,001. Latihan: buktikan bahwa ξ = [(x_n)] selalu sama dengan limit barisan (ι(x_k))_{k=1}^∞ di X̂.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran separabilitas X̂ secara terpisah (cukup dicatat bahwa X separabel ⇒ X̂ separabel).</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat kedua penyempurnaan; krusial untuk membuktikan kelengkapan X̂ pada subbab 11F.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas ketat d̂(ξ, ι(x_N)) &lt; ε/2 langsung dari d(x_n, x_N) &lt; ε/2 saat mengambil limit (batas ketat dapat melonggar menjadi ≤).</p>
  </details>
  <details>
  <summary><h3>F. Pembuktian kelengkapan (X̂, d̂) melalui argumen diagonal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11F adalah pembuktian kelengkapan (x̂, d̂) melalui argumen diagonal dalam kerangka konstruksi formal penyempurnaan ruang metrik. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan bukti Teorema Penyempurnaan dengan menunjukkan setiap barisan Cauchy (ξ_k) di X̂ konvergen ke suatu titik ξ ∈ X̂.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik pendekatan x_k ∈ X dengan d̂(ξ_k, ι(x_k)) kurang dari 1/k berkat kepadatan ι(X); bukti (x_k) Cauchy di X; pendefinisian ξ = [(x_k)] ∈ X̂ dan bukti lim_{k→∞} d̂(ξ_k, ξ) = 0. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>(ξ_k) Cauchy di X̂; pilih x_k ∈ X dengan d̂(ξ_k, ι(x_k)) &lt; 1/k; definisi ξ = [(x_k)] ∈ X̂; taksiran d̂(ξ_k, ξ) ≤ d̂(ξ_k, ι(x_k)) + d̂(ι(x_k), ξ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: dari ketaksamaan segitiga, d(x_k, x_m) = d̂(ι(x_k), ι(x_m)) ≤ d̂(ι(x_k), ξ_k) + d̂(ξ_k, ξ_m) + d̂(ξ_m, ι(x_m)) &lt; 1/k + d̂(ξ_k, ξ_m) + 1/m → 0, sehingga (x_k) ∈ C(X). Langkah 2: tetapkan ξ = [(x_k)] ∈ X̂. Langkah 3: karena lim_{k→∞} ι(x_k) = ξ (subbab 11E), d̂(ξ_k, ξ) ≤ d̂(ξ_k, ι(x_k)) + d̂(ι(x_k), ξ) &lt; 1/k + d̂(ι(x_k), ξ) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Q̂, jika ξ_k adalah batas barisan rasional yang mengaproksimasi √2 + 1/k, pilih x_k ∈ Q dengan |x_k - ξ_k| &lt; 1/k; maka (x_k) Cauchy di Q dan ξ = [(x_k)] mewakili √2. Latihan: tuliskan versi lengkap bukti dengan ε &gt; 0 eksplisit menggunakan pemilihan ambang ε/3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim ketunggalan X̂ pada subbab ini; ketunggalan dibahas tuntas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Puncak konstruksi Bab 11; menutup pembuktian eksistensi penyempurnaan untuk setiap ruang metrik.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan wakil ξ dengan mengambil diagonal langsung x_{k,k} tanpa memverifikasi laju konvergensi setiap baris ke-k.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ketunggalan Penyempurnaan dan Sifat Universal Ekstensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa penyempurnaan suatu ruang metrik bersifat tunggal hingga isometri surjektif dan menurunkan sifat universal ekstensi pemetaan kontinu seragam ke ruang metrik lengkap.</p>
  <details>
  <summary><h3>A. Ekstensi unik pemetaan kontinu seragam ke ruang lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah ekstensi unik pemetaan kontinu seragam ke ruang lengkap dalam kerangka ketunggalan penyempurnaan dan sifat universal ekstensi. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan teorema ekstensi kontinu seragam dari subruang padat A ⊂ X ke ruang metrik lengkap Y beserta ketunggalannya.</p>
  <h4>Poin bahasan</h4><p>Mengapa kekontinuan biasa belum cukup (contoh f(x) = sin(1/x) di (0, 1)); pemetaan kontinu seragam mengawetkan barisan Cauchy; definisi f̃(x) = lim_{n→∞} f(a_n) dan verifikasi tidak bergantung pada barisan (a_n). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>A padat di (X, d), (Y, ρ) lengkap, f: A → Y kontinu seragam ⇒ ∃! f̃: X → Y kontinu seragam dengan f̃|_A = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: untuk x ∈ X, ambil (a_n) ⊂ A dengan a_n → x; maka (a_n) Cauchy ⇒ (f(a_n)) Cauchy di Y ⇒ konvergen ke suatu y ∈ Y. Langkah 2: jika (b_n) ⊂ A juga menuju x, gabungkan menjadi barisan selang-seling untuk membuktikan lim f(a_n) = lim f(b_n). Langkah 3: tunjukkan δ dari kekontinuan seragam f berlaku untuk f̃ (dengan ε/2 menjadi ≤ ε/2 &lt; ε).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = (x^2 - 1)/(x - 1) pada A = R \ {1} kontinu seragam dan memanjang unik menjadi f̃(x) = x + 1 pada R; sebaliknya g(x) = sin(1/x) pada (0, 1) tidak kontinu seragam sehingga gagal diperluas ke 0. Latihan: perluas f(q) = 2^q dari Q ke R menggunakan kelengkapan R.</p>
  <h4>Batas Cakupan</h4><p>Untuk ruang yang tidak lengkap Y, ekstensi bisa gagal ada meski f kontinu seragam (misalnya identitas id: Q → Q tidak meluas ke R → Q).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat utama bukti ketunggalan penyempurnaan pada subbab 12B dan ekstensi operator linear terbatas di analisis fungsional.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kekontinuan seragam dan menganggap sembarang fungsi kontinu di subruang padat selalu dapat diperluas.</p>
  </details>
  <details>
  <summary><h3>B. Teorema ketunggalan penyempurnaan hingga isometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah teorema ketunggalan penyempurnaan hingga isometri dalam kerangka ketunggalan penyempurnaan dan sifat universal ekstensi. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika (X̂₁, d̂₁) dan (X̂₂, d̂₂) keduanya penyempurnaan dari (X, d), maka terdapat isometri surjektif tunggal Φ: X̂₁ → X̂₂ yang memenuhi Φ ∘ ι₁ = ι₂.</p>
  <h4>Poin bahasan</h4><p>Konstruksi f = ι₂ ∘ ι₁^{-1}: ι₁(X) → X̂₂ sebagai isometri (otomatis kontinu seragam); ekstensi unik Φ: X̂₁ → X̂₂ melalui subbab 12A; verifikasi Φ isometri dan surjektif. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ: X̂₁ → X̂₂, Φ ∘ ι₁ = ι₂, ∀ξ, η ∈ X̂₁, d̂₂(Φ(ξ), Φ(η)) = d̂₁(ξ, η).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isometri f = ι₂ ∘ ι₁^{-1} memenuhi d̂₂(f(u), f(v)) = d̂₁(u, v) sehingga Lipschitz-1 (kontinu seragam). Karena ι₁(X) padat di X̂₁ dan X̂₂ lengkap, ada ekstensi kontinu seragam tunggal Φ: X̂₁ → X̂₂. Mengambil limit menunjukkan Φ mengawetkan jarak; serupa ada Ψ: X̂₂ → X̂₁ dengan Ψ ∘ ι₂ = ι₁. Komposisi Ψ ∘ Φ adalah identitas pada subruang padat ι₁(X), sehingga Ψ ∘ Φ = id_{X̂₁} dan Φ ∘ Ψ = id_{X̂₂}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penyempurnaan Q melalui potongan Dedekind dan melalui kelas ekuivalensi barisan Cauchy keduanya lengkap dan memuat Q secara padat, sehingga keduanya isometrik secara kanonik. Latihan: tunjukkan setiap penyempurnaan ruang (0, 1) isometrik dengan [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan berlaku hingga isometri yang mengawetkan pembenaman X, bukan kesamaan himpunan secara literal.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan eksistensi (Bab 11) dan ketunggalan sehingga istilah 'penyempurnaan' sah memakai kata sandang definit.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua konstruksi berbeda menghasilkan dua ruang lengkap berbeda yang tidak setara.</p>
  </details>
  <details>
  <summary><h3>C. Sifat universal kategoris penyempurnaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah sifat universal kategoris penyempurnaan dalam kerangka ketunggalan penyempurnaan dan sifat universal ekstensi. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan sifat universal (X̂, ι) untuk setiap pemetaan kontinu seragam (atau Lipschitz) dari (X, d) ke ruang lengkap (Y, ρ).</p>
  <h4>Poin bahasan</h4><p>Diagram komutatif f̃ ∘ ι = f; pemetaan unik antara kategori ruang metrik dengan morfisma kontinu seragam dan subkategori penuh ruang metrik lengkap; pengawetan konstanta Lipschitz. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>∀(Y, ρ) lengkap, ∀f: X → Y kontinu seragam, ∃! f̃: X̂ → Y kontinu seragam sehingga f̃ ∘ ι = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan g = f ∘ ι^{-1} pada ι(X) ⊂ X̂. Karena ι isometri, g kontinu seragam (bila f Lipschitz-L, g juga Lipschitz-L). Terapkan subbab 12A untuk memperoleh ekstensi unik f̃: X̂ → Y dengan konstanta Lipschitz yang sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap fungsional linear terbatas φ: c₀₀ → R dengan norma ||φ|| memanjang unik ke fungsional linear terbatas φ̃: c₀ → R dengan norma tetap ||φ̃|| = ||φ||. Latihan: buktikan bahwa jika f: X → Y adalah isometri ke subruang ruang lengkap Y, maka f̃: X̂ → Y merupakan isometri pada penutup f(X) di Y.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan bahasa teori kategori tingkat lanjut (functor/adjoin) secara mendalam; cukup formulasi sifat universal elementer.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan ekstensi di subbab 12A ke aplikasi ruang fungsi pada Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat keunikan f̃ yang bergantung pada kepadatan ι(X) dan sifat Hausdorff ruang metrik.</p>
  </details>
  <details>
  <summary><h3>D. Isometri cl_Y(X) ≅ X̂ sebagai akibat teorema ketunggalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah isometri cl_y(x) ≅ x̂ sebagai akibat teorema ketunggalan dalam kerangka ketunggalan penyempurnaan dan sifat universal ekstensi. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara formal isometri cl_Y(X) ≅ X̂ bagi sebarang ruang metrik lengkap Y pemuat X sebagai korolari langsung Teorema Ketunggalan 12B, serta menerapkannya pada ruang barisan dan fungsi.</p>
  <h4>Poin bahasan</h4><p>Penerapan Teorema Ketunggalan 12B pada inklusi i: X ↪ cl_Y(X); bukti bahwa isometri unik memperluas peta identitas pada X; penerapan pada ruang barisan c_{00} ⊂ ℓ^∞ dan ruang polinomial P[0, 1] ⊂ C[0, 1]. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>(Y, d_Y) lengkap dan X ⊆ Y ⇒ X̄ lengkap, inklusi i: X ↪ X̄ isometri, dan X padat di X̄ ⇒ X̄ ≅ X̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena X̄ himpunan tertutup di ruang lengkap Y, menurut Bab 7 (pewarisan kelengkapan), X̄ lengkap. Pemetaan inklusi i(x) = x jelas mengawetkan jarak, dan penutup X di dalam X̄ adalah X̄ ∩ X̄ = X̄. Berdasarkan ketunggalan (subbab 12B), X̄ isometrik dengan X̂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan korolari 12B, cl_{ℓ^∞}(c_{00}) = c_0 bersifat isometrik dengan penyempurnaan abstrak ĉ_{00}, dan cl_{C[0, 1]}(P[0, 1]) = C[0, 1] isometrik dengan P̂[0, 1] berkat Teorema Weierstrass. Latihan: buktikan bahwa penyempurnaan ruang fungsi tangga pada [0, 1] terhadap metrik L^2 isometrik dengan cl_{L^2}(S[0, 1]) = L^2[0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Aproksimasi Weierstrass secara penuh di sini (diserahkan ke analisis real).</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalan pintas terkuat untuk kajian kasus Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira penutup X di ruang Y yang belum lengkap sudah merupakan penyempurnaan X.</p>
  </details>
  <details>
  <summary><h3>E. Kompatibilitas penyempurnaan dengan metrik ekuivalen seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah kompatibilitas penyempurnaan dengan metrik ekuivalen seragam dalam kerangka ketunggalan penyempurnaan dan sifat universal ekstensi. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kapan dua metrik berbeda d₁ dan d₂ pada X menghasilkan penyempurnaan yang saling ekuivalen seragam atau homeomorfik.</p>
  <h4>Poin bahasan</h4><p>Kondisi ekuivalensi seragam melestarikan barisan Cauchy dan relasi ~; contoh tandingan dua metrik ekuivalen topologis pada R yang penyempurnaannya tidak homeomorfik. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>id: (X, d₁) → (X, d₂) homeomorfisme seragam ⇒ Φ: X̂₁ → X̂₂ homeomorfisme seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedua arah identitas kontinu seragam, barisan Cauchy di (X, d₁) identik dengan barisan Cauchy di (X, d₂) dan relasi ~ sama. Terapkan sifat universal (subbab 12C) pada id dan id^{-1} untuk memperoleh homeomorfisme seragam antara X̂₁ dan X̂₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R, metrik biasa d_std lengkap sehingga penyempurnaannya R (tak kompak), sedangkan metrik d_1(x, y) = |arctan x - arctan y| memiliki penyempurnaan [-π/2, π/2] (kompak). Latihan: bandingkan penyempurnaan dari (R, d_std) dan (R, 2d_std).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke metrizabilitas lengkap (Teorema Alexandroff tentang himpunan G_δ) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran pembahasan antara Bab 1C, Bab 9, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua metrik yang menghasilkan topologi sama pada X pasti mempunyai penyempurnaan yang sama secara topologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dan Jebakan Pembuktian Kelengkapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan klasik yang sering muncul dalam pembuktian kelengkapan, barisan Cauchy, dan penyempurnaan beserta contoh tandingan spesifik untuk memperbaikinya.</p>
  <details>
  <summary><h3>A. Kekeliruan menyamakan d(x_{n+1}, x_n) → 0 dengan barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah kekeliruan menyamakan d(x_{n+1}, x_n) → 0 dengan barisan cauchy dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi kegagalan logika ketika selisih dua suku berurutan menuju 0 dipakai sebagai bukti sifat Cauchy, dan membangun contoh tandingan baku.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara syarat suku berurutan d(x_{n+1}, x_n) → 0 dan syarat ganda ∀n, m ≥ N, d(x_n, x_m) kurang dari ε; pola deret divergen bersuku nol (deret harmonik dan logaritma). Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>x_n = H_n = Σ_{k=1}^n 1/k ⇒ |x_{n+1} - x_n| = 1/(n+1) → 0, tetapi |x_{2n} - x_n| ≥ 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa klaim Cauchy: jangan berhenti di d(x_{n+1}, x_n) → 0. Periksa jumlah ekor d(x_n, x_m) ≤ Σ_{k=n}^{m-1} d(x_{k+1}, x_k). Jika deret Σ d(x_{k+1}, x_k) konvergen (misalnya deret geometri dengan rasio r &lt; 1), barulah barisan terjamin Cauchy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x_n = √n memenuhi |x_{n+1} - x_n| = 1/(√(n+1) + √n) → 0, namun |x_{4n} - x_n| = √n → ∞. Latihan: uji apakah x_n = ln(n) dan y_n = Σ_{k=1}^n 1/k^2 Cauchy di R.</p>
  <h4>Batas Cakupan</h4><p>Uji deret selisih hanyalah syarat cukup, bukan syarat perlu (ada barisan Cauchy dengan Σ|x_{n+1} - x_n| divergen).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan terhadap pembedaan di Bab 2–3 sebelum latihan diagnostik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap barisan Cauchy harus memenuhi Σ d(x_{n+1}, x_n) &lt; ∞ (contoh tandingan: x_n = (-1)^n/n).</p>
  </details>
  <details>
  <summary><h3>B. Jebakan menghilangkan syarat diam(F_n) → 0 pada Teorema Cantor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah jebakan menghilangkan syarat diam(f_n) → 0 pada teorema cantor dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menunjukkan mengapa irisan barisan himpunan tertutup tak kosong yang mengecil bisa kosong jika diameternya tidak menuju nol.</p>
  <h4>Poin bahasan</h4><p>Kegagalan Teorema Perpotongan Cantor ketika diam(F_n) = ∞ atau diam(F_n) ≥ c positif; contoh F_n = [n, ∞) di R dan himpunan tertutup berdiameter 1 di ruang diskrit tak hingga. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_n = [n, ∞) ⊂ R: F_n tertutup, F_{n+1} ⊆ F_n, F_n ≠ ∅, namun diam(F_n) = ∞ dan ⋂_{n=1}^∞ F_n = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap penerapan Teorema Cantor, verifikasi empat syarat wajib secara terpisah: (1) ruang (X, d) lengkap, (2) setiap F_n tertutup dan tak kosong, (3) F_1 ⊇ F_2 ⊇ ..., (4) lim_{n→∞} diam(F_n) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kedua (terbatas!): di ruang ℓ² ambil F_n = {e_k : k ≥ n}. Setiap F_n tertutup, tak kosong, terbatas (diam(F_n) = √2), dan bersarang, tetapi ⋂_{n=1}^∞ F_n = ∅. Latihan: periksa apakah F_n = (0, 1/n] di R memenuhi syarat Cantor.</p>
  <h4>Batas Cakupan</h4><p>Sifat Cantor untuk himpunan terbatas dan tertutup tanpa diam → 0 hanya berlaku bila himpunannya kompak.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan penerapan Bab 6 dalam pembuktian Teorema Kategori Baire di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keterbatasan semua F_n sudah cukup menggantikan syarat lim diam(F_n) = 0.</p>
  </details>
  <details>
  <summary><h3>C. Mengira subruang terbatas atau terbuka pasti mewarisi kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah mengira subruang terbatas atau terbuka pasti mewarisi kelengkapan dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan syarat 'tertutup' dari syarat 'terbatas' dan 'terbuka' dalam pewarisan kelengkapan ke subruang.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan (0, 1) sebagai subruang terbuka dan terbatas di R yang tidak lengkap; syarat mutlak A tertutup di ruang lengkap X. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>X lengkap dan A ⊆ X: A lengkap ⇔ A tertutup di X (tidak bergantung pada terbatas atau terbuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membantah kelengkapan subruang A ⊂ X, cukup temukan satu titik batas x ∈ Ā \ A dan satu barisan (a_n) ⊂ A yang konvergen ke x di X. Barisan tersebut Cauchy di A tetapi tidak memiliki limit di A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (C[0, 1], d_∞), subruang polinomial P[0, 1] bukan subruang tertutup sehingga tidak lengkap; barisan jumlah parsial deret Taylor e^x konvergen di C[0, 1] namun limitnya bukan polinomial. Latihan: buktikan bahwa himpunan bilangan irasional R \ Q tidak lengkap dengan metrik biasa.</p>
  <h4>Batas Cakupan</h4><p>Himpunan R \ Q tetap metrizabel secara lengkap melalui metrik lain (pecahan berlanjut), tetapi tidak dengan metrik biasa.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali hasil Bab 7 sebelum latihan pembuktian Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa karena R \ Q tidak lengkap pada metrik biasa maka R \ Q sama sekali tidak dapat diberi metrik lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan menganggap konvergensi titik-demi-titik menjamin kelengkapan seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah kekeliruan menganggap konvergensi titik-demi-titik menjamin kelengkapan seragam dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi lompatan logika saat limit titik-demi-titik fungsi kontinu keluar dari ruang C[a, b].</p>
  <h4>Poin bahasan</h4><p>Perbedaan konvergensi titik-demi-titik dan konvergensi seragam (d_∞); contoh f_n(x) = x^n pada [0, 1] menuju fungsi tak kontinu. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞(f, g) = sup_{x∈[a,b]} |f(x) - g(x)|; f_n(x) = x^n tidak Cauchy terhadap d_∞ karena d_∞(f_{2n}, f_n) = sup x^n(1 - x^n) = 1/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah (f_n) Cauchy di (C[a, b], d_∞), selalu taksir supremum sup_x |f_n(x) - f_m(x)|. Jika terdapat titik x_n sehingga |f_n(x_n) - f_m(x_n)| ≥ c &gt; 0, maka barisan tidak Cauchy seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f_n(x) = x^n pada [0, 1], evaluasi di x_n = 2^{-1/n} memberikan |f_n(x_n) - f_{2n}(x_n)| = 1/2 - 1/4 = 1/4 untuk semua n ≥ 1. Latihan: periksa apakah g_n(x) = x/(1 + nx) Cauchy di (C[0, 1], d_∞).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam metrik integral d_1 dibahas tersendiri di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjembatani katalog Bab 4–5 ke analisis galat di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap barisan fungsi kontinu dengan limit kontinu selalu konvergen seragam (tanpa hipotesis monoton Teorema Dini).</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan urutan kuantor dan pengambilan limit pada pertidaksamaan ketat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah kesalahan urutan kuantor dan pengambilan limit pada pertidaksamaan ketat dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi kesalahan penulisan kuantor (∃N bergantung ε, bukan n) serta menjaga perubahan tanda &lt; menjadi ≤ saat mengambil limit.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan variabel dalam definisi Cauchy; bahaya mempertahankan tanda ketat saat limit; kegagalan bila limit tidak dijamin ada terlebih dahulu. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>∀ε &gt; 0, ∃N(ε) ∈ N, ∀n, m ≥ N(ε), d(x_n, x_m) &lt; ε; implikasi a_n &lt; b ⇒ lim a_n ≤ b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit baris-demi-baris pada setiap bukti: (1) pastikan N hanya bergantung pada ε, bukan pada n atau m; (2) ubah setiap tanda &lt; menjadi ≤ begitu mengambil lim_{n→∞}; (3) pastikan eksistensi limit diketahui sebelum memakainya dalam aljabar limit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x_n = 1/n memenuhi x_n &gt; 0 untuk setiap n, namun lim_{n→∞} x_n = 0 (bukan &gt; 0). Latihan: perbaiki bukti salah yang mengklaim barisan di bola terbuka B(0, 1) selalu punya limit di B(0, 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logika formal predikat secara mendalam; fokus pada akurasi teknis pembuktian metrik.</p>
  <h4>Keterkaitan</h4><p>Menegakkan standar pembuktian matematika yang dipakai di Bab 11–12 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ambang N bergantung pada m atau membalik urutan menjadi ∃N ∀ε.</p>
  </details>
  <details>
  <summary><h3>F. Salah mengira ruang lengkap selalu kompak atau terbatas total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13F adalah salah mengira ruang lengkap selalu kompak atau terbatas total dalam kerangka kesalahan umum dan jebakan pembuktian kelengkapan. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kelengkapan dari kekompakan melalui sifat keterbatasan total dan contoh ruang berdimensi tak hingga.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi Heine–Borel–Lebesgue: kompak ⇔ lengkap dan terbatas total; kegagalan keterbatasan total pada ruang diskrit tak hingga dan bola satuan tertutup ℓ². Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>B_tertutup(0, 1) di ℓ² lengkap tetapi tidak terbatas total karena ||e_n - e_m||_2 = √2 untuk n ≠ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah ruang lengkap X juga kompak, uji keberadaan ε-net hingga untuk setiap ε &gt; 0. Jika terdapat barisan tak hingga (x_n) dengan d(x_n, x_m) ≥ ε_0 &gt; 0 untuk semua n ≠ m, maka X tidak terbatas total dan tidak kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (ℓ², d_2), barisan vektor basis baku e_1, e_2, ... berada di bola satuan tertutup dan berjarak konstan √2 satu sama lain, sehingga tidak memiliki subbarisan Cauchy. Latihan: buktikan bahwa ruang diskrit tak hingga lengkap tetapi tidak kompak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap mengenai kekompakan berurutan dan penutup terbuka diserahkan ke cabang Topologi rumpun Kekompakan.</p>
  <h4>Keterkaitan</h4><p>Meluruskan implikasi pada Bab 1D dan memperkuat pemahaman hubungan di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Teorema Bolzano–Weierstrass mentah-mentah di ruang bernorma berdimensi tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Diagnostik Barisan Cauchy dan Non-Cauchy</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk mendiagnosis sifat Cauchy secara cepat dan tepat pada berbagai ruang metrik, dari barisan numerik hingga ruang barisan dan fungsi.</p>
  <details>
  <summary><h3>A. Diagnosis barisan numerik rasional dan real</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah diagnosis barisan numerik rasional dan real dalam kerangka latihan diagnostik barisan cauchy dan non-cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan secara tepat apakah suatu barisan eksplisit atau rekursif bersifat Cauchy pada (Q, |·|) dan (R, |·|).</p>
  <h4>Poin bahasan</h4><p>Pemisahan uji Cauchy (sifat internal jarak) dari uji konvergensi (keberadaan limit di ruang yang ditentukan); barisan kontraktif, berosilasi, dan jumlah parsial deret. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kontraksi: d(x_{n+1}, x_n) ≤ r d(x_n, x_{n-1}) dengan 0 ≤ r &lt; 1 ⇒ (x_n) Cauchy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur diagnosis: (1) uji apakah suku berurutan menuju 0; jika tidak, langsung bukan Cauchy; (2) uji pola rasio kontraksi atau deret selisih; (3) jika gagal kontraksi, cari dua subindeks n_k, m_k dengan |x_{n_k} - x_{m_k}| ≥ c &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x_n = (-1)^n / (n + 1) Cauchy di Q dan R karena |x_n - x_m| ≤ 1/(n+1) + 1/(m+1). Sebaliknya y_n = sin(n) bukan Cauchy di R karena terdapat barisan indeks dengan |sin(n_k) - sin(m_k)| ≥ 1/2. Latihan: klasifikasikan (a) x_n = (1 + 1/n)^n, (b) y_n = n/(n+1) + (-1)^n/100, (c) z_n = Σ_{k=1}^n (-1)^k/k.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Titik Tetap Banach secara umum (milik Buku 20).</p>
  <h4>Keterkaitan</h4><p>Melatih insting teknis setelah memahami kesalahan umum di Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu barisan tidak Cauchy di Q hanya karena limitnya irasional.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis barisan pada metrik non-standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah diagnosis barisan pada metrik non-standar dalam kerangka latihan diagnostik barisan cauchy dan non-cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji sifat Cauchy suatu barisan terhadap metrik diskrit, metrik terbatas d/(1+d), metrik arctan, dan metrik p-adik dasar.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas status Cauchy terhadap perubahan metrik pada himpunan dasar yang sama; kapan sifat Cauchy invariant dan kapan berubah. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d_b(x, y) = d(x, y)/(1 + d(x, y)); d_atan(x, y) = |arctan x - arctan y|; d_disc(x, y) = 1_{x≠y}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang pertidaksamaan Cauchy dalam rumus metrik spesifik. Untuk d_b, karena d_b(x, y) &lt; ε &lt; 1 ⇔ d(x, y) &lt; ε/(1 - ε), barisan Cauchy terhadap d_b sama persis dengan barisan Cauchy terhadap d. Untuk d_atan, cukup periksa apakah (arctan x_n) Cauchy di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x_n = 2^n bukan Cauchy pada (R, d_std) maupun (R, d_b), tetapi Cauchy pada (R, d_atan) dan juga Cauchy pada (Q, |·|_2) dengan metrik 2-adik karena |2^n - 2^m|_2 = 2^{-min(n,m)} → 0. Latihan: tentukan apakah x_n = 1/n Cauchy pada (R, d_disc).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan sistematis metrik p-adik diserahkan ke cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C, Bab 5, dan Bab 9 melalui soal diagnosis lintas metrik.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua metrik terbatas membuat setiap barisan menjadi Cauchy.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis barisan dalam ruang barisan ℓ¹, ℓ², dan ℓ∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah diagnosis barisan dalam ruang barisan ℓ¹, ℓ², dan ℓ∞ dalam kerangka latihan diagnostik barisan cauchy dan non-cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan status Cauchy suatu barisan dari barisan-barisan pada berbagai norma ℓᵖ.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ketaksamaan norma ||x||_∞ ≤ ||x||_2 ≤ ||x||_1; barisan vektor basis e_n dan barisan jumlah parsial terpotong. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1(x, y) = Σ|x_k - y_k|; d_2(x, y) = (Σ|x_k - y_k|^2)^{1/2}; d_∞(x, y) = sup_k |x_k - y_k|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dulu apakah barisan bersifat Cauchy koordinat-demi-koordinat (syarat perlu untuk semua ℓᵖ). Lalu hitung d_p(x^{(n)}, x^{(m)}) untuk n &lt; m secara eksplisit sebagai fungsi n dan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x^{(n)} = (1, 1/2, ..., 1/n, 0, 0, ...) Cauchy di ℓ² karena d_2(x^{(n)}, x^{(m)})^2 = Σ_{k=n+1}^m 1/k^2 → 0, tetapi tidak Cauchy di ℓ¹ karena d_1(x^{(n)}, x^{(m)}) = Σ_{k=n+1}^m 1/k divergen. Latihan: uji sifat Cauchy x^{(n)} = (1/n, 1/n, ..., 1/n, 0, ...) dengan n suku awal di ℓ¹, ℓ², dan ℓ∞.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi ruang ℓᵖ dual maupun konvergensi lemah.</p>
  <h4>Keterkaitan</h4><p>Memperkuat katalog ruang barisan dari Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konvergensi setiap koordinat sudah cukup menjamin sifat Cauchy dalam norma ℓ∞.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis barisan fungsi terhadap d_∞ dan d_1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah diagnosis barisan fungsi terhadap d_∞ dan d_1 dalam kerangka latihan diagnostik barisan cauchy dan non-cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan barisan fungsi yang Cauchy terhadap metrik seragam d_∞ dari yang hanya Cauchy terhadap metrik integral d_1.</p>
  <h4>Poin bahasan</h4><p>Perhitungan sup_x |f_n(x) - f_m(x)| vs ∫_a^b |f_n(x) - f_m(x)| dx; contoh tonjolan segitiga sempit dan fungsi tangga terhaluskan. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞(f, g) = sup_{x∈[a,b]} |f(x) - g(x)|; d_1(f, g) = ∫_a^b |f(x) - g(x)| dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk d_1, periksa apakah luas daerah di bawah |f_n - f_m| menuju 0. Untuk d_∞, periksa apakah tinggi puncak maksimum |f_n - f_m| menuju 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 1], f_n(x) = x^n memenuhi d_1(f_n, f_m) = |1/(n+1) - 1/(m+1)| → 0 sehingga Cauchy di (C[0, 1], d_1), namun d_∞(f_n, f_{2n}) = 1/4 sehingga tidak Cauchy di (C[0, 1], d_∞). Latihan: uji sifat Cauchy g_n(x) = max(0, 1 - nx) pada kedua metrik.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi limit L¹[a, b] secara penuh diberikan pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 13D ke Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira d_1(f_n, f_m) → 0 selalu memaksa f_n(x) konvergen di setiap titik x.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis melalui subbarisan dan keterbatasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah diagnosis melalui subbarisan dan keterbatasan dalam kerangka latihan diagnostik barisan cauchy dan non-cauchy. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan lema subbarisan (jika (x_n) Cauchy dan punya subbarisan konvergen, maka (x_n) konvergen) untuk mendiagnosis sifat Cauchy maupun non-Cauchy.</p>
  <h4>Poin bahasan</h4><p>Kriteria penolakan Cauchy melalui barisan tak terbatas; kriteria penolakan Cauchy melalui dua subbarisan dengan limit berbeda. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>(x_n) Cauchy ⇒ (x_n) terbatas; x_{n_k} → a dan x_{m_k} → b dengan a ≠ b ⇒ (x_n) bukan Cauchy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat penolakan: periksa keterbatasan himpunan {x_n : n ∈ N}. Jika tak terbatas, langsung bukan Cauchy. Jika terbatas namun memuat dua subbarisan menuju titik berbeda, langsung bukan Cauchy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x_n = (1 + (-1)^n)/2 + 1/n memiliki subbarisan genap → 1 dan ganjil → 0, maka bukan Cauchy di R. Latihan: gunakan fakta bahwa (x_n) Cauchy ⇒ terbatas untuk membuktikan y_n = ln(n) tidak Cauchy.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan sendiri tidak cukup menjamin adanya subbarisan konvergen kecuali ruangnya kompak.</p>
  <h4>Keterkaitan</h4><p>Merangkum instrumen diagnostik Bab 2 sebelum beralih ke pembuktian ruang di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika suatu barisan memiliki satu subbarisan konvergen maka seluruh barisan pasti Cauchy.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Pembuktian Ruang Lengkap dan Subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan bukti formal untuk menentukan kelengkapan ruang metrik baru, subruang tertutup, ruang hasil kali, dan ruang fungsi bernorma supremum.</p>
  <details>
  <summary><h3>A. Pembuktian kelengkapan ruang fungsi terbatas B(S, Y)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah pembuktian kelengkapan ruang fungsi terbatas b(s, y) dalam kerangka latihan pembuktian ruang lengkap dan subruang. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun bukti empat langkah lengkap bahwa jika (Y, ρ) lengkap, maka ruang fungsi terbatas B(S, Y) dengan metrik supremum lengkap.</p>
  <h4>Poin bahasan</h4><p>Konstruksi limit titik-demi-titik g(s) = lim f_n(s); bukti konvergensi seragam; bukti g masih terbatas; pemeriksaan bahwa domain S tidak perlu berupa ruang metrik. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞(f, g) = sup_{s∈S} ρ(f(s), g(s)); S himpunan sembarang tak kosong; (Y, ρ) lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil (f_n) Cauchy di B(S, Y); untuk tiap s ∈ S, ρ(f_n(s), f_m(s)) ≤ d_∞(f_n, f_m) ⇒ (f_n(s)) Cauchy di Y ⇒ konvergen ke g(s). Langkah 2: dari ρ(f_n(s), f_m(s)) &lt; ε/2, ambil m → ∞ agar ρ(f_n(s), g(s)) ≤ ε/2 untuk semua s ∈ S. Langkah 3: ambil y_0 ∈ Y dan pilih n_0 agar ρ(f_{n_0}(s), g(s)) ≤ 1; maka ρ(g(s), y_0) ≤ 1 + sup_s ρ(f_{n_0}(s), y_0) &lt; ∞. Langkah 4: simpulkan d_∞(f_n, g) ≤ ε/2 &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang barisan terbatas ℓ∞ adalah kasus khusus B(N, R). Latihan: buktikan bahwa jika Y tidak lengkap, maka B(S, Y) juga tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan kekontinuan pada f; versi kontinu diturunkan sebagai subruang tertutup pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi bukti kelengkapan C[a, b] di Bab 4 ke himpunan domain sembarang.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan bahwa fungsi limit g tetap terbatas sehingga g ∈ B(S, Y).</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian kelengkapan subruang tertutup dengan kriteria barisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah pembuktian kelengkapan subruang tertutup dengan kriteria barisan dalam kerangka latihan pembuktian ruang lengkap dan subruang. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan berbagai subruang ruang metrik lengkap dengan hanya membuktikan sifat ketertutupan berurutan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan teorema A ⊆ X (lengkap) ⇒ (A lengkap ⇔ A tertutup di X) pada matriks, barisan, dan polinomial. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>A tertutup di X ⇔ (∀(a_n) ⊂ A, a_n → x ∈ X ⇒ x ∈ A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan A lengkap: (1) pastikan ruang induk X diketahui lengkap; (2) ambil (a_n) ⊂ A yang konvergen ke x ∈ X; (3) gunakan kekontinuan fungsi pendefinisi A (determinan, simetri, batas linear) untuk menyimpulkan x ∈ A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang matriks ortogonal O(n) ⊂ M_n(R) tertutup karena O(n) = f^{-1}({I}) untuk fungsi kontinu f(A) = A^T A, sehingga lengkap. Latihan: buktikan ruang fungsi kontinu yang memenuhi ∫_0^1 f(x) dx = 0 adalah subruang lengkap dari (C[0, 1], d_∞).</p>
  <h4>Batas Cakupan</h4><p>Jika suatu subruang tidak tertutup, kelengkapan bisa gagal meskipun ia subruang linear berdimensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7 dan pencegah jebakan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menyusun ulang seluruh bukti Cauchy dari nol untuk subruang yang sebenarnya cukup dibuktikan tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian kelengkapan subruang c₀ dan c dalam ℓ∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah pembuktian kelengkapan subruang c₀ dan c dalam ℓ∞ dalam kerangka latihan pembuktian ruang lengkap dan subruang. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa ruang barisan menuju nol c₀ dan ruang barisan konvergen c merupakan subruang tertutup (sehingga lengkap) dari ℓ∞.</p>
  <h4>Poin bahasan</h4><p>Penerapan argumen ε/3 pada konvergensi seragam koordinat di ℓ∞; pengamatan bahwa c₀ tertutup di c dan c tertutup di ℓ∞. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>c₀ = {(x_k) ∈ ℓ∞ : lim_{k→∞} x_k = 0}; c = {(x_k) ∈ ℓ∞ : lim_{k→∞} x_k ada}; c₀ ⊂ c ⊂ ℓ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil (x^{(n)}) ⊂ c₀ dengan ||x^{(n)} - x||_∞ → 0 dan ε &gt; 0. Pilih N sehingga ||x^{(N)} - x||_∞ &lt; ε/2. Karena x^{(N)} ∈ c₀, pilih K sehingga |x^{(N)}_k| &lt; ε/2 untuk k ≥ K. Maka |x_k| ≤ |x_k - x^{(N)}_k| + |x^{(N)}_k| &lt; ε untuk k ≥ K, jadi x ∈ c₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x^{(n)} = (1, 1/2, ..., 1/n, 0, ...) ∈ c₀ konvergen di ℓ∞ ke x = (1/k) ∈ c₀ karena ||x^{(n)} - x||_∞ = 1/(n+1) → 0. Latihan: buktikan bahwa c tertutup di ℓ∞ menggunakan trik ε/3 serupa.</p>
  <h4>Batas Cakupan</h4><p>Kepadatan c₀₀ di c₀ dibahas sebagai kajian kasus di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan subbab 15A–15B ke konstruksi ruang Banach klasik.</p>
  <h4>Kesalahan umum</h4><p>Mengira subruang c₀₀ (barisan berujung nol) juga tertutup di ℓ∞.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian kelengkapan ruang hasil kali dan ruang kuotien sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah pembuktian kelengkapan ruang hasil kali dan ruang kuotien sederhana dalam kerangka latihan pembuktian ruang lengkap dan subruang. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kelengkapan produk X × Y dan produk terhitung ∏_{n=1}^∞ X_n dengan metrik produk standar.</p>
  <h4>Poin bahasan</h4><p>Pemilihan metrik produk d_∞, d_1, d_2 untuk produk hingga dan d_prod(x, y) = Σ 2^{-n} min(1, d_n(x_n, y_n)) untuk produk terhitung. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d_prod(x, y) = Σ_{n=1}^∞ 2^{-n} d_n(x_n, y_n)/(1 + d_n(x_n, y_n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada produk terhitung, ambil barisan Cauchy (x^{(k)}). Untuk indeks koordinat n tetap, d_n(x^{(k)}_n, x^{(m)}_n)/(1 + d_n(...)) ≤ 2^n d_prod(x^{(k)}, x^{(m)}) → 0, sehingga tiap koordinat Cauchy di X_n dan konvergen ke y_n. Gunakan ekor deret Σ_{n&gt;M} 2^{-n} &lt; ε/2 untuk menyimpulkan d_prod(x^{(k)}, y) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang semua barisan real R^N dengan metrik produk lengkap meskipun tidak bernorma. Latihan: buktikan bahwa produk hingga R^k lengkap menggunakan metrik d_∞.</p>
  <h4>Batas Cakupan</h4><p>Produk tak terhitung tidak dibahas karena umumnya tidak metrizabel.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 8 dalam bentuk latihan pembuktian terstruktur.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan ketaksamaan koordinat tanpa faktor bobot 2^{-n} sehingga penaksiran ekor gagal.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian ketidaklengkapan ruang metrik tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah pembuktian ketidaklengkapan ruang metrik tertentu dalam kerangka latihan pembuktian ruang lengkap dan subruang. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang bukti penolakan kelengkapan yang singkat, tegas, dan lengkap dengan satu contoh tandingan barisan Cauchy yang meleset ke luar ruang.</p>
  <h4>Poin bahasan</h4><p>Prosedur tiga langkah membantah kelengkapan: definisi eksplisit barisan, verifikasi Cauchy di dalam ruang, dan verifikasi tidak ada limit di dalam ruang. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>¬(X lengkap) ⇔ ∃(x_n) ⊂ X: (x_n) Cauchy ∧ (∀x ∈ X, x_n ↛ x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika X ⊆ Y dengan Y lengkap, cukup cari barisan (x_n) ⊂ X yang konvergen ke suatu titik y ∈ Y \ X. Otomatis (x_n) Cauchy di X dan tidak dapat konvergen ke titik mana pun di X karena ketunggalan limit di Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (C^1[0, 1], d_∞) tidak lengkap; ambil f_n(x) = √((x - 1/2)^2 + 1/n^2) ∈ C^1[0, 1]. Maka d_∞(f_n, |x - 1/2|) ≤ 1/n → 0, namun |x - 1/2| ∉ C^1[0, 1]. Latihan: buktikan bahwa ruang polinomial P[0, 1] dengan d_∞ tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketidaklengkapan tidak memerlukan konstruksi penyempurnaan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan keterampilan diagnostik Bab 5 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya membuktikan limitnya ada di Y \ X tanpa menyatakan mengapa barisan tidak bisa punya limit kedua di dalam X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita Penaksiran Titik Batas dan Galat Ekor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep kelengkapan, barisan Cauchy, dan irisan Cantor pada masalah kuantitatif pemodelan iteratif, estimasi galat aproksimasi, dan penentuan jumlah langkah komputasi.</p>
  <details>
  <summary><h3>A. Penaksiran galat ekor metode iterasi Heron</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah penaksiran galat ekor metode iterasi heron dalam kerangka soal cerita penaksiran titik batas dan galat ekor. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah iterasi minimum metode Heron agar galat terhadap √A dijamin berada di bawah toleransi ε yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Konvergensi kuadratik galat relatif pada x_{n+1} = (x_n + A/x_n)/2; ketaksamaan galat |x_n - √A| ≤ |x_{n+1} - x_n| ketika x_n ≥ √A. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>x_{n+1} = (x_n + A/x_n)/2; e_n = x_n - √A ≥ 0 ⇒ e_{n+1} = e_n^2 / (2x_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung barisan mulai dari tebakan awal x_0 ≥ √A. Gunakan fakta bahwa barisan menurun monoton menuju √A dan e_{n+1} = (x_n - √A)^2 / (2x_n) ≤ e_n^2 / (2√A). Iterasikan sampai batas atas galat &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = 2, x_0 = 2, diperoleh x_1 = 3/2 = 1,5, x_2 = 17/12 ≈ 1,416667, x_3 = 577/408 ≈ 1,4142157. Karena e_1 &lt; 0,1, maka e_2 ≤ 0,01/(2·1,4) ≈ 0,00357 dan e_3 ≤ 0,00357^2 / 2,8 ≈ 4,55 × 10^{-6}. Latihan: hitung batas atas galat x_3 untuk A = 5 dengan x_0 = 3.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum tentang metode Newton–Raphson di R diserahkan ke Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Memberikan perhitungan konkret dari motivasi Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Mengira |x_{n+1} - x_n| &lt; ε selalu menjamin |x_n - L| &lt; ε tanpa memeriksa syarat kontraksi atau kemonotonan.</p>
  </details>
  <details>
  <summary><h3>B. Batas galat a posteriori untuk barisan kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah batas galat a posteriori untuk barisan kontraktif dalam kerangka soal cerita penaksiran titik batas dan galat ekor. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas galat |x_n - L| dari selisih dua suku berurutan dan faktor rasio r ∈ (0, 1) tanpa mengetahui nilai eksak limit L.</p>
  <h4>Poin bahasan</h4><p>Penurunan rumus galat a posteriori dan a priori dari deret geometri ekor; interpretasi numerik nilai rasio r mendekati 1 vs kecil. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x_n, x_{n+1}) ≤ r d(x_{n-1}, x_n) ⇒ d(x_n, L) ≤ (r/(1 - r)) d(x_{n-1}, x_n) dan d(x_n, L) ≤ (r^n/(1 - r)) d(x_0, x_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis d(x_n, x_{n+k}) ≤ Σ_{j=0}^{k-1} d(x_{n+j}, x_{n+j+1}) ≤ d(x_n, x_{n+1}) Σ_{j=0}^{k-1} r^j ≤ d(x_n, x_{n+1})/(1 - r). Karena d(x_n, x_{n+1}) ≤ r d(x_{n-1}, x_n), substitusi langsung menghasilkan d(x_n, x_{n+k}) ≤ (r/(1 - r)) d(x_{n-1}, x_n). Ambil limit k → ∞ untuk mendapatkan batas galat a posteriori d(x_n, L) ≤ (r/(1 - r)) d(x_{n-1}, x_n) terhadap limit L ∈ X (yang setara dengan (1/(1 - r)) d(x_n, x_{n+1})).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu proses iterasi memiliki r = 0,2 dan langkah terakhir menghasilkan d(x_4, x_5) = 0,004, maka galat terhadap limit sesungguhnya d(x_5, L) ≤ (0,2 / 0,8) · 0,004 = 0,001. Latihan: berapa banyak iterasi minimal agar d(x_n, L) ≤ 10^{-6} jika r = 0,5 dan d(x_0, x_1) = 1?</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai ketaksamaan Cauchy dan kelengkapan ruang; teori titik tetap formal Banach dikaji di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai praktis syarat Cauchy ketika nilai eksak titik batas tidak dapat dihitung langsung.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r = 1 pada penyebut atau mengabaikan faktor 1/(1 - r) ketika r mendekati 1 (misalnya r = 0,99 memperbesar galat 100 kali).</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan penyusutan interval bersarang (pencarian akar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah pemodelan penyusutan interval bersarang (pencarian akar) dalam kerangka soal cerita penaksiran titik batas dan galat ekor. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan masalah penyempitan ketidakpastian pengukuran melalui barisan interval tertutup bersarang [a_n, b_n] (Teorema Cantor) dan menghitung jumlah langkah bagi-dua.</p>
  <h4>Poin bahasan</h4><p>Panjang interval b_n - a_n = (b_0 - a_0)/2^n; jaminan eksistensi dan ketunggalan titik batas dari kelengkapan R; hubungan dengan ketelitian alat ukur. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>I_n = [a_n, b_n], I_{n+1} ⊆ I_n, diam(I_n) = (b_0 - a_0) 2^{-n} ≤ ε ⇔ n ≥ log_2((b_0 - a_0)/ε).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi f kontinu dan f(a_0)f(b_0) &lt; 0 agar setiap interval memuat akar. Untuk mencapai toleransi ε, selesaikan (b_0 - a_0) / 2^n ≤ ε dan bulatkan n ke atas (fungsi ceil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk [a_0, b_0] = [1, 2] (panjang 1) dan toleransi ε = 10^{-4}, dibutuhkan n ≥ log_2(10^4) ≈ 13,29, sehingga minimal 14 langkah bagi-dua (panjang akhir 2^{-14} ≈ 6,10 × 10^{-5}). Latihan: tentukan langkah minimum untuk [0, 10] dengan toleransi ε = 10^{-6}.</p>
  <h4>Batas Cakupan</h4><p>Asumsi f dievaluasi tanpa galat pembulatan mesin; analisis galat titik mengambang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Penerapan kuantitatif langsung Teorema Perpotongan Cantor Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 atau lupa membulatkan ke atas saat menghitung jumlah iterasi.</p>
  </details>
  <details>
  <summary><h3>D. Galat pemotongan sinyal pada ruang barisan ℓ²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah galat pemotongan sinyal pada ruang barisan ℓ² dalam kerangka soal cerita penaksiran titik batas dan galat ekor. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah suku N yang diperlukan agar aproksimasi terpotong x^{(N)} dari sinyal energi berhingga x ∈ ℓ² memiliki galat energi ≤ ε.</p>
  <h4>Poin bahasan</h4><p>Proyeksi pemotongan ke N suku pertama; perhitungan norma ekor (Σ_{k ≥ N + 1} |x_k|^2)^{1/2}; kaitan kepadatan c₀₀ di ℓ² dengan kompresi sinyal. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>||x - x^{(N)}||_2 = (Σ_{k=N+1}^∞ |x_k|^2)^{1/2} ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal meluruh |x_k| = C / k^p (p &gt; 1/2), taksir jumlah ekor melalui integral: Σ_{k=N+1}^∞ k^{-2p} ≤ ∫_N^∞ t^{-2p} dt = N^{1 - 2p}/(2p - 1). Selesaikan ketaksamaan untuk memperoleh batas bawah N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x_k = 1/k ∈ ℓ², maka ||x - x^{(N)}||_2^2 = Σ_{k=N+1}^∞ 1/k^2 ≤ ∫_N^∞ t^{-2} dt = 1/N. Agar galat norma ||x - x^{(N)}||_2 ≤ 0,05 (yakni kuadrat ≤ 0,0025), cukup pilih N ≥ 400. Latihan: hitung N minimum jika x_k = 1/k^2 dan galat norma yang diinginkan ≤ 10^{-3}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Fourier atau wavelet secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kelengkapan ℓ² (Bab 4) dengan kepadatan c₀₀ (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Melupakan kuadrat pada toleransi ε saat menggunakan batas atas Σ |x_k|^2 ≤ ε^2.</p>
  </details>
  <details>
  <summary><h3>E. Penaksiran galat aproksimasi polinomial pada ruang (C[a, b], d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah penaksiran galat aproksimasi polinomial pada ruang (c[a, b], d_∞) dalam kerangka soal cerita penaksiran titik batas dan galat ekor. Rujukan utama: Rudin (1976), ISBN 0-07-054235-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung derajat minimum polinomial Taylor untuk menjamin jarak seragam d_∞(f, T_n) ≤ ε pada selang tertutup [a, b].</p>
  <h4>Poin bahasan</h4><p>Batas sisa Lagrange pada [a, b]; supremum turunan ke-(n+1); penjaminan aproksimasi berada dalam bola terbuka B(f, ε) di C[a, b]. Rujukan: Rudin (1976), ISBN 0-07-054235-X.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞(f, T_n) = sup_{x∈[a,b]} |R_n(x)| ≤ (M_{n+1} / (n+1)!) · |b - a|^{n+1} (bila berpusat di a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan batas atas M_{n+1} = sup_{t∈[a,b]} |f^{(n+1)}(t)|. Substitusi ke batas sisa Lagrange dan uji nilai n terkecil sehingga batas atas ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(x) = e^x pada [0, 1] dengan pusat 0, M_{n+1} = e &lt; 3, sehingga d_∞(e^x, T_n) ≤ 3/(n+1)!. Untuk n = 6, 3/7! = 3/5040 ≈ 5,95 × 10^{-4} &lt; 10^{-3}; untuk n = 5, 3/6! = 3/720 ≈ 4,17 × 10^{-3}. Jadi minimal derajat 6. Latihan: tentukan derajat minimum bagi sin(x) pada [0, π/2] agar d_∞ ≤ 10^{-4}.</p>
  <h4>Batas Cakupan</h4><p>Polinomial Chebyshev sebagai aproksimasi seragam optimal diserahkan ke Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh nyata sifat padat himpunan polinomial P[a, b] di (C[a, b], d_∞).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai sisa di titik tengah saja bukan supremum atas seluruh selang [a, b].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Strategi Menaksir Kelengkapan Ruang Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kerangka kerja sistematis untuk memutuskan apakah suatu ruang metrik yang belum pernah ditemui bersifat lengkap, atau menentukan penyempurnaannya tanpa bekerja keras dari awal.</p>
  <details>
  <summary><h3>A. Diagram alir keputusan penentuan kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah diagram alir keputusan penentuan kelengkapan dalam kerangka strategi menaksir kelengkapan ruang baru. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengikuti alur keputusan bertingkat untuk mengklasifikasikan kelengkapan sembarang ruang metrik (X, d).</p>
  <h4>Poin bahasan</h4><p>Langkah berurutan: cek kekompakan/keterhinggaan → cek sifat subruang tertutup di ruang lengkap dikenal → cek isometri/ekuivalensi seragam → cari contoh tandingan batas → susun bukti langsung. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan uji: (1) hingga/diskrit/kompak ⇒ lengkap; (2) tertutup di ruang lengkap ⇒ lengkap; (3) ekuivalen seragam dgn lengkap ⇒ lengkap; (4) tak tertutup di ruang lengkap ⇒ tak lengkap; (5) definisi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung menyusun bukti ε–N sebelum mencoba jalur pintas (1)–(4). Sebagian besar ruang di buku teks dapat diputuskan dalam dua langkah memakai sifat pewarisan atau contoh tandingan subruang tak tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menguji ruang fungsi Lipschitz pada [0, 1] dengan norma ||f||_∞ + Lip(f), gunakan jalur (2)/(5) dan buktikan kelengkapan; dengan norma ||f||_∞ saja, gunakan jalur (4) karena tidak tertutup (limit |x - 1/2| bukan polinomial, atau deret fungsi Lipschitz bisa tak Lipschitz). Latihan: terapkan diagram alir pada ruang matriks invertibel GL_n(R).</p>
  <h4>Batas Cakupan</h4><p>Ruang yang tidak metrizabel berada di luar diagram alir ini.</p>
  <h4>Keterkaitan</h4><p>Mensintesis seluruh perangkat Bab 4–9 menjadi prosedur kerja cepat.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari contoh tandingan rumit sebelum mengecek apakah ruangnya sebenarnya tertutup di R^n.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi otomatis ruang induk lengkap yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah identifikasi otomatis ruang induk lengkap yang tepat dalam kerangka strategi menaksir kelengkapan ruang baru. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih ruang induk lengkap Y yang paling alami untuk mewadahi ruang X agar sifat tertutup atau penyempurnaan mudah dikenali.</p>
  <h4>Poin bahasan</h4><p>Strategi membenamkan ruang fungsi ke B(S, R) atau Lᵖ, ruang barisan ke ℓᵖ atau R^N, dan ruang matriks ke R^{n×n}. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial → C[a, b] → B([a, b], R); c₀₀ → c₀ → ℓ∞; GL_n(R) → M_n(R) ≅ R^{n^2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan objek batas paling lemah yang masih masuk akal terhadap metrik d. Jika metriknya sup, ruang induk alaminya B(S, R) atau C[a, b]; jika metriknya jumlah atau integral, ruang induk alaminya ℓᵖ atau Lᵖ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang C^1[0, 1] dengan metrik d(f, g) = ||f - g||_∞ + ||f' - g'||_∞ dapat dibenamkan isometrik ke produk lengkap C[0, 1] × C[0, 1] melalui f ↦ (f, f'), dan citranya tertutup berkat teorema diferensiasi barisan fungsi! Latihan: tentukan ruang induk alami untuk ruang matriks segitiga atas berdiagonal tak nol.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap ruang Sobolev berada di cabang Analisis Fungsional/Persamaan Diferensial Parsial.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teorema produk (Bab 8) dan penutup dalam ruang lengkap (Bab 12D).</p>
  <h4>Kesalahan umum</h4><p>Memilih ruang induk yang terlalu besar dan tidak dilengkapi metrik yang kompatibel.</p>
  </details>
  <details>
  <summary><h3>C. Uji cepat batas bawah jarak untuk ruang tak lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah uji cepat batas bawah jarak untuk ruang tak lengkap dalam kerangka strategi menaksir kelengkapan ruang baru. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonstruksi barisan aproksimasi terpotong atau dihaluskan yang meloloskan sifat ruang awal untuk membuktikan ketidaklengkapan.</p>
  <h4>Poin bahasan</h4><p>Heuristik merusak sifat khusus: menghaluskan sudut tajam (merusak C^1), memotong deret tak hingga (merusak polinomial/c₀₀), menggeser menuju batas terbuka (merusak (a, b)). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat khusus yang rusak: terdiferensialkan → fungsi nilai mutlak; kontinu (di d_1) → fungsi tangga; invertibel → matriks singular.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanya: 'Sifat lokal apa yang tidak dilestarikan oleh limit metrik d?' Bangun barisan fungsi/matriks yang memenuhi sifat itu untuk tiap n namun makin mendekati objek yang melanggarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di GL_n(R), matriks (1/n)I_n invertibel untuk setiap n, namun menuju matriks nol O yang singular; jadi GL_n(R) tidak lengkap. Latihan: gunakan heuristik serupa untuk membuktikan ruang fungsi kontinu yang bernilai positif ketat pada [0, 1] tidak lengkap terhadap d_∞.</p>
  <h4>Batas Cakupan</h4><p>Heuristik ini tidak menggantikan keharusan memeriksa apakah barisan benar-benar Cauchy terhadap metrik d.</p>
  <h4>Keterkaitan</h4><p>Menyediakan teknik kreatif untuk soal non-rutin di Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Membangun objek yang tidak memenuhi syarat ruang pada n kecil.</p>
  </details>
  <details>
  <summary><h3>D. Strategi mengubah metrik agar ruang terbuka menjadi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah strategi mengubah metrik agar ruang terbuka menjadi lengkap dalam kerangka strategi menaksir kelengkapan ruang baru. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan homeomorfisme ke ruang lengkap untuk mengonstruksi metrik lengkap yang menginduksi topologi sama pada ruang terbuka sederhana.</p>
  <h4>Poin bahasan</h4><p>Menarik kembali (pullback) metrik lengkap melalui homeomorfisme φ: X → Y; contoh pada (0, 1) dan pada himpunan terbuka U ⊂ R^n melalui jarak ke komplemen 1/d(x, U^c). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d_lengkap(x, y) = d(x, y) + |1/d(x, U^c) - 1/d(y, U^c)| untuk x, y ∈ U terbuka di ruang lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika U = R \ {0}, petakan x ↦ (x, 1/x) ke grafik tertutup di R^2 sehingga d_U(x, y) = |x - y| + |1/x - 1/y| membuat R \ {0} menjadi ruang metrik lengkap dengan topologi biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (0, 1), metrik d'(x, y) = |tan(π(x - 1/2)) - tan(π(y - 1/2))| berasal dari homeomorfisme ke R sehingga lengkap; serupa d''(x, y) = |x - y| + |1/x - 1/y| + |1/(1-x) - 1/(1-y)| juga lengkap. Latihan: konstruksikan metrik lengkap pada [0, ∞) yang setara topologis dengan metrik biasa.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi umum untuk sebarang himpunan G_δ (Teorema Mazurkiewicz–Alexandroff) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan sisi positif dari sifat non-topologis kelengkapan (Bab 1C).</p>
  <h4>Kesalahan umum</h4><p>Mengira d'' hanya mengubah jarak tanpa terlebih dahulu memastikan topologi hasil induksinya sama dengan topologi asal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi penyempurnaan kandidat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah daftar periksa validasi penyempurnaan kandidat dalam kerangka strategi menaksir kelengkapan ruang baru. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memvalidasi apakah suatu ruang usulan (Z, ρ) bersama pembenaman j: X → Z benar-benar merupakan penyempurnaan dari (X, d).</p>
  <h4>Poin bahasan</h4><p>Verifikasi wajib empat butir: (Z, ρ) ruang metrik, (Z, ρ) lengkap, j isometri, dan j(X) padat di Z. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi: metrik ∧ lengkap ∧ isometri ∧ padat ⇔ (Z, ρ) ≅ (X̂, d̂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keempat syarat satu per satu. Kegagalan di satu syarat saja (misalnya j(X) tidak padat meski Z lengkap) menggugurkan status penyempurnaan; yang benar adalah penutup j(X) di Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X = (0, 1), ruang Z = R lengkap dan inklusi j isometri, tetapi Z BUKAN penyempurnaan karena (0, 1) tidak padat di R; penyempurnaannya adalah [0, 1]. Latihan: periksa apakah (C[0, 1], d_∞) merupakan penyempurnaan dari (P[0, 1], d_∞).</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut konstruksi ulang ruang kuosien bila keempat syarat telah terpenuhi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat audit terakhir sebelum kajian kasus Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Menerima sembarang superset lengkap X ⊆ Z sebagai penyempurnaan tanpa memeriksa syarat kepadatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Kelengkapan: Pengantar Teorema Kategori Baire</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Teorema Kategori Baire sebagai konsekuensi paling berpengaruh dari kelengkapan abstrak dalam topologi dan analisis fungsional, beserta beberapa aplikasi klasik ringkas.</p>
  <details>
  <summary><h3>A. Himpunan tak pernah padat dan himpunan kategori pertama–kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah himpunan tak pernah padat dan himpunan kategori pertama–kedua dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan himpunan tak pernah padat (nowhere dense), kategori pertama (meager), dan kategori kedua beserta contoh konkretnya di R.</p>
  <h4>Poin bahasan</h4><p>Definisi int(Ā) = ∅; gabungan terhitung himpunan tak pernah padat; peran Q sebagai himpunan kategori pertama dan himpunan Cantor sebagai tak pernah padat tak terhitung. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>A tak pernah padat ⇔ int(Ā) = ∅; A meager (kategori I) ⇔ A = ⋃_{n=1}^∞ A_n dengan tiap A_n tak pernah padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji A tak pernah padat: ambil penutup Ā terlebih dahulu, lalu periksa apakah Ā memuat bola terbuka berjari-jari positif. Hati-hati: Q memiliki int(Q) = ∅ tetapi Q̄ = R sehingga Q BUKAN tak pernah padat, melainkan kategori pertama (gabungan terhitung titik tunggal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan Z ⊂ R tertutup dan tanpa titik dalam sehingga tak pernah padat; Q = ⋃_{q∈Q} {q} adalah kategori pertama karena setiap {q} tak pernah padat. Latihan: buktikan bahwa setiap himpunan hingga di ruang metrik tanpa titik terpencil bersifat tak pernah padat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permainan Banach–Mazur maupun ideal σ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bahasa tepat bagi pernyataan Teorema Kategori Baire di subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan 'berinterior kosong' dengan himpunan 'tak pernah padat' (contoh tandingan: Q).</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan dan pembuktian Teorema Kategori Baire</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah pernyataan dan pembuktian teorema kategori baire dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan Teorema Kategori Baire melalui konstruksi barisan bola tertutup bersarang dan penerapan Teorema Perpotongan Cantor.</p>
  <h4>Poin bahasan</h4><p>Dua bentuk setara BCT: irisan terhitung himpunan terbuka padat tetap padat, dan gabungan terhitung himpunan tertutup berinterior kosong berinterior kosong. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>(X, d) lengkap dan {U_n} terbuka padat ⇒ ⋂_{n=1}^∞ U_n padat di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil bola terbuka sembarang V ≠ ∅. Karena U_1 padat dan terbuka, V ∩ U_1 terbuka tak kosong; pilih bola tertutup B̄(x_1, r_1) ⊆ V ∩ U_1 dengan 0 &lt; r_1 &lt; 1. Secara induktif pilih B̄(x_n, r_n) ⊆ B(x_{n-1}, r_{n-1}) ∩ U_n dengan 0 &lt; r_n &lt; 1/n. Menurut Teorema Cantor (Bab 6), ada x ∈ ⋂ B̄(x_n, r_n) ⊆ V ∩ (⋂ U_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R, setiap himpunan U_q = R \ {q} (q ∈ Q) terbuka dan padat, sehingga irisannya R \ Q padat di R. Latihan: buktikan ekuivalensi antara bentuk terbuka-padat dan bentuk tertutup-interior-kosong melalui hukum De Morgan.</p>
  <h4>Batas Cakupan</h4><p>Bentuk Baire untuk ruang Hausdorff kompak lokal tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Teorema Perpotongan Cantor (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecilkan jari-jari bola tertutup r_n &lt; 1/n sehingga syarat diam → 0 di Cantor tidak terpenuhi.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi: R tidak dapat ditulis sebagai gabungan terhitung himpunan tak pernah padat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah aplikasi: r tidak dapat ditulis sebagai gabungan terhitung himpunan tak pernah padat dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap ruang metrik lengkap tak kosong adalah kategori kedua, termasuk pembuktian topologis ketakterhitungan R.</p>
  <h4>Poin bahasan</h4><p>Ruang metrik lengkap tanpa titik terpencil selalu tak terhitung; akibatnya himpunan bilangan irasional R \ Q tidak dapat bertipe F_σ. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>X lengkap, tak kosong, tanpa titik terpencil ⇒ X tak terhitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan X = {x_1, x_2, ...} terhitung. Tiap singleton {x_n} tertutup; karena x_n bukan titik terpencil, int({x_n}) = ∅ sehingga {x_n} tak pernah padat. Maka X = ⋃_{n=1}^∞ {x_n} kategori pertama, bertentangan dengan Teorema Kategori Baire.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan Q sendiri tidak lengkap karena ia merupakan gabungan terhitung titik tunggal tak pernah padat tanpa titik terpencil! Latihan: buktikan bahwa himpunan irasional R \ Q bukan merupakan gabungan terhitung himpunan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan secara rinci bukti Baire dengan bukti diagonal Cantor selain kesimpulan kardinalitas.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan bukti ketakmungkinan kelengkapan bagi banyak ruang metrik terhitung tanpa titik terpencil.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema pada ruang diskrit terhitung (gagal karena semua titiknya terpencil).</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi: ketiadaan basis Hamel terhitung pada ruang Banach tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah aplikasi: ketiadaan basis hamel terhitung pada ruang banach tak berhingga dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan dengan Teorema Kategori Baire bahwa setiap ruang bernorma lengkap berdimensi tak hingga tidak mungkin memiliki basis aljabar (Hamel) yang terhitung.</p>
  <h4>Poin bahasan</h4><p>Subruang berdimensi hingga selalu tertutup dan berinterior kosong (tak pernah padat); kontradiksi kategori pertama. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>V_n = span{e_1, ..., e_n} tertutup dan int(V_n) = ∅ ⇒ X ≠ ⋃_{n=1}^∞ V_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan {e_1, e_2, ...} basis Hamel terhitung dari ruang Banach X. Maka X = ⋃_{n=1}^∞ V_n dengan V_n = span{e_1, ..., e_n}. Karena dim(V_n) &lt; ∞, V_n lengkap sehingga tertutup di X. Karena V_n ≠ X, V_n tidak dapat memuat bola terbuka (sebab setiap bola memuat seluruh ruang bila digeser/diskalakan), sehingga int(V_n) = ∅. Ini melanggar BCT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang polinomial P[0, 1] memiliki basis Hamel terhitung {1, x, x^2, ...}, sehingga P[0, 1] TIDAK mungkin diberi norma lengkap mana pun! Latihan: jelaskan mengapa c₀₀ juga tidak dapat menjadi ruang Banach terhadap norma apa pun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan basis Hamel dengan basis Schauder secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan tak terduga kelengkapan pada aljabar linear dimensi tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Mengira basis Schauder terhitung seperti {e_n} di ℓ² merupakan basis Hamel.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi: eksistensi fungsi kontinu yang tak terdiferensialkan di mana-mana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah aplikasi: eksistensi fungsi kontinu yang tak terdiferensialkan di mana-mana dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun garis besar bukti Baire bahwa himpunan fungsi kontinu yang memiliki turunan di setidaknya satu titik bersifat kategori pertama di (C[0, 1], d_∞).</p>
  <h4>Poin bahasan</h4><p>Pendefinisian himpunan A_n = {f ∈ C[0, 1] : ∃x ∈ [0, 1 - 1/n], ∀h ∈ (0, 1/n], |f(x+h) - f(x)| ≤ n h}; bukti A_n tertutup dan tak pernah padat. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>D ⊆ ⋃_{n=1}^∞ A_n; setiap A_n tertutup dan int(A_n) = ∅ di (C[0, 1], d_∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan ketertutupan A_n memakai kekompakan [0, 1 - 1/n] untuk mengekstrak subbarisan x_{k_j} → x. Buktikan int(A_n) = ∅ dengan mengaproksimasi sebarang f ∈ C[0, 1] oleh polinomial P (Weierstrass), lalu tambahkan fungsi gergaji kontinu ε·φ(x) dengan kemiringan besar &gt; n + ||P'||_∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk toleransi ε = 0,01 dan n = 100, satu gigi gergaji segitiga dengan tinggi 0,01 dan setengah lebar 0,00001 mempunyai kemiringan 1000 &gt;&gt; 100. Latihan: verifikasi bahwa selisih |f(x+h) - f(x)| ≤ n h stabil di bawah limit seragam.</p>
  <h4>Batas Cakupan</h4><p>Bukti konstruktif eksplisit fungsi Weierstrass diserahkan ke analisis real.</p>
  <h4>Keterkaitan</h4><p>Menyajikan aplikasi klasik Teorema Kategori Baire pada ruang lengkap (C[0, 1], d_∞) Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bukti Baire ini menghasilkan satu rumus eksplisit fungsi tak terdiferensialkan (padahal ia membuktikan sifat generik/tipikal).</p>
  </details>
  <details>
  <summary><h3>F. Prinsip Ketakterbatasan Seragam (tinjauan singkat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18F adalah prinsip ketakterbatasan seragam (tinjauan singkat) dalam kerangka aplikasi kelengkapan: pengantar teorema kategori baire. Rujukan utama: Munkres (2000), ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi peran Teorema Kategori Baire sebagai fondasi Prinsip Ketakterbatasan Seragam (Banach–Steinhaus) bagi keluarga operator.</p>
  <h4>Poin bahasan</h4><p>Gagasan dekomposisi X = ⋃_{n=1}^∞ F_n dengan F_n = {x : sup_i |f_i(x)| ≤ n}; keberadaan bola tertutup tempat keluarga terikat seragam. Rujukan: Munkres (2000), ISBN 0-13-181629-2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_n tertutup di X lengkap dan ⋃ F_n = X ⇒ ∃n_0, ∃B(x_0, r) ⊆ F_{n_0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah keluarga fungsi kontinu {f_i} terbatas titik-demi-titik pada ruang metrik lengkap X, maka himpunan F_n = ⋂_i {x : |f_i(x)| ≤ n} tertutup dan menutupi X. Menurut BCT, suatu F_{n_0} memuat bola terbuka sehingga keluarga tersebut terbatas seragam pada bola itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang Banach X, jika keluarga fungsional linear kontinu terbatas titik-demi-titik, bola B(x_0, r) ⊆ F_{n_0} mengimplikasikan batas seragam norma ||f_i|| ≤ 2n_0/r. Latihan: verifikasi langkah penaksiran |f_i(z)| = |(f_i(x_0 + z) - f_i(x_0))| ≤ 2n_0 untuk ||z|| &lt; r.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyeluruh operator linear dan ruang dual berada pada cabang Analisis Fungsional.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 04 menuju teori ruang Banach lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hasil ini pada ruang bernorma tidak lengkap seperti c₀₀ (gagal: f_k(x) = k x_k).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Penyempurnaan Q → R dan c₀₀ → c₀ / ℓᵖ</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh dua keluarga penyempurnaan klasik—konstruksi Cantor dari Q ke R serta penyempurnaan ruang barisan berujung nol c₀₀ ke c₀ dan ℓᵖ—beserta verifikasi eksplisit seluruh sifatnya.</p>
  <details>
  <summary><h3>A. Penyempurnaan (Q, |·|) menjadi (R, |·|) melalui kelas Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19A adalah penyempurnaan (q, |·|) menjadi (r, |·|) melalui kelas cauchy dalam kerangka kajian kasus penyempurnaan q → r dan c₀₀ → c₀ / ℓᵖ. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri konstruksi Cantor bilangan real dari Q sebagai penerapan langsung konstruksi abstrak Bab 11 tanpa ketergantungan sirkular.</p>
  <h4>Poin bahasan</h4><p>Pengamatan tidak adanya sirkularitas pada konstruksi R dari Q (urutan, penjumlahan, perkalian didefinisikan lewat barisan Cauchy rasional); ketunggalan metrik nilai mutlak. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̂ = C(Q)/~; [a_n] + [b_n] = [a_n + b_n]; [a_n]·[b_n] = [a_n b_n].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa definisi metrik pada Bab 11B sebelumnya memakai kelengkapan R; untuk konstruksi R dari Q secara mandiri, uji Cauchy harus dinyatakan langsung dalam ε rasional dan sifat ketaksamaan pada Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x_n = (1 + 1/n)^n dan y_n = Σ_{k=0}^n 1/k! keduanya Cauchy di Q dan selisihnya |y_n - x_n| → 0, sehingga mewakili bilangan real yang sama (e). Latihan: buktikan bahwa jika [(a_n)] ≠ [(0)], maka terdapat N dan c ∈ Q^+ sehingga |a_n| ≥ c untuk semua n ≥ N.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi melalui potongan Dedekind serta verifikasi aksioma medan terurut lengkap menjadi milik cabang Calculus Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menutup contoh pembuka Bab 1A dengan penyelesaian struktural penuh.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan kelengkapan R memakai lim barisan real (argumen melingkar) saat membangun R dari Q.</p>
  </details>
  <details>
  <summary><h3>B. Penyempurnaan ruang barisan (c₀₀, d_∞) menjadi (c₀, d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19B adalah penyempurnaan ruang barisan (c₀₀, d_∞) menjadi (c₀, d_∞) dalam kerangka kajian kasus penyempurnaan q → r dan c₀₀ → c₀ / ℓᵖ. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa c₀ merupakan penyempurnaan dari c₀₀ terhadap metrik supremum d_∞ dengan memeriksa kelengkapan dan kepadatan.</p>
  <h4>Poin bahasan</h4><p>Pemotongan x^{(N)} = (x_1, ..., x_N, 0, ...) ∈ c₀₀; verifikasi d_∞(x, x^{(N)}) = sup_{k ≥ N + 1} |x_k| → 0 tepat ketika x ∈ c₀; mengapa ℓ∞ bukan penyempurnaan c₀₀. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>c₀₀ = {(x_k) : ∃N, ∀k &gt; N, x_k = 0}; c₀ = {(x_k) : lim x_k = 0}; (c₀₀, d_∞)^ = (c₀, d_∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena c₀ lengkap (subbab 15C), cukup tunjukkan c₀₀ padat di c₀. Untuk sebarang x ∈ c₀ dan ε &gt; 0, ada N sehingga |x_k| &lt; ε/2 untuk semua k &gt; N. Bentuk pemotongan x^{(N)} ∈ c₀₀; maka d_∞(x, x^{(N)}) = sup_{k&gt;N} |x_k| ≤ ε/2 &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk barisan konstan x = (1, 1, 1, ...) ∈ ℓ∞ \ c₀ dan sembarang y ∈ c₀₀, d_∞(x, y) ≥ 1 karena y_k = 0 untuk k cukup besar; maka c₀₀ TIDAK padat di ℓ∞. Latihan: cari jarak d_∞((1/k), x^{(10)}) untuk x^{(10)} terpotong.</p>
  <h4>Batas Cakupan</h4><p>Ruang dual dari c₀ tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan daftar periksa validasi penyempurnaan Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyempurnaan (c₀₀, d_∞) adalah seluruh ℓ∞ (padahal c₀₀ hanya padat di c₀).</p>
  </details>
  <details>
  <summary><h3>C. Penyempurnaan (c₀₀, d_p) menjadi (ℓᵖ, d_p) untuk 1 ≤ p &lt; ∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19C adalah penyempurnaan (c₀₀, d_p) menjadi (ℓᵖ, d_p) untuk 1 ≤ p &lt; ∞ dalam kerangka kajian kasus penyempurnaan q → r dan c₀₀ → c₀ / ℓᵖ. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa penyempurnaan ruang c₀₀ terhadap metrik ℓᵖ (1 ≤ p &lt; ∞) adalah seluruh ruang ℓᵖ.</p>
  <h4>Poin bahasan</h4><p>Kepadatan c₀₀ di ℓᵖ melalui konvergensi ekor deret Σ_{k ≥ N + 1} |x_k|^p → 0; separabilitas ℓᵖ (gabungan terhitung vektor rasional berujung nol). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>∀x ∈ ℓᵖ, d_p(x, x^{(N)}) = (Σ_{k=N+1}^∞ |x_k|^p)^{1/p} → 0 saat N → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ℓᵖ lengkap (Bab 4). Langkah 2: untuk x ∈ ℓᵖ dan ε &gt; 0, karena Σ_{k=1}^∞ |x_k|^p &lt; ∞, ada N sehingga Σ_{k=N+1}^∞ |x_k|^p &lt; ε^p. Langkah 3: pemotongan x^{(N)} ∈ c₀₀ memenuhi d_p(x, x^{(N)}) &lt; ε. Terapkan Bab 12D/17E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x = (1/2^k) ∈ ℓ¹, d_1(x, x^{(N)}) = Σ_{k=N+1}^∞ 2^{-k} = 2^{-N}. Untuk ε = 10^{-3}, cukup N = 10 karena 2^{-10} = 1/1024 &lt; 10^{-3}. Latihan: buktikan c₀₀ dengan koefisien rasional padat di ℓᵖ sehingga ℓᵖ separabel.</p>
  <h4>Batas Cakupan</h4><p>Kasus 0 &lt; p &lt; 1 bukan metrik Minkowski standar (tidak membentuk norma).</p>
  <h4>Keterkaitan</h4><p>Mengontraskan sifat padat c₀₀ pada ℓᵖ (p &lt; ∞) vs kegagalan pada ℓ∞ (subbab 19B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap argumen separabilitas yang berhasil pada ℓᵖ berlaku juga untuk ℓ∞ (padahal ℓ∞ tak separabel).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan ketidaktergantungan penyempurnaan antar-norma pada c₀₀</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19D adalah perbandingan ketidaktergantungan penyempurnaan antar-norma pada c₀₀ dalam kerangka kajian kasus penyempurnaan q → r dan c₀₀ → c₀ / ℓᵖ. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana himpunan dasar sama c₀₀ dapat memiliki penyempurnaan yang berbeda secara substansial ketika metriknya diubah.</p>
  <h4>Poin bahasan</h4><p>Inklusi berurutan c₀₀ ⊂ ℓ¹ ⊂ ℓ² ⊂ c₀ ⊂ ℓ∞; ketidaksetaraan seragam antar-norma d_1, d_2, d_∞ pada c₀₀. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>∀x ∈ c₀₀, ||x||_∞ ≤ ||x||_2 ≤ ||x||_1; tidak ada konstanta C &gt; 0 dengan ||x||_1 ≤ C ||x||_∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketidaksetaraan ekuivalensi pada vektor v_N = (1, 1, ..., 1, 0, ...) (N angka satu): ||v_N||_∞ = 1, ||v_N||_2 = √N, ||v_N||_1 = N. Karena rasio ||v_N||_1 / ||v_N||_∞ = N → ∞, metrik-metrik tersebut tidak ekuivalen seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x^{(n)} = (1, 1/2, ..., 1/n, 0, ...) di c₀₀ membentuk elemen ℓ² \ ℓ¹, sedangkan y^{(n)} = (1, 1/√2, ..., 1/√n, 0, ...) membentuk elemen c₀ \ ℓ². Latihan: berikan barisan di c₀₀ yang konvergen di ℓ³ namun divergen di ℓ².</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke ruang Orlicz atau ruang urutan berbobot.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan dampak nyata Bab 12E pada satu ruang vektor nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa karena c₀₀ punya satu struktur vektor, penyempurnaannya pun harus tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan pembenaman c₀₀ ke dalam analisis sinyal diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19E adalah penerapan pembenaman c₀₀ ke dalam analisis sinyal diskrit dalam kerangka kajian kasus penyempurnaan q → r dan c₀₀ → c₀ / ℓᵖ. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan kepadatan c₀₀ dalam c₀ dan ℓᵖ sebagai dasar teori pemrosesan dan kompresi sinyal digital berdurasi hingga.</p>
  <h4>Poin bahasan</h4><p>Sinyal hingga sebagai elemen c₀₀; energi sinyal dalam ℓ²; amplitudo puncak dalam c₀; kaitan galat kuadrat rata-rata dengan sifat Cauchy ekor. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>E(x) = ||x||_2^2 = Σ_{k=1}^∞ |x_k|^2; galat pemotongan energi = ||x - x^{(N)}||_2^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasikan sinyal diskrit berenergi hingga sebagai x ∈ ℓ². Pemotongan sinyal di waktu N menghasilkan elemen c₀₀ yang mendekati x dalam metrik ℓ² (energi) maupun d_∞ (puncak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal eksponensial teredam x_k = 0,9^k ∈ ℓ² memiliki total energi 0,81 / (1 - 0,81) ≈ 4,263. Pemotongan pada N = 20 menyisakan energi ekor 0,9^{42} / 0,19 ≈ 0,063 (sekitar 1,48% energi total). Latihan: hitung N minimum agar 99% energi tersimpan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kuantisasi bit maupun analisis spektral FFT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kasus teoritis Bab 19 dengan soal galat Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai absolut alih-alih kuadrat saat menghitung persentase energi sinyal di ℓ².</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kajian Kasus Penyempurnaan Ruang Fungsi (C[a,b], d₁) → L¹[a,b] dan Peta Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memaparkan penyempurnaan klasik ruang fungsi kontinu bermetrik integral d₁ menuju ruang Lebesgue L¹[a,b] (tingkat konseptual–struktural) dan memetakan transisi ke Buku 05 serta cabang lanjutan.</p>
  <details>
  <summary><h3>A. Mengapa (C[a, b], d₁) gagal lengkap melalui barisan tangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20A adalah mengapa (c[a, b], d₁) gagal lengkap melalui barisan tangga dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara eksplisit bahwa (C[a, b], d₁) tidak lengkap dengan membangun barisan fungsi kontinu yang mengaproksimasi fungsi tangga.</p>
  <h4>Poin bahasan</h4><p>Barisan fungsi kontinu f_n yang melandai linear pada [-1/n, 1/n] menuju fungsi tanda; bukti (f_n) Cauchy terhadap d₁; bukti tidak ada limit kontinu g ∈ C[-1, 1]. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d₁(f, g) = ∫_{-1}^1 |f(x) - g(x)| dx; f_n(x) = -1 (x ≤ -1/n), nx (-1/n ≤ x ≤ 1/n), 1 (x ≥ 1/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: untuk m &gt; n, |f_n(x) - f_m(x)| hanya tak nol pada (-1/n, 1/n) dan berbentuk dua segitiga siku-siku dengan luas total d₁(f_n, f_m) = 1/n - 1/m → 0, jadi Cauchy. Langkah 2: andaikan d₁(f_n, g) → 0 untuk suatu g ∈ C[-1, 1]. Maka ∫_{-1}^{-1/n} |g(x) + 1| dx → 0 dan ∫_{1/n}^1 |g(x) - 1| dx → 0, sehingga g(x) = -1 untuk x &lt; 0 dan g(x) = 1 untuk x &gt; 0 (mustahil karena g kontinu di 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 10 dan m = 20, d₁(f_{10}, f_{20}) = 1/10 - 1/20 = 0,05. Latihan: adaptasikan bukti ini untuk menunjukkan bahwa (C[0, 1], d₂) dengan metrik integral L² juga tidak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kekontinuan integral secara teknis mengikuti sifat dasar integral Riemann.</p>
  <h4>Keterkaitan</h4><p>Merangkum motivasi Bab 5 dan Bab 14D dalam satu pembuktian utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup menunjukkan f_n(x) → sgn(x) secara titik-demi-titik tanpa membuktikan ketidakmungkinan adanya g kontinu lain dengan d₁(f_n, g) → 0.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi penyempurnaan abstrak dari (C[a, b], d₁)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20B adalah konstruksi penyempurnaan abstrak dari (c[a, b], d₁) dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeskripsikan penyempurnaan (C[a, b], d₁) sebagai ruang kelas ekuivalensi barisan Cauchy fungsi kontinu menurut Bab 11.</p>
  <h4>Poin bahasan</h4><p>Pengamatan bahwa anggota penyempurnaan bukan lagi fungsi kontinu melainkan kelas ekuivalensi; kapan dua barisan berbeda mewakili objek limit yang sama. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Ĉ_1[a, b] = C(C[a, b], d₁) / ~; [(f_n)] = [(g_n)] ⇔ lim_{n→∞} ∫_a^b |f_n(x) - g_n(x)| dx = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langsung Teorema Penyempurnaan Bab 11. Identifikasi bahwa perubahan nilai suatu fungsi pada titik tunggal (misalnya lonjakan tinggi 1 pada lebar 1/n²) tidak mengubah kelas ekuivalensi dalam Ĉ_1[a, b] karena luas di bawah selisihnya menuju 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan tonjolan segitiga h_n(x) bertinggi 1 dan alas 2/n^2 memenuhi d₁(h_n, 0) = 1/n^2 → 0, sehingga [(h_n)] = [(0)] dalam penyempurnaan d₁. Latihan: buktikan barisan tonjolan bertinggi n dan alas 2/n^2 TIDAK mewakili kelas nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membangun teori ukuran Lebesgue σ-aljabar secara formal di buku ini.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung konstruksi abstrak Bab 11 ke analisis fungsi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua fungsi yang berbeda di beberapa titik pasti membentuk kelas berbeda pada metrik integral d₁.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan dengan ruang Lebesgue L¹[a, b] dan Teorema Fischer–Riesz</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20C adalah hubungan dengan ruang lebesgue l¹[a, b] dan teorema fischer–riesz dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana penyempurnaan abstrak (C[a, b], d₁) teridentifikasi secara isometrik dengan ruang fungsi terintegralkan Lebesgue L¹[a, b].</p>
  <h4>Poin bahasan</h4><p>Pengertian fungsi ekuivalen hampir di mana-mana (almost everywhere); kepadatan C[a, b] di L¹[a, b]; kelengkapan L¹[a, b] (Teorema Fischer–Riesz). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>L¹[a, b] = {f terukur : ∫_a^b |f| dμ &lt; ∞} / ~_{a.e.}; (C[a, b], d₁)^ ≅ (L¹[a, b], d₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berdasarkan daftar periksa Bab 17E, karena (1) L¹[a, b] ruang metrik lengkap (Fischer–Riesz), (2) inklusi C[a, b] ↪ L¹[a, b] isometri, dan (3) C[a, b] padat di L¹[a, b], ketunggalan (Bab 12B) menjamin keduanya isometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kelas fungsi Dirichlet 1_Q pada [0, 1] bernilai 0 hampir di mana-mana terhadap ukuran Lebesgue sehingga identik dengan kelas [(0)] di L¹[0, 1]. Latihan: jelaskan mengapa himpunan fungsi Riemann-terintegralkan R[a, b] masih belum lengkap terhadap d₁.</p>
  <h4>Batas Cakupan</h4><p>Teori ukuran Lebesgue lengkap dan pembuktian Fischer–Riesz menjadi cakupan cabang Analisis Real lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan makna analisis fungsional paling masyhur dari Teorema Penyempurnaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyempurnaan (C[a, b], d₁) hanyalah himpunan fungsi terintegralkan Riemann.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan tiga metrik klasik pada C[a, b]: d_∞, d_1, dan d_2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20D adalah perbandingan tiga metrik klasik pada c[a, b]: d_∞, d_1, dan d_2 dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan status kelengkapan, penyempurnaan, dan kekompakan/keterkaitan di antara d_∞, d_1, dan d_2 pada ruang C[a, b].</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan tiga metrik: C[a, b] lengkap pada d_∞ tetapi tak lengkap pada d_1 dan d_2; ketaksamaan d_1 ≤ (b-a) d_∞ dan d_2 ≤ √(b-a) d_∞. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1(f, g) ≤ (b - a) d_∞(f, g); d_2(f, g) ≤ √(b - a) d_∞(f, g); d_1(f, g) ≤ √(b - a) d_2(f, g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketaksamaan Cauchy–Schwarz untuk membuktikan d_1 ≤ √(b-a) d_2. Konsekuensinya setiap barisan Cauchy di d_∞ pasti Cauchy di d_2 dan d_1, tetapi arah sebaliknya gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 1], f_n(x) = x^n memenuhi d_∞(f_n, 0) = 1, d_2(f_n, 0) = 1/√(2n+1) → 0, dan d_1(f_n, 0) = 1/(n+1) → 0. Latihan: verifikasi semua ketaksamaan tiga metrik tersebut untuk f(x) = x dan g(x) = x^2 pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Generalisasi ke ruang Lᵖ untuk 1 &lt; p &lt; ∞ diserahkan ke Analisis Fungsional.</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir ruang fungsi dari Bab 4, 5, 14, 16, dan 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi d_2 menjamin konvergensi d_∞ atau konvergensi titik-demi-titik.</p>
  </details>
  <details>
  <summary><h3>E. Transisi ke Buku 05: Metrik Ekuivalen, Ruang Bagian, dan Ruang Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20E adalah transisi ke buku 05: metrik ekuivalen, ruang bagian, dan ruang euclidean dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan bagaimana konsep kelengkapan dan penyempurnaan dilanjutkan pada pembahasan ekuivalensi metrik, ruang bagian, dan ruang Euclidean di Buku 05.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kelengkapan terhadap ekuivalensi topologis vs seragam; posisi metrik standar pada R^n; penyiapan menuju studi topologi umum di rumpun berikutnya. Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterkaitan rumpun: Buku 01 (Jarak &amp; Bola) → Buku 02 (Terbuka &amp; Tertutup) → Buku 03 (Kontinuitas &amp; Barisan) → Buku 04 (Kelengkapan &amp; Penyempurnaan) → Buku 05 (Ekuivalensi &amp; R^n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang seluruh topik Buku 04 yang menyinggung metrik ekuivalen (Bab 1C, 9, 12E) sebagai pintu masuk terstruktur ke Buku 05, tempat ekuivalensi metrik dan struktur topologi R^n dikaji tanpa lagi terpusat pada barisan Cauchy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkum perbedaan tiga metrik pada R^2 (d_1, d_2, d_∞) yang semuanya ekuivalen secara seragam sehingga sama-sama lengkap dan sama-sama menghasilkan penyempurnaan diri sendiri. Latihan: susun tabel tiga kolom yang membedakan sifat yang diwariskan oleh homeomorfisme, isometri, dan ekuivalensi seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengambil alih pembahasan formal ekuivalensi metrik umum dan ruang Euclidean di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 04 dan menghubungkannya secara mulus ke Buku 05 dalam rumpun 01. Ruang Metrik.</p>
  <h4>Kesalahan umum</h4><p>Mengira setelah Buku 04 semua sifat metrik sudah menjadi sifat topologis penuh.</p>
  </details>
  <details>
  <summary><h3>F. Peta lanjutan menuju Teorema Titik Tetap Banach dan Ruang Banach</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 20F adalah peta lanjutan menuju teorema titik tetap banach dan ruang banach dalam kerangka kajian kasus penyempurnaan ruang fungsi (c[a,b], d₁) → l¹[a,b] dan peta lanjutan. Rujukan utama: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan kelengkapan ruang metrik Buku 04 ke cabang analisis lanjutan termasuk Teorema Titik Tetap Banach (Buku 20) dan teori ruang Banach/Hilbert.</p>
  <h4>Poin bahasan</h4><p>Prasyarat kelengkapan dalam pembuktian eksistensi dan ketunggalan titik tetap kontraktif; pengenalan singkat ruang Banach (ruang bernorma lengkap) dan Hilbert (ruang hasil kali dalam lengkap). Rujukan: Kreyszig (1978), ISBN 0-471-50731-8.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan kontraksi T: X → X pada ruang metrik lengkap X ⇒ ∃! x* ∈ X, T(x*) = x*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pembuktian Banach (Buku 20), iterasi Picard x_{n+1} = T(x_n) pertama-tama dibuktikan Cauchy (mirip Bab 16B), lalu kelengkapan X menjamin eksistensi limit x* = lim x_n. Di sini terlihat bahwa seluruh buku ini menyiapkan mesin pembuktian utama bagi persamaan diferensial (Picard–Lindelöf) dan analisis fungsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan persamaan x = cos(x)/2 pada R dengan iterasi x_0 = 0 (r ≤ 1/2), menghasilkan x_1 = 0,5, x_2 ≈ 0,4388, x_3 ≈ 0,4526, menuju titik tetap unik x* ≈ 0,45018. Latihan: periksa apakah fungsi T(x) = x + 1/x kontraktif pada [1, ∞).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap Teorema Titik Tetap Banach dan aplikasi persamaan integral/diferensial adalah cakupan Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan arah perkembangan keilmuan setelah Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mencari titik tetap kontraktif di ruang yang tidak lengkap (contoh: T(x) = x/2 pada (0, 1) kontraktif namun tanpa titik tetap).</p>
  </details>
</details>

<h2>Referensi dan Keterlacakan Sumber</h2>
<ol>
  <li>Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN 0-13-181629-2. Dipakai pada Bab 1, 6, 7, 8, 9, 13, dan 18.</li>
  <li>Kreyszig, E. (1978). <em>Introductory Functional Analysis with Applications</em>. John Wiley &amp; Sons. ISBN 0-471-50731-8. Dipakai pada Bab 4, 10, 11, 12, 15, 17, 19, dan 20.</li>
  <li>Rudin, W. (1976). <em>Principles of Mathematical Analysis</em> (ed. ke-3). McGraw-Hill. ISBN 0-07-054235-X. Dipakai pada Bab 2, 3, 14, dan 16.</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (ed. ke-2). Oxford University Press. ISBN 978-0-19-956308-1. Dipakai pada Bab 5 serta sebagai rujukan pendamping pada Bab 1, 4, 7, dan 11.</li>
</ol>
