<h1>Analisis Bifurkasi: Saddle-Node, Transkritikal, dan Hopf</h1>

<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> bifurkasi saddle-node, transkritikal, serta Hopf beserta diagram perubahan parameter; bifurkasi garis fase orde satu dasarnya menjadi milik Buku 03, siklus batas serta Poincare-Bendixsonnya menjadi milik Buku 24, kekacauan serta sensitivitas syarat awalnya menjadi milik Buku 26.</p>
<ol>
<li>Bab 1: Gagasan bifurkasi</li>
<li>Bab 2: Bifurkasi saddle-node</li>
<li>Bab 3: Bifurkasi transkritikal</li>
<li>Bab 4: Bifurkasi garpu</li>
<li>Bab 5: Bifurkasi Hopf</li>
<li>Bab 6: Menentukan nilai parameter kritis</li>
<li>Bab 7: Diagram bifurkasi satu parameter</li>
<li>Bab 8: Membaca diagram bifurkasi</li>
<li>Bab 9: Jenis Hopf superkritis dan subkritis</li>
<li>Bab 10: Bifurkasi pada model berparameter dua</li>
<li>Bab 11: Tafsiran bifurkasi pada model nyata</li>
<li>Bab 12: Tabel jenis bifurkasi</li>
<li>Bab 13: Kesalahan umum bifurkasi</li>
<li>Bab 14: Latihan saddle-node</li>
<li>Bab 15: Latihan Hopf</li>
<li>Bab 16: Soal cerita perubahan perilaku model</li>
<li>Bab 17: Menaksir ambang parameter</li>
<li>Bab 18: Kajian kasus ambang populasi panen</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan bifurkasi</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan konsep bifurkasi sebagai perubahan kualitatif struktur potret fase (jumlah atau kestabilan titik setimbang maupun siklus batas) saat parameter kontrol digeser melewati nilai kritis.</p>
<details>
<summary><h3>A. Perubahan perilaku saat parameter berubah</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi perubahan kualitatif (topological nonequivalence) ketika satu parameter riil r berubah terus-menerus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran kuantitatif posisi titik setimbang dari peristiwa bifurkasi sejati.</p>
<h4>Poin bahasan</h4><p>dx/dt = f(x; r); titik setimbang x* memenuhi f(x*; r) = 0; nilai kritis r_c.</p>
<h4>Definisi &amp; notasi</h4><p>Bifurkasi terjadi di r = r_c apabila potret fase untuk r &lt; r_c tidak ekuivalen secara topologis dengan potret fase untuk r &gt; r_c.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari semua akar f(x; r) = 0; (2) cek tanda f'(x*; r) atau nilai eigen Jacobian; (3) identifikasi nilai r tempat jumlah akar atau tanda bagian riil nilai eigen berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dx/dt = -x + r, titik setimbang x* = r hanya bergeser mulus dan f'(x*) = -1 selalu negatif: tidak ada bifurkasi. Sebaliknya, pada dx/dt = r + x^2, untuk r &lt; 0 ada dua titik setimbang, di r = 0 hanya satu, dan untuk r &gt; 0 tidak ada: terjadi bifurkasi di r_c = 0. Latihan: Apakah dx/dt = -2x + 3r mengalami bifurkasi? Kunci: Tidak, karena selalu ada tepat satu titik setimbang stabil x* = 1,5r untuk semua r riil.</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep bifurkasi satu parameter pada sistem otonom.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh klasik model pergeseran parameter di Subbab B. Sumber: Strogatz (2024), Ch. 3.0.</p>
<h4>Kesalahan umum</h4><p>Mengira setiap perubahan posisi numerik x*(r) otomatis merupakan bifurkasi.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menelusuri perubahan potret fase dx/dt = r - x^2 saat r digeser dari -1, ke 0, hingga +1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah titik setimbang dan kestabilannya pada ketiga nilai parameter tersebut.</p>
<h4>Poin bahasan</h4><p>Akar x* = +/- sqrt(r) untuk r &gt;= 0; turunan f'(x) = -2x.</p>
<h4>Definisi &amp; notasi</h4><p>Pada r = 0, akar f(x) = 0 dan turunannya f'(x) = 0 terpenuhi serentak (titik setimbang non-hiperbolik).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan r = -1, 0, +1 ke f(x) = r - x^2 lalu evaluasi tanda f'(x*) di tiap akar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = -1: -1 - x^2 &lt; 0 selalu, tidak ada titik setimbang. Untuk r = 0: satu titik setengah-stabil x* = 0 (aliran selalu ke kiri). Untuk r = +1: x* = +1 stabil (f'(1) = -2 &lt; 0) dan x* = -1 tak stabil (f'(-1) = +2 &gt; 0). Latihan: Berapa posisi dan kestabilan titik setimbang saat r = 4? Kunci: x* = +2 stabil (f' = -4) dan x* = -2 tak stabil (f' = +4).</p>
<h4>Batas Cakupan</h4><p>Analisis tiga rezim parameter pada sistem orde satu.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan x* = 0 pada r = 0 sebagai stabil penuh padahal perturbasi negatif menjauh.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi syarat non-hiperbolisitas sebagai penanda wajib munculnya kandidat titik bifurkasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan uji f(x*; r_c) = 0 sekaligus f'(x*; r_c) = 0 untuk menyaring nilai r_c.</p>
<h4>Poin bahasan</h4><p>Syarat perlu 1D: f(x*; r_c) = 0 dan df/dx(x*; r_c) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Selama f'(x*; r) tak nol, Teorema Fungsi Implisit menjamin cabang x*(r) tetap tunggal dan kestabilannya tak berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung df/dx, selesaikan f = 0 dan df/dx = 0 secara simultan untuk pasangan (x_c, r_c).</p>
<h4>Contoh &amp; latihan</h4><p>Pada f(x; r) = r - x^2: df/dx = -2x = 0 memberi x_c = 0. Substitusi ke r - x^2 = 0 menghasilkan r_c = 0. Latihan: Tentukan pasangan (x_c, r_c) untuk f(x; r) = r + x^2 - 4x. Kunci: f'(x) = 2x - 4 = 0 -&gt; x_c = 2; r_c + 4 - 8 = 0 -&gt; r_c = 4.</p>
<h4>Batas Cakupan</h4><p>Uji analitik lokasi kandidat bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menuju penarikan kesimpulan kualitatif di Subbab D. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Hanya menyelesaikan f'(x) = 0 tanpa menyubstitusi kembali ke f(x; r) = 0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum ciri utama bifurkasi lokal dibandingkan perubahan sistem akibat gangguan kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan titik hiperbolik yang kokoh secara struktural dari titik non-hiperbolik yang rentan berubah.</p>
<h4>Poin bahasan</h4><p>Hiperbolik: seluruh nilai eigen memenuhi Re(lambda) != 0.</p>
<h4>Definisi &amp; notasi</h4><p>Titik setimbang hiperbolik mempertahankan sifat kualitatifnya terhadap perubahan parameter yang cukup kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai setiap titik setimbang sebagai hiperbolik (aman) atau non-hiperbolik (kandidat bifurkasi).</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 1 untuk dx/dt = r - x^2, kedua titik x* = +1 (lambda = -2) dan x* = -1 (lambda = +2) bersifat hiperbolik. Pergeseran kecil r ke 1,05 tidak mengubah jumlah titik maupun jenisnya. Latihan: Mengapa r = 0 disebut tidak kokoh secara struktural? Kunci: Karena pergeseran sekecil -0,001 menghapus titik setimbang sementara +0,001 memecahnya menjadi dua titik.</p>
<h4>Batas Cakupan</h4><p>Konsep kekokohan struktural (structural stability).</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.0.</p>
<h4>Kesalahan umum</h4><p>Menyebut sistem dengan lambda = 0 tetap hiperbolik.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih pelacakan perubahan jumlah akar dan tanda f'(x*) untuk dx/dt = r + 2x - x^2 saat r berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melengkapi kuadrat untuk menemukan r_c dan perilaku di kedua sisi ambang.</p>
<h4>Poin bahasan</h4><p>r + 2x - x^2 = (r + 1) - (x - 1)^2.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk kuadrat sempurna langsung menyingkap sumbu simetri x_c = 1 dan nilai kritis r_c = -1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang f(x; r) dalam bentuk kuadrat sempurna, lalu uji r = r_c - 1, r_c, dan r_c + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = -2: tidak ada akar. Untuk r = -1: x* = 1 (setengah-stabil). Untuk r = 0: x* = 0 (tak stabil, f' = +2) dan x* = 2 (stabil, f' = -2). Latihan: Berapa posisi dan kestabilan akar pada r = 3? Kunci: (x - 1)^2 = 4 -&gt; x* = 3 (stabil, f' = -4) dan x* = -1 (tak stabil, f' = +4).</p>
<h4>Batas Cakupan</h4><p>Latihan menggeser parameter dengan pergeseran pusat simetri.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat melengkapi kuadrat pada koefisien -x^2.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah dua sisi parameter kritis memang menghasilkan jenis kestabilan atau jumlah titik berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kasus pengecualian ketika f'(x_c) = 0 tetapi tidak terjadi bifurkasi.</p>
<h4>Poin bahasan</h4><p>Contoh pembanding: dx/dt = r - x^3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada f(x; r) = r - x^3, di (0, 0) memang f = 0 dan f' = 0, tetapi f(x; r) selalu memiliki tepat satu akar riil stabil x* = r^{1/3}.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah akar dan tanda aliran jauh di kiri/kanan pada r &lt; r_c dan r &gt; r_c.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dx/dt = r - x^3: pada r = -1 ada satu titik stabil x* = -1; pada r = +1 ada satu titik stabil x* = +1. Karena jumlah dan kestabilannya sama, TIDAK ada bifurkasi! Latihan: Mengapa syarat f' = 0 saja disebut syarat perlu, bukan syarat cukup? Kunci: Karena titik belok monoton seperti r - x^3 memenuhi f = f' = 0 tanpa mengubah struktur potret fase.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju bifurkasi saddle-node di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju mekanisme lahir-lenyap saddle-node di Bab 2. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Langsung menyimpulkan terjadi bifurkasi hanya dari f = f' = 0 tanpa memeriksa tanda f di sekitar x_c.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Bifurkasi saddle-node</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas bifurkasi saddle-node (lipatan/fold) sebagai mekanisme paling umum lahir atau lenyapnya sepasang titik setimbang (satu stabil, satu tak stabil) saat parameter melewati r_c.</p>
<details>
<summary><h3>A. Dua titik seimbang lahir dan lenyap</h3></summary>
<p><strong>Catatan:</strong> Mengenali bentuk normal bifurkasi saddle-node dx/dt = r +/- x^2 beserta sifat asimetris terhadap sumbu r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan dua syarat non-degenerasi saddle-node dan menentukan sisi parameter yang memiliki dua akar.</p>
<h4>Poin bahasan</h4><p>Bentuk normal: dx/dt = r + x^2 (stabil di -sqrt(-r), tak stabil di +sqrt(-r) untuk r &lt; 0).</p>
<h4>Definisi &amp; notasi</h4><p>Syarat saddle-node di (x_c, r_c): f = 0, df/dx = 0, df/dr != 0, dan d^2f/dx^2 != 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda df/dr dan d^2f/dx^2: bila tandanya sama, dua akar muncul di r &lt; r_c; bila berlawanan, di r &gt; r_c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f(x; r) = r + x^2: df/dr = +1 &gt; 0 dan d^2f/dx^2 = +2 &gt; 0 (tanda sama), sehingga dua titik setimbang lahir untuk r &lt; 0 (x* = -sqrt(-r) stabil; x* = +sqrt(-r) tak stabil). Pada r &gt; 0 kedua titik lenyap! Latihan: Untuk f(x; r) = r - x^2, di sisi mana dua akar muncul? Kunci: df/dr = +1, d^2f/dx^2 = -2 (berlawanan tanda), sehingga dua akar muncul di r &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Bentuk normal dan syarat non-degenerasi saddle-node 1D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju contoh kasus model pertumbuhan berpanen di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Tertukar antara syarat saddle-node (df/dr != 0) dan transkritikal (df/dr = 0).</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bifurkasi saddle-node pada model transendental dx/dt = r + x - e^x (sebagai kontras terhadap r - x + e^{-x} yang tidak berbifurkasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari nilai kritis r_c dari garis singgung kurva eksponensial.</p>
<h4>Poin bahasan</h4><p>f(x; r) = r + x - e^x; f'(x) = 1 - e^x.</p>
<h4>Definisi &amp; notasi</h4><p>Bila f'(x) tidak pernah nol, tidak ada saddle-node. Untuk melihat lipatan, gunakan f(x; r) = r + x - e^x.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada f(x; r) = r + x - e^x: setel f'(x) = 1 - e^x = 0 -&gt; x_c = 0; substitusi ke f(0; r_c) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Dari f'(x) = 1 - e^x = 0 didapat x_c = 0. Substitusi ke r_c + 0 - e^0 = 0 menghasilkan r_c = 1. Uji d^2f/dx^2 = -e^0 = -1 &lt; 0 dan df/dr = +1 &gt; 0 (berlawanan tanda). Maka dua titik setimbang lahir untuk r &gt; 1! Latihan: Berapa banyak titik setimbang saat r = 0 dan r = 2? Kunci: Saat r = 0 tidak ada akar; saat r = 2 ada dua akar (satu negatif tak stabil dengan f' &gt; 0, satu positif stabil dengan f' &lt; 0; verifikasi tanda f: f(-3)=-1-e^{-3}&lt;0, f(0)=1&gt;0, f(2)=4-e^2&lt;0).</p>
<h4>Batas Cakupan</h4><p>Contoh saddle-node non-polinomial dengan fungsi eksponensial.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Mengira saddle-node hanya dapat terjadi pada persamaan kuadrat murni.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat 'hantu titik setimbang' (ghost bottleneck) tepat setelah pasangan titik lenyap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir waktu tunda pelambatan saat parameter baru sedikit melewati r_c.</p>
<h4>Poin bahasan</h4><p>Pada dx/dt = r + x^2 dengan r &gt; 0 sangat kecil, laju minimum dx/dt = r di x = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Waktu tempuh melintasi leher botol dari -tak terhingga ke +tak terhingga adalah T = pi / sqrt(r).</p>
<h4>Rumus &amp; prosedur</h4><p>Integralkan dx / (r + x^2) = dt untuk memperoleh penskalaan T sebanding dengan r^{-1/2}.</p>
<h4>Contoh &amp; latihan</h4><p>Jika r = 0,01 (baru lewat tipis dari r_c = 0), laju gerak di dekat x = 0 sangat lambat sehingga waktu leher botol T = pi / sqrt(0,01) = 10 pi ≈ 31,4 satuan waktu! Latihan: Berapa kali lebih lama waktu leher botol bila r diperkecil dari 0,04 ke 0,01? Kunci: sqrt(0,04 / 0,01) = 2 kali lebih lama.</p>
<h4>Batas Cakupan</h4><p>Fenomena perlambatan kritis dan ghost bottleneck.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kestabilan di Subbab D. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan sistem langsung melompat seketika begitu r sedikit melewati r_c.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan ciri geometris cabang parabola pada diagram bifurkasi saddle-node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali saddle-node dari cabang yang membalik arah (lipatan) tegak lurus sumbu r.</p>
<h4>Poin bahasan</h4><p>Pada bidang (r, x*), kurva f(x*; r) = 0 memiliki garis singgung vertikal di (r_c, x_c).</p>
<h4>Definisi &amp; notasi</h4><p>Tepat di puncak lipatan, satu cabang atas dan satu cabang bawah selalu memiliki kestabilan berlawanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambarkan cabang stabil dengan garis padat dan cabang tak stabil dengan garis putus-putus.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dx/dt = r - x^2: cabang atas x* = +sqrt(r) (stabil, garis padat) dan cabang bawah x* = -sqrt(r) (tak stabil, garis putus-putus) bertemu di puncak lipatan (0, 0) dengan garis singgung vertikal. Latihan: Dapatkah kedua cabang yang bertemu pada saddle-node sama-sama stabil? Kunci: Tidak, karena d^2f/dx^2 != 0 memaksa f'(x*) berganti tanda tepat di puncak lipatan.</p>
<h4>Batas Cakupan</h4><p>Geometri kurva lipatan pada bidang (r, x*).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menggambar kedua cabang lipatan sama-sama dengan garis padat.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus saddle-node pada sistem 2D di mana satu nilai eigen menjadi nol sementara lainnya tetap negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfirmasi saddle-node 2D lewat pasangan titik simpul stabil (stable node) dan pelana (saddle).</p>
<h4>Poin bahasan</h4><p>dx/dt = r - x^2; dy/dt = -y.</p>
<h4>Definisi &amp; notasi</h4><p>Pada r &gt; 0, nilai eigen di (sqrt(r), 0) adalah (-2sqrt(r), -1) (simpul stabil) dan di (-sqrt(r), 0) adalah (+2sqrt(r), -1) (pelana).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung matriks Jacobian 2x2 diagonal, cek nilai eigen di kedua titik, dan pastikan nilai eigen transversal tetap &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Saat r = 1: titik (1, 0) memiliki lambda_1 = -2, lambda_2 = -1 (simpul stabil), sedangkan titik (-1, 0) memiliki lambda_1 = +2, lambda_2 = -1 (titik pelana). Itulah asal nama 'saddle-node'! Latihan: Apa jenis titik (1, 0) dan (-1, 0) bila dy/dt = +y? Kunci: (1, 0) menjadi pelana (-2, +1) dan (-1, 0) menjadi simpul tak stabil (+2, +1).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju bifurkasi transkritikal di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju pertukaran kestabilan transkritikal di Bab 3. Sumber: Strogatz (2024), Ch. 8.1.</p>
<h4>Kesalahan umum</h4><p>Mengira saddle-node hanya terjadi pada persamaan 1D tanpa pasangan pelana-simpul di 2D.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Bifurkasi transkritikal</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menganalisis bifurkasi transkritikal di mana dua cabang titik setimbang selalu ada di kedua sisi parameter kritis, berpotongan di (x_c, r_c), lalu bertukar kestabilan.</p>
<details>
<summary><h3>A. Dua titik bertukar kestabilan</h3></summary>
<p><strong>Catatan:</strong> Mengenali bentuk normal transkritikal dx/dt = rx - x^2 serta ciri bahwa titik setimbang x* = 0 ada untuk semua r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perpotongan dua cabang lurus transkritikal dari lipatan parabola saddle-node.</p>
<h4>Poin bahasan</h4><p>dx/dt = rx - x^2 = x(r - x); akar x*_1 = 0 dan x*_2 = r.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat transkritikal di (x_c, r_c): f = 0, df/dx = 0, df/dr = 0, d^2f/(dx dr) != 0, dan d^2f/dx^2 != 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi f'(x) = r - 2x pada kedua cabang x*_1 = 0 dan x*_2 = r untuk kedua tanda r.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r &lt; 0: x* = 0 stabil (f'(0) = r &lt; 0) dan x* = r tak stabil (f'(r) = -r &gt; 0). Untuk r &gt; 0: x* = 0 menjadi tak stabil (f'(0) = r &gt; 0) dan x* = r menjadi stabil (f'(r) = -r &lt; 0). Keduanya bertukar kestabilan di r = 0! Latihan: Mengapa x* = 0 tidak pernah lenyap? Kunci: Karena faktor x muncul untuk setiap nilai parameter r.</p>
<h4>Batas Cakupan</h4><p>Bentuk normal dan mekanisme pertukaran kestabilan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh ambang populasi/laser di Subbab B. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan x* = 0 hilang ketika r berubah tanda dari negatif ke positif.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menerapkan analisis transkritikal pada model pertumbuhan populasi logistik dengan kematian konstan dN/dt = rN - aN^2 - hN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan laju pertumbuhan kritis r_c = h sebagai ambang kelangsungan populasi.</p>
<h4>Poin bahasan</h4><p>dN/dt = (r - h)N - aN^2 = N((r - h) - aN), dengan a &gt; 0, h &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Titik punah N* = 0 selalu ada; titik lestari N* = (r - h)/a bermakna biologis hanya saat r &gt; h.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang sistem dalam parameter efektif mu = r - h lalu identifikasi r_c = h.</p>
<h4>Contoh &amp; latihan</h4><p>Misal h = 0,3 dan a = 0,01. Bila r = 0,2 (&lt; 0,3): N* = 0 stabil (populasi menuju punah) dan N* = -10 (non-fisik) tak stabil. Bila r = 0,5 (&gt; 0,3): N* = 0 tak stabil dan N* = 20 stabil! Latihan: Pada r = 0,6, berapa populasi lestari yang stabil? Kunci: N* = (0,6 - 0,3)/0,01 = 30 individu.</p>
<h4>Batas Cakupan</h4><p>Interpretasi biologis transkritikal pada ambang kepunahan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 3.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan syarat non-negatif N &gt;= 0 sehingga menafsirkan cabang N* = -10 sebagai populasi nyata.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi syarat non-degenerasi transkritikal menggunakan turunan silang d^2f/(dx dr).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan transkritikal dari kasus cabang berpotongan tanpa pertukaran kestabilan.</p>
<h4>Poin bahasan</h4><p>f = 0, df/dx = 0, df/dr = 0, d^2f/(dx dr) != 0, d^2f/dx^2 != 0.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat df/dr = 0 memaksa cabang x* = x_c bertahan melewati r_c alih-alih lenyap seperti saddle-node.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung keempat turunan parsial di (x_c, r_c) dan periksa nilai tak nolnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(x; r) = rx - x^2 di (0, 0): f = 0, f_x = r = 0, f_r = x = 0, f_{xr} = 1 != 0, f_{xx} = -2 != 0. Seluruh syarat transkritikal terpenuhi! Latihan: Cek apakah f(x; r) = x(r^2 - x) memenuhi f_{xr} != 0 di (0, 0). Kunci: f_{xr} = 2r = 0 di r = 0, sehingga bukan transkritikal baku (kestabilan x* = 0 tidak berganti tanda saat r melewati 0).</p>
<h4>Batas Cakupan</h4><p>Uji turunan parsial pembeda transkritikal sejati.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kestabilan di Subbab D. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji f_{xr} != 0 ketika parameter muncul dalam pangkat genap seperti r^2.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan secara langsung tiga ciri pembeda saddle-node terhadap transkritikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih klasifikasi yang benar dalam waktu singkat dari bentuk diagram bifurkasi.</p>
<h4>Poin bahasan</h4><p>Saddle-node: 0 &lt;-&gt; 2 akar, f_r != 0. Transkritikal: 2 &lt;-&gt; 2 akar (salah satunya tetap ada), f_r = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada transkritikal, dua garis cabang saling menyilang membentuk huruf X dan berganti padat/putus-putus.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: (1) apakah jumlah total akar riil berubah? (2) apakah cabang selalu ada di kedua sisi r_c?</p>
<h4>Contoh &amp; latihan</h4><p>Pada f(x; r) = rx - x^2, untuk r = -2 ada 2 akar (0 dan -2), untuk r = +2 ada 2 akar (0 dan +2): jumlah tidak berubah, hanya stabilitasnya bertukar. Latihan: Jika suatu diagram menampilkan kurva parabola tertutup di r &gt; 0 tanpa titik di r &lt; 0, jenis apa itu? Kunci: Saddle-node.</p>
<h4>Batas Cakupan</h4><p>Sintesis perbandingan saddle-node vs transkritikal.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Menyebut perpotongan dua garis berbalik kestabilan sebagai saddle-node.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan tabel pergeseran rezim transkritikal lengkap dengan kolom r, x*_1, kestabilan 1, x*_2, dan kestabilan 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mencatat evolusi dua cabang melintasi r &lt; r_c, r = r_c, dan r &gt; r_c.</p>
<h4>Poin bahasan</h4><p>Format: Rezim r | Akar 1 (f') | Akar 2 (f') | Catatan Fisis.</p>
<h4>Definisi &amp; notasi</h4><p>Pencatatan berkolom mempermudah transisi langsung dari aljabar ke sketsa diagram bifurkasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi tiga baris (r &lt; r_c, r = r_c, r &gt; r_c) dan tandai pertukaran tanda f' dengan jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dN/dt = (r - 0,3)N - 0,01N^2: r &lt; 0,3 -&gt; N*=0 stabil (f'&lt;0), N*&lt;0 tak stabil; r = 0,3 -&gt; titik ganda N*=0; r &gt; 0,3 -&gt; N*=0 tak stabil (f'&gt;0), N*&gt;0 stabil. Latihan: Cabang mana yang relevan untuk model populasi saat r &gt; 0,3? Kunci: Cabang N* = (r - 0,3)/0,01 yang stabil dan positif.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju bifurkasi garpu (pitchfork) di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju bifurkasi garpu simetris dan tak simetris di Bab 4. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Mencatat kestabilan hanya di satu sisi r_c tanpa menunjukkan pertukarannya.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Bifurkasi garpu</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mengupas bifurkasi garpu (pitchfork) superkritis maupun subkritis beserta efek pematahan simetri (imperfect bifurcation) akibat gangguan kecil h.</p>
<details>
<summary><h3>A. Simetris dan tak simetris</h3></summary>
<p><strong>Catatan:</strong> Membedakan bifurkasi garpu superkritis dx/dt = rx - x^3 dari subkritis dx/dt = rx + x^3 serta efek suku gangguan h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi simetri ganjil f(-x; r) = -f(x; r) sebagai ciri sistem garpu ideal.</p>
<h4>Poin bahasan</h4><p>Superkritis: dx/dt = rx - x^3. Subkritis: dx/dt = rx + x^3. Tak simetris: dx/dt = h + rx - x^3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada garpu superkritis, satu titik stabil (x=0) pecah menjadi satu tak stabil (x=0) dan dua cabang stabil baru (+/- sqrt(r)).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek simetri x -&gt; -x; perhatikan tanda koefisien suku x^3 (negatif = superkritis, positif = subkritis).</p>
<h4>Contoh &amp; latihan</h4><p>Pada dx/dt = rx - x^3 (superkritis): untuk r &lt;= 0 hanya x*=0 stabil; untuk r = 4 ada x*=0 (tak stabil, f'=4) dan x*=+/-2 (stabil, f'=-8). Latihan: Untuk dx/dt = rx + x^3 (subkritis), berapa titik setimbang saat r = -4? Kunci: x*=0 (stabil, f'=-4) dan x*=+/-2 (tak stabil, f'=+8).</p>
<h4>Batas Cakupan</h4><p>Klasifikasi pitchfork superkritis vs subkritis dan efek h.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju contoh kasus transisi simetri di Subbab B. Sumber: Strogatz (2024), Ch. 3.4.</p>
<h4>Kesalahan umum</h4><p>Tertukar tanda x^3 sehingga mengira +x^3 menghasilkan dua cabang stabil baru.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pematahan simetri (imperfect bifurcation) pada dx/dt = h + rx - x^3 saat h = 0,2 kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan ambang kemunculan dua titik setimbang baru h_c(r) melalui syarat f = f' = 0.</p>
<h4>Poin bahasan</h4><p>f(x) = h + rx - x^3; f'(x) = r - 3x^2 = 0 -&gt; x = +/- sqrt(r/3).</p>
<h4>Definisi &amp; notasi</h4><p>Menyubstitusi x = +/- sqrt(r/3) ke f(x) = 0 memberi syarat saddle-node |h| = h_c(r) = (2r/3) sqrt(r/3).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung h_c(r) = (2/3^{3/2}) r^{3/2} untuk memisahkan rezim 1 akar dari rezim 3 akar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 3: h_c(3) = (2*3/3) * sqrt(1) = 2! Jadi saat h = 0,2 (&lt; 2), tetap ada 3 titik setimbang; namun bila r turun sehingga h_c(r) &lt; 0,2, dua titik saling bertemu lewat saddle-node dan lenyap. Latihan: Hitung h_c untuk r = 12! Kunci: h_c(12) = (24/3) * sqrt(4) = 8 * 2 = 16.</p>
<h4>Batas Cakupan</h4><p>Kurva kuspa (cusp) pada bidang parameter (r, h).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Mengira sistem garpu yang diganggu h kecil tetap mengalami bifurkasi garpu sempurna.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa fenomena histeresis dan lompatan tak berbalik pada garpu subkritis yang distabilkan suku -x^5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ambang saddle-node r_s pada model dx/dt = rx + x^3 - x^5.</p>
<h4>Poin bahasan</h4><p>Cabang non-nol memenuhi r + x^2 - x^4 = 0, yaitu x^2 = (1 +/- sqrt(1 + 4r)) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Diskriminan 1 + 4r = 0 memberikan r_s = -1/4 = -0,25 sebagai tempat lahirnya dua pasangan titik setimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi jumlah titik setimbang untuk r &lt; -0,25, -0,25 &lt; r &lt; 0, dan r &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = -0,2: x^2 = (1 +/- sqrt(0,2))/2 ≈ 0,724 dan 0,276 -&gt; ada 5 titik setimbang (0 stabil, +/-0,526 tak stabil, +/-0,851 stabil)! Untuk r &gt; 0 hanya tersisa 3 titik (0 tak stabil, +/- cabang luar stabil). Latihan: Pada rentang r berapa terjadi bistabilitas antara x=0 dan cabang luar? Kunci: Pada -0,25 &lt; r &lt; 0.</p>
<h4>Batas Cakupan</h4><p>Bistabilitas dan histeresis pada garpu subkritis orde lima.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kestabilan di Subbab D. Sumber: Strogatz (2024), Ch. 3.4.</p>
<h4>Kesalahan umum</h4><p>Mengira sistem kembali ke x=0 segera begitu r diturunkan sedikit di bawah 0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan perbedaan dampak praktis antara pitchfork superkritis (transisi mulus) dan subkritis (lompatan mendadak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahaya keruntuhan mendadak dan histeresis pada sistem subkritis.</p>
<h4>Poin bahasan</h4><p>Superkritis: amplitudo tumbuh mulus proporsional sqrt(r). Subkritis: loncatan langsung ke cabang x^5.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem superkritis selalu dapat dipulihkan mulus tanpa histeresis dengan menurunkan r kembali melewati r_c.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan apakah titik di r &gt; r_c berada dekat x = 0 atau langsung meloncat jauh.</p>
<h4>Contoh &amp; latihan</h4><p>Jika r dinaikkan dari -0,1 ke +0,05 pada dx/dt = rx + x^3 - x^5, keadaan langsung meloncat dari 0 ke |x| ≈ 1,02. Untuk mematikannya kembali, r harus diturunkan jauh hingga melewati -0,25! Latihan: Mengapa superkritis disebut bifurkasi 'aman' (soft)? Kunci: Karena amplitudo tumbuh bertahap tanpa loncatan atau histeresis.</p>
<h4>Batas Cakupan</h4><p>Implikasi rekayasa transisi mulus vs katastrofik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.4.</p>
<h4>Kesalahan umum</h4><p>Menganggap ambang nyala (r = 0) sama dengan ambang mati (r = -0,25) pada garpu subkritis.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih pelacakan perubahan akar dx/dt = rx - x^3 + x pada beberapa nilai parameter r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggeser parameter kritis dari r = 0 menjadi r_c = -1 secara tepat.</p>
<h4>Poin bahasan</h4><p>f(x; r) = (r + 1)x - x^3 = x((r + 1) - x^2).</p>
<h4>Definisi &amp; notasi</h4><p>Menggabungkan suku linier x menggeser titik bifurkasi garpu ke r_c = -1.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan mu = r + 1 dan terapkan analisis garpu superkritis baku.</p>
<h4>Contoh &amp; latihan</h4><p>Saat r = -2 (mu = -1): hanya x* = 0 stabil (f' = -1). Saat r = -1 (mu = 0): titik kritis garpu. Saat r = 8 (mu = 9): x* = 0 tak stabil (f' = +9) dan x* = +/-3 stabil (f' = -18). Latihan: Pada r berapa muncul cabang stabil x* = +/-2? Kunci: mu = r + 1 = 4 -&gt; r = 3.</p>
<h4>Batas Cakupan</h4><p>Latihan pergeseran ambang pitchfork.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.4.</p>
<h4>Kesalahan umum</h4><p>Lupa menggabungkan suku linier +x ke dalam koefisien rx.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi tiga syarat non-degenerasi pitchfork (f_x = 0, f_r = 0, f_{xx} = 0, dan f_{xxx} != 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan secara aljabar titik garpu dari titik transkritikal.</p>
<h4>Poin bahasan</h4><p>f_{xx}(x_c, r_c) = 0; f_{xxx} &lt; 0 (superkritis) atau f_{xxx} &gt; 0 (subkritis).</p>
<h4>Definisi &amp; notasi</h4><p>Hilangnya turunan kedua f_{xx} mencerminkan simetri cermin lokal di sekitar x_c.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f_x, f_r, f_{xx}, dan f_{xxx} di (0, 0) lalu baca tanda f_{xxx}.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(x; r) = rx - x^3 di (0, 0): f_x = 0, f_r = 0, f_{xx} = 0, f_{xr} = 1, dan f_{xxx} = -6 &lt; 0 -&gt; garpu superkritis! Latihan: Nilai f_{xxx} untuk dx/dt = rx + 2x^3? Kunci: f_{xxx} = +12 &gt; 0 (garpu subkritis).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju bifurkasi Hopf 2D di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju lahirnya siklus batas pada bifurkasi Hopf di Bab 5. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan uji f_{xx} != 0 untuk sistem garpu padahal nilainya harus nol.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Bifurkasi Hopf</h2></summary>
<p><strong>Catatan:</strong> Bab 5 memperkenalkan bifurkasi Hopf pada sistem planar (2D): sepasang nilai eigen konjugat kompleks melintasi sumbu imajiner sehingga titik fokus berubah kestabilan dan melahirkan siklus batas.</p>
<details>
<summary><h3>A. Lahirnya siklus dari titik fokus</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat nilai eigen konjugat kompleks lambda = alpha(mu) +/- i omega(mu) yang melintasi sumbu imajiner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan tiga syarat utama bifurkasi Hopf menggunakan trace dan determinan Jacobian 2x2.</p>
<h4>Poin bahasan</h4><p>lambda = (tr J +/- sqrt((tr J)^2 - 4 det J)) / 2; di mu_c: tr J = 0, det J &gt; 0, d(tr J)/dmu != 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada mu_c, nilai eigen menjadi murni imajiner +/- i sqrt(det J) sehingga frekuensi lahirnya osilasi adalah omega_0 = sqrt(det J).</p>
<h4>Rumus &amp; prosedur</h4><p>Cari Jacobian J(x*; mu), selesaikan tr J = 0 untuk mu_c, lalu pastikan det J &gt; 0 di mu_c.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tr J = 2mu dan det J = 1 + mu^2: tr J = 0 memberi mu_c = 0. Di mu_c = 0, det J = 1 &gt; 0 dan d(tr J)/dmu = 2 != 0. Nilai eigen melintasi sumbu imajiner di +/- i sehingga lahir siklus batas berfrekuensi omega_0 = 1 rad/s (periode T ≈ 2 pi)! Latihan: Jika det J = 9 di mu_c, berapa periode hampiran siklus batas yang baru lahir? Kunci: omega_0 = 3 -&gt; T ≈ 2 pi / 3 ≈ 2,09.</p>
<h4>Batas Cakupan</h4><p>Kriteria aljabar Hopf 2D lewat trace dan determinan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju contoh bentuk normal polar di Subbab B. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Menyebut titik tempat lambda = 0 (det J = 0) sebagai bifurkasi Hopf.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bentuk normal Hopf superkritis dalam koordinat polar: dr/dt = mu*r - r^3; dtheta/dt = omega.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca secara langsung radius dan kestabilan siklus batas yang lahir saat mu &gt; 0.</p>
<h4>Poin bahasan</h4><p>dr/dt = r(mu - r^2); dtheta/dt = omega &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena sudut berputar konstan, titik setimbang radial r* = sqrt(mu) untuk mu &gt; 0 merupakan siklus batas lingkaran!</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan akar r &gt;= 0 dari dr/dt = 0 dan periksa tanda d(dr/dt)/dr di r* = 0 dan r* = sqrt(mu).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mu = -1: hanya r* = 0 (fokus stabil). Untuk mu = 4: r* = 0 menjadi fokus tak stabil (turunan +4) dan lahir siklus batas lingkaran berjari-jari r* = 2 yang stabil (turunan mu - 3r^2 = -8 &lt; 0)! Latihan: Bila omega = 5 dan mu = 9, berapa jari-jari dan periode siklus batasnya? Kunci: r* = 3 dan periode T = 2 pi / 5 ≈ 1,26.</p>
<h4>Batas Cakupan</h4><p>Bentuk normal polar Hopf superkritis.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa tanda turunan radial sehingga tidak tahu apakah siklus batasnya stabil atau tak stabil.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi syarat transversality d/dmu [Re(lambda(mu))] != 0 agar nilai eigen benar-benar menyeberang sumbu imajiner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Hopf sejati dari nilai eigen yang hanya menyentuh sumbu imajiner lalu memantul balik.</p>
<h4>Poin bahasan</h4><p>d(alpha)/dmu |_{mu=mu_c} != 0, dengan alpha(mu) = tr(J) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Jika alpha(mu) = -mu^2, maka alpha(0) = 0 tetapi alpha'(0) = 0: nilai eigen tidak pernah masuk ke separuh bidang kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan alpha(mu) terhadap mu lalu evaluasi tepat pada mu = mu_c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tr J = 2(mu - 3) dan det J = 4: alpha(mu) = mu - 3, sehingga mu_c = 3 dan alpha'(3) = +1 != 0 (menyeberang sah dari stabil ke tak stabil). Latihan: Apakah tr J = -2(mu - 1)^2, det J = 5 menghasilkan bifurkasi Hopf standar di mu = 1? Kunci: Tidak, karena alpha'(1) = 0 (menyentuh lalu kembali negatif).</p>
<h4>Batas Cakupan</h4><p>Uji transversality pada kecepatan penyeberangan nilai eigen.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kualitatif di Subbab D. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan terjadi Hopf hanya dari tr J = 0 dan det J &gt; 0 tanpa mengecek alpha'(mu_c).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum ciri khas bifurkasi Hopf: titik setimbang tetap ada dan selalu tunggal di dekat (x_c, mu_c), hanya bertukar jenis fokus dan melahirkan siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan lahirnya osilasi pada Hopf dari munculnya titik setimbang baru pada saddle-node.</p>
<h4>Poin bahasan</h4><p>Hopf: fokus stabil &lt;-&gt; fokus tak stabil + siklus batas (amplitudo r* sebanding sqrt(|mu - mu_c|)).</p>
<h4>Definisi &amp; notasi</h4><p>Bifurkasi Hopf mustahil terjadi pada sistem 1D karena memerlukan minimal dua nilai eigen konjugat kompleks.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan daftar cek 3 syarat: (1) dimensi &gt;= 2; (2) tr J = 0 &amp; det J &gt; 0; (3) alpha'(mu_c) != 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator kimia (seperti model Brusselator dx/dt = a - (b+1)x + x^2 y; dy/dt = bx - x^2 y), titik setimbang tetap (a, b/a) saat b dinaikkan melewati b_c = 1 + a^2, tetapi fokus berubah tak stabil dan muncul osilasi periodik. Latihan: Untuk a = 2 pada Brusselator, berapa nilai kritis b_c? Kunci: b_c = 1 + 2^2 = 5.</p>
<h4>Batas Cakupan</h4><p>Aplikasi klasifikasi Hopf pada model reaksi kimia 2D.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 8.3.</p>
<h4>Kesalahan umum</h4><p>Mencari bifurkasi Hopf pada persamaan diferensial otonom orde satu.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelengkapan peralihan dari fokus stabil menjadi fokus tak stabil dengan mengevaluasi nilai eigen di mu_c - eps dan mu_c + eps.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi tanda Re(lambda) dan keutuhan Im(lambda) != 0 di kedua sisi ambang.</p>
<h4>Poin bahasan</h4><p>Evaluasi alpha(mu_c - eps) &lt; 0 &lt; alpha(mu_c + eps) dan omega &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika diskriminan Delta = (tr J)^2 - 4 det J tetap negatif di sekitar mu_c, keduanya adalah fokus sejati.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan dua nilai uji di kiri dan kanan mu_c ke dalam tr J dan Delta.</p>
<h4>Contoh &amp; latihan</h4><p>Misal tr J = mu - 2, det J = 4. Di mu = 1,9: tr J = -0,1, Delta = 0,01 - 16 &lt; 0 -&gt; fokus stabil. Di mu = 2,1: tr J = +0,1, Delta = 0,01 - 16 &lt; 0 -&gt; fokus tak stabil. Latihan: Di mu_c = 2, berapa frekuensi osilasi hampiran? Kunci: sqrt(det J) = sqrt(4) = 2 rad/s.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju teknik menentukan nilai parameter kritis di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju teknik penentuan nilai kritis di Bab 6. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecek bahwa Delta &lt; 0 saat memverifikasi fokus di sekitar mu_c.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Menentukan nilai parameter kritis</h2></summary>
<p><strong>Catatan:</strong> Bab 6 merangkum prosedur sistematis menemukan seluruh nilai parameter kritis (saddle-node, transkritikal, garpu, maupun Hopf) dari sistem 1D dan 2D.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menentukan nilai kritis pada model 1D kubik dx/dt = r + 3x - x^3 dengan menyelesaikan f = 0 dan f' = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan pasangan titik kritis ganda (x_c, r_c) pada polinomial derajat tiga.</p>
<h4>Poin bahasan</h4><p>f(x; r) = r + 3x - x^3; f'(x) = 3 - 3x^2 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Akar f'(x) = 0 menentukan seluruh titik balik potensial tempat lipatan saddle-node terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan f'(x) = 0 untuk x_c terlebih dulu, lalu substitusi setiap x_c ke f(x_c; r_c) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>f'(x) = 3(1 - x^2) = 0 memberi x_c = +1 dan x_c = -1. Untuk x_c = +1: r_c + 3 - 1 = 0 -&gt; r_c = -2. Untuk x_c = -1: r_c - 3 + 1 = 0 -&gt; r_c = +2! Jadi terdapat dua bifurkasi saddle-node di r = -2 dan r = +2. Latihan: Berapa banyak titik setimbang saat r = 0 dan r = 3? Kunci: r = 0 (di antara -2 dan 2) -&gt; 3 titik; r = 3 (&gt; 2) -&gt; 1 titik.</p>
<h4>Batas Cakupan</h4><p>Penentuan multi-ambang saddle-node pada polinomial kubik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Hanya mengambil satu akar positif x_c = +1 sehingga ambang r_c = +2 terlewat.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali pasangan (x_c, r_c) menggunakan uji f''(x_c) != 0 untuk memastikan tidak ada akar ganda degenerat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji jenis lokal di setiap ambang parameter kritis yang ditemukan.</p>
<h4>Poin bahasan</h4><p>f''(x) = -6x; f''(1) = -6, f''(-1) = +6.</p>
<h4>Definisi &amp; notasi</h4><p>Tanda f''(x_c) yang berlawanan pada kedua titik balik menandai orientasi dua lipatan saling berhadapan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan setiap x_c ke f''(x) dan df/dr lalu cek syarat saddle-node.</p>
<h4>Contoh &amp; latihan</h4><p>Di (1, -2): f'' = -6 &lt; 0, f_r = +1 &gt; 0 -&gt; dua akar muncul untuk r &gt; -2. Di (-1, +2): f'' = +6 &gt; 0, f_r = +1 &gt; 0 -&gt; dua akar muncul untuk r &lt; +2. Konsisten dengan 3 akar di (-2, 2)! Latihan: Berapa nilai f(x; 0) di x = +/- 1? Kunci: f(1; 0) = +2 &gt; 0 dan f(-1; 0) = -2 &lt; 0 (mengapit akar x = 0).</p>
<h4>Batas Cakupan</h4><p>Validasi arah bukaan lipatan di setiap r_c.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Menukar arah dua lipatan sehingga salah menentukan rentang 3 titik setimbang.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menentukan nilai kritis pada sistem 2D menggunakan kurva netral (det J = 0 untuk saddle-node/transkritikal/garpu; tr J = 0, det J &gt; 0 untuk Hopf).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun strategi dua cabang eliminasi untuk sistem planar berparameter mu.</p>
<h4>Poin bahasan</h4><p>Eliminasi titik setimbang: f_1 = 0, f_2 = 0 -&gt; (x*(mu), y*(mu)), lalu cek det J = 0 dan tr J = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Tipe bifurkasi lokal 2D ditentukan langsung oleh apakah nilai eigen nol (det J = 0) atau imajiner murni (tr J = 0, det J &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Jacobian di titik setimbang, lalu pisahkan pencarian solusi det J = 0 dan tr J = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem linearisasi J = [[mu - 1, 2], [-3, -mu]]: det J = -mu(mu - 1) + 6 = -mu^2 + mu + 6 = -(mu - 3)(mu + 2) = 0 -&gt; mu = 3 dan -2; tr J = -1 (selalu negatif!). Jadi tidak ada Hopf, hanya bifurkasi eigen nol di mu = -2 dan mu = 3. Latihan: Jika elemen (2,2) diganti +1, di mana tr J = 0? Kunci: tr J = (mu - 1) + 1 = mu = 0 -&gt; kandidat Hopf jika det J &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Prosedur lengkap pencarian nilai kritis 2D.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Boyce &amp; DiPrima (2017), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira tr J = 0 otomatis merupakan bifurkasi Hopf meski det J &lt; 0 (titik pelana!).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan nilai kritis secara rapi dalam format: Parameter r_c | Titik (x_c, y_c) | Kondisi Eigen | Jenis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpan daftar seluruh ambang parameter sebelum menggambar diagram.</p>
<h4>Poin bahasan</h4><p>Tabel 4 kolom: r_c | Koordinat Kritis | Tanda Eigen | Jenis Bifurkasi.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel terurut menaik menurut r_c langsung berfungsi sebagai peta segmen sumbu r.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh r_c dari terkecil ke terbesar dan verifikasi rezim di antara dua r_c berturutan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dx/dt = r + 3x - x^3: baris 1 (r_c = -2, x_c = 1, f'=0 f''=-6, saddle-node kiri); baris 2 (r_c = +2, x_c = -1, f'=0 f''=+6, saddle-node kanan). Latihan: Sebutkan 3 interval rezim yang terbentuk oleh kedua nilai kritis itu! Kunci: r &lt; -2 (1 akar), -2 &lt; r &lt; 2 (3 akar), dan r &gt; 2 (1 akar).</p>
<h4>Batas Cakupan</h4><p>Dokumentasi terstruktur daftar titik kritis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Tidak mengurutkan r_c dari kecil ke besar sehingga rentang antar-ambang teracak.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian nilai kritis pada sistem 1D dx/dt = r - 6x + x^3 dengan tiga langkah baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan pasangan r_c simetris dan mengidentifikasi rentang 3 titik setimbang.</p>
<h4>Poin bahasan</h4><p>f'(x) = -6 + 3x^2 = 0 -&gt; x_c = +/- sqrt(2).</p>
<h4>Definisi &amp; notasi</h4><p>Pada f(x) = r - 6x + x^3, dua nilai kritis selalu berlawanan tanda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_c, substitusi ke f(x_c; r_c) = 0, lalu uji tanda f''(x_c).</p>
<h4>Contoh &amp; latihan</h4><p>x_c = sqrt(2): r_c - 6 sqrt(2) + 2 sqrt(2) = 0 -&gt; r_c = +4 sqrt(2) ≈ +5,66. x_c = -sqrt(2): r_c = -4 sqrt(2) ≈ -5,66. Latihan: Berapa banyak titik setimbang saat r = 0 dan r = 6? Kunci: r = 0 -&gt; 3 titik setimbang (0, +sqrt(6), -sqrt(6)); r = 6 (&gt; 5,66) -&gt; 1 titik setimbang.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju diagram bifurkasi satu parameter di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju konstruksi diagram bifurkasi satu parameter di Bab 7. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung (sqrt(2))^3 sebagai 4 sqrt(2) alih-alih 2 sqrt(2).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Diagram bifurkasi satu parameter</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mengajarkan langkah menggambar diagram bifurkasi satu parameter pada bidang (r, x*) menggunakan konvensi garis padat (stabil) dan garis putus-putus (tak stabil).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menggambar diagram bifurkasi lengkap untuk dx/dt = rx - x^3 dari r = -4 hingga r = +4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menempatkan sumbu r horizontal, sumbu x* vertikal, serta memberi gaya garis yang tepat.</p>
<h4>Poin bahasan</h4><p>Cabang 1: x* = 0 (stabil untuk r &lt; 0, tak stabil untuk r &gt; 0). Cabang 2 &amp; 3: x* = +/- sqrt(r) untuk r &gt; 0 (stabil).</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi baku: garis padat = stabil (f' &lt; 0), garis putus-putus = tak stabil (f' &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Plot kurva nol f(x*; r) = 0 terlebih dulu, lalu pecah di r_c dan beri kode garis sesuai tanda f'.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r &lt; 0: sumbu horizontal (x* = 0) digambar padat. Untuk r &gt; 0: sumbu horizontal digambar putus-putus, sedangkan dua lengkungan parabola atas/bawah x* = +/- sqrt(r) digambar padat membentuk garpu terbuka ke kanan. Latihan: Bagaimana tampilan grafik jika f(x; r) = rx + x^3? Kunci: Garpu menghadap ke kiri dengan cabang parabola putus-putus (tak stabil) dan sumbu x*=0 padat di r &lt; 0.</p>
<h4>Batas Cakupan</h4><p>Konstruksi grafik diagram bifurkasi superkritis.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 3.4.</p>
<h4>Kesalahan umum</h4><p>Menaruh variabel keadaan x* di sumbu horizontal dan parameter r di sumbu vertikal tanpa keterangan.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keabsahan diagram dengan melakukan uji irisan garis vertikal (fixed-r slice test).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan cabang stabil dan tak stabil selalu berselang-seling di sepanjang setiap irisan vertikal.</p>
<h4>Poin bahasan</h4><p>Pada setiap garis vertikal r = konstan, tanda dx/dt berubah setiap kali melewati titik setimbang sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Dua cabang sederhana yang bertetangga vertikal tidak boleh sama-sama stabil tanpa ada cabang tak stabil di antaranya!</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik satu garis vertikal di setiap rezim r, tandai panah ke atas (f &gt; 0) atau ke bawah (f &lt; 0) di tiap segmen.</p>
<h4>Contoh &amp; latihan</h4><p>Pada irisan r = 4 untuk dx/dt = rx - x^3: dari bawah ke atas terlihat x* = -2 (padat/stabil), x* = 0 (putus-putus/tak stabil), x* = +2 (padat/stabil). Tanda f di antara titik adalah (+, -, +, -): konsisten berselang-seling! Latihan: Apa tanda kekeliruan bila satu irisan vertikal memotong dua garis padat berurutan? Kunci: Pasti ada cabang tak stabil yang terlewat atau salah label kestabilan.</p>
<h4>Batas Cakupan</h4><p>Aturan perselingan tanda (alternation rule) pada diagram 1D.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menggambar dua cabang stabil bertetangga langsung pada satu garis vertikal r.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keuntungan menyatakan r sebagai fungsi eksplisit dari x* ketika f(x; r) = 0 sulit diselesaikan untuk x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan trik inversi r = g(x) pada diagram kurva-S kubik.</p>
<h4>Poin bahasan</h4><p>Dari r + 3x - x^3 = 0, isolasi r = x^3 - 3x.</p>
<h4>Definisi &amp; notasi</h4><p>Memplot (r(x), x) dengan x sebagai parameter bebas jauh lebih mudah daripada memecahkan persamaan kubik!</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih beberapa titik x = -2, -1, 0, 1, 2, hitung r = x^3 - 3x, lalu hubungkan secara mulus.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel titik untuk r = x^3 - 3x: x=-2 -&gt; r=-2; x=-1 -&gt; r=+2 (titik balik kanan); x=0 -&gt; r=0; x=1 -&gt; r=-2 (titik balik kiri); x=2 -&gt; r=+2. Dari f' = 3 - 3x^2: cabang |x| &gt; 1 padat (stabil), cabang |x| &lt; 1 putus-putus (tak stabil). Latihan: Hitung koordinat titik cabang saat x = 3! Kunci: r = 27 - 9 = 18, stabil (f' = -24 &lt; 0).</p>
<h4>Batas Cakupan</h4><p>Trik parametrik r = g(x) untuk menggambar kurva-S.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Memaksa mencari rumus eksplisit x(r) padahal r(x) jauh lebih sederhana.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Melengkapi diagram dengan keterangan sumbu, panah arah aliran, label koordinat r_c, dan legenda gaya garis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun diagram bifurkasi yang langsung terbaca mandiri tanpa teks panjang.</p>
<h4>Poin bahasan</h4><p>Elemen wajib: sumbu r, sumbu x*, koordinat (r_c, x_c), garis padat/putus-putus, panah aliran.</p>
<h4>Definisi &amp; notasi</h4><p>Legenda yang jelas mencegah pembaca tertukar antara kurva keadaan dan kurva batas wilayah.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kelima elemen wajib setiap selesai membuat sketsa diagram bifurkasi.</p>
<h4>Contoh &amp; latihan</h4><p>Diagram r = x^3 - 3x wajib menandai puncak lipatan (-2, 1) dan (+2, -1), memberi panah ke atas di sebelah kanan kurva dan panah ke bawah di kiri kurva, serta legenda 'Padat: stabil; Putus-putus: tak stabil'. Latihan: Di mana tanda panah mengarah pada (r, x) = (0, 2)? Kunci: f(2; 0) = 6 - 8 = -2 &lt; 0 (panah turun menuju x* = sqrt(3) ≈ 1,73).</p>
<h4>Batas Cakupan</h4><p>Standar anotasi diagram bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Melupakan arah panah aliran f(x; r) di luar cabang kurva.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih pelacakan lintasan keadaan saat r digeser bolak-balik melintasi kurva-S r = x^3 - 3x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi lompatan atas dan lompatan bawah (siklus histeresis).</p>
<h4>Poin bahasan</h4><p>Lompatan atas di r = +2 (dari x = -1 ke x = +2); lompatan bawah di r = -2 (dari x = +1 ke x = -2).</p>
<h4>Definisi &amp; notasi</h4><p>Keadaan melompat ke cabang stabil lain begitu titik setimbang yang ditempatinya hilang lewat saddle-node.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti cabang padat saat r naik hingga ujung lipatan, lalu lompat vertikal mengikuti panah ke cabang padat lain.</p>
<h4>Contoh &amp; latihan</h4><p>Mulai dari r = -3 (cabang bawah, x &lt; -1). Geser r naik melewati -2 (tetap di bawah!) hingga mencapai r = +2 (x = -1). Di r = +2,01, keadaan melompat ke cabang atas x ≈ +2! Bila r kemudian diturunkan kembali, ia bertahan di atas sampai r = -2 baru jatuh ke x ≈ -2. Latihan: Berapa lebar pita histeresis dalam satuan r? Kunci: 2 - (-2) = 4 satuan.</p>
<h4>Batas Cakupan</h4><p>Pembacaan siklus histeresis pada diagram kurva-S.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Mengira keadaan melompat kembali di r = 0 alih-alih di lipatan r = -2.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa tepat di setiap titik balik kurva-S, turunan dr/dx sama dengan nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfirmasi hubungan matematis dr/dx = 0 dengan f'(x) = 0 di lipatan saddle-node.</p>
<h4>Poin bahasan</h4><p>Diferensiasi implisit f(x; r(x)) = 0 memberi f_x + f_r (dr/dx) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Selama f_r != 0, maka dr/dx = 0 tepat jika dan hanya jika f_x = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan r = g(x) terhadap x dan cocokkan akarnya dengan daftar r_c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = x^3 - 3x: dr/dx = 3x^2 - 3 = 0 -&gt; x = +/- 1, tepat cocok dengan f_x = 3 - 3x^2 = 0! Latihan: Mengapa di titik garpu transkritikal dr/dx tidak selalu nol? Kunci: Karena di sana f_r = 0 sehingga rumus -f_x / f_r berbentuk 0/0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju keterampilan membaca diagram bifurkasi di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju interpretasi diagram bifurkasi di Bab 8. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap dr/dx = 0 juga harus berlaku pada titik potong transkritikal.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Membaca diagram bifurkasi</h2></summary>
<p><strong>Catatan:</strong> Bab 8 melatih pembaca menerjemahkan diagram bifurkasi yang sudah jadi kembali menjadi cerita perilaku sistem, jumlah titik setimbang, rezim stabil, dan prediksi loncatan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membaca diagram bifurkasi dengan satu saddle-node di r = 1 dan satu transkritikal di r = 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun uraian kualitatif lengkap hanya dari inspeksi visual diagram.</p>
<h4>Poin bahasan</h4><p>Segmen: r &lt; 1, 1 &lt; r &lt; 3, dan r &gt; 3.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap titik sudut atau persilangan pada sumbu r membagi daerah perilaku menjadi rezim berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Sapukan penggaris vertikal dari kiri ke kanan, catat jumlah dan jenis cabang pada tiap interval r.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r &lt; 1: hanya satu garis padat x*=0 (semua kondisi awal menuju 0). Saat r melewati 1: muncul pasangan cabang atas (padat) dan tengah (putus-putus) di luar 0 (sistem menjadi bistabil!). Saat r melewati 3: cabang tengah memotong x*=0 lewat transkritikal, sehingga x*=0 menjadi tak stabil dan hanya cabang atas yang menarik semua lintasan. Latihan: Kondisi awal mana yang akhirnya menuju cabang atas saat r = 2? Kunci: Semua titik awal di atas cabang tengah yang putus-putus (separatrix).</p>
<h4>Batas Cakupan</h4><p>Membaca basin of attraction (daerah tarik) dari garis putus-putus.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan fungsi cabang putus-putus sebagai batas pemisah daerah tarik.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi pembacaan diagram dengan mengecek perilaku asimtotik dari tiga titik awal berbeda pada satu nilai r tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggambar garis fase 1D langsung dari satu irisan vertikal diagram.</p>
<h4>Poin bahasan</h4><p>Garis fase 1D di r = r_0 adalah irisan vertikal diagram dengan arah panah menuju garis padat.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap cabang padat bertindak sebagai penarik lokal (attractor), sedangkan garis putus-putus sebagai penolak (repeller).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih nilai r_0 di dalam rezim, tandai posisi titik setimbang pada sumbu vertikal, lalu beri panah menuju titik stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Jika irisan r = 2 memotong garis padat di x = 0, garis putus-putus di x = 1, dan garis padat di x = 3: aliran di (-inf, 0) naik ke 0; di (0, 1) turun ke 0; di (1, 3) naik ke 3; dan di (3, inf) turun ke 3! Latihan: Ke mana titik awal x(0) = 1,2 bergerak? Kunci: Naik menuju x* = 3.</p>
<h4>Batas Cakupan</h4><p>Konversi balik diagram bifurkasi ke garis fase 1D.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 2.2.</p>
<h4>Kesalahan umum</h4><p>Menggambar panah mengalir ke arah cabang putus-putus.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan apakah suatu sistem memiliki sifat ireversibilitas (tak mudah dipulihkan) hanya dari bentuk diagram.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali tanda bistabilitas dari irisan vertikal yang memiliki &gt;= 2 cabang padat.</p>
<h4>Poin bahasan</h4><p>Bistabilitas: irisan vertikal memotong minimal 2 cabang stabil (padat) sekaligus.</p>
<h4>Definisi &amp; notasi</h4><p>Adanya bistabilitas berpasangan dengan lipatan saddle-node selalu mengindikasikan potensi histeresis.</p>
<h4>Rumus &amp; prosedur</h4><p>Pindai sumbu r untuk menemukan rentang tempat irisan vertikal memotong &gt;= 2 garis padat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada diagram kurva-S Bab 7, rentang -2 &lt; r &lt; +2 memiliki tepat 2 garis padat (bistabil). Menurunkan r dari +3 ke 0 tidak mengembalikan sistem ke cabang bawah! Latihan: Apakah pitchfork superkritis dx/dt = rx - x^3 untuk r &gt; 0 juga bistabil? Kunci: Ya, ada dua cabang stabil (+/- sqrt(r)), tetapi tidak ada histeresis karena tidak ada lipatan saddle-node.</p>
<h4>Batas Cakupan</h4><p>Deteksi bistabilitas dan ireversibilitas dari diagram.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Menyamakan setiap bistabilitas dengan histeresis meski tidak ada lipatan saddle-node.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun narasi bacaan diagram dalam 3 poin: rezim parameter, titik pemisah (ambang), dan risiko lompatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu meringkas diagram teknis menjadi informasi praktis bagi non-matematikawan.</p>
<h4>Poin bahasan</h4><p>Struktur: Rentang r | Perilaku Utama | Daerah Tarik / Catatan Risiko.</p>
<h4>Definisi &amp; notasi</h4><p>Menyebutkan jarak aman (margin) dari posisi parameter saat ini ke r_c sangat membantu mitigasi risiko.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih |r_operasi - r_c| dan identifikasi arah pergeseran berbahaya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ekosistem berada di r = 1,6 dan lipatan keruntuhan di r_c = 2,0, maka margin keamanan tinggal 0,4 satuan parameter sebelum populasi meloncat jatuh! Latihan: Apa saran pemantauan utama saat |r_operasi - r_c| mengecil? Kunci: Waspadai melambatnya pemulihan terhadap gangguan kecil (critical slowing down).</p>
<h4>Batas Cakupan</h4><p>Komunikasi hasil diagram bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya nilai r_c tanpa memberi tahu arah pergeseran parameter yang memicu keruntuhan.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Membedakan diagram bifurkasi Hopf dari diagram 1D melalui label 'amplitudo maksimum/minimum siklus'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali simbol lingkaran atau kurva amplitudo pada diagram Hopf.</p>
<h4>Poin bahasan</h4><p>Pada Hopf, sumbu vertikal kerap menampilkan r* = sqrt(mu) (amplitudo) yang bercabang dari fokus stabil.</p>
<h4>Definisi &amp; notasi</h4><p>Satu nilai r &gt; mu_c pada diagram Hopf berkorespondensi dengan seluruh osilasi periodik, bukan titik diam.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa legenda sumbu vertikal: apakah 'titik setimbang x*' atau 'ekstremum osilasi (maks/min)'.</p>
<h4>Contoh &amp; latihan</h4><p>Bila diagram menampilkan satu garis padat berubah putus-putus sambil membuka dua cabang padat simetris (atas: maks, bawah: min) dengan frekuensi omega_0 &gt; 0, itu adalah Hopf superkritis, bukan garpu 1D! Latihan: Mengapa label sumbu sangat menentukan? Kunci: Karena bentuk visual garpu superkritis dan amplop amplitudo Hopf superkritis tampak identik.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju jenis Hopf superkritis dan subkritis di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju perbandingan Hopf superkritis dan subkritis di Bab 9. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengira diagram amplop Hopf sebagai bifurkasi garpu dua titik setimbang diam.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Jenis Hopf superkritis dan subkritis</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membedakan secara tegas Hopf superkritis (melahirkan siklus batas stabil beramplitudo kecil) dari Hopf subkritis (memunculkan siklus batas tak stabil dan potensi lompatan).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan bentuk normal polar superkritis (dr/dt = mu r - r^3) melawan subkritis (dr/dt = mu r + r^3 - r^5).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari siklus batas stabil maupun tak stabil pada kedua model.</p>
<h4>Poin bahasan</h4><p>Superkritis: r* = sqrt(mu) stabil (mu &gt; 0). Subkritis: r^2 = (1 +/- sqrt(1 + 4mu))/2.</p>
<h4>Definisi &amp; notasi</h4><p>Tanda koefisien Lyapunov pertama l_1 (pada suku r^3) menentukan apakah Hopf bersifat superkritis (&lt; 0) atau subkritis (&gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan dr/dt = 0 untuk r &gt; 0 dan periksa tanda turunan f'(r) pada tiap akar positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada subkritis dr/dt = mu r + r^3 - r^5 dengan mu = -0,21: diskriminan 1 + 4(-0,21) = 0,16 -&gt; sqrt = 0,4. Jadi r^2 = 0,7 (r* = 0,837 stabil!) dan r^2 = 0,3 (r* = 0,548 tak stabil!). Fokus r = 0 stabil lokal hanya untuk gangguan &lt; 0,548! Latihan: Apa yang terjadi jika mu = -0,21 dan sistem diberi gangguan awal r(0) = 0,6? Kunci: Melintasi siklus tak stabil r = 0,548 lalu membesar menuju osilasi stabil r = 0,837.</p>
<h4>Batas Cakupan</h4><p>Analisis radial Hopf superkritis vs subkritis.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengira pada Hopf subkritis tidak ada osilasi sama sekali untuk mu &lt; 0.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang lahir-lenyap siklus batas (fold of cycles) pada Hopf subkritis di mu_s = -0,25.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan titik Hopf (mu = 0) dari bifurkasi saddle-node siklus batas (mu_s = -0,25).</p>
<h4>Poin bahasan</h4><p>Diskriminan 1 + 4mu = 0 -&gt; mu_s = -1/4 = -0,25.</p>
<h4>Definisi &amp; notasi</h4><p>Di mu_s = -0,25, siklus batas luar stabil dan siklus batas dalam tak stabil bertemu pada r* = 1/sqrt(2) ≈ 0,707 lalu lenyap.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek nilai dr/dt dan d(dr/dt)/dr pada mu = -0,25 dan r = 1/sqrt(2).</p>
<h4>Contoh &amp; latihan</h4><p>Di mu = -0,25, r^2 = 0,5: dr/dt = r(-0,25 + 0,5 - 0,25) = 0 dan turunan radial f'(r) = mu + 3r^2 - 5r^4 = -0,25 + 1,5 - 1,25 = 0! Ini adalah saddle-node of limit cycles. Latihan: Berapa nilai r* siklus batas stabil saat mu = 0 tepat di titik Hopf? Kunci: r^2 = 1 -&gt; r* = 1 (amplitudo sudah besar!).</p>
<h4>Batas Cakupan</h4><p>Titik lipatan siklus batas (saddle-node of cycles).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengira pada mu = 0 amplitudo osilasi subkritis mulai dari nol seperti superkritis.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan perilaku histeresis osilasi pada Hopf subkritis dibandingkan sifat mulus Hopf superkritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu meramalkan ambang mulai berosilasi dan ambang berhenti berosilasi pada sistem subkritis.</p>
<h4>Poin bahasan</h4><p>Ambang mulai: mu = 0 (fokus hilang kestabilan). Ambang berhenti: mu = -0,25 (siklus luar lenyap).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk mematikan osilasi besar yang terlanjur aktif di mu &gt; 0, parameter harus diturunkan melewati mu_s = -0,25!</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kedua nilai ambang (start dan stop) saat merangkum perilaku Hopf subkritis.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam rekayasa (misal getaran sayap pesawat / flutter), Hopf subkritis berbahaya karena getaran hebat bisa muncul mendadak akibat gangguan kecil bahkan saat mu = -0,1 (&lt; 0)! Latihan: Mengapa menaikkan lalu menurunkan mu sedikit di sekitar 0 gagal mematikan flutter subkritis? Kunci: Karena sistem tetap terkunci di siklus batas stabil r* ≈ 1 hingga mu &lt; -0,25.</p>
<h4>Batas Cakupan</h4><p>Signifikansi teknis bahaya flutter dan histeresis Hopf.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau kestabilan linier di r = 0 dan merasa aman selama mu &lt; 0.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel perbandingan dua jenis Hopf: koefisien r^3, amplitudo lahir, perilaku mu &lt; 0, dan histeresis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki rujukan cepat membedakan kedua jenis Hopf.</p>
<h4>Poin bahasan</h4><p>Superkritis: l_1 &lt; 0, lembut/reversibel, tanpa histeresis. Subkritis: l_1 &gt; 0, keras/meloncat, ada histeresis.</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya memiliki syarat linier identik (tr J = 0, det J &gt; 0); perbedaannya murni datang dari suku tak linier orde 3!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat linier (sama) dan sifat tak linier (berlawanan) dalam empat baris ringkas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dr/dt = mu r - r^3 (superkritis): mu = 0,04 -&gt; r* = 0,2 (kecil dan lembut). Pada subkritis dr/dt = mu r + r^3 - r^5: mu = 0,04 -&gt; r* = 1,02 (langsung besar!). Latihan: Mengapa analisis Jacobian saja tidak cukup membedakan superkritis dan subkritis? Kunci: Karena Jacobian hanya membaca suku linier, bukan koefisien Lyapunov pertama suku orde 3.</p>
<h4>Batas Cakupan</h4><p>Tabel pembanding terpadu superkritis vs subkritis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mencoba menentukan jenis Hopf (super vs sub) semata dari nilai eigen Jacobian.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan jari-jari siklus batas stabil pada dr/dt = mu r - 2r^3 dan dr/dt = mu r + 2r^3 - r^5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung r* dan ambang lipatan siklus mu_s saat koefisien r^3 diubah menjadi +/- 2.</p>
<h4>Poin bahasan</h4><p>Superkritis: mu - 2r^2 = 0 -&gt; r* = sqrt(mu/2). Subkritis: mu + 2r^2 - r^4 = 0 -&gt; r^2 = 1 +/- sqrt(1 + mu).</p>
<h4>Definisi &amp; notasi</h4><p>Memperbesar koefisien -2 pada suku r^3 memperkecil amplitudo osilasi superkritis.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan kuadrat dalam u = r^2 lalu tarik akar positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada superkritis dengan mu = 8: r* = sqrt(8/2) = 2. Pada subkritis: diskriminan 1 + mu = 0 -&gt; mu_s = -1! Pada mu = -0,75: r^2 = 1 +/- 0,5 -&gt; r* = sqrt(1,5) ≈ 1,22 (stabil) dan r* = sqrt(0,5) ≈ 0,71 (tak stabil). Latihan: Berapa lebar pita histeresis pada subkritis dr/dt = mu r + 2r^3 - r^5? Kunci: Dari mu_s = -1 hingga mu = 0 (lebar 1 satuan).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju bifurkasi berparameter dua di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju peta stabilitas dua parameter di Bab 10. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa akar u = r^2 harus bernilai positif agar menghasilkan siklus batas riil.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Bifurkasi pada model berparameter dua</h2></summary>
<p><strong>Catatan:</strong> Bab 10 memperluas analisis ke bidang parameter (r, h) atau (a, b) tempat kurva saddle-node dan Hopf bertemu pada titik kodimensi-dua seperti titik kuspa (cusp).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memetakan kurva saddle-node pada bidang parameter (r, h) untuk dx/dt = h + rx - x^3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan kurva kuspa 4r^3 - 27h^2 = 0 (yaitu h = +/- (2r/3) sqrt(r/3)).</p>
<h4>Poin bahasan</h4><p>f(x) = h + rx - x^3 = 0; f'(x) = r - 3x^2 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Kurva batas kodimensi-1 memisahkan bidang (r, h) menjadi wilayah 1 titik setimbang dan wilayah 3 titik setimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi x dari f = 0 dan f' = 0: r = 3x^2, lalu h = x^3 - rx = x^3 - 3x^3 = -2x^3.</p>
<h4>Contoh &amp; latihan</h4><p>Substitusi x = (r/3)^{1/2} ke h = -2x^3 menghasilkan |h| = 2(r/3)^{3/2}. Kuadratkan: h^2 = 4 r^3 / 27, yaitu 27h^2 = 4r^3! Untuk r = 3: h = +/- 2. Wilayah 3 titik (bistabil) berada di dalam lidah kuspa |h| &lt; 2(r/3)^{3/2}, r &gt; 0. Latihan: Di wilayah mana titik (r, h) = (3, 1) berada? Kunci: |1| &lt; 2 -&gt; di dalam wilayah 3 titik (bistabil).</p>
<h4>Batas Cakupan</h4><p>Konstruksi geometri kurva bifurkasi kuspa pada bidang (r, h).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat mengeliminasi h = x^3 - rx.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kedua cabang kurva kuspa dengan menguji titik sampel di dalam, tepat pada kurva, dan di luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek jumlah akar riil polinomial kubik melalui diskriminan Delta = 4r^3 - 27h^2.</p>
<h4>Poin bahasan</h4><p>Delta = 4r^3 - 27h^2: Delta &gt; 0 (3 akar), Delta = 0 (akar ganda), Delta &lt; 0 (1 akar).</p>
<h4>Definisi &amp; notasi</h4><p>Titik pertemuan dua cabang di (r, h) = (0, 0) disebut titik kuspa (codimension-2 cusp point).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 4r^3 - 27h^2 untuk tiga pasangan titik uji lalu cocokkan dengan akar aktualnya.</p>
<h4>Contoh &amp; latihan</h4><p>Uji (r, h) = (3, 2): 4(27) - 27(4) = 108 - 108 = 0 (tepat di kurva kuspa: x^3 - 3x - 2 = (x-2)(x+1)^2 = 0, akar ganda di x = -1!). Uji (3, 3): 108 - 243 = -135 &lt; 0 (1 akar). Uji (3, 0): 108 &gt; 0 (3 akar: -sqrt(3), 0, +sqrt(3)). Latihan: Cek jumlah akar pada (r, h) = (12, 16)! Kunci: 4(1728) - 27(256) = 6912 - 6912 = 0 (tepat 2 akar berbeda, salah satunya ganda).</p>
<h4>Batas Cakupan</h4><p>Uji diskriminan kubik pada bidang dua parameter.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Mengira titik (r, h) = (3, 0) memiliki 1 akar karena h = 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan konsep jalur melingkar halus menghindari lompatan katastrofik pada bidang parameter dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang jalur perubahan (r, h) yang memindahkan keadaan dari cabang bawah ke atas tanpa lompatan.</p>
<h4>Poin bahasan</h4><p>Lintasan mengitari titik kuspa (0, 0) melalui wilayah r &lt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan menakjubkan dari sistem 2-parameter: kita bisa berpindah cabang secara mulus dengan memutar mengitari titik kuspa!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jalur lurus (r = 3, h dari -3 ke +3) melawan jalur memutar (r turun ke -1 dulu, naikkan h ke +3, baru r naik ke 3).</p>
<h4>Contoh &amp; latihan</h4><p>Jalur lurus pada r = 3 melompat tiba-tiba saat h = +2! Jalur memutar lewat r = -1 hanya melewati wilayah 1 akar (Delta &lt; 0), sehingga transisi berlangsung 100% mulus tanpa loncatan. Latihan: Mengapa jalur lurus lewat r = -1 selalu bebas lompatan? Kunci: Karena untuk semua r &lt; 0, 4r^3 - 27h^2 &lt; 0 sehingga selalu hanya ada 1 titik setimbang.</p>
<h4>Batas Cakupan</h4><p>Manuver kontinu mengitari titik kuspa.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Menyangka semua perpindahan antar-cabang pada model kuspa wajib mengalami lompatan.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyajikan peta wilayah dua parameter dalam tabel ringkas: Wilayah | Syarat Ketidaksamaan | Jumlah Titik | Stabilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan seluruh wilayah diagram dua parameter secara presisi.</p>
<h4>Poin bahasan</h4><p>Wilayah 1: 4r^3 - 27h^2 &lt; 0 (monostabil). Wilayah 2: 4r^3 - 27h^2 &gt; 0 (bistabil).</p>
<h4>Definisi &amp; notasi</h4><p>Kurva batas 4r^3 - 27h^2 = 0 menandai himpunan bifurkasi saddle-node.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan rumus batas, satu titik uji per wilayah, dan perilaku khas tiap wilayah.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan: Wilayah monostabil (uji (0, 1): 1 titik stabil); Kurva batas (uji (3, 2): 1 stabil + 1 setengah-stabil); Wilayah bistabil (uji (3, 0): 2 stabil + 1 tak stabil). Latihan: Sebutkan koordinat titik kodimensi-2 tempat dua cabang lipatan bertemu! Kunci: Titik kuspa (r, h) = (0, 0).</p>
<h4>Batas Cakupan</h4><p>Format tabel peta dua parameter.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Tidak menyertakan titik sampel uji di setiap wilayah peta parameter.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan wilayah kurva kuspa pada model wabah serangga sederhana dengan dua parameter (k, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan nilai parameter aman dari wilayah ledakan wabah (bistabil).</p>
<h4>Poin bahasan</h4><p>Titik uji pada dx/dt = h + rx - x^3: tentukan nilai h_c saat r = 6 dan r = 9.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin besar r, semakin lebar lidah wilayah bistabil |h| &lt; 2(r/3)^{3/2}.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi r ke rumus 2(r/3)^{3/2} untuk menghitung lebar setengah wilayah bistabil.</p>
<h4>Contoh &amp; latihan</h4><p>Saat r = 6: h_c = 2(2)^{3/2} = 4 sqrt(2) ≈ 5,66. Saat r = 9: h_c = 2(3)^{3/2} = 6 sqrt(3) ≈ 10,39. Latihan: Apakah titik (r, h) = (9, 8) berada di wilayah bistabil atau monostabil? Kunci: Karena |8| &lt; 10,39, berada di wilayah bistabil (3 titik setimbang).</p>
<h4>Batas Cakupan</h4><p>Latihan kuantitatif pada batas wilayah kuspa.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Lupa pangkat 3/2 saat menghitung (r/3)^{3/2}.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan dua kurva batas pada sistem 2D (kurva saddle-node det J = 0 vs kurva Hopf tr J = 0, det J &gt; 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca titik pertemuan kodimensi-2 antara kurva saddle-node dan kurva Hopf.</p>
<h4>Poin bahasan</h4><p>Di titik Bogdanov-Takens: tr J = 0 DAN det J = 0 serentak (eigen ganda nol).</p>
<h4>Definisi &amp; notasi</h4><p>Pada bidang dua parameter, dua kurva batas dapat bertemu dan melahirkan perilaku dinamis yang lebih kaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Plot tr J = 0 dan det J = 0 pada bidang (a, b) lalu cari perpotongannya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tr J = a - b dan det J = b - 1: garis det J = 0 adalah b = 1; garis tr J = 0 adalah a = b. Kurva Hopf aktif pada a = b dengan b &gt; 1. Keduanya bertemu di (a, b) = (1, 1) (tr = 0, det = 0)! Latihan: Di sisi mana titik (a, b) = (2, 2) berada pada kurva Hopf? Kunci: Karena b = 2 &gt; 1, det J = 1 &gt; 0 dan tr J = 0 (aktif sebagai kandidat Hopf).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju tafsiran bifurkasi pada model nyata di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tafsiran model nyata di Bab 11. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Memperpanjang garis Hopf ke wilayah det J &lt; 0 padahal tidak ada nilai eigen imajiner di sana.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tafsiran bifurkasi pada model nyata</h2></summary>
<p><strong>Catatan:</strong> Bab 11 menerjemahkan ketiga jenis bifurkasi utama ke fenomena nyata: keruntuhan perikanan (saddle-node), ambang wabah/laser (transkritikal), dan osilasi biokimia/mekanik (Hopf).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan model populasi berpanen logistik dx/dt = r x (1 - x/K) - h sebagai bifurkasi saddle-node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung batas panen maksimum berkelanjutan (MSY) h_c = r K / 4.</p>
<h4>Poin bahasan</h4><p>f(x; h) = r x (1 - x/K) - h; f'(x) = r (1 - 2x/K) = 0 -&gt; x_c = K / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Jika laju panen h melampaui MSY = rK/4 sedikit saja, kedua titik setimbang lenyap dan populasi runtuh menuju punah!</p>
<h4>Rumus &amp; prosedur</h4><p>Setel turunan pertumbuhan f'(x) = 0 untuk mendapatkan kapasitas panen puncak x_c = K/2, lalu hitung h_c = f_pertumbuhan(K/2).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk danau dengan r = 0,8/tahun dan K = 1.000 ikan: x_c = 500 ikan dan h_c = (0,8 * 1.000) / 4 = 200 ikan/tahun. Jika nelayan memanen 210 ikan/tahun (&gt; 200), tidak ada keseimbangan dan populasi anjlok habis! Latihan: Bila h = 150 ikan/tahun, berapa dua titik keseimbangannya? Kunci: 0,8x - 0,0008x^2 = 150 -&gt; x^2 - 1000x + 187.500 = 0 -&gt; x* = 250 (tak stabil) dan x* = 750 (stabil).</p>
<h4>Batas Cakupan</h4><p>Aplikasi nyata saddle-node: batas panen maksimum lestari.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menetapkan kuota panen tepat pada h_c = rK/4 tanpa margin aman terhadap variasi cuaca.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang nyala laser dN/dt = (G N_0 - k) N - G alpha N^2 sebagai bifurkasi transkritikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ambang pemompaan atom N_0,c = k / G.</p>
<h4>Poin bahasan</h4><p>dN/dt = (G N_0 - k) N - G alpha N^2, dengan N = jumlah foton, G = penguatan, k = kehilangan.</p>
<h4>Definisi &amp; notasi</h4><p>Di bawah ambang N_0 &lt; k/G, laser hanya memancarkan cahaya lemah (N* = 0 stabil); di atas ambang, cahaya koheren muncul.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan N lalu samakan koefisien linier dengan nol untuk memperoleh N_0,c.</p>
<h4>Contoh &amp; latihan</h4><p>Misal G = 0,2 dan k = 1,0: ambang N_0,c = 1,0 / 0,2 = 5. Saat pemompaan N_0 = 8 dan alpha = 0,5: N* = (G N_0 - k)/(G alpha) = (1,6 - 1,0)/(0,1) = 6 satuan foton stabil! Latihan: Berapa jumlah foton stabil jika N_0 = 4? Kunci: N* = 0 (di bawah ambang N_0,c = 5).</p>
<h4>Batas Cakupan</h4><p>Aplikasi nyata transkritikal pada fisika laser.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 3.3.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan akar negatif N* = (G N_0 - k)/(G alpha) untuk N_0 &lt; k/G sebagai jumlah foton nyata.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan tanda-tanda peringatan dini (early warning signals) mendekati bifurkasi: melambatnya pemulihan dan naiknya ragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa konstanta waktu pemulihan tau = 1 / |f'(x*)| meledak saat mendekati r_c.</p>
<h4>Poin bahasan</h4><p>tau = 1 / |lambda_maks| -&gt; tak terhingga saat lambda_maks -&gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Fenomena ini dikenal sebagai critical slowing down dan terlihat pada ekosistem, iklim, maupun jaringan listrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tau pada dua titik operasi berbeda (jauh vs dekat r_c) untuk membandingkan kecepatan pulih.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model panen Subbab A (r = 0,8, K = 1.000): saat h = 150, titik stabil x* = 750 memiliki f' = 0,8(1 - 1,5) = -0,4 -&gt; tau = 2,5 tahun. Saat h = 199 (dekat 200!), x* ≈ 535 memiliki f' = -0,056 -&gt; tau ≈ 17,9 tahun (7 kali lebih lambat!). Latihan: Apa dampak praktis tau yang sangat besar terhadap gangguan kecil? Kunci: Populasi membutuhkan waktu sangat lama untuk kembali pulih dan mudah terseret jatuh ke bawah ambang tak stabil.</p>
<h4>Batas Cakupan</h4><p>Mekanisme critical slowing down di dunia nyata.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Menganggap sistem yang selalu tampak dekat x_c otomatis stabil aman selama belum melompat.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Meringkas keterkaitan tiga mekanisme bifurkasi terhadap sinyal operasional nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan gejala lapangan (keruntuhan, ambang nyala, atau mulai berosilasi) ke jenis bifurkasi yang sesuai.</p>
<h4>Poin bahasan</h4><p>Tiba-tiba punah/runtuh -&gt; Saddle-node; ambang aktif dari nol -&gt; Transkritikal; muncul denyut/osilasi -&gt; Hopf.</p>
<h4>Definisi &amp; notasi</h4><p>Pola transisi di data pengamatan langsung membantu memilih kelas model matematika yang tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat gejala kualitatif utama sebelum menurunkan persamaan diferensial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Populasi ganggang yang langsung berubah warna dalam 1 musim -&gt; indikasi saddle-node; reaksi kimia yang mulai berdenyut periodik warna biru-merah -&gt; indikasi Hopf (seperti BZ/Brusselator). Latihan: Jika suatu penyakit menular mulai mewabah begitu angka reproduksi dasar R_0 &gt; 1, bifurkasi apa yang terjadi di R_0 = 1? Kunci: Transkritikal (titik bebas penyakit bertukar kestabilan dengan titik endemik).</p>
<h4>Batas Cakupan</h4><p>Pemetaan diagnostik fenomena nyata ke jenis bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 3.3 &amp; 8.3.</p>
<h4>Kesalahan umum</h4><p>Memilih model Hopf untuk sistem yang tidak pernah berosilasi secara periodik.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan asumsi parameter tetap pada model nyata saat lingkungan berubah musiman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali batas berlakunya analisis bifurkasi otonom.</p>
<h4>Poin bahasan</h4><p>Asumsi kuasi-statis: parameter r berubah jauh lebih lambat dibanding skala waktu relaksasi tau.</p>
<h4>Definisi &amp; notasi</h4><p>Jika parameter bergerak cepat melewati r_c, sistem bisa mengalami keterlambatan loncatan (delayed bifurcation).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan laju geser parameter dr/dt terhadap kecepatan pulih |f'(x*)|.</p>
<h4>Contoh &amp; latihan</h4><p>Jika waktu pulih ekosistem tau = 2,5 tahun sementara kuota panen diubah tiap bulan, asumsi keseimbangan kuasi-statis tidak akurat; dinamika transien wajib disimulasikan. Latihan: Kapan analisis diagram bifurkasi statis paling sah dipakai? Kunci: Saat perubahan parameter sangat lambat dibanding waktu relaksasi sistem.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju tabel jenis bifurkasi di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju tabel ringkasan jenis bifurkasi di Bab 12. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kecepatan perubahan parameter saat memprediksi momen keruntuhan aktual.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Tabel jenis bifurkasi</h2></summary>
<p><strong>Catatan:</strong> Bab 12 menyusun tabel rujukan baku empat jenis bifurkasi utama (saddle-node, transkritikal, pitchfork, dan Hopf) lengkap dengan bentuk normal, syarat turunan, dan contoh pengisiannya.</p>
<details>
<summary><h3>A. Kolom jenis</h3></summary>
<p><strong>Catatan:</strong> Menetapkan lima kolom standar pada tabel klasifikasi bifurkasi lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menata kolom Jenis | Dimensi Min | Bentuk Normal | Syarat Kritis | Ciri Potret Fase.</p>
<h4>Poin bahasan</h4><p>4 baris utama: Saddle-node, Transkritikal, Pitchfork (super/sub), Hopf (super/sub).</p>
<h4>Definisi &amp; notasi</h4><p>Kolom 'Dimensi Min' langsung memisahkan tiga bifurkasi 1D dari Hopf yang membutuhkan minimal 2D.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan keempat jenis secara berurutan menurut tingkat kekompleksan gejalanya.</p>
<h4>Contoh &amp; latihan</h4><p>Saddle-node (1D, dx/dt = r +/- x^2); Transkritikal (1D, dx/dt = rx - x^2); Pitchfork (1D, dx/dt = rx -/+ x^3); Hopf (2D, dr/dt = mu r -/+ r^3, dtheta/dt = omega). Latihan: Manakah dari keempat jenis yang membutuhkan paling sedikit dua persamaan diferensial? Kunci: Hopf.</p>
<h4>Batas Cakupan</h4><p>Arsitektur kolom tabel klasifikasi bifurkasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju kolom tanda ciri di Subbab B. Sumber: Strogatz (2024), Ch. 3 &amp; 8.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan bentuk normal 1D dan 2D tanpa menulis kolom dimensi minimum.</p>
</details>
<details>
<summary><h3>B. Kolom tanda ciri</h3></summary>
<p><strong>Catatan:</strong> Menuliskan tanda ciri aljabar unik di titik kritis untuk setiap baris tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan setiap jenis lewat daftar nilai f_x, f_r, f_{xx}, f_{xxx}, serta tr J dan det J.</p>
<h4>Poin bahasan</h4><p>SN: f_x=0, f_r!=0, f_{xx}!=0. TC: f_x=0, f_r=0, f_{xx}!=0. PF: f_x=0, f_r=0, f_{xx}=0, f_{xxx}!=0. Hopf: tr J=0, det J&gt;0, alpha'!=0.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan pengecekan bertingkat (f_r -&gt; f_{xx} -&gt; f_{xxx}) langsung mengarahkan setiap model 1D ke satu jenis tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan: cek det J / tr J dulu untuk 2D; untuk 1D cek f_r, lalu f_{xx}, lalu f_{xxx}.</p>
<h4>Contoh &amp; latihan</h4><p>Bila suatu fungsi 1D memenuhi f = 0, f_x = 0, f_r = 0, f_{xx} = 0, dan f_{xxx} = -6 &lt; 0: langsung jatuh ke baris Pitchfork Superkritis! Latihan: Jika f = 0, f_x = 0, dan f_r = 2 != 0, jenis apa yang muncul? Kunci: Saddle-node (bila f_{xx} != 0).</p>
<h4>Batas Cakupan</h4><p>Aturan tanda ciri turunan parsial dan nilai eigen.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian lengkap di Subbab C. Sumber: Strogatz (2024), Ch. 8.1-8.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa f_{xr} != 0 pada baris transkritikal dan pitchfork.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi penuh tabel klasifikasi untuk tiga model latihan: dx/dt = r + 1 - x^2, dx/dt = x(r - 2 - x), dan dr/dt = (mu-1)r - r^3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil memetakan persamaan konkret yang sudah tergeser pusatnya ke dalam tabel.</p>
<h4>Poin bahasan</h4><p>Model 1: r_c = -1 (SN). Model 2: r_c = 2 (TC). Model 3: mu_c = 1 (Hopf superkritis).</p>
<h4>Definisi &amp; notasi</h4><p>Pergeseran konstanta (seperti +1 atau -2) tidak mengubah jenis bifurkasi, hanya lokasi r_c-nya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lokasi kritis tiap model terlebih dulu, evaluasi turunan di titik itu, baru isi baris tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Model 1 di (0, -1): f_r = 1, f_{xx} = -2 -&gt; Saddle-node (0 &lt;-&gt; 2 titik). Model 2 di (0, 2): f_r = 0, f_{xx} = -2, f_{xr} = 1 -&gt; Transkritikal (tukar kestabilan). Model 3 di r=0, mu=1: lahir siklus r* = sqrt(mu - 1) -&gt; Hopf superkritis. Latihan: Di mana nilai kritis mu_c bila Model 3 ditambah konstanta menjadi dr/dt = (mu + 3)r - r^3? Kunci: mu_c = -3.</p>
<h4>Batas Cakupan</h4><p>Latihan pengisian tabel pada model bergeser.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3 &amp; 8.</p>
<h4>Kesalahan umum</h4><p>Menganggap persamaan f(x; r) = rx - x^2 - 2x berbeda jenis karena ada suku -2x.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi kolom 'Ciri Potret Fase' terhadap tanda eigen di kedua sisi nilai kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada kontradiksi antara syarat aljabar dan sketsa perubahan cabang.</p>
<h4>Poin bahasan</h4><p>Uji silang: di kiri dan kanan r_c, jumlah titik setimbang dan kestabilannya harus cocok dengan jenis di tabel.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling umum dalam tabel adalah menukar jumlah titik stabil pada subkritis vs superkritis.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kolom Syarat Kritis dengan sketsa irisan r_c - 0,1 dan r_c + 0,1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baris Pitchfork Subkritis (dx/dt = rx + x^3): untuk r = -0,1 ada 3 titik (1 stabil tengah, 2 tak stabil luar), bukan 3 titik stabil! Latihan: Cek baris Hopf Superkritis saat mu = 0,1: berapa titik setimbang dan berapa siklus batas? Kunci: 1 titik fokus tak stabil dan 1 siklus batas stabil.</p>
<h4>Batas Cakupan</h4><p>Uji silang isi tabel klasifikasi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Salah menulis kestabilan titik r = 0 setelah bifurkasi Hopf.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyimpan tabel jenis bifurkasi sebagai lembar kerja portabel untuk soal cerita maupun kajian kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta tunggal untuk mengidentifikasi bifurkasi apa pun di sisa buku.</p>
<h4>Poin bahasan</h4><p>Tandai pula rujukan tambahan: syarat non-degenerasi l_1 != 0 untuk memisahkan Hopf superkritis vs subkritis.</p>
<h4>Definisi &amp; notasi</h4><p>Menambahkan baris pengingat 'kasus degenerat' membantu mencegah salah klasifikasi pada soal jebakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan keempat baris baku ditambah satu baris catatan pengecualian (mis. r - x^3).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh catatan pengecualian: 'f = r - x^3: f = f_x = 0 di (0, 0), tetapi f_{xx} = 0 dan f_r = 1 != 0 -&gt; BUKAN bifurkasi, hanya titik belok monoton.' Latihan: Sebutkan 1 contoh pengecualian 2D di mana tr J = 0 tetapi tidak ada Hopf! Kunci: Kasus det J &lt; 0 (titik pelana netral).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju kesalahan umum bifurkasi di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju daftar kesalahan umum bifurkasi di Bab 13. Sumber: Strogatz (2024), Ch. 3 &amp; 8.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan baris kasus degenerat saat menguji fungsi tak baku.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum bifurkasi</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah tiga kekeliruan paling sering muncul dalam analisis bifurkasi (salah menghitung r_c, tertukar jenis, mengabaikan syarat transversality) beserta cara memperbaikinya.</p>
<details>
<summary><h3>A. Salah menentukan nilai kritis</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kekeliruan aljabar saat menyelesaikan f(x; r) = 0 dan f'(x; r) = 0 secara tidak serentak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan memakai turunan pertama saja atau salah tanda konstanta.</p>
<h4>Poin bahasan</h4><p>Wajib sistem simultan: f(x_c; r_c) = 0 DAN f'(x_c; r_c) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Menyelesaikan f' = 0 hanya memberi koordinat x_c; r_c baru didapat setelah x_c dimasukkan kembali ke f = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lakukan uji balik: substitusikan (x_c, r_c) yang ditemukan ke persamaan f awal dan f'.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f(x; r) = r - 4x + x^2: f' = -4 + 2x = 0 -&gt; x_c = 2. Kesalahan umum: mengira r_c = 2! Nilai benar: r_c - 4(2) + 4 = 0 -&gt; r_c = 4. Cek balik: f(2; 4) = 4 - 8 + 4 = 0 (cocok!). Latihan: Temukan nilai r_c yang benar untuk f(x; r) = r + 6x + x^2! Kunci: x_c = -3; r_c - 18 + 9 = 0 -&gt; r_c = 9.</p>
<h4>Batas Cakupan</h4><p>Pencegahan salah hitung r_c lewat uji balik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju kesalahan tertukar jenis di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai x_c otomatis sama dengan nilai kritis r_c.</p>
</details>
<details>
<summary><h3>B. Tertukar jenis bifurkasi</h3></summary>
<p><strong>Catatan:</strong> Membedakan jebakan visual ketika dua cabang tampak serupa atau ketika f(x; r) ditulis dalam bentuk terfaktor tidak baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan transkritikal dari saddle-node maupun garpu meski ada pergeseran koordinat.</p>
<h4>Poin bahasan</h4><p>Pergeseran u = x - x_c dan mu = r - r_c membawa sistem ke bentuk normal standar.</p>
<h4>Definisi &amp; notasi</h4><p>Jangan menilai jenis bifurkasi dari bentuk mentah sebelum menggeser pusat koordinat ke (x_c, r_c)!</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis x = x_c + u dan r = r_c + mu, ekspansi fungsi dalam u dan mu, lalu baca suku orde terendahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dx/dt = (x - 1)(r - x - 1) di (x_c, r_c) = (1, 2): substitusi x = 1 + u, r = 2 + mu menghasilkan du/dt = u(mu - u) = mu u - u^2 -&gt; jelas TRANSKRITIKAL! Latihan: Jika dx/dt = (x - 2)(r - (x - 2)^2), jenis bifurkasi apa di (2, 0)? Kunci: Ganti u = x - 2 -&gt; du/dt = ru - u^3 (PITCHFORK SUPERKRITIS).</p>
<h4>Batas Cakupan</h4><p>Trik normalisasi koordinat lokal u = x - x_c.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pengabaian syarat transversality di Subbab C. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Langsung menebak jenis bifurkasi tanpa menggeser titik asal ke (x_c, r_c).</p>
</details>
<details>
<summary><h3>C. Mengabaikan syarat transversality</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa nilai eigen yang hanya menyentuh nol atau sumbu imajiner tanpa menyeberang gagal menghasilkan bifurkasi baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali kegagalan transversality baik di 1D (f_r = 0 tanpa perpotongan) maupun 2D (alpha'(mu_c) = 0).</p>
<h4>Poin bahasan</h4><p>Contoh gagal 1D: dx/dt = r^2 + x^2 (untuk r != 0 tidak ada akar; di r = 0 hanya satu titik). Contoh gagal Hopf: tr J = -2 mu^2.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat transversality memastikan kurva parameter menembus batas hiperbolik, bukan sekadar menyinggungnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda di kiri dan kanan r_c (r_c - 0,01 dan r_c + 0,01) serta turunan terhadap parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dx/dt = r^2 - x^2: untuk r = -1 ada 2 titik (+/- 1), di r = 0 ada 1 titik, untuk r = +1 ada 2 titik (+/- 1) dengan kestabilan yang SAMA PERSIS (+1 stabil, -1 tak stabil)! Ini melanggar transversality saddle-node (f_r = 2r = 0 di r = 0). Latihan: Apakah tr J = mu^2 - 0,5, det J = 1 mengalami Hopf di mu = sqrt(0,5)? Kunci: Ya, karena alpha'(mu) = mu = sqrt(0,5) != 0!</p>
<h4>Batas Cakupan</h4><p>Audit syarat transversality pada 1D dan 2D.</p>
<h4>Keterkaitan</h4><p>Menuju SOP perbaikan kesalahan di Subbab D. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap akar persamaan tr J = 0 pasti menghasilkan bifurkasi Hopf.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun ceklis 4 langkah wajib sebelum menetapkan putusan jenis dan lokasi bifurkasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki analisis bifurkasi yang meragukan secara sistematis.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) uji balik f=0 &amp; f'=0/tr J=0; (2) cek det J &gt; 0 untuk Hopf; (3) geser u = x - x_c; (4) uji kedua sisi r_c +/- eps.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat langkah menangkap seluruh sumber salah hitung dan salah klasifikasi utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan keempat langkah secara berurutan setiap kali menyelesaikan soal atau model baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh koreksi: Seorang siswa mengira J = [[mu, 1], [1, -mu]] mengalami Hopf di mu = 0 karena tr J = 0. Langkah (2) langsung menggugurkannya: det J = -mu^2 - 1 = -1 &lt; 0 di mu = 0 (titik pelana, bukan fokus!). Latihan: Apa syarat tanda elemen (1,2) dan (2,1) agar det J &gt; 0 di mu = 0? Kunci: Hasil kalinya harus negatif (misal +1 dan -1 sehingga det J = +1 &gt; 0).</p>
<h4>Batas Cakupan</h4><p>SOP validasi empat langkah analisis bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Melewatkan langkah (4) uji dua sisi r_c - eps dan r_c + eps.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih deteksi kesalahan pada model jebakan dx/dt = r^2 + x^2 dan dx/dt = r + x^3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa kedua model jebakan itu bukan saddle-node standar.</p>
<h4>Poin bahasan</h4><p>Pada f(x; r) = r^2 + x^2: untuk r != 0, f &gt; 0 selalu. Pada f(x; r) = r + x^3: f'(x) = 3x^2 &gt;= 0 selalu.</p>
<h4>Definisi &amp; notasi</h4><p>Uji langsung pada r = -1 dan r = +1 selalu membongkar kasus jebakan dalam beberapa detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan r = -1, r = 0, r = +1 dan gambar tanda panah garis fase.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dx/dt = r + x^3: r = -1 -&gt; satu titik tak stabil x* = +1 (f' = +3); r = 0 -&gt; x* = 0 (f' = 0, masih tak stabil); r = +1 -&gt; satu titik tak stabil x* = -1 (f' = +3). Potret fase tidak berubah! Latihan: Hitung jumlah akar riil dx/dt = r^2 + x^2 saat r = -2 dan r = +2! Kunci: Nol akar pada keduanya.</p>
<h4>Batas Cakupan</h4><p>Latihan identifikasi kasus non-bifurkasi.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Memaksakan label 'saddle-node' pada setiap fungsi yang memiliki f(0; 0) = f_x(0; 0) = 0.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelengkapan konfirmasi perubahan kestabilan lokal di kedua sisi titik kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan nilai eigen nol degenerat dari perubahan jenis titik yang sah.</p>
<h4>Poin bahasan</h4><p>Syarat akhir sah: jenis/jumlah titik setimbang atau siklus batas di r_c - eps berbeda secara topologis dari r_c + eps.</p>
<h4>Definisi &amp; notasi</h4><p>Ekuivalensi topologis memastikan tidak ada perubahan palsu akibat sekadar pergeseran skala koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan ringkasan (jumlah titik stabil, tak stabil, siklus stabil, siklus tak stabil) di kedua sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada transkritikal dx/dt = rx - x^2, di r = -1 titik x = 0 stabil; di r = +1 titik x = 0 tak stabil (tanda f'(0) berubah dari -1 ke +1!). Ini perubahan sah. Latihan: Mengapa perubahan kestabilan pada dx/dt = r^2 x tidak sah sebagai transkritikal? Kunci: Karena di r = -1 maupun r = +1, f'(0) = r^2 = +1 &gt; 0 (keduanya sama-sama tak stabil).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju paket latihan saddle-node di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan bifurkasi saddle-node di Bab 14. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek nilai di r = r_c tanpa membandingkan r_c - eps dan r_c + eps.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan saddle-node</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan paket latihan terstruktur untuk menguasai bifurkasi saddle-node satu parameter, dua parameter, soal campuran, dan pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal satu parameter</h3></summary>
<p><strong>Catatan:</strong> Tiga soal menentukan (x_c, r_c) dan sisi kemunculan dua titik setimbang pada sistem 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menyelesaikan f = f' = 0 secara cepat dan memeriksa kestabilan kedua cabang.</p>
<h4>Poin bahasan</h4><p>Soal 1: dx/dt = r + x^2 - 2x. Soal 2: dx/dt = r - x^2 + 6x. Soal 3: dx/dt = r + x - ln(x+1) (x &gt; -1).</p>
<h4>Definisi &amp; notasi</h4><p>Ketiganya merupakan variasi saddle-node dengan pergeseran pusat maupun fungsi non-polinomial.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan f' = 0 -&gt; x_c, substitusi ke f = 0 -&gt; r_c, lalu uji nilai f pada satu sisi r_c.</p>
<h4>Contoh &amp; latihan</h4><p>Penyelesaian Soal 1: f' = 2x - 2 = 0 -&gt; x_c = 1; r_c + 1 - 2 = 0 -&gt; r_c = 1. Untuk r &lt; 1 muncul dua akar! Latihan: Selesaikan Soal 2 dan Soal 3 secara mandiri sebelum membuka Subbab D! Kunci: Soal 2: x_c = 3, r_c = -9 (dua akar di r &gt; -9). Soal 3: f' = 1 - 1/(x+1) = 0 -&gt; x_c = 0, r_c = 0 (dua akar di r &lt; 0).</p>
<h4>Batas Cakupan</h4><p>Latihan dasar saddle-node satu parameter.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal dua parameter di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa domain x &gt; -1 pada fungsi logaritma Soal 3.</p>
</details>
<details>
<summary><h3>B. Soal dua parameter</h3></summary>
<p><strong>Catatan:</strong> Menentukan kurva batas saddle-node pada bidang dua parameter (a, b) untuk model dx/dt = a - b x + x^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeliminasi x untuk memperoleh persamaan parabola batas pada bidang (a, b).</p>
<h4>Poin bahasan</h4><p>f(x) = x^2 - bx + a; f'(x) = 2x - b = 0 -&gt; x_c = b/2.</p>
<h4>Definisi &amp; notasi</h4><p>Kurva batas saddle-node pada kuadratik bertepatan tepat dengan syarat diskriminan b^2 - 4a = 0!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi x_c = b/2 ke f(x_c) = 0 lalu gambarkan parabola a = b^2 / 4.</p>
<h4>Contoh &amp; latihan</h4><p>Dari a - b(b/2) + b^2/4 = 0 didapat a = b^2 / 4. Wilayah dua akar adalah a &lt; b^2/4; wilayah nol akar adalah a &gt; b^2/4. Latihan: Apakah titik (a, b) = (3, 4) memiliki dua titik setimbang? Kunci: b^2/4 = 16/4 = 4; karena a = 3 &lt; 4, ya ada 2 titik setimbang (x* = 1 stabil, x* = 3 tak stabil)!</p>
<h4>Batas Cakupan</h4><p>Latihan pemetaan parabola batas pada bidang (a, b).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 3.6.</p>
<h4>Kesalahan umum</h4><p>Salah tanda ketidaksamaan antara wilayah 2 akar dan 0 akar.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Memilih mana di antara tiga persamaan yang benar-benar mengalami saddle-node, lalu menghitung ambang kritisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyaring sistem transkritikal dan non-bifurkasi dari saddle-node.</p>
<h4>Poin bahasan</h4><p>A: dx/dt = rx - 2x^2. B: dx/dt = r + 4x - x^2. C: dx/dt = r - 2x - x^3.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan uji cepat f' = 0 dan tanda f_r.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji masing-masing: apakah f' memiliki akar riil dan apakah f_r != 0 di akar tersebut?</p>
<h4>Contoh &amp; latihan</h4><p>Cek A: di (0, 0), f_r = 0 -&gt; transkritikal (bukan SN). Cek C: f' = -2 - 3x^2 &lt; 0 selalu -&gt; tak ada bifurkasi. Cek B: f' = 4 - 2x = 0 -&gt; x_c = 2, r_c = -4, f_r = 1 != 0 -&gt; SADDLE-NODE! Latihan: Hitung kedua titik setimbang model B saat r = 5! Kunci: 5 + 4x - x^2 = 0 -&gt; x^2 - 4x - 5 = 0 -&gt; x* = 5 (stabil) dan x* = -1 (tak stabil).</p>
<h4>Batas Cakupan</h4><p>Latihan pembedaan saddle-node dari model pengecoh.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan langkah demi langkah di Subbab D. Sumber: Strogatz (2024), Ch. 3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Memaksakan perhitungan saddle-node pada model C yang turunannya selalu negatif.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Pembahasan verifikasi lengkap untuk ketiga soal Subbab A sampai C menggunakan uji balik dan tanda f''(x_c).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit sendiri ketelitian hitungan tanpa bergantung pada kunci singkat.</p>
<h4>Poin bahasan</h4><p>Verifikasi: f(x_c; r_c) = 0, f'(x_c; r_c) = 0, f''(x_c) != 0, f_r(x_c; r_c) != 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Soal 3 (ln), f''(x) = 1/(x+1)^2 = +1 &gt; 0 di x_c = 0 sehingga kurva berbentuk mangkuk terbuka ke atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kedua sisi r_c untuk memastikan jumlah akar berubah tepat dari 0 ke 2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Soal 3 saat r = 0: f(x) = x - ln(x+1) &gt;= 0 (hanya nol di x = 0). Saat r = -0,1: f(0) = -0,1 &lt; 0 sedangkan f(-0,5) ≈ +0,09 &gt; 0 dan f(1) ≈ +0,21 &gt; 0 -&gt; jadi 2 akar lahir untuk r &lt; 0! Catatan koreksi penting: bila fungsi adalah r + x - ln(x+1), dua akar lahir pada r &lt; 0 (karena f_r=+1 dan f''=+1 sama tanda!). Latihan: Mengapa uji numerik di r = -0,1 sangat penting? Kunci: Untuk menangkap kesalahan tanda sisi kemunculan dua akar dengan segera.</p>
<h4>Batas Cakupan</h4><p>Koreksi teliti arah sisi dua akar via uji numerik.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Melewatkan uji numerik di satu titik sampel sehingga keliru tanda &gt; atau &lt; untuk sisi dua akar.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa pada setiap soal saddle-node di Bab 14, dua titik yang lahir selalu terdiri dari 1 stabil dan 1 tak stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa tanda f'(x*) untuk x_c - delta dan x_c + delta.</p>
<h4>Poin bahasan</h4><p>Karena f''(x_c) != 0, f'(x) bersifat linier lokal f'(x_c + delta) ≈ f''(x_c) * delta.</p>
<h4>Definisi &amp; notasi</h4><p>Maka di satu sisi akar selalu bernilai negatif (stabil) dan di sisi lain positif (tak stabil).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji x* pada Soal 2 saat r = 0 (x^2 - 6x = 0 -&gt; x = 0 dan x = 6).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Soal 2 (f = r - x^2 + 6x), f'(x) = -2x + 6. Saat r = 0: x* = 0 memberi f'(0) = +6 &gt; 0 (tak stabil); x* = 6 memberi f'(6) = -6 &lt; 0 (stabil). Latihan: Sebutkan pasangan kestabilan pada Soal 1 saat r = 0 (x^2 - 2x = 0 -&gt; x = 0 dan x = 2)! Kunci: Pada f(x) = x^2 - 2x, f'(x) = 2x - 2, sehingga x* = 0 stabil (f'(0) = -2) dan x* = 2 tak stabil (f'(2) = +2).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju paket latihan Hopf di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju paket latihan bifurkasi Hopf di Bab 15. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Salah menyimpulkan kedua akar baru sama-sama stabil.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan Hopf</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menyajikan paket latihan bifurkasi Hopf 2D: menguji transisi fokus ke siklus, menghitung nilai kritis mu_c dari trace/determinan, serta soal campuran.</p>
<details>
<summary><h3>A. Soal fokus menjadi siklus</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi perubahan titik fokus menjadi siklus batas stabil pada sistem polar dr/dt = (mu - 2)r - r^3; dtheta/dt = 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan nilai mu_c, jenis kestabilan titik asal di kedua sisi, serta amplitudo dan periode osilasi.</p>
<h4>Poin bahasan</h4><p>mu_c = 2; untuk mu &gt; 2: r* = sqrt(mu - 2), periode T = 2 pi / 3.</p>
<h4>Definisi &amp; notasi</h4><p>Laju rotasi sudut dtheta/dt = 3 konstan menentukan periode siklus yang lahir di mu_c = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan dr/dt = 0 untuk r &gt;= 0 lalu cek tanda d(dr/dt)/dr di r = 0 dan r = r*.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mu = 1: r = 0 fokus stabil (turunan -1). Saat mu = 6: r = 0 fokus tak stabil (turunan +4) dan siklus batas stabil muncul di r* = sqrt(6 - 2) = 2 dengan periode T = 2 pi / 3 ≈ 2,09! Latihan: Pada mu berapa jari-jari siklus batas mencapai r* = 3? Kunci: sqrt(mu - 2) = 3 -&gt; mu = 11.</p>
<h4>Batas Cakupan</h4><p>Latihan sistem polar Hopf superkritis.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju penentuan kritis sistem Kartesius di Subbab B. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengira periode osilasi bergantung pada nilai mu padahal dtheta/dt = 3 konstan.</p>
</details>
<details>
<summary><h3>B. Soal penentuan kritis</h3></summary>
<p><strong>Catatan:</strong> Menentukan nilai kritis Hopf mu_c dan frekuensi lahir omega_0 untuk sistem 2D dengan Jacobian J = [[mu - 1, -2], [3, -1]].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan syarat tr J = 0, det J &gt; 0, dan d(tr J)/dmu != 0.</p>
<h4>Poin bahasan</h4><p>tr J = (mu - 1) - 1 = mu - 2. det J = -(mu - 1) + 6 = 7 - mu.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat det J &gt; 0 wajib diverifikasi tepat pada nilai mu_c hasil penyelesaian tr J = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan tr J = 0, substitusi mu_c ke det J, lalu hitung omega_0 = sqrt(det J(mu_c)).</p>
<h4>Contoh &amp; latihan</h4><p>tr J = mu - 2 = 0 -&gt; mu_c = 2. Di mu_c = 2: det J = 7 - 2 = 5 &gt; 0 (sah!). d(tr J)/dmu = +1 != 0 (transversality terpenuhi!). Frekuensi lahir omega_0 = sqrt(5) ≈ 2,24 rad/s. Latihan: Berapa nilai eigen tepat di mu_c = 2? Kunci: lambda = +/- i sqrt(5).</p>
<h4>Batas Cakupan</h4><p>Penentuan kritis Hopf lewat matriks Jacobian 2x2.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa tanda det J &gt; 0 di mu_c.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Membedakan sistem yang benar-benar mengalami Hopf dari sistem dengan det J &lt; 0 pada tr J = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyaring kasus titik pelana dari kandidat Hopf sejati.</p>
<h4>Poin bahasan</h4><p>Model X: J = [[mu, -4], [1, mu - 2]]. Model Y: J = [[mu, 4], [1, mu - 2]].</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan tanda elemen off-diagonal: hasil kali negatif cenderung membuat det J &gt; 0; hasil kali positif cenderung negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu_c dari tr J = 0 pada kedua model, lalu cek det J(mu_c).</p>
<h4>Contoh &amp; latihan</h4><p>Keduanya memiliki tr J = 2mu - 2 = 0 -&gt; mu_c = 1. Model X: di mu = 1, J = [[1, -4], [1, -1]] -&gt; det = -1 + 4 = +3 &gt; 0 (HOPF SAH, omega_0 = sqrt(3)!). Model Y: di mu = 1, J = [[1, 4], [1, -1]] -&gt; det = -1 - 4 = -5 &lt; 0 (BUKAN Hopf, titik pelana!). Latihan: Apa nilai eigen Model Y di mu = 1? Kunci: lambda^2 - 5 = 0 -&gt; lambda = +/- sqrt(5) (riil berlawanan tanda).</p>
<h4>Batas Cakupan</h4><p>Penyaringan kandidat Hopf terhadap titik pelana.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda positif pada hasil kali elemen off-diagonal.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Membahas langkah verifikasi lengkap model Brusselator klasik pada titik setimbang (x*, y*) = (a, b/a) dengan a = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan ambang Hopf b_c = 1 + a^2 = 2 pada reaksi kimia osilator terkenal.</p>
<h4>Poin bahasan</h4><p>dx/dt = a - (b+1)x + x^2 y; dy/dt = bx - x^2 y. Jacobian di (a, b/a): J = [[b - 1, a^2], [-b, -a^2]].</p>
<h4>Definisi &amp; notasi</h4><p>Determinan J adalah a^2 (selalu positif untuk a &gt; 0!), sehingga tr J = b - 1 - a^2 = 0 langsung memberi Hopf!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi a = 1 ke tr J = b - 1 - a^2 dan det J = a^2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk a = 1: tr J = b - 2 = 0 -&gt; b_c = 2; det J = 1 &gt; 0; d(tr J)/db = +1 != 0. Maka osilasi muncul saat b &gt; 2 dengan frekuensi awal omega_0 = sqrt(1) = 1 rad/s (periode T ≈ 6,28)! Latihan: Untuk a = 3, berapa b_c dan frekuensi lahir omega_0? Kunci: b_c = 1 + 9 = 10 dan omega_0 = 3 rad/s.</p>
<h4>Batas Cakupan</h4><p>Kajian terhitung model Brusselator klasik.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 8.3.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung elemen J_{21} = b - 2xy menjadi b + 2xy.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan Hopf lengkap: mu_c | det J(mu_c) | omega_0 | T_0 ≈ 2pi/omega_0 | alpha'(mu_c).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terbiasa menyajikan seluruh informasi kualitatif dan kuantitatif bifurkasi Hopf sekaligus.</p>
<h4>Poin bahasan</h4><p>Lima metrik baku per sistem Hopf.</p>
<h4>Definisi &amp; notasi</h4><p>Menyertakan periode awal T_0 menghubungkan analisis aljabar langsung ke eksperimen osilasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkum hasil Subbab A, B, C (Model X), dan D dalam empat baris terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Model X: mu_c = 1 | det = 3 | omega_0 = 1,73 | T_0 = 3,63 | alpha' = +1. Brusselator (a=1): b_c = 2 | det = 1 | omega_0 = 1,00 | T_0 = 6,28 | alpha' = +0,5. Latihan: Mengapa alpha' = +0,5 pada Brusselator padahal d(tr J)/db = +1? Kunci: Karena alpha = Re(lambda) = (tr J) / 2.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju soal cerita perubahan perilaku model di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju soal cerita perubahan perilaku model di Bab 16. Sumber: Strogatz (2024), Ch. 8.2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nilai alpha'(mu_c) dengan d(tr J)/dmu tanpa membagi dua.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita perubahan perilaku model</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan analisis bifurkasi pada soal cerita pemodelan terapan: membaca persamaan, mencari nilai kritis, menggambar diagram, dan menyimpulkan rekomendasi kebijakan.</p>
<details>
<summary><h3>A. Membaca model</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak parameter biologis dan kebijakan dari model populasi terpanen dengan efek Allee atau logistik berproporsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat cerita menjadi persamaan dx/dt = f(x; E) dengan upaya panen E.</p>
<h4>Poin bahasan</h4><p>dx/dt = 2x (1 - x/100) - E x, dengan E = laju upaya penangkapan (proporsi/tahun).</p>
<h4>Definisi &amp; notasi</h4><p>Berbeda dengan panen konstan h (saddle-node), panen proporsional Ex memunculkan bifurkasi transkritikal!</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan suku koefisien x untuk melihat ambang punah E_c.</p>
<h4>Contoh &amp; latihan</h4><p>Faktorkan x: dx/dt = x ((2 - E) - 0,02x). Variabel keadaan x = stok ikan; parameter kontrol E = upaya kapal tangkap. Latihan: Apa satuan dari E dan berapa nilai E = 0 berarti? Kunci: E bersatuan 1/tahun; E = 0 berarti tidak ada penangkapan sama sekali.</p>
<h4>Batas Cakupan</h4><p>Translasi soal cerita perikanan ke bentuk matematis.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju perhitungan nilai kritis di Subbab B. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Menulis panen proporsional sebagai konstanta -E alih-alih -Ex.</p>
</details>
<details>
<summary><h3>B. Menghitung kritis</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai kritis upaya penangkapan E_c dan titik setimbang lestari x*(E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan ambang punah E_c = 2/tahun dan membandingkan kestabilan di kedua sisi.</p>
<h4>Poin bahasan</h4><p>Akar x*_1 = 0 dan x*_2 = (2 - E) / 0,02 = 100 - 50E.</p>
<h4>Definisi &amp; notasi</h4><p>Di E_c = 2, kedua cabang bertemu di x = 0 dan bertukar kestabilan (transkritikal).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda f'(x) = (2 - E) - 0,04x di kedua akar untuk E &lt; 2 dan E &gt; 2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk E = 1 (&lt; 2): x*_1 = 0 tak stabil (f' = +1) dan x*_2 = 50 ikan stabil (f' = -1)! Untuk E = 2,5 (&gt; 2): x*_1 = 0 stabil (f' = -0,5, populasi punah!) dan x*_2 = -25 (non-fisik). Latihan: Pada E berapa hasil panen tahunan Y = E x*(E) mencapai maksimum? Kunci: Y(E) = 100E - 50E^2 maksimum di E = 1 (Y_maks = 50 ikan/tahun!).</p>
<h4>Batas Cakupan</h4><p>Perhitungan nilai kritis dan optimasi panen lestari.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju gambar diagram di Subbab C. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan upaya maksimum lestari (E = 1) dengan ambang punah (E = 2).</p>
</details>
<details>
<summary><h3>C. Menggambar diagram</h3></summary>
<p><strong>Catatan:</strong> Menggambar diagram bifurkasi transkritikal pada bidang (E, x*) untuk E in [0, 3] dengan batas fisik x* &gt;= 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menandai garis miring x* = 100 - 50E dan perpotongannya dengan sumbu E di E = 2.</p>
<h4>Poin bahasan</h4><p>Segmen fisik: E in [0, 2) -&gt; x* = 100 - 50E padat, x* = 0 putus-putus; E &gt; 2 -&gt; x* = 0 padat.</p>
<h4>Definisi &amp; notasi</h4><p>Cabang negatif x* &lt; 0 dapat digambar tipis/putus-putus atau diberi keterangan 'non-fisik'.</p>
<h4>Rumus &amp; prosedur</h4><p>Plot tiga titik bantu (0, 100), (1, 50), dan (2, 0) untuk garis cabang lestari.</p>
<h4>Contoh &amp; latihan</h4><p>Dari (0, 100) turun lurus ke (2, 0) dengan garis padat. Di E &gt; 2, garis mendatar x* = 0 menjadi padat. Titik (2, 0) diberi tanda 'Bifurkasi Transkritikal'. Latihan: Berapa sisa margin keamanan upaya bila pengelola menetapkan E = 1,6? Kunci: 2,0 - 1,6 = 0,4/tahun (stok tersisa 20 ikan).</p>
<h4>Batas Cakupan</h4><p>Konstruksi diagram bifurkasi untuk soal cerita terapan.</p>
<h4>Keterkaitan</h4><p>Menuju penarikan kesimpulan di Subbab D. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Menggambar cabang x* = 100 - 50E tetap padat saat E &gt; 2.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi kebijakan berdasarkan perbandingan panen proporsional (transkritikal) vs panen konstan (saddle-node).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa kuota berbasis persentase E jauh lebih aman terhadap kepunahan mendadak.</p>
<h4>Poin bahasan</h4><p>Pada panen proporsional: stok turun mulus ke 0 (tanpa lompatan jatuh mendadak!).</p>
<h4>Definisi &amp; notasi</h4><p>Pada panen konstan h = 50: tidak ada peringatan saat h sedikit melebihi 50 karena langsung runtuh lewat saddle-node!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat pemulihan ketika E diturunkan dari 2,1 ke 1,5 terhadap ketika h diturunkan dari 55 ke 45.</p>
<h4>Contoh &amp; latihan</h4><p>Jika E dinaikkan ke 2,1 lalu diturunkan kembali ke 1,5, populasi (selama belum tepat 0 mutlak) dapat tumbuh kembali menuju x* = 25 secara mulus. Sebaliknya, pada kuota tetap h = 55 yang meruntuhkan populasi di bawah ambang, menurunkan h ke 45 mungkin sudah terlambat! Latihan: Mengapa panen proporsional lebih mudah dipulihkan? Kunci: Karena tidak ada lipatan saddle-node maupun histeresis.</p>
<h4>Batas Cakupan</h4><p>Perbandingan kebijakan manajemen sumber daya.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menggeser parameter di Subbab E. Sumber: Strogatz (2024), Ch. 3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Menyarankan kuota tetap tepat di Y_maks = 50 tanpa mempertimbangkan fluktuasi alam.</p>
</details>
<details>
<summary><h3>E. Latihan menggeser parameter</h3></summary>
<p><strong>Catatan:</strong> Melatih analisis efek pergeseran laju pertumbuhan intrinsik dari r = 2 menjadi r = 1,5 akibat perubahan iklim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ulang E_c dan Y_maks pada kondisi lingkungan memburuk.</p>
<h4>Poin bahasan</h4><p>dx/dt = 1,5x (1 - x/100) - Ex.</p>
<h4>Definisi &amp; notasi</h4><p>Penurunan r secara langsung memperkecil ambang punah E_c dan hasil panen maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Ulangi pemfaktoran x dan cari nilai baru E_c = r.</p>
<h4>Contoh &amp; latihan</h4><p>Ambang baru E_c = 1,5/tahun (turun 25%!). Jika kebijakan lama E = 1,6 dipertahankan, kini E = 1,6 &gt; E_c = 1,5 sehingga populasi langsung menuju punah! Latihan: Berapa E optimal baru dan Y_maks barunya? Kunci: x*(E) = 100(1,5 - E)/1,5; Y_maks di E = 0,75 -&gt; x* = 50 -&gt; Y_maks = 37,5 ikan/tahun.</p>
<h4>Batas Cakupan</h4><p>Analisis sensitivitas ambang terhadap perubahan lingkungan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab F. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Mempertahankan kuota E lama meski laju pertumbuhan r sudah turun.</p>
</details>
<details>
<summary><h3>F. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa syarat bahwa penurunan r tetap mempertahankan jenis bifurkasi transkritikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa nilai f_x, f_r, f_{xr}, f_{xx} tetap memenuhi syarat transkritikal selama r &gt; 0.</p>
<h4>Poin bahasan</h4><p>f(x; E) = (r - E)x - (r/100)x^2 di (x_c, E_c) = (0, r).</p>
<h4>Definisi &amp; notasi</h4><p>Karena f_{xr} diganti f_{xE} = -1 != 0 dan f_{xx} = -2r/100 != 0, jenis bifurkasi tetap transkritikal.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi turunan parsial di (0, r) untuk sebarang r &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Di (0, r): f = 0, f_x = 0, f_E = -x = 0, f_{xE} = -1 != 0, f_{xx} = -0,02r != 0. Jenis tetap transkritikal murni! Latihan: Apa yang terjadi secara matematis jika r = 0? Kunci: Model menjadi dx/dt = -Ex yang linier murni tanpa bifurkasi transkritikal.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju penaksiran ambang parameter di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju penaksiran ambang parameter di Bab 17. Sumber: Strogatz (2024), Ch. 3.2.</p>
<h4>Kesalahan umum</h4><p>Mengira perubahan nilai r mengubah bifurkasi transkritikal menjadi saddle-node.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Menaksir ambang parameter</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menyajikan teknik menaksir ambang parameter kritis ketika persamaan f(x; r) = 0 tidak dapat diselesaikan secara tertutup dengan aljabar sederhana.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menaksir nilai kritis r_c pada persamaan transendental dx/dt = r + x - sin(2x) melalui metode analitik eksak dan uji titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan turunan pertama f'(x) = 1 - 2 cos(2x) = 0 untuk mendapatkan lokasi persis.</p>
<h4>Poin bahasan</h4><p>f'(x) = 1 - 2 cos(2x) = 0 -&gt; cos(2x) = 0,5 -&gt; 2x = +/- pi/3 -&gt; x_c = +/- pi/6 ≈ +/- 0,5236.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk persamaan transendental yang bisa diturunkan langsung, x_c eksak memberi r_c yang sangat teliti.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_c, evaluasi sin(2x_c) = sin(pi/3) = sqrt(3)/2 ≈ 0,8660, lalu cari r_c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x_c = +pi/6 ≈ 0,5236: r_c = sin(pi/3) - pi/6 ≈ 0,8660 - 0,5236 = +0,3424. Pada x_c = -pi/6: r_c = -0,3424! Latihan: Berapa banyak titik setimbang saat r = 0 dan r = 0,5? Kunci: r = 0 (di antara -0,3424 dan +0,3424) -&gt; 3 titik; r = 0,5 -&gt; 1 titik.</p>
<h4>Batas Cakupan</h4><p>Taksiran presisi tinggi pada sistem trigonometri.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan kewajaran di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Memakai radian dan derajat secara tercampur saat menghitung x_c - sin(2x_c).</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi taksiran r_c dengan mengevaluasi tanda f(x; r) di sekitar x_c pada dua nilai r yang mengapit r_c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan uji apit (bracketing check) untuk memastikan tidak ada salah hitung desimal.</p>
<h4>Poin bahasan</h4><p>Uji r = 0,30 (&lt; 0,3424) dan r = 0,40 (&gt; 0,3424) pada x = 0,5236.</p>
<h4>Definisi &amp; notasi</h4><p>Tepat di x_c, pergeseran kecil r mengubah tanda nilai ekstrem lokal f(x_c; r) dari negatif ke positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi f(0,5236; 0,30) dan f(0,5236; 0,40).</p>
<h4>Contoh &amp; latihan</h4><p>Di x = 0,5236 (sin(2x) = 0,8660): saat r = 0,30, f = 0,30 + 0,5236 - 0,8660 = -0,0424 &lt; 0 (memotong sumbu x dua kali di dekat sana!). Saat r = 0,40, f = +0,0576 &gt; 0 (seluruh lembah sudah di atas sumbu x!). Jadi 0,30 &lt; r_c &lt; 0,40 terbukti sah! Latihan: Jika seseorang menaksir r_c = 0,50, bagaimana uji apit langsung menangkap kesalahannya? Kunci: Pada r = 0,40 lembah sudah bernilai positif, mustahil r_c sebesar 0,50.</p>
<h4>Batas Cakupan</h4><p>Verifikasi apit (bracketing) ambang parameter.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menerima hasil numerik r_c tanpa mengecek tanda f(x_c) di kiri dan kanan r_c.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menentukan margin keamanan praktis saat data lapangan memiliki ketidakpastian estimasi parameter sebesar plus-minus 10%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan selisih r_operasi - r_c terhadap ketidakpastian pengukuran.</p>
<h4>Poin bahasan</h4><p>Margin aman efektif: |r_operasi - r_c| &gt; Delta_r_ukur.</p>
<h4>Definisi &amp; notasi</h4><p>Bila r_c sendiri ditaksir dengan ketidakpastian 0,05, titik operasi tidak boleh diletakkan kurang dari 0,05 dari r_c.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis selang taksiran r_c +/- Delta_r dan tetapkan batas operasi konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Jika r_c = 0,34 +/- 0,05 (rentang 0,29 sampai 0,39), maka batas operasi aman (untuk tetap berada di bawah r_c) harus dijaga di r &lt;= 0,25, bukan 0,33! Latihan: Pada kasus model panen MSY = 200 +/- 20 ikan/tahun, berapa kuota aman konservatif? Kunci: Maksimal sekitar 160-170 ikan/tahun agar tetap jauh di bawah batas bawah 180.</p>
<h4>Batas Cakupan</h4><p>Penetapan batas operasi konservatif dengan ketidakpastian.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Menyamakan batas operasi aman dengan angka estimasi titik r_c.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan taksiran ambang dalam format: Model | x_c | r_c | Uji Apit | Rekomendasi Margin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menyusun catatan verifikasi taksiran yang bisa diaudit ulang.</p>
<h4>Poin bahasan</h4><p>Lima kolom ringkasan penaksiran ambang.</p>
<h4>Definisi &amp; notasi</h4><p>Mencantumkan hasil uji apit membuktikan bahwa r_c telah diuji secara numerik.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kelima kolom menggunakan hasil Subbab A sampai C.</p>
<h4>Contoh &amp; latihan</h4><p>Model: r + x - sin(2x) | x_c = 0,5236 | r_c = 0,3424 | Apit: f(x_c; 0,30) = -0,0424, f(x_c; 0,40) = +0,0576 | Batas aman &lt; 0,29. Latihan: Sebutkan satu satuan wajib yang harus dicatat saat memakai sin(2x_c)! Kunci: Radian.</p>
<h4>Batas Cakupan</h4><p>Format dokumentasi penaksiran ambang kritis.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan perubahan jenis titik di Subbab E. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka r_c tanpa menyertakan nilai fungsi uji apitnya.</p>
</details>
<details>
<summary><h3>E. Memeriksa perubahan jenis titik</h3></summary>
<p><strong>Catatan:</strong> Memastikan jenis bifurkasi di kedua titik r_c = +/- 0,3424 memang merupakan saddle-node (f''(x_c) != 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung turunan kedua f''(x) = 4 sin(2x) untuk memverifikasi kelengkungan.</p>
<h4>Poin bahasan</h4><p>f''(x) = 4 sin(2x); di x_c = +pi/6, f'' = +2 sqrt(3) ≈ +3,464 &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena f''(x_c) != 0 dan f_r = +1 != 0, kedua titik kritis adalah saddle-node murni.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi f'' pada kedua akar x_c = +/- pi/6.</p>
<h4>Contoh &amp; latihan</h4><p>Di x_c = +pi/6: f'' = +3,464 &gt; 0, f_r = +1 &gt; 0 -&gt; dua akar muncul untuk r &lt; +0,3424. Di x_c = -pi/6: f'' = -3,464 &lt; 0, f_r = +1 &gt; 0 -&gt; dua akar muncul untuk r &gt; -0,3424. Latihan: Konsistenkah kedua tanda ini dengan adanya 3 titik setimbang di antara -0,3424 dan +0,3424? Kunci: Ya, tepat 100% konsisten!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus ambang populasi panen di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus terpadu ambang populasi panen di Bab 18. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Salah menurunkan d/dx [-sin(2x)] sebagai -cos(2x) tanpa faktor rantai 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus ambang populasi panen</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mengintegrasikan seluruh konsep Buku 25 dalam satu kajian kasus utuh: mengelola populasi ikan dengan efek panen tetap h dan menganalisis ambang keruntuhan saddle-node.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Membaca data estimasi laju pertumbuhan r = 0,6/tahun, daya dukung K = 800 ton, dan usulan kuota panen tetap h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan diferensial dB/dt = 0,6 B (1 - B/800) - h beserta batas fisik B &gt;= 0.</p>
<h4>Poin bahasan</h4><p>dB/dt = 0,6 B - 0,00075 B^2 - h.</p>
<h4>Definisi &amp; notasi</h4><p>Biomassa B dalam ton dan waktu t dalam tahun; seluruh analisis dibatasi pada domain fisik B &gt;= 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah model ke bentuk kuadrat standar f(B; h) = -0,00075 B^2 + 0,6 B - h.</p>
<h4>Contoh &amp; latihan</h4><p>Data awal: r = 0,6/tahun, K = 800 ton, kuota yang diusulkan operator adalah h = 90 ton/tahun, sedangkan opsi konservatif h = 100 ton/tahun dan opsi agresif h = 130 ton/tahun. Latihan: Berapa laju pertumbuhan alami terbesar jika biomassa B = 400 ton? Kunci: 0,6(400)(1 - 0,5) = 120 ton/tahun.</p>
<h4>Batas Cakupan</h4><p>Perumusan kasus terpadu perikanan dengan 3 opsi kuota.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju analisis titik setimbang dan bifurkasi di Subbab B. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan koefisien 0,6/800 = 0,00075 atau membulatkannya terlalu kasar.</p>
</details>
<details>
<summary><h3>B. Menganalisis</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai kritis MSY h_c, titik setimbang, kestabilan, dan waktu pemulihan tau untuk opsi h = 90, 100, dan 130 ton/tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan kuadrat 0,00075 B^2 - 0,6 B + h = 0 secara akurat.</p>
<h4>Poin bahasan</h4><p>h_c = rK / 4 = 0,6(800)/4 = 120 ton/tahun di B_c = 400 ton.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk h &lt; 120, akar B = 400 +/- sqrt(160.000 - h/0,00075) memberikan dua titik setimbang (atas stabil, bawah tak stabil).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua akar B*_1 dan B*_2 serta turunan f'(B*) = 0,6 - 0,0015 B* untuk ketiga opsi.</p>
<h4>Contoh &amp; latihan</h4><p>Opsi 1 (h = 90): 160.000 - 120.000 = 40.000 -&gt; sqrt = 200! Jadi B*_stabil = 600 ton (f' = -0,30, tau = 3,33 thn) dan B*_kritis = 200 ton (tak stabil!). Opsi 2 (h = 100): 160.000 - 133.333 = 26.667 -&gt; sqrt = 163,3 -&gt; B*_stabil = 563,3 ton (f' = -0,245, tau = 4,08 thn) dan B*_kritis = 236,7 ton. Opsi 3 (h = 130 &gt; 120): TIDAK ADA titik setimbang -&gt; stok pasti runtuh! Latihan: Berapa jarak aman dari B*_stabil ke B*_kritis pada opsi h = 90 vs h = 100? Kunci: 400 ton (h=90) vs 326,6 ton (h=100).</p>
<h4>Batas Cakupan</h4><p>Analisis kuantitatif lengkap tiga opsi kuota panen.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan risiko di Subbab C. Sumber: Strogatz (2024), Ch. 3.1.</p>
<h4>Kesalahan umum</h4><p>Menyetujui kuota h = 130 ton/tahun karena merasa 'hanya sedikit di atas 120'.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menilai risiko keruntuhan dan kecepatan pulih (critical slowing down) ketiga opsi kuota dibandingkan ketidakpastian alam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih opsi kuota paling bijak dengan mempertimbangkan margin aman terhadap h_c = 120.</p>
<h4>Poin bahasan</h4><p>Margin h = 90: 30 ton (25% di bawah h_c). Margin h = 100: 20 ton (16,7% di bawah h_c).</p>
<h4>Definisi &amp; notasi</h4><p>Opsi h = 130 ditolak mutlak; di antara 90 dan 100, h = 90 memberi waktu pulih lebih cepat dan batas bawah lebih rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih h_c - h, waktu pulih tau, dan toleransi gangguan stok (B*_stabil - B*_kritis).</p>
<h4>Contoh &amp; latihan</h4><p>Bila terjadi musim buruk yang memangkas biomassa sebesar 350 ton dari titik stabil: pada h = 100, stok jatuh dari 563 ke 213 ton (&lt; 236,7 ton, sehingga RUNTUH menuju punah!). Pada h = 90, stok jatuh dari 600 ke 250 ton (&gt; 200 ton, sehingga PULIH kembali ke 600 ton!). Latihan: Berapa ton gangguan maksimum yang bisa ditahan opsi h = 90 sebelum jatuh? Kunci: 600 - 200 = 400 ton.</p>
<h4>Batas Cakupan</h4><p>Evaluasi ketahanan ekosistem terhadap guncangan mendadak.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan eksekutif di Subbab D. Sumber: Strogatz (2024), Ch. 3.7.</p>
<h4>Kesalahan umum</h4><p>Menilai opsi h = 90 dan h = 100 sama amannya karena sama-sama di bawah 120.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan rekomendasi satu paragraf lengkap berisi ambang saddle-node h_c, perbandingan tiga opsi, dan usulan kuota proporsional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan analisis bifurkasi menjadi saran kebijakan siap pakai.</p>
<h4>Poin bahasan</h4><p>Rekomendasi: pilih kuota &lt;= 90 ton/tahun (atau beralih ke aturan panen proporsional E &lt;= 0,3/tahun).</p>
<h4>Definisi &amp; notasi</h4><p>Transisi ke aturan panen proporsional menghilangkan risiko lipatan saddle-node sepenuhnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai: (1) ambang h_c = 120 ton/thn; (2) hasil 3 opsi; (3) uji guncangan 350 ton; (4) rekomendasi akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Model logistik (r = 0,6, K = 800 ton) memiliki bifurkasi saddle-node pada MSY h_c = 120 ton/thn. Kuota 130 ton/thn dipastikan meruntuhkan stok. Kuota 100 ton/thn (tau = 4,08 thn) rentan runtuh oleh gangguan 350 ton (jatuh ke 213 &lt; 236,7 ton). Direkomendasikan kuota awal 90 ton/thn (tau = 3,33 thn, tahan gangguan hingga 400 ton) atau transisi bertahap ke panen proporsional E = 0,25-0,30/thn.' Latihan: Jika E = 0,3/thn diterapkan, berapa titik stabil barunya? Kunci: 800(0,6 - 0,3)/0,6 = 400 ton (hasil panen 120 ton/thn!)</p>
<h4>Batas Cakupan</h4><p>Komunikasi hasil kajian bifurkasi ke pemangku kepentingan.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir Buku 25 di Subbab E. Sumber: Strogatz (2024), Ch. 3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Menyajikan laporan hanya berupa daftar angka tanpa uji skenario guncangan.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 25 (saddle-node, transkritikal, garpu, Hopf, diagram 1D/2D, dan kajian kasus perikanan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta ringkas menyeluruh sebelum melangkah ke Buku 26 (Kekacauan Dinamik).</p>
<h4>Poin bahasan</h4><p>Empat ikon inti: SN (f_x=0, f_r!=0), TC (f_x=f_r=0, f_{xx}!=0), PF (f_x=f_r=f_{xx}=0, f_{xxx}!=0), Hopf (tr J=0, det J&gt;0).</p>
<h4>Definisi &amp; notasi</h4><p>Buku 25 membahas transisi antar-titik setimbang dan siklus batas; Buku 26 akan melanjutkan ke perilaku tak periodik (kekacauan).</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan tabel klasifikasi Bab 12 dan SOP empat langkah Bab 13 sebagai rujukan cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 25: Saddle-node (lahir-lenyap, potensi histeresis &amp; MSY 120 ton/thn); Transkritikal (tukar kestabilan, ambang laser &amp; panen proporsional); Pitchfork (simetri &amp; pematahan simetri h); Hopf (fokus -&gt; siklus batas, superkritis lembut vs subkritis berhisteresis). Latihan: Sebutkan satu alasan mengapa model 1D otonom tidak pernah menghasilkan bifurkasi Hopf! Kunci: Karena tidak memiliki sepasang nilai eigen konjugat kompleks.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 25.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 25 dan mengantar ke Buku 26 (Kekacauan Dinamik dan Atraktor). Sumber: Strogatz (2024), Ch. 3 &amp; 8; Boyce &amp; DiPrima (2017), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Mengira analisis bifurkasi lokal sudah cukup untuk menjelaskan dinamika kacau 3D di Buku 26.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks sistem dinamik nonlinier, persamaan diferensial, dan kekacauan yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Strogatz, S. H. (2024). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (3rd ed., Ch. 3 Bifurcations &amp; Ch. 8 Bifurcations Revisited). CRC Press / Chapman &amp; Hall.</li>
<li>Boyce, W. E., &amp; DiPrima, R. C. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Ch. 9 Nonlinear Differential Equations and Stability). Wiley.</li>
</ul>
</details>
