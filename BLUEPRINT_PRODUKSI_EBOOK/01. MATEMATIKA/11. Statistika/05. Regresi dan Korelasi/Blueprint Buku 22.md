<h1>Korelasi: Pearson, Spearman, dan Batas Interpretasinya</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Posisi Seri:</strong> 01. Matematika / 11. Statistika / 05. Regresi dan Korelasi (Buku 22).</p>
<p><strong>Batas Cakupan:</strong> korelasi Pearson dan Spearman beserta batas interpretasinya: korelasi bukan kausalitas, $r$ bukan $R^2$, dan korelasi nol tidak berarti tanpa hubungan. Model regresi linier menjadi milik Buku 19 sampai 21, sedangkan korelasi berganda dirujuk ke Buku 21.</p>
<p><strong>Ringkasan Dataset Terverifikasi:</strong> Dataset A (Jam belajar vs Nilai ujian, $n=10$, $r=0{,}9947$, $R^2=0{,}9895$, $t=27{,}4589$, $df=8$, SK $95\%$ Fisher $[0{,}9770;\, 0{,}9988]$, $\rho_s=1{,}0000$); Dataset B ($y=x^2$, $n=7$, $r=0{,}0000$, $\rho_s=0{,}0000$); Dataset C ($y=2^x$, $n=8$, $r=0{,}8504$, $\rho_s=1{,}0000$); Dataset D (pencilan tunggal $(60,20)$, $n=8$, bersih $r=0{,}9971, \rho_s=1{,}0000$ vs berpencilan $r=-0{,}2537, \rho_s=0{,}3333$); Dataset E (Iklan vs Penjualan, $n=12$, $r=0{,}9987$, $R^2=0{,}9973$, $t=60{,}9115$, $df=10$, SK $95\%$ Fisher $[0{,}9950;\, 0{,}9996]$, $\rho_s=1{,}0000$); Dataset F (data berikatan, $n=8$, $\rho_s$ eksak $0{,}9756$ vs rumus pintas $0{,}9762$, $\sum d^2=2{,}00$).</p>

