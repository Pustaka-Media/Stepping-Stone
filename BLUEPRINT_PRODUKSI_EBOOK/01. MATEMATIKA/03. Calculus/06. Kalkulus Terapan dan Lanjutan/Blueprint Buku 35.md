<h1>Pengantar Persamaan Diferensial Biasa: Formulasi dan Model Dasar</h1>

<p><strong>Catatan:</strong> Batas: pengantar persamaan diferensial biasa orde satu - istilah dan orde, formulasi model, solusi eksponensial dan logistik, masalah nilai awal, persamaan linear dengan faktor pengintegral, pemeriksaan solusi, bidang arah, tinjauan keberadaan, solusi implisit, kasus khusus tanpa salah satu peubah, analisis dimensi, serta studi kasus; orde tinggi menjadi milik Buku 36, sistem menjadi milik Buku 37, dan metode lanjut beserta persamaan diferensial parsial menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membuka cara kerja dengan persamaan diferensial pada tingkat kalkulus. Rangkaiannya meliputi istilah dan orde persamaan, formulasi model dari masalah nyata, solusi eksponensial untuk pertumbuhan dan peluruhan, model logistik, masalah nilai awal, persamaan linear dan faktor pengintegral, pemeriksaan solusi, bidang arah dan pembacaan kualitatif, tinjauan keberadaan dan keunikan, model kimia, model fisika pendinginan dan gerak, solusi implisit, kasus khusus tanpa salah satu peubah, kesalahan umum, analisis dimensi, latihan terpadu, tinjauan peta metode, jembatan ke orde tinggi dan sistem, serta studi kasus formulasi lengkap.</p>

