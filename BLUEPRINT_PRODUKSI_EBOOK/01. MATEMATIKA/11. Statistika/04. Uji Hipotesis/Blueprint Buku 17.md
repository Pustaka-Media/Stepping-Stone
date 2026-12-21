<h1>Uji Hipotesis untuk Proporsi dan Perbandingan Dua Sampel</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> uji untuk satu proporsi (skor <em>z</em>, koreksi kesinambungan Yates, dan eksak binomial), beda dua proporsi bebas (skor <em>z</em>, uji gabung proporsi / &chi;&sup2; Pearson 2&times;2, dan eksak Fisher), beda dua proporsi berpasangan (McNemar dan varian eksak), penentuan ukuran sampel, besar efek, serta interpretasi keputusan. Beda dua rerata kontinu dan uji rasio varians dua sampel menjadi milik Buku 16; tabel kontingensi lebih dari 2&times;2 dan metode nonparametrik menjadi milik rumpun 07; regresi logistik dan model linier menjadi milik rumpun 05.</p>

<details>
<summary><h2>Bab 1: Landasan Uji Hipotesis untuk Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan kerangka inferensi bagi data biner bernilai sukses-gagal, membedakan parameter populasi $\pi$ dari proporsi sampel $\hat{p}$, serta menetapkan batas cakupan terhadap rata-rata dan tabel kontingensi umum [S1][S2].</p>
  <details>
  <summary><h3>A. Peubah Bernoulli, cacah Binomial, dan proporsi sampel</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan bagaimana data biner i.i.d. menghasilkan statistik cacah $X$ dan proporsi $\hat{p}=X/n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter populasi $\pi\in(0,1)$ dari statistik sampel $\hat{p}$ beserta momen eksaknya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Percobaan Bernoulli bebas dengan peluang sukses tetap $\pi$</li>
    <li>Sebaran cacah sukses $X\sim\text{Binomial}(n,\pi)$</li>
    <li>Momen proporsi $E[\hat{p}]=\pi$ dan $\text{Var}(\hat{p})=\pi(1-\pi)/n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $Y_1,\dots,Y_n\stackrel{\text{i.i.d.}}{\sim}\text{Bernoulli}(\pi)$, berlaku $X=\sum_{i=1}^n Y_i\sim\text{Binomial}(n,\pi)$ dan $\hat{p}=X/n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan momen linier: $E[\hat{p}]=\pi$ dan $\text{Var}(\hat{p})=\pi(1-\pi)/n$. Galat baku di bawah $H_0:\pi=\pi_0$ adalah $\text{SE}_0=\sqrt{\pi_0(1-\pi_0)/n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 42 dari 60 peserta lulus memberi $\hat{p}=0{,}70$; pada $\pi_0=0{,}60$, $\text{SE}_0=\sqrt{0{,}24/60}=0{,}0632$. Latihan: hitung $\text{SE}_0$ untuk $n=25, 100, 400$ pada $\pi_0=0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji percobaan bebas berpeluang konstan; data klaster atau overdispersi berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi uji skor $z$ satu sampel Bab 2 dan uji eksak binomial Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai simpangan baku sampel $\sqrt{\hat{p}(1-\hat{p})/n}$ untuk uji $H_0:\pi=\pi_0$ alih-alih $\sqrt{\pi_0(1-\pi_0)/n}$.</p>
  </details>
  <details>
  <summary><h3>B. Perumusan hipotesis nol dan alternatif proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur pernyataan $H_0$ dan $H_1$ satu sisi maupun dua sisi pada parameter $\pi$ dan selisih $\pi_1-\pi_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan klaim kelulusan, pangsa pasar, atau efektivitas terapi ke hipotesis parametrik tepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $H_0:\pi=\pi_0$ vs $H_1:\pi\neq\pi_0$, $\pi>\pi_0$, atau $\pi\lt\pi_0$</li>
    <li>Perbandingan dua populasi $H_0:\pi_1-\pi_2=\Delta_0$</li>
    <li>Penetapan arah alternatif sebelum melihat data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tunggal $\pi_0\in(0,1)$; selisih dua proporsi $\Delta=\pi_1-\pi_2\in(-1,1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan arah klaim substantif dan tingkat signifikansi $\alpha$ terlebih dahulu; tuliskan $H_0$ selalu memuat kesamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim "cacat produksi di bawah 5 persen" ditulis $H_0:\pi=0{,}05$ vs $H_1:\pi\lt 0{,}05$. Latihan: rumuskan hipotesis untuk keunggulan konversi versi B terhadap versi A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas margin non-inferioritas klinis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kerangka keputusan bagi Bab 2 hingga Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alternatif satu sisi setelah melihat tanda selisih pada sampel.</p>
  </details>
  <details>
  <summary><h3>C. Tiga keluarga uji asimtotik: Skor, Wald, dan Rasio Kemungkinan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan uji skor (Rao), uji Wald, dan uji rasio kemungkinan ($G^2$) untuk satu proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan titik evaluasi galat baku pada ketiga statistik beserta akurasinya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skor mengevaluasi galat baku pada $\pi_0$</li>
    <li>Uji Wald mengevaluasi galat baku pada $\hat{p}$</li>
    <li>Uji rasio kemungkinan $G^2=2\sum O\ln(O/E)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z_S=\frac{\hat{p}-\pi_0}{\sqrt{\pi_0(1-\pi_0)/n}}$, $z_W=\frac{\hat{p}-\pi_0}{\sqrt{\hat{p}(1-\hat{p})/n}}$, $G^2=2[x\ln(\hat{p}/\pi_0)+(n-x)\ln((1-\hat{p})/(1-\pi_0))]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan uji skor untuk pengujian proporsi karena galat baku di $H_0$ mengendalikan galat tipe I lebih stabil dari Wald.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=14, n=20, \pi_0=0{,}50$: $z_S=1{,}789$, $z_W=1{,}952$. Latihan: hitung $G^2$ dan bandingkan $\sqrt{G^2}$ terhadap $z_S$.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi teori maksimum likelihood umum menjadi milik Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pilihan statistik skor pada Bab 2 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai statistik Wald saat $\hat{p}=0$ atau $\hat{p}=1$ sehingga penyebut bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria kecukupan sampel untuk hampiran normal binomial</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi aturan $n\pi_0\ge 5$ atau $n\pi_0\ge 10$ dari kecondongan sebaran binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan harus beralih ke koreksi kesinambungan atau uji eksak binomial [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecondongan $\gamma_1=(1-2\pi)/\sqrt{n\pi(1-\pi)}$</li>
    <li>Syarat $n\pi_0\ge 10$ dan $n(1-\pi_0)\ge 10$</li>
    <li>Keruntuhan hampiran pada $\pi_0$ ekstrem dekat 0 atau 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria baku hampiran normal stabil: $\min(n\pi_0,\, n(1-\pi_0))\ge 10$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $n\pi_0$ dan $n(1-\pi_0)$ sebelum uji $z$; bila kurang dari 5 wajib pakai uji eksak (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=80, \pi_0=0{,}05$ memberi $n\pi_0=4\lt 5$ sehingga uji $z$ tak layak. Latihan: cari $n$ minimum untuk $\pi_0=0{,}02$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu sampel; kriteria dua sampel ada di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas normalitas ke Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan "$n\ge 30$ otomatis normal" tanpa mengecek nilai $n\pi_0$.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap uji rata-rata, varians, dan tabel r kali c</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ruang lingkup buku ini dari Buku 16, Rumpun 05, dan Rumpun 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan persoalan kontinu atau multi-kelompok ke buku yang tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku ini mencakup tabel $2\times 1$ dan $2\times 2$</li>
    <li>Beda dua rata-rata dan varians menjadi milik Buku 16</li>
    <li>Tabel lebih dari $2\times 2$ menjadi milik Rumpun 07</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur data sasaran: respons biner untuk 1 populasi, 2 populasi bebas, atau 2 kondisi berpasangan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa skala variabel (biner vs kontinu) dan jumlah kelompok (1, 2, atau $\ge 3$) sebelum memilih uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan kelulusan 3 metode ajar ($2\times 3$) dirujuk ke Rumpun 07; berat badan 2 kelompok ke Buku 16. Latihan: petakan empat skenario riset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi logistik atau model linier umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan awal buku sebelum masuk Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan tiga uji $z$ berpasangan terpisah untuk tiga kelompok tanpa koreksi uji jamak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Uji Proporsi Satu Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas uji skor $z$ satu proporsi, dualitas dengan selang kepercayaan Wilson (1927), sensitivitas terhadap $\pi_0$, serta daya uji awal [S1][S4].</p>
  <details>
  <summary><h3>A. Statistik uji skor z satu sampel dan ekuivalensi khi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk $z=(\hat{p}-\pi_0)/\sqrt{\pi_0(1-\pi_0)/n}$ dan identitas $z^2=\chi^2_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung statistik skor satu proporsi dan mencocokkannya dengan $\chi^2$ Pearson $2\times 1$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standardisasi $X$ memakai $\pi_0$</li>
    <li>Evaluasi varians di bawah $H_0$</li>
    <li>Kesetaraan $z^2=\sum(O_i-E_i)^2/E_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z=\frac{\hat{p}-\pi_0}{\sqrt{\pi_0(1-\pi_0)/n}}\xrightarrow{d}N(0,1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $\hat{p}-\pi_0$ dengan $\text{SE}_0$ lalu bandingkan terhadap kuantil normal baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $58/100$ puas vs $\pi_0=0{,}50$ memberi $z=1{,}60$, $p_{\text{2sisi}}=0{,}1096$, dan $z^2=2{,}56=\chi^2$. Latihan: cek identitas untuk $72/120$ vs $\pi_0=0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan $\min(n\pi_0,n(1-\pi_0))\ge 10$.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1C ke prosedur hitung penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $\pi_0$ dengan $\hat{p}$ pada penyebut galat baku uji.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur lima langkah pengujian satu sisi dan dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja terstandar untuk mengambil keputusan dari uji proporsi satu sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai-$p$ sesuai arah ekor dan menulis kesimpulan tepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan $H_0/H_1$ dan $\alpha$</li>
    <li>Pemeriksaan syarat kecukupan cacah</li>
    <li>Nilai-$p$: $1-\Phi(z)$, $\Phi(z)$, atau $2[1-\Phi(|z|)]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ekor nilai-$p$: kanan $1-\Phi(z)$, kiri $\Phi(z)$, dua sisi $2[1-\Phi(|z|)]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti 5 langkah berurutan dan laporkan kesimpulan dalam konteks bahasa masalah tanpa mengklaim $H_0$ terbukti benar mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $18/200$ faktur salah vs $H_1:\pi>0{,}05$: $z=2{,}595, p=0{,}0047$ (tolak $H_0$). Latihan: ulangi untuk $H_1:\pi\lt 0{,}12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian sekuensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2A dengan interpretasi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai-$p$ satu sisi untuk klaim dua sisi.</p>
  </details>
  <details>
  <summary><h3>C. Dualitas uji skor dengan selang kepercayaan Wilson (1927)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selang kepercayaan skor Wilson dengan membalik $|z|\le z_{1-\alpha/2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang Wilson yang selalu berada di dalam $[0,1]$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kuadrat $(\hat{p}-\pi)^2=z^2\pi(1-\pi)/n$</li>
    <li>Pergeseran pusat menuju $0{,}50$</li>
    <li>Stabilitas cakupan dibanding Wald</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilson: $\frac{\hat{p}+z^2/(2n)\pm z\sqrt{\hat{p}(1-\hat{p})/n+z^2/(4n^2)}}{1+z^2/n}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai $\pi_0$ masuk selang Wilson $95$ persen jika dan hanya jika uji skor dua sisi gagal menolak pada $\alpha=0{,}05$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=1, n=10$: Wald $[-0{,}086;\,0{,}286]$ (invalid), Wilson $[0{,}018;\,0{,}404]$ (valid). Latihan: hitung selang Wilson $95$ persen bagi $x=18, n=200$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci selang Jeffreys.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan uji skor Bab 2A dengan besar efek Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek uji skor memakai selang Wald klasik sehingga batas bawah negatif.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas hasil uji terhadap pergeseran nilai nol pi0</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kelengkungan $z(\pi_0)$ saat target nol digeser mendekati 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas $\pi_0$ yang membalik putusan signifikansi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians maksimum di $\pi_0=0{,}50$</li>
    <li>Kenaikan curam $|z|$ dekat batas 0 dan 1</li>
    <li>Ujung selang Wilson sebagai titik impas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan $z(\pi_0)$ membesar tajam ketika $\pi_0\to 0^+$ atau $\pi_0\to 1^-$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji sensitivitas pada tiga nilai target $\pi_0$ relevan untuk menguji ketahanan keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5/100$ terhadap $\pi_0=0{,}02$ memberi $z=2{,}14$; terhadap $\pi_0=0{,}08$ memberi $z=-1{,}11$. Latihan: cari $\pi_0$ di atas $0{,}05$ tempat $z=-1{,}96$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran sampel tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam dualitas Wilson Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pergeseran $\pi_0$ sebesar $+0{,}03$ dan $-0{,}03$ simetris pada nilai $|z|$.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan daya uji awal pada satu proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perhitungan daya $1-\beta$ untuk mendeteksi nilai alternatif spesifik $\pi_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah sampel $n$ cukup peka menangkap selisih bermakna [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian $\text{SE}_1=\sqrt{\pi_1(1-\pi_1)/n}$ di bawah $H_1$</li>
    <li>Titik kritis pada skala proporsi</li>
    <li>Makna daya rendah bagi hasil tak signifikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya satu sisi atas: $\Phi\!\left(\frac{\pi_1-\pi_0-z_{1-\alpha}\text{SE}_0}{\text{SE}_1}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi daya sebelum menilai hasil gagal menolak $H_0$ sebagai bukti ketiadaan efek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\pi_0=0{,}50, \pi_1=0{,}60, n=100, \alpha=0{,}05$ satu sisi memberi daya $0{,}641$. Latihan: hitung kenaikan daya saat $n=200$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian balik nilai $n$ ada di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B ke perencanaan ukuran sampel Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\text{SE}_0$ di penyebut rumus daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Uji Proporsi dengan Koreksi Kesinambungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergeseran Yates $\pm 0{,}5/n$ saat peubah diskret Binomial dihampiri distribusi normal kontinu, termasuk evaluasi konservatismenya [S1][S2].</p>
  <details>
  <summary><h3>A. Alasan geometris pergeseran setengah satuan</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan perluasan batang diskret $x$ menjadi $[x-0{,}5,\,x+0{,}5]$ pada kurva normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah pergeseran sesuai ekor peluang yang dihitung [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perluasan interval kontinu setengah satuan</li>
    <li>Peluang kanan $x-0{,}5$ dan kiri $x+0{,}5$</li>
    <li>Rumus $z_{cc}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z_{cc}=\frac{|\hat{p}-\pi_0|-1/(2n)}{\sqrt{\pi_0(1-\pi_0)/n}}$ (nol jika $|\hat{p}-\pi_0|\le 1/(2n)$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan $0{,}5$ dari $|x-n\pi_0|$ sebelum membagi dengan $\sqrt{n\pi_0(1-\pi_0)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=16, n=25, \pi_0=0{,}50$: $z=1{,}40$, $z_{cc}=1{,}20$ ($p_{\text{1sisi}}=0{,}115$ vs eksak $0{,}1148$). Latihan: hitung untuk $x=8, n=25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu proporsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1D dengan uji eksak Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $+0{,}5$ alih-alih menguranginya.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan nilai p terkoreksi terhadap eksak binomial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi nilai-$p$ normal biasa, terkoreksi, dan eksak binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan koreksi $\pm 0{,}5$ memperbaiki hampiran [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi tinggi di $\pi_0=0{,}50$</li>
    <li>Sifat konservatif pada $\pi_0$ miring</li>
    <li>Peluruhan efek $1/(2n)$ saat $n$ besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n$ kecil, koreksi Yates cenderung menekan laju galat tipe I di bawah $\alpha$ nominal [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tiga nilai-$p$ berdampingan untuk memeriksa jarak terhadap batas eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=20, \pi_0=0{,}20, x=8$: eksak $0{,}0321$, biasa $0{,}0127$, terkoreksi $0{,}0256$. Latihan: ulangi pada $n=100, x=28$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci nilai-$p$ mid-$p$ (ada di Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira koreksi Yates pasti sama persis dengan binomial eksak.</p>
  </details>
  <details>
  <summary><h3>C. Aturan keputusan ketika koreksi mengubah signifikansi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus batas di mana uji biasa dan terkoreksi memberi putusan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk uji eksak sebagai penentu akhir kasus abu-abu [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona sensitif $p\in[0{,}04;\,0{,}06]$</li>
    <li>Larangan memilih metode pasca-data</li>
    <li>Peran eksak binomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $p_{\text{biasa}}\lt\alpha\lt p_{cc}$, hitung nilai-$p$ eksak binomial sebagai penentu [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan prosedur sejak awal agar terhindar dari pemilihan hasil menguntungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=31, n=50, \pi_0=0{,}50$: biasa $0{,}0448$, terkoreksi $0{,}0599$, eksak $0{,}0595$. Latihan: cari $x$ minimum signifikan eksak satu sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan jurnal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kejujuran pelaporan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus koreksi hanya agar $p$ turun di bawah $0{,}05$.</p>
  </details>
  <details>
  <summary><h3>D. Debat modern tentang koreksi Yates pada sampel besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa literatur mutakhir lebih memprioritaskan uji skor tanpa koreksi pada $n$ besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang trade-off konservatisme versus daya uji [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Osilasi tipe I uji skor di sekitar $\alpha$</li>
    <li>Kehilangan daya akibat koreksi berlebihan</li>
    <li>Akses mudah komputasi eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada era perangkat lunak, koreksi $0{,}5$ kehilangan urgensi dibanding uji eksak langsung [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai skor biasa bila $n\pi_0(1-\pi_0)\ge 10$ dan eksak/mid-$p$ bila kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=500, \pi_0=0{,}50$, koreksi $1/(2n)=0{,}001$ hanya menggeser $z$ sebesar $0{,}045$. Latihan: hitung untuk $n=1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debat uji Barnard.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan pilihan alat di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan koreksi Yates pada $n=10.000$.</p>
  </details>
  <details>
  <summary><h3>E. Selang kepercayaan Wilson terkoreksi kesinambungan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan inversi $|\hat{p}-\pi|-1/(2n)\le z\sqrt{\pi(1-\pi)/n}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan uji $z_{cc}$ dengan selang Wilson terkoreksi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran $\pm 1/(2n)$ pada kedua batas</li>
    <li>Pelebaran selang dibanding Wilson baku</li>
    <li>Penjagaan rentang $[0,1]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas Wilson-cc (Fleiss dkk., 2003) sedikit lebih lebar dan koheren dengan uji $z_{cc}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $x=0$ batas bawah bernilai tepat $0$; bila $x=n$ batas atas bernilai tepat $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x=3, n=20$, Wilson baku $[0{,}052;\,0{,}360]$, versi terkoreksi lebih lebar di kedua ujung. Latihan: cek inklusi $\pi_0=0{,}35$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu proporsi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji memakai $z_{cc}$ tetapi melapor selang Wilson tanpa koreksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Uji Beda Dua Proporsi Independen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perbandingan dua sampel binomial bebas: tabel $2\times 2$, galat baku gabungan vs tak-gabungan, koreksi Yates dua sampel, serta ukuran risiko relatif [S1][S2].</p>
  <details>
  <summary><h3>A. Struktur dua sampel binomial bebas dan selisih proporsi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan $X_1\sim\text{Bin}(n_1,\pi_1)$ dan $X_2\sim\text{Bin}(n_2,\pi_2)$ yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel $2\times 2$ dan menurunkan varians selisih $\hat{p}_1-\hat{p}_2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebebasan subjek antar-kelompok</li>
    <li>Estimator $\hat{\Delta}=\hat{p}_1-\hat{p}_2$</li>
    <li>Penjumlahan varians $\pi_1(1-\pi_1)/n_1+\pi_2(1-\pi_2)/n_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[\hat{p}_1-\hat{p}_2]=\pi_1-\pi_2$; $\text{Var}=\frac{\pi_1(1-\pi_1)}{n_1}+\frac{\pi_2(1-\pi_2)}{n_2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketiadaan subjek ganda di kedua kelompok; bila berpasangan pindah ke Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vaksin A $18/120$ vs B $30/120$ memberi $\hat{\Delta}=-0{,}10$. Latihan: lengkapi tabel $2\times 2$ beserta margin.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dua kelompok bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan kedua varians alih-alih menjumlahkannya.</p>
  </details>
  <details>
  <summary><h3>B. Uji z dua proporsi dengan galat baku gabungan di bawah H0</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan proporsi gabungan $\bar{p}$ untuk menguji $H_0:\pi_1=\pi_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{p}$ dan statistik skor dua sampel [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\bar{p}=(x_1+x_2)/(n_1+n_2)$</li>
    <li>$\text{SE}_{\text{pool}}=\sqrt{\bar{p}(1-\bar{p})(1/n_1+1/n_2)}$</li>
    <li>Pengecekan keempat sel harapan $\ge 5$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z=\frac{\hat{p}_1-\hat{p}_2}{\sqrt{\bar{p}(1-\bar{p})(1/n_1+1/n_2)}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{p}$ dari total sukses dibagi total pengamatan sebelum mengevaluasi galat baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $18/120$ vs $30/120$: $\bar{p}=0{,}20$, $\text{SE}=0{,}05164$, $z=-1{,}936$ ($p_{\text{2sisi}}=0{,}0528$). Latihan: ulangi bila $n_2=240, x_2=60$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bagi $\Delta_0=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke $z^2=\chi^2_1$ pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan $\hat{p}_1$ dan $\hat{p}_2$ secara polos saat $n_1\neq n_2$.</p>
  </details>
  <details>
  <summary><h3>C. Galat baku gabungan uji versus galat baku tak-gabungan selang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan $\text{SE}_{\text{pool}}$ (uji) dan $\text{SE}_{\text{unpool}}$ (selang Wald).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih galat baku yang konsisten dengan tujuan inferensi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi kesamaan di $H_0$ untuk uji</li>
    <li>Ketiadaan asumsi kesamaan untuk selang</li>
    <li>Sumber perbedaan tipis putusan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang Wald: $(\hat{p}_1-\hat{p}_2)\pm z_{1-\alpha/2}\sqrt{\frac{\hat{p}_1(1-\hat{p}_1)}{n_1}+\frac{\hat{p}_2(1-\hat{p}_2)}{n_2}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai gabungan hanya untuk uji $H_0:\pi_1=\pi_2$; pakai tak-gabungan untuk selang kepercayaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data vaksin memberi $\text{SE}_{\text{unpool}}=0{,}05123$, SK $95$ persen $[-0{,}2004;\,0{,}0004]$. Latihan: bandingkan kedua SE pada $10/20$ vs $90/100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Miettinen-Nurminen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan interpretasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\text{SE}_{\text{pool}}$ untuk selang kepercayaan selisih proporsi.</p>
  </details>
  <details>
  <summary><h3>D. Uji hipotesis selisih non-nol (pi1 - pi2 = Delta0)</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi statistik uji untuk ambang keunggulan atau margin $\Delta_0\neq 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji Wald terhadap selisih tak nol [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan $H_0:\pi_1-\pi_2=\Delta_0$</li>
    <li>Pemakaian galat baku tak-gabungan</li>
    <li>Alasan $\bar{p}$ tidak berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z=\frac{(\hat{p}_1-\hat{p}_2)-\Delta_0}{\sqrt{\hat{p}_1(1-\hat{p}_1)/n_1+\hat{p}_2(1-\hat{p}_2)/n_2}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan $\Delta_0$ di pembilang dan gunakan galat baku masing-masing sampel di penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\hat{p}_1=0{,}82, \hat{p}_2=0{,}72$ ($n=200$), $\Delta_0=0{,}05$ memberi $z=1{,}197, p_{\text{1sisi}}=0{,}116$. Latihan: ulangi untuk $\Delta_0=0{,}03$.</p>
  <h4>Batas Cakupan</h4>
  <p>Regulasi klinis non-inferioritas di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai $\bar{p}$ gabungan saat $\Delta_0\neq 0$.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi kesinambungan Yates untuk dua proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan koreksi $\frac{1}{2}(1/n_1+1/n_2)$ pada perbandingan dua sampel bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $z_{cc}$ dua sampel dan mencocokkannya dengan $\chi^2_{\text{Yates}}$ [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi skala proporsi $\frac{1}{2}(1/n_1+1/n_2)$</li>
    <li>Padanan $|ad-bc|-N/2$</li>
    <li>Sifat konservatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$z_{cc}=\frac{|\hat{p}_1-\hat{p}_2|-\frac{1}{2}(1/n_1+1/n_2)}{\sqrt{\bar{p}(1-\bar{p})(1/n_1+1/n_2)}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila selisih lebih kecil dari suku koreksi, tetapkan $z_{cc}=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data vaksin: koreksi $0{,}00833$, $|z_{cc}|=1{,}775$, $p_{\text{2sisi}}=0{,}0759$, $z_{cc}^2=3{,}151$. Latihan: cek identitas dengan tabel $(a,b;c,d)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel $2\times 2$ independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koreksi satu sampel $1/(2n)$ pada dua proporsi.</p>
  </details>
  <details>
  <summary><h3>F. Rasio risiko (RR) dan rasio peluang (OR) sebagai pelengkap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ukuran asosiasi relatif di samping selisih absolut $\hat{p}_1-\hat{p}_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $RR$ dan $OR$ tanpa mencampuradukkannya dengan statistik uji $z$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $RR=\hat{p}_1/\hat{p}_2$</li>
    <li>Rumus $OR=ad/(bc)$</li>
    <li>Perbedaan penafsiran pada kejadian jarang vs umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel $(a,b;\,c,d)$: $RR=\frac{a/(a+b)}{c/(c+d)}$ dan $OR=\frac{ad}{bc}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan proporsi dasar bersama metrik relatif agar skala klinis tidak terdistorsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0{,}002$ vs $0{,}001$ memberi $\Delta=-0{,}001$ tetapi $RR=0{,}50$. Latihan: hitung $RR$ dan $OR$ data vaksin ($18/120$ vs $30/120$).</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi logistik berada di Rumpun 05 dan 07.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap interpretasi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut $OR$ sebagai "kemungkinan kali lipat" saat kejadian tidak jarang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Uji Gabung Proporsi dan Kesetaraan Khi-Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas estimasi proporsi gabungan $\bar{p}$, pembuktian aljabar $z^2=\chi^2_1$ tabel $2\times 2$, serta bahaya paradoks Simpson [S1][S2].</p>
  <details>
  <summary><h3>A. Konsep pooling proporsi sebagai MLE di bawah H0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa $\bar{p}=(x_1+x_2)/(n_1+n_2)$ memaksimumkan likelihood gabungan saat $\pi_1=\pi_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bobot proporsional sampel pada $\bar{p}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Likelihood bersama pada kendala $\pi_1=\pi_2=\pi$</li>
    <li>Solusi turunan log-likelihood</li>
    <li>Bobot ukuran sampel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{p}=\frac{x_1+x_2}{n_1+n_2}=\frac{n_1\hat{p}_1+n_2\hat{p}_2}{n_1+n_2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai $\bar{p}$ hanya untuk membentuk nilai harapan di bawah hipotesis nol kesamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $8/10$ dan $36/90$ memberi $\bar{p}=44/100=0{,}44$, bukan $0{,}60$. Latihan: buktikan reduksi ke rata-rata polos saat $n_1=n_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Meta-analisis efek acak di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar matematis Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data subkelompok heterogen tanpa pengecekan.</p>
  </details>
  <details>
  <summary><h3>B. Bukti kesetaraan z kuadrat dengan khi-kuadrat Pearson 2x2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas eksak $z^2=\chi^2=\frac{N(ad-bc)^2}{(a+b)(c+d)(a+c)(b+d)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu beralih antara skor $z$ dan $\chi^2_1$ untuk verifikasi hitung [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih seragam $|O_{ij}-E_{ij}|=\frac{n_1n_2}{N}|\hat{p}_1-\hat{p}_2|$</li>
    <li>Rumus cepat determinan tabel $2\times 2$</li>
    <li>Batas dua sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\chi^2=z^2=\frac{N(ad-bc)^2}{(a+b)(c+d)(a+c)(b+d)}\xrightarrow{d}\chi^2_1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus determinan untuk memeriksa hasil uji $z$ secara silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(18,102;\,30,90)$ memberi $\chi^2=3{,}750=(-1{,}9365)^2$. Latihan: cek identitas untuk $(10,40;\,20,30)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku dua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4B ke distribusi $\chi^2_1$.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai-$p$ satu sisi $z$ dengan nilai-$p$ $\chi^2_1$.</p>
  </details>
  <details>
  <summary><h3>C. Paradoks Simpson: bahaya penggabungan subkelompok heterogen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penggabungan dua strata berbeda dapat membalik arah keunggulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi variabel perancu sebelum menjalankan pooling [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pembalikan tren pada tabel berlapis</li>
    <li>Peran variabel perancu</li>
    <li>Kewajiban stratifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembalikan terjadi saat $\hat{p}_{1k}>\hat{p}_{2k}$ di tiap strata namun $\bar{p}_1\lt\bar{p}_2$ setelah digabung [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa distribusi variabel perancu antar-kelompok sebelum menggabungkan data mentah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapi A lebih tinggi di ringan ($90$ vs $85$ persen) dan berat ($40$ vs $30$ persen), tetapi agregat berbalik bila mayoritas kasus berat menerima A. Latihan: susun satu contoh numerik $2\times 2\times 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Mantel-Haenszel dibahas di Rumpun 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat konseptual Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data lintas lokasi semata-mata demi memperbesar $N$.</p>
  </details>
  <details>
  <summary><h3>D. Uji homogenitas sebelum menggabungkan beberapa batch</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyaringan kesamaan proporsi antar-$k$ batch sebelum disatukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\chi^2_{\text{hom}}$ dan menolak penggabungan bila batch berbeda tajam [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik $\chi^2_{\text{hom}}=\sum n_j(\hat{p}_j-\bar{p})^2/[\bar{p}(1-\bar{p})]$</li>
    <li>Derajat kebebasan $k-1$</li>
    <li>Tindak lanjut bila menolak homogenitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\chi^2_{\text{hom}}\xrightarrow{d}\chi^2_{k-1}$ di bawah kesamaan seluruh $\pi_j$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan masing-masing batch secara terpisah apabila uji homogenitas menolak $H_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua shift cacat $6/100$ dan $18/100$ memberi $\chi^2=6{,}82\gt 3{,}841$; jangan digabung. Latihan: uji $10/100$ dan $12/100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus saringan pooling saja.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju analisis multi-batch.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menyatukan batch heterogen menjadi satu angka rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Uji homogenitas versus uji independensi pada tabel 2x2</h3></summary>
  <p><strong>Catatan:</strong> Membedakan desain sampling yang mendasari statistik $\chi^2$ identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan redaksi kesimpulan dengan cara pengambilan sampel [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Margin baris dikunci $\implies$ homogenitas</li>
    <li>Hanya $N$ dikunci $\implies$ independensi</li>
    <li>Kesamaan nilai statistik dan nilai-$p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Homogenitas menguji $\pi_{1\mid 1}=\pi_{1\mid 2}$; independensi menguji $\pi_{ij}=\pi_{i+}\pi_{+j}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan kalimat simpulan: "sama proporsi antar-kelompok" vs "tidak ada asosiasi antar-variabel".</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 100 perokok dan 100 non-perokok terpisah $\implies$ homogenitas; 200 sampel acak $\implies$ independensi. Latihan: klasifikasikan tiga desain survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sampling kasus-kontrol khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup jernih Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap desain sampling tidak memengaruhi cara menulis kesimpulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Uji Proporsi untuk Sampel Kecil dan Metode Eksak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode tanpa hampiran normal: uji eksak binomial satu sampel, nilai-$p$ mid-$p$, uji eksak Fisher untuk $2\times 2$, serta stabilitas log-faktorial [S1][S2].</p>
  <details>
  <summary><h3>A. Uji eksak binomial satu sampel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai-$p$ langsung dari PMF binomial tanpa hampiran normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi peluang ekor eksak diskret secara tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PMF $\binom{n}{k}\pi_0^k(1-\pi_0)^{n-k}$</li>
    <li>Nilai-$p$ satu sisi sebagai jumlah ekor</li>
    <li>Aturan penggandaan dua sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{\text{kanan}}=\sum_{k=x}^n\binom{n}{k}\pi_0^k(1-\pi_0)^{n-k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib gunakan saat $\min(n\pi_0,n(1-\pi_0))\lt 5$ atau bila perangkat lunak tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=8, x=7, \pi_0=0{,}50$: $p_{\text{kanan}}=9/256=0{,}0352$, dua sisi $0{,}0703$. Latihan: hitung $p_{\text{kanan}}$ bagi $n=10, x=3, \pi_0=0{,}10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang Clopper-Pearson hanya disebut sebagai dualnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab batas hampiran Bab 1D dan 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku $k=x_{\text{obs}}$ dalam jumlah ekor.</p>
  </details>
  <details>
  <summary><h3>B. Nilai p mid-p untuk mengurangi konservatisme berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pembobotan setengah peluang titik pengamatan $P(X=x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $p_{\text{mid}}$ dan menjelaskan keunggulan tipe I rata-ratanya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $P(X>x)+\frac{1}{2}P(X=x)$</li>
    <li>Perbandingan terhadap nilai-$p$ eksak</li>
    <li>Batas penggunaan pada protokol regulasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{\text{mid}}=P(X>x_{\text{obs}})+\frac{1}{2}P(X=x_{\text{obs}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan nilai-$p$ mid-$p$ berdampingan dengan nilai-$p$ eksak guna menjaga transparansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=8, x=7, \pi_0=0{,}50$: $p_{\text{mid}}=(1+4)/256=0{,}0195$. Latihan: hitung $p_{\text{mid}}$ untuk $n=6, x=0, \pi_0=0{,}30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji teracak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kritik konservatisme Bab 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti diam-diam uji eksak wajib dengan mid-$p$.</p>
  </details>
  <details>
  <summary><h3>C. Uji eksak Fisher untuk perbandingan dua proporsi tabel 2x2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sebaran hipergeometrik bersyarat dari penguncian seluruh margin tabel $2\times 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang tabel hipergeometrik dan menjumlahkan tabel ekstrem [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguncian margin baris dan kolom</li>
    <li>Rumus hipergeometrik $P(a)$</li>
    <li>Aturan dua sisi jumlah peluang $\le P(a_{\text{obs}})$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(A=a)=\frac{(a+b)!(c+d)!(a+c)!(b+d)!}{N!\,a!\,b!\,c!\,d!}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua nilai $a$ yang memenuhi kendala margin lalu jumlahkan peluang konfigurasi yang sama atau lebih ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(4,0;\,1,3)$ memberi $P(a=4)=4/56=0{,}0714$ (ekor kanan). Latihan: hitung peluang $(3,1;\,2,2)$ dan $(2,2;\,3,1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji unconditional Barnard di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengganti uji $z$ Bab 4B saat sel harapan $\lt 5$.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konfigurasi ekstrem pada ekor berlawanan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan z skor, koreksi Yates, dan eksak Fisher</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan ketegasan nilai-$p$ di antara ketiga metode tabel $2\times 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi selisih paling tajam pada sel bernilai nol atau kecil [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan $p_{\text{skor}}\le p_{\text{Yates}}\approx p_{\text{Fisher}}$</li>
    <li>Instabilitas $z$ pada sel nol</li>
    <li>Konvergensi pada $N\ge 100$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sel nol ($a=0$), gunakan uji eksak Fisher, bukan $z$ skor [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa frekuensi harapan terkecil sebelum memercayai hasil hampiran normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(0,10;\,4,6)$ memberi Fisher $p_{\text{2sisi}}=0{,}0867$ vs $z$ polos $0{,}0253$. Latihan: bandingkan pada $(2,18;\,6,14)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tabel $2\times 2$ independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4B, 4E, dan 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai uji $z$ polos saat terdapat sel berisi nol.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas komputasi log-faktorial untuk sampel sedang</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan pencegahan overflow $N!$ memakai identitas $\ln(k!)=\ln\Gamma(k+1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis rumus stabil $\ln P(a)$ sebelum eksponensiasi akhir [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas float64 sekitar $171!$</li>
    <li>Penggunaan `lgamma` di Python/R</li>
    <li>Eksponensiasi pada langkah terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\ln P(a)=\sum\ln(m!)-\ln(N!)-\sum\ln(s!)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kerjakan perhitungan faktorial rasio besar di skala logaritmik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $200!$ melampaui float64 namun $\ln(200!)=863{,}23$ terhitung stabil. Latihan: tuliskan rumus $\ln P$ bagi $(20,80;\,30,70)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma jaringan Mehta-Patel di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Pendamping teknis Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi $100!\times 100!$ sebelum membaginya dengan $200!$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Uji Beda Dua Proporsi Berpasangan (McNemar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perbandingan dua proporsi berkorelasi pada subjek yang sama atau pasangan cocok 1:1 memakai uji McNemar (1947) dan varian eksaknya [S1][S3].</p>
  <details>
  <summary><h3>A. Mengapa uji dua proporsi bebas gagal pada data berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran korelasi dalam-subjek dan pemisahan sel konkordan ($a,d$) dari sel diskordan ($b,c$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\text{Var}(\hat{p}_1-\hat{p}_2)$ dari tabel pasangan $2\times 2$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel pasangan berjumlah $n$ (bukan $2n$)</li>
    <li>Sel diskordan $b$ dan $c$</li>
    <li>Pengurangan varians akibat kovarians positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi_1-\pi_2=\pi_{10}-\pi_{01}$ dan $\text{Var}=\frac{\pi_{10}+\pi_{01}-(\pi_{10}-\pi_{01})^2}{n}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah satu baris mewakili satu individu yang diukur dua kali sebelum memilih metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(50,15;\,5,30)$ ($n=100$) memberi selisih $0{,}10=(15-5)/100$. Latihan: jelaskan mengapa $a$ dan $d$ tak mengubah pembilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih dari dua waktu ukur memakai Cochran $Q$ (Rumpun 07).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penurunan McNemar Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 100 subjek sebelum-sesudah sebagai $N=200$ sampel bebas.</p>
  </details>
  <details>
  <summary><h3>B. Statistik uji McNemar (1947) dan koreksi Edwards</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk $\chi^2_{\text{McN}}=(b-c)^2/(b+c)$ beserta koreksi Edwards.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung statistik McNemar biasa maupun terkoreksi [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $\chi^2_{\text{McN}}=(b-c)^2/(b+c)\xrightarrow{d}\chi^2_1$</li>
    <li>Koreksi Edwards $(|b-c|-1)^2/(b+c)$</li>
    <li>Syarat $b+c\ge 25$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\chi^2_{\text{McN}}=\frac{(b-c)^2}{b+c}$, $\chi^2_E=\frac{(|b-c|-1)^2}{b+c}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $b+c$ terlebih dahulu; jika $\lt 25$ alihkan ke uji eksak binomial (Bab 7C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $b=15, c=5$: biasa $5{,}00$ ($p=0{,}0253$), Edwards $4{,}05$ ($p=0{,}0442$). Latihan: hitung untuk $b=22, c=8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji simetri Bowker $k\ge 3$ di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Operasionalisasi langsung Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai total $n$ di penyebut alih-alih $b+c$.</p>
  </details>
  <details>
  <summary><h3>C. Uji McNemar eksak berbasis binomial dengan pi=0,5</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ekuivalensi uji McNemar bersyarat pada $m=b+c$ terhadap binomial $(m,0{,}5)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi nilai-$p$ eksak McNemar untuk sel diskordan kecil [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran $B\mid(B+C=m)\sim\text{Bin}(m,0{,}5)$</li>
    <li>Aturan dua sisi eksak</li>
    <li>Keandalan pada $b+c\lt 25$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{\text{2sisi}}=\min\{1,\,2\sum_{k=\max(b,c)}^m\binom{m}{k}(0{,}5)^m\}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jumlah diskordan $m=b+c$ sebagai jumlah percobaan binomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $b=15, c=5$ ($m=20$) memberi $p_{\text{2sisi}}=0{,}0414$. Latihan: hitung bagi $b=9, c=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji mid-$p$ McNemar rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6A dengan desain berpasangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $n=a+b+c+d$ sebagai parameter $m$ binomial.</p>
  </details>
  <details>
  <summary><h3>D. Selang kepercayaan selisih dua proporsi berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selang Wald berpasangan memakai galat baku kovarians penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaporkan besar efek $(b-c)/n$ beserta ketidakpastiannya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut tetap memakai $n$ penuh</li>
    <li>$\text{SE}=\frac{1}{n}\sqrt{(b+c)-(b-c)^2/n}$</li>
    <li>Perbedaan terhadap rasio diskordan $b/(b+c)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SK $100(1-\alpha)$ persen: $\frac{b-c}{n}\pm z_{1-\alpha/2}\frac{1}{n}\sqrt{(b+c)-\frac{(b-c)^2}{n}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetap gunakan $n$ penuh pada besar efek dan selang kepercayaan meski uji McNemar mengabaikan $a,d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(50,15;\,5,30)$: $\hat{\Delta}=0{,}10$, SE $0{,}0436$, SK $[0{,}0146;\,0{,}1854]$. Latihan: hitung jika $n=900$ dengan $b=15, c=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang skor Newcombe berpasangan di luar fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji Bab 7B dengan estimasi efek.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $b/(b+c)=0{,}75$ seolah selisih proporsi populasi $75$ persen.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi uji diagnostik ganda dan kasus-kontrol cocok 1:1</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbandingan dua skrining diagnostik dan pasangan kasus-kontrol ke tabel McNemar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan rasio peluang cocok $OR_{\text{match}}=b/c$ [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensitivitas dua alat pada pasien sama</li>
    <li>Desain kasus-kontrol 1:1</li>
    <li>Estimator $OR_{\text{match}}=b/c$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio peluang pasangan cocok: $OR_{\text{match}}=b/c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris tabel sebagai **pasangan**, bukan individu terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 80 pasangan, $b=24, c=8$ memberi $OR=3{,}0$ dan $\chi^2_{\text{McN}}=8{,}0$ ($p=0{,}0047$). Latihan: jelaskan mengapa $(+,+)$ dan $(-,-)$ tak memengaruhi $OR$.</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi logistik bersyarat $1:m$ di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membedakan desain pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun tabel $160$ individu untuk studi $80$ pasang cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penentuan Ukuran Sampel dan Daya Uji Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus ukuran sampel minimum $n$ untuk satu proporsi, dua proporsi bebas, koreksi alokasi/Yates, pasangan McNemar, dan penyesuaian putus studi [S2].</p>
  <details>
  <summary><h3>A. Ukuran sampel uji satu proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $n$ penyeimbang $\alpha$ dan $\beta$ untuk selisih target $\delta=|\pi_1-\pi_0|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan membulatkan ke atas nilai $n$ minimum [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan $z_{\alpha^*}\text{SE}_0$ dan $z_{1-\beta}\text{SE}_1$</li>
    <li>Varians maksimum di $\pi_0=0{,}50$</li>
    <li>Wajib pembulatan ke atas $\lceil n\rceil$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$n=\left(\frac{z_{\alpha^*}\sqrt{\pi_0(1-\pi_0)}+z_{1-\beta}\sqrt{\pi_1(1-\pi_1)}}{\pi_1-\pi_0}\right)^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $\pi_0, \pi_1, \alpha, 1-\beta$ di awal lalu bulatkan ke bilangan bulat atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\pi_0=0{,}50, \pi_1=0{,}60, \alpha=0{,}05$ dua sisi, daya $80$ persen $\implies n=194$. Latihan: hitung untuk $\pi_0=0{,}10, \pi_1=0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan normal; eksak iteratif lewat perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Invers dari rumus daya Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $n=193{,}2$ ke bawah menjadi $193$.</p>
  </details>
  <details>
  <summary><h3>B. Ukuran sampel uji beda dua proporsi seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $n$ per kelompok saat $n_1=n_2=n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jumlah per lengan ($n$) dari total peserta ($2n$) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian $\bar{\pi}=(\pi_1+\pi_2)/2$</li>
    <li>Skala kuadratik $\propto 1/\delta^2$</li>
    <li>Total sampel $N=2n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$n=\frac{[z_{\alpha^*}\sqrt{2\bar{\pi}(1-\bar{\pi})}+z_{1-\beta}\sqrt{\pi_1(1-\pi_1)+\pi_2(1-\pi_2)}]^2}{(\pi_1-\pi_2)^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Memperkecil selisih target setengahnya menaikkan kebutuhan sampel empat kali lipat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0{,}40$ vs $0{,}50$ ($\alpha=0{,}05$ dua sisi, daya $80$ persen) $\implies n=388$ per lengan ($776$ total). Latihan: hitung untuk selisih $0{,}05$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan koreksi Yates (Bab 8C).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar uji A/B dan uji klinis dua lengan.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekrut $388$ total alih-alih $388$ per kelompok.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi alokasi tak seimbang dan koreksi kesinambungan Fleiss</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ukuran sampel bagi rasio $r=n_2/n_1$ dan tambahan uji terkoreksi Yates.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $n_{cc}$ Fleiss dan dampak ketidakseimbangan rasio [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian rasio alokasi $r$</li>
    <li>Tambahan Fleiss $n_{cc}$</li>
    <li>Efisiensi terbaik pada $r=1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_{cc}=\frac{n}{4}\left(1+\sqrt{1+\frac{4}{n|\pi_1-\pi_2|}}\right)^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai alokasi 1:1 untuk efisiensi total terbaik kecuali biaya antar-lengan jauh berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $n=388$ dengan $|\delta|=0{,}10$, diperoleh $n_{cc}=408$ per lengan. Latihan: hitung untuk $|\delta|=0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimisasi biaya Neyman di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio 1:3 berdaya sama dengan 1:1 pada total $N$ identik.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran sampel desain berpasangan McNemar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran proporsi pasangan diskordan $\psi=\pi_{10}+\pi_{01}$ dalam rumus Connor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah pasangan minimum berdasarkan $\delta$ dan $\psi$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter $\psi=\pi_{10}+\pi_{01}$</li>
    <li>Syarat $\psi\ge|\delta|$</li>
    <li>Efisiensi dibanding uji bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$n=\frac{[z_{\alpha^*}\sqrt{\psi}+z_{1-\beta}\sqrt{\psi-\delta^2}]^2}{\delta^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan $\psi$ dari data pendahuluan sebelum menetapkan jumlah pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\delta=0{,}10, \psi=0{,}30$ ($\alpha=0{,}05$ dua sisi, daya $80$ persen) $\implies n=233$ pasangan. Latihan: bandingkan dengan $776$ subjek bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian klaster di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 ke perencanaan studi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus dua sampel bebas Bab 8B untuk desain berpasangan.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian putus studi dan matriks sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Membagi sampel analitis dengan $(1-d)$ guna mengantisipasi kehilangan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun skenario konservatif-optimistis untuk rekrutmen lapangan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $n_{\text{rekrut}}=\lceil n/(1-d)\rceil$</li>
    <li>Skenario konservatif $\pi_0=0{,}50$</li>
    <li>Matriks daya vs selisih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\text{rekrut}}=\lceil n_{\text{analisis}}/(1-d)\rceil$ untuk laju dropout $d\in(0,1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan rentang variasi $\delta$ agar tidak bergantung pada satu tebakan tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=194, d=0{,}15\implies\lceil 194/0{,}85\rceil=229$. Latihan: buat tabel untuk $\delta\in\{0{,}05;0{,}08;0{,}10\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis interim sekuensial di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju pemilihan uji Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $n$ dengan $(1+d)$ alih-alih membaginya dengan $(1-d)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Memilih Uji Proporsi yang Tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh uji Bab 2–7 ke dalam diagram keputusan operasional berbasis jumlah kelompok, ketergantungan pasangan, dan kecukupan cacah sel [S1][S2].</p>
  <details>
  <summary><h3>A. Diagram keputusan tiga tahap pemilihan uji proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan tiga pertanyaan yang secara unik memilih satu uji utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kasus ke uji $z$ skor, binomial eksak, Fisher eksak, atau McNemar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: satu vs dua proporsi</li>
    <li>Tahap 2: bebas vs berpasangan</li>
    <li>Tahap 3: cacah harapan cukup vs kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1 sampel: $\min(n\pi_0,n(1-\pi_0))\ge 10\to z$ skor; 2 bebas: $E_{ij}\ge 5\to z/\chi^2$; 2 berpasangan: $b+c\ge 25\to$ McNemar [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan metode dari struktur data sebelum menghitung nilai-$p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 18 pasangan dengan $b=7, c=2$ ($b+c=9\lt 25$) $\implies$ McNemar eksak. Latihan: klasifikasikan empat skenario riset.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk 1–2 proporsi biner.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih uji $z$ dua sampel tanpa mengecek struktur pasangan.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan uji satu proporsi: skor, koreksi, atau eksak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan zona ukuran sampel $n\pi_0\lt 5$, $5\text{–}10$, dan $\ge 10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan metode satu sampel memakai nilai harapan nol [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona kecil: eksak binomial</li>
    <li>Zona transisi: eksak atau mid-$p$</li>
    <li>Zona besar: uji $z$ skor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat memakai **nilai harapan** $n\pi_0$ dan $n(1-\pi_0)$, bukan cacah teramati $x$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan alasan pemilihan metode eksak atau asimtotik dalam satu kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=40, \pi_0=0{,}10\implies n\pi_0=4\lt 5$, pakai eksak walau $x=9$. Latihan: cek zona $(n=25,\pi_0=0{,}40)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Poisson.</p>
  <h4>Keterkaitan</h4>
  <p>Rincian tahap 3 Bab 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek aturan kecukupan memakai $x$ teramati alih-alih $n\pi_0$.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan uji dua proporsi bebas: skor vs Yates vs Fisher</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran nilai harapan sel terkecil $E_{\min}$ pada tabel $2\times 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan satu sel kecil memaksa beralih ke Fisher eksak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $E_{\min}=\min R_iC_j/N$</li>
    <li>Risiko konservatisme Yates</li>
    <li>Keandalan Fisher di sel nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\min}=\min_{i,j}\frac{R_iC_j}{N}\lt 5\implies$ beralih ke uji eksak Fisher [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan besar efek absolut berdampingan dengan nilai-$p$ Fisher.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(2,18;\,1,79)$ memiliki $N=100$ tetapi $E_{11}=0{,}60\lt 5\implies$ wajib Fisher. Latihan: hitung $E_{\min}$ untuk $(15,35;\,10,40)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Boschloo di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4E dan 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa total $N=100$ tanpa memeriksa sel terkecil.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan uji dua proporsi berpasangan: McNemar asimtotik vs eksak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kecukupan sampel McNemar ditentukan oleh $b+c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tabel $n$ besar yang tetap wajib memakai uji eksak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi sel konkordan $a+d$</li>
    <li>Ukuran sampel efektif $m=b+c$</li>
    <li>Ambang $m\ge 25$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $m=b+c\lt 25$, pakai binomial eksak $(m, 0{,}5)$ walau $n$ ratusan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan $a$ dan $d$ ketika memutuskan kelayakan hampiran normal McNemar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 300 foto rontgen dengan $b=8, c=2$ ($m=10$) $\implies$ McNemar eksak ($p_{\text{2sisi}}=0{,}1094$). Latihan: cek kasus $b=5, c=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Indeks Cohen kappa di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Koneksi Bab 7B–7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\chi^2$ McNemar tanpa koreksi saat $b=5, c=0$ hanya karena $n=200$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa prapengujian dan transparansi pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Membakukan lima informasi minimal agar pemilihan uji dapat diaudit ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis satu blok pelaporan uji proporsi lengkap [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu uji utama pra-analisis</li>
    <li>Pengecekan independensi pengamatan</li>
    <li>Pelaporan cacah, nilai-$p$, dan SK 95 persen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: `n, x (p_hat) | uji & ekor | statistik | nilai-p | SK 95%` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan skrip atau lembar kerja untuk keterlacakan analisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: "$18/120$ vs $30/120$; skor dua sisi $z=-1{,}94, p=0{,}053$, selisih $-10$ pp [SK 95%: $-20$ hingga $+0{,}04$ pp]." Latihan: susun blok serupa bagi McNemar Bab 7B.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pedoman CONSORT penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis "signifikan ($p\lt 0{,}05$)" tanpa cacah mentah dan nama uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Interpretasi Hasil Uji Proporsi dan Nilai p</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tafsir tepat nilai-$p$, perbedaan signifikansi statistik vs praktis, penanganan hasil tak signifikan, serta perbedaan poin persen vs persen relatif [S1][S2].</p>
  <details>
  <summary><h3>A. Arti sebenarnya nilai p bersyarat di bawah H0</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah bahwa nilai-$p$ merupakan peluang $H_0$ benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan nilai-$p$ sebagai peluang bersyarat data ekstrem [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $p=P(\text{ekstrem}\mid H_0)$</li>
    <li>Bukan peluang posterior $P(H_0\mid\text{data})$</li>
    <li>Frasa "gagal menolak $H_0$"</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$p=P(\text{statistik}\ge\text{teramati}\mid H_0\text{ benar})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Awali kalimat interpretasi dengan asumsi "Apabila proporsi populasi sebenarnya sama dengan ...".</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $p=0{,}0455$ berarti peluang memperoleh selisih sebesar ini atau lebih besar jika $H_0$ benar adalah $4{,}55$ persen. Latihan: perbaiki dua tafsir keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor Bayes di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2–7 ke komunikasi ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan $p=0{,}02$ sebagai peluang $98$ persen intervensi berhasil.</p>
  </details>
  <details>
  <summary><h3>B. Signifikansi statistik versus kepentingan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek pembesaran $|z|$ oleh $\sqrt{n}$ tanpa menambah besar selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai selisih absolut dan NNT di samping nilai-$p$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala $|z|\propto |\hat{\Delta}|\sqrt{n}$</li>
    <li>Definisi $\text{NNT}=1/|\hat{\Delta}|$</li>
    <li>Ambang manfaat minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n$ sangat besar, selisih kecil $0{,}2$ poin persen tetap menghasilkan $p\lt 0{,}001$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selang kepercayaan terhadap ukuran efek yang benar-benar bermakna di bidang terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=100.000$ per grup, $5{,}0$ vs $5{,}3$ persen ($p=0{,}0025$), namun $\text{NNT}\approx 333$. Latihan: bandingkan dengan $n=40$ per grup, $20$ vs $35$ persen ($p=0{,}13$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis biaya-efektivitas moneter di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4F dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan mahal hanya dari $p\lt 0{,}001$ tanpa melihat poin persen.</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan gagal menolak H0 lewat lebar selang kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bukti ketiadaan efek dari sampel yang terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah hasil $p\ge 0{,}05$ bersifat konklusif atau tidak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan bukti bukan bukti ketiadaan</li>
    <li>Pengecekan batas SK 95 persen terhadap efek bermakna</li>
    <li>Penghindaran daya post-hoc</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SK $[-0{,}15;\,+0{,}25]$ yang mencakup nol sekaligus efek besar menandakan studi tidak konklusif [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lebar selang kepercayaan sebagai indikator presisi studi, bukan daya post-hoc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih $0{,}08$ dengan SK $[-0{,}02;\,+0{,}18]$ masih cocok dengan kenaikan penting $15$ pp. Latihan: bandingkan dengan SK $[-0{,}01;\,+0{,}02]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ekuivalensi TOST di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2C dan 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua perlakuan "sama persis" hanya karena $p=0{,}28$.</p>
  </details>
  <details>
  <summary><h3>D. Poin persen (absolut) versus persen relatif</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan antara selisih $\pi_1-\pi_2$ dan rasio $(\pi_1-\pi_2)/\pi_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi label tegas pada perubahan absolut dan relatif [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan poin persen (pp)</li>
    <li>Perubahan relatif $\times 100$ persen</li>
    <li>Bias pada kejadian dasar kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $2$ ke $3$ persen: absolut $+1{,}0$ pp, relatif $+50$ persen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan dua angka dasar ($\%_1$ dan $\%_2$) saat menyebut kenaikan relatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: "naik 100 persen" bisa hanya dari $0{,}1$ ke $0{,}2$ persen ($+0{,}1$ pp). Latihan: ubah $72$ ke $81$ persen ke kedua metrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus literasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan RR Bab 4F ke pelaporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis "naik $9$ persen" untuk kenaikan dari $72$ ke $81$ persen.</p>
  </details>
  <details>
  <summary><h3>E. Menulis ringkasan eksekutif tiga kalimat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluaran uji proporsi menjadi pernyataan ringkas yang jujur bagi pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum fakta sampel, ketidakpastian, dan batasan dalam tiga kalimat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta angka sampel</li>
    <li>Selang 95 persen dan nilai-$p$</li>
    <li>Batasan desain dan langkah lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola: `[Fakta sampel] + [Ketidakpastian] + [Batasan & tindakan]` [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menyimpulkan kausalitas bila data bukan hasil pengacakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ringkasan uji vaksin ($15$ vs $25$ persen; SK $-20$ hingga $+0{,}04$ pp; $p=0{,}053$; butuh studi lebih besar). Latihan: tulis versi McNemar Bab 7B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan lampiran teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup blok interpretasi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan keterbatasan sampel demi narasi yang terdengar pasti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Peta Metode Uji Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun matriks acuan silang antara struktur desain, hipotesis nol, statistik uji, syarat normalitas, dan padanan selang kepercayaan [S1][S2].</p>
  <details>
  <summary><h3>A. Matriks induk satu proporsi dan dua proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan keenam uji utama buku dalam satu tabel perbandingan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan nama uji, rumus, dan syarat berlakunya secara cepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris uji skor satu sampel, Yates, eksak binomial</li>
    <li>Baris uji skor dua sampel, Yates, Fisher, McNemar</li>
    <li>Kolom syarat sampel minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan kunci: 1-sampel skor ($n\pi_0\ge 10$), 2-sampel skor ($E_{ij}\ge 5$), McNemar ($b+c\ge 25$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks ini sebagai pemeriksaan cepat sebelum mengeksekusi analisis baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $2\times 2$ independen dengan $E_{11}=3$, baris yang menyala adalah Fisher eksak. Latihan: tambahkan kolom nama fungsi R/SciPy pada matriks.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel $2\times 1$ dan $2\times 2$.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan syarat McNemar dengan syarat uji dua proporsi bebas.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan padanan fungsi statistik di R, Python, dan spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Memetakan nama perintah standar untuk uji proporsi eksak dan asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanggil fungsi yang tepat tanpa tertukar opsi koreksi kesinambungan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R: `prop.test`, `binom.test`, `fisher.test`, `mcnemar.test`</li>
    <li>Python SciPy: `binomtest`, `chi2_contingency`, `fisher_exact`</li>
    <li>Opsi `correct=TRUE/FALSE`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan bawaan `prop.test` di R mengaktifkan `correct=TRUE` (Yates) secara baku [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matikan atau aktifkan opsi koreksi secara sadar dan catat dalam dokumentasi skrip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Python `stats.binomtest(7, 8, 0.5, alternative="greater")` memberi $0{,}03516$. Latihan: cocokkan keluaran `fisher.test` R untuk $(4,0;\,1,3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan tutorial pemrograman lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan praktis Bab 6 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyadari `prop.test` R menyalakan koreksi Yates sehingga berbeda dari hitungan $z$ polos manual.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan uji proporsi ke selang kepercayaan yang selaras</h3></summary>
  <p><strong>Catatan:</strong> Menjaga koherensi antara uji hipotesis dan selang kepercayaan yang dilaporkan bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan setiap uji dengan selang dualnya [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skor satu sampel $\leftrightarrow$ Wilson</li>
    <li>Uji binomial eksak $\leftrightarrow$ Clopper-Pearson</li>
    <li>Uji skor dua sampel $\leftrightarrow$ Miettinen-Nurminen/Newcombe</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koherensi dualitas: $H_0$ ditolak pada $\alpha$ jika dan hanya jika nilai nol berada di luar selang $(1-\alpha)$ dualnya [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan pasangan yang selaras agar pembaca tidak melihat kontradiksi antara nilai-$p$ dan selang $95$ persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji skor $p=0{,}048$ cocok dengan Wilson $95$ persen yang tak memuat $\pi_0$. Latihan: pasangkan keempat uji lain dengan selangnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Clopper-Pearson.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2C, 3E, dan 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan uji eksak Fisher namun memakai selang Wald biasa.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa asumsi silang lintas desain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemeriksaan asumsi sampling acak, kebebasan, dan skala biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap pelanggaran asumsi tersembunyi seperti data klaster [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala biner sejati (dua kategori saling lepas)</li>
    <li>Ketiadaan pengukuran berulang pada uji independen</li>
    <li>Representasi populasi sasaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran independensi (efek klaster) meningkatkan galat baku nyata sebesar faktor $\sqrt{1+(m-1)\rho}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah responden berkelompok (satu kelas, satu rumah sakit); bila ya, catat keterbatasan metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 100 siswa dari 4 kelas tidak sepenuhnya bebas bila kebiasaan belajar menular di dalam kelas. Latihan: identifikasi potensi klaster pada survei pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model campuran klaster di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin asumsi Bab 1A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan 200 jawaban dari 20 pengguna yang sama sebagai 200 sampel independen.</p>
  </details>
  <details>
  <summary><h3>E. Peta transisi ke uji lanjutan Rumpun 05 dan 07</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ke mana harus melangkah bila data melampaui batas $2\times 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ekstensi alami ke tabel $r\times c$, Cochran-Mantel-Haenszel, dan regresi logistik [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kelompok atau lebih $\to$ $\chi^2$ independensi/homogenitas $r\times c$</li>
    <li>Tabel berlapis $\to$ CMH</li>
    <li>Prediktor kontinu/majemuk $\to$ regresi logistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh ekstensi tetap bertumpu pada distribusi binomial/multinomial Bab 1 [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk langsung Rumpun 05/07 begitu ada kovariat kontinu atau $>2$ kategori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji konversi berdasarkan usia kontinu memakai regresi logistik, bukan memotong usia secara sembarang. Latihan: petakan tiga ekstensi riset nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya penunjuk arah transisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Batas Cakupan awal buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong variabel kontinu menjadi dua kategori semata-mata agar bisa memakai tabel $2\times 2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Diagnosis Kesalahan Umum Uji Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola kesalahan paling sering dalam uji satu proporsi, dua proporsi bebas, dan pasangan McNemar lengkap dengan contoh koreksi [S1][S2][S3].</p>
  <details>
  <summary><h3>A. Memakai galat baku sampel pada uji satu proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak mengganti $\pi_0$ dengan $\hat{p}$ di penyebut uji $H_0:\pi=\pi_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi lonjakan galat tipe I akibat uji Wald di sampel kecil [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\text{SE}_0$ vs $\text{SE}_W$</li>
    <li>Kolaps penyebut saat $\hat{p}=0$ atau $1$</li>
    <li>Contoh selisih nilai-$p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku uji nol harus $\sqrt{\pi_0(1-\pi_0)/n}$, bukan $\sqrt{\hat{p}(1-\hat{p})/n}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek penyebut setiap perhitungan uji satu proporsi; angka di bawah akar harus memakai $\pi_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=1, n=20, \pi_0=0{,}25$: Wald memberi $z=-4{,}10$ ($p\lt 0{,}001$) padahal skor memberi $z=-2{,}07$ ($p=0{,}039$). Latihan: cek kasus $x=0, n=15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kasus satu sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Antitesis langsung Bab 2A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selang Wald sebagai statistik uji hipotesis nol.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan syarat kecukupan cacah pada proporsi ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya aturan "$n\ge 30$" ketika kejadian jarang ($\pi_0=0{,}01\text{–}0{,}05$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kegagalan normalitas dengan menghitung $n\pi_0$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecondongan tinggi saat $\pi_0$ kecil</li>
    <li>Galat nilai-$p$ dua sisi akibat asimetri</li>
    <li>Kewajiban beralih ke eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n=100, \pi_0=0{,}02$, maka $n\pi_0=2\lt 5$ sehingga hampiran normal sangat meleset [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung dua perkalian: $n\pi_0$ dan $n(1-\pi_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=100, \pi_0=0{,}02, x=5$, $z=2{,}14$ ($p_{\text{1sisi}}=0{,}016$) vs eksak $0{,}051$. Latihan: ulangi pada $n=50, \pi_0=0{,}04$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu proporsi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat peringatan Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $n=100$ selalu aman memakai uji $z$ tanpa mengecek $\pi_0$.</p>
  </details>
  <details>
  <summary><h3>C. Memakai uji independen pada data berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kehilangan daya dan salah galat tipe I ketika data sebelum-sesudah diperlakukan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jejak subjek ganda dalam desain eksperimen [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembengkakan total $N$ menjadi $2n$</li>
    <li>Pengabaian kovarians dalam subjek</li>
    <li>Kewajiban beralih ke McNemar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji independen mengabaikan korelasi positif sehingga memperbesar galat baku dan melemahkan daya uji [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan selalu: "apakah orang yang sama muncul di kedua kelompok?".</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(50,15;\,5,30)$ ($n=100$), uji $z$ independen memberi $z=1{,}44$ ($p=0{,}149$, gagal tolak), padahal McNemar memberi $\chi^2=5{,}00$ ($p=0{,}025$, signifikan!). Latihan: jelaskan sumber selisih tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya desain biner dua titik waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Antitesis langsung Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan data berpasangan ke kalkulator uji dua proporsi bebas.</p>
  </details>
  <details>
  <summary><h3>D. Mencampur persen dengan proporsi desimal dalam rumus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan skala $100\times$ saat memasukkan angka persen langsung ke $\sqrt{p(1-p)/n}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kewajaran hasil $p(1-p)\le 0{,}25$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang sah proporsi $0\le p\le 1$</li>
    <li>Deteksi cepat nilai negatif $p(1-p)$</li>
    <li>Konversi seragam ke desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\hat{p}(1-\hat{p})$ selalu berada dalam $[0,\,0{,}25]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh persen ke bentuk desimal di langkah pertama sebelum masuk ke rumus mana pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan $40$ ke $\sqrt{40(1-40)/100}$ menghasilkan akar negatif. Latihan: audit tiga contoh salah hitung skala persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterampilan dasar aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung ketelitian Bab 2–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $\hat{p}=0{,}40$ dan $\pi_0=35$ dalam satu persamaan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Menjalankan banyak uji dua proporsi sekaligus tanpa koreksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan inflasi galat tipe I keluarga saat membandingkan banyak kelompok secara berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang minimal satu positif palsu $1-(1-\alpha)^m$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah pasangan $m=k(k-1)/2$</li>
    <li>Kenaikan galat keluarga pada $k=4$ atau $k=5$</li>
    <li>Arah koreksi Bonferroni sederhana atau uji global</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $m$ uji bebas pada $\alpha=0{,}05$: $P(\text{minimal 1 salah})=1-0{,}95^m$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji global $2\times k$ terlebih dahulu sebelum membandingkan pasangan, atau pakai $\alpha_{\text{adj}}=\alpha/m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 kelompok menghasilkan $m=10$ pasang; peluang minimal satu positif palsu melonjak ke $1-0{,}95^{10}=40{,}1$ persen! Latihan: hitung untuk $k=4$ kelompok.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode FDR Benjamini-Hochberg di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas cakupan Bab 1E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya satu pasangan terbesar dari 10 pasang lalu melaporkannya seolah satu uji tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Satu Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal bertingkat satu proporsi: uji skor, dualitas Wilson, koreksi kesinambungan, eksak binomial, dan penentuan ukuran sampel [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Latihan uji skor z satu sampel dan nilai p</h3></summary>
  <p><strong>Catatan:</strong> Melatih komputasi lengkap dari $x, n, \pi_0$ hingga keputusan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal satu sisi dan dua sisi tanpa keliru ekor [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\text{SE}_0$</li>
    <li>Perhitungan $z_{\text{hit}}$ dan nilai-$p$</li>
    <li>Pemeriksaan $n\pi_0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: $z=(x-n\pi_0)/\sqrt{n\pi_0(1-\pi_0)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan: cek syarat, hitung $z$, tentukan arah ekor, simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $x=66, n=100, \pi_0=0{,}60, H_1:\pi>0{,}60$: $z=6/\sqrt{24}=1{,}225, p=0{,}110$. Latihan: (1) $x=40, n=100, \pi_0=0{,}50$ dua sisi; (2) $x=14, n=120, \pi_0=0{,}15$ kiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus komputasi satu sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2A–2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $\pi_0$ dengan $\hat{p}$ di penyebut.</p>
  </details>
  <details>
  <summary><h3>B. Latihan selang kepercayaan Wilson dan cek konsistensi uji</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan batas Wilson dan pengecekan inklusi $\pi_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi dualitas sempurna terhadap uji skor [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pusat $(x+z^2/2)/(n+z^2)$</li>
    <li>Evaluasi setengah-lebar</li>
    <li>Verifikasi inklusi $\pi_0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilson $95$ persen memakai $z=1{,}9600$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan selang Wald untuk melihat pergeseran ke arah $0{,}5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $x=18, n=200$ memberi pusat $0{,}0978$ dan selang $[0{,}0577;\,0{,}1379]$ (aproksimasi). Latihan: hitung eksak Wilson untuk $x=2, n=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan selang Jeffreys.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku $z^2/(4n^2)$ di dalam akar.</p>
  </details>
  <details>
  <summary><h3>C. Latihan perbandingan z biasa, koreksi Yates, dan eksak binomial</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan ketiga nilai-$p$ pada sampel kecil hingga sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arah pergeseran antar ketiga angka [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $z$ polos</li>
    <li>Hitung $z_{cc}$ dengan $-0{,}5$</li>
    <li>Jumlahkan PMF binomial eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $p_{\text{kanan}}=\sum_{k=x}^n\binom{n}{k}\pi_0^k(1-\pi_0)^{n-k}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga nilai dalam satu tabel kecil tiga kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $n=10, x=8, \pi_0=0{,}50$: $z=1{,}897$ ($0{,}029$), $z_{cc}=1{,}581$ ($0{,}057$), eksak $56/1024=0{,}0547$. Latihan: kerjakan $n=12, x=9, \pi_0=0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu sisi kanan.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3B dan 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih tanda $+0{,}5$ pada koreksi.</p>
  </details>
  <details>
  <summary><h3>D. Latihan perhitungan nilai p mid-p pada sampel kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemisahan peluang titik pengamatan $P(X=x)$ dari ekor ketat $P(X>x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $p_{\text{mid}}$ secara manual [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan $P(X>x)$ dan $P(X=x)$</li>
    <li>Pembagian dua peluang titik</li>
    <li>Perbandingan ke nilai eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{\text{mid}}=P(X>x)+0{,}5\cdot P(X=x)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan nilai eksak dan mid-$p$ berdampingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $n=10, x=8, \pi_0=0{,}50$: $P(X>8)=11/1024$, $P(X=8)=45/1024$, $p_{\text{mid}}=33{,}5/1024=0{,}0327$. Latihan: hitung untuk $n=8, x=0, \pi_0=0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus satu sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dua seluruh ekor $P(X\ge x)$ alih-alih hanya titik $P(X=x)$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan penentuan ukuran sampel satu proporsi dan dropout</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan rumus Bab 8A dan koreksi kehilangan data Bab 8E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $n$ rekrutmen dengan pembulatan ke atas yang benar [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $\pi_0, \pi_1, \alpha, \beta$</li>
    <li>Pembulatan $\lceil n\rceil$</li>
    <li>Pembagian $(1-d)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: rumus Bab 8A dan $n_{\text{rekrut}}=\lceil n/(1-d)\rceil$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan ke atas di setiap tahap akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $\pi_0=0{,}30, \pi_1=0{,}40, \alpha=0{,}05$ dua sisi, daya $80$ persen $\implies n=172$, dengan dropout $10$ persen $\implies 192$. Latihan: hitung untuk daya $90$ persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus asimtotik normal.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 8A dan 8E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah atau mengalikan dengan $(1+d)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Dua Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengerjaan soal dua proporsi independen (skor, Yates, Fisher eksak), pasangan McNemar, dan pemeriksaan kesetaraan $z^2=\chi^2_1$ [S1][S2][S3].</p>
  <details>
  <summary><h3>A. Latihan uji z dua proporsi bebas dan verifikasi khi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan $\bar{p}$, $z$, dan pencocokan silang rumus determinan tabel $2\times 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $z^2=\chi^2_1$ secara numerik pada setiap soal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\bar{p}=(x_1+x_2)/(n_1+n_2)$</li>
    <li>Hitung $z$ skor dan nilai-$p$</li>
    <li>Cocokkan $z^2$ terhadap determinan $N(ad-bc)^2/[(a+b)(c+d)(a+c)(b+d)]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: rumus Bab 4B dan Bab 5B [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kedua rumus secara berdampingan guna mendeteksi salah hitung aritmetika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $24/80$ vs $12/80$ memberi $\bar{p}=0{,}225$, $z=2{,}272$, $z^2=5{,}161=\chi^2$. Latihan: selesaikan $30/100$ vs $45/100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel $2\times 2$ independen.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 4B dan 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai-$p$ satu sisi dari $z$ lalu mencocokkannya dengan $\chi^2$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan selang kepercayaan beda proporsi dan ukuran RR/OR</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan selang Wald tak-gabungan serta rasio risiko dan peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan efek absolut dan relatif secara seimbang [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $\text{SE}_{\text{unpool}}$</li>
    <li>Bentuk selang $95$ persen</li>
    <li>Hitung $RR$ dan $OR$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang Wald memakai $\hat{p}_1$ dan $\hat{p}_2$ terpisah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selisih dalam poin persen dan sertakan proporsi dasar tiap lengan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $24/80$ ($0{,}30$) vs $12/80$ ($0{,}15$): $\hat{\Delta}=0{,}15$, SK $[0{,}0225;\,0{,}2775]$, $RR=2{,}00, OR=2{,}43$. Latihan: kerjakan untuk $15/100$ vs $25/100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas selang Newcombe.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 4C dan 4F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut $OR=2{,}43$ sebagai "risiko naik $2{,}43$ kali lipat".</p>
  </details>
  <details>
  <summary><h3>C. Latihan koreksi Yates dan uji eksak Fisher</h3></summary>
  <p><strong>Catatan:</strong> Melatih perbandingan ketiga metode ketika terdapat frekuensi sel harapan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan peluang hipergeometrik seluruh tabel ekstrem [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek $E_{\min}$</li>
    <li>Hitung $z_{cc}$ dua sampel</li>
    <li>Evaluasi jumlah peluang hipergeometrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: rumus Bab 4E dan Bab 6C [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar kecil nilai $a$ yang memenuhi margin tetap beserta peluangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $(1,9;\,5,5)$ ($E_{11}=3\lt 5$): peluang tabel $(1,9;5,5)=0{,}0650$, $(0,10;6,4)=0{,}0054$; ekor kiri $=0{,}0704$. Latihan: lengkapi sisi kanan uji dua sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus tabel $2\times 2$ kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6C–6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan tabel yang lebih ekstrem pada arah berlawanan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan uji McNemar asimtotik, Edwards, dan eksak</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemrosesan tabel pasangan $(a,b;\,c,d)$ untuk jumlah diskordan besar maupun kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan memakai $\chi^2_{\text{McN}}$, Edwards, atau binomial eksak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi sel diskordan $b$ dan $c$</li>
    <li>Evaluasi $m=b+c$</li>
    <li>Hitung statistik sesuai ambang $m=25$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: rumus Bab 7B–7C [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan pula besar efek $(b-c)/n$ menggunakan total pasangan $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $(40,18;\,6,36)$ ($n=100, m=24$): $\chi^2_{\text{McN}}=6{,}00$, Edwards $=5{,}04$, eksak $p_{\text{2sisi}}=0{,}0227$. Latihan: kerjakan $(120,25;\,10,45)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya desain biner 2 titik waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 7B–7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikutkan $a$ dan $d$ ke dalam penyebut statistik McNemar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan ukuran sampel dua proporsi bebas dan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembandingan kebutuhan sampel antara desain acak dua lengan dan desain berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penghematan subjek berkat korelasi pasangan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Bab 8B untuk $n_1=n_2$</li>
    <li>Rumus Fleiss $n_{cc}$</li>
    <li>Rumus Connor McNemar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: Bab 8B–8D [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah angka hasil menyatakan per lengan, total, atau jumlah pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $\delta=0{,}12$ dari $0{,}30$ ke $0{,}42$: bebas butuh $n=250$/lengan ($500$ total); McNemar dengan $\psi=0{,}30$ butuh $162$ pasangan. Latihan: hitung untuk $\psi=0{,}40$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dua kondisi.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 8B–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan $n$ per lengan bebas dengan total pasangan McNemar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal Cerita: Uji Klaim Tingkat Kelulusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas soal cerita ujung-ke-ujung klaim kelulusan pendidikan: perumusan hipotesis, uji satu sampel, perbandingan antar-angkatan, serta batas klaim kausal [S1][S2].</p>
  <details>
  <summary><h3>A. Membedah klaim "tingkat kelulusan minimal 80 persen"</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan bahasa kebijakan akademik ke bentuk $H_0:\pi=0{,}80$ dan arah alternatif yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi klaim beban pembuktian ke $H_1$ dan memeriksa syarat normalitas [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan $H_0:\pi=0{,}80$ vs $H_1:\pi>0{,}80$ (atau $\lt 0{,}80$)</li>
    <li>Pemeriksaan $n\pi_0$ dan $n(1-\pi_0)$</li>
    <li>Bahaya bias sampel relawan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji klaim: $z=(\hat{p}-0{,}80)/\sqrt{0{,}16/n}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis asumsi bahwa sampel peserta merupakan sampel acak dari kohort yang dinilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50 siswa memberi 44 lulus ($\hat{p}=0{,}88$). $n(1-\pi_0)=10\ge 10$; $z=(0{,}88-0{,}80)/0{,}0566=1{,}414$ ($p_{\text{1sisi}}=0{,}079$). Latihan: ulangi bila $n=100$ dan $88$ lulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menilai kelulusan biner (bukan nilai ujian kontinu).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2 dalam konteks pendidikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan $H_1:\pi\lt 0{,}80$ untuk klaim yang ingin membuktikan keberhasilan di atas $80$ persen.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan kelulusan dua program bimbingan belajar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbandingan dua kohort bebas memakai uji skor dua proporsi dan selang kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penggabungan kohort yang tak sebanding [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel $2\times 2$ Program A vs Program B</li>
    <li>Evaluasi $\bar{p}$, $z$, dan SK selisih</li>
    <li>Pengecekan variabel perancu nilai masuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan uji skor dua sampel (Bab 4B) dan laporkan SK selisih poin persen [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kemampuan awal kedua kelompok setara sebelum menarik kesimpulan kausal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Program A $76/100$ vs Program B $62/100$: $\bar{p}=0{,}69$, $z=2{,}14, p_{\text{2sisi}}=0{,}032$, SK $[+1{,}3;\,+26{,}7]$ pp. Latihan: hitung $RR$ dan $OR$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian kovariat nilai masuk berada di Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 4 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim Program A terbukti lebih efektif padahal siswa unggul mendaftar ke A.</p>
  </details>
  <details>
  <summary><h3>C. Kasus kelas kecil: uji eksak binomial pada bimbingan khusus</h3></summary>
  <p><strong>Catatan:</strong> Menangani kelompok belajar kecil ($n=12$) di mana syarat $n(1-\pi_0)\ge 10$ gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji eksak binomial tanpa memaksakan uji $z$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $n\pi_0=9{,}6$ dan $n(1-\pi_0)=2{,}4$</li>
    <li>Peluang ekor eksak $P(X\ge 11)$</li>
    <li>Tafsiran hasil sampel amat kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pakai eksak binomial: $P(X\ge x)=\sum_{k=x}^{12}\binom{12}{k}0{,}8^k 0{,}2^{12-k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $n$ kecil, laporkan ketidakpastian lebar selang Wilson daripada menjanjikan kepastian tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 11 dari 12 lulus vs target $0{,}80$: $P(X\ge 11)=0{,}2749$, tidak cukup bukti menolak $H_0$. Latihan: hitung $P(X=12)$ secara eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus satu kelas kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 6A pada kasus pendidikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $z=(0{,}917-0{,}80)/0{,}115=1{,}01$ tanpa mengecek $n(1-\pi_0)=2{,}4\lt 5$.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi kelulusan siswa yang sama sebelum dan sesudah remediasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan status lulus/gagal pada subjek sama ke tabel McNemar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jumlah siswa berubah ($b,c$) dari yang tetap ($a,d$) [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel sebelum vs sesudah remediasi</li>
    <li>Uji McNemar asimtotik vs eksak</li>
    <li>Besar efek peningkatan proporsi lulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan: uji McNemar Bab 7B–7C [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa siswa yang sudah lulus sebelum remediasi tidak berubah ($a$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 60 siswa: $a=30, b=2$ (lulus jadi gagal), $c=16$ (gagal jadi lulus), $d=12$. $m=18\lt 25$, eksak McNemar $p_{\text{2sisi}}=0{,}0013$; kenaikan $=14/60=+23{,}3$ pp. Latihan: hitung SK $95$ persennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek regresi ke rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 7 dalam evaluasi program sekolah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji dua sampel bebas untuk membandingkan nilai ujian pre-test dan post-test siswa sama.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan hasil evaluasi kelulusan untuk komite akademik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rekomendasi proporsional yang menyandingkan angka mentah, ketidakpastian, dan batasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari klaim berlebihan pada hasil sampel terbatas [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyajian tabel ringkas $x/n$ dan SK $95$ persen</li>
    <li>Pemisahan signifikansi statistik dari target kurikulum</li>
    <li>Peringatan bias seleksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format pelaporan standar: `n, x (%) | uji | nilai-p | SK 95% | catatan desain` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan rekomendasi tindak lanjut (misalnya perluasan kohort uji coba).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: draf ringkasan eksekutif untuk Program A vs B ($76$ vs $62$ persen). Latihan: tambahkan catatan kehati-hatian terhadap perbedaan latar belakang siswa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan akreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 10E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan kurikulum baru "pasti gagal" ketika $p=0{,}079$ pada $n=50$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir Besar Efek dan Beda Proporsi Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pelengkap wajib uji hipotesis: estimasi titik dan selang kepercayaan untuk $\pi$, $\pi_1-\pi_2$, NNT, serta perbedaan batas signifikansi versus batas manfaat praktis [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Memilih estimator selang kepercayaan untuk satu proporsi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat cakupan selang Wald, Wilson (1927), dan Agresti-Coull.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selang Wilson jauh lebih unggul daripada Wald klasik [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan cakupan selang Wald pada $n$ kecil dan $\pi$ dekat $0$ atau $1$</li>
    <li>Stabilitas cakupan rata-rata selang Wilson</li>
    <li>Selang Agresti-Coull (tambah 2 sukses dan 2 gagal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agresti-Coull $95$ persen: $\tilde{p}=(x+2)/(n+4)$, $\tilde{p}\pm 1{,}96\sqrt{\tilde{p}(1-\tilde{p})/(n+4)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan Wilson untuk laporan formal dan Agresti-Coull sebagai hitungan mental cepat yang akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x=0, n=20$: Wald $[0;0]$ gagal total, Wilson $[0;\,0{,}161]$ tetap masuk akal. Latihan: hitung Agresti-Coull untuk $x=2, n=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang Bayesian Jeffreys di luar fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai Wald saat proporsi sampel mendekati $0$ atau $1$.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir selisih absolut beda dua proporsi beserta presisinya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interpretasi lebar setengah-selang kepercayaan $z\cdot\text{SE}_{\text{unpool}}$ dalam perencanaan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel minimum berdasarkan target margin galat $E$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setengah-lebar $E=z_{1-\alpha/2}\text{SE}_{\text{unpool}}$</li>
    <li>Rumus cepat batas atas $n=\frac{z^2(0{,}5)}{E^2}$ per grup seimbang</li>
    <li>Trade-off biaya terhadap presisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin galat selisih dua proporsi seimbang paling besar di $\pi_1=\pi_2=0{,}50$: $n=z^2/(2E^2)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan target margin galat dalam poin persen (misalnya $\pm 3$ pp) sebelum menghitung ukuran survei.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: agar margin galat selisih dua proporsi $95$ persen maksimal $\pm 5$ pp ($E=0{,}05$), dibutuhkan $n=1{,}96^2/(2\cdot 0{,}0025)=769$ per kelompok. Latihan: hitung untuk $E=0{,}03$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus terburuk berlaku di sekitar $0{,}50$.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap presisi terhadap daya Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus margin galat satu proporsi $z^2/(4E^2)$ berlaku sama untuk selisih dua proporsi.</p>
  </details>
  <details>
  <summary><h3>C. Metrik NNT dan NNH sebagai penerjemah selisih absolut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah selisih proporsi $|\pi_1-\pi_2|$ menjadi jumlah individu yang perlu diintervensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung NNT beserta rentang ketidakpastiannya dari batas SK selisih [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\text{NNT}=1/|\hat{\Delta}|$</li>
    <li>Pembulatan ke atas ke individu utuh</li>
    <li>Mengapa NNT menjadi tak hingga saat SK mencakup nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NNT}=1/(\hat{p}_1-\hat{p}_2)$ (bila $\hat{p}_1>\hat{p}_2$ adalah manfaat) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari melaporkan interval NNT apabila SK selisih melintasi angka nol (terjadi lompatan ke $\pm\infty$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan kesembuhan $+8$ pp ($0{,}08$) memberi $\text{NNT}=12{,}5\to 13$ pasien. Latihan: hitung NNT untuk selisih $+2$ pp dan $+20$ pp.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi klinis mendalam menjadi milik bidang kedokteran.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10B ke komunikasi keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung NNT memakai rasio risiko relatif alih-alih selisih risiko absolut.</p>
  </details>
  <details>
  <summary><h3>D. Interval kepercayaan rasio risiko (RR) melalui skala logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa selang kepercayaan $RR$ dibangun pada $\ln(RR)$ sebelum dieksponensiasi kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang Wald $95$ persen untuk $RR$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians asimtotik $\ln\widehat{RR}$: $\frac{1-\hat{p}_1}{x_1}+\frac{1-\hat{p}_2}{x_2}$</li>
    <li>Simetri pada skala log</li>
    <li>Eksponensiasi akhir menjaga batas selalu positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exp\left(\ln\widehat{RR}\pm z_{1-\alpha/2}\sqrt{\frac{1-\hat{p}_1}{x_1}+\frac{1-\hat{p}_2}{x_2}}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah angka $1$ berada di dalam selang $RR$ untuk mengecek konsistensi terhadap uji $H_0:RR=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $18/120$ vs $30/120$: $RR=0{,}60$, SE $\ln RR=\sqrt{0{,}85/18+0{,}75/30}=0{,}2687$, SK $[0{,}354;\,1{,}016]$. Latihan: hitung SK $RR$ untuk $24/80$ vs $12/80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila $x_1=0$ atau $x_2=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\widehat{RR}\pm z\cdot\text{SE}$ di skala asli sehingga batas bawah bisa bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Menetapkan ambang efek minimum penting sebelum eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan konsep *Minimum Detectable Effect* (MDE) dan batas manfaat praktis (MCID).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan temuan signifikan secara statistik dari temuan bernilai operasional [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan batas manfaat minimum (misalnya $+2$ pp)</li>
    <li>Pemetaan empat kuadran SK terhadap nol dan MCID</li>
    <li>Penghindaran studi berdaya terlalu tinggi untuk efek remeh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan mantap positif terjadi bila **seluruh** batas bawah selang $95$ persen melampaui batas MCID [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua ujung selang terhadap nol dan MCID sekaligus sebelum menyetujui adopsi kebijakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila MCID $=+5$ pp dan SK adalah $[+2;\,+8]$ pp, hasil signifikan statistik namun belum pasti melampaui ambang praktis. Latihan: tafsirkan SK $[+6;\,+12]$ pp dan $[-1;\,+3]$ pp.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ekuivalensi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10B dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan ambang manfaat setelah mengetahui hasil selisih sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Uji Proporsi dalam Pengambilan Kebijakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan uji proporsi pada kebijakan publik, regulasi mutu, pengalokasian sumber daya, serta etika transparansi ketidakpastian [S1][S2].</p>
  <details>
  <summary><h3>A. Menetapkan tingkat alpha dan beta berdasarkan biaya kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ambang konvensional $\alpha=0{,}05$ perlu disesuaikan dengan risiko keputusan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang kerugian positif palsu vs negatif palsu dalam kebijakan publik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya kesalahan tipe I (adopsi kebijakan tak efektif)</li>
    <li>Biaya kesalahan tipe II (menolak kebijakan bermanfaat)</li>
    <li>Keseimbangan $\alpha$ dan daya $1-\beta$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyesuaian risiko bergantung pada fungsi kerugian $L_I$ dan $L_{II}$ di domain kebijakan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk skrining awal biaya rendah, daya tinggi ($90$ persen) sering lebih penting daripada $\alpha$ amat ketat; untuk keamanan publik, $\alpha$ ketat ($0{,}01$) diutamakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem deteksi dini penyakit langka menoleransi positif palsu tinggi demi menekan negatif palsu. Latihan: bandingkan prioritas $\alpha$ vs $\beta$ untuk peluncuran fitur web vs obat baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori keputusan Bayesian penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke keputusan kebijakan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan $\alpha=0{,}05$ sebagai hukum alam mutlak di seluruh sektor.</p>
  </details>
  <details>
  <summary><h3>B. Batas inferensi survei non-probabilitas dan bias tanggapan</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa rumus uji proporsi mengasumsikan sampel acak murni dari populasi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan galat sampling jauh lebih kecil daripada bias seleksi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan galat sampling acak vs bias sistematis</li>
    <li>Bahaya tingkat respons rendah ($\lt 20$ persen)</li>
    <li>Ilusi presisi palsu dari $n$ sangat besar pada sampel bias</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n$ besar, galat sampling $\propto 1/\sqrt{n}$ mengecil, tetapi bias seleksi tidak mengecil sama sekali [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cara penarikan sampel terlebih dahulu sebelum menghitung nilai-$p$ atau selang kepercayaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jajak pendapat daring dengan $n=50.000$ relawan memiliki margin galat teoretis $\pm 0{,}4$ pp, namun dapat meleset $10$ pp akibat bias pengisian sukarela. Latihan: identifikasi sumber bias pada survei kepuasan pasca-transaksi email.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembobotan survei kompleks berada di Rumpun 08.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin asumsi Bab 1A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar $n$ relawan otomatis memperbaiki akurasi estimasi populasi.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari keputusan tergesa pada hasil batas ambang (p mendekati 0,05)</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan mengapa perbedaan antara $p=0{,}048$ dan $p=0{,}052$ hampir tidak membawa perbedaan bukti nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan nilai-$p$ secara kontinu, bukan dikotomi kaku ya/tidak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas bukti di sekitar $p=0{,}05$</li>
    <li>Penggunaan SK $95$ persen sebagai pelengkap keputusan</li>
    <li>Pentingnya replikasi sebelum investasi besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan statistik amat kecil ($z=1{,}98$ vs $1{,}94$) sudah menyeberangi batas $0{,}05$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika hasil berada di zona abu-abu, usulkan pengujian ulang/eksperimen lanjutan alih-alih keputusan irreversibel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji kebijakan bantuan tunai memberi selisih $+4$ pp ($p=0{,}049$, SK $[+0{,}02;\,+7{,}98]$ pp). Secara substantif belum kokoh. Latihan: hitung selisih $z$ antara $p=0{,}045$ dan $p=0{,}055$.</p>
  <h4>Batas Cakupan</h4>
  <p>Statistik Bayesian kontinu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 10A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan investasi besar hanya karena $p=0{,}049$ lalu membatalkan total saat $p=0{,}051$.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip kehati-hatian pada proporsi kejadian jarang berisiko tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus $0$ kejadian buruk pada $n$ percobaan (aturan tiga / *rule of three*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir batas atas $95$ persen proporsi risiko saat $x=0$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $(1-\pi)^n=0{,}05$</li>
    <li>Hampiran cepat $\pi_{\text{atas}}\approx 3/n$ untuk $n\ge 30$</li>
    <li>Perbandingan terhadap batas atas Wilson</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tiga (Rule of Three): bila $x=0$ dari $n$ pengamatan ($n\ge 30$), batas atas $95$ persen sekitar $3/n$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah melaporkan "risiko nol" hanya karena belum ada kejadian buruk dalam sampel terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0$ efek samping serius dalam $n=100$ pasien masih konsisten dengan laju risiko hingga $3/100=3$ persen. Latihan: verifikasi angka $3/100$ terhadap nilai eksak $1-0{,}05^{1/100}=0{,}0295$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi Poisson laju kejadian waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6A dan Bab 16A untuk kebijakan keselamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan produk "100 persen aman" dari $0$ kecelakaan dalam $20$ uji coba.</p>
  </details>
  <details>
  <summary><h3>E. Transparansi konflik kepentingan dan praregistrasi uji kebijakan</h3></summary>
  <p><strong>Catatan:</strong> Meringkas praktik tata kelola agar uji proporsi kebijakan bebas dari pemilihan metrik pasca-data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga elemen praregistrasi uji eksperimen publik/bisnis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Praregistrasi hipotesis dan metrik utama</li>
    <li>Penetapan ukuran sampel dan aturan berhenti sebelumnya</li>
    <li>Keterbukaan melaporkan hasil tak signifikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pilar praregistrasi: `[Hipotesis & Metrik] + [Ukuran Sampel] + [Rencana Analisis]` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bekukan rencana analisis sebelum pengumpulan data dimulai untuk menjaga integritas nilai-$p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan evaluasi program wajib menyertakan hasil negatif agar tidak terjadi bias publikasi. Latihan: susun lembar praregistrasi singkat untuk uji kampanye SMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum regulasi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup blok kebijakan Bab 17 sebelum kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji 10 metrik biner berbeda lalu hanya menerbitkan satu metrik yang kebetulan $p\lt 0{,}05$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Perbandingan Dua Kampanye</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi kasus terpadu perbandingan dua kampanye digital (A vs B) dari perancangan sampel, analisis independen, audit subkelompok, hingga rekomendasi akhir [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Perumusan tujuan bisnis dan praperencanaan sampel kampanye</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sasaran tingkat konversi kampanye A dan B menjadi hipotesis dan target $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel minimum sebelum eksperimen A/B dijalankan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi dasar A sekitar $8$ persen, target minimal B $+2$ pp ($10$ persen)</li>
    <li>Tingkat $\alpha=0{,}05$ dua sisi, daya $80$ persen</li>
    <li>Pencegahan pengintipan dini (*peeking*)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan rumus dua proporsi seimbang Bab 8B untuk $\pi_1=0{,}08, \pi_2=0{,}10$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tanggal berakhir uji berdasarkan ukuran sampel $n$, bukan berdasarkan munculnya $p\lt 0{,}05$ di hari kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\bar{\pi}=0{,}09$, diperoleh $n=3.213$ pengunjung per lengan ($6.426$ total). Latihan: hitung ulang jika target MDE dinaikkan menjadi $+3$ pp ($11$ persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian sekuensial always-valid di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8B dan Bab 17E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan kampanye A/B tepat saat grafik nilai-$p$ pertama kali turun di bawah $0{,}05$.</p>
  </details>
  <details>
  <summary><h3>B. Eksekusi uji dua proporsi utama dan verifikasi silang</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji skor dua proporsi, pencocokan $\chi^2_1$, dan selang kepercayaan selisih dari hasil akhir kampanye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel $2\times 2$ hasil eksperimen dan mengecek konsistensi kedua rumus [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data akhir: Kampanye A $264/3.300$ ($8{,}0$ persen), B $330/3.300$ ($10{,}0$ persen)</li>
    <li>Uji skor $z$ dan $\chi^2$ Pearson</li>
    <li>Selang Wald selisih dan rasio risiko $RR$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan utama memakai $\bar{p}=(264+330)/6600=0{,}09$ dan $\text{SE}_{\text{pool}}=0{,}007045$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa $z^2$ identik dengan statistik determinan tabel $2\times 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $z=(0{,}10-0{,}08)/0{,}007045=2{,}839$ ($p_{\text{2sisi}}=0{,}0045$), $z^2=8{,}06=\chi^2$, SK selisih $[+0{,}62;\,+3{,}38]$ pp, $RR=1{,}25$. Latihan: hitung SK $95$ persen untuk $RR$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu metrik primer.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 4B–4C, 5B, dan 16D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah penyebut $n$ menjadi hanya pengunjung yang mengklik tautan tanpa mengacak ulang.</p>
  </details>
  <details>
  <summary><h3>C. Audit subkelompok perangkat seluler vs desktop (cek paradoks Simpson)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi hasil kampanye B di dua segmen perangkat utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak terjadi pembalikan tren maupun ketimpangan trafik antar-lengan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan tabel $2\times 2$ menjadi strata seluler dan desktop</li>
    <li>Pengecekan keseimbangan rasio alokasi trafik (Sample Ratio Mismatch)</li>
    <li>Perbandingan selisih tiap strata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah proporsi pengguna seluler serupa di A dan B menggunakan uji homogenitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila rasio pembagian trafik meleset jauh dari 50:50, curigai kesalahan teknis pengacakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluler B $11$ vs A $9$ persen ($+2$ pp); desktop B $8$ vs A $6$ persen ($+2$ pp), keduanya searah sehingga tak ada paradoks Simpson. Latihan: hitung selisih jika alokasi seluler A hanya $30$ persen sedangkan B $70$ persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji interaksi logistik formal ada di Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5C pada data eksperimen digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil agregat tanpa pernah mengecek keseimbangan alokasi antar-segmen.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas bila sebagian kampanye dilakukan pada audiens berulang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah perbaikan bila ditemukan responden yang menerima kedua kampanye sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan irisan audiens berulang dan membandingkan hasilnya memakai McNemar [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi ID pengguna ganda antar-lengan</li>
    <li>Analisis terpisah subkelompok eksklusif (uji bebas) vs irisan (McNemar)</li>
    <li>Pelaporan dampak kontaminasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika proporsi kontaminasi kecil, uji ulang pada kohort bersih; jika besar, terapkan analisis pasangan cocok [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat persentase audiens tumpang tindih sebagai indikator mutu eksperimen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $3.300$ pengguna per lengan, bila $400$ pengguna melihat A dan B sekaligus, laporkan hasil pada $2.900$ murni terpisah serta periksa arah perubahan $400$ pengguna irisan. Latihan: jelaskan mengapa kontaminasi umumnya melemahkan selisih terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Model kausal spillover di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dan Bab 7 dalam audit kualitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pengguna irisan secara sepihak dari satu lengan saja.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi akhir bisnis dan ringkasan eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keputusan peluncuran kampanye B berbasis nilai efek, presisi, dan biaya implementasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan memo ringkas tiga paragraf yang siap disajikan kepada tim bisnis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan temuan kuantitatif ($+2{,}0$ pp, SK $[+0{,}62;\,+3{,}38]$ pp, $p=0{,}0045$)</li>
    <li>Perhitungan dampak finansial skala trafik bulanan</li>
    <li>Rencana pemantauan pasca-peluncuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan peluncuran menimbang apakah batas bawah SK ($+0{,}62$ pp) masih menutup biaya pemeliharaan kampanye B [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan pemantauan ulang selama 2–4 minggu untuk mendeteksi efek kebaruan sementara (*novelty effect*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada trafik $100.000$ kunjungan/bulan, $+2{,}0$ pp setara $+2.000$ konversi (rentang SK $+620$ hingga $+3.380$). Latihan: tulis rekomendasi jika batas bawah $+0{,}62$ pp masih di bawah biaya operasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Proyeksi keuangan rinci di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penyatuan Bab 10E, Bab 16E, dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan lonjakan $+2$ pp akan bertahan selamanya tanpa memantau peluruhan efek kebaruan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis, Penguasaan Konsep, dan Transisi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh arsitektur uji proporsi ke dalam daftar periksa cepat serta menghubungkannya dengan regresi logistik dan analisis data kategorik lanjut [S1][S2][S3][S4].</p>
  <details>
  <summary><h3>A. Ringkasan terpadu seluruh uji proporsi dan sifat kuncinya</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rumus, syarat sampel, padanan selang, dan batas pakai dari enam uji inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi peta lengkap uji proporsi tanpa membuka catatan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu sampel: skor $z$, Yates, eksak binomial</li>
    <li>Dua sampel bebas: skor $z$/$\chi^2$, Yates, Fisher</li>
    <li>Dua sampel berpasangan: McNemar asimtotik dan eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangkar utama: skor 1-sampel memakai $\pi_0$, skor 2-sampel memakai $\bar{p}$, selang Wald memakai $\hat{p}$, McNemar memakai $b+c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks ini sebagai uji mandiri 5 menit sebelum menerapkan metode pada proyek baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebutkan perbedaan galat baku antara uji skor satu sampel, uji skor dua sampel, dan uji McNemar. Latihan: tambahkan satu kolom contoh konteks nyata bagi tiap baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel $2\times 1$ dan $2\times 2$.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar syarat kecukupan antara $n\pi_0$, $E_{\min}$, dan $b+c$.</p>
  </details>
  <details>
  <summary><h3>B. Protokol audit lima langkah sebelum melaporkan hasil uji proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun SOP cepat untuk memastikan analisis bebas kesalahan desain, rumus, atau tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit laporan statistik pihak ketiga secara sistematis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: skala biner & independensi/pasangan</li>
    <li>Cek 2: kecukupan cacah harapan</li>
    <li>Cek 3–5: metode tepat, SK dual & besar efek, kesimpulan proporsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur SOP: `[Desain?] -> [Cacah?] -> [Uji & Ekor?] -> [SK & pp?] -> [Tafsir?]` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kegagalan di cek 1 atau 2 memaksa perbaikan metode sebelum melanjutkan ke pembacaan nilai-$p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit terhadap abstrak medis yang memakai uji bebas pada studi sebelum-sesudah langsung tertangkap pada cek 1. Latihan: terapkan kelima cek pada kasus kampanye Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit inferensi proporsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9, 10, 12, dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melihat tanda bintang signifikansi tanpa memeriksa langkah 1–4.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Rumpun 07: tabel kontingensi r kali c dan nonparametrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tabel $2\times 2$ diperluas ke banyak kategori dan analisis berstrata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan harus beralih ke $\chi^2$ umum, uji Fisher-Freeman-Halton, atau CMH [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perluasan $\sum(O-E)^2/E$ dengan $df=(r-1)(c-1)$</li>
    <li>Analisis tabel $2\times 2\times k$ dengan CMH</li>
    <li>Metode ordinal untuk kategori berurutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $r=2, c=2$, derajat kebebasan $(r-1)(c-1)=1$ kembali tepat ke seluruh hasil buku ini [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji global terlebih dahulu saat kategori lebih dari dua sebelum melakukan perbandingan pasangan terkoreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan kepuasan (ya/tidak) di 4 wilayah memakai $\chi^2$ dengan $df=3$. Latihan: tentukan $df$ bagi tabel $3\times 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan uji CMH atau Kruskal-Wallis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan jalur estafet ke Rumpun 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis kategori berurutan seolah-olah nominal murni sehingga kehilangan daya.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Rumpun 05: regresi logistik untuk banyak prediktor</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan mengapa regresi logistik menjadi generalisasi alami dari perbandingan dua proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan koefisien $\beta_1$ pada satu prediktor biner dengan $\ln(OR)$ tabel $2\times 2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model $\text{logit}(\pi)=\beta_0+\beta_1 x$</li>
    <li>Identitas $e^{\beta_1}=OR$ saat $x\in\{0,1\}$</li>
    <li>Penambahan kovariat perancu secara kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu prediktor biner $x\in\{0,1\}$: $\beta_1=\ln\left(\frac{\pi_1/(1-\pi_1)}{\pi_0/(1-\pi_0)}\right)=\ln(OR)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beralih ke regresi logistik setiap kali terdapat kovariat perancu kontinu (misalnya usia atau pendapatan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data vaksin ($OR=0{,}529$), koefisien logistik $\beta_1=\ln(0{,}529)=-0{,}636$. Latihan: verifikasi hubungan tanda negatif $\beta_1$ terhadap penurunan risiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi iteratif IRLS berada di Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan jalur estafet ke Rumpun 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan banyak stratifikasi manual pada tabel kecil sehingga sel-sel menjadi kosong.</p>
  </details>
  <details>
  <summary><h3>E. Peta bacaan primer terverifikasi untuk pendalaman lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan rujukan berjenjang untuk studi mendalam teori kategorik, laju, dan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sumber akademik primer yang tepat sesuai kebutuhan [S1][S2][S3][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku teks menyeluruh: Agresti (2013) bab 1–3 dan 10</li>
    <li>Buku laju dan ukuran sampel: Fleiss, Levin, & Paik (2003)</li>
    <li>Artikel klasik: Wilson (1927) dan McNemar (1947)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan terverifikasi: `[S1]` Agresti (2013); `[S2]` Fleiss, Levin, & Paik (2003); `[S3]` McNemar (1947); `[S4]` Wilson (1927) [S1][S2][S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari bab 1–3 Agresti untuk fondasi modern, rujuk Fleiss dkk. untuk rumus ukuran sampel lapangan, serta baca makalah asli Wilson dan McNemar untuk intuisi derivasi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang ingin memahami inversi kuadrat selang Wilson dapat meninjau halaman 209–212 `[S4]`. Latihan: cocokkan Bab 7 buku ini dengan `[S3]`.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat sumber terverifikasi yang digunakan sepanjang buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 19 bab dan mengarahkan langsung ke Daftar Pustaka.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip rumus ukuran sampel atau koreksi kesinambungan dari blog tanpa memeriksa sumber primer.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Agresti, A. (2013). <em>Categorical Data Analysis</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-470-46363-5.</li>
  <li><strong>[S2]</strong> Fleiss, J. L., Levin, B., &amp; Paik, M. C. (2003). <em>Statistical Methods for Rates and Proportions</em> (3rd ed.). Wiley-Interscience. ISBN 978-0-471-52629-2.</li>
  <li><strong>[S3]</strong> McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages. <em>Psychometrika</em>, 12(2), 153&ndash;157. DOI: 10.1007/BF02295996.</li>
  <li><strong>[S4]</strong> Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. <em>Journal of the American Statistical Association</em>, 22(158), 209&ndash;212.</li>
</ul>