<details>
<summary><h2>Bab 1: Gagasan korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pemahaman awal tentang kekuatan, arah, bentuk, dan batas pembacaan hubungan dua peubah.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai gagasan korelasi.</p>
<details>
<summary><h3>A. Kekuatan hubungan dua peubah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca menilai seberapa erat perubahan dua peubah berjalan bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan kekuatan hubungan dengan mengacu pada pola data dan konteks pengukuran.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan kedekatan titik terhadap pola umum sebelum menyebut hubungan kuat.</li>
  <li>Bedakan ukuran asosiasi sampel dari kepastian tentang hubungan populasi.</li>
  <li>Gunakan konteks bidang untuk menilai apakah besar asosiasi bermakna praktis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien korelasi sampel Pearson, $r$, merangkum kekuatan asosiasi linier antara dua peubah numerik (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Dataset A, nilai yang terverifikasi adalah $r=0{,}9947$ dan $R^2=0{,}9895$. Angka tersebut merangkum asosiasi linier sampel, bukan ukuran dampak sebab-akibat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, jam belajar dan nilai ujian menghasilkan $r=0{,}9947$, sehingga asosiasi linier sampelnya sangat kuat. <strong>Latihan pembaca (1A):</strong> Untuk pasangan data tambahan dengan $r=0{,}62$, jelaskan apakah hubungan sampelnya lebih kuat atau lebih lemah daripada Dataset A.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini belum membahas pengujian hipotesis atau selang kepercayaan korelasi.</p>
<h4>Keterkaitan</h4>
<p>Penilaian asosiasi ini menjadi landasan untuk mempelajari prediksi melalui model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut asosiasi kuat sebagai bukti bahwa perubahan satu peubah menyebabkan perubahan peubah lainnya.</p>
</details>
<details>
<summary><h3>B. Diagram pencar sebagai pemeriksa pertama</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan visual terhadap bentuk, kelompok, dan titik yang menyimpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan diagram pencar untuk memeriksa kelayakan ringkasan korelasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai kelompok titik yang terpisah sebelum merangkum seluruh pengamatan.</li>
  <li>Amati rentang sumbu agar kemiringan visual tidak terkesan berlebihan.</li>
  <li>Periksa titik ekstrem yang berpotensi mengubah ringkasan hubungan secara drastis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diagram pencar memetakan pasangan pengamatan sebagai titik $(x_i,y_i)$ pada bidang koordinat untuk menampilkan pola bersama (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Letakkan setiap nilai $x_i$ pada sumbu mendatar dan pasangan $y_i$ pada sumbu tegak. Periksa pola keseluruhan, kelompok, kelengkungan, serta titik terpencil sebelum menghitung koefisien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, pencilan $(60,20)$ mengubah korelasi Pearson dari $0{,}9971$ menjadi $-0{,}2537$. <strong>Latihan pembaca (1B):</strong> Gambarkan titik $(1,3)$, $(2,5)$, $(3,7)$, dan $(8,2)$, lalu tunjukkan pengamatan yang paling menyimpang dari pola awal.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan visual tidak menggantikan ringkasan numerik atau pemeriksaan kualitas pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan pola mendukung pemilihan bentuk hubungan yang kelak dipakai dalam regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung satu koefisien tanpa memeriksa apakah pola data memuat kelompok atau pencilan.</p>
</details>
<details>
<summary><h3>C. Arah positif, negatif, dan pola nol</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan arah asosiasi dan mengenali pola yang tidak tercermin oleh korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan tanda koefisien serta membedakan korelasi nol dari ketiadaan pola.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tafsirkan tanda koefisien bersama orientasi sumbu dan makna variabel.</li>
  <li>Periksa simetri pola karena hubungan melengkung dapat saling meniadakan.</li>
  <li>Bandingkan pola kelompok dengan kecenderungan keseluruhan sebelum menyimpulkan arah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanda $r$ menunjukkan arah asosiasi linier sampel, sedangkan $r=0$ berarti kovariasi linier sampel bernilai nol (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa tanda $r$ setelah memastikan pengodean dan arah kedua sumbu konsisten. Nilai nol tidak meniadakan kemungkinan pola nonlinear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $r=0{,}0000$ untuk $y=x^2$, meskipun titik-titik membentuk pola kuadratik yang jelas. <strong>Latihan pembaca (1C):</strong> Untuk data $x=(-2,-1,0,1,2)$ dan $y=(4,1,0,1,4)$, jelaskan mengapa korelasi nol belum meniadakan pola.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas arah dan pola nol, bukan identifikasi mekanisme yang menghasilkan pola.</p>
<h4>Keterkaitan</h4>
<p>Arah asosiasi membantu membaca koefisien kemiringan pada model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Mengartikan korelasi nol sebagai bukti bahwa kedua peubah tidak memiliki hubungan apa pun.</p>
</details>
<details>
<summary><h3>D. Hubungan linier vs monotonik nonlinear</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan kemampuan Pearson dan Spearman dalam merangkum pola hubungan yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih ringkasan korelasi dengan mempertimbangkan bentuk hubungan yang tampak.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nilai apakah kenaikan satu peubah diikuti urutan kenaikan yang konsisten.</li>
  <li>Bandingkan ringkasan berbasis nilai asli dengan ringkasan berbasis peringkat.</li>
  <li>Kenali bentuk melengkung yang tetap mempertahankan urutan pengamatan secara monotonik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan monotonik mempertahankan urutan perubahan satu arah, sedangkan hubungan linier mengikuti pola garis lurus (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pearson merangkum asosiasi linier pada nilai asli, sedangkan Spearman menghitung Pearson atas peringkat. Periksa diagram pencar sebelum memilih ringkasan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, $r=0{,}8504$ dan $\rho_s=1{,}0000$ untuk hubungan eksponensial yang meningkat monotonik. <strong>Latihan pembaca (1D):</strong> Untuk $x=(1,2,3,4)$ dan $y=(2,4,8,16)$, tentukan ukuran yang paling baik menangkap urutan monotonik.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini belum membahas penyesuaian inferensi untuk ikatan peringkat atau ukuran sampel kecil.</p>
<h4>Keterkaitan</h4>
<p>Pengenalan bentuk hubungan membantu menentukan spesifikasi awal regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap korelasi Spearman sempurna sebagai bukti bahwa hubungan kedua peubah berbentuk garis lurus.</p>
</details>
<details>
<summary><h3>E. Skala pengukuran dan kesiapan data</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kecocokan skala, pasangan pengamatan, dan kelengkapan data sebelum analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai apakah data layak diringkas dengan korelasi yang dipilih.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan setiap baris memasangkan pengukuran dari unit pengamatan yang sama.</li>
  <li>Periksa konsistensi satuan, rentang nilai, dan cara pengodean sebelum analisis.</li>
  <li>Catat pengamatan hilang karena jumlah pasangan tersedia menentukan dasar ringkasan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi Pearson dihitung dari pasangan nilai numerik berpasangan, dengan banyaknya pasangan dinyatakan sebagai $n$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun dua kolom berdasarkan unit yang sama, lalu tetapkan aturan untuk data hilang sebelum menghitung. Pada Dataset E, terdapat $n=12$ pasangan bulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memuat 12 pasangan pengamatan iklan dan penjualan, dengan $r=0{,}9987$ serta $\rho_s=1{,}0000$. <strong>Latihan pembaca (1E):</strong> Dari 15 bulan pengamatan, empat nilai penjualan hilang; tentukan jumlah pasangan lengkap jika data iklan tersedia seluruhnya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menguraikan imputasi data hilang atau validasi instrumen pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Data berpasangan yang tertata menjadi masukan penting bagi pemodelan regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memasangkan nilai dari unit atau periode berbeda sehingga korelasi tidak mewakili pasangan yang dimaksud.</p>
</details>
<details>
<summary><h3>F. Risiko awal salah tafsir korelasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengidentifikasi dampak pencilan, perancu, dan ikatan peringkat terhadap interpretasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan keterbatasan korelasi dan menghindari kesimpulan yang melampaui data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Uji kepekaan ringkasan dengan membandingkan hasil sebelum dan sesudah pemeriksaan pencilan.</li>
  <li>Pertimbangkan peubah ketiga yang dapat memengaruhi kedua peubah teramati.</li>
  <li>Catat ikatan peringkat karena prosedur penghitungan dapat menghasilkan nilai berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi sampel mengukur asosiasi pada data teramati dan tidak dengan sendirinya menetapkan hubungan sebab-akibat (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan koefisien sebelum dan sesudah memeriksa pengamatan ekstrem, lalu jelaskan perubahan yang terjadi. Untuk data berikatan, hitung Spearman melalui peringkat rata-rata dan nyatakan prosedurnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, penambahan pencilan $(60,20)$ mengubah $r$ dari $0{,}9971$ menjadi $-0{,}2537$. <strong>Latihan pembaca (1F):</strong> Pada Dataset F, bandingkan $\rho_s=0{,}9756$ dari peringkat rata-rata dengan hasil rumus pintas $0{,}9762$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan sebab-akibat atau menyelesaikan seluruh persoalan inferensi dan desain penelitian.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman batas korelasi diperlukan sebelum menafsirkan koefisien dan prediksi regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pencilan atau perancu, lalu menafsirkan korelasi tinggi sebagai bukti kausal.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Korelasi Pearson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kovarians, pembakuan skor, sifat matematis, dan syarat interpretasi korelasi Pearson.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai korelasi pearson.</p>
<details>
<summary><h3>A. Kovarians sampel dan kelemahan satuannya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung kovarians sampel dan menelaah bagaimana satuan pengukuran memengaruhi nilainya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kovarians sampel serta menjelaskan mengapa nilainya sulit dibandingkan lintas skala.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pasangan pengamatan yang menyimpang searah dari rata-rata menghasilkan kontribusi kovarians positif.</li>
  <li>Penyimpangan yang berlawanan arah menghasilkan kontribusi negatif terhadap jumlah hasil kali deviasi.</li>
  <li>Mengubah satuan salah satu variabel turut mengubah satuan dan besar kovarians.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kovarians sampel untuk pasangan data dinyatakan sebagai $s_{xy}=\frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}{n-1}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata kedua variabel, kalikan deviasi berpasangan, lalu jumlahkan dan bagi dengan $n-1$. Untuk Dataset A, jumlah hasil kali deviasi adalah 368,4, sehingga $s_{xy}=368{,}4/9=40{,}9333$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kovarians sampel sebesar 40,9333 memiliki satuan jam belajar dikali poin nilai. <strong>Latihan pembaca (2A):</strong> Untuk pasangan x=[1,2,3] dan y=[2,4,5], hitung kovarians sampel dengan penyebut n−1.</p>
<h4>Batas Cakupan</h4>
<p>Kovarians saja tidak menyatakan kekuatan hubungan secara baku karena nilainya bergantung pada satuan pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Kovarians menjadi komponen penting dalam estimasi koefisien pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan besar kovarians dari dua studi dengan satuan berbeda dapat menghasilkan kesimpulan yang menyesatkan.</p>
</details>
<details>
<summary><h3>B. Pembakuan skor z dan rumus Pearson</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan skor baku setiap pengamatan dengan perhitungan koefisien korelasi Pearson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh korelasi Pearson melalui kovarians atau hasil kali skor baku.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Skor baku menyatakan jarak pengamatan dari rata-rata dalam satuan simpangan baku.</li>
  <li>Hasil kali skor baku berpasangan merangkum keselarasan penyimpangan kedua variabel.</li>
  <li>Pembagi n−1 menyesuaikan agregasi hasil kali untuk pasangan data sampel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien korelasi sampel didefinisikan sebagai $r=\frac{s_{xy}}{s_xs_y}$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung simpangan baku sampel $s_x$ dan $s_y$, lalu bagi kovarians sampel dengan hasil kalinya. Secara setara, $r=\frac{\sum z_{xi}z_{yi}}{n-1}$, dengan skor z dihitung menggunakan rata-rata dan simpangan baku sampel masing-masing variabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki $r=0{,}9947$, yang menunjukkan hubungan linear sampel sangat kuat dan positif. <strong>Latihan pembaca (2B):</strong> Jika $s_{xy}=12$, $s_x=3$, dan $s_y=8$, hitung koefisien Pearson.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien Pearson merangkum asosiasi linear dan tidak dengan sendirinya mengukur hubungan nonlinier.</p>
<h4>Keterkaitan</h4>
<p>Koefisien ini juga digunakan untuk menilai asosiasi linear sebelum pemodelan regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan simpangan baku populasi pada kovarians sampel tanpa menyesuaikan pembagi dapat menghasilkan koefisien yang keliru.</p>
</details>
<details>
<summary><h3>C. Ketidakpekaan terhadap pergeseran dan skala positif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa perubahan korelasi ketika data digeser atau dikalikan konstanta positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan dampak transformasi linear positif terhadap koefisien Pearson.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Penambahan konstanta mengubah posisi data tanpa mengubah pola penyimpangan terhadap rata-rata.</li>
  <li>Perkalian dengan konstanta positif mengubah besar deviasi dan simpangan baku secara sebanding.</li>
  <li>Transformasi satu variabel dengan faktor negatif membalik arah asosiasi yang terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $X'=a+bX$ dan $Y'=c+dY$, berlaku $r_{X'Y'}=r_{XY}$ apabila $b,d>0$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan konstanta pada semua pengamatan atau kalikan seluruh pengamatan dengan faktor positif, kemudian hitung kembali korelasi. Pada Dataset A, transformasi $x'=2x+5$ dan $y'=3y-4$ mempertahankan $r=0{,}9947$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A tetap memiliki korelasi 0,9947 setelah jam belajar digeser lima satuan dan dikalikan dua. <strong>Latihan pembaca (2C):</strong> Jika korelasi awal 0,60, tentukan korelasi setelah $X'=4X+7$ dan $Y'=2Y-3$.</p>
<h4>Batas Cakupan</h4>
<p>Sifat ini berlaku untuk transformasi linear dengan faktor skala positif, bukan transformasi nonlinier umum.</p>
<h4>Keterkaitan</h4>
<p>Sifat skala ini membantu membandingkan korelasi ketika variabel dalam model regresi linier Buku 19-21 memakai satuan berbeda.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua transformasi monoton mempertahankan Pearson mengabaikan bahwa transformasi nonlinier dapat mengubah bentuk linearitas.</p>
</details>
<details>
<summary><h3>D. Simetri dan batas eksak minus satu hingga satu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelaah pertukaran urutan variabel dan kondisi kesetaraan pada rentang korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan simetri Pearson serta mengenali pola data yang menghasilkan nilai ekstrem.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pertukaran label variabel tidak mengubah hasil perhitungan korelasi pasangan pengamatan.</li>
  <li>Ketaksamaan Cauchy-Schwarz membatasi hasil kali silang oleh panjang kedua vektor deviasi.</li>
  <li>Kesetaraan pada batas terjadi ketika deviasi berpusat memiliki hubungan proporsional sempurna.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Pearson memenuhi simetri $r_{xy}=r_{yx}$ dan rentang $-1\leq r\leq 1$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $r$ dengan kovarians dan simpangan baku sampel, lalu periksa posisinya dalam rentang yang diizinkan. Pada Dataset A, pertukaran x dan y tetap memberi $r=0{,}9947$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika seluruh nilai y memenuhi $y=5-2x$, pola linear menurun sempurna menghasilkan korelasi −1. <strong>Latihan pembaca (2D):</strong> Untuk x=[1,2,3,4] dan y=[9,7,5,3], tentukan korelasi dan jelaskan sifat datanya.</p>
<h4>Batas Cakupan</h4>
<p>Nilai ekstrem menunjukkan pola linear sampel sempurna, tetapi tidak membuktikan hubungan sebab akibat.</p>
<h4>Keterkaitan</h4>
<p>Batas korelasi membantu menafsirkan keeratan hubungan sebelum koefisien regresi linier Buku 19-21 dibahas.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap korelasi negatif sebagai nilai di luar rentang mengabaikan bahwa tanda menyatakan arah hubungan.</p>
</details>
<details>
<summary><h3>E. Syarat pemakaian Pearson yang valid</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa linearitas, pencilan, skala pengukuran, dan konteks inferensial sebelum Pearson ditafsirkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai kecocokan Pearson dan mengenali keadaan yang memerlukan pemeriksaan tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Diagram pencar membantu menilai kelurusan pola sebelum satu koefisien diringkas.</li>
  <li>Pencilan berpengaruh tinggi perlu ditelusuri karena dapat mengubah arah asosiasi sampel.</li>
  <li>Pengamatan berpasangan sebaiknya mewakili unit yang sesuai dengan pertanyaan penelitian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk inferensi parametrik klasik, pasangan pengamatan diasumsikan independen dan berasal dari populasi bivariat normal (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat diagram pencar, periksa kelurusan pola dan pengamatan ekstrem, lalu hitung $r$ bila ringkasan linear sesuai. Bandingkan dengan ukuran asosiasi peringkat jika pola monoton tetapi tidak linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memiliki $r=0{,}0000$ untuk pola kuadratik simetris, sedangkan Dataset C memiliki $r=0{,}8504$ dan korelasi peringkat 1,0000. <strong>Latihan pembaca (2E):</strong> Data x=[1,2,3,4,5] dan y=[1,4,9,16,25] membentuk pola kuadratik; tentukan pemeriksaan yang diperlukan sebelum melaporkan Pearson.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak menggantikan rancangan sampel yang baik atau analisis ketidakpastian inferensial.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan asumsi Pearson mendukung pemilihan model regresi linier yang dibahas dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan korelasi tinggi tanpa memeriksa pencilan dapat menyembunyikan perubahan besar akibat satu pengamatan.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Menghitung Korelasi Pearson</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perhitungan korelasi Pearson, pemeriksaan hasil, penggunaan perangkat komputasi, dan penanganan pasangan data yang tidak lengkap.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai menghitung korelasi pearson.</p>
<details>
<summary><h3>A. Tabel kerja lima kolom simpangan</h3></summary>
<p><strong>Catatan:</strong> Tabel simpangan menata perhitungan secara transparan agar setiap kontribusi pasangan data dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel kerja untuk memperoleh jumlah kuadrat dan hasil kali simpangan yang diperlukan bagi korelasi Pearson.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat pasangan observasi, lalu hitung rerata masing-masing variabel sebelum mengisi kolom simpangan.</li>
  <li>Buat kolom simpangan, kuadrat simpangan, dan hasil kali simpangan untuk setiap pasangan data.</li>
  <li>Jumlahkan kolom terkait dan gunakan hasilnya untuk menghitung korelasi Pearson secara sistematis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi Pearson sampel adalah rasio jumlah hasil kali simpangan terhadap akar hasil kali jumlah kuadrat simpangan, yaitu \(r=\frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum (x_i-\bar{x})^2\sum (y_i-\bar{y})^2}}\) (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>\(d_{xi}=x_i-\bar{x}\), \(d_{yi}=y_i-\bar{y}\), dan \(r=\frac{\sum d_{xi}d_{yi}}{\sqrt{(\sum d_{xi}^2)(\sum d_{yi}^2)}}\).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A ($n=10$, $\bar{x}=6{,}6$, $\bar{y}=71.6$): $\sum(x_i-\bar{x})^2 = 92.4$, $\sum(y_i-\bar{y})^2 = 1484.4$, dan $\sum(x_i-\bar{x})(y_i-\bar{y}) = 368.4$, sehingga $r = 368.4/\sqrt{92.4\times1484.4} = 0{,}9947$. <strong>Latihan pembaca (3A):</strong> Untuk pasangan X=(2,4,6,8) dan Y=(3,5,7,9), susun tabel lima kolom dan hitung r.</p>
<h4>Batas Cakupan</h4>
<p>Tabel simpangan tidak mengatasi pencilan, ketidaklinearan, atau ketidakpastian pengukuran secara otomatis.</p>
<h4>Keterkaitan</h4>
<p>Jumlah kolom tabel kerja dapat dibandingkan dengan rumus pintas pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rerata salah atau menghilangkan tanda negatif simpangan akan mengubah jumlah hasil kali.</p>
</details>
<details>
<summary><h3>B. Rumus pintas penjumlahan dan risiko galat</h3></summary>
<p><strong>Catatan:</strong> Rumus pintas mengurangi kebutuhan kolom simpangan, tetapi membuat pemeriksaan pembulatan dan penjumlahan semakin penting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung korelasi dari jumlah mentah sambil mengenali sumber galat numerik dan aritmetika.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Rumus pintas menggunakan jumlah nilai, jumlah kuadrat, dan jumlah hasil kali pasangan observasi.</li>
  <li>Pembulatan dini pada jumlah besar dapat menghasilkan korelasi yang sedikit berbeda.</li>
  <li>Bandingkan hasil rumus pintas dengan perhitungan simpangan ketika angka tersedia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk komputasi korelasi Pearson dapat ditulis \(r=\frac{n\sum xy-(\sum x)(\sum y)}{\sqrt{[n\sum x^2-(\sum x)^2][n\sum y^2-(\sum y)^2]}}\) (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>\(r=\frac{nS_{xy}-S_xS_y}{\sqrt{(nS_{xx}-S_x^2)(nS_{yy}-S_y^2)}}\), dengan \(S_x=\sum x_i\), \(S_y=\sum y_i\), \(S_{xx}=\sum x_i^2\), \(S_{yy}=\sum y_i^2\), dan \(S_{xy}=\sum x_iy_i\).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A ($n=10$): $\sum x_i=66$, $\sum y_i=716$, $\sum x_i^2=528$, $\sum y_i^2=52750$, dan $\sum x_iy_i=5094$, sehingga $S_{xx}=92.4$, $S_{yy}=1484.4$, $S_{xy}=368.4$, dan $r=0{,}9947$. <strong>Latihan pembaca (3B):</strong> Untuk X=(1,2,3,4) dan Y=(2,3,5,6), hitung semua jumlah mentah lalu tentukan r.</p>
<h4>Batas Cakupan</h4>
<p>Rumus pintas rentan kehilangan presisi ketika selisih dua besaran besar menjadi kecil.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan kewajaran pada subbab C membantu mendeteksi hasil rumus pintas yang keliru.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan jumlah antara sebelum menghitung pembilang dan penyebut dapat menimbulkan galat.</p>
</details>
<details>
<summary><h3>C. Uji kewajaran hasil hitung</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan hasil menggabungkan batas matematis, tanda hubungan, dan kesesuaian dengan pola sebaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai apakah nilai korelasi yang diperoleh masuk akal secara numerik dan substantif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nilai korelasi sampel harus berada di antara minus satu dan satu.</li>
  <li>Tanda korelasi harus selaras dengan arah pola pasangan pada diagram pencar.</li>
  <li>Periksa kembali pasangan ekstrem karena pencilan dapat mengubah besar korelasi secara nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Pearson mengukur arah dan kekuatan hubungan linear antara dua variabel kuantitatif, dengan \(-1\le r\le 1\) (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>\(-1\le r\le 1\); untuk pola linear sempurna, \(|r|=1\), sedangkan hubungan tanpa pola linear dapat memberi \(r\) dekat nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki n=10 dan r=0,9947; nilai positif yang mendekati satu perlu cocok dengan pola naik hampir linear. <strong>Latihan pembaca (3C):</strong> Sebuah hasil hitung memberi r=1,08 untuk 15 pasangan; sebutkan pemeriksaan pertama yang harus dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi tinggi tidak membuktikan sebab-akibat dan tidak menjamin hubungan berlaku di luar rentang data.</p>
<h4>Keterkaitan</h4>
<p>Uji kewajaran melengkapi tabel manual dan hasil komputasi pada subbab A serta D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap r dekat nol berarti tidak ada hubungan apa pun mengabaikan pola nonlinier.</p>
</details>
<details>
<summary><h3>D. Menghitung dengan lembar kerja dan skrip</h3></summary>
<p><strong>Catatan:</strong> Perangkat komputasi mempercepat pengolahan pasangan nilai, tetapi pilihan rentang dan pemeriksaan tetap diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan fungsi lembar kerja atau skrip untuk menghitung korelasi secara dapat diulang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan rentang X dan Y sejajar serta berisi observasi berpasangan yang sama.</li>
  <li>Fungsi korelasi biasanya menghitung Pearson, tetapi perilaku nilai kosong bergantung perangkat lunak.</li>
  <li>Simpan kode, data, dan aturan pemrosesan agar hasil dapat direproduksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perhitungan komputasi menerapkan definisi sampel Pearson pada pasangan data yang dipilih, yaitu \(r=\operatorname{cor}(X,Y)\) (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh fungsi lembar kerja: \(=\operatorname{CORREL}(A2:A11,B2:B11)\); bentuk skrip konseptual: \(\operatorname{cor}(x,y,\text{use}="complete.obs")\).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset E, n=12 dan r=0,9987; masukkan kedua kolom dengan urutan pasangan yang tetap. <strong>Latihan pembaca (3D):</strong> Masukkan X=(4,6,8,10) dan Y=(5,7,9,11) ke lembar kerja, lalu verifikasi keluaran r.</p>
<h4>Batas Cakupan</h4>
<p>Hasil perangkat lunak tetap bergantung pada ketepatan data, opsi fungsi, dan konvensi penanganan nilai hilang.</p>
<h4>Keterkaitan</h4>
<p>Keluaran komputasi dapat diperiksa memakai batas dan pola yang dijelaskan pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Memilih rentang dengan panjang berbeda atau urutan baris tidak serasi merusak pasangan observasi.</p>
</details>
<details>
<summary><h3>E. Penanganan data hilang berpasangan</h3></summary>
<p><strong>Catatan:</strong> Korelasi berpasangan hanya menggunakan observasi yang memiliki nilai pada kedua variabel terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pasangan data valid dan melaporkan ukuran sampel yang benar setelah penghapusan nilai hilang.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai pasangan valid hanya ketika nilai X dan Y keduanya tersedia.</li>
  <li>Hitung rerata dan korelasi dari pasangan lengkap yang dipertahankan.</li>
  <li>Laporkan jumlah pasangan yang dianalisis serta jumlah data yang dikeluarkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penghapusan berpasangan membatasi perhitungan pada indeks dengan kedua nilai teramati, \(I=\{i:x_i\text{ dan }y_i\text{ tersedia}\}\) (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>\(r_{\mathrm{lengkap}}=\operatorname{cor}(x_i,y_i:i\in I)\), dengan \(n_{\mathrm{efektif}}=|I|\).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memiliki n=12 dan r=0,9987 untuk pasangan lengkap; nilai hilang harus dikeluarkan pada indeks pasangan, bukan kolom secara terpisah. <strong>Latihan pembaca (3E):</strong> Dari X=(2,4,6,8) dan Y=(3,NA,7,10), tentukan pasangan lengkap dan hitung n efektif.</p>
<h4>Batas Cakupan</h4>
<p>Penghapusan pasangan dapat mengurangi ukuran sampel dan menimbulkan bias jika kehilangan data bersifat sistematis.</p>
<h4>Keterkaitan</h4>
<p>Ukuran sampel efektif harus dicantumkan saat hasil komputasi subbab D dilaporkan.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus nilai hilang secara terpisah pada setiap variabel dapat memasangkan kembali observasi yang berbeda.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Tafsiran Tanda dan Besarnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan arah dan besar korelasi sambil membedakan asosiasi, proporsi variasi, serta batas inferensi.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai tafsiran tanda dan besarnya.</p>
<details>
<summary><h3>A. Skala kekuatan konvensional lintas bidang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan label kekuatan korelasi dengan konteks, ketepatan estimasi, dan tujuan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai besar korelasi tanpa memperlakukan kategori konvensional sebagai standar universal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kategori kekuatan berbeda antarbidang karena konsekuensi praktis asosiasi tidak seragam.</li>
  <li>Lebar interval kepercayaan membantu menilai ketepatan estimasi selain besar koefisien.</li>
  <li>Penilaian substantif perlu mengacu pada mekanisme pengukuran dan keputusan yang hendak dibuat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien korelasi populasi terstandar dinyatakan sebagai $\rho=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung koefisien sampel, lalu laporkan bersama ukuran sampel dan interval kepercayaan. Bandingkan besarannya dengan ambang bidang terkait hanya sebagai pedoman kontekstual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $r=0{,}9947$ dan interval kepercayaan 95% Fisher adalah [0,9770; 0,9988], sehingga estimasi menunjukkan asosiasi positif yang besar dan cukup presisi. <strong>Latihan pembaca (4A):</strong> Sebuah studi memperoleh $r=0{,}42$ dengan interval kepercayaan 95% [0,05; 0,68]; jelaskan dua alasan untuk menunda pelabelan kekuatannya sebelum mengetahui konteks bidang.</p>
<h4>Batas Cakupan</h4>
<p>Kategori konvensional tidak menetapkan pentingnya hubungan secara kausal atau praktis.</p>
<h4>Keterkaitan</h4>
<p>Bab ini menyiapkan pembacaan koefisien dalam Buku 19-21 tentang model regresi linier.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap satu ambang numerik berlaku sama untuk semua disiplin.</p>
</details>
<details>
<summary><h3>B. Perbedaan tegas r dan R-kuadrat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa perbedaan informasi arah yang dibawa korelasi dan proporsi variasi yang diringkas oleh kuadratnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan interpretasi koefisien korelasi dari koefisien determinasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tanda korelasi menunjukkan arah asosiasi linear, sedangkan kuadratnya tidak menyimpan arah.</li>
  <li>Proporsi variasi terjelaskan bergantung pada model dan skala respons yang dianalisis.</li>
  <li>Dalam regresi sederhana dengan intersep, koefisien determinasi berpadanan dengan kuadrat korelasi sampel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk korelasi sampel $r$, kuadrat korelasi ialah $R^2=r^2$ pada regresi linear sederhana berintersep (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuadratkan nilai $r$ untuk memperoleh $R^2$ pada kondisi regresi sederhana yang disebutkan. Kalikan hasilnya dengan 100 untuk menyatakan persentase variasi sampel yang diringkas model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $r=0{,}9947$ dan $R^2=0{,}9895$, sehingga model linear sederhana merangkum sekitar 98,95% variasi sampel. <strong>Latihan pembaca (4B):</strong> Jika suatu pasangan variabel menghasilkan $r=-0{,}60$, hitung $R^2$ dan jelaskan informasi yang hilang ketika tanda dihilangkan.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan tersebut tidak otomatis berlaku bagi setiap model regresi atau ukuran kecocokan.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan ini menjadi landasan membaca kecocokan model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan $R^2$ sebagai arah hubungan atau sebagai bukti sebab-akibat.</p>
</details>
<details>
<summary><h3>C. Makna tanda negatif pada korelasi kuat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembacaan tanda negatif sebagai arah perubahan bersama, terpisah dari besarnya asosiasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bahwa korelasi negatif yang kuat menunjukkan pola linear berlawanan arah.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tanda negatif muncul ketika penyimpangan pasangan data cenderung berlainan arah terhadap reratanya.</li>
  <li>Besarnya nilai absolut koefisien menggambarkan kekuatan pola linear tanpa mengubah interpretasi arah.</li>
  <li>Pengodean ulang salah satu variabel dapat membalik tanda tanpa mengubah intensitas asosiasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi sampel negatif memenuhi nilai $r$ bernilai negatif (kurang dari nol), dengan arah asosiasi linear berlawanan pada pasangan pengamatan (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa tanda $r$ untuk arah, lalu nilai $|r|$ untuk besar asosiasi linear. Sebelum menafsirkan, pastikan pengodean tinggi-rendah kedua variabel konsisten dengan maknanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk data dengan $r=-0{,}90$, nilai absolutnya $0{,}90$ menunjukkan pola linear kuat, sedangkan tanda minus menunjukkan arah berlawanan. <strong>Latihan pembaca (4C):</strong> Data suhu pendingin dan waktu pengerasan menghasilkan $r=-0{,}76$; tuliskan interpretasi arah dan besar tanpa membuat klaim kausal.</p>
<h4>Batas Cakupan</h4>
<p>Tanda dan besar korelasi tidak mengungkap mekanisme yang menghasilkan pola tersebut.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi tanda membantu pembaca memahami kemiringan dan asosiasi pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut korelasi negatif sebagai hubungan yang lemah.</p>
</details>
<details>
<summary><h3>D. Efek pembatasan rentang data</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana seleksi pengamatan dengan rentang sempit dapat mengubah korelasi teramati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bahwa korelasi dalam sampel terseleksi belum tentu mewakili populasi asal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Seleksi berdasarkan rentang satu variabel dapat mengurangi variasi yang tersedia untuk mengestimasi asosiasi.</li>
  <li>Korelasi sampel terseleksi perlu dibaca bersama aturan inklusi dan karakteristik populasi sasaran.</li>
  <li>Koreksi statistik memerlukan asumsi tentang mekanisme seleksi dan distribusi variabel terkait.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembatasan rentang terjadi ketika sampel hanya mencakup bagian tertentu dari distribusi variabel, misalnya $a\leq X\leq b$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan batas seleksi, hitung jumlah pengamatan yang lolos, lalu estimasi kembali korelasi pada subset tersebut. Bandingkan hasil subset dengan sampel asal tanpa menganggap selisihnya sebagai efek kausal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A terdapat 10 pasangan; jika analisis dibatasi pada $5\leq x\leq9$, hanya lima nilai $x$ yang dipertahankan, sehingga korelasi perlu dihitung ulang pada subset. <strong>Latihan pembaca (4D):</strong> Dari sampel 40 peserta dengan rentang skor kemampuan 20 sampai 95, analisis hanya memilih skor 70 sampai 95; sebutkan dua informasi seleksi yang perlu dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini tidak menyediakan satu koreksi universal untuk semua bentuk seleksi.</p>
<h4>Keterkaitan</h4>
<p>Masalah seleksi sampel juga memengaruhi estimasi kemiringan dalam regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa korelasi subset menggambarkan seluruh populasi tanpa memeriksa seleksi.</p>
</details>
<details>
<summary><h3>E. Korelasi nol tidak berarti bebas hubungan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan pola nonlinear untuk menunjukkan keterbatasan korelasi dalam mendeteksi hubungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan ketiadaan asosiasi linear dari ketiadaan hubungan statistik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pola simetris dapat menghasilkan kontribusi kovarians positif dan negatif yang saling meniadakan.</li>
  <li>Diagram pencar membantu mengungkap lengkungan yang tidak diringkas oleh koefisien linear.</li>
  <li>Ukuran asosiasi peringkat juga dapat bernilai kecil ketika pola tidak monoton.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi nol menyatakan $\operatorname{Cov}(X,Y)=0$ jika varians kedua variabel positif, bukan kemandirian secara umum (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat diagram pencar sebelum menyimpulkan pola dari koefisien. Untuk pola melengkung, pertimbangkan transformasi atau model nonlinear yang sesuai dengan bentuk data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $y=x^2$ untuk $x=-3,-2,-1,0,1,2,3$ menghasilkan $r=0{,}0000$ dan $\rho_s=0{,}0000$, meskipun hubungan berbentuk kuadratik. <strong>Latihan pembaca (4E):</strong> Hitung korelasi Pearson untuk pola simetris berbentuk V $x=(-3,-1,0,1,3)$ dan $y=(9,1,0,1,9)$, lalu jelaskan mengapa $r=0$ walau hubungan sangat teratur.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi nol tidak dengan sendirinya menentukan bentuk hubungan nonlinear.</p>
<h4>Keterkaitan</h4>
<p>Pengenalan pola nonlinear melengkapi pemilihan bentuk model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan korelasi nol dengan independensi tanpa syarat tambahan.</p>
</details>
<details>
<summary><h3>F. Korelasi ekologis dan agregasi kelompok</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan asosiasi antarkelompok dengan pola hubungan pada individu dalam kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghindari pemindahan kesimpulan agregat langsung kepada individu.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Agregasi mengganti variasi individu dengan ringkasan kelompok yang dapat mengubah pola asosiasi.</li>
  <li>Perbedaan komposisi kelompok dapat menghasilkan arah asosiasi agregat yang berbeda dari pola internal.</li>
  <li>Unit analisis harus dicocokkan dengan unit tempat kesimpulan substantif hendak diterapkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi ekologis mengukur asosiasi antara ringkasan kelompok, misalnya $\operatorname{Corr}(\bar X_g,\bar Y_g)$, bukan otomatis asosiasi individu (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rerata tiap variabel per kelompok, kemudian korelasikan pasangan rerata antarkelompok. Bandingkan dengan analisis individual yang mempertahankan identitas kelompok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam dua kelompok, pasangan individu kelompok pertama adalah (1,2) dan (2,1), sedangkan kelompok kedua adalah (5,6) dan (6,5); korelasi dalam tiap kelompok negatif, tetapi rerata kelompok (1,5; 1,5) dan (5,5; 5,5) memiliki korelasi agregat positif sempurna. <strong>Latihan pembaca (4F):</strong> Tiga wilayah memiliki rerata belanja iklan 10, 20, 30 juta rupiah dan penjualan 15, 25, 35 juta rupiah; jelaskan mengapa korelasi wilayah belum menetapkan pola rumah tangga.</p>
<h4>Batas Cakupan</h4>
<p>Contoh agregasi tidak mengidentifikasi mekanisme hubungan pada tingkat individu.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan unit analisis perlu dipertimbangkan saat menafsirkan model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap korelasi antarkelompok berlaku bagi setiap individu dalam kelompok.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Hubungan Korelasi dan Regresi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan hubungan matematis antara korelasi dan regresi sederhana serta membantu memilih ukuran yang sesuai dengan pertanyaan analisis.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai hubungan korelasi dan regresi.</p>
<details>
<summary><h3>A. Kaitan langsung kemiringan b1 dan r</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa hubungan antara kemiringan regresi sederhana, korelasi, dan simpangan baku kedua variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana besar dan tanda kemiringan berkaitan dengan korelasi serta skala pengukuran.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tanda kemiringan searah dengan tanda korelasi ketika simpangan baku bernilai positif.</li>
  <li>Besar kemiringan berubah mengikuti satuan pengukuran variabel respons dan prediktor.</li>
  <li>Korelasi tidak berubah ketika satuan variabel diubah melalui transformasi linear positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk regresi linear sederhana, kemiringan sampel memenuhi $b_1=r(s_y/s_x)$, dengan $s_x$ dan $s_y$ sebagai simpangan baku sampel (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung korelasi sampel $r$ serta simpangan baku sampel $s_x$ dan $s_y$, lalu kalikan $r$ dengan rasio $s_y/s_x$ untuk memperoleh $b_1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kemiringan dapat dihitung dari $b_1=0{,}9947(s_y/s_x)$; korelasi positif menunjukkan kemiringan positif. <strong>Latihan pembaca (5A):</strong> Jika $r=0{,}80$, $s_x=4$, dan $s_y=10$, hitung kemiringan regresi sampel.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan ini berlaku untuk kemiringan regresi linear sederhana dengan intersep.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan ini melengkapi model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap nilai kemiringan sama dengan korelasi tanpa memeriksa rasio simpangan baku.</p>
</details>
<details>
<summary><h3>B. Beda peran simetris vs asimetris</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca membedakan peran korelasi yang simetris dari regresi yang menetapkan prediktor dan respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih ukuran yang sesuai dengan tujuan deskripsi hubungan atau prediksi respons.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pertukaran label variabel tidak mengubah korelasi Pearson antarpasangan pengamatan.</li>
  <li>Regresi menetapkan satu variabel sebagai prediktor dan variabel lain sebagai respons.</li>
  <li>Arah prediksi menentukan kemiringan yang dihitung dari pasangan variabel yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi sampel bersifat simetris karena $r_{xy}=r_{yx}$, sedangkan regresi membedakan respons dan prediktor (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan arah regresi, hitung $b_{y|x}=r(s_y/s_x)$ dan $b_{x|y}=r(s_x/s_y)$ secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $r=0{,}80$, $s_x=2$, dan $s_y=6$, kemiringan $y$ atas $x$ ialah $2{,}4$, sedangkan kemiringan $x$ atas $y$ ialah $0{,}267$. <strong>Latihan pembaca (5B):</strong> Untuk $r=0{,}60$, $s_x=5$, dan $s_y=3$, hitung kemiringan regresi $x$ atas $y$.</p>
<h4>Batas Cakupan</h4>
<p>Perbedaan peran ini tidak dengan sendirinya membuktikan hubungan sebab-akibat.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan peran variabel menjadi dasar penerapan model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan regresi yang memprediksi respons sebagai hubungan yang simetris.</p>
</details>
<details>
<summary><h3>C. Korelasi sebagai kemiringan data baku</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara membaca korelasi sebagai kemiringan regresi setelah kedua variabel dinyatakan dalam satuan baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghubungkan korelasi dengan perubahan nilai respons baku untuk setiap satu satuan prediktor baku.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pemusatan mengubah titik asal data tanpa mengubah pola hubungan linear.</li>
  <li>Pembakuan memakai simpangan baku agar kedua variabel berada pada skala sebanding.</li>
  <li>Kemiringan pada skala baku merangkum perubahan respons baku per satuan prediktor baku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $z_x$ dan $z_y$ adalah skor baku, kemiringan regresi $z_y$ atas $z_x$ sama dengan $r$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah setiap pengamatan menjadi $z_x=(x-\bar{x})/s_x$ dan $z_y=(y-\bar{y})/s_y$, kemudian hitung kemiringan regresi $z_y$ atas $z_x$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kemiringan pada skala baku ialah $r=0{,}9947$, sehingga kenaikan satu satuan baku $x$ terkait dengan kenaikan sekitar $0{,}9947$ satuan baku $y$. <strong>Latihan pembaca (5C):</strong> Jika kemiringan regresi antara skor baku $z_x$ dan $z_y$ adalah $0{,}72$, tentukan korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Interpretasi ini merangkum kemiringan linear dan tidak menggambarkan bentuk nonlinear secara lengkap.</p>
<h4>Keterkaitan</h4>
<p>Skala baku membantu membandingkan hasil dengan model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan satu satuan baku sebagai satu satuan asli variabel.</p>
</details>
<details>
<summary><h3>D. Kesamaan R-kuadrat pada regresi sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kesamaan kuadrat korelasi dan proporsi variasi respons yang diterangkan regresi sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung dan menafsirkan $R^2$ pada regresi linear sederhana dengan intersep.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kuadrat korelasi menghilangkan tanda hubungan, sehingga arah perlu diperiksa terpisah.</li>
  <li>Proporsi variasi respons yang diterangkan bergantung pada model dan sampel pengamatan.</li>
  <li>Nilai kecocokan tinggi tidak memastikan bahwa bentuk hubungan sesuai asumsi linear.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam regresi linear sederhana dengan intersep, koefisien determinasi memenuhi $R^2=r^2$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuadratkan nilai korelasi sampel untuk memperoleh $R^2$; kalikan hasilnya dengan 100 untuk menyatakannya sebagai persentase.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $r=0{,}9947$ dan $R^2=0{,}9895$, sehingga sekitar 98,95 persen variasi sampel respons diterangkan model. <strong>Latihan pembaca (5D):</strong> Untuk regresi sederhana dengan intersep dan $r=-0{,}70$, hitung $R^2$ serta persentasenya.</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan ini tidak langsung berlaku bagi semua model regresi atau model tanpa intersep.</p>
<h4>Keterkaitan</h4>
<p>Koefisien determinasi menghubungkan pembacaan korelasi dengan evaluasi model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan $R^2$ sebagai persentase perubahan respons yang disebabkan prediktor.</p>
</details>
<details>
<summary><h3>E. Memilih melaporkan r, b1, atau keduanya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pemilihan pelaporan berdasarkan tujuan analisis, satuan variabel, dan kebutuhan pembaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat melaporkan korelasi, kemiringan, atau keduanya dengan interpretasi yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Laporkan korelasi ketika tujuan utama ialah merangkum kekuatan dan arah hubungan linear.</li>
  <li>Sertakan kemiringan ketika pembaca memerlukan perubahan respons dalam satuan aslinya.</li>
  <li>Nyatakan ukuran sampel dan konteks pengukuran agar interpretasi angka tetap transparan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi $r$ merangkum asosiasi linear tanpa satuan, sedangkan kemiringan $b_1$ menyatakan perubahan respons per satuan prediktor (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pelaporan korelasi, nyatakan $r$ dan ukuran sampel; untuk pelaporan regresi, nyatakan $b_1$, satuan variabel, serta persamaan model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset E, korelasi ialah $r=0{,}9987$ dan $R^2=0{,}9973$; kemiringan diperlukan untuk menyatakan perubahan penjualan per juta rupiah iklan. <strong>Latihan pembaca (5E):</strong> Sebuah studi memperoleh $r=0{,}65$ dan $b_1=1{,}8$ unit respons per unit prediktor; tulis satu kalimat pelaporan yang memuat keduanya.</p>
<h4>Batas Cakupan</h4>
<p>Pilihan ukuran pelaporan tidak menggantikan pemeriksaan pencilan, pola data, dan asumsi model.</p>
<h4>Keterkaitan</h4>
<p>Pelaporan kemiringan dan kecocokan model diterapkan lebih lanjut pada regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melaporkan kemiringan tanpa satuan sehingga makna praktisnya tidak jelas.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Korelasi Peringkat Spearman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan peringkat, penggunaan korelasi Spearman untuk pola monotonik, serta batas interpretasinya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai korelasi peringkat spearman.</p>
<details>
<summary><h3>A. Mengganti nilai asli dengan peringkat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca mengurutkan pengamatan dan menghitung korelasi dari peringkat, termasuk saat nilai berikatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengubah data berpasangan menjadi peringkat dan menentukan koefisien Spearman secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Urutan peringkat ditentukan secara terpisah pada masing-masing variabel sebelum pasangan pengamatan dibandingkan.</li>
  <li>Peringkat rata-rata mempertahankan posisi tengah ketika beberapa pengamatan mempunyai nilai yang sama.</li>
  <li>Perubahan satuan pengukuran tidak mengubah urutan data selama transformasinya meningkat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Spearman adalah korelasi Pearson antara peringkat kedua variabel, ditulis $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan setiap variabel dan beri peringkat dari kecil ke besar; untuk nilai berikatan, gunakan rata-rata posisi yang ditempati. Hitung korelasi Pearson atas dua kolom peringkat, dan jangan memakai rumus selisih peringkat tanpa memeriksa ikatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, kedua variabel meningkat dalam urutan yang sama, sehingga peringkatnya identik dan $\rho_s=1{,}0000$. <strong>Latihan pembaca (6A):</strong> Untuk pasangan $X=(4,1,3,2)$ dan $Y=(40,10,30,20)$, tentukan peringkat masing-masing dan hitung $\rho_s$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas inferensi statistik atau penyesuaian peringkat untuk desain sampel kompleks.</p>
<h4>Keterkaitan</h4>
<p>Peringkat dapat melengkapi pembahasan korelasi Pearson sebelum pembaca mempelajari model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memberi peringkat gabungan pada kedua variabel, bukan memberi peringkat secara terpisah.</p>
</details>
<details>
<summary><h3>B. Deteksi hubungan monotonik tanpa asumsi linier</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan pola monotonik dan pola nonmonotonik untuk menunjukkan informasi yang ditangkap oleh peringkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kekuatan hubungan monotonik dari kekuatan pola linier.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi meningkat yang melengkung dapat mempertahankan urutan meskipun jarak antarpengamatan berubah tajam.</li>
  <li>Pola yang simetris terhadap titik tengah dapat membatalkan kovariansi walaupun variabel saling terkait.</li>
  <li>Grafik pencar membantu memeriksa apakah kecenderungan urutan konsisten di seluruh rentang pengamatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan monotonik mempertahankan arah urutan, sehingga ukuran peringkat merangkum kecenderungan tersebut melalui $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung peringkat kedua variabel, lalu korelasikan peringkat tersebut. Bandingkan hasilnya dengan grafik pencar agar pola lengkung yang monotonik tidak disamakan dengan pola nonmonotonik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, $y=2^x$ meningkat untuk seluruh delapan nilai $x$, sehingga $\rho_s=1{,}0000$, sedangkan korelasi Pearson adalah $0{,}8504$. <strong>Latihan pembaca (6B):</strong> Untuk $X=(1,2,3,4,5)$ dan $Y=(1,4,9,16,25)$, tentukan apakah urutan monotonik dan hitung $\rho_s$.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien ini tidak mengidentifikasi bentuk fungsi monotonik yang menghubungkan kedua variabel.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan pola monotonik dan linier menyiapkan pembaca untuk menilai kesesuaian model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan hubungan tidak ada hanya karena korelasi Pearson mendekati nol.</p>
</details>
<details>
<summary><h3>C. Ketahanan Spearman terhadap pencilan tunggal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai perubahan korelasi Pearson dan Spearman ketika satu pengamatan ekstrem ditambahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa peringkat dapat mengurangi pengaruh jarak ekstrem tanpa menghilangkan pengaruh pengamatan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Peringkat hanya mencatat posisi relatif, sehingga jarak numerik yang ekstrem tidak masuk langsung ke perhitungan.</li>
  <li>Pengamatan pencilan tetap dapat mengubah urutan dan dengan demikian menggeser koefisien peringkat.</li>
  <li>Pemeriksaan data sumber diperlukan sebelum memutuskan apakah pengamatan ekstrem merupakan kesalahan pencatatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketahanan relatif Spearman muncul karena perhitungannya menggunakan posisi pengamatan, bukan besarnya penyimpangan nilai, melalui $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung koefisien pada data lengkap dan pada data tanpa pengamatan yang sedang diperiksa, lalu bandingkan keduanya. Laporkan analisis sensitivitas tersebut tanpa menghapus pengamatan secara otomatis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, pencilan $(60,20)$ mengubah Pearson dari $0{,}9971$ menjadi $-0{,}2537$, sedangkan Spearman berubah dari $1{,}0000$ menjadi $0{,}3333$. <strong>Latihan pembaca (6C):</strong> Data berperingkat awal memiliki $\rho_s=0{,}90$; setelah satu pasangan ekstrem ditambahkan nilainya menjadi $0{,}55$. Jelaskan perubahan dan sebutkan pemeriksaan yang perlu dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Ketahanan relatif tidak berarti koefisien Spearman kebal terhadap pencilan atau kesalahan data.</p>
<h4>Keterkaitan</h4>
<p>Analisis sensitivitas ini melengkapi pemeriksaan residu dan pengaruh pengamatan pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan khusus ialah menganggap Spearman tidak terpengaruh pencilan hanya karena memakai peringkat.</p>
</details>
<details>
<summary><h3>D. Kesesuaian untuk data ordinal dan miring tajam</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penggunaan peringkat pada kategori berurutan dan data numerik yang distribusinya sangat miring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai kapan analisis peringkat sesuai untuk skala ordinal atau data dengan ekor ekstrem.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kategori ordinal dapat diurutkan tanpa mengandaikan jarak antarkategori yang setara.</li>
  <li>Kemencengan distribusi tidak menghalangi penghitungan peringkat, tetapi dapat menyulitkan ringkasan berbasis nilai asli.</li>
  <li>Banyak ikatan mengurangi variasi peringkat dan memengaruhi ketelitian koefisien yang diperoleh.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk data ordinal, korelasi peringkat merangkum kesesuaian urutan kategori melalui $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan urutan kategori berdasarkan makna pengukuran, lalu gunakan peringkat rata-rata pada kategori yang berulang. Hitung korelasi Pearson pada peringkat dan laporkan jumlah ikatan yang ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, korelasi Pearson atas peringkat rata-rata adalah $0{,}9756$, sedangkan rumus pintas menghasilkan $0{,}9762$ dengan $\sum d^2=2{,}00$. <strong>Latihan pembaca (6D):</strong> Dua penilai memberi kategori kepada enam peserta: $X=(1,1,2,2,3,3)$ dan $Y=(1,2,2,3,3,3)$. Tentukan peringkat rata-rata dan hitung korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Peringkat tidak menyelesaikan persoalan kategori yang urutannya tidak bermakna atau tidak disepakati.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan skala dan ringkasan ini dapat dibandingkan dengan kebutuhan variabel kuantitatif pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memperlakukan kode kategori ordinal sebagai jarak numerik yang pasti sama.</p>
</details>
<details>
<summary><h3>E. Batas interpretasi koefisien Spearman</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membatasi klaim yang dapat ditarik dari besar dan arah koefisien Spearman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat melaporkan koefisien peringkat tanpa menyimpulkan kausalitas atau bentuk hubungan yang tidak diuji.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nilai koefisien merangkum arah dan kekuatan kesesuaian urutan pada pasangan pengamatan yang dianalisis.</li>
  <li>Koefisien sempurna tidak menunjukkan bahwa perubahan satu variabel menyebabkan perubahan variabel lainnya.</li>
  <li>Rentang data terbatas dapat menyembunyikan perubahan pola ketika hasil diterapkan pada populasi berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Spearman berada pada rentang $-1\leq\rho_s\leq1$ dan merangkum asosiasi peringkat, bukan efek kausal (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laporkan $\rho_s$, ukuran sampel, dan cara menangani ikatan, lalu sertakan grafik atau konteks pengukuran. Hindari menerjemahkan koefisien menjadi perubahan nilai asli tanpa model tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memiliki $r=0{,}0000$ dan $\rho_s=0{,}0000$; hasil itu tidak membuktikan bahwa $Y=X^2$ tidak bergantung pada $X$. <strong>Latihan pembaca (6E):</strong> Sebuah survei pada 30 orang memperoleh $\rho_s=0{,}72$ antara urutan waktu belajar dan urutan nilai. Tulis satu kesimpulan yang dibenarkan dan satu klaim yang tidak dibenarkan.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien saja tidak menentukan mekanisme, signifikansi, ketepatan prediksi, ataupun sebab-akibat.</p>
<h4>Keterkaitan</h4>
<p>Batas interpretasi tersebut membantu membedakan asosiasi peringkat dari koefisien dan prediksi pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan interpretasi ialah menyebut koefisien tinggi sebagai bukti bahwa satu variabel menyebabkan variabel lain.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Menghitung Korelasi Spearman</h2></summary>
<p><strong>Catatan:</strong> Bab 7 melatih penghitungan korelasi Spearman untuk peringkat biasa maupun berikatan serta pemeriksaan hasilnya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai menghitung korelasi spearman.</p>
<details>
<summary><h3>A. Peringkat tanpa nilai kembar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa pemberian peringkat berurutan pada dua variabel yang tidak memiliki nilai kembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun peringkat kedua variabel dan menghitung korelasi Spearman dari peringkat tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Urutkan pengamatan setiap variabel secara terpisah sebelum memasangkan peringkat berdasarkan identitas observasi.</li>
  <li>Tetapkan peringkat satu pada nilai terkecil agar arah pengurutan konsisten.</li>
  <li>Periksa bahwa setiap observasi memiliki satu pasangan peringkat dari kedua variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk data tanpa ikatan, korelasi Spearman adalah korelasi Pearson antara peringkat, yaitu $r_s=\operatorname{corr}(R_X,R_Y)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan setiap variabel dari nilai terkecil ke terbesar, lalu hitung korelasi Pearson antara kedua kolom peringkat. Jika peringkat kedua variabel sama persis, korelasinya bernilai satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, urutan x dan y sama, sehingga peringkat keduanya identik dan rho_s=1,0000. <strong>Latihan pembaca (7A):</strong> Untuk x=[4,1,3,2] dan y=[10,30,20,40], tuliskan kedua vektor peringkat dan hitung korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ini membahas data tanpa nilai kembar pada kedua variabel.</p>
<h4>Keterkaitan</h4>
<p>Korelasi peringkat melengkapi pembahasan korelasi Pearson dan menjadi pembanding sebelum model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memasangkan peringkat berdasarkan urutan baris setelah salah satu variabel diurutkan.</p>
</details>
<details>
<summary><h3>B. Rumus pintas selisih kuadrat peringkat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penggunaan selisih kuadrat peringkat sebagai jalan hitung ringkas ketika tidak ada ikatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung korelasi Spearman melalui jumlah kuadrat selisih peringkat untuk data tanpa nilai kembar.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat peringkat berpasangan dalam urutan observasi awal sebelum menghitung selisih masing-masing pasangan.</li>
  <li>Kuadratkan setiap selisih agar penyimpangan positif dan negatif tidak saling meniadakan.</li>
  <li>Gunakan jumlah kuadrat selisih sebagai ringkasan ketidakcocokan susunan peringkat kedua variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peringkat tanpa ikatan, dengan $d_i=R_{Xi}-R_{Yi}$, rumus pintasnya ialah $r_s=1-\frac{6\sum_i d_i^2}{n(n^2-1)}$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung d_i untuk setiap observasi, jumlahkan kuadratnya, lalu substitusikan ke rumus pintas. Rumus tersebut berlaku langsung apabila kedua variabel tidak memiliki peringkat berikatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, setiap pasangan peringkat sama sehingga jumlah d_i^2=0 dan hasil rumus pintasnya rho_s=1,0000. <strong>Latihan pembaca (7B):</strong> Dua vektor peringkat tanpa ikatan memiliki n=5 dan jumlah d_i^2=4; hitung korelasi Spearman.</p>
<h4>Batas Cakupan</h4>
<p>Rumus pintas ini tidak menggantikan korelasi Pearson pada peringkat rata-rata ketika terdapat ikatan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ringkas ini memberi pemeriksaan tambahan terhadap korelasi peringkat sebelum hasil digunakan bersama model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menerapkan rumus pintas tanpa ikatan pada data yang memiliki nilai kembar.</p>
</details>
<details>
<summary><h3>C. Peringkat rata-rata untuk nilai kembar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa cara menangani nilai kembar dengan memberikan peringkat rata-rata kepada observasi terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk peringkat rata-rata dan menghitung korelasi Pearson atas kedua kolom peringkat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Identifikasi kelompok nilai sama sebelum menetapkan posisi peringkat pada data terurut.</li>
  <li>Berikan setiap anggota kelompok nilai sama rerata posisi yang seharusnya mereka tempati.</li>
  <li>Pertahankan pasangan observasi asli saat menggabungkan peringkat kedua variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika suatu kelompok menempati posisi $a$ sampai $b$, setiap anggotanya memperoleh peringkat rata-rata $R=(a+b)/2$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti setiap kelompok nilai kembar dengan rerata posisi peringkatnya, lalu hitung korelasi Pearson antara vektor peringkat. Perangkat lunak statistik umumnya menghitung Spearman dengan prosedur ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, korelasi Pearson atas peringkat rata-rata menghasilkan rho_s eksak=0,9756. <strong>Latihan pembaca (7C):</strong> Nilai [2,2,5,8,8,8] menempati urutan naik; tentukan peringkat rata-rata keenam pengamatan.</p>
<h4>Batas Cakupan</h4>
<p>Peringkat rata-rata menetapkan representasi ikatan, tetapi tidak menguraikan penyebab nilai kembar.</p>
<h4>Keterkaitan</h4>
<p>Pengolahan peringkat berikatan memperluas analisis asosiasi sebelum pembaca mempertimbangkan spesifikasi model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi anggota nilai kembar posisi berbeda, bukan rerata posisi yang ditempati.</p>
</details>
<details>
<summary><h3>D. Spearman eksak pada data berikatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan korelasi Spearman eksak berbasis peringkat rata-rata dengan rumus pintas pada data berikatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan hasil korelasi eksak pada peringkat dari pendekatan rumus pintas saat ikatan muncul.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Hitung korelasi Pearson pada peringkat rata-rata sebagai prosedur utama ketika ikatan muncul.</li>
  <li>Catat besar selisih hasil kedua prosedur agar dampak pendekatan mudah dinilai.</li>
  <li>Laporkan metode penghitungan bersama koefisien supaya pembaca mengetahui perlakuan terhadap ikatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada data berikatan, koefisien Spearman eksak dalam pengertian peringkat adalah $r_s=\operatorname{corr}(R_X,R_Y)$ dengan peringkat rata-rata (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk vektor peringkat rata-rata untuk kedua variabel dan hitung korelasi Pearson di antara keduanya. Jangan menganggap rumus pintas tanpa ikatan sebagai nilai eksak ketika terdapat ikatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset F memberikan rho_s eksak=0,9756 dan rumus pintas=0,9762, dengan jumlah d^2=2,00. <strong>Latihan pembaca (7D):</strong> Untuk data berikatan yang menghasilkan korelasi peringkat rata-rata 0,9120 dan rumus pintas 0,9200, hitung selisih absolutnya.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak membahas distribusi pengambilan sampel atau pengujian signifikansi eksak.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan metode koefisien penting sebelum hasil asosiasi peringkat dipakai sebagai konteks model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut hasil rumus pintas sebagai korelasi eksak tanpa memeriksa ikatan.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan silang arah peringkat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah arah peringkat, urutan pasangan, dan tanda koefisien konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendeteksi pembalikan urutan atau pasangan observasi yang keliru melalui pemeriksaan arah peringkat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan arah urutan kedua variabel untuk memahami tanda asosiasi peringkat yang diperoleh.</li>
  <li>Ulangi penghitungan setelah memastikan setiap pasangan berasal dari observasi yang sama.</li>
  <li>Gunakan pola monotonik sebagai pemeriksaan konseptual, bukan bukti hubungan sebab-akibat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien $r_s=\operatorname{corr}(R_X,R_Y)$ bertanda positif ketika peringkat cenderung bergerak searah dan negatif ketika berlawanan (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa arah pengodean dan pasangan data sebelum menghitung korelasi Pearson atas peringkat. Membalik seluruh peringkat satu variabel mengubah tanda koefisien, tetapi bukan besar absolutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, y=2^x meningkat searah dengan x, sehingga rho_s=1,0000 meskipun r=0,8504. <strong>Latihan pembaca (7E):</strong> Jika peringkat x=[1,2,3,4] dan peringkat y=[4,3,2,1], tentukan arah dan nilai korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan arah tidak menetapkan mekanisme atau hubungan kausal antara variabel.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini menghindarkan interpretasi arah yang keliru sebelum perbandingan dengan kemiringan model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan tanda koefisien tanpa memeriksa arah pengodean kedua variabel.</p>
</details>
<details>
<summary><h3>F. Diagnostik selisih Pearson vs Spearman</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan Pearson dan Spearman untuk mengenali pengaruh bentuk hubungan dan pencilan pada asosiasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan selisih koefisien sebagai petunjuk diagnostik tanpa menganggapnya sebagai uji formal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan koefisien pada pasangan data yang sama sebelum menilai bentuk asosiasinya.</li>
  <li>Periksa grafik sebar untuk menemukan kelengkungan atau pengamatan yang berpengaruh kuat.</li>
  <li>Tafsirkan perbedaan ukuran bersama konteks, skala pengukuran, dan pola observasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih diagnostik dapat ditulis sebagai $\Delta=|r-r_s|$, dengan $r$ korelasi Pearson dan $r_s$ korelasi Spearman (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kedua koefisien pada observasi yang sama, lalu evaluasi besar |r-r_s| bersama grafik sebar. Selisih tersebut merupakan petunjuk deskriptif, bukan ambang keputusan universal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, r=0,0000 dan rho_s=0,0000; pada Dataset D, pencilan mengubah r dari 0,9971 menjadi -0,2537, sedangkan rho_s berubah dari 1,0000 menjadi 0,3333. <strong>Latihan pembaca (7F):</strong> Untuk r=0,72 dan rho_s=0,90, hitung selisih absolut serta sebutkan satu pemeriksaan grafik yang relevan.</p>
<h4>Batas Cakupan</h4>
<p>Selisih Pearson dan Spearman sendiri tidak membuktikan adanya pencilan maupun ketidaklinieran.</p>
<h4>Keterkaitan</h4>
<p>Diagnosis perbedaan ukuran asosiasi membantu menilai kecocokan sebelum membangun model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa selisih koefisien saja membuktikan pencilan atau hubungan tidak linier.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Korelasi pada Data Berperingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan korelasi berperingkat untuk menilai hubungan ordinal, menangani peringkat kembar, dan menyajikan hasil secara tepat.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai korelasi pada data berperingkat.</p>
<details>
<summary><h3>A. Evaluasi kesepakatan dua juri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa hubungan peringkat penilaian dua juri dan membedakannya dari kesepakatan mutlak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung korelasi peringkat dua juri serta menjelaskan keterbatasannya sebagai ukuran kesepakatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Susun pasangan objek yang dinilai kedua juri dengan identitas objek yang konsisten.</li>
  <li>Periksa apakah skor lebih tinggi memiliki arti penilaian yang searah bagi kedua juri.</li>
  <li>Lengkapi korelasi dengan pemeriksaan selisih skor ketika kesepakatan mutlak menjadi kepentingan utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua vektor peringkat tanpa ties, korelasi Spearman dapat ditulis $\rho_s=\operatorname{cor}(R_X,R_Y)$, dengan $R_X$ dan $R_Y$ sebagai peringkat masing-masing juri (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan skor setiap juri secara terpisah, lalu hitung korelasi Pearson atas kedua vektor peringkat. Untuk peringkat tanpa ties, rumus operasionalnya ialah $\rho_s=1-\frac{6\sum d_i^2}{n(n^2-1)}$, dengan $d_i$ selisih peringkat objek ke-$i$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua juri memberi peringkat objek A, B, C, D berturut-turut 1, 2, 3, 4 dan 1, 2, 3, 4; semua $d_i=0$, sehingga $\rho_s=1$. <strong>Latihan pembaca (8A):</strong> Dua juri memberi peringkat lima naskah sebagai (1, 2, 3, 4, 5) dan (2, 1, 3, 5, 4); hitung $\sum d_i^2$ dan $\rho_s$.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi peringkat menunjukkan keselarasan urutan, bukan kesamaan skor atau kesepakatan mutlak.</p>
<h4>Keterkaitan</h4>
<p>Jika penilaian juri dipakai untuk memprediksi skor kontinu, pembahasan dapat dilanjutkan ke model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut korelasi peringkat tinggi sebagai bukti bahwa kedua juri memberi skor yang sama.</p>
</details>
<details>
<summary><h3>B. Survei skala Likert dan asumsi jarak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana korelasi peringkat digunakan pada respons Likert yang bersifat ordinal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih korelasi peringkat ketika urutan respons lebih dapat dipertanggungjawabkan daripada jarak antarkategori.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pertahankan urutan kategori sesuai rancangan instrumen sebelum mengubah respons menjadi peringkat.</li>
  <li>Periksa distribusi kategori untuk mengenali konsentrasi respons pada pilihan tertentu.</li>
  <li>Bandingkan kesimpulan ordinal dengan analisis numerik hanya jika pengkodean jaraknya beralasan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $X$ dan $Y$ adalah respons ordinal, $\rho_s=\operatorname{cor}(R_X,R_Y)$ mengukur asosiasi antara peringkat respons keduanya (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berikan peringkat pada respons untuk setiap variabel, gunakan peringkat rata-rata bagi respons yang sama, lalu hitung korelasi Pearson antara peringkat tersebut. Pengkodean kategori 1 sampai 5 tidak dengan sendirinya membuktikan jarak kategori setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk lima responden dengan respons X=(1, 2, 3, 4, 5) dan Y=(1, 2, 3, 4, 5), kedua urutan identik dan $\rho_s=1$. <strong>Latihan pembaca (8B):</strong> Untuk respons X=(1, 2, 2, 4) dan Y=(2, 3, 1, 4), tentukan peringkat rata-rata kategori kembar dan hitung korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi peringkat tidak menentukan apakah jarak psikologis antarkategori Likert sama.</p>
<h4>Keterkaitan</h4>
<p>Ketika skor gabungan Likert dipakai sebagai prediktor numerik, pertimbangan pengkodeannya dapat dibandingkan dengan regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap kode kategori Likert sebagai pengukuran berjarak sama tanpa menilai dasar substantifnya.</p>
</details>
<details>
<summary><h3>C. Dampak nilai kembar dominan pada variansi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelaah konsekuensi banyak nilai kembar terhadap variasi peringkat dan korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali kondisi ketika banyak ties membatasi informasi urutan yang tersedia.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Hitung frekuensi tiap nilai sebelum menafsirkan sebaran peringkat variabel.</li>
  <li>Catat banyaknya pasangan objek yang tidak dapat dibedakan oleh instrumen.</li>
  <li>Bandingkan korelasi dengan pemeriksaan variasi peringkat pada kedua variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai kembar yang menempati posisi peringkat berurutan, peringkat rata-ratanya ialah $\bar R=(r_1+\cdots+r_m)/m$, dengan $m$ banyaknya nilai kembar (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti setiap kelompok nilai sama dengan peringkat rata-rata posisi yang ditempatinya, lalu hitung korelasi Pearson pada peringkat tersebut. Jika semua pengamatan pada suatu variabel bernilai sama, variansi peringkatnya nol dan korelasinya tidak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, $n=8$ dan $\sum d^2=2{,}00$; korelasi Pearson atas peringkat rata-rata adalah 0,9756, sedangkan rumus pintas menghasilkan 0,9762. <strong>Latihan pembaca (8C):</strong> Untuk data U=(2, 2, 2, 5, 7) dan V=(1, 3, 2, 5, 4), tentukan peringkat rata-rata U dan hitung korelasi peringkat.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini tidak menetapkan satu ambang universal untuk menyatakan ties terlalu dominan.</p>
<h4>Keterkaitan</h4>
<p>Keterbatasan variasi akibat ties juga perlu diperhatikan sebelum menggunakan skor sebagai respons pada regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai rumus pintas tanpa ties pada data yang memiliki banyak peringkat kembar.</p>
</details>
<details>
<summary><h3>D. Urutan terbalik dan indeks kinerja</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa penyelarasan arah peringkat ketika nilai besar justru menandakan kinerja lebih buruk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membalik urutan indeks secara konsisten sebelum membandingkannya dengan ukuran kinerja lain.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tentukan arti substantif nilai tinggi untuk setiap indeks sebelum menggabungkan peringkat.</li>
  <li>Dokumentasikan arah pengurutan agar pembaca dapat menelusuri transformasi indeks.</li>
  <li>Pastikan pembalikan diterapkan pada seluruh pengamatan dengan aturan yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk indeks dengan $n$ pengamatan, pembalikan peringkat dapat dinyatakan $R_i^{*}=n+1-R_i$, sehingga urutan tertinggi menjadi terendah (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan indeks yang arahnya berlawanan dalam urutan menurun, atau ubah peringkat yang sudah ada memakai $R_i^{*}=n+1-R_i$. Hitung korelasi setelah arah kedua variabel diselaraskan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ada enam unit dan sebuah unit semula berperingkat 1 pada indeks yang nilainya tinggi berarti buruk, peringkat baliknya ialah $6+1-1=6$. <strong>Latihan pembaca (8D):</strong> Sebuah indeks risiko memiliki peringkat (1, 2, 3, 4) dan indeks kinerja peringkat (4, 3, 2, 1); balik peringkat risiko dan tentukan korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Pembalikan urutan mengubah arah interpretasi, tetapi tidak memperbaiki mutu atau validitas indeks.</p>
<h4>Keterkaitan</h4>
<p>Setelah arah indeks diselaraskan, hubungan dengan hasil kontinu dapat dianalisis lebih lanjut melalui regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membandingkan peringkat berlawanan arah lalu menafsirkan korelasi negatif sebagai kegagalan kinerja.</p>
</details>
<details>
<summary><h3>E. Pelaporan bersih korelasi berperingkat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pelaporan korelasi berperingkat yang transparan tentang sampel, metode, dan batas interpretasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun laporan ringkas yang menyebut koefisien, jumlah pengamatan, serta konteks analisis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Sebutkan koefisien yang digunakan dan jumlah pasangan pengamatan yang dianalisis.</li>
  <li>Jelaskan penanganan ties jika peringkat rata-rata digunakan dalam perhitungan.</li>
  <li>Pisahkan kekuatan asosiasi dari klaim sebab akibat dalam narasi hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien korelasi peringkat sampel dilaporkan sebagai $r_s=\operatorname{cor}(R_X,R_Y)$ beserta jumlah pasangan valid $n$ (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk laporan minimal: “Korelasi Spearman antara X dan Y adalah $r_s=...$, dengan $n=...$ pasangan valid.” Tambahkan metode penanganan ties dan ukuran ketidakpastian jika tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, laporan ringkasnya: “Korelasi Spearman antara x dan y adalah $r_s=1{,}0000$ dengan $n=8$; korelasi Pearson pada data yang sama adalah 0,8504.” <strong>Latihan pembaca (8E):</strong> Tuliskan satu kalimat laporan untuk hasil dengan $r_s=0{,}82$, $n=15$, dan peringkat rata-rata pada ties.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien dan jumlah sampel saja tidak mencakup seluruh informasi tentang desain, kualitas pengukuran, atau ketidakpastian.</p>
<h4>Keterkaitan</h4>
<p>Pelaporan asosiasi berperingkat dapat menjadi pendamping deskripsi sebelum pembaca mempelajari pemodelan regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melaporkan $r_s$ tanpa jumlah pengamatan atau tanpa menjelaskan bahwa hasilnya bukan bukti kausal.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Uji Keberartian Korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pengujian hipotesis korelasi, makna signifikansi, selang kepercayaan, dan pendekatan untuk peringkat.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai uji keberartian korelasi.</p>
<details>
<summary><h3>A. Hipotesis nol tanpa korelasi populasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa arti hipotesis nol dan alternatif dalam pengujian korelasi populasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan hipotesis korelasi dua arah atau satu arah sesuai pertanyaan penelitian.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Rumusan hipotesis harus ditentukan sebelum statistik sampel diperiksa agar keputusan tidak diarahkan hasil.</li>
  <li>Arah alternatif satu sisi memerlukan alasan substantif yang dinyatakan sebelum analisis dilakukan.</li>
  <li>Penolakan hipotesis nol menunjukkan bukti statistik, bukan kepastian hubungan kausal antara variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter korelasi populasi dinotasikan $\rho$, sehingga hipotesis nol tanpa korelasi linear ditulis $H_0:\rho=0$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengujian dua sisi, tetapkan $H_0:\rho=0$ dan $H_1:\rho\ne 0$ sebelum menghitung statistik uji. Pilih taraf signifikansi $\alpha$, misalnya $0{,}05$, lalu bandingkan nilai p dengan taraf tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, dengan $n=10$ dan $r=0{,}9947$, pengujian dua sisi membandingkan $H_0:\rho=0$ dengan $H_1:\rho\ne0$. <strong>Latihan pembaca (9A):</strong> Tuliskan hipotesis nol dan alternatif dua sisi untuk sampel 18 pasangan dengan pertanyaan apakah korelasi populasi berbeda dari nol.</p>
<h4>Batas Cakupan</h4>
<p>Hipotesis korelasi nol ini hanya menguji hubungan linear populasi, bukan seluruh bentuk ketergantungan.</p>
<h4>Keterkaitan</h4>
<p>Pengujian korelasi dapat melengkapi pembahasan estimasi kemiringan dalam model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan korelasi populasi tepat nol hanya karena uji gagal menolak hipotesis nol.</p>
</details>
<details>
<summary><h3>B. Statistik uji t untuk korelasi Pearson</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih perhitungan statistik t Pearson dan pembacaan derajat bebasnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung statistik uji t untuk menguji korelasi Pearson pada asumsi yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Derajat bebas uji mengikuti ukuran sampel setelah dua parameter dipakai dalam penghitungan.</li>
  <li>Besarnya statistik uji bergantung pada korelasi sampel dan banyaknya pasangan pengamatan.</li>
  <li>Nilai p diperoleh dari distribusi t dengan derajat bebas yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk korelasi sampel $r$ dari $n$ pasangan, statistik uji adalah $t=r\sqrt{(n-2)/(1-r^2)}$ dengan derajat bebas $n-2$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $t=r\sqrt{(n-2)/(1-r^2)}$, lalu gunakan distribusi t dengan $n-2$ derajat bebas. Untuk uji dua sisi, nilai p adalah dua kali peluang ekor atas pada $|t|$ (dengan syarat domain $n \ge 3$ dan $|r| \neq 1$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memberikan $r=0{,}9947$, $n=10$, dan hasil terverifikasi $t=27{,}4589$ dengan $8$ derajat bebas. <strong>Latihan pembaca (9B):</strong> Untuk $n=15$ dan $r=0{,}52$, hitung statistik t serta derajat bebas pengujiannya.</p>
<h4>Batas Cakupan</h4>
<p>Uji t Pearson standar memerlukan asumsi model yang memadai, termasuk pasangan pengamatan independen dan kondisi distribusi yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Statistik uji korelasi terhubung dengan uji kemiringan dalam model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai $n-1$ sebagai derajat bebas, padahal uji ini menggunakan $n-2$.</p>
</details>
<details>
<summary><h3>C. Sampel besar membuat r kecil signifikan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana ukuran sampel memengaruhi signifikansi korelasi yang besarnya terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan signifikansi statistik dari kekuatan hubungan dan kepentingan praktis.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Ketidakpastian estimasi biasanya menyusut ketika jumlah pasangan independen bertambah.</li>
  <li>Korelasi kecil dapat menghasilkan nilai p rendah apabila informasi sampel cukup banyak.</li>
  <li>Penilaian substantif perlu mempertimbangkan konteks pengukuran selain keputusan uji statistik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Signifikansi statistik pada taraf $\alpha$ berarti nilai p tidak melebihi $\alpha$ untuk hipotesis yang diuji (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebagai ilustrasi, untuk $r=0{,}10$ dan $n=1000$, statistiknya $t=0{,}10\sqrt{998/(1-0{,}01)}\approx3{,}18$ dengan $998$ derajat bebas. Nilai tersebut memberikan nilai p dua sisi sekitar $0{,}0015$, meskipun korelasinya kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada contoh $r=0{,}10$ dan $n=1000$, hasil signifikan tidak mengubah besarnya korelasi menjadi kuat. <strong>Latihan pembaca (9C):</strong> Bandingkan statistik t untuk $r=0{,}08$ pada $n=100$ dan $n=1600$, lalu jelaskan pengaruh ukuran sampel.</p>
<h4>Batas Cakupan</h4>
<p>Ilustrasi ini tidak menetapkan ambang universal untuk menyebut korelasi kecil atau penting secara praktis.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan antara signifikansi dan besaran efek juga penting saat menafsirkan koefisien regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan nilai p kecil dengan hubungan yang besar atau bermanfaat secara praktis.</p>
</details>
<details>
<summary><h3>D. Transformasi Fisher z untuk selang kepercayaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa penggunaan transformasi Fisher untuk membentuk selang kepercayaan korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung selang kepercayaan korelasi melalui skala Fisher dan transformasi balik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Transformasi mengubah skala korelasi terbatas menjadi skala yang lebih sesuai bagi pendekatan normal.</li>
  <li>Galat baku transformasi bergantung pada ukuran sampel, bukan langsung pada nilai korelasi.</li>
  <li>Batas selang pada skala transformasi perlu dikembalikan ke skala korelasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi Fisher untuk korelasi sampel adalah $z_r=\frac{1}{2}\ln\left(\frac{1+r}{1-r}\right)$ dengan galat baku pendekatan $1/\sqrt{n-3}$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $z_r$ dan $SE_z=1/\sqrt{n-3}$, lalu bentuk $z_r\pm1{,}96SE_z$ untuk selang 95 persen. Terapkan transformasi balik $r=\tanh(z)$ pada kedua batas (dengan syarat domain $n \ge 4$ dan $|r| \neq 1$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, selang kepercayaan 95 persen Fisher yang terverifikasi ialah $[0{,}9770;\ 0{,}9988]$ bagi $r=0{,}9947$. <strong>Latihan pembaca (9D):</strong> Untuk $r=0{,}60$ dan $n=30$, hitung selang kepercayaan 95 persen menggunakan transformasi Fisher.</p>
<h4>Batas Cakupan</h4>
<p>Selang Fisher merupakan pendekatan yang memerlukan ukuran sampel dan kondisi pengambilan sampel yang memadai.</p>
<h4>Keterkaitan</h4>
<p>Selang korelasi dapat dipertimbangkan bersama selang parameter dalam model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melaporkan batas pada skala Fisher seolah-olah batas tersebut masih berupa korelasi.</p>
</details>
<details>
<summary><h3>E. Uji signifikansi pendekatan untuk Spearman</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pendekatan pengujian signifikansi korelasi peringkat Spearman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan pendekatan t untuk menilai korelasi Spearman secara hati-hati.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Peringkat mengubah nilai pengamatan menjadi urutan yang dapat dianalisis sebagai pasangan.</li>
  <li>Pendekatan distribusi t tidak selalu akurat untuk sampel kecil atau banyak ikatan.</li>
  <li>Metode permutasi atau tabel khusus dapat dipertimbangkan ketika pendekatan asimtotik meragukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Spearman $\rho_s$ adalah korelasi Pearson yang dihitung pada peringkat pasangan pengamatan (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebagai pendekatan, hitung $t_s=\rho_s\sqrt{(n-2)/(1-\rho_s^2)}$ dan gunakan $n-2$ derajat bebas. Rumus ini memerlukan penafsiran hati-hati, khususnya ketika sampel kecil atau terdapat banyak peringkat berikatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk ilustrasi $n=12$ dan $\rho_s=0{,}75$, pendekatan menghasilkan $t_s=0{,}75\sqrt{10/0{,}4375}\approx3{,}59$ dengan $10$ derajat bebas. <strong>Latihan pembaca (9E):</strong> Untuk $n=20$ dan $\rho_s=0{,}40$, hitung statistik pendekatan t dan derajat bebasnya.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan ini bukan pengganti uji eksak ketika ukuran sampel kecil atau peringkat berikatan kuat.</p>
<h4>Keterkaitan</h4>
<p>Korelasi peringkat dapat dibandingkan dengan pemodelan hubungan dalam regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menerapkan rumus pintas tanpa memperhatikan ikatan peringkat dan keterbatasan pendekatan sampel.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Korelasi Bukan Sebab Akibat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan asosiasi statistik dari klaim sebab akibat dengan menelaah perancu, kausalitas terbalik, pencarian massal, tren, seleksi, dan desain penelitian.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai korelasi bukan sebab akibat.</p>
<details>
<summary><h3>A. Variabel perancu yang tersembunyi</h3></summary>
<p><strong>Catatan:</strong> Pembaca menelaah bagaimana variabel ketiga dapat menghasilkan atau mengubah asosiasi antara jam belajar dan nilai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun penjelasan alternatif atas korelasi dengan mengidentifikasi variabel yang berkaitan dengan paparan dan hasil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Diagram kausal membantu memetakan jalur dari perancu menuju paparan dan hasil.</li>
  <li>Perbedaan latar belakang siswa dapat memengaruhi waktu belajar sekaligus capaian ujian.</li>
  <li>Penyesuaian statistik perlu didasarkan pada alasan substantif, bukan sekadar perubahan koefisien.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel $Z$ menjadi perancu potensial ketika berkaitan dengan paparan $X$ dan hasil $Y$ melalui jalur yang bukan akibat $X$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambarkan panah $Z\to X$ dan $Z\to Y$, lalu bandingkan asosiasi $X$ dengan $Y$ sebelum dan sesudah pengendalian $Z$. Penyesuaian tidak membuktikan sebab akibat apabila perancu penting masih tidak terukur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, $r=0{,}9947$ untuk jam belajar dan nilai; dukungan keluarga yang meningkatkan keduanya dapat menjadi penjelasan alternatif. <strong>Latihan pembaca (10A):</strong> Sebuah kelas mencatat $r=0{,}82$ antara waktu belajar dan nilai; sebutkan satu variabel perancu yang mungkin dan dua jalur pengaruhnya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak dapat memastikan bahwa semua perancu telah diukur atau dikendalikan.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan ini mendasari interpretasi koefisien pada model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut variabel sebagai perancu hanya karena korelasinya dengan hasil.</p>
</details>
<details>
<summary><h3>B. Arah kausalitas terbalik</h3></summary>
<p><strong>Catatan:</strong> Pembaca membedakan kemungkinan bahwa hasil memengaruhi paparan dari dugaan bahwa paparan menyebabkan hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengajukan arah sebab akibat alternatif ketika data hanya mencatat variabel secara bersamaan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Urutan waktu pengukuran diperlukan untuk menilai apakah paparan mendahului perubahan hasil.</li>
  <li>Kepuasan kerja dapat meningkatkan produktivitas, tetapi produktivitas juga dapat meningkatkan kepuasan.</li>
  <li>Pengukuran berulang membantu memeriksa perubahan arah hubungan sepanjang periode pengamatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kausalitas terbalik terjadi ketika dugaan hasil $Y$ memengaruhi paparan $X$, bukan hanya $X$ memengaruhi $Y$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan model temporal $Y_{t+1}=f(X_t)$ dengan $X_{t+1}=g(Y_t)$ menggunakan pengukuran berurutan. Hubungan silang waktu tetap bukan bukti kausal tanpa asumsi tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Korelasi $r=0{,}9987$ pada Dataset E menunjukkan iklan dan penjualan bergerak bersama, tetapi penjualan tinggi juga mungkin mendorong anggaran iklan. <strong>Latihan pembaca (10B):</strong> Data 12 minggu menunjukkan korelasi $0{,}76$ antara latihan dan kebugaran; tuliskan dua arah sebab akibat yang mungkin.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi silang waktu tidak dengan sendirinya menetapkan arah kausalitas.</p>
<h4>Keterkaitan</h4>
<p>Urutan waktu melengkapi interpretasi koefisien regresi linier yang dibahas dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap variabel yang dicatat lebih dahulu pasti menjadi penyebab.</p>
</details>
<details>
<summary><h3>C. Korelasi kebetulan pada pencarian massal</h3></summary>
<p><strong>Catatan:</strong> Pembaca menghitung risiko temuan semu ketika banyak pasangan variabel diuji sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa korelasi signifikan yang ditemukan melalui pencarian luas memerlukan verifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Banyak pengujian meningkatkan peluang setidaknya satu hasil tampak signifikan secara kebetulan.</li>
  <li>Pemilihan pasangan variabel setelah melihat data membuat nilai signifikansi nominal terlalu optimistis.</li>
  <li>Koreksi pengujian berganda dan validasi pada data baru mengurangi risiko klaim berlebihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $m$ pengujian independen dengan taraf $\alpha$, peluang sedikitnya satu positif palsu adalah $1-(1-\alpha)^m$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung peluang keluarga sebagai $1-(1-\alpha)^m$ ketika pengujian dianggap independen. Untuk kendali Bonferroni, gunakan ambang per uji $\alpha/m$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $m=100$ dan $\alpha=0{,}05$, peluang sedikitnya satu positif palsu adalah $1-0{,}95^{100}\approx0{,}9941$. <strong>Latihan pembaca (10C):</strong> Jika 40 pasangan diuji pada $\alpha=0{,}01$, hitung peluang setidaknya satu positif palsu dengan asumsi independensi.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan peluang keluarga sederhana tersebut mengasumsikan pengujian independen.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan model setelah pencarian data juga memengaruhi inferensi regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melaporkan korelasi paling kuat tanpa mengungkap jumlah pasangan yang telah dicoba.</p>
</details>
<details>
<summary><h3>D. Korelasi palsu pada deret waktu bertren</h3></summary>
<p><strong>Catatan:</strong> Pembaca memeriksa apakah tren waktu bersama menjelaskan korelasi dua deret yang tidak berkaitan secara substantif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali asosiasi yang muncul karena kedua variabel berubah searah terhadap waktu.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tren naik bersama dapat menghasilkan korelasi tinggi meskipun mekanisme hubungan langsung tidak ada.</li>
  <li>Plot terhadap waktu memperlihatkan perubahan bertahap yang tersembunyi dalam ringkasan korelasi.</li>
  <li>Analisis selisih atau pemodelan tren dapat menguji kestabilan asosiasi setelah komponen waktu dipisahkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi semu pada deret waktu muncul ketika dua variabel berkorelasi akibat tren bersama, bukan hubungan substantif langsung (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Plotkan $X_t$ dan $Y_t$ terhadap waktu, lalu hitung korelasi antara selisih berturutan $\Delta X_t$ dan $\Delta Y_t$. Bandingkan hasilnya dengan korelasi pada nilai asli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $t=1,2,3,4$, deret $X=(1,2,3,4)$ dan $Y=(2,4,6,8)$ memiliki $r=1$ karena tren linear bersama. <strong>Latihan pembaca (10D):</strong> Dua deret tahunan sama-sama naik selama 8 tahun dan memiliki $r=0{,}91$; sebutkan dua pemeriksaan untuk menilai peran tren.</p>
<h4>Batas Cakupan</h4>
<p>Pemisahan tren tidak otomatis menghilangkan seluruh ketergantungan temporal.</p>
<h4>Keterkaitan</h4>
<p>Pemodelan tren dan residu berkaitan dengan perluasan regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan korelasi nilai asli tanpa memeriksa pola waktu.</p>
</details>
<details>
<summary><h3>E. Bias seleksi sampel dan efek Berkson</h3></summary>
<p><strong>Catatan:</strong> Pembaca menilai bagaimana pembatasan sampel pada suatu kelompok terpilih dapat menciptakan asosiasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan efek Berkson sebagai akibat seleksi pada variabel yang dipengaruhi beberapa faktor.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Seleksi berdasarkan rawat inap dapat menghubungkan penyakit yang tidak berkaitan pada populasi umum.</li>
  <li>Status terpilih dapat bertindak sebagai kolider antara dua penyebab masuknya seseorang ke sampel.</li>
  <li>Membandingkan sampel terpilih dengan kerangka populasi membantu mengungkap perubahan pola asosiasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efek Berkson adalah asosiasi yang timbul atau berubah ketika analisis mengondisikan sampel pada variabel seleksi yang dipengaruhi beberapa faktor (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan peluang bersama $P(A,B\mid S=1)$ dengan peluang populasi $P(A,B)$, dengan $S$ menandai seleksi. Perbedaan keduanya dapat menunjukkan distorsi akibat pengondisian pada sampel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di populasi 100 orang, 20 memiliki penyakit A dan 20 memiliki penyakit B; sampel rumah sakit yang memilih pasien dengan A atau B dapat membuat kedua penyakit tampak berasosiasi negatif. <strong>Latihan pembaca (10E):</strong> Dari 200 pelamar, 50 diterima berdasarkan nilai tes atau pengalaman; jelaskan bagaimana analisis penerima saja dapat mengubah hubungan keduanya.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan tersebut tidak mengukur besar bias tanpa informasi proses seleksi.</p>
<h4>Keterkaitan</h4>
<p>Seleksi sampel dapat mengubah koefisien regresi linier yang ditafsirkan pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap sampel besar otomatis menghilangkan bias akibat seleksi.</p>
</details>
<details>
<summary><h3>F. Peran eksperimen vs studi observasional</h3></summary>
<p><strong>Catatan:</strong> Pembaca membandingkan kekuatan desain eksperimen dan observasional untuk mendukung penafsiran kausal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana pengacakan memperkuat, tetapi tidak menjamin, interpretasi sebab akibat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pengacakan perlakuan membantu menyeimbangkan faktor perancu yang terukur maupun tidak terukur.</li>
  <li>Studi observasional memerlukan asumsi dan strategi pengendalian untuk menangani perbedaan awal antarkelompok.</li>
  <li>Kepatuhan peserta dan kehilangan tindak lanjut dapat mengurangi manfaat pengacakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Eksperimen teracak menetapkan perlakuan secara acak sehingga perbandingan hasil berpotensi mengestimasi efek kausal (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih rerata hasil, $\bar{Y}_{T}-\bar{Y}_{C}$, antara kelompok perlakuan dan kontrol yang ditetapkan secara acak. Laporkan pula ukuran sampel, ketidakpastian, dan penyimpangan dari protokol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam eksperimen, kelompok perlakuan berisi 30 peserta dengan rerata hasil 18, sedangkan kontrol 30 peserta dengan rerata 14; selisihnya 4 poin. <strong>Latihan pembaca (10F):</strong> Sebuah uji acak memberi rerata 72 pada 25 peserta perlakuan dan 68 pada 25 kontrol; hitung selisih rerata dan sebutkan satu ancaman pelaksanaan.</p>
<h4>Batas Cakupan</h4>
<p>Eksperimen teracak tetap tidak menjamin generalisasi hasil ke populasi lain.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan rerata dan penyesuaian kovariat menghubungkan desain penelitian dengan regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap hasil eksperimen selalu berlaku di luar populasi dan kondisi penelitian.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Tabel Pilihan Ukuran Korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara memilih ukuran korelasi berdasarkan skala pengukuran, bentuk hubungan, pencilan, dan tujuan analisis.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai tabel pilihan ukuran korelasi.</p>
<details>
<summary><h3>A. Pohon keputusan berdasarkan skala dan pola</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa skala variabel, pola hubungan, ikatan peringkat, dan pengaruh pencilan sebelum memilih koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri pilihan ukuran korelasi secara teratur dari karakteristik data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat skala kedua variabel dan tentukan apakah kategori memiliki urutan bermakna.</li>
  <li>Periksa diagram pencar untuk mengenali kelengkungan, kelompok terpisah, dan nilai berpengaruh.</li>
  <li>Tentukan apakah pertanyaan analisis menyangkut perubahan linear atau keterurutan monotonik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi sampel Pearson dan Spearman masing-masing dinotasikan $r$ dan $\rho_s$, dengan pilihan bergantung pada karakteristik data (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun keputusan berurutan: periksa skala, diagram pencar, pencilan, lalu tujuan analisis. Pilih Pearson untuk hubungan linear kuantitatif atau Spearman untuk keterurutan monotonik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, seluruh pasangan meningkat berurutan, sehingga $r=0{,}9947$ dan $\rho_s=1{,}0000$. <strong>Latihan pembaca (11A):</strong> Untuk pasangan (1, 3), (2, 5), (3, 7), (4, 9), tentukan pola dan ukuran yang sesuai.</p>
<h4>Batas Cakupan</h4>
<p>Pohon keputusan ini tidak menggantikan pemeriksaan asumsi dan konteks substantif penelitian.</p>
<h4>Keterkaitan</h4>
<p>Pilihan korelasi menjadi masukan diagnostik, tetapi tidak menggantikan pembahasan model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memilih koefisien hanya karena nilainya paling besar mengabaikan skala dan bentuk hubungan.</p>
</details>
<details>
<summary><h3>B. Kapan Pearson mutlak lebih unggul</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pengenalan situasi ketika sasaran analisis adalah kekuatan hubungan linear pada variabel kuantitatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan alasan memilih Pearson ketika hubungan linear menjadi sasaran substantif.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan perubahan rata-rata respons dengan perubahan prediktor sepanjang rentang pengamatan.</li>
  <li>Periksa apakah penyimpangan dari garis lurus tampak kecil dan tidak berpola.</li>
  <li>Tinjau pengaruh titik ekstrem terhadap kovariansi sebelum menyimpulkan kekuatan hubungan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Pearson mengukur asosiasi linear melalui kovariansi terstandar, yaitu $r=\frac{\operatorname{cov}(X,Y)}{s_Xs_Y}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $r=\frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum (x_i-\bar{x})^2\sum (y_i-\bar{y})^2}}$. Gunakan ukuran ini untuk merangkum kekuatan dan arah pola linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E menghasilkan $r=0{,}9987$ dan $R^2=0{,}9973$, menunjukkan hubungan linear sampel yang sangat kuat. <strong>Latihan pembaca (11B):</strong> Data (2, 5), (4, 9), (6, 13), (8, 17) mengikuti garis lurus; jelaskan alasan memilih Pearson.</p>
<h4>Batas Cakupan</h4>
<p>Keunggulan Pearson berlaku untuk sasaran linear dan tidak menjamin hubungan sebab akibat.</p>
<h4>Keterkaitan</h4>
<p>Koefisien Pearson berkaitan dengan evaluasi asosiasi linear yang juga dibahas melalui model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai Pearson tinggi membuktikan bahwa perubahan prediktor menyebabkan perubahan respons.</p>
</details>
<details>
<summary><h3>C. Kapan Spearman wajib menggantikan Pearson</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa data berperingkat atau pola monotonik yang tidak mengikuti garis lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih Spearman ketika informasi urutan lebih layak dianalisis daripada jarak numerik.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan urutan pengamatan tetap bermakna meskipun jarak antarnilai sulit ditafsirkan.</li>
  <li>Identifikasi pola yang terus naik atau turun tanpa menuntut kelurusan.</li>
  <li>Periksa ikatan peringkat dan gunakan prosedur peringkat rata-rata bila diperlukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Spearman adalah korelasi Pearson atas peringkat pengamatan, dinotasikan $\rho_s=\operatorname{cor}(R_X,R_Y)$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti nilai setiap variabel dengan peringkatnya, lalu hitung korelasi Pearson atas kedua deret peringkat. Jika terdapat ikatan, berikan peringkat rata-rata dan hitung korelasi peringkat secara langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, hubungan eksponensial menghasilkan $r=0{,}8504$, sedangkan $\rho_s=1{,}0000$ karena urutannya sempurna. <strong>Latihan pembaca (11C):</strong> Untuk x=[1, 2, 3, 4] dan y=[2, 5, 11, 23], tentukan apakah sasaran urutan mendukung Spearman.</p>
<h4>Batas Cakupan</h4>
<p>Spearman merangkum keterurutan monotonik dan tidak mengukur kelurusan pada skala asli.</p>
<h4>Keterkaitan</h4>
<p>Peringkat dapat melengkapi eksplorasi sebelum penentuan bentuk model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus pintas tanpa penyesuaian ketika data mengandung nilai berperingkat sama.</p>
</details>
<details>
<summary><h3>D. Kapan tidak menggunakan keduanya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih identifikasi keadaan ketika Pearson dan Spearman tidak menjawab pertanyaan analisis secara memadai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengusulkan pendekatan alternatif saat struktur data atau sasaran penelitian tidak sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Kenali pola melingkar yang membuat nilai ekstrem berdekatan secara substantif.</li>
  <li>Pisahkan kelompok campuran sebelum merangkum asosiasi gabungan yang menyesatkan.</li>
  <li>Tinjau data kategoris nominal ketika urutan numerik tidak memiliki makna.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Asosiasi tidak terdefinisi apabila salah satu variabel konstan, sebab simpangan bakunya nol, yaitu $s_Xs_Y=0$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $s_X=0$ atau $s_Y=0$, jangan hitung $r$ karena penyebutnya nol. Untuk pola melingkar atau kategori nominal, pilih metode yang sesuai dengan struktur data dan pertanyaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika delapan nilai X semuanya 4, maka $s_X=0$ dan korelasi Pearson tidak terdefinisi. <strong>Latihan pembaca (11D):</strong> Variabel jenis kendaraan berkategori mobil, bus, dan sepeda tanpa urutan; tentukan mengapa kedua koefisien tidak sesuai.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menandai ketidaksesuaian, bukan menguraikan seluruh metode alternatif.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan metode alternatif membantu menghindari pemaksaan model regresi linier yang tidak sesuai dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memberi kode angka pada kategori nominal lalu menafsirkannya sebagai urutan kuantitatif.</p>
</details>
<details>
<summary><h3>E. Ringkasan matriks keputusan lintas skenario</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pilihan koefisien berdasarkan skala, pola, pencilan, dan keberadaan ikatan peringkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan matriks keputusan pada skenario baru dan menyebutkan alasan pilihannya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Cocokkan tujuan linear dengan skala kuantitatif dan bentuk diagram pencar.</li>
  <li>Utamakan peringkat untuk respons ordinal atau pola monotonik melengkung.</li>
  <li>Catat pencilan dan ikatan sebelum menafsirkan koefisien terpilih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks keputusan memetakan kondisi data $S$ dan pola $P$ ke ukuran korelasi yang sesuai, $g(S,P)$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan kondisi: data kuantitatif dengan pola linear mendukung Pearson; data berurutan dengan pola monotonik mendukung Spearman. Jika keduanya tidak mewakili sasaran atau struktur data, jangan gunakan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset F memiliki $\rho_s=0{,}9756$ dari peringkat rata-rata, sedangkan rumus pintas memberi 0{,}9762. <strong>Latihan pembaca (11E):</strong> Pilih ukuran untuk data peringkat kepuasan [1, 2, 3, 4] dan lama tunggu [18, 12, 7, 3] menit.</p>
<h4>Batas Cakupan</h4>
<p>Matriks merangkum pilihan umum dan tidak menetapkan satu ukuran untuk semua tujuan.</p>
<h4>Keterkaitan</h4>
<p>Ringkasan pilihan ini dapat membantu menilai asosiasi sebelum membangun model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan ikatan peringkat sehingga hasil perhitungan Spearman tidak sesuai dengan prosedur yang digunakan.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan Umum Korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca memeriksa visualisasi, makna ukuran, pencilan, signifikansi, dan rentang sebelum menafsirkan korelasi.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai kesalahan umum korelasi.</p>
<details>
<summary><h3>A. Melaporkan angka tanpa diagram pencar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa pola pasangan data melalui diagram pencar sebelum koefisien korelasi dilaporkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggabungkan ringkasan numerik dan pemeriksaan visual saat menilai hubungan dua variabel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai lengkungan, kelompok terpisah, dan perubahan sebaran yang dapat tersembunyi oleh satu ringkasan.</li>
  <li>Periksa apakah setiap pengamatan membentuk pola yang konsisten dengan hubungan linier yang diasumsikan.</li>
  <li>Bandingkan pola visual dengan koefisien untuk memilih ringkasan yang sesuai dengan pertanyaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien korelasi sampel diringkas sebagai $r=0{,}9947$ untuk Dataset A (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat diagram pencar dengan satu titik untuk setiap pasangan $(x_i,y_i)$, lalu hitung $r$ secara terpisah. Laporkan bentuk pola yang tampak beserta nilai koefisien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, $r=0{,}0000$, tetapi titik-titik mengikuti pola kuadratik simetris $y=x^2$, bukan sebaran tanpa pola. <strong>Latihan pembaca (12A):</strong> Buat sketsa diagram pencar untuk titik (1,2), (2,4), (3,8), dan (4,16), lalu jelaskan pola yang terlihat.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan visual membantu diagnosis pola, tetapi tidak menetapkan sebab-akibat.</p>
<h4>Keterkaitan</h4>
<p>Bab ini menyiapkan pembacaan hubungan yang kemudian dimodelkan melalui regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan hubungan linier memadai hanya karena nilai korelasinya besar.</p>
</details>
<details>
<summary><h3>B. Menyamakan r=0,70 dengan 70 persen efek</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca membedakan koefisien korelasi dari proporsi variasi yang diterangkan model linier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bahwa nilai $r$ bukan persentase efek atau perubahan hasil.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bedakan kekuatan asosiasi terstandar dari besaran perubahan variabel pada satuan pengukuran asli.</li>
  <li>Hitung kuadrat korelasi hanya ketika interpretasi variasi linier memang relevan.</li>
  <li>Jelaskan bahwa proporsi variasi terjelaskan tidak membuktikan mekanisme atau dampak kausal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk korelasi sampel $r=0{,}70$, kuadratnya adalah $r^2=0{,}49$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuadratkan koefisien, sehingga $0{,}70^2=0{,}49$. Dalam konteks regresi linier sederhana dengan intersep, nilai itu dapat ditafsirkan sebagai proporsi variasi sampel yang dijelaskan model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $r=0{,}70$, maka $r^2=0{,}49$, bukan 70 persen efek; Dataset E memiliki $R^2=0{,}9973$. <strong>Latihan pembaca (12B):</strong> Untuk $r=0{,}60$, hitung $r^2$ dan nyatakan hasilnya sebagai persentase variasi linier sampel.</p>
<h4>Batas Cakupan</h4>
<p>Interpretasi $r^2$ sebagai proporsi variasi bergantung pada model linier sederhana yang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini menjadi dasar penafsiran kecocokan model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut $r=0{,}70$ sebagai 70 persen pengaruh terhadap variabel hasil.</p>
</details>
<details>
<summary><h3>C. Mengabaikan pengaruh pencilan pengungkit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa perubahan korelasi ketika satu pengamatan ekstrem berada jauh dari kumpulan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai pengaruh pencilan terhadap koefisien dengan membandingkan analisis sebelum dan sesudah pemeriksaan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai pengamatan yang jauh pada sumbu prediktor karena posisinya dapat mengubah kemiringan pola.</li>
  <li>Ulangi ringkasan dengan dan tanpa titik berpengaruh sebagai pemeriksaan sensitivitas, bukan penghapusan otomatis.</li>
  <li>Telusuri catatan pengumpulan data untuk membedakan kesalahan pencatatan dari variasi yang sah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perubahan korelasi pada Dataset D adalah dari $r=0{,}9971$ tanpa pencilan menjadi $r=-0{,}2537$ setelah titik $(60,20)$ dimasukkan (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung korelasi pada seluruh data, lalu hitung ulang setelah menandai titik yang dicurigai. Laporkan kedua hasil dan alasan substantif jika ada titik yang dikeluarkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, satu titik $(60,20)$ mengubah $r$ dari $0{,}9971$ menjadi $-0{,}2537$. <strong>Latihan pembaca (12C):</strong> Dataset D memiliki $\rho_s=1{,}0000$ tanpa pencilan dan $\rho_s=0{,}3333$ sesudahnya; jelaskan perubahan tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan sensitivitas tidak dengan sendirinya menentukan apakah pencilan harus dihapus.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan pengamatan berpengaruh membantu menilai kecocokan dan diagnostik regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghapus titik ekstrem hanya karena koefisien menjadi tidak sesuai harapan.</p>
</details>
<details>
<summary><h3>D. Menyebut korelasi lemah signifikan sebagai bukti kuat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memisahkan bukti statistik terhadap hipotesis nol dari kekuatan hubungan dan arti praktisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan signifikansi bersama ukuran efek, ketidakpastian, dan konteks penelitian.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Periksa ukuran sampel karena informasi lebih banyak dapat memperkecil galat baku estimasi.</li>
  <li>Laporkan estimasi dan interval kepercayaan bersama hasil pengujian hipotesis.</li>
  <li>Nilai kepentingan praktis berdasarkan konteks, bukan semata-mata keputusan ambang signifikansi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Dataset A, pengujian korelasi menghasilkan $t=27{,}4589$ dengan $df=8$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji korelasi nol, gunakan $t=r\sqrt{(n-2)/(1-r^2)}$ dengan derajat bebas $n-2$. Tafsirkan nilai uji bersama estimasi korelasi dan interval kepercayaannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki $r=0{,}9947$ dan interval kepercayaan 95% Fisher $[0{,}9770;0{,}9988]$, sehingga bukti kuat ini juga disertai estimasi besar. <strong>Latihan pembaca (12D):</strong> Dengan $r=0{,}18$ dan $n=500$, jelaskan mengapa hasil uji signifikan belum tentu penting secara praktis.</p>
<h4>Batas Cakupan</h4>
<p>Signifikansi statistik tidak menentukan relevansi praktis ataupun hubungan sebab-akibat.</p>
<h4>Keterkaitan</h4>
<p>Penilaian inferensial ini melengkapi pengujian koefisien dalam model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan nilai p kecil dengan hubungan yang kuat atau penting.</p>
</details>
<details>
<summary><h3>E. Membandingkan korelasi tanpa memeriksa rentang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah perbedaan rentang pengamatan membatasi perbandingan koefisien antarkelompok atau penelitian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyebutkan rentang variabel sebagai konteks penting ketika membandingkan korelasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat nilai minimum dan maksimum setiap variabel pada masing-masing sampel yang dibandingkan.</li>
  <li>Periksa apakah pembatasan rentang mengurangi keragaman prediktor dan mengubah pola korelasi teramati.</li>
  <li>Hindari menyimpulkan perbedaan hubungan populasi sebelum mempertimbangkan cara sampel dikumpulkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang sampel untuk variabel $x$ dapat dituliskan sebagai $[x_{\min},x_{\max}]$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat $x_{\min}$ dan $x_{\max}$ pada setiap kelompok, lalu bandingkan rentangnya sebelum menafsirkan perbedaan $r$. Jika rentang berbeda, laporkan perbedaan itu sebagai konteks interpretasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A mencakup jam belajar dari 2 sampai 12, sedangkan Dataset C mencakup nilai $x$ dari 1 sampai 8; koefisiennya masing-masing $0{,}9947$ dan $0{,}8504$. <strong>Latihan pembaca (12E):</strong> Kelompok pertama memiliki rentang usia 20-60 tahun dan $r=0{,}45$; kelompok kedua 40-60 tahun dan $r=0{,}20$. Sebutkan informasi rentang yang harus dipertimbangkan sebelum membandingkan.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan rentang saja tidak menjelaskan seluruh perbedaan korelasi antarsampel.</p>
<h4>Keterkaitan</h4>
<p>Konteks rentang juga penting saat membandingkan estimasi dan prediksi model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap perbedaan korelasi pasti mencerminkan perbedaan hubungan populasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Latihan Pearson</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan, pemeriksaan, dan penafsiran korelasi Pearson melalui contoh numerik serta latihan terarah.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai latihan pearson.</p>
<details>
<summary><h3>A. Latihan dasar lima pasangan data</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa penghitungan korelasi Pearson dari lima pasangan pengamatan dan penafsiran hasilnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung koefisien Pearson untuk lima pasangan data dan menjelaskan arah serta kekuatan hubungannya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Susun pasangan pengamatan berdasarkan urutan subjek sebelum menghitung ringkasan numerik.</li>
  <li>Periksa konsistensi satuan dan ketepatan pencatatan setiap pasangan sebelum analisis.</li>
  <li>Bandingkan arah pola titik dengan tanda koefisien yang diperoleh.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pasangan pengamatan $(x_i,y_i)$, koefisien Pearson sampel dinotasikan $r$ dan mengukur keeratan hubungan linear sampel (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata kedua variabel, lalu jumlahkan hasil kali deviasi pasangan dan bagi dengan akar hasil kali jumlah kuadrat deviasi masing-masing variabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari lima pasangan pertama Dataset A, yaitu (2,52), (3,58), (4,60), (5,66), dan (6,70), diperoleh $r\approx0{,}992$. <strong>Latihan pembaca (13A):</strong> Hitung $r$ untuk pasangan (1,4), (2,5), (3,7), (4,8), dan (5,11), lalu jelaskan tanda hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini membatasi analisis pada hubungan linear antara dua variabel numerik.</p>
<h4>Keterkaitan</h4>
<p>Koefisien ini menjadi ringkasan hubungan yang dapat ditindaklanjuti melalui model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memasangkan nilai dari subjek berbeda dapat menghasilkan koefisien yang tidak mewakili data sebenarnya.</p>
</details>
<details>
<summary><h3>B. Latihan korelasi negatif dan maknanya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pengenalan tanda negatif dan penafsiran perubahan berlawanan arah tanpa klaim sebab-akibat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan menjelaskan korelasi negatif secara tepat serta membedakannya dari hubungan kausal.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tinjau perubahan kedua variabel saat pengamatan bergerak dari nilai kecil menuju besar.</li>
  <li>Pastikan susunan pasangan tetap utuh ketika mengurutkan salah satu variabel.</li>
  <li>Bedakan arah hubungan statistik dari dugaan mekanisme yang mendasarinya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi negatif terjadi ketika nilai $r$ berada di bawah nol, sehingga pola linear sampel menunjukkan kecenderungan berlawanan arah (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan perhitungan Pearson yang sama seperti pada korelasi positif; tanda negatif muncul apabila jumlah hasil kali deviasi bernilai negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $x=[1,2,3,4,5]$ dan $y=[10,8,6,4,2]$, diperoleh $r=-1$, yang menunjukkan pola linear menurun sempurna. <strong>Latihan pembaca (13B):</strong> Hitung korelasi Pearson untuk pasangan (1,15), (2,12), (3,11), (4,7), dan (5,5), lalu tafsirkan arahnya.</p>
<h4>Batas Cakupan</h4>
<p>Tanda negatif tidak dengan sendirinya menunjukkan bahwa perubahan satu variabel menyebabkan perubahan variabel lain.</p>
<h4>Keterkaitan</h4>
<p>Arah hubungan ini membantu menentukan kemiringan awal model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan korelasi negatif sebagai bukti bahwa kedua variabel tidak memiliki hubungan merupakan kekeliruan.</p>
</details>
<details>
<summary><h3>C. Latihan dampak konversi satuan linier</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji perubahan satuan melalui transformasi linier positif dan dampaknya terhadap nilai Pearson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan perubahan nilai data akibat konversi satuan dari perubahan korelasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat faktor pengali konversi sebelum mentransformasikan seluruh pengamatan variabel.</li>
  <li>Pertahankan faktor konversi yang sama untuk setiap nilai pada satu variabel.</li>
  <li>Bandingkan koefisien sebelum dan sesudah transformasi menggunakan presisi pembulatan serupa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $x_i'=a+bx_i$ dengan $b>0$, maka korelasi Pearson antara $x'$ dan $y$ sama dengan korelasi antara $x$ dan $y$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversikan setiap nilai dengan aturan $x'=a+bx$, kemudian hitung kembali $r$ menggunakan pasangan yang sama dan variabel lainnya yang tidak berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, mengubah jam belajar menjadi menit berarti $x'=60x$; nilai korelasi tetap $r=0{,}9947$. <strong>Latihan pembaca (13C):</strong> Konversikan nilai $x=[1,2,4,5]$ menjadi satuan baru dengan $x'=3+10x$, lalu tentukan apakah korelasi dengan $y=[2,5,7,11]$ berubah.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan ini berlaku untuk transformasi linier dengan faktor pengali positif, bukan transformasi nonlinier.</p>
<h4>Keterkaitan</h4>
<p>Perubahan skala prediktor juga perlu diperhatikan ketika koefisien model regresi linier Buku 19-21 ditafsirkan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap perubahan angka akibat pergantian satuan pasti mengubah besar korelasi merupakan kesalahan.</p>
</details>
<details>
<summary><h3>D. Latihan uji sensitivitas satu pencilan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan korelasi sebelum dan sesudah satu pengamatan ekstrem dimasukkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengukur sensitivitas korelasi terhadap pencilan dan melaporkan perbandingan secara transparan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tandai pengamatan yang jauh dari pola utama pada diagram pencar.</li>
  <li>Simpan hasil analisis dengan dan tanpa pengamatan tersebut untuk perbandingan langsung.</li>
  <li>Periksa catatan sumber sebelum memutuskan apakah pengamatan perlu dikoreksi atau dipertahankan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pencilan adalah pengamatan yang menyimpang secara mencolok dari pola sebagian besar data, dengan pengaruh yang bergantung pada posisinya (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $r$ pada data lengkap, lalu hitung kembali setelah pengamatan yang diperiksa dikeluarkan; laporkan kedua hasil beserta jumlah observasinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, korelasi bersih $r=0{,}9971$ berubah menjadi $r=-0{,}2537$ setelah titik pencilan (60,20) dimasukkan. <strong>Latihan pembaca (13D):</strong> Untuk titik (1,2), (2,3), (3,5), (4,6), dan (20,1), bandingkan $r$ dengan serta tanpa titik terakhir.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini mengidentifikasi sensitivitas, tetapi tidak menetapkan alasan substantif untuk menghapus suatu pengamatan.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan pengamatan berpengaruh ini juga penting sebelum membangun model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus pencilan hanya karena koefisien menjadi lebih sesuai dugaan dapat menimbulkan bias.</p>
</details>
<details>
<summary><h3>E. Latihan hitung statistik t dan selang Fisher</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih inferensi korelasi melalui statistik t dan pendekatan selang kepercayaan Fisher.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung statistik uji korelasi dan menafsirkan selang kepercayaan Fisher dengan asumsi yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tentukan ukuran sampel dan derajat bebas sebelum memperoleh nilai kritis distribusi t.</li>
  <li>Gunakan tingkat kepercayaan yang dinyatakan agar batas selang dapat direproduksi.</li>
  <li>Laporkan estimasi korelasi bersama selang, bukan sebagai satu-satunya ringkasan inferensial.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di bawah hipotesis nol korelasi populasi nol, statistik $t=r\sqrt{(n-2)/(1-r^2)}$ mengikuti distribusi t dengan $n-2$ derajat bebas dalam kondisi model yang sesuai (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk selang Fisher, hitung $z=\operatorname{atanh}(r)$ dengan galat baku $1/\sqrt{n-3}$, bentuk selang pada skala $z$, lalu transformasikan kembali menggunakan $\tanh$ (syarat: $n \ge 3$ untuk uji $t$, $n \ge 4$ untuk selang Fisher, dan $|r| \neq 1$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memiliki $n=12$, $r=0{,}9987$, $t=60{,}9115$ dengan 10 derajat bebas, serta selang Fisher 95% $[0{,}9950; 0{,}9996]$. <strong>Latihan pembaca (13E):</strong> Untuk $n=15$ dan $r=0{,}60$, hitung statistik $t$, derajat bebas, dan selang Fisher 95% menggunakan rumus subbab.</p>
<h4>Batas Cakupan</h4>
<p>Inferensi ini memerlukan asumsi sampling dan model yang memadai serta tidak menjamin hubungan kausal.</p>
<h4>Keterkaitan</h4>
<p>Inferensi korelasi melengkapi pembahasan ketidakpastian koefisien dalam model regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan derajat bebas $n-1$ pada statistik uji korelasi menghasilkan nilai uji yang keliru.</p>
</details>
<details>
<summary><h3>F. Latihan audit perhitungan yang keliru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih audit hasil korelasi dengan membandingkan perhitungan langsung dan pendekatan peringkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menemukan ketidaksesuaian perhitungan serta menjelaskan dampak ikatan peringkat terhadap rumus pintas Spearman.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Periksa kembali pengurutan peringkat ketika beberapa pengamatan memiliki nilai sama.</li>
  <li>Cocokkan jumlah pasangan dengan ukuran sampel yang digunakan pada perhitungan.</li>
  <li>Telusuri pembulatan hanya setelah nilai antara dihitung dengan presisi memadai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk data berikatan, korelasi Spearman eksak dapat dihitung sebagai korelasi Pearson atas peringkat rata-rata, dinotasikan $r_{\operatorname{rank}}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun peringkat dengan memberikan nilai peringkat rata-rata bagi ikatan, lalu hitung korelasi Pearson atas kedua rangkaian peringkat; bandingkan dengan hasil rumus pintas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, korelasi Pearson atas peringkat rata-rata adalah $0{,}9756$, sedangkan rumus pintas memberi $0{,}9762$ dengan $\sum d^2=2{,}00$. <strong>Latihan pembaca (13F):</strong> Audit pasangan peringkat $[1,2,2,4]$ dan $[1,2,3,4]$; tentukan peringkat rata-rata serta korelasi Pearson peringkatnya.</p>
<h4>Batas Cakupan</h4>
<p>Audit ini membahas konsistensi aritmetika dan penanganan ikatan, bukan pemilihan metode untuk semua jenis data.</p>
<h4>Keterkaitan</h4>
<p>Audit korelasi sebelum pemodelan membantu mencegah kesimpulan awal yang keliru pada regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rumus pintas Spearman tanpa penyesuaian ikatan dapat membuat hasil berbeda dari korelasi peringkat eksak.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan Spearman</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan dan interpretasi korelasi Spearman pada peringkat biasa, ikatan, pola monotonik, pencilan, serta orientasi terbalik.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai latihan spearman.</p>
<details>
<summary><h3>A. Latihan peringkat tanpa nilai kembar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kesesuaian peringkat dua variabel ketika setiap pengamatan memiliki nilai berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung korelasi Spearman dari pasangan peringkat tanpa ikatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Susun setiap variabel secara terpisah sebelum memasangkan peringkat berdasarkan unit pengamatan.</li>
  <li>Periksa apakah urutan kedua variabel sejalan pada setiap pasangan data.</li>
  <li>Bandingkan hasil perhitungan dengan pola pasangan untuk mendeteksi kesalahan pengurutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi Spearman tanpa ikatan adalah korelasi Pearson atas peringkat, ditulis $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk peringkat tanpa ikatan, hitung $d_i=R_{Xi}-R_{Yi}$, lalu gunakan $\rho_s=1-\frac{6\sum d_i^2}{n(n^2-1)}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, urutan jam belajar dan nilai ujian sama, sehingga $\rho_s=1{,}0000$. <strong>Latihan pembaca (14A):</strong> Untuk pasangan data (1, 14), (2, 11), (3, 18), (4, 16), tentukan peringkat dan hitung $\rho_s$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus pintas yang digunakan di sini berlaku untuk data tanpa nilai kembar.</p>
<h4>Keterkaitan</h4>
<p>Peringkat dapat dibandingkan dengan model regresi linier pada Buku 19-21, yang merangkum hubungan melalui nilai numerik asli.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memasangkan peringkat yang telah diurutkan dengan pengamatan dari unit berbeda.</p>
</details>
<details>
<summary><h3>B. Latihan peringkat dengan nilai kembar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa penanganan nilai kembar melalui peringkat rata-rata dan perbandingan prosedur hitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung korelasi Spearman dengan peringkat rata-rata saat data mengandung ikatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Identifikasi kelompok nilai sama pada masing-masing variabel sebelum memberi peringkat.</li>
  <li>Berikan peringkat rata-rata kepada seluruh anggota kelompok yang terikat.</li>
  <li>Bandingkan hasil korelasi peringkat rata-rata dengan pendekatan pintas secara cermat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai terikat, peringkat rata-rata menggantikan posisi yang ditempati bersama, dan $\rho_s=\operatorname{corr}(R_X,R_Y)$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung peringkat rata-rata untuk kedua variabel, lalu korelasikan kedua kolom peringkat menggunakan rumus Pearson.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, korelasi Pearson atas peringkat rata-rata adalah 0,9756, sedangkan rumus pintas menghasilkan 0,9762. <strong>Latihan pembaca (14B):</strong> Untuk pasangan (1, 4), (2, 4), (3, 7), (4, 9), tentukan peringkat rata-rata dan korelasinya.</p>
<h4>Batas Cakupan</h4>
<p>Perbedaan kecil antara prosedur korelasi peringkat dan rumus pintas perlu diperhatikan ketika terdapat ikatan.</p>
<h4>Keterkaitan</h4>
<p>Penanganan peringkat terikat melengkapi pembacaan model regresi linier pada Buku 19-21, yang memakai skala asli.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi dua nilai sama peringkat berbeda tanpa merata-ratakan posisi yang ditempati.</p>
</details>
<details>
<summary><h3>C. Latihan hubungan eksponensial monotonik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji perbedaan respons Pearson dan Spearman terhadap hubungan eksponensial yang urutannya monotonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa korelasi peringkat dapat sempurna pada hubungan yang tidak linier.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Periksa apakah transformasi eksponensial mempertahankan urutan seluruh pengamatan.</li>
  <li>Bandingkan ringkasan linear dengan ringkasan yang hanya menggunakan urutan data.</li>
  <li>Tafsirkan perbedaan kedua koefisien tanpa menyamakan bentuk hubungan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan monotonik mempertahankan arah urutan pasangan, sehingga pada urutan searah sempurna berlaku $\rho_s=1$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan kedua variabel dan hitung korelasi peringkat; untuk urutan searah sempurna, semua pasangan peringkat cocok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset C, $y=2^x$ memberi $r=0{,}8504$ dan $\rho_s=1{,}0000$. <strong>Latihan pembaca (14C):</strong> Untuk $x=[1,2,3,4,5]$ dan $y=[3,9,27,81,243]$, tentukan arah hubungan dan $\rho_s$.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi peringkat merangkum urutan, bukan laju pertumbuhan eksponensial.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini membantu membedakan pola peringkat dari garis regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan hubungan linear hanya karena korelasi Spearman bernilai satu.</p>
</details>
<details>
<summary><h3>D. Latihan ketahanan terhadap pencilan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan perubahan korelasi Pearson dan Spearman saat satu pencilan ditambahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai perubahan koefisien setelah membandingkan data sebelum dan sesudah pencilan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Hitung kedua koefisien pada data bersih sebelum menambahkan pengamatan ekstrem.</li>
  <li>Catat perubahan urutan relatif, bukan hanya jarak nilai terhadap pusat.</li>
  <li>Bandingkan arah perubahan koefisien setelah pengamatan ekstrem dimasukkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pencilan adalah pengamatan yang menyimpang dari pola mayoritas, sedangkan $\rho_s$ mengukur korelasi peringkat (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Pearson dan Spearman untuk data bersih, lalu ulangi keduanya setelah memasukkan pencilan yang ditentukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset D, penambahan pencilan (60, 20) mengubah $r$ dari 0,9971 menjadi -0,2537 dan $\rho_s$ dari 1,0000 menjadi 0,3333. <strong>Latihan pembaca (14D):</strong> Bandingkan Pearson dan Spearman untuk pasangan (1, 2), (2, 4), (3, 6), lalu setelah menambah (20, 1).</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menetapkan bahwa Spearman selalu kebal terhadap pengamatan ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Perubahan koefisien dapat dibandingkan dengan sensitivitas garis regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap peringkat menghapus pengaruh pencilan tanpa memeriksa perubahan urutan.</p>
</details>
<details>
<summary><h3>E. Latihan orientasi peringkat terbalik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa tanda korelasi Spearman ketika satu variabel bergerak berlawanan arah terhadap variabel lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali hubungan monotonik menurun melalui urutan peringkat yang berlawanan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tentukan arah perubahan variabel sebelum menafsirkan tanda korelasi.</li>
  <li>Periksa apakah kenaikan peringkat satu variabel diikuti penurunan peringkat pasangannya.</li>
  <li>Bedakan hubungan terbalik sempurna dari hubungan yang sekadar lemah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika satu peringkat meningkat tepat saat peringkat lain menurun, korelasi peringkat sempurna berlawanan arah memenuhi $\rho_s=-1$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beri peringkat menaik untuk kedua variabel; urutan yang tepat berlawanan menghasilkan koefisien Spearman bernilai negatif satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $x=[1,2,3,4]$ dan $y=[40,30,20,10]$, peringkat berlawanan sempurna memberi $\rho_s=-1$. <strong>Latihan pembaca (14E):</strong> Untuk $x=[2,4,6,8,10]$ dan $y=[50,40,30,20,10]$, tentukan peringkat dan nilai Spearman.</p>
<h4>Batas Cakupan</h4>
<p>Tanda negatif menunjukkan arah monotonik, tetapi tidak menyatakan besarnya perubahan nilai asli.</p>
<h4>Keterkaitan</h4>
<p>Orientasi negatif dapat dibandingkan dengan kemiringan model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membalik urutan satu variabel lalu tetap melaporkan korelasi positif.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Soal Cerita Jam Belajar dan Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih analisis hubungan jam belajar dan nilai ujian sekaligus membatasi kesimpulan agar tidak menyamakan korelasi dengan sebab-akibat.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai soal cerita jam belajar dan nilai.</p>
<details>
<summary><h3>A. Menyusun dan memeriksa data jam belajar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa pasangan pengamatan jam belajar dan nilai ujian sebelum analisis korelasi dilakukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menata pasangan data, memeriksa konsistensi satuan, dan menemukan pengamatan yang perlu diverifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pasangkan setiap catatan durasi belajar dengan nilai ujian milik peserta yang sama.</li>
  <li>Tandai satuan waktu yang tidak konsisten sebelum menjumlahkan atau membandingkan durasi.</li>
  <li>Periksa nilai kosong, duplikasi peserta, dan kemungkinan kesalahan pencatatan pada kedua kolom.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan pengamatan dinyatakan sebagai $(x_i,y_i)$ untuk peserta ke-$i$, dengan $i=1,\ldots,n$ (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun data dalam dua kolom berpasangan, lalu hitung jumlah pasangan lengkap sebagai $n$. Untuk Dataset A, terdapat $n=10$ pasangan dengan jam belajar $x=[2,3,4,5,6,7,8,9,10,12]$ dan nilai $y=[52,58,60,66,70,72,79,82,86,91]$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A, peserta pertama memiliki pasangan $(2,52)$ dan peserta kesepuluh $(12,91)$. <strong>Latihan pembaca (15A):</strong> Sebuah kelas mencatat pasangan jam dan nilai $(1,48)$, $(2,55)$, $(3,61)$, dan $(4,67)$; tentukan jumlah pasangan lengkap serta nilai minimum dan maksimum setiap kolom.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak membuktikan bahwa catatan belajar atau nilai ujian bebas dari bias pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Data berpasangan yang telah diperiksa dapat menjadi masukan awal untuk pembahasan model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengurutkan kolom jam dan nilai secara terpisah sehingga pasangan peserta berubah.</p>
</details>
<details>
<summary><h3>B. Menghitung Pearson, R-kuadrat, dan Spearman</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan ukuran hubungan linear dan monoton melalui korelasi Pearson, koefisien determinasi, dan korelasi peringkat Spearman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan membedakan ringkasan Pearson, R-kuadrat, dan Spearman sesuai pola data.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan pola titik dengan kecenderungan garis sebelum menafsirkan koefisien Pearson.</li>
  <li>Gunakan perubahan peringkat untuk menilai keteraturan monoton yang mungkin tidak linear.</li>
  <li>Periksa apakah nilai ekstrem mengubah arah atau kekuatan ringkasan korelasi secara drastis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien Pearson sampel dinotasikan $r=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum_i(x_i-\bar{x})^2\sum_i(y_i-\bar{y})^2}}$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $r$ dari pasangan nilai, lalu kuadratkan menjadi $R^2$; hitung Spearman sebagai Pearson atas peringkat, dengan peringkat rata-rata untuk ties. Dataset A menghasilkan $r=0{,}9947$, $R^2=0{,}9895$, dan $\rho_s=1{,}0000$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset B, pola kuadratik simetris memberi $r=0{,}0000$ dan $\rho_s=0{,}0000$, meskipun nilai berubah terhadap $x$. <strong>Latihan pembaca (15B):</strong> Untuk data $x=[1,2,3,4]$ dan $y=[3,5,4,8]$, tentukan urutan peringkat $y$ dan hitung korelasi Pearson antara kedua urutan peringkat.</p>
<h4>Batas Cakupan</h4>
<p>Ketiga ringkasan ini tidak dengan sendirinya menjelaskan mekanisme yang menghasilkan hubungan antarvariabel.</p>
<h4>Keterkaitan</h4>
<p>Hasil korelasi dapat memotivasi pemeriksaan kemiringan dan kecocokan model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut $R^2$ sebagai persentase nilai ujian yang disebabkan oleh jam belajar.</p>
</details>
<details>
<summary><h3>C. Menguji signifikansi dan selang kepercayaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji bukti terhadap korelasi populasi nol dan menaksir ketidakpastian korelasi Pearson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung statistik uji, membaca derajat bebas, dan menafsirkan selang kepercayaan secara hati-hati.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nyatakan hipotesis nol dan alternatif sebelum menghitung statistik pengujian korelasi.</li>
  <li>Sesuaikan interpretasi nilai peluang dengan ukuran sampel dan rancangan pengamatan.</li>
  <li>Laporkan estimasi titik bersama rentang ketidakpastian, bukan hanya keputusan uji.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk menguji korelasi populasi nol, statistik uji Pearson adalah $t=r\sqrt{\frac{n-2}{1-r^2}}$ dengan $n-2$ derajat bebas (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Dataset A, $t=27{,}4589$ dengan $df=8$; bandingkan nilai tersebut dengan distribusi $t$ di bawah hipotesis nol. Selang kepercayaan 95% Fisher yang diberikan adalah $[0{,}9770; 0{,}9988]$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Karena selang kepercayaan Dataset A seluruhnya positif, estimasi korelasinya menunjukkan hubungan positif yang kuat pada data ini. <strong>Latihan pembaca (15C):</strong> Dengan $n=12$ dan $r=0{,}60$, hitung statistik $t$ serta derajat bebas untuk menguji korelasi populasi nol.</p>
<h4>Batas Cakupan</h4>
<p>Uji dan selang ini tidak memperbaiki rancangan sampel yang bias atau mengatasi ketidaklinearan secara otomatis.</p>
<h4>Keterkaitan</h4>
<p>Ketidakpastian estimasi korelasi menjadi konteks bagi inferensi koefisien model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan khusus ialah menyimpulkan efek pendidikan yang besar hanya karena nilai $p$ kecil.</p>
</details>
<details>
<summary><h3>D. Mengidentifikasi variabel perancu potensial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelaah faktor lain yang dapat berkaitan dengan jam belajar sekaligus nilai ujian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengusulkan variabel perancu yang masuk akal dan membedakan asosiasi teramati dari pengaruh sebab-akibat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Catat karakteristik peserta yang berpotensi berkaitan dengan durasi belajar dan capaian ujian.</li>
  <li>Bandingkan pola hubungan setelah pengelompokan berdasarkan faktor latar yang relevan.</li>
  <li>Pertimbangkan urutan waktu agar faktor penyebab tidak tertukar dengan konsekuensi nilai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel $Z$ berperan sebagai perancu potensial apabila berkaitan dengan paparan $X$ dan hasil $Y$ pada struktur kausal yang dipertimbangkan (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat daftar kandidat seperti kemampuan awal, kehadiran, akses bimbingan, dan dukungan keluarga, lalu catat alasan keterkaitannya dengan $X$ dan $Y$. Periksa apakah asosiasi jam belajar dan nilai berubah antar-kelompok kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Peserta dengan kemampuan awal lebih tinggi mungkin belajar lebih lama sekaligus memperoleh nilai lebih tinggi, sehingga kemampuan awal patut diperiksa. <strong>Latihan pembaca (15D):</strong> Pada kelompok dengan bimbingan tambahan, rata-rata jam belajar 6 dan nilai 78; tanpa bimbingan, nilainya 68. Sebutkan satu cara memeriksa perancuan oleh bimbingan.</p>
<h4>Batas Cakupan</h4>
<p>Daftar kandidat tidak menetapkan perancuan secara kausal tanpa rancangan dan asumsi yang dapat dipertanggungjawabkan.</p>
<h4>Keterkaitan</h4>
<p>Pengendalian kovariat melalui model regresi linier dibahas lebih lanjut dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut variabel sebagai perancu hanya karena variabel itu berkorelasi dengan nilai.</p>
</details>
<details>
<summary><h3>E. Merumuskan rekomendasi pendidikan proporsional</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan hasil analisis menjadi saran pendidikan yang sesuai dengan kekuatan bukti dan keterbatasan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun rekomendasi yang informatif tanpa mengubah hubungan statistik menjadi klaim sebab-akibat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Sesuaikan kekuatan rekomendasi dengan desain penelitian dan mutu pengukuran yang tersedia.</li>
  <li>Sebutkan kebutuhan evaluasi lanjutan sebelum menerapkan program belajar berskala luas.</li>
  <li>Jelaskan hasil dengan bahasa yang dapat dipahami pendidik, peserta, dan keluarga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekomendasi proporsional membatasi klaim tindakan pada informasi yang didukung oleh estimasi dan asumsi analisis (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rangkum arah dan kekuatan asosiasi, ketidakpastian, serta faktor perancu potensial sebelum menyatakan saran. Pisahkan temuan deskriptif dari usulan program yang perlu dievaluasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A menunjukkan $r=0{,}9947$, tetapi hasil tersebut mendukung pemantauan kebiasaan belajar, bukan klaim bahwa penambahan jam pasti menaikkan nilai. <strong>Latihan pembaca (15E):</strong> Sebuah survei pada 30 siswa menghasilkan $r=0{,}42$; tulis satu rekomendasi sekolah yang menyertakan batas bukti tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Analisis korelasi observasional saja tidak menetapkan jumlah jam belajar optimal bagi setiap peserta.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi hubungan bersyarat dan prediksi dapat dilanjutkan melalui model regresi linier di Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan spesifik ialah menetapkan target jam belajar wajib dari korelasi tanpa menilai kebutuhan dan kondisi siswa.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Menaksir Kekuatan Hubungan</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menilai kekuatan bukti korelasi melalui ketepatan estimasi, kestabilan hasil, relevansi praktis, dan kesiapan penggunaannya.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai menaksir kekuatan hubungan.</p>
<details>
<summary><h3>A. Matriks evaluasi lima faktor kekuatan bukti</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa ukuran sampel, ketepatan estimasi, bentuk hubungan, ketahanan hasil, dan relevansi praktis secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun penilaian bukti korelasi tanpa menggantungkan kesimpulan pada satu angka.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Nilai ukuran sampel bersama kelengkapan data sebelum menafsirkan koefisien korelasi.</li>
  <li>Periksa pola sebaran untuk mengenali kelengkungan, pengelompokan, atau pengamatan berpengaruh.</li>
  <li>Bandingkan estimasi utama dengan hasil analisis alternatif yang masuk akal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks evaluasi merangkum lima komponen bukti sebagai $E=(n, CI, P, R, V)$, dengan ukuran sampel, selang, pola, relevansi, dan verifikasi; komponen tersebut membantu penilaian menyeluruh (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beri skor 0 sampai 2 pada setiap faktor: kecukupan data, ketepatan estimasi, kesesuaian bentuk, kekokohan, dan arti praktis. Jumlahkan skor menjadi 0 sampai 10, tetapi laporkan juga tiap skor faktor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memiliki n=10, r=0,9947, dan SK 95% [0,9770; 0,9988]; korelasi tinggi tetap perlu evaluasi bentuk dan kekokohan. <strong>Latihan pembaca (16A):</strong> Untuk data dengan n=24, r=0,62, SK 95% [0,28; 0,82], pola melengkung, dan hasil peka terhadap satu kasus, beri skor lima faktor.</p>
<h4>Batas Cakupan</h4>
<p>Skor matriks membantu mengorganisasi pertimbangan, tetapi bukan ukuran probabilitas bahwa kesimpulan benar.</p>
<h4>Keterkaitan</h4>
<p>Matriks ini menjadi pemeriksaan awal sebelum membangun dan menafsirkan model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menjumlahkan skor lalu mengabaikan faktor kritis yang memperoleh nilai rendah.</p>
</details>
<details>
<summary><h3>B. Membaca lebar selang kepercayaan korelasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca menghubungkan lebar selang kepercayaan dengan ketepatan estimasi korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan ketidakpastian korelasi dengan mempertimbangkan ukuran sampel dan metode estimasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Laporkan kedua batas selang agar rentang nilai yang didukung data terlihat jelas.</li>
  <li>Bandingkan lebar selang hanya ketika tingkat keyakinan dan metode sebanding.</li>
  <li>Jangan menyamakan selang sempit dengan pentingnya hubungan bagi keputusan praktis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar selang kepercayaan korelasi adalah $W=U-L$, dengan $L$ dan $U$ sebagai batas bawah dan atas estimasi interval (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung lebar sebagai batas atas dikurangi batas bawah. Untuk selang Fisher yang dilaporkan, lakukan pengurangan pada skala korelasi yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset A memberi SK 95% [0,9770; 0,9988], sehingga lebarnya 0,9988−0,9770=0,0218. <strong>Latihan pembaca (16B):</strong> Selang korelasi studi X adalah [0,31; 0,69], sedangkan studi Y [0,44; 0,61]; hitung lebar masing-masing dan tentukan yang lebih presisi.</p>
<h4>Batas Cakupan</h4>
<p>Lebar selang tidak menjelaskan bias akibat rancangan buruk atau pengukuran yang tidak valid.</p>
<h4>Keterkaitan</h4>
<p>Ketidakpastian korelasi perlu dipertimbangkan saat koefisien digunakan sebagai masukan model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa selang yang memuat nilai tinggi membuktikan dampak kausal.</p>
</details>
<details>
<summary><h3>C. Uji kekokohan lintas subkelompok</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah arah dan besar korelasi bertahan pada kelompok yang ditentukan secara substantif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kestabilan pola lintas kelompok dari variasi akibat ukuran sampel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tetapkan kriteria kelompok sebelum melihat koefisien agar pembagian tidak dipilih selektif.</li>
  <li>Catat ukuran sampel setiap kelompok bersama estimasi dan ketidakpastiannya.</li>
  <li>Periksa apakah perbedaan koefisien mencerminkan interaksi atau komposisi kelompok.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kelompok $g$, korelasi dalam kelompok ditulis $r_g$, yaitu kovariasi terstandar antara dua variabel pada kelompok tersebut (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung korelasi secara terpisah pada setiap kelompok dengan definisi variabel yang sama. Bandingkan arah, besar, dan selang estimasi, bukan hanya nilai p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset A ($n=10$, $r=0{,}9947$), membagi data menjadi dua subkelompok memberi $r_1 = 0{,}9918$ untuk $x \le 6$ ($n_1=5$) dan $r_2 = 0{,}9780$ untuk $x \ge 7$ ($n_2=5$), menegaskan konsistensi pola positif di kedua segmen. <strong>Latihan pembaca (16C):</strong> Kelompok pertama memiliki n=18 dan r=0,72, sedangkan kelompok kedua n=20 dan r=0,29; sebutkan dua pemeriksaan sebelum menyimpulkan perbedaan.</p>
<h4>Batas Cakupan</h4>
<p>Analisis subkelompok tidak menjamin bahwa hasil berlaku bagi populasi di luar kelompok yang diamati.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan pola antarkelompok dapat ditindaklanjuti dengan komponen interaksi dalam regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyatakan dua kelompok berbeda hanya karena satu korelasi signifikan dan lainnya tidak.</p>
</details>
<details>
<summary><h3>D. Menaksir dampak bisnis dari nilai R-kuadrat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah R-kuadrat menjadi ukuran variasi yang dijelaskan sambil memisahkannya dari dampak bisnis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan R-kuadrat secara hati-hati dan mengaitkannya dengan ukuran keputusan bisnis yang relevan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tafsirkan R-kuadrat sebagai proporsi variasi sampel yang dirangkum hubungan linier.</li>
  <li>Gunakan satuan bisnis untuk menilai apakah perubahan keluaran cukup bernilai.</li>
  <li>Sertakan biaya, ketidakpastian, dan faktor pengganggu sebelum mengusulkan tindakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien determinasi sampel pada regresi linier sederhana adalah $R^2=r^2$, sebagai proporsi variasi respons yang dirangkum model (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah R-kuadrat menjadi persentase dengan mengalikan 100%. Jangan mengubahnya langsung menjadi persentase kenaikan penjualan atau laba.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memiliki R^2=0,9973, sehingga model merangkum 99,73% variasi penjualan sampel, bukan membuktikan iklan menyebabkan penjualan. <strong>Latihan pembaca (16D):</strong> Model promosi memiliki R-kuadrat 0,36; nyatakan persentase variasi yang dirangkum dan sebutkan satu informasi bisnis tambahan yang diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>R-kuadrat tidak mengukur manfaat bersih, efek kausal, ataupun ketepatan prediksi di luar data.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran R-kuadrat diperluas melalui evaluasi kecocokan dan prediksi model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menafsirkan R-kuadrat 0,36 sebagai kenaikan keluaran sebesar 36%.</p>
</details>
<details>
<summary><h3>E. Perbandingan korelasi antar dua studi bebas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan korelasi dari dua sampel bebas dengan memperhitungkan ketidakpastian masing-masing estimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai apakah perbedaan korelasi antarpublikasi didukung bukti statistik yang memadai.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pastikan kedua studi mengukur konstruk dan rentang populasi yang sebanding.</li>
  <li>Transformasikan koefisien sebelum menggabungkan ketidakpastian pada skala yang sesuai.</li>
  <li>Laporkan selisih estimasi bersama intervalnya, bukan hanya keputusan uji.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi Fisher untuk korelasi sampel adalah $z=0{,}5\ln((1+r)/(1-r))$, yang mendekati normal pada sampel memadai (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua studi bebas, hitung transformasi Fisher masing-masing, lalu standard error selisih sebagai akar dari $1/(n_1-3)+1/(n_2-3)$. Bandingkan selisih transformasi dengan standard error tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $r_1=0{,}60$ ($n_1=40$) dan $r_2=0{,}35$ ($n_2=50$): $z_1 = \operatorname{atanh}(0{,}60) \approx 0{,}6931$, $z_2 = \operatorname{atanh}(0{,}35) \approx 0{,}3654$, $SE = \sqrt{1/37 + 1/47} \approx 0{,}2198$, dan $z_{\text{uji}} = (0{,}6931 - 0{,}3654)/0{,}2198 \approx 1{,}49$ (belum signifikan pada $\alpha=0{,}05$ dua sisi). <strong>Latihan pembaca (16E):</strong> Studi pertama melaporkan r=0,48 dengan n=32, dan studi kedua r=0,67 dengan n=45; hitung standard error selisih transformasi Fisher.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini mengasumsikan sampel bebas dan tidak mengatasi ketidakseragaman pengukuran antarstudi.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan hubungan yang terukur dapat mengarahkan pemeriksaan spesifikasi pada regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap korelasi berbeda karena salah satu studi signifikan dan studi lainnya tidak.</p>
</details>
<details>
<summary><h3>F. Status kesiapan bukti korelasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengklasifikasikan kesiapan bukti untuk komunikasi, keputusan terbatas, atau pengumpulan data lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan status bukti beserta alasan, ketidakpastian, dan langkah berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pisahkan kelayakan pelaporan dari kecukupan bukti untuk mengambil keputusan.</li>
  <li>Tandai temuan yang bergantung pada pencilan, ties, atau pilihan subkelompok.</li>
  <li>Nyatakan kebutuhan validasi eksternal ketika tujuan mencakup penerapan pada populasi baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Status kesiapan bukti dapat dicatat sebagai $S\in\{eksploratif, bersyarat, siap\}$, berdasarkan kualitas data, kestabilan, dan kesesuaian tujuan (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan status eksploratif bila pemeriksaan dasar belum memadai, bersyarat bila ada keterbatasan penting, dan siap untuk penggunaan terbatas bila pemeriksaan serta tujuan selaras. Catat alasan dan tindakan lanjutan untuk setiap status.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset D berubah dari r=0,9971 menjadi r=−0,2537 setelah pencilan (60,20) ditambahkan, sehingga klaim kekuatan hubungan belum siap tanpa investigasi. <strong>Latihan pembaca (16F):</strong> Data dengan n=60 menghasilkan r=0,51, tetapi dua pengamatan berpengaruh dan pengukuran belum divalidasi; tetapkan status serta satu langkah berikutnya.</p>
<h4>Batas Cakupan</h4>
<p>Status kesiapan bukan sertifikasi universal dan harus disesuaikan dengan risiko penggunaan hasil.</p>
<h4>Keterkaitan</h4>
<p>Bukti yang dinilai siap dapat menjadi landasan terbatas bagi pemodelan regresi linier Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi status siap hanya berdasarkan koefisien tinggi tanpa menilai mutu data.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Korelasi dan Pernyataan Sebab</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membedakan pelaporan korelasi yang jujur dari klaim sebab-akibat yang memerlukan rancangan dan bukti tambahan.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai korelasi dan pernyataan sebab.</p>
<details>
<summary><h3>A. Daftar kata netral vs kata kausal terlarang</h3></summary>
<p><strong>Catatan:</strong> Pembaca memeriksa pilihan kata yang mempertahankan makna asosiasi tanpa menyatakan hubungan sebab-akibat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengganti ungkapan kausal yang tidak didukung dengan deskripsi hubungan statistik yang netral.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan berhubungan, berkaitan, atau berasosiasi ketika desain hanya mengukur variasi bersama.</li>
  <li>Hindari menyebabkan, meningkatkan akibat, dan berdampak apabila identifikasi kausal belum dilakukan.</li>
  <li>Sebutkan arah asosiasi secara deskriptif tanpa menyimpulkan mekanisme perubahan pada variabel respons.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pasangan pengamatan, $r$ merangkum kekuatan dan arah asosiasi linear sampel, bukan efek kausal (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis “X berasosiasi positif dengan Y” bila $r>0$, lalu sebutkan ukuran sampel dan konteks pengamatan. Hindari verba kausal kecuali didukung rancangan dan asumsi identifikasi yang dijelaskan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset E, $r=0{,}9987$ menunjukkan asosiasi linear positif kuat antara iklan dan penjualan, bukan bukti iklan menyebabkan penjualan. <strong>Latihan pembaca (17A):</strong> Ubah kalimat “iklan menyebabkan kenaikan penjualan” menjadi pernyataan netral untuk $r=0{,}82$ pada 24 toko.</p>
<h4>Batas Cakupan</h4>
<p>Pilihan kata yang tepat tidak dengan sendirinya mengatasi perancu atau bias desain.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini menjadi landasan saat Buku 19-21 membahas model regresi linier dan interpretasi koefisien.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap nilai korelasi besar sebagai izin untuk memakai kata “menyebabkan”.</p>
</details>
<details>
<summary><h3>B. Menyusun judul dan grafik yang jujur</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penyusunan judul dan grafik yang menyatakan pola teramati tanpa klaim intervensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyajikan pola data secara transparan melalui judul, sumbu, skala, dan keterangan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Cantumkan nama variabel, unit pengukuran, populasi, dan periode pengamatan pada keterangan grafik.</li>
  <li>Pilih rentang sumbu yang memperlihatkan sebaran tanpa memperbesar kesan perubahan secara menyesatkan.</li>
  <li>Tampilkan titik data dan garis pemulus terpisah agar pembaca mengenali ringkasan model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien determinasi sampel untuk regresi linear sederhana dengan intersep adalah $R^2=r^2$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat diagram pencar dengan X pada sumbu horizontal dan Y pada sumbu vertikal, lengkap dengan unit serta jumlah pengamatan. Jika garis regresi ditampilkan, beri label sebagai ringkasan asosiasi, bukan lintasan sebab-akibat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Dataset A, $r=0{,}9947$ dan $R^2=0{,}9895$; judul yang jujur ialah “Jam belajar dan nilai ujian berasosiasi positif”. <strong>Latihan pembaca (17B):</strong> Buat judul dan label kedua sumbu untuk data suhu 18, 20, 22 derajat dan penjualan 30, 34, 39 unit.</p>
<h4>Batas Cakupan</h4>
<p>Grafik deskriptif tidak membuktikan urutan waktu atau menyingkirkan variabel yang tidak diamati.</p>
<h4>Keterkaitan</h4>
<p>Penyajian grafik ini membantu pembaca menilai model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi judul “pengaruh X terhadap Y” pada diagram pencar observasional.</p>
</details>
<details>
<summary><h3>C. Mengungkap analisis alternatif yang dicoba</h3></summary>
<p><strong>Catatan:</strong> Pembaca berlatih melaporkan pemeriksaan alternatif dan membedakan hasilnya dari analisis utama yang direncanakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengungkap pilihan analisis yang dicoba secara transparan tanpa memilih hasil yang paling menguntungkan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Laporkan penggunaan Pearson dan Spearman beserta alasan substantif pemilihan ukuran utama.</li>
  <li>Catat pemeriksaan pencilan, transformasi, serta perubahan hasil setelah setiap keputusan analitis.</li>
  <li>Pisahkan analisis yang direncanakan sebelum pengumpulan data dari eksplorasi tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi peringkat Spearman dapat dinyatakan sebagai korelasi Pearson atas peringkat, yaitu $\rho_s=\operatorname{Cor}(R_X,R_Y)$ (Hogg, McKean &amp; Craig, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun tabel dengan kolom analisis, keputusan, ukuran sampel, estimasi, dan status konfirmatori atau eksploratif. Laporkan perbedaan metode peringkat dan rumus pintas ketika data mengandung ikatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset F, Pearson atas peringkat rata-rata memberi $\rho_s=0{,}9756$, sedangkan rumus pintas memberi 0,9762. <strong>Latihan pembaca (17C):</strong> Untuk data dengan korelasi Pearson 0,70 dan Spearman 0,91, tuliskan dua pemeriksaan alternatif yang perlu dilaporkan.</p>
<h4>Batas Cakupan</h4>
<p>Pelaporan alternatif tidak menggantikan pembenaran desain ataupun validasi hasil pada data baru.</p>
<h4>Keterkaitan</h4>
<p>Transparansi analisis melengkapi pemilihan bentuk model regresi linier dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah hanya melaporkan ukuran korelasi yang menghasilkan kesimpulan paling kuat.</p>
</details>
<details>
<summary><h3>D. Menjelaskan keterbatasan kausal eksplisit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengidentifikasi alasan korelasi observasional belum cukup untuk menetapkan sebab dan akibat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan keterbatasan kausal yang relevan berdasarkan urutan waktu, perancu, dan proses pemilihan sampel.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Pertimbangkan perancu yang dapat memengaruhi paparan sekaligus luaran dalam populasi teramati.</li>
  <li>Periksa apakah waktu pengukuran memastikan paparan mendahului perubahan luaran yang dianalisis.</li>
  <li>Jelaskan potensi seleksi sampel, kausalitas terbalik, dan kesalahan pengukuran secara spesifik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kerangka hasil potensial, efek kausal individual ditulis $Y(1)-Y(0)$, dengan satu hasil kontrafaktual tidak teramati (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum menyatakan efek, tentukan paparan, luaran, populasi, dan kontras yang dibandingkan. Nyatakan bahwa korelasi teramati tidak mengidentifikasi $Y(1)-Y(0)$ tanpa asumsi atau desain tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset B memiliki $r=0{,}0000$ dan $\rho_s=0{,}0000$, meskipun pola kuadratiknya jelas; korelasi nol bukan bukti ketiadaan hubungan. <strong>Latihan pembaca (17D):</strong> Sebutkan satu perancu masuk akal pada hubungan tidur dan nilai ujian ketika masing-masing berkorelasi 0,60.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini mengenali ancaman kausal, tetapi tidak mengestimasi efek intervensi.</p>
<h4>Keterkaitan</h4>
<p>Keterbatasan ini penting saat koefisien model regresi linier dibahas dalam Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyatakan tidak ada hubungan hanya karena korelasi linear mendekati nol.</p>
</details>
<details>
<summary><h3>E. Merancang langkah lanjutan menuju uji kausal</h3></summary>
<p><strong>Catatan:</strong> Pembaca menyusun rencana lanjutan yang menghubungkan pertanyaan korelasional dengan desain untuk mengestimasi efek kausal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengusulkan langkah penelitian yang mendefinisikan intervensi, hasil, kelompok pembanding, dan strategi identifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Definisikan intervensi yang dapat diterapkan serta hasil yang diukur pada horizon waktu tertentu.</li>
  <li>Rencanakan pengacakan, bila layak, untuk membentuk kelompok pembanding yang sebanding.</li>
  <li>Praspesifikasikan estimand, ukuran sampel, hasil utama, dan analisis sensitivitas terhadap asumsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efek perlakuan rata-rata dapat ditulis $\operatorname{ATE}=E[Y(1)-Y(0)]$ untuk populasi sasaran yang ditentukan (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan estimand sebagai selisih rerata hasil potensial, $E[Y(1)-Y(0)]$, sebelum memilih desain. Jika pengacakan tidak layak, jelaskan strategi pengendalian perancu dan asumsi identifikasinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk program belajar, tetapkan perlakuan 2 jam bimbingan tambahan per minggu dan bandingkan rerata nilai akhir pada kelompok yang dialokasikan secara acak. <strong>Latihan pembaca (17E):</strong> Rancang pertanyaan uji kausal untuk pesan pengingat yang menargetkan kehadiran 80 pasien selama empat minggu.</p>
<h4>Batas Cakupan</h4>
<p>Rencana desain tidak menjamin identifikasi bila pelaksanaan atau asumsi analisis gagal.</p>
<h4>Keterkaitan</h4>
<p>Langkah ini menyiapkan penggunaan regresi linier dalam Buku 19-21 untuk analisis yang sesuai desain.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap penambahan kovariat pada regresi otomatis menghilangkan seluruh perancu.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian Kasus Iklan dan Penjualan</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mengaudit hubungan iklan dan penjualan bulanan serta membatasi kesimpulan korelasional ketika musim, tren, dan kejenuhan mungkin berpengaruh.</p>
<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai kajian kasus iklan dan penjualan.</p>
<details>
<summary><h3>A. Audit data iklan dan penjualan bulanan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa keselarasan periode, satuan, kelengkapan, dan urutan pencatatan biaya iklan serta penjualan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyiapkan pasangan observasi bulanan yang sebanding sebelum menghitung korelasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Cocokkan bulan, mata uang, dan cakupan wilayah pada kedua tabel.</li>
  <li>Tandai bulan hilang serta perubahan metode pencatatan sebelum analisis.</li>
  <li>Periksa apakah biaya iklan dan penjualan merujuk periode pengukuran sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan observasi bulanan ditulis $(x_i,y_i)$ untuk iklan dan penjualan bulan ke-$i$ (Devore, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun satu baris per bulan dengan kolom bulan, iklan, dan penjualan; tetapkan satuan juta rupiah untuk kedua variabel jika sesuai sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memuat 12 bulan, sehingga ukuran sampelnya $n=12$ dan derajat bebas untuk uji korelasi adalah $10$. <strong>Latihan pembaca (18A):</strong> Tiga catatan iklan berturut-turut adalah 12, 15, dan 18 juta rupiah, sedangkan penjualannya 40, 43, dan 47 juta rupiah; susun pasangan observasi berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Audit ini tidak membuktikan bahwa pencatatan mencakup seluruh faktor yang memengaruhi penjualan.</p>
<h4>Keterkaitan</h4>
<p>Data yang telah diaudit dapat menjadi masukan bagi model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan iklan bulanan dengan penjualan kuartalan tanpa menyelaraskan periode menghasilkan pasangan yang tidak sebanding.</p>
</details>
<details>
<summary><h3>B. Menghitung dan memverifikasi seluruh indikator</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih perhitungan korelasi Pearson, koefisien determinasi, uji t, interval Fisher, dan korelasi peringkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi keluaran perangkat lunak dengan indikator yang dihitung secara konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan tanda korelasi dengan arah pola pada diagram pencar.</li>
  <li>Periksa jumlah pasangan lengkap sebelum menerima hasil perhitungan.</li>
  <li>Simpan presisi keluaran antara agar pembulatan tidak mengubah kesimpulan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi sampel Pearson dinotasikan $r=s_{xy}/(s_xs_y)$, dengan $s_{xy}$ kovarians sampel (Moore, McCabe &amp; Craig, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji korelasi, hitung $t=r\sqrt{(n-2)/(1-r^2)}$ dengan derajat bebas $n-2$; interval Fisher menggunakan $z=\operatorname{atanh}(r)$ dan galat baku $1/\sqrt{n-3}$ (syarat: $n \ge 4$ dan $|r| \neq 1$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset E, $r=0{,}9987$, $R^2=0{,}9973$, $t=60{,}9115$ dengan $df=10$, dan SK 95% Fisher adalah $[0{,}9950; 0{,}9996]$; $\rho_s=1{,}0000$. <strong>Latihan pembaca (18B):</strong> Untuk Dataset F, bandingkan korelasi peringkat eksak 0,9756 dengan rumus pintas 0,9762 ketika jumlah kuadrat selisih peringkat 2,00.</p>
<h4>Batas Cakupan</h4>
<p>Indikator korelasi ini merangkum asosiasi pasangan data, bukan besaran efek kausal iklan.</p>
<h4>Keterkaitan</h4>
<p>Indikator yang diverifikasi dapat dibandingkan dengan estimasi kemiringan dalam model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $R^2$ dengan persentase penjualan yang disebabkan iklan mengubah ukuran asosiasi menjadi klaim kausal.</p>
</details>
<details>
<summary><h3>C. Menguji efek musim dan tren waktu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah korelasi bulanan ikut mencerminkan musim berulang atau kecenderungan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan asosiasi iklan-penjualan dari pola bersama yang muncul seiring waktu.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Plotkan kedua seri terhadap bulan untuk mengamati kenaikan bersama.</li>
  <li>Bandingkan korelasi sebelum dan sesudah penyesuaian pola kalender.</li>
  <li>Catat bulan promosi khusus yang dapat mengubah hubungan teramati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi parsial antara iklan $X$ dan penjualan $Y$ dengan waktu $T$ dikendalikan dinotasikan $r_{XY\cdot T}$ (Walpole dkk., 2017).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung korelasi antara residual iklan dan residual penjualan setelah masing-masing diregresikan pada waktu; bandingkan hasilnya dengan korelasi mentah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dataset E memiliki $r=0{,}9987$, tetapi nilai itu sendiri tidak menunjukkan apakah tren waktu turut menaikkan kedua seri. <strong>Latihan pembaca (18C):</strong> Untuk data hipotetis enam bulan, iklan berurutan 10, 12, 14, 16, 18, 20 dan penjualan 30, 33, 35, 38, 40, 43; sebutkan pemeriksaan tren pertama yang akan dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak mengidentifikasi efek musiman tanpa informasi kalender dan rancangan pengukuran yang memadai.</p>
<h4>Keterkaitan</h4>
<p>Pola waktu yang terdeteksi dapat memotivasi perluasan model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan kenaikan bersama selama setahun sebagai dampak iklan mengabaikan tren waktu yang mungkin sama-sama memengaruhi seri.</p>
</details>
<details>
<summary><h3>D. Peringatan efek jenuh dan ekstrapolasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengingatkan bahwa respons penjualan dapat melandai pada belanja iklan tinggi dan pola teramati tidak otomatis berlaku di luar data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali batas interpretasi korelasi ketika hubungan melengkung atau prediksi melampaui rentang pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Tinjau diagram pencar untuk perubahan kemiringan pada belanja tinggi.</li>
  <li>Tandai rentang iklan yang benar-benar tercakup oleh pengamatan bulanan.</li>
  <li>Bandingkan korelasi dengan pola lokal sebelum membuat rekomendasi anggaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ekstrapolasi adalah penggunaan pola terestimasi pada nilai prediktor di luar rentang pengamatan, misalnya nilai $x$ lebih kecil dari $\min(x_i)$ (Casella &amp; Berger, 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat rentang teramati $[x_{\min},x_{\max}]$ dan bandingkan dengan nilai iklan sasaran; nilai di luar rentang menandai ekstrapolasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Dataset E ($n=12$, $r=0{,}9987$), jika data observasi hanya mencakup anggaran iklan $10$ sampai $25$ juta rupiah per bulan, maka memproyeksikan penjualan pada anggaran $40$ juta rupiah merupakan ekstrapolasi di luar rentang data yang rentan terhadap efek jenuh. <strong>Latihan pembaca (18D):</strong> Jika pengamatan iklan berkisar 5 hingga 25 juta rupiah, tentukan apakah perkiraan pada 30 juta merupakan ekstrapolasi.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi dan rentang data saja tidak menentukan titik jenuh atau respons kausal terhadap tambahan belanja.</p>
<h4>Keterkaitan</h4>
<p>Bentuk hubungan dan batas prediksi dapat dikaji lebih lanjut melalui model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang pola korelasi tinggi ke tingkat iklan yang belum diamati dapat menghasilkan proyeksi penjualan yang tidak teruji.</p>
</details>
<details>
<summary><h3>E. Daftar periksa final dan ringkasan eksekutif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan data, indikator, pola waktu, dan batas klaim untuk pelaporan kepada pengambil keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun ringkasan hasil yang akurat, transparan, dan tidak melebih-lebihkan makna korelasi.</p>
<h4>Poin bahasan</h4>
<ul>
  <li>Laporkan ukuran sampel, satuan, periode, dan metode korelasi yang digunakan.</li>
  <li>Sertakan interval ketidakpastian bersama estimasi korelasi utama.</li>
  <li>Pisahkan temuan statistik dari rekomendasi bisnis yang memerlukan bukti tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ringkasan eksekutif menyatakan estimasi asosiasi sebagai $r$ beserta ukuran sampel $n$ dan konteks pengukurannya (Wasserstein &amp; Lazar, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun laporan dengan urutan data dan periode, estimasi serta interval, pemeriksaan pola, lalu keterbatasan interpretasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ringkasan Dataset E dapat menyebut $n=12$, $r=0{,}9987$, dan SK 95% Fisher $[0{,}9950; 0{,}9996]$, tanpa menyatakan sebab-akibat. <strong>Latihan pembaca (18E):</strong> Tulis satu kalimat ringkasan untuk sampel hipotetis 15 bulan dengan $r=0{,}72$ dan SK 95% $[0{,}31; 0{,}89]$.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan statistik tidak menggantikan evaluasi biaya, keuntungan, atau rancangan eksperimen.</p>
<h4>Keterkaitan</h4>
<p>Ringkasan dapat menjadi pengantar bagi analisis koefisien dan prediksi model regresi linier pada Buku 19-21.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut korelasi tinggi sebagai bukti keberhasilan iklan tanpa menyertakan konteks, ketidakpastian, dan batas data.</p>
</details>
</details>

<h2>Daftar Rujukan</h2>
<ol>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (Edisi ke-2). Duxbury / Cengage Learning.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (Edisi ke-9). Cengage Learning.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (Edisi ke-8). Pearson.</li>
  <li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). W. H. Freeman.</li>
  <li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2017). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Pearson.</li>
  <li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. <em>The American Statistician</em>, 70(2), 129–133.</li>
</ol>
