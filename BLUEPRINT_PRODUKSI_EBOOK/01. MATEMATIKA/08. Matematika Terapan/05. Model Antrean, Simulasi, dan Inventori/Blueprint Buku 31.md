<h1>Blueprint Buku 31: Model M/M/c dan Analisis Biaya</h1>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 05. Model Antrean, Simulasi, dan Inventori | <strong>Berkas:</strong> <code>Blueprint Buku 31.md</code></p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa sarjana matematika terapan, teknik industri, riset operasi, sains komputer, dan analis operasional yang telah menguasai elemen antrean (Buku 29) serta model <em>M/M/1</em> (Buku 30) dan ingin menganalisis sistem banyak pelayan <em>M/M/c</em> beserta optimasi biaya kapasitas.</p>
<p><strong>Tujuan umum buku:</strong> Mampu menurunkan proses kelahiran-kematian <em>M/M/c</em>, menghitung peluang <em>P</em><sub>0</sub> dan Erlang-C <em>C(c, a)</em>, mengevaluasi metrik <em>L<sub>q</sub></em>, <em>L</em>, <em>W<sub>q</sub></em>, <em>W</em>, merancang keputusan berbasis SLA dan biaya total <em>TC(c)</em>, membandingkan <em>pooling</em> vs. jalur terpisah, hingga menyusun jadwal shift dan kajian kasus nyata.</p>
<p><strong>Struktur:</strong> 20 bab dan 104 subbab (variasi jumlah subbab per bab: 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 6, 5, 5, 6, 6). Format mengikuti standar HTML murni dengan toggle terlipat interaktif, hierarki H2/H3/H4, serta delapan label Brief berurutan.</p>
<p><strong>Peta cakupan terhadap rumpun 05:</strong> Melanjutkan taksonomi Buku 29 dan pelayan tunggal <em>M/M/1</em> Buku 30. Fokus Buku 31 murni pada <em>M/M/c</em> berkapasitas dan populasi tak terbatas beserta analisis biaya dan SLA. Sistem berkapasitas terbatas <em>K</em> dan populasi hingga dibahas di Buku 32; simulasi peristiwa diskret di Buku 33; Monte Carlo di Buku 34; inventori di Buku 35; serta penggantian dan pemeliharaan di Buku 36.</p>

<h2>Daftar Bab Buku 31</h2>

