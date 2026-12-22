<h1>Regresi Polinomial, Transformasi, dan Model Nonlinier</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Posisi Seri:</strong> 01. Matematika / 11. Statistika / 05. Regresi dan Korelasi (Buku 23).</p>
<p><strong>Batas Cakupan:</strong> regresi polinomial, transformasi variabel, dan kurva tumbuh nonlinier untuk data tunggal. Regresi linier baku menjadi milik Buku 19 sampai 21, sedangkan optimasi dan pemodelan deterministik menjadi milik cabang Matematika Terapan.</p>
<p><strong>Ringkasan Dataset Terverifikasi:</strong> Dataset A (Kuadratik pupuk kg/ha vs hasil panen ton/ha, $n=7$, $\hat{y}=2{,}0429+0{,}10446x-0{,}000670x^2$, $R^2=0{,}9985$, $SSE=0{,}0186$, optimum $x^*=78{,}00$ kg/ha dengan $y^*=6{,}12$ ton/ha); Dataset B (Eksponensial, $n=6$, $\ln(y)=2{,}3024+0{,}3000x$, $R^2_{\log}=1{,}0000$, $a=9{,}9985$, $b=0{,}3000$, $t_2=2{,}31$); Dataset C (Michaelis-Menten / resiprokal Lineweaver-Burk, $n=5$, $1/y=0{,}1001+4{,}0092(1/x)$, $V_{\max}=9{,}99$, $K_m=40{,}05$); Dataset D (Pemusatan $x_c=x-60$, $\hat{y}=5{,}9000+0{,}02411x_c-0{,}000670x_c^2$, $R^2=0{,}9985$).</p>

<details>
<summary><h2>Bab 1: Gagasan regresi tak lurus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mengenali pola melengkung, memahami keterbatasan regresi linear, dan memilih pendekatan nonlinier yang sesuai.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 6 subbab terstruktur mengenai gagasan regresi tak lurus.</p>
<details>
<summary><h3>A. Pola melengkung pada data</h3></summary>
<p><strong>Catatan:</strong> Pola melengkung muncul ketika perubahan respons tidak konstan sepanjang rentang prediktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali pola kurva melalui sebaran data dan perubahan respons.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pola melengkung menunjukkan perubahan respons yang tidak konstan sepanjang rentang prediktor.</li>
  <li>Sebaran titik membantu membedakan tren kurva dari variasi acak pengamatan.</li>
  <li>Pengetahuan konteks menentukan apakah kelengkungan masuk akal secara substantif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$m(x)=E(Y\mid X=x)$ menyatakan respons rerata bersyarat yang dapat berubah melengkung terhadap $x$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$m(x)=\beta_0+\beta_1x+\beta_2x^2$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A menghubungkan pupuk dengan hasil panen: x=[0,20,40,60,80,100,120], y=[2,1; 3,8; 5,1; 5,9; 6,2; 5,8; 4,9]. Pola hasil meningkat lalu menurun. <strong>Latihan pembaca (1A):</strong> Buat sketsa sebaran untuk x=[0,2,4,6,8] dan y=[1,5; 3,1; 4,0; 3,4; 1,8], lalu tandai arah kelengkungan.</p>
<h4>Batas Cakupan</h4>
<p>Pola visual saja tidak membuktikan bentuk fungsi atau hubungan kausal.</p>
<h4>Keterkaitan</h4>
<p>Pengenalan pola menjadi dasar membandingkan model garis dengan kurva.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap penyimpangan kecil dari garis sebagai bukti kuat kelengkungan.</p>
</details>
<details>
<summary><h3>B. Kegagalan garis lurus pada kurva</h3></summary>
<p><strong>Catatan:</strong> Garis lurus dapat merangkum tren umum tetapi gagal menangkap perubahan sistematis pada kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa model linear sederhana tidak memadai untuk pola melengkung.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model garis lurus memaksakan kemiringan konstan pada seluruh rentang prediktor.</li>
  <li>Kelengkungan sistematis menghasilkan kesalahan prediksi dengan arah yang teratur.</li>
  <li>Ekstrapolasi linear dapat menghasilkan prediksi yang tidak masuk akal secara ilmiah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$E(Y\mid X=x)=\beta_0+\beta_1x$ menetapkan perubahan rerata konstan per satuan $x$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat y=\hat\beta_0+\hat\beta_1x$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kecenderungan hasil naik lalu turun bertentangan dengan kemiringan konstan model garis lurus. <strong>Latihan pembaca (1B):</strong> Untuk x=[0,1,2,3,4] dan y=[1,3,4,3,1], jelaskan dua pola residual yang mungkin muncul dari garis lurus.</p>
