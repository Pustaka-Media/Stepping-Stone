<h1>Kurva Memadatkan Ruang dan Fungsi Tak-Diferensiabel</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang 13. Topologi | Rumpun 05. Ruang Fungsi, Baire, dan Dimensi | Blueprint Buku 22</p>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Konstruksi dan analisis sifat kurva pengisi ruang (Peano, Hilbert, Moore, Sierpinski, dan Lebesgue) serta fungsi kontinu yang tak-diferensiabel di mana-mana (Weierstrass, Takagi/gigi gergaji, dan hasil generik kategori Baire). Limit dan kontinuitas dasar pada garis real menjadi milik cabang Calculus Buku 39, sedangkan teori abstrak teorema kategori Baire dan ruang fungsi menjadi milik Buku 20–21.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Sagan, H. (1994). <em>Space-Filling Curves</em>. Universitext, Springer-Verlag New York. ISBN 978-0-387-94265-0 (Bab 1–6).</li>
  <li><strong>[S2]</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Prentice Hall. §44 A Space-Filling Curve, hlm. 271–275.</li>
  <li><strong>[S3]</strong> Oxtoby, J. C. (1971). <em>Measure and Category</em>. Springer-Verlag New York. ISBN 978-0-387-05349-3 (Bab 9–11).</li>
  <li><strong>[S4]</strong> Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em>. Dover Publications (cetak ulang ed. ke-2, 1978). ISBN 978-0-486-68735-3.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan kurva pengisi ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mengapa intuisi tentang kurva satu dimensi runtuh ketika pemetaan kontinu surjektif dari selang satuan ke persegi satuan dikonstruksi secara ketat.</p>

  <details>
  <summary><h3>A. Pemetaan kontinu surjektif dari selang ke persegi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan konsep lintasan parametrik dari citra geometris tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan syarat matematis suatu pemetaan $f:[0,1]\to[0,1]^2$ disebut kurva pengisi ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Mendefinisikan surjektivitas pada persegi satuan, membedakan kardinalitas Cantor dari pemetaan kontinu, dan meninjau peran teorema Netto mengenai ketiadaan bijeksi kontinu antara $[0,1]$ dan $[0,1]^2$. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva parametrik adalah fungsi kontinu $f:[0,1]\to\mathbb{R}^2$; ia mengisi ruang bila $f([0,1])=[0,1]^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji domain kompak $[0,1]$; 2) Periksa kekontinuan pada setiap komponen koordinat $(x(t),y(t))$; 3) Buktikan citra $f([0,1])$ padat sekaligus tertutup di $[0,1]^2$ sehingga $f([0,1])=[0,1]^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan $g(t)=(t,t^2)$ yang hanya membentuk busur parabola dengan barisan poligonal $f_n$ yang menempel di seluruh titik pusat $4^n$ subpersegi; latihan: buktikan $f_1(t)$ garis lurus tidak pernah surjektif ke $[0,1]^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pemetaan dari selang kompak $[0,1]$ ke persegi $[0,1]^2$; perluasan ke kubus $\mathbb{R}^n$ dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengandaikan pengertian himpunan kompak dan kontinu dari Buku 12–14 serta mengantar ke konstruksi eksplisit Peano pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira adanya bijeksi himpunan Cantor $[0,1]\leftrightarrow[0,1]^2$ otomatis menjamin adanya bijeksi kontinu.</p>
  </details>

  <details>
  <summary><h3>B. Paradoks kardinalitas versus dimensi topologis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak temuan Cantor (1877) terhadap pengertian dimensi klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa argumen kardinalitas tidak cukup menentukan dimensi tanpa syarat kekontinuan.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau konstruksi penyisipan digit desimal antara satu bilangan real dan pasangan bilangan real, lalu menunjukkan titik diskontinuitas pada pemetaan inversnya. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $t=0.d_1d_2d_3d_4\dots$, pemetaan Cantor $\phi(t)=(0.d_1d_3\dots,0.d_2d_4\dots)$ tidak kontinu di titik dengan ekspansi ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil titik ambiguitas $x=0.5000\dots=0.4999\dots$; 2) Hitung nilai komponen pertama dari kedua representasi; 3) Tunjukkan selisih positif tetap sehingga $\phi$ gagal kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t=0.4999\dots$ dan $t=0.5000\dots$ memetakannya ke $(0.499\dots,0.999\dots)=(0.5,1)$ vs $(0.5,0)$; latihan: cari dua titik lain dengan selisih $10^{-k}$ yang terpisah lebih dari $0.1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti lengkap teorema Invarian Domain Brouwer yang menjadi wilayah Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual sebelum membahas batas topologis definisi kurva pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ekspansi desimal selalu tunggal untuk setiap bilangan real di $[0,1]$.</p>
  </details>

  <details>
  <summary><h3>C. Strategi hampiran barisan poligonal</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan ide kunci bahwa kurva limit diperoleh melalui barisan fungsi Cauchy seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kriteria konvergensi seragam untuk barisan kurva $f_n:[0,1]\to[0,1]^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Menguraikan peran kelengkapan ruang $C([0,1],\mathbb{R}^2)$ terhadap norma supremum dan syarat diameter subpersegi menuju nol. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma supremum didefinisikan sebagai $\|f-g\|_\infty=\sup_{t\in[0,1]}\|f(t)-g(t)\|_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $f_{n+1}(t)$ berada dalam subpersegi yang sama dengan $f_n(t)$ untuk setiap subselang partisi; 2) Taksir $\|f_{n+1}-f_n\|_\infty\le \sqrt{2}\,r^{-n}$; 3) Gunakan deret geometri untuk menyimpulkan barisan Cauchy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $r=3$, jarak maksimum antar-tahap adalah $\sqrt{2}\cdot 3^{-n}$ sehingga $\|f_m-f_n\|_\infty\le \frac{3\sqrt{2}}{2}3^{-n}$; latihan: hitung batas galat untuk $r=2$ dan $n=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ulang kelengkapan $\mathbb{R}^2$ yang sudah dibahas di Calculus dan Ruang Metrik Buku 01–05.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan konstruksi analitis pada Bab 2 dan kekonvergenan seragam Buku 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi titik demi titik sudah cukup menjamin kekontinuan fungsi limit.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria kepadatan citra limit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa titik-titik sudut atau pusat subpersegi memastikan surjektivitas penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa citra limit $f([0,1])$ sama dengan seluruh $[0,1]^2$ melalui argumen bola $\varepsilon$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan kekompakan $[0,1]$ untuk menyatakan $f([0,1])$ tertutup, lalu menunjukkan jarak setiap $p\in[0,1]^2$ ke $f([0,1])$ kurang dari $\varepsilon$ untuk sebarang $\varepsilon\gt 0$. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu himpunan $A\subset X$ padat di $X$ jika $\overline{A}=X$; karena $f([0,1])$ kompak di Hausdorff, ia tertutup sehingga $\overline{f([0,1])}=f([0,1])$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $p\in[0,1]^2$ dan $\varepsilon\gt 0$; 2) Pilih $n$ sehingga diameter subpersegi lebih kecil dari $\varepsilon/2$; 3) Ambil $t_n$ dengan $f_n(t_n)$ di subpersegi $p$ lalu gunakan ketaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tahap $n=4$ pembagian triadik, diameter subpersegi $\sqrt{2}/81\lt 0.018$; latihan: tentukan $n$ minimum agar jarak setiap titik persegi ke $f_n([0,1])$ tidak melebihi $10^{-3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen hanya berlaku bila ruang target $[0,1]^2$ kompak dan Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola bukti standar yang dipakai ulang pada kurva Hilbert dan Moore di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembuktian sifat tertutup $f([0,1])$ dan langsung mengklaim padat sama dengan penuh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memetakan subselang ke subpersegi</h3></summary>
  <p><strong>Catatan:</strong> Membangun kepekaan geometris terhadap partisi rekursif satu ke banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan korespondensi subselang $I_k=[k/4,(k+1)/4]$ ke empat kuadran persegi satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Melatih penomoran subselang yang mempertahankan ketetanggaan sisi bersama antar-subpersegi berurutan. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua subpersegi $Q_k$ dan $Q_{k+1}$ bertetangga sisi jika irisannya berupa satu ruas garis utuh, bukan sekadar satu titik sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $[0,1]$ menjadi 4 subselang sama panjang; 2) Urutkan keempat kuadran persegi sedemikian rupa sehingga $Q_k\cap Q_{k+1}$ berupa sisi penuh; 3) Tandai titik masuk dan keluar tiap kuadran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: urutan kuadran kiri-bawah $\to$ kiri-atas $\to$ kanan-atas $\to$ kanan-bawah memenuhi syarat sisi bersama; latihan: buktikan urutan baris demi baris melanggar syarat ketetanggaan di antara kuadran ke-2 dan ke-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan aturan rotasi dan pencerminan rekursif penuh yang dirinci di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi geometris untuk kurva Peano (Bab 2) dan Hilbert (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan subpersegi yang hanya bertemu diagonal sehingga gagal tersambung kontinu pada batas.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keanehan citra limit</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi hilangnya sifat injektif dan munculnya titik berlipat ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji mengapa kurva pengisi ruang harus memuat titik dengan lebih dari satu pratitik.</p>
  <h4>Poin bahasan</h4>
  <p>Menganalisis alasan geometris di balik munculnya titik temu ganda, lipat tiga, atau lipat empat pada batas subpersegi bersama. Pembahasan merujuk pada kerangka historis kurva surjektif dalam [S1] Bab 1 dan motivasi §44 di [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiplisitas titik $p$ adalah kardinalitas himpunan pratitik $|f^{-1}(\{p\})|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih titik sudut bersama dari empat subpersegi pada tingkat $n=1$; 2) Bangun empat barisan subselang bersarang di tiap kuadran yang mengerucut ke titik tersebut; 3) Tunjukkan batas titik masing-masing barisan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat persegi $(1/2,1/2)$ pada kurva Peano dapat dicapai dari setidaknya dua cabang subselang terner; latihan: temukan pratitik ganda untuk titik $(1/3,1/3)$ pada tahap kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti umum teorema ketiadaan bijeksi kontinu diselesaikan pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke analisis formal sifat kurva pengisi ruang di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik ganda hanya terjadi pada tahap berhingga dan menghilang saat $n\to\infty$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Konstruksi kurva Peano</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan konstruksi analitis asli Giuseppe Peano (1890) menggunakan ekspansi basis 3 dan operator pencerminan digit.</p>

  <details>
  <summary><h3>A. Ekspansi terner pada selang satuan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah parameter $t\in[0,1]$ menjadi barisan digit basis tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan setiap $t\in[0,1]$ dalam bentuk $t=\sum_{k=1}^\infty t_k 3^{-k}$ dengan $t_k\in\{0,1,2\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Membahas aturan konversi, representasi ganda pada bilangan rasional triadik $m/3^k$, dan peran operator komplemen $k(d)=2-d$. Rincian partisi sembilan persegi dan ekspansi terner mengacu pada konstruksi asli Peano dalam [S1] Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator pencerminan digit didefinisikan sebagai $k(0)=2, k(1)=1, k(2)=0$, yaitu $k(d)=2-d$, dan iterasinya $k^s(d)$ bersifat periodik dengan periode 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan $t$ dalam basis 3; 2) Definisikan $s_n=\sum_{j=1}^n t_{2j-1}$ dan $u_n=\sum_{j=1}^n t_{2j}$; 3) Gunakan paritas $s_n$ dan $u_n$ untuk menentukan tanda pencerminan digit koordinat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t=1/3=(0.1000\dots)_3=(0.0222\dots)_3$ dengan $k(0)=2, k(2)=0$; latihan: hitung 6 digit terner pertama untuk $t=5/12$ dan $t=7/9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi biner atau kuaterner yang dipakai pada kurva Hilbert di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan gagasan partisi dari Bab 1 ke perumusan aritmetika eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kesamaan nilai fungsi pada dua ekspansi bilangan rasional triadik.</p>
  </details>

  <details>
  <summary><h3>B. Rumus eksplisit koordinat Peano</h3></summary>
  <p><strong>Catatan:</strong> Menulis formula aritmetika langsung tanpa mengandalkan sketsa visual semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan koordinat $(x(t),y(t))$ Peano secara eksplisit dari digit terner $t$.</p>
  <h4>Poin bahasan</h4>
  <p>Memisahkan digit ganjil untuk $x(t)$ dan digit genap untuk $y(t)$ sambil menerapkan operator $k$ sebanyak jumlah digit pasangan sebelumnya. Rincian partisi sembilan persegi dan ekspansi terner mengacu pada konstruksi asli Peano dalam [S1] Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat Peano: $x(t)=\sum_{n=1}^\infty 3^{-n} k^{t_2+t_4+\dots+t_{2n-2}}(t_{2n-1})$ dan $y(t)=\sum_{n=1}^\infty 3^{-n} k^{t_1+t_3+\dots+t_{2n-1}}(t_{2n})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan indeks ganjil dan genap dari digit $t$; 2) Hitung jumlah kumulatif digit indeks berlawanan mod 2; 3) Terapkan $k$ bila jumlah ganjil, lalu jumlahkan deret dengan bobot $3^{-n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=(0.1210\dots)_3$, $t_1=1, t_2=2, t_3=1, t_4=0$ memberi $x_1=1, x_2=k^2(1)=1, y_1=k^1(2)=0, y_2=k^2(0)=0$; latihan: hitung dua digit pertama $(x,y)$ untuk $t=(0.2102\dots)_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji konstruksi aritmetika Peano standar pada $[0,1]^2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan rumus eksplisit yang kekontinuannya diverifikasi pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan indeks $t_{2n-2}$ menjadi $t_{2n}$ sehingga rumus menjadi sirkular.</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi kekonsistenan pada titik triadik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan definisi $(x(t),y(t))$ tidak bergantung pada pilihan ekspansi ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa ekspansi berakhir $0$ dan berakhir $2$ untuk $t=m/3^p$ menghasilkan koordinat $(x,y)$ identik.</p>
  <h4>Poin bahasan</h4>
  <p>Memeriksa kasus eksak $t_p\in\{1,2\}$ diikuti seluruh $0$ dibandingkan $t_p-1$ diikuti seluruh $2$ dan melacak efek paritas operator $k$. Rincian partisi sembilan persegi dan ekspansi terner mengacu pada konstruksi asli Peano dalam [S1] Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua barisan digit berbeda untuk $t$ yang sama disebut ekuivalen triadik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $t=(0.t_1\dots t_{p-1}a\,000\dots)_3$ dan $t=(0.t_1\dots t_{p-1}(a-1)\,222\dots)_3$; 2) Pisahkan kasus $p$ ganjil dan $p$ genap; 3) Tunjukkan ekor deret $x$ dan $y$ menghasilkan bilangan real yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=(0.1000\dots)_3=(0.0222\dots)_3$, ekspansi pertama memberi $x=(0.1000\dots)_3=1/3$ dan $y=(0.2222\dots)_3=1$ (karena $k^1(0)=2$), sedangkan ekspansi kedua memberi $x=(0.0222\dots)_3=1/3$ dan $y=(0.2222\dots)_3=1$ (karena $k^0(2)=2$ dan $k^2(2)=2$); latihan: uji $t=(0.21000\dots)_3=(0.20222\dots)_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada representasi basis 3 klasik tanpa generalisasi ke basis ganjil $2m+1$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin fungsi Peano terdefinisi dengan baik sebelum pembuktian kekontinuan di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika $x$ cocok maka $y$ otomatis cocok tanpa mengecek pergeseran paritas.</p>
  </details>

  <details>
  <summary><h3>D. Interpretasi geometris sembilan subpersegi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rumus aritmetika ke pola lintasan huruf-S terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar tahapan $n=1$ dan $n=2$ dari kurva Peano sebagai urutan 9 lalu 81 subpersegi.</p>
  <h4>Poin bahasan</h4>
  <p>Menelusuri bagaimana nilai $t_1\in\{0,1,2\}$ memilih kolom dan $t_2\in\{0,1,2\}$ memilih baris dengan arah bolak-balik saat $t_1=1$. Rincian partisi sembilan persegi dan ekspansi terner mengacu pada konstruksi asli Peano dalam [S1] Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap ke-$n$ membagi $[0,1]^2$ menjadi $9^n$ persegi kongruen bersisi $3^{-n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun grid $3\times 3$ dari kiri-bawah; 2) Jalankan urutan kolom $0$ ke atas, kolom $1$ ke bawah, kolom $2$ ke atas; 3) Ganti tiap subpersegi dengan versi terorientasi pada tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan $(t_1,t_2)$ bergerak $(0,0)\to(0,1)\to(0,2)\to(1,2)\to(1,1)\to(1,0)\to(2,0)\to(2,1)\to(2,2)$; latihan: petakan koordinat sudut keluar sel $(1,1)$ ke sel masuk $(1,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Gambar poligonal hanyalah hampiran; sifat kurva limit wajib dibuktikan lewat digit terner.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan visual bagi latihan iterasi di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar ulang pola orientasi sama pada kolom tengah sehingga terjadi lompatan.</p>
  </details>

  <details>
  <summary><h3>E. Sifat surjektif melalui pembalikan digit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan setiap titik $(x,y)\in[0,1]^2$ memiliki minimal satu pratitik $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi digit terner $t$ secara rekursif dari ekspansi terner $(x,y)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan sifat involusi $k(k(d))=d$ untuk memulihkan $t_{2n-1}$ dan $t_{2n}$ satu per satu. Rincian partisi sembilan persegi dan ekspansi terner mengacu pada konstruksi asli Peano dalam [S1] Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $k$ adalah involusi ($k^{-1}=k$), setiap digit $(x_n,y_n)$ menentukan secara unik $(t_{2n-1},t_{2n})$ bila digit sebelumnya sudah diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $t_1=x_1$; 2) Hitung $t_2=k^{t_1}(y_1)$; 3) Secara induktif tentukan $t_{2n-1}=k^{t_2+\dots+t_{2n-2}}(x_n)$ dan $t_{2n}=k^{t_1+\dots+t_{2n-1}}(y_n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x=(0.20\dots)_3$ dan $y=(0.12\dots)_3$, diperoleh $t_1=2$, $t_2=k^2(1)=1$, $t_3=k^1(0)=2$, $t_4=k^{2+2}(2)=k^4(2)=2$ (sehingga $t=(0.2122\dots)_3$); latihan: rekonstruksi 4 digit pertama $t$ bagi $(x,y)=(1/2, 1/4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kardinalitas serat $f^{-1}(x,y)$ secara menyeluruh (dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konstruksi Peano sebelum seluruh sifat topologis diuji pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa titik $(x,y)$ dengan koordinat triadik memberi lebih dari satu barisan pratitik valid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat kurva pengisi ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara formal kekontinuan, ketidakbijektifan, kekontinuan Hölder, dan pengawetan ukuran pada kurva pengisi ruang.</p>

  <details>
  <summary><h3>A. Pembuktian kekontinuan seragam kurva Peano</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada loncatan pada pemetaan Peano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $|t-t'|\lt 3^{-2n}$ berimplikasi $\|f(t)-f(t')\|_\infty\le 3^{-n}$.</p>
  <h4>Poin bahasan</h4>
  <p>Memanfaatkan kesamaan $2n$ digit awal antara dua bilangan yang berdekatan atau pemeriksaan dua ekspansi pada titik batas triadik. Uraian sifat surjektif, kekontinuan seragam, dan ketidakbijektifan bersandar pada [S1] Bab 3 serta [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus kekontinuan $\omega_f(\delta)=\sup_{|t-t'|\le\delta}\|f(t)-f(t')\|_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $t,t'\in[0,1]$ dengan $|t-t'|\lt 3^{-2n}$; 2) Pastikan keduanya berada pada subselang triadik yang sama atau bersebelahan; 3) Taksir selisih ekor deret $x$ dan $y$ maksimum $3^{-n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $t,t'$ berjarak kurang dari $3^{-4}=1/81$, maka $\max(|x(t)-x(t')|,|y(t)-y(t')|)\le 1/9$; latihan: cari $\delta$ eksplisit untuk $\varepsilon=0.01$ pada metrik Euklides.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti spesifik untuk kurva Peano; varian kurva Lebesgue menggunakan pendekatan ruang Cantor di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti definisi eksak di Bab 2 dan digunakan kembali pada analisis Hölder.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $|t-t'|\lt 3^{-2n}$ selalu memaksa $2n$ digit terner pertama $t$ dan $t'$ identik persis.</p>
  </details>

  <details>
  <summary><h3>B. Eksponen Hölder dan ketiadaan sifat Lipschitz</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa kasar perilaku lokal kurva pengisi ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kurva pengisi ruang Peano berorde Hölder $1/2$ dan mustahil bersifat Lipschitz.</p>
  <h4>Poin bahasan</h4>
  <p>Menghubungkan batas $\|f(t)-f(t')\|_2\le C|t-t'|^{1/2}$ dengan fakta bahwa pemetaan Lipschitz memetakan himpunan berdimensi Hausdorff 1 ke himpunan berluas nol. Uraian sifat surjektif, kekontinuan seragam, dan ketidakbijektifan bersandar pada [S1] Bab 3 serta [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f$ bersifat $\alpha$-Hölder jika ada $C\gt 0$ sehingga $\|f(t)-f(t')\|_2\le C|t-t'|^\alpha$ untuk semua $t,t'$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari $\|f(t)-f(t')\|_\infty\le 3^{-n}$ saat $|t-t'|\lt 3^{-2n}$, pilih $n$ sehingga $3^{-2(n+1)}\le |t-t'|\lt 3^{-2n}$; 2) Substitusikan $3^{-n}\le 3|t-t'|^{1/2}$; 3) Untuk ketidak-Lipschitzan, bandingkan ukuran 2D citra dari partisi $N$ selang berpanjang $1/N$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $f$ berkonstanta Lipschitz $L$, citra $[0,1]$ termuat dalam $N$ bola berjari-jari $L/N$ berluas total $\le N\pi L^2/N^2=\pi L^2/N\to 0$, kontradiksi dengan luas $1$; latihan: hitung konstanta $C$ untuk metrik Euklides.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dimensi Hausdorff umum secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis metrik dengan sifat tak-diferensiabel di Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat kontinu Hölder $1/2$ sudah cukup untuk menjamin kurva dapat diturunkan hampir di mana-mana.</p>
  </details>

  <details>
  <summary><h3>C. Ketidakbijektifan dan bukti ketiadaan injektivitas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tidak mungkin ada kurva pengisi ruang yang bersifat satu-satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dengan argumen keterhubungan bahwa setiap pemetaan kontinu surjektif $[0,1]\to[0,1]^2$ gagal injektif.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan teorema bahwa bijeksi kontinu dari ruang kompak ke Hausdorff adalah homeomorfisma, lalu menghapus satu titik interior $t_0\in(0,1)$. Uraian sifat surjektif, kekontinuan seragam, dan ketidakbijektifan bersandar pada [S1] Bab 3 serta [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong (<em>cut point</em>) adalah titik $p\in X$ sedemikian sehingga $X\setminus\{p\}$ tidak terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan $f:[0,1]\to[0,1]^2$ bijeksi kontinu; 2) Simpulkan $f$ homeomorfisma; 3) Hapus $1/2$ dari $[0,1]$ (terputus) dan $f(1/2)$ dari $[0,1]^2$ (tetap terhubung), memicu kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi satuan dikurangi satu titik masih terhubung lintasan karena dua titik selalu bisa memutar mengitari titik yang dihapus; latihan: adaptasikan bukti yang sama untuk $[0,1]\to S^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai argumen titik potong dasar; kasus dimensi tinggi umum membutuhkan Invarian Domain di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Meruntuhkan ekspektasi bijeksi kontinu dari Bab 1 dan mengantar ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat kekompakan $[0,1]$ saat menyimpulkan bijeksi kontinu menjadi homeomorfisma.</p>
  </details>

  <details>
  <summary><h3>D. Ketakterdiferensialan dan panjang tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kurva pengisi ruang tidak memiliki panjang busur berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan variasi total barisan poligonal kurva Peano divergen ke tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung panjang lintasan poligonal tahap ke-$n$ yang menghubungkan $9^n$ titik pusat subpersegi dengan jarak langkah $3^{-n}$. Uraian sifat surjektif, kekontinuan seragam, dan ketidakbijektifan bersandar pada [S1] Bab 3 serta [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang busur kurva $f$ adalah $L(f)=\sup_P \sum_{i=1}^m \|f(t_i)-f(t_{i-1})\|_2$ atas semua partisi $P$ dari $[0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk partisi $P_n$ pada titik-titik tengah subselang $9^{-n}$; 2) Hitung jumlah $9^n-1$ ruas masing-masing berpanjang $\ge 3^{-n}$; 3) Ambil limit $n\to\infty$ untuk mendapat $L_n\ge 3^n-3^{-n}\to\infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=1,2,3$ panjang poligonal pusat Peano sekurang-kurangnya $8/3, 80/9, 728/27$; latihan: buktikan setiap kurva surjektif ke $[0,1]^2$ tidak rektifikabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memformulasikan integral Lebesgue-Stieltjes pada kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan geometri kurva ke fungsi tak-diferensiabel Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika $f_n\to f$ seragam maka $\lim L(f_n)=L(f)$.</p>
  </details>

  <details>
  <summary><h3>E. Sifat pengawetan ukuran pada kurva Peano dan Hilbert</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bagaimana ukuran Lebesgue 1D berubah menjadi ukuran 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa prapeta setiap subpersegi triadik memiliki ukuran Lebesgue sama dengan luas subpersegi tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung ukuran 1D himpunan $f^{-1}(Q)$ untuk setiap subpersegi $Q$ tingkat ke-$n$ dan memperluas ke himpunan Borel. Uraian sifat surjektif, kekontinuan seragam, dan ketidakbijektifan bersandar pada [S1] Bab 3 serta [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $f$ mengawetkan ukuran jika $\lambda_1(f^{-1}(E))=\lambda_2(E)$ untuk setiap himpunan Borel $E\subset[0,1]^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa untuk subpersegi triadik $Q$ sisi $3^{-n}$, bagian dalam $f^{-1}(Q)$ berupa satu selang berpanjang $9^{-n}=\text{luas}(Q)$; 2) Pastikan batas memiliki ukuran nol; 3) Gunakan kelas monoton/$\pi$-$\lambda$ untuk seluruh Borel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $Q=[0,1/3]\times[0,1/3]$ mempunyai prapeta berisi selang $[0,1/9]$ berpanjang $1/9$; latihan: hitung $\lambda_1(f^{-1}([0,1]\times[0,2/3]))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyatakan prinsip pengawetan ukuran; bukti teorema $\pi$-$\lambda$ penuh berada di Teori Ukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sifat penting yang membedakan Peano/Hilbert dari kurva pengisi ruang tak seragam lainnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua fungsi kontinu surjektif dari $[0,1]$ ke $[0,1]^2$ otomatis mengawetkan ukuran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Akibat bagi definisi kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas krisis dan pembaruan definisi matematis kurva pada akhir abad ke-19 hingga awal abad ke-20 (Jordan, Peano, Hahn–Mazurkiewicz).</p>

  <details>
  <summary><h3>A. Pembedaan lintasan parametrik dan kurva Jordan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa syarat injektivitas wajib ditambahkan agar citra tidak mengisi bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kurva parametrik kontinu, busur sederhana (arc), dan kurva tertutup sederhana (Jordan curve).</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah bagaimana syarat satu-satu mengembalikan karakter satu dimensi dari citra pemetaan $[0,1]\to\mathbb{R}^2$. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Busur sederhana adalah citra pemetaan kontinu injektif $f:[0,1]\to\mathbb{R}^2$; kurva Jordan adalah citra kontinu injektif $S^1\to\mathbb{R}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kekontinuan $f$; 2) Cek injektivitas pada $[0,1]$ (atau $S^1$); 3) Gunakan kekompakan domain untuk menyimpulkan $f$ adalah pembenaman (<em>embedding</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Peano adalah kurva kontinu tetapi bukan busur sederhana; lingkaran satuan adalah kurva Jordan; latihan: klasifikasikan kurva angka-8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Kurva Jordan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung hasil ketidakbijektifan di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap lintasan kontinu sebagai kurva sederhana.</p>
  </details>

  <details>
  <summary><h3>B. Sekilas teorema Hahn–Mazurkiewicz</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan karakterisasi penuh ruang yang dapat diisi oleh kurva kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat perlu dan cukup suatu ruang Hausdorff menjadi citra kontinu dari $[0,1]$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengenalkan istilah kontinum Peano: ruang metrik kompak, terhubung, dan terhubung lokal. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu ruang Hausdorff $X$ adalah citra kontinu dari $[0,1]$ jika dan hanya jika $X$ kompak, terhubung, terhubung lokal, dan metrizabel (atau terhitung kedua).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kekompakan $X$; 2) Periksa keterhubungan; 3) Periksa keterhubungan lokal di setiap titik; 4) Periksa sifat metrizabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $[0,1]^n$ dan $S^n$ merupakan kontinum Peano, sedangkan <em>topologist's sine curve</em> gagal terhubung lokal; latihan: uji apakah sisir topologi (<em>comb space</em>) adalah kontinum Peano.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan pernyataan dan pengujian syarat, bukan pembuktian penuh yang memerlukan ruang Cantor lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pandangan topologi umum dari Buku 11–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keterhubungan lintasan (<em>path-connected</em>) sudah cukup menggantikan keterhubungan lokal.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa contoh tandingan topologi bukan kurva sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menguji batas definisi kurva pada ruang klasik di luar persegi satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kegagalan syarat kontinum Peano pada kurva sinus topolog dan himpunan Cantor.</p>
  <h4>Poin bahasan</h4>
  <p>Menganalisis ketidak-terhubungan pada himpunan Cantor dan gagalnya keterhubungan lokal pada garis $(0,y)$ di kurva sinus topolog. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva sinus topolog adalah $\{(x,\sin(1/x)):0\lt x\le 1\}\cup\{(0,y):-1\le y\le 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih titik $(0,0)$ dan bola $B((0,0),1/2)$; 2) Tunjukkan setiap lingkungan memuat tak hingga banyak komponen terpisah dari grafik sinus; 3) Simpulkan bukan citra kontinu $[0,1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor kompak dan metrizabel tetapi terputus total sehingga tidak bisa diisi kurva kontinu; latihan: uji sifat lokal di titik $(0,1)$ pada kurva sinus topolog.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas versi ruang non-metrizabel seperti garis panjang (<em>long line</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan daftar ruang pada [S4] dan mempersiapkan pembahasan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan tertutup terbatas di $\mathbb{R}^2$ selalu dapat ditelusuri satu lintasan kontinu.</p>
  </details>

  <details>
  <summary><h3>D. Batas definisi dimensi pra-topologi</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa jumlah parameter gagal menjadi definisi dimensi yang kokoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan jumlah parameter bebas dengan konsep dimensi topologis Lebesgue.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau bagaimana kurva Peano memetakan 1 parameter ke ruang berdimensi 2 dan mengapa definisi dimensi harus invarian homeomorfisma. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian topologis adalah sifat ruang yang dipertahankan oleh setiap homeomorfisma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan 1 parameter kontinu dapat mengisi $[0,1]^2$; 2) Tinjau bahwa homeomorfisma mempertahankan titik potong sedangkan surjeksi biasa tidak; 3) Catat perlunya definisi dimensi berbasis penutup terbuka (Bab 1 Buku 23).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis dan persegi keduanya bisa disurjeksikan oleh $[0,1]$, tetapi tidak homeomorfik; latihan: buat daftar 3 sifat yang gugur di bawah surjeksi kontinu tetapi lestari di bawah homeomorfisma.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan penuh teori dimensi menjadi milik Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami ke Buku 23 dalam rumpun yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi suatu objek sama dengan jumlah variabel parameter yang cukup untuk melukisnya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengklasifikasi ruang sebagai kontinum Peano</h3></summary>
  <p><strong>Catatan:</strong> Mengasah kemampuan diagnosis syarat Hahn–Mazurkiewicz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu ruang di $\mathbb{R}^2$ atau $\mathbb{R}^3$ dapat diisi kurva kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Mengerjakan uji tiga syarat (kompak, terhubung, terhubung lokal) pada beberapa contoh geometris dan fraktal. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan segitiga Sierpinski kompak, terhubung, dan terhubung lokal sehingga termasuk kontinum Peano.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah ruang tertutup dan terbatas (Heine–Borel); 2) Uji keterhubungan lintasan; 3) Periksa bola kecil di titik batas kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gabungan tak hingga lingkaran $C_n$ yang berpusat $(1/n,0)$ berjari-jari $1/n$ (anting Hawaii) bersifat kontinum Peano; latihan: uji apakah bidang $\mathbb{R}^2$ utuh termasuk kontinum Peano.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji ruang bagian $\mathbb{R}^2$ atau $\mathbb{R}^3$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke contoh kurva pengisi ruang aneh pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uji ketertutupan pada himpunan terbatas seperti cakram terbuka.</p>
  </details>

  <details>
  <summary><h3>F. Dampak pada definisi analisis modern</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kurva Peano dalam transisi sejarah menuju analisis rigoris abad ke-20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum bagaimana kurva Peano mendorong pemisahan tegas antara intuisi gambar dan pembuktian formal.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah pergantian paradigma dari definisi geometris Euclid ke definisi himpunan-fungsi Cauchy–Weierstrass–Peano. Diskusi pemisahan definisi kurva Jordan dan dimensi ruang memanfaatkan uraian [S1] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketajaman definisi menuntut pemisahan konsep: <em>lintasan kontinu</em> (pemetaan), <em>citra</em> (himpunan), dan <em>dimensi</em> (invarian homeomorfisma).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi asumsi implisit pada definisi pra-1890; 2) Tunjukkan contoh tandingan Peano yang merobohkan asumsi tersebut; 3) Formulasi definisi modern yang tahan uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti "kurva adalah lintasan yang bergerak halus" menjadi definisi pasangan $(f, [0,1])$ dengan sifat terpisah; latihan: rumuskan kritik serupa untuk klaim "kontinu berarti dapat digambar tanpa angkat pensil".</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat konseptual historis tanpa derivasi aljabar baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan mentalitas rigoris untuk kejutan kedua buku ini: fungsi tak-diferensiabel di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva Peano sekadar anomali tanpa pengaruh pada fondasi kalkulus dan topologi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Gagasan fungsi kontinu tak terdiferensialkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari kurva 2D ke fungsi real satu peubah yang kontinu di seluruh garis namun tak memiliki turunan di satu titik pun.</p>

  <details>
  <summary><h3>A. Mitos kekontinuan hampir pasti diferensiabel</h3></summary>
  <p><strong>Catatan:</strong> Membongkar keyakinan keliru abad ke-19 bahwa titik sudut hanya berjumlah terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan matematis antara <em>kontinu</em>, <em>kontinu Lipschitz</em>, dan <em>diferensiabel</em> pada $\mathbb{R}$.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau fungsi $|x|$ yang memiliki satu sudut, lalu memikirkan akibat penumpukan osilasi frekuensi tinggi tak berhingga kali. Kerangka analitis ketakterdiferensialan dan sejarah Bolzano–Weierstrass mengikuti [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f:\mathbb{R}\to\mathbb{R}$ diferensiabel di $x_0$ jika limit $L=\lim_{h\to 0}\frac{f(x_0+h)-f(x_0)}{h}$ ada dan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kekontinuan seragam sebagai batas osilasi vertikal; 2) Bandingkan laju perubahan rasio $\Delta y/\Delta x$; 3) Tunjukkan deret osilasi seragam tetap kontinu sambil membuat rasio selisih tak terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $g(x)=|x|$ memiliki kemiringan $-1$ dan $+1$ di $0$, sedangkan deret $\sum 2^{-k}d(2^k x)$ menumpuk sudut pada seluruh titik dyadik; latihan: tunjukkan $f(x)=x\sin(1/x)$ kontinu di $0$ namun tak diferensiabel di $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema diferensiasi fungsi monoton Lebesgue.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan paradigma contoh tandingan pada Bab 4 dan mengantar ke konstruksi Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan tak hingga banyak fungsi mulus secara konvergen seragam pasti menghasilkan fungsi mulus.</p>
  </details>

  <details>
  <summary><h3>B. Syarat perlu deret fungsi Weierstrass</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan keluarga fungsi Weierstrass klasik $W_{a,b}(x)=\sum_{n=0}^\infty a^n\cos(b^n\pi x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji-M Weierstrass untuk membuktikan kekontinuan fungsi $W_{a,b}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah syarat $0\lt a\lt 1$ untuk konvergensi seragam serta syarat $ab\ge 1$ (Hardy, 1916) untuk ketakterdiferensialan. Kerangka analitis ketakterdiferensialan dan sejarah Bolzano–Weierstrass mengikuti [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji-M Weierstrass menyatakan jika $|u_n(x)|\le M_n$ dan $\sum M_n\lt\infty$, maka $\sum u_n(x)$ konvergen seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir $|a^n\cos(b^n\pi x)|\le a^n$; 2) Hitung $\sum_{n=0}^\infty a^n=\frac{1}{1-a}\lt\infty$; 3) Simpulkan limit fungsi kontinu seragam adalah kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=1/2, b=3$, deret konvergen seragam karena $a\lt 1$, sementara $ab=1.5\ge 1$ memastikan tak diferensiabel di mana-mana; latihan: periksa apakah $a=0.4, b=2$ memenuhi syarat Hardy.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema Hardy $ab\ge 1$ berada di luar cakupan pengantar ini; buku ini membuktikan versi lebih sederhana pada fungsi gigi gergaji di Bab 6–7.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung konsep konvergensi seragam Buku 19 dan memberi pembanding bagi fungsi Takagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka syarat $0\lt a\lt 1$ saja sudah cukup membuat $W_{a,b}$ tak diferensiabel.</p>
  </details>

  <details>
  <summary><h3>C. Uji titik sudut pada fungsi tersusun</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi mengapa osilasi yang lebih cepat daripada peluruhan amplitudo menghancurkan turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis rasio amplitudo terhadap panjang gelombang ($a\cdot b$) sebagai penentu ketajaman lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan kemiringan maksimum suku ke-$n$ yakni $a^n b^n\pi$ pada dua rezim: $ab\lt 1$ vs $ab\ge 1$. Kerangka analitis ketakterdiferensialan dan sejarah Bolzano–Weierstrass mengikuti [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan suku ke-$n$ adalah $u_n'(x)=-\pi (ab)^n \sin(b^n\pi x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $|u_n'(x)|\le \pi(ab)^n$; 2) Bila $ab\lt 1$, deret turunan juga konvergen seragam (fungsi $C^1$); 3) Bila $ab\gt 1$, kemiringan lokal membengkak eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a=1/4, b=2$ menghasilkan $ab=1/2\lt 1$ sehingga fungsi terdiferensialkan kontinu; $a=1/2, b=4$ menghasilkan $ab=2\gt 1$; latihan: hitung batas kemiringan 5 suku pertama untuk $a=0.6, b=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan kemiringan suku bukan bukti tunggal ketakterdiferensialan (dibuktikan ketat di Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi pemilihan parameter skala gigi gergaji di Bab 6 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuktikan $\sum |u_n'(x)|=\infty$ otomatis membuktikan fungsi limit tak terdiferensialkan.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan tak diferensiabel di satu titik dan di mana-mana</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas standar kekuatan klaim dalam analisis real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegagalan turunan pada himpunan terhitung versus seluruh garis real.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan fungsi $|x|$, fungsi Riemann/deret sudut di rasional, dan fungsi kontinu tak diferensiabel di setiap $x\in\mathbb{R}$. Kerangka analitis ketakterdiferensialan dan sejarah Bolzano–Weierstrass mengikuti [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>nowhere differentiable</em> memenuhi: $\forall x\in\mathbb{R},\;\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$ tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $x\in\mathbb{R}$ sebarang; 2) Bangun barisan $h_m\to 0$ (atau dua barisan $h_m, k_m\to 0$) bergantung pada $x$; 3) Tunjukkan kuosien selisih divergen atau memiliki limit berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x)=\sum_{k=1}^\infty 2^{-k}|\sin(2^k\pi x)|$ gagal punya turunan di setiap titik dyadik, namun di sini kita butuh berlaku untuk titik irasional juga; latihan: tunjukkan $|x|$ gagal terdiferensialkan hanya di $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas turunan sebelah kanan/kiri tak hingga kecuali untuk kasus cusp.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan target pembuktian ketat yang dieksekusi penuh di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan ketakterdiferensialan di titik $x=0$ atau bilangan rasional lalu menyimpulkan berlaku untuk semua $x$.</p>
  </details>

  <details>
  <summary><h3>E. Gambaran awal fungsi kontinu tanpa turunan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga jalur besar konstruksi dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pendekatan konstruktif (Weierstrass/Takagi) dan pendekatan eksistensi (kategori Baire).</p>
  <h4>Poin bahasan</h4>
  <p>Menyajikan peta jalan Bab 6 (gigi gergaji), Bab 7 (bukti langsung), dan Bab 8 (bukti non-konstruktif Banach). Kerangka analitis ketakterdiferensialan dan sejarah Bolzano–Weierstrass mengikuti [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti konstruktif menghasilkan rumus eksplisit $f(x)$; bukti kategori Baire menunjukkan himpunan fungsi tersebut <em>comeager</em> di $C([0,1])$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kelebihan konstruksi eksplisit (dapat dihitung nilainya); 2) Identifikasi kelebihan metode Baire (menunjukkan "hampir semua" fungsi kontinu bersifat demikian); 3) Pilih metode sesuai masalah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi Takagi dapat dievaluasi numerik dengan mudah di komputer, sedangkan Banach tidak menyebut satu pun fungsi spesifik; latihan: jelaskan mengapa kedua bukti saling melengkapi.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian formal masing-masing bukti dikerjakan pada Bab 6–8.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke Bab 6 dan menjadi pembanding strategis untuk Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti eksistensi Baire memberikan rumus konkret yang dapat diplot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Konstruksi fungsi gigi gergaji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fungsi gigi gergaji (blancmange/Takagi dan versi jarak ke bilangan bulat) secara eksplisit dan menguji kekontinuannya.</p>

  <details>
  <summary><h3>A. Fungsi jarak ke bilangan bulat terdekat</h3></summary>
  <p><strong>Catatan:</strong> Membuat blok pembangun periodik linear sepotong-sepotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan, menggambarkan, dan membuktikan sifat Lipschitz fungsi $\phi(x)=\text{dist}(x,\mathbb{Z})$.</p>
  <h4>Poin bahasan</h4>
  <p>Mendefinisikan $\phi(x)=\min_{k\in\mathbb{Z}}|x-k|$ dengan periode 1, nilai rentang $[0,1/2]$, dan kemiringan $\pm 1$. Konstruksi fungsi gigi gergaji/Takagi dan deret segitiga dirumuskan berdasarkan [S3] Bab 11 serta analisis deret fungsi seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\phi(x)$ kontinu, periodik dengan periode 1, dan memenuhi $|\phi(x)-\phi(y)|\le |x-y|$ untuk semua $x,y\in\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reduksi $x$ ke $[0,1]$ lewat bagian pecahan $x-\lfloor x\rfloor$; 2) Gunakan $\phi(x)=x$ untuk $x\in[0,1/2]$ dan $1-x$ untuk $x\in[1/2,1]$; 3) Buktikan sifat ketaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\phi(0.3)=0.3$, $\phi(0.7)=0.3$, $\phi(2.5)=0.5$; latihan: buktikan $\phi(4^k x)=0$ jika $4^k x\in\mathbb{Z}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan gelombang segitiga simetris periode 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bata penyusun bagi deret Takagi/van der Waerden pada subbab berikut.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung nilai $\phi(0.8)$ sebagai $0.8$ alih-alih $0.2$.</p>
  </details>

  <details>
  <summary><h3>B. Deret fungsi gigi gergaji Takagi dan van der Waerden</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan salinan gelombang segitiga yang dipercepat dan diperkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan versi Takagi $T(x)=\sum_{n=0}^\infty 2^{-n}\phi(2^n x)$ dan versi van der Waerden $W(x)=\sum_{n=0}^\infty 4^{-n}\phi(4^n x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah pengaruh rasio skala $2$ versus $4$ terhadap kesederhanaan bukti ketakterdiferensialan. Konstruksi fungsi gigi gergaji/Takagi dan deret segitiga dirumuskan berdasarkan [S3] Bab 11 serta analisis deret fungsi seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$W_m(x)=\sum_{n=0}^m 4^{-n}\phi(4^n x)$ adalah jumlah parsial ke-$m$ dari fungsi van der Waerden.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $a_n=4^{-n}\phi(4^n x)$; 2) Pastikan suku ke-$n$ memiliki kemiringan konstan $\pm 1$ pada tiap selang sepanjang $4^{-n}/2$; 3) Jumlahkan hingga $\infty$ untuk mendapat fungsi $W(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x=1/8$, suku $n=0$ bernilai $1/8$, suku $n=1$ bernilai $4^{-1}\phi(1/2)=1/8$, suku $n\ge 2$ bernilai $0$ sehingga $W(1/8)=1/4$; latihan: hitung $W(1/3)$ hingga 3 suku pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan pada rasio basis 4 yang mudah dibuktikan secara elementer di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke uji konvergensi seragam dan pembuktian di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena setiap suku $4^{-n}\phi(4^n x)$ memiliki titik sudut, jumlah parsial tak berhingga mudah dihitung tanpa memperhatikan pencoretan tanda.</p>
  </details>

  <details>
  <summary><h3>C. Uji-M dan kekontinuan fungsi limit</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kekontinuan mutlak deret gigi gergaji pada seluruh garis real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan konvergensi seragam deret $W(x)=\sum_{n=0}^\infty 4^{-n}\phi(4^n x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai batas atas $0\le \phi(u)\le 1/2$ sehingga $|4^{-n}\phi(4^n x)|\le \frac{1}{2}\cdot 4^{-n}$. Konstruksi fungsi gigi gergaji/Takagi dan deret segitiga dirumuskan berdasarkan [S3] Bab 11 serta analisis deret fungsi seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pemotongan setelah $m$ suku memenuhi $|W(x)-W_m(x)|\le \sum_{n=m+1}^\infty \frac{1}{2}4^{-n}=\frac{1}{6}4^{-m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir tiap suku oleh $M_n=4^{-n}/2$; 2) Hitung deret geometri $\sum_{n=0}^\infty M_n=2/3\lt\infty$; 3) Simpulkan kekontinuan $W(x)$ di seluruh $\mathbb{R}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: agar aproksimasi $W_m$ akurat hingga $10^{-4}$, cukup pilih $m$ sehingga $\frac{1}{6}4^{-m}\le 10^{-4}$, yaitu $m=6$ ($\frac{1}{6}4^{-6} \approx 4{,}07\times 10^{-5} \le 10^{-4}$); latihan: cari batas galat serupa untuk fungsi Takagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat keterukuran atau integral $\int_0^1 T(x)\,dx=1/4$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin syarat kekontinuan dipenuhi sebelum melangkah ke Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa batas maksimum $\phi(u)$ adalah $1/2$, bukan $1$.</p>
  </details>

  <details>
  <summary><h3>D. Sifat periodisitas dan kesimetrian grafik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pengulangan diri (<em>self-similarity</em>) pada gigi gergaji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan persamaan fungsional $W(x+1)=W(x)$ dan $W(1-x)=W(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana fungsi $W$ memenuhi relasi skala $W(x)=\phi(x)+\frac{1}{4}W(4x)$. Konstruksi fungsi gigi gergaji/Takagi dan deret segitiga dirumuskan berdasarkan [S3] Bab 11 serta analisis deret fungsi seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan fungsional skala diri mengikat perilaku global $W$ pada $[0,1]$ dengan perilakunya pada $[0,1/4]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan suku $n=0$ dari deret $W(x)$; 2) Faktorkan $1/4$ dari suku $n\ge 1$; 3) Substitusikan $k=n-1$ untuk memperoleh $W(x)=\phi(x)+\frac{1}{4}W(4x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $W(1/4)=1/4+\frac{1}{4}W(1)=1/4$, sementara $W(1/2)=1/2+\frac{1}{4}W(2)=1/2$; latihan: buktikan $\phi(u)+\frac{1}{4}\phi(4u)\le 1/2$ untuk menyimpulkan nilai maksimum $W(x)$ adalah $8/15$ (dicapai di $x=2/5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk basis $a=1/4, b=4$ yang simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam perhitungan cepat contoh dan latihan pada Bab 14 serta 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai maksimum $W(x)$ adalah $2/3$ (hanya batas atas deret) atau $1/2$ (nilai di $x=1/2$), padahal maksimum sejatinya adalah $8/15$.</p>
  </details>

  <details>
  <summary><h3>E. Visualisasi jumlah parsial dan pertumbuhan kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati kemunculan kekasaran fraktal pada skala makin halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri perubahan kemiringan pada setiap selang $1/(2\cdot 4^m)$ saat $m$ bertambah.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung tabel kemiringan sepotong-sepotong bagi $W_0, W_1, W_2$ dan melihat kemunculan nilai kemiringan $0, \pm 1, \pm 2, \pm 3$. Konstruksi fungsi gigi gergaji/Takagi dan deret segitiga dirumuskan berdasarkan [S3] Bab 11 serta analisis deret fungsi seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap subselang tempat semua $\phi(4^k x)$ ($0\le k\le m$) linear, kemiringan $W_m$ adalah jumlah $m+1$ bilangan bernilai $\pm 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan titik-titik patahan $x=j/(2\cdot 4^m)$; 2) Catat tanda kemiringan tiap suku pada selang $[x, x+1/(2\cdot 4^m)]$; 3) Jumlahkan tanda tersebut untuk mendapatkan gradien $W_m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang $(0,1/32)$, semua tiga suku pertama ($k=0,1,2$) naik sehingga gradien $W_2$ bernilai $+3$; pada $(1/32,2/32)$, gradien $W_2$ adalah $1+1-1=+1$; latihan: hitung gradien $W_3$ pada $(3/128, 4/128)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan fungsi $W_m$ sebagai alat intuitif sebelum bukti analitis di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi argumen paritas ganjil-genap di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gradien $W_m$ pasti meningkat monoton di setiap titik saat $m$ bertambah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Membuktikan ketakterdiferensialan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pembuktian analitis lengkap (metode van der Waerden/Billingsey) bahwa fungsi gigi gergaji $W(x)$ tidak memiliki turunan berhingga di satu titik $x\in\mathbb{R}$ pun.</p>

  <details>
  <summary><h3>A. Pemilihan selang grid $[u_m, v_m]$ sepanjang $4^{-m-1}$</h3></summary>
  <p><strong>Catatan:</strong> Merancang langkah mundur/maju agar seluruh suku berindeks tinggi lenyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang grid $[u_m,v_m]$ dengan $u_m=j\cdot 4^{-m-1}$, $v_m=(j+1)4^{-m-1}$, dan $j=\lfloor 4^{m+1}x\rfloor$ sehingga $u_m\le x\le v_m$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa penggunaan dua titik grid $u_m=j\cdot 4^{-m-1}$ dan $v_m=(j+1)4^{-m-1}$ dengan $u_m\le x\le v_m$ menjamin setiap suku $0\le n\le m$ tetap monoton penuh di $[u_m,v_m]$. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $x$ dan $m\ge 0$, pilih $j=\lfloor 4^{m+1}x\rfloor$, $u_m=j\cdot 4^{-m-1}$, dan $v_m=(j+1)4^{-m-1}$ sehingga $u_m\le x\le v_m$ dan tidak ada kelipatan $1/(2\cdot 4^n)$ ($0\le n\le m$) di dalam $(u_m,v_m)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung indeks grid $j=\lfloor 4^{m+1}x\rfloor$; 2) Tetapkan $u_m=j\cdot 4^{-m-1}$ dan $v_m=(j+1)4^{-m-1}$; 3) Pastikan untuk setiap $0\le n\le m$, selang terbuka $(4^n u_m, 4^n v_m)$ tidak memuat kelipatan $1/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x=0.3$ dan $m=0$, $j=\lfloor 4(0.3)\rfloor=\lfloor 1.2\rfloor=1$ sehingga $[u_0,v_0]=[0.25,0.5]$; latihan: tentukan $[u_1,v_1]$ dan $[u_2,v_2]$ untuk $x=0.3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk parameter $a=1/4, b=4$ pada fungsi van der Waerden.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal kunci yang disempurnakan di subbab B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser selang uji menjadi $[x, x+4^{-m-1}]$ alih-alih memakai titik grid $[u_m, v_m]$, sehingga kelipatan $1/(2\cdot 4^n)$ dapat masuk ke bagian dalam selang.</p>
  </details>

  <details>
  <summary><h3>B. Penghapusan ekor deret untuk $n \gt m$</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan kuosien selisih tak hingga menjadi jumlah berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $\phi(4^n v_m)=\phi(4^n u_m)$ untuk setiap indeks $n\gt m$.</p>
  <h4>Poin bahasan</h4>
  <p>Memanfaatkan sifat periodik $\phi(u+k)=\phi(u)$ untuk bilangan bulat $k=4^n(v_m-u_m)=4^{n-m-1}$. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $n\ge m+1$ dan $v_m-u_m=4^{-m-1}$, maka $4^n v_m - 4^n u_m = 4^{n-m-1}\in\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung selisih argumen $4^n(v_m-u_m)=4^{n-m-1}$ untuk $n\ge m+1$; 2) Pastikan hasilnya bilangan bulat; 3) Simpulkan $\phi(4^n v_m)-\phi(4^n u_m)=0$ tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $m=2$ dan $n=3$, maka $v_2-u_2=4^{-3}=1/64$ sehingga $4^3(v_2-u_2)=64\cdot(1/64)=1\in\mathbb{Z}$ dan $\phi(64v_2)-\phi(64u_2)=0$; latihan: verifikasi untuk $m=1$ dan $n=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghapusan eksak ini memerlukan $b$ bilangan bulat dan tidak berlaku pada rasio tak bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi masalah tak hingga menjadi jumlah $m+1$ suku berhingga di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa $4^{n-m-1}$ harus bilangan bulat untuk $n=m+1$.</p>
  </details>

  <details>
  <summary><h3>C. Hitung kuosien selisih sebagai jumlah bilangan $\pm 1$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rasio selisih grid $\frac{W(v_m)-W(u_m)}{v_m-u_m}$ menjadi deret tanda sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kuosien selisih dua titik grid $q_m=\frac{W(v_m)-W(u_m)}{v_m-u_m}$ selalu berbentuk bilangan bulat $\sum_{n=0}^m s_n$ dengan $s_n\in\{+1,-1\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Memverifikasi bahwa setiap suku $0\le n\le m$ berada dalam satu bagian linear fungsi gigi gergaji atau menggunakan sifat Lipschitz $\pm 1$. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $0\le n\le m$, karena $(4^n u_m, 4^n v_m)$ tidak memuat kelipatan $1/2$, fungsi $\phi$ linear penuh dengan kemiringan konstan $s_n\in\{+1,-1\}$ sehingga $\frac{\phi(4^n v_m)-\phi(4^n u_m)}{4^n(v_m-u_m)}=s_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan $s_n$ dari $n=0$ sampai $m$; 2) Pastikan tiap $s_n$ bernilai $+1$ atau $-1$ karena selang terbuka $(4^n u_m, 4^n v_m)$ tidak memuat kelipatan $1/2$; 3) Catat bahwa perubahan indeks dari $m-1$ ke $m$ selalu mengubah paritas jumlah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $m=2$, jumlah 3 suku $\pm 1$ harus bernilai salah satu dari $\{-3,-1,1,3\}$ (ganjil); latihan: verifikasi untuk $x=1/3$ dan $m=0,1,2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu kehati-hatian khusus pada $n\lt m$ agar selang grid $(u_m, v_m)$ tidak melompati kelipatan $1/(2\cdot 4^n)$ pada skala $n$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pada pembuktian paritas di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik uji bebas $x+h_m$ yang dapat melintasi kelipatan $1/(2\cdot 4^n)$ untuk $n\lt m$ sehingga $s_n$ bernilai pecahan di $(-1,1)$.</p>
  </details>

  <details>
  <summary><h3>D. Argumen paritas untuk menyimpulkan divergensi limit</h3></summary>
  <p><strong>Catatan:</strong> Menutup pembuktian menggunakan perbedaan paritas antara suku berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan barisan bilangan bulat $q_m=\frac{W(v_m)-W(u_m)}{v_m-u_m}$ tidak mungkin konvergen ke bilangan real mana pun.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan lema: bila $W'(x)$ ada dan $u_m\le x\le v_m$ dengan $u_m\lt v_m$ serta $v_m-u_m\to 0$, maka $\frac{W(v_m)-W(u_m)}{v_m-u_m}\to W'(x)$, padahal $q_m\equiv m+1\pmod 2$ memaksa $|q_m-q_{m-1}|\ge 1$. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu barisan bilangan real $(q_m)$ hanya dapat konvergen jika $|q_m-q_{m-1}|\to 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $q_m$ adalah jumlah dari $m+1$ bilangan ganjil ($\pm 1$); 2) Simpulkan $q_m$ genap untuk $m$ ganjil dan ganjil untuk $m$ genap; 3) Karena $q_m\in\mathbb{Z}$ dan paritas bergantian, $|q_m-q_{m-1}|\ge 1$, mustahil konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan kuosien $1, 2, 1, 0, -1, 0, \dots$ berosilasi minimal 1 satuan setiap langkah; latihan: tunjukkan tidak ada subbarisan yang bisa memaksa limit penuh ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan ketiadaan turunan <em>berhingga</em>; pengujian turunan $\pm\infty$ dilakukan di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan bukti analitis utama bagi fungsi gigi gergaji van der Waerden.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $q_m\to\infty$ padahal barisan bisa tetap terbatas namun berosilasi di antara $0$ dan $\pm 1$.</p>
  </details>

  <details>
  <summary><h3>E. Apakah terdapat titik berturunan tak hingga?</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perbedaan antara kegagalan limit berhingga dan keberadaan garis singgung vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apakah $W(x)$ dapat memiliki $W'(x)=+\infty$ atau $-\infty$ pada titik tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah tanda kuosien selisih dua sisi $h_m^+$ dan $h_m^-$ di titik rasional berpenyebut pangkat 4. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan tak hingga ada jika $\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}=+\infty$ (atau $-\infty$) dari kedua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji di $x=0$: untuk $h\gt 0$, $W(h)\ge 0$ sehingga rasio $\ge 0$, sementara untuk $h\lt 0$, $W(h)=W(1+h)\ge 0$ sehingga rasio $\le 0$; 2) Simpulkan limit dua sisi tak mungkin $+\infty$ maupun $-\infty$; 3) Periksa hal serupa di titik dyadik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $x=0$, $q_m\to +\infty$ dari kanan dan $-\infty$ dari kiri sehingga bahkan turunan tak hingga dua sisi gagal ada; latihan: periksa tanda rasio dari kiri dan kanan di $x=1/4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menyeluruh titik tak-berujung Takagi membutuhkan analisis bilangan biner lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat klaim di Bab 5 mengenai <em>nowhere differentiable</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan "gagal memiliki turunan berhingga" dengan "pasti memiliki garis singgung vertikal".</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan struktur bukti lengkap untuk audit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum setiap langkah logis sehingga dapat diperiksa baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kembali bukti ketakterdiferensialan $W(x)$ secara mandiri dalam empat tahap terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Mengorganisasi: kekontinuan (Uji-M), pemilihan selang grid $[u_m,v_m]$, pemotongan ekor ($n\gt m$), dan kontradiksi paritas. Teknik estimasi kuosien selisih maju-mundur pada titik dyadik merujuk pada metode pembuktian analitis [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola pembuktian <em>nowhere differentiable</em> van der Waerden menjadi tolok ukur bagi latihan di Bab 14 dan studi kasus Bab 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi syarat seragam untuk kekontinuan; 2) Bangun selang grid $[u_m,v_m]$ dengan $v_m-u_m=4^{-m-1}\to 0$; 3) Evaluasi kuosien selisih modulo 2; 4) Tolak keberadaan limit berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan kerangka 4 langkah tersebut untuk membuktikan $g(x)=\sum 8^{-n}\phi(8^n x)$ (uji apakah $ab=1$ masih bekerja); latihan: tunjukkan perubahan $4$ menjadi $10$ tetap mempertahankan paritas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti fungsi Weierstrass berbasis trigonometri yang jauh lebih panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari metode konstruktif menuju metode kategori Baire di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi kekontinuan pada awal bukti sehingga teorema menjadi tidak lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Peran kategori Baire</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan teorema Banach (1931) bahwa himpunan fungsi kontinu yang tak-diferensiabel di mana-mana bersifat padat dan <em>comeager</em> dalam ruang metrik lengkap $C([0,1])$.</p>

  <details>
  <summary><h3>A. Ruang fungsi kontinu dan teorema kategori Baire</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan struktur metrik lengkap pada $C([0,1])$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat ruang metrik lengkap $(C([0,1]),d_\infty)$ untuk menerapkan teorema kategori Baire.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau konsep himpunan <em>nowhere dense</em>, kategori pertama (<em>meager</em>), dan komplemennya (<em>residual/comeager</em>). Pendekatan Banach atas ruang $C([0,1])$ dan himpunan kategori pertama dirujuk langsung dari [S3] Bab 9–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $A\subset X$ disebut <em>meager</em> bila $A=\bigcup_{n=1}^\infty F_n$ dengan setiap $\text{int}(\overline{F_n})=\emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $(C([0,1]),\|\cdot\|_\infty)$ lengkap; 2) Definisikan barisan himpunan tertutup $E_n$ yang memuat fungsi "baik" (memiliki titik berturunan); 3) Buktikan tiap $E_n$ tidak padat di mana pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi kontinu poligonal berada dalam $\bigcup E_n$, namun himpunan itu hanyalah himpunan <em>meager</em>; latihan: buktikan polinomial membentuk himpunan <em>meager</em> di $C([0,1])$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teorema kategori Baire sendiri menjadi milik Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori ruang fungsi Buku 20–21 dengan fenomena Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan padat (<em>dense</em>) otomatis <em>comeager</em> (padahal $\mathbb{Q}$ padat tetapi <em>meager</em>).</p>
  </details>

  <details>
  <summary><h3>B. Definisi himpunan tertutup $E_n$ untuk fungsi bergradien terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menangkap setiap fungsi yang diferensiabel di minimal satu titik ke dalam $\bigcup E_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan $E_n=\{f\in C([0,1]):\exists x\in[0,1-1/n],\;\forall h\in(0,1-x],\;|f(x+h)-f(x)|\le nh\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Memverifikasi inklusi bahwa setiap fungsi dengan turunan kanan berhingga di satu titik $x\in[0,1)$ masuk ke salah satu $E_n$. Pendekatan Banach atas ruang $C([0,1])$ dan himpunan kategori pertama dirujuk langsung dari [S3] Bab 9–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $f'_+(x)$ ada dan berhingga, maka kuosien selisih kanan terbatas pada suatu $n\in\mathbb{N}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $f$ yang punya turunan kanan berhingga di $x_0\in[0,1)$; 2) Pilih $n$ cukup besar sehingga $x_0\le 1-1/n$ dan $|f(x_0+h)-f(x_0)|\le nh$ untuk semua $h\in(0,1-x_0]$; 3) Simpulkan $f\in E_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x)=x^2$ memiliki $|f(x+h)-f(x)|=h|2x+h|\le 3h$, sehingga $f\in E_3$; latihan: temukan $n$ terkecil agar $f(x)=\sqrt{x}$ masuk ke $E_n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendefinisian menggunakan turunan kanan sudah cukup karena fungsi tak-diferensiabel di satu sisi otomatis tak-diferensiabel dua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Dilanjutkan dengan pembuktian ketertutupan $E_n$ di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan syarat $x\in[0,1]$ penuh tanpa batas $1-1/n$, yang merusak kekompakan domain saat pembuktian tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian $E_n$ tertutup di $C([0,1])$</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada barisan dalam $E_n$ yang keluar dari $E_n$ di bawah limit seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketertutupan $E_n$ memakai kekompakan selang $[0,1-1/n]$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil barisan $(f_k)\subset E_n$ yang konvergen seragam ke $f$, lalu mengekstrak subbarisan titik saksi $(x_{k_j})$ yang konvergen ke $x$. Pendekatan Banach atas ruang $C([0,1])$ dan himpunan kategori pertama dirujuk langsung dari [S3] Bab 9–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah himpunan tertutup bila memuat semua titik limit barisannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $f_k\in E_n$ dengan $f_k\to f$ seragam; 2) Pilih titik saksi $x_k\in[0,1-1/n]$; 3) Ekstrak subbarisan $x_{k_j}\to x\in[0,1-1/n]$ (Bolzano–Weierstrass); 4) Ambil limit $j\to\infty$ pada ketaksamaan $|f_{k_j}(x_{k_j}+h)-f_{k_j}(x_{k_j})|\le nh$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $f_k(x)\to f(x)$ seragam dan $x_k\to x$, maka $|f_{k_j}(x_{k_j}+h)-f(x+h)|\le \|f_{k_j}-f\|_\infty + |f(x_{k_j}+h)-f(x+h)|\to 0$; latihan: periksa apakah syarat $h\in(0,1-x]$ tetap valid pada limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Bergantung penuh pada sifat kompak $[0,1-1/n]$ dan kekontinuan seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan langkah penghancuran interior $E_n$ di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa titik saksi $x_k$ berubah terhadap $k$, sehingga wajib memakai argumen subbarisan kompak.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian $E_n$ tidak padat di mana pun (<em>nowhere dense</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengganggu setiap fungsi kontinu dengan gelombang gigi gergaji beramplitudo kecil namun sangat curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun $g\in C([0,1])\setminus E_n$ yang berjarak $\|f-g\|_\infty\lt\varepsilon$ dari sebarang $f\in C([0,1])$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghampiri $f$ dengan polinomial/fungsi poligonal $p$ bergradien terbatas $M$, lalu menambahkan fungsi gigi gergaji $s$ beramplitudo $\varepsilon/2$ dan kemiringan $\gt n+M$. Pendekatan Banach atas ruang $C([0,1])$ dan himpunan kategori pertama dirujuk langsung dari [S3] Bab 9–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $E_n$ tertutup, sifat <em>nowhere dense</em> setara dengan interior kosong: $\forall f\in E_n,\,\forall\varepsilon\gt 0,\,\exists g\notin E_n$ dengan $\|f-g\|_\infty\lt\varepsilon$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih fungsi poligonal $p$ sehingga $\|f-p\|_\infty\lt\varepsilon/2$ dengan kemiringan maksimum $M$; 2) Tambahkan fungsi gigi gergaji $s$ beramplitudo $\varepsilon/2$ dan kemiringan $\pm K$ dengan $K\gt n+M$; 3) Tunjukkan $|g(x+h)-g(x)|\gt nh$ untuk $h$ kecil di setiap $x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $M=10$, $n=5$, dan $\varepsilon=0.1$, ambil gigi gergaji beramplitudo $0.04$ dengan kemiringan $K=20$ (periode $0.008$) sehingga setiap selang kecil bergradien $\ge 20-10=10\gt 5$; latihan: hitung periode maksimum agar $g\notin E_n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan konstruksi fungsi <em>nowhere differentiable</em> eksplisit di dalam bukti.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan teorema Banach di subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gelombang sinus $\frac{\varepsilon}{2}\sin(kx)$ yang memiliki kemiringan nol di puncak dan lembahnya.</p>
  </details>

  <details>
  <summary><h3>E. Kesimpulan teorema Banach tentang fungsi generik</h3></summary>
  <p><strong>Catatan:</strong> Memadukan sifat <em>meager</em> setiap $E_n$ menjadi pernyataan dramatis atas ruang $C([0,1])$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa komplemen $\mathcal{N}=C([0,1])\setminus\bigcup_{n=1}^\infty E_n$ bersifat padat dan tak terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\bigcup_{n=1}^\infty E_n$ kategori pertama, sehingga menurut teorema Baire komplemennya padat (dan faktanya memuat irisan terhitung himpunan terbuka padat). Pendekatan Banach atas ruang $C([0,1])$ dan himpunan kategori pertama dirujuk langsung dari [S3] Bab 9–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat yang berlaku pada himpunan <em>comeager</em> disebut sifat <em>generik</em> secara topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gabungkan $E_n$ tertutup dan <em>nowhere dense</em> menjadi himpunan <em>meager</em> $\mathcal{M}=\bigcup E_n$; 2) Terapkan teorema Baire pada $C([0,1])$ lengkap; 3) Simpulkan $\mathcal{N}\supset C([0,1])\setminus\mathcal{M}$ adalah <em>comeager</em> dan padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: secara topologis, hampir semua fungsi kontinu tidak punya turunan kanan berhingga di titik mana pun; latihan: jelaskan mengapa himpunan fungsi terdiferensialkan hanya <em>meager</em> meskipun padat.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat generik kategori Baire berbeda dari sifat "hampir pasti" dalam teori ukuran Wiener.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan filosofis dan intuitif di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan teorema Banach sebagai klaim bahwa fungsi mulus seperti $\sin x$ jarang ditemui dalam buku teks atau aplikasi fisika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tafsiran hasil bagi intuisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah benturan antara intuisi geometris harian, dunia aplikasi fisika/ekonomi, dan hasil topologis mengenai fungsi serta kurva ekstrem.</p>

  <details>
  <summary><h3>A. Kontras tipikal topologis versus tipikal terapan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fungsi mulus mendominasi kalkulus namun minoritas di $C([0,1])$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan semesta fungsi kontinu abstrak dari kelas fungsi yang dibangun dari operasi aljabar berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah keterbatasan notasi ekspresi tertutup versus kardinalitas tak terhitung ruang $C([0,1])$. Tafsiran kontras antara sifat generik topologis dan intuisi kalkulus klasik merujuk pada [S3] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi aljabar-elementer berhingga hanya dapat menuliskan himpunan terhitung dari fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan kardinalitas fungsi elementer ($\aleph_0$) terhadap $|C([0,1])|=\mathfrak{c}$; 2) Perhatikan bias seleksi: kita hanya mudah memanipulasi fungsi $C^\infty$; 3) Simpulkan intuisi harian terbentuk oleh sampel yang sangat sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gerak Brown (lintasan proses Wiener) justru berpeluang $1$ kontinu namun tak-diferensiabel di mana-mana; latihan: sebutkan 2 contoh fenomena alam atau sinyal yang menyerupai grafik kasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas perbandingan konseptual, bukan penurunan stokastik gerak Brown.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Baire Bab 8 dengan realitas pemodelan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil Baire tidak relevan karena jarang muncul pada fungsi polinomial.</p>
  </details>

  <details>
  <summary><h3>B. Analogi dan batas antara kategori dan ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bahaya menyamakan "himpunan kecil topologis" dengan "himpunan berukuran nol".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan contoh himpunan di $\mathbb{R}$ yang <em>meager</em> tetapi memiliki ukuran Lebesgue penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah partisi garis real menurut Oxtoby [S3] Bab 1 menjadi himpunan kategori pertama dan himpunan berukuran nol. Tafsiran kontras antara sifat generik topologis dan intuisi kalkulus klasik merujuk pada [S3] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Liouville bersifat berukuran nol tetapi <em>comeager</em> di $\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk gabungan interval terbuka $U_k$ berpusat pada bilangan rasional dengan total panjang $\lt 1/k$; 2) Bentuk $G=\bigcap_{k=1}^\infty U_k$ (<em>comeager</em>); 3) Hitung $\lambda(G)=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}=G\cup (\mathbb{R}\setminus G)$ terbagi menjadi satu himpunan <em>comeager</em> berukuran nol dan satu himpunan <em>meager</em> berukuran penuh; latihan: konstruksikan himpunan serupa pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema dualitas Erdős–Sierpinski di bawah Hipotesis Kontinum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada [S3] Bab 1 dan memperdalam pemahaman atas Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata "generik" secara serampangan tanpa menyebut apakah dalam arti kategori atau ukuran.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa mata manusia tertipu oleh resolusi berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan grafik komputer dan gambar tangan pada kurva fraktal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan bagaimana ukuran piksel menyembunyikan osilasi skala mikro pada kurva Peano dan Takagi.</p>
  <h4>Poin bahasan</h4>
  <p>Menganalisis efek pemotongan deret ($n$ berhingga) serta <em>aliasing</em> saat memplot $W(x)$ di layar. Tafsiran kontras antara sifat generik topologis dan intuisi kalkulus klasik merujuk pada [S3] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi piksel $\Delta x$ otomatis memutus frekuensi di atas $1/(2\Delta x)$ sehingga kurva tampak poligonal atau kabur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan lebar layar 1000 piksel untuk $[0,1]$ ($\Delta x=10^{-3}$); 2) Bandingkan dengan skala suku $4^{-n}\lt 10^{-3}$ ($n\ge 5$); 3) Amati seluruh suku $n\ge 5$ hilang dari resolusi layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik $W_5(x)$ dan $W(x)$ berbeda maksimal $\frac{1}{6}4^{-5}\approx 1.6\times 10^{-4}$, tak terlihat mata telanjang; latihan: hitung tahap $n$ saat kurva Peano mengisi seluruh piksel layar $512\times 512$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori sampling Nyquist–Shannon secara teknis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan praktis bagi kesalahan visual pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gambar grafik berwarna penuh membuktikan suatu kurva mengisi ruang tanpa pembuktian limit.</p>
  </details>

  <details>
  <summary><h3>D. Peran contoh tandingan dalam membangun ketajaman bukti</h3></summary>
  <p><strong>Catatan:</strong> Memosisikan kurva ekstrem sebagai penguji kelemahan hipotesis teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu pernyataan analisis dengan bertanya apakah fungsi Peano atau Takagi mematahkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun daftar periksa teorema kalkulus mana yang runtuh jika syarat $C^1$ dilonggarkan menjadi $C^0$. Tafsiran kontras antara sifat generik topologis dan intuisi kalkulus klasik merujuk pada [S3] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh tandingan adalah objek sah yang memenuhi seluruh premis tetapi menggagalkan konklusi dugaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan dugaan secara eksplisit; 2) Uji terhadap fungsi Takagi (jika tentang turunan) atau Peano (jika tentang dimensi/luas); 3) Jika gagal, perketat hipotesis dugaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dugaan "fungsi kontinu monoton?" vs "fungsi kontinu memiliki titik ekstrem terpisah" (gagal oleh Takagi); latihan: uji dugaan "citra kontinu himpunan berukuran nol berukuran nol" terhadap kurva Peano.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji dugaan dasar kalkulus dan topologi metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan filosofi [S4] dan mempersiapkan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memandang contoh tandingan sebagai gangguan semata, bukan pengarah menuju hipotesis yang tepat.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis intuisi baru tentang kekontinuan</h3></summary>
  <p><strong>Catatan:</strong> Mengganti metafora "garis halus tanpa putus" dengan definisi $\varepsilon$-$\delta$ murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kekontinuan tanpa mengasumsikan keterukuran panjang, turunan, atau dimensi 1.</p>
  <h4>Poin bahasan</h4>
  <p>Merangkum bahwa kekontinuan hanya memaksa kedekatan output saat input dekat, tanpa melarang penggulungan ekstrem. Tafsiran kontras antara sifat generik topologis dan intuisi kalkulus klasik merujuk pada [S3] Bab 1 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan lokal hanya mengendalikan $\sup_{|x-x_0|\lt\delta}|f(x)-f(x_0)|\lt\varepsilon$, bukan $\sup \frac{|f(x)-f(x_0)|}{|x-x_0|}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan klaim limit $\Delta y\to 0$ dari limit $\Delta y/\Delta x$; 2) Pisahkan klaim citra kompak dari citra berluas nol; 3) Terima bahwa keterdiferensialan adalah syarat keteraturan jauh lebih kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi Takagi bisa dijepit dalam kotak vertikal setinggi $2\varepsilon$ di sekitar $x_0$, tetapi lonjakan kemiringan di dalam kotak tetap tak berbatas; latihan: buat ilustrasi serupa dengan kata-kata untuk $f:[0,1]\to[0,1]^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat penutup konseptual sebelum meluas ke contoh kurva lain di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teoretis Bab 5–8 dan mengantar ke konstruksi pembanding di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Masih mempertahankan definisi informal "bisa digambar dengan pensil" sebagai argumen bukti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh kurva aneh lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas katalog kurva pengisi ruang dan kurva ekstrem: Hilbert, Moore, Sierpinski, Lebesgue (himpunan Cantor), dan kurva pengisi ruang 3D.</p>

  <details>
  <summary><h3>A. Kurva Hilbert dan sifat ketetanggaan lokal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan varian paling populer dari David Hilbert (1891) yang memakai pembagian biner kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi tahapan $H_1, H_2, H_3$ kurva Hilbert melalui empat transformasi afin kuadran.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan rotasi $90^\circ$ dan pencerminan pada kuadran kiri-bawah dan kanan-bawah agar ujung lintasan selalu menyambung pada sisi bersama. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Hilbert memetakan $[0,1]\to[0,1]^2$ melalui empat pemetaan kesebangunan $w_0,w_1,w_2,w_3$ berfaktor skala $1/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $[0,1]^2$ menjadi 4 kuadran; 2) Terapkan refleksi-diagonal $w_0(x,y)=(y/2,x/2)$ di kiri-bawah; 3) Terapkan translasi $w_1(x,y)=(x/2,(y+1)/2)$ dan $w_2(x,y)=((x+1)/2,(y+1)/2)$; 4) Terapkan $w_3(x,y)=((2-y)/2,(1-x)/2)$ di kanan-bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $H_1$, pusat kuadran dihubungkan $(1/4,1/4)\to(1/4,3/4)\to(3/4,3/4)\to(3/4,1/4)$; latihan: verifikasi titik keluar $w_0(1,0)$ bertemu titik masuk $w_1(0,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi algoritma pengurutan basis data spasial (R-tree/index Hilbert) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada [S1] Bab 2 dan dibanding langsung dengan Peano pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencerminkan kuadran kiri-bawah dan kanan-bawah sehingga jalur melompati diagonal.</p>
  </details>

  <details>
  <summary><h3>B. Kurva Moore sebagai siklus tertutup pengisi ruang</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi konstruksi Hilbert agar titik awal dan akhir bertemu kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kurva Moore $M:[0,1]\to[0,1]^2$ dengan $M(0)=M(1)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan empat salinan kurva Hilbert yang diputar $90^\circ$ ke arah dalam persegi. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Moore adalah kurva pengisi ruang tertutup (<em>closed space-filling curve</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $[0,1]^2$ menjadi 4 kuadran; 2) Tempatkan empat salinan kurva Hilbert pada orientasi siklis; 3) Periksa sambungan keempat titik temu sisi kuadran serta titik awal $(1/2,0)$ dengan titik akhir $(1/2,0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tahap $n=1$, empat bentuk U berputar mengelilingi titik pusat $(1/2,1/2)$; latihan: buktikan panjang poligonal $M_n$ sama dengan panjang poligonal $H_n$ ditambah satu ruas penutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji varian 2D asli E. H. Moore (1900).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan penting terhadap kurva ujung-terbuka Hilbert dan Peano.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva tertutup ini memenuhi syarat kurva Jordan (ia tetap gagal injektif).</p>
  </details>

  <details>
  <summary><h3>C. Kurva Sierpinski berbasis partisi segitiga siku-siku</h3></summary>
  <p><strong>Catatan:</strong> Mengisi persegi dengan menyusun rekursi segitiga siku-siku sama kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan iterasi pertama dan kedua kurva Sierpinski di dalam persegi satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Membagi persegi melalui diagonal menjadi 2 segitiga, lalu memecah tiap segitiga siku-siku sama kaki melalui garis tinggi ke hipotenusa. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap ke-$n$ memecah $[0,1]^2$ menjadi $2^{n+1}$ segitiga siku-siku kongruen berluas $2^{-n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari dua segitiga siku-siku yang saling berbagi diagonal; 2) Bagi setiap segitiga menjadi dua segitiga sebangun berskala $1/\sqrt{2}$; 3) Hubungkan titik-titik tengah sisi miring dalam urutan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tahap awal ada 4 segitiga, kemudian 8, 16, 32 segitiga; latihan: hitung rasio pengurangan diameter segitiga setelah 2 tahap rekursi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus analitis kompleks Sierpinski penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Bersumber pada [S1] Bab 4 dan melengkapi perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka pembagian segitiga menghasilkan persegi kecil sebagaimana Hilbert.</p>
  </details>

  <details>
  <summary><h3>D. Kurva Lebesgue melalui perluasan himpunan Cantor</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi elegan yang tidak memakai gambar poligonal melainkan interpolasi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemetaan kontinu surjektif dari himpunan Cantor $C\to[0,1]^2$, lalu memperluasnya ke $[0,1]$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan digit terner $C$ (hanya $0$ dan $2$) untuk memetakan ke pasangan biner $(x,y)$, lalu menyambung tiap celah terbuka $(a,b)$ dengan ruas garis lurus. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t=\sum 2c_k 3^{-k}\in C$ ($c_k\in\{0,1\}$), definisikan $g(t)=(\sum c_{2k-1}2^{-k},\sum c_{2k}2^{-k})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $g:C\to[0,1]^2$ kontinu dan surjektif; 2) Pada setiap selang terhapus $(a_j,b_j)$ di $[0,1]\setminus C$, definisikan $f$ secara linier menghubungkan $g(a_j)$ ke $g(b_j)$; 3) Verifikasi kekontinuan $f$ di titik ujung $C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada celah tengah $(1/3,2/3)$, $g(1/3)=(1/2,1)$ dan $g(2/3)=(1/2,0)$ sehingga $f$ meluncur lurus vertikal membelah tengah persegi; latihan: hitung $f(1/9)$ dan $f(2/9)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva Lebesgue tidak mengawetkan ukuran dan memiliki segmen garis lurus di bagian celah Cantor.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan jembatan konseptual menuju teorema perluasan Hahn–Mazurkiewicz.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena ada segmen lurus pada celah Cantor, kurva Lebesgue bersifat diferensiabel di hampir semua titik (ya! justru diferensiabel di $[0,1]\setminus C$, berbeda dari Peano/Hilbert).</p>
  </details>

  <details>
  <summary><h3>E. Perluasan ke kubus satuan tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dimensi 3 pun dapat diisi oleh satu parameter kontinu $t\in[0,1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeneralisasi ide pembagian digit Peano ke tiga koordinat $(x(t),y(t),z(t))$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengelompokkan digit terner menjadi indeks $3n-2, 3n-1, 3n$ atau memakai kubus $2\times 2\times 2$ untuk Hilbert 3D. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva pengisi kubus berbasis Peano, tiap tahap membagi $[0,1]^3$ menjadi $27^n$ subkubus bersisi $3^{-n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $[0,1]^3$ menjadi $3\times 3\times 3$ subkubus; 2) Pastikan lintasan memindai 27 subkubus tanpa lompatan sisi; 3) Taksir kekontinuan Hölder dengan eksponen $1/3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak $\|f(t)-f(t')\|_\infty\le 3^{-n}$ bila $|t-t'|\lt 27^{-n}=3^{-3n}$, menghasilkan eksponen Hölder $1/3$; latihan: tentukan eksponen Hölder kurva pengisi hiperkubus $[0,1]^d$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan tabel orientasi 8 oktan penuh Hilbert 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas metode Bab 2 pada ruang berdimensi lebih tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira eksponen Hölder tetap $1/2$ saat dimensi target naik menjadi $d=3$.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan fungsi ekstrem selain gigi gergaji</h3></summary>
  <p><strong>Catatan:</strong> Menyebut sekilas variasi fungsi tak-diferensiabel klasik seperti fungsi Bolzano dan Riemann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat keterdiferensialan fungsi Weierstrass, Takagi, dan fungsi Riemann $\sum \sin(n^2 x)/n^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau temuan Gerver (1970) bahwa fungsi Riemann ternyata diferensiabel di titik rasional berbentuk $\pi p/q$ dengan $p,q$ ganjil. Konstruksi kurva Hilbert, Moore, dan Lebesgue disusun berdasarkan rincian geometris [S1] Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Riemann $R(x)=\sum_{n=1}^\infty \frac{\sin(n^2\pi x)}{n^2}$ bersifat <em>almost nowhere differentiable</em>, bukan <em>nowhere differentiable</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan laju peluruhan koefisien $1/n^2$ vs $a^n$; 2) Periksa status titik rasional $p/q$ ($p,q$ ganjil) tempat $R'(x)=-1/2$; 3) Simpulkan perbedaan dengan $W(x)$ Bab 6–7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $x=1$, $R'(1)=-1/2$ (meski tidak ada di titik lain bertipe sama); latihan: cari tahu mengapa koefisien $a^n$ eksponensial lebih kuat merusak turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai perbandingan kontekstual tanpa membuktikan hasil Gerver.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel sintesis menyeluruh di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi Riemann tak terdiferensialkan di seluruh titik garis real.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel sifat konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka perbandingan sistematis seluruh konstruksi kurva dan fungsi ekstrem yang telah dipelajari dalam Bab 1–10.</p>

  <details>
  <summary><h3>A. Atribut kunci kolom konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria perbandingan objektif antar-konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan lima atribut baku: domain/kodomain, basis partisi, ketertutupan lintasan, rumus eksplisit, dan orde Hölder.</p>
  <h4>Poin bahasan</h4>
  <p>Memisahkan parameter teknis (misal basis 2, 3, atau 4) dari sifat intrinsik topologis dan ukuran. Sintesis perbandingan sifat konstruksi merangkum hasil pada [S1] Bab 1–6 dan [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan harus membedakan <em>sifat yang berlaku di seluruh titik</em> dari <em>sifat hampir di mana-mana</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cantumkan nama konstruksi dan tahun; 2) Tulis faktor skala partisi $r$ dan jumlah bagian $N$; 3) Tentukan eksponen Hölder $\alpha=\log r/\log N$ bila berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peano memiliki $r=3, N=9$ sehingga $\alpha=1/2$; Hilbert memiliki $r=2, N=4$ sehingga $\alpha=1/2$; latihan: hitung $\alpha$ untuk kurva pengisi kubus $d=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan konstruksi yang tercakup di Bab 1–10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke pengisian tabel pada subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur atribut fungsi real 1D dengan atribut kurva bidang 2D dalam satu kolom tanpa penjelasan.</p>
  </details>

  <details>
  <summary><h3>B. Atribut kunci kolom sifat mengejutkan</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan sifat anti-intuitif tiap konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan setiap objek berdasarkan surjektivitas, injektivitas, rektifikabilitas, keterdiferensialan, dan pengawetan ukuran.</p>
  <h4>Poin bahasan</h4>
  <p>Menyoroti anomali spesifik seperti <em>diferensiabel hampir di mana-mana</em> pada kurva Lebesgue versus <em>tak diferensiabel di mana-mana</em> pada Peano. Sintesis perbandingan sifat konstruksi merangkum hasil pada [S1] Bab 1–6 dan [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status rektifikabilitas ditentukan oleh berhingga tidaknya variasi total lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah $\lambda_1(f^{-1}(Q))=\lambda_2(Q)$; 2) Catat apakah kurva memiliki turunan di himpunan Cantor atau himpunan kosong; 3) Tandai multiplisitas pratitik maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Lebesgue tidak mengawetkan ukuran dan memiliki turunan di seluruh celah terbuka $[0,1]\setminus C$; latihan: periksa apakah kurva Sierpinski bersifat tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian sifat didasarkan pada pembuktian di Bab 3, 7, 8, dan 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke contoh pengisian tabel lengkap pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kurva pengisi ruang tidak punya turunan di satu titik pun.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian matriks lintas konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan baris tabel yang terisi rapi untuk Peano, Hilbert, Moore, Lebesgue, Weierstrass, dan Takagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi dan membaca tabel komparasi 6 konstruksi tanpa kontradiksi.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan secara berdampingan sifat kekontinuan, eksponen Hölder, status pengawetan ukuran, dan status turunan. Sintesis perbandingan sifat konstruksi merangkum hasil pada [S1] Bab 1–6 dan [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sel tabel harus konsisten dengan hasil teoretis di [S1] dan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun kolom Peano, Hilbert, Moore, dan Lebesgue sebagai blok kurva; 2) Susun blok fungsi real bagi Weierstrass dan Takagi/van der Waerden; 3) Pastikan sel kosong diberi tanda T/B (tidak berlaku) bukan spekulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Hilbert — basis 2, terbuka, $\alpha=1/2$, mengawetkan ukuran, tak rektifikabel, multiplisitas maks 4; latihan: lengkapi baris Sierpinski.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel fokus pada perbandingan kualitatif dan parameter skala utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi ringkas saat mengerjakan latihan Bab 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai multiplisitas maksimum kurva Peano sebagai 2 padahal terdapat titik berpratitik 4.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi antara rumus dan tabel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada klaim di tabel yang melampaui hasil bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ulang setiap entri eksponen Hölder dan status turunan terhadap definisi formal.</p>
  <h4>Poin bahasan</h4>
  <p>Melakukan audit silang antara klaim "mengawetkan ukuran" dengan cara pembagian partisi. Sintesis perbandingan sifat konstruksi merangkum hasil pada [S1] Bab 1–6 dan [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit silang menolak entri tanpa rujukan bukti atau teorema spesifik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil satu sel klaim (misal $\alpha=1/2$ pada Peano); 2) Telusuri kembali ke ketidaksetaraan Bab 3.B; 3) Koreksi segera bila ditemukan salah hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek ulang apakah fungsi Takagi berorde Lipschitz (tidak! ia berorde quasi-Lipschitz $|T(x)-T(y)|\le C|x-y|\log(1/|x-y|)$); latihan: cek apakah fungsi van der Waerden $W$ juga memenuhi batas serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti penuh sifat modulus logaritmik Takagi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi sebelum pembahasan kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sifat "$\alpha=1$" untuk fungsi Takagi hanya karena mirip fungsi segitiga.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keanehan perbandingan dimensi dan ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola umum di balik paradoks kurva ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan prinsip trade-off antara pengisian dimensi tinggi dan kekasaran analitis.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa menaikkan dimensi citra dari 1 ke $d$ menurunkan eksponen Hölder maksimum menjadi paling tinggi $1/d$. Sintesis perbandingan sifat konstruksi merangkum hasil pada [S1] Bab 1–6 dan [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f:[0,1]\to[0,1]^d$ surjektif dan $\alpha$-Hölder, maka $\alpha\le 1/d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $[0,1]$ menjadi $N$ selang berpanjang $1/N$; 2) Taksir diameter citra tiap selang $\le C N^{-\alpha}$; 3) Jumlah volume $d$-dimensi citra $\le C' N\cdot N^{-d\alpha}=C'N^{1-d\alpha}$, wajib $\ge 1$ saat $N\to\infty$ sehingga $1-d\alpha\ge 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $d=2$, jika $\alpha\gt 1/2$ maka volume total citra $\to 0$, mustahil mengisi persegi; latihan: gunakan argumen yang sama untuk menolak keberadaan pemetaan $0.4$-Hölder surjektif $[0,1]\to[0,1]^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian menggunakan argumen penutup kubus elementer tanpa definisi penuh ukuran Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sintesis konstruksi dan mengantar pada koreksi miskonsepsi di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembatasan $\alpha\le 1/d$ dapat ditembus dengan mengganti bentuk persegi menjadi lingkaran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kurva aneh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah miskonsepsi klasik mahasiswa saat mempelajari kekontinuan, turunan, limit seragam, dan representasi visual kurva pengisi ruang.</p>

  <details>
  <summary><h3>A. Menganggap kontinu berarti mulus</h3></summary>
  <p><strong>Catatan:</strong> Menangani jebakan intuisi paling umum dari kalkulus sekolah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membongkar klaim "jika grafik tak terputus, pasti ada titik tempat ia licin".</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara ringkas mengapa kekontinuan $C^0$ tidak memaksa munculnya satu pun titik diferensiabel. Koreksi miskonsepsi visual dan analitis merujuk pada peringatan ketelitian topologis di [S2] §44 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat <em>nowhere differentiable</em> pada $W(x)$ (Bab 7) dan sifat generik Banach (Bab 8) merupakan bantahan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Minta contoh konkret dari pembuat klaim (biasanya polinomial atau $|x|$); 2) Tunjukkan fungsi van der Waerden yang kontinu seragam namun tak punya turunan di mana pun; 3) Jelaskan perbedaan antara sudut terisolasi dan sudut padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggapan "ada titik sudut paling banyak terhitung" gagal pada fungsi Takagi; latihan: tulis bantahan 3 kalimat untuk siswa SMA tanpa jargon kategori Baire.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas fungsi mulus yang tak analitik ($e^{-1/x^2}$).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalas klaim tersebut hanya dengan fungsi $|x|$ yang masih mulus di mana-mana selain $0$.</p>
  </details>

  <details>
  <summary><h3>B. Salah menghitung limit selisih pada deret</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kekeliruan menukar urutan limit dan penjumlahan tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi langkah ilegal $\lim_{h\to 0}\sum u_n(x+h)-u_n(x)$ dibagi $h$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa konvergensi seragam $\sum u_n$ membolehkan pertukaran limit dan jumlah untuk <em>kekontinuan</em>, tetapi tidak otomatis untuk <em>turunan</em>. Koreksi miskonsepsi visual dan analitis merujuk pada peringatan ketelitian topologis di [S2] §44 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertukaran $\frac{d}{dx}\sum u_n = \sum u_n'$ menuntut konvergensi seragam deret turunan $\sum u_n'$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah $\sum |u_n'(x)|$ konvergen seragam; 2) Pada $W(x)$, $|u_n'(x)|=1$ konstan sehingga syarat gagal; 3) Gunakan pemotongan ekor langsung lewat $h_m$ seperti di Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seseorang menulis $W'(0)=\sum 1 = +\infty$ secara ceroboh tanpa memeriksa arah kiri $h\lt 0$; latihan: cari kesalahan pada klaim "karena setiap suku Takagi punya turunan $0$ di puncaknya, $T'(1/2)=0$".</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji kekeliruan pertukaran limit pada deret fungsi real.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke bukti analitis di Bab 7 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika $\lim_{n\to\infty} u_n'(x)=0$, maka turunan jumlah deret otomatis ada.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dari gambar tahap berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menolak kesimpulan topologis yang hanya bertumpu pada ilustrasi $f_2$ atau $f_3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat yang dimiliki seluruh $f_n$ namun hilang pada limit $f$.</p>
  <h4>Poin bahasan</h4>
  <p>Memberikan daftar sifat yang <em>tidak lestari</em> di bawah konvergensi seragam: injektivitas, rektifikabilitas, dan keterdiferensialan. Koreksi miskonsepsi visual dan analitis merujuk pada peringatan ketelitian topologis di [S2] §44 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat $P$ tidak tertutup dalam $C([0,1])$ bila ada $f_n\in P$ dengan $f_n\to f$ seragam tetapi $f\notin P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan poligonal $H_n$ bersifat injektif, berpanjang berhingga, dan diferensiabel sepotong-sepotong; 2) Tunjukkan limit Hilbert $H$ gagal di ketiga sifat itu; 3) Tarik kesimpulan bahwa bukti wajib merujuk langsung pada $H$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengira $H$ tidak memotong dirinya sendiri karena $H_1, H_2, H_3$ tampak bebas perpotongan; latihan: berikan contoh barisan fungsi $C^\infty$ yang konvergen seragam ke $|x|$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang sobolev atau konvergensi norma $C^1$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan resolusi layar di Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai warna padat plot tahap $n=8$ sebagai bukti surjektivitas matematis.</p>
  </details>

  <details>
  <summary><h3>D. Strategi sistematis memperbaiki kesalahan pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Memberi protokol pemeriksaan diri bagi penulis bukti analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit argumen sendiri pada topik kurva dan fungsi tak-diferensiabel menggunakan 4 pertanyaan uji.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun daftar periksa: keunikan representasi digit, konvergensi seragam, ketepatan syarat tanda $h_m$, dan kelestarian sifat di limit. Koreksi miskonsepsi visual dan analitis merujuk pada peringatan ketelitian topologis di [S2] §44 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah non-trivial dalam bukti harus menyebut teorema pendukungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek semua titik ambiguitas ekspansi basis (mis. $1/3$ terner); 2) Cek batas kesalahan ekor deret; 3) Cek apakah argumen berlaku di <em>seluruh</em> titik atau hanya titik rasional; 4) Cek asumsi domain kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit atas bukti "limit Peano kontinu" selalu memaksa pemeriksaan dua ekspansi $m/3^p$; latihan: perbaiki bukti cacat yang hanya mengambil $h_m=+4^{-m-1}$ tanpa mempertimbangkan tanda negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat metodologis bagi penulisan bukti analisis tingkat sarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada sesi pembahasan latihan Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa contoh angka kecil tanpa memeriksa kasus batas $0, 1,$ dan bilangan rasional triadik.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat dan mengelompokkan kesalahan berulang</h3></summary>
  <p><strong>Catatan:</strong> Membangun log audit kesalahan pribadi untuk menghindari pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengategorikan kesalahan ke dalam 4 tipe: konseptual, representasi digit, analitis/limit, dan visual.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun contoh koreksi pasangan *pernyataan salah $\to$ koreksi formal $\to$ alasan*. Koreksi miskonsepsi visual dan analitis merujuk pada peringatan ketelitian topologis di [S2] §44 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategorisasi kesalahan mempercepat penelusuran kelemahan konsep saat mengerjakan soal pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat jenis kesalahan; 2) Tulis contoh tandingan terkecil yang membantahnya; 3) Rujuk subbab perbaikan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: [Tipe Analitis] Klaim $L(f)=\lim L(f_n)$ $\to$ salah karena panjang hanya <em>lower semicontinuous</em>, bukan kontinu; latihan: tambahkan 2 entri log baru dari kesalahan Anda di Bab 6–7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rubrik penilaian kelas formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab kesalahan umum dan mempersiapkan pembaca memasuki blok latihan Bab 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat koreksi tanpa menyertakan contoh tandingan yang membuat kesalahan tersebut nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan iterasi kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan soal latihan bertingkat mengenai perhitungan koordinat, titik sudut, dan panjang poligonal pada tahap iterasi kurva Peano, Hilbert, dan Sierpinski.</p>

  <details>
  <summary><h3>A. Soal dua iterasi pertama</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian transformasi geometris dan aritmetika dasar pada $n=1,2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung urutan subpersegi dan koordinat titik tengah untuk $H_2$ dan $P_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Menentukan koordinat citra dari parameter dyadik/triadik tingkat rendah tanpa menggambar seluruh jaringan. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $H_n$, selang ke-$k$ ($0\le k\lt 4^n$) dipetakan ke subpersegi ke-$k$ sepanjang lintasan Hilbert.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah indeks $k$ ke basis 4 sepanjang $n$ digit; 2) Terapkan pemetaan rekursif kuadran $w_{d_j}$ dari digit terdalam ke terluar; 3) Evaluasi titik tengah $(1/2,1/2)$ subpersegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: hitung koordinat pusat subpersegi ke-$6$ ($k=6=(12)_4$) pada $H_2$ (jawaban: kuadran $1$ kiri-atas, lalu kuadran $2$ kanan-atas dalam orientasi tetap $\to (3/8,7/8)$); latihan: cari koordinat untuk $k=0, 5, 13$ pada $H_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan indeks $n\le 2$ agar perhitungan manual tetap ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus transformasi afin Bab 10.A dan rumus Peano Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan urutan transformasi dari kiri ke kanan alih-alih dari dalam ke luar (komposisi fungsi).</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga iterasi dan pelacakan lintasan</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kompleksitas ke grid $8\times 8$ (Hilbert) dan $27\times 27$ (Peano).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan indeks parameter $t$ yang tepat ketika diberi koordinat $(x,y)$ pada tahap $n=3$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengerjakan masalah invers: menentukan selang $[k/64, (k+1)/64]$ yang berisi titik target pada $H_3$. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah invers memecah koordinat $(x,y)$ ke dalam digit biner dan membalik transformasi afin $w_d^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan kuadran mana yang memuat $(x,y)$; 2) Catat digit basis 4 yang bersesuaian; 3) Terapkan invers $w_d^{-1}$ dan ulangi sebanyak 3 kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: temukan selang parameter bagi titik $(0.1, 0.2)$ pada $H_3$ (kuadran 0, lalu invers $(0.4, 0.2)$ kuadran 0, lalu invers $(0.4, 0.8)$ kuadran 1); latihan: cari indeks $k$ pada $H_3$ untuk titik $(0.6, 0.6)$ dan $(0.9, 0.1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik tepat pada garis grid ($x=m/8$) dapat memiliki dua jawaban yang sah.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman involusi dan pemetaan kuadran Bab 2.E dan 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa orientasi kuadran ke-0 dan ke-3 menukar peran sumbu $x$ dan $y$.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran Peano, Hilbert, dan Moore</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lokasi titik awal, tengah, dan akhir antar-tiga kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak Euklides antara titik $f(0)$, $f(1/2)$, dan $f(1)$ pada masing-masing konstruksi.</p>
  <h4>Poin bahasan</h4>
  <p>Mencari pasangan kurva yang mempertahankan sifat simetri sumbu vertikal atau penutupan lintasan. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eksak di $t=1/2$ bergantung pada paritas dan simetri aturan pemetaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan $t=0, 1/2, 1$ ke definisi masing-masing kurva; 2) Periksa posisi titik batas subpersegi bersama; 3) Hitung jarak antar-titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva Hilbert $H(0)=(0,0)$, $H(1)=(1,0)$, dan $H(1/2)=(1/2,1/2)$ (batas pertemuan antara kuadran 1 dan kuadran 2); latihan: hitung nilai eksak $P(1/2)$ dan $M(1/2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada evaluasi titik kunci parameter rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sifat pada tabel Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak $H(1/2)=(1/2,1/2)$ tanpa memeriksa perpindahan batas antara kuadran kiri-atas dan kanan-atas.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan langkah demi langkah soal iterasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kunci verifikasi metodologis lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa setiap langkah konversi basis dan komposisi transformasi pada solusi mereka sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Menguraikan pembuktian nilai $H(1/2)=(1/2,1/2)$ dan $P(1/2)=(1/2,1/2)$ serta menunjukkan pengecekan galat batas. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi dinyatakan lengkap hanya jika mencantumkan ekspansi digit dan nilai eksak limitnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $1/2$ dalam basis 4 sebagai $(0.1333\dots)_4$ atau $(0.2000\dots)_4$; 2) Evaluasi batas kiri dan kanan; 3) Bandingkan dengan koordinat geometri kuadran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $H(1/2)$, $t=(0.2000\dots)_4$ masuk ke kuadran 2 (pojok kanan-atas dari kiri) dengan semua digit 0 mengarah ke sudut kiri-bawah subkuadran 2 yakni $(1/2,1/2)$, cocok persis dengan $w_2(0,0)=(1/2,1/2)$ dan $w_1(1,0)=(1/2,1/2)$; latihan: verifikasi nilai $H(1/4)$ dan $H(3/4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan visualisasi SVG eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan ketelitian yang sama seperti pada verifikasi Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek ulang dari dua sisi ekspansi pada batas $t=1/2$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung panjang poligonal ke-$n$</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan ledakan variasi total secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup panjang poligonal $L(H_n)$ dan $L(P_n)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung jumlah ruas sambungan dan panjang tiap ruas antar-pusat subpersegi. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah ruas untuk $N$ subpersegi adalah $N-1$, masing-masing berpanjang $1/r^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $N_n=4^n$ (Hilbert) atau $9^n$ (Peano); 2) Kalikan $N_n-1$ dengan panjang ruas $2^{-n}$ atau $3^{-n}$; 3) Sederhanakan bentuk tertutup dan periksa limit saat $n\to\infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L(H_n)=(4^n-1)\cdot 2^{-n}=2^n-2^{-n}$ sehingga $L(H_1)=1.5, L(H_2)=3.75, L(H_3)=7.875$; latihan: turunkan rumus tertutup $L(M_n)$ untuk kurva Moore tertutup dan $L(S_n)$ untuk segitiga Sierpinski.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengukur lintasan penghubung titik pusat subpersegi standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan bukti ketakrektifikabelan di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan $4^n$ alih-alih $4^n-1$ pada lintasan terbuka.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sifat ketetanggaan dan lokalitas indeks</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik kurva mempertahankan kedekatan 2D dalam parameter 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari dua titik berdekatan di persegi yang memiliki parameter $t$ berjauhan.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan sebaran nilai $|t_1-t_2|$ pada pasangan titik yang terpisah batas tengah $x=1/2$. Desain soal iterasi terstruktur mengacu pada pola rekursi persegi dan segitiga dalam [S1] Bab 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks loncatan lokalitas terjadi ketika dua titik berdampingan secara ruang memiliki $|t_1-t_2|$ mendekati $1/2$ atau $1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih titik $(1/2-\delta, 1/4)$ di kiri dan $(1/2+\delta, 1/4)$ di kanan garis tengah; 2) Tentukan kira-kira posisi parameter $t_1, t_2$ pada kurva Hilbert; 3) Tunjukkan $|t_1-t_2|$ mendekati $1$ walaupun jarak ruang $\to 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva Hilbert, $(0.49, 0.01)$ dekat $t\approx 0.1$ dan $(0.51, 0.01)$ dekat $t\approx 0.9$ (loncatan $0.8$); latihan: cari loncatan terbesar pada kurva Peano.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian kuantitatif sederhana tanpa teori aplikasi pengindeksan spasial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar kritis terhadap keterbatasan kurva pengisi ruang dalam aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi invers "selalu" memetakan titik berdekatan ke parameter berdekatan (gagal karena $f$ tidak homeomorfisma).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan ketakterdiferensialan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan menghitung kuosien selisih, menguji parameter Weierstrass, dan menulis fragmen pembuktian untuk variasi fungsi gigi gergaji.</p>

  <details>
  <summary><h3>A. Soal titik uji dan pemilihan $\varepsilon_m$</h3></summary>
  <p><strong>Catatan:</strong> Melatih mekanisme pemilihan tanda $h_m=\varepsilon_m 4^{-m-1}$ pada bilangan konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan barisan $\varepsilon_0,\varepsilon_1,\varepsilon_2,\varepsilon_3$ untuk titik rasional maupun irasional.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung bagian pecahan $4^m x \pmod 1$ dan menetapkan arah geser yang tetap menjaga linearitas fungsi $\phi$. Latihan limit selisih dan titik uji disusun selaras dengan teknik estimasi [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi $4^m x\pmod 1$ menentukan apakah $+1/4$ atau $-1/4$ melompati titik puncak $0.5$ atau lembah $0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $u_m=4^m x - \lfloor 4^m x\rfloor$; 2) Jika $u_m\in[0,1/4)\cup[1/2,3/4)$ pilih $\varepsilon_m=+1$, lainnya $\varepsilon_m=-1$; 3) Catat tanda kemiringan $\phi(4^m\cdot)$ pada selang uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x=1/5=0.2$, $u_0=0.2\implies\varepsilon_0=+1$; $u_1=0.8\implies\varepsilon_1=-1$; $u_2=0.2\implies\varepsilon_2=+1$; latihan: kerjakan untuk $x=1/7$ dan $x=\sqrt{2}-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada basis 4 seperti pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan varian titik uji $x+h_m$ dengan metode selang grid $[u_m,v_m]$ pada Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembagian rentang $[1/2,3/4)$ vs $[3/4,1)$ sehingga melintasi titik batas $1$.</p>
  </details>

  <details>
  <summary><h3>B. Soal perhitungan kuosien selisih berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah rumus paritas benar-benar cocok saat dihitung dengan angka nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi nilai eksak $\frac{W(x+h_m)-W(x)}{h_m}$ untuk $m=0,1,2,3$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjumlahkan kontribusi suku $n=0,\dots,m$ lalu membuktikan langsung bahwa suku $n\gt m$ nol. Latihan limit selisih dan titik uji disusun selaras dengan teknik estimasi [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap suku $0\le n\le m$ menghasilkan bilangan bulat $+1$ atau $-1$ bila tidak melintasi titik sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $W(x)$ hingga suku $m$; 2) Hitung $W(x+h_m)$ hingga suku $m$; 3) Kurangkan dan bagi dengan $h_m$; 4) Periksa apakah paritas hasil sesuai $m+1\pmod 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x=1/5$ dan $m=0$, $h_0=1/4$, $W(0.2)=0.2+\frac{1}{4}(0.2)+\dots$, selisih suku 0 memberi $+1$; latihan: hitung nilai eksak kuosien selisih di $x=1/5$ untuk $m=1, 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila terdapat lompatan puncak di $n\lt m$, siswa diminta meninjau ketepatan koreksi tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi perhitungan teoritis Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membagi suku $\phi(4^n x)$ dengan $4^n$ lalu lupa mengalikan kembali dengan $4^n$ saat menghitung gradien.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran parameter Weierstrass dan Takagi</h3></summary>
  <p><strong>Catatan:</strong> Menilai konvergensi seragam dan syarat ketakterdiferensialan pada variasi fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah variasi $f(x)=\sum a^n\phi(b^n x)$ atau $\sum a^n\cos(b^n\pi x)$ kontinu dan memenuhi syarat kasar.</p>
  <h4>Poin bahasan</h4>
  <p>Menguji kombinasi parameter $(a,b)$ seperti $(1/3, 3)$, $(1/2, 2)$, $(1/5, 4)$, dan $(3/4, 2)$. Latihan limit selisih dan titik uji disusun selaras dengan teknik estimasi [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kontinu seragam memerlukan $|a|\lt 1$; syarat batas turunan kasar memerlukan $ab\ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa $|a|\lt 1$ untuk uji-M Weierstrass; 2) Hitung hasil kali $ab$; 3) Bandingkan dengan ambang batas $1$ dan klasifikasikan kasus $ab\lt 1$ ($C^1$) vs $ab\ge 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a=1/5, b=4$ memberi $ab=0.8\lt 1$ sehingga kontinu dan diferensiabel kontinu ($C^1$); $a=3/4, b=2$ memberi $ab=1.5\gt 1$ sehingga masuk rezim kasar; latihan: uji $(1/3, 9)$ dan $(0.9, 1.1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk fungsi Takagi standar $ab=1$ ($a=1/2, b=2$), pembuktian ketakterdiferensialan memerlukan analisis dyadik yang lebih halus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5.B–C dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat $ab\lt 1$ hanya berlaku untuk fungsi $\cos$ dan gagal pada fungsi segitiga.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan verifikasi paritas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan penyelesaian langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelaah koreksi atas kasus batas ketika $x$ adalah bilangan rasional triadik atau kuaterner.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana batas $m\to\infty$ untuk $x=1/5$ menghasilkan barisan kuosien periodik. Latihan limit selisih dan titik uji disusun selaras dengan teknik estimasi [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik rasional periodik dalam basis 4 menghasilkan pola kemiringan $\varepsilon_m$ yang juga periodik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah $1/5=(0.030303\dots)_4$; 2) Amati digit $0$ dan $3$ berulang sehingga $\varepsilon_m$ bergantian $+1$ dan $-1$; 3) Hitung pola kuosien yang berosilasi teratur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1/5=(0.0303\dots)_4$ memiliki ekor berkala 2, sehingga pola tanda $s_n$ mudah diprediksi untuk semua $m$; latihan: ulangi analisis pola berkala untuk $x=1/3=(0.1111\dots)_4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis fraktal atau dimensi grafik fungsi Takagi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi umpan balik eksak bagi subbab A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bilangan rasional memiliki ekspansi basis 4 berhingga.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa batas kekuatan argumen pada fungsi lain</h3></summary>
  <p><strong>Catatan:</strong> Menilai di mana metode van der Waerden gagal dan perlu diganti metode Hardy atau Baire.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah bukti paritas $W(x)$ dapat dipakai ulang untuk $f(x)=\sum 2^{-n}\phi(3^n x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Mencari kendala ketika $b=3$ (ganjil) sementara $a=1/2$ sehingga rasio $ab=3/2$ bukan $1$. Latihan limit selisih dan titik uji disusun selaras dengan teknik estimasi [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $f(x)=\sum a^n\phi(b^n x)$, suku ke-$n$ memiliki kemiringan $\pm (ab)^n$; jika $ab\ne 1$, argumen paritas modulo 2 berganti menjadi argumen suku dominan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Coba terapkan $h_m=\pm b^{-m-1}$; 2) Hitung besar suku ke-$m$ yaitu $(ab)^m$; 3) Bandingkan $(ab)^m$ terhadap jumlah maksimum suku sebelumnya $\sum_{n=0}^{m-1}(ab)^n=\frac{(ab)^m-1}{ab-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $ab=3$, suku ke-$m$ bernilai $3^m$, sementara jumlah maksimum semua suku sebelumnya hanya $(3^m-1)/2\lt 3^m/2$! Akibatnya total tak pernah bisa mendekati nol; latihan: buktikan kondisi $ab\ge 3$ cukup menggunakan ketaksamaan segitiga balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus batas $1\le ab\lt 3$ jauh lebih halus dan memerlukan analisis khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teknis bagi kajian kasus dua skala di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan argumen paritas ganjil-genap ketika suku-sukunya sudah tidak bernilai $\pm 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita kurva yang mustahil digambar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan fenomena kurva pengisi ruang dan fungsi tak-diferensiabel ke dalam skenario konseptual pemetaan, sensor, dan pemodelan sinyal.</p>

  <details>
  <summary><h3>A. Membaca data spesifikasi pemetaan dan resolusi</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak parameter matematika dari narasi masalah dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan syarat "satu lintasan kontinu melewati setiap piksel" ke dalam bahasa fungsi surjektif dan batas resolusi.</p>
  <h4>Poin bahasan</h4>
  <p>Memisahkan model ideal kontinu $[0,1]\to[0,1]^2$ dari pendekatan diskret layar $N\times N$ piksel. Pemodelan situasi diskretisasi dan batas resolusi mengacu pada [S1] Bab 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi diskret $2^n\times 2^n$ bersesuaian dengan tahap ke-$n$ kurva Hilbert.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi ukuran grid target ($N\times N$); 2) Temukan nilai $n$ sehingga $2^n\ge N$; 3) Catat total langkah diskret $4^n$ dan batas panjang kabel hampiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh skenario: robot pembersih lapangan persegi $16\times 16$ meter dengan lebar sikat $1$ m menggunakan lintasan $H_4$ (256 petak); latihan: tentukan tahap Hilbert untuk cetak 3D alas $64\times 64$ titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas dinamika motor, akselerasi sudut, atau kontrol robotik nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan iterasi diskret Bab 13 dengan skenario terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan panjang lintasan diskret berhingga dengan panjang limit tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis batasan waktu tempuh dan panjang lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung mengapa pengisian ruang sejati mustahil ditempuh dalam kecepatan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kecepatan tetap $v$ hanya dapat menempuh hampiran $H_n$ dalam waktu yang membengkak eksponensial.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung waktu tempuh $T_n=L(H_n)/v$ ketika resolusi diperhalus menjadi setengahnya setiap kali. Pemodelan situasi diskretisasi dan batas resolusi mengacu pada [S1] Bab 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika resolusi diperhalus dua kali lipat ($\delta\to\delta/2$), jumlah petak naik 4 kali sehingga panjang lintasan naik sekitar 2 kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $L_n=(2^n-2^{-n})S$ untuk sisi lapangan $S$; 2) Bagi dengan kecepatan konstan $v$; 3) Tunjukkan $T_n\to\infty$ saat ukuran petak $\delta=S\cdot 2^{-n}\to 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kecepatan $1$ m/s dan sisi $10$ m, $n=4$ butuh $159$ s, $n=8$ butuh $2560$ s ($\sim 43$ menit), $n=12$ butuh lebih dari $11$ jam; latihan: hitung waktu yang dibutuhkan untuk $n=16$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan waktu belok di tiap tikungan $90^\circ$.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 13.E secara kontekstual.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena luas lapangan tetap $100$ m$^2$, total jarak tempuh mendekati suatu batas tetap.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kemustahilan penggambaran pena ideal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa alat gambar berketebalan nol gagal menyelesaikan kurva Peano dalam waktu berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen formal yang memadukan panjang tak hingga dan keterbatasan kecepatan gerak.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau skenario pencatat grafik (<em>plotter</em>) yang bergerak menurut fungsi $W(x)$ (Takagi) atau $H(t)$ (Hilbert). Pemodelan situasi diskretisasi dan batas resolusi mengacu pada [S1] Bab 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah plotter dengan laju maksimum $v_{\max}$ hanya mampu menggambar kurva rektifikabel (Lipschitz) pada selang waktu berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan kurva digambar selama $T$ detik dengan laju $\le v_{\max}$; 2) Peroleh batas panjang total $L\le v_{\max} T\lt\infty$; 3) Kontradiksikan dengan $L(H)=\infty$ atau $L(W)=\infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan tinta yang meluncur pada grafik $W(x)$ di $[0,1]$ tidak memiliki panjang berhingga karena variasi totalnya divergen; latihan: buktikan secara ringkas apakah $W(x)$ rektifikabel pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai ketaksamaan panjang busur elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat Bab 3.D dan 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang grafik fungsi kontinu di $[0,1]$ pasti berhingga selama nilai $W(x)$ terbatas.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa batas pemodelan sinyal kasar</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana fungsi tak-diferensiabel muncul sebagai idealisasi sinyal berisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kecepatan sesaat tidak terdefinisi pada model gerak acak ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan rekaman harga saham atau posisi partikel koloid dengan karakteristik kontinu tanpa turunan. Pemodelan situasi diskretisasi dan batas resolusi mengacu pada [S1] Bab 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal berhingga tetap terukur secara fisik, namun model matematika limitnya dapat bersifat <em>nowhere differentiable</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa laju selisih $(X(t+\Delta t)-X(t))/\Delta t$ saat $\Delta t$ diperkecil; 2) Jika variansi naik sebagai $1/\Delta t$, model mengarah ke gerak Brown (Hölder $\lt 1/2$); 3) Jangan pernah memakai turunan biasa pada model itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila simpangan partikel berbanding lurus $\sqrt{\Delta t}$, maka kecepatan rata-rata berbanding lurus $1/\sqrt{\Delta t}\to\infty$; latihan: jelaskan mengapa rasio tersebut cocok dengan sifat eksponen Hölder $1/2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus stokastik Itô atau integral Wiener.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis Hölder Bab 3.B dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap grafik kontinu dari sensor otomatis dapat dihitung turunannya secara numerik hingga $\Delta t\to 0$.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat perbedaan antara fakta ideal dan hampiran praktis</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman membedakan teorema matematika dari keterbatasan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tabel singkat yang memisahkan klaim kurva limit ideal dari versi diskretnya.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun perbandingan 4 aspek: jumlah sudut, panjang lintasan, kecepatan pena, dan status keterisian area. Pemodelan situasi diskretisasi dan batas resolusi mengacu pada [S1] Bab 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat <em>surjektif penuh</em> pada alat nyata hanya terjadi karena tinta memiliki lebar $\delta\gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan parameter fisik (lebar pena, waktu, piksel); 2) Bandingkan dengan parameter ideal ($\delta=0$, $n=\infty$); 3) Pastikan argumen matematika tidak meminjam lebar pena sebagai bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulpen selebar $1$ mm mengisi persegi $10\times 10$ cm hanya dalam $100$ garis sejajar, bukan kurva Peano; latihan: evaluasi pernyataan iklan "algoritma ini menggambar kurva pengisi ruang sejati pada kertas".</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada literasi pemodelan matematika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok cerita dan mengantar ke penaksiran kurva batas di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan ketebalan fisik tinta sebagai pembenaran bahwa kurva limit berdimensi 2 tanpa pembuktian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir sifat kurva batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan memperkirakan perilaku fungsi atau kurva limit tanpa harus menyusun seluruh pembuktian panjang terlebih dahulu.</p>

  <details>
  <summary><h3>A. Membandingkan kurva dengan fungsi uji standar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kurva Peano, Hilbert, Lebesgue, dan $W(x)$ sebagai tolok ukur cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pembanding paling dekat bagi konstruksi baru berbasis rekursi geometri atau deret fungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan rasio kontraksi $r$, jumlah salinan $N$, dan perilaku sambungan batas antar-potongan. Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi kesamaan diri (<em>similarity dimension</em>) bagi himpunan atraktor dari $N$ salinan berskala $1/r$ adalah $D=\frac{\log N}{\log r}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi $N$ dan faktor skala $1/r$; 2) Hitung $D=\log N/\log r$; 3) Jika $D=2$ di bidang, curigai sifat pengisi ruang; jika $1\lt D\lt 2$, curigai kurva fraktal tak pengisi ruang (mis. kurva Koch).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Koch memakai $N=4, r=3\implies D\approx 1.26$ (tak mengisi bidang); Hilbert memakai $N=4, r=2\implies D=2$ (mengisi bidang); latihan: hitung $D$ untuk kurva segitiga Sierpinski pengisi persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Dimensi kesamaan diri berbeda dari dimensi topologis Lebesgue (Buku 23).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan perbandingan sistematis Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kurva rekursif dengan panjang tak hingga pasti mengisi bidang persegi ($D=2$).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran batas eksponen Hölder</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah dugaan eksponen keteraturan melanggar batas volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim eksponen Hölder yang mustahil melalui ketaksamaan $\alpha\le 1/D$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengaplikasikan batas volume pada fungsi pengisi bidang, pengisi ruang 3D, dan fungsi grafik fraktal. Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva pengisi hiperkubus $[0,1]^d$, eksponen Hölder $\alpha$ tidak dapat melebihi $1/d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca nilai $d$ atau dimensi citra; 2) Bandingkan $\alpha$ yang diklaim dengan $1/d$; 3) Jika $\alpha\gt 1/d$, simpulkan klaim keliru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim adanya kurva pengisi ruang 3D yang bersifat $1/2$-Hölder otomatis ditolak karena $1/2\gt 1/3$; latihan: nilai kelayakan klaim kurva pengisi persegi yang bersifat $1/3$-Hölder (mungkin? Ya, lebih kasar daripada $1/2$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji syarat perlu, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk langsung pada argumen Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\alpha=1/3$ "lebih baik" atau "lebih halus" daripada $\alpha=1/2$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kekontinuan dari laju penyusutan sel</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah barisan kurva $f_n$ pasti konvergen seragam ke fungsi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat Cauchy seragam dari ukuran diameter sel $d_n$.</p>
  <h4>Poin bahasan</h4>
  <p>Menerapkan kriteria $\sum_{n=1}^\infty d_n\lt\infty$ ketika $f_{n+1}(t)$ berada pada sel tingkat $n$ bersama $f_n(t)$. Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\|f_{n+1}-f_n\|_\infty\le d_n$ dan $\sum d_n\lt\infty$, maka $(f_n)$ konvergen seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir diameter maksimum sel tingkat $n$; 2) Periksa apakah deret diameter konvergen; 3) Jika ya, simpulkan kekontinuan limit (sebelum menguji surjektivitas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Sierpinski memiliki $d_n=2^{-n/2}$ sehingga $\sum 2^{-n/2}=\frac{1}{\sqrt{2}-1}\lt\infty$; latihan: uji apakah deret sel berdiameter $1/n$ cukup menjamin konvergensi seragam dengan metode uji-M saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin ketiadaan lompatan bila sambungan batas antar-sel tidak konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kerangka konvergensi Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka syarat $d_n\to 0$ saja selalu cukup untuk membuktikan $\sum d_n\lt\infty$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat batas keberlakuan penaksiran heuristik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin agar dugaan heuristik tidak diklaim sebagai teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melabeli setiap pernyataan sebagai <em>taksiran heuristik</em> atau <em>hasil terbukti</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Memberikan contoh kasus di mana penaksiran awal menyesatkan (seperti kurva fungsi Riemann $ab$ tak eksponensial). Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran berdasarkan rasio $ab$ hanya menandai rezim, bukan menggantikan pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis prediksi berdasarkan $D$ atau $ab$; 2) Catat asumsi tersembunyi (seperti ketiadaan pencoretan tanda); 3) Arahkan verifikasi ke metode bukti ketat Bab 3, 7, atau 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x)=\sum 2^{-n}\sin(2^n\pi x)$ memiliki $ab=1$, namun tidak bisa diputuskan lewat bukti paritas van der Waerden sederhana; latihan: identifikasi risiko salah prediksi pada $f(x)=\sum 2^{-n}\sin(2^n x+\theta_n)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengutamakan kehati-hatian metodologis.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan standar ketelitian [S3] dan [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan argumen perbandingan skala sebagai bukti tuntas tanpa pemeriksaan analitis.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengestimasi parameter konstruksi baru</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode estimasi pada variasi kurva yang belum dibahas di bab sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir dimensi, konvergensi, dan kelayakan surjektif dari tiga konstruksi fiktif/varian.</p>
  <h4>Poin bahasan</h4>
  <p>Menilai pembagian persegi $4\times 4$ ($N=16, r=4$), pembagian segitiga sama sisi menjadi 4 ($N=4, r=2$), dan deret $f(x)=\sum 3^{-n}\phi(9^n x)$. Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\alpha$ dan $ab$ dihitung langsung dari parameter partisi/deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $N, r, D$ untuk varian geometri; 2) Hitung $a, b, ab$ untuk varian deret; 3) Beri prediksi singkat tentang kekontinuan, keterisian ruang, dan ketakterdiferensialan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: varian $f(x)=\sum 3^{-n}\phi(9^n x)$ memiliki $a=1/3\lt 1$ (kontinu seragam) dan $ab=3$ (kuat di luar batas $1$, tak diferensiabel di mana-mana); latihan: taksir sifat kurva pembagian persegi $4\times 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghasilkan prediksi terstruktur sebelum pembuktian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah $a\lt 1$ ketika $ab\gt 1$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah sifat pengawetan ukuran berpotensi muncul</h3></summary>
  <p><strong>Catatan:</strong> Mengenali syarat simetri partisi bagi kurva pengisi ruang yang mengawetkan ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu aturan partisi persegi menghasilkan distribusi luas yang merata terhadap waktu $t$.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan pembagian subpersegi sama luas ($1/N$) dengan pembagian tidak seragam atau celah Cantor. Teknik penaksiran sifat limit barisan kurva merujuk pada kekonvergenan seragam [S2] §44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengawetan ukuran membutuhkan tiap subselang $1/N$ dipetakan ke subwilayah berluas $1/N$ tanpa segmen jembatan berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa luas masing-masing subwilayah tingkat 1; 2) Periksa apakah panjang subselang domain sebanding dengan luas tersebut; 3) Tolak klaim pengawetan ukuran jika ada selang terhapus (seperti pada Lebesgue).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembagian persegi menjadi 2 persegi panjang tidak sama luas $1/3$ dan $2/3$ dengan parameter terbagi $1/2$–$1/2$ tidak mengawetkan ukuran Lebesgue; latihan: analisis sifat ukuran pada pembagian 9 subpersegi Peano.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji hanya berlaku pada tahap pembagian pertama sebagai syarat perlu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua partisi rekursif dari $[0,1]^2$ otomatis menghasilkan pemetaan pengawet ukuran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kurva aneh dan pengajaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi pedagogis memperkenalkan kurva pengisi ruang dan fungsi tak-diferensiabel secara bertanggung jawab tanpa menimbulkan fobia terhadap analisis.</p>

  <details>
  <summary><h3>A. Memilih waktu pengenalan yang tepat di kurikulum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan prasyarat agar contoh tandingan memperdalam pemahaman, bukan membingungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kesiapan konseptual untuk memperkenalkan fungsi Takagi dan kurva Peano.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah urutan penyampaian: dari $|x|$ di kalkulus dasar, fungsi <em>nowhere differentiable</em> di analisis real, hingga kurva Peano di topologi. Implikasi pedagogis contoh tandingan bagi pengajaran analisis mengacu pada pengantar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan prasyarat mencakup pemahaman definisi $\varepsilon$-$\delta$, barisan Cauchy, dan kekompakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi penguasaan definisi limit dan kekontinuan seragam peserta; 2) Perkenalkan $|x|$ dan $x\sin(1/x)$ lebih dulu; 3) Baru lanjutkan ke deret fungsi seragam $W(x)$ dan kurva $P(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mata kuliah Pengantar Analisis Real, fungsi van der Waerden sangat ideal disajikan tepat setelah Uji-M Weierstrass; latihan: susun silabus 2 pertemuan untuk topik ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rubrik kurikulum nasional tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada filosofi pedagogis [S4] dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan pembuktian Banach di awal sebelum mahasiswa paham konsep himpunan tertutup dan padat.</p>
  </details>

  <details>
  <summary><h3>B. Memanfaatkan iterasi visual secara sehat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram tahap $n=1,2,3$ sebagai jembatan intuisi sambil menegaskan batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang demonstrasi visual yang jujur secara matematis.</p>
  <h4>Poin bahasan</h4>
  <p>Menekankan teknik berdampingan: tunjukkan gambar $H_1, H_2, H_3$ sekaligus tekankan pernyataan formal "limit tidak sama dengan gambar terakhir". Implikasi pedagogis contoh tandingan bagi pengajaran analisis mengacu pada pengantar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visualisasi pedagogis efektif bila disertai pertanyaan kritis mengenai apa yang <em>tidak tampak</em> di gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tampilkan tahap berhingga dengan warna gradien waktu $t$; 2) Tanyakan kepada pembelajar apakah dua titik berdekatan selalu berwarna dekat; 3) Arahkan diskusi ke loncatan warna sebagai bukti ketiadaan homeomorfisma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mewarnai $H_4$ dari biru ke merah memperlihatkan lonjakan tajam biru–merah di tengah persegi; latihan: rancang pertanyaan diskusi serupa untuk grafik $W_4(x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan bahan ajar, bukan pemrograman grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperbaiki jebakan resolusi layar dari Bab 9.C dan 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan satu gambar tahap tinggi tanpa label bahwa ia hanyalah hampiran.</p>
  </details>

  <details>
  <summary><h3>C. Mengenalkan nilai konstruktif dari "kegagalan intuisi"</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kejutan kognitif menjadi motivasi perlunya definisi formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kepada pemula mengapa matematika tidak cukup mengandalkan gambar dan akal sehat.</p>
  <h4>Poin bahasan</h4>
  <p>Membingkai Peano dan Weierstrass sebagai penemuan positif yang memperluas konsep fungsi dan dimensi. Implikasi pedagogis contoh tandingan bagi pengajaran analisis mengacu pada pengantar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Disorientasi kognitif produktif terjadi saat dugaan alami gagal secara jelas namun alasannya dapat diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Minta pembelajar menebak kebenaran klaim "kontinu $\implies$ halus" secara jujur; 2) Tampilkan bukti van der Waerden langkah demi langkah; 3) Diskusikan bagaimana definisi baru menghilangkan ambiguitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengajak siswa menghitung $W(1/8)$ dan $W(0)$ lalu mengamati osilasi kemiringan $1, 2, 1, 0, -1$; latihan: susun 3 pertanyaan pemicu untuk sesi pembuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat panduan pengajaran konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.F dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan kurva aneh sekadar sebagai "monster yang mengerikan" tanpa menunjukkan kontribusi positifnya.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari jebakan penyederhanaan berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memastikan metafora yang digunakan guru tetap setia pada fakta matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi analogi populer yang keliru secara teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Mengkritisi kalimat seperti "kurva Peano mengisi setiap titik satu kali saja" atau "fungsi Weierstrass seperti garis vertikal terus-menerus". Implikasi pedagogis contoh tandingan bagi pengajaran analisis mengacu pada pengantar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metafora sah hanya jika tidak memproduksi kontradiksi saat pembelajar naik ke jenjang lanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa metafora populer terhadap teorema formal; 2) Hapus klaim "satu kali" (injektif) dan "garis vertikal"; 3) Ganti dengan kalimat yang jujur namun tetap mudah dicerna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ganti "kurva Peano adalah benang yang lewat sekali di tiap titik" menjadi "benang yang menyentuh seluruh titik dengan beberapa titik dilalui lebih dari sekali"; latihan: koreksi klaim populer "fungsi fraktal tidak bisa dihitung luas di bawah grafiknya".</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada standar ketepatan terminologi analisis real dan topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi log kesalahan Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan miskonsepsi metafora hidup karena dianggap "cukup dekat untuk pemula".</p>
  </details>

  <details>
  <summary><h3>E. Merancang tugas eksplorasi singkat bagi pembelajar</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab pengajaran dengan contoh lembar kerja terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu tugas kecil berbasis angka atau kode sederhana untuk menyelidiki $W(x)$ atau $H_n$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan penghitungan manual tahap rendah dengan refleksi singkat mengenai limit. Implikasi pedagogis contoh tandingan bagi pengajaran analisis mengacu pada pengantar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tugas eksplorasi harus memiliki jawaban pasti pada tahap berhingga dan pertanyaan terbuka terarah tentang limit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Berikan rumus eksplisit $W_2(x)$ atau $H_2$; 2) Minta hitung 4 titik dan selisihnya; 3) Minta prediksi apakah limit tetap memiliki sifat itu dan jelaskan alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tugas: hitung gradien $W_3(x)$ di dua subselang berdampingan di sekitar $x=1/8$, lalu bandingkan dengan $W_2$; latihan: rancang tugas serupa untuk kurva Moore $M_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem penilaian otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan reflektif sebelum studi kasus analitis penuh Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tugas terbuka "buktikan teorema Banach" tanpa panduan bertahap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus kurva gigi gergaji dua skala</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep buku dalam satu studi kasus lengkap: fungsi kontinu gigi gergaji dua skala $F(x)=\sum_{n=0}^\infty a^n \phi(b^n x)$ dengan parameter umum.</p>

  <details>
  <summary><h3>A. Membaca spesifikasi fungsi dua skala $F_{a,b}$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan objek kajian kasus secara presisi dan menetapkan batas parameternya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat konvergensi seragam dan kekasaran lokal pada fungsi $F_{a,b}(x)=\sum_{n=0}^\infty a^n\phi(b^n x)$ dengan $0\lt a\lt 1$ dan $b\in\mathbb{Z}_{\ge 2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Membedakan rezim $ab\lt 1$ (halus $C^1$), $ab=1$ (kritis Takagi), dan $ab\ge 3$ (dominan kasar). Studi kasus fungsi dua skala memadukan kerangka konvergensi seragam [S2] §44 dan argumen selisih [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua skala merujuk pada kontraksi amplitudo vertikal $a$ dan percepatan frekuensi horizontal $b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $0\lt a\lt 1$ dan $b$ bulat genap/ganjil $\ge 2$; 2) Cek nilai $ab$; 3) Tentukan apakah fungsi masuk rezim $C^1$, kritis, atau dominan kasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus fokus: bandingkan dua pasangan parameter $F_{1/4,4}$ ($ab=1$) dan $F_{1/3,9}$ ($ab=3$); latihan: tetapkan rezim untuk $F_{1/2,6}$ dan $F_{2/5,2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter dibatasi pada $a\in(0,1)$ real dan $b\ge 2$ bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan definisi Bab 6.A–B dan analisis Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat $b\in\mathbb{Z}$ yang dibutuhkan agar pemotongan ekor bekerja eksak.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis kekontinuan dan batas galat pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan estimasi kuantitatif galat aproksimasi $F_{a,b}$ oleh jumlah parsial $F_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kesalahan seragam $\|F_{a,b}-F_m\|_\infty\le \frac{a^{m+1}}{2(1-a)}$.</p>
  <h4>Poin bahasan</h4>
  <p>Membuktikan kekontinuan seragam menggunakan uji-M Weierstrass dan menyelidiki sifat periodik serta simetrinya. Studi kasus fungsi dua skala memadukan kerangka konvergensi seragam [S2] §44 dan argumen selisih [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $0\le\phi(u)\le 1/2$, maka setiap suku $u_n(x)$ terbatas oleh $a^n/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir ekor $\sum_{n=m+1}^\infty \frac{1}{2}a^n$; 2) Gunakan rumus deret geometri tak hingga; 3) Buktikan kekontinuan seragam di $\mathbb{R}$ dan periodisitas 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $F_{1/3,9}$, galat setelah $m=4$ suku adalah $\frac{(1/3)^5}{2(2/3)}=\frac{1}{324}\approx 0.0031$; latihan: tentukan $m$ terkecil agar galat $F_{1/3,9}$ kurang dari $10^{-5}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus modulus kekontinuan logaritmik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang teknik Bab 6.C untuk keluarga parameter umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah ekor geometri sebagai $\frac{a^m}{2(1-a)}$ sehingga menggeser indeks satu langkah.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan ketakterdiferensialan pada kasus dominan $ab\ge 3$</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan bukti lengkap dengan ketaksamaan segitiga balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $F_{1/3,9}$ tidak memiliki turunan berhingga di satu titik $x\in\mathbb{R}$ pun.</p>
  <h4>Poin bahasan</h4>
  <p>Memilih langkah $h_m=\varepsilon_m 9^{-m-1}$ (atau $b^{-m-1}/2$ untuk $b$ ganjil/genap) sehingga ekor $n\gt m$ lenyap dan suku $n=m$ mendominasi total suku sebelumnya. Studi kasus fungsi dua skala memadukan kerangka konvergensi seragam [S2] §44 dan argumen selisih [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=m$, besar kemiringan suku ke-$m$ adalah $(ab)^m$; jumlah maksimum kemiringan suku $0\le n\le m-1$ adalah $\sum_{n=0}^{m-1}(ab)^n=\frac{(ab)^m-1}{ab-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih $\varepsilon_m\in\{+1,-1\}$ sehingga $|\phi(b^m(x+h_m))-\phi(b^m x)|=b^m|h_m|$; 2) Hapus semua suku $n\gt m$ karena $b^n h_m\in\mathbb{Z}$ (bila $h_m=\pm b^{-m-1}$); 3) Gunakan ketaksamaan segitiga balik $|q_m|\ge (ab)^m - \frac{(ab)^m-1}{ab-1}=\frac{ab-2}{ab-1}(ab)^m+\frac{1}{ab-1}\to\infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk $F_{1/3,9}$ ($ab=3$): $|q_m|\ge 3^m - \frac{3^m-1}{2}=\frac{3^m+1}{2}\to\infty$ untuk <em>setiap</em> $x\in\mathbb{R}$!; latihan: periksa bagaimana bukti ini tetap berjalan untuk $F_{1/2,6}$ ($ab=3$) dan bahkan tunjukkan $ab\gt 2$ sudah cukup memaksa $|q_m|\to\infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus $1\le ab\le 2$, diperlukan argumen paritas khusus (Bab 7) atau analisis yang lebih halus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan petunjuk dari Bab 14.E menjadi bukti penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $|q_m|\to\infty$, turunan tak hingga dua sisi ada (tanda $q_m$ bisa berganti-ganti!).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan perbandingan rezim kritis versus dominan</h3></summary>
  <p><strong>Catatan:</strong> Mensintesis seluruh temuan kasus $F_{1/4,4}$ dan $F_{1/3,9}$ dalam format ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis laporan analitis satu halaman yang membandingkan kekontinuan, galat hampiran, dan mekanisme bukti kedua fungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Mengintegrasikan perbedaan <em>bukti paritas</em> (kuosien terbatas/berosilasi di $ab=1$) versus <em>bukti divergensi</em> ($|q_m|\to\infty$ di $ab\gt 2$). Studi kasus fungsi dua skala memadukan kerangka konvergensi seragam [S2] §44 dan argumen selisih [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan metode bukti ditentukan secara langsung oleh rasio amplifikasi kemiringan $ab$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sajikan identitas dan domain kedua fungsi; 2) Bandingkan batas galat numerik pada $m=4$; 3) Bandingkan struktur bukti ketakterdiferensialan dan simpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh poin laporan: meski koefisien $F_{1/3,9}$ meluruh lebih lambat ($3^{-n}$ vs $4^{-n}$), amplifikasi frekuensinya ($9^n$ vs $4^n$) menghasilkan rasio $ab=3$ sehingga bukti divergensi jauh lebih singkat; latihan: tambahkan satu paragraf pembanding terhadap fungsi $F_{1/4,2}$ yang halus $C^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Laporan dibatasi pada hasil teoretis tanpa plot grafis terlampir.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali seluruh tema buku dari Bab 5 sampai 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan mekanisme divergensi $|q_m|\to\infty$ dengan mekanisme paritas bergantian.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat batas kajian dan arah pendalaman lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan peta jalan menuju teori dimensi fraktal dan topologi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan topik berikutnya yang logis setelah menguasai kurva pengisi ruang dan fungsi tak-diferensiabel.</p>
  <h4>Poin bahasan</h4>
  <p>Mengarahkan pembaca ke Teori Dimensi (Buku 23), Homotopi (Buku 24), Dimensi Hausdorff grafik Takagi, serta Analisis Stokastik/Gerak Brown. Studi kasus fungsi dua skala memadukan kerangka konvergensi seragam [S2] §44 dan argumen selisih [S3] Bab 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 berfokus pada contoh ekstrem ruang fungsi dan kurva; pengklasifikasian ruang abstrak dimulai di Buku 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan konsep yang telah tuntas (Peano, Hilbert, Moore, Sierpinski, Lebesgue, $W$, Takagi, Banach); 2) Tandai pertanyaan lanjutan terbuka (dimensi Hausdorff grafik $W_{a,b}$, teorema Invarian Domain); 3) Arahkan ke buku lanjutan yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pertanyaan lanjutan: berapakah dimensi Hausdorff grafik $F_{1/3,9}$? (diketahui berkisar $1+\log_9 3=1.5$ sebagai batas atas); latihan: catat 2 konsep Bab 22 yang langsung menjadi prasyarat bagi Teori Dimensi di Buku 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian batas dimensi Hausdorff grafik Weierstrass.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup resmi Blueprint Buku 22 dan penghubung ke Buku 23 (<em>Teori Dimensi dan Ruang Lokal-Euklides</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua sifat kurva pengisi ruang telah tuntas tanpa mengakui peran dimensi topologis dan Hausdorff.</p>
  </details>

</details>