<details>
<summary><h2>Bab 1: Gagasan Banyak Pelayan dan Notasi M/M/c</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur antrean paralel banyak pelayan M/M/c dengan satu jalur tunggu bersama dan membedakannya dari M/M/1.</p>
  <details>
  <summary><h3>A. Dari satu pelayan ke c pelayan paralel identik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan motivasi penggunaan c pelayan paralel yang berbagi satu antrean tunggal dibandingkan pelayan tunggal M/M/1. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan motivasi penggunaan c pelayan paralel yang berbagi satu antrean tunggal dibandingkan pelayan tunggal M/M/1. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pelanggan datang ke satu jalur tunggu bersama dan dilayani oleh pelayan pertama yang kosong. Seluruh c pelayan diasumsikan identik dengan laju pelayanan individu mu yang sama. Meningkatkan kapasitas dapat dilakukan dengan mempercepat mu atau menambah jumlah pelayan c. Contoh nyata meliputi meja check-in bandara, kasir satu jalur, dan pusat panggilan layanan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah bilangan bulat positif jumlah pelayan paralel identik; lambda adalah laju kedatangan rata-rata (pelanggan/jam); mu adalah laju pelayanan per pelayan (pelanggan/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi model: (1) pastikan satu jalur antrean bersama; (2) verifikasi c &gt;= 2 pelayan identik; (3) periksa distribusi Poisson dan eksponensial; (4) catat disiplin FCFS serta kapasitas dan populasi tak terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya klinik menerima lambda = 12 pasien/jam dengan setiap dokter melayani mu = 5 pasien/jam; satu dokter tidak stabil, sehingga dipilih c = 3 dokter (kapasitas total 15 pasien/jam). Latihan: tentukan apakah loket bank dengan 4 teller terpisah berjalur sendiri termasuk M/M/c atau bukan.</p>
  <h4>Batas Cakupan</h4><p>Model dasar mengasumsikan seluruh pelayan bekerja paralel penuh tanpa perpindahan khusus (cross-skill) atau batas ruang tunggu. Antrean berkapasitas terbatas K dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kerangka M/M/1 pada Buku 30 ke kasus c &gt;= 2; menjadi landasan penurunan proses kelahiran-kematian pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira c jalur terpisah selalu ekuivalen secara kinerja dengan satu jalur bersama berisi c pelayan.</p>
  </details>
  <details>
  <summary><h3>B. Notasi Kendall M/M/c dan asumsi baku</h3></summary>
  <p><strong>Catatan:</strong> Memetakan enam posisi notasi Kendall untuk model M/M/c/tak-hingga/tak-hingga/FCFS dan memverifikasi setiap asumsi dasarnya. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan enam posisi notasi Kendall untuk model M/M/c/tak-hingga/tak-hingga/FCFS dan memverifikasi setiap asumsi dasarnya. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Posisi 1 (M): waktu antar-kedatangan eksponensial berparameter lambda. Posisi 2 (M): waktu pelayanan tiap pelayan eksponensial berparameter mu dan saling bebas. Posisi 3 (c): terdapat c pelayan paralel identik yang aktif bersamaan bila ada pelanggan. Posisi 4-6 baku: kapasitas sistem K = tak hingga, populasi pemanggil N = tak hingga, disiplin FCFS.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk ringkas M/M/c menyatakan M/M/c/infty/infty/FCFS. Total kapasitas pelayanan maksimum sistem adalah c*mu (pelanggan/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit asumsi: (1) uji kesesuaian laju kedatangan Poisson; (2) uji eksponensialitas waktu layanan tiap pelayan; (3) periksa independensi antar-pelayan; (4) pastikan tidak ada pelanggan yang menolak masuk (balking) atau keluar antrean (reneging).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah layanan dukungan teknis memakai 3 agen identik dengan lambda = 15 tiket/jam dan mu = 6 tiket/jam per agen tanpa batas antrean tiket. Latihan: tuliskan notasi Kendall lengkap jika batas maksimum tiket dalam sistem dibatasi menjadi 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi disiplin prioritas atau distribusi pelayanan umum G. Peluasan kapasitas terbatas K dan populasi hingga dibahas pada Buku 32.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung pada konvensi notasi Kendall di Buku 29; digunakan konsisten di seluruh bab Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan lambda dan mu atau lupa menuliskan c sebagai bilangan bulat &gt;= 2.</p>
  </details>
  <details>
  <summary><h3>C. Beban yang ditawarkan (offered load) a = lambda/mu</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter beban yang ditawarkan a dalam satuan Erlang dan perannya sebagai penyederhana seluruh rumus M/M/c. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan parameter beban yang ditawarkan a dalam satuan Erlang dan perannya sebagai penyederhana seluruh rumus M/M/c. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Beban yang ditawarkan a = lambda/mu mengukur rata-rata jumlah pelayan sibuk pada sistem tanpa kehilangan. Nilai a tidak bergantung pada jumlah pelayan c dan satuannya adalah Erlang (tak berdimensi). Secara fisik, a menunjukkan batas bawah mutlak jumlah pelayan agar sistem dapat stabil. Parameter a sering dipakai dalam tabel Erlang-C di telekomunikasi dan pusat panggilan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban yang ditawarkan: $a = \lambda / \mu$ (Erlang). Rata-rata jumlah pelayan sibuk pada sistem stabil M/M/c tepat sama dengan $a$, sehingga $a \lt c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) samakan satuan waktu lambda dan mu; (2) hitung rasio a = lambda/mu; (3) bulatkan ke atas untuk menentukan kandidat minimum pelayan c_min = floor(a) + 1 (atau ceil(a) jika a bukan bilangan bulat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lambda = 20 panggilan/jam dan mu = 6 panggilan/jam, maka a = 20/6 = 3,333 Erlang sehingga minimal diperlukan c = 4 agen. Latihan: hitung beban a jika lambda = 45/jam dan waktu layanan rata-rata 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Nilai a hanya menyatakan beban rata-rata dalam kondisi tunak; fluktuasi acak tetap mengharuskan c lebih besar dari a agar antrean tidak meledak.</p>
  <h4>Keterkaitan</h4><p>Menjadi variabel inti dalam rumus P_0 (Bab 4), Erlang-C (Bab 5), dan tabel perbandingan staf (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan beban ditawarkan a dengan faktor utilisasi rho padahal rho = a/c.</p>
  </details>
  <details>
  <summary><h3>D. Struktur ruang keadaan dan aliran sistem</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan definisi keadaan n sebagai total pelanggan di sistem serta membedakan pelanggan yang sedang dilayani dan menunggu. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan definisi keadaan n sebagai total pelanggan di sistem serta membedakan pelanggan yang sedang dilayani dan menunggu. [S1]</p>
  <h4>Poin bahasan</h4><p>Keadaan n = 0 berarti seluruh c pelayan menganggur dan antrean kosong. Untuk 1 &lt;= n &lt;= c, seluruh n pelanggan langsung dilayani dan terdapat c - n pelayan menganggur. Untuk n &gt; c, seluruh c pelayan sibuk dan terdapat n - c pelanggan menunggu dalam antrean. Transisi hanya terjadi ke keadaan tetangga n+1 (kedatangan) atau n-1 (penyelesaian layanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah pelayan sibuk adalah $\min(n, c)$. Jumlah pelanggan dalam antrean adalah $n_q = \max(0, n - c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan keadaan: (1) catat total pelanggan n di sistem; (2) tentukan apakah n &lt;= c atau n &gt; c; (3) hitung pelayan sibuk min(n, c) dan pelayan menganggur max(0, c - n); (4) hitung panjang antrean max(0, n - c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem M/M/3 dengan n = 5 pelanggan, terdapat 3 pelayan sibuk, 0 pelayan menganggur, dan 2 pelanggan menunggu. Latihan: tentukan nilai pelayan sibuk, menganggur, dan antrean saat n = 2 pada sistem M/M/4.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan keadaan tunak agregat tanpa melacak identitas masing-masing pelayan atau urutan kedatangan khusus.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perumusan laju kematian mu_n yang bergantung keadaan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang antrean sebagai n - c pada saat n &lt; c sehingga menghasilkan angka negatif.</p>
  </details>
  <details>
  <summary><h3>E. Peta konsep Buku 31 dan batas terhadap buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta alur pembelajaran Buku 31 dari penurunan matematis Erlang-C hingga optimasi biaya dan kajian kasus operasional. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta alur pembelajaran Buku 31 dari penurunan matematis Erlang-C hingga optimasi biaya dan kajian kasus operasional. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kelompok awal (Bab 1-4): notasi, kestabilan, proses kelahiran-kematian, dan peluang P_0. Kelompok inti (Bab 5-9): rumus Erlang-C, L_q, L, W_q, W, distribusi waktu tunggu, dan perbandingan pooling. Kelompok optimasi (Bab 10-14): fungsi biaya TC(c), analisis marjinal, tabel staf, kesalahan umum, dan sensitivitas. Kelompok terapan (Bab 15-20): latihan bertingkat, kasir swalayan, jadwal shift, loket bandara, pusat panggilan, dan transisi ke Buku 32.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang cakupan: seluruh analisis bersifat analitik eksak kondisi stasioner untuk $M/M/c$ dengan $\rho = \lambda / (c\mu) \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penggunaan buku: (1) pahami syarat kestabilan sebelum memakai rumus; (2) verifikasi angka dengan kalkulator atau skrip Python; (3) gunakan kriteria biaya atau SLA sesuai konteks; (4) lanjutkan ke simulasi (Buku 33) bila asumsi Markov dilanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang analis layanan dapat memilih Bab 10-12 untuk penetapan jumlah staf optimal dan Bab 18-19 untuk studi kasus multi-periode. Latihan: identifikasi buku rujukan yang tepat untuk antrean dengan ruang tunggu maksimal 10 kursi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan Buku 32 (kapasitas terbatas K dan populasi hingga N) atau Buku 33 (simulasi peristiwa diskret untuk sistem non-Markov).</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan dari M/M/1 (Buku 30) menuju model berkapasitas terbatas (Buku 32) dan simulasi (Buku 33).</p>
  <h4>Kesalahan umum</h4><p>Langsung menerapkan rumus Erlang-C tanpa memeriksa apakah sistem memenuhi asumsi Markov dan kestabilan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Syarat Kestabilan Banyak Pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas utilisasi sistem rho = lambda/(c*mu), syarat ketat kestabilan rho &lt; 1, serta konsekuensi operasional jika kapasitas dilampaui.</p>
  <details>
  <summary><h3>A. Faktor utilisasi sistem rho = lambda/(c*mu)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan interpretasi utilisasi rata-rata per pelayan dan hubungannya dengan beban yang ditawarkan a. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan interpretasi utilisasi rata-rata per pelayan dan hubungannya dengan beban yang ditawarkan a. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kapasitas pelayanan total maksimum sistem adalah c*mu ketika semua pelayan sibuk. Utilisasi sistem rho menyatakan fraksi rata-rata kapasitas total yang terpakai. Karena a = lambda/mu, maka rho = a/c berada pada selang (0, 1) untuk sistem stabil. Nilai 1 - rho menunjukkan proporsi rata-rata waktu menganggur tiap pelayan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho = \frac{\lambda}{c\mu} = \frac{a}{c}$. Syarat kestabilan stasioner: $\rho \lt 1$ atau ekuivalen $c \gt \frac{\lambda}{\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) hitung a = lambda/mu; (2) bagi dengan jumlah pelayan c; (3) bandingkan rho terhadap 1; (4) jika rho &gt;= 1, tambah c sampai rho &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 20/jam, mu = 6/jam, dan c = 4, diperoleh rho = 20/24 = 0,8333 (83,33% sibuk). Latihan: hitung rho dan persentase waktu menganggur untuk lambda = 18/jam, mu = 5/jam, dan c = 5.</p>
  <h4>Batas Cakupan</h4><p>Utilisasi rho bersifat rata-rata jangka panjang; pada jam puncak transien, utilisasi sesaat dapat melebihi 1 meskipun rata-rata harian stabil.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter penentu laju pertumbuhan antrean pada Bab 6 dan analisis sensitivitas pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rho = lambda/mu (tanpa pembagi c) sehingga keliru menyatakan sistem stabil tidak terpenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah pelayan minimum untuk stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai c_min terkecil yang menjamin distribusi stasioner eksis berdasarkan laju kedatangan dan pelayanan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai c_min terkecil yang menjamin distribusi stasioner eksis berdasarkan laju kedatangan dan pelayanan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Jika a bukan bilangan bulat, c_min adalah bilangan bulat terkecil di atas a. Jika a adalah bilangan bulat tepat, c = a tetap tidak stabil karena rho = 1. Oleh karena itu aturan aman adalah c_min = floor(a) + 1 untuk semua nilai a &gt; 0. Stabilitas saja tidak menjamin antrean nyaman karena rho = 0,98 tetap menghasilkan antrean panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\min} = \lfloor \lambda / \mu \rfloor + 1 = \lfloor a \rfloor + 1$. Pada kasus $a$ bulat, $c = a$ memberi $\rho = 1$ (divergen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) hitung rasio a = lambda/mu; (2) ambil bagian bulat bawah floor(a); (3) tambahkan 1 untuk memperoleh c_min; (4) periksa nilai rho = a/c_min apakah masih terlalu dekat ke 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila lambda = 24/jam dan mu = 6/jam, maka a = 4,000 sehingga c = 4 tidak stabil dan diperlukan minimal c_min = 5 pelayan (rho = 0,8000). Latihan: tentukan c_min untuk lambda = 30/jam dan mu = 10/jam.</p>
  <h4>Batas Cakupan</h4><p>Aturan c_min hanya menjamin eksistensi solusi tunak; target SLA atau biaya total sering menuntut c lebih besar dari c_min.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal pencarian c optimal pada Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke atas ceil(a) untuk a = 4,0 lalu memilih c = 4 yang sebenarnya memiliki rho = 1.</p>
  </details>
  <details>
  <summary><h3>C. Dampak ketidakstabilan saat rho &gt;= 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku antrean jangka panjang ketika laju kedatangan menyamai atau melampaui kapasitas total pelayanan. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perilaku antrean jangka panjang ketika laju kedatangan menyamai atau melampaui kapasitas total pelayanan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Pada rho &gt; 1, panjang antrean tumbuh kira-kira secara linear sebesar (lambda - c<em>mu)</em>t. Pada rho = 1, sistem bersifat null-recurrent sehingga peluang stasioner P_n menuju nol dan E[L_q] divergen. Rumus kondisi tunak M/M/c tidak berlaku dan memberikan angka negatif atau pembagian dengan nol jika dipaksakan. Solusi praktis meliputi penambahan pelayan, percepatan layanan, pembatasan kapasitas K, atau pengaturan jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan laju pertumbuhan deterministik saat $\rho \gt 1$: $\frac{dE[N(t)]}{dt} \approx \lambda - c\mu \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) cek tanda (1 - rho); (2) bila &lt;= 0, hentikan perhitungan rumus stasioner; (3) estimasi penumpukan pelanggan dalam horizon T jam sebesar (lambda - c<em>mu)</em>T; (4) rekomendasikan c_min atau perubahan jadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gerbang tol menerima lambda = 50 kendaraan/jam dengan c = 4 gardu berkapasitas mu = 12/jam (total 48/jam). Dalam 2 jam, antrean bertambah sekitar (50 - 48)*2 = 4 kendaraan secara rata-rata. Latihan: hitung tambahan antrean selama 3 jam bila lambda = 40/jam, c = 3, mu = 12/jam.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan linear hanya menggambarkan rata-rata fluida kasar dan tidak menangkap variansi stokastik transien.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa seluruh rumus Bab 4-9 mensyaratkan rho &lt; 1; merujuk Buku 33 untuk simulasi lonjakan transien.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan rho = 1,05 ke dalam rumus Erlang-C sehingga memperoleh probabilitas negatif yang tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>D. Margin kapasitas (slack) dan ketahanan terhadap lonjakan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan selisih kapasitas c*mu - lambda dengan cadangan sistem untuk menyerap fluktuasi acak kedatangan. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan selisih kapasitas c*mu - lambda dengan cadangan sistem untuk menyerap fluktuasi acak kedatangan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Margin kapasitas absolut adalah Delta = c*mu - lambda (pelanggan/jam). Margin kapasitas relatif adalah 1 - rho = (c<em>mu - lambda)/(c</em>mu). Semakin besar skala sistem (lambda dan c besar), margin relatif yang diperlukan untuk waktu tunggu sama menjadi lebih kecil. Kebijakan operasional umumnya menghindari utilisasi di atas 0,85 pada sistem berukuran kecil hingga sedang.</p>
  <h4>Definisi &amp; notasi</h4><p>Slack absolut: $\Delta = c\mu - \lambda$. Slack relatif: $1 - \rho = \frac{\Delta}{c\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung Delta untuk setiap kandidat c &gt;= c_min; (2) hitung persentase kenaikan kedatangan maksimum yang masih stabil, yaitu (Delta/lambda)*100%; (3) bandingkan dengan ketidakpastian prakiraan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 30/jam, mu = 8/jam, c = 4 memiliki Delta = 2/jam (tahan lonjakan 6,67%), sedangkan c = 5 memiliki Delta = 10/jam (tahan lonjakan 33,33%). Latihan: hitung tahanan lonjakan maksimum untuk lambda = 18/jam, mu = 5/jam, dan c = 4.</p>
  <h4>Batas Cakupan</h4><p>Kenaikan kapasitas di atas c_min menaikkan biaya pelayan secara linear; keseimbangan biaya dibahas lengkap pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis sensitivitas ketika lambda berubah dekat batas kestabilan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persentase waktu sibuk tinggi sebagai indikator efisiensi semata tanpa melihat ledakan waktu tunggu.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi satuan waktu dan konsistensi dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh parameter laju, waktu, dan biaya memiliki dimensi waktu yang selaras sebelum masuk ke perhitungan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh parameter laju, waktu, dan biaya memiliki dimensi waktu yang selaras sebelum masuk ke perhitungan. [S2]</p>
  <h4>Poin bahasan</h4><p>Laju lambda dan mu harus dinyatakan dalam satuan yang sama (misalnya sama-sama pelanggan per jam). Jika waktu layanan rata-rata E[S] diketahui dalam menit, maka mu = 60/E[S] dalam pelanggan per jam. Waktu tunggu W_q dan W akan mewarisi satuan waktu dari lambda dan mu; konversi ke menit dilakukan dengan mengalikan 60. Biaya pelayan c_s dan biaya tunggu c_w juga harus menggunakan satuan waktu yang sama (per jam atau per hari).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi baku: $\mu\text{ (per jam)} = \frac{60}{E[S]\text{ (menit)}}$ dan $W_q\text{ (menit)} = 60 \times W_q\text{ (jam)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa dimensi: (1) periksa satuan lambda; (2) konversi E[S] ke mu pada satuan yang sama; (3) pastikan a = lambda/mu dan rho = lambda/(c*mu) tak berdimensi; (4) verifikasi satuan hasil L_q (orang) dan W_q (waktu).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pelanggan datang tiap 3 menit (lambda = 20/jam) dan rata-rata dilayani 10 menit (mu = 6/jam), maka a = 20/6 = 3,333. Latihan: konversi lambda = 0,5 pelanggan/menit dan E[S] = 7,5 menit ke satuan per jam lalu tentukan c_min.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan satuan tidak terdeteksi oleh rumus aljabar sehingga selalu memerlukan pemeriksaan dimensi manual.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan konversi pada seluruh latihan Bab 15-16 dan studi kasus Bab 18-19.</p>
  <h4>Kesalahan umum</h4><p>Membagi lambda per jam dengan waktu layanan rata-rata E[S] dalam menit secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Proses Kelahiran-Kematian dan Persamaan Keseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan model M/M/c sebagai proses kelahiran-kematian Markov waktu kontinu hingga memperoleh rumus rekursif P_n.</p>
  <details>
  <summary><h3>A. Laju kelahiran dan kematian bergantung keadaan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi lambda_n dan mu_n untuk setiap keadaan n &gt;= 0 pada sistem M/M/c. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi lambda_n dan mu_n untuk setiap keadaan n &gt;= 0 pada sistem M/M/c. [S1]</p>
  <h4>Poin bahasan</h4><p>Laju kedatangan bersifat konstan lambda_n = lambda untuk semua n &gt;= 0 karena populasi tak terbatas. Untuk 0 &lt;= n &lt; c, hanya n pelayan aktif sehingga laju kematian total adalah mu_n = n*mu. Untuk n &gt;= c, seluruh c pelayan aktif sehingga laju kematian jenuh pada mu_n = c*mu. Pola laju kematian sepotong-sepotong inilah yang membedakan M/M/c dari M/M/1.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_n = \lambda$ untuk semua $n \ge 0$; $\mu_n = n\mu$ untuk $0 \le n \lt c$; dan $\mu_n = c\mu$ untuk $n \ge c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan diagram: (1) gambar simpul n = 0, 1, ..., c, c+1, ...; (2) tarik panah kanan berlabel lambda; (3) tarik panah kiri dari n ke n-1 berlabel n<em>mu (bila n &lt;= c) atau c</em>mu (bila n &gt; c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/3 dengan lambda = 12/jam dan mu = 5/jam, diperoleh mu_1 = 5, mu_2 = 10, mu_3 = 15, dan mu_4 = 15. Latihan: tuliskan nilai lambda_n dan mu_n untuk n = 0, 1, 2, 3, 4 pada M/M/2 dengan lambda = 6/jam dan mu = 4/jam.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh pelayan tetap beroperasi tanpa kerusakan atau pergantian shift selama periode analisis.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi persamaan keseimbangan detail pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan mu_n = c*mu untuk semua n &gt;= 1 sehingga melupakan bahwa saat n &lt; c tidak semua pelayan sibuk.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan keseimbangan lokal (detailed balance)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antar-probabilitas keadaan berurutan P_n dan P_{n-1} dengan memotong diagram laju antar-simpul. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antar-probabilitas keadaan berurutan P_n dan P_{n-1} dengan memotong diagram laju antar-simpul. [S1]</p>
  <h4>Poin bahasan</h4><p>Pada kondisi stasioner, laju transisi ke kanan dari n-1 ke n harus sama dengan laju transisi ke kiri dari n ke n-1. Potongan antara keadaan n-1 dan n menghasilkan hubungan rekursif sederhana tanpa menyelesaikan sistem linear besar. Metode ini valid karena proses kelahiran-kematian bersifat dapat balik waktu (time-reversible). Hasilnya berlaku identik baik pada daerah n &lt;= c maupun daerah n &gt; c.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda P_{n-1} = \mu_n P_n \implies P_n = \frac{\lambda}{\mu_n} P_{n-1}$ untuk semua $n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) buat batas vertikal di antara simpul n-1 dan n; (2) samakan aliran ke kanan (lambda<em>P_{n-1}) dengan aliran ke kiri (mu_n</em>P_n); (3) isolasi P_n terhadap P_{n-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/3 dengan lambda = 12, mu = 5: P_1 = (12/5)P_0 = 2,4P_0, P_2 = (12/10)P_1 = 2,88P_0, P_3 = (12/15)P_2 = 2,304P_0. Latihan: hitung rasio P_4/P_3 untuk sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Potongan keseimbangan lokal hanya sah untuk proses kelahiran-kematian satu dimensi; tidak berlaku untuk jaringan antrean siklik umum.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menurunkan bentuk tertutup P_n terhadap P_0.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persamaan simpul dengan tanda aliran yang terbalik sehingga koefisien rasio menjadi terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien C_n dan rumus tertutup P_n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus eksplisit P_n dalam bentuk fungsi dari a = lambda/mu, c, dan P_0 untuk dua rentang keadaan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rumus eksplisit P_n dalam bentuk fungsi dari a = lambda/mu, c, dan P_0 untuk dua rentang keadaan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Untuk n = 1, 2, ..., c, perkalian rasio menghasilkan faktor a^n / n! (pola distribusi Poisson). Untuk n &gt; c, setiap langkah tambahan mengalikan dengan faktor konstan rho = a/c (pola deret geometri). Dengan demikian ekor distribusi peluang M/M/c meluruh secara geometris dengan rasio rho. Pada n = c, kedua bentuk rumus bertemu secara kontinu pada nilai a^c / c!.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_n = \frac{a^n}{n!} P_0$ untuk $0 \le n \le c$, dan $P_n = \frac{a^n}{c!\, c^{n-c}} P_0 = \frac{a^c}{c!} \rho^{n-c} P_0$ untuk $n \ge c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan nilai P_0 sudah diperoleh; (2) jika n &lt;= c, pakai rumus faktorial a^n/n!; (3) jika n &gt; c, hitung P_c lalu kalikan rho^(n-c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 dengan lambda = 6, mu = 4 (a = 1,5, rho = 0,75, P_0 = 0,14286): P_1 = 0,21429, P_2 = 0,16071, P_3 = 0,12054. Latihan: hitung P_4 dan P_5 untuk sistem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya berlaku saat rho &lt; 1 agar deret geometri tak hingga konvergen.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju penjumlahan normalisasi P_0 pada Bab 4 dan rumus Erlang-C pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktorial n! pada bagian n &gt; c padahal penyebutnya sudah berhenti di c! * c^(n-c).</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi fisis peluang transisi dan waktu menetap</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju keluar total keadaan n dengan waktu menetap (sojourn time) dan sifat tidak bermemori. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju keluar total keadaan n dengan waktu menetap (sojourn time) dan sifat tidak bermemori. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Pada keadaan n, waktu tunggu hingga peristiwa berikutnya berdistribusi eksponensial dengan laju lambda + mu_n. Peluang bahwa peristiwa berikutnya adalah kedatangan sebesar lambda / (lambda + mu_n). Pada keadaan n &gt;= c, laju keluar total tetap konstan sebesar lambda + c*mu. Sifat ini menjelaskan mengapa proses antrean dapat disimulasikan dengan membangkitkan waktu antar-kejadian eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu menetap di keadaan $n$: $T_n \sim \text{Exp}(\lambda + \mu_n)$ dengan rata-rata $E[T_n] = \frac{1}{\lambda + \mu_n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tentukan laju keluar total q_n = lambda + mu_n; (2) hitung rata-rata waktu menetap 1/q_n; (3) hitung peluang loncat naik lambda/q_n dan loncat turun mu_n/q_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M/M/2 dengan lambda = 6/jam, mu = 4/jam di keadaan n = 3: q_3 = 6 + 8 = 14/jam, E[T_3] = 4,29 menit, peluang kedatangan berikutnya 6/14 = 0,4286. Latihan: hitung E[T_0] dan E[T_1] untuk sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi waktu lintas pertama (first passage time) secara penuh; fokus pada interpretasi stasioner dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk konsep simulasi peristiwa diskret pada Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu menetap di semua keadaan sama dengan 1/(lambda + mu).</p>
  </details>
  <details>
  <summary><h3>E. Syarat normalisasi total dan konvergensi deret</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah seluruh P_n sama dengan 1 konvergen tepat ketika rho kurang dari 1. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jumlah seluruh P_n sama dengan 1 konvergen tepat ketika rho kurang dari 1. [S1]</p>
  <h4>Poin bahasan</h4><p>Jumlah P_n dipecah menjadi jumlah hingga (n = 0 sampai c-1) dan deret geometri tak hingga (n = c sampai tak hingga). Jumlah hingga selalu bernilai positif dan berhingga untuk semua a &gt; 0. Deret ekor mulai n = c memiliki rasio rho = a/c dan konvergen hanya jika rho &lt; 1. Hasil konvergensi menetapkan nilai P_0 secara unik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{n=0}^{\infty} P_n = P_0 \left[ \sum_{n=0}^{c-1} \frac{a^n}{n!} + \frac{a^c}{c!} \sum_{k=0}^{\infty} \rho^k \right] = 1$, konvergen jika dan hanya jika $\rho \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) pisahkan indeks 0 &lt;= n &lt;= c-1 dan n &gt;= c; (2) substitusikan k = n - c pada suku ekor; (3) gunakan deret geometri sum_{k=0}^infty rho^k = 1/(1 - rho); (4) selesaikan untuk P_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 dengan a = 1,5 dan rho = 0,75: jumlah hingga (n = 0,1) adalah 1 + 1,5 = 2,5; suku ekor adalah (1,5^2/2)/(1 - 0,75) = 1,125/0,25 = 4,5; total 7,0 sehingga P_0 = 1/7 = 0,14286. Latihan: verifikasi bahwa jumlah suku hingga dan ekor selalu &gt; 1.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi mutlak mensyaratkan 0 &lt;= rho &lt; 1; jika rho &gt;= 1 maka deret ekor bernilai tak hingga sehingga P_0 = 0.</p>
  <h4>Keterkaitan</h4><p>Secara langsung menghasilkan rumus P_0 yang menjadi fokus Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku n = c ke dalam jumlah hingga sekaligus ke dalam deret geometri sehingga terhitung dua kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Peluang Semua Pelayan Menganggur (P0)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus peluang sistem kosong P_0, teknik perhitungan efisien tanpa salah pangkat atau faktorial, serta sifat monotonikanya.</p>
  <details>
  <summary><h3>A. Rumus tertutup P0 untuk sistem M/M/c</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menghafal secara terstruktur rumus eksak P_0 beserta komponen pembilangnya. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghafal secara terstruktur rumus eksak P_0 beserta komponen pembilangnya. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Penyebut P_0 terdiri atas dua bagian: jumlah parsial hingga n = c-1 dan suku ekor n &gt;= c. Suku ekor sering ditulis sebagai (a^c / c!) <em> (1 / (1 - rho)) atau (a^c </em> c) / (c! * (c - a)). Untuk c = 1, rumus P_0 menyederhana persis menjadi 1 - rho seperti pada M/M/1. P_0 bernilai sangat kecil ketika beban a besar, meskipun sistem masih stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_0 = \left[ \sum_{n=0}^{c-1} \frac{a^n}{n!} + \frac{a^c}{c!(1 - \rho)} \right]^{-1}$, dengan $a = \lambda/\mu$ dan $\rho = a/c \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan aman: (1) hitung a dan rho; (2) hitung suku n = 0..c-1 satu per satu secara rekursif S_n = S_{n-1} <em> (a/n); (3) hitung suku ekor T = (S_{c-1} </em> a/c) / (1 - rho); (4) ambil P_0 = 1 / (sum(S) + T).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 12/jam, mu = 5/jam, c = 3 (a = 2,4, rho = 0,80): S_0 = 1, S_1 = 2,4, S_2 = 2,88; jumlah = 6,28; suku ekor T = (2,304)/(0,20) = 11,52; total = 17,80 sehingga P_0 = 0,05618. Latihan: hitung P_0 untuk lambda = 10/jam, mu = 4/jam, c = 3.</p>
  <h4>Batas Cakupan</h4><p>Untuk nilai c yang sangat besar (misal c &gt; 50), perhitungan langsung a^c dan c! dapat menyebabkan overflow sehingga perlu bentuk rekursif atau logaritma.</p>
  <h4>Keterkaitan</h4><p>Menjadi input wajib untuk menghitung peluang menunggu Erlang-C pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah menghentikan penjumlahan hingga pada n = c sehingga suku n = c ikut terhitung dua kali.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan rekursif untuk menghindari overflow</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma iteratif yang stabil secara numerik untuk menghitung P_0 pada nilai c besar. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma iteratif yang stabil secara numerik untuk menghitung P_0 pada nilai c besar. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Setiap suku S_n dapat diperoleh dari suku sebelumnya tanpa menghitung faktorial besar secara terpisah. Pendekatan rekursif juga menghindari kesalahan pembulatan antara a^c dan c!. Dapat diimplementasikan dalam beberapa baris rumus spreadsheet atau Python. Batas atas P_0 adalah exp(-a) saat c menuju tak hingga (sistem M/M/infty).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi suku: $u_0 = 1$, $u_n = u_{n-1} \cdot \frac{a}{n}$ untuk $n = 1, \dots, c$, kemudian $P_0 = \left(\sum_{n=0}^{c-1} u_n + \frac{u_c}{1 - \rho}\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah implementasi: (1) inisialisasi u = 1 dan jumlah = 1; (2) ulang n = 1 sampai c-1: u <em>= a/n, jumlah += u; (3) hitung u_c = u </em> a/c; (4) kembalikan 1 / (jumlah + u_c/(1 - rho)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20/jam, mu = 6/jam, c = 4 (a = 3,3333, rho = 0,8333): u_0 = 1, u_1 = 3,3333, u_2 = 5,5556, u_3 = 6,1728, u_4 = 5,1440; ekor = 30,8642; P_0 = 0,02131. Latihan: gunakan rekursi untuk menghitung P_0 pada lambda = 30/jam, mu = 8/jam, c = 5.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan rekursif di sini ditujukan untuk perhitungan tangan, spreadsheet, dan skrip sederhana; komputasi industri skala ratusan pelayan biasanya menggunakan rekursi Erlang-B ke Erlang-C.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembangunan tabel otomatis pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan a terlalu dini (misalnya 3,33 alih-alih 10/3) sehingga error terakumulasi di u_c.</p>
  </details>
  <details>
  <summary><h3>C. Bandingkan P0 terhadap pendekatan M/M/tak-hingga</h3></summary>
  <p><strong>Catatan:</strong> Menilai kewajaran angka P_0 dengan membandingkannya terhadap batas bawah nol dan batas atas exp(-a). [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kewajaran angka P_0 dengan membandingkannya terhadap batas bawah nol dan batas atas exp(-a). [S1]</p>
  <h4>Poin bahasan</h4><p>Pada c besar (rho kecil), sistem jarang memiliki antrean sehingga perilaku mendekati M/M/infty dengan P_0 = exp(-a). Semakin dekat rho ke 1, semakin kecil P_0 dibandingkan exp(-a). Perbandingan ini berfungsi sebagai sanity check cepat untuk mendeteksi salah hitung. Sebagai contoh, pada a = 4,0 maka exp(-4) = 0,01832.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kewajaran: $0 \lt P_0 \lt e^{-a}$ untuk semua $c \gt a$ hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi cepat: (1) hitung exp(-a) dengan kalkulator; (2) bandingkan hasil P_0 terhadap exp(-a); (3) jika P_0 &gt;= exp(-a) atau P_0 &lt;= 0, periksa ulang perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 40/jam, mu = 10/jam (a = 4,0): exp(-4) = 0,01832. Di c = 5 diperoleh P_0 = 0,01299, dan di c = 6 meningkat ke 0,01669 (mendekati 0,01832). Latihan: cek batas exp(-a) untuk kasus a = 3,75 dan c = 5 (P_0 = 0,01868).</p>
  <h4>Batas Cakupan</h4><p>Batas exp(-a) hanya memberikan pemeriksaan nilai atas, bukan menggantikan perhitungan eksak P_0.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat pada latihan Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Panik mengira P_0 = 0,013 terlalu kecil padahal untuk a = 4,0 batas atas teoretisnya memang hanya 0,01832.</p>
  </details>
  <details>
  <summary><h3>D. Peluang tepat k pelayan sibuk dan distribusi n &lt;= c</h3></summary>
  <p><strong>Catatan:</strong> Menghitung probabilitas keadaan tanpa antrean (dari n sama dengan 0 hingga c-1) dan rata-rata jumlah pelayan menganggur. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung probabilitas keadaan tanpa antrean (dari n sama dengan 0 hingga c-1) dan rata-rata jumlah pelayan menganggur. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Peluang tepat n pelanggan di sistem (dengan n &lt; c) mengikuti bentuk Poisson terpotong dikali P_0. Peluang seorang pelanggan yang datang langsung dilayani adalah P(n &lt;= c-1) = 1 - C(c, a). Rata-rata jumlah pelayan sibuk selalu tepat sama dengan beban yang ditawarkan a. Oleh karena itu, rata-rata jumlah pelayan menganggur tepat sama dengan c - a.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[\text{pelayan sibuk}] = a = \frac{\lambda}{\mu}$, $E[\text{pelayan menganggur}] = c - a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis kapasitas menganggur: (1) hitung P_0, P_1, ..., P_{c-1}; (2) jumlahkan untuk memperoleh peluang langsung dilayani; (3) hitung c - a sebagai rata-rata kapasitas kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/4 dengan lambda = 20/jam dan mu = 6/jam (a = 3,333): rata-rata pelayan sibuk adalah 3,333 dan rata-rata menganggur hanya 0,667 pelayan. Latihan: hitung P_0 + P_1 + P_2 untuk M/M/3 dengan lambda = 12/jam dan mu = 5/jam.</p>
  <h4>Batas Cakupan</h4><p>Rata-rata pelayan menganggur tidak berarti semua pelayan selalu sempat beristirahat merata pada tiap jam puncak.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan peluang menunggu Erlang-C pada Bab 5 melalui komplemen 1 - P(n &lt;= c-1).</p>
  <h4>Kesalahan umum</h4><p>Mengira P_0 adalah peluang sistem tidak punya antrean; padahal tanpa antrean mencakup seluruh n = 0 sampai c.</p>
  </details>
  <details>
  <summary><h3>E. Perubahan P0 saat menambah satu pelayan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sensitivitas nilai P_0 ketika kapasitas dinaikkan dari c ke c+1 pada beban a tetap. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas nilai P_0 ketika kapasitas dinaikkan dari c ke c+1 pada beban a tetap. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Penambahan pelayan dari c ke c+1 selalu meningkatkan nilai P_0 secara ketat karena rho turun. Lonjakan P_0 paling besar terjadi ketika c awal tepat berada di c_min (rho dekat 1). Setelah rho turun di bawah 0,6, peningkatan P_0 mulai melandai mendekati exp(-a). Memahami pola ini mencegah investasi berlebih pada pelayan tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Monotonisitas: $P_0(c+1, a) \gt P_0(c, a)$ dan $\lim_{c \to \infty} P_0(c, a) = e^{-a}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung P_0(c, a) untuk c = c_min sampai c_min + 3; (2) hitung kenaikan relatif (P_0(c+1) - P_0(c))/P_0(c); (3) amati titik mulai melandai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 45/jam, mu = 12/jam (a = 3,75): c = 4 memberi P_0 = 0,00656; c = 5 memberi 0,01868 (naik hampir 3 kali); c = 6 memberi 0,02208; c = 7 memberi 0,02309. Latihan: bandingkan kenaikan P_0 antara c = 4 ke 5 dan c = 5 ke 6 pada a = 3,6.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan P_0 bukan satu-satunya metrik keputusan; pengurangan waktu tunggu dan biaya total harus dinilai bersama pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan intuitif untuk hukum hasil yang semakin berkurang (diminishing returns) pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai P_0 berubah secara linear terhadap setiap tambahan satu pelayan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peluang Pelanggan Menunggu (Erlang-C)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus Erlang-C C(c, a) sebagai peluang pelanggan datang harus menunggu dalam antrean, beserta sifat dan hubungannya dengan Erlang-B.</p>
  <details>
  <summary><h3>A. Derivasi rumus Erlang-C C(c, a)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan peluang P(W_q &gt; 0) = P(N &gt;= c) menggunakan sifat PASTA pada kedatangan Poisson. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan peluang P(W_q &gt; 0) = P(N &gt;= c) menggunakan sifat PASTA pada kedatangan Poisson. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Karena kedatangan mengikuti proses Poisson, pelanggan yang datang melihat distribusi keadaan tunak P_n (sifat PASTA). Pelanggan harus menunggu jika dan hanya jika seluruh c pelayan sedang sibuk, yaitu N &gt;= c. Menjumlahkan deret geometri P_n untuk n = c hingga tak hingga menghasilkan rumus Erlang-C. Untuk c = 1, C(1, a) tepat sama dengan rho = lambda/mu pada model M/M/1.</p>
  <h4>Definisi &amp; notasi</h4><p>$C(c, a) = P(W_q \gt 0) = \sum_{n=c}^{\infty} P_n = \frac{a^c}{c!(1 - \rho)} P_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan P_0 telah dihitung; (2) ambil suku ekor T = (a^c)/(c!*(1 - rho)) yang sama seperti pada penyebut P_0; (3) kalikan T dengan P_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 dengan lambda = 6/jam, mu = 4/jam (a = 1,5, rho = 0,75, P_0 = 0,14286): T = 4,5 sehingga C(2, 1,5) = 4,5 * (1/7) = 0,64286 (64,29% pelanggan harus menunggu). Latihan: hitung Erlang-C untuk lambda = 12/jam, mu = 5/jam, c = 3.</p>
  <h4>Batas Cakupan</h4><p>Rumus Erlang-C hanya berlaku tanpa kehilangan pelanggan (tidak ada pembatasan kapasitas K maupun pelanggan meninggalkan antrean).</p>
  <h4>Keterkaitan</h4><p>Menjadi faktor pengali utama pada rumus L_q (Bab 6) dan distribusi waktu tunggu W_q (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan P_c saja (bukan jumlah P_c + P_{c+1} + ...) sebagai peluang menunggu.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi operasional dan batas nilai Erlang-C</h3></summary>
  <p><strong>Catatan:</strong> Memaknai nilai C(c, a) dalam keputusan tingkat layanan dan memverifikasi rentang nilainya. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaknai nilai C(c, a) dalam keputusan tingkat layanan dan memverifikasi rentang nilainya. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Nilai C(c, a) selalu terletak di antara 0 dan 1. Semakin mendekati 1 nilai rho, semakin mendekati 1 pula nilai C(c, a). Pada dua sistem dengan utilisasi rho yang sama, sistem dengan c lebih besar memiliki C(c, a) lebih kecil. Artinya, ukuran tim yang lebih besar memperkecil peluang pelanggan harus menunggu pada utilisasi identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas nilai: $0 \lt C(c, a) \lt 1$. Pada $\rho$ tetap (misal $\rho = 0,80$): $C(1, 0,8) = 0,8000 \gt C(2, 1,6) = 0,7111 \gt C(3, 2,4) = 0,6472$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi SLA awal: (1) hitung C(c, a); (2) bandingkan dengan batas maksimum fraksi pelanggan menunggu yang diizinkan manajemen; (3) tambah c bila C(c, a) masih melebihi ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pusat panggilan menetapkan target maksimal 30% penelepon harus menunggu. Pada a = 4,0, c = 5 memberi C = 0,5541 (gagal), sedangkan c = 6 memberi C = 0,2848 (lulus). Latihan: tentukan c terkecil agar C(c, 3,75) &lt;= 0,25.</p>
  <h4>Batas Cakupan</h4><p>C(c, a) hanya mengukur peluang menunggu lebih dari 0 detik, belum mengukur berapa lama durasi tunggunya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis distribusi waktu tunggu lebih dari t menit pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan C(c, a) = 0,65 sebagai 65% waktu seluruh pelayan sibuk, padahal itu adalah peluang seluruh c pelayan sibuk bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan aljabar Erlang-C dengan Erlang-B</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rumus antrean tunggu (Erlang-C) dengan rumus pemblokiran (Erlang-B) untuk stabilitas komputasi. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rumus antrean tunggu (Erlang-C) dengan rumus pemblokiran (Erlang-B) untuk stabilitas komputasi. [S1]</p>
  <h4>Poin bahasan</h4><p>Erlang-B B(c, a) menyatakan peluang pemblokiran pada sistem kehilangan M/M/c/c tanpa ruang tunggu. Secara aljabar, Erlang-C dapat ditulis langsung sebagai fungsi dari Erlang-B. Bentuk ini sangat disukai dalam rekayasa telekomunikasi karena rekursi Erlang-B bebas overflow. Selalu berlaku ketidaksamaan B(c, a) &lt;= C(c, a) karena sistem tanpa antrean tidak menunda beban.</p>
  <h4>Definisi &amp; notasi</h4><p>$C(c, a) = \frac{c\, B(c, a)}{c - a\,[1 - B(c, a)]}$, dengan rekursi $B(0, a) = 1$ dan $B(k, a) = \frac{a\, B(k-1, a)}{k + a\, B(k-1, a)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komputasi bebas overflow: (1) mulai B = 1; (2) ulang k = 1 sampai c dengan B = (a<em>B)/(k + a</em>B); (3) hitung C = (c<em>B)/(c - a</em>(1 - B)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 1,5, c = 2: B(1, 1,5) = 1,5/2,5 = 0,6; B(2, 1,5) = 0,9/2,9 = 0,31034; maka C(2, 1,5) = 0,62069 / (2 - 1,5*0,68966) = 0,62069/0,96552 = 0,64286. Latihan: verifikasi C(3, 2,4) menggunakan rekursi Erlang-B.</p>
  <h4>Batas Cakupan</h4><p>Erlang-B sendiri merupakan model M/M/c/c yang dibahas khusus pada konteks kapasitas terbatas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Mengamankan perhitungan tabel Erlang-C untuk c besar pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti nilai B(c, a) sebagai peluang menunggu pada sistem dengan ruang tunggu tak terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan tabel dan kurva Erlang-C klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca tabel nilai C(c, a) berdasarkan pasangan parameter beban a dan jumlah pelayan c. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan cara membaca tabel nilai C(c, a) berdasarkan pasangan parameter beban a dan jumlah pelayan c. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal tabel umumnya menyatakan jumlah pelayan c, dan sumbu horizontal menyatakan beban a atau utilisasi rho. Untuk nilai a yang berada di antara dua kolom tabel, digunakan interpolasi linear konservatif. Karena C(c, a) cembung tajam dekat rho = 1, pembulatan ke atas ke nilai a terdekat lebih aman untuk perencanaan staf. Di era digital, tabel berguna sebagai alat verifikasi cepat terhadap hasil kalkulator atau perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear untuk $a_1 \lt a \lt a_2$: $C(c, a) \approx C(c, a_1) + \frac{a - a_1}{a_2 - a_1}[C(c, a_2) - C(c, a_1)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan tabel: (1) pastikan baris c &gt; a; (2) temukan kolom a; (3) jika tidak ada kolom tepat, lakukan interpolasi atau ambil kolom a lebih besar untuk margin aman; (4) catat nilai C(c, a).</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui C(5, 3,75) = 0,4618 dan C(5, 4,00) = 0,5541. Untuk a = 3,85, interpolasi linear memberi 0,4618 + (0,10/0,25)*(0,0923) = 0,4987. Latihan: bandingkan hasil interpolasi tersebut terhadap nilai eksak C(5, 3,85) dengan Python.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi linear dapat sedikit meleset ketika rho &gt; 0,90 karena kelengkungan fungsi sangat curam.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan pendukung saat membaca tabel staf pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi linear melewati batas a = c yang membuat nilai C melebihi 1.</p>
  </details>
  <details>
  <summary><h3>E. Peluang langsung dilayani dan implikasi pengalaman pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komplemen 1 - C(c, a) sebagai metrik pengalaman pelanggan instan (zero-wait service). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komplemen 1 - C(c, a) sebagai metrik pengalaman pelanggan instan (zero-wait service). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Peluang pelanggan langsung mendapatkan pelayan saat tiba adalah P(W_q = 0) = 1 - C(c, a). Metrik ini berbeda dari P_0 (seluruh pelayan kosong) karena mencakup keadaan 1 sampai c-1. Pada banyak layanan modern, manajemen menetapkan target minimal persentase zero-wait. Kombinasi zero-wait dan P(W_q &lt;= t) memberikan gambaran utuh distribusi pengalaman pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(W_q = 0) = 1 - C(c, a) = \sum_{n=0}^{c-1} P_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan: (1) hitung C(c, a); (2) hitung 1 - C(c, a) dalam bentuk persen; (3) sajikan bersama W_q agar pemangku kepentingan memahami baik peluang maupun durasi tunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus kasir swalayan (lambda = 32/jam, mu = 10/jam, c = 5): C = 0,2886 sehingga 71,14% pelanggan langsung dilayani tanpa antre. Latihan: hitung persentase zero-wait untuk c = 4 pada kasus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Zero-wait tinggi dapat mengindikasikan kapasitas berlebih jika tidak dievaluasi terhadap biaya pelayan c*c_s.</p>
  <h4>Keterkaitan</h4><p>Dilengkapi oleh ukuran rata-rata panjang antrean L_q pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang langsung dilayani 1 - C(c, a) dengan peluang semua pelayan kosong P_0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jumlah Rata-Rata dalam Antrean (Lq dan L)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksak L_q dari ekor geometris serta menghubungkannya ke L melalui penjumlahan beban yang ditawarkan a.</p>
  <details>
  <summary><h3>A. Penurunan eksak Lq dari definisi ekspektasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus L_q = C(c, a) * rho / (1 - rho) dari penjumlahan berbobot keadaan n &gt; c. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus L_q = C(c, a) * rho / (1 - rho) dari penjumlahan berbobot keadaan n &gt; c. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Panjang antrean bernilai nol untuk n &lt;= c dan bernilai k = n - c untuk n &gt; c. Dengan menyubstitusikan P_{c+k} = P_c * rho^k, diperoleh bentuk deret aritmetika-geometris. Hasil penyederhanaan menghasilkan bentuk kompak L_q sebagai hasil kali Erlang-C dengan faktor rho/(1 - rho). Faktor rho/(1 - rho) juga merupakan rumus L_q pada M/M/1 sehingga tampak struktur analognya.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_q = \sum_{n=c}^{\infty} (n - c) P_n = P_c \sum_{k=0}^{\infty} k\rho^k = \frac{P_c\, \rho}{(1 - \rho)^2} = C(c, a)\frac{\rho}{1 - \rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan C(c, a) sudah dihitung; (2) hitung rasio rho/(1 - rho); (3) kalikan keduanya untuk memperoleh L_q (satuan: pelanggan).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 dengan lambda = 6/jam, mu = 4/jam (a = 1,5, rho = 0,75, C = 0,64286): rho/(1 - rho) = 3 sehingga L_q = 0,64286 * 3 = 1,9286 pelanggan. Latihan: hitung L_q untuk lambda = 12/jam, mu = 5/jam, c = 3 (C = 0,64719).</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya berlaku untuk rata-rata jangka panjang kondisi tunak tanpa batas ruang tunggu.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen utama perhitungan L dan waktu tunggu W_q melalui Hukum Little pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rho/(1 - rho) dengan C(c, a) sehingga keliru memakai rumus M/M/1 secara langsung.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan L = Lq + a dan rata-rata pelanggan dalam sistem</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rata-rata total pelanggan dalam sistem L sebagai jumlah pelanggan menunggu dan sedang dilayani. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rata-rata total pelanggan dalam sistem L sebagai jumlah pelanggan menunggu dan sedang dilayani. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Secara linieritas ekspektasi, L = L_q + L_s dengan L_s adalah rata-rata pelanggan sedang dilayani. Karena seluruh pelanggan yang datang terlayani (tidak ada kehilangan), L_s selalu tepat sama dengan a = lambda/mu. Dengan demikian L = L_q + lambda/mu untuk setiap sistem M/M/c stabil. Perhatikan bahwa nilai L tidak pernah boleh lebih kecil dari a.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = L_q + L_s = L_q + a = L_q + \frac{\lambda}{\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) hitung L_q; (2) tambahkan beban ditawarkan a = lambda/mu; (3) periksa syarat L &gt;= a dan L - L_q = a.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M/M/2 (lambda = 6/jam, mu = 4/jam): a = 1,5 dan L_q = 1,9286 sehingga L = 3,4286 pelanggan. Latihan: hitung L untuk M/M/4 dengan lambda = 20/jam, mu = 6/jam, dan L_q = 3,2886.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada sistem dengan kehilangan pelanggan (seperti M/M/c/K) di mana L_s = lambda_eff/mu &lt; a.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada fungsi biaya total berbasis L pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis L = L_q + rho alih-alih L = L_q + lambda/mu (lupa faktor c pada a = c*rho).</p>
  </details>
  <details>
  <summary><h3>C. Rata-rata panjang antrean bersyarat (hanya saat ada antrean)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan L_q tanpa syarat dengan rata-rata panjang antrean bersyarat ketika seluruh pelayan sedang sibuk. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan L_q tanpa syarat dengan rata-rata panjang antrean bersyarat ketika seluruh pelayan sedang sibuk. [S1]</p>
  <h4>Poin bahasan</h4><p>Pada saat tidak ada antrean, panjang antrean bernilai nol sehingga menarik turun rata-rata L_q. Ekspektasi bersyarat E[N_q | N &gt;= c] = L_q / C(c, a) = rho / (1 - rho). Angka bersyarat ini selalu lebih besar atau sama dengan L_q. Sangat berguna untuk merancang ukuran ruang tunggu saat jam sibuk terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[N_q \mid N \ge c] = \frac{L_q}{C(c, a)} = \frac{\rho}{1 - \rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah interpretasi: (1) hitung rho/(1 - rho); (2) bandingkan dengan L_q; (3) jelaskan kepada pengelola bahwa ketika antrean muncul, rata-rata antreannya mengikuti nilai bersyarat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasir swalayan c = 5 (lambda = 32, mu = 10, rho = 0,64, C = 0,2886): L_q = 0,5130 pelanggan, tetapi saat semua kasir penuh rata-rata antrean bersyarat adalah 0,64/0,36 = 1,7778 pelanggan. Latihan: hitung nilai bersyarat untuk c = 4 (rho = 0,80).</p>
  <h4>Batas Cakupan</h4><p>Nilai bersyarat bukan pengganti persentil ruang tunggu; untuk batas kapasitas fisik tetap dihitung P(N &gt; K).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan konsep waktu tunggu bersyarat E[W_q | W_q &gt; 0] pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila L_q = 0,5 pelanggan maka ruang tunggu cukup muat 1 kursi saja.</p>
  </details>
  <details>
  <summary><h3>D. Variansi panjang antrean dan fluktuasi stokastik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran sebaran panjang antrean untuk menunjukkan bahwa antrean nyata berfluktuasi jauh melampaui rata-ratanya. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran sebaran panjang antrean untuk menunjukkan bahwa antrean nyata berfluktuasi jauh melampaui rata-ratanya. [S1]</p>
  <h4>Poin bahasan</h4><p>Distribusi ekor panjang antrean bersifat geometris sehingga variansinya jauh lebih besar dari rata-ratanya. Nilai standar deviasi sigma_q menjadi tolok ukur ketidakstabilan ruang tunggu. Persentil ke-95 panjang antrean jauh melampaui nilai L_q. Rumus variansi mempermudah evaluasi risiko antrean meluap ke koridor.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Var}(N_q) = C(c, a) \frac{\rho(1 + \rho - C(c, a)\rho)}{(1 - \rho)^2} = L_q \left(\frac{1 + \rho}{1 - \rho} - L_q\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi risiko: (1) hitung L_q dan rho; (2) hitung Var(N_q) lalu ambil akar kuadrat untuk sigma_q; (3) gunakan aproksimasi L_q + 2*sigma_q sebagai gambaran lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 (rho = 0,75, C = 0,64286, L_q = 1,9286): (1+0,75)/(1-0,75) = 7; Var(N_q) = 1,9286*(7 - 1,9286) = 9,7807 sehingga sigma_q = 3,1274 pelanggan. Latihan: hitung Var(N_q) untuk M/M/3 dengan rho = 0,80, L_q = 2,5888.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi L_q + 2*sigma_q bersifat heuristik; untuk desain kapasitas ketat gunakan distribusi peluang eksak P(N &gt; K).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran rata-rata dengan risiko luapan antrean pada kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Merancang ruang tunggu hanya sebesar ceil(L_q) sehingga ruang penuh hampir sepanjang jam sibuk.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh peningkatan rho terhadap pertumbuhan Lq</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat ledakan non-linear L_q ketika utilisasi rho mendekati 1. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sifat ledakan non-linear L_q ketika utilisasi rho mendekati 1. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Karena faktor 1/(1 - rho) di penyebut, setiap kenaikan rho mendekati 1 melipatgandakan L_q secara tajam. Kenaikan rho dari 0,80 ke 0,90 menggandakan faktor rho/(1 - rho) dari 4 menjadi 9. Pada saat yang sama, C(c, a) juga naik mendekati 1 sehingga efek gandanya sangat kuat. Pola non-linear ini menjadi alasan utama mengapa perencanaan kapasitas tidak dapat menggunakan rata-rata deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas faktor geometri: pada $\rho = 0,5 \implies 1$; $\rho = 0,8 \implies 4$; $\rho = 0,9 \implies 9$; $\rho = 0,95 \implies 19$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembandingan: (1) hitung L_q pada rho = 0,75 dan rho = 0,90 dengan c tetap; (2) hitung rasio kelipatan perubahan L_q terhadap perubahan persentase lambda; (3) dokumentasikan kurva siku (elbow).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/4 dengan mu = 5/jam, c = 4: jika lambda naik 20% dari 15 ke 18/jam (rho dari 0,75 ke 0,90), L_q melonjak dari 1,5283 ke 7,0898 pelanggan (naik lebih dari 4,6 kali). Latihan: hitung rasio kenaikan L_q pada M/M/3 saat lambda naik dari 10 ke 12/jam (mu = 5/jam).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kurva sensitivitas penuh beserta biaya dilakukan lebih dalam pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk pemilihan jumlah pelayan optimal pada Bab 10-12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan beban 10% hanya akan menaikkan panjang antrean sebesar 10%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Waktu Rata-Rata Menunggu dan dalam Sistem (Wq dan W)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan Hukum Little untuk memperoleh W_q dan W, beserta interpretasi satuan dan waktu tunggu bersyarat.</p>
  <details>
  <summary><h3>A. Hukum Little untuk memperoleh Wq dari Lq</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan identitas universal L_q = lambda * W_q pada model M/M/c stabil. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas universal L_q = lambda * W_q pada model M/M/c stabil. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Karena tidak ada pelanggan ditolak atau keluar antrean, laju masuk efektif sama dengan lambda. Membagi L_q dengan lambda menghasilkan waktu tunggu rata-rata dalam antrean W_q. Nilai W_q memiliki satuan waktu yang sama dengan kebalikan satuan lambda. Untuk pelaporan operasional, W_q biasanya dikonversi dari jam ke menit.</p>
  <h4>Definisi &amp; notasi</h4><p>$W_q = \frac{L_q}{\lambda} = \frac{C(c, a)}{c\mu - \lambda} = \frac{C(c, a)}{c\mu(1 - \rho)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung L_q; (2) bagi dengan lambda pada satuan per jam; (3) kalikan 60 bila menginginkan satuan menit; (4) cek silang dengan rumus C(c,a)/(c*mu - lambda).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 (lambda = 6/jam, mu = 4/jam, L_q = 1,9286): W_q = 1,9286/6 = 0,3214 jam = 19,29 menit. Latihan: hitung W_q dalam menit untuk lambda = 20/jam, mu = 6/jam, c = 4 (L_q = 3,2886).</p>
  <h4>Batas Cakupan</h4><p>Hukum Little hanya berlaku tepat untuk nilai rata-rata stasioner; tidak berlaku untuk median atau persentil waktu tunggu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus L_q pada Bab 6 dan menjadi input bagi perhitungan SLA pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi L_q dengan kapasitas total c*mu alih-alih laju kedatangan lambda.</p>
  </details>
  <details>
  <summary><h3>B. Waktu total dalam sistem W = Wq + 1/mu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu total yang dihabiskan pelanggan sejak masuk hingga selesai dilayani. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu total yang dihabiskan pelanggan sejak masuk hingga selesai dilayani. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Waktu total di sistem terdiri atas waktu tunggu antrean W_q dan waktu pelayanan rata-rata 1/mu. Nilai W selalu lebih besar dari 1/mu selama lambda &gt; 0. Hukum Little juga menjamin L = lambda * W secara konsisten. Rasio W_q/W menunjukkan proporsi waktu pelanggan yang terbuang hanya untuk menunggu.</p>
  <h4>Definisi &amp; notasi</h4><p>$W = W_q + \frac{1}{\mu} = \frac{L}{\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi ganda: (1) hitung W = W_q + 1/mu; (2) hitung W = L/lambda; (3) pastikan kedua hasil identik hingga digit pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/2 (lambda = 6/jam, mu = 4/jam): 1/mu = 0,25 jam = 15,00 menit dan W_q = 19,29 menit sehingga W = 34,29 menit. Latihan: verifikasi bahwa L/lambda = 3,4286/6 jam juga sama dengan 34,29 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedakan waktu berjalan fisik menuju loket atau waktu administrasi pasca-layanan di luar 1/mu.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membandingkan kinerja M/M/c dengan c jalur terpisah M/M/1 pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 1/(c*mu) ke W_q alih-alih 1/mu; setiap pelanggan tetap hanya dilayani oleh satu pelayan.</p>
  </details>
  <details>
  <summary><h3>C. Waktu tunggu bersyarat bagi pelanggan yang antre</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata durasi tunggu khusus bagi pelanggan yang tidak langsung dilayani. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata durasi tunggu khusus bagi pelanggan yang tidak langsung dilayani. [S1]</p>
  <h4>Poin bahasan</h4><p>Pelanggan yang langsung dilayani mengalami waktu tunggu nol. Pelanggan yang mendapati seluruh c pelayan sibuk mengalami waktu tunggu rata-rata 1/(c*mu - lambda). Waktu tunggu bersyarat tepat sama dengan rasio W_q / C(c, a). Sifat ini merupakan akibat langsung dari distribusi eksponensial berparameter c*mu - lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[W_q \mid W_q \gt 0] = \frac{W_q}{C(c, a)} = \frac{1}{c\mu - \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung selisih kapasitas Delta = c*mu - lambda; (2) hitung kebalikannya 1/Delta (dalam jam); (3) kalikan 60 untuk mendapatkan menit tunggu bersyarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket bandara (lambda = 45/jam, mu = 12/jam, c = 5): Delta = 60 - 45 = 15/jam, sehingga bagi yang antre rata-rata menunggu 1/15 jam = 4,00 menit (sementara W_q tanpa syarat hanya 1,85 menit). Latihan: hitung E[W_q | W_q &gt; 0] untuk c = 6 pada kasus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Rata-rata bersyarat tidak boleh tertukar dengan waktu tunggu maksimum atau persentil ke-95.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan fungsi distribusi kumulatif W_q pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila W_q = 1,85 menit maka pelanggan yang harus antre pun rata-rata hanya menunggu 1,85 menit.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan proporsionalitas dan pemeriksaan silang Little</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keterkaitan keempat metrik (L_q, L, W_q, W) untuk mendeteksi kesalahan hitung sejak dini. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan keterkaitan keempat metrik (L_q, L, W_q, W) untuk mendeteksi kesalahan hitung sejak dini. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Hanya diperlukan satu nilai (misal C(c, a)) untuk menurunkan keempat metrik secara berantai. Selisih L - L_q harus tepat sama dengan a = lambda/mu. Selisih W - W_q harus tepat sama dengan 1/mu. Rasio L_q/W_q dan L/W keduanya harus tepat sama dengan lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas cek silang: $L - L_q = a$, $W - W_q = 1/\mu$, dan $L/W = L_q/W_q = \lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek 3 detik: (1) kurangkan L dengan L_q; (2) kurangkan W dengan W_q; (3) bagi L_q dengan W_q; (4) jika salah satu meleset, ulangi perhitungan dari P_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/3 (lambda = 15/jam, mu = 6/jam, c = 3): L_q = 3,5112, L = 6,0112 (selisih = 2,5000 = a); W_q = 14,04 menit, W = 24,04 menit (selisih = 10,00 menit = 1/mu). Latihan: cek silang seluruh empat metrik pada M/M/5 dengan lambda = 24/jam, mu = 6/jam.</p>
  <h4>Batas Cakupan</h4><p>Toleransi pembulatan sekitar 0,01 dianggap normal bila nilai antara dibulatkan 4 angka di belakang koma.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar verifikasi di seluruh latihan perhitungan Bab 15-16.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai L_q dan W_q yang tidak saling konsisten akibat perbedaan pembulatan atau salah input lambda.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan metrik rata-rata terhadap target manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan metrik W_q dan W ke dalam bahasa keputusan bisnis dan layanan pelanggan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan metrik W_q dan W ke dalam bahasa keputusan bisnis dan layanan pelanggan. [S2]</p>
  <h4>Poin bahasan</h4><p>Rata-rata W_q rendah tidak otomatis menjamin tidak adanya keluhan ekstrem pada ekor distribusi. Pemangku kepentingan biasanya lebih mudah memahami target dalam menit (misal W_q &lt;= 3 menit) dibandingkan L_q. Untuk keputusan ruang fisik, L_q lebih relevan daripada W_q. Kombinasi metrik waktu dan peluang menunggu memberikan profil kinerja yang seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria ganda: $W_q \le W_{q,\max}$ dan $C(c, a) \le C_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan ringkasan eksekutif: (1) tulis utilisasi rho; (2) sajikan C(c,a) dan W_q dalam menit; (3) sajikan W_q bersyarat bagi yang menunggu; (4) tandai apakah seluruh ambang terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasir swalayan (lambda = 32, mu = 10): c = 4 memberi W_q = 4,47 menit (C = 59,64%), sedangkan c = 5 memberi W_q = 0,96 menit (C = 28,86%). Latihan: tentukan pilihan c jika manajemen mensyaratkan W_q &lt;= 2 menit dan C &lt;= 35%.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi akhir juga perlu memperhitungkan biaya pelayan dan biaya tunggu sebagaimana dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tabel rekomendasi kapasitas pada Bab 12 dan studi kasus Bab 18-19.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hanya rata-rata W_q tanpa menyebutkan peluang menunggu maupun variansi/ekor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Membandingkan Satu Antrean Bersama (M/M/c) dan Jalur Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan keunggulan penggabungan antrean (pooling) M/M/c dibandingkan c sistem M/M/1 terpisah serta kasus satu pelayan cepat M/M/1.</p>
  <details>
  <summary><h3>A. Satu jalur bersama M/M/c vs. c jalur terpisah M/M/1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja metrik rata-rata ketika beban lambda dibagi merata ke c jalur independen vs. digabung menjadi satu antrean. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kinerja metrik rata-rata ketika beban lambda dibagi merata ke c jalur independen vs. digabung menjadi satu antrean. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pada c jalur terpisah, setiap jalur bertindak sebagai M/M/1 dengan laju kedatangan lambda/c dan layanan mu. Utilisasi tiap pelayan sama persis: rho = lambda/(c*mu) pada kedua konfigurasi. Pada jalur terpisah, dapat terjadi seorang pelayan menganggur sementara antrean di jalur lain menumpuk. Jalur bersama M/M/c menghilangkan kondisi menganggur sia-sia tersebut sehingga W_q dan L_q selalu lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur terpisah ($c \times M/M/1$): $W_{q,\text{pisah}} = \frac{\rho}{\mu(1-\rho)}$ dan $L_{q,\text{total}} = c \frac{\rho^2}{1-\rho}$. Jalur bersama ($M/M/c$): $W_{q,\text{gabung}} = \frac{C(c,a)}{c\mu(1-\rho)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung metrik untuk c jalur M/M/1 terpisah; (2) hitung metrik untuk M/M/c dengan lambda total sama; (3) bandingkan rasio penghematan W_q = W_{q,gabung}/W_{q,pisah} = C(c, a)/c.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 16/jam, mu = 10/jam, c = 2 (rho = 0,80): dua jalur terpisah (lambda_i = 8) memberi W_q = 24,00 menit dan L_q total = 6,4000; jalur bersama M/M/2 memberi W_q = 10,67 menit (turun 55,6%) dan L_q = 2,8444. Latihan: bandingkan untuk c = 3 dengan lambda = 24/jam, mu = 10/jam.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mengasumsikan perpindahan ke satu jalur bersama tidak menimbulkan biaya jarak jalan atau kebingungan tata letak.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen matematis utama bagi desain antrean ular (snake queue) di bank dan bandara.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua jalur terpisah dengan beban sama memiliki waktu tunggu yang sama dengan satu jalur bersama.</p>
  </details>
  <details>
  <summary><h3>B. Satu pelayan cepat M/M/1 vs. c pelayan lambat M/M/c</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan satu pelayan berkecepatan c*mu dengan c pelayan paralel berkecepatan masing-masing mu. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan satu pelayan berkecepatan c*mu dengan c pelayan paralel berkecepatan masing-masing mu. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kedua sistem memiliki kapasitas total c*mu dan utilisasi rho yang identik. Pada kapasitas total dan utilisasi identik, M/M/c justru menghasilkan L_q dan W_q lebih kecil daripada M/M/1 cepat karena C(c, a) &lt; rho untuk c &gt;= 2. Namun pada waktu total di sistem W, sistem M/M/1 cepat sangat unggul terutama saat utilisasi rendah karena waktu layanan 1/(c*mu) jauh lebih singkat. Dari sisi risiko gangguan (single point of failure), c pelayan paralel tetap lebih tahan banting bila satu unit rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\rho$ sama dan $c \ge 2$, karena $C(c,a) \lt \rho$, berlaku $W_{q, M/M/c} = \frac{C(c,a)}{c\mu(1-\rho)} \lt \frac{\rho}{c\mu(1-\rho)} = W_{q, M/M/1\text{ cepat}}$, dan $L_{q, M/M/c} \lt L_{q, M/M/1\text{ cepat}}$. Namun $W_{M/M/c} = W_{q, M/M/c} + \frac{1}{\mu}$ umumnya lebih besar daripada $W_{M/M/1\text{ cepat}} = W_{q, M/M/1\text{ cepat}} + \frac{1}{c\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi numerik: (1) tetapkan kapasitas total c<em>mu = tetap; (2) hitung L_q dan W_q untuk M/M/1 berkecepatan c</em>mu; (3) hitung L_q, W_q, dan W untuk M/M/c; (4) perhatikan mana yang lebih kecil di W_q vs. W.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 16/jam dan kapasitas total 20/jam (rho = 0,80): satu pelayan cepat (mu = 20) memberi L_q = 3,2000, W_q = 12,00 menit, W = 15,00 menit; dua pelayan (mu = 10) memberi L_q = 2,8444, W_q = 10,67 menit (lebih kecil!), tetapi W = 16,67 menit (lebih besar!). Latihan: buktikan pola serupa untuk lambda = 24, kapasitas total 30 (c = 3).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan biaya mesin cepat vs. c mesin lambat belum dimasukkan ke dalam perhitungan.</p>
  <h4>Keterkaitan</h4><p>Menyoroti nuansa penting antara waktu tunggu antrean W_q dan waktu total di sistem W.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tanpa hitung bahwa satu pelayan cepat selalu menang di W_q sekaligus W.</p>
  </details>
  <details>
  <summary><h3>C. Skala ekonomi antrean (economies of scale)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana menggabungkan dua sistem identik menjadi satu sistem berskala dua kali lipat memangkas waktu tunggu. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana menggabungkan dua sistem identik menjadi satu sistem berskala dua kali lipat memangkas waktu tunggu. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Ketika beban lambda dan jumlah pelayan c sama-sama dilipatgandakan, utilisasi rho tetap konstan. Namun nilai C(c, a) turun dan faktor pembagi c*mu membesar. Akibatnya waktu tunggu rata-rata W_q turun lebih dari setengah kali lipat. Fenomena inilah yang mendasari konsolidasi pusat panggilan regional dan ruang server bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\rho$ tetap: bila $(c, \lambda) \to (kc, k\lambda)$, maka $W_q(kc, k\lambda, \mu) \lt \frac{1}{k} W_q(c, \lambda, \mu)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah demonstrasi: (1) hitung W_q pada c = 1, lambda = 8, mu = 10 (rho = 0,80); (2) lipatgandakan ke c = 2, lambda = 16, mu = 10; (3) lipatgandakan ke c = 3, lambda = 24, mu = 10; (4) bandingkan penurunan W_q.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mu = 10/jam dan rho = 0,80: (c=1, lambda=8) memberi W_q = 24,00 menit; (c=2, lambda=16) memberi W_q = 10,67 menit; (c=3, lambda=24) memberi W_q = 6,47 menit. Latihan: hitung W_q untuk (c=4, lambda=32, mu=10).</p>
  <h4>Batas Cakupan</h4><p>Skala ekonomi dapat tereduksi bila waktu layanan membesar akibat koordinasi tambahan atau heterogenitas permintaan.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan penggabungan unit layanan pada kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menggandakan beban sekaligus menggandakan pelayan membuat waktu tunggu tetap sama.</p>
  </details>
  <details>
  <summary><h3>D. Kapan jalur terpisah atau khusus tetap lebih baik</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi nyata ketika pooling penuh justru merugikan operasional atau melanggar asumsi identik. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi nyata ketika pooling penuh justru merugikan operasional atau melanggar asumsi identik. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Jika waktu layanan sangat heterogen (misal satu transaksi 1 menit, lainnya 30 menit), jalur cepat (express lane) dapat menurunkan W_q rata-rata. Ruang fisik terbatas yang tidak memungkinkan satu jalur ular panjang kadang memaksa pemisahan jalur. Layanan khusus dengan keahlian berbeda membuat pelayan tidak dapat saling menggantikan. Dalam hal ini, analisis perlu membagi beban ke beberapa sub-model M/M/c atau simulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria evaluasi: bandingkan $W_{q,\text{rata-rata}} = \sum p_i W_{q,i}$ dari konfigurasi terpisah terhadap nilai $W_q$ gabungan bila koefisien variasi layanan $C_s \gt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit desain: (1) periksa homogenitas waktu layanan; (2) ukur ruang antrean fisik; (3) periksa apakah semua pelayan memiliki izin/keahlian sama; (4) pertimbangkan jalur khusus bila terdapat kelas transaksi sangat cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di pasar swalayan, jalur khusus maksimal 5 item memisahkan transaksi cepat (2 menit) dari belanja bulanan (12 menit). Latihan: sebutkan dua risiko apabila jalur khusus tersebut tidak diawasi disiplin batas itemnya.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan kelas prioritas dan variasi layanan umum tidak dihitung secara eksak di Buku 31; rujuk Buku 33 untuk simulasi.</p>
  <h4>Keterkaitan</h4><p>Memberi keseimbangan praktis sebelum masuk ke analisis biaya pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pooling penuh di semua tempat tanpa memeriksa variabilitas layanan atau kendala fisik.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off keandalan dan utilisasi kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak kerusakan satu pelayan terhadap kinerja M/M/c dibandingkan satu pelayan cepat. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi dampak kerusakan satu pelayan terhadap kinerja M/M/c dibandingkan satu pelayan cepat. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pada satu pelayan cepat, jika unit tersebut rusak maka kapasitas turun menjadi nol (lumpuh total). Pada sistem M/M/c dengan c pelayan paralel, kegagalan satu unit menyisakan kapasitas (c-1)*mu. Selama lambda &lt; (c-1)*mu, sistem masih dapat berjalan stabil meskipun antrean memanjang. Keunggulan redundansi inilah yang membuat sistem kritis memakai arsitektur paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas tersisa saat 1 pelayan gagal: $(c - 1)\mu$. Syarat tetap stabil sementara: $\lambda \lt (c - 1)\mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji ketahanan: (1) hitung utilisasi normal rho_c = lambda/(c<em>mu); (2) hitung utilisasi terdegradasi rho_{c-1} = lambda/((c-1)</em>mu); (3) periksa apakah rho_{c-1} &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pusat layanan dengan lambda = 20/jam, mu = 6/jam, c = 5: kondisi normal rho_5 = 0,6667; bila 1 agen absen (c = 4), rho_4 = 0,8333 sehingga layanan tetap berjalan stabil dengan W_q = 9,87 menit. Latihan: uji kondisi c = 4 saat 1 agen absen.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan laju kerusakan dan perbaikan pelayan sebagai proses stokastik terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan non-biaya saat memilih antara c = c<em> dan c = c</em>+1 pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat biaya dan W_q kondisi ideal tanpa menguji skenario satu pelayan tidak aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Distribusi Waktu Tunggu dan Target Tingkat Layanan (SLA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas distribusi kumulatif W_q, peluang menunggu melebihi ambang t, serta penentuan jumlah pelayan berbasis Service Level Agreement.</p>
  <details>
  <summary><h3>A. Fungsi distribusi kumulatif Wq untuk t &gt;= 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan probabilitas pelanggan menunggu lebih lama dari waktu ambang t menit dalam sistem M/M/c. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan probabilitas pelanggan menunggu lebih lama dari waktu ambang t menit dalam sistem M/M/c. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Distribusi W_q merupakan distribusi campuran: massa diskret 1 - C(c, a) di titik nol dan ekor eksponensial kontinu untuk t &gt; 0. Parameter laju peluruhan ekor eksponensial adalah c<em>mu - lambda = c</em>mu*(1 - rho). Rumus ini menjadi dasar perhitungan tingkat layanan (service level) pusat panggilan modern. Bila t = 0, rumus otomatis menyederhana menjadi P(W_q &gt; 0) = C(c, a).</p>
  <h4>Definisi &amp; notasi</h4><p>$P(W_q \gt t) = C(c, a)\, e^{-(c\mu - \lambda)t}$ untuk $t \ge 0$, dan $P(W_q \le t) = 1 - C(c, a)\, e^{-(c\mu - \lambda)t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan SLA: (1) pastikan t dikonversi ke satuan yang sama dengan lambda dan mu (misal menit ke jam); (2) hitung eksponen -(c<em>mu - lambda)</em>t; (3) kalikan exp(...) dengan C(c, a); (4) hitung komplemen 1 - P(W_q &gt; t).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket bandara (lambda = 45/jam, mu = 12/jam, c = 5): c<em>mu - lambda = 15/jam dan C = 0,4618. Untuk t = 5 menit (1/12 jam): P(W_q &gt; 5m) = 0,4618 </em> exp(-15/12) = 0,4618 * 0,2865 = 0,1323 (86,77% dilayani dalam 5 menit). Latihan: hitung P(W_q &gt; 5m) untuk c = 6.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya berlaku pada kondisi tunak dengan disiplin antrean FCFS.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada penetapan staf berbasis SLA dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan t dalam menit sementara lambda dan mu dalam satuan per jam.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung persentil waktu tunggu (misal P90 dan P95)</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus distribusi kumulatif W_q untuk memperoleh batas atas waktu tunggu pada persentil ke-alpha. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membalik rumus distribusi kumulatif W_q untuk memperoleh batas atas waktu tunggu pada persentil ke-alpha. [S1]</p>
  <h4>Poin bahasan</h4><p>Jika target persentil p memenuhi p &lt;= 1 - C(c, a), maka persentil waktu tunggu bernilai 0. Jika p &gt; 1 - C(c, a), persentil t_p diselesaikan secara analitik dengan logaritma natural. Persentil ke-90 dan ke-95 memberikan gambaran pengalaman pelanggan paling tidak beruntung. Nilai ini jauh lebih relevan untuk standar mutu dibandingkan rata-rata W_q semata.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_p = \frac{1}{c\mu - \lambda} \ln\!\left(\frac{C(c, a)}{1 - p}\right)$ untuk $p \gt 1 - C(c, a)$, selain itu $t_p = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung 1 - C(c, a); (2) bandingkan p terhadap nilai tersebut; (3) bila lebih besar, hitung ln(C / (1 - p)); (4) bagi dengan (c*mu - lambda) dan konversi ke menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket bandara c = 5 (C = 0,4618, c<em>mu - lambda = 15/jam): untuk p = 0,90, t_0,90 = (1/15)</em>ln(0,4618/0,10) = 0,1020 jam = 6,12 menit. Latihan: hitung persentil t_0,95 pada konfigurasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika disiplin layanan berubah menjadi prioritas atau waktu pelayanan tidak eksponensial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi ekor distribusi sebelum keputusan kapasitas final.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung ln(...) untuk nilai p yang sudah berada di bawah 1 - C(c, a) sehingga menghasilkan waktu negatif.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan jumlah pelayan c dari target SLA</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur pencarian bertahap nilai c terkecil yang memenuhi kontrak SLA, misalnya 80/20 (80% dijawab dalam 20 detik). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pencarian bertahap nilai c terkecil yang memenuhi kontrak SLA, misalnya 80/20 (80% dijawab dalam 20 detik). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>SLA klasik pusat panggilan sering dinyatakan sebagai x% pelanggan menunggu paling lama t_0. Karena c adalah bilangan bulat, tidak ada rumus invers tertutup tunggal yang eksak. Metode standar adalah memulai dari c_min lalu menambah 1 demi 1 hingga P(W_q &lt;= t_0) &gt;= x%. Selalu cek pula apakah nilai rho tetap aman dari lonjakan kedatangan tak terduga.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari $c \ge c_{\min}$ terkecil sehingga $1 - C(c, a)\, e^{-(c\mu - \lambda)t_0} \ge \alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencarian: (1) hitung c_min = floor(a) + 1; (2) evaluasi SL(c) = 1 - P(W_q &gt; t_0); (3) jika SL(c) &lt; alpha, naikkan c := c + 1; (4) berhenti saat SL(c) &gt;= alpha pertama kali tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket bandara (lambda = 45/jam, mu = 12/jam) dengan target SLA 95% menunggu &lt;= 5 menit: c = 4 memberi SL = 32,63%; c = 5 memberi SL = 86,77%; c = 6 memberi SL = 97,60% (lulus). Latihan: tentukan c minimum untuk target SLA 90% &lt;= 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mencari kelayakan SLA tanpa mempertimbangkan biaya; verifikasi biaya dilakukan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur inti pada penjadwalan staf pusat panggilan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan rumus rata-rata W_q &lt;= t_0 lalu mengira 80% atau 90% pelanggan otomatis menunggu &lt;= t_0.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi waktu total dalam sistem W (sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa distribusi W adalah konvolusi waktu tunggu W_q dan waktu pelayanan eksponensial. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual bahwa distribusi W adalah konvolusi waktu tunggu W_q dan waktu pelayanan eksponensial. [S1]</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan M/M/1 di mana W juga berdistribusi eksponensial, pada M/M/c distribusi W lebih kompleks. Hal ini terjadi karena laju keluar saat sibuk (c*mu) berbeda dengan laju layanan individu (mu). Terdapat rumus tertutup eksplisit berbentuk kombinasi dua fungsi eksponensial (bila c*mu - lambda != mu). Dalam praktik SLA, indikator layanan hampir selalu diukur pada W_q sebelum layanan dimulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata tetap $E[W] = W_q + 1/\mu$; untuk $c \ge 2$ dan $c\mu - \lambda \ne \mu$, $P(W \gt t)$ memuat suku $e^{-\mu t}$ dan $e^{-(c\mu - \lambda)t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: (1) gunakan rumus W_q untuk SLA waktu antre; (2) gunakan E[W] untuk estimasi durasi kunjungan total; (3) gunakan simulasi jika dibutuhkan persentil tepat waktu total dengan waktu layanan non-eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada klinik dengan 3 dokter, pasien biasanya menanyakan waktu tunggu dipanggil (W_q), sedangkan manajemen parkir memperhatikan rata-rata durasi total W. Latihan: jelaskan mengapa rumus eksponensial sederhana exp(-(c<em>mu - lambda)</em>t) tidak tepat dipakai untuk P(W &gt; t).</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh rumus tertutup konvolusi P(W &gt; t) tidak dijadikan fokus utama agar buku tetap berorientasi pada W_q dan keputusan biaya.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi batas antara analisis SLA antrean dan pemodelan simulasi Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus P(W &gt; t) = exp(-mu<em>(1 - rho)</em>t) milik M/M/1 pada sistem M/M/c.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari efek pembulatan dan bias overstaffing</h3></summary>
  <p><strong>Catatan:</strong> Membahas konsekuensi diskretitas jumlah pelayan c terhadap pencapaian SLA yang sering melampaui target. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas konsekuensi diskretitas jumlah pelayan c terhadap pencapaian SLA yang sering melampaui target. [S2]</p>
  <h4>Poin bahasan</h4><p>Karena c hanya dapat berupa bilangan bulat, loncatan dari c ke c+1 sering membuat SLA melonjak drastis. Misalnya, c = 5 menghasilkan SL = 86,8% (sedikit di bawah 90%), sementara c = 6 menghasilkan SL = 97,6%. Selisih 7,6 poin persentase di atas target merupakan ruang pengaman alami namun berbiaya tetap. Pengelola dapat mempertimbangkan staf paruh waktu atau tugas belakang (back-office) untuk memanfaatkan kapasitas lebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan layanan akibat diskretitas: $\Delta SL = SL(c^*) - \alpha \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tampilkan SL untuk c<em> - 1 dan c</em>; (2) hitung biaya tambahan c_s untuk berpindah dari c<em> - 1 ke c</em>; (3) diskusikan dengan manajemen apakah melonggarkan SLA sedikit jauh lebih ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus loket bandara (cs = Rp50.000/jam), berpindah dari c = 5 (SL 86,8%) ke c = 6 (SL 97,6%) menambah biaya tetap Rp50.000/jam demi kenaikan 10,8 poin persen SLA. Latihan: hitung biaya tambahan bila c dinaikkan ke 7.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan staf paruh waktu lintas jam puncak dibahas lebih operasional pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju analisis optimasi biaya pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menilai hasil c* yang melampaui target SLA secara besar sebagai pemborosan murni tanpa menyadari sifat diskret c.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Biaya Menunggu dan Biaya Pelayanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fungsi biaya total per satuan waktu TC(c) yang menyeimbangkan biaya kapasitas pelayan terhadap biaya menunggu pelanggan.</p>
  <details>
  <summary><h3>A. Struktur fungsi biaya total TC(c) berbasis L dan Lq</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dua varian standar fungsi biaya total dalam riset operasi dan menjelaskan kapan masing-masing digunakan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dua varian standar fungsi biaya total dalam riset operasi dan menjelaskan kapan masing-masing digunakan. [S2]</p>
  <h4>Poin bahasan</h4><p>Biaya pelayanan per satuan waktu bersifat linear terhadap jumlah pelayan: c * c_s. Biaya menunggu per satuan waktu bersifat proporsional terhadap rata-rata pelanggan: c_w <em> L atau c_w </em> L_q. Varian c_w * L dipakai jika waktu selama dilayani juga menimbulkan biaya peluang bagi pelanggan/sistem. Varian c_w * L_q dipakai jika biaya hanya timbul selama menunggu dalam antrean.</p>
  <h4>Definisi &amp; notasi</h4><p>$TC_L(c) = c\,c_s + c_w\,L(c)$ dan $TC_{L_q}(c) = c\,c_s + c_w\,L_q(c)$. Hubungan keduanya: $TC_L(c) - TC_{L_q}(c) = c_w\,a$ (konstan terhadap $c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan biaya: (1) pastikan c_s dan c_w menggunakan satuan mata uang dan waktu yang sama; (2) pilih varian L atau L_q sesuai konteks bisnis; (3) perhatikan bahwa keduanya menghasilkan c optimal yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20/jam, mu = 6/jam, c_s = 40/jam, c_w = 25/jam: selisih TC_L - TC_Lq selalu tetap 25 <em> (20/6) = 83,33/jam untuk setiap c. Latihan: buktikan secara aljabar mengapa c</em> yang meminimalkan TC_L selalu sama dengan c* yang meminimalkan TC_Lq.</p>
  <h4>Batas Cakupan</h4><p>Model dasar mengasumsikan biaya pelayan linear tanpa biaya tetap pembukaan loket atau penalti lembur bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi metode pencarian c* optimal pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan c_s per hari sementara c_w per jam dalam satu rumus TC(c).</p>
  </details>
  <details>
  <summary><h3>B. Menaksir biaya pelayanan per pelayan (cs)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen riil yang membentuk tarif biaya pelayanan c_s per jam agar estimasi realistis. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan komponen riil yang membentuk tarif biaya pelayanan c_s per jam agar estimasi realistis. [S2]</p>
  <h4>Poin bahasan</h4><p>Biaya tenaga kerja meliputi gaji pokok, tunjangan, lembur, dan biaya pelatihan. Biaya ruang kerja dan peralatan mencakup sewa loket, komputer, lisensi perangkat lunak, dan listrik. Biaya overhead langsung yang bertambah setiap kali satu pelayan diaktifkan juga dimasukkan. Nilai c_s harus dinyatakan pada basis jam aktif layanan agar sebanding dengan c_w.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_s = c_{\text{tenaga kerja}} + c_{\text{peralatan}} + c_{\text{overhead variabel}}$ (satuan: Rp/pelayan/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi c_s: (1) hitung total biaya bulanan satu posisi pelayan; (2) bagi dengan jumlah jam kerja produktif efektif per bulan; (3) tambahkan biaya peralatan/lisensi per jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gaji dan tunjangan satu kasir Rp4.800.000/bulan untuk 160 jam kerja (Rp30.000/jam) dan biaya POS/overhead Rp5.000/jam, maka c_s = Rp35.000/jam. Latihan: hitung c_s per jam untuk agen pusat panggilan dengan gaji Rp6.400.000/bulan dan overhead Rp10.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Biaya tetap gedung yang tidak berubah saat c bertambah atau berkurang sebaiknya tidak dimasukkan ke c_s agar tidak menggeser pilihan marjinal.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada kasus kasir swalayan Bab 16 dan loket bandara Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan hanya gaji pokok per jam tanpa memperhitungkan tunjangan dan biaya perangkat pendukung.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir biaya menunggu pelanggan (cw)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode penaksiran biaya tunggu c_w baik untuk pelanggan internal (karyawan/mesin) maupun pelanggan eksternal. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode penaksiran biaya tunggu c_w baik untuk pelanggan internal (karyawan/mesin) maupun pelanggan eksternal. [S2]</p>
  <h4>Poin bahasan</h4><p>Untuk pelanggan internal (misal mekanik menunggu suku cadang), c_w relatif mudah diukur dari upah dan kehilangan produksi. Untuk pelanggan eksternal, c_w mencerminkan risiko batal beli, kehilangan loyalitas, atau kompensasi keluhan. Estimasi c_w sering kali memiliki ketidakpastian tinggi sehingga wajib diuji sensitivitasnya. Pendekatan alternatif adalah menentukan rentang nilai implisit c_w dari kebijakan SLA manajemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya kritis: $r = c_s / c_w$. Hanya rasio $r$ yang menentukan lokasi titik optimum $c^*$, bukan skala mata uangnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penaksiran: (1) identifikasi jenis pelanggan (internal/eksternal); (2) estimasi nilai ekonomi waktu atau peluang kehilangan pelanggan per jam tunggu; (3) lakukan analisis rentang bawah-tengah-atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah toko memperkirakan nilai waktu tunggu pelanggan setara Rp20.000/jam dan biaya kasir Rp35.000/jam, maka rasio r = 1,75. Latihan: hitung nilai rasio r untuk kasus c_s = Rp50.000/jam dan c_w = Rp30.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas survei ekonometrika WTP (willingness to pay) secara mendalam; berfokus pada penggunaan praktis rasio c_s/c_w.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan analisis sensitivitas biaya pada Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan c_w sepenuhnya (menetapkan c_w = 0) yang otomatis mendorong keputusan salah berupa pengurangan staf ke c_min.</p>
  </details>
  <details>
  <summary><h3>D. Kurva biaya berbentuk U (convexity terhadap c)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi antara biaya pelayanan yang naik linear dan biaya menunggu yang turun tajam secara cembung. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan interaksi antara biaya pelayanan yang naik linear dan biaya menunggu yang turun tajam secara cembung. [S2]</p>
  <h4>Poin bahasan</h4><p>Saat c bertambah dari c_min, biaya menunggu turun drastis sehingga menarik turun TC(c). Pada suatu titik c*, penurunan biaya menunggu tepat mulai lebih kecil dari tambahan biaya satu pelayan c_s. Setelah c*, biaya pelayanan mendominasi sehingga TC(c) terus naik mendekati garis linear. Bentuk U ini menjamin keberadaan titik minimum global tunggal (atau dua nilai berurutan yang sama murah).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat selisih pertama: $\Delta L_q(c) = L_q(c) - L_q(c+1)$ bersifat positif dan menurun monoton terhadap $c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah visualisasi: (1) tabulasikan c<em>c_s, c_w</em>L, dan TC(c) untuk c = c_min sampai c_min + 4; (2) amati penurunan c_w*L yang mengecil; (3) tandai titik dasar kurva TC(c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20/jam, mu = 6/jam, c_s = 40, c_w = 25: TC_L(4) = 325,55; TC_L(5) = 299,67 (minimum!); TC_L(6) = 327,97; TC_L(7) = 364,73. Latihan: buat tabel serupa untuk c = 4 sampai 8 bila c_w naik menjadi 50/jam.</p>
  <h4>Batas Cakupan</h4><p>Kecekungan penuh mengasumsikan biaya c_s bersifat konstan untuk setiap tambahan pelayan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teorema syarat optimum marjinal pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Berhenti mengevaluasi biaya setelah menemukan satu kenaikan kecil tanpa memastikan bahwa kenaikan tersebut sudah melewati c_min.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan biaya implisit dari keputusan SLA</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan keputusan SLA untuk menyingkap rentang nilai c_w yang secara implisit diterima oleh manajemen. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan keputusan SLA untuk menyingkap rentang nilai c_w yang secara implisit diterima oleh manajemen. [S2]</p>
  <h4>Poin bahasan</h4><p>Jika c_w sulit diukur langsung, manajemen sering memilih c* berdasarkan SLA yang terasa wajar. Dari syarat optimalitas TC(c<em>) &lt;= TC(c</em>-1) dan TC(c<em>) &lt;= TC(c</em>+1), dapat dihitung batas bawah dan atas c_w. Rentang ini membantu menilai apakah kebijakan SLA konsisten dengan nilai bisnis sebenarnya. Pendekatan ini juga berguna saat membandingkan dua cabang layanan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{c_s}{L_q(c^*-1) - L_q(c^*)} \le c_w \le \frac{c_s}{L_q(c^*) - L_q(c^*+1)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) tentukan c<em> dari SLA; (2) hitung penurunan L_q sebelum dan sesudah c</em>; (3) bagi c_s dengan masing-masing selisih untuk mendapatkan interval c_w implisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20, mu = 6, c_s = 40: memilih c<em> = 5 menyiratkan c_w berada antara 40/(3,2886 - 0,6533) = 15,18 dan 40/(0,6533 - 0,1853) = 85,47 per jam. Latihan: hitung interval c_w implisit jika manajemen memilih c</em> = 6.</p>
  <h4>Batas Cakupan</h4><p>Interval implisit tidak berlaku jika c<em> = c_min (karena tidak ada c</em>-1 yang stabil).</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang SLA (Bab 9) dan sudut pandang biaya (Bab 10-11).</p>
  <h4>Kesalahan umum</h4><p>Menilai keputusan SLA terlalu mahal atau terlalu murah tanpa memeriksa rentang c_w yang disiratkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Jumlah Pelayan Paling Murah dan Analisis Marjinal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema syarat optimalitas marjinal untuk menentukan c* paling ekonomis tanpa harus menghitung terlalu banyak nilai c.</p>
  <details>
  <summary><h3>A. Syarat optimalitas marjinal untuk TC(c)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan ketidaksamaan selisih biaya marjinal yang menentukan titik minimum global c*. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan ketidaksamaan selisih biaya marjinal yang menentukan titik minimum global c*. [S2]</p>
  <h4>Poin bahasan</h4><p>Titik optimum c<em> tercapai tepat ketika biaya total pada c</em> tidak lebih mahal dari tetangga kiri maupun kanannya. Mengurangi pelayan dari c<em> ke c</em>-1 menghemat c_s tetapi menambah biaya tunggu c_w <em> (L_q(c</em>-1) - L_q(c*)). Menambah pelayan dari c<em> ke c</em>+1 menambah c_s tetapi hanya menghemat c_w <em> (L_q(c</em>) - L_q(c*+1)). Aturan ini memanfaatkan kecembungan fungsi TC(c) sehingga pencarian dapat berhenti segera setelah syarat terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_q(c^*) - L_q(c^*+1) \le \frac{c_s}{c_w} \le L_q(c^*-1) - L_q(c^*)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencarian cepat: (1) hitung rasio r = c_s/c_w; (2) mulai dari c = c_min; (3) hitung penghematan marjinal Delta_L_q(c) = L_q(c) - L_q(c+1); (4) berhenti pada c pertama yang memenuhi Delta_L_q(c) &lt;= r.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20/jam, mu = 6/jam, c_s = 40, c_w = 25: r = 40/25 = 1,60. Untuk c = 4 ke 5, Delta_L_q = 3,2886 - 0,6533 = 2,6353 &gt; 1,60 (tambah pelayan!). Untuk c = 5 ke 6, Delta_L_q = 0,6533 - 0,1853 = 0,4680 &lt;= 1,60 (berhenti di c<em> = 5!). Latihan: cari c</em> bila c_w naik menjadi 90/jam.</p>
  <h4>Batas Cakupan</h4><p>Aturan berhenti ini mensyaratkan c_s dan c_w konstan terhadap c.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva biaya berbentuk U dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan L_q(c) &lt;= c_s/c_w secara langsung alih-alih selisih L_q(c) - L_q(c+1).</p>
  </details>
  <details>
  <summary><h3>B. Kasus dua nilai optimum berurutan (tie-breaking)</h3></summary>
  <p><strong>Catatan:</strong> Menangani situasi ketika rasio biaya c_s/c_w tepat sama dengan selisih L_q(c) - L_q(c+1). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani situasi ketika rasio biaya c_s/c_w tepat sama dengan selisih L_q(c) - L_q(c+1). [S2]</p>
  <h4>Poin bahasan</h4><p>Jika Delta_L_q(c) tepat sama dengan r, maka TC(c) = TC(c+1). Secara matematis kedua nilai sama-sama optimal dalam kriteria biaya rata-rata. Secara operasional, memilih c+1 biasanya lebih disukai karena memberi margin keselamatan terhadap lonjakan beban. Faktor keandalan (bila 1 pelayan absen) juga condong mendukung c+1.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila $L_q(c) - L_q(c+1) = \frac{c_s}{c_w}$, maka $TC(c) = TC(c+1)$ (optimal ganda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemutusan seri: (1) periksa selisih SLA dan utilisasi antara c dan c+1; (2) periksa ketahanan bila 1 pelayan berhenti sementara; (3) pilih c+1 bila margin risiko di c terlalu tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20, mu = 6, jika c_s = 40 dan c_w = 40/2,6353 = 15,1785, maka TC(4) = TC(5). Namun c = 5 memberi rho = 0,667 dibandingkan rho = 0,833 pada c = 4. Latihan: sebutkan satu alasan finansial memilih c = 4 pada kondisi seri jika kas sangat ketat.</p>
  <h4>Batas Cakupan</h4><p>Dalam praktik jarang terjadi kesamaan angka eksak karena pembulatan, tetapi sering terjadi selisih biaya di bawah 1%.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan keputusan biaya murni dengan pertimbangan keandalan pada Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil seri sebagai kesalahan perhitungan rumus.</p>
  </details>
  <details>
  <summary><h3>C. Aturan batas bawah c* = c_min</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi ketika menambah pelayan di atas c_min justru langsung menaikkan biaya total. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi ketika menambah pelayan di atas c_min justru langsung menaikkan biaya total. [S2]</p>
  <h4>Poin bahasan</h4><p>Jika biaya pelayan sangat mahal relatif terhadap biaya tunggu (r = c_s/c_w sangat besar), c_min bisa langsung optimal. Secara formal, ini terjadi bila Delta_L_q(c_min) &lt;= r. Meski optimal secara biaya murni, c_min bisa menghasilkan waktu tunggu yang tidak dapat diterima secara SLA. Oleh karena itu, pemeriksaan kendala SLA tetap wajib berdampingan dengan optimasi biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi $c^* = c_{\min}$: $L_q(c_{\min}) - L_q(c_{\min} + 1) \le \frac{c_s}{c_w}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) uji Delta_L_q(c_min) terhadap r; (2) bila c* = c_min, hitung rho dan W_q; (3) pastikan tidak melanggar batas SLA maksimum manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 32/jam, mu = 10/jam (c_min = 4): Delta_L_q(4) = 2,3857 - 0,5130 = 1,8727. Jika c_s = 35 dan c_w = 20 (r = 1,75 &lt; 1,8727), maka c<em> = 5. Namun bila c_s = 40 dan c_w = 20 (r = 2,00 &gt; 1,8727), maka c</em> = 4. Latihan: cek W_q dan C(4, 3,2) untuk keputusan c* = 4 tersebut.</p>
  <h4>Batas Cakupan</h4><p>Model tidak memasukkan penalti kehilangan reputasi jangka panjang bila antrean terlalu lama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sensitivitas c* terhadap perubahan kecil pada c_s.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi SLA hanya karena c_min memiliki biaya total terendah.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi biaya dengan kendala SLA dan kapasitas fisik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan minimasi biaya total TC(c) dengan batas minimum SLA dan batas maksimum ruang loket. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan minimasi biaya total TC(c) dengan batas minimum SLA dan batas maksimum ruang loket. [S2]</p>
  <h4>Poin bahasan</h4><p>Dalam dunia nyata, jumlah loket sering dibatasi oleh c &lt;= c_max (misal jumlah meja atau ruang bangunan). Sebaliknya, kontrak SLA memaksa c &gt;= c_SLA agar P(W_q &lt;= t_0) &gt;= alpha. Himpunan solusi layak menjadi irisan [max(c_min, c_SLA), c_max]. Jika himpunan kosong, manajemen perlu menambah meja, mempercepat layanan mu, atau melonggarkan SLA.</p>
  <h4>Definisi &amp; notasi</h4><p>Model berkendala: $\min_c TC(c)$ dengan syarat $\max(c_{\min}, c_{\text{SLA}}) \le c \le c_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) hitung c_min; (2) hitung c_SLA dari Bab 9C; (3) tentukan batas bawah c_bawah = max(c_min, c_SLA); (4) cek apakah c_bawah &lt;= c_max; (5) cari c* optimal di rentang [c_bawah, c_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket bandara (lambda = 45, mu = 12, c_s = 50, c_w = 30): TC_L minimum di c = 5 (404,06/jam), tetapi SLA 95% &lt;= 5 menit menuntut c_SLA = 6 (423,87/jam). Jika tersedia 8 loket, keputusan layak terbaik adalah c* = 6. Latihan: tentukan keputusan terbaik bila c_max = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya investasi pembangunan loket baru (capex) secara multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 2, Bab 9, dan Bab 10 menjadi satu kerangka keputusan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memilih c* tanpa memeriksa batas fisik jumlah loket atau kontrak SLA.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi biaya untuk c tetap vs. peningkatan kecepatan mu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi menambah satu pelayan baru (c+1) terhadap strategi melatih/mengotomasi pelayan agar mu naik. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan strategi menambah satu pelayan baru (c+1) terhadap strategi melatih/mengotomasi pelayan agar mu naik. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Alternatif dari menambah jumlah pelayan c adalah menaikkan kecepatan pelayanan mu per pelayan. Peningkatan mu menurunkan beban a = lambda/mu sekaligus menurunkan utilisasi rho. Perbandingan dilakukan dengan menghitung TC(c+1, mu) terhadap TC(c, mu_baru) termasuk biaya investasi otomasi. Terkadang peningkatan kecil mu sebesar 10-15% lebih murah daripada menambah satu posisi staf penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pilihan: pilih percepatan layanan jika $TC(c, \mu_{\text{baru}}) + c_{\text{alat}} \lt TC(c+1, \mu)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung TC optimal saat ini di c*+1; (2) hitung ulang a, P_0, C, L_q, dan TC di c dengan mu_baru; (3) tambahkan biaya alat/pelatihan per jam; (4) bandingkan selisih biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20/jam, mu = 6/jam, c = 4 (TC_L = 325,55) vs. c = 5 (TC_L = 299,67): bila otomasi meningkatkan mu menjadi 7,5/jam dengan biaya tambahan 10/jam pada c = 4, maka a turun ke 2,667 dan biaya turun tajam. Latihan: hitung penghematan bulanan (200 jam operasi) dari skenario tersebut.</p>
  <h4>Batas Cakupan</h4><p>Biaya investasi awal diasumsikan telah diamortisasi ke tarif per jam yang sebanding.</p>
  <h4>Keterkaitan</h4><p>Memberikan opsi rekayasa proses sebelum memutuskan penambahan staf di Bab 17-19.</p>
  <h4>Kesalahan umum</h4><p>Hanya memvariasikan c tanpa mempertimbangkan apakah waktu layanan mu dapat dipersingkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Perbandingan Jumlah Pelayan dan Ukuran Staf</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyusun tabel komparatif multi-kolom untuk berbagai nilai c sebagai dokumen pendukung keputusan manajemen.</p>
  <details>
  <summary><h3>A. Struktur standar tabel perbandingan M/M/c</h3></summary>
  <p><strong>Catatan:</strong> Merancang tata letak tabel yang memuat seluruh metrik kunci mulai dari utilisasi hingga biaya total untuk setiap kandidat c. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak tabel yang memuat seluruh metrik kunci mulai dari utilisasi hingga biaya total untuk setiap kandidat c. [S2]</p>
  <h4>Poin bahasan</h4><p>Kolom wajib meliputi c, utilisasi rho, P_0, Erlang-C C(c, a), L_q, L, W_q (menit), W (menit), dan SLA. Kolom finansial mencakup biaya pelayan c<em>c_s, biaya tunggu c_w</em>L, dan biaya total TC(c). Baris dimulai dari c_min dan berlanjut hingga minimal 1 atau 2 langkah melewati c* agar titik U terlihat jelas. Tabel membantu pembaca non-teknis melihat trade-off secara langsung dalam satu halaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang baris tabel: $c \in \{c_{\min}, c_{\min}+1, \dots, c^*+2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) pastikan c_min benar; (2) isi seluruh metrik kinerja untuk setiap baris; (3) hitung kolom biaya; (4) soroti baris c<em>_biaya dan c</em>_SLA.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 20/jam, mu = 6/jam, c_s = 40, c_w = 25: tabel memuat baris c = 4 sampai c = 8 dengan TC_L berturut-turut 325,55; 299,67; 327,97; 364,73; dan 403,75. Latihan: susun tabel lengkap untuk lambda = 18/jam, mu = 5/jam (c = 4 sampai 7).</p>
  <h4>Batas Cakupan</h4><p>Tabel sebaiknya tidak memuat terlalu banyak baris melewati rho &lt; 0,35 kecuali memang dibutuhkan untuk analisis cadangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi format pelaporan baku pada studi kasus Bab 16, 18, dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan tabel hanya untuk c = c<em> tanpa menyertakan pembanding c</em>-1 dan c*+1.</p>
  </details>
  <details>
  <summary><h3>B. Aturan pembulatan dan presisi angka dalam tabel</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar jumlah angka desimal yang konsisten agar tidak terjadi salah tafsir akibat pembulatan terlalu dini. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar jumlah angka desimal yang konsisten agar tidak terjadi salah tafsir akibat pembulatan terlalu dini. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Nilai antara selama perhitungan (a, u_n, P_0) sebaiknya disimpan pada presisi penuh (minimal 6 digit). Tampilan tabel akhir dapat membulatkan rho dan C ke 4 desimal (atau 2 desimal persen). Nilai L_q dan L ditampilkan 2-4 desimal; W_q dan W ditampilkan 2 desimal dalam menit. Nilai biaya total TC(c) dibulatkan ke 2 desimal atau satuan rupiah terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih cek silang akibat pembulatan tampilan: $|L - (L_q + a)| \le 0,002$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit presisi: (1) lakukan perhitungan penuh di Excel atau Python tanpa fungsi ROUND pada sel antara; (2) terapkan format tampilan desimal hanya pada tabel laporan; (3) cantumkan catatan pembulatan di bawah tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada a = 20/6, memakai 3,33 alih-alih 3,333333 dapat menggeser nilai L_q di c = 4 dari 3,2886 menjadi sekitar 3,21. Latihan: bandingkan galat relatif pada P_0 ketika a = 10/3 dibulatkan menjadi 3,33 vs. presisi penuh.</p>
  <h4>Batas Cakupan</h4><p>Standar ini khusus untuk laporan tabel buku dan kertas kerja rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan akumulasi numerik yang telah disorot pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan setiap langkah antara menjadi 2 angka desimal sebelum masuk ke rumus Erlang-C.</p>
  </details>
  <details>
  <summary><h3>C. Otomasi tabel M/M/c dengan spreadsheet atau Python</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur kerja terstruktur untuk membangun kalkulator tabel M/M/c yang bebas error dan dapat dipakai ulang. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan alur kerja terstruktur untuk membangun kalkulator tabel M/M/c yang bebas error dan dapat dipakai ulang. [S3]</p>
  <h4>Poin bahasan</h4><p>Fungsi Python menggunakan math.factorial atau rekursi stabil sehingga mudah dieksekusi untuk c hingga ratusan. Di spreadsheet, kolom bantu u_n menghindari batas rekursi dan memudahkan audit visual. Pemeriksaan assert rho &lt; 1 wajib ditanamkan di awal fungsi agar baris tak stabil langsung ditandai. Output tabel dapat diekspor langsung menjadi lampiran laporan operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Pseudokode inti: <code>if rho &gt;= 1: return 'TAK STABIL'</code>; selain itu hitung <code>p0</code>, <code>ec = tail <em> p0</code>, <code>lq = ec </em> rho / (1 - rho)</code>, <code>wq = lq / lam</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembangunan kalkulator: (1) siapkan sel input lambda, mu, c_s, c_w, t_0; (2) buat baris kandidat c; (3) hitung P_0 dan Erlang-C memakai rekursi Erlang-B; (4) tambahkan baris penanda otomatis MINIMUM TC.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi <code>mmc(lam, mu, c)</code> pada Python langsung menghasilkan seluruh tabel kasus bandara c = 4 sampai 8 dalam hitungan milidetik. Latihan: tambahkan kolom P(W_q &gt; 5 menit) pada templat spreadsheet Anda.</p>
  <h4>Batas Cakupan</h4><p>Buku 31 berfokus pada rumus analitik; otomasi simulasi peristiwa diskret dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Mendukung latihan terapan multi-shift pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus manual per baris sehingga lupa mengunci referensi absolut ($B$1) untuk lambda dan mu.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi grafik trade-off dan titik siku</h3></summary>
  <p><strong>Catatan:</strong> Merancang grafik pendamping tabel yang menyoroti titik siku W_q dan lembah biaya total TC(c). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang grafik pendamping tabel yang menyoroti titik siku W_q dan lembah biaya total TC(c). [S2]</p>
  <h4>Poin bahasan</h4><p>Grafik pertama memplot c pada sumbu datar terhadap c<em>c_s, c_w</em>L, dan TC(c) untuk memperlihatkan bentuk U. Grafik kedua memplot utilisasi rho atau c terhadap W_q (menit) untuk menonjolkan kelengkungan tajam. Beri label nilai langsung pada titik c* agar pembaca langsung menangkap rekomendasi. Hindari menggabungkan metrik berskala sangat berbeda pada satu sumbu vertikal tanpa sumbu sekunder yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua panel rekomendasi: Panel Biaya <code>(c, TC)</code> dan Panel Layanan <code>(c, W_q, SL)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan grafik: (1) gunakan rentang c yang sama persis dengan tabel; (2) tambahkan garis putus-putus vertikal pada c* dan garis horizontal pada target SLA; (3) pastikan judul menyertakan nilai lambda dan mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus kasir swalayan (lambda = 32, mu = 10): grafik memperlihatkan TC turun sedikit dari 251,71 (c=4) ke 249,26 (c=5), lalu menanjak ke 276,91 (c=6), sementara W_q anjlok dari 4,47 menit ke 0,96 menit. Latihan: rancang label sumbu dan legenda untuk grafik bandara.</p>
  <h4>Batas Cakupan</h4><p>Grafik berfungsi melengkapi tabel angka, bukan menggantikan tabel eksak.</p>
  <h4>Keterkaitan</h4><p>Membantu komunikasi keputusan kepada manajemen puncak pada Bab 18-19.</p>
  <h4>Kesalahan umum</h4><p>Memotong sumbu Y bukan dari nol pada grafik batang biaya sehingga memperbesar perbedaan semu antar-c.</p>
  </details>
  <details>
  <summary><h3>E. Tabel ukuran staf cepat berbasis beban Erlang (a)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel acuan cepat jumlah staf c yang dibutuhkan untuk berbagai beban a pada target SLA standar. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel acuan cepat jumlah staf c yang dibutuhkan untuk berbagai beban a pada target SLA standar. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Dalam operasi harian, penyelia sering membutuhkan tabel acuan (look-up table) dari beban a ke staf c. Tabel ini dihitung terlebih dahulu dengan mengasumsikan nilai mu tertentu dan target SLA baku (misal 80% &lt;= 20 detik). Dengan melihat beban a, penyelia tidak perlu menjalankan rumus Erlang-C setiap jam. Aturan praktis (square-root staffing) c ≈ a + beta * sqrt(a) juga sering digunakan sebagai estimasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi akar kuadrat (Halfin-Whitt): $c \approx a + \beta \sqrt{a}$ dengan $\beta \gt 0$ bergantung pada target SLA (sering $\beta \in [0,5; 2,0]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuatan tabel acuan: (1) tetapkan mu dan target SLA; (2) buat deret nilai a dari 1 hingga 20; (3) cari c minimum per baris; (4) verifikasi dengan aproksimasi akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 4,0 Erlang dan mu = 10/jam, c = 5 memberi beta = 0,5 dan c = 6 memberi beta = 1,0. Latihan: hitung aproksimasi c dengan beta = 1,0 untuk beban a = 16 Erlang.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi akar kuadrat tidak menggantikan verifikasi eksak Erlang-C terutama untuk nilai a kecil (a &lt; 5).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penjadwalan shift berulang pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel acuan yang dihitung untuk mu = 12/jam pada layanan dengan mu = 6/jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Model Banyak Pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit enam kesalahan analitik dan konseptual yang paling sering terjadi saat menerapkan model M/M/c di dunia akademik maupun praktik.</p>
  <details>
  <summary><h3>A. Menggunakan rumus M/M/1 dengan mu diganti c*mu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menggabungkan c pelayan menjadi satu pelayan cepat c*mu menghasilkan angka bias pada P_0, L_q, W_q, dan W. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa menggabungkan c pelayan menjadi satu pelayan cepat c*mu menghasilkan angka bias pada P_0, L_q, W_q, dan W. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan keliru ini sering dilakukan karena ingin menghindari perhitungan P_0 dan Erlang-C. Sistem M/M/c memiliki laju layanan bergantung keadaan (n<em>mu untuk n &lt; c), sedangkan M/M/1 cepat selalu melayani pada c</em>mu. Akibatnya, nilai W pada M/M/c selalu lebih besar daripada M/M/1 cepat karena waktu pelayanan individu tetap 1/mu (bukan 1/(c*mu)). Sementara itu pada W_q, M/M/c justru lebih kecil karena C(c, a) &lt; rho.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda nyata: $W_{M/M/c} = W_{q, M/M/c} + \frac{1}{\mu} \ne W_{q, M/M/1} + \frac{1}{c\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: (1) pastikan apakah sistem fisik benar-benar 1 mesin supercepat atau c pelayan paralel; (2) bila c &gt;= 2 pelayan paralel, wajib gunakan rumus Erlang-C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 16, mu = 10, c = 2 (total kapasitas 20): M/M/1 cepat memberi W = 15,00 menit, sedangkan M/M/2 sebenarnya memberi W = 16,67 menit. Latihan: hitung selisih persen kesalahan jika W dihitung pakai M/M/1 cepat.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem dengan rho sangat mendekati 1, aproksimasi W_q dengan M/M/1 cepat semakin dekat, tetapi untuk W tetap meleset sebesar (c-1)/(c*mu).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pembuktian perbandingan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dua kasir biasa sama persis kinerjanya dengan satu kasir berkecepatan dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Salah memasukkan batas atas penjumlahan P0</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jebakan klasik menghitung suku n = c dua kali saat menjumlahkan penyebut P_0. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jebakan klasik menghitung suku n = c dua kali saat menjumlahkan penyebut P_0. [S1]</p>
  <h4>Poin bahasan</h4><p>Penjumlahan diskret berhenti tepat pada n = c - 1, sedangkan suku ekor mewakili n = c sampai tak hingga. Bila penjumlahan diskret keliru dijalankan hingga n = c, nilai penyebut membengkak dan P_0 menjadi terlalu kecil. Akibat lanjutannya, nilai C(c, a), L_q, dan W_q ikut bias ke bawah (optimistis palsu). Selalu lakukan uji cek cepat c = 1 (harus menghasilkan P_0 = 1 - rho) pada skrip atau lembar kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek wajib: pada $c = 1$, $\sum_{n=0}^{0} \frac{a^n}{n!} + \frac{a^1}{1!(1 - a)} = 1 + \frac{a}{1 - a} = \frac{1}{1 - a} \implies P_0 = 1 - a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi kode: (1) uji fungsi P_0 pada c = 1, a = 0,8 (harus 0,20000); (2) uji jumlah total probabilitas sum(P_0..P_M) untuk M besar (harus mendekati 1,00000).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 6, mu = 4, c = 2 (a = 1,5, rho = 0,75): benar = 1/(1 + 1,5 + 4,5) = 0,14286; salah (n=2 ikut dua kali) = 1/(1 + 1,5 + 1,125 + 4,5) = 0,12308. Latihan: hitung dampak kesalahan tersebut terhadap nilai C(2, 1,5).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan ini merupakan sumber bug paling sering pada implementasi spreadsheet dan Python mahasiswa.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan rumus baku Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>range(c + 1)</code> alih-alih <code>range(c)</code> dalam perulangan Python penjumlahan parsial P_0.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan ketidakstabilan pada nilai c = a bulat</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah bahwa c = lambda/mu sudah cukup apabila beban rata-rata tepat sama dengan kapasitas. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan salah kaprah bahwa c = lambda/mu sudah cukup apabila beban rata-rata tepat sama dengan kapasitas. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pada antrean deterministik tanpa variasi acak, c = a tidak menumpuk. Pada antrean stokastik M/M/c, variasi acak membuat antrean meledak tak terbatas pada rho = 1. Sistem tetap membutuhkan kapasitas lebih besar ketat (c &gt; a) agar memiliki distribusi stasioner. Mengabaikan ini menghasilkan pembagian dengan nol di penyebut (1 - rho).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tegas: $\rho = \frac{a}{c} \lt 1$ (ketat), bukan $\rho \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) selalu hitung c_min = floor(a) + 1; (2) periksa apakah (c*mu - lambda) &gt; 0; (3) jika sama dengan 0, tambahkan minimal 1 pelayan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lambda = 30/jam dan mu = 10/jam (a = 3,0), memilih c = 3 menyebabkan rho = 1,0 dan sistem tidak stabil; wajib minimal c = 4 (rho = 0,75). Latihan: tentukan c_min untuk lambda = 48/jam dan mu = 12/jam.</p>
  <h4>Batas Cakupan</h4><p>Jika kapasitas benar-benar terkunci pada c = 3, sistem tidak bisa dianalisis secara stasioner; gunakan simulasi transien pada Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang syarat ketat dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus pembulatan ceil(a) pada a bilangan bulat lalu melanjutkan perhitungan.</p>
  </details>
  <details>
  <summary><h3>D. Mencampur satuan waktu laju, SLA, dan biaya</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan operasional akibat perbedaan satuan jam, menit, dan detik di antara lambda, mu, t_0, c_s, dan c_w. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan operasional akibat perbedaan satuan jam, menit, dan detik di antara lambda, mu, t_0, c_s, dan c_w. [S2]</p>
  <h4>Poin bahasan</h4><p>Laju lambda sering dicatat per jam sementara waktu layanan E[S] dalam menit dan SLA dalam detik. Biaya pelayan c_s sering dihitung per shift atau per hari, sedangkan biaya tunggu c_w per jam. Satu satuan yang tidak seragam saja dapat membuat nilai optimal c* meleset jauh. Standarisasi seluruh variabel ke satuan dasar jam (atau menit) sejak baris pertama kertas kerja mencegah kesalahan ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konversi baku: $1\text{ jam} = 60\text{ menit} = 3600\text{ detik}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit satuan: (1) buat kolom satuan eksplisit di sebelah setiap parameter input; (2) konversi semuanya ke jam sebelum masuk ke rumus; (3) konversi balik hanya hasil akhir W_q dan t_p ke menit atau detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika SLA adalah 20 detik, maka dalam satuan jam t_0 = 20/3600 = 0,00556 jam. Memasukkan t_0 = 20 ke eksponen -(c<em>mu - lambda)</em>t akan menghasilkan peluang mendekati nol palsu. Latihan: konversi lambda = 2/menit, E[S] = 150 detik, t_0 = 30 detik ke satuan jam.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan satuan bersifat manual karena rumus matematika murni tidak mengecek label unit.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan seluruh perhitungan latihan Bab 15-16 dan studi kasus Bab 18-19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung c<em>c_s dalam rupiah/hari lalu menjumlahkannya dengan c_w</em>L dalam rupiah/jam.</p>
  </details>
  <details>
  <summary><h3>E. Menganggap kondisi tunak berlaku pada lonjakan singkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan asumsi steady-state saat laju kedatangan berubah cepat per jam (misal jam makan siang). [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan asumsi steady-state saat laju kedatangan berubah cepat per jam (misal jam makan siang). [S3]</p>
  <h4>Poin bahasan</h4><p>Rumus M/M/c menggambarkan keseimbangan jangka panjang ketika lambda dan mu konstan terus-menerus. Jika lonjakan puncak hanya berlangsung 30 menit, antrean nyata belum tentu sempat mencapai level steady-state (lebih rendah dari prediksi). Sebaliknya, sisa antrean dari jam puncak dapat terus terbawa ke jam berikutnya meskipun lambda sudah turun (lag effect). Untuk dinamika waktu nyata yang cepat berubah, gunakan pendekatan per blok waktu atau simulasi (Buku 33).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator waktu relaksasi: sistem butuh waktu seorde $\tau \approx \frac{1}{(1 - \rho)^2 c\mu}$ untuk mendekati tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kehati-hatian: (1) periksa profil kedatangan per 30-60 menit; (2) gunakan analisis M/M/c per blok jam dengan peringatan jika rho puncak &gt; 0,90; (3) validasi lonjakan transien menggunakan simulasi di Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kantin kampus yang ramai hanya 45 menit (12:00-12:45), rumus tunak M/M/c dengan lambda puncak memberi estimasi batas atas pesimistis. Latihan: jelaskan mengapa antrean masih panjang pada pukul 12:50 meski kedatangan baru mulai melandai.</p>
  <h4>Batas Cakupan</h4><p>Model analitik non-stasioner M_t/M_t/c tidak dibahas dalam Buku 31.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca pada batas validitas model menuju Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu rata-rata lambda harian 12 jam lalu memakainya untuk menentukan staf jam puncak.</p>
  </details>
  <details>
  <summary><h3>F. Melupakan ketidakpastian asumsi eksponensial dan kemandirian</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit dampak pelanggaran distribusi layanan (misal waktu layanan hampir konstan atau berekor berat) terhadap akurasi Erlang-C. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit dampak pelanggaran distribusi layanan (misal waktu layanan hampir konstan atau berekor berat) terhadap akurasi Erlang-C. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Model M/M/c mengasumsikan koefisien variasi waktu layanan C_s = 1 (eksponensial). Jika layanan bersifat sangat terstandar (C_s mendekati 0, seperti mesin otomatis), M/M/c akan melebih-lebihkan antrean nyata sekitar dua kali lipat. Sebaliknya, jika waktu layanan memiliki ekor berat (C_s &gt; 1, seperti kasus medis kompleks), M/M/c justru meremehkan antrean. Uji data empiris selalu diperlukan sebelum menggunakan rekomendasi c* secara penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi Kingman/Sakasegawa (aproksimasi $G/G/c$): $W_{q,G/G/c} \approx \frac{C_a^2 + C_s^2}{2}\, W_{q,M/M/c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan data: (1) hitung rata-rata dan standar deviasi waktu layanan dari sampel riil; (2) hitung C_s = sigma_s / E[S]; (3) jika C_s jauh dari 1 (misal &lt; 0,6 atau &gt; 1,4), beri faktor koreksi atau pindah ke simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika C_a = 1 (Poisson) dan waktu layanan konstan (C_s = 0), faktor koreksinya adalah (1 + 0)/2 = 0,5 sehingga W_q nyata hanya sekitar separuh prediksi M/M/c. Latihan: hitung faktor koreksi bila C_a = 1 dan C_s = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Sakasegawa bersifat heuristik; untuk desain presisi tinggi non-Markov gunakan simulasi Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil analitik Buku 31 dengan validasi simulasi di Buku 33 dan Monte Carlo di Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan prediksi M/M/c sebagai kebenaran mutlak tanpa pernah memeriksa sebaran data waktu layanan asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sensitivitas Kinerja dan Biaya saat rho Mendekati 1</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji ketahanan rekomendasi jumlah pelayan c* terhadap perubahan kecil pada laju kedatangan lambda, laju pelayanan mu, dan rasio biaya c_s/c_w.</p>
  <details>
  <summary><h3>A. Analisis sensitivitas terhadap perubahan lambda</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh c* dan W_q bergeser ketika permintaan aktual meleset plus-minus 10-20% dari prakiraan. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa jauh c* dan W_q bergeser ketika permintaan aktual meleset plus-minus 10-20% dari prakiraan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Prakiraan kedatangan lambda selalu mengandung galat estimasi atau tren pertumbuhan musiman. Pada c yang terlalu dekat ke c_min, kenaikan lambda sebesar 10% dapat membuat sistem langsung tak stabil. Analisis sensitivitas menguji nilai c* pada tiga skenario: pesimistis (-15%), dasar, dan optimistis (+15%). Rekomendasi yang baik tetap stabil atau minimal tidak runtuh pada skenario beban atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang uji standar: $\lambda \in \{0,85\lambda_0,\; \lambda_0,\; 1,15\lambda_0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung c<em>, W_q, dan TC pada lambda_0; (2) ulangi pada 0,85</em>lambda_0 dan 1,15<em>lambda_0; (3) periksa apakah c</em> tetap sama atau berubah 1 pelayan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda_0 = 20/jam, mu = 6/jam, c = 5: pada +15% (lambda = 23/jam), rho naik dari 0,6667 ke 0,7667 (masih sangat stabil!), sedangkan c = 4 langsung menembus rho = 0,9583. Latihan: uji ketahanan c = 5 dan c = 6 pada bandara (lambda_0 = 45, mu = 12) untuk kenaikan +15%.</p>
  <h4>Batas Cakupan</h4><p>Analisis berfokus pada ketidakpastian parameter tetap, bukan simulasi stokastik lintas skenario acak (Buku 34).</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketahanan rekomendasi dari Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan satu angka titik lambda tanpa menunjukkan risiko bila permintaan riil naik 10%.</p>
  </details>
  <details>
  <summary><h3>B. Analisis sensitivitas terhadap kecepatan pelayanan mu</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak penurunan produktivitas pelayan (misal kelelahan atau staf baru) terhadap antrean dan biaya. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penurunan produktivitas pelayan (misal kelelahan atau staf baru) terhadap antrean dan biaya. [S2]</p>
  <h4>Poin bahasan</h4><p>Saat staf baru belum terlatih, kecepatan pelayanan mu dapat turun 10-20% dari standar. Penurunan mu meningkatkan beban a = lambda/mu secara hiperbolik. Sama seperti kenaikan lambda, penurunan mu di dekat rho = 1 memicu lonjakan tajam W_q. Mengetahui ambang mu minimum membantu penyelia menjaga standar pelatihan dan peralatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kestabilan terhadap produktivitas: $\mu \gt \frac{\lambda}{c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung batas kritis mu_kritis = lambda/c pada c*; (2) uji penurunan mu sebesar 10% dan 20%; (3) ukur kenaikan W_q dan tentukan apakah perlu staf cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 32/jam dan c = 5, mu_kritis = 6,4/jam. Jika produktivitas turun 20% dari mu = 10 menjadi 8/jam, maka rho naik dari 0,64 ke 0,80 dan antrean naik drastis. Latihan: hitung nilai W_q pada lambda = 32, c = 5, mu = 8/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kurva belajar dinamis perubahan mu dari waktu ke waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis perbandingan percepatan mu pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pelayan baru langsung mencapai mu yang sama dengan pelayan senior sejak hari pertama.</p>
  </details>
  <details>
  <summary><h3>C. Batas perpindahan c* akibat perubahan rasio biaya cs/cw</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang nilai c_s/c_w yang mempertahankan keputusan optimal c* tetap sama (daerah optimalitas). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan rentang nilai c_s/c_w yang mempertahankan keputusan optimal c* tetap sama (daerah optimalitas). [S2]</p>
  <h4>Poin bahasan</h4><p>Karena estimasi biaya tunggu c_w sering kabur, mengetahui rentang kestabilan c* jauh lebih berguna daripada satu angka tunggal. Keputusan c<em> tidak berubah selama rasio r = c_s/c_w tetap berada di antara Delta_L_q(c</em>) dan Delta_L_q(c*-1). Semakin lebar rentang ini, semakin kokoh keputusan c* terhadap ketidakpastian estimasi biaya. Hasil analisis dapat langsung disajikan dalam bentuk tabel batas ambang keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah optimalitas $c^*$: $\Delta L_q(c^*) \le \frac{c_s}{c_w} \le \Delta L_q(c^*-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) hitung Delta_L_q untuk beberapa c berurutan; (2) tuliskan interval rasio r untuk masing-masing c; (3) tandai posisi r saat ini di dalam intervalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lambda = 20, mu = 6: c<em> = 5 optimal untuk 0,4680 &lt;= r &lt;= 2,6353. Dengan c_s = 40, c_w boleh berubah sangat lebar (dari Rp15,18 hingga Rp85,47/jam) tanpa menggeser keputusan c</em> = 5. Latihan: tentukan interval c_w untuk c* = 6.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sepanjang tidak ada perubahan kendala SLA atau batas fisik c_max.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep biaya implisit dari Bab 10E menjadi peta keputusan utuh.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu lama berdebat tentang selisih c_w Rp2.000/jam padahal keputusan c* sama sekali tidak berubah.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena siku tajam (elbow effect) dekat rho = 1</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan laju percepatan pertumbuhan W_q dan variansi ketika utilisasi melampaui zona aman 0,80-0,85. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan laju percepatan pertumbuhan W_q dan variansi ketika utilisasi melampaui zona aman 0,80-0,85. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pada rho &lt; 0,6, antrean sangat kecil dan perubahan utilisasi hampir tidak terasa pelanggan. Di zona transisi 0,70-0,85, trade-off antara efisiensi biaya dan waktu tunggu paling seimbang. Di atas rho = 0,85-0,90, kurva W_q menanjak hampir vertikal menuju tak hingga. Mengenali lokasi siku mencegah kesalahan menekan utilisasi hingga 95% demi efisiensi semu.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pertumbuhan relatif mendekati 1: $\frac{W_q(\rho=0,95)}{W_q(\rho=0,80)} \ge 4$ pada sebagian besar ukuran $c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah visualisasi siku: (1) hitung W_q pada rho = 0,60, 0,70, 0,80, 0,85, 0,90, 0,95 untuk c tetap; (2) hitung rasio kenaikan antar-titik; (3) tandai zona kuning dan zona merah operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/4 dengan mu = 6/jam, c = 4 (kapasitas 24/jam): di lambda = 19,2 (rho = 0,80) ke lambda = 21,6 (rho = 0,90) ke lambda = 22,8 (rho = 0,95), waktu tunggu melonjak tajam. Latihan: hitung rasio W_q(rho=0,90)/W_q(rho=0,80) untuk M/M/4.</p>
  <h4>Batas Cakupan</h4><p>Lokasi praktis zona aman agak bergeser naik ke 0,85-0,92 pada pusat panggilan raksasa dengan c &gt; 50.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar rekomendasi cadangan kapasitas pada kajian kasus Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan target utilisasi 95% pada tim kecil 3-4 pelayan lalu heran mengapa keluhan membludak.</p>
  </details>
  <details>
  <summary><h3>E. Analisis titik impas untuk mengaktifkan pelayan cadangan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang laju kedatangan lambda_kritis yang memicu pembukaan loket tambahan dari c menjadi c+1. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang laju kedatangan lambda_kritis yang memicu pembukaan loket tambahan dari c menjadi c+1. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Dalam operasi harian, penyelia membutuhkan aturan pemicu sederhana: kapan harus membuka loket baru. Ambang pemicu lambda_kritis adalah nilai lambda di mana TC(c) = TC(c+1) atau SLA tepat menyentuh batas. Aturan pemicu ini mudah diterapkan di lapangan menggunakan penghitung pelanggan real-time. Untuk mencegah buka-tutup terlalu sering (chattering), biasanya diberi pita histeresis.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang biaya: cari $\lambda_{\text{kritis}}$ sehingga $c_w[L_q(c, \lambda) - L_q(c+1, \lambda)] = c_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan aturan pemicu: (1) tetapkan mu, c_s, c_w; (2) lakukan pencarian numerik (biseksi/goal-seek) nilai lambda sehingga TC(c) = TC(c+1); (3) terapkan pita aman +-5% untuk membuka/menutup loket.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mu = 10/jam, c_s = 35, c_w = 20, kasir dibuka dari c = 4 ke c = 5 saat TC(4) = TC(5) (sekitar lambda = 31,6/jam). Di atas angka tersebut c = 5 selalu lebih murah. Latihan: cari ambang pembukaan kasir jika c_w naik ke 30/jam.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan estimasi laju kedatangan jendela pendek yang tidak terlalu bising.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori sensitivitas ke praktik penjadwalan shift pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menutup dan membuka loket terus-menerus tanpa pita histeresis saat beban berfluktuasi di sekitar ambang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Bertingkat Dua Pelayan dan Tiga Pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur dengan angka bersih untuk memperkuat penguasaan hitungan manual M/M/2 dan M/M/3.</p>
  <details>
  <summary><h3>A. Latihan penuh M/M/2: lambda = 6/jam, mu = 4/jam</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu siklus lengkap perhitungan kinerja M/M/2 dari awal hingga cek silang Hukum Little. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan satu siklus lengkap perhitungan kinerja M/M/2 dari awal hingga cek silang Hukum Little. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Input dasar: lambda = 6/jam, mu = 4/jam, c = 2 sehingga a = 1,5 dan rho = 0,75. Suku P_0: 1 + 1,5 = 2,5 dan suku ekor (1,5^2/2)/0,25 = 4,5 sehingga P_0 = 1/7 = 0,14286. Erlang-C: C(2, 1,5) = 4,5/7 = 0,64286. Kinerja: L_q = 1,9286; L = 3,4286; W_q = 19,29 menit; W = 34,29 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus acuan $M/M/2$: $\lambda = 6$, $\mu = 4$, $a = 1,5$, $\rho = 0,75$, $P_0 = 1/7$, $C = 9/14$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan mandiri: (1) hitung ulang semua nilai dalam bentuk pecahan eksak sebelum desimal; (2) verifikasi L - L_q = 1,5 dan W - W_q = 15 menit; (3) hitung peluang menunggu &gt; 20 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang menunggu &gt; 20 menit (1/3 jam) adalah (9/14)<em>exp(-(8-6)</em>(1/3)) = 0,64286*exp(-2/3) = 0,3300. Latihan: ulangi seluruh langkah untuk lambda = 8/jam, mu = 5/jam, c = 2 (a = 1,6, rho = 0,80).</p>
  <h4>Batas Cakupan</h4><p>Contoh menggunakan pecahan rasional agar memudahkan verifikasi tanpa tergantung perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan uji cepat bagi rumus yang dibuat pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan P_0 = 1/7 menjadi 0,14 terlalu awal sehingga semua hasil turunan meleset signifikan.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penuh M/M/3: lambda = 12/jam, mu = 5/jam</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan suku faktorial c = 3 lengkap beserta verifikasi dengan rekursi Erlang-B. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan suku faktorial c = 3 lengkap beserta verifikasi dengan rekursi Erlang-B. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Input: lambda = 12/jam, mu = 5/jam, c = 3 sehingga a = 2,4 dan rho = 0,80. Suku parsial: 1 + 2,4 + 2,88 = 6,28; suku ekor: (2,4^3/6)/0,20 = 2,304/0,20 = 11,52. Total penyebut = 17,80 sehingga P_0 = 0,05618 dan C(3, 2,4) = 0,64719. Kinerja: L_q = 2,5888; L = 4,9888; W_q = 12,94 menit; W = 24,94 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus acuan $M/M/3$: $P_0 = 0,05618$, $C = 0,64719$, $L_q = 2,5888$, $W_q = 12,94\text{ menit}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) hitung P_0 lewat penjumlahan langsung; (2) verifikasi C(3, 2,4) lewat rekursi Erlang-B; (3) cek silang keempat metrik Little; (4) hitung persentil waktu tunggu ke-90.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan c<em>mu - lambda = 15 - 12 = 3/jam, persentil ke-90 adalah (1/3)</em>ln(0,64719/0,10) = 0,6225 jam = 37,35 menit. Latihan: ulangi seluruh langkah untuk lambda = 10/jam, mu = 4/jam, c = 3 (a = 2,5, rho = 0,8333).</p>
  <h4>Batas Cakupan</h4><p>Pastikan tanda desimal koma digunakan konsisten dalam pelaporan akhir Bahasa Indonesia.</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi aljabar sebelum melangkah ke studi kasus c = 4 sampai 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 2,4^3 dengan 3! = 6 ketika menghitung suku ekor.</p>
  </details>
  <details>
  <summary><h3>C. Latihan perbandingan M/M/3 vs. tiga M/M/1 terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman kuantitatif tentang penghematan waktu tunggu dari penggabungan antrean (pooling). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji pemahaman kuantitatif tentang penghematan waktu tunggu dari penggabungan antrean (pooling). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konfigurasi gabung M/M/3: lambda = 15/jam, mu = 6/jam (a = 2,5, rho = 0,8333). Hasil M/M/3: P_0 = 0,04494; C = 0,70225; L_q = 3,5112; W_q = 14,04 menit; W = 24,04 menit. Konfigurasi pisah 3 x M/M/1 (lambda_i = 5/jam, mu = 6/jam, rho = 0,8333): W_q = 50,00 menit dan L_q total = 12,50 pelanggan. Pooling menurunkan waktu tunggu dari 50,00 menit menjadi 14,04 menit (hemat 71,9%).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penghematan: $\frac{W_{q,\text{gabung}}}{W_{q,\text{pisah}}} = \frac{C(3, 2,5)}{3} = \frac{0,70225}{3} = 0,2341$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) hitung W_q jalur terpisah dengan rumus M/M/1; (2) hitung W_q M/M/3; (3) verifikasi bahwa rasionya tepat sama dengan C(3, a)/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggabungan 3 antrean memangkas panjang antrean total dari 12,50 menjadi 3,51 pelanggan tanpa menambah satu pun biaya staf. Latihan: hitung rasio penghematan untuk lambda = 24/jam, mu = 10/jam, c = 3.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan ketiga pelayan sama-sama terampil menangani semua jenis kedatangan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung teorema Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila lambda_i = lambda/3, maka L_q total sistem terpisah sama dengan L_q satu jalur saja (lupa kali 3).</p>
  </details>
  <details>
  <summary><h3>D. Latihan optimasi biaya M/M/2 vs. M/M/3</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan total biaya antara dua konfigurasi jumlah pelayan untuk menetapkan pilihan paling murah. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan total biaya antara dua konfigurasi jumlah pelayan untuk menetapkan pilihan paling murah. [S2]</p>
  <h4>Poin bahasan</h4><p>Diketahui lambda = 12/jam, mu = 5/jam sehingga c_min = 3 (c = 2 tidak stabil karena 2*5 = 10 &lt; 12). Untuk c = 3: L_q = 2,5888 dan L = 4,9888. Untuk evaluasi c = 4 (a = 2,4, rho = 0,60), hitung kembali P_0 dan C(4, 2,4) untuk memperoleh L_q(4). Gunakan aturan marjinal Delta_L_q(3) vs. c_s/c_w untuk menentukan kapan c = 4 lebih murah daripada c = 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keputusan: pilih $c = 4$ apabila $c_w[L_q(3) - L_q(4)] \gt c_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) buktikan c = 2 tak stabil; (2) hitung P_0, C, dan L_q untuk c = 3 dan c = 4; (3) hitung Delta_L_q(3); (4) bandingkan dengan rasio biaya c_s/c_w.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus lambda = 12/jam, mu = 5/jam, dengan c_s = Rp50.000/jam dan c_w = Rp30.000/jam (r = 1,667), mahasiswa diminta memeriksa apakah penurunan L_q dari c = 3 ke c = 4 cukup besar untuk membayar satu pelayan tambahan. Latihan: ulangi bila c_w = Rp60.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa kestabilan sebelum memasukkan c ke tabel biaya.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung analisis marjinal Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Tetap menghitung biaya c = 2 dan memilihnya karena biaya pelayannya lebih murah padahal antrean tak terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan desain ruang tunggu dan SLA gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang antrean melebihi jumlah kursi K serta peluang waktu tunggu melebihi batas t. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang antrean melebihi jumlah kursi K serta peluang waktu tunggu melebihi batas t. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Untuk M/M/3 (lambda = 12/jam, mu = 5/jam, rho = 0,80, P_0 = 0,05618), peluang tepat n &gt;= 3+K pelanggan adalah C(3, a) * rho^K. Peluang pelanggan menunggu lebih lama dari t menit mengikuti ekor eksponensial C <em> exp(-(c</em>mu - lambda)*t). Kedua metrik membantu pengelola memutuskan jumlah kursi ruang tunggu dan target waktu layanan secara bersamaan. Perhatikan bahwa ini masih pendekatan kapasitas tak terbatas; analisis ruang terbatas eksak dibahas di Buku 32.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan ekor ruang tunggu: $P(N_q \gt K) = C(c, a)\, \rho^{K+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) hitung P(N_q &gt; K) untuk K = 3, 5, 8 kursi; (2) hitung P(W_q &gt; 15 menit) dan P(W_q &gt; 30 menit); (3) rumuskan saran praktis untuk pengelola.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M/M/3 (rho = 0,80, C = 0,64719): peluang lebih dari 5 orang antre adalah 0,64719 * 0,80^6 = 0,1697 (16,97%). Latihan: tentukan K terkecil agar P(N_q &gt; K) &lt;= 5%.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan rumus M/M/c sebagai aproksimasi ruang tunggu; jika pelanggan benar-benar ditolak saat ruang penuh, beralihlah ke model M/M/c/K di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rho^K alih-alih rho^(K+1) untuk P(N_q &gt; K) sehingga meleset satu indeks keadaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita dan Penaksiran Jumlah Kasir Pasar Swalayan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan situasi operasional pasar swalayan menjadi model M/M/c lengkap mulai dari pengumpulan data hingga rekomendasi jumlah kasir.</p>
  <details>
  <summary><h3>A. Memetakan operasi kasir swalayan ke model M/M/c</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pola kedatangan pembeli, kecepatan pemindaian barang, dan tata letak jalur menjadi parameter formal. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan pola kedatangan pembeli, kecepatan pemindaian barang, dan tata letak jalur menjadi parameter formal. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Laju kedatangan lambda dihitung dari jumlah transaksi struk per jam pada segmen waktu homogen. Laju layanan mu diperoleh dari kebalikan rata-rata waktu pemindaian plus pembayaran. Satu jalur tunggu bersama (single queue feeder) yang membagi pembeli ke c kasir kosong memenuhi arsitektur M/M/c. Kasus utama menggunakan lambda = 32 pembeli/jam dan waktu layanan rata-rata 6 menit (mu = 10 pembeli/jam).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kasus: $\lambda = 32$/jam, $\mu = 10$/jam, $a = 3,2$ Erlang, $c_{\min} = 4$ kasir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) pastikan log transaksi mencakup jam sibuk homogen; (2) periksa apakah pembeli berbagi satu jalur atau memilih jalur terpisah; (3) estimasi c_s dan c_w per jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan c_s = Rp35.000/jam dan c_w = Rp20.000/jam, beban a = 3,2 memaksa minimal 4 kasir aktif (rho = 0,8000). Latihan: sebutkan dua kejadian di kasir swalayan yang dapat melanggar asumsi eksponensial.</p>
  <h4>Batas Cakupan</h4><p>Pembayaran dengan masalah khusus (kartu gagal, retur) dianggap sudah termasuk dalam rata-rata E[S].</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur identifikasi Bab 1 dan pemeriksaan satuan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung mu hanya dari waktu pemindaian barcode tanpa menyertakan waktu pembayaran dan pengemasan.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi kinerja dan biaya c = 4 sampai c = 7 kasir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan lengkap seluruh kandidat jumlah kasir pada jam sibuk pasar swalayan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan lengkap seluruh kandidat jumlah kasir pada jam sibuk pasar swalayan. [S2]</p>
  <h4>Poin bahasan</h4><p>Pada c = 4: rho = 0,8000; C = 0,5964; L_q = 2,3857; W_q = 4,47 menit; TC_L = 251,71; TC_Lq = 187,71. Pada c = 5: rho = 0,6400; C = 0,2886; L_q = 0,5130; W_q = 0,96 menit; TC_L = 249,26; TC_Lq = 185,26. Pada c = 6: rho = 0,5333; C = 0,1271; L_q = 0,1453; W_q = 0,27 menit; TC_L = 276,91; TC_Lq = 212,91. Pada c = 7: rho = 0,4571; C = 0,0509; L_q = 0,0428; W_q = 0,08 menit; TC_L = 309,86; TC_Lq = 245,86.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil optimal biaya: $c^* = 5$ kasir ($TC_L = \text{Rp}249.260$/jam dalam basis ribuan; $W_q = 0,96$ menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) cek selisih TC_L - TC_Lq = 20*3,2 = 64,00 pada setiap baris; (2) cek aturan marjinal Delta_L_q(4) = 1,8727 &gt; 1,75 dan Delta_L_q(5) = 0,3677 &lt;= 1,75.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan c* = 5 tidak hanya paling murah tetapi juga memangkas waktu tunggu dari 4,47 menit ke bawah 1 menit (0,96 menit). Latihan: hitung ulang TC_L bila c_w turun menjadi Rp15.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Skala angka biaya ditulis dalam satuan ribuan rupiah/jam agar ringkas dan konsisten.</p>
  <h4>Keterkaitan</h4><p>Menerapkan format tabel standar dari Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Memilih c = 4 karena mengira penghematan gaji 1 kasir Rp35.000/jam otomatis paling murah tanpa menghitung lonjakan biaya tunggu.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir jumlah kasir untuk segmen jam sepi vs. puncak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan kebutuhan kasir ketika laju kedatangan bervariasi antar-blok waktu dalam sehari. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan kebutuhan kasir ketika laju kedatangan bervariasi antar-blok waktu dalam sehari. [S2]</p>
  <h4>Poin bahasan</h4><p>Pada jam sepi pagi (lambda = 14/jam, mu = 10/jam, a = 1,4), cukup c = 2 atau 3 kasir. Pada jam normal siang (lambda = 22/jam, a = 2,2), dibutuhkan c = 3 atau 4 kasir. Pada jam sibuk sore (lambda = 32/jam, a = 3,2), dibutuhkan c* = 5 kasir. Penyesuaian dinamis menghemat puluhan ribu rupiah per hari dibanding membuka 5 kasir sepanjang hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan fleksibel: $c^*(t) = \arg\min_c TC(c;\, \lambda(t))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan harian: (1) bagi jam buka toko menjadi blok 2 jam homogen; (2) estimasi lambda tiap blok dari riwayat POS; (3) tentukan c*(t) tiap blok; (4) rangkum jam-orang kasir total harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika toko buka 12 jam (masing-masing 4 jam sepi, normal, sibuk) dan mengoptimalkan c*(t), kebutuhan turun signifikan dibanding selalu membuka 5 kasir (60 jam-kasir). Latihan: hitung total jam-kasir harian dengan profil 4 jam a=1,4 (c=3), 4 jam a=2,2 (c=4), dan 4 jam a=3,2 (c=5).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan aturan istirahat minimum shift yang dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk penjadwalan shift Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan kedatangan 12 jam harian menjadi satu lambda tunggal 22,7/jam.</p>
  </details>
  <details>
  <summary><h3>D. Dampak jalur cepat (express lane) terhadap kepuasan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemisahan keranjang kecil (maksimal 5 barang) dari keranjang belanja besar secara kualitatif-kuantitatif. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemisahan keranjang kecil (maksimal 5 barang) dari keranjang belanja besar secara kualitatif-kuantitatif. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pembeli keranjang kecil sangat peka terhadap waktu tunggu meski hanya 3-4 menit. Jika mereka tercampur di belakang keranjang bulanan, persepsi kualitas layanan anjlok. Memisahkan 1 kasir sebagai jalur cepat menurunkan variansi layanan di sisa jalur reguler. Namun jika jalur cepat menganggur sementara jalur reguler penuh, efisiensi pooling sedikit berkurang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penyeimbangan: alokasikan $c_{\text{cepat}} = 1$ hanya bila fraksi pembeli kecil cukup stabil mengisi $\rho_{\text{cepat}} \ge 0,50$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) ukur proporsi struk &lt;= 5 item dan rata-rata waktu layanannya; (2) hitung utilisasi terpisah jalur cepat dan jalur reguler; (3) bandingkan W_q masing-masing terhadap pooling penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 30% dari 32 pembeli/jam (9,6/jam) belanja &lt;= 5 item dengan E[S] = 2 menit (mu = 30/jam), 1 kasir cepat hanya berutilisasi 32%. Latihan: diskusikan apakah kasir cepat tersebut layak dibuka sepanjang waktu atau hanya di jam puncak.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap dua kelas berbeda melampaui M/M/c homogen dan disarankan diuji dengan simulasi Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pooling Bab 8D ke realitas ritel.</p>
  <h4>Kesalahan umum</h4><p>Membuka jalur cepat tanpa aturan batas tegas sehingga pembeli keranjang penuh tetap masuk.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan kasir mandiri (self-checkout) sebagai pelayan tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menilai penambahan kios mandiri yang berkecepatan mu lebih lambat namun berbiaya c_s lebih murah per jam. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penambahan kios mandiri yang berkecepatan mu lebih lambat namun berbiaya c_s lebih murah per jam. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kios self-checkout menurunkan biaya tenaga kerja per jalur (1 petugas bisa mengawasi 4 kios). Namun pembeli rata-rata memindai lebih lambat sehingga mu efektif kios lebih rendah dari kasir terlatih. Perbandingan dilakukan dengan memodelkan klaster kios sebagai sub-sistem M/M/c terpisah. Keseimbangan antara biaya perangkat dan kecepatan layanan menentukan proporsi ideal kasir manusia vs. kios.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan ekonomi: $TC_{\text{kasir}}(c_1) + TC_{\text{kios}}(c_2)$ vs. $TC_{\text{kasir semua}}(c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) estimasi laju kedatangan porsi pembeli yang bersedia memakai kios; (2) ukur mu kios dan c_s diamortisasi per jam; (3) hitung biaya total dan SLA kedua kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya 1 kios berbiaya setara Rp10.000/jam namun hanya melayani mu = 6 pembeli/jam. Empat kios mampu menangani beban yang sama dengan ~2,4 kasir terlatih dengan biaya jauh lebih rendah. Latihan: sebutkan satu risiko gangguan teknis kios yang perlu dimitigasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kepuasan subjektif pembeli terhadap interaksi manusia vs. mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis biaya perbandingan konfigurasi dari Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kecepatan pindai pembeli di kios mandiri sama cepat dengan kasir profesional.</p>
  </details>
  <details>
  <summary><h3>F. Memo rekomendasi operasional untuk manajer toko</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan satu halaman yang mengubah tabel M/M/c menjadi langkah aksi nyata bagi manajer cabang. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan satu halaman yang mengubah tabel M/M/c menjadi langkah aksi nyata bagi manajer cabang. [S2]</p>
  <h4>Poin bahasan</h4><p>Memo memuat tiga bagian inti: kondisi beban saat ini, tabel perbandingan opsi c, dan aturan pemicu buka-tutup kasir. Angka disampaikan dalam bahasa operasional (menit tunggu, persen langsung dilayani, rupiah per jam). Sertakan pula rekomendasi pengumpulan data ulang 1 kali per kuartal untuk mengantisipasi perubahan pola belanja. Menghindari jargon matematika berat (seperti proses kelahiran-kematian) dalam memo eksekutif.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur memo: (1) Tujuan &amp; data; (2) Rekomendasi $c^* = 5$ (puncak) &amp; $W_q = 0,96$ menit; (3) Aturan pemicu; (4) Jadwal tinjauan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) ringkas hasil Tabel Bab 16B menjadi 3 poin keputusan; (2) tuliskan ambang pemicu pembukaan kasir ke-5 dan ke-6; (3) lampirkan tabel angka lengkap di bagian belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi akhir menyatakan buka 5 kasir pada jam puncak 16:00-20:00 dengan biaya terendah Rp249.260/jam (skala ribuan), serta panggil kasir cadangan bila antrean melebihi 4 orang. Latihan: susun satu paragraf penutup memo mengenai risiko bila hanya 4 kasir yang aktif.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyajian ringkas hasil analitik M/M/c tanpa membahas negosiasi kontrak kerja staf.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh template pelaporan terapan untuk kajian kasus Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan rumus Erlang-C panjang ke manajer toko tanpa menerjemahkannya ke jumlah orang dan jam kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Antrean dan Penjadwalan Shift Pelayan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kebutuhan pelayan per jam c*(t) menjadi jadwal shift kerja nyata yang mematuhi aturan durasi kerja dan waktu istirahat.</p>
  <details>
  <summary><h3>A. Dari kurva kebutuhan c*(t) ke matriks jadwal shift</h3></summary>
  <p><strong>Catatan:</strong> Mengubah daftar kebutuhan pelayan per blok waktu menjadi pola shift bertumpuk (overlapping shifts). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah daftar kebutuhan pelayan per blok waktu menjadi pola shift bertumpuk (overlapping shifts). [S2]</p>
  <h4>Poin bahasan</h4><p>Karyawan tidak dapat dipanggil bekerja hanya 1 jam lalu pulang; mereka terikat durasi shift (misal 4 atau 8 jam). Tujuannya adalah menyusun kombinasi jumlah pekerja x_j pada tiap pola shift j sehingga setiap blok jam t memiliki minimal c*(t) pelayan. Kelebihan pelayan pada jam tertentu dihindari semaksimal mungkin untuk menekan biaya upah total. Masalah ini sering dimodelkan sebagai program linear bilangan bulat (set covering).</p>
  <h4>Definisi &amp; notasi</h4><p>Model penutupan shift: $\min \sum_j w_j x_j$ dengan kendala $\sum_j a_{tj} x_j \ge c^*(t)$ untuk semua blok $t$, $x_j \in \mathbb{Z}_{\ge 0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) hasilkan c*(t) dari M/M/c untuk setiap blok 1 atau 2 jam; (2) daftarkan pola shift legal (pagi, tengah, sore); (3) susun matriks biner a_{tj} (1 jika shift j aktif pada blok t); (4) selesaikan minimal jumlah staf.</p>
  <h4>Contoh &amp; latihan</h4><p>Toko buka 12 jam (08:00-20:00) dengan kebutuhan 2 blok pagi-siang-sore: shift Pagi (08-16), Tengah (10-18), dan Sore (12-20). Kombinasi tumpang tindih memenuhi puncak sore tanpa membayar lembur. Latihan: tuliskan matriks biner a_{tj} untuk 3 shift tersebut pada 6 blok 2-jam.</p>
  <h4>Batas Cakupan</h4><p>Buku 31 berfokus pada antarmuka output M/M/c ke jadwal; algoritma optimasi integer programming dibahas terpisah pada cabang Program Linear.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil kebutuhan per segmen dari Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menyusun shift kaku tanpa tumpang tindih sehingga menimbulkan kekurangan parah di jam transisi siang-sore.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan waktu istirahat dan pergantian shift</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jam istirahat tidak secara serentak menjatuhkan jumlah pelayan aktif di bawah c_min. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jam istirahat tidak secara serentak menjatuhkan jumlah pelayan aktif di bawah c_min. [S2]</p>
  <h4>Poin bahasan</h4><p>Jika 5 pelayan semuanya istirahat bersamaan pukul 12:00, kapasitas langsung jatuh ke 0. Istirahat wajib dijadwalkan bergiliran (staggered breaks) sehingga penurunan efektif paling banyak 1 pelayan. Pada jam sibuk ekstrem, istirahat digeser ke 30 menit sebelum atau sesudah puncak bila regulasi mengizinkan. Model M/M/c dapat dijalankan pada c_efektif = c - 1 selama jendela istirahat untuk menguji dampaknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas aman istirahat: $c_{\text{aktif}}(t) - b(t) \ge c_{\min}(t)$, di mana $b(t)$ adalah jumlah staf istirahat pada jam $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) tandai jendela istirahat pada setiap shift; (2) hitung pelayan aktif bersih c(t) - b(t) per blok; (3) periksa utilisasi bersih rho = lambda/(c_bersih * mu) &lt; 0,85.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada pukul 13:00 ada 5 agen aktif (lambda = 20, mu = 6) dan 1 orang istirahat, c_bersih = 4 memberi rho = 0,8333 dan W_q = 9,87 menit (masih aman sementara). Latihan: uji dampak bila 2 orang istirahat bersamaan pada blok tersebut.</p>
  <h4>Batas Cakupan</h4><p>Aturan ketenagakerjaan rinci mengikuti regulasi setempat di luar cakupan rumus matematika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan uji ketahanan kapasitas 1 pelayan absen dari Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan jumlah staf terjadwal ke rumus M/M/c tanpa mengurangi staf yang sedang istirahat atau rapat.</p>
  </details>
  <details>
  <summary><h3>C. Peran staf paruh waktu dan lintas fungsi (cross-trained)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan staf penuh waktu dengan staf paruh waktu atau tugas belakang untuk meredam biaya jam sepi. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan menggabungkan staf penuh waktu dengan staf paruh waktu atau tugas belakang untuk meredam biaya jam sepi. [S2]</p>
  <h4>Poin bahasan</h4><p>Staf penuh waktu menanggung beban dasar (baseline) sepanjang hari. Staf paruh waktu 4 jam ditempatkan tepat menyelimuti puncak kedatangan sore atau malam. Staf lintas fungsi dapat mengerjakan tugas belakang (stok barang, email) saat antrean kosong dan segera masuk loket bila antrean naik. Strategi ini menjaga utilisasi manusia tetap produktif tanpa membuat pelanggan menunggu lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan biaya lebih besar bila proporsi jam puncak terhadap rata-rata harian ($\lambda_{\max}/\bar{\lambda}$) melebihi $1,5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) identifikasi jam puncak berdurasi 2-4 jam; (2) evaluasi penambahan shift paruh waktu vs. lembur; (3) tetapkan daftar tugas belakang bagi staf cadangan saat antrean &lt; 2 orang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila puncak sore butuh 6 kasir sementara jam lain cukup 3 kasir, merekrut 2 kasir paruh waktu 4 jam lebih hemat daripada 2 kasir penuh waktu 8 jam. Latihan: hitung penghematan mingguan (6 hari) untuk selisih 8 jam-kasir/hari pada tarif Rp35.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Perpindahan tugas lintas fungsi membutuhkan waktu transisi singkat yang tidak dimasukkan ke model dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis aturan pemicu buka-tutup loket pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Mengisi seluruh jadwal puncak dengan staf penuh waktu sehingga terjadi kelebihan kapasitas besar di jam pagi.</p>
  </details>
  <details>
  <summary><h3>D. Kesesuaian jadwal dengan ketidakpastian ketidakhadiran (shrinkage)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor pengali shrinkage untuk mengonversi staf aktif yang dibutuhkan (c*) menjadi staf yang harus dijadwalkan. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor pengali shrinkage untuk mengonversi staf aktif yang dibutuhkan (c*) menjadi staf yang harus dijadwalkan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Tidak semua staf yang dijadwalkan hadir dan siap melayani 100% waktu; ada izin sakit, pelatihan, dan jeda administratif. Rasio kehilangan jam produktif ini disebut shrinkage (s), umumnya berkisar 15-30% di pusat panggilan. Jumlah staf terjadwal harus dinaikkan sebesar faktor 1/(1 - s) agar kapasitas efektif tetap sama dengan c*. Mengabaikan shrinkage menyebabkan layanan nyata hampir selalu gagal memenuhi SLA teoretis.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi staf terjadwal: $c_{\text{jadwal}} = \left\lceil \frac{c^*}{1 - s} \right\rceil$ dengan $0 \le s \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) ukur persentase historis ketidakhadiran, pelatihan, dan jeda teknis; (2) hitung faktor s; (3) bagi c* dengan (1 - s) lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil Erlang-C menuntut c<em> = 8 agen aktif dan shrinkage s = 20% (0,20), maka perlu dijadwalkan ceil(8 / 0,80) = 10 agen. Latihan: hitung c_jadwal bila c</em> = 5 dan s = 25%.</p>
  <h4>Batas Cakupan</h4><p>Faktor shrinkage diasumsikan rata-rata konstan; untuk lonjakan sakit musiman gunakan cadangan tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan krusial antara perhitungan M/M/c murni dan praktik nyata pusat panggilan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjadwalkan persis c* orang sesuai output Erlang-C tanpa faktor shrinkage.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi pasca-implementasi jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan siklus umpan balik untuk membandingkan kinerja jadwal aktual terhadap prediksi M/M/c. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan siklus umpan balik untuk membandingkan kinerja jadwal aktual terhadap prediksi M/M/c. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Setelah jadwal berjalan 2-4 minggu, tarik data aktual lambda, mu, W_q, dan pencapaian SLA per jam. Bandingkan selisih antara prediksi model dan hasil lapangan untuk mengidentifikasi deviasi sistematis. Jika W_q aktual jauh lebih tinggi dari prediksi, periksa shrinkage, disiplin antrean, dan C_s. Revisi parameter lambda dan mu secara berkala untuk menjaga keakuratan jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik bias: $\text{Deviasi SLA} = SL_{\text{aktual}} - SL_{\text{model}}$; target deviasi dalam $\pm 3$ poin persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit bulanan: (1) kumpulkan log jam-jaman; (2) hitung rata-rata deviasi lambda dan mu; (3) perbarui estimasi; (4) sesuaikan shift pada bulan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila jadwal memprediksi SL 90% namun hasil aktual hanya 78%, pemeriksaan log mengungkap waktu layanan aktual naik 15% akibat aplikasi baru melambat. Latihan: buat tiga pertanyaan diagnostik jika SLA aktual jatuh 10% di bawah prediksi.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini bersifat pengendalian operasional berkelanjutan tanpa membahas perubahan sistem ERP.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penutupan siklus analitik pada studi kasus Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jadwal yang dibuat sekali di awal tahun akan tetap akurat sepanjang tahun tanpa evaluasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Loket Check-in Bandara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh perangkat M/M/c pada kajian kasus terpadu loket check-in bandara dengan target SLA ketat dan kendala biaya.</p>
  <details>
  <summary><h3>A. Profil operasional dan parameter kasus bandara</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan data kedatangan penumpang, durasi check-in, biaya loket, dan target tingkat layanan bandara. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan data kedatangan penumpang, durasi check-in, biaya loket, dan target tingkat layanan bandara. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Laju kedatangan penumpang pada gelombang keberangkatan adalah lambda = 45 penumpang/jam. Rata-rata waktu layanan check-in dan bagasi adalah 5 menit (mu = 12 penumpang/jam). Beban yang ditawarkan a = 45/12 = 3,75 Erlang sehingga c_min = 4 loket. Biaya pengoperasian 1 loket c_s = Rp50.000/jam dan biaya tunggu penumpang c_w = Rp30.000/jam; target SLA 95% menunggu &lt;= 5 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter inti: $\lambda = 45$/jam, $\mu = 12$/jam, $a = 3,75$, $c_s = 50$, $c_w = 30$ (ribuan Rp/jam), SLA: $P(W_q \le 5\text{ menit}) \ge 0,95$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal kasus: (1) verifikasi satuan seluruh parameter dalam jam; (2) konversi t_0 = 5 menit = 1/12 jam; (3) tentukan c_min = floor(3,75) + 1 = 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hanya 3 loket dibuka (kapasitas 36/jam), bandara langsung mengalami penumpukan 9 penumpang per jam. Latihan: konversi target SLA menjadi batas maksimum P(W_q &gt; 1/12 jam).</p>
  <h4>Batas Cakupan</h4><p>Kasus mengasumsikan satu gelombang keberangkatan homogen; variasi gelombang antar-jam diuji pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan seluruh kerangka integrasi Bab 1-14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penumpang rombongan atau kelebihan bagasi yang mungkin memperbesar variansi waktu layanan.</p>
  </details>
  <details>
  <summary><h3>B. Tabel kinerja, SLA, dan biaya untuk c = 4 sampai c = 8</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membandingkan secara presisi seluruh metrik untuk lima opsi jumlah loket bandara. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan secara presisi seluruh metrik untuk lima opsi jumlah loket bandara. [S2]</p>
  <h4>Poin bahasan</h4><p>c = 4: rho = 0,9375; P_0 = 0,00656; C = 0,8650; L_q = 12,9754; W_q = 17,30 m; P(W_q&gt;5m) = 0,6737; TC_L = 701,76. c = 5: rho = 0,7500; P_0 = 0,01868; C = 0,4618; L_q = 1,3854; W_q = 1,85 m; P(W_q&gt;5m) = 0,1323; TC_L = 404,06. c = 6: rho = 0,6250; P_0 = 0,02208; C = 0,2274; L_q = 0,3790; W_q = 0,51 m; P(W_q&gt;5m) = 0,0240; TC_L = 423,87. c = 7: rho = 0,5357; C = 0,1029; W_q = 0,16 m; P(W_q&gt;5m) = 0,0040; TC_L = 466,06. c = 8: rho = 0,4688; C = 0,0427; W_q = 0,05 m; TC_L = 513,63.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembandingan keputusan: biaya minimum di $c = 5$ ($TC_L = 404,06$); SLA 95% $\le 5$ menit terpenuhi mulai $c = 6$ ($SL = 97,60\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) periksa selisih biaya antara c = 5 dan c = 6 (Rp19.810/jam); (2) periksa lonjakan kinerja SLA dari 86,77% ke 97,60%; (3) dokumentasikan alasan memilih c = 6 bila SLA bersifat wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan jumlah loket dari 5 ke 4 menghancurkan kualitas layanan (W_q melonjak 9 kali dari 1,85 ke 17,30 menit) sekaligus menaikkan biaya total 73,7%. Latihan: hitung nilai TC_Lq untuk seluruh baris c = 4 sampai 8.</p>
  <h4>Batas Cakupan</h4><p>Biaya c_s dan c_w menggunakan basis ribuan rupiah per jam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konflik klasik antara c<em>_biaya dan c</em>_SLA seperti dijelaskan di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memilih c = 5 tanpa menyadari bahwa 13,23% penumpang akan menunggu lebih dari 5 menit.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi risiko luapan ruang antrean terminal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang panjang antrean melampaui batas kapasitas tiang pembatas (stanchion) terminal. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang panjang antrean melampaui batas kapasitas tiang pembatas (stanchion) terminal. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pada c = 5 (rho = 0,75, C = 0,4618), peluang lebih dari 6 penumpang antre adalah 0,4618 * 0,75^7 = 0,0616 (6,16%). Pada c = 6 (rho = 0,625, C = 0,2274), peluang lebih dari 6 penumpang antre jatuh ke 0,2274 * 0,625^7 = 0,0085 (0,85%). Penurunan risiko luapan ini sangat krusial agar jalur pejalan kaki utama bandara tidak tersumbat. Kapasitas ruang tunggu fisik tetap diuji terhadap skenario kedatangan rombongan.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(N_q \gt K) = C(c, a)\, \rho^{K+1}$ untuk pendekatan batas luapan ruang tunggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan fisik: (1) ukur kapasitas maksimum jalur ular K (misal 10 orang); (2) hitung P(N_q &gt; K) pada c = 5 dan c = 6; (3) laporkan persentase waktu jalur berpotensi meluap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada c = 4 (rho = 0,9375, C = 0,8650), peluang antrean melebihi 10 orang sangat tinggi (42,5%), sehingga antrean hampir pasti membludak ke luar pembatas. Latihan: hitung P(N_q &gt; 10) untuk c = 5 dan c = 6.</p>
  <h4>Batas Cakupan</h4><p>Jika antrean meluap ke titik penumpang berpindah ke maskapai lain atau ditolak masuk, gunakan model M/M/c/K (Buku 32).</p>
  <h4>Keterkaitan</h4><p>Memperkuat justifikasi memilih c = 6 pada studi kasus bandara.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dimensi fisik ruang tunggu hanya karena rata-rata L_q = 1,39 penumpang terlihat kecil.</p>
  </details>
  <details>
  <summary><h3>D. Uji sensitivitas kenaikan penumpang +15% saat musim liburan</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan loket c = 5 dan c = 6 ketika arus penumpang melonjak pada puncak musim liburan. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan loket c = 5 dan c = 6 ketika arus penumpang melonjak pada puncak musim liburan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Jika lambda naik 15% menjadi 51,75 penumpang/jam (a = 4,3125), maka c = 4 langsung tidak stabil. Pada c = 5, utilisasi melompat ke rho = 0,8625 (zona rawan siku tajam). Pada c = 6, utilisasi tetap aman di rho = 0,7188 sehingga layanan tidak runtuh. Dengan demikian c = 6 memberikan perlindungan musiman yang sangat baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban puncak liburan: $\lambda' = 1,15 \times 45 = 51,75$/jam $\implies a' = 4,3125$ Erlang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah stress test: (1) hitung rho baru untuk c = 5, 6, 7; (2) periksa apakah rho masih &lt;= 0,80; (3) siapkan loket cadangan c = 7 sebagai kontingensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario liburan membuktikan bahwa keputusan hemat c = 5 mudah terjebak lonjakan keluhan, sementara c = 6 tetap stabil dengan margin kapasitas 20,25 penumpang/jam. Latihan: hitung c_min jika arus mudik naik 35%.</p>
  <h4>Batas Cakupan</h4><p>Lonjakan mendadak akibat pembatalan penerbangan memerlukan simulasi transien pada Buku 33.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung analisis sensitivitas Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan loket musim liburan menggunakan rata-rata tahunan biasa.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi eksekutif pembukaan loket bandara</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dokumen keputusan final untuk manajer stasiun bandara beserta alternatif penggunaan loket cadangan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dokumen keputusan final untuk manajer stasiun bandara beserta alternatif penggunaan loket cadangan. [S2]</p>
  <h4>Poin bahasan</h4><p>Tetapkan c = 6 loket sebagai standar operasional gelombang keberangkatan normal (SL 97,60%, W_q = 0,51 menit). Selisih biaya terhadap c = 5 hanya Rp19.810/jam namun membeli kepatuhan SLA penuh dan ketahanan liburan. Pertahankan loket ke-7 dalam kondisi siaga untuk mengantisipasi penundaan penerbangan beruntun. Tinjau ulang kecepatan mu tiap semester setelah pembaruan kios bagasi mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan keputusan: $c^*_{\text{operasional}} = 6$, cadangan siaga $= 1$, $TC_L(6) = 423,87$ (ribuan Rp/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan kasus: (1) sajikan ringkasan metrik utama dalam 3 baris; (2) jelaskan trade-off biaya vs. SLA secara jujur; (3) tetapkan protokol pemicu pembukaan loket ke-7.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan akhir dapat langsung disalin ke jadwal shift harian stasiun bandara dengan menambahkan faktor shrinkage staf sesuai Bab 17D. Latihan: susun protokol satu kalimat kapan supervisor wajib membuka loket ke-7.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengalokasian loket lintas banyak maskapai dengan prioritas kelas bisnis.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup studi kasus utama sebelum studi kasus pusat panggilan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rekomendasi tanpa menyebut asumsi batas berlakunya model.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Pusat Panggilan dan Layanan Pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan model M/M/c Erlang-C pada skala yang lebih besar untuk perencanaan agen pusat panggilan modern berbasis target 80/20.</p>
  <details>
  <summary><h3>A. Pemodelan panggilan masuk dan target SLA 80/20</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan parameter model dari metrik standar call center (AHT, volume panggilan, dan target 80/20). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan parameter model dari metrik standar call center (AHT, volume panggilan, dan target 80/20). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Volume panggilan masuk dinyatakan dalam lambda = 50 panggilan/jam. Average Handle Time (AHT = waktu bicara + wrap-up) adalah 5 menit sehingga mu = 12 panggilan/jam. Beban ditawarkan a = 50/12 = 4,1667 Erlang sehingga c_min = 5 agen. Target SLA klasik 80/20 menuntut minimal 80% panggilan dijawab dalam &lt;= 20 detik (1/180 jam).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi AHT dan SLA: $\mu = \frac{60}{\text{AHT (menit)}}$, $t_0 = \frac{20}{3600} = \frac{1}{180}\text{ jam}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyiapan: (1) pastikan AHT mencakup waktu administrasi pasca-panggilan (ACW); (2) hitung a = lambda/mu; (3) konversi target detik ke satuan jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus a = 4,1667, c = 5 memiliki rho = 0,8333 dan C = 0,6202, sementara c = 6 memiliki rho = 0,6944 dan C = 0,3271. Latihan: hitung P(W_q &lt;= 20 detik) untuk c = 5 dan c = 6.</p>
  <h4>Batas Cakupan</h4><p>Model Erlang-C dasar belum menghitung panggilan yang ditutup penelepon sebelum terjawab (abandonment).</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus SLA Bab 9A-C pada konteks telekomunikasi standar.</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu bicara murni tanpa memasukkan waktu wrap-up setelah telepon ditutup.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi jumlah agen c = 5 sampai c = 8 terhadap SLA</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan utilisasi, peluang menunggu, dan pencapaian SLA 80/20 lintas kandidat jumlah agen. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan utilisasi, peluang menunggu, dan pencapaian SLA 80/20 lintas kandidat jumlah agen. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pada c = 5: rho = 0,8333; C = 0,6202; L_q = 3,1007; W_q = 3,72 menit; c*mu - lambda = 10/jam. Pada c = 6: rho = 0,6944; C = 0,3271; L_q = 0,7434; W_q = 0,89 menit; c*mu - lambda = 22/jam. Untuk t_0 = 20 detik (1/180 jam): exp(-10/180) = 0,9460 dan exp(-22/180) = 0,8849. SL(5) = 1 - 0,6202<em>0,9460 = 41,3% (gagal); SL(6) = 1 - 0,3271</em>0,8849 = 71,1% (masih di bawah 80%!).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji SLA 80/20: $c = 5 \to 41,3\%$, $c = 6 \to 71,1\%$, sehingga perlu dinaikkan ke $c = 7$ atau lebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) hitung C(7, 4,1667) dan exp(-34/180); (2) pastikan SL(7) &gt;= 80%; (3) laporkan persentase occupancy (rho) agar agen tidak kelelahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menetapkan c = 6 terlihat bagus di rata-rata W_q (0,89 menit), tetapi gagal mencapai standar 80% dijawab dalam 20 detik (hanya 71,1%). Latihan: hitung nilai eksak SL(7) untuk kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Standar Erlang-C memberi hasil agak konservatif karena dalam realitas sebagian kecil penelepon menutup telepon (abandonment).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa metrik rata-rata W_q saja tidak cukup bagi pusat panggilan.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila W_q = 0,89 menit (53 detik), target 80/20 otomatis mudah dicapai.</p>
  </details>
  <details>
  <summary><h3>C. Dampak penggabungan dua pusat panggilan regional</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan skala ekonomi luar biasa ketika dua antrean identik (masing-masing lambda = 50/jam) digabung menjadi lambda = 100/jam. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan skala ekonomi luar biasa ketika dua antrean identik (masing-masing lambda = 50/jam) digabung menjadi lambda = 100/jam. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Jika dua tim bekerja terpisah, masing-masing butuh c agen sendiri sehingga total 2*c. Ketika panggilan dirutekan ke satu pool nasional (lambda = 100/jam, mu = 12/jam, a = 8,3333 Erlang), jumlah agen total yang dibutuhkan lebih kecil dari 2*c. Penghematan agen ini muncul murni dari fenomena pooling tanpa menurunkan target SLA 80/20. Tingkat keterisian (occupancy) agen pun meningkat sehingga lebih efisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ekonomi pusat panggilan: $c_{\text{gabung}}(2a) \lt 2\, c_{\text{pisah}}(a)$ pada target SLA identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah demonstrasi: (1) tentukan c<em> untuk a = 4,1667 pada SLA 80/20; (2) kalikan 2 untuk total terpisah; (3) cari c</em> untuk a = 8,3333 pada SLA 80/20; (4) hitung penghematan agen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kantor terpisah yang masing-masing menuntut 7 agen (total 14 agen) dapat dilayani dengan SLA setara hanya oleh 12 atau 13 agen dalam satu pool bersama. Latihan: hitung penghematan biaya tahunan (2.000 jam/tahun, Rp45.000/jam) per 1 agen yang dihemat.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kedua tim menguasai bahasa dan produk yang sama.</p>
  <h4>Keterkaitan</h4><p>Penerapan skala ekonomi antrean Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggabungkan dua pusat panggilan tidak akan menghemat staf karena volume totalnya sama.</p>
  </details>
  <details>
  <summary><h3>D. Konversi agen aktif Erlang-C menjadi agen terjadwal (shrinkage)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah agen total yang harus direkrut/dijadwalkan setelah memperhitungkan shrinkage realistis pusat panggilan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah agen total yang harus direkrut/dijadwalkan setelah memperhitungkan shrinkage realistis pusat panggilan. [S2]</p>
  <h4>Poin bahasan</h4><p>Agen aktif hasil Erlang-C (sebut c*) adalah jumlah agen yang wajib berada dalam status ready/talking. Dengan shrinkage pusat panggilan tipikal s = 25-30% (istirahat, briefing, izin, kendala PC), jumlah terjadwal lebih besar. Menghindari faktor shrinkage adalah penyebab nomor satu kegagalan SLA saat hari pertama operasional. Dokumentasikan rincian shrinkage agar transparan bagi divisi HR dan keuangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah terjadwal: $c_{\text{jadwal}} = \lceil c^* / (1 - s) \rceil$. Misal $c^* = 7, s = 0,25 \implies \lceil 9,33 \rceil = 10$ agen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pisahkan komponen shrinkage internal (istirahat, rapat) dan eksternal (sakit, cuti); (2) hitung s total; (3) konversi c* menjadi c_jadwal per blok jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila manajemen hanya merekrut 7 agen untuk kebutuhan aktif c<em> = 7, maka saat 2 orang istirahat dan izin, tinggal 5 agen aktif sehingga SLA runtuh ke 41,3%. Latihan: hitung c_jadwal untuk c</em> = 12 dan s = 28%.</p>
  <h4>Batas Cakupan</h4><p>Shrinkage dapat bervariasi antar-musim sehingga perlu diukur ulang tiap kuartal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus shrinkage dari Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan anggaran biaya jadwal terhadap c* murni tanpa shrinkage.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Erlang-C pada fenomena abandonment (Erlang-A)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual mengapa model Erlang-C cenderung overstaffing ketika penelepon sering menutup telepon. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual mengapa model Erlang-C cenderung overstaffing ketika penelepon sering menutup telepon. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Pada Erlang-C diasumsikan penelepon memiliki kesabaran tak terbatas dan tidak pernah menutup telepon. Dalam kenyataan, sebagian penelepon pergi (reneging/abandonment) setelah menunggu 1-3 menit. Model Erlang-A (Palm) menambahkan laju ketidaksabaran theta pada setiap pelanggan yang sedang antre. Erlang-C tetap berguna sebagai batas atas konservatif dan titik awal yang kuat sebelum beralih ke Erlang-A atau simulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kematian keadaan $n \gt c$ pada Erlang-A: $\mu_n = c\mu + (n - c)\theta$, dengan $\theta$ adalah laju meninggalkan antrean.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) ukur persentase abandonment rate dari laporan sistem telepon; (2) jika di bawah 2%, Erlang-C sudah sangat akurat; (3) jika di atas 5-10%, pertimbangkan Erlang-A atau simulasi di Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hotline dukungan teknis darurat dengan abandonment 1%, rekomendasi Erlang-C hampir identik dengan realitas. Latihan: sebutkan dua dampak bisnis jika abandonment rate mencapai 12%.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh rumus analitik Erlang-A tidak dibahas di Buku 31; rujuk Buku 32-33 untuk pemodelan pelanggan keluar antrean.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan batas validitas model menuju Buku 32 dan Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rekomendasi Erlang-C mentah pada call center yang tingkat abandon-nya mencapai 20%.</p>
  </details>
  <details>
  <summary><h3>F. Dasbor pemantauan SLA dan biaya pusat panggilan</h3></summary>
  <p><strong>Catatan:</strong> Merancang indikator kunci harian (KPI) yang menghubungkan prediksi model M/M/c dengan kinerja tim harian. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang indikator kunci harian (KPI) yang menghubungkan prediksi model M/M/c dengan kinerja tim harian. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>KPI layanan: SL aktual (%), ASA (Average Speed of Answer = W_q), dan occupancy agen (rho). KPI efisiensi: kesesuaian jadwal (schedule adherence) dan biaya per panggilan terjawab. KPI kesehatan model: deviasi volume lambda aktual vs. prakiraan serta deviasi AHT aktual vs. target. Visualisasi KPI memudahkan supervisi mengambil tindakan real-time saat lonjakan panggilan terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya per panggilan (cost per call): $CPC = \frac{c_{\text{jadwal}} \cdot c_s}{\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi harian: (1) pantau SL per interval 30 menit; (2) cek occupancy agar tidak melampaui 85-90% berkepanjangan; (3) hitung CPC akhir hari; (4) simpan log untuk kalibrasi prakiraan minggu depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 50 panggilan/jam, c_jadwal = 10, c_s = Rp45.000/jam, biaya per panggilan adalah Rp9.000/panggilan. Latihan: hitung perubahan CPC jika penggabungan pool menurunkan c_jadwal dari 20 menjadi 17 untuk 100 panggilan/jam.</p>
  <h4>Batas Cakupan</h4><p>Fokus metrik terbatas pada efisiensi operasional antrean, belum mencakup skor kepuasan resolusi masalah (FCR).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional studi kasus pusat panggilan.</p>
  <h4>Kesalahan umum</h4><p>Mengejar biaya per panggilan serendah mungkin hingga occupancy agen menembus 95% dan memicu burnout.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar Periksa Validasi Model dan Transisi ke Buku 32</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa audit model M/M/c, ringkasan rumus kunci, batas keabsahan, dan peta transisi menuju Buku 32.</p>
  <details>
  <summary><h3>A. Ringkasan terpadu seluruh rumus kunci M/M/c</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu lembar contekan (cheat sheet) akurat seluruh rumus dari beban a hingga fungsi biaya TC(c). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu lembar contekan (cheat sheet) akurat seluruh rumus dari beban a hingga fungsi biaya TC(c). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Parameter dasar: a = lambda/mu, rho = a/c &lt; 1, c_min = floor(a) + 1. Peluang: P_0 (rekursif atau penjumlahan), Erlang-C C(c, a) = (a^c / (c!<em>(1-rho))) </em> P_0. Rata-rata: L_q = C*rho/(1-rho), L = L_q + a, W_q = L_q/lambda, W = W_q + 1/mu. Distribusi &amp; biaya: P(W_q &gt; t) = C<em>exp(-(c</em>mu - lambda)<em>t), TC_L = c</em>c_s + c_w<em>L, TC_Lq = c</em>c_s + c_w*L_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas verifikasi cepat: $L - L_q = a$, $W - W_q = 1/\mu$, dan $0 \lt C(c, a) \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penggunaan: (1) pastikan semua satuan seragam sebelum substitusi; (2) verifikasi rho &lt; 1; (3) cek silang keempat metrik Little; (4) simpan presisi penuh hingga tampilan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar ringkasan ini dapat dipakai sebagai panduan referensi cepat bagi analis saat memeriksa laporan kapasitas baru. Latihan: tuliskan rumus rekursi Erlang-B ke Erlang-C dari ingatan lalu verifikasi dengan Bab 5C.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk model M/M/c/infty/infty/FCFS stasioner.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa memeriksa syarat domain rho &lt; 1 dan asumsi eksponensial.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa audit asumsi sebelum penerapan nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 butir verifikasi teknis sebelum rekomendasi c* dijalankan pada sistem nyata. [S1] [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 8 butir verifikasi teknis sebelum rekomendasi c* dijalankan pada sistem nyata. [S1] [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Cek 1-2: homogenitas laju kedatangan lambda dalam blok waktu serta independensi kedatangan Poisson. Cek 3-4: keseragaman kecepatan mu antar-pelayan dan koefisien variasi waktu layanan C_s mendekati 1. Cek 5-6: tidak ada batas ruang tunggu K yang sering tercapai dan tidak ada penolakan/keluar antrean signifikan. Cek 7-8: keseragaman satuan waktu dan biaya, serta penerapan faktor shrinkage dalam penjadwalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan: minimal 7 dari 8 butir terpenuhi agar rekomendasi $M/M/c$ dapat diandalkan tanpa simulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) beri tanda Lulus/Catatan pada tiap butir; (2) untuk butir gagal, catat arah bias (optimistis atau pesimistis); (3) bila 2+ butir kritis gagal, eskalasi ke Buku 32 atau Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ruang tunggu hanya memuat 4 kursi dan sering penuh, butir 5 gagal sehingga model M/M/c tidak lagi akurat dan wajib pindah ke M/M/c/K. Latihan: lakukan audit 8 butir pada kasus kantin atau klinik terdekat Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji statistik goodness-of-fit formal (seperti Kolmogorov-Smirnov atau Chi-kuadrat pada Buku 33).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kendali mutu dari Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan rekomendasi mahal berdasarkan satu kali perhitungan tanpa mengisi daftar periksa asumsi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi numerik mandiri lintas kasus uji</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tiga pasangan angka uji baku (unit test) untuk memvalidasi kalkulator atau skrip Python pembaca. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan tiga pasangan angka uji baku (unit test) untuk memvalidasi kalkulator atau skrip Python pembaca. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Kasus uji 1 (M/M/2): lambda = 6, mu = 4, c = 2 menghasilkan P_0 = 0,14286; C = 0,64286; L_q = 1,9286; W_q = 19,29 m. Kasus uji 2 (M/M/3): lambda = 12, mu = 5, c = 3 menghasilkan P_0 = 0,05618; C = 0,64719; L_q = 2,5888; W_q = 12,94 m. Kasus uji 3 (M/M/5): lambda = 24, mu = 6, c = 5 menghasilkan P_0 = 0,01299; C = 0,55411; L_q = 2,2165; W_q = 5,54 m. Setiap skrip/spreadsheet buatan pembaca harus mampu mereproduksi ketiga kasus uji hingga 4 angka desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi uji unit: galat absolut $|x_{\text{uji}} - x_{\text{acuan}}| \le 0,0001$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: (1) masukkan ketiga set parameter ke kalkulator Anda; (2) cocokkan P_0, C, L_q, dan W_q; (3) uji pula kasus tak stabil (misal lambda = 20, mu = 5, c = 4) untuk memastikan pesan peringatan muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan unit test otomatis mencegah munculnya kembali bug <code>range(c+1)</code> atau kesalahan pembagian satuan menit-jam. Latihan: tambahkan kasus uji ke-4 yaitu M/M/4 dengan lambda = 20, mu = 6.</p>
  <h4>Batas Cakupan</h4><p>Nilai acuan dibulatkan ke 5 desimal untuk P_0 dan C, serta 4 desimal untuk L_q.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi implementasi praktis dari Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalkulator baru langsung pada data perusahaan tanpa mengujinya pada kasus acuan.</p>
  </details>
  <details>
  <summary><h3>D. Kapan model M/M/c harus diganti dengan model kapasitas terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanda-tanda operasional ketika asumsi ruang tunggu tak terbatas tidak lagi masuk akal. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tanda-tanda operasional ketika asumsi ruang tunggu tak terbatas tidak lagi masuk akal. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Antrean fisik sering membentur dinding, tempat parkir, atau batas saluran telepon (busy signal). Pelanggan menolak masuk saat melihat antrean penuh (balking) atau keluar antrean di tengah jalan (reneging). Populasi pelanggan bersifat kecil dan terbatas (misal 6 mesin di bengkel yang dilayani 2 teknisi). Dalam ketiga situasi tersebut, M/M/c selalu melebih-lebihkan antrean dan gagal mengukur laju kehilangan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator eskalasi: bila $P(N \gt K) \gt 5\%$ pada ruang fisik $K$, wajib beralih ke model $M/M/c/K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan transisi: (1) ukur batas maksimum kapasitas sistem K; (2) hitung P(N &gt; K) dari M/M/c; (3) jika &gt; 5%, pindahkan analisis ke model berkapasitas terbatas (Buku 32).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel mobil hanya memiliki 8 slot parkir antre di halaman. Ketika slot penuh, pelanggan baru langsung pergi ke bengkel lain. Latihan: sebutkan perbedaan antara laju kedatangan lambda dan laju masuk efektif lambda_eff pada situasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Detail penurunan rumus M/M/c/K dan populasi hingga N dibahas penuh pada Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan eksplisit menuju Buku 32 (Antrean Berkapasitas Terbatas).</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa memakai rumus Erlang-C pada klinik berkapasitas 5 tempat tidur atau server dengan batas koneksi maksimal.</p>
  </details>
  <details>
  <summary><h3>E. Peta transisi ke Buku 32, Buku 33, dan Buku 34</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi pengetahuan pembaca setelah menamatkan Buku 31 terhadap buku lanjutan pada rumpun 05. [S1] [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi pengetahuan pembaca setelah menamatkan Buku 31 terhadap buku lanjutan pada rumpun 05. [S1] [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Buku 32 membahas sistem berkapasitas terbatas (M/M/1/K, M/M/c/K, Erlang-B M/M/c/c) dan populasi terbatas (finite-source). Buku 33 membahas simulasi peristiwa diskret untuk sistem non-Markov, jaringan kompleks, jadwal berubah waktu, dan prioritas. Buku 34 membahas simulasi Monte Carlo dan pembangkitan bilangan acak untuk ketidakpastian parameter. Buku 35-36 memperluas analisis ke model inventori serta penggantian dan pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur penguasaan rumpun 05: $\text{Buku 29} \to \text{Buku 30} \to \text{Buku 31} \to \text{Buku 32} \to \text{Buku 33} \to \text{Buku 34}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan belajar: (1) pastikan mampu mengerjakan seluruh unit test Buku 31; (2) identifikasi apakah sistem nyata Anda terikat kapasitas K (lanjut Buku 32) atau non-Markov/dinamis (lanjut Buku 33).</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang analis pusat panggilan dapat langsung menerapkan Buku 31 untuk shift normal lalu berpindah ke Buku 32 untuk mengukur kebutuhan jalur telepon (trunk line) dengan Erlang-B. Latihan: petakan satu masalah nyata di tempat kerja Anda ke buku lanjutan yang paling tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail teknis isi Buku 32-36 selain ruang lingkup pengantarnya.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesinambungan utuh seri rumpun 05 Model Antrean, Simulasi, dan Inventori.</p>
  <h4>Kesalahan umum</h4><p>Berhenti belajar pada M/M/c lalu memaksakannya pada seluruh masalah stokastik operasional.</p>
  </details>
  <details>
  <summary><h3>F. Penutup dan kesiapan memproduksi model operasional</h3></summary>
  <p><strong>Catatan:</strong> Menutup Blueprint Buku 31 dengan panduan singkat penerapan praktis dan standar etika penyajian hasil analitik. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Blueprint Buku 31 dengan panduan singkat penerapan praktis dan standar etika penyajian hasil analitik. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Selalu sajikan ketidakpastian, asumsi, dan batas cakupan secara jujur berdampingan dengan angka rekomendasi c*. Transparansi rumus dan unit test memudahkan audit ulang oleh tim keuangan maupun operasional. Kombinasi analisis kuantitatif M/M/c dan pertimbangan manusiawi (kelelahan staf, aksesibilitas pelanggan) menghasilkan keputusan terbaik. Buku 31 tuntas sebagai acuan utuh bagi penulisan naskah buku ajar dan panduan praktis M/M/c.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pelaporan: akurasi numerik + keterbukaan asumsi + alternatif skenario (hemat, seimbang, aman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah akhir proyek: (1) jalankan audit daftar periksa 8 butir; (2) lampirkan tabel dan grafik multi-skenario; (3) cantumkan aturan pemicu buka-tutup pelayan; (4) jadwalkan tinjauan berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menguasai buku ini, pembaca mampu menilai apakah menambah 1 pelayan benar-benar menguntungkan secara finansial dan layanan, atau justru perlu merombak proses agar mu meningkat. Latihan: tulis ringkasan satu paragraf mengenai pelajaran terpenting dari perbandingan pooling M/M/c.</p>
  <h4>Batas Cakupan</h4><p>Blueprint ini merupakan rancangan cetak biru struktur buku dan bukan naskah buku jadi.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 20 bab Blueprint Buku 31 secara koheren.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka rekomendasi tunggal seolah-olah bebas risiko dan pasti benar di segala situasi.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini terverifikasi dan dirujuk dengan penanda <code>[S1]</code> hingga <code>[S3]</code> pada subbab terkait.</p>
<ul>
  <li><strong>[S1]</strong> Shortle, J. F., Thompson, J. M., Gross, D., &amp; Harris, C. M. (2018). <em>Fundamentals of Queueing Theory</em> (ed. ke-5). John Wiley &amp; Sons. ISBN <code>978-1-118-94352-6</code>. URL: https://www.wiley.com/en-us/shop/general-introductory-statistics/fundamentals-of-queueing-theory-5th-edition-p-9781118943526</li>
  <li><strong>[S2]</strong> Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (ed. ke-11). McGraw-Hill Education. ISBN <code>978-1-259-87299-0</code>. URL: https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf</li>
  <li><strong>[S3]</strong> Law, A. M. (2015). <em>Simulation Modeling and Analysis</em> (ed. ke-5). McGraw-Hill Education. ISBN <code>978-0-07-340132-4</code>. URL: https://www.mheducation.com/highered/product/simulation-modeling-and-analysis-law.html</li>
</ul>
</details>