<details>
<summary><h2>Bab 1: Pengantar PDB: Konsep, Notasi, dan Orde Persamaan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan diferensial biasa orde satu. Persamaan diferensial parsial dan teori keberadaan yang formal tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial sebagai persamaan yang memuat turunan fungsi, lalu menata istilah yang dipakai sepanjang buku: orde, kelinearan, solusi umum, dan solusi khusus.</p>

  <details>
  <summary><h3>A. Apa yang membedakan PDB dari persamaan biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri persamaan diferensial dan membedakannya dari persamaan aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Adanya turunan</li>
    <li>Fungsi sebagai jawaban</li>
    <li>Bukan bilangan sebagai jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan diferensial biasa (PDB) adalah persamaan yang mengaitkan peubah bebas t (atau x), fungsi tak diketahui y(t), dan satu atau lebih turunan biasa dy/dt, d^2y/dt^2, ..., d^ny/dt^n. Solusi PDB adalah suatu fungsi y(t) yang terdiferensialkan dan memenuhi persamaan pada suatu selang I, bukan sekadar sebuah bilangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk umum implisit PDB orde-n: F(t, y, y', ..., y^(n)) = 0. Pemeriksaan: apakah ada turunan terhadap satu peubah bebas tunggal (PDB) atau lebih dari satu peubah bebas (PDP)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan aljabar y^2 - 4 = 0 berjawab bilangan y = +/-2, sedangkan PDB y' = 2x berjawab keluarga fungsi y(x) = x^2 + C pada (-infinity, infinity). Latihan: Tentukan apakah y(x) = e^(3x) adalah solusi dari PDB y' - 3y = 0 pada R. Kunci: y'(x) = 3 e^(3x), sehingga y' - 3y = 3e^(3x) - 3e^(3x) = 0; jadi y(x) = e^(3x) adalah solusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau turunan biasa terhadap satu peubah bebas; persamaan diferensial parsial (PDP) menjadi milik cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Rumpun 06 (Kalkulus Terapan dan Lanjutan) setelah aproksimasi deret Buku 31-34. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.1 Basics of Differential Equations; Boyce &amp; DiPrima (2012), §1.2-1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab persamaan diferensial dengan sebuah bilangan karena terbiasa pada persamaan aljabar.</p>

  </details>

  <details>
  <summary><h3>B. Notasi turunan yang dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah antara notasi aksen, notasi Leibniz, dan notasi dengan titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi y′</li>
    <li>Notasi dy/dx</li>
    <li>Notasi titik untuk waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga notasi turunan baku dalam PDB adalah notasi Leibniz (dy/dt, d^2y/dt^2) yang menampakkan peubah bebas, notasi Lagrange/aksen (y', y'') yang ringkas, dan notasi Newton (y-titik / dot) yang lazim dalam mekanika terhadap waktu t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dy/dx = y'(x); d^2y/dx^2 = y''(x); untuk turunan ke-n (n &gt;= 4) dipakai y^(n) atau d^ny/dx^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan hukum gerak d^2x/dt^2 + 4x = 0 dapat ditulis ringkas sebagai x'' + 4x = 0 atau x_ddot + 4x = 0, namun pada pemisahan peubah bentuk Leibniz dy/dx = 2xy langsung menunjukkan dx dan dy yang dipisahkan. Latihan: Ubah PDB x*(dy/dx) - 3y = x^2 ke notasi Lagrange (aksen) bila peubah bebasnya x. Kunci: x y' - 3y = x^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi operator D = d/dx hanya disinggung tanpa aljabar operator orde tinggi (Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi notasi di seluruh Buku 35. Sumber: Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi dalam satu perhitungan sehingga peubah bebasnya menjadi kabur.</p>

  </details>

  <details>
  <summary><h3>C. Orde dan derajat persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde suatu persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan tertinggi</li>
    <li>Orde satu dan orde dua</li>
    <li>Derajat sebagai pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde PDB adalah pangkat turunan tertinggi yang muncul dalam persamaan, sedangkan derajat (degree) adalah pangkat aljabar dari turunan tertinggi setelah persamaan dibebaskan dari bentuk akar/pecahan terhadap turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Orde = maks{k : y^(k) muncul dalam persamaan}; derajat = pangkat polinomial pada y^(orde).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan (y'')^3 + 2(y')^5 - y = e^x memiliki orde 2 (turunan tertinggi y'') dan derajat 3 (pangkat dari y''). Latihan: Tentukan orde dan derajat dari PDB y' + sqrt(y') = x^2. Kunci: Kuadratkan atau pindah ruas -&gt; (x^2 - y')^2 = y', tetap berorde 1 (turunan tertinggi y') dan berderajat 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku 35 memfokuskan pengerjaan pada PDB orde satu (orde dua ke atas dibahas di Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan klasifikasi awal sebelum memilih metode penyelesaian. Sumber: Boyce &amp; DiPrima (2012), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan orde dari pangkat tertinggi, bukan dari turunan tertinggi.</p>

  </details>

  <details>
  <summary><h3>D. Kelinearan persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah persamaan linear dan tak linear pada orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ + p(x)y = g(x)</li>
    <li>Pangkat satu pada y</li>
    <li>Larangan hasil kali y dan y′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PDB orde-n dikatakan linear apabila berbentuk a_n(x) y^(n) + ... + a_1(x) y' + a_0(x) y = g(x), yaitu y beserta seluruh turunannya hanya muncul berpangkat satu dan tidak dikalikan satu sama lain atau masuk ke fungsi nonlinear (sin y, e^y, y^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PDB linear orde satu: a_1(x) y' + a_0(x) y = g(x) atau bentuk baku y' + P(x) y = Q(x). Koefisien P(x), Q(x) boleh nonlinear dalam x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' + (sin x) y = x^2 adalah PDB linear (karena y dan y' linier), sedangkan y' + y^2 = x dan y*y' = 1 adalah PDB tak linear. Latihan: Tentukan apakah persamaan e^x y' + ln(x) y = cos(x) dan y' + cos(y) = x bersifat linear atau tak linear. Kunci: Persamaan pertama linear (koefisien hanya fungsi x); persamaan kedua tak linear karena memuat cos(y).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi linear/tak linear difokuskan pada orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penerapan metode faktor pengintegral di Bab 6. Sumber: Boyce &amp; DiPrima (2012), §1.3 &amp; §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut persamaan linear hanya karena fungsi x-nya sederhana, tanpa memeriksa pangkat y.</p>

  </details>

  <details>
  <summary><h3>E. Solusi umum, solusi khusus, dan solusi singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga jenis solusi persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta sembarang</li>
    <li>Penentuan oleh nilai awal</li>
    <li>Solusi yang tidak tercakup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum PDB orde satu memuat satu konstanta sembarang C (keluarga kurva 1-parameter); solusi khusus diperoleh dengan menetapkan nilai C dari syarat awal; solusi singular adalah solusi yang tidak dapat diperoleh dari pilihan konstanta C mana pun pada solusi umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi umum: y = Phi(x, C) (atau implisit G(x, y, C) = 0); solusi khusus: tetapkan C = C_0 dari y(x_0) = y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PDB y' = y^(1/2) memiliki solusi umum y = (x/2 + C)^2 (untuk x/2 + C &gt;= 0), solusi khusus dengan y(0) = 1 adalah y = (x/2 + 1)^2, dan solusi singular y(x) = 0 (tidak ada nilai C terhingga yang menghasilkan y = 0 untuk semua x). Latihan: Untuk y' = 2x y, solusi umumnya adalah y = C e^(x^2). Tentukan solusi khusus bila y(0) = 5. Kunci: 5 = C e^0 = C, sehingga solusi khususnya y = 5 e^(x^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi singular hanya dicatat sebagai fenomena pada persamaan tak linear tanpa teori selubung (envelope) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mendasari Bab 5 (Masalah Nilai Awal). Sumber: Strang &amp; Herman (2016), §4.1; Boyce &amp; DiPrima (2012), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut satu solusi khusus sebagai solusi umum karena tidak memuat konstanta.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Formulasi PDB dari Masalah Nyata</h2></summary>

<p><strong>Batas bab:</strong> Model yang dibahas dibatasi pada besaran yang berubah terhadap waktu dengan laju yang dapat ditulis sebagai fungsi besaran itu. Ketergantungan pada ruang tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini melatih langkah mengubah keterangan nyata menjadi persamaan diferensial: memilih peubah, menulis laju perubahan, lalu menetapkan nilai awal.</p>

  <details>
  <summary><h3>A. Langkah baku memformulasikan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti urutan langkah memformulasikan model PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Penulisan laju</li>
    <li>Nilai awal dan satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi model PDB mengubah deskripsi proses perubahan nyata menjadi persamaan laju: identifikasi peubah bebas dan tak bebas, nyatakan laju perubahan dy/dt sebagai selisih laju masuk dan laju keluar, tuliskan asumsi, dan periksa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dy/dt = (laju pertambahan) - (laju pengurangan), disertai kondisi awal y(t_0) = y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo tabungan S(t) dengan bunga kontinu r dan penarikan tetap W per tahun mengikuti model dS/dt = r S - W, S(0) = S_0. Latihan: Susun PDB untuk populasi ikan P(t) yang bertumbuh proporsional terhadap jumlah saat ini dengan laju k dan dipanen tetap H ekor per tahun. Kunci: dP/dt = k P - H, P(0) = P_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya model deterministik kontinu satu kompartemen; model diskret dan stokastik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok pemodelan Bab 2-4. Sumber: Boyce &amp; DiPrima (2012), §1.1 &amp; §2.3 Modeling with First-Order Equations.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan sebelum menetapkan satuan sehingga suku-sukunya tidak sepadan.</p>

  </details>

  <details>
  <summary><h3>B. Model tangki: laju masuk dan laju keluar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan model pencampuran pada tangki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju aliran masuk</li>
    <li>Konsentrasi keluar</li>
    <li>Volume yang berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model tangki (mixing problem) memodelkan jumlah zat terlarut Q(t) (gram atau kg) di dalam tangki bervolume V(t) dengan menyamakan dQ/dt terhadap laju massa masuk dikurangi laju massa keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dQ/dt = (c_masuk * r_masuk) - ([Q(t) / V(t)] * r_keluar), dengan V(t) = V_0 + (r_masuk - r_keluar) t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki berisi 100 L air murni (Q(0)=0) dialiri larutan garam 2 g/L dengan laju masuk 5 L/menit dan keluar 5 L/menit (V tetap 100 L). Maka dQ/dt = 2*5 - (Q/100)*5 = 10 - 0.05 Q. Latihan: Ubah model di atas jika laju keluar hanya 3 L/menit sehingga volume tangki bertambah. Kunci: V(t) = 100 + (5 - 3)t = 100 + 2t, sehingga dQ/dt = 10 - [3 / (100 + 2t)] Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pengadukan sempurna seketika (well-stirred tank).</p>
  <h4>Keterkaitan</h4>
  <p>Diselesaikan secara eksplisit memakai faktor pengintegral di Bab 6 Subbab E dan Bab 10. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi aliran masuk untuk laju keluar sehingga modelnya menjadi terlalu sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Memilih peubah yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih peubah yang membuat model paling sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah besaran atau selisih</li>
    <li>Peubah waktu</li>
    <li>Pengaruh pilihan pada bentuk persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih peubah tak bebas yang tepat (misalnya memilih massa zat Q(t) dalam gram daripada konsentrasi C(t) = Q(t)/V(t) saat volume berubah) membuat persamaan neraca laju jauh lebih sederhana dan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika V(t) berubah terhadap waktu, tuliskan neraca untuk kuantitas ekstensif Q(t), lalu hitung konsentrasi C(t) = Q(t)/V(t) di akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tangki volume berubah V(t) = 100 + 2t, menulis dQ/dt = 10 - 3 Q/(100+2t) langsung menghasilkan PDB linear orde satu, sedangkan mencoba langsung menulis dC/dt memaksa penggunaan aturan hasil bagi (Q/V)'. Latihan: Dalam model pendinginan benda, mengapa memilih selisih suhu u(t) = T(t) - T_lingkungan menyederhanakan dT/dt = -k(T - T_lingkungan)? Kunci: Karena du/dt = dT/dt, sehingga PDB langsung menjadi du/dt = -k u yang terpisahkan sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemilihan satu peubah skalar utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan pemodelan untuk Bab 10 dan Bab 11. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menyebutkan hubungannya dengan besaran asal sehingga hasilnya sulit ditafsirkan.</p>

  </details>

  <details>
  <summary><h3>D. Menyertakan asumsi secara tertulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan asumsi model secara terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi pengadukan</li>
    <li>Asumsi laju tetap</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap model PDB hanya berlaku di bawah asumsi penyederhanaan (pengadukan merata, suhu ruang konstan, daya dukung tetap, tanpa hambatan); asumsi wajib ditulis eksplisit untuk menetapkan batas validitas prediksi model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan daftar asumsi fisik/biologis di samping PDB serta batas domain (t &gt;= 0, Q &gt;= 0, V(t) &gt; 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model tangki V(t) = 100 - 2t hanya berlaku sampai tangki kosong di t = 50 menit (domain 0 &lt;= t &lt; 50), bukan untuk t -&gt; infinity. Latihan: Sebutkan dua asumsi utama pada model pertumbuhan eksponensial dP/dt = k P. Kunci: (1) Sumber daya/ruang tidak terbatas; (2) laju kelahiran dan kematian bersih konstan tanpa migrasi atau musiman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi statistik data empiris.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke model logistik di Bab 4. Sumber: Boyce &amp; DiPrima (2012), §1.1 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan asumsi lalu memakai hasil model di luar keadaan yang diandaikan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesesuaian satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesepadanan satuan pada kedua ruas model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan laju</li>
    <li>Satuan suku</li>
    <li>Penemuan kekeliruan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan kesesuaian satuan memastikan setiap suku pada ruas kiri dan ruas kanan PDB memiliki dimensi fisik yang identik (misalnya kg/menit atau C/detik) sebelum perhitungan dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>[dy/dt] = [y] / [t]; setiap suku di ruas kanan wajib berdimensi [y]/[t].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dQ/dt = 10 - 0.05 Q (Q dalam gram, t dalam menit): ruas kiri bersatuan g/menit; suku 10 = (2 g/L)*(5 L/menit) bersatuan g/menit; koefisien 0.05 = (5 L/menit)/(100 L) bersatuan 1/menit sehingga 0.05 Q bersatuan g/menit (sepadan!). Latihan: Tentukan satuan konstanta k pada persamaan dT/dt = -k(T - T_env) jika T dalam Kelvin dan t dalam detik. Kunci: [dT/dt] = K/s dan [T - T_env] = K, sehingga [k] = 1/s (s^-1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya cek kesepadanan satuan dasar; analisis tak berdimensi penuh dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan diperdalam menjadi analisis dimensi penuh pada Bab 15. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan karena angkanya tampak masuk akal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Solusi Eksponensial: Pertumbuhan dan Peluruhan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada laju sebanding dengan besaran, tanpa batas daya tampung. Model dengan batas itu dibahas pada Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan laju sebanding dengan besaran itu sendiri, lalu memakai penyelesaiannya pada pertumbuhan populasi, peluruhan zat radioaktif, dan bunga majemuk.</p>

  <details>
  <summary><h3>A. Menyelesaikan y′ = ky</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan laju sebanding besaran beserta nilai awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan peubah</li>
    <li>Konstanta integrasi</li>
    <li>Penentuan konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PDB pertumbuhan dan peluruhan eksponensial dy/dt = k y (k konstan) adalah persamaan terpisahkan paling dasar dengan solusi umum y(t) = y_0 e^(kt).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan peubah: dy/y = k dt (y != 0) -&gt; ln|y| = k t + C_1 -&gt; y(t) = C e^(kt), dengan C = y(0) = y_0 (termasuk kasus C = 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika y' = 0.04 y dan y(0) = 250, maka y(t) = 250 e^(0.04 t); pada t = 10, y(10) = 250 e^0.4 ≈ 372.96. Latihan: Selesaikan PDB dy/dt = -0.2 y dengan y(0) = 80 dan hitung y(5). Kunci: y(t) = 80 e^(-0.2 t); y(5) = 80 e^-1 ≈ 29.43.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tetapan laju k tetap terhadap waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik pemisahan peubah dari Kalkulus II. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.3 Separable Equations.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta integrasi setelah eksponensialkan sehingga bentuk jawabannya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Tetapan laju dan waktu ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tetapan laju dan menghitung waktu ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda tetapan laju</li>
    <li>Waktu ganda</li>
    <li>Hubungan dengan laju persen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k &gt; 0 (pertumbuhan eksponensial), waktu ganda (doubling time) T_d adalah selang waktu yang diperlukan agar kuantitas menjadi dua kali lipat; nilai T_d bergantung hanya pada k dan tidak bergantung pada nilai awal y_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>2 y_0 = y_0 e^(k T_d) =&gt; T_d = (ln 2) / k ≈ 0.69315 / k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koloni bakteri bertumbuh dengan laju k = 0.03 per menit memiliki waktu ganda T_d = (ln 2)/0.03 ≈ 23.10 menit. Latihan: Jika populasi berlipat ganda setiap 14 tahun, tentukan nilai tetapan laju k. Kunci: k = (ln 2) / 14 ≈ 0.04951 per tahun (4.95% per tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku selama pertumbuhan belum terhambat oleh daya dukung lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan waktu paruh pada Subbab C. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu ganda bergantung pada besaran awal, padahal tidak.</p>

  </details>

  <details>
  <summary><h3>C. Peluruhan radioaktif dan waktu paruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai waktu paruh untuk menentukan tetapan peluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu paruh</li>
    <li>Tetapan negatif</li>
    <li>Sisa setelah selang tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k &lt; 0 (peluruhan y' = -lambda y dengan lambda &gt; 0), waktu paruh (half-life) T_(1/2) adalah selang waktu hingga massa zat meluruh menjadi tepat setengah dari nilai awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>0.5 y_0 = y_0 e^(-lambda T_(1/2)) =&gt; T_(1/2) = (ln 2) / lambda; sehingga y(t) = y_0 * (1/2)^(t / T_(1/2)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karbon-14 memiliki T_(1/2) = 5730 tahun, sehingga lambda = (ln 2)/5730 ≈ 1.2097e-4 per tahun. Jika fosil menyisakan 25% C-14 awal, umurnya t = 2 * 5730 = 11.460 tahun. Latihan: Suatu isotop meluruh dari 40 gram menjadi 10 gram dalam 18 hari. Tentukan waktu paruhnya dan tetapan peluruhannya. Kunci: 40 -&gt; 20 -&gt; 10 adalah 2 kali paruh, jadi T_(1/2) = 18/2 = 9 hari; lambda = (ln 2)/9 ≈ 0.07702 per hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya peluruhan orde satu murni tanpa produksi isotop anak yang terakumulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar model reaksi kimia orde satu di Bab 10. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda positif pada tetapan peluruhan sehingga zatnya bertambah.</p>

  </details>

  <details>
  <summary><h3>D. Bunga majemuk kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bunga majemuk kontinu dengan persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju bunga</li>
    <li>Perbandingan dengan bunga tahunan</li>
    <li>Nilai setelah t tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bunga majemuk kontinu memodelkan pertumbuhan modal S(t) ketika bunga berlipat secara terus-menerus dengan suku bunga nominal tahunan r (dS/dt = r S), menjadi batas dari pemajemukan n kali per tahun saat n -&gt; infinity.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S(t) = S_0 e^(rt); hasil ini adalah limit lim_{n-&gt;infinity} S_0 (1 + r/n)^(nt).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modal Rp10.000.000 dengan bunga kontinu r = 6% = 0.06 per tahun setelah 5 tahun menjadi 10.000.000 * e^(0.30) ≈ Rp13.498.588. Latihan: Berapa tahun yang dibutuhkan agar modal berlipat tiga pada bunga majemuk kontinu r = 8% per tahun? Kunci: 3 = e^(0.08 t) =&gt; t = (ln 3)/0.08 ≈ 1.0986 / 0.08 ≈ 13.73 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan setoran/penarikan berkala (yang memunculkan suku tak homogen seperti di Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan PDB dengan aplikasi keuangan dasar. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus bunga tahunan untuk kasus kontinu sehingga hasilnya sedikit terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa jawaban model eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban model eksponensial dengan turunan dan nilai awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke persamaan</li>
    <li>Pemeriksaan nilai awal</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan jawaban model eksponensial memverifikasi bahwa (1) nilai di t = 0 cocok dengan y_0, (2) tanda k sesuai arah naik/turun yang diharapkan, dan (3) hasil pada t tertentu konsisten dengan aturan kelipatan T_d atau T_(1/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek y(0) = y_0, cek y'(t) = k y(t), dan cek batas logis (untuk peluruhan, 0 &lt; y(t) &lt;= y_0 untuk t &gt;= 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika waktu paruh zat adalah 6 jam dan pada t = 12 jam hitungan menghasilkan 30% sisa, pemeriksaan cepat langsung menolak hasil itu karena 12 jam = 2 kali paruh seharusnya menyisakan 25%. Latihan: Seorang siswa memperoleh model y(t) = 100 e^(0.2t) untuk zat radioaktif yang meluruh. Apa kesalahan mendasarnya? Kunci: Tanda eksponen positif (+0.2) membuat zat bertumbuh tak terbatas alih-alih meluruh (seharusnya -0.2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk model eksponensial homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menyiapkan model terbatas Bab 4. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa nilai awal saja tanpa memeriksa apakah persamaannya dipenuhi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model Pertumbuhan Logistik dan Keterbatasan Lingkungan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dengan daya tampung tetap. Daya tampung yang berubah terhadap waktu tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan model pertumbuhan yang dibatasi daya tampung lingkungan, menyelesaikan persamaannya, dan menafsirkan bentuk kurva S yang dihasilkan.</p>

  <details>
  <summary><h3>A. Mengapa pertumbuhan eksponensial tidak bertahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa model eksponensial perlu dibatasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan tanpa batas</li>
    <li>Keterbatasan sumber daya</li>
    <li>Perbandingan dengan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan eksponensial y = y_0 e^(kt) (k &gt; 0) menghasilkan populasi menuju takhingga saat t -&gt; infinity, yang mustahil secara fisik akibat keterbatasan sumber daya, ruang, atau daya dukung lingkungan K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti laju relatif konstan (1/P)(dP/dt) = r menjadi laju relatif menurun linear terhadap P: (1/P)(dP/dt) = r*(1 - P/K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Populasi ragi dalam cawan berkapasitas K = 1000 sel tumbuh hampir eksponensial saat P = 10 (faktor 1 - 10/1000 = 0.99), tetapi melambat drastis saat P = 950 (faktor 0.05). Latihan: Hitung laju relatif (1/P)(dP/dt) pada P = 200 dan P = 800 jika r = 0.5 dan K = 1000. Kunci: Pada P = 200: 0.5*(1 - 0.2) = 0.40; pada P = 800: 0.5*(1 - 0.8) = 0.10.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya motivasi model logistik deterministik tunggal (tanpa pemangsa atau efek tunda).</p>
  <h4>Keterkaitan</h4>
  <p>Memperbaiki model Bab 3 agar realistis pada t besar. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.4 The Logistic Equation.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model eksponensial untuk jangka panjang lalu menyimpulkan populasinya tak terbatas.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk persamaan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan logistik dan menjelaskan arti tiap faktornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapan laju</li>
    <li>Daya tampung K</li>
    <li>Faktor (1 − y/K)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan diferensial logistik (Verhulst) berbunyi dP/dt = r P (1 - P/K), dengan r &gt; 0 laju pertumbuhan intrinsik dan K &gt; 0 daya dukung lingkungan (carrying capacity).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dP/dt = r P (1 - P/K), memiliki dua solusi keseimbangan konstan: P = 0 (tak stabil) dan P = K (stabil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dP/dt = 0.4 P (1 - P/500), r = 0.4 dan daya dukung K = 500; jika P(0) = 600 &gt; K, maka dP/dt &lt; 0 sehingga populasi turun menuju 500. Latihan: Tulis persamaan logistik untuk populasi dengan laju intrinsik r = 0.25 per tahun dan daya dukung K = 2000, lalu tentukan tanda dP/dt saat P = 1500 dan P = 2500. Kunci: dP/dt = 0.25 P (1 - P/2000); pada P = 1500 bertanda positif (+93.75), pada P = 2500 bertanda negatif (-156.25).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model logistik dengan pemanenan (Allee effect atau harvesting).</p>
  <h4>Keterkaitan</h4>
  <p>Mengenalkan istilah keseimbangan yang diperluas di Bab 8 Subbab D. Sumber: Strang &amp; Herman (2016), §4.4; Boyce &amp; DiPrima (2012), §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan K di pembilang sehingga faktor pembatasnya berbalik arah.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan logistik dengan pemisahan peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian pecahan</li>
    <li>Konstanta dari nilai awal</li>
    <li>Bentuk akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan logistik adalah PDB terpisahkan yang diselesaikan dengan memecah 1 / [P(1 - P/K)] = 1/P + (1/K)/(1 - P/K) menggunakan pecahan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P(t) = K / (1 + A e^(-rt)), dengan A = (K - P_0) / P_0 untuk P_0 != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dP/dt = 0.2 P (1 - P/100) dengan P(0) = 20: A = (100 - 20)/20 = 4, sehingga P(t) = 100 / (1 + 4 e^(-0.2 t)). Pada t = 10, P(10) = 100 / (1 + 4 e^-2) ≈ 64.88. Latihan: Tentukan rumus eksplisit P(t) untuk dP/dt = 0.5 P (1 - P/1000) dengan P(0) = 200, dan hitung P(0) serta lim_{t-&gt;infinity} P(t). Kunci: A = (1000 - 200)/200 = 4, P(t) = 1000 / (1 + 4 e^(-0.5 t)); P(0) = 200 dan limit saat t -&gt; infinity adalah 1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kondisi awal P_0 &gt; 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pecahan parsial terpadu dalam pemisahan peubah. Sumber: Strang &amp; Herman (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menentukan konstanta dari nilai awal sehingga kurvanya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan kurva S dan titik belok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bentuk kurva logistik beserta titik beloknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan awal cepat</li>
    <li>Titik belok di K/2</li>
    <li>Pendataran menuju K</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; P_0 &lt; K/2, kurva logistik berbentuk huruf S (sigmoid): cekung ke atas pada P &lt; K/2, mencapai laju pertumbuhan dP/dt maksimum di titik belok P = K/2 (dengan laju maksimum r K / 4), lalu cekung ke bawah mendekati asimtot K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d^2P/dt^2 = r^2 P (1 - P/K)(1 - 2P/K); titik belok tepat terjadi di P = K/2 pada waktu t_belok = (ln A)/r (bila P_0 &lt; K/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk P(t) = 100 / (1 + 4 e^(-0.2 t)), titik belok P = 50 tercapai saat 4 e^(-0.2 t) = 1 =&gt; t = (ln 4)/0.2 ≈ 6.93 tahun, dengan laju pertumbuhan puncak 0.2*100/4 = 5 per tahun. Latihan: Tentukan waktu t saat populasi P(t) = 1000 / (1 + 9 e^(-0.3 t)) mencapai laju pertumbuhan paling cepat. Kunci: P = K/2 = 500 terjadi saat 9 e^(-0.3 t) = 1 =&gt; t = (ln 9)/0.3 ≈ 7.324 satuan waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas titik belok jika P_0 &gt;= K/2 (kurva langsung cekung ke bawah menuju K atau cekung ke atas turun dari atas K).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kalkulus turunan kedua dengan dinamika populasi. Sumber: Strang &amp; Herman (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju terbesar terjadi di awal, padahal terjadi di K/2.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan model eksponensial dan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua model pada data yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jangka pendek</li>
    <li>Perbedaan jangka panjang</li>
    <li>Pemilihan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada t kecil saat P &lt;&lt; K, model logistik hampir berimpit dengan pertumbuhan eksponensial P_0 e^(rt), tetapi menyimpang drastis pada t sedang dan besar karena adanya batas asimtotik K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat P/K &lt;&lt; 1, (1 - P/K) ≈ 1 sehingga dP/dt ≈ r P; selisih kedua model membesar cepat begitu P melewati 0.1 K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan r = 0.2, P_0 = 20, K = 100 pada t = 1: eksponensial memberi 20 e^0.2 ≈ 24.43, logistik memberi 100/(1 + 4 e^-0.2) ≈ 23.40 (selisih ~4%). Pada t = 15, eksponensial meledak ke 401.7 sedangkan logistik tertahan di 83.4! Latihan: Jika P_0 = 10 dan K = 1000 dengan r = 0.1, pada t = 1 bandingkan nilai model eksponensial dengan model logistik (e^0.1 ≈ 1.1052, e^-0.1 ≈ 0.9048). Kunci: Eksponensial = 11.052; Logistik = 1000 / (1 + 99*0.9048) ≈ 11.040 (hampir identik saat P &lt;&lt; K!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan terbatas pada satu pasangan (r, P_0).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar pembahasan Masalah Nilai Awal Bab 5. Sumber: Strang &amp; Herman (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model logistik untuk data jangka pendek lalu menyimpulkan pertumbuhannya sudah terbatas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Masalah Nilai Awal dan Penentuan Konstanta</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan orde satu sehingga hanya ada satu konstanta yang perlu ditentukan. Syarat awal berupa nilai turunan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini membahas cara memilih satu solusi dari keluarga solusi melalui syarat awal, termasuk akibat syarat yang mustahil dan syarat yang memberi lebih dari satu jawaban.</p>

  <details>
  <summary><h3>A. Bentuk masalah nilai awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah nilai awal secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dan syarat</li>
    <li>Titik awal</li>
    <li>Selang berlakunya jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal (MNA / Initial Value Problem) untuk PDB orde satu terdiri atas satu persamaan y' = f(t, y) bersama satu syarat awal y(t_0) = y_0 yang menentukan satu kurva solusi unik yang melewati titik (t_0, y_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>MNA orde satu: y' = f(t, y), y(t_0) = y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 3x^2 y dengan y(0) = 2 adalah MNA orde satu yang mengikat satu kurva y = 2 e^(x^3) dari keluarga takhingga y = C e^(x^3). Latihan: Nyatakan apakah sistem {y'' + y = 0, y(0) = 1} sudah merupakan MNA lengkap untuk PDB orde dua. Kunci: Belum lengkap, karena PDB orde dua memerlukan dua syarat (misalnya y(0) = 1 dan y'(0) = 0); MNA satu syarat khusus untuk orde satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya MNA orde satu dengan syarat di satu titik t_0 (masalah nilai batas dua titik berada di cabang lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan syarat awal yang sudah dipakai di Bab 3-4 dan mendasari Bab 9. Sumber: Boyce &amp; DiPrima (2012), §1.2-1.3; Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan syarat awal tanpa menyebut titiknya sehingga konstanta tidak dapat ditentukan.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan konstanta dari syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konstanta solusi umum dengan mensubstitusikan syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t₀</li>
    <li>Penyelesaian konstanta</li>
    <li>Penulisan jawaban akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menentukan konstanta C dilakukan dengan menyubstitusikan t = t_0 dan y = y_0 ke solusi umum (baik bentuk eksplisit maupun implisit) setelah seluruh integrasi selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari solusi umum Phi(t, y, C) = 0. 2. Substitusi (t_0, y_0) untuk menyelesaikan C. 3. Tulis ulang solusi khusus dengan C tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = -x/y dengan y(0) = 3: pemisahan peubah memberi x^2 + y^2 = C. Substitusi (0, 3) -&gt; 0 + 9 = C, sehingga y = +sqrt(9 - x^2) (diambil akar positif karena y(0) = 3 &gt; 0). Latihan: Tentukan solusi khusus dari y' = (2x)/(y + 1) yang memenuhi y(0) = 1 (solusi umum: y^2 + 2y = 2x^2 + C). Kunci: 1^2 + 2(1) = 0 + C =&gt; C = 3; jadi (y + 1)^2 = 2x^2 + 4, dan karena y(0)+1 = 2 &gt; 0, maka y = -1 + sqrt(2x^2 + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu konstanta C untuk PDB orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah rutin yang diulang di Bab 6 dan Bab 12. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan syarat awal ke turunan, bukan ke fungsi solusinya.</p>

  </details>

  <details>
  <summary><h3>C. Syarat awal yang mustahil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali syarat awal yang tidak dapat dipenuhi solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian yang bertentangan</li>
    <li>Pembagian oleh nol</li>
    <li>Kesimpulan tidak ada solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal (t_0, y_0) menjadi mustahil atau tidak valid apabila titik tersebut berada di luar domain fungsi f(t, y), menyebabkan pembagian oleh nol pada y' = f(t, y), atau tidak ada nilai C yang dapat memenuhinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa domain f(t, y) di sekitar (t_0, y_0) sebelum menyelesaikannya; waspadai titik singularitas seperti t_0 = 0 pada t y' + y = 1 atau y_0 = 0 pada y' = x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x y' = 2y (solusi umum y = C x^2), syarat awal y(0) = 3 mustahil dipenuhi karena pada x = 0 setiap anggota C*(0)^2 = 0 != 3! Sebaliknya y(0) = 0 dipenuhi oleh takhingga banyaknya nilai C. Latihan: Mengapa MNA y' = 1/(y - 2) dengan y(0) = 2 bermasalah pada bentuk standar y' = f(x, y)? Kunci: Ruas kanan 1/(y - 2) tak terdefinisi di y = 2 (namun jika ditulis (y - 2) dy = dx, solusi berbentuk (y - 2)^2 = 2x yang vertikal di x = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori Frobenius di sekitar titik singular reguler (cakupan Buku 36+).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teorema keberadaan dan keunikan di Bab 9. Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan nilai konstanta yang tidak ada agar syaratnya terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Syarat awal pada persamaan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi tak linear dan memperhatikan cabangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang solusi</li>
    <li>Tanda akar</li>
    <li>Pemilihan cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PDB tak linear, solusi dapat meledak ke takhingga dalam waktu terhingga (finite-time blow-up) yang letaknya bergantung langsung pada nilai awal y_0, atau bercabang apabila syarat keunikan gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk y' = y^2 dengan y(0) = y_0 &gt; 0, solusi y(t) = y_0 / (1 - y_0 t) meledak di t* = 1 / y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = y^2: jika y(0) = 1, solusi y = 1/(1 - t) hanya berlaku sampai t &lt; 1; jika y(0) = 10, ledakan terjadi lebih cepat di t = 0.1! Ini sangat berbeda dengan PDB linear yang tidak meledak selama koefisiennya kontinu. Latihan: Tentukan waktu ledakan t* untuk y' = 2 y^2 dengan syarat awal y(0) = 5. Kunci: Pisahkan peubah: -1/y = 2t + C; y(0) = 5 -&gt; C = -1/5, sehingga y(t) = 1 / (1/5 - 2t) = 5 / (1 - 10t), meledak di t* = 0.1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau fenomena ledakan pada contoh tak linear sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Subbab E dan Bab 9 Subbab B-C. Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai solusi di luar selang berlakunya sehingga nilainya meloncat tak berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Selang berlakunya jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang tempat jawaban masalah nilai awal berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik singular</li>
    <li>Batas selang</li>
    <li>Pemeriksaan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang berlaku (interval of validity) solusi MNA adalah selang terbuka terbesar (a, b) yang memuat titik awal t_0 di mana fungsi solusi y(t) kontinu, terdiferensialkan, dan memenuhi PDB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan seluruh titik diskontinuitas/singularitas solusi khusus (akar negatif, pembagi nol, asimtot), lalu ambil satu selang terbuka terhubung yang mengandung t_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = -x/y dengan y(0) = 3, solusi y = sqrt(9 - x^2) hanya memiliki selang berlaku (-3, 3) (bukan [-3, 3] karena turunan y' -&gt; +/-infinity di x = +/-3). Untuk y' = 1/(x - 2) dengan y(0) = 1, solusi y = ln|x - 2| + 1 - ln 2 memiliki selang berlaku (-infinity, 2) karena x = 0 berada di sebelah kiri asimtot x = 2. Latihan: Tentukan selang berlaku untuk solusi MNA y' = y^2 dengan y(1) = -1. Kunci: y(x) = -1 / x (karena y(1) = -1); diskontinuitas di x = 0, dan karena x_0 = 1 &gt; 0, selang berlakunya adalah (0, infinity).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu selang terbuka terhubung di sekitar t_0.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menjadi butir pemeriksaan wajib di Bab 7 serta Bab 14E. Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jawaban berlaku untuk semua t padahal ada titik singular.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: PDB Linear Orde Satu dan Faktor Persekutuan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan linear berbentuk y′ + p(t)y = g(t) dengan p dan g kontinu. Persamaan Bernoulli dan substitusi lain tidak dibahas di buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan linear orde satu dengan faktor pengintegral, yaitu pengali yang membuat ruas kiri menjadi turunan hasil kali.</p>

  <details>
  <summary><h3>A. Bentuk baku persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata persamaan linear ke bentuk baku yang siap diselesaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien satu pada y′</li>
    <li>Fungsi p dan g</li>
    <li>Pembagian koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku PDB linear orde satu adalah dy/dx + P(x) y = Q(x), diperoleh dengan membagi seluruh suku oleh koefisien di depan dy/dx (dengan syarat koefisien itu tak nol pada selang kerja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari a_1(x) y' + a_0(x) y = g(x) -&gt; y' + P(x) y = Q(x), di mana P(x) = a_0(x)/a_1(x) dan Q(x) = g(x)/a_1(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah x y' + 2y = 4x^2 (x &gt; 0) ke bentuk baku memberi y' + (2/x) y = 4x, sehingga P(x) = 2/x dan Q(x) = 4x. Latihan: Tulis bentuk baku PDB (x^2 + 1) y' - 2x y = x^2 + 1 dan identifikasi P(x) serta Q(x). Kunci: y' - [2x/(x^2 + 1)] y = 1, dengan P(x) = -2x/(x^2 + 1) dan Q(x) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk PDB linear orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai teknik faktor pengintegral Bab 6. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.5 First-Order Linear Equations; Boyce &amp; DiPrima (2012), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan yang belum berbentuk baku sehingga p(t) yang dibaca keliru.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun faktor pengintegral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun faktor pengintegral dari fungsi p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksponensial</li>
    <li>Integral p tanpa konstanta</li>
    <li>Penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengintegral (integrating factor) mu(x) adalah fungsi pengali tak nol yang membuat ruas kiri mu(x) y' + mu(x) P(x) y tepat sama dengan turunan hasil kali d/dx [mu(x) y].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>mu'(x) = mu(x) P(x) =&gt; mu(x) = exp(integral P(x) dx) (ambil konstanta integrasi = 0 karena cukup satu faktor pengintegral).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' + (2/x) y = 4x (x &gt; 0), mu(x) = exp(integral (2/x) dx) = exp(2 ln x) = x^2. Latihan: Tentukan faktor pengintegral mu(x) untuk PDB y' - 3y = e^(2x) dan untuk y' + (tan x) y = cos^2(x) pada (-pi/2, pi/2). Kunci: (1) mu(x) = e^(-3x); (2) integral tan(x) dx = -ln|cos x| = ln(sec x), sehingga mu(x) = sec(x).</p>
  <h4>Batas Cakupan</h4>
  <p>P(x) harus kontinu pada selang kerja agar integral P(x) terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada Subbab C-D. Sumber: Strang &amp; Herman (2016), §4.5; Boyce &amp; DiPrima (2012), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta integrasi pada faktor sehingga persamaan menjadi berbelit tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>C. Mengalikan dan mengenali turunan hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ruas kiri menjadi turunan hasil kali setelah dikalikan faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian seluruh persamaan</li>
    <li>Pengenalan hasil kali</li>
    <li>Pemeriksaan langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah mengalikan kedua ruas bentuk baku dengan mu(x), ruas kiri mu(x) y' + mu(x) P(x) y dikemas menjadi turunan tunggal d/dx [mu(x) y] = mu(x) Q(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>mu(x) y' + mu(x) P(x) y = mu(x) Q(x) =&gt; (d/dx)[mu(x) y] = mu(x) Q(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengalikan y' + (2/x) y = 4x dengan mu(x) = x^2 memberi x^2 y' + 2x y = 4x^3, yang langsung dikenali sebagai d/dx(x^2 y) = 4x^3. Latihan: Tulis bentuk turunan hasil kali untuk PDB y' - (1/x) y = x^2 (x &gt; 0) setelah dikalikan mu(x) = 1/x. Kunci: d/dx[(1/x) y] = (1/x)*x^2 = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan pernah mengalikan hanya ruas kiri dengan mu(x) dan melupakan ruas kanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti mekanisme metode faktor pengintegral. Sumber: Strang &amp; Herman (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya ruas kiri sehingga persamaan tidak lagi setara.</p>

  </details>

  <details>
  <summary><h3>D. Mengintegralkan dan menentukan konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan linear sampai bentuk akhir dan menentukan konstantanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi kedua ruas</li>
    <li>Pembagian dengan faktor</li>
    <li>Penerapan syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengintegralkan kedua ruas terhadap x menghasilkan mu(x) y = integral mu(x) Q(x) dx + C; membagi dengan mu(x) memberi solusi umum eksplisit y(x), lalu C ditentukan bila syarat awal diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y(x) = [1 / mu(x)] * [integral mu(x) Q(x) dx + C].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan d/dx(x^2 y) = 4x^3 dengan syarat y(1) = 3: x^2 y = x^4 + C =&gt; y = x^2 + C/x^2; syarat y(1) = 3 memberi 1 + C = 3 =&gt; C = 2, jadi y(x) = x^2 + 2/x^2 (x &gt; 0). Latihan: Selesaikan MNA y' - 3y = e^(2x) dengan y(0) = 1. Kunci: mu(x) = e^(-3x); d/dx(e^(-3x) y) = e^(-x) =&gt; e^(-3x) y = -e^(-x) + C =&gt; y = -e^(2x) + C e^(3x). Dengan y(0) = 1: -1 + C = 1 =&gt; C = 2, jadi y(x) = 2 e^(3x) - e^(2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila integral mu(x) Q(x) dx non-elementer, jawaban dibiarkan berbentuk integral tentu dari x_0 sampai x.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada masalah tangki nyata di Subbab E. Sumber: Strang &amp; Herman (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor pengintegral sehingga konstanta larut dalam eksponensial.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan faktor pengintegral pada model tangki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai faktor pengintegral pada model pencampuran dengan volume berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume berubah</li>
    <li>Faktor bergantung waktu</li>
    <li>Hasil dan tafsirannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model tangki dengan konsentrasi masuk atau volume berubah menghasilkan PDB linear y' + P(t) y = Q(t) yang tidak terpisahkan, sehingga faktor pengintegral menjadi alat penyelesaian utamanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dQ/dt + [r_keluar / V(t)] Q = c_masuk * r_masuk: mu(t) = exp(integral [r_keluar / V(t)] dt).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki V = 100 L (r_masuk = r_keluar = 5 L/menit, c_masuk = 2 g/L, Q(0) = 0): dQ/dt + 0.05 Q = 10. Faktor pengintegral mu(t) = e^(0.05 t) memberi e^(0.05 t) Q = 200 e^(0.05 t) + C; Q(0) = 0 -&gt; C = -200, sehingga Q(t) = 200(1 - e^(-0.05 t)) gram. Latihan: Dengan data sama, berapa menit hingga jumlah garam mencapai 100 gram (setengah dari kapasitas tunak 200 g)? Kunci: 100 = 200(1 - e^(-0.05 t)) =&gt; e^(-0.05 t) = 0.5 =&gt; t = (ln 2)/0.05 ≈ 13.86 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu tangki tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan model tangki Bab 2 Subbab B dan berlanjut ke Bab 10. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai volume tetap padahal laju masuk dan keluar berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan dengan pemisahan peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara pemisahan peubah dan faktor pengintegral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terpisah</li>
    <li>Persamaan linear</li>
    <li>Pilihan yang lebih singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila P(x) dan Q(x) keduanya konstan atau Q(x) = 0, PDB linear juga dapat diselesaikan dengan pemisahan peubah; namun bila P(x) dan Q(x) keduanya fungsi x tak nol (seperti y' + 2y = e^x), pemisahan peubah gagal dan hanya faktor pengintegral yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: jika y' + P(x)y = Q(x) dapat ditulis y' = f(x) g(y), boleh pilih pemisahan peubah atau faktor pengintegral; jika tidak, wajib faktor pengintegral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' + 2y = 6, baik pemisahan peubah dy/(6 - 2y) = dx maupun mu(x) = e^(2x) menghasilkan y = 3 + C e^(-2x); tetapi untuk y' + 2y = sin(x), pemisahan peubah mustahil dan mu(x) = e^(2x) wajib dipakai. Latihan: Tentukan apakah y' + (1/x) y = cos(x) dapat dipisahkan peubahnya, dan sebutkan metode yang tepat. Kunci: Tidak dapat dipisahkan (karena (cos x - y/x) bukan hasil kali f(x) g(y)); wajib memakai faktor pengintegral mu(x) = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan dua metode inti PDB orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menjadi bagian peta metode Bab 17. Sumber: Boyce &amp; DiPrima (2012), §2.1-2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemisahan peubah pada persamaan linear yang tidak terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keselarasan dan Pemeriksaan Solusi PDB</h2></summary>

<p><strong>Batas bab:</strong> Pemeriksaan bersifat aljabar dan kualitatif. Pembuktian keberadaan solusi tidak dibahas; yang dilatih adalah memastikan jawaban yang diperoleh benar.</p>

<p><strong>Catatan:</strong> Bab ini melatih pemeriksaan jawaban persamaan diferensial lewat substitusi, pemeriksaan nilai awal, dan pemeriksaan perilaku jawaban terhadap model yang diwakilinya.</p>

  <details>
  <summary><h3>A. Memeriksa dengan substitusi langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa solusi dengan mensubstitusikannya ke persamaan asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan jawaban</li>
    <li>Substitusi</li>
    <li>Penyederhanaan sampai identitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi langsung menguji calon solusi y(x) dengan menghitung turunan y'(x) lalu menyubstitusikan y dan y' ke ruas kiri dan ruas kanan PDB secara terpisah untuk memastikan keduanya identik di seluruh selang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung RK = ruas_kiri(x, y(x), y'(x)) dan RKa = ruas_kanan(x, y(x), y'(x)); valid jika RK - RKa = 0 secara aljabar untuk semua x in I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji y(x) = 2 e^(3x) - e^(2x) pada y' - 3y = e^(2x): y'(x) = 6 e^(3x) - 2 e^(2x), sehingga RK = (6 e^(3x) - 2 e^(2x)) - 3(2 e^(3x) - e^(2x)) = +e^(2x) = RKa (terbukti!). Latihan: Periksa dengan substitusi langsung apakah y(x) = x^2 + 3/x adalah solusi dari x y' + y = 3x^2 pada (0, infinity). Kunci: y' = 2x - 3/x^2; RK = x(2x - 3/x^2) + (x^2 + 3/x) = 2x^2 - 3/x + x^2 + 3/x = 3x^2 = RKa (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk solusi eksplisit; pemeriksaan solusi implisit dibahas di Bab 12 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai bab pemeriksaan solusi Bab 7. Sumber: Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban benar karena bentuknya mirip contoh, tanpa mensubstitusikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa pemenuhan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah jawaban memenuhi syarat awal yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik awal</li>
    <li>Kesesuaian nilai</li>
    <li>Pemeriksaan konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan syarat awal mengonfirmasi bahwa solusi khusus memenuhi tepat y(t_0) = y_0 (bukan nilai lain akibat salah tanda atau lupa membagi dengan mu(t_0)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi y(t_0) dari rumus akhir dan cocokkan dengan nilai target y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y(x) = x^2 + 2/x^2 dengan syarat awal y(1) = 3, substitusi x = 1 memberi 1 + 2 = 3 (cocok). Latihan: Seorang mahasiswa mendapat solusi y(x) = 3 e^(-2x) + 4 untuk MNA y' + 2y = 8 dengan y(0) = 5. Apakah syarat awalnya terpenuhi? Kunci: Tidak, karena y(0) = 3(1) + 4 = 7 != 5 (seharusnya y = e^(-2x) + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu syarat awal orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi substitusi langsung Subbab A. Sumber: Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa syarat awal dengan memasukkan nilai y, bukan nilai t.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa keselarasan dengan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah jawaban selaras dengan perilaku yang diharapkan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah perubahan</li>
    <li>Nilai keseimbangan</li>
    <li>Kewajaran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan keselarasan model (sanity check) membandingkan perilaku kualitatif solusi (tanda, asimtot saat t -&gt; infinity, kemonotonan, dan keterbatasan) dengan konteks nyata masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) lim_{t-&gt;infinity} y(t) masuk akal secara fisis? (2) apakah kuantitas positif seperti massa/populasi/suhu mutlak tetap positif?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tangki garam Bab 6E dengan aliran masuk 2 g/L, konsentrasi Q(t)/100 = 2(1 - e^(-0.05t)) naik monoton dari 0 menuju 2 g/L saat t -&gt; infinity; jika hasilnya menuju 200 g/L atau negatif, model pasti salah. Latihan: Model pendinginan kopi 85 C di ruang 25 C menghasilkan T(t) = 25 - 60 e^(-0.1t). Apakah hasil ini selaras dengan fisika? Kunci: Tidak selaras, karena T(0) = 25 - 60 = -35 C dan suhu justru naik ke 25 C (tanda konstanta salah, seharusnya 25 + 60 e^(-0.1t)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kualitatif batas fisis tanpa pengujian eksperimental.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan verifikasi solusi. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban yang menurun padahal modelnya meramalkan kenaikan.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan kekeliruan dari gejala pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jenis kekeliruan dari gejala yang muncul saat pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tanda</li>
    <li>Gejala konstanta</li>
    <li>Gejala faktor pengintegral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gejala kegagalan pemeriksaan langsung menunjuk ke jenis kesalahan spesifik: syarat awal gagal -&gt; salah hitung C atau lupa dibagi mu(x); suku homogen cocok tetapi ruas kanan meleset -&gt; salah integral mu*Q; kedua suku meleset -&gt; salah tanda pada mu(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel diagnosis: (1) y(t_0) != y_0 -&gt; cek C dan pembagian mu; (2) RK = c*Q(x) (c != 1) -&gt; cek integral Q*mu; (3) koefisien y tidak saling hapus -&gt; cek tanda P(x) di mu(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji y = e^(3x) + e^(-2x) pada y' + 2y = 5 e^(3x) memberi RK = (3e^(3x) - 2e^(-2x)) + 2(e^(3x) + e^(-2x)) = 5e^(3x) (cocok), sedangkan jika tertulis y = e^(3x) + e^(2x), suku e^(2x) tidak saling hapus sehingga langsung ketahuan mu(x) salah tanda! Latihan: Jika substitusi calon solusi ke y' - 2y = 4x menghasilkan 4x + 2, kemungkinan bagian mana yang keliru saat mengintegralkan mu(x)*4x? Kunci: Kesalahan konstanta atau tanda pada integrasi parsial integral (4x e^(-2x)) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu diagnosis cepat pada pengerjaan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan daftar kesalahan Bab 14. Sumber: Dawkins, Paul's Online Math Notes (Differential Equations).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kebiasaan pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pemeriksaan singkat untuk setiap jawaban PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pemeriksaan</li>
    <li>Urutan kerja</li>
    <li>Pencatatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebiasaan pemeriksaan tiga langkah (substitusi ke PDB -&gt; evaluasi syarat awal -&gt; cek perilaku asimtotik/satuan) menjadi gerbang mutu wajib sebelum jawaban MNA dianggap tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 3 butir: [1] RK == RKa pada selang I; [2] y(t_0) == y_0; [3] Perilaku t -&gt; infinity &amp; satuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menutup solusi logistik P(t) = 100/(1 + 4e^(-0.2t)), cek P(0) = 20, P'(0) = 0.2*20*(0.8) = 3.2 (turunan langsung dari rumus: 100*0.8*e^0 / 25 = 3.2), dan lim P(t) = 100. Latihan: Terapkan pemeriksaan 3 langkah pada y(t) = 50 - 30 e^(-0.4t) untuk MNA y' + 0.4 y = 20, y(0) = 20. Kunci: (1) y' + 0.4 y = 12 e^(-0.4t) + 0.4(50 - 30 e^(-0.4t)) = 20 (cocok); (2) y(0) = 50 - 30 = 20 (cocok); (3) saat t -&gt; infinity, y -&gt; 50 (titik keseimbangan 20/0.4 = 50, selaras!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi bagian peta pemeriksaan Bab 17C. Sumber: Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan karena jawaban sudah terlihat rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bidang Arah dan Pembacaan Kualitatif Solusi</h2></summary>

<p><strong>Batas bab:</strong> Pembacaan dilakukan pada persamaan orde satu yang autonom atau bergantung pada satu peubah bebas. Gambar dibuat pada kisi titik terbatas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bidang arah sebagai gambar kemiringan solusi di setiap titik, lalu memakainya membaca perilaku solusi tanpa menyelesaikan persamaannya.</p>

  <details>
  <summary><h3>A. Menggambar medan arah dari kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kemiringan pada kisi titik dan menggambarkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi titik</li>
    <li>Nilai f(x, y)</li>
    <li>Segmen kemiringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang arah (direction field / slope field) untuk y' = f(t, y) menggambar segmen garis pendek bergradien m = f(t, y) di setiap titik kisi (t, y), memvisualisasikan seluruh keluarga solusi tanpa perlu mengintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap titik kisi (t_i, y_j), hitung kemiringan m_(i,j) = f(t_i, y_j) dan gambar segmen pendek bersudut arctan(m_(i,j)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = t - y: di (0, 0) gradien = 0 (mendatar), di (1, 0) gradien = 1 (naik 45 derajat), di (0, 1) gradien = -1 (turun 45 derajat). Latihan: Hitung kemiringan bidang arah untuk y' = y(2 - y) di titik (0, 0), (1, 1), (2, 2), dan (0, 3). Kunci: Di (0, 0): 0; di (1, 1): 1; di (2, 2): 0; di (0, 3): -3 (turun curam).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk PDB orde satu eksplisit y' = f(t, y) dua dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali metode Euler Buku 33 Bab 12 dengan analisis kualitatif Buku 35. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.2 Direction Fields; Boyce &amp; DiPrima (2012), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar segmen dengan kemiringan terbalik sehingga arah medannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Membaca kurva solusi dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kurva solusi mengikuti arah medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal</li>
    <li>Penelusuran arah</li>
    <li>Bentuk kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva solusi melalui titik awal (t_0, y_0) ditelusuri pada bidang arah dengan menggambar kurva mulus yang selalu menyinggung segmen garis di setiap titik yang dilaluinya dan tidak pernah memotong kurva solusi lain (jika f kontinu dan df/dy kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari (t_0, y_0), ikuti arah panah/segmen ke kanan dan ke kiri; dua kurva solusi berbeda tidak berpotongan di daerah teorema keunikan berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = t - y, sketsa dari (0, 2) awalnya turun mengikuti gradien -2, lalu membelok naik mendekati garis asimtot y = t - 1 saat t membesar. Latihan: Pada bidang arah y' = y - 3, jelaskan arah kurva solusi jika dimulai dari (0, 5) dan jika dimulai dari (0, 1). Kunci: Dari (0, 5), y' = 2 &gt; 0 sehingga kurva naik menjauhi y = 3; dari (0, 1), y' = -2 &lt; 0 sehingga kurva turun menjauhi y = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Sketsa bersifat kualitatif; nilai numerik presisi tetap memakai Euler/analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan solusi khusus MNA Bab 5. Sumber: Strang &amp; Herman (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menelusuri kurva melawan arah medan sehingga bentuknya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Isoklin dan garis kemiringan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan isoklin, yaitu himpunan titik dengan kemiringan sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan tetap c</li>
    <li>Persamaan isoklin</li>
    <li>Garis keseimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isoklin (isocline) adalah kurva pada bidang (t, y) tempat kemiringan f(t, y) bernilai konstanta tetap c: f(t, y) = c. Isoklin c = 0 (nullcline) menandai tempat kurva solusi mendatar (kandidat ekstrem lokal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan f(t, y) = c untuk beberapa nilai c (mis. c = -1, 0, 1, 2), gambar kurvanya, lalu pasang segmen bergradien c di sepanjang kurva tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = x + y, isoklinnya adalah garis-garis sejajar x + y = c (y = -x + c); pada garis y = -x (c = 0) semua segmen mendatar, pada y = -x + 1 (c = 1) semua segmen miring 45 derajat. Latihan: Tentukan persamaan isoklin c = 0 dan c = 2 untuk PDB y' = y - x^2. Kunci: Isoklin c = 0 adalah parabola y = x^2 (segmen mendatar); isoklin c = 2 adalah parabola y = x^2 + 2 (segmen bergradien 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk PDB dengan persamaan isoklin aljabar sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pembuatan bidang arah manual dari Subbab A. Sumber: Boyce &amp; DiPrima (2012), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap isoklin dengan kemiringan nol sebagai solusi, padahal hanya tempat solusi mendatar.</p>

  </details>

  <details>
  <summary><h3>D. Solusi keseimbangan pada persamaan autonom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi keseimbangan persamaan autonom dan menilai kestabilannya secara gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keseimbangan</li>
    <li>Tanda f di kiri dan kanan</li>
    <li>Kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan autonom (autonomous) berbentuk dy/dt = f(y) tidak bergantung eksplisit pada t. Titik keseimbangan (equilibrium solution) y* memenuhi f(y*) = 0; keseimbangan disebut stabil asimtotik jika solusi di dekatnya menuju y*, tak stabil jika menjauh, dan semistabil jika menuju di satu sisi tetapi menjauh di sisi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan f(y) = 0 untuk mendapat y*. 2. Uji tanda f(y) di antara akar pada garis fase (phase line): f &gt; 0 berarti y naik, f &lt; 0 berarti y turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = y(y - 3), akar f(y) = 0 adalah y = 0 dan y = 3. Uji tanda: y &lt; 0 -&gt; f &gt; 0 (naik ke 0); 0 &lt; y &lt; 3 -&gt; f &lt; 0 (turun ke 0); y &gt; 3 -&gt; f &gt; 0 (naik menjauh dari 3). Jadi y = 0 stabil dan y = 3 tak stabil! Latihan: Tentukan titik keseimbangan dan kestabilan masing-masing untuk PDB autonom y' = (y - 1)^2 (4 - y). Kunci: Titik keseimbangan y = 1 dan y = 4. Tanda: y &lt; 1 (f &gt; 0, naik ke 1), 1 &lt; y &lt; 4 (f &gt; 0, naik menjauh dari 1 menuju 4), y &gt; 4 (f &lt; 0, turun ke 4). Jadi y = 1 semistabil dan y = 4 stabil asimtotik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis garis fase 1D; diagram bifurkasi berparameter dibahas pada cabang lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam analisis keseimbangan model logistik Bab 4 dan kasus khusus Bab 13B. Sumber: Strang &amp; Herman (2016), §4.2; Boyce &amp; DiPrima (2012), §2.5 Autonomous Equations.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan dari arah medan di satu sisi saja.</p>

  </details>

  <details>
  <summary><h3>E. Kapan pembacaan kualitatif sudah cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan pembacaan medan arah memadai tanpa penyelesaian eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan yang diajukan</li>
    <li>Ketelitian yang dituntut</li>
    <li>Keterbatasan pembacaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan kualitatif sudah memadai ketika pertanyaan hanya menyangkut perilaku jangka panjang (lim_{t-&gt;infinity} y(t)), kestabilan, ambang batas kritis, atau arah perubahan tanpa membutuhkan angka eksak pada waktu t tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika PDB tidak dapat diintegralkan elementer tetapi hanya ditanyakan 'menuju ke mana sistem saat t besar?', cukup analisis garis fase/bidang arah tanpa integrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk model populasi ikan dengan panen dP/dt = 0.5 P (1 - P/100) - 8, kita cukup mencari akar kuadrat ruas kanan (P = 20 dan P = 80) dan garis fasenya untuk menyimpulkan bahwa selama P_0 &gt; 20 populasi lestari menuju 80, tanpa perlu menyelesaikan integral logistiknya! Latihan: Pada PDB autonom y' = sin(y) dengan y(0) = 1 (radian), tanpa menyelesaikan PDB, tentukan lim_{t-&gt;infinity} y(t). Kunci: Antara 0 dan pi, sin(y) &gt; 0 sehingga y naik menuju titik keseimbangan stabil terdekat di y = pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan solusi numerik/analitik bila nilai y(t_1) spesifik diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantar kajian keberadaan/keunikan Bab 9. Sumber: Boyce &amp; DiPrima (2012), §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembacaan medan untuk menuntut angka yang sebenarnya tidak dapat dibaca dari gambar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keberadaan dan Keunikan Solusi: Tinjauan</h2></summary>

<p><strong>Batas bab:</strong> Teorema dinyatakan tanpa pembuktian. Pembuktian formalnya berada di luar cakupan buku ini dan diserahkan pada kajian persamaan diferensial.</p>

<p><strong>Catatan:</strong> Bab ini meninjau syarat yang menjamin masalah nilai awal memiliki solusi dan bahwa solusi itu tunggal, beserta akibat praktisnya bagi pekerjaan penyelesaian.</p>

  <details>
  <summary><h3>A. Pernyataan teorema keberadaan dan keunikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan syarat cukup keberadaan dan keunikan solusi masalah nilai awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan f</li>
    <li>Kekontinuan turunan parsial</li>
    <li>Selang jaminan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Picard-Lindelof (Keberadaan dan Keunikan) untuk MNA y' = f(t, y), y(t_0) = y_0: jika f(t, y) dan turunan parsial df/dy kontinu pada persegi panjang terbuka R yang memuat (t_0, y_0), maka terdapat selang terbuka (t_0 - h, t_0 + h) tempat MNA memiliki tepat satu solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat cukup keberadaan: f(t, y) kontinu di sekitar (t_0, y_0). Syarat cukup keunikan: df/dy juga kontinu di sekitar (t_0, y_0) (atau memenuhi syarat Lipschitz). Untuk PDB linear y' + P(t)y = Q(t), jika P dan Q kontinu pada (a, b) yang memuat t_0, solusi unik dijamin ada di seluruh (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = t^2 + y^2 dengan y(0) = 1, f(t, y) = t^2 + y^2 dan df/dy = 2y keduanya kontinu di seluruh R^2, sehingga solusi unik dijamin ada pada suatu selang di sekitar t = 0. Latihan: Periksa apakah MNA y' = (t - 1)/(y + 2), y(0) = 1 memiliki solusi unik di sekitar t = 0. Kunci: f = (t-1)/(y+2) dan df/dy = -(t-1)/(y+2)^2 kontinu di seluruh daerah y != -2 yang memuat (0, 1), jadi solusi unik terjamin di sekitar t = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pernyataan dan penerapan teorema tanpa pembuktian iterasi Picard lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi landasan teoretis bagi MNA Bab 5 dan bidang arah Bab 8. Sumber: Boyce &amp; DiPrima (2012), §2.4 Theorem 2.4.1 &amp; Theorem 2.4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat teorema sebagai syarat perlu sehingga menyimpulkan tidak ada solusi terlalu cepat.</p>

  </details>

  <details>
  <summary><h3>B. Titik tempat keunikan gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik tempat keunikan solusi tidak dijamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial tak terbatas</li>
    <li>Pembagian oleh nol</li>
    <li>Contoh akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan solusi dapat gagal di titik tempat df/dy tidak kontinu atau tak terbatas (meskipun f sendiri masih kontinu sehingga solusi tetap ada tetapi bercabang menjadi lebih dari satu kurva melalui (t_0, y_0)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik tempat f atau df/dy gagal kontinu; pada titik tersebut uji apakah lebih dari satu kurva solusi melewati (t_0, y_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = 3 y^(2/3) dengan y(0) = 0, f = 3 y^(2/3) kontinu di mana-mana, tetapi df/dy = 2 y^(-1/3) tak terdefinisi di y = 0. Akibatnya, baik y(t) = 0 maupun y(t) = t^3 keduanya memenuhi y(0) = 0! Latihan: Mengapa MNA y' = sqrt(|y|), y(0) = 0 tidak dijamin memiliki solusi tunggal oleh teorema Picard-Lindelof? Kunci: Karena df/dy = 1/(2 sqrt(|y|)) menjadi tak terbatas (tidak kontinu) di y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kegagalan keunikan pada contoh 1D standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal solusi singular dari Bab 1 Subbab E. Sumber: Boyce &amp; DiPrima (2012), §2.4 Example 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan masalah tidak memiliki solusi hanya karena keunikan tidak dijamin.</p>

  </details>

  <details>
  <summary><h3>C. Selang jaminan dan selang sebenarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan selang yang dijamin teorema dari selang tempat jawaban sebenarnya berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang jaminan</li>
    <li>Selang jawaban</li>
    <li>Perbedaan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Picard-Lindelof untuk persamaan tak linear hanya menjamin keberadaan pada selang kecil (t_0 - h, t_0 + h) (selang jaminan lokal), sedangkan selang berlaku sebenarnya bisa lebih sempit dari persegi R karena ledakan solusi (finite-time blow-up) atau seluas seluruh R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk PDB linear: selang jaminan = seluruh selang kekontinuan P(t) dan Q(t). Untuk PDB tak linear: hitung solusi eksplisit atau batas pertumbuhan untuk mengetahui selang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = y^2, y(0) = 1, f dan df/dy kontinu di seluruh R^2, namun solusi sebenarnya y(t) = 1/(1 - t) hanya ada di (-infinity, 1) dan meledak di t = 1. Sebaliknya pada y' + (1/(t-3))y = t, y(0) = 1 (linear), P(t) kontinu pada (-infinity, 3), sehingga solusi dijamin ada di seluruh (-infinity, 3). Latihan: Tentukan selang jaminan keberadaan solusi unik untuk PDB linear (t^2 - 4) y' + 3t y = sin(t) dengan y(1) = 0. Kunci: Dalam bentuk baku, P(t) = 3t/(t^2 - 4) dan Q(t) = sin(t)/(t^2 - 4) diskontinu di t = -2 dan t = 2; karena t_0 = 1 berada di antara -2 dan 2, selang jaminannya adalah (-2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung rumus eksplisit jari-jari h dari konstanta Lipschitz M.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan sifat linear vs tak linear yang disinggung pada Bab 5 Subbab D-E. Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selang jaminan sebagai selang terluas tempat jawaban berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Akibat praktis bagi penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat jaminan keberadaan bagi cara bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepastian ada solusi</li>
    <li>Pemeriksaan tetap perlu</li>
    <li>Batas penerapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara praktis, kepastian keunikan menjamin bahwa: (1) solusi yang berhasil ditemukan (analitik maupun numerik) memang satu-satunya jawaban sah, dan (2) dua kurva solusi berbeda tidak pernah berpotongan pada daerah kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika y_1(t) solusi keseimbangan konstan dan f, df/dy kontinu, maka kurva solusi lain dengan y(t_0) != y_1 tidak boleh pernah menyentuh garis y = y_1 dalam waktu terhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model logistik dP/dt = 0.2 P (1 - P/100), karena P = 0 dan P = 100 adalah solusi keseimbangan dan ruas kanan mulus (polinomial), populasi dengan P(0) = 20 dijamin secara matematis selalu memenuhi 0 &lt; P(t) &lt; 100 untuk semua t &gt; 0 (hanya mendekati 100 secara asimtotik!). Latihan: Untuk y' = y^2 - 4 dengan y(0) = 0, apakah kurva solusi bisa melewati garis y = 2 atau y = -2? Kunci: Tidak bisa, karena y = 2 dan y = -2 adalah solusi keseimbangan dan f, df/dy kontinu di mana-mana, sehingga kurva terjebak di -2 &lt; y(t) &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku selama daerah tempat (t_0, y_0) memenuhi syarat teorema.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan aturan sketsa bidang arah Bab 8 Subbab B. Sumber: Boyce &amp; DiPrima (2012), §2.4-2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jaminan teorema menggantikan pemeriksaan jawaban.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa syarat sebelum memilih metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat keberadaan sebelum menetapkan metode penyelesaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal</li>
    <li>Kekontinuan</li>
    <li>Pilihan metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan syarat keberadaan dan keunikan sebelum memilih metode mencegah pemborosan usaha pada titik singular atau kesalahan menerima solusi tunggal padahal bercabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ke bentuk y' = f(t, y). 2. Cek kekontinuan P(t), Q(t) (bila linear) atau f, df/dy (bila tak linear) di (t_0, y_0). 3. Catat titik singularitas sebagai batas selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melihat t y' + 2y = t^2 dengan y(0) = 1: membagi dengan t memberi P(t) = 2/t yang diskontinu di t_0 = 0 -&gt; langsung terdeteksi bermasalah sebelum mengintegralkan! Latihan: Periksa syarat keberadaan dan keunikan di (0, 0) untuk y' = t / y dan y' = y / (t - 1). Kunci: Pada y' = t/y, (0, 0) membuat penyebut nol (gagal kontinu); pada y' = y/(t - 1), t = 0 berada di (-infinity, 1) di mana P(t) = -1/(t-1) kontinu, sehingga solusi unik y = 0 ada di (-infinity, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan membuka bab aplikasi kimia (Bab 10) dan fisika (Bab 11). Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai metode baku tanpa memeriksa letak titik awalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: PDB dalam Model Kimia dan Laju Reaksi</h2></summary>

<p><strong>Batas bab:</strong> Model reaksi dibatasi pada orde satu terhadap satu zat. Reaksi berantai, kesetimbangan, dan pengaruh suhu tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memakai persamaan orde satu pada proses kimia sederhana: peluruhan zat, reaksi orde satu, dan pencampuran dalam tangki.</p>

  <details>
  <summary><h3>A. Peluruhan zat orde satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model peluruhan zat orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju sebanding jumlah zat</li>
    <li>Tetapan laju</li>
    <li>Waktu paruh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peluruhan zat orde satu (reaksi unimolekuler A -&gt; Produk) memiliki laju pengurangan massa atau konsentrasi sebanding dengan jumlah zat yang masih tersisa: dC/dt = -k C (k &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dC/dt = -k C, C(0) = C_0 =&gt; C(t) = C_0 e^(-kt), dengan satuan k dalam s^-1 atau menit^-1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dekomposisi N2O5 orde satu dengan k = 0.002 s^-1 dan C_0 = 0.40 mol/L memberi C(t) = 0.40 e^(-0.002 t); setelah 500 s tersisa 0.40 e^-1 ≈ 0.147 mol/L. Latihan: Jika konsentrasi awal reaktan 0.80 M turun menjadi 0.20 M dalam 20 menit pada reaksi orde satu, tentukan tetapan laju k. Kunci: 0.20 = 0.80 e^(-20k) =&gt; e^(-20k) = 0.25 =&gt; k = (ln 4)/20 ≈ 0.06931 menit^-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kinetika reaksi orde satu (reaksi orde dua dC/dt = -k C^2 disinggung sebagai perbandingan terpisahkan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 pada konteks kimia dasar. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu paruh sebagai tetapan laju sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Reaksi orde satu dan konsentrasi sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan model orde satu pada konsentrasi zat yang bereaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi sebagai besaran</li>
    <li>Tetapan laju</li>
    <li>Waktu untuk mencapai sisa tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kinetika kimia, selain konsentrasi sisa C(t), sering dicari waktu pencapaian fraksi konversi tertentu (misalnya 90% terurai berarti C(t) = 0.10 C_0) atau laju reaksi sesaat pada waktu t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi sisa f_sisa = C(t)/C_0 = e^(-kt); waktu konversi x_konv (0 &lt; x_konv &lt; 1): t = -[ln(1 - x_konv)] / k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 0.05 menit^-1, waktu yang dibutuhkan agar 90% reaktan habis bereaksi (tersisa 10%) adalah t = -(ln 0.10)/0.05 = (ln 10)/0.05 ≈ 46.05 menit. Latihan: Suatu obat tereliminasi secara orde satu dengan waktu paruh 4 jam. Berapa jam hingga tersisa hanya 12.5% dari dosis awal? Kunci: 12.5% = 1/8 = (1/2)^3, sehingga tepat 3 kali waktu paruh = 12 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reaksi berantai (A -&gt; B -&gt; C) yang membutuhkan sistem PDB (Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A ke perhitungan waktu konversi. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konsentrasi sisa bergantung pada konsentrasi awal melalui penjumlahan, bukan perkalian.</p>

  </details>

  <details>
  <summary><h3>C. Pencampuran dan konsentrasi keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsentrasi keluaran tangki yang berubah terhadap waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa zat terlarut</li>
    <li>Volume tangki</li>
    <li>Konsentrasi sebagai hasil bagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pencampuran kimia menghitung massa zat terlarut Q(t) serta konsentrasi aliran keluar C_keluar(t) = Q(t)/V(t) ketika larutan masuk bercampur merata dengan isi reaktor atau tangki.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dQ/dt + [r_keluar / V(t)] Q = c_masuk * r_masuk; konsentrasi keluaran C(t) = Q(t)/V(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reaktor 200 L mula-mula berisi larutan garam 0.5 kg/L (Q(0) = 100 kg). Air tawar (c_masuk = 0) masuk 10 L/menit dan campuran keluar 10 L/menit. Maka dQ/dt = -(10/200) Q = -0.05 Q =&gt; Q(t) = 100 e^(-0.05t) kg, sehingga konsentrasi keluaran C(t) = 0.5 e^(-0.05t) kg/L. Latihan: Pada contoh di atas, jika yang masuk adalah larutan 2 kg/L (bukan air tawar), tulis PDB dan syarat awalnya. Kunci: dQ/dt = 2*10 - 0.05 Q = 20 - 0.05 Q, Q(0) = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pencampuran ideal seketika tanpa gradien spasial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 Subbab E dengan perhitungan konsentrasi keluaran. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi masukan sebagai konsentrasi keluaran sehingga modelnya tidak lagi bergantung pada Q.</p>

  </details>

  <details>
  <summary><h3>D. Menuju konsentrasi tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konsentrasi tetap yang dituju model pencampuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai keseimbangan</li>
    <li>Penyelesaian Q' = 0</li>
    <li>Waktu mendekati tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tangki bervolume tetap V dengan aliran masuk dan keluar sama r dan konsentrasi masuk konstan c_masuk, sistem menuju konsentrasi tunak (steady-state) Q_ss = c_masuk * V, atau C_ss = c_masuk, secara eksponensial tanpa bergantung pada Q(0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q(t) = c_masuk * V + (Q_0 - c_masuk * V) e^(-(r/V) t); konstanta waktu sistem adalah tau = V / r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada latihan Subbab C (V = 200 L, r = 10 L/menit, c_masuk = 2 kg/L, Q_0 = 100 kg): Q_ss = 2*200 = 400 kg, sehingga Q(t) = 400 - 300 e^(-0.05 t) kg dan C(t) = 2 - 1.5 e^(-0.05 t) kg/L -&gt; 2 kg/L. Latihan: Berapa nilai konstanta waktu tau = V/r pada sistem tersebut, dan berapa persen selisih dari keadaan tunak yang tersisa pada t = tau? Kunci: tau = 200/10 = 20 menit; pada t = tau tersisa e^-1 ≈ 36.79% dari selisih awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan tunak konstan hanya berlaku bila r_masuk = r_keluar dan c_masuk konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan solusi analitik dengan titik keseimbangan autonom Bab 8D. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keseimbangan tercapai seketika sehingga waktu prosesnya diabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesesuaian model kimia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah model kimia yang disusun masuk akal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan laju</li>
    <li>Tanda laju</li>
    <li>Nilai batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan kesesuaian model kimia memastikan konsentrasi C(t) tidak pernah bernilai negatif, selalu berada di antara C(0) dan c_masuk (bila V tetap), serta memiliki konstanta laju berdimensi 1/waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) min(C_0, c_masuk) &lt;= C(t) &lt;= maks(C_0, c_masuk); (2) lim_{t-&gt;infinity} C(t) = c_masuk; (3) satuan [r/V] = 1/waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tangki mula-mula 0.5 kg/L dialiri larutan 2 kg/L, kurva C(t) harus naik monoton di dalam [0.5, 2.0]; hasil hitung C(10) = 2.4 kg/L langsung menandakan kesalahan perhitungan. Latihan: Pada model pencampuran dQ/dt = 20 - 0.05 Q, Q(0) = 100, berapa nilai Q(t) di t = 0 dan berapa laju perubahan awalnya Q'(0)? Kunci: Q(0) = 100 kg; Q'(0) = 20 - 0.05*(100) = +15 kg/menit (positif, artinya massa garam bertambah).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa model satu tangki ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mengantar ke model fisika Bab 11. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban negatif pada besaran yang seharusnya tidak negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: PDB dalam Model Fisika: Pendinginan dan Gerak</h2></summary>

<p><strong>Batas bab:</strong> Model gerak dibatasi pada gerak satu dimensi dengan hambatan sebanding kecepatan. Gerak dua dimensi dan hambatan kuadratik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memakai persamaan orde satu pada dua gejala fisika: pendinginan benda menuju suhu lingkungan dan gerak benda dengan hambatan udara.</p>

  <details>
  <summary><h3>A. Hukum pendinginan Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model pendinginan Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih suhu terhadap lingkungan</li>
    <li>Tetapan pendinginan</li>
    <li>Nilai keseimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pendinginan Newton menyatakan bahwa laju perubahan suhu benda T(t) sebanding dengan selisih suhu antara benda dan suhu lingkungan konstan T_env: dT/dt = -k (T - T_env) dengan k &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dT/dt = -k (T - T_env), T(0) = T_0 =&gt; T(t) = T_env + (T_0 - T_env) e^(-kt).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sup panas T_0 = 95 C diletakkan di ruang bersuhu T_env = 25 C dengan k = 0.05/menit: T(t) = 25 + 70 e^(-0.05 t); pada t = 20 menit, T(20) = 25 + 70 e^-1 ≈ 50.75 C. Latihan: Tulis solusi T(t) untuk benda dingin T_0 = 5 C yang diletakkan di ruang T_env = 25 C dengan k = 0.1/menit, dan hitung T(10). Kunci: T(t) = 25 - 20 e^(-0.1 t); T(10) = 25 - 20 e^-1 ≈ 17.64 C.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suhu ruangan T_env konstan dan suhu benda seragam di seluruh volumenya.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan PDB linear/terpisahkan dari Bab 3 dan Bab 6 ke termodinamika dasar. Sumber: Boyce &amp; DiPrima (2012), §2.3; Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu benda, bukan selisih suhu, sehingga keseimbangannya bergeser ke nol.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan tetapan pendinginan dari data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tetapan pendinginan dari dua pengamatan suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik data</li>
    <li>Penyelesaian logaritma</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tetapan pendinginan k tidak diketahui dari teori saja, melainkan ditentukan dari dua titik pengukuran suhu (biasanya T(0) = T_0 dan satu pengukuran lanjutan T(t_1) = T_1) memakai logaritma natural.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>k = -(1 / t_1) * ln[(T_1 - T_env) / (T_0 - T_env)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kopi T_0 = 90 C di ruang T_env = 20 C turun menjadi 60 C setelah t_1 = 10 menit: k = -(1/10)*ln((60-20)/(90-20)) = -0.1*ln(4/7) ≈ 0.05596 menit^-1. Latihan: Dengan data sama, berapa menit total dari t = 0 hingga suhu kopi turun menjadi 40 C? Kunci: 40 - 20 = 70 e^(-0.05596 t) =&gt; t = -ln(20/70) / 0.05596 = 1.2528 / 0.05596 ≈ 22.39 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika lebih dari 2 titik data tersedia dengan derau, regresi log-linear dibahas di Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan PDB dengan kalibrasi parameter di studi kasus Bab 19C. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma suhu, bukan logaritma selisih suhu, sehingga tetapannya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Gerak jatuh dengan hambatan udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model kecepatan benda jatuh dengan hambatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya berat</li>
    <li>Hambatan sebanding kecepatan</li>
    <li>Kecepatan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak jatuh benda bermassa m di bawah gravitasi g (ke bawah positif) dengan hambatan udara linear sebanding kecepatan F_hambat = -b v (b &gt; 0) memenuhi hukum Newton kedua: m (dv/dt) = m g - b v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dv/dt + (b/m) v = g, v(0) = v_0 =&gt; v(t) = (m g / b) + (v_0 - m g / b) e^(-(b/m) t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola m = 2 kg jatuh dari diam (v_0 = 0) dengan g = 9.8 m/s^2 dan b = 0.4 kg/s: dv/dt + 0.2 v = 9.8 =&gt; v(t) = 49 (1 - e^(-0.2 t)) m/s. Pada t = 5 s, v(5) = 49*(1 - e^-1) ≈ 30.97 m/s. Latihan: Hitung kecepatan pada t = 2 s untuk penerjun m = 80 kg, v_0 = 0, b = 16 kg/s, g = 10 m/s^2 (e^-0.4 ≈ 0.6703). Kunci: b/m = 0.2 s^-1, mg/b = 50 m/s; v(2) = 50*(1 - e^-0.4) ≈ 50*(0.3297) ≈ 16.48 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hambatan linear -b v (hambatan kuadratik -c v^2 disinggung sebagai perbandingan terpisahkan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung metode faktor pengintegral Bab 6 ke mekanika. Sumber: Boyce &amp; DiPrima (2012), §1.1 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan bertambah tanpa batas padahal ada kecepatan batas.</p>

  </details>

  <details>
  <summary><h3>D. Kecepatan batas dan waktu mendekatinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kecepatan batas dan waktu yang diperlukan untuk mendekatinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai batas</li>
    <li>Pendekatan eksponensial</li>
    <li>Waktu praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan batas (terminal velocity) v_term adalah solusi keseimbangan m g - b v = 0, yaitu kecepatan konstan saat gaya hambatan udara tepat mengimbangi gaya berat; sistem mendekati v_term secara asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v_term = m g / b (untuk hambatan linear) atau v_term = sqrt(m g / c) (untuk hambatan kuadratik). Waktu mencapai 99% v_term dari diam: t_99 = (m/b) ln(100) ≈ 4.605 (m/b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bola m = 2 kg, b = 0.4 kg/s, g = 9.8 m/s^2, v_term = 2*9.8/0.4 = 49 m/s, dan waktu mencapai 95% v_term adalah (1/0.2) ln(20) ≈ 14.98 detik. Latihan: Tentukan kecepatan batas penerjun m = 80 kg dengan g = 9.8 m/s^2 dan b = 16 kg/s, lalu hitung waktu mencapai 50% v_term dari diam. Kunci: v_term = 80*9.8/16 = 49 m/s; t_50 = (80/16) ln(2) = 5 * 0.6931 ≈ 3.47 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Secara matematis v(t) -&gt; v_term hanya saat t -&gt; infinity, sehingga waktu praktis diukur lewat fraksi 95% atau 99%.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan titik keseimbangan autonom Bab 8D dengan mekanika gerak jatuh. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut kecepatan batas tercapai pada waktu berhingga yang pasti.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan model dengan dan tanpa hambatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil model dengan dan tanpa hambatan udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak tanpa hambatan</li>
    <li>Selisih jangka panjang</li>
    <li>Pemilihan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model jatuh bebas tanpa hambatan (dv/dt = g =&gt; v = v_0 + g t) menaksir kecepatan tumbuh linear tanpa batas, yang hanya akurat pada t sangat kecil (b*t/m &lt;&lt; 1); pada t sedang dan besar, hambatan udara membelokkan kurva menuju v_term.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi Taylor e^(-bt/m) ≈ 1 - bt/m memberi v(t) ≈ g t (untuk v_0 = 0 dan t kecil), cocok dengan jatuh bebas; penyimpangan membesar saat t mendekati konstanta waktu m/b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penerjun dengan m/b = 5 s dan g = 10 m/s^2: pada t = 1 s, tanpa hambatan v = 10 m/s sedangkan dengan hambatan v = 50(1 - e^-0.2) ≈ 9.06 m/s (selisih ~9%). Pada t = 15 s, tanpa hambatan v = 150 m/s padahal dengan hambatan v ≈ 47.5 m/s! Latihan: Bandingkan jarak tempuh atau kecepatan di t = 10 s antara jatuh bebas (g = 9.8) dan model hambatan b/m = 0.2 (v_0 = 0, e^-2 ≈ 0.1353). Kunci: Tanpa hambatan: v(10) = 98 m/s; dengan hambatan: v(10) = 49*(1 - 0.1353) ≈ 42.37 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan percepatan gravitasi g dan koefisien hambatan b konstan sepanjang lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan sejajar dengan perbandingan eksponensial vs logistik Bab 4E. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model tanpa hambatan untuk benda yang jatuh lama sehingga kecepatannya ditaksir terlalu besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Solusi Implisit dan Kasus Bentuk Eksplisit Tidak Ada</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan yang dapat dipisah peubahnya. Persamaan yang menuntut fungsi khusus di luar jangkauan kalkulus dasar hanya disinggung sebagai catatan.</p>

<p><strong>Catatan:</strong> Bab ini membahas jawaban persamaan diferensial yang hanya dapat ditulis sebagai hubungan antara y dan t, tanpa y dinyatakan sendiri.</p>

  <details>
  <summary><h3>A. Kapan jawaban tinggal berbentuk implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sebab jawaban tidak dapat ditulis eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan transenden</li>
    <li>Penyelesaian tak tersedia</li>
    <li>Bentuk hubungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi PDB terpisahkan M(x) dx + N(y) dy = 0 menghasilkan persamaan implisit F(x, y) = C. Jawaban dibiarkan berbentuk implisit apabila y tidak dapat dipecahkan secara elementer (misalnya memuat y + sin(y) atau y^5 + y = g(x)) atau bila pengakaran +/- memecah cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral g(y) dy = integral f(x) dx + C =&gt; G(y) - F(x) = C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PDB dy/dx = (2x) / (1 + cos y) menghasilkan y + sin(y) = x^2 + C; karena tidak ada rumus tertutup invers untuk y + sin(y), jawaban wajib dibiarkan dalam bentuk implisit. Latihan: Selesaikan PDB dy/dx = (3x^2 + 1) / (e^y + 2y) dan jelaskan mengapa bentuknya tetap implisit. Kunci: e^y + y^2 = x^3 + x + C; tetap implisit karena campuran suku eksponensial e^y dan polinomial y^2 tidak dapat diisolasi secara aljabar elementer.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau solusi implisit dari PDB terpisahkan dan eksak sederhana tanpa metode deret inversi Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas teknik pemisahan peubah dari Bab 3-4. Sumber: Boyce &amp; DiPrima (2012), §2.2 Separable Equations.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menyatakan y secara eksplisit dengan manipulasi yang keliru.</p>

  </details>

  <details>
  <summary><h3>B. Menulis jawaban implisit secara rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata jawaban implisit sehingga mudah diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku</li>
    <li>Konstanta tunggal</li>
    <li>Pemeriksaan dengan turunan implisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan jawaban implisit yang rapi menyatukan seluruh konstanta integrasi menjadi satu konstanta tunggal C pada satu ruas, bebas dari bentuk pecahan tak perlu, serta mencantumkan pembatasan domain atau solusi keseimbangan yang terbuang saat pembagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis H(x, y) = C dengan catatan domain (mis. y != 0) dan cek apakah y = r (akar penyebut pemisahan) juga merupakan solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari dy/dx = (x y)/(x^2 + 1), integrasi memberi ln|y| = 0.5 ln(x^2 + 1) + C_1, yang dapat dirapikan menjadi y^2 / (x^2 + 1) = C_2 (atau y = C sqrt(x^2 + 1) termasuk C = 0). Latihan: Rapikan solusi implisit (1/2) ln|y^2 + 1| = x - (1/3)x^3 + C_1 menjadi bentuk tanpa logaritma. Kunci: y^2 + 1 = K e^(2x - (2/3)x^3) dengan K &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah bentuk yang memang tidak terpecahkan (seperti y + e^y = x + C) secara paksa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan jawaban Bab 12. Sumber: Boyce &amp; DiPrima (2012), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua konstanta berbeda pada satu jawaban sehingga bentuknya membingungkan.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan konstanta pada jawaban implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konstanta jawaban implisit dari syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik awal</li>
    <li>Penyelesaian konstanta</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menentukan konstanta C pada jawaban implisit, substitusikan langsung (x_0, y_0) ke persamaan implisit H(x, y) = C tanpa perlu memecahkan y terlebih dahulu!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C = H(x_0, y_0), lalu tuliskan solusi khusus implisit H(x, y) = H(x_0, y_0) (dan pilih cabang bila bentuk eksplisit dimungkinkan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y + sin(y) = x^2 + C dengan syarat awal y(2) = pi: substitusi langsung memberi pi + sin(pi) = 2^2 + C =&gt; C = pi - 4, sehingga solusi khusus implisitnya adalah y + sin(y) = x^2 + pi - 4. Latihan: Tentukan konstanta C pada solusi implisit e^y + y^2 = x^3 + x + C bila diketahui y(1) = 0. Kunci: e^0 + 0^2 = 1 + 1 + C =&gt; 1 = 2 + C =&gt; C = -1, jadi e^y + y^2 = x^3 + x - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika solusi eksplisit dibutuhkan pada x_1 tertentu untuk bentuk implisit, nilai y(x_1) dapat dicari secara numerik (Newton-Raphson Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5B dengan bentuk implisit. Sumber: Boyce &amp; DiPrima (2012), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta dari bentuk eksplisit yang sebenarnya tidak ada.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan jawaban implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku jawaban meskipun bentuknya implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai pada titik tertentu</li>
    <li>Arah perubahan</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat H(x, y) = C dapat ditafsirkan secara geometris dan kualitatif dengan menentukan titik potong sumbu, simetri, titik puncak/garis singgung mendatar (dy/dx = 0), serta garis singgung vertikal (dx/dy = 0) sebagai batas selang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari H(x, y) = C: turunkan implisit H_x + H_y y' = 0; titik vertikal terjadi bila H_y = 0 dan H_x != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solusi implisit x^2 + 4 y^2 = 16 menggambarkan keluarga elips berpusat di (0, 0); bila syarat awal (0, 2) diberikan, cabang atas y = sqrt(16 - x^2)/2 memiliki garis singgung vertikal di x = +/-4 sehingga selang berlakunya terbatas pada (-4, 4). Latihan: Untuk kurva solusi implisit y^3 - 3y = x^2 - 2 yang melalui (1, 2), di nilai y berapa garis singgungnya menjadi vertikal (sehingga cabang solusi berhenti)? Kunci: 3y^2 - 3 = 0 =&gt; y = +/-1 (ketika y mencapai 1 atau -1, dy/dx tak terbatas).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kurva bidang 2D sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kurva tingkat dengan selang berlaku Bab 5E. Sumber: Boyce &amp; DiPrima (2012), §2.2 &amp; §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban tidak berguna karena tidak berbentuk eksplisit.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan jawaban implisit dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban implisit dengan menurunkan hubungannya secara implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan implisit</li>
    <li>Substitusi y′</li>
    <li>Penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi implisit H(x, y) = C diverifikasi menggunakan diferensiasi implisit terhadap x: turunkan kedua ruas terhadap x (ingat aturan rantai pada suku y, seperti d/dx(y^2) = 2y y'), lalu pecahkan untuk y' dan cocokkan dengan PDB asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(d/dx) H(x, y(x)) = 0 =&gt; nyatakan y' = -H_x / H_y dan bandingkan dengan f(x, y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji solusi implisit e^y + y^2 = x^3 + x - 1 terhadap y' = (3x^2 + 1)/(e^y + 2y): diferensiasi implisit memberi e^y y' + 2y y' = 3x^2 + 1 =&gt; y'*(e^y + 2y) = 3x^2 + 1 =&gt; y' = (3x^2 + 1)/(e^y + 2y) (terbukti cocok!). Latihan: Verifikasi dengan diferensiasi implisit bahwa y + ln|y| = x^2 + C memenuhi PDB y' = (2x y) / (y + 1). Kunci: Turunkan terhadap x: y' + (1/y) y' = 2x =&gt; y'*(y + 1)/y = 2x =&gt; y' = 2xy / (y + 1) (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan H_y != 0 di sekitar titik yang diuji.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan melengkapi teknik pemeriksaan Bab 7. Sumber: Boyce &amp; DiPrima (2012), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan hubungan tanpa mengingat bahwa y bergantung pada t sehingga suku y dianggap tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: PDB Tanpa Salah Satu Peubah (Kasus Khusus)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada orde satu. Bentuk khusus pada orde dua menjadi urusan Buku 36 dan tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini membahas dua bentuk khusus yang lebih mudah diselesaikan: persamaan yang tidak memuat peubah bebas dan persamaan yang tidak memuat peubah tak bebas.</p>

  <details>
  <summary><h3>A. Persamaan yang tidak memuat peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan autonom dan menyelesaikannya dengan pemisahan peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ = f(y)</li>
    <li>Pemisahan langsung</li>
    <li>Bentuk implisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PDB yang tidak memuat peubah bebas t secara eksplisit berbentuk dy/dt = f(y) (persamaan autonom). Persamaan ini selalu dapat dipisahkan menjadi dy / f(y) = dt, dan solusinya memiliki sifat invarian pergeseran waktu: jika y(t) solusi, maka y(t - t_0) juga solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral dy / f(y) = t + C (untuk f(y) != 0); periksa pula akar f(y) = 0 sebagai solusi konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dy/dt = y^2 + 1 dengan y(0) = 0: integral dy/(y^2 + 1) = integral dt =&gt; arctan(y) = t + C; y(0) = 0 -&gt; C = 0, sehingga y(t) = tan(t) pada (-pi/2, pi/2). Latihan: Selesaikan PDB autonom dy/dt = 1 - y^2 dengan y(0) = 0. Kunci: integral dy/(1 - y^2) = integral dt =&gt; 0.5 ln|(1+y)/(1-y)| = t + C; y(0)=0 -&gt; C=0 =&gt; y(t) = (e^(2t) - 1)/(e^(2t) + 1) = tanh(t).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya persamaan orde satu autonom; orde dua autonom (y'' = f(y)) menjadi milik Buku 36.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali analisis kualitatif Bab 8D dengan solusi analitik eksplisit. Sumber: Boyce &amp; DiPrima (2012), §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan t ke dalam f(y) padahal persamaan itu tidak memuatnya.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan pada persamaan autonom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keseimbangan dan perilaku jangka panjang persamaan autonom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik f(y) = 0</li>
    <li>Tanda f</li>
    <li>Perilaku menuju atau menjauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan autonom dy/dt = f(y), solusi keseimbangan y* memenuhi f(y*) = 0; analisis kestabilan dengan turunan pertama menguji tanda f'(y*): jika f'(y*) &lt; 0 stabil asimtotik, dan jika f'(y*) &gt; 0 tak stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik keseimbangan: f(y*) = 0. Uji linearisasi: f'(y*) &lt; 0 -&gt; stabil; f'(y*) &gt; 0 -&gt; tak stabil; f'(y*) = 0 -&gt; uji tanda garis fase di kiri dan kanan y*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dy/dt = y(2 - y)(y - 5), titik keseimbangan adalah 0, 2, 5. Turunan f'(y) = (2-y)(y-5) - y(y-5) - y(2-y): f'(0) = -10 &lt; 0 (stabil), f'(2) = 2*(-3)*(-1) = +6 &gt; 0 (tak stabil), f'(5) = 5*(-3) = -15 &lt; 0 (stabil). Latihan: Tentukan kestabilan semua titik keseimbangan PDB dy/dt = y^2 - 9 memakai uji f'(y*). Kunci: Titik keseimbangan y* = -3 dan y* = 3; f'(y) = 2y. f'(-3) = -6 &lt; 0 (stabil asimtotik); f'(3) = +6 &gt; 0 (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus f'(y*) = 0 wajib dicek dengan garis fase karena bisa semistabil.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 8 Subbab D dengan uji turunan cepat. Sumber: Boyce &amp; DiPrima (2012), §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik nol f merupakan keseimbangan stabil.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan yang tidak memuat peubah tak bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan yang tidak memuat y secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ = g(t)</li>
    <li>Integrasi langsung</li>
    <li>Konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PDB yang tidak memuat peubah tak bebas y secara eksplisit berbentuk dy/dx = f(x), yang langsung diselesaikan dengan integrasi biasa y(x) = integral f(x) dx + C (masalah antiturunan kalkulus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dy/dx = f(x), y(x_0) = y_0 =&gt; y(x) = y_0 + integral_{x_0}^x f(s) ds.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = x e^(-x^2) dengan y(0) = 2: y(x) = 2 + integral_0^x s e^(-s^2) ds = 2 + 0.5*(1 - e^(-x^2)). Latihan: Selesaikan MNA dy/dx = sin(2x) + 3x^2 dengan y(0) = 4. Kunci: y(x) = -0.5 cos(2x) + x^3 + C; y(0) = -0.5 + C = 4 =&gt; C = 4.5, jadi y(x) = 4.5 - 0.5 cos(2x) + x^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika f(x) tidak berantiturunan elementer, gunakan kuadratur numerik (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan titik temu langsung antara Kalkulus Integral dan PDB orde satu. Sumber: Strang &amp; Herman (2016), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan itu memerlukan faktor pengintegral padahal cukup integrasi langsung.</p>

  </details>

  <details>
  <summary><h3>D. Penggantian peubah untuk persamaan serupa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai penggantian peubah agar persamaan menyerupai bentuk yang sudah dikenal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi v</li>
    <li>Persamaan baru</li>
    <li>Pengembalian peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian peubah (substitusi) mengubah PDB yang belum terpisahkan atau nonlinear menjadi PDB terpisahkan atau linear; dua substitusi baku pada orde satu adalah substitusi homogen v = y/x (untuk y' = F(y/x)) dan substitusi Bernoulli u = y^(1-n) (untuk y' + P(x)y = Q(x)y^n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk y' = F(y/x): misalkan y = v x =&gt; y' = v + x v', menghasilkan x (dv/dx) = F(v) - v (terpisahkan!). Untuk y' + P(x)y = Q(x)y^n: misalkan u = y^(1-n) =&gt; u' + (1-n)P(x)u = (1-n)Q(x) (linear!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PDB homogen x y' = y + x e^(y/x) (y' = y/x + e^(y/x)), misalkan y = v x -&gt; v + x v' = v + e^v =&gt; e^(-v) dv = dx/x =&gt; -e^(-v) = ln|x| + C, atau e^(-y/x) = -ln|x| - C. Latihan: Gunakan substitusi linear u = x + y untuk mengubah PDB dy/dx = (x + y)^2 menjadi persamaan terpisahkan dalam u dan x. Kunci: du/dx = 1 + dy/dx = 1 + u^2, sehingga du/(1 + u^2) = dx =&gt; arctan(x + y) = x + C =&gt; y = tan(x + C) - x.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau substitusi aljabar sederhana (homogen derajat 0, u = ax + by, dan pengantar Bernoulli).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas jangkauan metode analitik sebelum Bab 17. Sumber: Boyce &amp; DiPrima (2012), §2.2 &amp; §2.4 (Bernoulli).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menurunkan hubungannya sehingga muncul y' yang tidak terganti.</p>

  </details>

  <details>
  <summary><h3>E. Memilih antara langsung, terpisah, dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cara penyelesaian berdasarkan bentuk persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan langsung</li>
    <li>Persamaan terpisah</li>
    <li>Persamaan bersubstitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan strategi antara integrasi langsung, pemisahan peubah, faktor pengintegral, dan substitusi mengikuti struktur kemunculan x dan y dalam persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hanya memuat x -&gt; integrasi langsung. 2. Berbentuk f(x)g(y) atau f(y) saja -&gt; pemisahan peubah. 3. Linear y' + P(x)y = Q(x) -&gt; faktor pengintegral. 4. Berbentuk F(y/x) atau F(ax+by) -&gt; substitusi peubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = x/(y+1) (terpisahkan), y' = x + y (linear: y' - y = x dengan mu = e^-x, atau substitusi u = x+y!), y' = (x^2 + y^2)/(xy) (homogen v = y/x). Latihan: Pilih metode tercepat untuk tiga PDB: (a) y' = cos(x), (b) y' + 2y = e^x, (c) y' = (x + y + 1)^2. Kunci: (a) Integrasi langsung; (b) Faktor pengintegral mu = e^(2x); (c) Substitusi u = x + y + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya empat metode inti PDB orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan menjadi bagian peta metode Bab 17A. Sumber: Boyce &amp; DiPrima (2012), §2.1-2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian pada persamaan yang sebenarnya cukup dipisah, lalu menambah peluang kekeliruan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum Formulasi dan Penyelesaian PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan lewat contoh yang memperlihatkan akibatnya pada jawaban.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul saat memformulasikan dan menyelesaikan persamaan orde satu, beserta cara mengenalinya.</p>

  <details>
  <summary><h3>A. Salah menulis laju perubahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan penulisan laju pada formulasi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju sebagai turunan</li>
    <li>Satuan laju</li>
    <li>Suku masuk dan keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan formulasi paling mendasar terjadi saat menulis tanda laju perubahan (pertambahan vs pengurangan), tertukar antara konsentrasi dan massa total pada tangki, atau menulis laju sebanding dengan waktu t alih-alih besaran y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda (+/-) setiap suku di ruas kanan pada skenario ekstrem (mis. jika y sangat besar atau jika laju masuk = 0, apakah dy/dt bertanda tepat?).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis hukum pendinginan sebagai dT/dt = +k(T - T_env) membuat benda panas semakin panas tak terbatas! Menulis laju garam keluar sebagai c_masuk*r_keluar alih-alih (Q/V)*r_keluar mengabaikan pengenceran tangki. Latihan: Seorang pemodel menulis dQ/dt = 5 - 3 Q untuk tangki 100 L dengan laju keluar 3 L/menit. Apa kesalahannya? Kunci: Laju keluar seharusnya (Q / 100)*3 = 0.03 Q (bukan 3 Q, lupa membagi volume 100 L sehingga satuan pun tidak cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan formulasi model orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok kesalahan umum Bab 14 dan mengaitkan kembali Bab 2. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan besaran sebagai ruas kiri karena terbiasa pada persamaan aljabar.</p>

  </details>

  <details>
  <summary><h3>B. Membagi peubah tanpa memeriksa pembagi nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali solusi yang hilang akibat pembagian oleh nol saat memisah peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi nol</li>
    <li>Solusi konstan yang hilang</li>
    <li>Pemeriksaan setelahnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat memisahkan peubah dy/dx = f(x) g(y) dengan membagi kedua ruas oleh g(y), semua akar y = r yang memenuhi g(r) = 0 hilang dari langkah integrasi; jika r tidak dicek ulang, solusi keseimbangan bisa terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum membagi oleh g(y), selesaikan g(y) = 0 dan uji apakah y(t) = r merupakan solusi konstan; setelah integrasi selesai, cek apakah r masuk ke dalam keluarga solusi C atau berdiri sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dy/dx = y^2 - 1, membagi oleh (y^2 - 1) mengasumsikan y != +/-1. Jika syarat awal y(0) = 1 diberikan, solusi sebenarnya adalah y(x) = 1 secara identik, bukan bentuk pecahan umum dengan C! Latihan: Temukan solusi konstan yang mungkin terlewat jika langsung membagi dengan (y - 3) pada PDB dy/dx = x (y - 3)^2. Kunci: y(x) = 3 adalah solusi keseimbangan (dan tidak dihasilkan oleh nilai C terhingga dalam rumus y = 3 - 1/(x^2/2 + C)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemisahan peubah dengan g(y) aljabar sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal solusi hilang pada Bab 3 dan Bab 12B. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan solusi konstan karena hanya memakai jawaban hasil integrasi.</p>

  </details>

  <details>
  <summary><h3>C. Lupa konstanta integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat menghilangkan konstanta integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta pada integrasi</li>
    <li>Keluarga solusi</li>
    <li>Ketidakmampuan memenuhi syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melupakan konstanta integrasi C (atau baru menambahkan + C setelah mengalikan/membagi persamaan, seperti menulis y = [1/mu] int mu Q dx + C alih-alih [1/mu]*(int mu Q dx + C)) menghasilkan keluarga solusi yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan + C tepat saat tanda integral dihilangkan, dan pastikan C ikut terbagi oleh mu(x) pada PDB linear: y = (1/mu)*integral(mu Q dx) + C / mu(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' + 2y = 4 (mu = e^(2x)), menulis e^(2x) y = 2 e^(2x) + C memberi hasil benar y = 2 + C e^(-2x); menulis y = 2 + C (lupa membagi C dengan e^(2x)) memberi fungsi konstan yang salah! Latihan: Perbaiki kesalahan pada langkah: 'y' + (1/x) y = x -&gt; d/dx(xy) = x^2 -&gt; xy = x^3/3 -&gt; y = x^2/3 + C'. Kunci: Konstanta C wajib muncul saat mengintegralkan x^2: xy = x^3/3 + C, sehingga y = x^2/3 + C/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi cek aljabar rutin pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan prosedur Bab 6 Subbab D. Sumber: Dawkins, Paul's Online Math Notes (Linear Equations).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan konstanta hanya pada satu suku sehingga bentuk jawabannya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan syarat awal pada solusi yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penerapan syarat awal pada solusi homogen atau solusi parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pada solusi lengkap</li>
    <li>Solusi homogen saja</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menerapkan syarat awal y(t_0) = y_0 sebelum proses integrasi selesai, atau menerapkannya pada bentuk umum sebelum menyederhanakan nilai mutlak/tanda akar, menghasilkan konstanta C atau cabang yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu selesaikan integrasi dan bentuk solusi umum terlebih dahulu (atau perhatikan tanda cabang akar/nilai mutlak saat substitusi), lalu tentukan C dari (t_0, y_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dy/dx = -x/y dengan y(0) = -3, solusi umum x^2 + y^2 = C memberi C = 9; mengambil akar positif y = +sqrt(9 - x^2) salah karena y(0) = -3 &lt; 0, wajib memilih cabang negatif y = -sqrt(9 - x^2). Latihan: Untuk dy/dx = y/x dengan y(-1) = 2, solusi umum adalah |y| = K |x| (atau y = C x). Tentukan solusi khususnya tanpa salah tanda nilai mutlak. Kunci: Karena melalui (-1, 2), C = y/x = 2/(-1) = -2, jadi y(x) = -2x pada (-infinity, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk MNA satu syarat awal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5 Subbab B dan Bab 12 Subbab C. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada jawaban yang belum lengkap lalu menyalahkan syaratnya.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan selang berlaku jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jawaban yang dipakai di luar selang berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik singular</li>
    <li>Batas selang</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan selang berlaku (interval of validity) membuat solusi dipakai melampaui asimtot vertikal (ledakan solusi) atau melampaui batas fisik model (seperti tangki kosong atau akar negatif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu selang terbuka (a, b) yang memuat t_0 tempat solusi kontinu dan terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = y^2 dengan y(0) = 1, solusi y(t) = 1/(1 - t) memberi nilai negatif y(2) = -1 secara aljabar, padahal kurva solusi dari t = 0 sudah meledak ke +infinity di t = 1 dan tidak sah dilanjutkan ke t = 2! Latihan: Mengapa solusi y(t) = 1/(1 - t) untuk y' = y^2, y(0) = 1 tidak boleh dievaluasi di t = 2? Kunci: Karena titik awal t_0 = 0 dipisahkan dari t = 2 oleh asimtot vertikal di t = 1; selang berlakunya hanyalah (-infinity, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali Bab 5 Subbab E dan Bab 9 Subbab C. Sumber: Boyce &amp; DiPrima (2012), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jawaban tanpa selang lalu memakainya di luar batas yang sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Dimensi dan Kesesuaian Model PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pemeriksaan satuan dasar. Penurunan besaran tak berdimensi secara lengkap tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memakai satuan sebagai alat pemeriksaan: memastikan kedua ruas sepadan, menebak satuan tetapan, dan menolak model yang suku-sukunya tidak sejenis.</p>

  <details>
  <summary><h3>A. Kesepadanan satuan pada kedua ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesepadanan satuan kedua ruas persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan ruas kiri</li>
    <li>Satuan tiap suku</li>
    <li>Penolakan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip homogenitas dimensional menuntut setiap suku yang dijumlahkan atau disamakan dalam suatu PDB memiliki dimensi fisik [M^a L^b T^c ...] yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>[d^k y / dt^k] = [y] / [t]^k; tiap suku pada PDB wajib berdimensi sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persamaan gerak m (dv/dt) = m g - c v^2: suku kiri [kg * m/s^2 = N]; suku m g [N]; maka suku c v^2 wajib [N = kg*m/s^2], sehingga [c] = [N / (m^2/s^2)] = kg/m. Latihan: Periksa kesepadanan satuan pada model logistik dP/dt = r P (1 - P/K) jika P dalam [individu] dan t dalam [tahun]. Kunci: Rasio P/K harus tak berdimensi sehingga [K] = [individu]; ruas kiri [individu/tahun], sehingga [r] = 1/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis dimensi mekanis/fisik dasar tanpa teorema Buckingham-Pi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2 Subbab E menjadi analisis dimensi sistematis. Sumber: Boyce &amp; DiPrima (2012), §2.3 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku bersatuan berbeda karena angkanya dianggap cukup.</p>

  </details>

  <details>
  <summary><h3>B. Menebak satuan tetapan dari model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak satuan tetapan laju dari bentuk persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapan laju</li>
    <li>Satuan waktu terbalik</li>
    <li>Tetapan pada model logistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika tetapan model (seperti k, b, c, atau K) belum diberi satuan dalam soal cerita, analisis dimensi menentukan satuan wajibnya agar persamaan konsisten secara fisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan dimensi [ruas kiri] = [konstanta] * [faktor peubah], lalu selesaikan untuk [konstanta].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hukum pendinginan dT/dt = -k(T - T_env) dengan T dalam Celsius dan t dalam jam, [dT/dt] = C/jam dan [T - T_env] = C, sehingga [k] wajib 1/jam (jam^-1). Latihan: Tentukan satuan konstanta a pada model peluruhan orde dua dC/dt = -a C^2 jika C bersatuan mol/L dan t bersatuan detik. Kunci: [dC/dt] = mol/(L*s) dan [C^2] = mol^2/L^2, maka [a] = L / (mol*s).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan dimensi, bukan nilai numerik konstanta.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A ke penentuan satuan parameter tak dikenal. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan laju tak bersatuan sehingga hasil akhirnya tidak dapat ditafsirkan.</p>

  </details>

  <details>
  <summary><h3>C. Skala waktu dan besaran khas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan skala waktu khas dari tetapan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebalikan tetapan</li>
    <li>Tafsiran waktu</li>
    <li>Perbandingan dengan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membentuk kombinasi parameter yang berdimensi waktu menghasilkan skala waktu karakteristik tau (seperti tau = 1/k pada peluruhan, tau = V/r pada tangki, atau tau = m/b pada gerak jatuh) dan besaran khas (seperti K atau v_term) yang memandu penentuan skala sumbu atau langkah numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala waktu karakteristik tau = [1 / laju_relatif]; perubahan utama sistem berlangsung pada rentang t ≈ 1*tau hingga 5*tau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tangki V = 500 L dengan debit r = 25 L/menit, tau = V/r = 20 menit; ini langsung memberi tahu kita bahwa dalam ~5*tau = 100 menit sistem sudah mencapai &gt;99% keadaan tunak, dan untuk metode Euler Buku 33 langkah h harus jauh lebih kecil dari 20 menit! Latihan: Tentukan skala waktu karakteristik tau dan suhu khas pada model dT/dt = -0.05 (T - 20), T(0) = 100. Kunci: tau = 1/0.05 = 20 satuan waktu; selisih suhu khas Delta_T = 100 - 20 = 80 C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan skala tak berdimensi (t* = t/tau) dibatasi pada satu peubah skala tanpa asimtotik pertubasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstanta waktu Bab 10D dengan pemilihan langkah numerik Buku 33. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan kecil selalu berarti proses cepat tanpa menghitung kebalikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menolak model yang tidak sepadan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak model yang gagal pemeriksaan satuan sebelum menghitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan awal</li>
    <li>Penghematan kerja</li>
    <li>Perbaikan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model PDB yang menyamakan atau menjumlahkan dua suku berdimensi berbeda (misalnya dP/dt + P^2 = t tanpa konstanta pengali berdimensi tepat) langsung tertolak oleh pemeriksaan dimensi sebelum diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap tanda (+) dan (-) serta (=) dalam persamaan; satu ketidakcocokan dimensi sudah cukup untuk menolak atau mengoreksi koefisien model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan dv/dt = g - b v (tanpa membagi b dengan massa m) memiliki ruas kiri [m/s^2] dan suku b*v [(kg/s)*(m/s) = kg*m/s^2] yang tidak sepadan; perbaikan wajibnya adalah membagi b dengan m menjadi dv/dt = g - (b/m) v. Latihan: Seorang siswa menulis model tangki dQ/dt = c_masuk - (Q/V)*r_keluar. Mengapa persamaan ini salah secara dimensi? Kunci: c_masuk bersatuan [massa/volume], sedangkan dQ/dt dan (Q/V)*r_keluar bersatuan [massa/waktu]; c_masuk lupa dikalikan r_masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dimensi tidak dapat mendeteksi kesalahan faktor angka tak berdimensi (seperti salah faktor 2 atau tanda minus).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat saring cepat pada formulasi Bab 2 dan Bab 14. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan model yang jelas tidak sepadan lalu membuang hasilnya setelah menghabiskan waktu.</p>

  </details>

  <details>
  <summary><h3>E. Batas analisis dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hal yang tidak dapat dipastikan oleh analisis dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesepadanan bukan kebenaran</li>
    <li>Tetapan tetap bebas</li>
    <li>Perlu data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas analisis dimensi: pemeriksaan satuan hanya memastikan bentuk persamaan masuk akal secara fisis, tetapi tidak dapat menentukan faktor konstanta tak berdimensi (seperti pi, 1/2, atau 0.693), tanda kestabilan, maupun solusi eksaknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analisis dimensi sebagai saringan awal, lalu lanjutkan dengan pemecahan analitik/numerik dan uji syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kedua persamaan dT/dt = +k(T - T_env) dan dT/dt = -k(T - T_env) sama-sama konsisten secara dimensi, tetapi hanya tanda minus yang benar secara termodinamika. Latihan: Mengapa analisis dimensi tidak bisa membedakan model pertumbuhan dP/dt = r P dari model peluruhan dP/dt = -r P? Kunci: Karena tanda negatif bersifat tak berdimensi sehingga dimensi kedua persamaan identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan membuka latihan terpadu Bab 16. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan model benar hanya karena satuannya sepadan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Formulasi dan Penyelesaian</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dengan penyelesaian tertutup. Penyelesaian dituntut menyertakan selang berlaku dan pemeriksaan jawaban, bukan hanya rumus akhir.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan langkah formulasi, penyelesaian, dan pemeriksaan dalam rangkaian soal berjenjang, dari model langsung sampai model yang menuntut faktor pengintegral.</p>

  <details>
  <summary><h3>A. Soal pertumbuhan dan peluruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal pertumbuhan dan peluruhan berjenjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model eksponensial</li>
    <li>Penentuan tetapan</li>
    <li>Penaksiran waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan terpadu pertumbuhan dan peluruhan menggabungkan penentuan parameter k dari dua data waktu dengan prediksi maju/mundur (seperti penanggalan radiokarbon atau pertumbuhan populasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan y(t) = y_0 e^(kt); selesaikan k = (1/t_1) ln(y_1/y_0), lalu hitung y(t_2) atau t saat y = y_target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel kayu purba mengandung 60% kadar C-14 kayu hidup (T_(1/2) = 5730 tahun). Karena lambda = (ln 2)/5730 ≈ 1.2097e-4/tahun, umurnya t = -ln(0.60) / 1.2097e-4 ≈ 0.5108 / 1.2097e-4 ≈ 4223 tahun. Latihan: Populasi bakteri tumbuh eksponensial dari 1.000 menjadi 4.000 dalam 6 jam. Berapa jumlahnya pada t = 9 jam? Kunci: Waktu ganda = 3 jam (1000-&gt;2000-&gt;4000 dalam 6 jam); pada t = 9 jam (3 kali ganda) menjadi 8.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya model eksponensial satu tahap.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 dan Bab 5 dalam soal cerita lengkap. Sumber: Strang &amp; Herman (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan tetapan dari besaran akhir tanpa memperhatikan waktu yang bersesuaian.</p>

  </details>

  <details>
  <summary><h3>B. Soal tangki dengan volume berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal tangki yang menuntut faktor pengintegral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju masuk dan keluar berbeda</li>
    <li>Faktor bergantung waktu</li>
    <li>Konsentrasi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal tangki dengan volume berubah V(t) = V_0 + (r_masuk - r_keluar) t menghasilkan koefisien P(t) = r_keluar / V(t) yang bergantung pada waktu sehingga faktor pengintegralnya berbentuk pangkat (V(t))^m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>mu(t) = exp(integral [r_keluar / (V_0 + Delta_r * t)] dt) = (V_0 + Delta_r * t)^(r_keluar / Delta_r), dengan Delta_r = r_masuk - r_keluar != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki 100 L berisi 20 kg garam dialiri larutan 0.5 kg/L dengan r_masuk = 4 L/menit dan r_keluar = 2 L/menit: V(t) = 100 + 2t, dQ/dt + [2/(100+2t)] Q = 2. Faktor pengintegral mu(t) = 100 + 2t memberi d/dt[(100+2t)Q] = 2(100+2t) =&gt; (100+2t)Q = (100+2t)^2/2 + C. Dengan Q(0)=20: 2000 = 5000 + C -&gt; C = -3000, jadi Q(t) = 0.5*(100+2t) - 3000/(100+2t). Latihan: Dengan rumus Q(t) tersebut, hitung konsentrasi C(50) = Q(50)/V(50) pada t = 50 menit (saat V = 200 L). Kunci: Q(50) = 0.5*(200) - 3000/200 = 100 - 15 = 85 kg; C(50) = 85/200 = 0.425 kg/L.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku hingga kapasitas maksimum tangki tercapai (atau hingga tangki kosong jika r_keluar &gt; r_masuk).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2B, Bab 6, dan Bab 10C secara penuh. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap volume tetap sehingga faktor pengintegralnya menjadi salah.</p>

  </details>

  <details>
  <summary><h3>C. Soal nilai awal dengan syarat tak lazim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah nilai awal dengan titik awal bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal t₀</li>
    <li>Konstanta</li>
    <li>Selang berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal nilai awal dengan syarat tak lazim (seperti syarat di t_0 != 0, syarat asimtotik lim_{t-&gt;infinity} y(t) = L, atau syarat pada turunan y'(0)) menguji keluwesan penentuan konstanta C serta pemeriksaan keberadaan/keunikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari solusi umum terlebih dahulu, lalu terjemahkan syarat batas/asimtotik menjadi persamaan untuk C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari solusi y' + 2y = 6 e^(-t) yang tetap terbatas saat t -&gt; -infinity: solusi umumnya y(t) = 6 e^(-t) + C e^(-2t); karena e^(-2t) meledak saat t -&gt; -infinity (sementara e^(-t) juga meledak, jadi ubah ke t -&gt; +infinity atau syarat y'(0) = 0!). Untuk y'(0) = 0: y'(t) = -6 e^(-t) - 2C e^(-2t) -&gt; -6 - 2C = 0 =&gt; C = -3, jadi y(t) = 6 e^(-t) - 3 e^(-2t). Latihan: Tentukan C pada solusi umum y(x) = C e^(-x) + e^(2x) dari PDB y' + y = 3 e^(2x) jika diketahui garis singgung kurva di x = 0 mendatar (y'(0) = 0). Kunci: y'(x) = -C e^(-x) + 2 e^(2x); y'(0) = -C + 2 = 0 =&gt; C = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Masih tetap satu kondisi penentu karena PDB berorde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 5 dan Bab 9. Sumber: Boyce &amp; DiPrima (2012), §2.1 &amp; §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan t = 0 padahal titik awalnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>D. Soal logistik dengan data terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal logistik yang hanya memberi dua keterangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya tampung</li>
    <li>Tetapan laju</li>
    <li>Penaksiran waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal logistik dengan data terbatas menuntut penentuan kedua parameter r dan K (atau K dari asimtot/titik belok) menggunakan 2-3 titik data observasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan P(t) = K / (1 + A e^(-rt)) dengan A = (K - P_0)/P_0; bila K diketahui dari batas daya dukung, satu titik data (t_1, P_1) cukup untuk mencari r = -(1/t_1) ln[(K/P_1 - 1)/A].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Populasi berdaya dukung K = 500 bermula dari P_0 = 50 (A = 9) dan mencapai P(4) = 125. Maka 125 = 500/(1 + 9 e^(-4r)) =&gt; 1 + 9 e^(-4r) = 4 =&gt; e^(-4r) = 1/3 =&gt; r = (ln 3)/4 ≈ 0.2747 per tahun. Latihan: Dengan data tersebut, tanpa menghitung ulang r, berapakah P(8)? (Petunjuk: e^(-8r) = (e^(-4r))^2). Kunci: e^(-8r) = (1/3)^2 = 1/9, sehingga P(8) = 500 / (1 + 9*(1/9)) = 500/2 = 250 (tepat di titik belok K/2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi parameter deterministik dari titik eksak (tanpa pencocokan kuadrat terkecil).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4 secara terbalik dari data ke parameter. Sumber: Strang &amp; Herman (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan r dari data tanpa memperhatikan titik belok sehingga nilainya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Soal mandiri: memilih model untuk keterangan baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model yang sesuai untuk keterangan yang belum pernah dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan keterangan</li>
    <li>Pemilihan model</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal mandiri melatih pembaca membaca narasi baru tanpa label bab, menyusun PDB dari nol, memeriksa satuan, memilih metode (terpisahkan, linear, atau kualitatif), menyelesaikan, dan melakukan pemeriksaan 3 langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur 5 langkah: Rumuskan PDB + Syarat Awal -&gt; Cek Dimensi -&gt; Pilih Metode &amp; Selesaikan -&gt; Tentukan C &amp; Selang -&gt; Verifikasi 3 Langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Suatu kolam 1000 L tercemar 50 kg limbah. Air bersih mengalir masuk dan keluar 20 L/menit. Kapan limbah tersisa 5 kg?' Model: dQ/dt = -(20/1000)Q = -0.02 Q, Q(0) = 50 -&gt; Q(t) = 50 e^(-0.02t). Untuk Q = 5: e^(-0.02t) = 0.1 =&gt; t = (ln 10)/0.02 ≈ 115.13 menit. Latihan: Suatu benda 20 C dipanaskan di oven 200 C dan mencapai 80 C dalam 10 menit. Tulis model Newton dan tentukan e^(-10k). Kunci: dT/dt = -k(T - 200), T(0)=20 -&gt; T(t) = 200 - 180 e^(-kt); T(10) = 80 =&gt; 180 e^(-10k) = 120 =&gt; e^(-10k) = 2/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Masih dibatasi pada satu PDB orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan tinjauan menyeluruh Bab 17. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model paling dikenal tanpa memeriksa kata kunci pada keterangannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Terpadu PDB Orde Satu</h2></summary>

<p><strong>Batas bab:</strong> Tinjauan bersifat ringkasan dan tidak menambah metode baru. Rincian tiap metode tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh gagasan Buku 35 dalam satu peta: jenis persamaan, metode yang sesuai, dan pemeriksaan yang wajib dilakukan.</p>

  <details>
  <summary><h3>A. Peta jenis persamaan dan metodenya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis persamaan orde satu ke metode penyelesaian yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terpisah</li>
    <li>Linear</li>
    <li>Autonom</li>
    <li>Langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta jenis persamaan memetakan setiap PDB orde satu ke metode paling efisien: Integrasi langsung (y' = f(x)), Pemisahan peubah (y' = f(x)g(y) atau autonom), Faktor pengintegral (y' + P(x)y = Q(x)), atau Substitusi (homogen F(y/x) / u = ax+by / Bernoulli).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagram alir klasifikasi: Cek linearitas -&gt; Cek pemisahan peubah -&gt; Cek substitusi homogen/Bernoulli -&gt; Jika tidak terintegralkan analitik, pakai bidang arah (Bab 8) atau Euler (Buku 33).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' + y/x = x^2 (linear, mu = x); y' = (x^2 + 1)/(y + 2) (terpisahkan); y' = sin(x y) (tak terintegralkan analitik -&gt; analisis bidang arah / Euler). Latihan: Petakan metode untuk (a) y' = y(1 - y), (b) y' + 3y = sin(x), (c) x y' = y + sqrt(x^2 + y^2). Kunci: (a) Terpisahkan (dan autonom); (b) Faktor pengintegral mu = e^(3x); (c) Substitusi homogen v = y/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya metode yang dicakup dalam Buku 35.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1, 3, 4, 6, 8, 12, dan 13. Sumber: Boyce &amp; DiPrima (2012), §2.1-2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor pengintegral pada persamaan yang cukup dipisah sehingga pekerjaannya berlipat.</p>

  </details>

  <details>
  <summary><h3>B. Peta model dan besaran yang dituntaskan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan gejala nyata ke model yang telah dibahas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan dan peluruhan</li>
    <li>Pendinginan</li>
    <li>Pencampuran</li>
    <li>Gerak dengan hambatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta model merangkum lima keluarga model terapan Buku 35 (eksponensial, logistik, tangki pencampuran, peluruhan/reaksi kimia, serta pendinginan Newton &amp; gerak jatuh) beserta besaran kunci yang biasanya dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eksponensial (T_d, T_(1/2)); Logistik (K, titik belok K/2); Tangki (Q(t), C_ss, tau = V/r); Pendinginan (T(t), k); Gerak jatuh (v(t), v_term = mg/b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Semua model berstruktur dy/dt = -a(y - y_ss) memiliki pola solusi tunggal y(t) = y_ss + (y_0 - y_ss) e^(-at) dengan konstanta waktu tau = 1/a! Latihan: Tunjukkan bahwa model pendinginan dT/dt = -k(T - T_env) dan model tangki dQ/dt = c_in r - (r/V)Q memiliki struktur matematis yang identik. Kunci: Keduanya berbentuk dy/dt = -a(y - y_ss) dengan a = k, y_ss = T_env pada pendinginan dan a = r/V, y_ss = c_in*V pada tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya model satu kompartemen orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan struktur di balik aplikasi Bab 3, 4, 10, dan 11. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model pertumbuhan untuk gejala yang sebenarnya dibatasi daya tampung.</p>

  </details>

  <details>
  <summary><h3>C. Peta pemeriksaan wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemeriksaan wajib bagi setiap jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi</li>
    <li>Syarat awal</li>
    <li>Selang berlaku</li>
    <li>Kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta pemeriksaan wajib menyatukan lima pemeriksaan sebelum hasil PDB diterima: cek dimensi, cek syarat Picard-Lindelof, cek solusi keseimbangan yang terbuang, substitusi balik (eksplisit/implisit), dan cek syarat awal + asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>5 Cek Wajib: [1] Dimensi; [2] Domain &amp; keunikan di (t_0, y_0); [3] Akar g(y) = 0; [4] Substitusi ke PDB; [5] y(t_0) = y_0 &amp; selang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = 2x y^2, y(0) = -1: cek domain aman, solusi keseimbangan y = 0 bukan solusi MNA ini, solusi y = -1/(x^2 + 1) terverifikasi y' = 2x/(x^2+1)^2 = 2x y^2, y(0) = -1, selang berlaku seluruh R (karena x^2 + 1 &gt;= 1). Latihan: Sebutkan dua pemeriksaan yang paling penting ketika menyelesaikan PDB y' = (y - 2)/(x - 1) dengan y(0) = 0. Kunci: (1) Domain/keunikan: x = 1 adalah titik diskontinuitas sehingga selang berlaku terbatas pada (-infinity, 1); (2) uji akar g(y) = 0 (y = 2) dan substitusi y(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar verifikasi tingkat sarjana awal.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7, 9, 12E, dan 15. Sumber: Strang &amp; Herman (2016), §4.1-4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan selang sehingga jawaban dipakai di luar batasnya.</p>

  </details>

  <details>
  <summary><h3>D. Peta kesalahan yang paling sering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan yang paling sering muncul dan gejalanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tanda</li>
    <li>Konstanta hilang</li>
    <li>Pembagi nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kesalahan paling sering mengelompokkan jebakan klasik Bab 14 (salah tanda laju, lupa + C sebelum dibagi mu, menghilangkan solusi g(y) = 0, salah cabang akar/nilai mutlak, dan mengabaikan selang berlaku).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta ini sebagai daftar periksa diagnosis ketika hasil substitusi balik tidak cocok atau perilaku fisis aneh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hasil hitung tangki melampaui konsentrasi masuk c_masuk atau menjadi negatif, langsung periksa tanda P(t) dalam mu(t) dan penentuan C di t = 0. Latihan: Kesalahan mana dari daftar Bab 14 yang menyebabkan hilangnya solusi y = 0 pada y' = x y^(1/2)? Kunci: Membagi kedua ruas dengan y^(1/2) tanpa memeriksa akar pembagi y = 0 (Bab 14B).</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup ringkasan mutu sebelum melihat jembatan ke orde tinggi Bab 18. Sumber: Dawkins, Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.</p>

  </details>

  <details>
  <summary><h3>E. Peta batas cakupan buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas cakupan Buku 35 dan ke mana topik lanjutan berpindah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu</li>
    <li>Orde tinggi</li>
    <li>Sistem</li>
    <li>Teori lanjut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta batas cakupan Buku 35 menegaskan topik yang dituntaskan di buku ini (PDB orde satu analitik, kualitatif, pemodelan dasar) dan topik yang secara eksplisit diserahkan ke Buku 36 (orde dua &amp; tinggi), Buku 37 (sistem PDB), serta cabang Persamaan Diferensial (Laplace, deret kuasa, PDP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cakupan Buku 35 = PDB Orde 1 (1 persamaan, 1 fungsi tak diketahui y(t)); di luar itu masuk Buku 36-37 dan cabang PD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan pegas teredam m x'' + c x' + k x = 0 berorde 2 dan sistem mangsa-pemangsa (dx/dt, dy/dt) memiliki dua peubah tak bebas, sehingga keduanya berada di luar cakupan Buku 35 dan dilanjutkan di Buku 36-37. Latihan: Tentukan apakah y'' + 4y = cos(t) dan x y' + y = sin(x) termasuk cakupan Buku 35. Kunci: x y' + y = sin(x) termasuk cakupan Buku 35 (linear orde 1); y'' + 4y = cos(t) berorde 2 sehingga masuk Buku 36.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas antar-buku dalam Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan langsung mengantar jembatan konseptual Bab 18. Sumber: Strang &amp; Herman (2016), §4.1; Boyce &amp; DiPrima (2012), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan metode orde satu pada persamaan orde dua sehingga jawabannya tidak lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Jembatan ke PDB Orde Lebih Tinggi dan Sistem</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar. Metode penyelesaian orde tinggi tidak diturunkan di sini, melainkan pada Buku 36.</p>

<p><strong>Catatan:</strong> Bab ini menyiapkan pembaca untuk Buku 36 dan Buku 37: menjelaskan apa yang berubah ketika orde naik, dan bagaimana satu persamaan orde dua dapat ditulis sebagai dua persamaan orde satu.</p>

  <details>
  <summary><h3>A. Apa yang berubah ketika orde naik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan pokok antara persamaan orde satu dan orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua konstanta</li>
    <li>Dua syarat awal</li>
    <li>Perilaku berosilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika orde PDB naik dari satu ke dua (atau n), jumlah konstanta sembarang dalam solusi umum naik menjadi dua (C_1, C_2) dan MNA membutuhkan dua syarat awal (y(t_0) dan y'(t_0)), serta muncul fenomena osilasi periodik (sin, cos) yang tidak mungkin terjadi pada PDB autonom orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Orde 2: y'' = f(t, y, y'), dengan 2 syarat awal y(t_0) = y_0, y'(t_0) = v_0; solusi umum berbentuk y = c_1 y_1(t) + c_2 y_2(t) untuk kasus linear homogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan y' + y = 0 (solusi C e^(-t), selalu monoton menuju 0) dengan y'' + y = 0 (solusi c_1 cos(t) + c_2 sin(t), berosilasi harmonik!). Latihan: Mengapa solusi PDB autonom orde satu dy/dt = f(y) tidak pernah bisa berosilasi periodik? Kunci: Karena pada garis fase 1D, jika f(y) &gt; 0 solusi hanya bisa naik monoton dan tidak pernah berbalik arah turun tanpa memotong dirinya sendiri (melanggar keunikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan konseptual tanpa teknik akar karakteristik penuh (milik Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jembatan dari Buku 35 menuju Buku 36. Sumber: Boyce &amp; DiPrima (2012), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi satu syarat awal pada persamaan orde dua sehingga solusinya belum tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Menuliskan persamaan orde dua sebagai sistem orde satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah satu persamaan orde dua menjadi dua persamaan orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah baru</li>
    <li>Hubungan turunan</li>
    <li>Sistem yang setara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap PDB orde dua y'' = f(t, y, y') dapat diubah secara eksak menjadi sistem dua PDB orde satu dengan mendefinisikan peubah keadaan posisi x_1 = y dan kecepatan x_2 = y'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>x_1 = y, x_2 = y' =&gt; x_1' = x_2 dan x_2' = f(t, x_1, x_2), dengan syarat awal x_1(t_0) = y_0, x_2(t_0) = v_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan osilator teredam y'' + 2 y' + 5 y = 0 dengan y(0) = 1, y'(0) = 0 diubah menjadi sistem orde satu: x_1' = x_2, x_2' = -5 x_1 - 2 x_2, dengan x_1(0) = 1, x_2(0) = 0. Latihan: Ubah PDB orde dua nonlinear y'' + sin(y) = 0 (pendulum) menjadi sistem dua PDB orde satu. Kunci: Tetapkan x_1 = y dan x_2 = y'; sistemnya adalah x_1' = x_2 dan x_2' = -sin(x_1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengubahan bentuk persamaan tanpa metode matriks nilai eigen (milik Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 35 dengan metode Euler vektor/sistem dan Buku 37. Sumber: Boyce &amp; DiPrima (2012), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah baru tanpa menuliskan turunannya sehingga sistemnya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa sistem diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keadaan yang menuntut sistem persamaan, bukan satu persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang saling terkait</li>
    <li>Model dua populasi</li>
    <li>Model mekanis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem PDB diperlukan ketika dua atau lebih besaran saling bergantung secara simultan (misalnya populasi pemangsa dan mangsa, dua tangki terhubung, atau konsentrasi reaksi berantai A -&gt; B -&gt; C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem 2D: dx/dt = f(t, x, y), dy/dt = g(t, x, y), dengan x(t_0) = x_0 dan y(t_0) = y_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tangki A dan B yang saling memompa larutan, laju perubahan garam di A bergantung pada konsentrasi di B dan sebaliknya: dQ_A/dt = -r_1 Q_A/V_A + r_2 Q_B/V_B, sehingga tidak bisa diselesaikan terpisah sebagai satu PDB orde satu. Latihan: Jelaskan mengapa model penyebaran penyakit SIR (Susceptible-Infected-Recovered) membutuhkan sistem PDB alih-alih satu PDB orde satu. Kunci: Karena laju pertambahan orang terinfeksi dI/dt bergantung pada jumlah rentan S sekaligus jumlah terinfeksi I (interaksi dua peubah).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan motivasi pemodelan sistem tanpa analisis bidang fase 2D penuh (Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung menuju Buku 37 (Sistem PDB). Sumber: Boyce &amp; DiPrima (2012), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan model satu besaran pada gejala yang jelas melibatkan dua besaran.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil orde tinggi secara kualitatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara membaca perilaku solusi orde tinggi tanpa menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai keseimbangan</li>
    <li>Arah gerak</li>
    <li>Osilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan kualitatif pada orde tinggi dan sistem mengamati jenis perilaku solusi yang mungkin muncul: osilasi teredam, osilasi tak teredam, resonansi, serta kestabilan titik keseimbangan pada bidang fase (x_1, x_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem x_1' = x_2, x_2' = f(x_1, x_2), titik keseimbangan terjadi saat kecepatan x_2 = 0 dan percepatan f(x_1, 0) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pendulum x_1' = x_2, x_2' = -sin(x_1), titik keseimbangan di (0, 0) (menggantung ke bawah) bersifat stabil (pusat osilasi), sedangkan di (pi, 0) (tegak lurus ke atas) bersifat tak stabil. Latihan: Tentukan titik keseimbangan sistem pegas x_1' = x_2, x_2' = -4 x_1 - 0.5 x_2. Kunci: x_2 = 0 dan -4 x_1 = 0 =&gt; titik keseimbangan tunggal di (x_1, x_2) = (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya interpretasi fisis dasar tanpa perhitungan nilai eigen matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pemikiran kualitatif Bab 8 ke dua dimensi. Sumber: Boyce &amp; DiPrima (2012), §7.1 &amp; §9.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua solusi orde tinggi menuju keseimbangan seperti pada orde satu.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan daftar pertanyaan sebelum lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pertanyaan yang perlu dijawab sebelum mempelajari orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah syarat awal</li>
    <li>Bentuk solusi</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pertanyaan penuntun sebelum melangkah ke Buku 36-37 merangkum kesiapan konsep prasyarat: penguasaan faktor pengintegral, sifat linearitas, masalah nilai awal, aljabar eksponensial/trigonometri, serta kemampuan mengubah orde dua menjadi sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist prasyarat lanjut: (1) PDB linear orde 1? (2) MNA &amp; keunikan? (3) Substitusi e^(rt)? (4) Konversi orde-2 ke sistem?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertanyaan kunci menuju Buku 36: 'Jika y' = r y bersolusi e^(rt), bagaimana tebakan y = e^(rt) bekerja pada a y'' + b y' + c y = 0 dan apa artinya jika r berupa bilangan kompleks?' Latihan: Mengapa penguasaan rumus Euler e^(i*theta) = cos(theta) + i sin(theta) (juga dibahas di Buku 34 Bab 18) penting sebelum masuk ke Buku 36? Kunci: Karena akar kompleks persamaan karakteristik pada pegas tak teredam/teredam lemah menghasilkan solusi osilasi cos dan sin lewat rumus Euler.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 34 dan Buku 35 sebagai persiapan Buku 36. Sumber: Boyce &amp; DiPrima (2012), §3.1-3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke orde tinggi tanpa menyadari bahwa jumlah syarat awalnya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Memformulasikan dan Menyelesaikan Model Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu gejala pendinginan. Pola pengerjaannya dapat dipindahkan ke gejala lain, tetapi tidak dibahas sebagai prosedur umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu penyelesaian lengkap: dari keterangan nyata menjadi model, penyelesaian, penentuan tetapan dari data, sampai tafsiran hasil.</p>

  <details>
  <summary><h3>A. Membaca keterangan dan menetapkan besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah keterangan menjadi besaran yang jelas beserta satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang berubah</li>
    <li>Satuan</li>
    <li>Keterangan yang tidak dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap awal studi kasus membaca narasi masalah nyata, mengidentifikasi peubah bebas t dan tak bebas y(t) beserta satuannya, serta mencatat seluruh nilai awal dan kondisi batas yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel besaran: Simbol | Arti Fisis | Satuan | Nilai Awal / Data Diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Studi kasus peluruhan suhu minuman di ruang ber-AC: t = waktu [menit], T(t) = suhu minuman [C], T_env = 22 C, T(0) = 92 C, dan data uji T(15) = 57 C. Latihan: Identifikasi besaran, satuan, dan data awal dari narasi: 'Tangki 400 L berisi air bersih dialiri larutan gula 0.25 kg/L dengan debit masuk dan keluar masing-masing 8 L/menit'. Kunci: t [menit], Q(t) = massa gula [kg], V = 400 L (konstan), Q(0) = 0 kg, c_in = 0.25 kg/L, r = 8 L/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya studi kasus satu peubah tak bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai studi kasus penutup Bab 19. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan semua angka yang disebut keterangan tanpa memilah yang relevan.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model dan asumsinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model pendinginan beserta asumsi yang mendasarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum pendinginan</li>
    <li>Suhu lingkungan tetap</li>
    <li>Pengadukan suhu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pemodelan menyusun PDB berdasarkan hukum laju yang berlaku (neraca massa, pendinginan Newton, atau laju reaksi/populasi), menuliskan asumsi eksplisit, dan menguji kesepadanan dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis PDB + syarat awal + daftar asumsi + cek dimensi [ruas kiri] = [ruas kanan].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk studi kasus minuman di ruang 22 C: dT/dt = -k(T - 22), T(0) = 92, dengan asumsi T_env = 22 C konstan dan suhu minuman seragam; cek dimensi [C/menit] = [1/menit]*[C] (sepadan!). Latihan: Susun PDB, syarat awal, dan cek dimensi untuk kasus tangki gula 400 L dari Subbab A. Kunci: dQ/dt = 0.25*8 - (Q/400)*8 = 2 - 0.02 Q, Q(0) = 0; dimensi kedua ruas [kg/menit].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah faktor gangguan eksternal tak terukur.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2 dan Bab 15 dalam studi kasus. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model di luar asumsinya lalu menyimpulkan modelnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan tetapan dari data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tetapan model dari dua pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik data</li>
    <li>Logaritma nisbah</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap kalibrasi menentukan konstanta integrasi C dari syarat awal serta tetapan model (seperti k) dari data pengamatan kedua, lalu menuliskan solusi eksplisit lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan PDB -&gt; substitusi T(0) untuk C -&gt; substitusi T(t_1) untuk k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dT/dt = -k(T - 22), T(0) = 92 memberi T(t) = 22 + 70 e^(-kt). Data T(15) = 57 memberi 57 = 22 + 70 e^(-15k) =&gt; e^(-15k) = 35/70 = 0.5 =&gt; k = (ln 2)/15 ≈ 0.04621 menit^-1, sehingga T(t) = 22 + 70 * (0.5)^(t/15). Latihan: Untuk tangki gula dQ/dt + 0.02 Q = 2, Q(0) = 0, tentukan solusi eksplisit Q(t). Kunci: Faktor pengintegral mu(t) = e^(0.02t); e^(0.02t) Q = 100 e^(0.02t) + C; Q(0) = 0 -&gt; C = -100; jadi Q(t) = 100 (1 - e^(-0.02 t)) kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi deterministik tanpa pencocokan statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5, Bab 6, dan Bab 11B. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma suhu, bukan selisih suhu, sehingga tetapannya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Menjawab pertanyaan yang diajukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjawab pertanyaan waktu atau suhu dari model yang sudah ditentukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu mencapai suhu</li>
    <li>Suhu pada waktu tertentu</li>
    <li>Ketelitian jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pemecahan masalah menggunakan solusi eksplisit T(t) atau Q(t) untuk menjawab seluruh pertanyaan spesifik studi kasus (nilai pada waktu tertentu, waktu pencapaian target, dan keadaan tunak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi t_target untuk mencari y(t_target), atau balikkan rumus y(t) = y_target menggunakan logaritma untuk mencari t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model minuman T(t) = 22 + 70*(0.5)^(t/15): (a) suhu pada t = 30 menit adalah T(30) = 22 + 70*(0.25) = 39.5 C; (b) waktu mencapai T = 30 C: 8 = 70*(0.5)^(t/15) =&gt; t = 15 * ln(8/70)/ln(0.5) ≈ 46.94 menit. Latihan: Pada tangki gula Q(t) = 100(1 - e^(-0.02 t)), hitung berapa menit hingga konsentrasi tangki mencapai 0.15 kg/L (Q = 60 kg). Kunci: 60 = 100(1 - e^(-0.02 t)) =&gt; e^(-0.02 t) = 0.4 =&gt; t = -(ln 0.4)/0.02 ≈ 45.81 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawaban dibulatkan wajar sesuai ketelitian data awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan aplikatif dari Subbab A. Sumber: Boyce &amp; DiPrima (2012), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jawaban dengan banyak angka padahal tetapan hanya diketahui dari dua titik.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa dan menafsirkan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil model dan menafsirkannya dalam bahasa gejala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat</li>
    <li>Nilai keseimbangan</li>
    <li>Tafsiran fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap verifikasi dan penafsiran memeriksa solusi akhir dengan substitusi balik ke PDB, memeriksa syarat awal/data uji, mengecek batas asimtotik, serta menafsirkan keterbatasan model di dunia nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: [1] dT/dt + k(T - T_env) == 0; [2] T(0) == T_0 &amp; T(t_1) == T_1; [3] lim_{t-&gt;infinity} T(t) == T_env; [4] Catat batas validitas asumsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T(t) = 22 + 70 e^(-0.04621 t): T'(t) = -0.04621*(70 e^(-0.04621t)) = -0.04621*(T - 22) (cocok!), T(0) = 92, T(15) = 57, dan saat t -&gt; infinity suhu menuju 22 C (suhu ruang). Catatan fisis: bila AC dimatikan sehingga T_env berubah, model k konstan tidak lagi akurat. Latihan: Lakukan pemeriksaan tiga langkah pada solusi tangki Q(t) = 100(1 - e^(-0.02 t)) untuk dQ/dt + 0.02 Q = 2, Q(0) = 0. Kunci: (1) Q'(t) + 0.02 Q = 2 e^(-0.02t) + 0.02*(100 - 100 e^(-0.02t)) = 2 (cocok!); (2) Q(0) = 0 (cocok!); (3) lim Q(t) = 100 kg =&gt; C_ss = 100/400 = 0.25 kg/L = c_masuk (selaras!).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi analitik dan fisis lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh daftar periksa Bab 7 dan Bab 17C. Sumber: Strang &amp; Herman (2016), §4.1 &amp; §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil tanpa menyebut batas keberlakuan asumsinya.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat berisi model, tetapan, jawaban, dan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model dan asumsi</li>
    <li>Tetapan hasil hitung</li>
    <li>Jawaban dan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat studi kasus merangkum definisi peubah, formulasi PDB &amp; asumsi, kalibrasi parameter, jawaban numerik beserta verifikasi tiga langkah, serta catatan transisi ke PDB orde tinggi dan sistem (Buku 36-37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 5 bagian: (1) Peubah &amp; Data; (2) Model PDB, Asumsi &amp; Dimensi; (3) Solusi Analitik &amp; Kalibrasi; (4) Jawaban Pertanyaan; (5) Verifikasi &amp; Kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan lengkap studi kasus pendinginan minuman merangkum dT/dt = -0.04621(T - 22), T(t) = 22 + 70 e^(-0.04621 t), suhu 39.5 C pada menit ke-30, waktu turun ke 30 C sekitar 46.9 menit, serta seluruh verifikasi terpenuhi. Latihan: Susun ringkasan eksekutif 3 kalimat untuk hasil studi kasus tangki gula 400 L dari Subbab A-E. Kunci: Tangki 400 L dimodelkan oleh dQ/dt + 0.02 Q = 2 dengan Q(0) = 0, menghasilkan solusi terverifikasi Q(t) = 100(1 - e^(-0.02t)) kg. Konsentrasi meningkat monoton dari 0 menuju keadaan tunak 0.25 kg/L dengan konstanta waktu 50 menit, dan mencapai 0.15 kg/L (60 kg) pada t ≈ 45.81 menit. Hasil lulus pemeriksaan substitusi langsung, syarat awal, kesepadanan satuan, dan batas asimtotik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 35; PDB orde dua ke atas dan sistem dilanjutkan pada Buku 36 dan Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 dan Buku 35 secara tuntas sebagai pintu gerbang menuju Buku 36. Sumber: Strang &amp; Herman (2016), §4.1-4.5; Boyce &amp; DiPrima (2012), §1.1-2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jawaban tanpa model dan asumsinya sehingga tidak dapat diperiksa.</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em> (Bab 4: Introduction to Differential Equations, §4.1-4.5). OpenStax, Rice University. (<a href="https://assets.openstax.org/oscms-prodcms/media/documents/calculus-volume-2_-_WEB.pdf">OpenStax Calculus Vol. 2 PDF</a>)</li>
  <li>Boyce, W. E., &amp; DiPrima, R. C. (2012). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-10, Bab 1-2 &amp; §7.1). John Wiley &amp; Sons. (<a href="http://anggtwu.net/tmp/boyce-diprima__cap2.pdf">Materi Bab 2 Boyce &amp; DiPrima</a>)</li>
  <li>Dawkins, P. <em>Paul's Online Math Notes: Differential Equations (First Order DEs)</em>. Lamar University. (<a href="https://tutorial.math.lamar.edu/Classes/DE/FirstOrder.aspx">tutorial.math.lamar.edu</a>)</li>
</ul>