<h4>Batas Cakupan</h4>
<p>Kegagalan garis lurus tidak menentukan model kurva yang paling tepat.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan kegagalan linear memotivasi pemilihan polinomial atau transformasi.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan model terbaik hanya dari koefisien determinasi tanpa memeriksa pola residual.</p>
</details>
<details>
<summary><h3>C. Dua jalur: polinomial vs transformasi</h3></summary>
<p><strong>Catatan:</strong> Polinomial mempertahankan skala respons, sedangkan transformasi dapat meluruskan hubungan tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan penggunaan suku polinomial dari transformasi variabel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Suku polinomial menambahkan kelengkungan tanpa mengubah skala respons terukur.</li>
  <li>Transformasi variabel dapat mengubah bentuk hubungan serta interpretasi koefisien.</li>
  <li>Pemilihan jalur mempertimbangkan mekanisme, residual, dan kemudahan penjelasan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\ln(Y)=\alpha+\beta x$ menyatakan bentuk linear setelah respons positif ditransformasi logaritmik (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Polinomial: $\hat y=\beta_0+\beta_1x+\beta_2x^2$; transformasi: $\ln(\hat y)=\alpha+\beta x$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A menghasilkan y_hat = 2,0429 + 0,10446x - 0,000670x^2; R^2=0,9985, SSE=0,0186, dengan puncak x*=78,00 kg/ha dan y*=6,12 ton/ha. Dataset B memiliki ln(y)=2,3024 + 0,3000x (R^2_log=1,0000), a=9,9985, b=0,3000, t_2=2,31. <strong>Latihan pembaca (1C):</strong> Untuk x=[0,1,2,3] dan y=[4,6,9,14], bandingkan secara konseptual model kuadratik dengan model log respons.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi dapat mengubah bobot kesalahan dan memerlukan interpretasi kembali pada skala asli.</p>
<h4>Keterkaitan</h4>
<p>Kedua jalur menyediakan bentuk alternatif setelah pola kurva teridentifikasi.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan R kuadrat dari skala respons berbeda seolah-olah langsung setara.</p>
</details>
<details>
<summary><h3>D. Visualisasi sisa untuk deteksi lengkung</h3></summary>
<p><strong>Catatan:</strong> Residual yang diplot terhadap prediktor dapat mengungkap struktur kurva yang terlewat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan grafik residual untuk menilai kecukupan bentuk model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Residual positif dan negatif bergantian acak mendukung kecukupan bentuk rerata.</li>
  <li>Pola lengkung residual mengindikasikan struktur sistematis belum tertangkap model.</li>
  <li>Sebaran residual melebar dapat menandakan varians tidak konstan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$e_i=y_i-\hat y_i$ adalah selisih respons teramati dan prediksi model (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$e_i=y_i-\hat y_i$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, pemusatan x_c = x - 60 memberi y_hat = 5,9000 + 0,02411x_c - 0,000670x_c^2; R^2 tetap 0,9985. <strong>Latihan pembaca (1D):</strong> Untuk prediksi [2,4,6,8] dan observasi [2,5,5,9], hitung residual lalu periksa tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Grafik residual tidak menggantikan validasi prediksi atau pemeriksaan asumsi lain.</p>
<h4>Keterkaitan</h4>
<p>Grafik ini membantu menilai apakah polinomial atau transformasi memperbaiki pola.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan residual acak hanya berdasarkan satu atau dua titik ekstrem.</p>
</details>
<details>
<summary><h3>E. Batas cakupan terhadap Buku 19–21</h3></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi awal dan membatasi pembahasan sebelum metode lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan batas materi agar pembaca memahami urutan pembahasan berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bab ini mengenalkan bentuk kurva tanpa menurunkan seluruh prosedur inferensial.</li>
  <li>Pemodelan lanjutan memerlukan diagnostik, validasi, dan pertimbangan desain penelitian.</li>
  <li>Pembahasan khusus pada Buku 19–21 tidak diulang sebagai materi utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathcal{M}=\{m(x): m\text{ merupakan bentuk rerata yang dipertimbangkan}\}$ menandai himpunan model kandidat (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\text{cakupan bab}=\text{pengenalan pola} + \text{pilihan bentuk} + \text{diagnostik awal}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset C mengilustrasikan kurva jenuh: x=[10,20,40,80,160], y=[2,0; 3,3; 5,0; 6,7; 8,0]; 1/y = 0,1001 + 4,0092(1/x), V_max=9,99, K_m=40,05. Contoh ini hanya memperkenalkan transformasi resiprokal Lineweaver-Burk. <strong>Latihan pembaca (1E):</strong> Dengan x=[5,10,20] dan y=[2,4,7], tuliskan satu pertanyaan diagnostik untuk bab lanjutan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak merinci inferensi, pemilihan otomatis, atau validasi model tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini berdiri di atas fondasi regresi linear sederhana dan berganda pada Buku 19–21 serta menyiapkan pembaca menuju bab-bab pemodelan nonlinier berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengenalan bentuk kurva sudah mencakup seluruh analisis nonlinier.</p>
</details>
<details>
<summary><h3>F. Diagnostik visual awal sebelum memilih keluarga kurva</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan visual terstruktur mencegah pemaksaan model polinomial pada pola yang sebenarnya asimtotik atau eksponensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan gejala kelengkungan kuadratik, eksponensial, dan kejenuhan secara kualitatif dari grafik sebar sebelum memasang persamaan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Periksa apakah kurva berbalik arah (titik puncak atau lembah) atau naik monotonik.</li>
  <li>Amati apakah laju kenaikan melambat mendekati batas mendatar (asimtot) atau justru melejit cepat.</li>
  <li>Catat keberadaan pencilan tunggal yang dapat menciptakan ilusi kelengkungan pada data kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Secara kualitatif, pola puncak tunggal mengisyaratkan bentuk kuadratik, perubahan multiplikatif mengisyaratkan eksponensial, sedangkan pendekatan batas mendatar mengisyaratkan model saturasi seperti Michaelis-Menten atau logistik (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Buat diagram pencar $(x_i,y_i)$ dengan skala sumbu yang proporsional. Langkah 2: Tandai apakah arah kemiringan berubah tanda di dalam rentang data. Langkah 3: Bandingkan pola kanan-ujung apakah melandai, terus menanjak, atau turun kembali. Langkah 4: Catat 2 kandidat keluarga model untuk dibandingkan pada bab berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika hasil panen meningkat pada dosis pupuk 0–80 kg/ha lalu mulai menurun pada 100–120 kg/ha, kandidat pertama yang wajar adalah kuadratik, bukan eksponensial. <strong>Latihan pembaca (1F):</strong> Sebuah data menunjukkan pertumbuhan jumlah bakteri melesat dua kali lipat setiap 2 jam tanpa melambat; keluarga kurva apa yang paling sesuai sebagai kandidat awal?</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini berhenti pada penyaringan visual awal; estimasi parameter dan uji statistik formal dibahas pada bab-bab selanjutnya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas Bab 1/A–E dan menjembatani keputusan pemilihan model menuju Bab 2 (polinomial) dan Bab 9–10 (eksponensial serta logistik).</p>
<h4>Kesalahan umum</h4>
<p>Langsung memasang polinom derajat tinggi hanya untuk mengejar titik data tanpa memahami pola substantifnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Regresi polinomial derajat dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan kuadratik, estimasi koefisien, optimasi, pemusatan peubah, dan interpretasi bentuk kurva.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 6 subbab terstruktur mengenai regresi polinomial derajat dua.</p>
<details>
<summary><h3>A. Bentuk fungsi kuadratik dan maknanya</h3></summary>
<p><strong>Catatan:</strong> Fungsi kuadratik memodelkan respons yang dapat meningkat lalu menurun, atau sebaliknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan komponen model kuadratik dan hubungan bentuk kurva dengan koefisiennya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model kuadratik menghubungkan respons dengan peubah melalui suku pangkat dua.</li>
  <li>Koefisien kuadrat menentukan arah kelengkungan kurva terhadap sumbu horizontal.</li>
  <li>Kurva kuadratik dapat menggambarkan respons yang berubah arah setelah mencapai puncak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{y}=\beta_0+\beta_1x+\beta_2x^2$ menyatakan model regresi polinomial derajat dua (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat{y}=\beta_0+\beta_1x+\beta_2x^2$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $\hat{y}=2{,}0429+0{,}10446x-0{,}000670x^2$ dengan $R^2=0{,}9985$ dan $SSE=0{,}0186$. <strong>Latihan pembaca (2A):</strong> Gunakan model $\hat{y}=1+0{,}08x-0{,}0005x^2$ untuk menghitung prediksi saat $x=40$.</p>
<h4>Batas Cakupan</h4>
<p>Model kuadratik tidak menjamin prediksi akurat di luar rentang pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Bentuk fungsi menjadi dasar penurunan persamaan normal pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap koefisien kuadrat sebagai perubahan respons yang konstan.</p>
</details>
<details>
<summary><h3>B. Persamaan normal polinomial derajat dua</h3></summary>
<p><strong>Catatan:</strong> Estimasi kuadrat terkecil menghasilkan sistem persamaan untuk tiga koefisien model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun persamaan normal berdasarkan jumlah pangkat peubah dan respons pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kuadrat terkecil meminimalkan jumlah kuadrat selisih respons teramati dan prediksi.</li>
  <li>Persamaan normal menghubungkan jumlah data dengan estimasi ketiga koefisien.</li>
  <li>Matriks desain memuat kolom konstanta, peubah, dan kuadrat peubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ merupakan estimator kuadrat terkecil (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\begin{bmatrix}n&amp;\sum x_i&amp;\sum x_i^2\\\sum x_i&amp;\sum x_i^2&amp;\sum x_i^3\\\sum x_i^2&amp;\sum x_i^3&amp;\sum x_i^4\end{bmatrix}\begin{bmatrix}\hat\beta_0\\\hat\beta_1\\\hat\beta_2\end{bmatrix}=\begin{bmatrix}\sum y_i\\\sum x_i y_i\\\sum x_i^2 y_i\end{bmatrix}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki $n=7$ pengamatan, dengan $x=0,20,40,60,80,100,120$ dan respons seperti tercantum pada dataset. <strong>Latihan pembaca (2B):</strong> Susun tiga persamaan normal untuk data $x=(0,1,2)$ dan $y=(1,3,8)$.</p>
<h4>Batas Cakupan</h4>
<p>Invers matriks tidak tersedia jika kolom desain bergantung secara linear.</p>
<h4>Keterkaitan</h4>
<p>Koefisien hasil estimasi digunakan untuk menentukan titik puncak kurva.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan suku pangkat empat dari matriks hasil kali silang.</p>
</details>
<details>
<summary><h3>C. Menentukan titik puncak optimum</h3></summary>
<p><strong>Catatan:</strong> Titik stasioner model kuadratik diperoleh dari turunan pertama terhadap peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung lokasi optimum dan membedakan maksimum dari minimum melalui koefisien kuadrat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Turunan pertama model kuadratik sama dengan nol pada titik stasioner.</li>
  <li>Koefisien kuadrat negatif menunjukkan titik stasioner berupa maksimum kurva.</li>
  <li>Substitusi lokasi optimum ke model menghasilkan taksiran respons optimum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$x^*=-\frac{\beta_1}{2\beta_2}$ menentukan lokasi titik puncak fungsi kuadratik (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$x^*=-\frac{\hat\beta_1}{2\hat\beta_2},\qquad \hat{y}^*=\hat\beta_0+\hat\beta_1x^*+\hat\beta_2(x^*)^2$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memberikan titik puncak optimum $x^*=78{,}00$ kg/ha dan $y^*=6{,}12$ ton/ha. <strong>Latihan pembaca (2C):</strong> Untuk $\hat{y}=4+0{,}6x-0{,}015x^2$, hitung lokasi dan nilai maksimum.</p>
<h4>Batas Cakupan</h4>
<p>Titik puncak bermakna praktis hanya jika relevan terhadap rentang data dan konteks.</p>
<h4>Keterkaitan</h4>
<p>Pemusatan peubah dapat mengubah representasi koefisien tanpa mengubah kurva terpasang.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut titik stasioner sebagai maksimum tanpa memeriksa tanda koefisien kuadrat.</p>
</details>
<details>
<summary><h3>D. Pemusatan peubah untuk menekan kolinearitas</h3></summary>
<p><strong>Catatan:</strong> Pemusatan mengurangi keterkaitan numerik antara kolom peubah dan kuadratnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan transformasi pemusatan serta menjelaskan dampaknya terhadap interpretasi model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pemusatan mendefinisikan peubah baru sebagai selisih nilai awal dan konstanta.</li>
  <li>Transformasi tersebut sering mengurangi kolinearitas antara suku linier dan kuadratik.</li>
  <li>Prediksi model tetap sama apabila transformasi koefisien dilakukan secara konsisten.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$x_c=x-c$ adalah transformasi pemusatan peubah menggunakan konstanta acuan $c$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat{y}=\gamma_0+\gamma_1x_c+\gamma_2x_c^2,\qquad x_c=x-c$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset D memakai $x_c=x-60$ dan menghasilkan $\hat{y}=5{,}9000+0{,}02411x_c-0{,}000670x_c^2$, dengan $R^2=0{,}9985$. <strong>Latihan pembaca (2D):</strong> Pusatkan nilai $x=(10,20,30)$ menggunakan $c=20$, lalu tuliskan seluruh nilai $x_c$.</p>
<h4>Batas Cakupan</h4>
<p>Pemusatan tidak menghilangkan seluruh kolinearitas atau memperbaiki bentuk model yang keliru.</p>
<h4>Keterkaitan</h4>
<p>Koefisien model terpusat memudahkan interpretasi respons di sekitar nilai acuan.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah peubah menjadi terpusat tetapi tetap menafsirkan koefisien seolah memakai skala awal.</p>
</details>
<details>
<summary><h3>E. Tafsiran koefisien linier dan kuadratik</h3></summary>
<p><strong>Catatan:</strong> Koefisien linier dan kuadratik bersama-sama menentukan kemiringan lokal serta kelengkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan koefisien dengan memperhatikan skala peubah dan pengaruh suku kuadrat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Koefisien linier bukan kemiringan konstan karena kontribusi kuadrat berubah terhadap peubah.</li>
  <li>Kemiringan lokal diperoleh dengan menurunkan prediksi terhadap nilai peubah.</li>
  <li>Koefisien kuadratik negatif membentuk kelengkungan ke bawah pada kurva prediksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\frac{d\hat{y}}{dx}=\beta_1+2\beta_2x$ menyatakan kemiringan lokal model kuadratik (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\frac{d\hat{y}}{dx}=\hat\beta_1+2\hat\beta_2x,\qquad \frac{d^2\hat{y}}{dx^2}=2\hat\beta_2$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kemiringan lokal berubah terhadap $x$ karena $\hat\beta_2=-0{,}000670$. <strong>Latihan pembaca (2E):</strong> Untuk $\hat{y}=7+0{,}4x-0{,}01x^2$, hitung kemiringan lokal saat $x=10$.</p>
<h4>Batas Cakupan</h4>
<p>Tafsiran koefisien bergantung pada satuan peubah dan rentang pengamatan yang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi koefisien melengkapi analisis titik puncak dan hasil pemusatan peubah.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan koefisien linier sebagai kenaikan respons yang sama pada setiap nilai peubah.</p>
</details>
<details>
<summary><h3>F. Uji interpolasi versus ekstrapolasi titik stasioner</h3></summary>
<p><strong>Catatan:</strong> Lokasi stasioner yang berada di luar rentang data sampel tidak boleh langsung dijadikan rekomendasi operasional karena kelengkungan di luar pengamatan tidak terjamin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan titik stasioner yang valid secara interpolasi dari titik yang jatuh pada wilayah ekstrapolasi serta menilai ketepatan lokalnya lewat selang prediksi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan lokasi titik stasioner terhadap batas bawah $x_{\min}$ dan batas atas $x_{\max}$ data pengamatan.</li>
  <li>Ukur jarak ekstrapolasi sebagai selisih dari batas terdekat sampel sebelum menarik kesimpulan substantif.</li>
  <li>Gunakan selang prediksi lokal untuk memperlihatkan melebarnya ketidakpastian di dekat atau di luar ujung data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu titik $x^*$ disebut berada dalam wilayah interpolasi jika $x_{\min}\le x^*\le x_{\max}$; di luar selang itu, prediksi $\hat{y}(x^*)$ berstatus ekstrapolasi dengan galat baku yang membesar cepat (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil titik stasioner $x^*$ yang telah diturunkan pada subbab sebelumnya. Langkah 2: Catat rentang sampel $[x_{\min}, x_{\max}]$. Langkah 3: Jika $x^*$ berada di luar rentang, hitung jarak $\Delta = \max(x_{\min}-x^*,\, x^*-x_{\max})$. Langkah 4: Tandai rekomendasi sebagai hipotetis dan usulkan pengambilan data baru di sekitar $x^*$ alih-alih menetapkan kebijakan langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah percobaan waktu reaksi kimia diamati pada suhu $x\in[20, 60]\ ^\circ\text{C}$ dan menghasilkan model kuadratik $\hat{y}=18{,}0+0{,}72x-0{,}0045x^2$. Titik puncaknya jatuh pada $x^*=0{,}72/(2\times 0{,}0045)=80{,}0\ ^\circ\text{C}$, yaitu $20\ ^\circ\text{C}$ di luar rentang pengamatan, sehingga tidak boleh diklaim sebagai suhu optimum operasional tanpa uji lanjutan. <strong>Latihan pembaca (2F):</strong> Sebuah model biaya produksi memiliki $\hat{y}=50-2{,}4x+0{,}03x^2$ pada data $x\in[10, 35]$; tentukan apakah titik biaya minimumnya ($x^*=40$) termasuk interpolasi atau ekstrapolasi, lalu hitung jaraknya dari batas atas sampel.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengulang penurunan rumus titik puncak maupun konstruksi selang Fieller penuh.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan perhitungan titik stasioner pada Bab 2/C dan memperkuat kehati-hatian ekstrapolasi yang dibahas kembali pada Bab 13 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil optimum hasil perhitungan aljabar sebagai rekomendasi pasti meskipun berada jauh di luar rentang eksperimen.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Regresi polinomial derajat lebih tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model kubik, kebutuhan derajat tiga, estimasi parameter, pembandingan sisa, dan interpretasi perubahan kelengkungan.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai regresi polinomial derajat lebih tinggi.</p>
<details>
<summary><h3>A. Bentuk kubik dan titik belok kurva</h3></summary>
<p><strong>Catatan:</strong> Koefisien kubik menentukan bagaimana kelengkungan kurva dapat berubah sepanjang rentang prediktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi bentuk polinomial kubik dan menghitung lokasi titik beloknya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model kubik menghubungkan respons dengan pangkat prediktor hingga pangkat tiga.</li>
  <li>Turunan kedua model kubik berubah secara linear terhadap prediktor.</li>
  <li>Titik belok terjadi saat turunan kedua bernilai nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{y}=\beta_0+\beta_1x+\beta_2x^2+\beta_3x^3$ adalah model polinomial kubik. (Devore, 2016)</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat{y}'=\beta_1+2\beta_2x+3\beta_3x^2$, $\hat{y}''=2\beta_2+6\beta_3x$, dan $x_{belok}=-\beta_2/(3\beta_3)$ untuk $\beta_3\ne0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $\hat{y}=2+3x-1,2x^2+0,1x^3$, titik belok berada pada $x=4$. <strong>Latihan pembaca (3A):</strong> Hitung titik belok model $\hat{y}=5+2x-0,9x^2+0,15x^3$ dan evaluasi responsnya.</p>
<h4>Batas Cakupan</h4>
<p>Titik belok aljabar belum tentu berada pada rentang data pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Bentuk kurva kubik membantu menilai apakah derajat tiga memiliki alasan substantif.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap koefisien kubik tak nol otomatis menghasilkan titik belok teramati.</p>
</details>
<details>
<summary><h3>B. Kapan derajat tiga benar-benar diperlukan</h3></summary>
<p><strong>Catatan:</strong> Penambahan suku kubik perlu didukung pola data, bukan sekadar peningkatan fleksibilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai bukti empiris dan alasan substantif untuk memilih model derajat tiga.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model kubik layak dipertimbangkan ketika pola sisa kuadratik sistematis.</li>
  <li>Perubahan arah kelengkungan dapat menjelaskan kebutuhan suku kubik.</li>
  <li>Validasi prediksi membantu membedakan perbaikan nyata dari kecocokan semu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$H_0:\beta_3=0$ menyatakan bahwa suku kubik tidak diperlukan setelah suku berpangkat lebih rendah dikendalikan. (Kutner dkk., 2005)</p>
<h4>Rumus &amp; prosedur</h4>
<p>$F=\frac{(SSE_2-SSE_3)/1}{SSE_3/(n-4)}$ membandingkan model kuadratik dan kubik bersarang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $SSE_2=18,0$, $SSE_3=12,0$, dan $n=20$, maka $F=8,0$. <strong>Latihan pembaca (3B):</strong> Dengan $SSE_2=25$, $SSE_3=19$, dan $n=18$, hitung statistik uji model bersarang.</p>
<h4>Batas Cakupan</h4>
<p>Uji penambahan suku tidak menggantikan pemeriksaan asumsi dan validasi prediksi.</p>
<h4>Keterkaitan</h4>
<p>Keputusan derajat tiga menjadi dasar pembandingan sisa pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Memilih kubik hanya karena nilai $R^2$ selalu tidak menurun saat suku ditambahkan.</p>
</details>
<details>
<summary><h3>C. Taksiran parameter dan derajat bebas</h3></summary>
<p><strong>Catatan:</strong> Estimasi kubik menggunakan empat parameter, sehingga ukuran sampel menentukan informasi residual tersedia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan estimasi kuadrat terkecil dan derajat bebas residual model kubik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Matriks desain kubik memuat kolom konstanta serta tiga pangkat prediktor.</li>
  <li>Kuadrat terkecil meminimalkan jumlah kuadrat residual terhadap parameter.</li>
  <li>Derajat bebas residual berkurang empat setelah seluruh koefisien ditaksir.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{\boldsymbol{\beta}}=(X^TX)^{-1}X^T\mathbf{y}$ menaksir koefisien jika matriks desain berpangkat penuh. (Montgomery, Peck &amp; Vining, 2021)</p>
<h4>Rumus &amp; prosedur</h4>
<p>$df_{res}=n-p=n-4$ untuk kubik dengan intersep, dan $MSE=SSE/(n-4)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $n=12$ pengamatan dan empat parameter, derajat bebas residual adalah $8$. <strong>Latihan pembaca (3C):</strong> Untuk 15 pengamatan dengan model kubik berintersep, tentukan derajat bebas residual dan bentuk matriks desain.</p>
<h4>Batas Cakupan</h4>
<p>Rumus invers langsung memerlukan kolom desain yang bebas linear dan jumlah data memadai.</p>
<h4>Keterkaitan</h4>
<p>Derajat bebas residual diperlukan untuk mengukur ketidakpastian dan menguji tambahan suku.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $n-3$ sebagai derajat bebas residual karena menghitung pangkat tanpa intersep.</p>
</details>
<details>
<summary><h3>D. Pembandingan sisa derajat dua vs tiga</h3></summary>
<p><strong>Catatan:</strong> Perbandingan kuadratik dan kubik harus mempertimbangkan sisa, kompleksitas, serta kinerja prediktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kecocokan model bersarang dengan ukuran yang sesuai dan pemeriksaan residual.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>SSE kubik tidak melebihi SSE kuadratik pada data pelatihan sama.</li>
  <li>Uji parsial mengevaluasi penurunan SSE relatif terhadap galat residual.</li>
  <li>Validasi silang menilai kinerja prediksi di luar sampel estimasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$SSE=\sum_{i=1}^{n}(y_i-\hat{y}_i)^2$ mengukur jumlah kuadrat sisa pada model yang dipasang. (Walpole dkk., 2017)</p>
<h4>Rumus &amp; prosedur</h4>
<p>$F=\frac{(SSE_2-SSE_3)/(3-2)}{SSE_3/(n-4)}$ untuk perbandingan model derajat dua dan tiga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kuadratik memiliki $R^2=0,9985$ dan $SSE=0,0186$; angka ini tidak membuktikan kubik diperlukan. <strong>Latihan pembaca (3D):</strong> Untuk $n=14$, $SSE_2=32$ dan $SSE_3=24$, hitung $F$ serta derajat bebasnya.</p>
<h4>Batas Cakupan</h4>
<p>SSE pelatihan saja tidak mengukur kemampuan generalisasi model.</p>
<h4>Keterkaitan</h4>
<p>Pola residual yang tersisa dapat menunjukkan perubahan kelengkungan yang perlu dijelaskan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kubik unggul secara substantif hanya dari SSE pelatihan yang lebih kecil.</p>
</details>
<details>
<summary><h3>E. Tanda fisik di balik perubahan kelengkungan</h3></summary>
<p><strong>Catatan:</strong> Perubahan kelengkungan dapat menandai mekanisme fisik yang bergeser sepanjang rentang pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan titik belok matematis dengan kemungkinan perubahan mekanisme pada fenomena nyata.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tanda turunan kedua menunjukkan arah kelengkungan respons terhadap prediktor.</li>
  <li>Titik belok dapat merepresentasikan peralihan mekanisme pada sistem terukur.</li>
  <li>Interpretasi fisik memerlukan dukungan rancangan, teori, dan pengukuran tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\frac{d^2\hat{y}}{dx^2}=2\beta_2+6\beta_3x$ menyatakan perubahan laju respons sepanjang prediktor. (Devore, 2016)</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\beta_3>0$ membuat turunan kedua meningkat terhadap $x$, sedangkan $\beta_3&lt;0$ membuatnya menurun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada proses yang mula-mula melambat lalu mempercepat, titik belok dapat menandai perubahan laju respons. <strong>Latihan pembaca (3E):</strong> Untuk $\hat{y}=4+1,5x-0,6x^2+0,1x^3$, tentukan rentang tanda turunan kedua dan maknanya.</p>
<h4>Batas Cakupan</h4>
<p>Titik belok statistik tidak dengan sendirinya membuktikan perubahan sebab-akibat fisik.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran mekanistik melengkapi keputusan statistik tentang pemilihan derajat model.</p>
<h4>Kesalahan umum</h4>
<p>Memberi makna kausal pada titik belok tanpa bukti mekanistik atau desain yang mendukung.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Memilih derajat polinom</h2></summary>
<p><strong>Catatan:</strong> Pemilihan derajat polinom menyeimbangkan kecocokan data, kompleksitas model, dan kemampuan prediksi.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai memilih derajat polinom.</p>
<details>
<summary><h3>A. Prinsip kesederhanaan parsimoni</h3></summary>
<p><strong>Catatan:</strong> Model yang lebih rumit perlu menunjukkan peningkatan kecocokan atau prediksi yang berarti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan memilih derajat polinom serendah mungkin yang memadai.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Derajat tinggi menambah parameter dan dapat mengikuti variasi acak sampel.</li>
  <li>Model sederhana memudahkan interpretasi serta mengurangi risiko ketidakstabilan prediksi.</li>
  <li>Pemilihan derajat mempertimbangkan kecocokan, tujuan analisis, dan bukti validasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{y}=\sum_{j=0}^{p}\hat{\beta}_j x^j$ menyatakan polinom berderajat $p$ dengan $p+1$ koefisien (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat{y}(x)=\hat{\beta}_0+\hat{\beta}_1x+\cdots+\hat{\beta}_p x^p$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki n=7 dan model kuadratik dengan R^2=0,9985 serta SSE=0,0186; kecocokan tinggi saja belum membuktikan bahwa derajat lebih tinggi diperlukan. <strong>Latihan pembaca (4A):</strong> Untuk 12 pengamatan, bandingkan polinom derajat 1, 2, dan 3; nyatakan bukti tambahan yang diperlukan sebelum memilih derajat 3.</p>
<h4>Batas Cakupan</h4>
<p>Parsimoni bukan aturan untuk selalu memilih model berderajat paling rendah tanpa memeriksa kecocokan dan tujuan.</p>
<h4>Keterkaitan</h4>
<p>Prinsip ini mendasari penggunaan R-kuadrat disesuaikan, kriteria informasi, validasi silang, dan uji parsial.</p>
<h4>Kesalahan umum</h4>
<p>Memilih derajat tertinggi hanya karena menghasilkan SSE pelatihan lebih kecil.</p>
</details>
<details>
<summary><h3>B. R-kuadrat disesuaikan untuk beda derajat</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian terhadap jumlah parameter membantu membandingkan polinom dengan derajat berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dan menafsirkan R-kuadrat disesuaikan saat membandingkan derajat polinom.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>R-kuadrat biasa tidak menurun ketika prediktor tambahan dimasukkan.</li>
  <li>R-kuadrat disesuaikan memberi penalti terhadap penambahan parameter model.</li>
  <li>Perbandingan mensyaratkan respons dan pengamatan yang sama untuk setiap derajat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R^2_{\mathrm{adj}}=1-(1-R^2)\frac{n-1}{n-p-1}$, dengan $p$ jumlah prediktor nonintersep (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$R^2_{\mathrm{adj}}=1-\frac{\mathrm{SSE}/(n-p-1)}{\mathrm{SST}/(n-1)}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, n=7 dan polinom kuadratik memiliki R^2=0,9985; jumlah prediktor nonintersep adalah p=2. <strong>Latihan pembaca (4B):</strong> Dengan n=15, R^2=0,82 untuk derajat 2 dan R^2=0,84 untuk derajat 3, hitung kedua R-kuadrat disesuaikan.</p>
<h4>Batas Cakupan</h4>
<p>Nilai tinggi tidak menjamin asumsi regresi terpenuhi ataupun galat prediksi luar sampel kecil.</p>
<h4>Keterkaitan</h4>
<p>Ukuran ini melengkapi parsimoni, tetapi validasi silang menguji prediksi melalui pengamatan yang ditahan.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan nilai R-kuadrat disesuaikan dari respons atau himpunan pengamatan berbeda.</p>
</details>
<details>
<summary><h3>C. Kriteria informasi AIC dan BIC</h3></summary>
<p><strong>Catatan:</strong> AIC dan BIC menimbang kecocokan model terhadap kompleksitas dengan penalti berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan AIC dan BIC untuk membandingkan kandidat derajat polinom.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>AIC menggabungkan kecocokan likelihood dengan penalti jumlah parameter model.</li>
  <li>BIC menggunakan penalti yang meningkat seiring ukuran sampel bertambah.</li>
  <li>Nilai kriteria lebih rendah lebih disukai di antara kandidat sebanding.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathrm{AIC}=-2\ell+2k$ dan $\mathrm{BIC}=-2\ell+k\ln(n)$, dengan $\ell$ log-likelihood maksimum dan $k$ parameter (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\mathrm{AIC}=n\ln(\mathrm{SSE}/n)+2k,\quad \mathrm{BIC}=n\ln(\mathrm{SSE}/n)+k\ln(n)$ untuk galat normal dengan konstanta bersama diabaikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kandidat dengan n=20, k=3 dan k=4, penalti AIC masing-masing 6 dan 8; penalti BIC masing-masing 3 ln(20) dan 4 ln(20). <strong>Latihan pembaca (4C):</strong> Untuk n=30, bandingkan AIC dan BIC kandidat dengan SSE=12, k=3 terhadap SSE=10, k=4.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan harus memakai respons sama dan likelihood yang dapat dibandingkan secara konsisten.</p>
<h4>Keterkaitan</h4>
<p>AIC dan BIC memberikan penalti kompleksitas yang melengkapi ukuran kecocokan dan validasi silang.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap selisih kriteria sebagai bukti mutlak tanpa mempertimbangkan asumsi likelihood.</p>
</details>
<details>
<summary><h3>D. Validasi silang keluar-satu untuk polinom</h3></summary>
<p><strong>Catatan:</strong> Validasi keluar-satu mengukur galat prediksi dengan bergiliran menahan satu pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prosedur dan penggunaan galat validasi silang untuk memilih derajat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Setiap pengamatan bergiliran menjadi data uji tunggal bagi model.</li>
  <li>Model dilatih ulang menggunakan seluruh pengamatan selain titik tertahan.</li>
  <li>Rata-rata kuadrat galat tertahan membandingkan kemampuan prediksi antar derajat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathrm{CV}_{\mathrm{LOO}}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_{(-i)}(x_i))^2$, dengan prediksi dihitung tanpa pengamatan $i$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\mathrm{CV}_{\mathrm{LOO}}(p)=\frac{1}{n}\sum_{i=1}^{n}[y_i-\hat{f}_{p,(-i)}(x_i)]^2$</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, n=7, sehingga setiap kandidat derajat memerlukan tujuh pelatihan ulang; nilai galat LOO tidak diberikan. <strong>Latihan pembaca (4D):</strong> Gunakan enam pasangan data x=0,1,2,3,4,5 dan y=1,2,4,7,11,16 untuk membandingkan derajat 1 dan 2 melalui LOO.</p>
<h4>Batas Cakupan</h4>
<p>Pada sampel kecil, setiap pelatihan memakai hampir semua data sehingga galat dapat bervariasi.</p>
<h4>Keterkaitan</h4>
<p>Validasi silang menilai prediksi, sedangkan AIC dan BIC membandingkan kecocokan dengan penalti kompleksitas.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung galat pada data pelatihan lalu menyebutnya galat validasi keluar-satu.</p>
</details>
<details>
<summary><h3>E. Uji F parsial penambahan suku pangkat</h3></summary>
<p><strong>Catatan:</strong> Uji F menilai apakah penambahan satu atau beberapa suku meningkatkan kecocokan secara signifikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kontribusi suku pangkat tambahan pada model polinom bersarang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model tereduksi dan model lengkap harus bersarang serta memakai respons sama.</li>
  <li>Hipotesis nol menyatakan koefisien suku tambahan bernilai nol bersama.</li>
  <li>Statistik F membandingkan pengurangan SSE dengan galat residual model lengkap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$F=\frac{(\mathrm{SSE}_R-\mathrm{SSE}_F)/q}{\mathrm{SSE}_F/(n-k_F)}$, dengan $q$ pembatasan dan $k_F$ parameter model lengkap (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$H_0:\beta_{p+1}=0;\quad F=\frac{\mathrm{SSE}_R-\mathrm{SSE}_F}{\mathrm{SSE}_F/(n-k_F)}$ untuk penambahan satu suku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada perbandingan derajat 2 melawan derajat 3, model lengkap menambahkan x^3; Dataset A hanya menyediakan SSE=0,0186 untuk model kuadratik. <strong>Latihan pembaca (4E):</strong> Untuk n=18, SSE model derajat 2 sebesar 40 dan SSE derajat 3 sebesar 30, hitung statistik F penambahan satu suku.</p>
<h4>Batas Cakupan</h4>
<p>Uji F bergantung pada asumsi galat dan tidak menjamin model terpilih memiliki prediksi terbaik.</p>
<h4>Keterkaitan</h4>
<p>Uji ini memberi inferensi untuk penambahan suku, sedangkan validasi silang mengevaluasi galat prediksi.</p>
<h4>Kesalahan umum</h4>
<p>Menguji model yang tidak bersarang menggunakan rumus F parsial untuk model bersarang.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Bahaya polinom berderajat tinggi</h2></summary>
<p><strong>Catatan:</strong> Polinom berderajat tinggi dapat menyesuaikan data pelatihan secara berlebihan, berosilasi di tepi, dan menghasilkan prediksi ekstrapolasi yang tidak stabil.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai bahaya polinom berderajat tinggi.</p>
<details>
<summary><h3>A. Gejala overfitting mengikuti derau acak</h3></summary>
<p><strong>Catatan:</strong> Kecocokan pelatihan yang sangat tinggi belum menjamin kemampuan prediksi pada pengamatan baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali overfitting dan menilai kecocokan polinom menggunakan validasi di luar data pelatihan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Derajat polinom yang tinggi dapat menyesuaikan derau sampel, bukan pola populasi.</li>
  <li>SSE pelatihan mengecil ketika parameter bertambah, tetapi galat validasi dapat meningkat.</li>
  <li>Validasi silang membantu membandingkan kompleksitas model dan kemampuan prediksi pada data baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathrm{MSE}_{\mathrm{validasi}}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2$ mengukur galat prediksi di luar data pelatihan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$y=\beta_0+\beta_1x+\cdots+\beta_dx^d+\varepsilon$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, model kuadratik memiliki R²=0,9985 dan SSE=0,0186 untuk n=7; kecocokan tersebut tetap perlu diuji pada data baru. <strong>Latihan pembaca (5A):</strong> Gunakan Dataset A dengan n=7. Jelaskan mengapa R²=0,9985 saja tidak membuktikan bahwa model akan akurat pada pengamatan baru.</p>
<h4>Batas Cakupan</h4>
<p>Ukuran validasi juga tidak pasti ketika jumlah data sangat kecil atau pembagian sampel tidak representatif.</p>
<h4>Keterkaitan</h4>
<p>Overfitting dapat disertai osilasi tepi dan memburuk ketika model digunakan untuk ekstrapolasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap SSE pelatihan yang kecil sebagai bukti bahwa model pasti mampu memprediksi data baru.</p>
</details>
<details>
<summary><h3>B. Osilasi Runge di ujung rentang data</h3></summary>
<p><strong>Catatan:</strong> Polinom interpolasi berderajat tinggi dapat berosilasi tajam, terutama dekat batas rentang pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan osilasi Runge dan mengenali risiko interpolasi polinomial global dekat tepi data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Osilasi Runge muncul ketika interpolasi polinomial global berderajat tinggi digunakan pada titik tertentu.</li>
  <li>Galat dapat membesar dekat batas interval meskipun kurva melewati seluruh pengamatan.</li>
  <li>Spline lokal atau simpul Chebyshev sering mengurangi osilasi pada interpolasi numerik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\|f-p_n\|_{\infty}=\max_{x\in[a,b]}|f(x)-p_n(x)|$ menyatakan galat maksimum interpolasi pada interval (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$p_n(x)=\sum_{i=0}^{n}y_i\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Interpolan melalui banyak titik dapat tetap berosilasi di dekat ujung interval, walaupun galat pada titik interpolasi bernilai nol. <strong>Latihan pembaca (5B):</strong> Untuk interval [0,1], bandingkan secara kualitatif risiko osilasi interpolan derajat 8 pada titik berjarak sama dan simpul Chebyshev.</p>
<h4>Batas Cakupan</h4>
<p>Osilasi Runge bergantung pada fungsi, lokasi simpul, interval, serta derajat interpolasi.</p>
<h4>Keterkaitan</h4>
<p>Osilasi dekat batas dapat membuat prediksi di luar rentang semakin tidak stabil.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan interpolasi aman hanya karena polinom tepat melewati semua titik yang digunakan.</p>
</details>
<details>
<summary><h3>C. Ledakan galat saat ekstrapolasi</h3></summary>
<p><strong>Catatan:</strong> Di luar rentang pengamatan, suku berpangkat tinggi dapat mendominasi dan memperbesar penyimpangan prediksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai keterbatasan ekstrapolasi polinomial dan membedakan interpolasi dari prediksi di luar rentang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Untuk nilai absolut x besar, suku berpangkat tertinggi dapat mendominasi prediksi polinomial.</li>
  <li>Galat ekstrapolasi meningkat ketika bentuk kurva sebenarnya berbeda dari polinom terpasang.</li>
  <li>Rentang validitas prediksi perlu dibatasi berdasarkan dukungan data dan teori substantif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\hat{y}(x_0)=\sum_{j=0}^{d}\hat{\beta}_j x_0^j$ merupakan prediksi polinomial yang bergantung pada nilai masukan $x_0$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat{y}(x_0)=\hat{\beta}_0+\hat{\beta}_1x_0+\cdots+\hat{\beta}_dx_0^d$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A mencakup x=0 sampai 120 kg/ha; prediksi pada x=150 kg/ha merupakan ekstrapolasi, bukan interpolasi. <strong>Latihan pembaca (5C):</strong> Dataset A memiliki rentang x=[0,120]. Klasifikasikan prediksi untuk x=80 dan x=150, lalu jelaskan perbedaan risikonya.</p>
<h4>Batas Cakupan</h4>
<p>Ketepatan ekstrapolasi tidak dapat dijamin hanya dengan kecocokan tinggi pada rentang sampel.</p>
<h4>Keterkaitan</h4>
<p>Ledakan galat dapat diperparah oleh osilasi Runge dan ketidakstabilan koefisien.</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang kurva terpasang jauh melewati rentang data tanpa asumsi mekanistik.</p>
</details>
<details>
<summary><h3>D. Kolinearitas parah antar suku pangkat</h3></summary>
<p><strong>Catatan:</strong> Suku x, x², dan pangkat lebih tinggi sering berkorelasi kuat sehingga estimasi koefisien tidak stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan dampak kolinearitas pada ketidakpastian koefisien dan manfaat pemusatan prediktor.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kolom desain x, x², dan x³ dapat berkorelasi kuat pada sampel terbatas.</li>
  <li>Kolinearitas memperbesar varians koefisien tanpa selalu mengubah kecocokan prediksi pelatihan.</li>
  <li>Pemusatan prediktor mengurangi kolinearitas nonesensial dan memudahkan interpretasi parameter model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathrm{Var}(\hat{\boldsymbol{\beta}})=\sigma^2(\mathbf{X}^{\mathsf{T}}\mathbf{X})^{-1}$ menunjukkan ketidakpastian koefisien bergantung pada matriks desain (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$x_c=x-60,\quad y=\beta_0+\beta_1x_c+\beta_2x_c^2+\varepsilon$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, pemusatan Dataset A menghasilkan ŷ=5,9000+0,02411x_c−0,000670x_c²; R² tetap 0,9985. <strong>Latihan pembaca (5D):</strong> Untuk Dataset A, hitung x_c ketika x=80 kg/ha, lalu tentukan nilai x_c pada x=60 kg/ha.</p>
<h4>Batas Cakupan</h4>
<p>Pemusatan dapat memperbaiki interpretasi dan kondisi numerik, tetapi tidak menghapus semua ketergantungan antar kolom desain.</p>
<h4>Keterkaitan</h4>
<p>Kolinearitas menyulitkan interpretasi koefisien dan memperkuat alasan memilih model lebih sederhana.</p>
<h4>Kesalahan umum</h4>
<p>Mengartikan koefisien suku pangkat secara terpisah tanpa mempertimbangkan korelasinya dengan suku lain.</p>
</details>
<details>
<summary><h3>E. Mengganti polinom tinggi dengan model fisik</h3></summary>
<p><strong>Catatan:</strong> Model yang berlandaskan mekanisme dapat lebih masuk akal daripada polinom tinggi untuk menjelaskan proses tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih model fisik yang sesuai mekanisme ketika bentuk polinomial tinggi tidak stabil atau sulit ditafsirkan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model fisik menghubungkan parameter dengan mekanisme, seperti pertumbuhan eksponensial atau kejenuhan reaksi.</li>
  <li>Pemilihan model memerlukan asumsi proses dan rentang pengamatan yang sesuai.</li>
  <li>Transformasi dapat mengubah struktur galat sehingga residual perlu diperiksa kembali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=\frac{V_{\max}x}{K_m+x}$ menggambarkan respons jenuh Michaelis-Menten dengan parameter kapasitas maksimum dan konstanta setengah kejenuhan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\ln(y)=\ln(a)+bx,\quad t_2=\frac{\ln 2}{b}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memberikan ln(y)=2,3024+0,3000x, a=9,9985, b=0,3000, dan t₂=2,31. Dataset C memberikan V_max=9,99 dan K_m=40,05. <strong>Latihan pembaca (5E):</strong> Pada Dataset C, gunakan x=40 dan parameter V_max=9,99 serta K_m=40,05 untuk menghitung prediksi Michaelis-Menten.</p>
<h4>Batas Cakupan</h4>
<p>Model fisik hanya tepat jika mekanisme dan kondisi pengukuran yang diasumsikan memang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Model mekanistik dapat mengurangi penggunaan polinom tinggi, tetapi tetap perlu pemeriksaan residual dan validasi.</p>
<h4>Kesalahan umum</h4>
<p>Memilih model fisik hanya karena namanya sesuai bidang tanpa menguji asumsi dan kecocokan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Transformasi logaritma</h2></summary>
<p><strong>Catatan:</strong> Transformasi logaritma membantu memodelkan ragam tidak konstan dan hubungan pertumbuhan, tetapi memerlukan perhatian terhadap skala, retransformasi, serta nilai nol atau negatif.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 6 subbab terstruktur mengenai transformasi logaritma.</p>
<details>
<summary><h3>A. Menstabilkan ragam yang membesar</h3></summary>
<p><strong>Catatan:</strong> Penskalaan logaritmik dapat mengurangi pengaruh sebaran yang meningkat bersama besar respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan transformasi logaritma untuk mengatasi ragam respons yang membesar.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi logaritma dapat meredam ragam ketika simpangan baku meningkat bersama rataan respons.</li>
  <li>Model pada skala logaritmik mengubah perbedaan absolut menjadi perbedaan relatif antarpengamatan.</li>
  <li>Pemeriksaan residu tetap diperlukan setelah transformasi untuk menilai kecocokan asumsi ragam.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$z_i=\ln(y_i),\quad y_i>0$ menyatakan transformasi respons positif ke skala logaritmik (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\ln(y_i)=\beta_0+\beta_1x_i+\varepsilon_i$; ragam pada skala asli dapat meningkat bersama nilai harapan respons.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika respons meningkat dari 10 menjadi 20, transformasi ln mengubahnya menjadi ln(10) dan ln(20), dengan selisih ln(2). <strong>Latihan pembaca (6A):</strong> Untuk respons positif 4, 8, dan 16, hitung ln setiap nilai dan bandingkan selisih berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi tidak menjamin ragam konstan; diagnostik residu dan kecocokan model tetap perlu diperiksa.</p>
<h4>Keterkaitan</h4>
<p>Transformasi ini mendasari model log-linier dan log-log pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap transformasi log otomatis memperbaiki semua pola residu tanpa pemeriksaan diagnostik.</p>
</details>
<details>
<summary><h3>B. Model log-linier untuk pertumbuhan persen</h3></summary>
<p><strong>Catatan:</strong> Koefisien kemiringan model log-linier menghubungkan perubahan prediktor dengan pertumbuhan relatif respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan kemiringan model log-linier sebagai laju pertumbuhan relatif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model log-linier menghubungkan prediktor berskala asli dengan logaritma respons positif.</li>
  <li>Kemiringan menyatakan perubahan log respons untuk setiap kenaikan satu unit prediktor.</li>
  <li>Laju pertumbuhan persentase eksak dihitung melalui eksponensial kemiringan dikurangi satu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\ln(y)=\beta_0+\beta_1x+\varepsilon$ menghasilkan pertumbuhan eksponensial bersyarat pada prediktor (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat y=\exp(\hat\beta_0+\hat\beta_1x)$; perubahan persentase eksak per satu unit $x$ adalah $100[\exp(\hat\beta_1)-1]\%$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memberi ln(y)=2,3024 + 0,3000x, a=9,9985, b=0,3000, dan t_2=2,31; laju eksak sekitar 34,99% per unit. <strong>Latihan pembaca (6B):</strong> Gunakan b=0,3000 untuk menghitung prediksi respons pada x=3 dengan a=9,9985.</p>
<h4>Batas Cakupan</h4>
<p>Interpretasi pertumbuhan konstan berlaku pada rentang prediktor yang didukung pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Model ini merupakan kasus khusus regresi eksponensial yang dilinierkan melalui log respons.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kemiringan 0,3000 dengan pertumbuhan eksak 30,00 persen per unit.</p>
</details>
<details>
<summary><h3>C. Model log-log untuk elastisitas daya</h3></summary>
<p><strong>Catatan:</strong> Regresi log-log merangkum respons daya melalui elastisitas yang konstan pada rentang pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan koefisien model log-log sebagai elastisitas respons terhadap prediktor.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model log-log menggunakan logaritma respons dan prediktor yang keduanya bernilai positif.</li>
  <li>Kemiringan model log-log menyatakan elastisitas respons terhadap perubahan relatif prediktor.</li>
  <li>Elastisitas konstan tidak berarti perubahan absolut respons juga konstan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\ln(y)=\beta_0+\beta_1\ln(x)+\varepsilon$ menyatakan hubungan daya dengan elastisitas $\beta_1$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$y=\exp(\beta_0)x^{\beta_1}$; elastisitas adalah $\frac{\partial y}{\partial x}\frac{x}{y}=\beta_1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika koefisien log-log sebesar 0,8, kenaikan prediktor 1% berkaitan dengan kenaikan respons sekitar 0,8%. <strong>Latihan pembaca (6C):</strong> Untuk model ln(y)=1,2 + 0,8ln(x), hitung prediksi y saat x=4.</p>
<h4>Batas Cakupan</h4>
<p>Model memerlukan nilai x dan y positif serta hubungan daya yang memadai.</p>
<h4>Keterkaitan</h4>
<p>Elastisitas menghubungkan model transformasi dengan interpretasi perubahan persentase pada kedua variabel.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan koefisien kemiringan sebagai perubahan respons absolut untuk setiap satu unit prediktor.</p>
</details>
<details>
<summary><h3>D. Kembali ke skala asli dan bias koreksi</h3></summary>
<p><strong>Catatan:</strong> Prediksi pada skala log perlu dikembalikan dengan memperhitungkan distribusi galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan prediksi median bersyarat dari rataan bersyarat setelah retransformasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Eksponensial prediksi log menghasilkan median bersyarat ketika galat simetris berskala log.</li>
  <li>Rataan skala asli dapat melebihi eksponensial prediksi akibat ragam galat.</li>
  <li>Koreksi smearing mengestimasi faktor retransformasi menggunakan residu log teramati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$E(Y\mid X)=\exp(\eta+\sigma^2/2)$ jika galat log normal dengan ragam $\sigma^2$ (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat y_{median}=\exp(\hat\eta)$; untuk galat normal, $\hat y_{mean}=\exp(\hat\eta+\hat\sigma^2/2)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika η=2 dan σ²=0,04, prediksi median adalah exp(2), sedangkan rataan terkoreksi adalah exp(2,02). <strong>Latihan pembaca (6D):</strong> Dengan η=1,5 dan σ²=0,09, hitung prediksi median serta rataan terkoreksi.</p>
<h4>Batas Cakupan</h4>
<p>Koreksi berbasis normalitas kurang tepat bila distribusi galat log sangat menceng atau tidak stabil.</p>
<h4>Keterkaitan</h4>
<p>Retransformasi melengkapi model log-linier dan log-log agar prediksi dapat dilaporkan pada skala asli.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan eksponensial nilai prediksi log sebagai rataan tanpa mempertimbangkan bias retransformasi.</p>
</details>
<details>
<summary><h3>E. Batasan data nol dan nilai negatif</h3></summary>
<p><strong>Catatan:</strong> Logaritma real tidak terdefinisi untuk respons nol atau nilai negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi batas matematis transformasi log dan pilihan penanganan data nonpositif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Logaritma real hanya terdefinisi untuk nilai yang lebih besar daripada nol.</li>
  <li>Menambahkan konstanta mengubah interpretasi model dan hasilnya bergantung pilihan konstanta.</li>
  <li>Nilai nol struktural perlu dibedakan dari nilai positif kecil terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\ln(y)$ terdefinisi pada bilangan real hanya untuk $y>0$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\ln(y+c)$ memerlukan $y+c>0$; konstanta $c$ harus dinyatakan dan dijustifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk y=0, ln(y) tidak terdefinisi; dengan c=1, ln(y+c)=ln(1)=0. <strong>Latihan pembaca (6E):</strong> Data respons −1, 0, 2, dan 5 diberikan; tentukan nilai yang dapat ditransformasi langsung dengan ln.</p>
<h4>Batas Cakupan</h4>
<p>Penggantian nilai nonpositif atau penambahan konstanta dapat mengubah inferensi dan tidak netral.</p>
<h4>Keterkaitan</h4>
<p>Kelayakan data harus diperiksa sebelum memilih model log-linier, log-log, atau retransformasi.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus nilai nol atau negatif secara otomatis tanpa menilai mekanisme pembentukan data.</p>
</details>
<details>
<summary><h3>F. Pelaporan dua sisi: selang kepercayaan log, median, dan rerata</h3></summary>
<p><strong>Catatan:</strong> Transformasi balik selang kepercayaan dari skala log menghasilkan taksiran median yang tak simetris pada skala asli, berbeda dari taksiran rerata bersyarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun laporan dua sisi yang lengkap dari model log-linier dengan memisahkan selang kepercayaan untuk median bersyarat dari koreksi rerata lognormal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasikan kedua batas selang kepercayaan skala log secara eksponensial tanpa mengasumsikan lebar simetris di skala asli.</li>
  <li>Nyatakan secara eksplisit apakah angka titik yang dilaporkan merujuk pada median bersyarat atau rerata bersyarat.</li>
  <li>Laporkan estimasi ragam residual log $\hat{\sigma}^2$ agar pembaca dapat mereproduksi faktor koreksi lognormal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika selang kepercayaan $95\%$ pada skala $\ln(Y)$ adalah $[L, U]$, maka $[\exp(L), \exp(U)]$ adalah selang kepercayaan $95\%$ untuk median bersyarat $Y$ di skala asli; sementara taksiran rerata membutuhkan faktor $\exp(\hat{\sigma}^2/2)$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung prediksi titik $\hat{\eta}$ dan selang kepercayaan $[L, U]$ pada skala log. Langkah 2: Hitung batas bawah $\exp(L)$ dan batas atas $\exp(U)$ untuk median bersyarat. Langkah 3: Hitung taksiran rerata $\exp(\hat{\eta}+\hat{\sigma}^2/2)$ jika sasaran keputusan berupa total atau rata-rata aritmetika. Langkah 4: Sajikan kedua ukuran berdampingan dengan label jelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada studi waktu tunggu layanan (menit), prediksi log adalah $\hat{\eta}=2{,}10$ dengan selang kepercayaan $95\%$ $[1{,}80,\, 2{,}40]$ dan ragam residual log $\hat{\sigma}^2=0{,}10$. Median bersyarat bernilai $\exp(2{,}10)\approx 8{,}17$ menit dengan selang $[6{,}05,\, 11{,}02]$ menit (asimetris: $-2{,}12$ di kiri, $+2{,}85$ di kanan), sedangkan taksiran reratanya $\exp(2{,}10+0{,}05)\approx 8{,}58$ menit. <strong>Latihan pembaca (6F):</strong> Suatu model log-biaya memberi $[L, U]=[3{,}00,\, 3{,}60]$ dan $\hat{\sigma}^2=0{,}08$; hitung selang kepercayaan median di skala asli dan periksa selisih antara median serta rerata pada titik tengah $\hat{\eta}=3{,}30$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengulang penurunan persentase laju pertumbuhan dari kemiringan yang telah dibahas pada Bab 6/B.</p>
<h4>Keterkaitan</h4>
<p>Memperluas hasil retransformasi pada Bab 6/D–E dan menjadi acuan pelaporan interval pada Bab 12 serta Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menambah atau mengurangi setengah lebar selang secara simetris pada skala asli setelah mengambil eksponensial dari prediksi titik.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Transformasi kebalikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan transformasi resiprokal untuk merepresentasikan kurva jenuh, menaksir parameter, dan mengenali keterbatasan interpretasinya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai transformasi kebalikan.</p>
<details>
<summary><h3>A. Bentuk hiperbola dan asimtot datar</h3></summary>
<p><strong>Catatan:</strong> Kurva hiperbola menggambarkan respons yang meningkat lalu mendekati batas atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bentuk kurva jenuh, asimtot datar, dan makna parameter batas.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model hiperbola mendeskripsikan respons yang meningkat menuju batas atas secara bertahap.</li>
  <li>Asimtot datar menunjukkan nilai maksimum yang didekati ketika prediktor membesar.</li>
  <li>Parameter skala menentukan seberapa cepat kurva mendekati batas jenuh tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=V_{max}x/(K_m+x)$ menyatakan kurva jenuh dengan batas atas $V_{max}$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$y=V_{max}x/(K_m+x)$; saat $x\to\infty$, $y\to V_{max}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, $V_{max}=9,99$; kurva mendekati 9,99 saat x membesar. <strong>Latihan pembaca (7A):</strong> Untuk $V_{max}=12$ dan $K_m=4$, hitung prediksi y saat x=8.</p>
<h4>Batas Cakupan</h4>
<p>Asimtot adalah batas model; pengamatan terbatas mungkin belum mencapai nilai tersebut.</p>
<h4>Keterkaitan</h4>
<p>Bentuk hiperbola mendasari linearisasi resiprokal dan estimasi parameter jenuh.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kurva yang mendatar pasti mengikuti model Michaelis-Menten.</p>
</details>
<details>
<summary><h3>B. Linearisasi resiprokal untuk batas jenuh</h3></summary>
<p><strong>Catatan:</strong> Transformasi resiprokal mengubah persamaan jenuh menjadi hubungan linear untuk estimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan transformasi resiprokal dan membaca kemiringan serta intersep hasil linearisasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pembalikan kedua variabel mengubah persamaan jenuh menjadi hubungan linear.</li>
  <li>Intersep garis menyatakan kebalikan kapasitas maksimum model jenuh.</li>
  <li>Kemiringan garis menggabungkan kapasitas maksimum dan konstanta setengah kejenuhan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$1/y=K_m/(V_{max}x)+1/V_{max}$ merupakan bentuk resiprokal linear (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$1/y=(K_m/V_{max})(1/x)+1/V_{max}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset C menghasilkan $1/y=0,1001+4,0092(1/x)$ untuk lima pengamatan. <strong>Latihan pembaca (7B):</strong> Jika garisnya $1/y=0,125+2,5(1/x)$, tentukan intersep dan kemiringannya.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi mengubah bobot relatif pengamatan dan dapat memperbesar pengaruh nilai kecil.</p>
<h4>Keterkaitan</h4>
<p>Intersep dan kemiringan garis resiprokal digunakan untuk memperoleh parameter model.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan kemiringan sebagai $K_m$ tanpa membaginya dengan intersep.</p>
</details>
<details>
<summary><h3>C. Menghitung Vmax dan Km secara cepat</h3></summary>
<p><strong>Catatan:</strong> Parameter dapat dihitung langsung dari intersep dan kemiringan garis resiprokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kapasitas maksimum dan konstanta setengah kejenuhan dari persamaan garis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kebalikan intersep memberikan taksiran kapasitas maksimum pada model jenuh.</li>
  <li>Perbandingan kemiringan terhadap intersep menghasilkan taksiran konstanta setengah kejenuhan.</li>
  <li>Periksa satuan parameter sebelum menafsirkan hasil estimasi secara substantif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{max}=1/a$ dan $K_m=b/a$ jika garisnya $1/y=a+b(1/x)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $1/y=a+b(1/x)$, gunakan $V_{max}=1/a$ dan $K_m=b/a$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset C memberi $a=0,1001$ dan $b=4,0092$, sehingga $V_{max}=9,99$ dan $K_m=40,05$. <strong>Latihan pembaca (7C):</strong> Dari $1/y=0,2+1,6(1/x)$, hitung $V_{max}$ dan $K_m$.</p>
<h4>Batas Cakupan</h4>
<p>Hasil cepat ini mewarisi ketidakpastian dan sensitivitas dari regresi garis transformasi.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan parameter melengkapi interpretasi bentuk hiperbola pada subbab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Membalik rasio parameter sehingga nilai $K_m$ dihitung sebagai $a/b$.</p>
</details>
<details>
<summary><h3>D. Peringatan pelebaran galat di nilai x kecil</h3></summary>
<p><strong>Catatan:</strong> Resiprokal dapat memperbesar pengaruh galat terutama pada pengamatan dengan x kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana transformasi resiprokal mengubah sebaran galat pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nilai x kecil menghasilkan nilai resiprokal besar setelah transformasi dilakukan.</li>
  <li>Galat pengukuran pada pengamatan kecil dapat mendominasi kemiringan hasil regresi.</li>
  <li>Pola galat setelah transformasi mungkin tidak lagi memenuhi asumsi regresi linear.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$d(1/x)/dx=-1/x^2$ menunjukkan sensitivitas resiprokal meningkat ketika x mengecil (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$d(1/x)/dx=-1/x^2$; besar sensitivitas meningkat saat $x$ mendekati nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Perubahan x dari 1 menjadi 1,1 mengubah resiprokalnya dari 1 menjadi sekitar 0,9091. <strong>Latihan pembaca (7D):</strong> Bandingkan perubahan $1/x$ saat x naik 0,1 dari 1 dan dari 10.</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan sensitivitas ini tidak menggantikan pemeriksaan residu dan struktur galat.</p>
<h4>Keterkaitan</h4>
<p>Peringatan ini penting saat menilai estimasi cepat dari garis Lineweaver-Burk.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap transformasi resiprokal mempertahankan bobot dan distribusi galat asli.</p>
</details>
<details>
<summary><h3>E. Kapan memakai resiprokal vs nonlinear langsung</h3></summary>
<p><strong>Catatan:</strong> Pemilihan metode bergantung pada tujuan analisis, pola galat, dan kualitas data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kegunaan linearisasi resiprokal dan pemodelan nonlinear langsung.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Linearisasi resiprokal berguna untuk visualisasi awal dan perhitungan parameter sederhana.</li>
  <li>Regresi nonlinear langsung mempertahankan skala pengamatan respons dalam proses estimasi.</li>
  <li>Pilih metode dengan mempertimbangkan asumsi galat dan kecocokan model terhadap data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi nonlinear meminimalkan jumlah kuadrat residu pada skala respons asli $\sum_i(y_i-f(x_i;\theta))^2$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Linearisasi: $1/y=a+b(1/x)$; nonlinear langsung: minimalkan $SSE=\sum_i(y_i-f(x_i;\theta))^2$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset C, garis resiprokal memberi $V_{max}=9,99$ dan $K_m=40,05$ sebagai taksiran. <strong>Latihan pembaca (7E):</strong> Pilih pendekatan untuk respons dengan galat konstan pada skala y, lalu jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak ada metode yang unggul universal; periksa asumsi, residu, dan tujuan analisis.</p>
<h4>Keterkaitan</h4>
<p>Keputusan metode menggabungkan bentuk kurva, estimasi parameter, dan diagnosis galat.</p>
<h4>Kesalahan umum</h4>
<p>Memilih linearisasi hanya karena persamaannya tampak lebih mudah dihitung.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Transformasi akar</h2></summary>
<p><strong>Catatan:</strong> Transformasi akar kuadrat dapat menstabilkan ragam data cacahan, tetapi interpretasi dan ramalan perlu ditangani pada skala yang sesuai.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai transformasi akar.</p>
<details>
<summary><h3>A. Akar kuadrat untuk data cacahan Poisson</h3></summary>
<p><strong>Catatan:</strong> Untuk cacahan Poisson, akar kuadrat mengurangi ketergantungan ragam terhadap nilai rataan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan transformasi akar kuadrat pada respons cacahan Poisson.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model Poisson mengasumsikan ragam respons sama dengan rataan kondisionalnya.</li>
  <li>Transformasi akar kuadrat dapat mengurangi ketidakseragaman ragam pada cacahan.</li>
  <li>Untuk cacahan kecil, koreksi akar membantu memperbaiki pendekatan normal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $Y\sim\operatorname{Poisson}(\lambda)$, transformasi yang umum ialah $Z=\sqrt{Y}$; pendekatan terkoreksi dapat memakai $Z=\sqrt{Y+3/8}$ (Anscombe) (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z=\sqrt{Y}$; pendekatan stabilisasi ragam: $Z=2\sqrt{Y+3/8}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk cacahan $Y=16$, transformasi sederhana menghasilkan $Z=4$; nilai ini berada pada skala akar, bukan skala cacahan. <strong>Latihan pembaca (8A):</strong> Jika tiga cacahan teramati adalah 4, 9, dan 25, hitung akar kuadrat masing-masing.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi tidak mengubah cacahan menjadi data normal secara pasti dan dapat menyulitkan interpretasi.</p>
<h4>Keterkaitan</h4>
<p>Hasil transformasi menjadi dasar pembahasan kestabilan ragam pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ragam data hasil transformasi selalu konstan untuk setiap rataan dan ukuran sampel.</p>
</details>
<details>
<summary><h3>B. Menyeragamkan ragam meluas moderat</h3></summary>
<p><strong>Catatan:</strong> Efektivitas transformasi bergantung pada pola hubungan ragam dan rataan respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kapan transformasi akar dapat membantu menyeragamkan ragam yang meningkat moderat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Ragam yang bertambah seiring rataan dapat mengganggu asumsi regresi homoskedastik.</li>
  <li>Akar kuadrat sering sesuai ketika ragam meningkat kira-kira sebanding rataan.</li>
  <li>Pemeriksaan residu tetap diperlukan setelah model transformasi dipasang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi penstabil ragam memilih fungsi $g$ agar ragam $g(Y)$ relatif tidak berubah terhadap rataan; untuk Poisson, pendekatan akar kuadrat sering digunakan (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$g(y)=\sqrt{y}$; untuk model Poisson, $\operatorname{Var}(Y\mid X)=E(Y\mid X)=\mu$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika rataan cacahan naik dari 4 menjadi 16, ragam Poisson teoritis juga naik dari 4 menjadi 16, sedangkan skala akar meredam rentang tersebut. <strong>Latihan pembaca (8B):</strong> Bandingkan akar kuadrat rataan Poisson 9 dan 36, lalu jelaskan perubahan skalanya.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi akar bukan jaminan kestabilan ketika ragam meningkat lebih cepat daripada rataan.</p>
<h4>Keterkaitan</h4>
<p>Skala hasil transformasi menentukan cara membaca koefisien regresi pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Memilih transformasi hanya berdasarkan bentuk histogram tanpa meninjau residu terhadap nilai dugaan.</p>
</details>
<details>
<summary><h3>C. Tafsiran koefisien pada skala akar</h3></summary>
<p><strong>Catatan:</strong> Koefisien model pada respons akar menyatakan perubahan respons transformasi, bukan perubahan langsung cacahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan koefisien regresi ketika respons dimodelkan setelah transformasi akar kuadrat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kemiringan model menunjukkan perubahan akar respons untuk kenaikan satu unit prediktor.</li>
  <li>Efek pada skala cacahan bergantung pada tingkat respons dan kemiringan lokal.</li>
  <li>Prediksi akar negatif menandakan ekstrapolasi yang tidak masuk akal secara fisik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk model $\sqrt{Y}=\beta_0+\beta_1x+\varepsilon$, koefisien $\beta_1$ menyatakan perubahan rataan respons transformasi per unit $x$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\widehat{\sqrt{Y}}=\hat\beta_0+\hat\beta_1x$; perubahan lokal pada skala respons kira-kira $2\sqrt{Y}\,\hat\beta_1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $\hat\beta_1=0,4$, kenaikan $x$ satu unit menaikkan nilai dugaan akar respons sebesar 0,4 unit. <strong>Latihan pembaca (8C):</strong> Untuk $\widehat{\sqrt{Y}}=2+0,3x$, hitung perubahan skala akar ketika $x$ naik dari 5 menjadi 8.</p>
<h4>Batas Cakupan</h4>
<p>Perubahan pada skala asli tidak konstan karena hubungan balik bersifat kuadratik.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran koefisien pada skala akar perlu dilengkapi prosedur pengembalian ramalan pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan koefisien pada skala akar sebagai perubahan langsung jumlah cacahan.</p>
</details>
<details>
<summary><h3>D. Mengembalikan ramalan ke satuan asli</h3></summary>
<p><strong>Catatan:</strong> Pengkuadratan prediksi akar menghasilkan nilai skala asli, tetapi dapat menimbulkan bias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengembalikan prediksi dari skala akar ke satuan respons dan mengenali keterbatasannya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pengkuadratan nilai dugaan akar mengembalikan prediksi ke satuan respons semula.</li>
  <li>Kuadrat rataan transformasi umumnya bukan rataan respons asli tanpa koreksi.</li>
  <li>Koreksi bias memerlukan informasi tentang ragam galat pada skala transformasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $\hat m(x)$ memprediksi $E[\sqrt{Y}\mid x]$, pengembalian sederhana ialah $\hat Y=\hat m(x)^2$, tetapi $E[Y\mid x]\neq E[\sqrt{Y}\mid x]^2$ secara umum (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\hat Y_{\text{sederhana}}=\left(\widehat{\sqrt{Y}}\right)^2$; jika galat transformasi beragam $\sigma^2$, pendekatan rataan ialah $\hat m(x)^2+\sigma^2$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Prediksi akar 5,2 menghasilkan prediksi sederhana $5,2^2=27,04$ pada satuan respons asli. <strong>Latihan pembaca (8D):</strong> Model menghasilkan prediksi akar 3,6 dan ragam galat 0,25; hitung hasil pengkuadratan sederhana dan koreksi pendekatan.</p>
<h4>Batas Cakupan</h4>
<p>Koreksi berbasis ragam memerlukan asumsi yang memadai tentang distribusi dan struktur galat.</p>
<h4>Keterkaitan</h4>
<p>Pengembalian skala perlu dipertimbangkan ketika membandingkan akar dengan transformasi logaritma pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan bias transformasi balik lalu melaporkan kuadrat prediksi sebagai rataan pasti.</p>
</details>
<details>
<summary><h3>E. Perbandingan akar kuadrat vs logaritma</h3></summary>
<p><strong>Catatan:</strong> Akar kuadrat dan logaritma menangani pola ragam serta skala respons dengan cara berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kegunaan, interpretasi, dan batas transformasi akar kuadrat serta logaritma.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Akar kuadrat lazim dipakai untuk cacahan dengan ragam meningkat sebanding rataan.</li>
  <li>Logaritma sering sesuai untuk pertumbuhan multiplikatif dan ragam yang meningkat proporsional.</li>
  <li>Perbandingan model harus mempertimbangkan residu serta interpretasi skala asli.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi akar $g(y)=\sqrt{y}$ mempertahankan nilai nol, sedangkan transformasi logaritma $h(y)=\ln(y)$ hanya terdefinisi untuk $y>0$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$g(y)=\sqrt{y}$ untuk $y\geq0$; $h(y)=\ln(y)$ untuk $y>0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $y=0$, akar menghasilkan 0 tetapi logaritma tidak terdefinisi; untuk $y=25$, keduanya menghasilkan $5$ dan $\ln(25)$. <strong>Latihan pembaca (8E):</strong> Untuk respons 0, 4, dan 100, tentukan transformasi mana yang terdefinisi dan hitung nilai akarnya.</p>
<h4>Batas Cakupan</h4>
<p>Pilihan transformasi tidak dapat ditentukan hanya dari satu nilai respons atau kecocokan numerik.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan transformasi menghubungkan model cacahan, kestabilan ragam, tafsiran koefisien, dan prediksi balik.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan logaritma langsung pada nol atau membandingkan kecocokan tanpa memperhatikan skala.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Menaksir parameter model eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penaksiran parameter model eksponensial, interpretasi laju perubahan, serta pemeriksaan hasil pada skala respons asli.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai menaksir parameter model eksponensial.</p>
<details>
<summary><h3>A. Struktur model tumbuh dan luruh eksponensial</h3></summary>
<p><strong>Catatan:</strong> Pertumbuhan dan peluruhan eksponensial dibedakan melalui tanda parameter laju.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bentuk model eksponensial dan menafsirkan parameter skala serta laju.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model pertumbuhan memakai parameter positif untuk menggambarkan kenaikan proporsional terhadap ukuran saat ini.</li>
  <li>Laju eksponensial konstan menghasilkan perubahan absolut yang meningkat seiring respons membesar.</li>
  <li>Model peluruhan memakai laju negatif, sementara respons tetap bernilai positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=a\exp(bx),\ a>0,\ b>0$ menyatakan pertumbuhan, sedangkan nilai $b$ negatif menyatakan peluruhan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$y=a\exp(bx)$, dengan $a$ sebagai respons saat $x=0$ dan $b$ sebagai laju kontinu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset B, model taksiran memiliki $a=9,9985$ dan $b=0,3000$, sehingga respons diperkirakan tumbuh. <strong>Latihan pembaca (9A):</strong> Tuliskan model eksponensial untuk respons awal 24 dan laju peluruhan kontinu 0,08 per jam.</p>
<h4>Batas Cakupan</h4>
<p>Model mengasumsikan laju proporsional konstan dan respons positif pada rentang pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Struktur model menjadi dasar linearisasi logaritma pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan parameter $b$ sebagai perubahan absolut konstan, bukan laju proporsional.</p>
</details>
<details>
<summary><h3>B. Linearisasi logaritma dan taksiran awal</h3></summary>
<p><strong>Catatan:</strong> Transformasi logaritma mengubah hubungan eksponensial menjadi hubungan linear yang dapat ditaksir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung taksiran parameter awal melalui regresi linear pada respons yang dilogaritmakan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Logaritma natural mengubah model eksponensial menjadi hubungan linear terhadap prediktor.</li>
  <li>Intersep regresi logaritmik menaksir logaritma parameter skala model asli.</li>
  <li>Kemiringan regresi logaritmik langsung menaksir laju pertumbuhan kontinu eksponensial.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\ln(y)=\ln(a)+bx$ merupakan bentuk linear model eksponensial untuk respons positif (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\widehat{\ln(y)}=\widehat{\alpha}+\widehat{b}x$, dengan $\widehat{a}=\exp(\widehat{\alpha})$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B menghasilkan $\ln(y)=2,3024+0,3000x$, dengan $R^2_{\text{log}}=1,0000$ dan $a=9,9985$. <strong>Latihan pembaca (9B):</strong> Untuk data dengan intersep log 1,6094 dan kemiringan 0,12, hitung taksiran $a$ dan $b$.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi ini memerlukan nilai respons positif dan mengubah sasaran peminimuman galat.</p>
<h4>Keterkaitan</h4>
<p>Taksiran kemiringan dari subbab ini digunakan menghitung waktu penggandaan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan intersep logaritmik sebagai taksiran langsung parameter $a$ tanpa eksponensiasi.</p>
</details>
<details>
<summary><h3>C. Menghitung waktu penggandaan dan paruh</h3></summary>
<p><strong>Catatan:</strong> Waktu penggandaan dan paruh merangkum laju eksponensial dalam satuan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung durasi perubahan relatif tertentu dari parameter laju model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Waktu penggandaan mengukur durasi yang diperlukan respons tumbuh menjadi dua kali lipat.</li>
  <li>Waktu paruh mengukur durasi yang diperlukan respons meluruh hingga separuh nilai awal.</li>
  <li>Kedua ukuran waktu bergantung pada besar laju, bukan parameter skala.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$t_2=\ln(2)/b$ untuk pertumbuhan dan $t_{1/2}=\ln(2)/|b|$ untuk peluruhan (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$t_2=\ln(2)/b$ jika $b>0$; $t_{1/2}=\ln(2)/|b|$ jika $b&lt;0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $b=0,3000$ menghasilkan waktu penggandaan $t_2=2,31$ satuan $x$. <strong>Latihan pembaca (9C):</strong> Jika laju peluruhan kontinu sebesar 0,15 per hari, hitung waktu paruhnya.</p>
<h4>Batas Cakupan</h4>
<p>Interpretasi durasi mengandaikan laju tetap pada rentang waktu yang dianalisis.</p>
<h4>Keterkaitan</h4>
<p>Nilai laju yang diperoleh melalui linearisasi menentukan kedua ukuran waktu.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan nilai mutlak pada laju negatif ketika menghitung waktu paruh.</p>
</details>
<details>
<summary><h3>D. Galat multiplikatif vs galat aditif</h3></summary>
<p><strong>Catatan:</strong> Pilihan skala galat menentukan bobot observasi dan interpretasi ketidakpastian model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan asumsi galat pada skala asli dari asumsi galat pada skala logaritmik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Galat aditif mengukur selisih respons teramati terhadap nilai prediksi skala asli.</li>
  <li>Galat multiplikatif menggambarkan variasi relatif yang sebanding dengan besar respons.</li>
  <li>Transformasi logaritma dapat menyetarakan variasi relatif pada rentang respons lebar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=a\exp(bx)\varepsilon$ menyatakan galat multiplikatif, sedangkan $y=a\exp(bx)+\epsilon$ menyatakan galat aditif (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat aditif: $e_i=y_i-\widehat{y}_i$; galat log: $r_i=\ln(y_i)-\ln(\widehat{y}_i)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk prediksi 20 dan observasi 22, galat aditifnya 2, sedangkan rasio observasi terhadap prediksi 1,1. <strong>Latihan pembaca (9D):</strong> Bandingkan galat aditif dan rasio observasi-prediksi ketika observasi 36 dan prediksi 30.</p>
<h4>Batas Cakupan</h4>
<p>Galat log tidak terdefinisi untuk observasi nol atau negatif.</p>
<h4>Keterkaitan</h4>
<p>Asumsi galat menentukan apakah regresi dilakukan pada skala asli atau logaritmik.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap peminimuman galat kuadrat log setara dengan peminimuman galat kuadrat asli.</p>
</details>
<details>
<summary><h3>E. Verifikasi kurva kembali pada skala asli</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan pada skala asli memastikan prediksi dan galat menjawab kebutuhan pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa hasil transformasi dengan menghitung prediksi dan diagnostik pada satuan respons asli.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Eksponensiasi prediksi log mengembalikan nilai taksiran ke satuan respons semula.</li>
  <li>Residual skala asli memperlihatkan selisih prediksi yang langsung dapat ditafsirkan.</li>
  <li>Plot observasi terhadap kurva membantu menilai pola penyimpangan dan kecocokan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\widehat{y}(x)=\exp(\widehat{\alpha}+\widehat{b}x)$ mengembalikan prediksi log ke skala respons asli (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\widehat{y}_i=\exp(\widehat{\alpha}+\widehat{b}x_i)$ dan $e_i=y_i-\widehat{y}_i$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset B pada $x=5$, substitusi $a=9,9985$ dan $b=0,3000$ memberi prediksi sekitar 44,8. <strong>Latihan pembaca (9E):</strong> Dengan model $\widehat{y}=12\exp(0,2x)$, hitung prediksi skala asli saat $x=3$.</p>
<h4>Batas Cakupan</h4>
<p>Eksponensiasi prediksi log tidak otomatis menghasilkan taksiran rerata respons tanpa koreksi bias.</p>
<h4>Keterkaitan</h4>
<p>Verifikasi ini melengkapi taksiran parameter serta pemeriksaan asumsi galat.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan prediksi logaritmik sebagai nilai respons tanpa transformasi balik.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Kurva tumbuh dan batas jenuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kurva pertumbuhan yang mendekati batas jenuh melalui model logistik, Michaelis-Menten, von Bertalanffy, dan Gompertz.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 6 subbab terstruktur mengenai kurva tumbuh dan batas jenuh.</p>
<details>
<summary><h3>A. Konsep daya dukung dan asimtot atas</h3></summary>
<p><strong>Catatan:</strong> Daya dukung menyatakan batas teoritis yang didekati respons ketika prediktor meningkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan makna batas jenuh dan menafsirkannya sebagai asimtot atas.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Daya dukung membatasi respons maksimum yang dapat dicapai menurut asumsi model.</li>
  <li>Asimtot atas menunjukkan nilai pendekatan, bukan selalu pengamatan maksimum aktual.</li>
  <li>Parameter batas perlu ditafsirkan bersama rentang prediktor dan konteks pengukuran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\lim_{x\to\infty} f(x)=K$ menyatakan bahwa respons mendekati batas atas $K$ saat prediktor bertambah (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\lim_{x\to\infty} f(x)=K$</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada model Michaelis-Menten Dataset C, $V_{\max}=9,99$ menjadi batas respons saat $x$ membesar. <strong>Latihan pembaca (10A):</strong> Jika $f(x)=12x/(30+x)$, tentukan asimtot atas ketika $x$ meningkat tanpa batas.</p>
<h4>Batas Cakupan</h4>
<p>Batas teoritis tidak menjamin data teramati pernah mencapai nilai tersebut.</p>
<h4>Keterkaitan</h4>
<p>Konsep asimtot menjadi dasar interpretasi model logistik dan kurva saturasi.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan daya dukung dengan nilai observasi terbesar dapat menghasilkan interpretasi keliru.</p>
</details>
<details>
<summary><h3>B. Model logistik berbentuk huruf S</h3></summary>
<p><strong>Catatan:</strong> Kurva logistik menggambarkan pertumbuhan yang melambat setelah respons mendekati daya dukung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi peran parameter laju, titik tengah, dan daya dukung pada model logistik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kurva logistik mengawali pertumbuhan lambat sebelum memasuki kenaikan yang lebih cepat.</li>
  <li>Titik belok menandai perubahan arah kelengkungan pada lintasan pertumbuhan berbentuk S.</li>
  <li>Setelah titik belok, pertambahan respons melambat mendekati kapasitas maksimum model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f(x)=K/(1+Ae^{-rx})$ adalah bentuk logistik dengan batas atas $K$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$f(x)=\dfrac{K}{1+Ae^{-r(x-x_0)}}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $K=100$, $A=9$, dan $r=0,5$, model memprediksi $f(x)=10$ saat $x=x_0$ (karena $e^0=1$, sehingga $f(x_0)=100/(1+9)=10$). <strong>Latihan pembaca (10B):</strong> Untuk $K=80$, $A=3$, dan $r=0,4$, hitung prediksi model pada $x=x_0$.</p>
<h4>Batas Cakupan</h4>
<p>Bentuk S logistik mengasumsikan batas atas dan pola pertumbuhan yang teratur.</p>
<h4>Keterkaitan</h4>
<p>Model ini menerapkan konsep daya dukung melalui asimtot atas yang eksplisit.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan parameter titik tengah dapat menggeser interpretasi fase kenaikan tercepat.</p>
</details>
<details>
<summary><h3>C. Model saturasi Michaelis-Menten</h3></summary>
<p><strong>Catatan:</strong> Model Michaelis-Menten menghubungkan peningkatan prediktor dengan respons yang akhirnya menjenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan parameter maksimum dan konstanta setengah saturasi dari kurva Michaelis-Menten.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Respons meningkat tajam pada prediktor rendah lalu kenaikannya semakin kecil.</li>
  <li>Parameter $V_{\max}$ menyatakan batas atas respons menurut persamaan saturasi.</li>
  <li>Konstanta $K_m$ menunjukkan prediktor saat respons mencapai separuh nilai maksimum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=V_{\max}x/(K_m+x)$ mencapai $V_{\max}/2$ saat $x=K_m$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$y=\dfrac{V_{\max}x}{K_m+x}$; bentuk Lineweaver-Burk: $\dfrac{1}{y}=\dfrac{K_m}{V_{\max}}\dfrac{1}{x}+\dfrac{1}{V_{\max}}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset C menghasilkan $1/y=0,1001+4,0092(1/x)$, $V_{\max}=9,99$, dan $K_m=40,05$. <strong>Latihan pembaca (10C):</strong> Untuk $V_{\max}=12$ dan $K_m=30$, hitung respons saat $x=30$.</p>
<h4>Batas Cakupan</h4>
<p>Linearisasi resiprokal dapat mengubah pengaruh galat pengamatan pada estimasi parameter.</p>
<h4>Keterkaitan</h4>
<p>Model ini merupakan contoh kurva jenuh dengan asimtot atas yang terukur.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan $K_m$ sebagai batas maksimum mencampuradukkan parameter skala dan saturasi.</p>
</details>
<details>
<summary><h3>D. Model von Bertalanffy dan Gompertz</h3></summary>
<p><strong>Catatan:</strong> Model von Bertalanffy dan Gompertz menawarkan bentuk pertumbuhan jenuh dengan struktur berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali persamaan umum kedua model dan membedakan pola pertumbuhannya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model von Bertalanffy mendeskripsikan pertumbuhan menuju ukuran asimtotik melalui perubahan bersih.</li>
  <li>Model Gompertz menghasilkan kurva asimetris dengan titik belok sebelum batas jenuh.</li>
  <li>Pemilihan bentuk model sebaiknya mempertimbangkan mekanisme dan pola data teramati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$y=A(1-Be^{-kx})^3$ dan $y=Ae^{-Be^{-kx}}$ merupakan bentuk umum von Bertalanffy dan Gompertz (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>von Bertalanffy: $y=A(1-Be^{-kx})^3$; Gompertz: $y=Ae^{-Be^{-kx}}$</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Gompertz dengan $A=100$, $B=2$, dan $k=0,5$, prediksi saat $x=0$ adalah $100e^{-2}$. <strong>Latihan pembaca (10D):</strong> Gunakan model von Bertalanffy dengan $A=50$, $B=0,8$, dan $k=0,2$ untuk menghitung $y$ saat $x=5$.</p>
<h4>Batas Cakupan</h4>
<p>Parameter asimtot dan laju dapat sulit dipisahkan jika data belum mencakup fase jenuh.</p>
<h4>Keterkaitan</h4>
<p>Kedua model memperluas pilihan kurva nonlinier untuk data pertumbuhan terbatas.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kedua model memiliki bentuk simetris dapat menyesatkan pemilihan kurva.</p>
</details>
<details>
<summary><h3>E. Ciri visual fase lambat, cepat, dan jenuh</h3></summary>
<p><strong>Catatan:</strong> Pola visual membantu membedakan fase pertumbuhan dan menilai kecocokan model jenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca perubahan kemiringan kurva untuk mengenali fase lambat, cepat, dan jenuh.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Fase lambat tampak melalui kemiringan kecil pada bagian awal kurva.</li>
  <li>Fase cepat ditandai kenaikan respons yang besar pada perubahan prediktor serupa.</li>
  <li>Fase jenuh memperlihatkan kemiringan menurun saat kurva mendekati batas atas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f'(x)$ menggambarkan laju perubahan lokal, sedangkan $f''(x)$ menunjukkan perubahan kelengkungan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$f'(x)=\dfrac{df(x)}{dx}$; fase cepat berkaitan dengan nilai besar $|f'(x)|$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada logistik, laju maksimum terjadi di titik tengah; pada Michaelis-Menten, kemiringan berkurang saat $x$ meningkat. <strong>Latihan pembaca (10E):</strong> Untuk $f(x)=100x/(20+x)$, bandingkan kemiringan turunan pada $x=10$ dan $x=100$.</p>
<h4>Batas Cakupan</h4>
<p>Skala sumbu yang berbeda dapat mengubah kesan visual terhadap laju pertumbuhan.</p>
<h4>Keterkaitan</h4>
<p>Pembacaan fase visual membantu menghubungkan data dengan bentuk persamaan jenuh.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kejenuhan dari beberapa titik datar tanpa memeriksa rentang prediktor berisiko.</p>
</details>
<details>
<summary><h3>F. Menilai sensitivitas parameter awal pada kurva logistik</h3></summary>
<p><strong>Catatan:</strong> Estimasi numerik kurva logistik tiga parameter sangat bergantung pada nilai awal $(K_0, A_0, r_0)$ yang masuk akal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tebakan awal praktis untuk kapasitas daya dukung $K$, parameter posisi $A$, dan laju pertumbuhan $r$ agar algoritma iteratif konvergen stabil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tebak $K_0$ sedikit di atas nilai maksimum pengamatan apabila data sudah tampak melandai.</li>
  <li>Perkirakan titik belok $x_0$ di area tempat kemiringan kurva tampak paling curam.</li>
  <li>Uji beberapa kombinasi nilai awal berbeda untuk memastikan solusi tidak terjebak di optimum lokal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model logistik $f(x)=K/[1+Ae^{-r(x-x_0)}]$ bersifat nonlinier pada parameter $A$, $r$, dan $x_0$, sehingga pendugaan kuadrat terkecil dilakukan secara iteratif (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Plot data untuk membaca batas atas sementara ($K_0$). Langkah 2: Linearisasi kasar lewat $\ln[(K_0-y)/y]$ terhadap $x$ untuk memperoleh tebakan awal $r_0$ dan $x_0$. Langkah 3: Jalankan estimasi nonlinier dengan dua atau tiga titik awal berbeda. Langkah 4: Bandingkan nilai SSE akhir untuk memastikan konvergensi ke solusi global.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika data populasi mendekati 95 individu dan tampak melandai, menetapkan $K_0=100$ lebih aman daripada $K_0=200$, karena nilai $K_0$ terlalu tinggi dapat membuat estimasi $r$ tidak stabil. <strong>Latihan pembaca (10F):</strong> Data pangsa pasar naik dari 8% (bulan 1) ke 45% (bulan 5) dan 82% (bulan 10); usulkan nilai awal $(K_0, x_0)$ yang rasional sebelum optimasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode algoritmik spesifik seperti rincian derivatif Levenberg-Marquardt.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan tahap komputasi sebelum perbandingan kecocokan model dan validasi pada Bab 11 serta Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memakai nilai awal sembarang seperti $(1,1,1)$ lalu menerima hasil akhir yang tidak konvergen.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Membandingkan beberapa bentuk model</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ukuran galat, kriteria informasi, interpretasi ilmiah, dan keputusan praktis untuk membandingkan model.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai membandingkan beberapa bentuk model.</p>
<details>
<summary><h3>A. Menyamakan skala galat sebelum membandingkan</h3></summary>
<p><strong>Catatan:</strong> Galat dari respons yang ditransformasi perlu dikembalikan atau disetarakan skalanya sebelum dibandingkan dengan galat respons asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan skala respons yang sesuai untuk membandingkan galat antarmodel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi log mengubah jarak residual dan bobot relatif pengamatan pada skala respons.</li>
  <li>Galat pada skala log menggambarkan kecocokan relatif, bukan selisih absolut satuan pengukuran.</li>
  <li>Koreksi bias retransformasi diperlukan ketika prediksi rata-rata respons asli menjadi sasaran analisis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $e_i=y_i-\hat{y}_i$, maka residual pada skala respons asli menyatakan selisih pengamatan dan prediksi dalam satuan yang sama (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model yang dipasang pada $\ln(y)$, hitung prediksi kembali sebagai $\hat{y}_i=\exp(\widehat{\ln(y_i)})$, lalu evaluasi residual pada skala $y$; jika galat log diasumsikan normal, koreksi faktor bias dapat dipertimbangkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, transformasi menghasilkan $\ln(y)=2{,}3024+0{,}3000x$; untuk $x=0$, prediksi baliknya $\exp(2{,}3024)$, sekitar $10{,}00$, sehingga residual harus dihitung dalam satuan populasi, bukan satuan log. <strong>Latihan pembaca (11A):</strong> Untuk prediksi model log sebesar $\widehat{\ln(y)}=2{,}5$ dan pengamatan $y=13{,}0$, hitung prediksi balik serta residual pada skala asli.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini tidak mengembangkan koreksi bias untuk distribusi galat yang tidak normal.</p>
<h4>Keterkaitan</h4>
<p>Konsep residual dan asumsi galat melanjutkan dasar regresi linier baku dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan RMSE skala log dengan RMSE skala asli mencampurkan ukuran galat yang tidak sebanding.</p>
</details>
<details>
<summary><h3>B. Perbandingan RMSE pada skala asli</h3></summary>
<p><strong>Catatan:</strong> RMSE pada satuan respons memudahkan penafsiran besar galat prediksi dalam konteks pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung dan menggunakan RMSE untuk membandingkan prediksi model pada skala respons asli.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>RMSE memberi bobot lebih besar kepada residual berukuran besar daripada ukuran galat absolut.</li>
  <li>Perbandingan antarmodel mensyaratkan respons dan pengamatan evaluasi yang sama.</li>
  <li>Validasi di luar sampel mengukur kemampuan prediksi lebih langsung daripada kecocokan data pelatihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Akar galat kuadrat rata-rata didefinisikan sebagai $\mathrm{RMSE}=\sqrt{\sum_{i=1}^{n}(y_i-\hat{y}_i)^2/n}$ dan dinyatakan dalam satuan respons (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung residual setiap pengamatan pada skala asli, kuadratkan dan jumlahkan, lalu bagi jumlah tersebut dengan banyak pengamatan sebelum mengambil akar kuadrat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, $\mathrm{SSE}=0{,}0186$ dan $n=7$, sehingga $\mathrm{RMSE}=\sqrt{0{,}0186/7}\approx0{,}0515$ ton/ha. <strong>Latihan pembaca (11B):</strong> Model pertama memiliki SSE $0{,}0186$ pada tujuh pengamatan, sedangkan model kedua memiliki SSE $0{,}0300$; hitung kedua RMSE dan tentukan yang lebih kecil.</p>
<h4>Batas Cakupan</h4>
<p>RMSE tidak dengan sendirinya menunjukkan apakah selisih prediksi penting secara ilmiah.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan RMSE mengandalkan konsep jumlah kuadrat residual yang dibahas pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Memilih model hanya karena RMSE pelatihan paling kecil dapat mengabaikan kemampuan generalisasi.</p>
</details>
<details>
<summary><h3>C. Membandingkan AICc untuk sampel kecil</h3></summary>
<p><strong>Catatan:</strong> AICc menyeimbangkan kecocokan model dan kompleksitas dengan koreksi yang relevan bagi sampel kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung AICc secara konsisten dan menggunakan perbedaannya sebagai dukungan pemilihan model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Jumlah parameter mencakup parameter rerata dan parameter varians galat pada formulasi Gaussian.</li>
  <li>Seluruh kandidat harus menggunakan respons dan himpunan pengamatan yang sama.</li>
  <li>Selisih AICc mengukur dukungan relatif, bukan probabilitas mutlak kebenaran model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk model Gaussian, $\mathrm{AICc}=n\ln(\mathrm{SSE}/n)+2k+\frac{2k(k+1)}{n-k-1}$, dengan $k$ jumlah parameter yang dihitung (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan SSE dan jumlah parameter $k$ dengan konvensi yang sama untuk semua kandidat, lalu substitusikan bersama ukuran sampel $n$ ke rumus AICc; nilai lebih kecil lebih didukung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebagai ilustrasi dengan $n=7$ dan $k=3$, koreksi sampel kecil adalah $2(3)(4)/(7-3-1)=24/3=8$; komponen ini harus ditambahkan pada bagian kecocokan dan penalti parameter. <strong>Latihan pembaca (11C):</strong> Dengan $n=12$, $k=2$, dan SSE $4{,}8$, hitung AICc Gaussian menggunakan rumus pada subbab ini.</p>
<h4>Batas Cakupan</h4>
<p>AICc tidak membandingkan model yang dipasang pada respons atau data berbeda.</p>
<h4>Keterkaitan</h4>
<p>SSE yang diperlukan dalam AICc berasal dari kerangka estimasi regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan parameter varians atau menggunakan jumlah parameter yang berbeda konvensinya merusak perbandingan AICc.</p>
</details>
<details>
<summary><h3>D. Pertimbangan interpretasi domain ilmiah</h3></summary>
<p><strong>Catatan:</strong> Keunggulan numerik model perlu ditinjau bersama makna parameter, satuan, dan rentang penerapannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai apakah bentuk model dan parameter terpilih masuk akal bagi bidang kajian.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Parameter perlu ditafsirkan memakai satuan dan mekanisme yang relevan bagi bidang kajian.</li>
  <li>Prediksi di luar rentang pengamatan membutuhkan dukungan teori atau data tambahan.</li>
  <li>Kecocokan statistik tinggi tidak menjamin mekanisme ilmiah telah terwakili dengan benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter bermakna secara ilmiah apabila estimasi dan satuannya dapat ditautkan pada besaran atau mekanisme domain yang diteliti (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa satuan setiap parameter, bandingkan tandanya dengan teori, dan tandai rentang prediksi yang didukung oleh pengamatan; untuk pertumbuhan eksponensial, hitung waktu penggandaan sebagai $t_2=\ln(2)/b$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $b=0{,}3000$ menghasilkan $t_2=\ln(2)/0{,}3000\approx2{,}31$ satuan waktu, yang dapat dibandingkan dengan skala waktu proses biologis. <strong>Latihan pembaca (11D):</strong> Jika laju pertumbuhan hasil pemodelan adalah $b=0{,}24$ per hari, hitung waktu penggandaan dan sebutkan satuan hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Penilaian domain memerlukan pengetahuan substantif yang tidak dapat digantikan oleh kriteria statistik.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran koefisien dan batas prediksi melengkapi pembahasan regresi linier baku pada Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap parameter yang signifikan secara statistik otomatis memiliki arti praktis atau mekanistik.</p>
</details>
<details>
<summary><h3>E. Membuat tabel keputusan pemilihan model</h3></summary>
<p><strong>Catatan:</strong> Tabel keputusan merangkum bukti statistik dan pertimbangan substantif agar pemilihan model dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun perbandingan kandidat yang transparan dan memilih model dengan alasan yang terdokumentasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kriteria keputusan sebaiknya ditetapkan sebelum meninjau hasil akhir setiap kandidat.</li>
  <li>Catat rentang validasi dan skala respons agar perbandingan dapat diaudit.</li>
  <li>Nyatakan alasan substantif ketika keputusan menyimpang dari urutan kriteria numerik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel keputusan model adalah ringkasan kandidat beserta ukuran kecocokan, kompleksitas, interpretasi, dan alasan pemilihan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat satu baris per kandidat dan kolom untuk skala respons, RMSE validasi, AICc, kelayakan domain, serta keputusan; tandai kriteria yang tidak tersedia, bukan menggantinya dengan angka rekaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, tabel dapat mencatat model kuadratik dengan $R^2=0{,}9985$, SSE $0{,}0186$, puncak $78{,}00$ kg/ha, dan hasil puncak $6{,}12$ ton/ha, sambil menandai AICc sebagai belum dihitung. <strong>Latihan pembaca (11E):</strong> Susun satu baris keputusan untuk dua model dengan RMSE validasi $0{,}08$ dan $0{,}11$ ton/ha; model pertama memiliki AICc $15{,}2$, model kedua $13{,}9$, dan hanya model pertama sesuai teori.</p>
<h4>Batas Cakupan</h4>
<p>Tabel keputusan merangkum bukti, tetapi tidak menggantikan penilaian dan tanggung jawab peneliti.</p>
<h4>Keterkaitan</h4>
<p>Format perbandingan ini menerapkan evaluasi kecocokan regresi linier baku Buku 19–21 pada beragam bentuk model.</p>
<h4>Kesalahan umum</h4>
<p>Menyembunyikan kriteria yang bertentangan membuat alasan pemilihan model tidak transparan.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum model nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengenali dan mencegah kekeliruan saat membandingkan, menafsirkan, dan menggunakan model nonlinier.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai kesalahan umum model nonlinier.</p>
<details>
<summary><h3>A. Membandingkan R-kuadrat beda skala respons</h3></summary>
<p><strong>Catatan:</strong> Nilai R-kuadrat dari respons asli dan respons yang ditransformasi merujuk pada skala galat yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kecocokan pada skala transformasi dari kecocokan pada skala respons asli.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi respons mengubah kontribusi relatif setiap pengamatan terhadap jumlah kuadrat galat.</li>
  <li>Penilaian prediksi sebaiknya memakai skala yang relevan bagi keputusan praktis.</li>
  <li>Plot residual pada skala asli membantu mengungkap pola yang tersamarkan setelah transformasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien determinasi pada skala respons $Y$ dinotasikan $R_Y^2$ dan merangkum variasi yang dijelaskan pada skala tersebut (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung prediksi pada skala asli, lalu evaluasi $R_Y^2=1-\mathrm{SSE}_Y/\mathrm{SST}_Y$ menggunakan respons dan prediksi asli. Jangan membandingkan nilai itu langsung dengan $R^2$ yang dihitung dari $\ln(Y)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $R^2_{\log}=1{,}0000$ berasal dari respons logaritmik, sedangkan pengamatan pertama adalah $10{,}0$ dan taksiran awalnya $9{,}9985$ pada skala asli. <strong>Latihan pembaca (12A):</strong> Untuk data respons 4, 8, dan 16, bandingkan skala respons asli dengan skala logaritmik dan jelaskan skala evaluasi yang sesuai jika galat absolut menjadi dasar keputusan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini terbatas pada perbandingan kecocokan antarskala respons, bukan pemilihan seluruh keluarga model.</p>
<h4>Keterkaitan</h4>
<p>Bab ini melengkapi regresi linier baku dalam Buku 19–21 dengan perhatian pada perubahan skala respons.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memilih model hanya karena nilai R-kuadrat transformasinya tampak paling tinggi.</p>
</details>
<details>
<summary><h3>B. Mengabaikan bias transformasi balik</h3></summary>
<p><strong>Catatan:</strong> Transformasi balik dari prediksi logaritmik umumnya tidak menghasilkan taksiran rata-rata respons yang tidak bias.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali kebutuhan koreksi saat mengubah prediksi logaritmik kembali ke skala asli.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Ragam galat logaritmik menentukan besarnya perbedaan antara median dan rataan respons.</li>
  <li>Faktor koreksi perlu diestimasi dari residual model, bukan ditetapkan sembarangan.</li>
  <li>Validasi pada skala asli menguji dampak koreksi terhadap ketepatan prediksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $\ln(Y)=\eta+\varepsilon$ dan $\varepsilon$ normal dengan ragam $\sigma^2$, rataan bersyarat respons adalah $\exp(\eta+\sigma^2/2)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk galat lognormal, ubah prediksi linear log $\hat\eta$ menjadi $\hat Y=\exp(\hat\eta+\hat\sigma^2/2)$. Estimasikan $\hat\sigma^2$ dari residual pada skala log.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, taksiran parameter awal adalah $9{,}9985$; jika ragam residual log diasumsikan $0{,}04$, koreksi faktor adalah $\exp(0{,}02)\approx1{,}0202$, sehingga taksiran terkoreksi sekitar $10{,}2005$. <strong>Latihan pembaca (12B):</strong> Suatu model log-linear biaya produksi menghasilkan prediksi $\hat{w}=\ln(\text{biaya})=2{,}4$ dengan ragam residual log $\hat{\sigma}^2=0{,}16$; hitung taksiran biaya naif $\exp(\hat{w})$ dan taksiran terkoreksi $\exp(\hat{w}+\hat{\sigma}^2/2)$, lalu bandingkan persentase biasnya.</p>
<h4>Batas Cakupan</h4>
<p>Koreksi lognormal ini mengandaikan galat log normal dan ragamnya terestimasi secara memadai.</p>
<h4>Keterkaitan</h4>
<p>Konsep transformasi balik memperluas interpretasi koefisien regresi linier baku dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap $\exp(\hat\eta)$ sebagai taksiran rataan respons tanpa memeriksa ragam residual.</p>
</details>
<details>
<summary><h3>C. Ekstrapolasi jauh di luar data historis</h3></summary>
<p><strong>Catatan:</strong> Prediksi di luar rentang pengamatan dapat menyimpang karena bentuk kurva yang dipasang belum tentu berlaku jauh dari data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai risiko ekstrapolasi menggunakan rentang data dan perilaku model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Ketidakpastian prediksi meningkat ketika jarak titik sasaran dari rentang pengamatan bertambah.</li>
  <li>Bentuk polinomial dapat berbalik arah tanpa dukungan pengamatan tambahan.</li>
  <li>Pengetahuan mekanistik membantu membatasi prediksi pada wilayah yang masuk akal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ekstrapolasi adalah penggunaan model untuk memperkirakan respons pada nilai prediktor di luar rentang pengamatan (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan rentang teramati $[x_{\min},x_{\max}]$ dan tandai setiap sasaran di luarnya sebagai ekstrapolasi. Laporkan prediksi tersebut bersama asumsi bentuk model dan ketidakpastiannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, rentang pupuk teramati adalah 0 sampai 120 kg/ha; substitusi $x=160$ ke persamaan yang diberikan menghasilkan $\hat y=2{,}0429+0{,}10446(160)-0{,}000670(160)^2=1{,}6045$ ton/ha, di luar rentang pengamatan. <strong>Latihan pembaca (12C):</strong> Model kuadratik menghasilkan prediksi pada $x=150$, sementara data hanya mencakup $x=10$ sampai $90$; identifikasi risiko dan informasi tambahan yang diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini menyoroti ekstrapolasi kuantitatif, bukan validasi mekanistik lengkap bagi model.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan rentang prediksi ini melengkapi penggunaan garis regresi linier baku dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyajikan prediksi jauh di luar rentang data seolah-olah didukung langsung oleh pengamatan.</p>
</details>
<details>
<summary><h3>D. Memaksakan derajat tinggi pada n kecil</h3></summary>
<p><strong>Catatan:</strong> Polinomial berderajat tinggi dapat mengikuti fluktuasi sampel ketika jumlah pengamatan terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali risiko kompleksitas polinomial yang tidak sebanding dengan ukuran sampel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Derajat tinggi mengurangi derajat bebas yang tersedia untuk mengestimasi variasi residual.</li>
  <li>Perubahan kecil pada pengamatan dapat menggeser kurva secara tajam.</li>
  <li>Validasi silang membantu menilai kestabilan prediksi di luar sampel pelatihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Derajat polinomial $p$ adalah pangkat tertinggi prediktor dalam model, sedangkan jumlah parameter koefisiennya $p+1$ (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $n$ pengamatan dan polinomial berderajat $p$, derajat bebas residual adalah $n-(p+1)$ jika matriks desain berpangkat penuh. Periksa derajat bebas dan galat validasi sebelum menaikkan $p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki $n=7$; polinomial derajat enam memakai tujuh koefisien, sehingga derajat bebas residualnya $7-(6+1)=0$ dan galat pelatihan tidak menyediakan taksiran variasi residual. <strong>Latihan pembaca (12D):</strong> Dengan $n=9$ pengamatan, hitung derajat bebas residual untuk polinomial derajat lima dan usulkan satu pemeriksaan validasi yang relevan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini berfokus pada pemilihan derajat polinomial untuk sampel kecil.</p>
<h4>Keterkaitan</h4>
<p>Prinsip parsimoni di sini juga mendukung pemodelan regresi linier baku dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memilih derajat tinggi karena kecocokan pelatihan meningkat tanpa memeriksa kestabilan prediksi.</p>
</details>
<details>
<summary><h3>E. Menyamakan korelasi tinggi dengan kecocokan kurva</h3></summary>
<p><strong>Catatan:</strong> Korelasi merangkum asosiasi linear, tetapi tidak memastikan bentuk kurva atau kecocokan model tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kekuatan asosiasi linear dari kecocokan bentuk model nonlinier.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pola residual menunjukkan struktur kurva yang tidak diringkas oleh satu angka korelasi.</li>
  <li>Korelasi sensitif terhadap rentang prediktor dan pengamatan ekstrem.</li>
  <li>Perbandingan model perlu mempertimbangkan tujuan inferensi serta ketepatan prediksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi Pearson $r$ mengukur arah dan kekuatan asosiasi linear antara dua variabel kuantitatif (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $r$ untuk ringkasan asosiasi linear, lalu periksa diagram pencar dan residual model. Nilai $r$ saja tidak menguji apakah bentuk kurva yang dipilih sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, perubahan berurutan respons adalah $3{,}5$, $4{,}7$, $6{,}4$, $8{,}6$, dan $11{,}6$; kenaikan itu tidak konstan, meskipun hubungan dengan $x$ tampak kuat. <strong>Latihan pembaca (12E):</strong> Untuk pasangan data $x=(0,1,2,3,4)$ dan $y=(2,3,6,11,18)$, jelaskan mengapa pemeriksaan korelasi saja belum cukup untuk menilai bentuk hubungan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini membedakan ringkasan asosiasi linear dari pemeriksaan kecocokan kurva.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini memperjelas interpretasi korelasi dan regresi linier baku pada Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa korelasi kuat membuktikan model kurva tertentu telah cocok.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Latihan polinomial</h2></summary>
<p><strong>Catatan:</strong> Bab 13 melatih pemodelan polinomial, penentuan titik optimum, pemusatan prediktor, evaluasi kecocokan, dan pemeriksaan overfitting.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai latihan polinomial.</p>
<details>
<summary><h3>A. Latihan fit kuadratik Dataset A</h3></summary>
<p><strong>Catatan:</strong> Data pupuk dan hasil panen digunakan untuk membangun serta menafsirkan model kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung prediksi kuadratik dan menilai kecocokan model berdasarkan data panen.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Susun pasangan pengamatan pupuk dan panen menurut urutan dosis yang tersedia.</li>
  <li>Tafsirkan koefisien linear bersama koefisien kuadrat terhadap perubahan hasil.</li>
  <li>Periksa prediksi model pada dosis yang tercatat dalam dataset.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Regresi kuadratik menyatakan hubungan respons dan prediktor melalui model $\hat{y}=\hat{\beta}_0+\hat{\beta}_1x+\hat{\beta}_2x^2$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi koefisien dengan kuadrat terkecil, lalu substitusikan dosis yang ditanyakan ke model taksiran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, modelnya $\hat{y}=2{,}0429+0{,}10446x-0{,}000670x^2$; pada $x=80$, prediksi $6{,}1117$ ton/ha (dari koefisien terbulatkan; perhitungan tanpa pembulatan memberi sekitar $6{,}1143$ ton/ha). <strong>Latihan pembaca (13A):</strong> Gunakan Dataset A untuk menghitung prediksi hasil panen pada dosis 40 kg/ha dan bandingkan dengan pengamatan 5,1 ton/ha.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini membatasi pemodelan pada polinom kuadratik dan tidak membahas inferensi koefisien.</p>
<h4>Keterkaitan</h4>
<p>Pembentukan model berangkat dari regresi linier baku yang dibahas dalam Buku 19–21 dengan menambahkan suku kuadrat.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menghilangkan suku kuadrat saat menghitung prediksi.</p>
</details>
<details>
<summary><h3>B. Latihan mencari dosis optimum panen</h3></summary>
<p><strong>Catatan:</strong> Titik puncak kurva hasil panen dipakai untuk menentukan dosis pupuk yang memaksimalkan prediksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh dosis optimum dan hasil panen maksimum taksiran dari koefisien kuadratik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Identifikasi arah kelengkungan kurva sebelum menafsirkan titik stasionernya.</li>
  <li>Bedakan dosis optimum matematis dari dosis yang benar-benar diuji.</li>
  <li>Laporkan hasil maksimum taksiran bersama satuan respons yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kuadratik dengan kelengkungan negatif, dosis puncak adalah $x^*=-\hat{\beta}_1/(2\hat{\beta}_2)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan koefisien linear dan kuadrat ke rumus titik puncak, kemudian substitusikan $x^*$ ke fungsi taksiran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memberikan $x^*=78.00$ kg/ha dan prediksi maksimum $y^*=6.12$ ton/ha. <strong>Latihan pembaca (13B):</strong> Dengan model Dataset A, hitung prediksi hasil pada dosis optimum 78 kg/ha dan selisihnya dari prediksi pada 60 kg/ha.</p>
<h4>Batas Cakupan</h4>
<p>Penentuan optimum dibatasi pada puncak kurva taksiran, bukan rekomendasi agronomis.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran koefisien mengikuti landasan regresi linier baku dalam Buku 19–21, sedangkan optimasi memanfaatkan suku kuadrat.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut titik minimum sebagai dosis optimum tanpa memeriksa tanda koefisien kuadrat.</p>
</details>
<details>
<summary><h3>C. Latihan pemusatan peubah x-60</h3></summary>
<p><strong>Catatan:</strong> Pemusatan dosis pada nilai 60 membantu menata koefisien dan mengurangi kolinearitas antarprediktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengubah prediktor menjadi $x_c=x-60$ dan menginterpretasikan koefisien hasil pemusatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Hitung nilai prediktor terpusat untuk setiap dosis pada data pengamatan.</li>
  <li>Hubungkan intersep model terpusat dengan respons taksiran pada pusat dosis.</li>
  <li>Bandingkan struktur prediktor sebelum dan sesudah pemusatan tanpa mengubah respons.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemusatan prediktor mengubah skala lokasinya melalui $x_c=x-60$ tanpa mengubah nilai respons (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangi 60 dari setiap nilai $x$, lalu estimasi model menggunakan $x_c$ dan $x_c^2$ sebagai prediktor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset D, $x=80$ menghasilkan $x_c=20$; model terpusat memprediksi $5.9000+0.02411(20)-0{,}000670(20^2)=6.1142$ ton/ha. <strong>Latihan pembaca (13C):</strong> Pada Dataset A, hitung $x_c$ untuk dosis 20 kg/ha dan tentukan prediksi menggunakan model Dataset D.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini membahas pemusatan pada 60 dan tidak membandingkan pusat alternatif.</p>
<h4>Keterkaitan</h4>
<p>Pemusatan mempertahankan kerangka regresi linier baku dalam Buku 19–21, tetapi mengubah representasi prediktornya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan spesifik ialah memusatkan $x$ tetapi tetap menggunakan $x^2$ alih-alih $x_c^2$.</p>
</details>
<details>
<summary><h3>D. Latihan perbandingan R2 dan R2 disesuaikan</h3></summary>
<p><strong>Catatan:</strong> Ukuran kecocokan biasa dan ukuran yang dikoreksi terhadap jumlah prediktor dibandingkan untuk menilai model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung dan membedakan kegunaan $R^2$ serta $R^2$ disesuaikan dalam perbandingan model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat jumlah pengamatan dan prediktor yang digunakan dalam setiap model.</li>
  <li>Periksa apakah penambahan suku polinomial meningkatkan ukuran kecocokan terkoreksi.</li>
  <li>Sajikan kedua ukuran agar pembaca melihat kecocokan dan kompleksitas bersama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien determinasi disesuaikan memperhitungkan ukuran sampel dan banyaknya prediktor melalui $R^2_{adj}$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $R^2_{adj}=1-(1-R^2)(n-1)/(n-p-1)$, dengan $n$ pengamatan dan $p$ prediktor selain intersep.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, $n=7$, $p=2$, dan $R^2=0.9985$ menghasilkan $R^2_{adj}=1-(0.0015)(6/4)=0.99775$. <strong>Latihan pembaca (13D):</strong> Jika model linear pada tujuh pengamatan memiliki $R^2=0.96$ dan satu prediktor, hitung $R^2_{adj}$.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dibatasi pada dua ukuran kecocokan dan tidak menggantikan pemeriksaan residu.</p>
<h4>Keterkaitan</h4>
<p>Ukuran ini memperluas evaluasi model regresi linier baku yang dipelajari dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap kenaikan $R^2$ saja membuktikan model tambahan lebih baik.</p>
</details>
<details>
<summary><h3>E. Latihan deteksi overfitting derajat empat</h3></summary>
<p><strong>Catatan:</strong> Model derajat empat diperiksa agar peningkatan kecocokan sampel tidak disamakan dengan kemampuan generalisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali indikasi overfitting dengan membandingkan kecocokan model dan pola residu.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan kecocokan sampel dengan kestabilan prediksi pada rentang data.</li>
  <li>Amati perubahan bentuk kurva ketika pangkat prediktor bertambah.</li>
  <li>Gunakan residu dan validasi sebagai bukti pendamping pemilihan derajat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Overfitting terjadi ketika model terlalu menyesuaikan variasi sampel sehingga prediksi di luar sampel memburuk (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan galat validasi model derajat empat dengan model berderajat lebih rendah pada pembagian data yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tujuh titik Dataset A, model derajat empat memiliki lima prediktor selain intersep; hanya satu derajat bebas residual tersisa. <strong>Latihan pembaca (13E):</strong> Untuk tujuh pengamatan, bandingkan model derajat dua dan empat ketika galat validasinya masing-masing 0,08 dan 0,31.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini membahas deteksi indikatif dan tidak menetapkan derajat polinom universal.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan kompleksitas meneruskan evaluasi regresi linier baku dalam Buku 19–21 ke model dengan pangkat lebih tinggi.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan spesifik ialah memilih derajat empat hanya karena galat pelatihan lebih kecil.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan transformasi</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu menerapkan transformasi logaritma, resiprokal, akar kuadrat, dan koreksi transformasi balik pada dataset nyata.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai latihan transformasi.</p>
<details>
<summary><h3>A. Latihan linearisasi eksponensial Dataset B</h3></summary>
<p><strong>Catatan:</strong> Melatih perubahan model eksponensial ke bentuk garis lurus menggunakan logaritma alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan taksiran parameter $a$ dan $b$ dari Dataset B melalui regresi linier atas $\ln(y)$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Mengubah kolom respons $y$ menjadi nilai $\ln(y)$</li>
  <li>Memeriksa kelinieran plot $\ln(y)$ terhadap prediktor $x$</li>
  <li>Mengonversi kembali intersep logaritma menjadi faktor awal $a$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi $\ln(y) = \ln(a) + bx$ mengubah model multiplikatif $y = ae^{bx}$ menjadi linier dalam parameter (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $w_i = \ln(y_i)$, jalankan regresi linier $w$ terhadap $x$ untuk memperoleh $\hat{w}_0$ dan $b$, lalu hitung $\hat{a} = e^{\hat{w}_0}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B ($n=6$), diperoleh $\ln(y) = 2{,}3024 + 0{,}3000x$ dengan $R^2_{\log} = 1{,}0000$, sehingga $\hat{a} = e^{2{,}3024} = 9{,}9985$ dan $\hat{b} = 0{,}3000$. <strong>Latihan pembaca (14A):</strong> Jika pada $x=6$ nilai terukur $y=60{,}5$, hitung nilai $\ln(y)$ prediksi dari persamaan Dataset B dan galat prediksinya pada skala logaritma.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk seluruh nilai respons $y &gt; 0$.</p>
<h4>Keterkaitan</h4>
<p>Menjadi latihan langsung teori transformasi logaritma pada Bab 6 dan model eksponensial Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai logaritma basis $10$ tetapi menghitung kembali faktor awal dengan $e^{\hat{w}_0}$ alih-alih $10^{\hat{w}_0}$.</p>
</details>
<details>
<summary><h3>B. Latihan menghitung waktu penggandaan</h3></summary>
<p><strong>Catatan:</strong> Melatih konversi laju pertumbuhan kontinu $b$ menjadi durasi penggandaan nilai yang mudah dipahami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung waktu penggandaan $t_2$ dan menguji konsistensinya terhadap rentang data Dataset B.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Menghubungkan konstanta $b$ positif dengan laju penggandaan</li>
  <li>Membedakan waktu penggandaan tumbuh dari waktu paruh peluruhan</li>
  <li>Menguji kepekaan $t_2$ terhadap perubahan kecil $b$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu penggandaan adalah $t_2 = \frac{\ln(2)}{b}$ untuk model eksponensial bertumbuh dengan $b &gt; 0$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bagikan $\ln(2) \approx 0{,}6931$ dengan taksiran laju $b$, lalu bandingkan dengan lompatan nilai $y$ pada tabel asli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset B dengan $b = 0{,}3000$, diperoleh $t_2 = 0{,}6931 / 0{,}3000 = 2{,}31$ satuan waktu (pada $x=2{,}31$, $y$ naik dari $10$ ke $20$). <strong>Latihan pembaca (14B):</strong> Suatu populasi tumbuh dengan laju $b = 0{,}1733$ per tahun; hitung waktu penggandaannya hingga dua desimal.</p>
<h4>Batas Cakupan</h4>
<p>Rumus hanya sah selama laju pertumbuhan relatif tetap konstan.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat interpretasi praktis model eksponensial pada Bab 9 sebelum memasuki kurva jenuh Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan angka $2/b$ alih-alih $\ln(2)/b$ sehingga menaksir waktu penggandaan hampir tiga kali terlalu lama.</p>
</details>
<details>
<summary><h3>C. Latihan transformasi resiprokal Dataset C</h3></summary>
<p><strong>Catatan:</strong> Melatih estimasi batas jenuh asimtotik memakai bentuk kebalikan Lineweaver-Burk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung taksiran awal $V_{\max}$ dan $K_m$ dari persamaan regresi $1/y$ terhadap $1/x$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Membentuk pasangan transformasi ganda $(1/x, 1/y)$</li>
  <li>Membaca intersep sebagai kebalikan nilai jenuh $V_{\max}$</li>
  <li>Mengamati pembesaran bobot galat pada $x$ terkecil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Linearisasi Lineweaver-Burk menuliskan model Michaelis-Menten sebagai $\frac{1}{y} = \frac{1}{V_{\max}} + \frac{K_m}{V_{\max}}\cdot\frac{1}{x}$ (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $u=1/x$ dan $v=1/y$, regresi linier $v = c_0 + c_1 u$, lalu hitung $V_{\max}=1/c_0$ dan $K_m=c_1 V_{\max}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C ($n=5$), diperoleh $1/y = 0{,}1001 + 4{,}0092(1/x)$, menghasilkan $V_{\max} = 9{,}99$ dan $K_m = 40{,}05$. <strong>Latihan pembaca (14C):</strong> Bila persamaan resiprokal baru memberi $1/y = 0{,}0800 + 2{,}4000(1/x)$, tentukan nilai $V_{\max}$ dan $K_m$.</p>
<h4>Batas Cakupan</h4>
<p>Rentan terhadap galat pada titik $x$ kecil sehingga hanya direkomendasikan sebagai taksiran awal.</p>
<h4>Keterkaitan</h4>
<p>Menyambung Bab 7 tentang kebalikan dengan pembahasan batas jenuh Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Membaca langsung intersep $0{,}1001$ sebagai nilai jenuh tanpa mengambil kebalikannya $1/0{,}1001$.</p>
</details>
<details>
<summary><h3>D. Latihan transformasi akar data cacahan</h3></summary>
<p><strong>Catatan:</strong> Melatih stabilisasi ragam moderat pada data hitungan kejadian per satuan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan $y^* = \sqrt{y}$ dan menafsirkan perubahan sisa terhadap nilai prediksi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Mengidentifikasi sifat ragam sebanding dengan rata-rata cacahan</li>
  <li>Membandingkan kerapatan sebaran sisa sebelum dan sesudah akar</li>
  <li>Mengecek syarat $y \ge 0$ untuk seluruh baris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi akar kuadrat $y^* = \sqrt{y}$ menstabilkan ragam peubah cacahan yang mengikuti pola sebaran Poisson (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $y_i^* = \sqrt{y_i}$, bangun regresi linier $y^*$ terhadap $x$, lalu periksa apakah plot sisa berbentuk pita datar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Empat cacahan $[4, 9, 16, 25]$ memiliki rentang $21$ satuan; setelah ditransformasi akar menjadi $[2, 3, 4, 5]$ dengan selisih seragam $1$ satuan. <strong>Latihan pembaca (14D):</strong> Ubah himpunan cacahan $[1, 4, 16, 36]$ ke skala akar kuadrat lalu bandingkan rasio nilai terbesar terhadap terkecil sebelum dan sesudah transformasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak sekuat logaritma untuk rentang data yang melampaui beberapa orde besaran.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pilihan transformasi moderat setelah logaritma (Bab 6) dan kebalikan (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan akar kuadrat pada data bersaldo negatif tanpa penanganan khusus.</p>
</details>
<details>
<summary><h3>E. Latihan transformasi balik ramalan</h3></summary>
<p><strong>Catatan:</strong> Melatih kehati-hatian bias saat mengembalikan ramalan dari skala logaritma ke satuan asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan ramalan naif $\exp(\hat{w})$ dengan koreksi faktor Duan/normal $\exp(\hat{w} + s^2/2)$.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Membedakan taksiran median bersyarat dari rata-rata bersyarat</li>
  <li>Mengukur besarnya koreksi $\exp(s^2/2)$ terhadap ragam sisa</li>
  <li>Melaporkan ramalan dalam satuan bisnis asli yang jelas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada galat log-normal dengan simpangan baku sisa $s$, rata-rata bersyarat ditaksir melalui $\hat{y} = \exp(\hat{w} + s^2/2)$ (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ramalan pada skala log $\hat{w}$, ambil $\exp(\hat{w})$ sebagai taksiran median, dan kalikan faktor $\exp(s^2/2)$ untuk rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $\hat{w} = 3{,}00$ dan $s = 0{,}20$ ($s^2/2 = 0{,}02$), ramalan naif adalah $e^{3{,}00} = 20{,}09$, sedangkan ramalan terkoreksi $e^{3{,}02} = 20{,}49$. <strong>Latihan pembaca (14E):</strong> Hitung selisih persentase antara ramalan naif dan terkoreksi apabila $\hat{w} = 4{,}00$ dan simpangan baku sisa log $s = 0{,}40$.</p>
<h4>Batas Cakupan</h4>
<p>Faktor $\exp(s^2/2)$ mengasumsikan sisa pada skala logaritma mendekati normal.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan perhitungan RMSE pada skala asli di Bab 11 dan pencegahan kesalahan umum Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyajikan nilai logaritma mentah ke pengambil keputusan atau lupa menyebutkan adanya koreksi bias.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita pertumbuhan hasil panen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan respons hasil panen terhadap dosis, penentuan dosis optimum, dan komunikasi ketidakpastian kepada petani.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai soal cerita pertumbuhan hasil panen.</p>
<details>
<summary><h3>A. Memeriksa data respons panen terhadap dosis</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan pola hasil terhadap dosis membantu menentukan bentuk kurva yang layak diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa data dosis dan hasil sebelum memilih model regresi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Susun dosis dalam urutan naik agar perubahan respons mudah dibandingkan.</li>
  <li>Periksa satuan hasil dan dosis sebelum menghitung ringkasan atau membuat grafik.</li>
  <li>Tandai pengamatan yang menyimpang tanpa langsung menghapusnya dari analisis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan pengamatan $\left(x_i,y_i\right)$ menyatakan dosis pupuk dan hasil panen pada unit percobaan ke-$i$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat diagram pencar dengan dosis pada sumbu horizontal dan hasil panen pada sumbu vertikal. Periksa apakah respons meningkat, melandai, atau menurun pada rentang pengamatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, hasil naik dari 2,1 ton/ha pada 0 kg/ha menjadi 6,2 ton/ha pada 80 kg/ha, lalu turun menjadi 4,9 ton/ha pada 120 kg/ha. <strong>Latihan pembaca (15A):</strong> Susun pasangan dosis dan hasil untuk tiga pengamatan pertama Dataset A, lalu jelaskan arah perubahan hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan grafik tidak menetapkan hubungan sebab-akibat tanpa rancangan percobaan yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan awal ini melengkapi penelaahan hubungan linear baku yang dibahas dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kenaikan hasil pada dosis awal membuktikan bahwa penambahan dosis selalu menguntungkan.</p>
</details>
<details>
<summary><h3>B. Memodelkan kurva lengkung dan titik jenuh</h3></summary>
<p><strong>Catatan:</strong> Kurva kuadratik dan model jenuh menggambarkan pola respons yang berbeda terhadap peningkatan dosis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan kurva kuadratik dengan bentuk respons yang mendekati batas jenuh.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kurva kuadratik dapat menggambarkan kenaikan hasil yang diikuti penurunan.</li>
  <li>Model jenuh menggambarkan tambahan hasil yang semakin kecil saat dosis meningkat.</li>
  <li>Pilih bentuk kurva berdasarkan pola biologis dan rentang dosis teramati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik puncak kurva kuadratik $\hat y=\hat\beta_0+\hat\beta_1x+\hat\beta_2x^2$ adalah dosis dengan prediksi hasil tertinggi (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk koefisien kuadratik dengan $\hat\beta_2&lt;0$, hitung titik puncak dengan $x^*=-\hat\beta_1/(2\hat\beta_2)$. Model jenuh dapat dinilai melalui bentuk $\hat y=V_{\max}x/(K_m+x)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, persamaan $\hat y=2{,}0429+0{,}10446x-0{,}000670x^2$ memberi titik puncak sekitar 78,00 kg/ha dan hasil 6,12 ton/ha. <strong>Latihan pembaca (15B):</strong> Untuk model jenuh dengan $V_{\max}=12$ dan $K_m=30$, hitung prediksi hasil pada dosis 60 kg/ha.</p>
<h4>Batas Cakupan</h4>
<p>Prediksi kurva di luar rentang dosis pengamatan memerlukan kehati-hatian karena merupakan ekstrapolasi.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan bentuk kurva memperluas pemodelan hubungan yang diperkenalkan dalam regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan titik puncak kuadratik sebagai batas jenuh biologis tanpa memeriksa bentuk model.</p>
</details>
<details>
<summary><h3>C. Menghitung dosis optimum ekonomis vs fisik</h3></summary>
<p><strong>Catatan:</strong> Optimum fisik memaksimalkan hasil, sedangkan optimum ekonomis mempertimbangkan harga dan biaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dosis yang menghasilkan panen maksimum dari dosis yang memaksimalkan keuntungan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Optimum fisik ditentukan oleh puncak prediksi hasil pada kurva terpasang.</li>
  <li>Optimum ekonomis bergantung pada harga hasil panen dan biaya pupuk.</li>
  <li>Perubahan harga komoditas dapat menggeser dosis yang paling menguntungkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dosis optimum ekonomis $x_e$ memaksimalkan keuntungan bersih, yaitu penerimaan hasil dikurangi biaya input (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika harga hasil adalah $p$ dan biaya pupuk per kilogram adalah $c$, keuntungan per hektare dapat ditulis $\pi(x)=p\hat y(x)-cx$. Bandingkan nilai keuntungan pada dosis layak, termasuk batas rentang percobaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, dosis optimum fisik adalah 78,00 kg/ha dengan prediksi hasil 6,12 ton/ha; dosis ekonomis belum dapat dihitung tanpa harga hasil dan biaya pupuk. <strong>Latihan pembaca (15C):</strong> Dengan model $\hat y=2+0{,}10x-0{,}0005x^2$, harga hasil 3 juta rupiah per ton, dan biaya pupuk 0,12 juta rupiah per kg, tentukan dosis yang memaksimalkan keuntungan.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ekonomi sederhana tidak mencakup risiko harga, tenaga kerja, atau biaya lingkungan.</p>
<h4>Keterkaitan</h4>
<p>Analisis ini menggunakan prediksi regresi yang berkaitan dengan materi regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut dosis dengan hasil tertinggi sebagai paling menguntungkan tanpa memasukkan biaya pupuk.</p>
</details>
<details>
<summary><h3>D. Evaluasi sisa dan ketidakpastian kurva</h3></summary>
<p><strong>Catatan:</strong> Sisa dan ketidakpastian perlu diperiksa agar kecocokan kurva tidak dinilai dari satu ukuran saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai pola sisa, kecocokan model, dan keterbatasan taksiran kurva.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Sisa positif menunjukkan hasil teramati melebihi prediksi model.</li>
  <li>Pola sisa melengkung dapat menandakan bentuk fungsi yang kurang sesuai.</li>
  <li>Interval taksiran membantu menunjukkan ketidakpastian prediksi pada dosis tertentu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sisa pengamatan ke-$i$ adalah $e_i=y_i-\hat y_i$, yaitu selisih hasil teramati dan hasil prediksi (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung setiap sisa dengan mengurangkan prediksi model dari hasil teramati, lalu plot sisa terhadap dosis. Periksa pola, sebaran, dan pengamatan yang berpengaruh sebelum menerima model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $R^2=0{,}9985$ dan $SSE=0{,}0186$; kedua angka menunjukkan kecocokan tinggi, tetapi pola sisa tetap perlu diperiksa. <strong>Latihan pembaca (15D):</strong> Jika hasil teramati 5,4 ton/ha dan prediksi model 5,1 ton/ha, hitung sisa dan tafsirkan tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan kecocokan tidak menggantikan pemeriksaan asumsi dan ketidakpastian koefisien.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan sisa meneruskan evaluasi model yang juga digunakan pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai $R^2$ tinggi menjamin model tepat pada setiap dosis.</p>
</details>
<details>
<summary><h3>E. Rekomendasi praktis untuk petani</h3></summary>
<p><strong>Catatan:</strong> Rekomendasi dosis perlu menggabungkan hasil model, kondisi lahan, biaya, dan ketidakpastian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyampaikan rekomendasi dosis secara terukur dan sesuai kondisi penerapan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nyatakan satuan dosis dan hasil agar rekomendasi tidak ambigu.</li>
  <li>Sampaikan rentang penerapan yang didukung data, bukan hanya satu angka.</li>
  <li>Sesuaikan rekomendasi dengan kondisi tanah, varietas, dan tujuan produksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang rekomendasi dosis $[x_L,x_U]$ menyatakan dosis yang dipertimbangkan layak berdasarkan bukti model dan kondisi lapangan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih dosis dalam rentang percobaan setelah membandingkan prediksi hasil, keuntungan, dan ketidakpastian. Nyatakan asumsi harga, satuan, serta kondisi lahan yang mendasari saran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, titik puncak model berada pada 78,00 kg/ha; petani sebaiknya menguji dosis tersebut secara lokal sebelum menerapkannya luas. <strong>Latihan pembaca (15E):</strong> Susun rekomendasi satu kalimat untuk petani yang memiliki biaya pupuk 0,15 juta rupiah per kg dan belum mengetahui harga panen.</p>
<h4>Batas Cakupan</h4>
<p>Rekomendasi model tidak menggantikan uji lapangan pada tanah dan varietas setempat.</p>
<h4>Keterkaitan</h4>
<p>Penyampaian hasil model menggunakan pemahaman prediksi yang dibangun dalam regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan satu dosis pasti tanpa menyebut rentang data atau kondisi penerapannya.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Menaksir nilai jenuh</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membahas penaksiran batas jenuh pada kurva respons, pilihan metode, dan ketidakpastian taksirannya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai menaksir nilai jenuh.</p>
<details>
<summary><h3>A. Arti batas asimtot atas dalam eksperimen</h3></summary>
<p><strong>Catatan:</strong> Batas asimtot atas menggambarkan respons maksimum yang didekati ketika masukan terus meningkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan nilai jenuh sebagai karakteristik respons dan bukan sebagai hasil pengamatan pasti.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Respons mendekati plateau ketika tambahan masukan hanya menghasilkan perubahan keluaran yang semakin kecil.</li>
  <li>Kondisi eksperimen perlu mendukung asumsi bahwa mekanisme pembatas tetap relatif konsisten.</li>
  <li>Nilai maksimum model membantu membandingkan kapasitas respons antarperlakuan yang sebanding.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada model Michaelis-Menten, $V_{\max}$ menyatakan batas respons saat konsentrasi meningkat tanpa batas (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan bentuk $y=V_{\max}x/(K_m+x)$ untuk memodelkan respons terhadap masukan positif. Ketika $x$ membesar jauh melebihi $K_m$, respons model mendekati $V_{\max}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $V_{\max}=10$ dan $K_m=40$, maka pada $x=400$ respons model adalah $10(400)/(40+400)=9{,}09$. <strong>Latihan pembaca (16A):</strong> Untuk $V_{\max}=18$ dan $K_m=30$, hitung respons model ketika konsentrasi mencapai 270 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Penafsiran ini mengandaikan bentuk kurva jenuh sesuai dengan mekanisme eksperimen yang dikaji.</p>
<h4>Keterkaitan</h4>
<p>Bab ini memakai gagasan pemodelan regresi linier baku yang dibahas dalam Buku 19–21 sebagai dasar perbandingan.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut $V_{\max}$ sebagai respons yang pasti terukur dapat mengabaikan bahwa nilai itu merupakan batas model.</p>
</details>
<details>
<summary><h3>B. Taksiran awal batas jenuh dari data ujung</h3></summary>
<p><strong>Catatan:</strong> Pengamatan pada konsentrasi tertinggi dapat memberi petunjuk awal, tetapi belum tentu mencapai plateau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun perkiraan awal batas jenuh dengan membandingkan beberapa respons pada ujung rentang data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Selisih respons antarlevel tertinggi memberi indikasi praktis mengenai perlambatan pertumbuhan kurva.</li>
  <li>Pengulangan pada level masukan tinggi membantu membedakan plateau dari variasi pengukuran.</li>
  <li>Rentang konsentrasi yang mencakup perubahan respons memperkuat interpretasi taksiran awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai respons ujung, $y_{\mathrm{ujung}}$, adalah pengamatan pada level masukan terbesar yang tersedia (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebagai pemeriksaan awal, hitung selisih dua respons tertinggi, lalu bandingkan dengan skala respons. Anggap nilai ujung sebagai petunjuk, bukan taksiran final $V_{\max}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, respons untuk $x=80$ dan $x=160$ masing-masing 6,7 dan 8,0; kenaikannya 1,3, sedangkan taksiran model $V_{\max}=9,99$. <strong>Latihan pembaca (16B):</strong> Respons terukur pada konsentrasi 100 dan 200 berturut-turut 7,4 dan 8,6; hitung kenaikan ujungnya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan respons ujung tidak menggantikan pemodelan kurva dan evaluasi galat pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini melengkapi ringkasan data dan regresi linier baku yang diperkenalkan dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap respons tertinggi sebagai nilai jenuh dapat meremehkan batas saat kurva belum mencapai plateau.</p>
</details>
<details>
<summary><h3>C. Perbandingan metode Lineweaver-Burk vs langsung</h3></summary>
<p><strong>Catatan:</strong> Lineweaver-Burk melinierkan hubungan melalui kebalikan data, sedangkan pemodelan langsung menaksir parameter pada skala respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan cara kerja kedua metode dan mengenali pengaruh transformasi terhadap bobot galat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi resiprokal memperbesar pengaruh pengamatan berkonsentrasi rendah terhadap kecocokan garis.</li>
  <li>Pemodelan langsung mempertahankan skala respons asli saat menghitung penyimpangan prediksi.</li>
  <li>Perbandingan hasil perlu mempertimbangkan pola residu selain koefisien determinasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lineweaver-Burk menggunakan hubungan $1/y=K_m/(V_{\max}x)+1/V_{\max}$ untuk menaksir parameter (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada regresi resiprokal, intersep $a$ memberi $V_{\max}=1/a$ dan kemiringan $b$ memberi $K_m=b/a$. Metode langsung menaksir $V_{\max}$ dan $K_m$ dengan meminimalkan jumlah kuadrat residu pada skala $y$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset C memberikan $1/y=0,1001+4,0092(1/x)$; dari koefisien tersebut diperoleh $V_{\max}=1/0,1001\approx9,99$ dan $K_m=4,0092/0,1001\approx40,05$. <strong>Latihan pembaca (16C):</strong> Garis resiprokal memiliki intersep 0,0800 dan kemiringan 3,2000; hitung taksiran $V_{\max}$ dan $K_m$.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini terbatas pada kurva jenuh yang sesuai dengan bentuk Michaelis-Menten.</p>
<h4>Keterkaitan</h4>
<p>Linearisasi menghubungkan model nonlinier dengan teknik regresi linier baku yang dibahas dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan kedua metode hanya berdasarkan kecocokan garis dapat mengabaikan perubahan bobot galat akibat resiprokal.</p>
</details>
<details>
<summary><h3>D. Risiko taksiran asimtot dari data terlalu pendek</h3></summary>
<p><strong>Catatan:</strong> Rentang masukan pendek dapat membuat bagian kurva yang diamati menyerupai beberapa bentuk model berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa sedikit pengamatan sebelum plateau menghasilkan taksiran asimtot yang tidak stabil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Parameter batas dan kelengkungan dapat saling mengompensasi pada rentang pengamatan sempit.</li>
  <li>Ekstrapolasi jauh melampaui konsentrasi terukur menambah ketergantungan pada asumsi model.</li>
  <li>Desain pengamatan bertingkat membantu mengungkap perubahan kemiringan menuju plateau.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang data, $[x_{\min},x_{\max}]$, menyatakan interval masukan yang benar-benar diamati dalam eksperimen (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa rasio $x_{\max}/K_m$ setelah taksiran awal diperoleh. Jika seluruh konsentrasi jauh di bawah $K_m$, respons yang teramati mungkin belum cukup menunjukkan batas atas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pengamatan hanya mencakup $x=5,10,15$ dan taksiran awal $K_m=60$, rasio maksimum hanya $15/60=0,25$, sehingga plateau belum terwakili. <strong>Latihan pembaca (16D):</strong> Pengamatan tersedia pada konsentrasi 4, 8, dan 12, sedangkan taksiran awal $K_m=48$; hitung rasio konsentrasi maksimum terhadap $K_m$.</p>
<h4>Batas Cakupan</h4>
<p>Rasio tersebut merupakan diagnostik desain, bukan kriteria universal untuk menolak model.</p>
<h4>Keterkaitan</h4>
<p>Penilaian kecukupan data melanjutkan pemeriksaan kecocokan regresi linier baku dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan asimtot dengan presisi tinggi dari rentang yang belum memperlihatkan perlambatan respons menyesatkan pembaca.</p>
</details>
<details>
<summary><h3>E. Selang ketidakpastian nilai jenuh</h3></summary>
<p><strong>Catatan:</strong> Selang ketidakpastian menunjukkan rentang nilai batas yang masih sejalan dengan informasi sampel dan model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan ketidakpastian taksiran jenuh dan mengaitkannya dengan presisi eksperimen.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Lebar selang dipengaruhi oleh sebaran respons serta posisi pengamatan relatif terhadap plateau.</li>
  <li>Pengukuran berulang dapat memperbaiki estimasi variasi yang mendasari ketidakpastian parameter.</li>
  <li>Selang yang lebar menandakan informasi sampel belum membatasi nilai batas secara kuat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selang kepercayaan bagi parameter batas dapat ditulis $[L,U]$, dengan tingkat cakupan yang ditetapkan oleh prosedur inferensi (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan pendekatan normal, hitung selang $\hat V_{\max}\pm t_{n-p,1-\alpha/2}\,SE(\hat V_{\max})$. Untuk model nonlinier, pendekatan profil kemungkinan atau bootstrap dapat digunakan sebagai pemeriksaan tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika taksiran $V_{\max}=9,99$ memiliki galat baku 0,60 dan nilai kritis 2,00, selang pendekatannya adalah $9,99\pm1,20$, yaitu $[8,79;11,19]$. <strong>Latihan pembaca (16E):</strong> Taksiran batas jenuh adalah 25 dengan galat baku 1,5; gunakan nilai kritis 2,1 untuk menghitung selang pendekatan.</p>
<h4>Batas Cakupan</h4>
<p>Selang pendekatan bergantung pada asumsi model, galat, dan metode estimasi yang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan selang menerapkan prinsip inferensi regresi linier baku dalam Buku 19–21 pada parameter model jenuh.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan selang kepercayaan sebagai probabilitas bahwa parameter tetap berada di dalam selang setelah data diamati merupakan kekeliruan.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Model nonlinier dan ramalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas ramalan model nonlinier, pengujian kinerja di luar data pelatihan, dan komunikasi ketidakpastiannya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai model nonlinier dan ramalan.</p>
<details>
<summary><h3>A. Beda interpolasi dan ekstrapolasi nonlinier</h3></summary>
<p><strong>Catatan:</strong> Perbedaan letak nilai masukan terhadap rentang pengamatan menentukan seberapa jauh ramalan bergantung pada bentuk kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan estimasi di antara pengamatan dari ramalan yang melampaui rentang data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Interpolasi memanfaatkan dukungan pengamatan di kedua sisi nilai masukan yang ditaksir.</li>
  <li>Ekstrapolasi memperpanjang bentuk kurva tanpa pengamatan langsung pada wilayah sasaran.</li>
  <li>Periksa skala masukan dan perubahan kelengkungan sebelum menafsirkan ramalan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Interpolasi mengestimasi respons pada $x$ di dalam rentang pengamatan, sedangkan ekstrapolasi mengestimasi respons di luarnya (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan rentang data sebagai $[x_{\min},x_{\max}]$; klasifikasikan $x_0$ sebagai interpolasi jika $x_{\min}\leq x_0\leq x_{\max}$, selain itu sebagai ekstrapolasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $x=60$ berada dalam rentang $0$ sampai $120$; model memberi $\hat{y}=2{,}0429+0{,}10446(60)-0{,}000670(60)^2=5{,}8985$ ton/ha. <strong>Latihan pembaca (17A):</strong> Dengan Dataset B, klasifikasikan ramalan pada $x=3{,}5$ dan $x=6$, lalu jelaskan perbedaan dukungan datanya.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini tidak dengan sendirinya menyatakan bahwa ramalan interpolasi bebas dari galat.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan rentang ini melengkapi pemeriksaan residual dan kecocokan model pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap nilai $R^2$ tinggi menjamin ramalan ekstrapolasi tetap andal.</p>
</details>
<details>
<summary><h3>B. Pelebaran selang prediksi di luar rentang</h3></summary>
<p><strong>Catatan:</strong> Ketidakpastian ramalan umumnya bertambah ketika jarak sasaran dari pengamatan yang tersedia meningkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung selang prediksi dan menjelaskan mengapa lebarnya bertambah pada nilai masukan ekstrem.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Selang prediksi mencakup variasi respons individual selain ketidakpastian taksiran kurva.</li>
  <li>Jarak sasaran dari pusat data memengaruhi komponen ketidakpastian koefisien.</li>
  <li>Laporkan tingkat cakupan dan satuan respons bersama batas selang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selang prediksi untuk respons baru pada $x_0$ menyatakan rentang taksiran yang mencakup respons individual dengan tingkat cakupan tertentu (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model kuadratik, hitung $\hat{y}_0=\mathbf{x}_0^{\mathsf T}\hat{\boldsymbol{\beta}}$ dan $s_{\mathrm{pred}}=s\sqrt{1+\mathbf{x}_0^{\mathsf T}(X^{\mathsf T}X)^{-1}\mathbf{x}_0}$. Bentuk selang $\hat{y}_0\pm t_{1-\alpha/2,n-p}s_{\mathrm{pred}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $s=\sqrt{0{,}0186/(7-3)}=0{,}0682$ ton/ha; ini galat residual, bukan selang prediksi lengkap. <strong>Latihan pembaca (17B):</strong> Untuk Dataset A, tentukan komponen $\mathbf{x}_0$ pada $x_0=140$ dan bandingkan dengan komponen pada $x_0=60$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus tersebut mengandalkan spesifikasi model dan asumsi ragam galat yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Penguraian ketidakpastian ini menggunakan matriks desain yang juga muncul pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyajikan galat baku rerata sebagai selang prediksi respons individual.</p>
</details>
<details>
<summary><h3>C. Uji validasi tahanan data akhir</h3></summary>
<p><strong>Catatan:</strong> Pemisahan pengamatan terakhir memberi pemeriksaan langsung atas kemampuan ramal model pada urutan data berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyisihkan data akhir, melatih ulang model, dan mengukur galat ramalan tanpa kebocoran.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tetapkan pengamatan tahanan sebelum pemilihan model atau penyetelan parameter.</li>
  <li>Latih ulang seluruh koefisien hanya menggunakan bagian data pelatihan.</li>
  <li>Bandingkan respons tahanan dengan ramalan melalui galat bertanda dan galat absolut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi tahanan data akhir menilai ramalan dengan pengamatan yang tidak digunakan untuk menaksir model, misalnya $e_{\mathrm{akhir}}=y_n-\hat{y}_n$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisihkan $m$ pengamatan terakhir, taksir model pada $n-m$ pengamatan awal, lalu hitung $\mathrm{MAE}=m^{-1}\sum_{i=n-m+1}^{n}|y_i-\hat{y}_i|$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset B, sisihkan $(x,y)=(5,44{,}8)$; taksir ulang model logaritmik pada $x=0,1,2,3,4$ sebelum menghitung galat tahanan. <strong>Latihan pembaca (17C):</strong> Pada Dataset A, sisihkan dua pengamatan terakhir dan hitung MAE setelah menaksir ulang kuadratik pada lima pengamatan awal.</p>
<h4>Batas Cakupan</h4>
<p>Satu blok tahanan dapat memberi hasil tidak stabil jika pola data berubah menurut waktu.</p>
<h4>Keterkaitan</h4>
<p>Prosedur evaluasi ini melengkapi ukuran kecocokan yang dibahas dalam regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghitung galat tahanan memakai koefisien yang sudah ditaksir dari pengamatan tahanan.</p>
</details>
<details>
<summary><h3>D. Peringatan perubahan rezim atau batas fisik</h3></summary>
<p><strong>Catatan:</strong> Perubahan mekanisme pembangkit data dan batas proses dapat membuat kelanjutan kurva matematis tidak masuk akal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali ramalan yang melanggar pengetahuan proses atau mengabaikan perubahan rezim.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan ramalan dengan batas proses yang diketahui sebelum menarik kesimpulan substantif.</li>
  <li>Periksa pola residual berurutan untuk menemukan perubahan sistematis yang menetap.</li>
  <li>Tandai rentang penggunaan model secara eksplisit saat asumsi fisik terbatas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas fisik adalah kendala substantif pada respons, seperti $y\geq 0$, sedangkan perubahan rezim menunjukkan pergeseran mekanisme data (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kuadratik, evaluasi $\hat{y}(x_0)=\hat{\beta}_0+\hat{\beta}_1x_0+\hat{\beta}_2x_0^2$ dan tandai ramalan yang melanggar kendala proses.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ekstrapolasi kuadratik Dataset A ke $x=200$ memberi $\hat{y}=2{,}0429+20{,}892-26{,}8=-3{,}8651$ ton/ha, bertentangan dengan hasil panen nonnegatif. <strong>Latihan pembaca (17D):</strong> Gunakan Dataset C untuk membandingkan ramalan respons pada $x=80$ dengan batas jenuh $V_{\max}=9{,}99$.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak menentukan sendiri lokasi atau penyebab perubahan rezim.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan kendala interpretasi ini memperluas penilaian model regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menerima ramalan negatif hanya karena persamaan kuadratik dapat menghitungnya.</p>
</details>
<details>
<summary><h3>E. Komunikasi ketidakpastian ramalan kurva</h3></summary>
<p><strong>Catatan:</strong> Penyajian ramalan perlu memisahkan nilai pusat, rentang ketidakpastian, asumsi, dan wilayah penggunaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyampaikan ramalan kurva dengan angka, satuan, cakupan, dan batas interpretasi yang jelas.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nyatakan nilai ramalan bersama satuan dan waktu atau kondisi sasaran.</li>
  <li>Bedakan rentang prediksi respons dari rentang ketidakpastian parameter model.</li>
  <li>Sertakan asumsi ekstrapolasi dan peringatan ketika sasaran melampaui pengamatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ramalan kurva adalah respons taksiran $\hat{y}(x_0)$ pada masukan sasaran, yang sebaiknya disertai ukuran ketidakpastian (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model eksponensial, hitung $\hat{y}(x_0)=\hat{a}\exp(\hat{b}x_0)$; laporkan nilai pusat, satuan, dan selang prediksi bila tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memberi $\hat{y}(6)=9{,}9985\exp(0{,}3000\times6)\approx60{,}5$; angka ini merupakan ekstrapolasi dari pengamatan hingga $x=5$. <strong>Latihan pembaca (17E):</strong> Dengan Dataset B, hitung ramalan titik pada $x=7$ dan tuliskan satu peringatan tentang interpretasinya.</p>
<h4>Batas Cakupan</h4>
<p>Ramalan titik saja tidak menggambarkan seluruh variasi respons masa depan.</p>
<h4>Keterkaitan</h4>
<p>Pelaporan koefisien dan ketidakpastian ini sejalan dengan praktik interpretasi pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyampaikan angka ramalan ekstrapolasi tanpa menyebut rentang data pendukung.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus kurva serapan pupuk</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mengaudit data serapan pupuk dan membandingkan model untuk mendukung keputusan dosis optimum yang terukur.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 6 subbab terstruktur mengenai kajian kasus kurva serapan pupuk.</p>
<details>
<summary><h3>A. Audit data lapangan serapan pupuk Dataset A</h3></summary>
<p><strong>Catatan:</strong> Dataset A memuat tujuh pasangan dosis pupuk dan hasil panen dengan respons yang meningkat lalu menurun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa kelengkapan, satuan, dan pola pengamatan sebelum melakukan pemodelan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan setiap dosis dicatat dalam kilogram per hektare dan setiap hasil dalam ton per hektare.</li>
  <li>Periksa ketujuh pasangan pengamatan agar urutan dosis tidak terpisah dari hasil panennya.</li>
  <li>Pola hasil yang berbalik setelah dosis tinggi mendukung pemeriksaan model berpuncak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan pengamatan dinyatakan sebagai $(x_i,y_i)$, dengan $x_i$ dosis pupuk dan $y_i$ hasil panen; notasi ini mengikuti Devore (2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun data menurut dosis, lalu periksa nilai hilang, satuan, dan pasangan pengamatan sebelum menghitung ringkasan atau memasang kurva.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A berisi dosis 0, 20, 40, 60, 80, 100, 120 kg/ha dan hasil 2,1; 3,8; 5,1; 5,9; 6,2; 5,8; 4,9 ton/ha. <strong>Latihan pembaca (18A):</strong> Untuk catatan lapangan tambahan pada 140 kg/ha dengan hasil 3,6 ton/ha, tuliskan pasangan pengamatan dan satuan yang harus diverifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Audit ini menilai konsistensi data tercatat, bukan ketepatan alat ukur atau rancangan percobaan.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan pasangan data menjadi prasyarat bagi regresi linier baku yang dibahas dalam Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan satuan dapat membuat koefisien model ditafsirkan pada skala dosis yang keliru.</p>
</details>
<details>
<summary><h3>B. Bandingkan linier, kuadratik, dan eksponensial</h3></summary>
<p><strong>Catatan:</strong> Bentuk respons Dataset A yang naik lalu turun lebih sesuai dinilai dengan model berpuncak daripada model monoton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kegunaan model linier, kuadratik, dan eksponensial berdasarkan pola respons serta tujuan analisis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Model linier merangkum perubahan rata-rata tetapi tidak merepresentasikan hasil yang menurun setelah puncak.</li>
  <li>Model kuadratik dapat menggambarkan kelengkungan respons dosis yang berubah arah pada rentang pengamatan.</li>
  <li>Model eksponensial cocok untuk pertumbuhan positif berkelanjutan, bukan respons pupuk berpuncak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model kuadratik ditulis $\hat{y}=\hat{\beta}_0+\hat{\beta}_1x+\hat{\beta}_2x^2$; pemilihan model perlu mempertimbangkan pola dan tujuan (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang ketiga bentuk pada data yang sesuai, kemudian bandingkan pola prediksi, sisa, dan kecocokan pada rentang pengamatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kurva kuadratik terpasang ialah $\hat{y}=2{,}0429+0{,}10446x-0{,}000670x^2$ dengan $R^2=0.9985$ dan SSE=0.0186. <strong>Latihan pembaca (18B):</strong> Pada Dataset B, hitung prediksi eksponensial untuk x=3 menggunakan $\hat{y}=9.9985e^{0.3000x}$, lalu bandingkan dengan observasi 24,6.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menetapkan bahwa satu bentuk model berlaku di luar rentang data.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan bentuk kurva memperluas pembahasan pemodelan dan interpretasi koefisien pada Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Memilih model hanya dari nilai kecocokan tanpa memeriksa kesesuaian bentuk terhadap mekanisme respons.</p>
</details>
<details>
<summary><h3>C. Uji ketahanan dosis puncak optimum</h3></summary>
<p><strong>Catatan:</strong> Puncak taksiran Dataset A berada dekat dosis 78 kg/ha, tetapi kestabilannya perlu diperiksa terhadap perubahan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai apakah dosis optimum taksiran cukup stabil untuk dipertimbangkan sebagai keputusan teknis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan lokasi puncak ketika satu pengamatan dosis tinggi dikeluarkan secara bergantian.</li>
  <li>Periksa apakah perubahan koefisien menggeser dosis optimum secara praktis bermakna.</li>
  <li>Tafsirkan puncak sebagai hasil model terpasang, bukan jaminan respons setiap lahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kurva berpuncak, dosis optimum taksiran ditulis $x^*$ dan hasil pada puncak ditulis $\hat{y}^*$ (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang ulang kurva setelah penghapusan satu titik, hitung puncak tiap kurva, lalu bandingkan rentang nilai $x^*$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A menghasilkan $x^*=78.00$ kg/ha dan $y^*=6.12$ ton/ha; nilai ini merupakan taksiran dari kurva kuadratik. <strong>Latihan pembaca (18C):</strong> Hitung puncak model $\hat{y}=2.10+0.102x-0.00065x^2$ dan bandingkan dengan 78 kg/ha.</p>
<h4>Batas Cakupan</h4>
<p>Uji ketahanan ini tidak menggantikan percobaan lapangan teracak pada beberapa lokasi dan musim.</p>
<h4>Keterkaitan</h4>
<p>Penilaian kestabilan melengkapi inferensi koefisien yang menjadi pokok regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dosis puncak dari tujuh pengamatan sebagai rekomendasi universal tanpa validasi lapangan.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan diagnostik sisa kurva</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan sisa membantu menemukan pola yang belum dijelaskan kurva kuadratik Dataset A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan sisa untuk menilai kecocokan pola model dan mengenali pengamatan yang perlu ditinjau.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Plotkan sisa terhadap dosis untuk mencari lengkungan atau sebaran yang berubah sistematis.</li>
  <li>Tinjau pengamatan dengan sisa besar bersama catatan lapangan dan kondisi pengukuran.</li>
  <li>Pemusatan dosis dapat memperbaiki kestabilan numerik tanpa mengubah kecocokan kurva.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sisa pengamatan ke-$i$ adalah $e_i=y_i-\hat{y}_i$, yaitu selisih hasil teramati dan hasil taksiran (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $e_i=y_i-\hat{y}_i$ untuk setiap dosis, lalu plotkan sisa terhadap dosis dan periksa pola yang tersisa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A terpusat, $x_c=x-60$ dan kurva menjadi $\hat{y}=5.9000+0.02411x_c-0{,}000670x_c^2$; $R^2$ tetap 0.9985. <strong>Latihan pembaca (18D):</strong> Jika hasil teramati pada 100 kg/ha adalah 5,8 dan prediksi model 5,85 ton/ha, hitung sisanya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan visual sisa tidak membuktikan bahwa seluruh asumsi model telah terpenuhi.</p>
<h4>Keterkaitan</h4>
<p>Diagnostik sisa menerapkan prinsip evaluasi model yang juga digunakan pada regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan model sempurna hanya karena nilai $R^2$ tinggi tanpa memeriksa pola sisa.</p>
</details>
<details>
<summary><h3>E. Ringkasan keputusan teknis pemupukan</h3></summary>
<p><strong>Catatan:</strong> Keputusan pemupukan perlu menggabungkan taksiran puncak, ketidakpastian data, dan kelayakan penerapan setempat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan rekomendasi teknis yang transparan serta membatasi klaim sesuai bukti yang tersedia.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nyatakan dosis model sebagai titik awal evaluasi, bukan instruksi tunggal untuk seluruh lahan.</li>
  <li>Sertakan rentang data pengamatan ketika menyampaikan hasil taksiran kepada pengelola lahan.</li>
  <li>Pertimbangkan biaya pupuk, kondisi tanah, dan respons panen sebelum menyusun keputusan operasional.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dosis rekomendasi berbasis model dinyatakan sebagai $x^*$ dengan satuan kg/ha dan selalu ditafsirkan bersama konteks pengamatan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laporkan dosis puncak, hasil taksiran, rentang dosis yang diamati, serta keterbatasan lokasi sebelum menyusun saran pemupukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, laporkan puncak taksiran 78.00 kg/ha dan hasil 6.12 ton/ha, dengan pengamatan yang mencakup 0-120 kg/ha. <strong>Latihan pembaca (18E):</strong> Susun satu kalimat rekomendasi untuk hasil puncak 6,12 ton/ha pada 78 kg/ha, dengan batas pengamatan 0-120 kg/ha.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan ini tidak menghitung keuntungan ekonomi atau menetapkan ambang dosis aman.</p>
<h4>Keterkaitan</h4>
<p>Penyajian rekomendasi menerapkan interpretasi taksiran yang sejalan dengan materi regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Menyajikan satu dosis optimum tanpa menyebut rentang pengamatan atau syarat penerapannya.</p>
</details>
<details>
<summary><h3>F. Daftar periksa transparansi sebelum melaporkan model nonlinier</h3></summary>
<p><strong>Catatan:</strong> Pelaporan model nonlinier yang dapat diaudit wajib mencantumkan domain validitas, skala variabel, serta peringatan ekstrapolasi secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ringkasan teknis lengkap sehingga pembaca dapat memverifikasi ulang prediksi tanpa salah menafsirkan koefisien atau batas rentang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Cantumkan jumlah pengamatan, rentang min–maks prediktor, serta bentuk transformasi jika ada.</li>
  <li>Laporkan koefisien dengan ketelitian memadai (minimal 4 angka signifikan pada suku derajat tinggi).</li>
  <li>Tulis pernyataan eksplisit bahwa prediksi di luar rentang data bersifat ekstrapolasi spekulatif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penggunaan angka pembulatan berlebih pada suku $x^2$ atau $x^3$ dapat menimbulkan galat prediksi besar akibat perkalian dengan $x^2$ yang bernilai ribuan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan rumus akhir beserta satuan $x$ dan $y$. Langkah 2: Lampirkan rentang data pelatihan $[x_{\min}, x_{\max}]$. Langkah 3: Laporkan $SSE$, $R^2$ (atau $R^2_{\text{semu}}$ untuk model nonlinier), serta ringkasan plot sisa. Langkah 4: Tandai setiap rekomendasi keputusan yang mendekati atau melewati batas rentang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, pembulatan $-0{,}000670$ menjadi $-0{,}0007$ pada $x=100$ mengubah suku kuadratik dari $-6{,}70$ menjadi $-7{,}00$ ton/ha (galat $0{,}30$ ton/ha, jauh melampaui akar MSE model). <strong>Latihan pembaca (18F):</strong> Susun daftar periksa 4 butir untuk meninjau laporan model polinomial derajat dua dari rekan kerja sebelum dipublikasikan.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kelengkapan pelaporan hasil analisis, bukan pada desain kuesioner atau pengumpulan data lapangan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup praktis bagi Bab 18 dan menghubungkan ke pemeriksaan sisa mendalam pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menampilkan satu angka $R^2$ tinggi tanpa menyebut satuan, rentang pengamatan, atau pola residual.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Menimbang bentuk model lewat sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan pola sisa untuk menilai kecocokan bentuk kurva, kestabilan ragam, dan pengaruh pengamatan pada model nonlinier.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini mencakup 5 subbab terstruktur mengenai menimbang bentuk model lewat sisa.</p>
<details>
<summary><h3>A. Plot sisa terhadap nilai ramalan</h3></summary>
<p><strong>Catatan:</strong> Plot sisa terhadap nilai ramalan membantu menilai apakah penyimpangan model berubah secara sistematis sepanjang rentang prediksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membaca pola sisa untuk mengenali kecocokan bentuk model pada berbagai tingkat nilai ramalan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Letakkan nilai ramalan pada sumbu mendatar dan sisa pada sumbu tegak.</li>
  <li>Gunakan garis mendatar nol sebagai acuan untuk membandingkan arah penyimpangan.</li>
  <li>Periksa penyebaran titik dari kiri ke kanan, bukan hanya kedekatannya terhadap nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sisa untuk pengamatan ke-$i$ adalah $e_i=y_i-\hat{y}_i$, dengan $y_i$ nilai teramati dan $\hat{y}_i$ nilai ramalan (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\hat{y}_i$ dari model terpasang, lalu plot pasangan $(\hat{y}_i,e_i)$ untuk seluruh pengamatan. Tambahkan garis $e=0$ dan amati apakah titik tersebar tanpa arah sistematis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, untuk $x=0$, nilai ramalan $2{,}0429$ dengan nilai teramati $2{,}1$ menghasilkan sisa $2{,}1-2{,}0429=0{,}0571$. <strong>Latihan pembaca (19A):</strong> Untuk model yang meramalkan 12,4 saat nilai teramati 13,1, hitung sisa dan tentukan posisinya terhadap garis nol.</p>
<h4>Batas Cakupan</h4>
<p>Plot ini menunjukkan pola, tetapi tidak dengan sendirinya membuktikan bahwa suatu model benar.</p>
<h4>Keterkaitan</h4>
<p>Pembacaan plot sisa memperluas pemeriksaan kecocokan yang diperkenalkan dalam regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menilai kecocokan hanya dari besar sisa tanpa memeriksa pola terhadap nilai ramalan.</p>
</details>
<details>
<summary><h3>B. Mendeteksi sisa berbentuk U atau lonceng</h3></summary>
<p><strong>Catatan:</strong> Lengkungan sisa dapat menandakan bahwa bentuk fungsi yang dipilih belum menangkap perubahan respons secara memadai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan pola melengkung pada sisa dari penyebaran acak di sekitar nol.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Lengkungan U yang berulang dapat mengisyaratkan perlunya suku kuadrat pada model.</li>
  <li>Pola menyerupai lonceng dapat menunjukkan perubahan kelengkungan yang belum tertangkap model.</li>
  <li>Bandingkan urutan sisa terhadap prediktor sebelum menyimpulkan bentuk kurva tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sisa berpola melengkung terjadi ketika nilai $e_i$ berubah secara teratur terhadap $x_i$, bukan tersebar acak di sekitar nol (Kutner dkk., 2005).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan pasangan $(x_i,e_i)$ menurut $x_i$ dan tandai garis nol. Periksa apakah sisa berturut-turut membentuk lengkungan dengan arah perubahan yang konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $x=80$ memberi ramalan $6{,}1117$ ton/ha dari koefisien terbulatkan (atau sekitar $6{,}1143$ ton/ha dari koefisien penuh); gunakan ketelitian penuh sebelum menyimpulkan pola sisa; bandingkan seluruh sisa terhadap garis nol. <strong>Latihan pembaca (19B):</strong> Sisa berurutan pada $x=1,2,3,4,5$ adalah $0{,}8$, $0{,}3$, $-0{,}4$, $-0{,}2$, dan $0{,}6$; jelaskan pola yang tampak.</p>
<h4>Batas Cakupan</h4>
<p>Pola lengkung visual perlu ditafsirkan bersama konteks data dan kemungkinan variasi acak.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan kelengkungan sisa melengkapi pembahasan suku polinomial dan spesifikasi model pada Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menambahkan suku polinomial hanya karena beberapa titik sisa kebetulan berurutan.</p>
</details>
<details>
<summary><h3>C. Memeriksa pola corong ragam tidak konstan</h3></summary>
<p><strong>Catatan:</strong> Lebar sebaran sisa yang meningkat atau menurun dapat mengindikasikan ragam galat yang berubah sepanjang rentang ramalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali pola corong dan memahami implikasinya bagi ketidakpastian ramalan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan lebar vertikal sebaran sisa pada bagian awal dan akhir plot.</li>
  <li>Pola corong dapat muncul meskipun rata-rata sisa tetap dekat garis nol.</li>
  <li>Pertimbangkan transformasi respons apabila sebaran meningkat bersama besarnya nilai ramalan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ragam tidak konstan terjadi ketika $\operatorname{Var}(\varepsilon_i\mid x_i)$ berubah menurut tingkat prediktor atau ramalan (Montgomery, Peck &amp; Vining, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan nilai ramalan menjadi beberapa rentang dan bandingkan rentang sisa atau simpangan bakunya. Kenaikan lebar sebaran secara bertahap merupakan petunjuk pola corong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, taksiran populasi berubah dari $9{,}9985$ pada awal rentang menjadi sekitar $44{,}8$ pada akhir pengamatan; periksa lebar sisa pada kedua bagian. <strong>Latihan pembaca (19C):</strong> Tiga kelompok ramalan memiliki simpangan baku sisa $0{,}2$, $0{,}5$, dan $1{,}1$; jelaskan apakah pola corong patut dicurigai.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan visual ragam tidak konstan bukan pengganti pemodelan ketidakpastian yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Pola ragam sisa menghubungkan analisis kurva nonlinier dengan asumsi galat regresi linier baku Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyamakan ragam yang meningkat dengan ketidakcocokan bentuk rata-rata model.</p>
</details>
<details>
<summary><h3>D. Uji pencilan berpengaruh pada kurva</h3></summary>
<p><strong>Catatan:</strong> Pengamatan ekstrem dapat mengubah koefisien, kelengkungan, atau lokasi titik puncak secara tidak sebanding dengan sisa individualnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah satu pengamatan mengendalikan bentuk kurva dan kesimpulan substantif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai pengamatan dengan sisa besar dan posisi prediktor yang jarang terwakili.</li>
  <li>Bandingkan kurva penuh dengan kurva hasil penghapusan satu pengamatan secara bergiliran.</li>
  <li>Nilai perubahan taksiran titik puncak selain perubahan ukuran kecocokan keseluruhan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengamatan berpengaruh adalah titik yang penghapusannya mengubah taksiran model secara berarti, misalnya $\hat{y}_i$ atau koefisien kurva (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pasang model dengan seluruh data, lalu pasang ulang setelah satu titik dikeluarkan. Bandingkan koefisien dan titik puncak dari kedua hasil tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, titik puncak terpasang berada di $x^*=78{,}00$ kg/ha; bandingkan nilai itu dengan titik puncak setelah pengamatan ujung rentang dihapus. <strong>Latihan pembaca (19D):</strong> Model kuadratik menghasilkan puncak $x=52$ dengan semua data dan $x=67$ setelah titik ekstrem dihapus; jelaskan implikasinya.</p>
<h4>Batas Cakupan</h4>
<p>Penghapusan titik hanya alat diagnosis dan tidak membenarkan pembuangan data tanpa alasan substantif.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan pengaruh ini menerapkan gagasan leverage regresi linier baku pada kurva polinomial di Buku 19–21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menghapus pengamatan berpengaruh semata-mata agar kurva tampak lebih sesuai.</p>
</details>
<details>
<summary><h3>E. Daftar periksa akhir validasi model nonlinier</h3></summary>
<p><strong>Catatan:</strong> Validasi akhir menggabungkan pemeriksaan bentuk sisa, ragam, pengamatan berpengaruh, dan kewajaran ramalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun keputusan validasi yang mempertimbangkan kecocokan statistik sekaligus makna model.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan plot sisa tidak menunjukkan lengkungan atau pelebaran yang sistematis.</li>
  <li>Periksa pengamatan berpengaruh dan kestabilan parameter terhadap perubahan data.</li>
  <li>Bandingkan ramalan dengan rentang prediktor serta pengetahuan substantif bidang terkait.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi model adalah penilaian kecukupan model berdasarkan pola sisa, kestabilan taksiran, dan kesesuaian ramalan dengan konteks (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa plot sisa terhadap ramalan, plot sisa terhadap prediktor, dan sensitivitas hasil terhadap pengamatan berpengaruh. Laporkan pula rentang data yang mendukung penggunaan ramalan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki $R^2=0{,}9985$ dan puncak $x^*=78{,}00$ kg/ha; keduanya tetap perlu ditinjau bersama pola sisa dan pengaruh titik. <strong>Latihan pembaca (19E):</strong> Model menghasilkan $R^2=0{,}96$, pola sisa melebar, dan puncak di luar rentang data; tuliskan dua pemeriksaan lanjutan.</p>
<h4>Batas Cakupan</h4>
<p>Daftar periksa tidak menjamin ketepatan ramalan di luar rentang pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Validasi ini merangkum diagnostik yang sejalan dengan regresi linier baku Buku 19–21 dan memperluasnya untuk kurva nonlinier.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menerima model hanya berdasarkan nilai $R^2$ tanpa menilai sisa dan kestabilan kurva.</p>
</details>
</details>

<h2>Daftar Rujukan</h2>
<ol>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (Edisi ke-9). Cengage Learning.</li>
  <li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (Edisi ke-5). McGraw-Hill/Irwin.</li>
  <li>Montgomery, D. C., Peck, E. A., &amp; Vining, G. G. (2021). <em>Introduction to Linear Regression Analysis</em> (Edisi ke-6). Wiley.</li>
  <li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2017). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Pearson.</li>
</ol>
